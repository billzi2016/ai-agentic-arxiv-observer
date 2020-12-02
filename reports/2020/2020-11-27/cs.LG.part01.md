# 2020-11-27 · cs.LG · Part 1/1

> 论文数：30 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑11‑27 cs.LG 当日研究动态报告**

---

## 1. 本日热点方向概览

| 序号 | 主题 | 涉及篇数（≈） | 关键技术/模型 |
|------|------|--------------|----------------|
| 🔥 **深度强化学习 (Deep RL) 与时变图 / 资源调度** | 4–5 篇 | STIM、DDPG‑DD‑Sets、UAV‑RL、HASAC、RL‑Benchmark Survey |
| 🔥 **图神经网络 & 图结构预测** | 3 篇 | Net2 (GAT)、CCR‑GNN、STIM（图嵌入） |
| 🔥 **迁移学习 / 领域适应 / 可解释学习** | 5 篇 | TOOR、RTM、JOEL、Reflective‑Net、Transferable OOD 数据回收 |
| 🔥 **不确定性与鲁棒性** | 3 篇 | EntM/LS 与 Adversarial Training、Min‑Max Property、Uncertainty Promotion |
| 🔥 **自监督 / 表征学习** | 3 篇 | SelfTime、Latent Skill Planning、GAN 参数空间编辑 |
| 🔥 **优化理论与高效训练** | 4 篇 | 深度 ReLU 训练硬度、LAMBC、TEKFAC、梯度下降对低秩的隐式偏置 |
| 🔥 **交叉学科数值模拟/药物/材料** | 4 篇 | PINN‑Composite Cure、Topographic malaria 检测、CASTELO（药物）、续分数预测超导临界温度 |
| 🔥 **资源受限与边缘部署** | 2 篇 | 超低内存 ASL 检测、DEIMOS 主动学习（高效标注） |
| 🔥 **社会公平与健康监测** | 2 篇 | Bike‑sharing 反歧视、UTI 风险半监督预测 |
| 🔥 **其它创新** | 2 篇 | GAN 可学习性特征研究、GAN 参数空间编辑 |

> **总体倾向**：2020 年底，机器学习正快速渗透至“实时物理仿真、无线网络调度、航空路线规划”等工程场景；同一时间，**可解释性、鲁棒性、迁移学习** 依旧是学术界的核心关注点；在方法层面，**图神经网络** 与 **深度强化学习** 的融合成为热点。

---

## 2. 代表性工作深度拆解

下面按主题对每篇论文的核心贡献、方法要点、实验场景以及亮点进行详细阐述。每篇均保持信息完整，避免无据臆测。

### 2.1 深度强化学习（Deep RL）在时变图、调度与路径规划中的新探索

