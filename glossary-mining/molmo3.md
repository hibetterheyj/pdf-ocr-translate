# Molmo3 — mined EN→ZH terminology

Scope: mappings **actually observed** in the Molmo3 translation, the first
VLM (vision-language model) report in the example set — the six earlier
examples are LLM reports, so this file is where the vision/3D vocabulary
comes from. Every row carries `file:line` evidence. Nothing is imported from
general knowledge.

Path abbreviations:

| Tag | Path |
|---|---|
| **M** | `example/molmo3_report/translate_latex/main_cn.tex` (assembled from `parts/*.tex`) |
| **M-pol** | `example/molmo3_report/translate_latex/TRANSLATION_POLICY.md` (the shared agent policy, written before dispatch) |
| **M-en** | `example/molmo3_report/ocr_latex/MinerU_latex_Allen_Institute_for_AI2026Molmo3.tex` |

(all under `/Users/he/Documents/cn_data_pipeline/.github/skills/pdf-ocr-translate/`)

Observed counts are over `parts/*.tex` (the 33 translated chunks; the two
References chunks carry no Chinese). M-pol prescribed most of the table
before dispatch; rows marked ⚠ are places where the translation or the
terminology check deviated from, or post-dated, the policy.

---

## Translated pairs

| EN | ZH (observed) | Count | Evidence (M line unless noted) |
|---|---|---|---|
| pointing | 指向 | 146 | L227「不含图像指向的 Molmo2 SFT 数据」; M-pol §四 prescribes 指向（pointing） |
| visual grounding | 视觉定位（grounding） | 2 + bare 定位 89 | L113 title「统一视觉定位与 3D 理解」; M-pol: grounding → 定位 / grounding，能力=视觉定位，机制可保留原文 |
| affordance | 可供性（affordance） | 37 | L253「可供性 & Molmo3-ObjectAffordance」; first-occurrence gloss at L167, M-pol §四 |
| surface normal | 表面法线 | 31 | L305「给定点处的表面法线」. The one standalone「平面法线」(parts/11 L15) is *plane* normal — correct, not drift |
| field of view (FoV) | 视场角（FoV） | 23 | L196「训练水平和垂直视场角（FoV）预测」 |
| multi-view | 多视角 | 29 | L244「多视角 & Molmo3-MultiViewPoints」 |
| referring expression | 指代表达 | 29 | L319「指代表达 3D 检测」; M-pol §四 |
| embodied reasoning | 具身推理 | 18 | L893「领导具身推理能力的开发」; also 具身基准/具身均值 for "embodied benchmarks/avg." (L183 caption) |
| spatial reasoning | 空间推理 | 17 | L2773 `\subsection{空间推理（SR）}` |
| camera intrinsics | 相机内参 | 21 | L2664 `\subsection{相机内参}` |
| vision-language model (VLM) | 视觉语言模型（VLM） | many | L113 title; bare VLM after first gloss, M-pol §四 |
| specialist (model) | 专用模型 | 36 | L183「与专用模型保持竞争力」; also 表头分组 Specialist → 专用模型 (parts/27, table 48) |
| open-weight | 开放权重 | 58 | L379 table group「仅开放权重」; M-pol §四 |
| fully open | 全开放 | 18 | L147「一个全开放的 VLM」; ⚠ title uses variant 完全开放 (L113) — deliberate, reads better in a title; body is uniform 全开放 |
| occlusion / occluded | 遮挡 / 被遮挡 | 20 | L2450「可见与被遮挡由投影像素处实测的深度得出」 |
| out-of-frame | 出画（out-of-frame） | — | L2450「出画由投影得出」; M-pol: out-of-frame → 出画（out-of-frame） |
| not visible / visibility | 不可见 / 可见性 | 19 | L2450 同行；2D 答案把 occluded/out-of-frame 合并为 not_visible，译文按 M-pol 保留英文 token |
| anchor | 锚点 | — | L210「模型先生成一个 2D 锚点」; anchor patch → 锚 patch (parts/18 receipt) |
| reasoning effort | 思考强度 | 8 | L3379 caption「API 模型使用高思考强度」— M-pol followed glossary §2.3's DeepSeek official wording ⚠ post-hoc fixes: 推理强度→思考强度 ×1 (check_terminology hit, fixed at merge) |
| abstention / abstain | 弃答 | 11 | parts/22 L7「VGGT tracker，从不弃答」; ⚠ split usage: refusal→拒答 (safety context, glossary §2.6), abstention→弃答 (benchmark metric context) — both per glossary |
| depth estimation | 深度估计 | 3 | L330「3D 检测」nearby; first gloss in §5 heading (parts/05) |
| oracle | oracle（保留英文） | — | L4387「Molmo3 + Oracle 校准」; M-pol §四 |
| calibration (confidence threshold) | 校准 | 19 | L4387 oracle 校准 — **deliberate split** from camera 标定 below |
| calibration (camera) | 标定 | 9 | L2412「RGB-D，已标定相机」— camera calibration is the CV-standard 标定; the two senses are never mixed in M |
| step understanding score (SUS) | 步骤理解得分（SUS） | — | parts/23: Step Understanding Score 首现括注英文，SUS 保留 — per glossary §0.3 |
| message tree | 消息树 | — | parts/15 (M-pol未收，agent 自定并回报) |
| hard/easy negatives | 困难/简单负例 | — | parts/16 receipt (unmapped, agent-chosen) |
| condensation | 凝练 | — | parts/06 receipt (unmapped) |
| cue-removal ladder | 线索移除阶梯 | — | parts/14 receipt (unmapped) |
| lift-and-reproject | 提升-重投影 | — | L3844「标签来自与训练相同的提升-重投影几何」(parts/21 receipt) |
| depth-as-input | 深度作为输入 | — | L284「深度作为输入。为支持 RGB-D 数据」; kept as task name in headings (parts/16 receipt) |

