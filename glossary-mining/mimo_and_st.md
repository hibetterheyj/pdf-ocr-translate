# Terminology mined from two worked examples

Scope: only mappings **actually observed** in the two translated files. Every row carries
`file:line` evidence. Nothing here is imported from general knowledge.

Path abbreviations used throughout:

| Tag | Path |
|---|---|
| **A** | `example/mimo_v2_6_report/translate_latex/main_cn.tex` |
| **A-en** | `example/mimo_v2_6_report/ocr_latex/MiMo_V26_ocr_latex_v2.tex` |
| **B** | `example/spatiotemporal_composability_report/translate_latex/main_cn.tex` |
| **B-en** | `example/spatiotemporal_composability_report/ocr_latex/MinerU_latex_A_Programming_Paradigm_for_Spatiotemporal_Composability.tex` |

(all under `/Users/he/Documents/cn_data_pipeline/.github/skills/pdf-ocr-translate/`)

Two conventions to keep in mind while reading:

- **A** is one file assembled from `parts/*.tex`; **B** likewise from `parts/chunk_*.tex`.
  A's line numbers are the assembled file's; B's are too, with the chunk file quoted where it
  is clearer.
- A's shared policy lives at `example/mimo_v2_6_report/translate_latex/TRANSLATION_POLICY.md`
  and contains a prescribed term table. Rows below are **observed usage**, which sometimes
  contradicts the policy — noted where relevant. B has no equivalent policy file.
- Rows are **observed in-document usage**. Where a rendering is contested or where a
  better-attested standard exists, see **External verification** below — several "divergences"
  turn out to be legitimate variation, and a few confident-looking choices turn out to deviate
  from the dominant convention.

---

## Translated pairs

### Example A — model architecture

| English | Chinese | area | evidence |
|---|---|---|---|
| backbone | 主干 | A-arch | A:183 `混合稀疏 MoE Transformer 主干`；A:233 `文本主干` |
| Mixture-of-Experts (MoE) | 专家混合（MoE） | A-arch | A:177 `42B 激活参数的专家混合（MoE）模型` — dominant form is 混合专家, see D16 |
| active parameters / expert / router (MoE) | 激活参数 / 专家 / 路由器 | A-arch | A:177–178 `42B 激活参数`；A:240 `不带共享专家的稀疏 MoE FFN`；A:148 `我们冻结 MoE 路由器` |
| Local Sliding Window Attention (SWA) | 滑动窗口注意力（SWA） | A-arch | A:183 `将局部滑动窗口注意力（SWA）与全局注意力` |
| Global Attention (GA) | 全局注意力（GA） | A-arch | A:236 `注意力（SWA）与全局注意力（GA）交错排布` |
| hybrid block / dense | 混合块 / 稠密 | A-arch | A:236 `堆叠 $M$ 个混合块`；A:240 `基于 SWA 和稠密 FFN 的 MTP` |
| feed-forward network (FFN) | 前馈网络（FFN） | A-arch | A:238 `带稠密前馈网络（FFN）的全局注意力` |
| visual / audio encoder, projector | 视觉编码器 / 音频编码器, 投影器 | A-arch | A:233 `通过轻量投影器连接的视觉编码器和音频编码器` |
| speculative decoder / drafter | 推测解码器 / 起草器 | A-arch | A:265 `\subsection{推测解码器}`；A:267 `起草器由 5 层 Transformer 组成` |
| multi-token prediction (MTP) / language modeling head | 多 token 预测（MTP） / 语言建模头 | A-arch | A:255 `语言建模头和多 token 预测（MTP）块` |
| audio patch / codebook (RVQ) | 音频 patch / 码本 | A-arch | A:263 `每四个连续帧被归为一个音频 patch`；`每个 RVQ 码本一个` |
| residual vector quantizer (RVQ) | 残差向量量化器（RVQ） | A-arch | A:261 `20 层残差向量量化器（RVQ）` |
| embedding / tokenizer | 嵌入 / 分词器 | A-arch | A:366 `嵌入、LM head 和 MoE 路由器继续使用 AdamW`；A:954 `一个推理代理和一个分词器` |
| context length / sliding window size | 上下文长度 / 滑动窗口大小 | A-arch | A:358 `从 32K token 的上下文长度开始`；A:239 `滑动窗口大小 $W$ 为 128` |
| quantization-aware training (QAT) / low-precision computation | 量化感知训练（QAT） / 低精度计算 | A-arch | A:370 `我们采用 MXFP4 量化感知训练（QAT），使模型适应低精度计算` |
| cross-entropy objective / contrastive learning | 交叉熵目标 / 对比学习 | A-arch | A:247 `以交叉熵目标优化所得的 VLM。这一简单配方避免了对比学习等辅助目标` |
| row-major / column-major | 行优先 / 列优先 | A-arch | A:247 `在行优先与列优先的 token 序列化之间交替` |

### Example A — pre-training and data

| English | Chinese | area | evidence |
|---|---|---|---|
| pre-training / mid-training / post-training | 预训练 / 中期训练 / 后训练 | A-pretrain | A:356 `两阶段预训练策略`；A:363 `中期训练连接这一通用基础`；A:385 `推进后训练算法的边界` |
| supervised fine-tuning (SFT) | 监督微调（SFT） | A-pretrain | A:385 `经过一个简短的监督微调（SFT）阶段后` |
| corpus / curate (at scale) | 语料 / 策展 | A-data | A:354 `预训练语料覆盖文本、视觉和音频`；`我们大规模策展了多样、高质量的数据` |
| public web content / repository-level code | 公开网页内容 / 仓库级代码 | A-data | A:354, A:364 `高质量文本、仓库级代码以及图像、视频、音频数据` |
| data mixture / modality / omni-modal | 数据混合 / 模态 / 全模态 | A-data | A:364 `在多样、以智能体为中心的数据混合上训练`；A:140 `全模态家族` |
| weight decay / loss spike | 权重衰减 / 损失尖峰 | A-pretrain | A:366 `降低对权重衰减的敏感度`；A:369 `整个训练过程没有出现损失尖峰` |
| hidden weight matrices / orthogonalize | 隐层权重矩阵 / 正交化 | A-pretrain | A:366 `把隐层权重矩阵切换为 Muon 优化器的一个变体……通过对隐层权重的更新做正交化` |
| spectral-norm drift / row-norm control | 谱范数漂移 / 行范数控制 | A-pretrain | A:366 `缓解谱范数漂移`；`增加了显式的行范数控制` |
| batch size / large-batch training / data efficiency | 批大小 / 大批量训练 / 数据效率 | A-pretrain | A:366 `随着批大小增大……使 Muon 对大批量训练尤其有吸引力` |
| critical batch size | 临界批大小 | A-pretrain | A:366 `在超过临界批大小后仍保持更强的数据效率` |
| optimizer state | 优化器状态 | A-infer | A:1137 `优化器状态保存在 CPU 内存中，仅在参数更新时拷回` |
| two-stage strategy | 两阶段策略 | A-pretrain | A:356 `我们采用两阶段预训练策略` |
| joint training | 联合训练 | A-pretrain | A:356 `在全模态数据上联合训练完整模型` |

### Example A — post-training and RL

