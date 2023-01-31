# 2023-01-27 · cs.LG · Part 1/1

> 论文数：73 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑01‑27 cs.LG 每日研究动态报告  

**总览**  
本日共收录 73 篇 cs.LG 论文，涵盖 **强化学习 / 安全约束 RL**、**元学习与模型压缩**、**图神经网络与图学习**、**公平性与鲁棒性**、**神经算子与物理驱动建模**、**扩散/生成模型训练技巧**、**知识蒸馏与模型压缩**、**联邦学习与隐私** 等八大热点。以下按主题归类，先概括共性趋势，再逐篇列出核心贡献、方法要点、实验场景与评价。

---

## 1️⃣ 强化学习（RL）及其安全/约束扩展  

### 1.1 主题共性  
- **KL 正则化与策略平滑**：在策略迭代过程中引入 KL/ Tsallis‑KL 使策略更新更保守，提升样本效率与稳定性。  
- **样本效率提升**：通过 **episodic memory、state abstraction、curriculum 生成** 等手段，显著降低对环境交互的依赖。  
- **约束满足与安全探索**：在 **Constrained MDP、Safe Posterior Sampling、状态增强+惩罚** 等框架下，既保证约束（能耗/安全）又保持探索效率。  
- **3D/视觉感知的融合**：引入 **NeRF、语义字段** 为 RL 提供更丰富的空间信息，提升在高维视觉任务中的表现。  
- **人类偏好/认知模型**：将 **人类偏好、感知限制、认知模型** 融入奖励学习，提升策略的可解释性与真实世界适配性。  

### 1.2 代表性工作  

| 编号 | 论文标题 | 核心贡献 & 方法 | 实验任务 / 数据集 | 关键结果 |
|------|----------|----------------|-------------------|----------|
| **[1]** | **Generalized Munchausen RL using Tsallis KL Divergence** | 将 **Tsallis KL**（$q$‑log）推广到 **Munchausen Value Iteration (MVI)**，得到 **MVI(q)**；理论上阐述 $q>1$ 可让策略更保守或更激进，视任务而定。 | 35 **Atari** 游戏 | 在几乎全部游戏上显著超越标准 MVI（$q=1$），证明了广义 KL 的实用性。 |
| **[3]** | **Neural Episodic Control with State Abstraction (NECSA)** | 在 **NEC** 框架中加入 **状态抽象**、**多步状态分析** 与 **更丰富的记忆结构**；通过抽象提升对相似状态的归纳能力。 | MuJoCo & Atari (OpenAI Gym) | 在样本效率上超过所有已有 episodic‑control 基准，训练所需交互显著降低。 |
| **[7]** | **OCTOPUS – Holistic Smart Building Control** | **深度 RL** + **多子系统（HVAC、照明、盲帘、窗户）** 的统一控制；创新 **奖励函数** 同时平衡能耗与舒适度；使用 **EnergyPlus** 校准仿真生成 10 年天气数据。 | LEED Gold 商业楼 & 公开基准 | 能耗分别降低 **14.26 %**（相对规则基线）和 **8.1 %**（相对最新 DRL 基线），舒适度保持在设定范围内。 |
| **[10]** | **SNeRL – Semantic‑aware Neural Radiance Fields for RL** | 将 **NeRF** 与 **语义场 (Semantic & Distilled Feature Fields)** 融合，得到 **3D‑aware、语义感知的隐式表示**；用于 **model‑free** 与 **model‑based** RL。 | 多视角图像环境（自建） | 在所有对标方法上均取得更高的累计奖励，证明语义‑NeRF 能提升策略理解与决策质量。 |
| **[17]** | **Safe Posterior Sampling for Constrained MDPs** | 基于 **Posterior Sampling RL (PSRL)**，加入 **悲观估计** 与 **原始-对偶（primal‑dual）** 机制，实现 **约束违背的常数上界**。 | 任意有限状态/动作的 CMDP | 提供 **$\tilde{O}(H^{2.5}\sqrt{|\mathcal{S}|^2|\mathcal{A}|K})$** 的奖励 regret 与 **$\tilde{O}(1)$** 的约束违背 regret，实验与理论一致。 |
| **[23]** | **Solving Richly Constrained RL via State Augmentation & Reward Penalties** | 将约束 RL **等价转化为无约束问题**：扩展状态空间并在奖励中加入 **罚项**；提供 **理论等价性** 与 **更好收敛性**。 | 多个标准 Constrained RL 基准 | 在所有基准上显著优于现有最先进方法，验证了 “状态增强＋惩罚” 的有效性。 |
| **[38]** | **Outcome‑directed RL by Uncertainty & Temporal‑Distance‑aware Curriculum** | 通过 **不确定性 + 时域距离** 计算 **二分匹配**，自动生成 **校准的 curriculum 目标**；克服稀有高奖励的探索难题。 | 导航任务、机器人操作 | 相比传统 curriculum RL，提升样本效率数倍，且对目标空间无先验假设。 |
| **[42]** | **Reinforcement Learning from Diverse Human Preferences** | 采用 **众包式偏好标签**；在 **潜在空间正则化 + 置信度集成** 的基础上提升奖励模型的 **稳定性** 与 **一致性**。 | DMControl & Meta‑World | 在所有任务上均显著超越现有的偏好‑RL 基线，尤其在多样化偏好下保持鲁棒性。 |
| **[37]** | **Human Road‑Crossing Decisions as Reward Maximization with Perception Limits** | 使用 **计算理性（Computational Rationality）**：在 **深度 RL** 中加入 **视觉感知约束模型**，解释行人对间隔与车速的 “偏好”。 | 行人过路实验（仿真） | 复现了人类的 gap‑acceptance 曲线，展示感知限制可解释为理性适应。 |