| 编号 | 论文 | 关键贡献 | 方法概述 | 实验/评估 |
|------|------|----------|----------|-----------|
| **[2]** | *Efficient Information Diffusion in Time‑Varying Graphs through Deep Reinforcement Learning* | 首次将 **强化学习 + 图嵌入** 用于 **时变图 (TVG) 的信息扩散起始时机** 选择，实现比传统启发式更高的传播效率。 | - 构造 **STIM**（Spatio‑Temporal Influence Maximization）模型；<br>- 采用 **Deep RL**（策略梯度）学习节点的“最佳启动时刻”。<br>- 通过在人工生成的 TVG 上模拟 **随机扩散过程** 进行预训练。 | - 在合成 TVG 上实现 **O(|E|)** 的时间复杂度；<br>- 在真实 TVG（如社交网络/通信网络）中也成功提升信息覆盖率。 |
| **[12]** | *Deep Reinforcement Learning for Resource Constrained Multiclass Scheduling in Wireless Networks* | 将 **分布式 Deep RL** 用于 **多类业务的带宽调度**，兼顾业务的 **时延容忍度、重要度** 与**信道时变**。 | - 基于 **DDPG**（Deep Deterministic Policy Gradient）扩展为 **分布式 DDPG** + **Deep Sets**（处理可变长度的业务集合）。<br>- 引入 **Dueling Network** 进一步提升价值估计的稳定性。 | - 在合成与真实无线流量数据上，与传统 **贪婪、组合优化、整数规划** 方法对比，提升 **吞吐量、延迟满足率**。 |
| **[17]** | *Reinforcement Learning‑based Joint Path and Energy Optimization of Cellular‑Connected UAVs* | 通过 **层次化 RL** 为 **电池受限的 UAV** 规划 **跨区域路径 + 充电点**，并考虑 **禁飞区**。 | - 高层使用 **Q‑learning** 决策 “是否前往充电站”。<br>- 低层通过 **短程路径规划器** 产生实用轨迹。 | - 在大面积仿真中，UAV 能在 **超出电池续航范围** 的任务中完成全程；与单纯最短路径或仅考虑能量的基线相比，**任务成功率提升 >30%**。 |
| **[29]** | *Adaptable Automation with Modular Deep Reinforcement Learning and Policy Transfer* | 提出 **HASAC**（Hyper‑Actor Soft Actor‑Critic），把 **任务模块化** 与 **“超‑actor”**（元策略）相结合，实现 **跨任务政策迁移**。 | - 每个子任务训练独立 **SAC** 策略；<br>- 超‑actor学习 **如何快速组合子策略** 并在新任务上微调。 | - 在 **Meta‑World** 机器人操作基准上，训练时间缩短约 **40%**，成功率与奖励均优于原始 **SAC**、**TD3**。 |
| **[8]** | *A survey of benchmarking frameworks for reinforcement learning* | 系统梳理 **RL 基准平台**（如 OpenAI Gym、RLBench、DeepMind Control Suite），对 **实现细节、任务难度、提供的基线算法** 进行对比评估。 | - 重点分析 **再现性、任务覆盖度、评价指标**，并提供 **迁移学习、离线 RL** 的基准建议。 | - 为后续研究提供 **统一比较框架**，促进 **RL 结果可重复** 与 **公平对比**。 |

**非专业读者科普**：  
- **强化学习**让算法像“小机器人”一样，通过不断尝试（试错）学习“怎么做事更好”。这几篇工作把这种学习方式放到**网络传播、无线资源调度、无人机飞行**等实际情境，显著提升了效率和安全性。  
- **STIM**与**HASAC**等创新点在于：① **把时间因素加入决策**（何时启动扩散、何时充电），② **把多个子任务的经验共享**（模块化），从而在新环境中几乎不需要重新开始学习。

---

### 2.2 图神经网络（GNN）在硬件设计、企业风险与时变图中的突破

| 编号 | 论文 | 关键贡献 | 方法要点 | 实验 |
|------|------|----------|----------|------|
| **[3]** | *Net2: A Graph Attention Network Method Customized for Pre‑Placement Net Length Estimation* | **在芯片布线前** 预测 **每条连线的长度**，为后续时序/功耗优化提供数据。 | - 将 **网表** 构建成图，使用 **Graph Attention Network**（GAT）捕获局部拓扑；<br>- 设计两版：**Net2a**（精度导向）和 **Net2f**（速度导向）。 | - **Net2a** 在识别长线和关键路径上比前人提升 **≈15%**；<br>- **Net2f** 速度比实际布局快 **>1000 倍**，仍保持领先的准确率。 |
| **[28]** | *Every Corporation Owns Its Structure: Corporate Credit Ratings via Graph Neural Networks* | 引入 **内部特征交互的图结构** 为企业信用评级提供更细粒度的关系建模。 | - 为每家企业构造 **自‑外积图**（节点 = 特征，边 = 特征间乘积），随后利用 **GNN** 处理局部与全局信息。 | - 在中国上市公司公开数据集上，**CCR‑GNN** 对比传统向量化模型提升 **AUC** 与 **F1** 均显著。 |
| **[2]**（亦涉及） | *STIM* | 通过 **图嵌入** 将每个节点的时空特征映射为向量，为 RL 策略提供输入。 | - 使用 **Deep Graph Embedding**（如 GCN/GraphSAGE）学习节点表示，再喂入强化学习网络。 | - 在真实 TVG 上实现 **传播效率提升**，并展示 **可扩展到大型网络**。 |

**科普**：  
- **图神经网络**把“点”和“线”看作信息的载体，能够学习“谁和谁更紧密”以及“这种联系怎样影响整体”。在 **芯片设计** 中，它帮助在**布线前**预估连线距离；在 **金融** 中，它捕捉企业内部特征之间的交互，从而更准确评估信用风险。

