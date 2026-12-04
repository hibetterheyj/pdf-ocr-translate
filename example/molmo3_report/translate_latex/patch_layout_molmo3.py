#!/usr/bin/env python3
"""Molmo3 合并后的版面补丁链（幂等）。

完整重放从「merge 产物」到「可编译成品」之间的所有版面修复：
  R1  REBUILT 表（30/34a/34b/36/41/48）列数补 label 列 + L{} 标签列 + 包装字号；
  R2  表 30/48 表头长名 \\rotatebox{90}（表 30 表头列序按 PDF 实测：NYUv2/SUN RGB-D/…）；
  R3  caption 内未转义 % 补 \\；
  R4  表 41 表头缩短（误差↓/@N°×4 组）；
  R5  表 2/3/4/5 表头长名转 \\rotatebox{90}；
  R6  宽表（≥9 列）包装 footnotesize→scriptsize+1.8pt，≥8 列裸包装补 scriptsize；
  R7  裸 {\\begin{longtable} 包装补 scriptsize；
  R8  表 58b 列数 13→14；
  R9  删除与 caption 包冲突的 \\def\\LTcaptype{none}；
  R10 标题 \\section → 居中标题块；
  R11 Unicode 数学（∆⊙⊗πθ）文本模式包 $...$；
  R12 \\appendix 插入 + 附录首节中文化 + A.x 标题中文化；
  R13 \\figurename/\\tablename/\\contentsname 放 body（polyglossia 会重置导言区版本）；
  R14 \\degree 宏定义。

用法：python3 patch_layout_molmo3.py main_cn.tex
"""
import re
import sys
from pathlib import Path

def rotate(cells, skip=()):
    out = []
    for c in cells:
        c = c.strip().rstrip('\\').strip()
        if c in skip or '均值' in c or c in ('模型', '全部'):
            out.append(c)
        else:
            out.append(f'\\rotatebox{{90}}{{{c}}}')
    return ' & '.join(out) + ' \\\\'

