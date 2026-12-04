# DeepSeek V4 / V4.1-Flash — mined EN→ZH terminology

Mined from two worked examples of the `pdf-ocr-translate` skill. Every row was observed in the
files; nothing is supplied from outside knowledge. Line numbers are 1-based and refer to the file
named in the `evidence` cell.

**File keys used below**

| Key | Absolute path |
|---|---|
| `A-EN` | `/Users/he/Documents/cn_data_pipeline/.github/skills/pdf-ocr-translate/example/deepseek_v4_report/ocr_latex/DeepSeek_V4_ocr_latex.tex` |
| `A-CN/front` | `.../deepseek_v4_report/translate_latex/parts/frontmatter_cn.tex` |
| `A-CN/p1` | `.../deepseek_v4_report/translate_latex/parts/part1_cn.md` |
| `A-CN/p1a` | `.../deepseek_v4_report/translate_latex/parts/part1a_cn.md` |
| `A-CN/p1b` | `.../deepseek_v4_report/translate_latex/parts/part1b_cn.md` |
| `A-CN/p2` | `.../deepseek_v4_report/translate_latex/parts/part2_cn.md` |
| `A-CN/p3` | `.../deepseek_v4_report/translate_latex/parts/part3_cn.md` |
| `A-CN/p4` | `.../deepseek_v4_report/translate_latex/parts/part4_cn.md` |
| `A-CN/concl` | `.../deepseek_v4_report/translate_latex/parts/conclusion_cn.md` |
| `A-CN/appx` | `.../deepseek_v4_report/translate_latex/parts/appendix_b_captions_cn.tex` |
| `B-EN` | `.../deepseek_v4_1_flash_report/ocr_latex/DeepSeek_V41_ocr_latex_v2.tex` |
| `B-CN` | `.../deepseek_v4_1_flash_report/translate_latex/main_cn.tex` |

**Caveat on example A.** A's Chinese is not one coherent document: `parts/` holds several
independently translated chunks plus two overlapping drafts of the introduction/architecture
(`part1_cn.md` vs `part1a_cn.md`). Terms differ *between chunks of the same report*, so many
"divergences" below are really chunk-to-chunk drift rather than deliberate style. B is a single
merged `main_cn.tex` and is far more internally consistent — it also ships an explicit
`TRANSLATION_POLICY.md` with a prescribed term table, and a `refine_terminology.py` post-pass
that rewrote 推理努力 → 思考强度.

---

## Translated pairs

