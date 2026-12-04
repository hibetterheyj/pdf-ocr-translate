# Kimi K3 技术报告 — 英→中 术语挖掘

Mined from one worked example pair. Every row below was observed in these two files; nothing is
imported from outside knowledge.

- **EN** = `/Users/he/Documents/cn_data_pipeline/.github/skills/pdf-ocr-translate/example/kimi_k3_report/ocr_latex/MinerU_latex_2026_moonshotaikimi-K3_·_hugging_face.tex` (4081 lines)
- **CN** = `/Users/he/Documents/cn_data_pipeline/.github/skills/pdf-ocr-translate/example/kimi_k3_report/translate_latex/main_cn.tex` (2207 lines)

Evidence format `EN:<line> / CN:<line>` means the English phrase is on that EN line and the Chinese
rendering on that CN line. Where a line number was not pinned down, a short quoted snippet is given.
CN line numbers refer to the assembled `main_cn.tex`; `translate_latex/parts/chunk_0*.tex` hold the
same text per section (relevant to Divergence 2).

---

## Translated pairs

### Model architecture

| English | Chinese | area | evidence |
|---|---|---|---|
| Model Architecture | 模型架构 | architecture | `\section{模型架构}` CN:158 |
| delta-rule recurrence | delta-rule 递推 | architecture | `KDA 将 delta-rule 递推 [105, 138] 与逐通道遗忘门` CN:168 |
| channel-wise forget gate | 逐通道遗忘门 | architecture | EN:299 / CN:168 |
| recurrent state | 循环状态 (also 递推状态) | architecture | `递推状态为 \(\mathbf{S}_t\)` CN:168; `循环状态` CN:583 |
| retention factor | 保留因子 | architecture | EN:312 / CN:168 |
| chunkwise parallel form | Chunkwise 并行形式 | architecture | EN:~340 / CN:176 |
| intra-chunk / inter-chunk | chunk 内 / 跨 chunk | architecture | `_ {\text {跨 chunk}}` + `_ {\text {chunk 内}}` CN:190 |
| cumulative decay | 累积衰减 | architecture | EN:~355 / CN:180 |
| lower-bounded decay | 下界衰减 | architecture | EN:~400 / CN:194 |
| full-rank gate | 全秩门控 | architecture | EN:~430 / CN:198 |
| low-rank parameterization | 低秩参数化 | architecture | EN:~429 / CN:198 |
| recency-aware sequence mixing | 近因感知的序列混合 | architecture | EN:464 / CN:228 |
| pseudo-query | 伪 query | architecture | EN:499 / CN:244 |
| expert pool | 专家池 | architecture | EN:551 / CN:270 |
| routed experts | 路由专家 | architecture | EN:553 / CN:270 |
| shared experts | 共享专家 | architecture | EN:556 / CN:270 |
| routing multiplicity | 路由多重度 | architecture | EN:554 / CN:270 |
| gate branch / up branch | 门分支 / 升维分支 | architecture | EN:~637 / CN:308 (Fig. 4 table) |
| smooth cap | 平滑约束 | architecture | EN:~3673 / CN:2070 |
| hard clamping | 硬截断 | architecture | EN:~3705 / CN:2090 |
| auxiliary-loss-based routing | 基于辅助损失的路由 | architecture | EN:~700 / CN:324 |
| auxiliary-loss-free routing | 无辅助损失路由 | architecture | EN:~701 / CN:324 |
| load balancing | 负载均衡 | architecture | EN:~703 / CN:324 |
| dispatch (routing) | 分派 | architecture | `它调节分派而不改变混合权重` CN:330 |
| dispatches (MoE expert fan-out) | 分发 | architecture | `将 z 分发给选中的专家` CN:290 |
| quantile | 分位数 | architecture | EN:~722 / CN:330 |
| margin | margin (kept) | architecture | EN:~731 / CN:334 |
| native multimodal | 原生多模态 | architecture | EN:~777 / CN:350 |
| vision tower | 视觉塔 | architecture | `预训练消融实验中的视觉塔梯度范数` CN:~358 (Fig. 6) |
| Newton–Schulz orthogonalization | Newton–Schulz 正交化 | architecture | EN:~840 / CN:370 |

### Pre-training and data