| English | Chinese | area | evidence |
|---|---|---|---|
| reinforcement learning (RL) | 强化学习（RL） | A-RL | A:139 `强化学习（RL）是推动大型基础模型走向自我改进的核心训练范式` |
| recursive self-improvement (RSI) | 递归自我改进（RSI） | A-RL | A:170 `递归自我改进（RSI）设想模型通过持续的探索与反馈来扩展自身能力` |
| rollout | *kept* `rollout` (110 occurrences) | A-RL | A:389 `每步 rollout 出 25K 条序列` |
| prompt | `prompt` **or** 提示 | A-RL | A:389 `1,568 条 prompt` vs A:706 `我们采样 1568 的提示批次` — see D1 |
| group size / partial rollout / staleness | 组大小 / 部分 rollout / 陈旧度 | A-RL | A:389 `组大小 $G=16$`；A:401 `我们使用部分 rollout`；A:706 `陈旧度为 4` |
| advantage / credit assignment | 优势 / 信用分配 | A-RL | A:397 `$A$ 是优势……从而在轨迹间实现更准确的信用分配` |
| importance sampling / clipping | 重要性采样 / 裁剪 | A-RL | A:397 `$r$ 表示重要性采样比率`；A:716 `用四个解耦边界裁剪重要性采样比率` |
| gradient clipping threshold / entropy | 梯度裁剪阈值 / 熵 | A-RL | A:708 `梯度裁剪阈值为 1.0`；A:656 `防止熵过度增长` |
| policy | 策略 | A-RL | A:397 `rollout 策略` |
| Group Relative Policy Optimization (GRPO) | 组相对策略优化（GRPO） | A-RL | A:714 `我们采用式 (1) 中的组相对策略优化（GRPO）` |
| prompt-mean aggregation | 提示均值聚合 | A-RL | A:714 `损失聚合使用提示均值聚合` |
| reward hacking | 奖励作弊 | A-RL | A:149 `并建立针对奖励作弊的多层防御`；A:521 `这种行为称为奖励作弊` |
| grader / grading | 评分器 / 评分 | A-RL | A:146 `更多评分器算力`；A:378 `rollout 和评分器成本占比` |
| groupwise agentic grading / pointwise grading | 组内智能体评分 / 逐点评分 | A-RL | A:146 `通过组内智能体评分`；A:460 `我们结合逐点评分与组内评分` |
| Groupwise Reward Synthesis (GRS) | 组内奖励合成（GRS） | A-RL | A:197 `我们提出的组内奖励合成（GRS）` |
| Groupwise Advantage Redistribution (GAR) | 组内优势重分配（GAR） | A-RL | A:197 `和组内优势重分配（GAR）` |
| rubric | 评分细则 | A-RL | A:431 `迭代式评分细则精炼`；A:447 `原子化、二元的评分细则条目` |
| verifier | 校验器 | A-RL | A:219 `带校验器的多领域精选任务环境` |
| judge / judging | 评判 | A-RL | A:447 `不同评判模型之间的一致性` (but 裁判 at A:938 — see D2) |
| trajectory / multi-turn | 轨迹 / 多轮 | A-RL | A:150 `统一的轨迹表示`；A:930 `智能体 rollout 跨越多轮与多个对话上下文` |
| reward signal / outcome reward / verifiable | 奖励信号 / 结果奖励 / 可验证 | A-RL | A:146 `产出更准确的奖励信号`；A:938 `把结果奖励均匀分摊`；A:431 `带有可验证结果` |
| pass rate | 通过率 | A-RL | A:611 `组内奖励合成（GRS）用于高通过率任务的子集` |
| penalty module / loss mask / advantage shaping | 惩罚模块 / 损失掩码 / 优势塑形 | A-RL | A:926 `用惩罚模块（Penalty Module）细化学习信号`；A:930 `施加损失掩码与优势塑形` |
| cold expert / load balancing / expert load | 冷专家 / 负载均衡 / 专家负载 | A-RL | A:777 `负载低于均值 0.1$\times$ 的冷专家占比`；A:781 `负载均衡恢复到接近初始水平`；A:710 `维持稳定的专家负载` |
| distillation / teacher / student | 蒸馏 / 教师 / 学生 | A-RL | A:824 `用多前缀多教师同策略蒸馏（MOPD2）`；A:837 `标准 MOPD 用 RL 教师监督学生的完整 rollout` |
| on-policy distillation (OPD) / prefix-conditioned | 同策略蒸馏（OPD） / 前缀条件的 | A-RL | A:824 `多前缀多教师同策略蒸馏（MOPD2）`；A:827 `前缀条件的单轮 rollout` |
| agent / agentic | 智能体 / 智能体的 | A-RL | A:171 `实现这一愿景需要智能体`；A:145 `多种智能体脚手架` |

### Example A — inference and serving

| English | Chinese | area | evidence |
|---|---|---|---|
| inference engine / training engine | 推理引擎 / 训练引擎 | A-infer | A:206 `对齐训练与推理引擎`；A:958 `在训练引擎与推理引擎之间对齐 MoE 路由` |
| training–inference consistency | 训推一致性 | A-infer | A:401 `保证了训推一致性` |
| prefill | *kept* `prefill` | A-infer | A:401 `代价是重新 prefill`；A:1096 `只对新后缀做 prefill` |
| KV cache | *kept* `KV cache` / `KV 缓存` | A-infer | A:401 `重建其 KV cache`；A:936 `KV 缓存复用` |
| draft model / draft block | 草稿模型 / 草稿块 | A-infer | A:1114 `草稿模型加速 RL rollout`；A:1121 `选择草稿块大小` |
| acceptance length / acceptance rate | 接受长度 / 接受率 | A-infer | A:1118 `平均接受长度比 MTP 配置高 31.3\%`；A:1121 `而非仅凭接受率` |
| decode batch / arithmetic intensity | 解码批 / 算术强度 | A-infer | A:1110 `解码批越大，算术强度与算力利用率越高`；A:401 `保持高算术强度` |
| offload / restore / pinned host memory | 卸载 / 恢复 / 锁页主机内存 | A-infer | A:1108 `卸载与恢复在旁路 CUDA 流而非计算流上运行……在工具时间驻留于锁页主机内存池` |
| throughput | 吞吐 | A-infer | A:143 `更大的批大小与更高的吞吐` |
| fused kernel / CUDA stream | 融合进一个内核 / CUDA 流 | A-infer | A:1139 `所有损失计算融合进一个内核`；A:1109 `旁路 CUDA 流` |
| wall-clock time | 墙上时钟 | A-infer | A:1105 `将一条轨迹的墙上时钟划分为 GPU 时间与工具时间` |

### Example A — evaluation

| English | Chinese | area | evidence |
|---|---|---|---|
| benchmark / baseline | 基准 / 基线 | A-eval | A:723 `公开基准与三个内部基准`；A:746 `所有可配置推理强度的基线模型` |
| held-out | 留出（held-out） | A-eval | A:1259 `另外三个留出（held-out）脚手架上评测` |
| evaluation settings / metric / score | 评测设置 / 指标 / 分数 | A-eval | A:721 `\subsection{评测设置}`；A:1231 `\multirow{2}{*}{基准} & \multirow{2}{*}{指标}`；A:378 `average@3 分数` |
| unweighted average / rounded to one decimal | 未加权平均 / 四舍五入到一位小数 | A-eval | A:1268 `均值为七个脚手架分数的未加权平均`；A:1160 `数值四舍五入到一位小数` |
| Pass@1 / average@3 / F2P / P2P | *kept* | A-eval | A:757 `平均 Pass@1 从约 50\% 提升到 66\%`；A:378；A:1188 table |
| checkpoint | *kept* `checkpoint` | A-eval | A:710 `沿用 SFT checkpoint 的 FP32 主权重` |
| variant / ablation | *(no `ablation` observed)* | A-eval | `消融` count = 0 in A; EN `ablation` count = 0 |

### Example A — distributed training and serving infrastructure