### 1.3 重点趋势  
1. **正则化策略的多样化**：从传统 KL 到 **Tsallis KL**、从 **Munchausen** 到 **心理学‑灵感的 reward shaping**，研究者正尝试更细致地控制策略更新幅度。  
2. **记忆/抽象 + 端到端学习**：**NECSA** 与 **NeRF‑RL** 表明，将 **episodic memory**、**状态抽象** 或 **语义渲染** 与端到端 RL 结合，可大幅提升样本效率与跨视角泛化。  
3. **约束安全的理论-实验统一**：**Safe PSRL**、**状态增强+罚项** 等工作提供 **硬约束（子线性违背）** 与 **近似最优 regret** 的双重保障。  
4. **人类因素的直接嵌入**：从 **偏好学习** 到 **感知限制模型**，人类的主观偏好、认知局限正被系统化用于奖励函数设计。

---

## 2️⃣ 元学习、模型压缩与迁移学习  

### 2.1 共性要点  
- **任务相似度驱动的剪枝/子网络复用**（Meta‑Vote Pruning、Projected Subnetworks Scale Adaptation）。  
- **自监督对比学习的任务无关评估**（GraphAC）提供了更客观的模型比较基准。  
- **元学习风险函数**（Meta‑Learning Mini‑Batch Risk）通过学习 **mini‑batch 风险** 替代手工设计的 CVaR 等。  
- **流式终身学习**（Streaming Lifelong Learning）强调 **单样本更新 + 任意时刻推断**；配合 **快照自蒸馏** 防止遗忘。  
- **分布式/联邦场景下的隐私与异构**（FedPH、SplitGNN）通过共享 **类嵌入** 或 **模型拆分**，兼顾效率与数据安全。  

### 2.2 代表性工作  

| 编号 | 论文标题 | 方法创新 | 任务/实验 | 成果 |
|------|----------|----------|-----------|------|
| **[2]** | **Projected Subnetworks Scale Adaptation** | 将 **梯度元学习器** 的更新投影为 **任务专属子网络**，实现 **零/少样本学习** 时保持旧任务性能。 | 大模型在在线多任务设置 | 在保持已学任务表现的前提下提升新任务适应速度。 |
| **[18]** | **Voting from Nearest Tasks: Meta‑Vote Pruning** | 通过 **最近任务的剪枝子网投票** 初始化子网络（MVP），显著降低新任务剪枝迭代次数。 | CNN 与 ViT 两大预训练模型、多个下游数据集 | 在准确率、效率、泛化上均优于传统剪枝方法。 |
| **[35]** | **Meta‑Learning Mini‑Batch Risk Functionals** | 用 **元学习** 同时学习 **可解释的 mini‑batch 风险函数**；一次训练即得到针对任意风险的近似。 | 多任务深度学习实验 | 在 CVaR 等目标上比手工风险函数降低 10 %，在未知风险场景提升 14 %（相对）。 |
| **[46]** | **Decentralized Online Bandit Optimization on Directed Graphs** | 设计 **分层多臂 Bandit** 算法，适用于 **有向图的分布式玩家**，提供 **子线性伪后悔** 上界。 | 受限信息的多玩家在线学习 | 证明了去中心化设置下的 regret 与中心化差距可量化。 |
| **[51]** | **Streaming Lifelong Learning With Any‑Time Inference** | **贝叶斯单样本更新** + **快照自蒸馏** 正则化，实现 **单步、类增量、随时推断** 的终身学习。 | 多任务连续学习基准 | 超越所有已有连续学习方法，尤其在极端流式设置下表现突出。 |
| **[52]** | **DAG Learning on the Permutahedron** | 在 **Permutahedron** 上进行 **拓扑排序连续优化**；可直接学习 **精确 DAG**，兼容任意边优化子程序。 | 蛋白质信号网络、转录网络 | 在 SID 与 SHD 两指标上位于 Pareto 前沿。 |
| **[57]** | **On the Connection Between MPNN and Graph Transformer** | 证明 **MPNN+Virtual Node** 能 **任意近似** **Linear Transformer** 的自注意层，且在 **LRGB** 等基准上超越 GT。 | 多种图基准（OGB、LRGB） | 为 **MPNN** 与 **GT** 的等价性提供理论与实验支撑。 |
| **[58]** | **On the Feasibility of ML‑augmented Magnetic Resonance for Point‑of‑Care Disease ID** | 直接在 **k‑space子集** 上训练分类器，省去完整图像重建；用 **子集选择 + 病灶直接推断** 验证。 | 前列腺、脑、膝关节异常检测 | 仅使用 **5‑8 %** 的k‑space数据即可匹配全重建模型的性能。 |
| **[32]** | **FedPH: Privacy‑enhanced Heterogeneous Federated Learning** | 只共享 **类嵌入向量** 而非梯度；加入 **差分隐私噪声**；对 **非 i.i.d.** 数据表现稳健。 | 自建车辆数据集 | 在保持准确率的同时显著降低通信量与隐私泄露风险。 |
| **[70]** | **SplitGNN: Splitting GNN for Node Classification with Heterogeneous Attention** | **Split Learning** 将本地私有图计算与全局聚合分离；配合 **Heterogeneous Attention (HAT)** 捕捉多类型边/节点。 | 两个公开图数据 + 真实金融图 | 在异构图节点分类上明显领先 SOTA 联邦 GNN。 |

### 2.3 趋势洞察  
1. **“模型即子网络”思路成熟**：从 **Meta‑Vote Pruning** 到 **Projected Subnetworks**，研究者把 **任务相似性** 转化为 **
