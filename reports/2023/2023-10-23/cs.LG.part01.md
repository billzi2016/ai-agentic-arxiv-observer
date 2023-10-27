# 2023-10-23 · cs.LG · Part 1/1

> 论文数：85 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑10‑23 cs.LG 每日研究动态报告**  
（共 85 篇论文，全文基于标题与摘要，未做任何推测或捏造）

---

## Ⅰ. 当日热点方向概览  

| 方向 | 关键论文数量 | 代表性主题 |
|------|--------------|-----------|
| **图神经网络（GNN）及其高效、可解释、迁移学习** | 12 | 预计算‑混合 HGNN、负样本消除的对比学习、结构公平、无标签评估、统一预训练 Prompt、潜在图推断（Neural Snowflake） |
| **强化学习（RL）及其安全/多策略** | 9 | 多样化策略学习、离线 RL 抗污染、基于偏好/随机化的 RLHF、连续控制的隐式微分、模型偏置（Primacy）纠正、探索‑利用的解释性 Bandit |
| **联邦学习（FL）/隐私保护** | 11 | 模型切分（FedSplitX、Λ‑Split）、压缩通信、异构客户端调度、失衡‑aware、无标签模型评估、持续联邦学习协同回放、Serverless FL |
| **大语言模型（LLM）与自监督、提示学习** | 9 | 低资源/不平衡文本元学习、标签‑自由多标签分类（Text2Topic）、注意力‑驱动序列压缩（SpecTr）、LLM 可信学习（IML） |
| **优化算法与理论** | 9 | Sign‑based 非凸加速、Adam‑二阶视角、Saddle‑Free Newton 近似、随机探索的贝叶斯优化、K‑order 近似求解、MCMC‑DP、梯度‑向量产品、基于核的策略梯度压缩 |
| **医疗/生物信息、跨模态图学习** | 10 | 药物推荐（KindMed）、T1D 深度学习安全、血糖时序、蛋白‑蛋白相互作用、单细胞因果学习、合成 EHR（Diffusion）以及多模态疫情预测 |
| **公平性与偏差校正** | 5 | 结构公平（SFairGNN）、群体内公平（Canonical Transformation）、高置信度公平表示、异常检测（信息流审计） |
| **其他创新** | 10 | 能量‑基交互推断（NIIP）、多臂休止带预训练（PreFeRMAB）、自监督图对比学习（GraphRank）、自监督时序归一化（EDAIN）等 |

> **总体趋势**：  
> 1. **图神经网络向高效、可解释、跨任务迁移** 迁移；  
> 2. **强化学习与安全/多策略并行**，尤其在离线、偏好学习、异常检测方面取得突破；  
> 3. **联邦学习在系统异构、隐私分割、压缩通信上快速落地**；  
> 4. **大模型的轻量化、提示调优、数据高效学习** 成为热点；  
> 5. **优化理论继续向弱假设、二阶信息、随机化方向** 前进。  

下面对每个方向作更细致的梳理，并列出代表性工作及其核心贡献。

---

## Ⅱ. 图神经网络（GNN）及其衍生技术  

### 1）**高效异构图学习**  
- **[4] Random Projection Heterogeneous Graph Neural Network (RpHGNN)**：提出 **propagate‑then‑update** 框架，使用 **Random Projection Squashing** 将计算复杂度线性化，引入 **Relation‑wise Neighbor Collection** 与 **Even‑odd Propagation Scheme** 实现更细粒度邻居聚合。实验显示在 7 个基准上 **state‑of‑the‑art** 且比最强基线快 230%。  
- **[6] GraphRank**：针对 **InfoNCE** 的负样本误判（假负）问题，重新定义负样本集合，使同类别节点不再被错误视作负例，实现 **简单却高效** 的图对比学习，提升节点/边/图级下游任务。  

### 2）**结构公平与偏差校正**  
- **[8] SFairGNN**：发现图边缘（marginal）节点在 GNN 中表现更差，引入 **邻居扩展结构去偏** 与 **hop‑aware attention** 双机制，实现 **结构公平**（structure fairness）提升，同时保持整体性能。  
- **[63] Canonical Data Transformation**：在非图任务中提出 **inter‑与 within‑group fairness** 的双重公平约束，通过 **特征映射到公平规范域** 保证同组内部相对排序不变。实验在 COMPAS、Law School 数据上显示公平性显著提升且精度损失极小。  

### 3）**无标签模型评估**  
- **[16] GNNEvaluator**：构造 **DiscGraph** 数据集，用 GNN 输出的潜在嵌入与预测分布度量 **图分布差异**，训练二阶段评估网络在 **未见且无标签图** 上直接估计节点分类精度，克服传统交叉验证的标签依赖。  

### 4）**图预训练与 Prompt**  
- **[42] ULTRA‑DP**：在 **多任务图双 Prompt** 框架下，对 GNN 注入 **任务标识 + 位置标识**，并通过 **Prompt‑based transferability test** 自动挑选最相关预任务；还提出 **k‑nearest‑neighbors** 级别的图‑预任务，显著提升混合预训练的下游表现。  
- **[73] HetGPT**：针对 **异构图** 的 Prompt 方法，使用 **虚拟类 Prompt + 异构特征 Prompt** 将下游任务映射回预训练任务，同时设计 **多视图邻居聚合** 捕获异构结构，提升 HGNN 在半监督节点分类上的效果。  

