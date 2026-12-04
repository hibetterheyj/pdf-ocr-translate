#!/usr/bin/env python3
"""Wrap inline images + prose figure captions into figure environments.

MinerU emitted all 29 images as bare \\pandocbounded{\\includegraphics}
paragraphs, with captions as separate "Figure N ..." prose paragraphs
following (occasionally preceding) the image. This pass:

  * pairs each image stub with its nearest "Figure N" caption paragraph
    (within 5 paragraphs), image first;
  * wraps the pair in a \\begin{figure}[htbp] ... \\caption{...} block;
  * deletes the prose caption paragraph;
  * leaves unpaired images (qualitative-example grids in Appendix H) as-is.

Idempotent: skips images already inside a figure environment.
"""
import re
import sys
from pathlib import Path

IMG = re.compile(r'^\\pandocbounded\{\\includegraphics\[[^\]]*\]\{images/([0-9a-f]+\.(?:jpg|png|jpeg))\}\}$', re.M)
CAPTION = re.compile(r'^Figure (\d+) (.+?)(?=^\S|\Z)', re.M | re.S)

def paragraphs(lines):
    """Yield (start_line, end_line) spans of blank-line-delimited paragraphs."""
    spans = []
    i = 0
    while i < len(lines):
        if not lines[i].strip():
            i += 1
            continue
        s = i
        while i < len(lines) and lines[i].strip():
            i += 1
        spans.append((s, i))
    return spans

def main() -> int:
    path = Path(sys.argv[1] if len(sys.argv) > 1 else 'main.tex')
    text = path.read_text(encoding='utf-8')
    if '\\begin{figure}' in text:
        print('figures already wrapped — skipping')
        return 0
    lines = text.split('\n')
    paras = paragraphs(lines)
    para_texts = ['\n'.join(lines[s:e]) for s, e in paras]

    used_caps = set()
    edits = []  # (para_idx, action, payload)
    n_wrapped = 0

    for pi, ptext in enumerate(para_texts):
        m = IMG.match(ptext)
        if not m:
            continue
        img_line = ptext
        # find nearest unused Figure caption paragraph within ±6 paragraphs
        cap_idx = None
        for d in (1, 2, -1, 3, -2, 4, -3, 5, -4, 6, -5):
            j = pi + d
            if 0 <= j < len(paras) and j not in used_caps:
                cm = re.match(r'^Figure (\d+) ', para_texts[j])
                if cm:
                    cap_idx = j
                    break
        if cap_idx is None:
            continue
        used_caps.add(cap_idx)
        cap_text = para_texts[cap_idx]
        cm = re.match(r'^Figure (\d+) (.*)$', cap_text, re.S)
        num, body = cm.group(1), cm.group(2).strip().replace('\n', ' ')
        fig = ('\\begin{figure}[htbp]\n' + img_line + '\n'
               + f'\\caption{{{body}}}\n'
               + f'\\label{{fig:{num}}}\n'
               + '\\end{figure}')
        edits.append((pi, 'replace', fig))
        edits.append((cap_idx, 'delete', None))
        n_wrapped += 1

    # apply edits: mark paragraphs
    replace_map = {idx: payload for idx, action, payload in edits if action == 'replace'}
    delete_set = {idx for idx, action, _ in edits if action == 'delete'}
    out = []
    for idx, (s, e) in enumerate(paras):
        if idx in delete_set:
            continue
        if idx in replace_map:
            out.append(replace_map[idx])
        else:
            out.append('\n'.join(lines[s:e]))
    path.write_text('\n\n'.join(out) + '\n', encoding='utf-8')
    print(f'figures wrapped: {n_wrapped}')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
