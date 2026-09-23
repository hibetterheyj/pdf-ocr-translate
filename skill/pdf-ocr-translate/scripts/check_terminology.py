#!/usr/bin/env python3
"""Check a Chinese translation against the terminology glossary.

The glossary is the single source of truth: this script parses its markdown
tables rather than keeping a second copy of the term list, so the two can never
drift apart.  Two table shapes are recognised, matched on the exact header text
(see HEADER_KEEP / HEADER_TERM below):

    | 英文（保留） | 类别 | 出现的中文译法（应一律改回英文） |
        -> terms that must stay English; the third cell lists the Chinese
           renderings to flag.

    | 英文 | 推荐译法 | 禁用变体 |
        -> terms with a settled Chinese rendering; the third cell lists the
           renderings to flag.  An empty cell means "recommended only, do not
           check" -- many entries are deliberately unchecked because their
           Chinese form is also a legitimate word in another sense.

Multiple variants in one cell are separated by 、 .

Because a single report is translated chunk-by-chunk by independent agents, the
same English word routinely ends up rendered two or three ways.  Run this after
merging the chunks, not per-chunk, or you will only see the small drift.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

HEADER_KEEP = "| 英文（保留） | 类别 | 出现的中文译法（应一律改回英文） |"
HEADER_TERM = "| 英文 | 推荐译法 | 禁用变体 |"

SEPARATOR = re.compile(r"^\|[\s:|-]+\|$")
VARIANT_SPLIT = "、"


@dataclass
class Rule:
    english: str
    preferred: str
    variant: str
    kind: str  # "keep-english" or "translate"

    @property
    def advice(self) -> str:
        if self.kind == "keep-english":
            return f"应保留英文 {self.english!r}"
        return f"应为「{self.preferred}」"


@dataclass
class Finding:
    path: Path
    lineno: int
    rule: Rule
    line: str


def cells(line: str) -> list[str]:
    """Split a markdown table row into stripped, de-emphasised cells."""
    raw = line.strip().strip("|").split("|")
    # The glossary bolds the term it wants you to use; that is presentation,
    # not part of the term, so strip it before it reaches the report.
    return [c.strip().strip("*`") for c in raw]


def parse_glossary(path: Path) -> tuple[list[Rule], list[str]]:
    rules: list[Rule] = []
    skipped: list[str] = []
    mode: str | None = None

    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()

        if line == HEADER_KEEP:
            mode = "keep-english"
            continue
        if line == HEADER_TERM:
            mode = "translate"
            continue
        if mode is None:
            continue

        if not line.startswith("|"):
            mode = None  # table ended
            continue
        if SEPARATOR.match(line):
            continue

        parts = cells(line)
        if len(parts) < 3:
            continue
        english, middle, third = parts[0], parts[1], parts[2]

        if mode == "keep-english":
            variants, preferred = third, english
        else:
            variants, preferred = third, middle

        for variant in (v.strip() for v in variants.split(VARIANT_SPLIT)):
            if not variant or variant in {"-", "—", "–"}:
                continue
            if variant in preferred:
                # A variant that is a substring of the form it is supposed to
                # forbid would flag the correct rendering too (e.g. banning
                # 组合性 when the preferred form is 可组合性).  Skip it loudly
                # rather than produce guaranteed false positives.
                skipped.append(f"{english}: 「{variant}」 is part of 「{preferred}」")
                continue
            rules.append(Rule(english, preferred, variant, mode))

    return rules, skipped


def collect_files(paths: list[str], ignore_globs: list[str], exts: set[str]) -> list[Path]:
    out: list[Path] = []
    for raw in paths:
        p = Path(raw)
        if p.is_dir():
            out.extend(sorted(f for f in p.rglob("*") if f.is_file()))
        elif p.is_file():
            out.append(p)
    if exts:
        # Translation projects carry helper scripts whose job is to *list* the
        # variants this checker hunts for (see refine_terminology.py), and their
        # own source mentions both forms.  Scanning them is pure noise.
        out = [f for f in out if f.suffix.lower() in exts]
    if ignore_globs:
        out = [
            f
            for f in out
            if not any(f.match(g) or f.name == g for g in ignore_globs)
        ]
    return out


def scan(path: Path, rules: list[Rule], exclude: re.Pattern | None) -> list[Finding]:
    # Longest variants first: "推理努力级别" must win over "推理努力" at the same
    # offset, otherwise one word produces two findings.
    ordered = sorted(rules, key=lambda r: -len(r.variant))
    findings: list[Finding] = []

    try:
        text = path.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        return findings

    for lineno, line in enumerate(text.splitlines(), 1):
        if exclude and exclude.search(line):
            continue
        taken: list[tuple[int, int]] = []
        for rule in ordered:
            start = line.find(rule.variant)
            while start != -1:
                end = start + len(rule.variant)
                if not any(s <= start < e or s < end <= e for s, e in taken):
                    taken.append((start, end))
                    findings.append(Finding(path, lineno, rule, line.strip()))
                    break  # one hit per rule per line is enough to act on
                start = line.find(rule.variant, start + 1)
    return findings


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Scan a translation for terminology that diverges from the glossary.",
    )
    ap.add_argument(
        "--glossary",
        default=str(Path(__file__).resolve().parent.parent / "references" / "glossary.md"),
        help="Path to glossary.md (default: the copy bundled with this skill)",
    )
    ap.add_argument("--paths", nargs="+", required=True, help="Files or directories to scan")
    ap.add_argument(
        "--ignore-glob",
        action="append",
        default=[],
        help="Skip filenames matching this glob, e.g. '*refs*' or 'chunk_15_*'",
    )
    ap.add_argument(
        "--exclude-line-regex",
        default=None,
        help="Skip lines matching this regex (e.g. to silence a bibliography)",
    )
    ap.add_argument(
        "--ext",
        default=".tex,.md,.txt",
        help="Comma-separated extensions to scan; pass an empty string to scan every file",
    )
    ap.add_argument("--json", action="store_true", help="Emit findings as JSON")
    args = ap.parse_args()

    glossary = Path(args.glossary)
    if not glossary.is_file():
        print(f"glossary not found: {glossary}", file=sys.stderr)
        return 2

    rules, skipped = parse_glossary(glossary)
    if not rules:
        print(
            "parsed 0 rules -- the glossary table headers probably changed.\n"
            f"expected either:\n  {HEADER_KEEP}\n  {HEADER_TERM}",
            file=sys.stderr,
        )
        return 2

    for note in skipped:
        print(f"警告：已跳过硬性自相矛盾的规则 -- {note}", file=sys.stderr)

    exclude = re.compile(args.exclude_line_regex) if args.exclude_line_regex else None
    exts = {e.strip().lower() for e in args.ext.split(",") if e.strip()}
    files = collect_files(args.paths, args.ignore_glob, exts)

    all_findings: list[Finding] = []
    for f in files:
        all_findings.extend(scan(f, rules, exclude))

    if args.json:
        print(
            json.dumps(
                [
                    {
                        "file": str(x.path),
                        "line": x.lineno,
                        "english": x.rule.english,
                        "found": x.rule.variant,
                        "preferred": x.rule.preferred,
                        "kind": x.rule.kind,
                        "context": x.line[:200],
                    }
                    for x in all_findings
                ],
                ensure_ascii=False,
                indent=2,
            )
        )
        return 1 if all_findings else 0

    by_file: dict[Path, list[Finding]] = {}
    for x in all_findings:
        by_file.setdefault(x.path, []).append(x)

    for path, items in by_file.items():
        print(f"== {path} ==")
        for x in sorted(items, key=lambda i: i.lineno):
            print(f"{x.lineno}: [{x.rule.english}] 命中「{x.rule.variant}」 -> {x.rule.advice}")
            print(f"    {x.line[:200]}")
        print()

    if all_findings:
        n_terms = len({x.rule.english for x in all_findings})
        print(f"{len(all_findings)} 行命中，涉及 {n_terms} 个术语，{len(by_file)} 个文件。")
        print("每行只报一次，所以这是命中行数，不是出现次数。")
        print("每一处要么回改，要么确认保留；发布前不应留下未确认的命中。")
        return 1

    print(f"未发现术语表登记的漂移（{len(rules)} 条规则，扫描 {len(files)} 个文件）。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
