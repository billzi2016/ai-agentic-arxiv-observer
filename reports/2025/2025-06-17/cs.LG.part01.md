# 2025-06-17 · cs.LG · Part 1/1

> 论文数：74 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑17 cs.LG 研究动态报告  
（共 74 篇论文，按照主题进行系统梳理）

---

## 一、热点方向概览  

| 方向 | 核心焦点 | 代表性论文（编号） |
|------|----------|-------------------|
| **1️⃣ 大语言模型 / 基础模型的跨域扩展** | ① 从自然语言向硬件设计、图结构、时序、医学等多模态迁移；② 利用 LLM 生成结构先验（同质性、知识库）或作为微调/适配的 “软” 参考；③ 模型上游‑下游的 **上溯/下潜** 关系被重新审视。 | 1、4、6、7、16、22、31、45、58、69、71 |
| **2️⃣ 图神经网络 (GNN) 与图基础模型** | - 预训练‑微调统一框架（随机游走、随机投影）<br>- 损失函数系统评估与混合损失的优势<br>- 对时变图、中心性、同质性进行专门建模 | 4、6、7、16、22、31 |
| **3️⃣ 时间序列 / 时空预测的基础模型** | - **TSFM（Time‑Series Foundation Model）** 零样本预测能力凸显；<br>- 多尺度微调 (MSFT) 成为提升下游性能的通用技巧；<br>- Koopman‑RNN、光谱‑GNN、超网络等把物理/频域先验注入预测器。 | 2、5、38、60、73 |
| **4️⃣ 强化学习 (RL) 在安全/医学/工业的落地** | - **离线 RL** 处理混合动作空间（机械通气）<br>- 层次 RL 解决城市级交通信号协同（HALO）<br>- 延迟/不可观测交互层 (ACDA) 让 RL 在网络控制中更稳健<br>- 通过 **安全约束**、**解释漂移** 等机制提升可部署性。 | 11、24、27、29、45、59、62 |
| **5️⃣ 可解释性、鲁棒性与公平性评估** | - **TriGuard** 把形式化鲁棒验证、归因熵、漂移三位一体<br>- 对 **模型安全** 的细粒度审计 (Attribution Drift、OOD 检测) <br>- **公平性** 在“双倾斜”数据、医学子群、马尔可夫多人臂等场景的系统实验。 | 15、18、23、28、47、59 |
| **6️⃣ 高效训练 / 内存优化** | - **DiffusionBlocks** 通过残差‑扩散等价实现块式训练；<br>- **Flat‑Channels** 揭示梯度流向 infinity 的几何结构；<br>- **Feasibility‑Driven Trust‑Region BO**、**SVD‑MoE (MoORE)** 等在算力受限下提升模型容量。 | 14、57、50、31 |
| **7️⃣ 联邦学习、隐私与模型合并** | - **DP‑Ditto** 量化隐私‑收敛‑公平三者权衡；<br>- **FedOne** 与 **Event‑Driven VFL** 强调查询/通信成本；<br>- **Less‑is‑More** 与 **Posterior‑Correction** 重新阐释长时微调对模型合并的负面影响。 | 17、55、54、8、19 |
| **8️⃣ 知识蒸馏、数据压缩与泄漏风险** | - **Dataset Distillation** 的软标签泄露记忆样本；<br>- **Kolmogorov‑Arnold Energy Model (KAEM)** 通过可解释的 1‑D 潜在实现快速生成；<br>- **Variational Information‑Theoretic OOD** 为检测提供理论框架。 | 12、35、13 |
| **9️⃣ 应用驱动的专门模型** | - **免疫细胞** 两光子自荧光 + CNN 分类<br>- **煤气排放** CFD‑surrogate + 序贯蒙特卡洛<br>- **MS 残疾进程** 多模态 FM 基准<br>- **蛋白质折叠** PLAME 轻量 MSA 生成 | 34、48、60、74 |

> **整体趋势**：从 **单一任务、单模态** 向 **跨模态、跨任务、跨域的基础模型** 迁移；与此同时，**安全/公平/解释** 的评估体系日趋综合，**高效训练**（内存、算力）与 **隐私/合并** 的方法成为不可或缺的配套技术。

---

## 二、代表性工作深度拆解  