| English | Chinese | area | evidence |
|---|---|---|---|
| curated corpus | 经过精心筛选的语料库 | data | EN:854 / CN:375 |
| interleaved image–text documents | 图文交错文档 | data | EN:858 / CN:375 |
| rule-based heuristics | 基于规则的启发式方法 | data | EN:864 / CN:377 |
| classifier-based quality scoring | 基于分类器的质量评分 | data | EN:865 / CN:377 |
| ablation studies | 消融实验 | general | EN:866 / CN:377 |
| rephrasing recipe | 重述（rephrasing）方案 | data | EN:867 / CN:377 |
| programmatic multimodal data | 程序化多模态数据 | data | EN:879 / CN:379 |
| Scaling Law | 缩放定律 | general | EN:879 / CN:381 |
| optimal training regime | 最优训练范式 | general | EN:~884 / CN:383 |
| tokens-per-parameter ratio (TPP) | 每参数 token 比（TPP） | pretraining | EN:887 / CN:383 |
| held-out OOD validation data | 留出的 OOD 验证数据 | evaluation | EN:~889 / CN:383 |
| learning rate schedule | 学习率调度策略 | pretraining | EN:~897 / CN:385 |
| Training Recipe | 训练配方 | pretraining | EN:971 / CN:449 |
| post-hoc alignment stage | 事后对齐阶段 | pretraining | EN:~974 / CN:451 |
| grafting a vision encoder | 将视觉编码器嫁接 | pretraining | EN:~973 / CN:451 |
| weight-clipping mechanism | 权重裁剪机制 | pretraining | EN:~980 / CN:453 |
| fuzzy deduplication | 模糊去重 | data | EN:~1005 / CN:461 |
| perceptual hashing | 感知哈希 | data | EN:~1006 / CN:461 |
| cooldown | 冷却（cooldown）阶段 | pretraining | EN:~1010 / CN:461 |

### Post-training / RL

| English | Chinese | area | evidence |
|---|---|---|---|
| cold-start policy | 冷启动策略 | post-training | EN:1040 / CN:473 |
| human-in-the-loop annotation | 人工参与（human-in-the-loop）标注 | data | EN:1045 / CN:473 |
| quantization-aware training (QAT) | 量化感知训练（QAT） | post-training | EN:1051 / CN:473 |
| reasoning effort | 推理努力 | post-training | EN:1058 / CN:120, 477 |
| reasoning effort level | 推理努力级别 | post-training | EN:~1056 / CN:477 |
| faithfulness | 忠实性 | evaluation | EN:~1062 / CN:477 |
| deep research | 深度研究（deep research） | evaluation | EN:1064 / CN:477 |
| long-tail latency | 长尾延迟 | infra | EN:1080 / CN:483 |
| partial rollout | 部分 rollout | post-training | EN:1080 / CN:483 |
| stragglers | 掉队者 | post-training | EN:~1088 / CN:483 |
| data staleness | 数据陈旧性 | post-training | EN:1093 / CN:483 |
| off-policy regime | 离策略（off-policy）状态 | post-training | EN:1095 / CN:483 |
| per-token regularization | 逐 token 正则化 | post-training | EN:1095 / CN:483 |
| anneal | 退火 | general | EN:1110 / CN:485 |
| overthinking | 过度思考 | post-training | EN:1109 / CN:485 |
| Agentic Generative Reward Model (GRM) | 智能体生成式奖励模型（GRM） | post-training | EN:1119 / CN:487 |
| tournament-style group reward | 锦标赛风格…群体奖励 | post-training | EN:1120 / CN:487 |
| binary comparisons | 二值比较 | post-training | EN:1120 / CN:487 |
| rubric | 评分标准（rubric） | evaluation | EN:1124 / CN:487 |
| scorepad | 评分板（scorepad） | evaluation | EN:1126 / CN:487 |
| reward hacking | 奖励黑客（reward hacking） | post-training | EN:1127 / CN:487 |
| verbosity control | 冗长度控制 | post-training | EN:1127 / CN:487 |
| Multi-Teacher On-Policy Distillation (MOPD) | 多教师在线策略蒸馏（MOPD） | post-training | EN:1133 / CN:489 |
| stop-gradient | 停止梯度 | post-training | EN:~1150 / CN:497 |
| advantage signals | 优势信号 | post-training | EN:~1151 / CN:497 |
| dense reward signal | 密集奖励信号 | post-training | EN:~1153 / CN:497 |
| train–inference mismatch | 训练与推理之间的不匹配 | post-training | EN:~1177 / CN:501 |
| draft model | 草稿模型 | inference | EN:1179 / CN:503 |
| multi-token-prediction (MTP) layer | 多 token 预测（MTP）层 | inference | EN:1180 / CN:503 |
| backbone block | 主干块 | architecture | EN:1180 / CN:503 |
| speculative decoding | 推测解码 | inference | EN:~1200 / CN:509 |
| acceptance rate | 接受率 | inference | EN:~1201 / CN:509 |
| lossless speculative sampling | 无损推测采样 | inference | EN:~1203 / CN:509 |
| KL-divergence surrogate | KL 散度代理目标 | inference | EN:~1207 / CN:509 |
| white-box environments | 白盒环境 | post-training | EN:1227 / CN:517 |
| agent harness | 智能体框架（harness） | post-training | EN:~1232 / CN:521 |
| subagents | 子智能体 | post-training | EN:~1236 / CN:521, 958 |
| knowledge graph | 知识图谱 | data | EN:~1252 / CN:525 |
| directed acyclic graph | 有向无环图 | data | EN:~1256 / CN:527 |
| atomized concept | 概念已经足够原子化 | data | EN:~1266 / CN:527 |
| verifiable problems | 可验证问题 | evaluation | EN:1294 / CN:535 |
| kernel optimization tasks | 内核优化任务 | post-training | EN:1315 / CN:539 |
| fused giant kernels | 融合巨型内核 | post-training | EN:~1316 / CN:539 |
| CUDA graph replay | CUDA 图重放 | post-training | EN:~1330 / CN:541 |
| living environments | 活环境（living environments） | post-training | EN:~1350 / CN:545 |
| Autonomous Execution Tasks (AET) | 自主执行任务（AET） | post-training | EN:1358 / CN:547 |
| verify-in-the-loop | 验证闭环（verify-in-the-loop） | post-training | EN:1362 / CN:549 |
| oracle | 神谕（oracle） | post-training | EN:~1374 / CN:551 (Fig. 10) |
| hidden verifier | 隐藏验证器 | post-training | EN:~1378 / CN:549 |
| model-based judging | 模型评判 | evaluation | EN:~1395 / CN:555 |

