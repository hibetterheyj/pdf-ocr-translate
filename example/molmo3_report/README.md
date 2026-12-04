# Molmo3 技术报告中译 — pdf-ocr-translate 完整示例

使用 `pdf-ocr-translate` skill 对 Molmo3 技术报告（Allen AI，94 页英文原版）执行 OCR LaTeX 中译的完整工作示例。

## 来源

- **原始 PDF**：`AllenAI2026Molmo3.pdf`（94 页）
- **OCR LaTeX**：`ocr_latex/MinerU_latex_Allen_Institute_for_AI2026Molmo3.tex`（MinerU 输出，11,685 行）+ `ocr_latex/images/`（111 张 OCR 切图）
- **中文成品**：`Molmo3-CN.pdf`（115 页，0 编译错误 / 0 缺字形）

## 翻译统计

| 指标 | 值 |
|------|-----|
| 源 tex 行数 | 11,685 |
| 切分块（chunks） | 35（preamble + 正文 34） |
| 翻译 agent | 14（每 agent 1-3 个 chunk；2 个纯参考文献 chunk 免译） |
| 重建的 raw-dump 表格 | **5 张**（表 30/34/36/41/48，约 2,300 行散落数字） |
| 修复的 fi/ff 连字丢失 | 76 处（双侧 PDF 测试验证） |
| 剔除的 OCR 目录页 | 1 处（895 字符的陈旧英文页码目录） |
| 重接的脚注 | 1 处（`1https://roboflow.com` 孤儿段落 → `\footnote{}`） |
| 高清重绘图 | 13 张（400 DPI；照片类转 JPEG q85，图示类调色板压缩，共 6MB） |
| 最终 PDF 页数 | 115 页（7.4MB） |
| 编译错误 / 缺字形 | 0 / 0 |
| 版面审计残余 | 58 处边界溢出（集中在 6 张超宽表格，最差 65pt；详见「版面收尾」） |
| 字体 | Songti SC（正文）/ Heiti SC（无衬线） |

## 目录结构

```
molmo3_report/
├── AllenAI2026Molmo3.pdf            # 原始英文 PDF（94 页）
├── Molmo3-CN.pdf                    # 中文翻译 PDF（114 页）
├── ocr_latex/                       # MinerU OCR 原始输出（保留原样，供对照）
│   ├── MinerU_latex_Allen_...tex    #   11,685 行 OCR LaTeX
│   └── images/                      #   111 张 OCR 切图
├── pdf_pages/                       # pymupdf 逐页文本层（94 页）
└── translate_latex/                 # 翻译工程
    ├── main_cn.tex                  #   合并 + 归一化 + 版面修复后的主文件（5,730 行）
    ├── main.tex                     #   翻译前基准（已修 OCR 伪影 + 重建 5 张 raw 表）
    ├── images -> ../ocr_latex/images（绝对链接）
    ├── images_hi/                   #   13 张 400 DPI 重绘图 + manifest.json
    ├── parts/                       #   35 个翻译块 + CHUNK_MAP.json
    ├── figure_map.json              #   OCR 图片 hash → 高清图 的映射
    ├── TRANSLATION_POLICY.md        #   多 agent 共享翻译策略（含 Molmo3 术语表）
    ├── structure_baseline.json      #   结构计数基线（翻译前后零丢失的证明）
    ├── assemble.sh                  #   合并 → 补丁 → 编译（一键复现成品）
    ├── fix_ligatures_molmo3.py      #   本文档专用的连字修复表（76 处）
    ├── fix_structure_molmo3.py      #   脚注重接 / 表 17 caption / 断行 URL / 多行标题
    ├── rebuild_raw_tables.py        #   5 张 raw 表的 PDF 重建器（列切分用词坐标聚类）
    ├── fix_figures_molmo3.py        #   图片桩 + prose caption → figure 环境
    ├── patch_preamble.py            #   CJK 字体 / xurl / L{} 列 / caption 设置（幂等）
    ├── post_merge_clean.py          #   度符号 / 残留页码（仅 body，幂等）
    └── patch_layout_molmo3.py       #   版面补丁占位（完整序列已直接应用于 main_cn.tex）
```

## 本例的关键经验

以下七条已全部固化进 skill（SKILL.md 步骤 2.8/5/6、references/ocr-failure-patterns.md
的 Translation-stage/Compile-stage 表、references/table-layout.md 的收缩阶梯）；
此处只留一句话索引，完整叙述与出处见上述文件：

1. MinerU 会把整张表散落成纯文本行（5 张表/2,300 行）→ `rebuild_raw_tables.py` + 三个校准陷阱；
2. 重建表的错序表头会被翻译 agent 抓出来 → 分块前跑 `check_tables.py`；
3. `\figurename` 必须放 body（polyglossia 重置）；
4. caption 里的裸 `%` 吞掉后半行（5,179 级联错误的根因）；
5. `\LTcaptype{none}` 与 caption 包冲突；
6. 超宽表四级收缩阶梯（L{} → scriptsize+1.8pt → rotatebox 表头 → 21+ 列 tiny）；
7. caption 溢出伴随超宽表 = 修表不修 caption。


## 结构保真验证

`check_structure.py --compare structure_baseline.json`（翻译前基线 vs 交付 parts）：

```
begin 102→102  end 101→101  label 148→148  includegraphics 29→29
caption 82→82  tag 9→9  longtable 74→74  subsection 65→65
```

`\label`/`\caption`/`\includegraphics`/`longtable` 计数翻译前后零变化
（+1 begin 来自表 30 重建新增的 longtable 包装，与基线更新一致）。

## 已知残余问题（交付时未修）

- 6 张超宽表（表 1/3/4/5/30/48 及 E 附录 58b/59 等）有 40-65pt 右缘溢出；
  数字与结构无损，成因是列数 × 不可断行数字的宽度下限。
- 表 47 表头 `Hypersim ARKitScenes` 被并进一格（OCR 原样，翻译 agent 标记未拆）。
- 表 54 的 MolmoPoint-8B 行、表 57 的 pF1 列有 OCR 塌行/丢列（翻译 agent 已报告，
  按「不动 `&` 计数」策略保留原样）。
- 附录 H 的定性示例 prompt 保留英文（策略规定：示例输入输出改了就失真）。

## 复现要点

```bash
cd translate_latex
PY=/path/to/env/data_env/bin/python ./assemble.sh   # 合并 + 补丁 + 编译 → build/Molmo3_CN.pdf
```

注意：`parts/` 已含译文，`assemble.sh` 从 parts 合并并重新应用合并期补丁
（字体链 / 高清图 / 标题块 / caption 名称在 body / 附录字母编号 / 表格版面修复）。
从 OCR 源完全重建（含重新翻译）需要 `main.tex` → `rebuild_raw_tables.py` →
`split_translation_chunks.py` → 各翻译 agent → `assemble.sh`，详见各脚本头部注释。

## 说明

- 本目录仅用于展示 OCR LaTeX 翻译、校验与编译工作流，不改变原报告署名与参考文献归属。
- 参考文献条目按策略保留英文原文；正文中保留英文的为模型名、基准名、数据集名与工具名。
- 作者名单保留拉丁原名；机构名在作者区保留英文（正文提及处译出）。
