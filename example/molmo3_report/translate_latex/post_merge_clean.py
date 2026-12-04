#!/usr/bin/env python3
"""Post-merge body-only cleanup for the Molmo3 Chinese document.

Operates only AFTER \begin{document}: degree glyph (text mode),
stray standalone page-number lines. Preamble untouched. Idempotent.
"""
import re
import sys
from pathlib import Path

def main() -> int:
    path = Path(sys.argv[1] if len(sys.argv) > 1 else 'main_cn.tex')
    text = path.read_text(encoding='utf-8')
    i = text.find('\\begin{document}')
    if i == -1:
        print('no begin{document}; abort')
        return 1
    head, body = text[:i], text[i:]
    # degree glyph in text mode; inside math already fine
    n_deg = body.count('◦')
    body = body.replace('◦', '°')
    # stray page markers: standalone 1-3 digit lines
    lines = body.split('\n')
    kept = [l for l in lines if not re.fullmatch(r'\d{1,3}', l.strip())]
    n_page = len(lines) - len(kept)
    body = '\n'.join(kept)
    path.write_text(head + body, encoding='utf-8')
    print(f'degree glyphs: {n_deg}, page markers: {n_page}')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