### Infrastructure / distributed training

| English | Chinese | area | evidence |
|---|---|---|---|
| Algorithm-System Co-Design | 算法-系统协同设计 | infra | EN:1424 / CN:565 |
| fused kernels | 融合 Kernel | infra | EN:1429 / CN:567 |
| tensor parallelism (TP) | 张量并行 | infra | EN:~1474 / CN:575 |
| intra-device / cross-device | 设备内 / 跨设备 | infra | EN:~1482 / CN:575 |
| prefix scan | 前缀扫描 | infra | EN:~1535 / CN:589 |
| Pipeline Parallelism (PP) | 流水线并行 | infra | EN:1546 / CN:597 |
| virtual stages (VP) | 虚拟阶段（VP） | infra | EN:1546 / CN:597 |
| Expert Parallelism (EP) | 专家并行 | infra | EN:1546 / CN:597 |
| gradient sharding | 梯度分片 | infra | EN:1547 / CN:597 |
| redundant experts | 冗余专家 | infra | EN:1576 / CN:611 |
| integer linear programming (ILP) | 整数线性规划（ILP） | infra | EN:~1600 / CN:617 |
| zero-copy communication | 零拷贝通信 | infra | EN:~1603 / CN:619 |
| permute/unpermute operator | permute/unpermute 算子 | infra | EN:~1604 / CN:619 |
| sync-free execution with static shapes | 静态形状下的免同步执行 | infra | EN:~1617 / CN:621 |
| workload-aware scheduler | 工作负载感知的调度器 | infra | EN:~1629 / CN:621 |
| group GEMM | 分组 GEMM | infra | EN:~1670 / CN:627 |
| checkpointing | checkpointing (kept) | infra | EN:~1685 / CN:629 |
| out-of-memory (OOM) | 显存不足（OOM） | infra | EN:~1696 / CN:631 |
| peer-to-peer (P2P) | 点对点（P2P） | infra | EN:~1710 / CN:635 |
| Decoupled Encoder Process (DEP) | 分离编码器进程（DEP） | infra | EN:1743 / CN:641 |
| co-located RL training | 共置 RL 训练 | infra | EN:~1760 / CN:649 |
| external KV-cache pool | 外部 KV 缓存池 | inference | EN:~1790 / CN:651 |
| preemption | 抢占 | inference | EN:~1797 / CN:651 |
| cache hit rate | 缓存命中率 | inference | EN:~1797 / CN:651 |
| eviction | 淘汰 | inference | EN:~1805 / CN:653 |
| write-through | 写通 | inference | EN:~1807 / CN:653 |
| throttling | 节流 | inference | EN:~1820 / CN:657 |
| reference model | 参考模型 | post-training | EN:~1835 / CN:659 |
| off-policy model | 非策略模型 | post-training | EN:~1834 / CN:659 |
| sandbox runtime | 沙箱运行时 | infra | EN:~1823 / CN:663 |
| microVM | microVM (kept) | infra | EN:~1831 / CN:665 |
| high-fidelity isolation | 高保真隔离 | infra | EN:~1840 / CN:667 |
| copy-on-write | 写时复制 | infra | EN:~1868 / CN:671 |
| memory overcommit ratio | 内存超分比 | infra | EN:~1870 / CN:671 |

### Inference and online serving

