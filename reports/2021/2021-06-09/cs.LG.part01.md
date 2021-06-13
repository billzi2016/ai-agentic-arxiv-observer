# 2021-06-09 · cs.LG · Part 1/1

> 论文数：89 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑06‑09 cs.LG 每日研究动态报告**  
（共 89 篇论文，按主题聚类，重点突出共性、创新点和可能的后续趋势。所有专有名词、模型、数据集均保留原英文，未进行任何捏造或推断。）

---

## 一、热点方向概览

| 方向 | 代表性论文（篇号） | 主要研究问题 | 近期趋势 |
|------|-------------------|--------------|----------|
| **游戏/在线学习 ↔ 控制理论** | 1 | 将 **Passivity**、**Poincaré Recurrence** 引入 **Online Optimization** 与 **FTRL** 动态，证明 **lossless**（无能量耗散）学习过程可实现有界 regret 与递归行为。 | **跨学科统一**：把控制系统的能量守恒视角用于在线学习，推动对 **feedback‑interconnected** 系统的稳定性与循环性分析。 |
| **图神经网络 & 嵌入** | 2、30、58、63、71 | 超球面（**hyperbolic embedding**）、**对称空间**（Siegel spaces、Finsler‑Riemannian）、**图粗化**、**Transformer‑based Graphormer**、**Symmetric Spaces for Graph Embeddings**。 | **结构化几何嵌入**成为提升 **鲁棒性/可解释性** 的新利器；同时 **大规模训练** 通过图粗化或多尺度 GNN 取得数量级加速。 |
| **光谱/物理约束学习** | 7、8、75、74 | 从 **视频直接恢复闭式方程**、**物理编码的反应‑扩散学习**、**DeepONets**、**Physics‑informed DeepONets**。 | **端到端发现 governing equations** 与 **稀疏物理约束学习**迅速成熟，强调 **可解释、外推能力**。 |
| **强化学习的高效预训练 & 迁移** | 12、21、52、67、71、72 | **无监督目标条件RL**、**Interaction‑Grounded Learning**、**Self‑Paced Context Evaluation**、**TempoRL**、**Posterior Sampling SSP**。 | **少量交互** 与 **自监督/目标驱动预训练** 成为提升 **样本效率** 的核心手段。 |
| **鲁棒性 & 对抗训练** | 4、10、28、29、38、39、49、51、64 | **Perturbation‑Response 曲线**、**Benign Adversarial Training**, **可靠对抗蒸馏**、**攻击的攻击**、**分类器校准**、**参数噪声鲁棒性**、**最强敌人规避**、**非线性 ICA 可辨识性**。 | 从 **度量泛化**、**对抗鲁棒性**、**模型不确定性** 多维度出发，形成 **统计/信息论 → 优化 → 体系结构** 的三层闭环。 |
| **模型选择/搜索 & 资源高效** | 9、41、60、70、71 | **Proxy Data NADSTS**、**Early‑Exit 设计**、**EF21**、**Stein Latent Optimization for GANs**、**ZoPE**。 | **数据子集/子网络** 与 **梯度压缩/误差反馈** 成为降低 **NAS/分布式训练** 成本的关键策略。 |
| **带结构约束的 Bandit / 组合优化** | 3、17、45、59、74、84 | **固定预算最优臂识别**、**上下文线性 Bandits**、**多层网络探索**、**Lyapunov‑Bandits**、**特征/参数选择**、**公平聚类**。 | **结构化模型** (线性/GLM/图结构) 与 **核约束** (预算、约束违反) 让 **理论上可证明的 regret** 更贴近真实应用。 |
| **元学习 / 任务建模** | 13、24、46、69、77 | **Probabilistic Task Modeling**, **Memory‑Based Optimization for MAML**, **Offline IRL**, **Attentional Meta‑learners**, **Text‑based RL 视觉辅助**。 | **任务不确定性表征** 与 **可解释的任务分布** 正在从 **经验** 向 **概率生成模型** 转变。 |
| **大模型解释 / 公平 / 安全** | 18、33、37、42、43、53、73、78、79、86 | **ML 安全 Taxonomy**, **Softmax Confidence 机制**, **Metric‑Mix (Mixup + Metric Learning)**, **中层解释 (MLFs)**, **Hermite Polynomial 私密数据生成**, **公平异常检测**, **Meta‑Interpretive Learning**, **公平节点表示**, **可辨识非线性 ICA**。 | **解释性和公平性** 成为 **深度模型部署** 的硬性需求，**信息论指标** 与 **对抗/噪声鲁棒性** 成为衡量标准。 |
| **其它创新** | 5、6、11、15、19、20、23、25、27、31、36、40、44、47、48、54、55、56、57、60、62、65、66、68、70、72、73、76、80、81、82、83、84、85、88、89 | **子网络集成(MC dropout)**、**Ghosts (null space) 与泛化**、**两层网络非渐进理论**、**单实例相位恢复**、**状态切换 Hawkes 过程**、**自我改进的逆合成规划**、**图多尺度 GNN**、**主动搜索 CO**、**Expectation Programming**、**多步 EV 充电预测**、**贝叶斯 Bellman 运算子**、**快速变化检测**、**因果中介**、**伪后门 MIP**、**公平异常检测**、**非凸约束 OCO**、**预训练 Encoder**、**邻域对比学习**、**EF21**、**α‑GAN**、**XBNet**、**贝叶斯注意力网络**、**动态掩码解释**、**Stein Latent Optim for GANs**、**后验采样 SSP**、**信息几何拉回**、**药物发现 AI 调研**、**社交学习欺骗**、**Zero Time Waste**、**DASVDD**、**转移学习分析**、**个人公平聚类**、**稀有事件估计**、**优化式深度学习预测极端事件**、**Partial Wasserstein / MMD 桥接异常 vs 漂移**。 | 这些工作展示了 **方法论创新**（如 **loss‑free 反馈**、**概率编码**、**自监督对抗**）以及 **新任务**（如 **极端事件预测**、**因果中介**）的快速扩展。 |

