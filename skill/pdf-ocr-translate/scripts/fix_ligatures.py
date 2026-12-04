#!/usr/bin/env python3
"""Restore the `f` that MinerU drops from `ff`/`fi` ligatures.

"effective" -> "efective", "offline" -> "ofline", also in reference author
names ("Hoffmann" -> "Hofmann"). The result is still a word-shaped string and
nothing in LaTeX complains, so only a deliberate scan finds them.

The built-in word list is the set found in one report (MiMo-V2.6). It is
document-specific in the same way a table-width plan: re-derive yours with the
two-sided PDF test (broken spelling absent from pdf_pages/*.txt AND repaired
one present -- a dictionary-only scan invents repairs for surnames and misses
inflected forms) and pass it as --pairs, or take the built-in list plus
--pairs additions. Run before splitting; the chunks inherit the fix.

Usage:  fix_ligatures.py main.tex                     # built-in list
        fix_ligatures.py main.tex --pairs efective=effective,ofline=offline
        fix_ligatures.py main.tex --pairs-file molmo3.txt
"""
from __future__ import annotations

import argparse
import pathlib
import re
import sys
from pathlib import Path

# Broken -> repaired, lower case.  Applied with the first letter's case
# preserved (Efective -> Effective).
LIGATURES: dict[str, str] = {
    # ff
    "efective": "effective",
    "efectively": "effectively",
    "efectiveness": "effectiveness",
    "efects": "effects",
    "efect": "effect",
    "eficient": "efficient",
    "eficiency": "efficiency",
    "efort": "effort",
    "eforts": "efforts",
    "ofer": "offer",
    "sufers": "suffers",
    "ofline": "offline",
    "ofloads": "offloads",
    "ofloading": "offloading",
    "coeficient": "coefficient",
    "sufix": "suffix",
    "ofset": "offset",
    "trafic": "traffic",
    # ff inside inflections the system word list does not carry
    "diferent": "different",
    "diferences": "differences",
    "diferential": "differential",
    "difer": "differ",
    "dificult": "difficult",
    "dificulty": "difficulty",
    "difusion": "diffusion",
    "bufer": "buffer",
    "suficiently": "sufficiently",
    "insuficient": "insufficient",
    # fi in the reference author list
    "laufer": "lauffer",
    "sutclife": "sutcliffe",
    "muennighof": "muennighoff",
}

# Forms whose internal capitalisation the generic case-preserving rule would
# mangle ("OficeQA" must not become "Officeqa"), applied verbatim first.
EXACT: dict[str, str] = {
    "OficeQA": "OfficeQA",
    "Oficeqa": "Officeqa",
}


def load_pairs(args) -> dict[str, str]:
    """Built-in list + --pairs (a,b=c) + --pairs-file (one `a=b` per line)."""
    pairs = dict(LIGATURES)
    if args.pairs:
        for item in args.pairs.split(","):
            broken, _, fixed = item.partition("=")
            broken, fixed = broken.strip().lower(), fixed.strip().lower()
            if broken and fixed:
                pairs[broken] = fixed
    if args.pairs_file:
        for line in Path(args.pairs_file).read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            broken, _, fixed = line.partition("=")
            pairs[broken.strip().lower()] = fixed.strip().lower()
    return pairs


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("tex")
    ap.add_argument("--pairs", help="extra broken=fixed pairs, comma-separated")
    ap.add_argument("--pairs-file", help="file of `broken=fixed` lines (document-specific list)")
    args = ap.parse_args()
    pairs = load_pairs(args)

    path = pathlib.Path(args.tex)
    text = path.read_text(encoding="utf-8")
    total, detail = 0, []

    def counted(broken: str, fixed: str, n: int) -> None:
        nonlocal total
        if n:
            detail.append((broken, fixed, n))
            total += n

    for broken, fixed in EXACT.items():
        pattern = re.compile(r"(?<![\\A-Za-z])" + re.escape(broken) + r"(?![A-Za-z])")
        text, n = pattern.subn(fixed, text)
        counted(broken, fixed, n)

    for broken, fixed in pairs.items():
        # Never inside a control sequence (\efective) or glued to a word.
        pattern = re.compile(r"(?<![\\A-Za-z])" + broken + r"(?![A-Za-z])", re.I)

        def repl(m: re.Match, fixed: str = fixed) -> str:
            got = m.group(0)
            if got.isupper():
                return fixed.upper()
            if got[0].isupper():
                return fixed[0].upper() + fixed[1:]
            return fixed

        text, n = pattern.subn(repl, text)
        counted(broken, fixed, n)

    path.write_text(text, encoding="utf-8")
    for broken, fixed, n in sorted(detail, key=lambda x: -x[2]):
        print(f"  {n:>3}x  {broken} -> {fixed}")
    print(f"restored {total} ligature losses across {len(detail)} forms")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
