#!/usr/bin/env python3
"""Molmo3-specific ligature repair pass (idempotent).

Word list derived with the two-sided PDF test: the broken spelling is
absent from pdf_pages/*.txt and the repaired one present. Forms found
in this document only; verified 2026-12-04.
"""
import re
import sys
from pathlib import Path

LIGS = {
    "diferent": "different", "diferences": "differences", "difer": "differ",
    "difering": "differing", "dificult": "difficult", "dificulty": "difficulty",
    "difusion": "diffusion", "efective": "effective", "efects": "effects",
    "efect": "effect", "eficient": "efficient", "eficiency": "efficiency",
    "efort": "effort", "eforts": "efforts", "ofset": "offset",
    "ofloading": "offloading", "oficial": "official",
    "pointto-point": "point-to-point",
}

def main() -> int:
    path = Path(sys.argv[1] if len(sys.argv) > 1 else "main.tex")
    text = path.read_text(encoding="utf-8")
    total = 0
    for broken, fixed in LIGS.items():
        pat = re.compile(r"(?<![\\A-Za-z])" + broken + r"(?![A-Za-z])", re.I)
        def repl(m, fixed=fixed):
            got = m.group(0)
            if got[0].isupper():
                return fixed[0].upper() + fixed[1:]
            return fixed
        text, n = pat.subn(repl, text)
        if n:
            print(f"  {broken} -> {fixed}: {n}")
            total += n
    path.write_text(text, encoding="utf-8")
    print(f"ligature fixes: {total}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
