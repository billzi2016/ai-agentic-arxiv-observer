# 2025-07-21 · cs.LG · Part 1/1

> 论文数：68 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑07‑21 cs.LG（机器学习）每日研究动态报告**  
（共 68 篇论文，全文基于作者提供的标题与摘要，未作任何捏造或推断）

---

## Ⅰ. 本日热点方向概览

| 序号 | 研究主题 | 归类的论文数量 | 关键技术/模型关键词 |
|------|----------|----------------|----------------------|
| 1 | **图神经网络 & 图结构特征构建** | 5（[3],[4],[13],[41],[42]） | average controllability、Long‑Short Distance GNN、Multi‑view Graph Transformer、WR‑EFM、Theory of Mind (ToM) 评估 |
| 2 | **强化学习在实际系统中的迁移/安全** | 7（[2],[10],[21],[28],[30],[64],[65]） | Joint‑Local Grounded Action Transformation、Mixture of Autoencoder Experts、Federated Multi‑modal Learning、RL for satellite routing、Red‑Team MARL、Hyperbolic Transformers、Multimodal Fine‑grained Reasoning |
| 3 | **可解释/安全/隐私‑相关机器学习** | 9（[5],[9],[45],[46],[47],[48],[51],[54],[55]） | Direct Metric Optimization、Streaming Unlearning、Optimized Canary Auditing、LLM‑驱动合成表格、Gaussian Reward Modeling、Diffusion vs AR、HalMit、Variance‑aware Policy Optimisation、Dual Turing Test |
| 4 | **分布式/去中心化学习** | 5（[15],[31],[43],[44],[63]） | FLock 区块链‑FL、Optimal Batch‑size 控制、CSE‑FSL、Snake‑Optimiser驱动CNN‑LSTM‑Attention‑Adaboost、TorchAO |
| 5 | **物理驱动／科学发现的 ML** | 8（[8],[20],[35],[39],[56],[58],[68],[59]） | Temporal Basis Function、Adaptive Random Fourier Features、Geometric Hamiltonian NN、DIVA (Raman)、Hybrid‑Driven KG、Semantic‑aware GP、Hybrid ROM、Saddle‑point PINN |
| 6 | **大模型对齐、评估与审计** | 7（[12],[22],[24],[34],[38],[49],[57]） | Feel‑Good Thompson Sampling、Off‑Policy Corrected Reward Modeling、Data‑Aware DNAS、解释型异常检测、mmWave 多模态阻塞预测、Rectified Discrete Flow、Sparse Autoencoder 迁移 |
| 7 | **生成模型/采样加速** | 3（[7],[48],[52]） | CHORDS 多核 ODE 加速、Diffusion 在数据稀缺场景的优势、Fast‑VAT 可视化优化 |
| 8 | **医学/健康预测与跨域验证** | 4（[25],[27],[66],[67]） | MRI Radiomics、手术住院预测、氢能投资风险、跨机构血压预测 |
| 9 | **新理论 / 计算几何 / 复杂度** | 3（[62],[61],[64]） | Ternary ReLU 线性区间计数、NTK 在 Continual Learning、超曲率 RL |
| 10| **其他实用系统** | 6（[11],[14],[16],[17],[18],[19]） | PSID‑滤波/平滑、M‑DESIGN 证据图检索、PALM 采样预测、Channel Space Gridization、MAP‑估计收敛、基于超球面微积分的注意力机制 |

> **科普小结**：  
> - **图神经网络** 通过利用节点之间的拓扑关系，已从“结构提取”进一步向“结构生成”与“跨模态融合”延伸。  
> - **强化学习** 正在突破仿真‑真实（sim‑to‑real）鸿沟，尤其是多智能体交通、卫星网络与安全对抗场景。  
> - **隐私/可解释/安全** 的需求驱动了 **机器卸记**、**隐私审计**、**模型对齐** 的新算法，强调在不访问原始数据的前提下仍能评估或修改模型。  
> - **分布式学习** 正在摆脱中心服务器的单点故障，通过区块链、动态批量大小控制以及轻量化模型切分实现更安全、更高效的协同训练。  
> - **物理驱动的 ML** 将经典物理模型（如 Hamiltonian、随机微分方程）与深度学习“混合”，提升长期稳定性和可解释性。

---

## Ⅱ. 代表性工作详解（按方向组织）

### 1. 图学习与特征构造  

