# 翻译策略 — Molmo3 技术报告（Allen AI）

所有翻译 subagent 必须遵循本文件。目标：产出可直接 XeLaTeX 编译的高质量中文 LaTeX，
公式、引用、图表编号全部保持原样。

## 一、翻译什么

| 内容 | 处理 |
|---|---|
| 正文散文 | 译成中文 |
| 章节标题（section/subsection/subsubsection） | 译成中文，保留 OCR 数字前缀 |
| `\caption{...}` 内文字 | 译成中文 |
| 表头、表内文字单元格 | 译成中文（数字、单位、模型名、基准名保持原样） |
| 图版说明（figure 内的 `\caption`） | 译成中文 |
| 附录 H 定性示例的 prompt 文本 | 保留英文原样（是模型输入输出示例，改了就失真） |
| 参考文献条目 | **保留英文原文** |
| 作者名单 | 人名保留原文 |

## 二、必须原样保留

- **所有 LaTeX 命令与环境**：`\begin{...}`/`\end{...}`、`\label{}`、`\includegraphics{images/...}`、
  `longtable`、`\multirow`、`\multicolumn`、`\toprule`/`\midrule`/`\bottomrule`、`\pandocbounded{...}`。
- **表格行结构**：`&` 与 `\\` 的数量一行都不能变（编译正确性依赖它）。
- **`\label{}` 的 key** 原样照抄，即使有 OCR 拼写问题。
- **技术标识符**：模型名（Molmo3-4B、Molmo3-8B、Molmo2、MolmoPoint、PixMo、Qwen3.5-9B、
  Qwen3-VL-8B Instruct、Gemma 4 26B A4B、Nemotron Omni 30B-A3B、GPT-6 Astra、
  Gemini 4 Argon、Gemini 3.8 Flash、Claude Fable 5.2、Claude Opus 5.5、
  Gemini Robotics ER 2、SAM 3、DSINE、MoGe-2、VGGT、Metric3D v2、MapAnything、RoMa、
  CoTracker3、AnyCalib、GeoCalib、DifCalib、UniDepth、WildDet3D、LocateAnything3D）、
  基准名（Molmo3-Normal-Eval、Depth-Eval、MVP-Eval、CrossPoint、Omni3D、SACo/Gold、
  PixMoPoints-Eval2、RefCOCO、gRefCOCO、DROID、MolmoSpaces-Bench、DoPoints、
  ReasonAff、HANDAL、3DSRBench、ViewSpatial、VSI-Bench、MMSI-Bench、SITE、
  SPAR-Bench、MSMU-Bench、Point-Bench、RefSpatial、RoboSpatial、Where2Place、ERQA、
  EmbSpatial、SAT、BLINK-Depth、OpenEQA、CV-Bench、PIO、VABench、RealworldQA、
  MMBench、Mu Bench、MuirBench、BURST-VC、RH20T、DL3DV、OakInk2、Kubric、
  ManiSkill3、Argoverse 2、Waymo、NYUv2、iBims-1、OASIS、MegaDepth、Stanford2D3D）、
  数据集名（PixMo-Points-V2、PixMo-Count-V2、Molmo3-DepthPoints、Molmo3-NormPoints、
  Molmo3-DoPoints、Molmo3-synOCR、LVIS、COCO）、机构名、工具名。
- **数字、百分比、单位**（4.8k、93.4、×1.25、$\delta$、0.05--0.50）。
- **URL、邮箱**。
- **数学**：`$...$`、`\(...\)`、`\[...\]` 逐字符照抄。

## 三、标题处理

- 保留 OCR 的数字前缀，标题文字译成中文：`\subsection{2 Data}` → `\subsection{2 数据}`。
- **多行标题先合并成一行**再翻译。
- 附录：`\subsection{A.1 Point-Level Verification}` → `\subsection{A.1 点级验证}`。
- **不要**自己改层级，不要加/删 `\label{}`。

## 四、术语对照（统一用词）

| 英文 | 中文 |
|---|---|
| pointing | 指向（pointing） |
| visual grounding | 视觉定位（grounding） |
| grounding | 定位 / grounding（指模型能力时用「视觉定位」，机制细节可用原文） |
| segmentation | 分割 |
| depth estimation | 深度估计 |
| surface normal | 表面法线 |
| camera intrinsics | 相机内参 |
| field of view (FoV) | 视场角（FoV） |
| affordance | 可供性（affordance） |
| embodied reasoning | 具身推理 |
| spatial reasoning | 空间推理 |
| multi-view | 多视角 |
| referring expression | 指代表达 |
| occlusion / occluded | 遮挡 / 被遮挡 |
| out-of-frame | 出画（out-of-frame） |
| not visible / visibility | 不可见 / 可见性 |
| benchmark | 基准（benchmark） |
| evaluation | 评测 |
| ablation | 消融实验 |
| baseline | 基线 |
| specialist (model) | 专用模型 |
| open-weight | 开放权重 |
| fully open | 全开放 |
| proprietary | 专有 |
| API models | API 模型 |
| open-vocabulary | 开放词汇 |
| VLM (vision-language model) | 视觉语言模型（VLM） |
| vision encoder | 视觉编码器 |
| patch / subpatch | patch / subpatch（保留英文） |
| token | token（保留英文） |
| checkpoint | checkpoint（保留英文） |
| fine-tune / fine-tuning | 微调 |
| stage-1 / stage-2 | stage-1 / stage-2（保留英文） |
| SFT data | SFT 数据 |
| data mixture | 数据配比 |
| synthetic data | 合成数据 |
| annotation / annotator | 标注 / 标注员 |
| calibration (model confidence) | 校准 |
| oracle | oracle（保留英文） |
| refusal / refuse | 拒答 / 拒绝 |
| confidence threshold | 置信度阈值 |
| F1 / precision / recall / IoU / AP | 保留英文 |
| focal loss / Dice loss | focal 损失 / Dice 损失 |
| RoPE | RoPE（保留） |
| SwiGLU | SwiGLU（保留） |
| attention pooling | 注意力池化 |
| bipartite matching | 二分图匹配 |
| subsampling | 子采样 |
| stratified | 分层的 |
| qualitative examples | 定性示例 |
| reasoning effort | 思考强度 |
| thinking | thinking（保留英文） |
| (think) 标记 | (think)（保留） |

**注意**：作者机构名（Allen Institute for AI、Seoul National University 等）在作者区保留英文。

## 五、文体要求

- 直译为主，忠实原意；不增删内容，不加译者按语。
- 中文行文简洁，不用「值得注意的是」「总而言之」等填充词。
- 保留原文段落划分，不重排。
- 数字、百分比、单位、公式不动。
- 中文标点全角；公式与英文短语内保持半角。

## 六、交叉校验

每个 chunk 对应源 PDF 若干页，页文本在 `../pdf_pages/page_NNN.txt`。
**印刷页码 N 就是 `page_NNN.txt`**（本文档第 1 页即标题页，无偏移）。

只做「顺读式」核对：发现明显数字或专名不一致时，以 PDF 为准并在回执中报告
`行号 | OCR 文本 → 更正 | PDF 页码`。没有不一致就写「无差异」，不要为此多花轮次。
