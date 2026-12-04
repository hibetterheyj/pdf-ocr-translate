# pdf-ocr-translate

一个面向论文与技术文档场景的 OCR LaTeX 翻译工程。核心目标是把 MinerU 等 OCR 工具产出的
LaTeX 工程，结合原始 PDF 做交叉校验与结构化修复，经多 agent 并行翻译后，整理为可直接
XeLaTeX 编译的高质量中文 PDF。

目录下同时提供**可复用的 skill**（`skill/pdf-ocr-translate/`）与**七个完整示例**（`example/`），
示例保留从 OCR 原始输出到最终中文 PDF 的全部中间产物，可用于对照、复现与回归。

## 目录结构

```text
pdf-ocr-translate/
├── skill/pdf-ocr-translate/
│   ├── SKILL.md                    # 工作流（压缩为 8 步主流程 + 脚本/参考/示例三张速查表）
│   ├── scripts/                    # 22 个脚本：切分 / 清理 / 恢复 / 结构修复 / 校验 / 编译
│   ├── references/                 # 6 份参考：术语表、编排、失败模式、翻译策略、版式、字体
│   └── assets/                     # 导言区补丁、字体链、标题层级示例、starter template
├── glossary-mining/                # 术语表（references/glossary.md）的原始挖掘记录，供回查
│                                   #   五份 md，逐条带 file:line 证据，末尾各有一节
│                                   #   `## 裁定`（原先的提问清单已结案）；不在 skill 包内
├── example/
│   ├── kimi_k3_report/             # Kimi K3 技术报告
│   ├── deepseek_v4_report/         # DeepSeek V4 技术报告
│   ├── spatiotemporal_composability_report/
│   ├── mai_thinking_1_report/      # 微软 MAI-Thinking-1（最大规模：7495 行 / 109 页）
│   ├── deepseek_v4_1_flash_report/ # DeepSeek-V4.1-Flash（脚本最全，推荐先读）
│   ├── mimo_v2_6_report/           # MiMo-V2.6（两版 OCR 交叉验证 + 表格/脚注结构修复）
│   └── molmo3_report/              # Molmo3（多模态 VLM 报告：5 张整表散落成纯文本行的重建）
│       ├── <原名>.pdf
│       ├── <原名>_CN.pdf           # 中文成品
│       ├── README.md               #   本例统计与经验教训
│       ├── ocr_latex/              #   OCR 原始输出（保留原样）
│       ├── pdf_pages/              #   pymupdf 逐页文本层（交叉校验的权威参考）
│       └── translate_latex/        #   翻译工程
│           ├── main_cn.tex         #     合并 + 标题规范化后的主文件
│           ├── parts/              #     分块译文 + CHUNK_MAP.json
│           ├── images_hi/          #     从源 PDF 高 DPI 重绘的图
│           ├── TRANSLATION_POLICY.md
│           ├── assemble.sh         #     合并 → 归一化 → 编译，一键复现成品
│           ├── build_source.sh     #     从 OCR 输出重建 main.tex（翻译后勿用）
│           └── *.py                #     本例流水线脚本（其通用版本见 skill/scripts/）
├── README.md
└── .gitignore
```

每个示例目录自带 README，记录该案例的翻译统计、关键发现与复现要点。

## 工作流概览

1. **环境检查** — XeLaTeX + CJK 字体 + 带 pymupdf 的 Python 环境
2. **初始化工作区** — 建 `parts/`、`images_hi/`，抽取 PDF 逐页文本层
3. **两版 OCR 交叉验证**（若存在）— 逐张表格比对 pipeline 版与 VLM 版，各取所长拼成基准；
   哪版更好并无定论：DeepSeek-V4.1-Flash 两版相似度 98.9% 可互换，MiMo-V2.6 只有 87.8%
   且各有各的坏法
4. **清洗 OCR 噪声** — 转义符、Unicode 数学字符、控制字符、数学转写垃圾
5. **恢复丢失的数学字形** — MinerU 无法映射数学字体时会把变量写成 U+FFFD；改读 PDF 的
   span 级字体名即可取回，并逐条给出上下文供人工核对
6. **结构类修复** — 脚注被拆成「正文黏着的数字 + 页底孤立段落」、表注退化成正文段落、
   图内文字泄漏成正文、连字（ff/fi）丢字母，以及整张表散落成纯文本行（用词坐标从
   源 PDF 重建）；这些都编译通过，只能靠专门的一遍来找
7. **切分翻译块** — 按标题边界切分，剔除页码残行，产出 `CHUNK_MAP.json`
8. **多 subagent 并行翻译** — 每块一个 agent，共享翻译策略，对照 PDF 交叉校验
9. **合并与标题规范化** — 丢弃手写目录、注入 `\tableofcontents`、恢复标题层级、
   修附录与参考文献结构
10. **表格适配与版面审计** — 让过宽表格铺满正文栏、表注移回表上方并设好宽度、编译后
    检查溢出与重叠

所有修复 pass 都必须**幂等**：它们既在切分前跑一遍，又在合并后再跑一遍（译文可能早于
某个修复）。只对第一次运行正确的 pass 会在第二次静默损坏文档 —— 详见 skill 的 2.7 节。

## skill 内含

**脚本（`skill/pdf-ocr-translate/scripts/`）**

- 基础：`split_translation_chunks.py`、`merge_translation_chunks.py`、
  `normalize_heading_levels.py`、`fix_ocr_artifacts.py`、`extract_hd_figures.py`、
  `compile_pdf.sh`、`check_latex_translation.py`、`build_pandoc_wrapper.py`、
  `init_translation_workspace.sh`
- 诊断与恢复（在 DeepSeek-V4.1-Flash 一例中沉淀）：
  - `recover_math_glyphs.py` — 用 PDF 的 span 级字体信息找回被 OCR 丢弃的数学符号，
    输出符号所在句子供人工核对
  - `audit_layout.py` — 编译后体检：页边溢出、文本重叠、残留 `(a)`/`(b)` 列表标记
  - `check_tables.py` — 校验每张 longtable 每行的列数与导言声明一致；认自定义列类型
    （`L{}`/`C{}`），`--fix` 可把「末尾缺格」的行补齐
  - `check_structure.py` — 对比翻译前后的 `\label`/`\caption`/`\tag` 计数，证明无结构损失
  - `verify_corrections.py` — 核实 subagent 声称的更正是否真在源 PDF 上
- 结构修复（在 MiMo-V2.6 一例中沉淀）：
  - `fix_ligatures.py` — 找回 ff/fi 连字丢掉的 `f`；判据是双向的 PDF 比对，
    单靠词典两个方向都会错
  - `render_figures.py` — 按图注上方的墨迹包围盒从源 PDF 400 DPI 重绘每张图，
    替代 MinerU 的逐面板低清切图；顺带裁标题页页眉 logo
  - `fix_table_width.py` — 让宽表铺满正文栏；列宽计划以 JSON 传入（`--plan`），
    机制与数值分离；幂等
  - `fix_table_captions.py` — 把表注从正文段落改回表上方的 `\caption`，恢复编号，
    跨页续页改用「（续表）」而不是重印整条图注
  - `strip_ocr_contents.py` — 删掉 OCR 抄下来的印刷版目录（带的是原语言页码，
    且位置在块中间，`DROP_AT_MERGE` 抓不到）
  - `strip_leaked_figure_labels.py` — 删掉 MinerU 从图内部读出来、散落在正文里的标签
- 整表重建（在 Molmo3 一例中沉淀）：
  - `rebuild_raw_tables.py` — 重建被 MinerU 散落成纯文本行的整张表：行来自词的 y 坐标
    分带、列界来自数字单元格 x 中心聚类，表格结构无需在 OCR 里幸存。按文档给定
    JSON spec（页码 / y 范围 / xleft / 表头 / 锚点）；`% REBUILT:` 标记保证幂等

- 术语一致性（从七个示例的译文中对照挖掘而成）：
  - `check_terminology.py` — 按 `references/glossary.md` 扫合并后的译文，报出与术语表
    冲突的写法。**直接解析 glossary.md，不另存一份词表**，两处不会漂移；退出码 1 表示有命中
  - 量级参考：`--paths ../../example/*/translate_latex/main_cn.tex`（七个示例的合并稿，
    104 条规则）命中 401 行 / 48 个术语，`评测/评估` 七份全中；`checkpoint`/`kernel`
    集中在 MAI-Thinking-1 与 Kimi K3 这两份系统性翻译了底层词汇的报告里。
    扫 `parts/` 会到 1120 行——合并稿是分块稿的副本，两个数不能相加

**参考（`skill/pdf-ocr-translate/references/`）**

- `glossary.md` — LLM 技术报告中译术语表。规定什么保留英文（模型名、基准名、缩写，以及
  `token`/`kernel`/`checkpoint`/`rollout` 这类代码与系统层词汇）、什么译成中文、哪些变体禁用；
  §2.8 为视觉语言模型（VLM）词汇（指向/可供性/表面法线/标定vs校准等，源自 Molmo3 一例）。
  另含厂商官方中文口径优先于字面直译这条规则——`reasoning effort` 就是照 DeepSeek 官方文档
  改成「思考强度」的，同族的另一份报告没做这道 pass，留下了四种写法。
  表中还记录了与 DeepSeek 官方 i18n 词表（`deepseek-harness/docs/i18n/terminology.md`）的
  三处口径冲突：官方保留 `KV Cache` 英文但把 `checkpoint`/`prompt` 译出，本表反之。
  两套口径都留在表里，按材料性质选，不强行统一。
  §6 分「已裁定」与「仍开放」两栏：前者记结论与理由，后者只列真正还缺证据的条目
  （如 `evaluation` 的例外清单）。表的原始挖掘记录见 `glossary-mining/`，五份记录里
  原先的「Questions for a human」已在 2026-12 逐条结案，改写成 `## 裁定` 一节
- `orchestration.md` — 并行 subagent 的编排经验：如何给有界 brief、为什么校验型 agent 会
  耗尽上下文、卡住后怎么处理，以及为什么每个修复 pass 都必须幂等
- `ocr-failure-patterns.md` — **七个示例的权威损坏目录**（逐条注明来源示例）：两版 OCR
  怎么比、文字层/结构层/数学转写/表格四类损坏与修法（连字丢失、脚注拆两截、整表散落
  成纯文本行、图内文字泄漏、URL 断裂、`\n` 陷阱等），另有**翻译期**（术语漂移、caption
  裸 `%`）与**编译期**（症状→根因表）两节，以及跨示例恒定的六条规律
- `translation-policy.md` — 译什么/保什么、标题映射规则
- `table-layout.md` — 宽表收缩阶梯、caption 机制（LTcapwidth/单行居中）、版面审计判读
- `compile-and-fonts.md` — 环境安装、字体链、缺字形扫描、pandoc 打包

**素材（`skill/pdf-ocr-translate/assets/`）**

- `preamble_patches_cn.tex` — 对位置敏感的导言区补丁（CJK 字体、`xurl`、可换行表格列、
  居中标题、图/表中文编号、`\contentsname`），并说明每条为何放在那个位置
- `font_preamble_snippet.tex`、`heading_examples.tex`、`pandoc_wrapper.template.md`
- `deepseek_v4_paper_template/` — 模块化起步模板

## 适用场景

- OCR 识别后的论文 LaTeX/Markdown 存在大量脏数据
- OCR 输出中变量被写成 U+FFFD 占位符，公式无法阅读
- 同一份 PDF 有两版 OCR 结果，需要判断该信哪一版（答案通常是「各信一半」）
- 表格超出页边、表头与数据列对不齐，或图注退化成正文段落、位置跑到表下方、宽度比表还窄
- 整张表根本没有变成表格——模型名和数字散落成一行行纯文本，没有 `longtable` 也没有 `&`
- 脚注在正文里只剩一个孤零零的上标数字，页底多出一段 `2https://...`
- 图表被切成低清碎片，需要从源 PDF 重绘
- 需要保留公式、表格与整体 LaTeX 可编译性，并使用多个 subagent 并行翻译长文档
- 需要最终输出高质量中文 PDF

## 示例来源与致谢

本目录中的示例基于公开论文与技术报告整理：

- DeepSeek_V4 / DeepSeek-V4.1-Flash：感谢 DeepSeek-AI
  （`https://huggingface.co/deepseek-ai/`）
- Kimi K3：感谢 Moonshot AI
- MiMo-V2.6：感谢小米 LLM-Core 团队
- MAI-Thinking-1：微软 AI 团队技术报告（本仓 `archive/` 内原始副本）
- Molmo3：Allen Institute for AI 视觉语言模型技术报告（本仓 `archive/` 内原始副本）
- Spatiotemporal Composability：形式化方法论文示例

各示例仅用于展示 OCR LaTeX 翻译、校验与编译工作流，不改变原论文署名与参考文献归属。

## 提交约定

本仓库遵循 Conventional Commits：`<type>: <subject>`，type 取
`feat` / `fix` / `docs` / `chore` 等。编译中间产物（`build/`、`*.aux`、`*.log`、`*.toc`）
与 `__pycache__/` 已由 `.gitignore` 排除，示例只需提交源工程与最终 PDF。

两条硬性限制，`.gitignore` 里有对应条目兜底：

- **单文件不超过 10MB**。原版与中文成品 PDF 都在 6MB 以内，可以提交；`build/` 下的
  中间 PDF 与 `images_hi/` 之外的大位图不要提交。
- **不提交带 `.git/` 的目录**。示例目录都是本仓的一部分，不含嵌套仓库；若从外部整包
  拷入带历史的内容，先剥掉 `.git/` 再放进来。