| English | Chinese | area | evidence |
|---|---|---|---|
| Inference and Online Serving | 推理与在线服务 | inference | EN:1871 / CN:677 |
| prefix cache | 前缀缓存 | inference | EN:1883 / CN:681 |
| paged pool | 分页池 | inference | EN:1883 / CN:681 |
| prefill/decode disaggregation | 预填充/解码分离 | inference | EN:~1910 / CN:685 |
| chunked prefill | 分块预填充 | inference | EN:~1930 / CN:689 |
| state traffic | 状态流量 | inference | EN:~2040 / CN:707 |
| sequence parallelism (SP) | 序列并行（SP） | infra | EN:~2062 / CN:711 |
| collectives | 集合通信 | infra | EN:~2066 / CN:711 |
| dequantization | 反量化 | infra | EN:~2095 / CN:717 |
| Fleet-Level Scheduling | 集群级调度 | inference | EN:2093 / CN:723 |
| cache-aware affinity scheduling | 缓存感知的亲和调度 | inference | EN:~2100 / CN:725 |
| consistent hashing | 一致性哈希 | inference | EN:~2113 / CN:725 |
| failover | 故障切换 | inference | EN:~2116 / CN:725 |
| budget-based admission control | 基于预算的准入控制 | inference | EN:~2126 / CN:727 |
| time to first token (TTFT) | 首 token 延迟（TTFT） | evaluation | EN:~2133 / CN:727 |
| starve | 饿死 | inference | EN:~2098 / CN:723 |
| burst | 突发流量 | inference | EN:~2100 / CN:723 |

### Evaluation

| English | Chinese | area | evidence |
|---|---|---|---|
| benchmark suite | 基准测试套件 | evaluation | EN:2143 / CN:737 |
| capability axes | 能力维度 | evaluation | EN:2144 / CN:737 |
| state-of-the-art | 最先进的 | general | EN:2172 / CN:765 |
| proprietary models | 闭源模型 | general | EN:2172 / CN:765 |
| fallback behaviors | fallback 行为 | evaluation | EN:~2175 / CN:765 |
| maximum reasoning effort | 最大推理努力 | evaluation | EN:2178 / CN:765 |
| tool augmentation | 工具增强 | evaluation | EN:~2230 / CN:774 |
| harness | harness (kept) | evaluation | EN:~2192 / CN:778 |
| performance gates | 性能门限 | evaluation | EN:~2207 / CN:778 |
| anti-cheat validators | 反作弊验证器 | evaluation | EN:~2208 / CN:778 |
| judge | 评判 | evaluation | EN:~2215 / CN:782 |
| context-compaction strategy | 上下文压缩策略 | evaluation | EN:~2220 / CN:782 |
| refusal behavior | 拒绝行为 | evaluation | EN:~2233 / CN:786 |
| criterion pass rate | 标准通过率 | evaluation | EN:~2242 / CN:788 |
| state-of-the-art results | 最优（SOTA）结果 | general | EN:2344 / CN:912 |
| blind expert judgment | 盲审专家评判 | evaluation | EN:~2422 / CN:948 (Table 4) |
| agent swarms | 智能体集群 | evaluation | EN:~2412 / CN:956 |
| orchestrate | 编排 | evaluation | EN:~2412 / CN:956 |
| in-context learning | 上下文学习 | evaluation | EN:~2408 / CN:955 |
| hallucination rate | 幻觉率 | evaluation | EN:~2432 / CN:968 (Table 3 note) |
| vulnerability discovery | 漏洞发现 | evaluation | EN:2571 / CN:1101 |
| exploit development | 漏洞利用开发 | evaluation | EN:2572 / CN:1101 |
| heap out-of-bounds write | 堆越界写入 | evaluation | EN:~2600 / CN:1109 |
| remote denial-of-service primitive | 远程拒绝服务原语 | evaluation | EN:~2604 / CN:1109 |
| privilege-escalation primitive | 提权原语 | evaluation | EN:~2609 / CN:1109 |
| hardening | 加固 | evaluation | EN:~2618 / CN:1113 |
| expert-hours | 专家小时 | evaluation | EN:~2631 / CN:1117 |
| exploit chain | 漏洞利用链 | evaluation | EN:~2643 / CN:1121 |
| control-flow hijacking | 控制流劫持 | evaluation | EN:~2644 / CN:1121 |
| data-only attack | 纯数据攻击 | evaluation | EN:~2644 / CN:1121 |
| arbitrary code execution | 任意代码执行 | evaluation | EN:~2660 / CN:1125 |
| lower bound on capability | 能力下限 | evaluation | EN:~2662 / CN:1127 |
| crowdsourced human-preference arenas | 众包人类偏好竞技场 | evaluation | EN:~2682 / CN:1172 |
| per-task cost | 单任务成本 | evaluation | EN:~2691 / CN:1187 |
| cost-efficiency frontier | 成本效率前沿 | evaluation | EN:~2760 / CN:1230 |
| checkpoint (model ckpt) | 检查点 | general | EN:~2812 / CN:1292 (`Kimi K3 的早期检查点`) |
| decode throughput | 解码吞吐量 | inference | EN:~2845 / CN:1300 |
| arithmetic intensity | 算术强度 | general | EN:~2860 / CN:1308 |
| subagents | 子代理 | general | EN:~2885 / CN:1344 |

