# 2025-03-07 · cs.LG · Part 1/1

> 论文数：69 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑03‑07 cs.LG（机器学习）全日研究动态报告  

**报告结构**  
1️⃣ **热点方向总览**  
2️⃣ **每个热点的代表性工作（按主题归类）**  
3️⃣ **新颖方法与技术亮点**  
4️⃣ **值得关注的趋势与未来方向**  
5️⃣ **其余论文的简要要点（覆盖所有 69 篇）**  

> 本报告严格基于每篇论文的标题与摘要撰写，未加入任何推断或未出现的信息。专有名词、模型名、数据集名等均保留原英文形式。  

---

## 1️⃣ 热点方向总览（本日最活跃的研究主题）

| 热点 | 涉及篇数 | 主要技术关键词 |
|------|----------|----------------|
| **大规模稀疏模型（Mixture‑of‑Experts, MoE）与推理加速** | 4 | Capacity‑Aware Token Drop、Expanded Drop、Linear‑MoE、Ling‑Lite/Plus、Slim attention |
| **强化学习新范式（多任务、离线、策略约束、分布式RL、控制变差）** | 9 | Multi‑task RL, Offline RL, Policy Constraint, Continual RL, MFPG, Distributional HJB, Soft Policy Optimization, Adaptive OT (在 RL 中的潜在应用) |
| **联邦学习、隐私保护与解释性** | 4 | UncertainXFL、pFedGAT、NoT、Fairness‑Aware LoRA |
| **大模型对齐、偏差与可解释性** | 5 | DIL (RLHF↔IL), Steering Vectors, ICL → CIWL, NeuroMerging, LLM‑as‑a‑Judge |
| **参数高效微调（PEFT、LoRA、量化）** | 5 | LoRA‑Code, Quantum‑PEFT, MergeQuant, SplitQuantV2, Slim attention (亦属算子层面) |
| **科学/工程应用驱动的机器学习** | 12 | 动态系统参数重构、深层 EMG、V_s30 预测、分子生成（Mol‑CADiff、GraphT5）、NOx 预测、野火预测、时序预测（TS‑LIF, MPTSNet）等 |
| **图模型、几何学习及生成** | 4 | GAUDI, Diffusion on Cayley Graphs, GraphT5, Linear‑MoE (图结构的线性序列建模) |
| **OOD 检测、鲁棒性与不确定性量化** | 5 | phepy benchmark, OOD detection in RL, Robust Conformal Prediction, Uncertainty‑aware DL (UncertainXFL), Quantile‑based Distributional HJB |
| **主动学习、数据最小化与公平性** | 4 | Dependency‑aware MLE (DMLE), Algorithmic Data Minimization, Fairness‑Aware LoRA, Near‑Polynomial Active Logistic Regression |
| **模型融合与任务干扰** | 2 | NeuroMerging, DIL (从对齐视角统一 IL 与 RLHF) |
| **其他方法论 / 综述** | 5 | Adaptive Optimal Transport, Additive Model Boosting, Survey on SAEs, Survey on Tabular Data Generation, Partial Distribution Alignment |

---

## 2️⃣ 代表性工作详解（按主题归类）

### 2.1 大规模稀疏模型（MoE）与推理加速  