| English | Chinese | area | evidence |
|---|---|---|---|
| control plane / data plane | 控制面 / 数据面 | A-infra | A:150 `控制面与数据面解耦`；A:958 `数据面与控制面分离` |
| harness (agent harness) | 脚手架 | A-infra | A:145 `在多种智能体脚手架的组合下` (72 occurrences); contrast B — see D4 |
| harness pool | *kept* `Harness Pool` | A-infra | A:926 `我们实现 Harness Pool 来承载多个脚手架` |
| payload | *kept* `payload` (11 occurrences) | A-infra | A:958 `其 payload 一次性写入分布式键值存储` |
| tenant / concurrency | 租户 / 并发 | A-infra | A:954 `每个 host 承载许多并发租户`；A:202 `维持高并发交互` |
| distributed key-value store / micro-batch | 分布式键值存储 / 微批 | A-infra | A:958 `写入分布式键值存储……打包成微批并分配到各个 rank` |
| tensor parallelism (TP) / context parallelism (CP) / expert parallelism (EP) / data parallelism | 训练张量并行（TP） / 上下文并行（CP） / 专家并行（EP） / 数据并行 | A-infra | A:958 `每个训练张量并行（TP）组……只取自己的上下文并行（CP）窗口`；A:796 `一个专家并行（EP）rank`；A:401 `各数据并行 rank` |
| rank / packer / driver / host actor / Ray actor | *kept* | A-infra | A:401 `各数据并行 rank`；A:958 `由一个 packer 服务……driver 仅凭轻量元数据完成全部调度`；A:954 `常驻 host actor 池`、`用 Ray actor（Moritz et al., 2018）` |
| global control store (GCS) | 全局控制存储（GCS） | A-infra | A:954 `Ray 的全局控制存储（GCS）节点` |
| out-of-memory (OOM) / double-bit error (DBE) | GPU 显存不足（OOM） / GPU 显存双比特错误（DBE） | A-infra | A:796 `导致的 GPU 显存不足（OOM）`；A:789 `基础设施故障主要是 GPU 显存双比特错误（DBE）` |
| scheduler / long tail | 调度器 / 长尾 | A-infra | A:401 `我们引入动态采样器`；`由于 rollout 和评分存在长尾` |
| end-to-end | 端到端 | A-infra | A:219 `端到端 RL 训练框架` |

### Example A — domain (security-agent) terms worth keeping

| English | Chinese | area | evidence |
|---|---|---|---|
| vulnerability / patch / commit | 漏洞 / 补丁 / 提交 | A-sec | A:473 `任务是复现真实世界的漏洞`；A:481 `不能让打过补丁的二进制崩溃`；A:538 `保留到 base commit（含）为止的 Git 历史` |
| PoC / CTF / OSS-Fuzz | *kept* | A-sec | A:481 `接受一个能让存在漏洞的二进制崩溃……的 PoC`；A:475 `提权和 CTF 挑战的基础` |
| sanitizer (ASan/MSan/UBSan) | *kept* `sanitizer` | A-sec | A:484 `从真值 sanitizer（ASan/MSan/UBSan）报告中抽取` |
| crash location / stack frame | 崩溃位置 / 栈帧 | A-sec | A:485 `崩溃位置（最顶层的项目级栈帧）` |
| fuzzing harness | fuzzing 脚手架 | A-sec | A:491 `构建 fuzzing 脚手架` |
| oracle | 判定基准 | A-sec | A:480 `现有判定基准都不够用` (EN `Existing oracles fall short`) — see Q10 |
| mock / sandbox | *kept* `mock` / 沙箱 | A-sec | A:441 `构建本地软件 mock`；A:540 `容器级网络隔离` |

### Example B — general academic phrasing (headings, apparatus)

| English | Chinese | area | evidence |
|---|---|---|---|
| Abstract / Contents / References | 摘要 / 目录 / 参考文献 | B-academic | `chunk_01_frontmatter.tex:9,25`；`chunk_16_conclusion_refs.tex:24` (bibliography left in English) |
| Introduction / Preliminaries | 引言 / 预备知识 | B-academic | `chunk_02_intro.tex:1`；`chunk_03_preliminaries.tex:1` |
| Contributions | 主要贡献 | B-academic | B:179 `\subsection{主要贡献}` (TOC says 贡献 — see D10) |
| Related Work / Discussion / Conclusion | 相关工作 / 讨论 / 结论 | B-academic | `chunk_15_related_work.tex:1`；B:2512；`chunk_16_conclusion_refs.tex:1` |
| Implementation and Case Study / Case Study | 实现与案例研究 / 案例研究 | B-academic | B:2130；B:2509 `Koishi 案例研究` |
| Theorem N. / Lemma N. / Corollary N. / Definition N. | 定理 N. / 引理 N. / 推论 N. / 定义 N. | B-academic | B:367 `定理 4. 对任意`；B:723 `引理 18.`；B:835 `推论 21.`；B:323 `定义 1. 定义上下文变换对的扭曲复合为` |
| Proof. | 证明. | B-academic | B:376 `证明. 对所有 \((\gamma,\varphi) \in \partial\Gamma\)` — half-width period preserved |
| ∎ / □ (QED) | retained verbatim | B-academic | B:841 `空序列到达 \(\gamma_0\)。□` |
| iff / if and only if | 当且仅当 | B-academic | B:750 `当且仅当以下条件成立时称为独立的` (9×) |
| i.e. | 即 | B-academic | B-en:608 `i.e., runtime-operable types` → B:300 `即一种可在运行时操作、将上下文具体化为头等实体的类型` |
| e.g. | 例如 | B-academic | B-en:304 `(e.g., RAII {[}4{]}…)` → B:151 `（例如 RAII {[}4{]}、括号模式 {[}5{]}）` (45×) |
| Section 3 / Figure 2 / Table 1 | 第 3 节 / 图 2 / 表 1 | B-academic | B:1028；B:1330；B:1467 (spacing inconsistent — see D12) |
| induction / by induction on X | 归纳 / 对 X 归纳 | B-academic | B:809 `第一个等式是对 \(u\) 的归纳`；B:2033 `归纳步是对 \(R\) 中每个名字依次应用引理~57` |
| by downward induction | 向下归纳 | B-academic | B:839 `证明. 对 \(n\) 向下归纳。` |
| induction hypothesis / induction step | 归纳假设 / 归纳步 | B-academic | B:840 `归纳假设适用于它以及排列的其余部分`；B:810 `对归纳步` |
| trivial | 平凡 | B-academic | B:942 `平凡的逆`；B:1129 `平凡幺半群` |
| future work | 未来工作 | B-academic | B:2528 `仍是未来工作` |
| threats to validity | 对有效性的威胁 | B-academic | B:2528 `对有效性的威胁。此处的证据取自单一生态、单一宿主语言` |
| we formalize / we give | 我们形式化 / 我们给出 | B-academic | B:126–128 `我们形式化了可逆效应`；B:192 `我们给出动态组合演算（第 4 节）` |
| we introduce / we define | 我们引入 / 我们定义 | B-academic | B:333 `我们引入如下定义：`；B:871 `我们定义两个核心运算：` |
| state of the art / ablation / w.r.t. | *(not present in source)* | B-academic | EN counts of `state of the art`, `SOTA`, `ablation`, `w.r.t.` all = 0 |
| `{[}N{]}` numeric citations | left untouched | B-academic | B:151 `例如 RAII {[}4{]}、括号模式 {[}5{]}）` |

### Example B — domain vocabulary that shows a reusable *pattern*