### Appendix / chat template

| English | Chinese | area | evidence |
|---|---|---|---|
| alignment tax | 对齐代价 | post-training | EN:~4006 / CN:2199 |
| decoding friendliness | 解码友好性 | inference | EN:~4008 / CN:2199 |
| grammar-constrained enforcers | 语法约束执行器 | inference | EN:~4009 / CN:2199 |
| constrained decoding | 约束解码 | inference | EN:~4015 / CN:2199 |
| one-shot options | 单次选项 | post-training | EN:~4033 / CN:2201 |
| channels | 通道 | post-training | EN:~4042 / CN:2203 |
| generation prefix | 生成前缀 | inference | EN:~4045 / CN:2203 |
| thinking mode / instruct mode | 思考模式 / 指令模式 | post-training | EN:~4046 / CN:2203 |
| preserved thinking | 保留式思考 | post-training | EN:~4049 / CN:2203 |
| fallback block | 回退块 | post-training | EN:~4062 / CN:2205 |

### General academic phrasing

| English | Chinese | area | evidence |
|---|---|---|---|
| We introduce | 我们提出 | general | EN:117 / CN:120 |
| We propose | 我们提出 | general | EN:1575 / CN:611 |
| We prove | 我们证明 | general | EN:~1592 / CN:615 |
| approximately 2.5 improvement | 提升了约 2.5 倍 | general | EN:123 / CN:120 |

---

## Kept in English

Terms the translator left untranslated. "First-occurrence gloss?" asks whether the first appearance in
CN pairs the Chinese term with the English in parentheses.

| term | category | first-occurrence gloss? | evidence |
|---|---|---|---|
| Mixture-of-Experts | architecture | no — English kept as-is | `一个拥有 2.8 万亿参数的 Mixture-of-Experts 模型` CN:120 |
| MoE | architecture | n/a (abbrev. throughout) | `Stable LatentMoE 将路由专家空间扩展到 896 个专家` CN:136 |
| Kimi Delta Attention (KDA) | architecture | yes — `Kimi Delta Attention (KDA) [63]` CN:136 | EN:121 / CN:136 |
| Attention Residuals (AttnRes) | architecture | yes — `Attention Residuals (AttnRes) [57]` CN:136 | EN:122 / CN:136 |
| Stable LatentMoE / Gated MLA / Hybrid Attention / Per-Head Muon | architecture | no — section titles kept English | CN:162, 164, 268, 368 |
| Multi-head Latent Attention (MLA) | architecture | English kept, not glossed to Chinese | EN:443 / CN:226 |
| Quantile Balancing (QB) | architecture | yes — `Quantile Balancing (QB)` CN:270 | CN:270 |
| Sigmoid Tanh Unit GLU (SiTU-GLU) | architecture | yes | CN:274 |
| No Position Encoding (NoPE) | architecture | English kept, not glossed | EN:461 / CN:228 |
| SwiGLU / GLU / Swish / sigmoid / tanh / Softplus | architecture | no | CN:194, 302 |
| RoPE / YaRN | architecture | no | `RoPE 频率基或应用 YaRN` CN:228 |
| SigLIP / MoonViT-V2 / MoonViT-3D | architecture | no | CN:354 |
| XTML (eXtensible Token Markup Language) | post-training | yes — `基于 XTML 的对话模板（可扩展 Token 标记语言；详见 § F）` CN:473 | EN:1047 / CN:473 |
| SFT / RL / QAT / MOPD / MTP / GRM / AET | post-training | yes — each glossed at first use | CN:471, 473, 487, 489, 503, 547 |
| DeepSeek Sparse Attention (DSA) | architecture | yes — `DeepSeek Sparse Attention (DSA)` CN:1290 | EN:~2805 / CN:1290 |
| WSD (Warmup Stable Decay) | pretraining | English kept, not glossed | EN:895 / CN:385 |
| TPP (tokens-per-parameter ratio) | pretraining | yes — `每参数 token 比（TPP）` CN:383 | EN:887 / CN:383 |
| KCP (KDA Context Parallelism) | infra | yes — `KDA 上下文并行（KCP）` CN:587 | EN:~1516 / CN:587 |
| PP / EP / CP / TP / DP / SP / VP / VPP | infra | yes — each glossed | CN:567–711 |
| DEP (Decoupled Encoder Process) | infra | yes — `分离编码器进程（DEP）` CN:641 | EN:1743 / CN:641 |
| ILP / OOM / TTFT | infra | yes — `整数线性规划（ILP）` CN:617, `显存不足（OOM）` CN:631, `首 token 延迟（TTFT）` CN:727 | CN:617, 631, 727 |
| SLO | inference | **no gloss** while TTFT in the same sentence is glossed | CN:727 |
| FLOPs / FLOP/byte / TFLOPS / Elo | general | no | CN:479, 1308, 1290, 1172 |
| GEMM / matmul / CUTLASS / Triton / cuBLAS / NCCL / PTX / MLIR / CUDA | infra | no (PTX expanded in EN only) | CN:621, 1294 |
| all-reduce / all-gather / reduce-scatter / P2P / gather-KV | infra | no | CN:589, 711, 635 |
| KV-cache / prefix cache | inference | no | CN:226, 681 |
| microVM / Firecracker / QEMU / OverlayBD / NVMe / DRAM | infra | no | CN:665, 1115, 671 |
| warp / lane / epilogue / makespan / roofline | infra | no | CN:717, 621, 715, 541 |
| block / chunk / tile / token | architecture | no | CN:160, 176, 194 |
| rank / micro-batch / harness / rollout | infra | no | CN:589, 613, 521, 483 |
| latent / logit / margin / dispatch / checkpointing | architecture | no | CN:270, 174, 334, 627, 629 |
| fallback / cyberguard / oracle / schema | evaluation | oracle glossed, others not | CN:551, 765, 2205 |
| Win / Tie / Lose (table header) | evaluation | no | EN:~2445 / CN:~1000 |
| All benchmark names (GPQA Diamond, HLE-Full, DeepSWE, BrowseComp, OSWorld, Terminal-Bench 2.1, τ 3-Banking, …) | evaluation | no | CN:737–760 |
| All model names (Claude Fable 5, GPT-5.6 Sol, GLM-5.2, Kimi K3, …) | evaluation | no | CN:765 |
| Tool/framework names (Kimi Code, Claude Code, Codex, OpenClaw, Hermes, Gmail, Notion, Slack, Canvas) | post-training | no | CN:521, 545 |
| Anthropic / OpenAI / NIST / CAISI / Artificial Analysis / Vals AI | evaluation | no | CN:1101, 1125, 1170 |
| Think / response / tools (channel names) | post-training | no | CN:2203 |
| [open] / [sep] / [close] / [end_of_msg] | post-training | no | CN:2199 |