| 编号 | 核心贡献 | 方法特点 | 任务/数据 | 重要实验结果 |
|------|----------|----------|-----------|----------------|
| **[1] Capacity‑Aware Inference** | 提出 **Capacity‑Aware Token Drop** 与 **Capacity‑Aware Expanded Drop** 两种 token‑筛选机制，显著降低 MoE 推理时的 **Straggler Effect**（慢节点效应）。 | 通过强制每个 expert 的 token 上限，过载 expert 丢弃多余 token；对低负载 expert 允许 **expanded candidate set** 再次分配 token，从而提升利用率。 | 语言模型 (OLMoE) 与多模态 MoE（如 **Mixtral‑8×7B‑Instruct**）。 | 30 % 推理加速且仅 0.9 % 性能下降；对 Mixtral‑8×7B‑Instruct 实现 1.85× 加速并略微提升 0.2 % 性能。 |
| **[9] Every FLOP Counts** | 在资源受限环境下训练 **300B MoE LLM**（Ling‑Plus），给出 **模型/训练/评估三层成本优化** 的系统方案。 | ① 结构优化（稀疏激活层），② 训练异常处理，③ 高效评估（使用知识图谱生成高质量数据） | 两个 MoE LLM（Ling‑Lite 16.8 B、Ling‑Plus 290 B），对标业界主流基准。 | 与高端 GPU 相比，训练成本降低约 20 %；在工具使用评测上超过同规模密集模型。 |
| **[29] Linear‑MoE** | 将 **Linear Sequence Modeling (LSM)**（线性注意力、State‑Space 模型等）与 MoE 融合，构建 **Linear‑MoE** 系统，实现 *线性复杂度* + *稀疏激活*。 | 两大子系统：① **Modeling**（统一 LSM 接口），② **Training**（Sequence Parallelism 适配 LSM+MoE）。 | 两个规模系列：A0.3B‑2B 与 A1B‑7B，覆盖语言/视觉等多任务基准。 | 在保持竞争性能的前提下显著提升训练效率，验证了 LSM 与 MoE 互补性。 |
| **[52] Slim attention** | 通过 **K‑cache** 机制 **精确** 压缩 Multi‑Head Attention 的上下文记忆至 ½（甚至 1/32）大小，提升大上下文推理速度。 | 完全等价于标准注意力，无精度损失；在 Whisper、T5‑11B 等模型上实现 5×‑32× 推理加速。 | 多种 Transformer（Encoder‑Decoder、Encoder‑Only） | 代码公开，验证在大模型推理阶段显著降内存且不牺牲准确率。 |

**共性**：所有工作均聚焦**稀疏激活** 或 **算子层面压缩**，旨在降低 **显存/计算** 成本并缓解 **负载不均**（尤其是 Straggler Effect）。  

**差异**：  
- **[1]** 关注 **推理阶段** 的 token 重新分配；  
- **[9]** 重点在 **训练** 成本的整体优化（硬件、异常、评估）；  
- **[29]** 把 **线性序列建模** 与 MoE 结合，开启了**序列并行**的新路径；  
- **[52]** 把 **注意力记忆压缩** 视为 **算子层面** 的低开销方式。  

---

### 2.2 强化学习新范式  

| 编号 | 主题 | 关键贡献 | 主要实验/基准 |
|------|------|-----------|----------------|
| **[8] Multi‑Task RL Enables Parameter Scaling** | 证实 **规模提升**（单纯增大参数）比 **复杂架构** 更能提升 MTRL 性能，尤其是 **Critic** 的放大效果更显著。 | 通过将 **简单基线** 与 **先进 MTRL 架构** 参数量等价化，对比实验。 | 多任务 RL 基准（包括 Atari、MuJoCo） |
| **[14] Only Support Constraint (OSC)** | 提出 **只限制支持** 的策略约束，利用 **Diffusion Model** 精准建模行为策略的 support，降低保守性。 | 与现有离线 RL 约束方法（如 BCQ、CQL）对比，显著提升离线 RL 基准表现。 |
| **[19] SSDE (Sparse‑Structured‑Dormant Exploration)** | 通过 **细粒度稀疏网络划分**（冻结前向迁移参数 + 可训练任务特定参数）以及 **Dormant‑guided Neuron Reactivation**，兼顾 **plasticity** 与 **stability**。 | 在 **Continual World (CW10‑v1)** 上实现 95 % 成功率，显著超越已有方法。 |
| **[21] Adversarial Preference‑based Policy Optimization (APPO)** | 将 **离线偏好RL** 表述为 **两人对抗游戏**，不再依赖显式置信集，提供 **样本复杂度** 上的理论保证。 | 连续控制任务（如 MuJoCo）中与 SOTA 离线 PbRL 方法持平或略优。 |
| **[30] Soft Policy Optimization (SPO)** | 用 **Soft‑RL** 替代 **On‑policy PPO**，支持 **任意在线/离线轨迹** 学习且无需独立的价值网络。 | 代码生成竞赛（Code‑contests）中 **pass@10** 超过 PPO，显著提升样本效率与多样性。 |
| **[40] Tractable Representations for Distributional HJB** | 将 **Continuous‑time RL** 中的 **Distributional HJB** 通过 **Quantile 表示** 近似，提供 **可求解的离散化** 方案。 | 理论证明 + 对连续控制任务的实验验证（未在摘要中具体列出） |
| **[51] Multi‑Fidelity Policy Gradient (MFPG)** | 结合 **高保真** 与 **低保真** 环境，使用 **控制变量** 形成 **无偏、方差降低** 的梯度估计。 | 在机器人仿真基准上，在低保真数据有利时显著提速；在低保真有害时仍保持鲁棒性。 |
| **[55] RL for Sequential Experimental Design** | 对比 **多种 RL 算法** 在实验设计中的 **信息增益最大化** 效果，发现 **Dropout / Ensemble** 方式更具泛化。 | 多种实验设计任务的实验，展示不同算法的优劣势。 |
| **[57] Uncertainty Quantification from Scaling Laws** | 通过 **NTK** 无限宽极限，分析 **MLP** 在不同训练集规模下的 **均值/方差** 行为，发现 **相对误差系数** 稳定不随 N 变化。 | 对 MNIST、CIFAR、卡路里回归任务的实证验证。 |

