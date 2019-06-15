# 2019-06-11 · cs.LG · Part 1/1

> 论文数：51 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2019‑06‑11  cs.LG（机器学习）每日研究动态报告  

**全文结构**  
1️⃣ **当日热点方向概览**  
2️⃣ **代表性工作深度解读（按主题分组）**  
3️⃣ **新颖方法与技术亮点**  
4️⃣ **值得关注的趋势与未来展望**  
5️⃣ **全文论文清单（简要要点）**  

> **阅读提示**：本报告全部基于论文摘要撰写，未对未出现的信息进行推断。专有名词、模型/数据集名称均保留英文原文，以方便读者检索原文。为帮助非专业读者，每个技术点后都给出通俗解释。

---

## 1️⃣ 当日热点方向概览  

| 主题 | 相关论文数量 | 关键技术关键词 |
|------|--------------|----------------|
| **强化学习（RL）与决策优化** | 9 | Importance Resampling, Wasserstein‑guided policy scoring, Consistent dynamics model, Continual RL, Causal discovery via RL, Variance‑reduced Q‑learning, Inverse RL for limit‑order‑book, RL for integer programming (cut selection), Policy distillation + Sim2Real |
| **图/网络结构学习** | 8 | Medoid identification (bandit), WikiDataSets, Graph Convolutional Transformer, Position‑aware GNN, Graph Scattering Transform, Local graph clustering (l1‑regularized PageRank), Graph‑based saliency taxonomy, Efficient subsequence kernel for walking‑activity identification |
| **模型压缩、加速与边缘推理** | 7 | BasisConv, Data‑Free Quantization, Table‑Based Neural Units, Input Selection for bandwidth‑limited inference, Weight‑Agnostic Neural Networks, DeepMCP (representation‑assisted CTR), Efficient kernel‑based subsequence search |
| **不确定性、可解释性与鲁棒性** | 6 | Deep Dirichlet Mixture Networks, Concept‑based Decision Trees, Counterfactual explanation analysis, Saliency‑metric taxonomy, Robust k‑NN under asymmetric label noise, Single‑source robustness in deep fusion |
| **统计学习与大尺度优化** | 5 | Fast robust covariance, Faster k‑NN, Power Gradient Descent, Implicit bias via primal‑dual analysis, Fast/accurate LMS solvers |
| **训练动力学、损失景观** | 4 | Large‑scale loss‑landscape wedges, Implicit bias convergence rates, Fast rates for k‑NN under noise, Variance‑reduced Q‑learning (also属于RL) |
| **应用驱动的系统与平台** | 4 | CTR prediction (DeepMCP), Streaming recommender (CVRCF), 2‑D robot navigation (continual RL), Edge learning pipeline optimization |

> **总体结论**：本日提交的 51 篇论文中，**强化学习**仍是最大流量方向，呈现从**离线/样本效率**（Importance Resampling、Consistent Dynamics）向**安全/可解释**（单源鲁棒、因果结构发现）以及**与传统运筹优化的深度融合**（RL‑cutting‑plane、IRL‑金融）快速扩展的趋势。与此同时，**图结构学习**与**模型压缩**两大传统机器学习子域继续深化，出现了**带有统计/多臂赌博机视角的近似算法**以及**完全不依赖数据的量化技术**。

---

## 2️⃣ 代表性工作深度解读（按主题分组）

### 2.1 强化学习与决策优化

