# 2026-05-14 · cs.LG · Part 1/1

> 论文数：177 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑05‑14 cs.LG 每日研究动态报告**  
（共 177 篇论文，按主题聚类并给出代表性工作、核心创新、实验场景与趋势）

---

## 一、热点主题概览

| 主题 | 关注度 | 代表性论文（编号） | 关键趋势 |
|------|--------|-------------------|----------|
| 可解释 & 可验证模型 | ★★★★★ | 1、14、28、123 | 从概念瓶颈到结构化解释审计，强调“概念是否由正确视觉证据支撑”以及解释的 **faithfulness** 与 **可比性**。 |
| 大模型微调、推理效率 | ★★★★★ | 2、3、44、85、86、108 | 预填（prefill‑only）微调、训练‑推理不匹配（TIM）以及基于 **throughput‑first** 的适配器设计正快速取代传统 PEFT。 |
| 强化学习（RL）安全、训练动力学 | ★★★★★ | 3、11、29、48、57、59、61、62、79、104、120、125、128、140 | 训练‑推理不匹配、风险门控、离线‑在线混合、保守价值估计、行为瓶颈等问题被系统化；安全强化学习与 **风险感知** 成为主流议题。 |
| 医疗/健康时序预测 | ★★★★ | 4、10、21、26、54、71、73、102、115、166、177 | 大型 EHR‑Transformer、心电/心率 AI‑助理、跨医院**Foundation Model**、多模态药物相互作用、模型完整性评分（MIRAI）等，强调 **跨机构、真实部署**。 |
| 自监督音频 & 多模态 | ★★★★ | 5、63、138 | 对比式掩码音频表示（AudioMosaic）等新型 **MASK‑&‑CONTRAST** 预训练，兼顾大批量与内存效率。 |
| 机器学习理论与分析 | ★★★★ | 15、27、47、68、70、115、130、149、155、159 | 通过 **Jacobians、谱几何、残差流、近邻半径** 等工具阐释深层网络的内部机理；指出 **训练‑推理不匹配** 与 **神经崩溃** 等系统性风险。 |
| 模型压缩、能耗与量化 | ★★★★ | 12、30、34、49、86、95、99、106、122、129、163、168 | **能源感知优化（EnergyLens）**、**残差量化（RQ‑MoE）**、**高效层归一化/压缩**、**量化‑后学习（XFP）** 等技术正成为部署瓶颈的突破口。 |
| 解释审计 & 可视化 & 解释指标 | ★★★ | 14、58、60、71、90、131、152、176 | 从 **架构感知解释审计** 到 **全局解释可比性（DEletion AUC）**、从 **解释工具统一（Woodelf++）** 到 **解释可靠性度量（MahaVar）**，解释评估体系日趋完整。 |
| 多模态融合与任务适配 | ★★★ | 18、24、38、41、55、65、68、84、124、140、152、159 | **跨模态对齐、语义图注意、动态路由、文本‑条件干预** 等在视觉、语言、表格、时序等多领域交叉。 |
| 对抗/检测安全 & 偏差 | ★★★ | 8、43、53、56、69、77、99、111、124、151、161、174 | **AI‑生成文本检测**、**幻觉检测**、**隐私攻击（ReMIA）**、**误判率溢出（MahaVar）**、**模型遗忘与量化** 等安全评估进入细粒度阶段。 |

> **总体趋势**：可解释性与安全性日益与模型规模同频并进；在微调与推理层面，**吞吐率、能耗、硬件适配** 成为新的竞争点；理论工作提供了系统层面的 **训练‑推理匹配诊断**（TIM）和 **神经崩溃**（Silent Collapse）概念，为实践提供了预警信号。

---

## 二、代表性工作详解（按主题分组）