---

## Divergences

Same English term rendered differently in different places.

1. **`scaling efficiency` → 扩展效率 vs 缩放效率.** Abstract, intro and architecture all use
   `扩展效率` (CN:120, 136, 146, 160). But inside the *Scaling Law* section the same phrase becomes
   `缩放效率` (`带来了相对于 Kimi K2 约 2.5 倍的缩放效率提升` CN:383) and again in the Fig. 7 caption
   (`Kimi K3 相比 Kimi K2 实现了 2.5 倍的缩放效率提升` CN:389). `scaling law` itself is consistently
   `缩放定律`. So the translator aligned `scaling efficiency` to `缩放定律` locally and left
   `扩展效率` everywhere else — both variants survive in the same document, ~250 lines apart.

2. **`long-horizon` → 长期 vs 长周期 vs 长时间跨度.** Counts: 长期 ×5, 长周期 ×10, 长时间跨度 ×2.
   `长期` clusters in the abstract/intro/conclusion (`长期编程、智能体、知识、推理和视觉任务` CN:122,
   142, 1350); `长周期` in the post-training and infra bodies (`长周期智能体场景` CN:473, `长周期任务`
   CN:483, `长周期个人助理任务` CN:545); `长时间跨度` once in the KAET description (CN:958). The
   abstract/body split lines up with the chunk files (`chunk_01_abstract_intro.tex` vs
   `chunk_04_posttraining.tex`), suggesting separate translation passes.

3. **`kernel` → 内核 vs Kernel.** 内核 ×28 / Kernel ×28, split almost exactly by section.
   Post-training and case studies use `内核` (`内核优化任务` CN:539, `GPU 内核优化` CN:1290, `内核任务`
   CN:477, `内核 panic` CN:667). Infrastructure uses `Kernel` (`高性能 KDA Kernel` CN:567, `融合 Kernel`
   CN:573, `规划 Kernel` CN:617, `高性能 Kernel` CN:703). The section title 4.2.4 is `内核优化任务`
   (CN:539) while 5.4.2 is `高性能 Kernel` (CN:703).

4. **`checkpoint` → checkpoint vs 检查点.** checkpoint ×22 (infra: `checkpoint 和恢复` CN:669,
   `KDA checkpoint` CN:693) but 检查点 ×1, in the case study about a model weight checkpoint
   (`Kimi K3 的早期检查点` CN:1292).

5. **`state-of-the-art` → 最先进的 vs 最优（SOTA）.** Baselines: `最先进的闭源和开源模型`
   (EN:2172 / CN:765). Results: `取得了最优（SOTA）结果` (EN:2344 / CN:912). Same English adjective, two
   renderings, one of which introduces an abbreviation the English never used.

6. **`subagent` → 子智能体 vs 子代理.** 子智能体 ×2 in the internal-eval list
   (`组织或委派给子智能体` CN:958) and the white-box RL environment (CN:521); 子代理 ×1 in the case
   study (`使用超过 20 个并发子代理` CN:1344).