| 论文 | 核心贡献 | 方法亮点 | 实验场景/数据 |
|------|----------|----------|----------------|
| **[3] Feature Construction Using Network Control Theory and Rank Encoding for Graph Machine Learning** | 首次将 **average controllability**（网络控制理论度量）与 **rank encoding** 融合，用于生成无属性社交网络的节点特征。 | ① 将 NCT‑EFA（average controllability + 多种中心性）转化为固定维向量；② 通过 **rank encoding** 替代传统 one‑hot 度数编码。 | 四个社交网络数据集（GitHub Stargazers 等），在 6 种 GNN（GraphSAGE、GAT 等）上提升 ROC‑AUC 从 68.7% → 73.9%。 |
| **[4] Long‑Short Distance Graph Neural Networks and Improved Curriculum Learning for Emotion Recognition in Conversation** | 提出 **LSDGNN**——基于 DAG 的长距离图与短距离图双支路，用于捕获对话中远近情感依赖。 | • **Differential Regularizer** 保证两支路表征差异；• **BiAffine Module** 实现相互交互；• **Improved Curriculum Learning (ICL)** 引入 **weighted emotional shift** 以缓解情感类别不平衡。 | 在 **IEMOCAP** 与 **MELD** 两大情感对话数据集上均取得 SOTA。 |
| **[13] Universal crystal material property prediction via multi‑view geometric fusion in graph transformers** | 设计 **MGT**，在同一模型中并行融合 **SE3‑invariant** 与 **SO3‑equivariant** 图表示；使用轻量 **Mixture‑of‑Experts router** 动态加权。 | - 多任务自监督预训练；- 在晶体催化吸附能、钙钛矿带隙等任务上实现最高 **58%** 业界提升。 | 15+ 种晶体属性预测基准（包括公开材料数据库）。 |
| **[41] Graph Attention Specialized Expert Fusion Model for Node Classification** | 基于 **Wasserstein‑Rubinstein (WR) distance** 的 **WR‑EFM**，对不同类别的节点分别训练 **GCN** 与 **GAT**，再利用 WR‑distance 进行自适应加权融合。 | - 专家模型针对不同结构难度；- WR‑distance 为融合提供分布层面的相似度度量。 | PubMed 与 Cora 数据集；在 Category 2（最难）上提高 5.5% 准确率，整体 CV 降至 0.013。 |
| **[42] Small LLMs Do Not Learn a Generalizable Theory of Mind via Reinforcement Learning** | 探究 **RLVR**（基于奖励的强化学习）是否能让小型 LLM 获得 **Theory of Mind (ToM)** 能力。 | - 系统化训练 3 大 ToM 数据集（HiToM、ExploreToM、FANToM），在 **OpenToM** 上检验跨域泛化。 | 结果显示仅在内部数据分布上提升，跨域表现不升甚至下降，证明小模型难以获得通用 ToM。 |

**共性与差异**  
- **共性**：均围绕 **图结构的表达能力** 进行提升；通过加入 **额外的几何/控制/分布度量** 来弥补传统结构特征的不足。  
- **差异**：[3] 侧重 **无属性** 场景的 **特征生成**；[4] 关注 **情感对话** 中时空长短程依赖；[13] 将 **几何不变性** 与 **等变性** 融合到 **Transformer**；[41] 引入 **WR‑distance** 进行 **专家模型融合**；[42] 则把 **LLM** 与 **图学习** 的可能性作对照实验，指出小模型的局限性。

---

### 2. 强化学习在系统控制、交通、卫星、对抗与多步推理  

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **[2] Joint‑Local Grounded Action Transformation for Sim‑to‑Real Transfer in Multi‑Agent Traffic Control** | 将 **Grounded Action Transformation (GAT)** 扩展至 **多智能体 (MARL)** 交通信号控制，提出 **JL‑GAT**，在保持去中心化的同时利用邻居信息提升“落地”。 | - Decentralized GAT；- 采用 **邻域信息** 进行 **局部 grounding**。 | 多种路网、恶劣天气模拟实验，显著缓解 sim‑to‑real 性能衰减。 |
| **[10] Mixture of Autoencoder Experts Guidance using Unlabeled and Incomplete Data for Exploration in Reinforcement Learning** | 用 **Mixture of Autoencoder Experts** 将 **不完整/稀疏专家示范** 转化为 **可形状化的内在奖励**，引导探索。 | - 将相似度映射为 **shaped intrinsic reward**；- 自动填补缺失示范信息。 | 在稀疏与密集奖励的 RL 环境中，均表现出更稳健的探索与更高最终回报。 |
| **[21] FedMultiEmo: Real‑Time Emotion Recognition via Multimodal Federated Learning** | 跨设备 **隐私保护** 的情绪识别系统，融合 **CNN 视觉特征** 与 **Random Forest 生理特征**，采用 **FedAvg** 加权更新。 | - 多模态 **决策层投票**；- **Flower** 框架实现端到端边缘‑云部署。 | 在 FER2013 与自采集生理数据上，融合模型达 **87%** 精度，接近集中训练基准。 |
| **[28] On the Role of AI in Managing Satellite Constellations: Insights from the ConstellAI Project** | 在卫星星座管理中使用 **RL** 优化 **数据路由**（降低端到端时延）与 **资源分配**（电池/存储）。 | - RL 通过 **历史排队时延** 学习；- 与传统最短路算法直接对比。 | 多种星座配置、通信与遥感任务中均显著提升可伸缩性与灵活性。 |
| **[30] Red‑Team Multi‑Agent Reinforcement Learning for Emergency Braking Scenario** | 将 **红队** 车辆建模为 **干扰型智能体**，通过 **Constraint Graph Representation MDP** 与 **Threat Zone Model** 诱导 AV 产生极端危机场景。 | - “红队” 必须遵守安全规则的前提下主动干扰；- 状态感知式 **威胁量化**。 | 实验显示可系统性生成 Corner Cases，显著影响自动驾驶安全决策。 |
| **[64] Reinforcement Learning in hyperbolic space for multi‑step reasoning** | 将 **超曲率空间** 与 **Transformer** 结合，用于 **多步推理**（数学、最优控制）。 | - 超曲率嵌入捕获层次结构；- 在 **FrontierMath** 与非线性控制基准上分别提升 32‑44% 与 43‑45% 准确率。 | 同时实现 **计算时间 16‑32%** 的下降。 |
| **[65] Multimodal Fine‑grained Reasoning for Post Quality Evaluation** | 将 **多模态细粒度关系推理** 用于社交平台帖子的质量排序，提出 **MFTRR** 框架。 | - **Local‑Global Semantic Correlation Module** + **Multi‑Level Evidential Relational Reasoning**；- 最大信息融合抑制噪声。 | 在三套自建多模态数据集与公开 Lazada‑Home 上，NDCG@3 提升最高 **9.52%**。 |

