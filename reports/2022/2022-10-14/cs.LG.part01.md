# 2022-10-14 · cs.LG · Part 1/1

> 论文数：56 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑10‑14  cs.LG 当日研究动态报告  

> 本报告基于当日 arXiv 上 56 篇论文的标题与摘要，严格遵循原文信息，未进行任何捏造或推断。为帮助非专业读者理解，文中对关键概念均作了简要科普。所有模型、数据集、方法的英文原名均保留原样。

---

## 1. 热点方向概览  

| 方向 | 主要议题 | 代表性论文（编号） |
|------|----------|-------------------|
| **强化学习（RL） & 离线/安全 RL** | ‑ 技能发现与内部奖励匹配  <br>‑ 稀疏奖励下的演示学习  <br>‑ 互信息约束的离线 RL  <br>‑ 安全约束的模型‑基 RL  <br>‑ 多智能体奖励分布式估计  <br>‑ 交互式多教师学习 | 1, 2, 8, 15, 21, 22, 45 |
| **图神经网络（GNN）与大规模图学习** | ‑ 影响函数用于解释 GCN  <br>‑ 带属性/异常的图生成器  <br>‑ 图完成 Transformer 的自监督预训练  <br>‑ 大规模图训练基准与新训练框架  <br>‑ 异质图结构（异质同质性）  <br>‑ 只关注重要邻居的选择性注意  <br>‑ 梯度流视角下深层 GCN 的复活 | 3, 4, 5, 10, 17, 29, 50 |
| **联邦学习 / 分布式优化** | ‑ 通信‑高效 Adam/AMSGrad（Sketch）  <br>‑ 基于锚点的特征匹配 (FedFM)  <br>‑ 异构节点的混合一阶/零阶去中心化优化  <br>‑ 联邦多臂赌博的稀疏通信  <br>‑ 预训练模型对联邦收敛的正向影响  <br>‑ 混合特征／样本的混合联邦学习 (Primal‑Dual) | 6, 18, 27, 32, 47, 49 |
| **时序/穿戴设备健康监测 & 生成模型评估** | ‑ 潜在时序流 (Latent Temporal Flows)  <br>‑ 时间序列生成模型质量度量 (ITS/FITD)  <br>‑ 多维时间序列分类的输入变换  <br>‑ 少标签的时空聚类  <br>‑ 采用自编码器的工业冷却系统异常检测  <br>‑ 低比特宽量化的后训练方案 | 7, 19, 28, 12, 41, 35 |
| **因果推断与治疗效应估计** | ‑ 基于神经点过程的误信息因果影响  <br>‑ 强化学习视角的长期治疗效应  <br>‑ 贝叶斯样条学习用于非线性动力学方程发现  <br>‑ 采用隐式生成模型的部分识别 (Partial Identification) | 11, 14, 48, 51 |
| **模型/架构搜索、模块化与硬件加速** | ‑ Pareto‑感知的神经结构生成 (PNAG)  <br>‑ 完备注意力基准 (CAB)  <br>‑ 解决 DARTS 性能崩溃的 Λ‑DARTS  <br>‑ 神经注意电路 (Neural Attentive Circuits, NAC)  <br>‑ 全光子神经网络模拟框架 (AnalogVNN) | 20, 24, 40, 43, 55 |
| **新基准/仿真环境** | ‑ 面向 FPS 风格开放世界的 RL 基准 WILD‑SCAV | 52 |
| **其他交叉主题** | ‑ 变分推断与联想记忆的统一  <br>‑ 多目标风险控制的 Pareto Testing  <br>‑ 业务收入管理的对数后悔  <br>‑ 支路最优传输 (BOT) 的近似求解  <br>‑ 神经路由在元学习中的应用  <br>‑ 改进的 AdaBoost (αQBoost)  | 42, 36, 39, 26, 37, 38 |

> **总体趋势**：  
> 1. **从“预训练 → 精调”**的单一路径向 **“跨任务共享内部奖励/特征”**（如 IRM、FedFM）转变；  
> 2. **样本效率**仍是核心驱动——通过演示、互信息、分布式梯度压缩、零阶信息等手段显著降低环境交互次数；  
> 3. **大规模图学习**进入系统化阶段——出现统一基准、梯度流分析、属性/异常生成等配套工具；  
> 4. **联邦/分布式体系**不再仅关注通信压缩，而开始结合 **模型初始化、特征对齐、混合优化器** 等更高层次的协同机制；  
> 5. **因果推断** 与 **强化学习** 在长期效应、误信息影响等社会/医疗关键任务中相互渗透；  
> 6. **可解释/安全/硬件友好** 仍是主流关注点——从 GCN 的梯度流、注意力压缩、到光子网络的噪声建模，皆致力于 **“更快、更安全、更可解释”**。

---

## 2. 代表性工作细分  

### 2.1 强化学习（RL）系列  