7. **`harness` → harness (kept) vs 智能体框架（harness）(glossed).** First use in post-training is
   glossed (`使用单一固定的智能体框架（harness）进行训练` CN:521); every later use in Evaluations keeps
   bare `harness` (`在以下三种智能体 harness 之一中进行评测` CN:778, `各模型使用的 harness 见 Harness 列`
   CN:968). The gloss is not carried forward, so a reader meeting `harness` at CN:778 has no anchor.

8. **`backbone` → backbone (kept) vs 主干网络 / 主干块.** Kept as `backbone` in architecture
   (`单一共享 backbone` CN:350, `在整个 backbone 中重复` CN:164); translated as `共享主干网络`
   (CN:~453) and `主干块` (CN:503).

9. **`MoE` → kept English vs 混合专家模型.** `Mixture-of-Experts` is kept in the abstract
   (CN:120, 136) and `MoE` is used 49 times, but the Conclusion renders it in Chinese:
   `一个开放的 2.8 万亿参数混合专家模型` (CN:1350).

10. **`block` → block (kept) vs 块.** Architecture keeps `block` (`每个 block 包含 3 个 KDA 层` CN:164;
    23 + 11 occurrences). Elsewhere it is translated: `物理块` / `哈希块` (CN:687–699), `块表示` (CN:629),
    `块大小` (CN:1300), `模型块缓冲区` (CN:635). The KV-cache allocation unit is `物理块` while the
    model-architecture `block` is not translated at all.

11. **`dispatch` → three renderings.** 分派 for the QB routing sense (`它调节分派而不改变混合权重`
    CN:330); 分发 for MoE expert fan-out (`将 z 分发给选中的专家` CN:290, `专家分发和合并` CN:605,
    `自动分发` CN:573); and bare `dispatch` for the operator name in memory-efficient MoE
    (`我们仅保存 dispatch 操作的输入` CN:627, `通过重新计算 dispatch 来恢复` CN:627). Three different
    strategies for one English word inside §5.2.2 alone (CN:627 has both `dispatch` and `分组 GEMM`).

12. **`latent` → latent vs 潜在.** Kept as `latent` in architecture (`latent 向量` CN:226,
    `latent 空间` CN:270, `latent GEMM` CN:715); translated as `潜在` in Table 1 (`潜在 MoE 维度` CN:402)
    and in MXFP4 QAT (`潜在 MoE 投影` CN:501).

13. **`reasoning effort level` → 推理努力级别 vs 推理努力程度.** 级别 ×8, 程度 ×2
    (`在不同推理努力程度下培养领域专用专家` CN:467 vs `每个推理努力级别为每个领域训练一个单独的专家`
    CN:477). Both inside §4.

14. **`attention residual` case/translation drift.** The method name stays English
    (`Attention Residuals (AttnRes)`, `Block AttnRes`), but a paragraph heading inside the
    memory-efficiency section lowercases and semi-translates it: `内存高效 Attention Residual。
    对于 attention residual，我们设计了一个…` (CN:629).

15. **Section-title policy is inconsistent.** Some EN titles are translated
    (`Model Architecture`→模型架构 CN:158, `Native Vision`→原生视觉 CN:348, `Pre-Training`→预训练
    CN:371, `Inference and Online Serving`→推理与在线服务 CN:677), others kept verbatim
    (`Hybrid Attention` CN:162, `Kimi Delta Attention` CN:166, `Gated MLA` CN:224,
    `Attention Residuals` CN:240, `Stable LatentMoE` CN:268, `Normalized LatentMoE` CN:298,
    `Sigmoid Tanh Unit GLU` CN:302, `Quantile Balancing` CN:322, `Per-Head Muon` CN:368). The two
    rules collide inside one section: §2.4 is `原生视觉` while §2.1 is `Hybrid Attention`.

16. **Heading-level drift.** In the CN file `Coding Capability and Experience` and
    `General Agent Experience` are promoted from `\subsubsection` to `\subsection` (CN:940, 951) while
    their sibling `Capability Evaluation` stays `\subsubsection` (CN:932), so the CN TOC differs from
    the EN TOC. Similarly `Contributions` becomes `\section{贡献者名单}` (CN:1909) and appendices B–F
    become unnumbered `\section` rather than `\subsection` (CN:2068–2195).

---

## Resolutions (2026-12)

All eighteen questions were settled. Numbering matches the deleted question list (`git log -p -- glossary-mining/kimi_k3.md` for the originals). Where a rule landed in `skill/pdf-ocr-translate/references/glossary.md`, the section is named.

1. **The 闭源 mapping is wrong even though it is consistent.** `proprietary` ×14 → `闭源` ×14 is a clean fold of two distinct concepts, and consistency does not make it right: the glossary keeps 专有 for `proprietary` and 闭源 for `closed-source` (§2.7). It reads correctly *here* only because this report's proprietary set happens to be closed models — that accident is exactly why the fold propagates silently.