| English | Chinese | area | evidence |
|---|---|---|---|
| Mixture-of-Experts (MoE) | 混合专家（MoE） | architecture | `A-CN/front:12` "混合专家（MoE）语言模型"; `B-CN:140` "多模态混合专家（Mixture-of-Experts，MoE）" |
| Mixture-of-Experts (MoE) | 专家混合（MoE） | architecture | `A-CN/p1a:42` "对于专家混合（MoE）组件"; `A-CN/p2:5` "专家混合（MoE）可以通过专家并行（EP）加速" |
| Compressed Sparse Attention (CSA) | 压缩稀疏注意力（CSA） | architecture | `A-CN/p1a:7` "结合压缩稀疏注意力（CSA）和重度压缩注意力（HCA）" |
| Heavily Compressed Attention (HCA) | 重度压缩注意力（HCA） | architecture | `A-CN/p1a:7`; heading `A-CN/p1b:124` "2.3.2. 重度压缩注意力" |
| Compressed Sparse Attention 2 (CSA2) | 压缩稀疏注意力 2（CSA2） | architecture | `B-CN:144` "压缩稀疏注意力 2（Compressed Sparse Attention 2，CSA2）" |
| Manifold-Constrained Hyper-Connections (mHC) | 流形约束超连接（mHC） | architecture | `A-CN/p1a:35`; `B-CN` heading "单遍 mHC" |
| Hyper-Connections (HC) | 超连接（HC） | architecture | `A-CN/p1a:53` "与朴素的超连接（HC）（Zhu et al., 2025）相比" |
| Causal Encoder-Decoder (CED) | 因果编码器-解码器（CED） | architecture | `B-CN:141`; heading `B-CN:319` |
| residual stream | 残差流 | architecture | `A-CN/p1a:55` "标准 HC 将残差流的宽度扩展为原来的 \(n_{hc}\) 倍"; `B-CN:450` |
| residual connections | 残差连接 | architecture | `A-CN/front:12` "增强传统残差连接的流形约束超连接" |
| residual mapping | 残差映射 | architecture | `A-CN/p1a:68` "将残差映射矩阵 \(B_l\) 约束到双随机矩阵流形" |
| doubly stochastic matrices (Birkhoff polytope) | 双随机矩阵流形（Birkhoff polytope） | architecture | `A-CN/p1a:68` |
| spectral norm | 谱范数 | architecture | `A-CN/p1a:74` "映射矩阵的谱范数（spectral norm）被限制在 1 以内" |
| non-expansive | 非扩张的 | architecture | `A-CN/p1a:74` "残差变换是非扩张的" |
| Sinkhorn-Knopp algorithm | Sinkhorn-Knopp 算法 | architecture | `A-CN/p1a:121` "通过 Sinkhorn-Knopp 算法实现" |
| Sinkhorn balancing | Sinkhorn 平衡 | architecture | `B-CN:583` "用基于动量的更新配合 Sinkhorn 平衡来优化 Engram embedding" |
| grouped output projection | 分组输出投影 | architecture | `A-CN/p1b:112` "我们设计了分组输出投影策略" |
| Multi-Query Attention (MQA) | Multi-Query Attention (MQA) | architecture | `A-CN/p1b:92` "以 Multi-Query Attention (MQA) (Shazeer, 2019) 的方式" |
| sliding window attention (SWA) | 滑动窗口注意力（SWA） | architecture | `A-CN/p1b:197`; `B-CN:164` |
| dense attention | 稠密注意力 | architecture | `A-CN/p1a:7` "但保持稠密注意力"; `A-CN/p3:19` "使用稠密注意力对模型进行预热" |
| compression rate | 压缩率 | architecture | `A-CN/p3:13` "我们将压缩率 \(m\) 设为 4" |
| KV entry | KV 条目 | architecture | `A-CN/p1b:5` "压缩的 Key-Value 条目"; `A-CN/p2:151` |
| head dimension | 头维度 | architecture | `A-CN/p3:13` "将 indexer 头维度 \(c^I\) 设为 128" |
| query heads | 查询头 | architecture | `A-CN/p3:13` "将查询头数 \(n_h\) 设为 64" |
| routed / shared experts | 路由专家 / 共享专家 | architecture | `A-CN/p3:13` "1 个共享专家和 256 个路由专家" |
| Hash routing | 哈希路由 | architecture | `A-CN/p3:13` "前 3 个 MoE 层使用哈希路由策略" |
| cross-layer KV cache reuse | 跨层 KV 缓存复用 | architecture | `B-CN:144` "在压缩稀疏注意力 2…中结合了跨层 KV 缓存复用" |
| candidate pool | 候选池 | architecture | `B-CN:410` "第一个被分配为 Full 模式的层构建一个候选池" |
| conditional memory | 条件记忆 | architecture | `B-CN:213` "集成 Engram…条件记忆模块"; `B-CN:558` |
| speculative decoding | 推测解码 | architecture | `B-CN:215` "引入了 DSpark…推测解码架构"; `B-CN:564` |
| draft generation | 草稿生成 | architecture | `B-CN:215` "半自回归草稿生成与置信度调度的验证" |
| multi-token prediction (MTP) | 多 Token 预测（MTP） | architecture | `A-CN/p1a:35` "Multi-Token Prediction（MTP）模块" |
| multi-token prediction depth | 多词元预测深度 | architecture | `A-CN/p3:13` "多词元预测深度设为 1" |
| residual-stream mixing | 残差流混合 | architecture | `B-CN:307` "Single-Pass mHC…改进了残差流混合方式" |
| activation memory traffic | 激活内存访问量 | architecture | `B-CN:212` "激活内存访问量减半" |
| pre-normalization | 预归一化 | architecture | `B-CN:500` "把 \(\mathcal{F}_l\) 中的预归一化算在内" |
| contraction over n | 归约 | architecture | `B-CN:479` "Residual update, contraction over n" → "残差更新不需要跨隐藏维度做归约" |
| vision encoder | 视觉编码器 | architecture | `B-CN:311` "多模态输入通路由一个视觉编码器和一个 MLP 投影器组成" |
| MLP projector | MLP 投影器 | architecture | `B-CN:311`; `B-CN:735` |
| visual embeddings | 视觉嵌入 | architecture | `B-CN:299` "将图像转换为视觉嵌入" |
| modality-specific load balancing | 模态特定的负载均衡 | architecture | `B-CN:307` "为图像和文本 token 引入了模态特定的负载均衡" |
| pre-training | 预训练 | pretraining | `A-CN/p3:1` heading "预训练"; `B-CN:720` |
| post-training | 后训练 | pretraining | `A-CN/p4:1` heading "后训练"; `B-CN:820` |
| data construction | 数据构建 | data | `A-CN/p3:3` heading "数据构建"; `B-CN:722` |
| data curation | 数据整理 | data | `A-CN/p3:5` "特别强调长文档数据整理"; `B-CN:1365` "数据整理与合成策略" |
| data curation | 数据策展 | data | `B-CN:724` "文本数据策展。" (same report, different heading-vs-body wording) |
| model collapse | 模型塌缩 | data | `A-CN/p3:5` "从而降低模型塌缩的风险 (Zhu et al., 2024)" |
| agentic data | 智能体式数据 | data | `A-CN/p3:5` "在中期训练阶段引入智能体式数据" |
| mid-training phase | 中期训练阶段 | data | `A-CN/p3:5` |
| long-tail knowledge | 长尾知识 | data | `A-CN/p3:5` "提升其对不同文化中长尾知识的捕捉能力" |
| tokenization | 分词 | data | `A-CN/p3:7` "在分词方面，我们在 DeepSeek-V3 分词器的基础上" |
| special tokens | 特殊词元 | data | `A-CN/p3:7` "引入了少量用于上下文构造的特殊词元" |
| vocabulary size | 词表大小 | data | `A-CN/p3:7` "仍将词表大小保持为 128K" |
| best-fit packing | 最佳适配打包 | data | `B-CN:730` "我们进一步增强了最佳适配打包（best-fit packing）算法" |
| hidden dimension | 隐藏维度 | pretraining | `A-CN/p3:13` "隐藏维度 \(d\) 设为 4096" |
| expansion factor | 扩展因子 | pretraining | `A-CN/p3:13` "扩展因子 \(n_{hc}\) 设为 4" |
| load balancing | 负载均衡 | pretraining | `A-CN/p3:19` "对于无辅助损失的负载均衡" |
| training instability | 训练不稳定性 | pretraining | `A-CN/p3:23` heading "缓解训练不稳定性" |
| rollback | 回滚 | pretraining | `A-CN/p3:25` "尽管简单的回滚可以暂时恢复训练状态" |
| outliers | 离群值 | pretraining | `A-CN/p3:25` "spike 的出现始终与 MoE 层中的离群值有关" |
| Anticipatory Routing | 前瞻式路由 | pretraining | `A-CN/p3:27` "前瞻式路由." heading; body keeps English: "这也是我们将该方法命名为 Anticipatory Routing 的原因" |
| SwiGLU Clamping | SwiGLU 截断 | pretraining | `A-CN/p3:29` "SwiGLU 截断." heading |
| clamping | 钳制 | pretraining | `B-CN:735` "使用带钳制（clamping）的 SwiGLU 激活函数" |
| learning rate warmup | 学习率预热 | pretraining | `A-CN/p3:19` "学习率在前 2000 步线性预热" |
| warmup | 暖机 | pretraining | `B-CN:233` "没有经过任何密集注意力暖机（warmup）阶段" |
| cosine schedule | cosine 调度 | pretraining | `A-CN/p3:19` "按照 cosine 调度将学习率衰减" |
| batch size scheduling | batch size 调度 | pretraining | `A-CN/p3:19` "采用 batch size 调度策略" |
| held-out evaluations | 保留集（held-out）评估 | eval | `B-CN:236` "在保留集（held-out）评估上提升 5%–10%" |
| scaling ladder | 缩放阶梯（scaling ladder） | pretraining | `B-CN:724` |
| model-in-the-loop | 模型在环（model-in-the-loop） | data | `B-CN:724` |
| implicit duplication | 隐式重复 | data | `B-CN:724` "我们认为此类内容属于隐式重复" |
| ablation | 消融实验 | eval | `B-CN:653` "例如在消融实验中" (`B-EN:1121` "as in ablations") |
| Supervised Fine-Tuning (SFT) | 监督微调（SFT） | post-training | `A-CN/p1a:15` "进行监督微调（SFT）"; `B-CN:241` |
| Reinforcement Learning (RL) | 强化学习（RL） | post-training | `A-CN/p1a:15`; `B-CN:242` |
| On-Policy Distillation (OPD) | 在策略蒸馏（On-Policy Distillation, OPD） | post-training | `A-CN/p4:5` "被完全替换为在策略蒸馏（On-Policy Distillation, OPD）" |
| On-Policy Distillation (OPD) | 同策略蒸馏（On-Policy Distillation，OPD） | post-training | `B-CN:242`; heading `B-CN:1101` "大规模同策略蒸馏" |
| reverse KL loss | 反向 KL 损失 | post-training | `A-CN/p1a:15` "学习在教师模型指导下优化反向 KL 损失" |
| reward model | 奖励模型 | post-training | `A-CN/p1a:15` "在面向特定成功标准设计的奖励模型引导下" |
| Generative Reward Model (GRM) | 生成式奖励模型（GRM） | post-training | `A-CN/p4:13` |
| RLHF | 基于人类反馈的强化学习（RLHF） | post-training | `A-CN/p4:13` "传统上依赖基于人类反馈的强化学习（RLHF）" |
| rubric-guided | 由评分准则引导的 | post-training | `A-CN/p4:13` "我们构建了由评分准则引导的 RL 数据" |
| policy trajectory | 策略轨迹 | post-training | `A-CN/p4:13` "采用生成式奖励模型（GRM）来评估策略轨迹" |
| actor network | actor 网络 | post-training | `A-CN/p4:13` "actor 网络天然地充当 GRM" |
| reasoning effort | 思考强度 | post-training | `B-CN:950` "思考强度（Reasoning Effort）: {effort}"; heading `B-CN:942` |
| effort level | 强度档位 | post-training | `B-CN:946` "引入一个标量强度档位 \(b\) 作为显式的条件信号" |
| effort value | 强度值 | post-training | `B-CN:1003` "公共 API 思考强度档位与底层标量强度值 \(b\) 之间的对应关系" |
| API tier | API 档位 | post-training | `B-CN:1012` table header "API 档位 & 强度值 \(b\)" |
| length penalty | 长度惩罚 | post-training | `A-CN/p4:11` "施加不同的长度惩罚和上下文窗口" |
| thinking budget | 思考预算 | post-training | `A-CN/p1a:31` "当分配更大的思考预算时" |
| scaffold | 脚手架 | post-training | `B-CN:872` "我们从两个维度扩展 RL 训练，即训练算力和脚手架数量" |
| sandbox | 沙箱 | infra | `A-CN/p4:190` "单个 DSec 集群可管理数十万个并发沙箱实例" |
| reward hacking | 奖励攻击 | post-training | `B-CN:926` "我们经常观察到智能体试图进行奖励攻击（reward hacking）" |
| trajectory | 轨迹 | post-training | `A-CN/p4:200` "DSec 为每个沙箱维护全局有序的轨迹日志" |
| off-policy | 离策略 | post-training | `B-CN:1067` "离策略（off-policy）样本" |
| length bias | 长度偏差 | post-training | `B-CN:1064` "它会造成长度分布偏差"; heading `B-CN:1060` |
| in-flight samples | 在途样本 | post-training | `B-CN:1035` "每个任务都会指定在途样本数量的上界" |
| dispatch granularity | 调度粒度 | post-training | `B-CN:1039` "我们评估了三种用于维持目标 rollout 并发度的调度粒度" |
| concatenated routing-replay | 拼接式路由回放 | post-training | `B-CN:1053` "我们使用拼接式路由回放（concatenated routing-replay）" |
| token-granular | 按 token 粒度 / token 级 | post-training | `B-CN:1090` "我们支持 token 级中断"; `B-CN:178` "按 token 粒度记录的预写日志" |
| Write-Ahead Log (WAL) | 预写日志（WAL） | post-training | `A-CN/p4:178` "实现了一个按 token 粒度记录的预写日志（WAL）" |
| preemptible | 可抢占 | infra | `A-CN/p4:176` heading "可抢占且容错的 Rollout 服务" |
| full-vocabulary | 全词表 | post-training | `A-CN/p4:160` "全词表 logit 蒸馏" |
| teacher scheduling | 教师调度 | post-training | `A-CN/p4:170` heading "面向全词表 OPD 的高效教师调度" |
| model merging | 模型合并 | post-training | `B-CN:886` "我们使用模型合并来重新初始化相继的 RL 训练" |
| multi-agent | 多智能体 | post-training | `B-CN:1305` heading "多智能体" |
| prefill | 预填充 | inference | `B-CN:137` "预填充（prefill）阶段的计算成本仍然高昂" |
| decode | 解码 | inference | `B-CN:142` "在解码阶段每 token 激活 16B 参数" |
| persistent KV cache | 持久化 KV 缓存 | inference | `B-CN:148` "将其持久化 KV 缓存占用（始终驻留于 SSD 或主机内存）降至" |
| global KV cache footprint | 全局 KV 缓存占用 | inference | `B-CN:146` "将其全局 KV 缓存占用（始终驻留于 HBM）降至每 token 890 字节" |
| on-disk KV cache storage | 磁盘上的 KV Cache 存储 | inference | `A-CN/p2:175` heading |
| state cache | 状态 cache | inference | `A-CN/p2:163` "以及用于 SWA 和 CSA/HCA 中尚未满足压缩条件词元的状态 cache" |
| cache hit / miss | 缓存命中 / 未命中 | inference | `A-CN/p2:151` "并采用独立的 cache 命中与淘汰策略" |
| shared-prefix reuse | 共享前缀复用 | inference | `A-CN/p2:177` "以消除共享前缀请求中的重复 prefilling" |
| time-to-first-token (TTFT) | 首 token 时间（TTFT） | inference | `A-CN/p4:111` "降低了用户感知到的首 token 时间（TTFT）" |
| throughput | 吞吐 | inference | `A-CN/p2:63` "在开发效率与运行时性能之间取得了平衡"; `B-CN:169` "限制了服务吞吐" |
| quantization-aware training (QAT) | 量化感知训练（QAT） | inference | `A-CN/p2:101` "引入量化感知训练（QAT）" |
| dequantization | 反量化 | inference | `A-CN/p2:103` "再反量化回 FP8 进行计算" |
| master weights | 主权重 | inference | `A-CN/p2:103` "优化器维护的 FP32 主权重" |
| Straight-Through Estimator (STE) | 直通估计器（STE） | inference | `A-CN/p2:103` "等价于在量化操作上应用直通估计器（STE）" |
| kernel fusion | kernel 融合 | infra | `B-CN:677` "通过合理的 kernel 融合" |
| fused kernel | 融合 kernel | infra | `A-CN/p2:5` "将通信与计算融合进单个流水化 kernel 中" |
| encoder-prefill-decode (EPD) disaggregation | 编码器-预填充-解码（EPD）解耦架构 | inference | `B-CN:683` |
| host memory | 主机内存 | inference | `B-CN:148` "始终驻留于 SSD 或主机内存" |
| Expert Parallelism (EP) | 专家并行（EP） | infra | `A-CN/p2:5` "专家混合（MoE）可以通过专家并行（EP）加速" |
| communication-computation overlap | 通信-计算重叠 | infra | `A-CN/p2:5`; heading `A-CN/p2:3` |
| interconnect bandwidth | 互连带宽 | infra | `A-CN/p2:5` "对互连带宽和延迟提出了很高要求" |
| power budget | 功耗预算 | infra | `A-CN/p2:55` "• 功耗预算。" |
| Domain-Specific Language (DSL) | 领域专用语言（DSL） | infra | `A-CN/p2:63`; `A-CN/p1a:9` |
| batch-invariant | 批不变 | infra | `A-CN/p2:81` "批不变性。批不变性保证任意给定词元的输出都在比特级保持一致" |
| deterministic | 确定性 | infra | `A-CN/p2:91` "确定性。确定性训练对于调试硬件或软件问题非常有帮助" |
| bitwise reproducibility | 按位可复现性 | infra | `A-CN/p2:73` "数值精度与按位可复现性" |
| Stream Multiprocessor (SM) | 流式多处理器（SM） | infra | `A-CN/p2:85` "分配到多个流式多处理器（SM）上" |
| Zero Redundancy Optimizer (ZeRO) | 零冗余优化器（ZeRO） | infra | `A-CN/p2:113` "零冗余优化器（ZeRO）" |
| knapsack algorithm | 背包算法 | infra | `A-CN/p2:115` "采用背包算法将参数矩阵分配到这些 rank 上" |
| stochastic rounding | 随机舍入 | infra | `A-CN/p2:119` "以随机舍入方式" |
| recomputation | 重计算 | infra | `A-CN/p2:125` "我们引入了一种重计算策略" |
| activation checkpointing | 激活检查点 | infra | `A-CN/p2:137` "传统的激活检查点实现以整个模块为粒度" |
| tensor-level | 张量级 | infra | `A-CN/p2:139` "张量级激活检查点机制" |
| Context Parallelism (CP) | 上下文并行（CP） | infra | `A-CN/p2:131` "传统上下文并行（CP）会沿序列维度进行切分" |
| pipeline stage | 流水线阶段 | infra | `A-CN/p2:125` "流水线阶段之间的通信量" |
| micro-batch | 微批 | infra | `B-CN:667` "微批级共享状态管理" |
| sharding | 分片 | infra | `B-CN:904` "分片（sharding）与放宽一致性约束的调度" |
| blast radius | 爆炸半径 | infra | `B-CN:906` "缩小爆炸半径" |
| placement engine | 放置引擎 | infra | `B-CN:909` "使用自研的放置引擎来调度大量沙箱" |
| eventual consistency | 最终一致性 | infra | `B-CN:910` "智能体沙箱的放置便只要求最终一致性" |
| NUMA domain | NUMA 域 | infra | `B-CN:917` "绑定到独立的 NUMA 域" |
| provenance | 溯源 | infra | `A-CN/p4:200` "（2）细粒度溯源" |
| benchmark | 基准 | eval | `A-CN/p3:45` "表 1 \textbar{} …的对比"; `B-CN:933` "各编程智能体基准（benchmark）" |
| evaluation setup | 评估设置 | eval | `A-CN/p4:204` heading "评估设置" |
| evaluation setup | 评测设置 | eval | `B-CN:1119` heading "评测设置" |
| Pass@1 | Pass@1 | eval | `A-CN/p4:239` table cell; `B-CN:1173` |
| Elo rating | Elo 评分 | eval | `A-CN/p4:208` "Elo 评分的计算方式如下" |
| win rate | 胜率 | eval | `A-CN/p4:352` "总体胜率 62.7% 对 34.1%" |
| pairwise comparison | 两两比较 / 成对评估 | eval | `A-CN/p4:352` "两两比较"; `A-CN/p4:360` "进行了成对评估" |
| reasoning-intensive | 推理密集型 | eval | `B-CN:249` "在数学与竞技编程等推理密集型基准上" |
| world knowledge | 世界知识 | eval | `A-CN/p3:35` "四个关键维度的基准：世界知识、语言理解与推理" |
| long context | 长上下文 | eval | `A-CN/p3:35` "以及长上下文处理" |
| white-collar | 白领 | eval | `A-CN/p4:364` heading "白领任务"; `B-CN:399` "白领工作流" |
| instruction following | 指令遵循 | eval | `A-CN/p4:372` "• 指令遵循：是否遵守特定约束与指令" |
| non-loss rate | 不败率 | eval | `A-CN/p4:378` "取得了令人印象深刻的不败率 63%" |
| we propose | 我们提出 | general | `B-CN:139` "为应对这一挑战，我们提出了 DeepSeek-V4.1-Flash"; `A-CN/p1a:5` |
| we develop | 我们开发 | general | `B-CN:173` "为此，我们开发了 DeepSeek-V4.1-Flash"; `A-CN/p1a:5` |
| we introduce | 我们引入 | general | `B-CN:200` "在 DeepSeek-V4.1-Flash 中，我们引入了 SWA Bounded Replay" |
| state of the art | 最先进水平 | general | `A-CN/concl:3` "重新定义了开放模型的最先进水平" |
| state of the art | 业界先进 | general | `B-CN:1221` "仍展现出业界先进的智能体能力" (`B-EN:2209` "demonstrates state-of-the-art agentic capabilities") |
| proprietary / closed-source | 专有 / 闭源 | general | `A-CN/p1a:19` "仍落后于领先的闭源模型"; `A-CN/p4:268` "仍落后于领先的专有模型" |

