#!/usr/bin/env python3
"""Rebuild the four raw-dumped tables (34, 36, 41, 48) as longtables.

MinerU emitted these tables as loose lines of text (no \begin{longtable},
no & separators, garbled or missing column headers). The row data is
recoverable from the source PDF via word-position clustering: each data
row is one y-band, columns are x-cuts derived from the numeric cell
centers of the data rows.

The OCR's raw line dumps are deleted and replaced by the reconstructed
longtable blocks. Idempotent: once the file carries `% REBUILT: table N`
markers, the pass skips.
"""
import re
import sys
from pathlib import Path

import fitz

PDF = "../AllenAI2026Molmo3.pdf"

# ---- row extraction helpers ----------------------------------------------

def rows_in_band(page, y0, y1, bucket=4.0):
    rows = {}
    for w in page.get_text('words'):
        if y0 <= w[1] < y1:
            rows.setdefault(round(w[1] / bucket) * bucket, []).append(w)
    return [(k, sorted(ws, key=lambda w: w[0])) for k, ws in sorted(rows.items())]

def split_cells(words, cuts):
    cells = [[] for _ in range(len(cuts) - 1)]
    for w in words:
        cx = (w[0] + w[2]) / 2
        for i in range(len(cuts) - 1):
            if cuts[i] <= cx < cuts[i + 1]:
                cells[i].append(w[4])
                break
    return [' '.join(c) for c in cells]

def numeric_cuts(page, y0, y1, ncols, xleft, xright=560, gap=8.0):
    xs = []
    for w in page.get_text('words'):
        if y0 <= w[1] < y1 and re.fullmatch(r'-?\d+(\.\d+)?', w[4]) and xleft <= (w[0]+w[2])/2 <= xright:
            xs.append((w[0] + w[2]) / 2)
    xs.sort()
    clusters = []
    for x in xs:
        if clusters and x - clusters[-1][-1] < gap:
            clusters[-1].append(x)
        else:
            clusters.append([x])
    centers = [sum(c)/len(c) for c in clusters]
    assert len(centers) == ncols, f'want {ncols} numeric columns, got {len(centers)}: {centers}'
    # label column: [0, boundary) where boundary sits between the model-name
    # column's right edge and the first numeric column's center.
    label_edge = xleft - 15.0
    cuts = [0.0, (label_edge + centers[0]) / 2]
    for i in range(1, len(centers)):
        cuts.append((centers[i-1] + centers[i]) / 2)
    cuts.append(xright + 40)
    return cuts

def esc(s: str) -> str:
    if not s:
        return ''
    s = s.replace('&', r'\&').replace('%', r'\%').replace('_', r'\_')
    s = s.replace('#', r'\#')
    s = s.replace('<', r'$<$')
    s = s.replace('–', '--')
    return s

def fmt_longtable(header_rows, body_rows, ncols, marker):
    """header_rows: list of cell lists; body_rows: (label, cells|None)."""
    colspec = 'l' * ncols
    lines = [marker,
             '{\\def\\LTcaptype{none} % do not increment counter',
             f'\\begin{{longtable}}[]{{@{{}}{colspec}@{{}}}}',
             '\\toprule\\noalign{}', '\\endhead', '\\bottomrule\\noalign{}', '\\endlastfoot', '\\hline']
    for hr in header_rows:
        hr = list(hr) + [''] * (ncols + 1 - len(hr))
        lines.append(' & '.join(esc(c) for c in hr) + ' \\\\')
        lines.append('\\hline')
    for label, rest in body_rows:
        if rest is None:  # group label row
            lines.append(esc(label) + ' & ' * ncols + '\\\\')
        else:
            row = [label] + list(rest)
            row = row + [''] * (ncols + 1 - len(row))
            lines.append(' & '.join(esc(c) for c in row) + ' \\\\')
        lines.append('\\hline')
    lines += ['\\end{longtable}', '}']
    return '\n'.join(lines)

def read_body(page, y0, y1, cuts, skip_ys=()):
    """Body rows in a band; group rows (label only) become (label, None).

    A row with no label but numeric cells is a wrapped continuation of the
    previous row (long model names spill to a second line): its cells are
    merged into the previous row's, filling empty slots only.
    """
    out = []
    for y, ws in rows_in_band(page, y0, y1):
        if any(abs(y - sy) < 3 for sy in skip_ys):
            continue
        cells = split_cells(ws, cuts)
        label, rest = cells[0], cells[1:]
        if not label and any(rest) and out:
            prev_label, prev_rest = out[-1]
            if prev_rest is not None:
                merged = list(prev_rest)
                for i, c in enumerate(rest):
                    if c and (i >= len(merged) or not merged[i]):
                        if i < len(merged):
                            merged[i] = c
                out[-1] = (prev_label, merged)
                continue
        if label and all(not c for c in rest):
            out.append((label, None))
        elif label or any(rest):
            out.append((label, rest))
    return out