---

## 二、代表性工作深度解读

### 1. 在线优化与控制理论  
**[1] Online Optimization in Games via Control Theory**  
- **核心贡献**：首次将 **Passivity**（能量守恒/耗散）概念引入 **连续时间 FTRL**（包括 **Replicator Dynamics**）并证明所有 FTRL 动态是 **lossless**（无能量耗散），从而**有界 regret**。  
- **方法特点**：构造一族 **lossless learning dynamics**，闭合于凸组合；利用 **lossless feedback interconnection** 推导 **Poincaré recurrence**（周期性）而非仅收敛。  
- **实验/理论**：理论上统一 **global stability** 与 **循环行为**，可推广到 **图常和游戏** 与 **lossless 学习器** 的耦合。  

### 2. 图嵌入、图神经网络与几何结构  
| 论文 | 关键技术 | 任务/实验 |
|------|----------|-----------|
| **[2] Self‑Supervised Graph Learning with Hyperbolic Embedding** | **超曲面嵌入 + 信息流预训练** → hierarchical code 表示；**多层注意力** 提供个性化解释。 | **EHR 事件预测**（疾病并发、再入时间），在公开 EHR 数据集上取得**预测+解释**双优势。 |
| **[30] Symmetric Spaces for Graph Embeddings** | 采用 **Siegel spaces**（对称空间） + **Finsler‑Riemannian** 度量；提供 **结构分析工具**。 | **图重构**、**推荐系统**、**节点分类**，显著优于传统嵌入。 |
| **[58] Scaling Up Graph Neural Networks Via Graph Coarsening** | **图粗化**（子图抽取）+ **理论分析**（正则化视角）。 | 在真实图数据上 **节点数减 10 倍**，分类精度几乎不降。 |
| **[63] Do Transformers Really Perform Bad for Graph Representation?** | **Graphormer**：在标准 **Transformer** 上加入 **结构编码**（相对距离、全局图标识等），并给出 **表达能力** 分析。 | 在 **OGB Large‑Scale Challenge** 上抢占领先。 |
| **[23] Simulating Continuum Mechanics with Multi‑Scale Graph Neural Networks** | **MultiScaleGNN**：多尺度图构造 + **消息传递**，支持 **周期边界** 与 **节点位置不变性**。 | **非均匀流体/对流**，预测 **Navier‑Stokes** 速度场，比原始 CFD **快 2‑4 阶**。 |
| **[71] ZoPE: A Fast Optimizer for ReLU Networks with Low‑Dimensional Inputs** | **Zonotope‑based分支** + **ReLU 解析**，求解 **凸/对抗优化**。 | 与 **ACAS‑Xu** 等基准对比，加速 **25‑85×**。 |

**趋势**：**几何/对称空间** 嵌入取代纯欧氏嵌入，实现 **更好结构保留** 与 **可扩展性**；**多尺度/粗化** 方案在大图上提供 **亚线性** 计算成本；**Transformer** 通过 **结构编码** 把握图形信息，逐步弥合与传统 GNN 的差距。

### 3. 物理驱动的动力系统发现  
| 论文 | 方法概述 | 实验说明 |
|------|----------|----------|
| **[7] Uncovering Closed-form Governing Equations of Nonlinear Dynamics from Videos** | **Encoder‑Decoder** + **Spatial‑Physical Transformation** + **Sparse Regression (numerical integrator)**，端到端从 **raw video** 直接恢复解析方程。 | 在 **摆动、摆锤等** 视频上成功提取 **解析 ODE**。 |
| **[8] Encoding physics to learn reaction‑diffusion processes** | **强制物理结构编码**（硬约束），在 **稀疏数据** 下进行 **前向/逆向** PDE 学习。 | 在化学/生态等多 PDE 场景中，实现 **高精度、可解释、外推**。 |
| **[75] Long-time integration of parametric evolution equations with physics‑informed DeepONets** | **DeepONet** 学习 **短时算子**，循环迭代实现 **长时预测**；无需配对 **输入‑输出**。 | 对 **波动、化学反应、激波** 等 ODE/PDE 长时间模拟，显著 **节约数十倍计算**。 |
| **[51] Learning normal form autoencoders…** | **Autoencoder** 强制潜空间服从 **Normal Form**（Hopf、Pitchfork 等），实现 **参数依赖的低维展开**。 | 在 **多种分支模型** 上捕获 **bifurcation** 结构。 |

**趋势**：**端到端视频‑to‑方程** 与 **物理约束深度算子** 正在突破 **仅基于状态序列** 的限制，使得 **实验观测**（视频、稀疏测量）也能直接驱动 **解析建模**。

### 4. 强化学习的预训练、交互与高效学习  
| 论文 | 关键技巧 | 成效 |
|------|----------|------|
| **[12] Pretraining Representations for Data‑Efficient RL** | **离线 dynamics + 目标条件 RL** 预训练 **Encoder**；仅 **100k** 步 Atari 达 **人类水平**。 | 与 **数倍数据** 的竞争方法相当。 |
| **[21] Interaction‑Grounded Learning** | **无显式奖励** 环境；通过 **多维反馈** 自动发掘潜在奖励信号。 | 给出 **理论保证** 与 **概念验证**。 |
| **[52] Self‑Paced Context Evaluation (SPaCE)** | 基于
