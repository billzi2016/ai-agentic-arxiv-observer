# 2024-11-29 · cs.LG · Part 1/1

> 论文数：48 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑11‑29 cs.LG 每日研究动态报告**  
（共 48 篇论文，按研究主题归类，重点概括每篇的核心贡献、方法特点、实验对象及实验结果）

---

## 一、零样本强化学习与策略表示  

| 编号 | 论文题目 | 核心贡献 | 方法要点 | 实验场景 / 数据 | 关键结果 |
|------|-----------|----------|-----------|----------------|----------|
| 1 | **Proto Successor Measure: Representing the Behavior Space of an RL Agent** | 提出 **Proto Successor Measure (PSM)**：一组与策略无关的基函数，可线性组合得到任意行为（访问分布）。 | 通过 **reward‑free** 交互数据学习基函数；测试时只需对给定奖励函数求线性权重，即可得到最优策略。 | 在多个离散/连续环境中，使用仅一次的 reward‑free 数据进行训练。 | 能在 **零交互** 情况下对任意奖励函数产生最优策略，验证了“行为空间全覆盖”属性。 |
| 10 | **RL‑SPH: Learning to Achieve Feasible Solutions for Integer Linear Programs** | 将 **强化学习** 用于 **ILP 起始启发式**（start primal heuristic），实现 100% 可行解生成；对非二元整数同样有效。 | 基于 RL 的策略学习，用于直接构造可行解而非仅提升已有启发式。 | 多组公开的 ILP 基准（包括非二元变量），与现有 start heuristics 对比。 | 可行解率 100%；平均 **primal gap** 降低 28.6×，**primal integral** 降低 2.6×。 |
| 14 | **Solving Rubik's Cube Without Tricky Sampling** | 首次用 **纯策略梯度** 网络在 **2×2×2 Rubik’s Cube** 上实现 **>99.4%** 的解成功率，且不依赖于“接近目标状态”的采样。 | 网络预测 **状态间的 cost pattern**；训练仅用 **完全随机扰动的起始状态**，不使用树搜索。 | 2×2×2 Rubik’s Cube，随机扰动 50 000 次。 | 只用单一策略网络即可在几乎所有乱序状态下求解，展示稀疏奖励任务的可行新范式。 |
| 32 | **CAREL: Instruction‑guided reinforcement learning with cross‑modal auxiliary objectives** | 在 **语言指令驱动的目标达成 RL** 中，引入 **跨模态辅助任务**（视频‑文本检索损失）以及 **instruction tracking** 机制，可自动追踪指令进度。 | 采用 **跨模态检索** 辅助损失 + 进度追踪；在多模态环境中提升样本效率。 | 多任务、多环境的语言‑指令导航基准。 | 相比基线在样本效率和跨环境泛化上均有显著提升。 |
| 27 | **HVAC‑DPT: A Decision Pretrained Transformer for HVAC Control** | 将 **Decision‑Pretrained Transformer (DPT)** 与 **in‑context RL** 结合，实现 **跨楼宇零样本** 的多区 HVAC 控制。 | 先用多种 RL 代理在仿真环境产生交互序列，训练因果 Transformer；部署时通过 **in‑context 细化** 而无需微调。 | 未见过的建筑模型（3‑5 区），对比传统 HVAC 控制器。 | 在未见建筑上能降低能耗 **≈45%**，展示“决策预训练+上下文微调”在物理控制中的潜力。 |

**趋势解读**  
- **行为空间的线性基表示**（PSM）为 **zero‑shot RL** 提供了理论层面的完整性证明，后续工作可以围绕基函数学习的高效性与可解释性展开。  
- 传统的 “从解近端采样” 被 **Rubik’s Cube** 的全随机起始实验所取代，提示稀疏奖励任务可以通过 **cost‑pattern 预测** 与 **策略梯度** 直接学习。  
- 将 **语言指令** 与 **跨模态检索** 相结合（CAREL），以及 **Decision‑Pretrained Transformer**（HVAC‑DPT）显示出 **多模态、跨任务迁移** 的新路径，对工业控制与人机交互均有重要意义。  

---

## 二、图神经网络：安全、可解释与新结构  