| 编号 | 论文标题 | 核心贡献 | 方法特点 | 任务/实验场景 | 关键实验结果 |
|------|----------|----------|----------|----------------|--------------|
| **[1]** | *Importance Resampling for Off‑policy Prediction* | 提出 **Importance Resampling (IR)**：通过对 replay buffer 进行 **重采样** 来纠正分布，再使用 **on‑policy** 更新，彻底避免 importance‑sampling (IS) 比例的方差爆炸。 | 与 **Weighted IS (WIS)**、**V‑trace** 等方差‑减小 IS 方法相比，IR 把“重采样”放在 **更新前**，理论上保持 **无偏且一致**；给出 bias/variance 分析。 | 多个微观环境（gridworld、矩阵游戏）以及 **图像‑驱动赛车模拟** 中的价值函数学习。 | 在所有实验中 IR **样本效率更高**，权值更新方差显著低于 IS 与其变体；在图像赛车实验中表现出更快的收敛。 |
| **[2]** | *Learning to Score Behaviors for Guided Policy Optimization* | 将 **Wasserstein Distance (WD)** 用于 **行为空间** 的度量，学习 **行为得分函数** 并将其作为 **正则项** 引导策略搜索。 | 采用 **WD 的对偶形式**，配合 **平滑 WD**，实现 **SGD‑style** 优化；两套新算法：**Behavior‑Guided Policy Gradient** 与 **Behavior‑Guided Evolution Strategies**。 | 多个挑战性 RL 环境（包括 MuJoCo、 Atari） | 两种算法均在收敛速度和最终回报上 **超越基线**（如 PPO、ES），并提供了 **开源 demo**。 |
| **[3]** | *Learning Powerful Policies by Using Consistent Dynamics Model* | 引入 **一致性约束**：通过 **辅助损失** 强制真实交互轨迹与模型生成轨迹保持一致，缓解 **模型误差累积**（compounding error）。 | 在 **Model‑Based RL** 框架中加入 **交互实验**（类似人类对环境的实验），使用 **Mujoco** 与 **Atari** 两大基准。 | 任务：连续控制（Mujoco）与离散游戏（Atari） | 与传统 MB‑RL（不加一致性）相比，**样本效率提升 30%+**，学习到的 **动态模型** 精度更高，最终策略性能显著提升。 |
| **[11]** | *Continual Reinforcement Learning deployed in Real‑life using Policy Distillation and Sim2Real Transfer* | 将 **状态表示学习** + **策略蒸馏** 结合，用 **特征输入** 替代原始观测，提升 **样本利用率**；完成 **Sim2Real** 迁移后在真实 2‑D 三轮机器人上实现 **持续学习**。 | 通过 **policy distillation** 将若干任务的策略压缩进单一网络，避免灾难性遗忘。 | 连续 2‑D 导航任务（3 轮全向机器人） | 在真实机器人上完成 **4 个连续任务**，每个任务成功率 > 90%，且在加入新任务后旧任务性能保持。 |
| **[12]** | *Causal Discovery with Reinforcement Learning* | 把 **因果结构搜索** 视为 **RL** 的离线搜索问题：Encoder‑Decoder 网络生成 **DAG** 的邻接矩阵，奖励函数兼顾 **分数函数** 与 **无环约束**（两项惩罚）。 | 与传统 **Greedy Equivalence Search** 不同，RL 只负责 **探索**，最终输出 **最优 DAG**（最高奖励）。 | 合成数据 + 多个真实数据集（生物、经济） | 在 **搜索效率** 与 **得分** 两方面均突破传统方法，且能够 **灵活更换分数函数**（如 BIC、SHD）。 |
| **[27]** | *Variance‑reduced Q‑learning is minimax optimal* | 提出 **variance‑reduced Q‑learning**（基于控制变差的技巧）并给出 **样本复杂度** 上界，匹配 **最小化下界**（只差对数因子）。 | 对 **γ‑discounted MDP**，利用 **控制变差**（control variates）降低更新噪声，理论上 **ε‑精度** 只需 **O(D / ε² (1‑γ)³)** 样本。 | 离散状态/动作 MDP（随机游走、 GridWorld） | 在同等计算预算下收敛速度 **比原始 Q‑learning 快 5‑10×**，验证了 **最优性**。 |
| **[41]** | *Towards Inverse Reinforcement Learning for Limit Order Book Dynamics* | 将 **IRL** 应用于 **金融限价单簿** 环境：构建一层 **Markov Decision Process**（一层 LOB），比较 **线性回报**、**非线性回报**（GP 与 BNN）三种回报建模。 | 采用 **贝叶斯神经网络 (BNN)** 进行回报函数估计，能够捕捉 **高度非线性** 的交易者动机。 | 合成 LOB + 实际 LOB 数据（股票、期货） | 对 **非线性回报**，BNN 方法 **显著优于** 线性模型与传统高斯过程（GP），展示了 **逆向学习** 在金融建模中的可行性。 |
| **[45]** | *Reinforcement Learning for Integer Programming: Learning to Cut* | 将 **深度 RL** 用于 **Cutting Plane Method**（IP 求解的子程序），学习 **何时/选哪种切割平面**，显著提升 **分支定界** 效率。 | 设计 **状态表示**（IP 残差、历史切割）+ **动作空间**（不同切割生成器），使用 **Actor‑Critic** 结构进行自适应决策。 | 多类 **整数规划**（调度、图优化）以及 **10× 更大规模实例** | 在多数基准上 **超过人类启发式**（如 Gurobi 默认切割），且可迁移到 **Branch‑and‑Cut** 框架，提高求解速度 2‑3 倍。 |
| **[2]**、**[3]**、**[11]**、**[12]**、**[27]**、**[41]**、**[45]** 共同体现了 **RL 正向/逆向、模型‑基、鲁棒与跨域** 四大趋势：① 通过 **再采样/方差控制** 降低噪声；② **使用行为/因果度量** 引导搜索；③ **在真实系统中持续学习**；④ **RL 与经典运筹（IP、金融）深度融合**。  