---

## Kept in English

"Gloss?" = does the first occurrence put a Chinese term first and the English in parentheses
(i.e. `中文（English）`), or does it leave the term bare / gloss it in prose?

| term | category | first-occurrence gloss? | evidence |
|---|---|---|---|
| DeepSeek Sparse Attention (DSA) | architecture | No — acronym only, full English retained | `A-CN/p1a:7` "然后执行 DeepSeek Sparse Attention（DSA）" |
| Multi-Query Attention (MQA) | architecture | No — full English retained verbatim | `A-CN/p1b:92` "以 Multi-Query Attention (MQA) (Shazeer, 2019) 的方式" |
| Rotary Positional Embedding (RoPE) | architecture | No — full English retained | `A-CN/p1b:193` "部分使用 Rotary Positional Embedding (RoPE) (Su et al., 2024)" |
| attention sink | architecture | No — left bare | `A-CN/p1b:201` "Attention Sink。在 CSA 和 HCA 的核心注意力中，我们采用 attention sink 技巧" |
| attention logits | architecture | No — `logits` left bare | `A-CN/p1b:191` "该归一化能够避免注意力 logits 爆炸" |
| logits | post-training | No | `A-CN/p4:158` "通过 logits 级对齐被整合进统一的参数空间" |
| Softmax / RMSNorm / Sigmoid / ReLU | architecture | No — math ops kept | `A-CN/p1b:41` "Softmaxrow(·) 表示沿行维度执行的 softmax 操作" |
| pixel-unshuffle | architecture | No — left bare | `B-CN:311` "一个 3×3 的 pixel-unshuffle 操作沿通道维度重排每个局部邻域" |
| Full / Reindex / Reuse (CSA2 modes) | architecture | No — mode names kept | `B-CN:187` "CSA2 有三种静态分配的模式：Full、Reindex 与 Reuse" |
| SWA Bounded Replay | inference | No — kept, Chinese form used only in headings | `B-CN:147` "通过一项名为 SWA Bounded Replay 的专用部署优化"; heading `B-CN:704` "SWA 有界回放" |
| rollout | post-training | No — left bare throughout | `A-CN/p2:40` "例如强化学习（RL）rollout"; `B-CN:875` "我们将智能体 rollout 的执行拆分" |
| harness | post-training | No — left bare | `A-CN/p4:222` "我们同样使用内部 harness"; `B-CN:897` |
| loss spike | pretraining | No — left bare | `A-CN/p3:25` "因为它无法阻止 loss spike 再次发生" |
| checkpoint | infra | Mixed — both bare and translated | bare `A-CN/p2:125` "对中间张量进行选择性 checkpoint"; translated `A-CN/p2:185` "周期性 Checkpoint" |
| Dispatch / Combine | infra | No — EP stage names kept | `A-CN/p2:7` "两个受通信约束的阶段 Dispatch 和 Combine" |
| Linear-1 / Linear-2 | infra | No | `A-CN/p2:7` "两个受计算约束的阶段 Linear-1 和 Linear-2" |
| wave | infra | No | `A-CN/p2:38` "通过将专家切分并调度为多个 wave" |
| mega-kernel | infra | No | `A-CN/p2:42` "我们已将这一基于 CUDA 的 mega-kernel 实现开源" |
| kernel | infra | No — never translated as 内核 in A's part2; translated in A's part1a | bare `A-CN/p2:5` "融合进单个流水化 kernel"; translated `A-CN/p1a:9` "单一融合内核" |
| split-KV / split-k | infra | No | `A-CN/p2:85` "我们不能使用 split-KV 方法（Dao et al., 2023）" |
| atomicAdd / atomic add | infra | No | `A-CN/p2:93` "我们使用 atomicAdd 来为 KV 词元累加梯度" |
| reduce-scatter / all-gather / all-to-all | infra | No | `A-CN/p2:119` "替代传统的基于树或环的 reduce-scatter collective" |
| wave-quantization | infra | No | `A-CN/p2:85` "会导致严重的 wave-quantization 问题3" |
| thread-block cluster / distributed shared memory | infra | No | `A-CN/p2:85` "利用了 thread-block cluster 内的 distributed shared memory4" |
| fast-math / IEEE-754 / NVCC | infra | No | `A-CN/p2:73` "在编译器层面禁用 fast-math 优化" |
| IR (Intermediate Representation) | infra | Yes — Chinese first, English in parens | `A-CN/p2:67` "在 IR（Intermediate Representation）层面协同生成" |
| host codegen / launcher / lowering | infra | No — left bare | `A-CN/p2:65` "通过 Host Codegen 降低调用开销"; `A-CN/p2:67` "该 launcher 会被 lowering 到…" |
| padding | infra | No | `A-CN/p2:133` "其中会存在一些 padding 条目" |
| rank | infra | No — never translated | `A-CN/p2:113` "单个参数矩阵可以在多个 rank 之间切分并更新" |
| KV cache | inference | No — A keeps English; B translates | `A-CN/p1a:7` "CSA 沿序列维度压缩 KV cache"; cf. `B-CN:138` "庞大的 KV 缓存" |
| HBM / SSD / DRAM | inference | No | `B-CN:138` "KV 缓存持续给 HBM 与 SSD 容量…带来压力" |
| token | data | No — A's part1/part1a/part4 keep it; part1b/part2/part3 use 词元 | `A-CN/p1a:5` "一百万 token 的上下文长度" vs `A-CN/p3:5` "超过 32T 个词元" |
| Endpoint/agent names: Claude Code, Codex, OpenCode, Pi, mini-SWE, DeepSeek Harness (DSH) | eval | No | `B-CN:1266-1269` |
| benchmark names (GPQA Diamond, HLE, MMLU-Pro, DeepSWE v1.1, Terminal-Bench …) | eval | No | `A-CN/p3:37`; `B-CN:1127-1139` |
| Pass@1 / Almost@1 / Mean@5 / Resolved / Score | eval | No | `B-CN:1187-1191` |
| Elo | eval | No — "Elo 评分" keeps the name | `A-CN/p4:208` |
| Q&A (in table headers) | eval | No — kept with Chinese in parens | `A-CN/appx:10` "Objective Q&A (客观问答)" |
| token-splitting / Fill-in-Middle (FIM) | data | No | `A-CN/p3:7` "继承了 DeepSeek-V3 的 token-splitting (DeepSeek-AI, 2024) 和 Fill-in-Middle (FIM)" |
| attention masking | data | No | `A-CN/p3:7` "我们在预训练期间采用样本级 attention masking" |
| fail-to-pass / pass-to-pass | data | No | `B-CN:862` "包括 fail-to-pass 与 pass-to-pass 两类评测点" |
| reward hacking (var.) | post-training | Yes at first occurrence in eval section | `B-CN:1149` "奖励黑客(reward hacking)风险" (vs `B-CN:926` "奖励攻击（reward hacking）") |
| seed / checkpoint / worker / sandbox | infra | No | `B-CN:875-877` |
| MCP / SaaS / GitHub / Kubernetes / AppArmor / eBPF / XFS / QEMU / Firecracker / EROFS | infra | No | `B-CN:909` "DSec 没有采用 Kubernetes 这类现成的编排器"; `B-CN:927` |
| tokenizer / embedding / prediction head | data | No | `A-CN/p3:7` "DeepSeek-V3 分词器"; `B-CN:558` "tokenizer 压缩、多哈希头" |
| DAG | post-training | Yes — Chinese first, English acronym | `B-CN:1327` "以有向无环图（DAG）表示执行事件" |
| Nesterov / Newton-Schulz / Sinkhorn | architecture | No | `A-CN/p1b:239` "使用 Nesterov (Jordan et al., 2024; Nesterov, 1983) 技巧" |
| DualPipe1F1B / 1F1B | infra | No | `A-CN/p2:125` "我们调整了 DualPipe1F1B 重叠方案" |
| Blue/green labels, colour words in figures | architecture | No — kept in captions | `B-CN:355` "绿色块表示在当前层中计算的量；黄色块表示…" (translated here) |
| "repercussion" (RL signal name) | post-training | No — quoted English | `B-CN:928` "向 RL 框架上报一个``repercussion''信号" |
| ``Non-think'' / ``Think High'' / ``Think Max'' | post-training | No — mode names kept | `A-CN/p4:26-35`; `B-CN:948` |
| ``golden'' tasks | eval | No — quoted English | `B-CN:1334` "该过滤过程留下 172 个 ``golden'' 任务" |
| ``no-GPU'' subset | eval | No — quoted English | `B-CN:1336` "构造出一个 no-GPU 子集" |
| ``thinking budget'' | post-training | No — quoted English | `A-CN/p4:362` "在预定义的 ``thinking budget'' 内最大化响应准确性" |
| ``Think Max'' injected instruction | post-training | Translated (the prompt body) | `A-CN/p4:47` "推理强度：绝对最大化，不允许任何捷径。" |

