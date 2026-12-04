# 大模型技术报告中译术语表

> 供翻译 subagent 与审校使用。本表是**规定**，不是观察记录：翻译时按「推荐译法」写，审校时按「禁用变体」查。
>
> 覆盖范围：LLM 技术报告（模型架构、预训练、后训练/RL、推理服务、分布式基础设施、评测、数据、安全），第 2.8 节为视觉语言模型（VLM）词汇。第 2.7 节另收通用学术用语，可用于非 LLM 论文。
>
> 数据来源：本 skill 的六个示例（Kimi K3、DeepSeek V4、DeepSeek-V4.1-Flash、MAI-Thinking-1、MiMo-V2.6、Spatiotemporal Composability）逐文件对照挖掘，每条都可在示例中找到出处。附录记录了挖掘方式。

## 目录

- [0. 怎么用这份表](#0-怎么用这份表)
- [1. 保留英文（不译）](#1-保留英文不译)
- [2. 术语对照（译成中文）](#2-术语对照译成中文)
  - 2.8 视觉语言模型（VLM）
- [3. 高频易错词](#3-高频易错词)
- [4. 文体与格式约定](#4-文体与格式约定)
- [5. 审校清单](#5-审校清单)
- [6. 本表未定项](#6-本表未定项)
- [附录：挖掘方式与机器可读约定](#附录挖掘方式与机器可读约定)

---

## 0. 怎么用这份表

### 0.1 优先级

**厂商官方中文文档 > 本表 > 逐字直译。**

这一条有实例支撑。DeepSeek-V4.1-Flash 的初稿把 `reasoning effort` 直译为「推理努力」，后来对照 DeepSeek 官方中文文档（`api-docs.deepseek.com/zh-cn/guides/thinking_mode/`，章节名即「思考模式开关与思考强度控制」）改为**思考强度**，49 处回改并固化成 `refine_terminology.py`。同族的 DeepSeek V4 报告没有这道 pass，于是在同一份文档里留下了四种写法。

所以：**翻译某个厂商的模型报告前，先查该厂商自己的中文文档和发布说明**；有官方口径就用官方口径，并在回执里注明来源。本表是官方口径缺失时的默认值。

**一个已知的具体出处**：`deepseek-ai/deepseek-harness` 的 `docs/i18n/terminology.md` 是 DeepSeek 官方维护的中英术语表，带「禁止译法」列，是这套词汇目前最接近行业标准的一份口径。它把词分三类：

| 类别 | 处理 | 例 |
|---|---|---|
| 保留英文 | 原样 | `harness`、`agent`、`agent harness`、`agent loop`、`fiber`、`mock`、`KV Cache`、`subagent`、`schema`、`worktree` |
| 保留缩写 | 原样 | ACP、API、CLI、LLM、MCP、RAG、SDK、SSE |
| 译成中文 | 见右 | `checkpoint`→检查点、`prompt`→提示词、`system prompt`→系统提示词、`turn`→轮次、`sandbox`→沙箱、`runtime`→运行时、`context`→上下文、`session`→会话、`stale`→陈旧、`replay`→回放 |

两点要注意：

1. **它是产品文档口径，不是论文口径。** 产品文档面向使用者，倾向把通用词译出；论文正文面向研究者，保留原词更常见。两者可以不同，别把产品词表硬套到论文上。
2. **它的切分与本表 §1.6 不一致**：它保留 `KV Cache` 英文、但把 `checkpoint`→检查点、`prompt`→提示词。本表 §1.6 把这三个都归入保留英文。翻译 DeepSeek 自家材料时以官方为准；翻别家材料时按 §1.6，并在回执里说明选了哪边。

### 0.2 三类术语

| 类别 | 处理 | 位置 |
|---|---|---|
| 专有标识（模型名、基准名、缩写、工具名） | **保留英文**，首现给中文全称 | [§1](#1-保留英文不译) |
| 领域概念（有settled中文译名的） | **译成中文**，全篇统一 | [§2](#2-术语对照译成中文) |
| 代码与系统层词汇（kernel、checkpoint…） | **保留英文** | §1.6 |

### 0.3 首现括注规则

缩写与机制名**只在首次出现时**给中文全称，之后一律用裸缩写：

```latex
第一个出现：滑动窗口注意力（SWA）
之后：SWA 与 GA 交错排布
```

反向括注（中文 + 括号补英文原词）只在中文译名比原文更难懂时使用，例如「留出（held-out）」「静默（quiescence）」。这是例外，不是常规。

**已知问题**：首现括注断链。Kimi K3 在正文首现处给了「智能体框架（harness）」，后面 Evaluations 章节直接写裸 `harness`，读者第二次遇到时已无锚点。MiMo-V2.6 更彻底——策略文件写明 `rollout（保留英文，首次可注「采样展开」）`，成品里 110 处 `rollout` 一处注都没有。分块翻译时首现位置会落在某个 chunk 里，其他 chunk 的译者看不见——所以**首现括注应由合并后的一遍 pass 统一补**，不要指望各 chunk 各自判断。

---

## 1. 保留英文（不译）

### 1.1 模型 / 厂商 / 产品

一律保留英文原名，不译、不缩写成中文：

`Kimi K3` · `Kimi K2` · `DeepSeek-V4.1-Flash` · `DeepSeek-V4-Pro` · `MAI-Thinking-1` · `MiMo-V2.6` · `Qwen3.5-9B` · `Claude Fable 5` · `Claude Opus 5` · `GPT-5.6 Sol` · `GLM-5.3` · `Sonnet 4.6`；厂商名同此。

### 1.2 基准与评测集

`AIME 2026` · `GPQA Diamond` · `HLE` · `MMLU-Pro` · `C-Eval` · `BBH` · `BBEH` · `DROP` · `LiveCodeBench` · `SWE-bench Verified` · `Terminal-Bench 2.1` · `DeepSWE v1.1` · `BrowseComp` · `OSWorld` · `SimpleQA-Verified` · `LongBench-V2` · `MMMU-Pro` · `DocVQA` · `MathArena Apex 2025` · `HumanEval` · `GSM8K` —— 数量级远超此列，**凡是评测集名一律不译**。

其中两类容易误译，单独点出：

- **基准名里的普通英文词不要译。** `Terminal Bench`、`Agents' Last Exam`、`CyberGym`、`JobBench`、`Toolathlon-Verified` 都是专有名词，不是描述性短语。
- **基准名的版本号连写。** `DeepSWE v1.1`、`Terminal-Bench 2.1`、`GDPval-AA 2.1`。

### 1.3 指标写法

`Pass@1` · `average@3` · `Mean@5` · `Resolved` · `F2P` / `P2P`（fail-to-pass / pass-to-pass）· `Elo` · `BPB` · `NLL` · `TTFT` —— 原样保留，包括 `@` 和大小写。

但**描述性指标名要译**：`throughput`→吞吐，`latency`→延迟，`pass rate`→通过率，`win rate`→胜率，`acceptance rate`→接受率，`cache hit rate`→缓存命中率。

### 1.4 缩写（首现给中文全称）

按 §0.3 给一次中文全称，之后用裸缩写：

| 缩写 | 中文全称 |
|---|---|
| MoE | 混合专家 |
| MLA | 多头潜在注意力 |
| GQA | 分组查询注意力 |
| SWA | 滑动窗口注意力 |
| MTP | 多 token 预测 |
| RL / SFT / RLHF | 强化学习 / 监督微调 / 基于人类反馈的强化学习 |
| GRPO / PPO | 组相对策略优化 / 近端策略优化 |
| OPD / MOPD | 同策略蒸馏 / 多教师在线策略蒸馏 |
| QAT | 量化感知训练 |
| CED | 因果编码器-解码器 |
| TP / DP / PP / EP / CP | 张量并行 / 数据并行 / 流水线并行 / 专家并行 / 上下文并行 |
| MFU | 模型 FLOP 利用率 |
| OOM | 显存不足 |
| WAL | 预写日志 |
| RSI | 递归自我改进 |

**例外**：协议名与产品名的英文全称优先于中文全称。`MCP` 写成 `Model Context Protocol（MCP）` 而不是中文展开——它是一个协议的名字，不是概念。

### 1.5 框架 / 工具 / 硬件

`PyTorch` · `Triton` · `CUDA` · `CUTLASS` · `NCCL` · `SGLang` · `vLLM` · `Ray` · `Kubernetes` · `DeepEP` · `EPLB` · `Muon` · `AdamW` · `FlashAttention`；硬件 `H100` · `GB200` · `NVL72` · `NVLink` · `InfiniBand` · `NVMe` · `RDMA` · `HBM` · `SSD`；系统 `Firecracker` · `QEMU` · `eBPF` · `AppArmor`。

集合通信原语一律不译：`all-reduce` · `all-gather` · `reduce-scatter` · `all-to-all`。

### 1.6 代码与系统层词汇 —— 一律保留英文

**这是本表的明确裁定**：以下词在中文技术报告里保留英文，不译成中文。

理由：这类词有两种用法——作为算子/接口/产物的名字（保留英文），和作为普通名词（可译）。二分法听起来精确，实际执行时每个译者都要逐处判断，判断标准又不一致，结果就是同一份文档里劈成两半。Kimi K3 里 `kernel` 恰好 **28 次「内核」对 32 次 `Kernel`**，按章节整齐劈开：正文写「内核优化任务」，基础设施章节写「高性能 KDA Kernel」——两个章节标题互相矛盾。MAI-Thinking-1 是 23 次「内核」，MiMo-V2.6 则几乎全译。统一成保留英文，这个漂移就没有生存空间。

| 英文（保留） | 类别 | 出现的中文译法（应一律改回英文） |
|---|---|---|
| token | 计量单位 | 词元 |
| kernel | 计算算子 | 内核 |
| checkpoint | 模型 / 训练产物 | 检查点 |
| rollout | RL 训练回路 | 推演 |
| logit | 模型输出 | 对数几率 |
| micro-batch | 训练批次 | 微批 |

> **与 DeepSeek 官方口径的三处冲突**（外部核实过，见 §0.1）：DeepSeek 官方 i18n 词表保留 `KV Cache` 英文，但把 `checkpoint`→**检查点**、`prompt`→**提示词**。本表反向：`checkpoint` 保留英文、`KV cache`→**KV 缓存**。按 §0.1 的优先级，**翻译 DeepSeek 自家材料时从官方**；翻其他厂商时按本表。这条分歧没有被"解决"，它取决于你把这段文字读成产品文档还是论文——两种读法都成立，所以两套口径都留在这里。

以下词同样保留英文，但其中文形式在别的语境里也合法，**不列入自动检查**，只供人工核对：

`block` · `chunk` · `tile` · `latent` · `rank` · `dispatch` · `padding` · `seed` · `worker` · `payload` · `driver` · `packer` · `prompt`（见 [§6](#6-本表未定项)）

> **已知张力**：`latent` 的「潜在」、`rank` 的「秩」、`dispatch` 的「分发」在中文里都有独立含义（潜在风险、矩阵秩、任务分发），全局 grep 会大量误报。这类词靠审读，不靠脚本。
>
> **`harness` 单列**：本表把它归入保留英文，但六个示例的做法分成两派——MiMo-V2.6 译「脚手架」71 次、DeepSeek-V4.1-Flash 译 38 次，Kimi K3 与 MAI 则基本保留英文；形式化方法那篇统一译「框架」（它唯一一处「脚手架」译的是 `scaffolding tools`，不是 `harness`）。同一 skill 下两套约定并存。它与 `scaffold`→脚手架 是近义词，若把「脚手架」列为禁用变体会与 `scaffold` 的译法自相矛盾，所以**不进自动检查**，需在审读时按文档判断。

### 1.7 组件名 / 模式名 / 标签常量

架构组件名、内部模块名、API 状态、模式名一律保留英文，包括引号与下划线：

`Harness Pool` · `Sample Mixer` · `Agent Loop` · `Predictive Rollout Dispatch`；`Full` / `Reindex` / `Reuse`；`Init` / `Available` / `Impaired`；`CONFIDENT_CORRECT` / `NOT_ATTEMPTED`；`` ``golden'' `` · `` ``no-GPU'' ``。

---

## 2. 术语对照（译成中文）

每节表格三列：**英文 | 推荐译法 | 禁用变体**。禁用变体一列的「、」分隔项会被 `scripts/check_terminology.py` 拾取为检查规则；留空表示只做推荐、不做检查。

### 2.1 模型架构

| 英文 | 推荐译法 | 禁用变体 |
|---|---|---|
| Mixture-of-Experts (MoE) | 混合专家（MoE） | 专家混合 |
| residual stream | 残差流 | |
| residual connections | 残差连接 | |
| sliding window attention | 滑动窗口注意力 | |
| dense attention | 稠密注意力 | 密集注意力 |
| sparse attention | 稀疏注意力 | |
| speculative decoding | 推测解码 | 投机解码 |
| draft model | 草稿模型 | 起草模型 |
| drafter | 起草器 | |
| multi-token prediction | 多 token 预测 | 多词元预测 |
| cross-layer KV cache reuse | 跨层 KV 缓存复用 | |
| load balancing | 负载均衡 | 负载平衡 |
| routed / shared experts | 路由专家 / 共享专家 | |
| expert capacity | 专家容量 | |
| token dropping | token 丢弃 | 词元丢弃 |
| quantization-aware training | 量化感知训练 | |
| model architecture | 模型架构 | |
| vision encoder | 视觉编码器 | |
| projector | 投影器 | |

### 2.2 预训练与数据

| 英文 | 推荐译法 | 禁用变体 |
|---|---|---|
| pre-training / mid-training / post-training | 预训练 / 中期训练 / 后训练 | 预训练阶段、训练中期 |
| scaling law | 缩放定律 | 规模定律 |
| scaling efficiency | 扩展效率 | 缩放效率 |
| tokens-per-parameter ratio | 每参数 token 比 | |
| learning rate schedule | 学习率调度 | |
| warmup | 预热 | 暖机 |
| cosine schedule | 余弦调度 | cosine 调度 |
| weight decay | 权重衰减 | |
| gradient norm clipping | 梯度范数裁剪 | 梯度范数截断 |
| gradient accumulation | 梯度累积 | |
| stochastic rounding | 随机舍入 | |
| loss spike | 损失尖峰 | |
| held-out | 留出 | |
| over-trained | 超出最优配比训练 | 过度训练 |
| data mixture | 数据配比 | 数据混合 |
| data curation | 数据整理 | 数据策展 |
| decontamination | 去污染 | 净化 |
| fuzzy deduplication | 模糊去重 | |
| boilerplate removal | 样板内容去除 | |
| quality tiers | 质量分层 | |
| quality bin | 质量分箱 | 质量分档 |
| knowledge cut-off | 知识截止日期 | |
| synthetic data | 合成数据 | |

### 2.3 后训练与强化学习

| 英文 | 推荐译法 | 禁用变体 |
|---|---|---|
| reinforcement learning | 强化学习 | |
| reasoning effort | **思考强度** | 推理努力、推理强度、推理开销、推理力度、思考努力 |
| effort level / tier | 思考强度档位 | 推理努力级别、推理努力程度、努力档位、努力层级 |
| effort value | 强度值 | 努力值 |
| thinking budget | 思考预算 | |
| thinking mode | 思考模式 | |
| on-policy / off-policy | 同策略 / 离策略 | 在策略、非策略 |
| on-policy distillation | 同策略蒸馏 | 在策略蒸馏 |
| distillation | 蒸馏 | |
| teacher / student | 教师 / 学生 | |
| policy | 策略 | |
| advantage | 优势 | |
| importance sampling ratio | 重要性采样比率 | |
| clip / clipping | 裁剪 | |
| entropy | 熵 | |
| reward model | 奖励模型 | |
| reward hacking | 奖励作弊 | 奖励攻击、奖励劫持、奖励黑客、奖励操纵 |
| reward shaping | 奖励塑形 | |
| rubric | 评分细则 | 评分准则、评估准则 |
| grader / grading | 评分器 / 评分 | 打分器 |
| verifier | 校验器 | 验证器 |
| trajectory | 轨迹 | |
| scaffold | 脚手架 | |
| sandbox | 沙箱 | 沙盒 |
| cold start | 冷启动 | |
| partial rollout | 部分 rollout | |
| staleness | 陈旧度 | 陈旧性 |
| reference model | 参考模型 | |
| length penalty | 长度惩罚 | |
| pass rate | 通过率 | |
| credit assignment | 信用分配 | |

### 2.4 推理与在线服务

| 英文 | 推荐译法 | 禁用变体 |
|---|---|---|
| KV cache | KV 缓存 | KV Cache、KV cache |
| prefill / decode | 预填充 / 解码 | |
| prefix cache | 前缀缓存 | |
| cache hit / miss | 缓存命中 / 未命中 | |
| eviction | 淘汰 | |
| chunked prefill | 分块预填充 | |
| throughput | 吞吐 | |
| latency | 延迟 | |
| long-tail latency | 长尾延迟 | |
| time to first token | 首 token 时间 | 首 token 延迟 |
| arithmetic intensity | 算术强度 | |
| preemption | 抢占 | |
| failover | 故障切换 | |
| throttling | 节流 | |
| constrained decoding | 约束解码 | |
| acceptance rate | 接受率 | |
| inference engine | 推理引擎 | |

### 2.5 分布式与基础设施

| 英文 | 推荐译法 | 禁用变体 |
|---|---|---|
| data / tensor / pipeline / expert parallelism | 数据 / 张量 / 流水线 / 专家并行 | |
| context parallelism | 上下文并行 | |
| communication-computation overlap | 通信-计算重叠 | |
| zero-copy communication | 零拷贝通信 | |
| sharding | 分片 | |
| recomputation | 重计算 | |
| activation checkpointing | 激活检查点 | |
| offloading | 卸载 | |
| pinned host memory | 锁页主机内存 | |
| fault tolerance | 容错 | |
| hot standby | 热备 | |
| determinism | 确定性 | |
| bitwise reproducibility | 按位可复现性 | |
| control plane / data plane | 控制面 / 数据面 | |
| blast radius | 爆炸半径 | |
| placement engine | 放置引擎 | |
| NUMA domain | NUMA 域 | |
| provenance | 溯源 | |
| data staleness | 数据陈旧性 | |
| stragglers | 慢节点 | 掉队者 |
| starve | 得不到调度 | 饿死 |
| in-house | 自研 | |

### 2.6 评测与安全

| 英文 | 推荐译法 | 禁用变体 |
|---|---|---|
| evaluation | 评测 | 评估 |
| evaluation setup | 评测设置 | 评估设置 |
| benchmark | 基准（首现）；之后裸「基准」 | |
| baseline | 基线 | |
| ablation study | 消融实验 | |
| state of the art | 最先进（SOTA） | 业界先进、最新水平 |
| judge / judging | 评判 / 评判器 | 裁判、判定器 |
| ground truth | 标准答案 | 参考答案、真实前缀 |
| instruction following | 指令遵循 | 指令跟随 |
| reasoning-intensive | 推理密集型 | |
| long context | 长上下文 | |
| long-horizon | 长程 | 长周期、长时程、长时间跨度 |
| world knowledge | 世界知识 | |
| hallucination rate | 幻觉率 | |
| refusal | 拒答 | |
| over-refusal | 过度拒答 | 过度拒绝 |
| jailbreak | 越狱 | |
| red teaming | 红队测试 | |
| sycophancy | 谄媚 | |
| attack success rate | 攻击成功率 | |
| factuality | 事实性 | |
| helpfulness | 有用性 | 有益性、帮助性 |
| robustness | 鲁棒性 | 稳健性 |
| steerability | 可引导性 | |
| instruction hierarchy | 指令层级 | |
| unsafe compliance | 不安全合规 | |
| side-by-side evaluation | 并排评测 | 并排评估 |
| inter-annotator agreement | 评分者一致性 | |
| confidence interval | 置信区间 | |

### 2.7 通用学术用语

非 LLM 论文（例如形式化方法、PL 方向）同样适用。

| 英文 | 推荐译法 | 禁用变体 |
|---|---|---|
| we propose / we introduce / we develop | 我们提出 / 我们引入 / 我们开发 | |
| we formalize / we define / we prove | 我们形式化 / 我们定义 / 我们证明 | |
| Introduction | 引言 | |
| Preliminaries | 预备知识 | |
| Related Work | 相关工作 | |
| Contributions | 主要贡献 | |
| Discussion / Conclusion | 讨论 / 结论 | |
| future work | 未来工作 | |
| ablation | 消融实验 | |
| trade-off | 权衡 | 取舍 |
| end-to-end | 端到端 | |
| from scratch | 从零 | |
| bottleneck | 瓶颈 | |
| Theorem / Lemma / Corollary / Definition | 定理 / 引理 / 推论 / 定义 | |
| Proof. | 证明. | |
| iff | 当且仅当 | |
| i.e. / e.g. | 即 / 例如 | |
| Section N / Figure N / Table N | 第 N 节 / 图 N / 表 N | |
| composability | 可组合性 | |
| confluence | 合流性 | 汇合、汇合性 |
| preservation / progress | 保持性 / 进展性 | |

> `composability` 不要写成「组合性」：中文里「组合性」通常对应 **compositionality**，是另一个概念（整体的意义由部分决定），且丢掉「可」字承载的模态。本 skill 里那篇形式化方法论文的标题，中文外部报道一致写作「时空**可组合性**」。
>
> `confluence` 在重写系统文献里的标准译名是「合流性」（《重写系统和的合流性》《半正则重写系统及其合流性》），「汇合」是少数派。
>
> `preservation`/`progress` 在 PL 文献里有三套并行译法（保持性/进展性、保型性/可进性、类型保持），都成立；要保证的是**同一份文档内只出现一套**。
>
> `speculative decoding` 的「推测解码」（中文维基）与「投机解码」（vLLM 中文文档）都是现行译法，属自由变体而非对错。本表选「推测解码」只为全文统一。

---

### 2.8 视觉语言模型（VLM）

来源：Molmo3 报告（`example/molmo3_report/`）——本表第一个视觉模型报告，前六个示例均为
LLM 报告。逐条证据见 `glossary-mining/molmo3.md`（file:line）。

| 英文 | 推荐译法 | 禁用变体 |
|---|---|---|
| pointing | 指向（pointing） | 点选、指点 |
| visual grounding | 视觉定位（grounding）；机制细节可保留原文 | 接地 |
| affordance | 可供性（affordance） | 功能可供性 |
| surface normal | 表面法线 | 面法线（仅「平面法线」= plane normal 时合法） |
| field of view (FoV) | 视场角（FoV） | 视野角、场视角 |
| multi-view | 多视角 | 多重视角 |
| referring expression | 指代表达 | 引用表达式 |
| embodied reasoning | 具身推理 | 实体推理 |
| spatial reasoning | 空间推理 | |
| camera intrinsics | 相机内参 | 相机参数 |
| occlusion / occluded | 遮挡 / 被遮挡 | 遮蔽 |
| out-of-frame | 出画（out-of-frame） | 出框 |
| not visible / visibility | 不可见 / 可见性 | |
| anchor | 锚点 | |
| calibration（相机） | 标定 | |
| calibration（置信度阈值） | 校准 | |
| specialist (model) | 专用模型 | 专家模型、特化模型 |
| open-weight / fully open | 开放权重 / 全开放 | 开源权重 |
| abstention / abstain | 弃答 | 放弃作答（拒答保留给 refusal） |
| oracle | oracle（保留英文） | 神谕 |

> **标定/校准之分**：同一个 calibration，相机场景用 标定（CV 惯例），模型置信度阈值
> 场景用 校准。两者在 Molmo3 译文里从不混用；判断标准是语境（「已标定相机」vs
> 「oracle 校准」）。
>
> **模型输出 token 保留英文**：`not_visible`、`out_of_frame`、`occluded`、
> `<SEG_MASK>`、`<PATCH>` 等接口 token 是模型输出格式，译文改了就失真。
> 示例输入输出（附录定性示例的 prompt）整体保留英文。

## 3. 高频易错词

按「改起来最贵」排序。前四个是真实事故。

**① `reasoning effort` → 思考强度**
六个示例出现四种译法：思考强度 22、推理努力 18、推理强度 12、推理开销/推理力度 3。这是全表最该先查的一条。见 §0.1 的官方口径规则。

**② `token` → token（不译）**
DeepSeek V4 早期草稿一半章节写「词元」、一半写 `token`（part1: 34 对 0；part1b: 0 对 18），而 DeepSeek-V4.1-Flash、Kimi K3、MiMo 一律保留 `token`。本表裁定保留英文。

**③ `kernel` / `checkpoint` / `rollout` → 保留英文**
三者都在语料里按章节劈开。MAI-Thinking-1 是唯一一个系统翻译它们的报告（检查点 51、推演 38、内核 23），其余报告以保留英文为主。见 §1.6。

**④ `state of the art` → 最先进（SOTA）**
出现过「最先进水平」「业界先进」「最新水平」「最优（SOTA）结果」四种。DeepSeek-V4.1-Flash 用「业界先进」描述能力、用「最先进」描述边界，读起来像弱化，很可能不是本意。

**⑤ `evaluation` → 评测**
与 `评估` 混用。MAI-Thinking-1 是 101 对 58，同一份文档里「第 4 章 评测」与「2.7 评估与同期模型对比」并存。

**⑥ `judge` → 评判 / 评判器**
出现过「裁判」（正文）、「评判器」（附录）、「判定器」（安全节）三种。Kimi K3 用「评判」，「裁判」仅 1 处。

**⑦ `helpfulness` → 有用性**
MAI-Thinking-1 里三种并存：有用性 8、有益性 6、帮助性 3，且同一节标题与正文不一致。

**⑧ `long-horizon` → 长程**
出现过「长期」「长周期」「长时程」「长时间跨度」四种，Kimi K3 与 MAI 各占一半。

**⑨ 数字单位的歧义写法**
`shortened training time by about 1.1x` 直译成「缩短了约 1.1×」在中文里读作缩短 110%，逻辑上不可能。写成「降至 1/1.1」或「提速约 10%」。同类 `N×` 句式（1.06×、1.03×）全文多处。

**⑩ 首现括注断链**
见 §0.3。分块翻译的固有缺陷，需在合并后补一遍。

---

## 4. 文体与格式约定

- **标点**：中文正文用全角（，。；：（）），公式、英文短语、代码内保持半角。原文是英文，OCR 出的 ASCII 逗号要统一转全角（DeepSeek-V4.1-Flash 一轮修了 86 处）。
- **图表引用**：`图 3`「表 1」，半角数字，数字前后不加空格。`Figure X:` → `图 X:`，`Table X:` → `表 X:`。
- **段落**：保留原文章段划分与换行结构，不重排、不合并。
- **标题**：保留 OCR 的数字前缀（`\subsection{4.1. 组件}`），由 `normalize_heading_levels.py` 统一剥除。多行标题先合并成一行。
- **不做的事**：不增删内容，不加译者按语，不写「值得注意的是」「总而言之」这类填充，不做事实性改写。
- **保持克制**：不要把一个英文词拆成两个中文词来「顺一顺」，那正是漂移的来源。

---

## 5. 审校清单

### 5.1 跑脚本

在**合并之后**跑，不要逐 chunk 跑——分块漂移只有合并后才看得见。

```bash
python3 scripts/check_terminology.py \
    --paths main_cn.tex parts/ \
    --ignore-glob 'build*' --ignore-glob '*POLICY*' --ignore-glob '*refs*'
```

- `--glossary` 默认取本 skill 自带的这份表，通常不用传。
- 输出 `文件:行号 [术语] 命中「变体」 -> 应为「推荐」`，退出码 1 表示有命中。
- `--json` 给出机器可读结果，便于接到其他流程。
- `--ext` 控制扫描的文件后缀（默认 `.tex,.md,.txt`），避免扫到翻译工程的辅助脚本——那些脚本的职责正是**列出**本表要查的变体（见 `refine_terminology.py`），扫它们纯属噪声。
- `--exclude-line-regex` 是误报的逃生口，见 §5.3。

每一处命中要么回改、要么确认保留；发布前不应留下未确认的命中。

**参考量级**：拿这套规则扫六个示例，共命中 381 行。`evaluation`（评测/评估）六份报告全部中招，是最高频的一类；`checkpoint`/`kernel` 集中在 MAI-Thinking-1 与 Kimi K3 这两份系统性翻译了底层词汇的报告里。

### 5.2 人工确认（脚本覆盖不到）

- [ ] 全文**同一个英文词**是否只有一种译法？（脚本只看见已登记的变体，新变体要人工发现）
- [ ] 缩写**首现**是否给了中文全称？第二次出现是否已改用裸缩写？
- [ ] 每个「保留英文」的词，是否真的保留了英文？（脚本只查登记过中文变体的那几个）
- [ ] 标题层与正文层是否用词一致？（本表多处事故出在标题/正文或 TOC/正文的分歧上）
- [ ] TOC 与正文标题是否一致？（Spatiotemporal Composability 有 4 处不一致，其中「汇合」对「合流性」是两个不同的词）
- [ ] 数字、百分比、参数规模是否与源 PDF 逐一对上？
- [ ] 是否残留 `??`、`\n`、`\$`、Markdown 反引号等 OCR 混入字符？
- [ ] 厂商是否有官方中文文档？有则以官方口径为准，并在回执注明来源。

### 5.3 已知的脚本盲区

- **`内核` 会误报 OS 语义。** 非计算内核（`Linux 内核`、内核态）与计算 kernel 同形。实测在形式化方法论文里误报 1 处。用 `--exclude-line-regex 'Linux 内核'` 排除。
- **翻 DeepSeek 自家材料时，`检查点`/`提示词` 会误报。** DeepSeek 官方 i18n 词表把 `checkpoint`→检查点、`prompt`→提示词，与 §1.6「保留英文」相反（见 §0.1 与 §1.6 末尾的冲突说明）。按 §0.1 的优先级，这种情况下官方口径优先，脚本的命中属预期误报——用 `--exclude-line-regex '检查点|提示词'` 或直接 `--glossary` 指向一份按官方口径调整过的副本。
- **`检查点` / `推演` / `词元` 在别的领域也合法**（数据库检查点、军事推演）。LLM 报告里罕见，跨领域文档需人工过一遍。
- **命中按行计，不是按出现次数计。** 一行里同一术语出现 5 次只报 1 次。
- **脚本只认识已登记的变体。** 全新的错误译法不会被发现——这是人工审读仍然必要的原因。
- **分块翻译造成的漂移不会自愈**：多个 chunk 各译各的，合并后才发现不一致。合并后必须跑一遍 §5.1，必要时对整份文档做一遍术语对齐 pass（参考 DeepSeek-V4.1-Flash 的 `refine_terminology.py`：有序的、
  上下文锚定的替换规则，而不是全局 regex；每条规则写成重跑时无事可做，保证幂等）。
- **标题与 TOC 是两处独立产物**，都可能各自漂移。

---

## 6. 本表未定项

以下条目语料证据势均力敌，或涉及本表未覆盖的取舍。已给出推荐值，但**推翻成本很低，欢迎按需调整**。

| 项 | 语料现状 | 本表推荐 | 说明 |
|---|---|---|---|
| `prompt` | MiMo 正文保留 `prompt`、后文译「提示」；MAI 译「提示词」 | 保留 `prompt` | 译「提示」会与 `hint`、`system prompt` 撞词。若选「提示词」需全文回改 |
| `harness` | MiMo 71× 脚手架；DeepSeek-V4.1-Flash 38× 脚手架；Kimi/MAI 基本保留英文 | 保留 `harness` | 与 `scaffold`→脚手架 冲突，故不进自动检查 |
| `robustness` | MAI 稳健 7 / 鲁棒 7，正好各半 | 鲁棒性 | 「稳健」在金融语境更常见 |
| `oracle` | Kimi 译「神谕」（语域不对）、MiMo 译「判定基准」 | 参考实现 | 「判定基准」会与 `benchmark`→基准 撞词 |
| `open-weight` / `closed-weight` | 「开放权重/封闭权重」与「开源/闭源权重」并存 | 开放权重 / 封闭权重 | `closed-weights` 指权重未公开，不等于 `closed-source` |
| `climb`（MAI 核心隐喻） | 摘要「爬升」10×，正文标题「攀登」36× | 攀登 | 全文核心隐喻，不一致会削弱贯穿性 |
| `evaluation` 例外 | 「评估」在部分语境（如「评估与同期模型对比」）更顺 | 评测 | 若保留例外，需在本文档登记例外规则 |

---

## 附录：挖掘方式与机器可读约定

### A.1 数据来源

本表的每一行都来自六份**逐文件对照**（英文 OCR LaTeX ↔ 中文译文，逐条带 `file:line` 证据），没有凭常识补译名。六份报告的术语取向并不一致，冲突处的取舍依据是：**多数报告 + 已被政策或脚本固化的那条**。例如 `reasoning effort` 取 DeepSeek-V4.1-Flash 的官方口径，因为它是唯一既有官方来源、又已写进 `refine_terminology.py` 的做法。

三个示例自带 `translate_latex/TRANSLATION_POLICY.md` 术语表，它们彼此的分歧本身就是本表的输入之一。

原始挖掘记录存放在本仓库的 `glossary-mining/`（不在 skill 包内，供维护本表时回查）：

| 文件 | 覆盖 |
|---|---|
| `deepseek.md` | DeepSeek V4 + DeepSeek-V4.1-Flash |
| `kimi_k3.md` | Kimi K3 |
| `mai_thinking_1.md` | MAI-Thinking-1 |
| `mimo_and_st.md` | MiMo-V2.6 + 形式化方法那篇，另含一节**外部核实**（对照 DeepSeek 官方 i18n 词表、PLFA-zh、中文维基、vLLM 中文文档等） |

**改动本表时的规矩**：加一条术语前先在挖掘记录里查该词的实际用法与分歧，别只凭语感。删一条禁用变体前，先确认它在别的语境里不合法——§5.3 列了三类已知误报。

### A.2 机器可读约定

`scripts/check_terminology.py` **直接解析本文件**，不另设词表，避免两处维护漂移。约定的表头：

| 用途 | 表头（必须逐字一致） |
|---|---|
| 保留英文 | `| 英文（保留） | 类别 | 出现的中文译法（应一律改回英文） |` |
| 术语对照 | `| 英文 | 推荐译法 | 禁用变体 |` |

- 「禁用变体」列留空 = 只推荐、不检查。
- 多个禁用变体用 `、` 分隔。
- 修改表头会静默停掉对应检查——改表头前先看脚本的 `HEADER_*` 常量。