| 编号 | 论文题目 | 核心贡献 | 方法要点 | 实验对象 | 关键结果 |
|------|-----------|----------|-----------|----------|----------|
| 3 | **Gradient Inversion Attack on Graph Neural Networks** | 首次系统化 **从梯度恢复节点特征与图结构**（GLG 攻击），针对 GCN 与 GraphSAGE。 | 通过利用图数据的 **邻接稀疏性** 与 **特征分布**，在节点/图分类任务的梯度泄露情形下重构原始图。 | 两类公开图数据集（Cora、PubMed 等）进行节点分类、图分类实验。 | 实验与理论均表明，GLG 能显著恢复 **节点特征 + 边结构**，突显 GNN 联邦学习的隐私风险。 |
| 9 | **GEFM: Graph‑Enhanced EEG Foundation Model** | 将 **图神经网络** 融入 **EEG 基础模型**，同时捕获时序与跨通道关系。 | 结合 **masked autoencoder** 与 **GNN**（如 GCN）进行大规模无监督预训练；在下游任务（如 病理分类）中使用相同 backbone。 | 使用公开 EEG 数据集（如 SEED、TUH），评估三类下游任务。 | GCN‑版 GEFM 在所有任务上 **显著优于仅时序模型**，证明跨通道图结构的必要性。 |
| 25 | **Graph Neural Networks for Heart Failure Prediction on an EHR‑Based Patient Similarity Graph** | 将 **EHR** 构造成 **患者相似度图**，并探索 **GraphSAGE、GAT、Graph Transformer** 在心衰预测中的效果。 | 使用 **K‑NN** 在诊断/手术/药物嵌入上构图；通过 **注意力/Transformer** 捕获全局关系。 | MIMIC‑III 数据集，预测下次就诊是否出现心衰。 | **Graph Transformer** 达到 **AUROC 0.7925、AUPRC 0.5168**，且解释性优于传统 RF。 |
| 45 | **Multigraph Message Passing with Bi‑Directional Multi‑Edge Aggregations** (MEGA‑GNN) | 首次在 **多图（parallel edges）** 场景下提出 **两阶段聚合**（边聚合 → 节点聚合），实现 **置换等变** 与 **通用性**。 | 边层先对同一对节点的多条边进行聚合，再对不同邻居的消息进行聚合；在严格总序条件下具 **universality**。 | 反洗钱（Anti‑Money Laundering）数据集、钓鱼网站检测数据集。 | 在 AML 上 **提升 13%**，在钓鱼数据上对少数类 F1 与基线持平。 |
| 47 | **Attribute‑Enhanced Similarity Ranking for Sparse Link Prediction** (Gelato) | 通过 **属性驱动的图学习** 与 **拓扑启发式** 相结合，解决 **真实稀疏图** 链接预测的评价偏差。 | 1）使用 GNN 学习节点属性表示；2）引入 **Ranking loss** 处理类不平衡；3）硬负采样基于图划分。 | 多种现实稀疏网络（如社交、学术引用）。 | 在不平衡设置下 **显著超越** 现有 GNN 基线，验证属性增强的有效性。 |
| 41 | **Modelling Networked Dynamical System by Temporal Graph Neural ODE with Irregularly Partial Observed Time‑series Data** | 将 **Graph Neural ODE** 与 **时间可靠性机制** 结合，能够在 **不规则、部分观测** 的图时序数据上恢复动态并预测。 | 引入 **可靠度加权** 与 **时间感知** 的 ODE 求解器；对缺失点进行加权学习。 | 多种网络系统仿真数据（如 电网、交通网络）。 | 在缺失率高达 30% 的情况下仍能精准重建动力学，显示对 **不规则采样** 的鲁棒性。 |
| 43 | **Enhanced Spatial Clustering of Single‑Molecule Localizations with Graph Neural Networks** (MIRO) | 使用 **递归 GNN** 对单分子定位点云进行 **坐标变换**，提升后续传统聚类算法的效果。 | GNN 学习将噪声点映射到更易聚类的空间；支持 **多尺度、多形状** 的聚类需求。 | 多套显微镜实验数据（包括高密度与噪声数据）。 | 在所有基准上聚类指标提升 **10%‑20%**，并展示在神经科学与生态学中的潜在应用。 |