---

## Divergences

### 1. `reasoning effort` — four renderings inside example A, one (different) in B

| Variant | Where |
|---|---|
| 推理努力模式 | `A-CN/p1:21` "DeepSeek-V4-Pro 的最大**推理努力**模式" |
| 推理开销模式 | `A-CN/p1a:19` "作为 DeepSeek-V4-Pro 的最大**推理开销**模式" |
| 推理力度模式 | `A-CN/front:12` "作为 DeepSeek-V4-Pro 的最高**推理力度**模式" |
| 推理强度 (mode / section / caption) | `A-CN/p4:11` "都支持三种特定的**推理强度**模式"; `A-CN/p4:226` "``Max''、``xHigh'' 和 ``High'' 表示**推理强度**"; `A-CN/p4:336` "**推理强度**。如表 7 所示…" |
| 思考强度 (B, deliberate) | `B-CN:950` "**思考强度**（Reasoning Effort）: {effort}"; `B-CN:1242` heading "不同**思考强度**下的性能" |

B's `TRANSLATION_POLICY.md` names 推理努力 as the thing to avoid ("不要译成「推理努力」") and its
`refine_terminology.py` rewrites it to 思考强度, citing DeepSeek's official Chinese docs. Example A
predates that policy and never got the pass — so A's `frontmatter`, `part1` and `part1a` still carry
three different literal translations of the same phrase, and `part4` uses a fourth (推理强度).