### 1. 可解释/可验证模型  
| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|----------|-----------|
| **1** | *Towards Fine‑Grained and Verifiable Concept Bottleneck Models* | 将每个概念 **局部化到图像块**，实现概念预测的可视化验证。 | 引入 **细粒度概念瓶颈框架**，通过视觉定位检查概念是否被正确学习；对比传统 CBM 与后置归因方法。 | 医学影像基准（肺部、皮肤癌等），信息完整性与预测性能保持在 CBM 水平。 |
| **14** | *Architecture‑Aware Explanation Auditing for Industrial Visual Inspection* | 提出 **原生读取假设（native‑readout hypothesis）**，量化解释可信度。 | 通过 **Deletion AUC** 对 ViT、Swin、ResNet 系列解释进行结构化审计；发现解释质量受 **模型‑解释器耦合** 影响。 | WM‑811K 晶圆缺陷检测，实验显示同一模型不同解释器表现差异 >1.1 的 Cohen’s d。 |
| **28** | *Exemplar Partitioning for Mechanistic Interpretability* | 用 **Exemplar Partition (EP)** 构建极少 token 的激活字典，支持跨层、跨模型对齐。 | 基于 **leader‑clustering** 生成 Voronoi 区域；每区有实际激活样本作为原型，易于 **干预与匹配**。 | 在 Gemma‑2‑2B 上验证，展示 20% 区域匹配 SAE 特征，AUROC 提升 0.126，显著降低构建成本（≈10³ 倍）。 |
| **123** | *When Are Two Networks the Same? Tensor Similarity for Mechanistic Interpretability* | 设计 **张量相似度**（tensor similarity）度量，满足参数空间对称性，捕捉全局功能等价。 | 递归计算跨层张量相似度，理论上对权重归一化不变；实验覆盖 **grokk​ing、后门注入** 等现象。 | 在多种网络（Transformer、CNN）上追踪训练动态，发现相似度更敏感于功能改变。 |
| **152** | *Representation Without Reward: A JEPA Audit for LLM Fine‑Tuning* | 体系化评估 **JEPA**（Joint‑Embedding Predictive Architecture）在 LLM 微调中的作用。 | 22 种辅助目标（梯度约束、Fisher 约束等）实验，对 **解码任务性能** 与 **隐藏空间几何** 进行检验。 | Llama‑3.2‑1B‑Instruct LoRA 微调正则化实验，发现隐藏表征改动并不必然提升下游表现，提示 **表征‑任务耦合** 仍待突破。 |

**区别与亮点**  
- **1** 侧重 *概念层面* 的可验证性，定位视觉证据；  
- **14** 与 **28** 强调 *解释机制与模型结构* 的匹配，从宏观审计到微观字典；  
- **123** 与 **152** 则提供 **数学度量**（张量相似度、JEPA 验证）来评估 *功能等价* 与 *表征有效性*，为后续 **可解释性基准** 奠定基础。

### 2. 大模型微调与推理效率  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验 |
|------|----------|----------|----------|------|
| **2** | *PreFT: Prefill‑only finetuning for efficient inference* | 首次提出 **仅在prefill阶段激活适配器**，解耦微调参数与解码吞吐。 | 在 **vLLM** 上实现 *LoRA* 与 *ReFT* 的 prefill‑only 版；吞吐提升 1.9×（512 adapters, Llama 3.1 70B）。 | SFT、RL 任务上显示 **评估损失略升** 但通过提升 `rank` 可弥补，兼顾 **accuracy‑throughput**。 |
| **3** | *Diagnosing Training‑Inference Mismatch in LLM Reinforcement Learning* | 揭示 **Training‑Inference Mismatch (TIM)** 产生的 **训练崩溃**。 | 构造 **VeXact** 零‑匹配环境，系统定位 **数值级 token‑level 差异** 为根因；提出 **四项 remedy**。 | 在多个 RLHF 基线上验证 TIM 对收敛的破坏力，提出的补救措施显著提升 stability。 |
| **44** | *LiSA: Lifelong Safety Adaptation via Conservative Policy Induction* | 针对 **实时守卫**（guardrail）在 **稀疏用户反馈** 下的 **终身适应**，提出记忆‑驱动的保守策略。 | 将 **稀疏失败** 编码为 **可复用的规则抽象**，加入 **冲突感知局部规则** 与 **置信下界**。 | 在 PrivacyLens+、ConFaide+、AgentHarm 三大安全基准上超越记忆基线，即使在 20% 标签翻转噪声下仍保持稳健。 |
| **85** | *GPart: End‑to‑End Isometric Fine‑Tuning via Global Parameter Partitioning* | 通过 **单一等距映射矩阵** 将低维可学习向量直接映射至全参数空间，**摆脱 LoRA** 的低秩限制。 | 只需随机投影 + 一个种子，保持 **distance‑preserving**，实现几乎 **无额外计算** 的 PEFT。 | 在自然语言理解、视觉、数学推理等任务上与 LoRA、AdaLoRA 等对比，表现相当或更佳。 |
| **86** | *XFP: Quality‑Targeted Adaptive Codebook Quantization with Sparse Outlier Separation for LLM Inference* | 提供 **质量驱动的自适应码本** 与 **稀疏异常分离** 方案，实现 **高吞吐 + 高保真**。 | 通过 **per‑channel cosine 阈值** 自动决定码本大小与异常预算，无需校准数据；实现对 **MoE** 参数的专属量化。 | 在 Qwen3.5‑122B 上 138 tok/s，GSM8K 严格匹配 94.5%；在 397B MoE 上 100 tok/s，显著优于 INT4 基线。 |
| **108** | *An Interpretable Latency Model for Speculative Decoding in LLM Serving* | 为 **Speculative Decoding (SD)** 构建 **基于 Little’s Law 的延迟模型**，解释 **负载** 与 **批量大小** 的交互。 | 将 **prefill、draft、verify** 三阶段拆解为负载无关/负载相关两部分；对 **draft length、accept率** 进行敏感度分析。 | 在 vLLM 上跨 8‑GPU、不同 verifier/drafter 配置验证，模型成功预测 **延迟下降趋势** 与 **吞吐瓶颈点**。 |
| **159** | *DualKV: Shared‑Prompt Flash Attention for Efficient RL Training with Large Rollouts and Long Contexts* | 解决 **RL 长回合、共享 Prompt** 中的冗余计算——一次计算即完成 **共享上下文** 与 **独立响应** 的注意力。 | 通过 **双 KV 区域** 设计 CUDA kernel，省去 Prompt 复制 → **2‑3×** 更新加速，显著提升 **MFU**。 | 在 Qwen3‑8B GRPO、DAPO、30B MoE 上分别验证 1.6‑3.8× 加速。 |