**共性**：大多数工作围绕 **离线/多任务/连续时间** 场景展开，强调 **样本效率**、**策略约束保守性**、**跨任务参数共享** 与 **稳健性**。  

**差异**：  
- **[8]** 侧重 **参数规模** 与 **critic/actor 比例**；  
- **[14]** 与 **[19]** 关注 **约束保守性 vs. 探索**；  
- **[21]** 提出 **对抗式框架** 解决 **偏好学习** 中的保守性难题；  
- **[30]** 通过 **Soft RL** 打破 **on‑policy** 限制；  
- **[40]** 与 **[51]** 则从 **连续时间** 与 **多保真** 视角提供 **理论可求解性** 与 **方差降低** 的新思路。

---

### 2.3 联邦学习、隐私保护与解释性  

| 编号 | 关键创新 | 场景/数据 | 实验亮点 |
|------|-----------|-----------|----------|
| **[12] Uncertainty‑aware eXplainable FL (UncertainXFL)** | 首次在 **FL** 中生成带 **不确定性分数** 的解释，解释在客户端生成后统一聚合。 | 多任务 / 多数据分布的联邦场景 | 相比不考虑不确定性的 SOTA 提升 **模型准确率 2.71 %**，**解释准确率 1.77 %**。 |
| **[31] pFedGAT (Personalized FL with Graph Attention)** | 使用 **GAT** 动态学习客户端间的潜在图结构，实现 **细粒度聚合权重**。 | 多种非 i.i.d. 分布（Fashion‑MNIST、CIFAR‑10/100） | 在 12 种 SOTA 方法中 consistently outperform。 |
| **[48] NoT (Weight Negation Unlearning)** | 基于 **权重取负** 的 **一次性扰动** 实现 **联邦卸载**，无需额外存储或原始数据。 | 三种数据集、三类模型结构 | 在 **卸载效率、通信/计算开销** 上显著优于现有基线。 |
| **[50] Fairness‑Aware LoRA under Demographic Privacy** | 在 **LoRA** 微调框架下实现 **分布式公平微调**（敏感属性不可见），评估 **orthogonality loss**、**adversarial** 与 **sensitive unlearning**。 | CelebA、UTK‑Face + ViT‑Base | **orthogonality loss** 稳定降低偏差且不牺牲或提升效用。 |

**共性**：围绕 **隐私约束**（不访问原始数据或敏感属性）展开，引入 **不确定性** 或 **图结构** 以提升 **解释性** 与 **公平性**。  

**差异**：  
- **[12]** 强调 **解释的不确定性**；  
- **[31]** 通过