### 2. `token` vs 词元 — split down the middle inside example A

| Variant | Where |
|---|---|
| `token` kept | `A-CN/p1:3` "一百万 token 的上下文长度"; `A-CN/p4:11` "推理输出 token 长度"; `A-CN/front:12` "一百万 Token 的上下文长度" (note also capitalised here) |
| 词元 | `A-CN/p1b:3` "每 \(m\) 个词元的 KV 缓存"; `A-CN/p2:83` "任意给定词元的输出"; `A-CN/p3:5` "超过 32T 个词元" |
| mixed within one file | `A-CN/p2:5` "计算、通信和内存访问" then `A-CN/p2:40` "下一 wave 的 token 传输" and `A-CN/p2:47` "每个 token-expert 对" — same file, both forms |

Counts (grep -o): `part1_cn.md` token=34 / 词元=0; `part1b_cn.md` token=0 / 词元=18;
`part2_cn.md` token=2 / 词元=31; `part4_cn.md` token=30 / 词元=0.
B is consistent: token=105 / 词元=0.

### 3. `KV cache` — A keeps English, B translates

| Variant | Where |
|---|---|
| `KV cache` | `A-CN/p1:7` "CSA 沿序列维度压缩 KV cache"; `A-CN/p2:145` heading "推理框架"; body `A-CN/p2:149` "异构 KV cache" |
| `KV 缓存` | `A-CN/p1b:3` "KV 缓存压缩为一个条目"; `A-CN/p2:177` "基于磁盘的 KV cache 存储机制" (same file mixes both) |
| `KV 缓存` consistently | `B-CN:138` "庞大的 KV 缓存持续给 HBM 与 SSD 容量…带来压力"; heading `B-CN:684` "持久化 KV 缓存管理" |