# ---- table specs -----------------------------------------------------------

def table34(doc):
    page = doc[58]  # printed p59
    # (a): 14 numeric cols, data y 120-368 (header rows at 76/84/96 handled manually)
    cuts_a = numeric_cuts(page, 120, 368, 13, xleft=205)
    hdr_a = [
        ['Model', 'Med↓', 'Mean↓', '<11.25', '<22.5', '<30', 'CRR↑', 'FRR↓',
         'Med↓', 'Mean↓', '<11.25', '<22.5', '<30', 'FRR↓'],
    ]
    pre_a = '(a) Surface-normal pointing. Points total / Points answerable.'
    body_a = read_body(page, 110, 368, cuts_a, skip_ys=(96,))  # skip the word-level header line
    # (b): 15 numeric cols
    cuts_b = numeric_cuts(page, 410, 645, 15, xleft=190)
    hdr_b = [
        ['Model', 'Med↓', 'Mean↓', '<11.25', '<22.5', '<30',
         'Med↓', 'Mean↓', '<11.25', '<22.5', '<30',
         'Med↓', 'Mean↓', '<11.25', '<22.5', '<30'],
    ]
    pre_b = '(b) Standard benchmarks. NYUv2 (test) / iBims-1 / OASIS (val).'
    body_b = read_body(page, 404, 645, cuts_b, skip_ys=(376, 384, 396))
    t_a = fmt_longtable(hdr_a, body_a, 13, '% REBUILT: table 34a')
    t_b = fmt_longtable(hdr_b, body_b, 15, '% REBUILT: table 34b')
    return pre_a, t_a, pre_b, t_b

def table36(doc):
    page = doc[61]  # printed p62
    cuts = numeric_cuts(page, 96, 372, 15, xleft=195)
    hdr = [
        ['Model', 'All', 'FG', 'CPt', 'Vis', 'CJ', 'AJ', 'AJsrc', 'LJ', 'LJsrc',
         'AJ', 'AJsrc', 'LJ', 'LJsrc', '@2%', '@5%'],
    ]
    pre = ('CrossPoint / 2D MVP-Eval / 3D MVP-Eval / 2D MVP-Eval PCK '
           '(column groups, see caption).')
    body = read_body(page, 96, 372, cuts, skip_ys=(68, 80))
    t = fmt_longtable(hdr, body, 15, '% REBUILT: table 36')
    return pre, t

def table41(doc):
    page = doc[68]  # printed p69
    cuts = numeric_cuts(page, 116, 360, 16, xleft=207)
    hdr = [
        ['Model', 'vFoV Err.', 'AUC@1°', 'AUC@5°', 'AUC@10°', 'hFoV Err.', 'AUC@1°', 'AUC@5°', 'AUC@10°',
         'vFoV Err.', 'AUC@1°', 'AUC@5°', 'AUC@10°', 'hFoV Err.', 'AUC@1°', 'AUC@5°', 'AUC@10°'],
    ]
    pre = 'MegaDepth (Li and Snavely, 2018) / Stanford2D3D (Armeni et al., 2017).'
    body = read_body(page, 116, 360, cuts, skip_ys=(68, 80, 88, 92, 100))
    t = fmt_longtable(hdr, body, 16, '% REBUILT: table 41')
    return pre, t

def table48(doc):
    page = doc[75]  # printed p76
    cuts = numeric_cuts(page, 180, 366, 21, xleft=170)
    hdr = [
        ['Model', '3DSRBench', 'ViewSpatial', 'VSI-Bench', 'MMSI-Bench', 'SITE', 'SPAR-Bench', 'MSMU-Bench', 'Spatial avg.',
         'Point-Bench', 'RefSpatial', 'RoboSpatial', 'Where2Place', 'ERQA', 'EmbSpatial', 'SAT', 'BLINK-Depth',
         'OpenEQA', 'CV-Bench', 'PIO', 'VABench-P', 'Embodied avg.'],
    ]
    pre = 'Spatial benchmarks / embodied benchmarks (column groups, see caption).'
    body = read_body(page, 176, 366, cuts, skip_ys=(164, 172))
    t = fmt_longtable(hdr, body, 21, '% REBUILT: table 48')
    return pre, t

# ---- splice into the tex ---------------------------------------------------