| 编号 | 论文标题 | 核心贡献 | 方法特点 | 任务/实验场景 |
|------|----------|----------|----------|----------------|
| **1** | *Skill‑Based Reinforcement Learning with Intrinsic Reward Matching* | 提出 **Intrinsic Reward Matching (IRM)**，在预训练阶段保留 **skill discriminator**，利用它在下游任务中直接匹配内在奖励与任务奖励，无需环境采样即可挑选最优技能。 | - 统一 skill‑pretrain 与 finetune 两阶段 <br>- 可序列化技能以解决长时程任务 <br>- 只在 **Fetch tabletop** 与 **Franka Kitchen** 两套机器人操作基准上验证，显著提升样本效率。 | 机器人抓取、厨房操作等长时程连续控制。 |
| **2** | *Monte Carlo Augmented Actor‑Critic for Sparse Reward Deep RL from Suboptimal Demonstrations* | **MCAC**：在标准 Actor‑Critic 上加入 **Monte‑Carlo reward‑to‑go** 作为第二目标，初始化 replay buffer 为演示轨迹。 | - 参数‑free，仅改变 Q‑target 为 `max(TD‑target, MC‑estimate)` <br>- 鼓励在高回报轨迹附近的状态空间上赋予高 Q 值，提升探索。 | 5 个连续控制域（如 MuJoCo）下，对比 6 种现有 RL/演示算法，学习效率显著提升。 |
| **8** | *Mutual Information Regularized Offline RL* | 引入 **MISA** 框架：直接约束 **状态‑动作互信息** 的下界，以控制策略改进方向不离线数据分布。 | - 构造 MI 下界，参数化于 **policy** 与 **Q‑value** <br>- 统一 **Conservative Q‑Learning (CQL)** 与 **TD3+BC** 为特例 <br>- 提出三种 MI‑下界实现，MI 越紧越好。 | D4RL 基准（包括 **gym‑locomotion**），总得分 742.9，显著超越多种离线 RL 基线。 |
| **15** | *Model‑based Safe Deep RL via Constrained Proximal Policy Optimization* | 在 **CMDP** 框架下，使用 **模型‑基** 动态学习环境转移，同时采用 **Lagrangian‑Relaxation PPO** 对安全约束进行优化。 | - 在线学习环境模型（**ensemble NN** 捕获不确定性） <br>- 与 **Safe‑RL Gym** 对标，展示更少安全违规且更高奖励。 | 机器人安全任务（Safety Gym） |
| **21** | *Distributional Reward Estimation for Effective Multi‑Agent Deep RL* | 设计 **多动作分支奖励估计** 与 **策略加权奖励聚合**，在多智能体环境中提供更稳健的奖励信号。 | - 对所有可能动作的奖励分布进行建模 <br>- 通过聚合减小单一动作噪声对学习的影响。 | 多智能体基准（如 **Multi‑Agent Particle Env**） |
| **22** | *Abstract‑to‑Executable Trajectory Translation for One‑Shot Task Generalization* | 将长时程任务拆解为 **抽象轨迹生成** + **抽象‑可执行轨迹翻译** 两步，利用 **seq‑to‑seq** 模型桥接抽象与低层执行。 | - 通过简化几何/物理建立 **抽象环境** <br>- 使用 **Transformer‑style** 翻译器克服抽象‑实际轨迹的域差距。 | 多种未见长时程机器人任务（不同机器人形态） |
| **45** | *Multi‑trainer Interactive RL System* | 引入 **多教师** 反馈聚合模型，在稀疏奖励环境中通过 **二元反馈** 合成更可靠的奖励信号。 | - 与多数投票、加权投票、贝叶斯聚合比较，提出 **更高准确度的聚合方法**。 | Grid‑world 实验，展示策略接近最优。 |

**亮点总结**  
- 从 **内部奖励匹配**（1）到 **互信息约束**（8）再到 **分布式奖励建模**（21），展示了 RL 社区在 “**不依赖大量交互**” 方向的创新深度。  
- **安全与约束**（15）以及 **多教师交互**（45）说明 RL 正在向真实部署（工业、医疗）靠拢，必须兼顾安全性与人机协同。  
- **跨任务迁移**（22）提供一种 **抽象‑执行二阶段** 的概念，可能成为未来通用机器人学习的关键。

---

### 2.2 图神经网络（GNN）与大规模图学习  

| 编号 | 论文标题 | 核心贡献 | 方法特点 | 实验/数据 |
|------|----------|----------|----------|-----------|
| **3** | *Characterizing the Influence of Graph Elements* | 首次为 **GCN** 导入 **Influence Function**，在 **Simple Graph Convolution (SGC)** 上近似删除节点/边对模型参数的影响，并用于 **对抗攻击** 指导。 | - 解析误差界； <br>- 可在不重新训练的情况下预测测试性能变化。 | 在多个公开图数据集上验证影响估计精度。 |
| **4** | *G2A2: An Automated Graph Generator with Attributes and Anomalies* | 自动化生成 **动态属性图 + 异常**：① 概率模型生成双部图的时间演化；②