Counts: A `part1_cn.md` KV cache=15 / KV 缓存=0; `part1b_cn.md` 0/7; `part2_cn.md` 19/0;
`frontmatter_cn.tex` 0/2. B: KV cache=0 / KV 缓存=58.

### 4. `Mixture-of-Experts (MoE)` — 混合专家 vs 专家混合

`A-CN/front:12` "混合专家（MoE）语言模型" · `A-CN/p1a:42` "对于专家混合（MoE）组件" ·
`A-CN/p2:5` "专家混合（MoE）可以通过专家并行（EP）加速".
B settles on 混合专家 (`B-CN:140` "多模态混合专家（Mixture-of-Experts，MoE）").

### 5. `state of the art` — 最先进水平 vs 业界先进

`A-CN/concl:3` "重新定义了开放模型的**最先进水平**" · `A-CN/front:12` "重新定义了开源模型的**最新水平**" ·
`A-CN/p1a:21` "落后于**最先进**前沿模型 3 到 6 个月" · `A-CN/p4:268` "创下了新的**最先进水平**".
B: `B-CN:1221` "仍展现出**业界先进**的智能体能力" (EN `B-EN:2209` "demonstrates state-of-the-art
agentic capabilities"); `B-CN:1365` "最先进推理边界" — B uses 业界先进 for the *capability* claim and
最先进 for the *boundary* claim.

### 6. `lightning indexer` — 闪电索引器 vs Lightning 索引器 (within A)

`A-CN/p2:151` "用于稀疏选择的**闪电索引器**为 KV cache 引入了额外维度" vs
`A-CN/p1b:47` "用于稀疏选择的 **Lightning** 索引器" and `A-CN/p3:19` "预热 CSA 中的
**lightning indexer**". Three spellings in three chunks.

### 7. `hierarchical sparse indexer` — 层次化 vs 分层 (within B, one file)

Heading `B-CN:398` "**层次化**稀疏索引器" and caption `B-CN:553` "**层次化**稀疏索引器" vs body
`B-CN:305` "**分层**稀疏索引器（Hierarchical Sparse Indexer）将后续索引器限制在…" and
`B-CN:735` "对于**分层**稀疏索引器（Hierarchical Sparse Indexer）".

### 8. `Hash routing` — translated in one chunk, kept in another (within A)

`A-CN/p3:13` "前 3 个 MoE 层使用**哈希路由**策略" vs `A-CN/p1a:47` "替换为使用
**Hash routing**（Roller et al., 2021）的 MoE 层。**Hash routing** 策略会根据输入 token ID…"

### 9. `On-Policy Distillation (OPD)` — 在策略蒸馏 vs 同策略蒸馏

`A-CN/p4:5` "被完全替换为**在策略蒸馏**（On-Policy Distillation, OPD）" vs
`B-CN:242` "**同策略蒸馏**（On-Policy Distillation，OPD）"; heading `B-CN:1101` "大规模同策略蒸馏".
B's policy file itself says "on-policy distillation | 同策略蒸馏" but the same file's
`refine_terminology.py` docstring talks about 推理努力 — the two reports were produced under
different term tables.

### 10. `kernel` — 内核 vs kernel (within A)

`A-CN/p1a:9` "单一融合**内核**" / `A-CN/p2:63` "一组融合 **kernel**" / `A-CN/p2:85` "双 **kernel** 策略" /
heading `A-CN/p2:79` "高性能、批不变且确定性的 **Kernel** 库". B consistently uses kernel
(`B-CN:677` "推理 kernel 流程").

### 11. `reward hacking` — 奖励攻击 vs 奖励黑客 (within B)

`B-CN:926` "智能体试图进行**奖励攻击**（reward hacking）" vs `B-CN:1149` "为降低代码智能体评测中的
**奖励黑客**(reward hacking)风险".

### 12. `checkpoint` — 检查点 vs kept English (within A and within B)

`A-CN/p4:192` "基于**检查点**的恢复" vs `A-CN/p2:125` "对中间张量进行选择性 **checkpoint**" and
`A-CN/p2:137` "显式管理张量 **checkpoint** 状态". B: `B-CN:152` "模型**检查点**" vs
`B-CN:887` "多次训练所得 **checkpoint**".

### 13. `evaluation setup` — 评估设置 vs 评测设置 (A vs B)

`A-CN/p4:204` heading "**评估设置**" (and `A-CN/p4:224` heading "评估结果") vs
`B-CN:1119` heading "**评测设置**" (and `B-CN:1159` "评测结果"). Within A, `part3` uses
评测 (`A-CN/p3:33` heading "**评测**") while `part4` uses 评估.

### 14. Section headings left untranslated in B

`TRANSLATION_POLICY.md` §一 requires section/subsection/subsubsection headings to be translated,
but these B headings stayed English: `B-CN:570` "\subsubsection{FP4 Main KV Cache}",
`B-CN:577` "\subsection{Optimization}", `B-CN:625` "\subsection{Training Infrastructure}",
`B-CN:627` "\subsubsection{Multimodal Training Infrastructure}", `B-CN:556` and `B-CN:671`
"\subsubsection{Engram}", `B-CN:562` "\subsubsection{DSpark}". Contrast with the translated
neighbours: `B-CN:675` "推理系统", `B-CN:684` "持久化 KV 缓存管理".

### 15. Two overlapping drafts of the same sections coexist in A

`part1_cn.md` and `part1a_cn.md` both render English §1–§2.3 with different term choices (see
items 1, 2, 3, 8). `part1a_cn.md` also converts sub-sections to `\section` while `part1_cn.md`
keeps `\subsection` — `A-CN/p1:35` "\section{架构}" vs `A-CN/p1a:33` "\section{2. 架构}". A reviewer
cannot tell which draft is authoritative.

---

## Resolutions (2026-12)

All fourteen questions were settled. Numbering matches the deleted question list (`git log -p -- glossary-mining/deepseek.md` to see the originals). Each resolution names where it landed in `skill/pdf-ocr-translate/references/glossary.md`; that file is the operative document, this one is the evidence trail.

1. **Neither `part1_cn.md` nor `part1a_cn.md` is canonical.** They are two passes over the same English block (`part1_cn.md` 286 lines, `\section{引言}`; `part1a_cn.md` 136 lines, `\section{1. 引言}`). The only artifact a reader ever sees is `main_cn.tex`, and the pair is superseded by it. Mine them as *drift evidence* — that is what §3① is built on — but never derive a rule from one draft alone. Both drafts agree on `\(2 7 \%\)` and `\(\mathrm { F P 4 }\)`, which is itself the proof those are upstream OCR damage, not an editorial choice (see 12).

2. **`token` stays English; 词元 is not house style.** The house rule is "keep English for the token/attention/KV layer" (§1.6), and the official DeepSeek vocabulary agrees in effect (`token usage` → `token 用量`, the word itself untranslated). So `多 token 预测`, `特殊 token`. The 词元 forms are drift.

3. **`KV cache` in an academic paper is translated; in product documentation it is kept.** The two registers are both legitimate and the glossary now states both (§0.1 point 2, §2.4): papers write `KV 缓存`, DeepSeek's own product docs keep `KV Cache`. A's 39 English instances sit in a paper and are therefore flagged — "grandfathered" would mean the register rule does not apply to the document that motivated it.

4. **Do not retro-fix A's `reasoning effort` renderings.** `DeepSeek_V4_CN.pdf` is a record of what was published; rewriting it would erase the evidence that produced §3①. The obligation runs forward: new work uses 思考强度, and if the example is ever re-cut from scratch, the merge pass applies it.

5. **Untranslated headings are an oversight except where the title is a name.** §4's rule: keep English only when the *whole* title is a proper noun (`Engram`, `DSpark`); otherwise translate, and rewrite half-English titles into a Chinese frame (`FP4 Main KV Cache` → `FP4 主 KV 缓存`). `Optimization` and `Training Infrastructure` are the oversight.

6. **`业界先进` is a mistranslation, not a deliberate softening.** The same report writes 最先进水平 elsewhere, and it is not hedging anything. A capability claim in a results table is exactly where a weaker adjective gets read as the vendor's own voice, so there is no reason to soften; fix to 最先进.

7. **Both, in a fixed order: `前瞻式路由（Anticipatory Routing）` at first occurrence, Chinese thereafter.** The English-only prose at `A-CN/p3:27` is drift once the Chinese name exists. The dividing line is §1.7's: a mechanism gets a Chinese name plus an English gloss, a component keeps English.

8. **`lightning indexer` stays English, glossed 闪电索引器 once.** It is a component name (§1.7), and 闪电索引器 as a *running* form reads like a marketing toy. The policy table row now exists, which is what was missing — not the vocabulary.

9. **分层 wins, headings included.** 层次化 is not wrong, but two forms inside one file is, and the body form wins because it is shorter and because the glossary uses it (§2.1).

10. **The split is intended and matches the official vocabulary**: `harness` and `rollout` English, `scaffold` → 脚手架, `sandbox` → 沙箱 (§1.6 table). `B-CN:1327` is not a counter-example — that sentence is about representing the pipeline as a DAG, not about rendering the noun `harness`.

11. **内核 is deprecated.** `kernel` denotes the same object in `内核优化任务` and `高性能 Kernel`, so the product-name/common-noun split that would justify both forms does not exist. §1.6 keeps `kernel`; 内核 survives only in operating-system prose.

12. **The mangled math is not intentional.** Policy §二 means "preserve the LaTeX structure", not "preserve OCR spacing artifacts". `\(2 7 \%\)` and `\(\mathrm { F P 4 }\)` are upstream damage repaired by `recover_math_glyphs.py` and `fix_ocr_artifacts.py`; leaving them in is a defect, and the fact that both drafts carry it identically shows the damage entered before any translator touched the text.

13. **Gloss once per document.** The two occurrences are one in body text (`main_cn` line 933) and one in the policy table, which is not body text — so the document already complies, and the merge pass must not add a second.

14. **Keep 专有 and 闭源 apart.** They render different English words; the error to avoid is the merge, not the split. Kimi K3 folds `proprietary` into 闭源 (its own Q1) and that fold is the thing the glossary now forbids (§2.7 note, cross-referenced in the Kimi record).
