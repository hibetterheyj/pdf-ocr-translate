#!/usr/bin/env python3
"""Rebuild tables MinerU emitted as loose lines of text.

A whole table can arrive with no `\\begin{longtable}`, no `&` separators and a
garbled header -- model names and numbers one per line. Rows are recovered by
bucketing words into y-bands (one per row); column boundaries come from the
x-centers of the *numeric* cells, which cluster one per column. Rebuilt blocks
carry a `% REBUILT: table N` marker so the pass is idempotent.

The spec is per-document JSON -- page, y-range, xleft (smallest x a numeric
cell starts at), header cells, caption/end anchors; see SKILL.md step 2.8 for
how to derive them and the three calibration traps (label-column boundary,
header order read off the rotated header words' own x positions, declared
columns = numeric + 1). Run BEFORE splitting and verify row-by-row against
the PDF; then check_tables.py before dispatching translation agents.

Usage: rebuild_raw_tables.py --pdf source.pdf --tex main.tex --spec spec.json
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import fitz

GAP = 8.0        # pt below which numeric x-centers belong to one column
ROW_BUCKET = 4.0 # pt per y-band; one band per table row


def rows_in_band(page, y0, y1, bucket=ROW_BUCKET):
    """Group words into y-buckets; each bucket is one table row."""
    rows = {}
    for w in page.get_text("words"):
        if y0 <= w[1] < y1:
            rows.setdefault(round(w[1] / bucket) * bucket, []).append(w)
    return [(k, sorted(ws, key=lambda w: w[0])) for k, ws in sorted(rows.items())]


def numeric_cuts(page, y0, y1, ncols, xleft, xright=560.0, gap=GAP):
    """Derive column boundaries from the numeric cells in a band."""
    xs = []
    for w in page.get_text("words"):
        if y0 <= w[1] < y1 and re.fullmatch(r"-?\d+(\.\d+)?", w[4]) \
                and xleft <= (w[0] + w[2]) / 2 <= xright:
            xs.append((w[0] + w[2]) / 2)
    if not xs:
        raise ValueError("no numeric cells found in the given band")
    xs.sort()
    clusters = []
    for x in xs:
        if clusters and x - clusters[-1][-1] < gap:
            clusters[-1].append(x)
        else:
            clusters.append([x])
    centers = [sum(c) / len(c) for c in clusters]
    if ncols and len(centers) != ncols:
        raise ValueError(
            f"want {ncols} numeric columns, found {len(centers)}: {centers}")
    # label column: [0, boundary) where boundary sits between the label
    # column's right edge and the first numeric column's center.
    label_edge = xleft - 15.0
    cuts = [0.0, (label_edge + centers[0]) / 2]
    for i in range(1, len(centers)):
        cuts.append((centers[i - 1] + centers[i]) / 2)
    cuts.append(xright + 40)
    return cuts


def split_cells(words, cuts):
    cells = [[] for _ in range(len(cuts) - 1)]
    for w in words:
        cx = (w[0] + w[2]) / 2
        for i in range(len(cuts) - 1):
            if cuts[i] <= cx < cuts[i + 1]:
                cells[i].append(w[4])
                break
    return [" ".join(c) for c in cells]


def esc(s: str) -> str:
    if not s:
        return ""
    s = s.replace("&", r"\&").replace("%", r"\%").replace("_", r"\_")
    s = s.replace("#", r"\#").replace("<", r"$<$")
    s = s.replace("–", "--")
    return s


def fmt_longtable(header, body, marker, label):
    """header: list of cells; body: (label, cells-or-None) rows."""
    ncols = len(header) - 1
    lines = [f"% REBUILT: {marker}",
             "{\\scriptsize",
             f"\\begin{{longtable}}[]{{@{{}}L{{12em}}" + "l" * ncols + "@{}}"]
    if label:
        lines.append(f"\\caption{{}}\\label{{{label}}}\\\\")
    lines += ["\\toprule\\noalign{}", "\\endhead", "\\bottomrule\\noalign{}",
              "\\endlastfoot", "\\hline"]
    lines.append(" & ".join(esc(c) for c in header) + " \\\\")
    lines.append("\\hline")
    for lab, rest in body:
        if rest is None:  # group-label row
            lines.append(esc(lab) + " & " * ncols + " \\\\")
        else:
            row = [lab] + list(rest)
            row += [""] * (ncols + 1 - len(row))
            lines.append(" & ".join(esc(c) for c in row) + " \\\\")
        lines.append("\\hline")
    lines += ["\\end{longtable}", "}"]
    return "\n".join(lines)


def read_body(page, y0, y1, cuts):
    """Body rows; a label-less row is a wrapped continuation and is merged."""
    out = []
    for _y, ws in rows_in_band(page, y0, y1):
        cells = split_cells(ws, cuts)
        label, rest = cells[0], cells[1:]
        if not label and any(rest) and out:
            prev_label, prev_rest = out[-1]
            if prev_rest is not None:
                merged = list(prev_rest)
                for i, c in enumerate(rest):
                    if c and i < len(merged) and not merged[i]:
                        merged[i] = c
                out[-1] = (prev_label, merged)
                continue
        if label and all(not c for c in rest):
            out.append((label, None))
        elif label or any(rest):
            out.append((label, rest))
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf", required=True)
    ap.add_argument("--tex", required=True)
    ap.add_argument("--spec", required=True,
                    help="JSON list of table specs (see module docstring)")
    args = ap.parse_args()

    tex_path = Path(args.tex)
    text = tex_path.read_text(encoding="utf-8")
    if "% REBUILT:" in text:
        print("already rebuilt -- skipping")
        return 0

    doc = fitz.open(args.pdf)
    specs = json.loads(Path(args.spec).read_text(encoding="utf-8"))
    done = 0
    for spec in specs:
        page = doc[spec["page"] - 1]
        cuts = numeric_cuts(page, spec["y0"], spec["y1"],
                            spec.get("ncols"), spec["xleft"])
        body = read_body(page, spec["y0"], spec["y1"], cuts)
        table = fmt_longtable(spec["header"], body, spec["marker"],
                              spec.get("label", ""))
        if spec.get("caption_text"):
            table = table.replace("\\caption{}",
                                  f"\\caption{{{spec['caption_text']}}}", 1)
        m = re.search(spec["caption"], text, re.M)
        if not m:
            print(f"  WARN: start anchor not found for {spec['marker']}")
            continue
        e = re.search(spec["end"], text[m.end():], re.M)
        if not e:
            print(f"  WARN: end anchor not found for {spec['marker']}")
            continue
        e0 = m.end() + e.start()
        repl = table + "\n\n"
        if spec.get("caption_text"):
            repl = f"{spec['caption_text']}\n\n" + repl
        text = text[:m.start()] + repl + text[e0:]
        done += 1
        print(f"  rebuilt {spec['marker']}: {len(body)} rows, "
              f"{cuts and len(cuts) - 1} columns")

    tex_path.write_text(text, encoding="utf-8")
    print(f"rebuilt {done}/{len(specs)} raw tables")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