2. **推理努力 is out; 思考强度 is the house form.** 努力 is not idiomatic for the ML sense of effort, and it is the document's most pervasive coinage (18+ occurrences), so it also drags `思考努力` and `努力条件训练` with it. §3① already rules 思考强度 on official grounds — this record is where that rule came from.

3. **`思考努力` and `达到最大值` are both literalisms.** The sentence wants 把思考强度拉到 max 或 xhigh: 思考强度 rather than 努力, and "拉到" rather than 达到最大值, because `maxed out` is colloquial for "pushed to the top setting", not for numerical saturation.

4. **扩展效率 is canonical, and it deliberately disagrees with 缩放定律.** `scaling` is 扩展 when it means "doing more of it" and 缩放 inside the fixed term 缩放定律; forcing one form across both makes the law unreadable. The abstract is right; §3④ records the intentional split so a later consistency pass does not "fix" it.

5. **The Kernel/内核 split is drift, not intent** — `内核优化任务` and `高性能 Kernel` denote the same object, so no product-name escape applies. `kernel` stays English (§1.6); 内核 is deprecated.

6. **状态流量 → 状态读写量.** 流量 reads as network traffic, and this is memory bandwidth for the recurrent state; the grader is whether a systems reader can tell *which* traffic it is. Now in §2.5 with 状态流量 as the banned variant.

7. **掉队者 → 慢节点.** Straight literal nominalization of `stragglers`; 慢节点 is what distributed-systems Chinese actually uses, and the literal form costs the reader a beat every time. §2.5.

8. **饿死 → 得不到调度.** The scheduling sense is correct but the word is colloquial and slightly violent for a latency paragraph; the replacement states the mechanism instead of the metaphor. §2.5 with 饿死 banned.

9. **神谕 is the wrong register, and the answer is to keep `oracle` English.** 参考实现 and 预言机 both import a different concept (an implementation, a blockchain oracle); 判定基准 collides with `benchmark`. Keeping English is the only rendering that cannot be misread (§2.8, and §6.1 records the decision).

10. **`scorepad` stays English, glossed 评分板 once; `rubric` → 评分细则.** A coined Chinese term for source jargon that the paper itself treats as a proper object is a net loss; 评分标准 is what a rubric is *not* — a rubric is the specific grid. §1.7 and §2.6.

11. **验证闭环 is kept, 人工参与 is the drift.** The collision is only apparent: `human-in-the-loop` → 人在回路 is the settled form (§2.6), and two different loop constructions may legitimately use two strategies as long as each is stable. What was wrong here is that the noun phrase was used attributively without a bracket; the fix is grammatical, not lexical.

12. **长程 wins over both 长期 and 长周期.** Neither of the two observed forms is the right word: `long-horizon` is about the length of a task/reasoning span, which 长程 says and 长期 (temporal duration) and 长周期 (cycle length) do not. The abstract/body split is real but secondary — both sides needed replacing (§2.7).

13. **原生多模态 wins; `Mixture-of-Experts` → 混合专家（MoE）.** 原生视觉 narrows the claim to vision when the model is natively multimodal. On MoE: Chinese sources (IBM, NVIDIA, 智源, datawhale) uniformly say 混合专家, and 专家混合 preserves English word order for no gain — §2.1 bans it.

14. **Yes, there is a rule, and it is the mechanism/component line in §1.7.** The MoE *routing step* is a mechanism → 路由; the memory-efficient MoE *operator* is a component → keeps English, glossed 分发 once. That is why `dispatch` appears both translated and untranslated in one document without contradiction. 分派 is banned.

15. **`fallback` is a kept term; 回退 belongs to `rollback`.** So `fallback` stays English and `fallback block` → 回退块 is the drift, not the model to generalise. §2.4 now carries the row — and note 兜底 was *not* banned, because using a judge as a 兜底 is ordinary Chinese.

16. **`SLO` was an oversight → 服务等级目标（SLO）**, per §1.4's rule that acronyms get a Chinese expansion at first occurrence unless they are protocol names. `TTFT` in the same paragraph is the model to follow.

17. **Keep three distinct words, and do not coin 页块.** The objects *are* different (a cache entry, a hash bucket, a scheduling unit) and the paper distinguishes them; what a reader needs is the parent noun spelled out each time — KV 缓存块 / 哈希块 / block — not a fourth coinage. §1.7.

18. **The coverage worry is right and now has a checklist item.** 4081 EN lines against 2207 CN lines is plausible for Chinese density, but plausibility is not verification. §5.2 now asks for a length-normalized spot check: sample ten English paragraphs, count the Chinese sentences, and treat a ratio below 0.8 as a dropped paragraph. The references block collapsing is expected and is not evidence either way.