def replace_region(text, start_pat, end_pat, replacement, key):
    """Replace [start_pat .. end_pat) with replacement; anchor on regex."""
    m = re.search(start_pat, text, re.M)
    if not m:
        print(f'  WARN: start anchor not found for {key}')
        return text, False
    e = re.search(end_pat, text[m.end():], re.M)
    if not e:
        print(f'  WARN: end anchor not found for {key}')
        return text, False
    s0, e0 = m.start(), m.end() + e.start()
    return text[:s0] + replacement + '\n\n' + text[e0:], True

def main() -> int:
    tex_path = Path(sys.argv[1] if len(sys.argv) > 1 else 'main.tex')
    text = tex_path.read_text(encoding='utf-8')
    if '% REBUILT: table 34a' in text:
        print('already rebuilt — skipping')
        return 0
    doc = fitz.open(PDF)
    n = 0

    # Table 34: raw region = from 'Table 34 Surface normal pointing' caption paragraph
    # through the line before "Metrics and baselines." paragraph in D.2.
    pre_a, t34a, pre_b, t34b = table34(doc)
    repl = ('Table 34 Surface normal pointing, full results. Med/Mean: angular error in\n'
            'degrees; \\textless11.25/\\textless22.5/\\textless30: share of points within that\n'
            'error. (a) Molmo3-Normal-Eval, averaged over sources: all 1,503 points, where\n'
            'refusing a no-surface point scores 0$\\degree$ and any normal 180$\\degree$, and\n'
            'the 1,427 answerable points; CRR/FRR: share of no-surface/answerable points\n'
            'refused. (b) Standard benchmarks on stratified points. A refusal or unparsed\n'
            'answer on an answerable point counts as 180$\\degree$. Best VLM in each column\n'
            'in bold.\n\n' + pre_a + '\n\n' + t34a + '\n\n' + pre_b + '\n\n' + t34b + '\n')
    text, ok = replace_region(
        text,
        r'^Table 34 Surface normal pointing, full results\.',
        r'Metrics and baselines\. We report the median and mean angular',
        repl, 'table34')
    n += ok

    # Table 36: from caption 'Table 36 Multi-view pointing.' through the garbled
    # header/rows up to '\subsection{1,963 3D rows.}' (a bogus heading to drop too)
    pre, t36 = table36(doc)
    repl = ('Table 36 Multi-view pointing. CrossPoint: accuracy overall (All) and on\n'
            'fine-grained grounding (FG), correspondence pointing (CPt), visibility\n'
            '(Vis) and correspondence judgment (CJ); baselines use its JSON prompt.\n'
            'MVP-Eval: AJ is average Jaccard and LJ is Localized J (0 = chance),\n'
            'averaged over thresholds of 2, 5 and 10\\% of the image diagonal and\n'
            'pooled over views, or averaged per source (src); in 3D a visible view\n'
            'also needs its range within 1.25$\\times$. PCK: visible views located\n'
            'within 2\\% or 5\\% of the diagonal. Best vision-language model in each\n'
            'column in bold.\n\n' + pre + '\n\n' + t36 + '\n\n')
    text, ok = replace_region(
        text,
        r'^Table 36 Multi-view pointing\.',
        r'\\subsection\{1,963 3D rows\.\}\\label\{d-rows\.\}',
        repl + 'CrossPoint. CrossPoint asks the same correspondence question', 'table36') if False else \
        replace_region_keep(text, r'^Table 36 Multi-view pointing\.', r'^CrossPoint\. CrossPoint asks', repl, 'table36')
    n += ok

    # Table 41: from 'Table 41 Camera intrinsics.' caption through the D.6 heading start
    pre, t41 = table41(doc)
    repl = ('Table 41 Camera intrinsics. Single-image field-of-view estimation on the\n'
            'MegaDepth (2,000 images) and Stanford2D3D (2,415 images) test sets. Err.\n'
            'is the median absolute error of the vertical (vFoV) or horizontal (hFoV)\n'
            'field of view in degrees; AUC is the area under the recall curve of that\n'
            'error up to 1$\\degree$, 5$\\degree$ and 10$\\degree$ ($\\times$100). API models use high\n'
            'reasoning effort; open-weight models are shown without thinking unless\n'
            'marked (think). Bold: best result excluding specialists.\n\n'
            + pre + '\n\n' + t41 + '\n\n')
    text, ok = replace_region(
        text,
        r'^Table 41 Camera intrinsics\.',
        r'Results\. Table 40 gives every model on each ladder tier',
        repl + 'Results. Table 40 gives every model on each ladder tier', 'table41')
    n += ok

    # Table 48: from 'Table 48 Spatial and embodied' caption through D.10 heading
    pre, t48 = table48(doc)
    repl = ('Table 48 Spatial and embodied reasoning results (\\%, higher is better).\n'
            'Spatial avg. and Embodied avg. are the unweighted means of the seven\n'
            'spatial and twelve embodied benchmarks; metrics are defined in Sections\n'
            'D.10 and D.11. API models use high reasoning effort; open-weight models\n'
            'are shown without thinking unless marked (think). Bold and underline:\n'
            'best and second-best result excluding API models.\n\n'
            + pre + '\n\n' + t48 + '\n\n')
    text, ok = replace_region(
        text,
        r'^Table 48 Spatial and embodied reasoning',
        r'\\subsection\{D\.10 Spatial Reasoning\}',
        repl, 'table48')
    n += ok

    # Table 30: raw region = caption paragraph + raw rows, from 'Table 30 Depth-Eval'
    # to the D.1 prose continuation ('2017), driving (Wilson ...').
    t30 = table30(doc)
    m30s = re.search(r'^Table 30 Depth-Eval \(Point to Depth\)\.', text, re.M)
    if m30s:
        e30 = re.search(r'^2017\), driving \(Wilson et al\.', text[m30s.end():], re.M)
        if e30:
            s0 = m30s.start()
            e0 = m30s.end() + e30.start()
            cap30 = (
                "Table 30 Depth-Eval (Point to Depth). The distance from the camera of 10\n"
                "given points per image, $\\delta_{1.25}$ (share of points within\n"
                "1.25$\\times$ of the ground-truth distance, averaged per image, $\\times$100), on each\n"
                "dataset. Avg.: the mean over the domain's datasets; All: the mean over\n"
                "all 17 datasets. Sim.: Simulation. $\\dagger$: never used for depth training.\n"
                "Specialists are given the same points; MoGe uses its own predicted field\n"
                "of view, and DepthLM is scored on the points it answers (it skips up to\n"
                "2\\% near the image border). MoGe's training data includes Argoverse 2,\n"
                "Waymo and ScanNet++, and DepthLM's includes these three and nuScenes.\n"
                "API models use high reasoning effort; open-weight models are shown\n"
                "without thinking unless marked (think). Bold: best result excluding\n"
                "specialists.\n\n" + t30 + "\n\n")
            text = text[:s0] + cap30 + text[e0:]
            n += 1
            print('  rebuilt table 30')

    # drop the bogus '1,963 3D rows.' subsection heading (caption fragment)
    text = re.sub(r'\\subsection\{1,963 3D rows\.\}\\label\{d-rows\.\}\n*', '', text)

    tex_path.write_text(text, encoding='utf-8')
    print(f'rebuilt {n}/4 raw tables')
    return 0

