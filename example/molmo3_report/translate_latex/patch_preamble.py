#!/usr/bin/env python3
"""Idempotent preamble patches for the merged Molmo3 Chinese document.

Anchors on the preamble's own structure (package lines, \begin{document}),
never on text this pass rewrites.
"""
import re
import sys
from pathlib import Path

def main() -> int:
    path = Path(sys.argv[1] if len(sys.argv) > 1 else 'main_cn.tex')
    text = path.read_text(encoding='utf-8')
    changed = []

    # 1. xurl before hyperref
    if '\\usepackage{xurl}' not in text:
        text = text.replace('\\usepackage{hyperref}', '\\usepackage{xurl}\n\\usepackage{hyperref}', 1)
        changed.append('xurl')

    # 2. ragged2e + L{} column type
    if '\\newcolumntype{L}' not in text:
        text = text.replace('\\usepackage{booktabs}',
                            '\\usepackage{booktabs}\n\\usepackage{ragged2e}\n'
                            '\\newcolumntype{L}[1]{>{\\RaggedRight\\arraybackslash}p{#1}}', 1)
        changed.append('L-col')

    # 3. CJK main/sans fonts (macOS first)
    if '\\setCJKmainfont' not in text:
        text = text.replace('\\begin{document}',
                            '\\setCJKmainfont{Songti SC}\n\\setCJKsansfont{Heiti SC}\n\n\\begin{document}', 1)
        changed.append('cjk-fonts')

    # 4. figure/table names + LTcapwidth + caption setup
    if '\\renewcommand{\\figurename}{图}' not in text:
        text = text.replace('\\begin{document}',
                            '\\renewcommand{\\figurename}{图}\n'
                            '\\renewcommand{\\tablename}{表}\n'
                            '\\setlength{\\LTcapwidth}{\\textwidth}\n'
                            '\\usepackage{caption}\n'
                            '\\captionsetup{singlelinecheck=false,labelfont=bf,labelsep=quad}\n'
                            '\\sloppy\n\n\\begin{document}', 1)
        changed.append('caption-names')
    else:
        # caption package may already be loaded by earlier patch; ensure single load
        if text.count('\\usepackage{caption}') > 1:
            # keep only the first
            first = text.find('\\usepackage{caption}')
            second = text.find('\\usepackage{caption}', first + 1)
            text = text[:second] + text[second + len('\\usepackage{caption}\n'):]
            changed.append('dedupe-caption')

    # 5. degree glyph ◦ → math \degree (text mode)
    # (handled in post-merge cleanup for body only)

    path.write_text(text, encoding='utf-8')
    print('preamble patches:', changed if changed else 'none (already applied)')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