---

### 2.3 迁移学习、领域适应与可解释学习的多元探索

| 编号 | 论文 | 关键贡献 | 方法核心 |
|------|------|----------|----------|
| **[4]** | *They are Not Completely Useless: Towards Recycling Transferable Unlabeled Data for Class‑Mismatched SSL* | 对 **标签类别子集** 与 **大量不匹配类别的无标签数据** 进行 **OOD 数据回收 (TOOR)**，提升半监督学习效能。 | - 首先划分 **ID (in‑distribution)** 与 **OOD**；<br>- 对与已知类 **相似** 的 OOD 进行 **对抗域适配** 投射至 ID 空间；<br>- 兼容现有 SSL 框架。 |
| **[11]** | *An Improved Transfer Model: Randomized Transferable Machine* | 在 **特征层面仍有轻微分布偏差** 时，通过 **随机噪声腐蚀** 扩增源域样本，实现 **无穷噪声等价的边缘化解**。 | - 构造 **RTM**：在特征空间加入随机噪声，使用 **闭式解** 训练 **\tilde{M}**；<br>- 两个具体实例（线性 / 核方法）均拥有 **解析解**，训练极快。 |
| **[27]** | *Teaching the Machine to Explain Itself using Domain Knowledge* (JOEL) | 将 **领域专家的解释** 与 **模型学习** 融合，生成 **可解释的预测**，并借助 **专家知识的增量教学** 改进模型。 | - 网络同时输出 **决策** 与 **解释向量**；<br>- 使用 **专家标注的概念词库** 自动生成引导数据；<br>- 在 **欺诈检测** 数据上验证解释质量提升 **13.57%**。 |
| **[24]** | *Reflective‑Net: Learning from Explanations* | 利用 **解释技术（如 Grad‑CAM、LIME）生成的解释图像** 作为 **额外监督信号**，提升分类性能与训练效率。 | - 将解释图与原始图一起喂入网络；<br>- 同时学习 **正确类** 与 **其他类** 的解释，模拟人类“思考后反思”。 |
| **[23]** | *Deep Representation for Connected Health: Semi‑supervised Learning for Analysing the Risk of Urinary Tract Infections in People with Dementia* | 采用 **半监督概率框架** 处理 **极度不平衡且动态的居家监测数据**，实现对 **UTI 风险** 的实时评估。 | - 结合 **自监督特征学习** 与 **少量标注**；<br>- 通过 **贝叶斯推断** 输出风险评分。 |
| **[30]** | *Learning to extrapolate using continued fractions* | 将 **续分数** 与 **样条模型** 融合，用于 **超导材料临界温度** 的外推预测，可在 **未见材料组合** 上提供可靠估计。 | - 迭代拟合 **continued fraction**，在每层加入 **additive splines**；<br>- 与 **AdaBoost、Random Forest、XGBoost** 等对标，展示更好外推能力。 |

**科普**：  
- **迁移学习**类似于人类把已学知识搬到新情境。这里的 **TOOR、RTM、JOEL、Reflective‑Net** 分别从 **“回收不匹配数据”**、**“噪声扩增”**、**“让模型自己解释”** 四个角度，让机器更好地 **“搬家”** 与 **“自我审视”**。  
- 在 **医疗** 与 **材料** 领域，**半监督** 与 **外推** 方法帮助在 **标签稀缺** 的情况下仍能得到可信预测。

---

### 2.4 不确定性、鲁棒性与模型安全

| 编号 | 论文 | 关键贡献 | 方法要点 |
|------|------|----------|----------|
| **[5]** | *Rethinking Uncertainty in Deep Learning: Whether and How it Improves Robustness* | 通过 **熵最大化 (EntM)** 与 **标签平滑 (LS)** 与 **对抗训练 (AT)** 组合，提高对 **大幅扰动** 的鲁棒性。 | - 证明 **EntM** 能 **缩小 Jacobian 范数** → 对小扰动更稳健；<br>- 实验显示 **EntM+AT** 在 **ImageNet**/CIFAR‑10 上在 **强攻击** 下表现显著提升。 |
| **[14]** | *A Study on the Uncertainty of Convolutional Layers in Deep Neural Networks* | 发现 **卷积层权重会在训练后趋向区间端点（Min‑Max Property）**，对应