def main() -> int:
    path = Path(sys.argv[1] if len(sys.argv) > 1 else 'main_cn.tex')
    data = path.read_text(encoding='utf-8')

    # R1
    for marker, want, w, lw in [('table 30', 23, 'tiny', '9em'), ('table 34a', 14, 'scriptsize', '13em'),
                                ('table 34b', 16, 'scriptsize', '13em'), ('table 36', 16, 'scriptsize', '13em'),
                                ('table 41', 17, 'scriptsize', '15em'), ('table 48', 22, 'tiny', '10em')]:
        i = data.find('% REBUILT: ' + marker)
        if i == -1: continue
        j = data.find('\\begin{longtable}', i)
        line_end = data.find('\n', j)
        newline = f'\\begin{{longtable}}[]{{@{{}}L{{{lw}}}' + 'l' * (want - 1) + '@{}}'
        data = data[:j] + newline + data[line_end:]
        line_no = data[:j].count('\n')
        ls = data.split('\n')
        k = line_no - 1
        while k >= 0 and not ls[k].strip(): k -= 1
        if ls[k].strip().startswith('{') and 'size' not in ls[k]:
            ls[k] = '{\\' + w + '\\setlength{\\tabcolsep}{1.8pt}'
            data = '\n'.join(ls)

    # R2a table 30 header (correct PDF-verified column order)
    old30 = '模型 & NYUv2 & SUN RGB-D & ScanNet++ & iBims-1 & ETH3D & 室内均值 & Argoverse & Waymo & DDAD & nuScenes & 驾驶均值 & Aria AEA & Aria & Ego-Exo4D (ego) & Ego-Exo4D (exo) & Ego \\& Exo 均值 & AgiBot & RH20T & FMB & 机器人均值 & MolmoSpaces (Sim.) & 全部 \\\\'
    if old30 in data:
        cells = ['模型', 'NYUv2', 'SUN RGB-D', 'ScanNet++', 'iBims-1', 'ETH3D', '室内均值', 'Argoverse', 'Waymo', 'DDAD', 'nuScenes', '驾驶均值', 'Aria AEA', 'Aria', 'Ego-Exo4D (ego)', 'Ego-Exo4D (exo)', 'Ego \\& Exo 均值', 'AgiBot', 'RH20T', 'FMB', '机器人均值', 'MolmoSpaces (Sim.)', '全部']
        data = data.replace(old30, rotate(cells), 1)
    # R2b table 48
    old48 = '模型 & 3DSRBench & ViewSpatial & VSI-Bench & MMSI-Bench & SITE & SPAR-Bench & MSMU-Bench & 空间均值 & Point-Bench & RefSpatial & RoboSpatial & Where2Place & ERQA & EmbSpatial & SAT & BLINK-Depth & OpenEQA & CV-Bench & PIO & VABench-P & 具身均值 \\\\'
    if old48 in data:
        cells = ['模型', '3DSRBench', 'ViewSpatial', 'VSI-Bench', 'MMSI-Bench', 'SITE', 'SPAR-Bench', 'MSMU-Bench', '空间均值', 'Point-Bench', 'RefSpatial', 'RoboSpatial', 'Where2Place', 'ERQA', 'EmbSpatial', 'SAT', 'BLINK-Depth', 'OpenEQA', 'CV-Bench', 'PIO', 'VABench-P', '具身均值']
        data = data.replace(old48, rotate(cells), 1)

    # R3
    lines = data.split('\n')
    for j, l in enumerate(lines):
        if l.startswith('\\caption{'):
            lines[j] = re.sub(r'(?<!\\)%', r'\\%', l)
    data = '\n'.join(lines)

    # R4
    data = data.replace('模型 & vFoV 误差 & AUC@1° & AUC@5° & AUC@10° & hFoV 误差 & AUC@1° & AUC@5° & AUC@10° & vFoV 误差 & AUC@1° & AUC@5° & AUC@10° & hFoV 误差 & AUC@1° & AUC@5° & AUC@10° \\\\',
                        '模型 & 误差↓ & @1° & @5° & @10° & 误差↓ & @1° & @5° & @10° & 误差↓ & @1° & @5° & @10° & 误差↓ & @1° & @5° & @10° \\\\', 1)

    # R5
    for old, cells in [
        ('模型 & MegaDepth err.$\\downarrow$ & S2D3D err.$\\downarrow$ & Depth-Eval $\\delta_{1.25}$ & NYUv2 $<11.25^{\\circ}$ & Normal-Eval $<11.25^{\\circ}$ & CrossPoint CPt & 2D MVP-Eval Loc. J$_{src}$ & 3D MVP-Eval Loc. J$_{src}$ \\\\',
         ['模型', 'MegaDepth err.$\\downarrow$', 'S2D3D err.$\\downarrow$', 'Depth-Eval $\\delta_{1.25}$', 'NYUv2 $<11.25^{\\circ}$', 'Normal-Eval $<11.25^{\\circ}$', 'CrossPoint CPt', '2D MVP-Eval Loc. J$_{src}$', '3D MVP-Eval Loc. J$_{src}$']),
        ('模型 & PixMo-Points2 F1 & SACo/Gold F1 & Distance-Eval $\\delta_{1.25}$ & RefDepth-Eval F1 & RefNormal-Eval $<11.25^{\\circ}$ & RefMVP-Eval Loc. J$_{src}$ & Omni3D AP$_{3D}$ & RefDet3D-Eval LET F1 \\\\',
         ['模型', 'PixMo-Points2 F1', 'SACo/Gold F1', 'Distance-Eval $\\delta_{1.25}$', 'RefDepth-Eval F1', 'RefNormal-Eval $<11.25^{\\circ}$', 'RefMVP-Eval Loc. J$_{src}$', 'Omni3D AP$_{3D}$', 'RefDet3D-Eval LET F1']),
        ('模型 & Affordance 3 bench. & DoPoints-Eval SUS & DoPoints-Eval Sspa & DoPoints-Eval Svec & General 12 bench. & Trajectory RMSE$\\downarrow$ & Planning 4 bench. & SPAR-Bench Acc. & 3DSRBench Acc. & Average 7 bench. \\\\',
         ['模型', 'Affordance 3 bench.', 'DoPoints-Eval SUS', 'DoPoints-Eval Sspa', 'DoPoints-Eval Svec', 'General 12 bench.', 'Trajectory RMSE$\\downarrow$', 'Planning 4 bench.', 'SPAR-Bench Acc.', '3DSRBench Acc.', 'Average 7 bench.']),
    ]:
        if old in data:
            data = data.replace(old, rotate(cells), 1)
    i5 = data.find('高层级任务结果')
    old5 = '& mIoU & pmF1 & mIoU & cgF1 & pmF1 & mIoU-pos \\\\'
    j5 = data.find(old5, i5) if i5 != -1 else -1
    if j5 != -1:
        new5 = '& \\rotatebox{90}{mIoU} & \\rotatebox{90}{pmF1} & \\rotatebox{90}{mIoU} & \\rotatebox{90}{cgF1} & \\rotatebox{90}{pmF1} & \\rotatebox{90}{mIoU-pos} \\\\'
        data = data[:j5] + new5 + data[j5+len(old5):]

    # R6+R7
    lines = data.split('\n')
    i2 = 0
    while i2 < len(lines):
        if '\\begin{longtable}' in lines[i2]:
            j2 = i2 + 1
            rowbuf = ''
            maxc = 0
            while j2 < len(lines) and '\\end{longtable}' not in lines[j2]:
                rowbuf += lines[j2]
                if '\\\\' in lines[j2]:
                    spans = re.findall(r'\\multicolumn\{(\d+)\}', rowbuf)
                    cells = len(re.findall(r'(?<!\\)&', rowbuf)) + 1 + sum(int(s)-1 for s in spans)
                    maxc = max(maxc, cells)
                    rowbuf = ''
                j2 += 1
            k = i2 - 1
            while k >= 0 and not lines[k].strip(): k -= 1
            wrapper = lines[k]
            if maxc >= 9 and 'footnotesize' in wrapper and '1.8' not in wrapper:
                lines[k] = wrapper.replace('\\footnotesize', '\\scriptsize').replace('{4pt}', '{1.8pt}')
            if maxc >= 8 and wrapper.strip() == '{\\footnotesize':
                lines[k] = '{\\scriptsize\\setlength{\\tabcolsep}{1.8pt}'
            i2 = j2
        i2 += 1
    data = '\n'.join(lines)
    data = data.replace('{\\begin{longtable}', '{\\scriptsize\\setlength{\\tabcolsep}{1.8pt}\n\\begin{longtable}')

    # R8
    data = data.replace('\\begin{longtable}[]{@{}L{11em}lllllllllllll@{}}\n\\caption{比较了以深度为输入',
                        '\\begin{longtable}[]{@{}L{11em}llllllllllllll@{}}\n\\caption{比较了以深度为输入', 1)
    # R9
    data = data.replace('{\\def\\LTcaptype{none} % do not increment counter\n', '{')
    # R10
    old_t = '\\section{Molmo3：在完全开放的视觉语言模型中统一视觉定位与 3D 理解}\\label{molmo3-unifying-visual-grounding-and-3d-understanding-in-a-fully-open-vision-language-model}'
    new_t = '\\begin{center}\n{\\LARGE Molmo3：在完全开放的视觉语言模型中统一视觉定位与 3D 理解\\par}\n\\end{center}'
    if old_t in data:
        data = data.replace(old_t, new_t, 1)

    # R11
    i = data.find('\\begin{document}')
    head, body = data[:i], data[i:]
    MAP = {'∆': r'\Delta', '⊙': r'\odot', '⊗': r'\otimes', 'π': r'\pi', 'θ': r'\theta'}
    def fix_line(line):
        parts = re.split(r'(\$[^$]*\$|\\\([^)]*\\\))', line)
        out = []
        for p in parts:
            if p.startswith('$') or p.startswith('\\('):
                out.append(p)
            else:
                for ch, rep in MAP.items():
                    if ch in p: p = p.replace(ch, f'${rep}$')
                out.append(p)
        return ''.join(out)
    lines = body.split('\n')
    for k, l in enumerate(lines):
        if any(ch in l for ch in '∆⊙⊗πθ'):
            lines[k] = fix_line(l)
    body = '\n'.join(lines)

    # R12
    old = '\\subsection{Appendix}\\label{appendix}\n\\section{Data Details}\\label{a-data-details}'
    if old in body:
        body = body.replace(old, '\\appendix\n\\section{数据细节}\\label{a-data-details}', 1)
    elif '\\appendix' not in body:
        m = re.search(r'\\subsection\{Appendix\}\\label\{appendix\}\n', body)
        if m:
            body = body[:m.end()] + '\\appendix\n' + body[m.end():]
    for old, new in [
        ('\\subsection{Point-Level Verification}\\label{a.1-point-level-verification}', '\\subsection{点级验证}\\label{a.1-point-level-verification}'),
        ('\\subsection{DepthPoints}\\label{a.2-depthpoints}', '\\subsection{深度点（DepthPoints）}\\label{a.2-depthpoints}'),
        ('\\subsection{NormPoints}\\label{a.3-normpoints}', '\\subsection{法线点（NormPoints）}\\label{a.3-normpoints}'),
        ('\\subsection{MultiViewPoints}\\label{a.4-multiviewpoints}', '\\subsection{多视角点（MultiViewPoints）}\\label{a.4-multiviewpoints}'),
        ('\\subsection{DoPoints}\\label{a.5-dopoints}', '\\subsection{方向点（DoPoints）}\\label{a.5-dopoints}'),
    ]:
        body = body.replace(old, new, 1)

    # R13
    if '\\renewcommand{\\figurename}{图}' not in body:
        body = body.replace('\\begin{document}\n', '\\begin{document}\n\\renewcommand{\\figurename}{图}\n\\renewcommand{\\tablename}{表}\n\\renewcommand{\\contentsname}{目录}\n', 1)
    head = head.replace('\\renewcommand{\\figurename}{图}\n\\renewcommand{\\tablename}{表}\n', '')
    # R14
    if '\\providecommand{\\degree}' not in head:
        head = head.replace('\\setCJKmainfont{Songti SC}', '\\providecommand{\\degree}{}\\renewcommand{\\degree}{\\ensuremath{^{\\circ}}}\n\\setCJKmainfont{Songti SC}', 1)

    path.write_text(head + body, encoding='utf-8')
    print('patch_layout_molmo3: applied')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