### 5）**潜在图推断**  
- **[55] Neural Snowflake**：提出 **可训练的分形度量**（Neural Snowflake），在 **低维空间** 实现 **等距嵌入** 任意有限加权图，证明对 **低维多粒度** 的潜在图推断无“维灾难”。在基准上匹配或超越最先进的潜在图模型，且不需随机搜索。  

### 6）**图对比学习新视角**  
- **[31] SimSGT**：对 **Masked Graph Modeling** 中 **Tokenizer / Decoder** 进行系统化分析，提出 **子图‑级 Tokenizer** 与 **Remask‑Decoding**，显著提升分子图自监督表征性能。  

### 7）**其他图相关创新**  
- **[21] Lagrangian Multipliers for MILP**：借助 **GNN‑based Encoder‑Decoder** 直接预测 MILP 的 **拉格朗日乘子**，一次性输出高质量上界，闭合 85% 的松弛‑B‑Bound Gap。  
- **[70] Triple Simplex Matrix Completion**：在费用预测场景下引入 **三重单形约束** 的非负矩阵完成模型，保证预测满足预算约束且具可解释性。  

---

## III. 强化学习（RL）与安全/多策略  

### 1）**多样化策略学习**  
- **[5] SIPO (State‑based Intrinsic‑reward Policy Optimization)**：提出 **基于状态距离的多样性度量**，并比较 **Population‑Based Training (PBT)** 与 **Iterative Learning (ITR)**，证明 ITR 在计算效率上可匹配 PBT，同时得到 **行为上可解释、具多样性的策略**（机器人行走、多人博弈）。  

### 2）**离线 RL 的鲁棒性**  
- **[11] Corruption‑Robust Offline RL**：在 **general function approximation** 框架下引入 **不确定性加权** 迭代，实现对 **样本被对手篡改（corruption）** 的理论鲁棒性，误差上界与 **腐败量 ζ** 成线性关系，在线性 MDP 时匹配已知下界。  

### 3）**基于偏好的 RLHF**  
- **[13] Preference‑based RLHF via Randomization**：在 **线性 MDP** 中使用 **随机化主动学习** 达到 **近似最优 regret** 与 **最小 query complexity**，并推广到 **非线性函数近似**（基于 Thompson Sampling），提供 **贝叶斯 regret‑query 权衡** 的新解。  

### 4）**连续控制的隐式微分**  
- **[2] Implicit Differentiation for Optimal Control**：针对 **非凸、约束离散时间最优控制**，直接求解 **IFT** 产生的矩阵方程，利用 **变量消元** 将梯度计算复杂度 **线性** 于时间步数，并实现 **并行化**，在 6‑DoF 四旋翼与火箭着陆等任务上显著提升学习效率。  

### 5）**模型偏置（Primacy）**  
- **[56] Primacy Bias in Model‑based RL**：发现 **world‑model** 的 **Primacy Bias**（对早期数据的过度记忆）是 MBRL 性能下降的根源，提出 **world model resetting**，在 **MBPO / DreamerV2** 上显著提升 MuJoCo、DeepMind Control 与 Atari 100k 的表现。  

### 6）**Exploration‑oriented Bandits**  
- **[30] CODE (Constrained Optimal Design)**：在 **多臂 & 线性 Bandit** 中引入 **模型误差** 作为可解释性度量，利用 **约束最优实验设计** 实现 **解释性、效率兼备** 的探索策略，理论上取得 **近似最优 regret**。  

### 7）**多臂休止带（RMAB）预训练**  
- **[7] PreFeRMAB**：构建 **神经网络预训练** 的 RMAB 模型，支持 **continuous state**、**zero‑shot** 对未见 RMAB 的直接推断，并提出 **λ‑network** 更新规则，显著提升在 **健康、广告、反偷猎** 等真实场景的样本效率。  

### 8）**深度 RL 与多样本 Priors**  
- **[45] Diverse Priors for Deep RL**：在 **ensemble‑based 不确定性** 中加入 **多样化的先验网络**，提升探索效率，在经典控制与更复杂任务上超越随机先验。  

### 9）**大尺度策略梯度压缩**  
- **[33] Policy Gradient with Kernel Quadrature**：用 **高斯过程** 构造 **回报核**，通过 **episodic kernel quadrature** 从大量采样中挑选少量代表性轨迹进行 **policy gradient** 更新，显著降低计算成本并在 MuJoCo 中验证。  

---

## IV. 联邦学习（FL）与隐私保护  

| 论文 | 关键贡献 | 场景/实验 |
|------|----------|-----------|
| **[15] FedSplitX** | 将大模型 **多点切分** 为 client‑side / server‑side，支持 **heterogeneous计算能力**，加入 **auxiliary 网络** 降通信延迟，实验显示比仅限制模型大小更优。 | 大模型（如 Transformer）在资源受限客户端 |
| **[20] Λ‑Split** | 三段 **输入‑端、云‑端、输出‑端** 切分，仅传输 **隐藏层输出**，防止原始输入/输出被窃取；在 **Llama 2、Stable Diffusion XL** 上验证隐私提升。 | 生成式 AI（文本/图像） |
| **[25] FL Compression** | 直接在 **