def replace_region_keep(text, start_pat, end_pat, replacement, key):
    """Like replace_region but the end anchor content is preserved (not consumed)."""
    m = re.search(start_pat, text, re.M)
    if not m:
        print(f'  WARN: start anchor not found for {key}')
        return text, False
    e = re.search(end_pat, text[m.end():], re.M)
    if not e:
        print(f'  WARN: end anchor not found for {key}')
        return text, False
    s0 = m.start()
    e0 = m.end() + e.start()
    return text[:s0] + replacement + '\n' + text[e0:], True


# --- Table 30 (added after the first four: found at split time) --------------

def table30(doc):
    page = doc[54]  # printed p55
    cuts = numeric_cuts(page, 144, 346, 22, xleft=178)
    hdr = [['Model'] + [f'c{i}' for i in range(1, 23)]]
    # real header is a 3-level rotated structure; emit a compact single-row header
    hdr = [['Model', 'NYUv2', 'SUN RGB-D', 'ScanNet++', 'iBims-1', 'ETH3D', 'Indoor Avg.',
            'Argoverse', 'Waymo', 'DDAD', 'nuScenes', 'Driving Avg.',
            'Aria AEA', 'Aria', 'Ego-Exo4D (ego)', 'Ego-Exo4D (exo)', 'Ego & Exo Avg.',
            'AgiBot', 'RH20T', 'FMB', 'Robot Avg.', 'MolmoSpaces (Sim.)', 'All']]
    body = read_body(page, 140, 346, cuts, skip_ys=(68, 80, 88, 92, 96, 100, 104, 108, 112, 116, 120, 124, 136))
    t = fmt_longtable(hdr, body, 22, '% REBUILT: table 30')
    return t


if __name__ == '__main__':
    raise SystemExit(main())