**共性与差异**  
- **共性**：均在 **真实系统**（交通、卫星、汽车、社交媒体）中尝试 **sim‑to‑real** 或 **跨模态** 的 RL 迁移，强调 **安全** 与 **对抗**。  
- **差异**：[2] 与 [21] 聚焦 **去中心化 / 隐私** 的 MARL；[28] 与 [30] 关注 **大规模物理系统** 与 **对抗场景**；[64] 与 [65] 则把 RL 与 **复合几何/多模态推理** 相结合，展示了 RL 在 **高层认知任务**（推理、质量评价）上的潜力。

---

### 3. 隐私、可解释、对齐与模型审计  

| 论文 | 核心贡献 | 方法亮点 | 实验/结果 |
|------|----------|----------|-----------|
| **[5] Exact Reformulation and Optimization for Direct Metric Optimization in Binary Imbalanced Classification** | 首次给出 **precision/recall、Fβ** 直接指标的 **exact constrained reformulation**（ERO），使用 **exact penalty 方法** 求解。 | - 不依赖平滑近似；- 适用于 **FPOR、FROP、OFBS** 三种场景。 | 在多个基准数据集上优于现有近似方法，显示出更精准的指标控制。 |
| **[9] Machine Unlearning for Streaming Forgetting** | 将 **流式数据删除** 建模为 **分布漂移** 问题，提出 **Streaming Unlearning** 算法，在无需访问原始训练数据的情况下实现高效卸记。 | - 理论误差界为 **O(√T + V_T)**；- 只需估计当前分布变化。 | 多模型、多数据集实验验证了误差界的紧致性与效率。 |
| **[45] Optimizing Canaries for Privacy Auditing** | 使用 **元梯度** 优化 **canary 样本**，提升 **DP‑SGD** 监督审计的下界 Tightness。 | - 通过元学习发现最具信息量的 canary；- 可从非私有 SGD 迁移。 | 在图像分类任务中，隐私下界提升超过 **2×**。 |
| **[46] FASTGEN: Fast and Cost‑Effective Synthetic Tabular Data Generation with LLMs** | 将 **LLM** 用于一次性生成 **字段分布脚本**，随后批量采样，大幅降低生成 **大规模表格数据** 的计算成本。 | - 自动字段类型识别；- 脚本化采样而非逐条生成。 | 与直接 LLM 生成相比，保持或提升多样性与真实度的同时，成本下降数十倍。 |
| **[47] GUI‑G²: Gaussian Reward Modeling for GUI Grounding** | 将 GUI 交互的奖励从 **二元稀疏** 改为 **连续 Gaussian**，实现更丰富的梯度信息。 | - 自适应方差匹配元素大小；- 双奖励（点奖励 + 覆盖奖励）。 | 在 ScreenSpot 系列基准上最高 **24.7%** 的提升，显著提升对未见布局的鲁棒性。 |
| **[48] Diffusion Beats Autoregressive in Data‑Constrained Settings** | 系统研究 **masked diffusion** 与 **AR** 在 **数据稀缺**、**计算充足** 场景的对比，发现 diffusion 在此类条件下显著优于 AR。 | - 推导 **critical compute threshold**；- 解释为 **随机遮罩** 的数据增强效应。 | 在多项任务上实现更低验证损失及更好下游性能。 |
| **[51] Towards Mitigation of Hallucination for LLM‑empowered Agents: Progressive Generalization Bound Exploration and Watchdog Monitor** | 提出 **HalMit** —— 基于 **generalization bound** 的黑盒监控框架，以 **分形采样** 触发潜在幻觉并实时检测。 | - 无需模型内部信息；- 通过概率界估计幻觉概率