## Kept in English

Observed and **not** translated, consistent with glossary §1 and M-pol §二:

- Model names: Molmo3-4B/8B, Molmo2, MolmoPoint, Qwen3.5-9B, Qwen3-VL-8B
  Instruct, Gemma 4 26B A4B, Nemotron Omni 30B-A3B, GPT-6 Astra, Gemini 4
  Argon, Gemini 3.8 Flash, Claude Fable 5.2, Claude Opus 5.5, Gemini
  Robotics ER 2, SAM 3, DSINE, MoGe-2/3, VGGT, Metric3D v2, MapAnything,
  RoMa, CoTracker3, AnyCalib, GeoCalib, DiffCalib, UniDepth, WildDet3D,
  LocateAnything3D
- Benchmarks/datasets: Molmo3-* eval names (Normal-Eval, Depth-Eval,
  MVP-Eval, DoPoints, ReasonAff, HANDAL, SACo/Gold, PixMoPoints-Eval2…),
  Omni3D, gRefCOCO, RefCOCO, DROID, MolmoSpaces-Bench, BURST-VC, RH20T,
  DL3DV, OakInk2, Kubric, ManiSkill3, Argoverse 2, Waymo, NYUv2, iBims-1,
  OASIS, MegaDepth, Stanford2D3D, HoliSafe-Bench, USB-Base, MM-SafetyBench
- Metrics: F1, cgF1, pmF1, mIoU, AP3D, LET F1, HOTA, SUS, AJ, Localized J,
  PCK, AbsRel, δ1.25, mASR, RR
- Interface tokens (they are model output): `not_visible`, `out_of_frame`,
  `occluded`, `<SEG_MASK>`, `<PATCH>`, `<SUBPATCH>`, `<LOCATION>`, `<CENTER>`,
  `conf=low`, pt/stop/mask/ctr (figure-caption gloss at L6xxx explains them)
- Appendix H example prompts: kept English wholesale (M-pol §一「改了就失真」)
- Author names + affiliations in the front matter (M-pol §一)

## Divergences (in-document vs policy/glossary)

1. **完全开放 vs 全开放** — title (L113) vs body ×18. The title's rendering
   reads better; the body is uniform. Recorded rather than reconciled.
2. **校准 vs 标定** — both translate *calibration*. The split is semantic
   (confidence threshold vs camera) and consistently applied; the glossary
   has only 校准, so a VLM-domain note is needed (promoted to glossary §2.8
   with this file as the evidence).
3. **拒答 vs 弃答** — refusal (safety) vs abstention (benchmark metric).
   Both appear in M; both are glossary-blessed for their own sense. Kept.
4. ⚠ **思考强度** — one table header in parts/27 arrived as 高推理强度 and
   was caught by `check_terminology.py` at merge (the only drift hit class
   the merged file had besides 评估/稳健性; all fixed in the final pass).

## Resolutions (2026-12)

Three questions, settled. Glossary sections named where the rule landed.

1. **Keep `可供性（affordance）` and stop there.** Chinese has no settled rendering — the candidate list is long (功能可用性、可供性、直观功能、预设用途、可操作暗示、符担性、支应性、示能性) — but robotics and embodied-agent writing uses 可供性 as its term of art, and this is a robotics paper. 交互可供性 is not an established word: it is a coinage that adds a qualifier the English does not have, and a qualifier invites the reader to look for a distinction. 功能可供性 does exist, but it belongs to HCI and design theory, where it carries a specific theoretical commitment this report does not make. A first-occurrence gloss is the whole answer. §2.8.

2. **指向 stands, and it is not in tension with 指代表达.** They share a character and nothing else: 指向 is the deictic *act* of pointing (gesture, gaze, a grounding operation), 指代表达 is the linguistic category *referring expression*; 指代 is the anaphora/reference relation, which is precisely what §5 distinguishes pointing from. What actually had to be excluded is 点选 and 指点 — both read as UI interaction (click-select, point-and-tap) and would make the model sound like a mouse. 指示 is deliberately not listed either, because it is already carrying `instruction` and the demonstrative sense. §2.8.

3. **`出画` goes into the glossary.** It is not a coinage: 入画/出画 are paired camera-language terms (入画 = entering the frame, 出画 = leaving it), so the out-of-frame visibility task has a ready-made vocabulary, and using it does not require explaining anything. The entry also fixes the pairing, which is what keeps a later chunk from writing 入框. §2.8.