**趋势解读**  
- **隐私泄露**：GLG 攻击明确指出 **梯度共享** 在图联邦学习中的风险，后续需要 **梯度加密／正则化** 或 **安全聚合**。  
- **结构化特征**：从 **EEG‑GNN**、**多图聚合**（MEGA‑GNN）到 **属性增强链接预测**（Gelato），可以看到 **图结构** 与 **节点/边属性** 的融合正在成为提升模型表达力的关键方向。  
- **稀疏/不规则数据**：MIRO、MEGA‑GNN、Temporal GNN‑ODE 等工作展示了 **对稀疏/不规则观测** 的鲁棒处理方法，这对实际工业、医学等领域的数据具有重要意义。  

---

## 三、跨模态/大模型的自监督与鲁棒认证  

| 编号 | 论文题目 | 核心贡献 | 方法要点 | 数据/任务 | 关键结果 |
|------|-----------|----------|-----------|-----------|----------|
| 22 | **JetFormer: An Autoregressive Generative Model of Raw Images and Text** | 首个 **仅解码器‑only Transformer**，直接对 **原始像素** 与 **文本** 进行 **自回归建模**，省去任何预训练的视觉/文本编码器。 | 将 **Normalizing Flow** 转为 **soft‑token** 图像表示；与 Transformer 共享同一自回归头；既能 **生成** 也能 **理解**。 | 大规模图文对齐数据（如 LAION‑5B 子集）。 | 在 **text‑to‑image** 生成质量上与 VQ‑VAE/VAE 基线持平，同时在 **图像理解**（分类/检索）上表现出色。 |
| 28 | **Dual Risk Minimization: Towards Next‑Level Robustness in Fine‑tuning Zero‑Shot Models** | 将 **经验风险** 与 **最坏情况风险** 结合，利用 **LLM 生成的核心特征描述** 构造 **zero‑shot 预测** 作为最坏风险的代理。 | 双风险目标：`ERM + λ·WorstRisk`；核心特征通过 LLM 提取；在微调时保持核心特征不变。 | CLIP‑ViT‑L/14@336 在 ImageNet、WILDS‑iWildCam、WILDS‑FMoW 等 OOD 基准。 | **Out‑of‑distribution** 准确率分别提升 **1.2‑4.7%**，创下该任务新 SOTA。 |
| 23 | **Risk‑Averse Certification of Bayesian Neural Networks** (RAC‑BNN) | 为 **BNN** 引入 **CVaR**（条件风险价值） 进行 **鲁棒认证**，并使用 **模板多面体** 表示输出集合。 | 通过抽样 + 优化求解 *概率* 上的最坏输出；结合 **CVaR** 计算风险‑感知的证书。 | 多个回归与分类基准（UCI、MNIST、CIFAR‑10 等）。 | 相比最新证书方法，**证书界限更紧**、计算效率更高，能够捕获 **风险场景**。 |
| 31 | **Riemannian Denoising Model for Molecular Structure Optimization with Chemical Accuracy** | 将 **物理感知的黎曼流形** 引入 **去噪扩散模型**，在 **内部坐标** 上建模分子势能面。 | 使用 **Riemannian metric** 代替欧氏，配合 **去噪模型** 预测能量梯度；实现 **<1 kcal/mol** 误差。 | QM9、QM7‑X、GEOM 大分子数据集。 | 在结构/能量预测上均优于欧氏去噪基线，达到 **化学精度**。 |
| 24 | **A Note on Small Percolating Sets on Hypercubes via Generative AI** | 使用 **PatternBoost**（生成式 AI 模式识别）改进 **超立方体 bootstrap percolation** 上的上界。 | 通过 AI 自动搜索模式，发现更紧的上界。 | 理论图论问题（超立方体的渗透集合大小）。 | 获得 **轻微** 的上界改进，展示生成式 AI 在**数学发现**中的潜力。 |

**趋势解读**  
- **全自回归跨模态模型**（JetFormer）展示了 **去除模态专用编码器** 的可行性，为 **统一大模型** 的设计指明方向。  
- **鲁棒微调**（Dual Risk Minimization）与 **风险认证**（RAC‑BNN）显示了 **安全/可靠性** 正在从 **后期评估** 向 **