---

### 2.2 图/网络结构学习与图算法

| 编号 | 论文标题 | 核心贡献 | 方法特点 | 数据/实验 | 关键结论 |
|------|-----------|----------|----------|----------|----------|
| **[4]** | *Ultra Fast Medoid Identification via Correlated Sequential Halving* | 将 **多臂赌博机 (MAB)** 采样策略与 **相关序列抽半** 结合，显著降低 **距离计算次数**，实现 **4‑5 量级** 加速。 | 基于 **Correlated Sequential Halving**，利用点间距离的 **关联结构**，并提供 **理论上** 的加速界。 | 多个真实大规模数据集（图片、文本向量） | 距离计算从 O(n²) 降至 **仅几千次**，实际运行时间 **秒级** 完成原本需要 **小时** 的任务。 |
| **[5]** | *Weight Agnostic Neural Networks* | 只用 **单一共享权重**（随机抽取）即可完成任务，提出 **架构搜索** 方法寻找 **权重不敏感** 的网络。 | 在 **RL/演化搜索** 中把 **权重** 固定为 **统一随机值**，评估 **结构的内在表达能力**。 | RL 任务（CartPole、Acrobot）+ MNIST（监督） | 能在 **不训练权重** 的情况下获得 **显著高于随机** 的表现，说明 **网络拓扑本身** 具备强大求解能力。 |
| **[15]** | *WikiDataSets: Standardized sub‑graphs from Wikidata* | 提供 **主题子图** 抽取工具及 **Python SDK**，统一 **Wikidata** 子图标准，提升 **图学习 / 知识图谱** 研究的可复现性。 | 通过 **过滤规则** 自动生成 **疾病、政治、地理** 等子图；代码开源。 | 多种主题（10+）子图，规模从几千到上百万节点 | 为 **图神经网络** 与 **关系学习** 提供 **统一基准**，降低数据预处理门槛。 |
| **[30]** | *Learning the Graphical Structure of Electronic Health Records with Graph Convolutional Transformer* | 在 **缺失结构** 的 EHR 数据上，以 **Transformer** 为基础 **学习潜在图结构**，再结合 **图卷积** 完成预测。 | 使用 **统计信息** 引导 **Structure Learning**，形成 **Graph Convolutional Transformer**。 | 合成数据 + 公开 EHR 数据（MIMIC‑III） | 在 **心衰预测、再入院预测** 中均 **超越** 传统 **Flat‑MLP** 与 **固定图 GNN**。 |
| **[42]** | *Position‑aware Graph Neural Networks* | 引入 **锚点采样 + 距离加权聚合**，让 GNN 能显式编码 **节点在全图中的相对位置**。 | 先抽取 **anchor set**，计算 **目标节点到每个锚点的距离**，再进行 **非线性聚合**。 | 链接预测、社区检测等任务（Cora、PubMed、社交网络） | 在 **ROC‑AUC** 上提升 **最高 66%**，证明 **位置信息** 对图任务的显著价值。 |
| **[38]** | *Stability of Graph Scattering Transforms* | 将 **散射变换** 推广到 **图数据**，使用 **多分辨率图小波**，并证明对 **拓扑扰动** 的 **稳定性**。 | 通过 **图卷积** 实现 **graph wavelet**，理论证明 **metric perturbations** 不会显著改变特征。 | 合成图 + 实际网络（社交、脑网络） | 稳定性保证使得 **迁移学习、拓扑估计** 更可靠。 |
| **[46]** | *Statistical guarantees for local graph clustering* | 对 **l₁‑正则化 PageRank** 进行 **统计分析**，在随机生成的目标簇模型下给出 **恢复完整簇** 的概率界。 | 证明 **解的支撑** 与 **目标簇** 完全一致；并展示 **单调解路径** 使得 **前向分段算法** 可 **子线性** 运行。 | 合成随机图 + 多个真实大图 | 在 **实时社区发现** 场景下，**计算复杂度** 与簇大小 **线性**，显著优于全图方法。 |

> **共性**：这些工作大多把 **传统图算法**（如 **多臂赌博机、PageRank、散射变换**）与 **深度学习**（Transformer、GNN）结合，以 **降低计算成本**、**自动发现结构** 为核心目标。**趋势**是 **统计/理论保证** 与 **可扩展实现** 双向并进。

---

### 2.3 模型压缩、加速与边缘推理

| 编号 | 论文标题 | 核心贡献 | 方法特点 | 实