### 1️⃣ 大语言模型与基础模型的跨域扩展  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验与应用 |
|------|------|----------|----------|------------|
| **1** | Comprehensive Verilog Design Problems … | 首个面向 **硬件 RTL 设计与验证** 的 LLM/Agent 基准 CVDP（783 题、13 类任务） | 提供 **非代理** 与 **代理** 两种交互格式；使用开源 RTL 解释器进行代码评估；综合 BLEU + LLM‑judging 评分 | 现有最强模型在 **pass@1 ≤ 34 %**，暴露硬件领域的模型能力缺口 |
| **3** | Transformers Learn Faster with Semantic Focus | 系统性实验发现 **输入依赖稀疏注意**（semantic‑focus）比全连接注意收敛更快、泛化更好；提出 **软最大稳健性 ↔ Lipschitz** 的理论解释 | 归纳 **输入无关稀疏** 不带收益；给出稀疏模式满足 **稳定性提升** 的充要条件 | 在 BERT、ViT、GPT‑类模型上验证，显著加速前期学习 |
| **4** | Toward a Graph Foundation Model … | 将 **随机游走** 作为图的序列化方式，设计 **Context Prediction Loss**，实现跨数据集的 **Transformer‑Graph** 预训练 | 理论证明随机游走能够区分节点邻域；预训练后在 **节点分类 / 链路预测** 多任务上实现 **零样本** 能力 | 代码公开，显示出图基模型潜在的“通用性” |
| **16** | Enhancing Spectral Graph Neural Networks with LLM‑Predicted Homophily | 通过 **LLM** 预测图的 **同质性比例**（仅需少量节点对提示），将该全局先验注入 **Spectral Filter** 设计 | 轻量 **Prompt‑to‑Homophily** 管线，无需改图结构、无额外训练 | 在 Cora、Pubmed、异质图上显著提升 **节点分类**，尤其在 **异构图** 上提升 3‑5 % |
| **45** | TGDPO: Harnessing Token‑Level Reward Guidance for Enhancing DPO | 将 **Token‑Level PPO** 的奖励拆解为 **序列级 DPO** 目标，推导 **闭式最优 token‑policy** 与 **Bradley‑Terry** 评分函数；提出 **Token‑Level Reward Guidance** | 在 **MT‑Bench、AlpacaEval2、Arena‑Hard** 上提升 **win‑rate** 4‑7.5 % | 代码开源，提升了 DPO 在细粒度对齐上的表现 |
| **58** | Revisiting Reinforcement Learning for LLM Reasoning … | 构建 **Guru** 语料库（92 k 可信推理实例，覆盖 6 大推理域）并系统复验 RL 在不同域的效能；给出 **跨域 RL** 能提升 **未见域** 绩效的证据 | 训练 **Guru‑7B / Guru‑32B**，在 17‑task 基准上分别提升 **7.9 % / 6.7 %** | 公布数据、模型、评测脚本，推动公开 RL‑LLM 对齐研究 |
| **69** | RedTopic: Toward Topic‑Diverse Red Teaming of LLMs | 设计 **多目标 RL** 框架，使生成的对抗提示在 **主题多样性** 与 **攻击强度** 两端均衡；通过 **上下文化生成** 与 **聚合奖励** 实现 | 在 **Prompt‑Injection、Hallucination、Toxicity** 三类攻击上均超越基线 20‑30 % | 代码公开，为 LLM 安全评估提供更全面的红队工具 |

**共性**：这些工作都把 **LLM** 从 “语言” 拓展到 **结构化任务**（硬件、图、推理、红队），并借助 **提示工程**、**外部知识**（随机游走、同质性、领域规则）或 **稀疏注意** 来提升模型的 **语义聚焦** 与 **任务适配** 能力。  
**差异亮点**：  
- **1** 专注基准创建，提供硬件真实场景；  
- **3** 给出稀疏注意的 **理论-实验双重解释**；  
- **4** 首次把 **随机游走** 视作 **Transformer 序列化** 手段；  
- **16** 通过 **LLM 推断全局结构**（同质性）实现 **光谱滤波** 调整；  
- **45、58、69** 从 **RL 角度** 探索 **token‑level** 与 **多目标多域** 对齐/红队，说明 RL 在 LLM 调优的日趋细粒度化。

---

### 2️⃣ 图神经网络与图基础模型  

| 编号 | 题目 | 关键创新 | 任务/实验 |
|------|------|----------|-----------|
| **6** | Evaluating Loss Functions for GNNs … | 规模化评估 **7 种 GNN 架构 × 30+ 损失**（混合 & 单）在 **21 项指标** 上的交叉表现；发现 **Hybrid Loss + GIN + Cross‑Entropy** 在 **inductive** 设定下最稳健 | 真实数据集（OGB‑MolPCBA、Proteins、etc） |
| **7** | CLGNN: Contrastive Learning for Temporal Betweenness Centrality | 解决 **TBC** 计算昂贵、标签不平衡；提出 **双聚合（mean + edge‑to‑node multi‑head）** + **KContrastNet**（聚类引导对比学习） | 在 5 大时间网络上实现 **> 600×** 速度提升、MAE 降低 31‑5× |
| **22** | Equivariance Everywhere All At Once … | 从 **群论** 出发，构造 **节点‑标签‑特征三层置换等变/不变** 线性层，证明 **Universal Approximation**；实现 **Zero‑Shot** 节点预测 | 29 个节点分类基准，显示 **样本量增加** 时零样本表现稳步提升 |
| **31** | MoORE: SVD‑based Model MoE‑ization … | 对预训练权重做 **SVD**，在奇异值上加入 **可学习 router**，形成 **Mixture of Orthogonal Rank‑one Experts**；保证 **列空间不变**，避免 **任务冲突** 与 **遗忘** | 在 **GLUE、SuperGLUE、Multi‑Task** 场景下相较 LoRA、Adapter 更稳健 |
| **71** | LoRA‑Mixer: Coordinate Modular LoRA Experts Through Serial Attention Routing | 将 **LoRA** 插入 **Transformer 注意力投影层**（Q、K、V、O），采用 **Serial Top‑k Routing + Routing Specialization Loss**，实现 **Token‑Level** 专家分配 | 在 **GSM8K、HumanEval、GLUE** 等 15 项基准上 **+3‑4 %** 效果，参数占比仅 48 % |

**共性**：对 **图结构的高阶对称性**、**时序依赖** 与 **任务冲突** 的理论化处理（等变性、SVD‑MoE、对比学习）成为提升 **可迁移性、鲁棒性** 的关键。  
**独特点**：  
- **7** 聚焦 **Temporal Betweenness**（稀有的时间路径中心性）并用 **聚类‑对比** 解决极度不平衡；  
- **22**
