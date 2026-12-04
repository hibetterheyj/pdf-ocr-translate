#!/usr/bin/env bash
# Molmo3 中文版一键复现：合并 → 补丁 → 归一化 → 编译（3 遍）
# 前置：parts/ 已含译文（本目录交付状态即含译文，可直接跑）。
set -euo pipefail
cd "$(dirname "$0")"
PY=${PY:-/Users/he/Documents/cn_data_pipeline/env/data_env/bin/python}
SKILL=/Users/he/Documents/cn_data_pipeline/.github/skills/pdf-ocr-translate/skill/pdf-ocr-translate

$PY $SKILL/scripts/merge_translation_chunks.py parts/ --output main_cn.tex --dedupe-headings
# figure swap: OCR hash → images_hi (photo figs are .jpg, diagram figs .png)
$PY - << 'PYEOF'
import json
data = open('main_cn.tex', encoding='utf-8').read()
fmap = json.load(open('figure_map.json'))
photo = {'fig05','fig06','fig07','fig09','fig11','fig12','fig13'}
for h, fig in fmap.items():
    ext = 'jpg' if fig in photo else 'png'
    data = data.replace(f'{{images/{h}}}', f'{{images_hi/{fig}.{ext}}}')
open('main_cn.tex','w',encoding='utf-8').write(data)
print('figures swapped')
PYEOF
# font chain: Songti SC first (macOS); original 4-level chain asks TeX to LOAD
# missing SimSun/FangSong via file lookup and dies on machines without them
$PY - << 'PYEOF'
import re
data = open('main_cn.tex', encoding='utf-8').read()
m = re.search(r'\\IfFontExistsTF\{Source Han Serif CN\}.*?\n(?:\}+\n)+', data, re.S)
if m and '\\IfFontExistsTF{Songti SC}' not in data:
    good = ("\\IfFontExistsTF{Songti SC}\n"
            "{\\newfontfamily\\chinesefont{Songti SC}}\n"
            "{\\IfFontExistsTF{Source Han Serif CN}\n"
            "  {\\newfontfamily\\chinesefont{Source Han Serif CN}}\n"
            "  {\\newfontfamily\\chinesefont{Arial Unicode MS}}\n"
            "}\n")
    data = data[:m.start()] + good + data[m.end():]
    open('main_cn.tex','w',encoding='utf-8').write(data)
    print('font chain fixed')
else:
    print('font chain already OK')
PYEOF
$PY patch_preamble.py main_cn.tex
$PY post_merge_clean.py main_cn.tex
$PY patch_layout_molmo3.py main_cn.tex
$PY $SKILL/scripts/normalize_heading_levels.py main_cn.tex --write
xelatex -interaction=nonstopmode main_cn.tex > /dev/null
xelatex -interaction=nonstopmode main_cn.tex > /dev/null
xelatex -interaction=nonstopmode main_cn.tex > /dev/null
mkdir -p build
cp main_cn.pdf build/Molmo3_CN.pdf
echo "OK: build/Molmo3_CN.pdf ($(pdfinfo build/Molmo3_CN.pdf 2>/dev/null | grep Pages || echo check pages))"