Domain-specific (won't appear in LLM reports) but each demonstrates a translation habit that
generalizes — most usefully the `-tion / -ence → …性` nominalization pattern.

| English | Chinese | area | evidence |
|---|---|---|---|
| effect / coeffect / context / component | 效应 / 余效应 / 上下文 / 组件 | B-domain | B:306 `使效应可以被逆转`；B:128 `依据其余效应规格通知组件`；B:300 `转化为上下文类型`；B:300 `融合进组件的概念` |
| revertible effects / reactive coeffects | 可逆效应 / 响应式余效应 | B-domain | B:186 `我们将可逆效应形式化（第 3.1 节）`；B:188 `我们将响应式余效应形式化（第 3.2 节）` |
| preservation / progress / confluence | 保持性 / 进展性 / 合流性 | B-domain | B:1580 `\subsubsection{保持性}`；B:1749 `\subsubsection{进展性}`；B:1881 `\subsubsection{合流性}` — all three vary, see D7–D9 |
| isolation / interception | 隔离 / 拦截 | B-domain | B:933 `\subsubsection{隔离与拦截}` |
| specification / notification | 规格 / 通知 | B-domain | B:128 `上下文的每一次变化都会依据其余效应规格通知组件` |
| observational equivalence | 观测等价 | B-domain | B:190 `其中定义在余效应上的观测等价为效应提供独立性` |
| hot module replacement / declarative configuration / configuration reconciliation / component loader | 热模块替换 / 声明式配置 / 配置对账 / 组件加载器 | B-domain | B:133 `支持配置对账与热模块替换的声明式组件加载器`；B:2376 `\subsubsection{声明式配置}` |
| quiescence / tranquility | 静默（quiescence） / 宁静（tranquility） | B-domain | B:2666 `Kramer 与 Magee 把这一判据确立为静默（quiescence）{[}51{]}，Vandewoude 等人后来将其放宽为干扰更小的宁静（tranquility）{[}52{]}` |
| dependency injection | 依赖注入 | B-domain | B:2678 `依赖注入框架 {[}38{]}（如 Spring {[}117{]}、Guice、Angular、Inversify）在初始化时把依赖注入组件` |
| state machine / lexical scoping / side effects | 状态机 / 词法作用域 / 副作用 | B-domain | B:2291 `赋予第~4.3.3 节惯性状态机的操作语义`；B:151 `归结为词法作用域`；B:124 `彻底撤回该组件所产生的副作用的能力` |
| monoid / monoid homomorphism / accumulator / fiber / calculus / metatheory | 幺半群 / 幺半群同态 / 累加器 / 纤维 / 演算 / 元理论 | B-domain | B:313 `构成的幺半群中`；B:387 `的幺半群同态`；B:345 `是累加器`；B:1158 `\subsection{组件与纤维}`；B:130 `并给出动态组合的演算；该演算的元理论` |
| temporal / spatial / spatiotemporal composability | 时间维组合性 / 空间维组合性 / 时空组合性 | B-domain | B:124 `时间维组合性，即……以及空间维组合性，即……`；B:122 title `时空组合性的编程范式` — standard is 可组合性, see D17 |
| dynamic software updating (DSU) | 动态软件更新（dynamic software updating，DSU） | B-domain | B:2666 `动态软件更新（dynamic software updating，DSU）随后通过手写的变换函数把状态前向迁移` |
| functional reactive programming (FRP) | 函数式响应编程（functional reactive programming，FRP） | B-domain | B:2680 area |
| ad-hoc polymorphism | 即席多态（ad-hoc polymorphism） | B-domain | B:973 `余效应隔离机制本质上实现了一个运行时即席多态（ad-hoc polymorphism）系统` |

---

## Kept in English

"Gloss?" column: whether the first occurrence carries a Chinese full name plus the English
acronym in parentheses. **Y** = `中文全称（ACRONYM）`; **N** = left bare; **Rev** = the
*Chinese* term glossed with the English word in parentheses (reverse direction).

### Example A

| term | category | first-occurrence gloss? | evidence |
|---|---|---|---|
| rollout | RL training-loop noun | N — never glossed. The policy file (`TRANSLATION_POLICY.md:45`) says 「保留英文，首次可注「采样展开」」 but `采样展开` occurs **0×** | A:389 `1,568 条 prompt……每步 rollout 出 25K 条序列` |
| token | unit | N | A:389 `2.7B--3.7B 训练 token` |
| checkpoint | artifact | N (10×) — but 检查点 once at A:1052. DeepSeek i18n fixes this as 检查点 | A:710 `沿用 SFT checkpoint 的 FP32 主权重` — see D15 |
| prompt | data unit | **three forms**: `prompt` A:389, 提示 A:706, 提示词 A:1334. DeepSeek i18n fixes this as 提示词 | see D1 |
| rank / prefill / KV cache / HBM / payload | parallelism, serving, hardware, infra | N (`KV 缓存` also used at A:936) | A:401 `各数据并行 rank`、`代价是重新 prefill`、`重建其 KV cache`、`占据了大部分 HBM`；A:958 `其 payload 一次性写入` |
| driver / packer / host actor / Ray actor | infra roles | N | A:958；A:954 `我们用 Ray actor（Moritz et al., 2018）` |
| Harness Pool / Payload Porter / Sample Mixer / Agent Loop / Data Scheduler / Predictive Rollout Dispatch | component names | N | A:926 `我们实现 Harness Pool 来承载多个脚手架`；A:940；A:934；A:792 `使 Predictive Rollout Dispatch（§6.3）中的长度估计产生偏差` |
| Penalty Module, Rule, Strategy, mask, monitor, early stop | module vocabulary | N — all bare English inside Chinese sentences | A:926 `用惩罚模块（Penalty Module）细化学习信号`；A:938 `Rule 通过手工逻辑或基于模型的裁判来评判一个 segment、context 或 sequence……mask 把命中的内容排除出损失……monitor 只记录指标` |
| Sample → Sequence → Context → Segment | data hierarchy | N | A:936 `四级层次：Sample $\to$ Sequence $\to$ Context $\to$ Segment` |
| MiMo-V2.6 / MiMo-ViT / MiMo-Audio / DFlash / Muon / Muown / AdamW / Ray / mini-harness | model, optimizer, tool names | N | A:232, A:261, A:708, A:954, A:221 |
| GRPO / MoE / SWA / GA / MTP / FFN / SFT / RL / RSI / QAT / ASR / RVQ | architecture & training acronyms | **Y** — 中文全称（ACRONYM） on first use | A:714 `组相对策略优化（GRPO）`；A:177 `专家混合（MoE）`；A:183 `滑动窗口注意力（SWA）`、`全局注意力（GA）`；A:255 `多 token 预测（MTP）`；A:238 `稠密前馈网络（FFN）`；A:385 `监督微调（SFT）`；A:139 `强化学习（RL）`；A:170 `递归自我改进（RSI）`；A:370 `量化感知训练（QAT）`；A:354 `自动语音识别（ASR）`；A:261 `残差向量量化器（RVQ）` |
| GCS / OOM / DBE / EP / TP / CP / CV | infra & parallelism | **Y** — 全局控制存储（GCS） / GPU 显存不足（OOM） / GPU 显存双比特错误（DBE） / 专家并行（EP） / 训练张量并行（TP） / 上下文并行（CP） / 变异系数（CV） | A:954, A:796, A:789, A:796, A:958, A:958, A:776 |
| GRS / GAR / OPD / MOPD2 | methods | **Y** — 组内奖励合成（GRS） / 组内优势重分配（GAR） / 同策略蒸馏（MOPD2） | A:197, A:824 |
| MCP | protocol | **N in Chinese — the gloss itself is English**: `Model Context Protocol（MCP）` | A:729 `包括通过 Model Context Protocol（MCP）暴露的工具` — see Q7 |
| Pass@1 / average@3 / F2P / P2P | eval metrics | N | A:757, A:378, A:1188 |
| PoC / CTF / OSS-Fuzz / ASan/MSan/UBSan / sanitizer / mock | security & test | N | A:481, A:475, A:484, A:441 |
| vibe coding | colloquial | **Rev** — 「氛围编程」（vibe coding） | A:411 area |
| held-out | eval | **Rev** — 留出（held-out） | A:1259 — see Q8 |
| benchmark / model / product names (DeepSWE, AutomationBench, CyberGym, GDPval-AA v2.1, Terminal-Bench 4.0, SWE-bench Verified, OSWorld-Verified, JobBench, Toolathlon-Verified, ProgramBench, ExploitGym, SEC Bench Pro, Agents' Last Exam, MiMo Code Bench…) | eval | N | A:723–742 |
| codex / claude code / mini-swe-agent | harness names | N | A:755 `codex、claude code 和 mini-swe-agent 上` |

### Example B

| term | category | first-occurrence gloss? | evidence |
|---|---|---|---|
| Cordis / Koishi / VSCode / Effekt / Granule / OSGi / Spring / Guice / Vue.js / React / SolidJS / Angular / ZIO / Effect-TS / fp-ts | system & language names | N | B:134, B:2509, B:141, B:2678 area |
| RAII | PL idiom | N | B:151 `词法作用域（例如 RAII {[}4{]}、括号模式 {[}5{]}）` |
| FRP / DSU | paradigm acronyms | **Rev** — Chinese full name, then `（English full name，ACRONYM）` | B:2680 area `函数式响应编程（functional reactive programming，FRP）`；B:2666 `动态软件更新（dynamic software updating，DSU）` |
| pointcut / join point / advice | AOP terms | N — English kept, Chinese gloss adjacent | B:2680 area `切点（pointcut）在基础程序选中的连接点（join point）上进行量化，通知（advice）则织入到每个连接点上` |
| quiescence / tranquility | distributed-systems terms | **Rev** — 静默（quiescence） / 宁静（tranquility） | B:2666 |
| LIFO / HMR | abbreviations | N (HMR also spelled out as 热模块替换 elsewhere) | B:843 `LIFO 顺序正是这样一个排列`；B:2514 area `HMR 引擎在保存时重新应用被编辑的插件` |
| get / set / isolate / ctx.effect / ctx.use / ctx.provide / ctx.get | API surface | N | B:2372 area `ctx.effect、ctx.use 与 ctx.set`；B:2678 area `Cordis 的 ctx.provide/ctx.get 模式` |
| ad-hoc polymorphism | PL concept | **Y** — 运行时即席多态（ad-hoc polymorphism） | B:973 |
| References | section content | N — the whole bibliography is left in English | `chunk_16_conclusion_refs.tex:24ff` |

---

## General academic phrasing (from the formal-methods paper)

Sentence-level conventions that recur across Example B and are independent of its subject
matter. This is the most directly reusable part of the mining pass.

**Apparatus and labels**

- `Theorem 4.` → `定理 4.` — numbered label and trailing period both preserved (B:367).
  Same for `引理 18.` (B:723), `推论 21.` (B:835), `定义 1.` (B:323).
- `Proof.` → `证明.` — translated, half-width period kept (B:376). The same file also has a
  spaced form; both appear.
- QED `□` retained untouched (B:841). Proof blocks are never reflowed or renumbered.
- `Definition~41` → `定义~41` — the LaTeX non-breaking space is often carried through
  (B:621 `定义~12`), but inconsistently (see D12).
- References are left entirely in English, including `{[}N{]}` markers (B:151).

**Proof prose**

- `By induction on u` → `对 \(u\) 的归纳` (B:809); `By downward induction on n` →
  `对 \(n\) 向下归纳` (B:839); `induction hypothesis` → `归纳假设` (B:840);
  `the inductive step` → `归纳步` (B:810).
- `trivial` → `平凡` (B:942 `平凡的逆`, B:1129 `平凡幺半群`) — the standard mathematical
  sense, not a literal "simple".
- Proof steps are stitched with `由…` / `因此…` / `于是…`, and references inside proofs keep
  the `~`: B:839 `由定理~20(1)，在 \(\delta_n\) 处施加 \(g_j\) 到达…`.
- `which is the definition of δ_j` → `即 \(\delta_j\) 的定义` (B:810) — appositive glossing
  uses bare `即` far more often than an explicit connector.

**Cross-references**

- `Section~3.1` → `第 3.1 节` / `第~3.1 节` (both forms appear — see D12).
- `Figure~2` → `图 2`; `Table~1` → `表 1`; `Corollary~21` → `推论 21`.
- `Section 1.2.2` in the conclusion → `第~1.2.2 节` (B:2699).

**Discourse connectives actually chosen**

| English | Chinese chosen | evidence |
|---|---|---|
| In particular | 具体而言 / 特别地 | B:126 `具体而言，我们形式化了可逆效应`；B:347 `特别地，初始效应上下文可以表示为` |
| Moreover | 此外 | B-en:331 `Moreover, the hook separates efect cleanup` → B:21 `此外，该钩子将效应清理与效应创建……相分离` |
| Hence / Thus | 因此 / 于是 | B:188 `因此它可以…` (188 occurrences of 因此) |
| However | 然而 | B-en:273 → B:141 `然而，现代软件日益需要动态组合` (11×) |
| namely | 即 | B-en:2198 `namely preservation, global temporal and spatial composability, progress, and confluence` → B:1156 `即保真性、全局时间与空间可组合性、进展性与汇合性` |

**Stylistic habits**

- Full-width punctuation in prose, but `，` is *not* inserted inside math or English
  fragments; half-width `,` survives inside formulas and reference strings.
- Section headings keep the OCR numeric prefix: `\subsection{1. 引言}`, `\subsection{3.1. 可逆效应}`.
- TOC entries are translated but keep the English dot leaders, producing artifacts like
  `余效应上下文 \ldots..` (`chunk_01_frontmatter.tex:69`).
- The paper's core vocabulary (`效应`/`余效应`/`组件`/`上下文`, 500+ occurrences) is applied
  with total consistency in running prose. Every divergence listed below sits in a *heading*,
  a *TOC entry*, or *cross-reference formatting*.

---

## External verification

The user asked me to check whether some of these terms legitimately admit several renderings
rather than being one-to-one. I checked the contested ones against outside sources. Result:
**most flagged items are genuine internal inconsistencies, but two are legitimate variation, one
is not an error at all, and two confident choices deviate from the dominant convention.**

Concretely, of the 17 entries in Divergences: D1–D3 and D5–D15 are real internal
inconsistencies (and D6, D9, D15 additionally contradict an established external standard);
D4 is **not an error** — `harness` is genuinely unsettled in Chinese; D16 and D17 are not
inconsistencies but deviations from the dominant convention. And `推测解码` vs `投机解码`, which
I expected to be an error, turns out to be free variation.

### The single most useful find

`deepseek-ai/deepseek-harness` publishes an official i18n glossary
(`docs/i18n/terminology.md`). It is the closest thing to a house standard for exactly this
vocabulary — Chinese LLM-agent infrastructure — and it splits terms into three classes:

| class | treatment | examples |
|---|---|---|
| **English-only** (never translated) | keep as-is | `agent`, `agent harness`, `agent loop`, `harness`, `harness engineering`, `fiber`, `Cordis`, `mock`, `KV Cache`, `spawn`, `subagent`, `schema`, `skill`, `slot`, `worktree`, `Round`, `transcript`, `manifest`, `loader`, `fixture` |
| **Abbreviation** | keep | ACP, API, CI, CLI, H2, HMR, LLM, MCP, PR, RAG, SDK, SSE |
| **Bilingual** | translate | `checkpoint`→检查点, `prompt`→提示词, `system prompt`→系统提示词, `context`→上下文, `session`→会话, `turn`→轮次, `tool call`→工具调用, `sandbox`→沙箱, `runtime`→运行时, `inference`→推理, `hook`→钩子, `plugin`→插件, `adapter`→适配器, `pipeline`→流水线, `quiescence`→完全停稳, `stale`→陈旧, `replay`→回放, `source of truth`→真源, `smoke test`→冒烟测试 |

### Confirmed — the translation's choice matches external practice

| term | rendering used | corroboration |
|---|---|---|
| codebook | 码本 | Chinese patents and journals use 码本（codebook） for VQ codebooks, e.g. `CN119943065A` `每个矢量量化层维护一个长度为 h 的码本（codebook）`; 中科院声学所 journal articles on 神经语音编解码 use 码本 throughout |
| confluence | 合流性 (B) | The standard Chinese term in rewriting-systems literature: 《重写系统和的合流性》(中国科学 A 辑, 1991), 《半正则重写系统及其合流性》(计算机学报). **汇合/汇合性 is the outlier.** |
| reactive | 响应式 (B, 29×) | The Cordis explainer at 53ai.com writes 响应式余效应 for `reactive coeffect`. **反应性 (§3 title) is the outlier.** |
| effect / coeffect | 效应 / 余效应 (B) | 53ai.com uses 效应上下文, 代数效应, 余效应. A CSDN write-up of this same paper uses 效果/余效果 — 效应 is the more technical choice and the better one for a PL paper. |
| turn | 轮次 (A) | DeepSeek i18n: `turn`→轮次. Exact match. |
| sandbox / context / runtime / stale / replay | 沙箱 / 上下文 / 运行时 / 陈旧 / 回放 | All exact matches with the DeepSeek i18n file. |
| mock, KV cache | kept English (A) | DeepSeek i18n also keeps `mock` and `KV Cache` in English. |
| token | kept English (A) | DeepSeek i18n keeps `token` (`token usage`→token 用量). |
| rollout | kept English (A) | Standard across Chinese LLM/RL writing — e.g. a Chinese GRPO course PDF writes `为了加速采样……显著降低了 rollout 的时间成本`, and vLLM's Chinese blog titles itself `verl Rollout Correction 实战指南`. Keeping it is the norm, not a failure to translate. |
| harness → 脚手架 | 脚手架 (A) | Kimi's own resource page glosses `Agent Harness` as **智能体运行脚手架** and then uses 脚手架 in running text, while keeping the English term primary. MiMo's choice is defensible. |

### Legitimately variable — **not** divergences, do not "fix"

| term | renderings in the wild | verdict |
|---|---|---|
| speculative decoding | **推测解码** (zh.wikipedia article title) vs **投机解码** (vLLM 中文文档, and its `speculative_decoding` page) | Both current. MiMo's 推测解码 matches Wikipedia and matches Baidu Baike's own description of DFlash (`基于块扩散模型的推测解码技术`). Leave it. |
| preservation / progress | 保持性 / 进展性 (B) vs **保型性 / 可进性** (PLFA-zh, the Chinese translation of *Programming Language Foundations in Agda*) vs 类型保持 | Three live conventions. B's choice is defensible; the problem is only that B uses three variants *within itself* (D7). |
| MoE | 专家混合 (A) vs **混合专家** | See below — this one is not a divergence but a weak choice. |
| harness | kept English (DeepSeek) / 脚手架 (Kimi, A) / 驾驭层 (it168) / 框架 (B) | Genuinely unsettled. See D4. |

### Deviations from the dominant convention

| term | used here | dominant standard | note |
|---|---|---|---|
| **Mixture-of-Experts** | 专家混合（MoE） (A:177) | **混合专家（MoE）** | IBM 中文 (`什么是混合专家？`), NVIDIA 中文 (`混合专家模型 (MoE)`), 智源 AI 知识树, datawhale `base-llm` all use 混合专家. 专家混合 preserves English word order and is understandable, but it is the minority form. Worth a deliberate decision rather than an accident. |
| **composability** | 组合性 (B, throughout, incl. title 时空组合性) | **可组合性** | 有道词典, the 53ai Cordis explainer, the CSDN write-up of this same paper, and 软件学报 all use 可组合性. Worse, Chinese CS often uses 组合性 for **compositionality** — a *different* concept (the principle that a system's meaning is a function of its parts). Using 组合性 for composability risks exactly that confusion, and it also loses the "can-be-composed" modality that 可 carries. Both external write-ups of *this paper* render the title 时空可组合性. |
| **checkpoint** | kept `checkpoint` (A, 10×) | **检查点** | DeepSeek i18n: `checkpoint`→检查点. A also uses 检查点 once (A:1052 `启动或检查点恢复后的第一个收集步`), so the document does not even agree with itself. |
| **prompt** | `prompt` (A, 3×) / 提示 (12×) / 提示词 (1×) | **提示词** | DeepSeek i18n: `prompt`→提示词, `system prompt`→系统提示词. A uses three forms and picks the standard one exactly once (A:1334 `对同一提示词的输出`). |
| **fiber** | 纤维 (B) | kept English | DeepSeek i18n lists `fiber` as English-only. Minor; 纤维 is a reasonable translation and B is a PL paper, not agent-infra docs. |
| **quiescence** | 静默（quiescence） (B:2666) | **完全停稳** | DeepSeek i18n: `quiescence`→完全停稳. B's 静默 is more literary and arguably better for a paper; note only that the industry form differs. |

### The `harness` picture, in full

This is the term where the Chinese community has not settled, and both examples picked a side:

| source | rendering | what it says |
|---|---|---|
| DeepSeek official i18n | **kept English** | `harness`, `agent harness`, `agent loop` all in the English-only class |
| Kimi resource page | **kept English** + gloss 智能体运行脚手架, running text uses 脚手架 | distinguishes 框架 explicitly: a framework "提供构建 Agent 的积木，而 Harness 是具体的运行配置" |
| it168 explainer | `AI Harness（智能体 harness/驾驭层）`; reserves **脚手架** for *Scaffolding* | 脚手架 = "预制的代码模板、库、工作流引擎"; Harness = "包裹在 AI 模型外部的控制、监控和纠错系统" — 造车 vs 开车 |
| 53ai Cordis explainer | **运行时** (`Agent 运行时`) | — |
| **Example A (MiMo)** | **脚手架** | collides with 脚手架 = *scaffolding*, which it168 treats as a distinct concept |
| **Example B (this paper)** | **框架** | collides with 框架 = *framework*, which Kimi explicitly contrasts with harness |

So D4 is not one document being wrong — it is a term with four live renderings and no winner.
The strongest reading: **DeepSeek's own i18n keeps it English**, which is also what A does for
`mini-harness`, `Harness Pool`, and `Agent Loop` in the very same document.

### Sources consulted

- DeepSeek official i18n glossary — `github.com/deepseek-ai/deepseek-harness`, `docs/i18n/terminology.md`
- PLFA-zh (Chinese translation of *Programming Language Foundations in Agda*), `Properties` chapter — 可进性（Progress）/ 保型性（Preservation）
- 53ai.com, 《DeepSeek Harness 背后的"心脏"：Cordis 到底是什么》 — 可组合性, 响应式余效应, 效应上下文, 纤维
- CSDN, 《A Programming Paradigm for Spatiotemporal Composability——面向时空可组合性的编程范式》 — 时空可组合性, 响应式余效果
- Kimi, 《什么是 Agent Harness？研究、开源项目与行业实践》
- it168, 《脚手架、Harness、OpenClaw 别傻傻地分不清》
- 中国科学 A 辑 (1991) 《重写系统和的合流性》; 计算机学报 《半正则重写系统及其合流性》
- IBM 中文《什么是混合专家？》; NVIDIA 中文《混合专家模型 (MoE)》; 智源社区 AI 知识树《混合专家模型》
- 中文维基百科《推测解码》; vLLM 中文文档《投机解码（Speculative Decoding）》
- 中国专利 CN119943065A, CN115050378B（码本/codebook）; 中科院《基于梅尔谱与压缩激励加权量化的语音神经编解码方法》

---

## Divergences

Same English term rendered differently, or inconsistent formatting of the same construct.
Cross-checked against External verification above: **D6, D9 and D15 are confirmed real problems;
D1, D2, D3, D10–D14 are real internal inconsistencies; D4 is an unsettled industry term, not an
error; D7 and D8 are defensible choices applied inconsistently.**

| # | term | variant 1 | variant 2 | note |
|---|---|---|---|---|
| D1 | `prompt` (A) | `prompt` — A:389 `1,568 条 prompt`, A:397 `每条 prompt $q$` (3×) | `提示` — A:706 `我们采样 1568 的提示批次`, A:714 `提示均值聚合` (12×); **and** `提示词` — A:1334 `对同一提示词的输出` (1×) | **Three** renderings. English dominates §4, Chinese in §5–§6. DeepSeek's official i18n fixes this as 提示词, which A uses exactly once. |
| D2 | `judge` (A) | `评判` — A:447 `不同评判模型之间的一致性`, A:483 `基于 LLM 的评判` (6×) | `裁判` — A:938 `Rule 通过手工逻辑或基于模型的裁判来评判一个 segment` (1×) | The lone 裁判 sits inside the Penalty Module description. |
| D3 | `Audio Tokenizer` (A) | kept English — A:261 `先用 Audio Tokenizer 进行音频分词` (3×) | translated — A:274 caption `音频分词器编码器`, A:311 table row `音频分词器编码器` | Body prose keeps English; caption and table translate. |
| D4 | `harness` (A vs B) | A: 脚手架 — A:145 `在多种智能体脚手架的组合下` (72 occurrences) | B: 框架 — B:122 `自演化智能体框架`, B:165 `\subsubsection{自演化智能体框架}` | **Not an error — an unsettled term.** Four live renderings (see External verification): DeepSeek keeps it English, Kimi keeps English + glosses 智能体运行脚手架, it168 uses 驾驭层 and reserves 脚手架 for *scaffolding*, 53ai uses 运行时. A's 脚手架 collides with `scaffolding`; B's 框架 collides with `framework`, which Kimi explicitly contrasts with harness. Note A itself keeps `mini-harness` / `Harness Pool` / `Agent Loop` in English. |
| D5 | `spatiotemporal composability` (B) | `时空组合性` — B:122 title, `chunk_01_frontmatter.tex:21` (5×) | `时空维组合性` — B:190, B:192, B:194 (all in §1.3 Contributions, 3×) | The `维` insertion matches the sibling terms 时间维/空间维组合性, so the shorter title form is the internal outlier. Separately, both should arguably be 可组合性 — see D16. |
| D6 | `reactive coeffects` (B) | `响应式余效应` — B:188, 29× total | `反应性余效应` — `chunk_03_revertible_effects.tex:1` `\subsection{3. 可逆效应与反应性余效应}` | **Confirmed outlier**: the 53ai Cordis explainer writes 响应式余效应. §3 title uses 反应性; §3.2 and everything else uses 响应式. `反应性的` also appears at B:1303 in what may be a different sense — see Q9. |
| D7 | `Preservation` (B) | TOC `保持` — `chunk_01_frontmatter.tex:100` `4.4.1. 保持` | heading `保持性` — B:1580; roadmap `保真性` — B:1156 | **Three** renderings within one document. Note 保型性 is also current (PLFA-zh) — so no single form is "correct", but three in one paper is still a defect. |
| D8 | `Progress` (B) | TOC `进展` — `chunk_01_frontmatter.tex:105` `4.4.4. 进展` | `进展性` — B:1749 heading, B:1156 `…进展性与汇合性` | TOC drops the 性 suffix; body keeps it. 可进性 is also current (PLFA-zh). |
| D9 | `Confluence` (B) | TOC `汇合` — `chunk_01_frontmatter.tex:106` `4.4.5. 汇合` | heading `合流性` — B:1881; roadmap `汇合性` — B:1156 | **Three renderings, and one is simply wrong**: 合流性 is the established term in Chinese rewriting-systems literature (《重写系统和的合流性》, 中国科学 A 辑); 汇合/汇合性 are ad-hoc coinages. Fix the TOC and B:1156 to 合流性. |
| D10 | `Contributions` (B) | TOC `贡献` — `chunk_01_frontmatter.tex:45` `1.3. 贡献` | body `主要贡献` — B:179 `\subsection{主要贡献}` | TOC vs heading. |
| D11 | `revert` (B) | `逆转` — B:306 `提供该逆变换使效应可以被逆转` (EN `lets the efect be reverted`) | `撤回` — B:124 `彻底撤回该组件所产生的副作用的能力` (EN `completely revert a component's side efects`) | Abstract uses 撤回, body uses 逆转 for the identical verb. 撤回 is *also* the rendering of `withdraw`/`retract` in §3.2, so the abstract's choice collides with a different source term. |
| D12 | cross-reference spacing (B) | `第~3.1 节` (tilde) — 116× | `第 3.1 节` (space) — 53× | Same split for `定义~N` (119) vs `定义 N` (82), `表~N` (17) vs `表 N` (7), `定理~N` (52) vs `定理 N` (20). The source is consistently `Section~3` / `Definition~41`. |
| D13 | cross-reference style (A) | `§4.1` — 25×, e.g. A:385 `训练算力（§4.1）` | `第 4.2 节` — 3×, e.g. A:48 `（第 4.2 节）` | Both inherited from the source; never harmonized. |
| D14 | `context cache` (A) | `上下文缓存` — A:1093 `上下文缓存 沿用 MiMo-V2-Flash……的请求级 KVCache` | `KVCache` kept verbatim in the same sentence | The term is introduced as `请求级 KVCache` and immediately renamed 上下文缓存. |
| D15 | `checkpoint` (A) | kept `checkpoint` — A:710, 752, 756, 780, 1153, 1214, 1216, 1223, 1259 (10×) | `检查点` — A:1052 `启动或检查点恢复后的第一个收集步` (1×) | DeepSeek's official i18n fixes `checkpoint`→检查点. A uses the standard form exactly once and English the other ten times. |
| D16 | `Mixture-of-Experts` (A) | `专家混合（MoE）` — A:177, A:178 | *(never the standard form in A)* | Not an inconsistency but a deviation: 混合专家（MoE） is the dominant Chinese rendering (IBM 中文, NVIDIA 中文, 智源, datawhale). A's 专家混合 preserves English word order at the cost of matching no external source. |
| D17 | `composability` (B) | `组合性` — throughout, incl. title `时空组合性` (73 occurrences of 组合性) | *(never 可组合性)* | Not an inconsistency but a deviation. 可组合性 is standard (有道, 软件学报, and both external write-ups of this very paper). 组合性 in Chinese CS more often means **compositionality**, a different concept. |

---

## Questions for a human

Places where I can see *what* the translator did but cannot tell whether it was deliberate.
Ordered roughly by downstream pain.

1. **Is `rollout` meant to stay English forever?** `TRANSLATION_POLICY.md:45` prescribes
   `rollout（保留英文，首次可注「采样展开」）`, but `采样展开` appears **zero** times in the
   finished document. Either the first-occurrence gloss was dropped or the policy line is
   aspirational. It matters: `rollout` is 76 occurrences, the most load-bearing untranslated
   word in A. *Question:* should the review pass flag every bare `rollout`, or should the
   policy be amended?

2. **`prompt` — English or Chinese (D1)?** A:389/397 keep `prompt`; A:706/714 use `提示`.
   Both read fine; mixing them inside one section does not. Note `提示` is also used for
   `hint` / `system prompt` (A:507 `指令提示`, A:513 `系统提示`), so adopting `提示` for
   `prompt` would create a real ambiguity that keeping English avoids.

3. **`harness` — four live renderings, no winner (D4).** I checked this externally and it is
   genuinely unsettled, so I am *not* calling either example wrong. DeepSeek's own i18n file
   keeps `harness`, `agent harness` and `agent loop` in English. Kimi keeps `Agent Harness`
   English and glosses it 智能体运行脚手架, then uses 脚手架 in running text. it168 uses
   驾驭层 and reserves 脚手架 for *scaffolding* — which it treats as a distinct concept.
   53ai uses 运行时. A picked 脚手架 (colliding with *scaffolding*); B picked 框架 (colliding
   with *framework*, which Kimi explicitly contrasts with harness). Note A already keeps
   `mini-harness` / `Harness Pool` / `Agent Loop` in English in the same document.
   *Question:* adopt DeepSeek's convention (keep English) and treat both examples as
   deviations, or pick 脚手架 and accept the scaffolding collision? This is a house-style
   decision, not a translation error.

4. **The `~` / space split in B's cross-references (D12).** 116 `第~N 节` vs 53 `第 N 节` —
   almost certainly a chunk-by-chunk artifact (different translation subagents) rather than a
   choice. Invisible in the rendered PDF, but it will break any automated consistency check
   that greps for one form. *Question:* normalize to the source's `~` convention, or to spaces?

5. **TOC vs body headings, plus a third variant in the roadmap sentence (D7–D10).** Four
   section titles disagree between TOC and heading, and for two of them a *third* rendering
   appears in §4.4's own roadmap sentence (B:1156): `preservation` is 保持 / 保持性 / 保真性,
   and `confluence` is 汇合 / 合流性 / 汇合性. On confluence the external evidence is decisive:
   合流性 is the established term in Chinese rewriting-systems literature, so 汇合 and 汇合性
   are simply wrong and should be changed. On preservation/progress, three conventions are
   live (B's 保持性/进展性, PLFA-zh's 保型性/可进性, and 类型保持), so B's choice is defensible
   — the defect is only that B uses three forms of it. *Question:* fix confluence outright;
   for preservation/progress, pick one form and apply it to TOC, heading and roadmap alike.

6. **`revert` → 撤回 in the abstract, 逆转 in the body (D11).** The paper's central verb is
   rendered two ways, and one of them (撤回) is also the rendering of `withdraw`/`retract` in
   §3.2. In the abstract, `the ability to completely revert a component's side effects`
   becomes `彻底撤回该组件所产生的副作用的能力`, which a reader could plausibly take as
   "withdraw" rather than "invert". *Question:* is 撤回 acceptable here, or should the abstract
   match the body's 逆转?

7. **English gloss of an acronym vs Chinese gloss (A).** Most acronyms get
   `中文全称（ACRONYM）` (e.g. `滑动窗口注意力（SWA）`), but `Model Context Protocol（MCP）`
   (A:729) keeps the *English* full name. MCP is a protocol name rather than a concept, so this
   may be intentional. *Question:* is there a rule — product/protocol names keep their English
   expansion, conceptual terms get Chinese — and is it written down? I found it nowhere in
   `TRANSLATION_POLICY.md`.

8. **Reverse glosses `留出（held-out）` (A:1259) and `静默（quiescence）` (B:2666).** In both
   cases the Chinese term is primary and the English is parenthetical — the opposite of A's
   usual convention. It appears where the translator judged the English word more familiar
   than the Chinese coinage. *Question:* intentional? If yes it deserves a glossary column; if
   no, `留出（held-out）` is redundant since `held-out` is standard.

9. **`反应性余效应` in the §3 title (D6).** 响应式 (29×) is clearly the chosen term; the
   section title's 反应性 looks like a one-off. But `反应性的` also appears at B:1303 in what
   may be a *different* sense (reactive rules vs the activating/deactivating/neutral
   classification), which I did not chase down. *Question:* is B:1303 the same `reactive`, or a
   distinct one? If the latter, the glossary needs two entries.

10. **`oracle` → 判定基准 (A:480).** EN is `Existing oracles fall short`; CN is
    `现有判定基准都不够用`. 判定基准 normally reads as "judging criterion/benchmark", a
    reasonable paraphrase of `oracle` in the testing sense, but it collides with 基准 (the
    rendering of `benchmark`, 16×). *Question:* is the collision acceptable, or should `oracle`
    be kept in English or rendered 判定器?

11. **Untranslated module vocabulary inside Chinese sentences (A:938).** `Rule 通过手工逻辑或
    基于模型的裁判来评判一个 segment、context 或 sequence……mask 把命中的内容排除出损失……
    monitor 只记录指标` — five English nouns in one sentence. Readable to an ML engineer, but
    the densest code-switching in the document. *Question:* within house style? Should the
    review pass count it?

12. **Heading numeric prefixes in B.** Body headings carry the OCR prefix
    (`\subsection{1.3. 主要贡献}`), matching A's policy rule "保留 OCR 的数字前缀". But B also
    ships `normalize_heading_levels.py`, and A's normalizer strips the prefix
    (`4.1 Scaling RL Training Computation` → `4.1 扩展 RL 训练算力` → prefix removed later).
    *Question:* was B's prefix intentionally left in? The two examples now differ on the
    intended end state, and a shared review pass needs to know which is correct.

13. **`Mixture-of-Experts` → 专家混合 or 混合专家 (D16)?** A uses 专家混合（MoE） twice.
    The dominant Chinese rendering is **混合专家（MoE）** — IBM 中文, NVIDIA 中文, 智源 AI
    知识树 and datawhale's `base-llm` all use it. 专家混合 is not wrong, it just preserves
    English word order and matches no external source I could find. *Question:* switch to
    混合专家, or keep 专家混合 as a deliberate house choice? It appears only twice, so the
    cost of changing is near zero — which argues for changing it.

14. **`composability` → 组合性 or 可组合性 (D17)?** B uses 组合性 for `composability`
    throughout, including in the title (`时空组合性的编程范式`). 可组合性 is the standard
    (有道词典, 软件学报, and — notably — **both external write-ups of this very paper**:
    53ai.com and a CSDN article both render the title 时空可组合性). The risk is concrete:
    Chinese CS often uses 组合性 for **compositionality**, a different concept. The fix is
    mechanical (组合性 → 可组合性, 73 occurrences) and would align B with how the paper's own
    Chinese-language coverage reads. *Question:* is this worth a global replace, given the
    paper is already delivered?

15. **Should the glossary adopt DeepSeek's i18n classes wholesale?** The
    `deepseek-ai/deepseek-harness` glossary is the only authoritative Chinese house style I
    found for agent-infrastructure vocabulary, and it disagrees with A on four terms:
    `checkpoint` (A: English ×10, standard: 检查点), `prompt` (A: three forms, standard:
    提示词), `agent` (A: 智能体, standard: keep `agent`), `fiber` (B: 纤维, standard: keep).
    *Question:* is DeepSeek's file a reasonable reference for this skill's glossary, or is it
    just one company's preference? If adopted, A needs a normalization pass on `checkpoint`
    and `prompt` regardless of what else is decided — those are internal inconsistencies
    independent of any external standard.

16. **`推测解码` vs `投机解码` — leave both alone?** I flagged this expecting to find an error
    and did not: 推测解码 is the Chinese Wikipedia article title, 投机解码 is what vLLM's
    Chinese docs use, and Baidu Baike describes DFlash as `基于块扩散模型的推测解码技术`.
    Both are current, so A's choice is fine. Recorded here mainly so a future reviewer does
    not "fix" it. *Question:* should the glossary list both forms as acceptable, or pin one?