**区别与亮点**  
- **2** 与 **3** 均关注 **训练‑推理不匹配**，前者提供 **吞吐‑优先** 的微调路径；后者则系统诊断数值差异。  
- **44** 与 **125** 等工作把 **安全守卫** 纳入 **终身学习** 框架，提出 **稀疏记忆** 与 **保守策略** 的结合。  
- **85**、**86**、**108**、**159** 把 **硬件‑感知** 与 **算法层面** 的改进紧密结合，形成 **端到端的推理加速闭环**。

### 3. 强化学习（RL）安全、训练动力学与新算法  

| 编号 | 论文标题 | 核心创新 | 方法要点 | 关键实验 |
|------|----------|----------|----------|----------|
| **3** | *Diagnosing Training Inference Mismatch in LLM Reinforcement Learning* | 定义 **TIM**，展示微小数值差异导致训练崩溃。 | 零‑匹配环境 **VeXact**，提供 **remedies**（数值对齐、梯度截断）。 | 在 SFT 与 RL 任务上证实 TIM 是 “第一因素”。 |
| **11** | *Action‑Conditioned Risk Gating for Safety‑Critical Control under Partial Observability* | 将 **风险预测** 融入 **部分可观测 MDP** 的局部决策门控。 | 采用 **有限历史 proxy state** + **action‑conditioned risk predictor**，作为价值惩罚与决策门。 | 糖尿病血糖控制、Safety‑Gym 导航，显著降低运行时、提升安全/奖励平衡。 |
| **29** | *Distributionally Robust Multi‑Task Reinforcement Learning via Adaptive Task Sampling* | 将 **任务采样** 建模为 **极小化最坏任务收益缺口**（min‑max），实现 **DRATS**。 | 依据 **任务未完成程度** 动态提升采样概率；提供理论 **oracle inequality**。 | MetaWorld‑MT10/MT50 上，DRATS 超越现有采样策略，提升最差任务表现。 |
| **48** | *ROAD: Adaptive Data Mixing for Offline‑to‑Online RL via Bi‑Level Optimization* | 把 **数据混合比例** 看作 **外层 meta‑决策**，用 **bandit** 近似二层梯度。 | 通过 **surrogate目标** 引导混合比例，使离线先验保留、在线过拟合抑制。 | 多个离线基准（D4RL）上显著超越固定混合或经验式 replay。 |
| **57** | *Resolving Action Bottleneck: Agentic Reinforcement Learning Informed by Token‑Level Energy* | 发现 **行动标记** 承担大多数梯度信息，提出 **ActFocus** 重新加权。 | 将 **能量‑基准** 用于 token‑level 权重，提升 action token 的梯度比例。 | 四个环境中 PPO/
