# 2024-04-03 · cs.LG · Part 1/1

> 论文数：59 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑04‑03 cs.LG（机器学习）每日研究动态报告**  
（共 59 篇论文，全文基于摘要，未进行任何捏造或推断）

---

## 一、热点方向概览  

| 序号 | 主题 | 代表性论文（标题） |
|------|------|-------------------|
| 1 | **联邦学习（Federated Learning）与无线/个性化** | ① *Optimal Batch Allocation for Wireless Federated Learning* ② *FedSelect: Personalized Federated Learning with Customized Selection of Parameters for Fine‑Tuning* ③ *An Interpretable Client Decision Tree Aggregation process for Federated Learning* ④ *Robust Federated Learning for Wireless Networks: A Demonstration with Channel Estimation* |
| 2 | **大模型压缩、稀疏化与高效微调** | ② *Rethinking Pruning for Vision‑Language Models…* ⑧ *BAdam: A Memory Efficient Full Parameter Optimization Method for Large Language Models* ⑨ *PiSSA: Principal Singular Values and Singular Vectors Adaptation of Large Language Models* |
| 3 | **离线强化学习（Offline RL）与安全约束** | ③ *AD4RL: Autonomous Driving Benchmarks for Offline Reinforcement Learning* ⑩ *Grid‑Mapping Pseudo‑Count Constraint for Offline Reinforcement Learning* ⑬ *Transformer‑based Stagewise Decomposition for Large‑Scale Multistage Stochastic Optimization* (虽然是随机规划，但属于基于 RL 的优化) |
| 4 | **自监督 / 生成式基础模型在非语言领域** | ④ *Masked Completion via Structured Diffusion with White‑Box Transformers* ⑥ *On the Efficiency and Robustness of Vibration‑based Foundation Models for IoT Sensing* ⑦ *Foundation Models for Structural Health Monitoring* |
| 5 | **可解释性、解释性模型与决策可视化** | ⑧ *Effector: A Python package for regional explanations* ⑨ *Decision Predicate Graphs: Enhancing Interpretability in Tree Ensembles* ⑩ *An Interpretable Client Decision Tree Aggregation process for Federated Learning* ⑪ *Deep Generative Models through the Lens of the Manifold Hypothesis: A Survey* ⑫ *The SaTML ’24 CNN Interpretability Competition* |
| 6 | **稀疏注意力、序列并行与轻量化 Transformer** | ⑳ *How Sparse Attention Approximates Exact Attention?* ③Ⅲ *Linear Attention Sequence Parallelism* ④0 *Optimizing the Deployment of Tiny Transformers on Low‑Power MCUs* |
| 7 | **元学习 / 通用算法归纳** | ⑤ *Task Agnostic Architecture for Algorithm Induction via Implicit Composition* ⑭ *Adaptive Sampling Policies Imply Biased Beliefs* ⑮ *On the Importance of Uncertainty in Decision‑Making with Large Language Models* |
| 8 | **图神经网络、异构图与生成‑对比学习** | ⑭ *Generative‑Contrastive Heterogeneous Graph Neural Network* ⑮ *First‑order PDES for Graph Neural Networks* |
| 9 | **时间序列异常检测与自监督调参** | ③0 *End‑To‑End Self‑Tuning Self‑Supervised Time Series Anomaly Detection* |
| 10| **少数任务、长尾/持续学习** | ⑳ *Continual Learning of Numerous Tasks from Long‑tail Distributions* |
| 11| **隐私、机密性 & 信息论视角** | ⑲ *Guarantees of confidentiality via Hammersley‑Chapman‑Robbins bounds* |
| 12| **科研工具与方法论综述** | ⑳ *Domain Generalization through Meta‑Learning: A Survey* ⑳ *Machine Learning and Data Analysis Using Posets: A Survey* ⑳ *Deep Generative Models through the Lens of the Manifold Hypothesis* ⑳ *Universal Functional Regression with Neural Operator Flows* |

> **总体趋势**：  
> 1. **跨域大模型的高效部署**（稀疏化、内存友好微调、轻量化 Transformer）继续成为主流，尤其在资源受限的边缘/IoT 环境中。  
> 2. **联邦学习的系统化研究** 从通信协议（TDMA/RA）到个性化子网络再到可解释聚合，显现出向“安全、可解释、可定制”方向快速演进。  
> 3. **离线 RL 进入真实行业（自动驾驶、交通等）**，并辅以新的约束技术（pseudo‑count、价值函数分解）以解决 OOD 风险。  
> 4. **自监督结构化表示（白盒 Transformer、Diffusion‑MAE）** 正在突破传统黑盒自编码器的限制，提供有解释性的特征结构。  
> 5. **不确定性量化与公平性** 在 LLM、Bandit、解释性模型中得到显著关注，提示未来模型必须具备“知道自己不知道”的能力。  

下面按主题详细展开，每篇论文的核心贡献、方法特点、实验对象及应用场景均给出。

---

## 二、主题细分与代表性工作

### 1️⃣ 联邦学习（Federated Learning）  

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **[1] Optimal Batch Allocation for Wireless Federated Learning** | 在实际无线接入（TDMA 与随机接入）下，解析完成全局优化所需的迭代次数与每轮时延；提出 **step‑wise batch allocation**，在 TDMA 环境下证明全局最优，在 RA 环境下显著降低完成时间。 | 采用两种多址方案的时延模型，利用批大小不均等导致的“非零批差”进行加速。 | 在真实数据集上仿真，比较不同批分配策略的完成时间。 |
| **[7] FedSelect: Personalized Federated Learning with Customized Selection of Parameters for Fine‑Tuning** | 将 **Lottery Ticket Hypothesis** 的子网发现过程迁移到 PFL；通过逐步扩展子网络实现 **参数与结构同步个性化**，而非仅在固定层进行微调。 | 动态子网扩张 + 全局聚合，兼顾模型容量与个性化；在强异构分布下表现更稳健。 | 在多种真实分布偏移数据集上超越最新 PFL 基准。 |
| **[9] An Interpretable Client Decision Tree Aggregation process for Federated Learning** | 提出 **可解释的决策树聚合**：通过合并各客户端的决策路径（支持 ID3、CART 等）实现模型透明且不降低精度。 | 设计路径级聚合算法，避免偏差/过拟合；在四个数据集上证明聚合树优于本地模型和现有聚合方法。 | 资源受限（如移动端）场景；侧重解释性需求的联邦学习。 |
| **[55] Robust Federated Learning for Wireless Networks: A Demonstration with Channel Estimation** | 分析 **FL 在无线网络中（小基站 vs 大基站）** 的安全漏洞；针对不同攻击场景提供对策并通过仿真验证。 | 侧重攻击模型与防御策略的系统化评估，填补无线 FL 领域的安全研究空白。 | 频道估计任务的实验模拟。 |
| **[25] Federated Computing – Survey on Building Blocks, Extensions and Systems**（综述） | 首次提供 **联邦计算**（FC）全景 taxonomy，涵盖 FL 与 Federated Analytics 两大分支，梳理 150+ 论文的系统结构。 | 将 FC 的构建块、扩展、体系结构与动机统一描述，为后续工作提供明确概念框架。 | 宏观视角，帮助定位新研究点。 |

**共性**：所有工作均关注 **分布式、隐私保护** 的前提下提升 **效率、个性化或可解释性**。  
**差异化亮点**：

- **[1]** 侧重 **通信层面的时延优化**（批量分配），理论分析与实际无线协议结合紧密。  
- **[7]** 将 **子网搜索** 与 **个性化** 融合，突破了传统只微调头层的做法。  
- **[9]** 关注 **模型透明度**，在决策树结构上实现了联邦聚合，直接对业务监管有价值。  
- **[55]** 把 **安全攻击/防御** 纳入无线 FL 场景，提供了实用的演示平台。  

> **值得关注的趋势**：从“仅共享梯度”到 **“共享结构/子网/解释信息”** 的演进；同时 **系统层面的安全与时延分析** 正逐渐与算法层面融合。

---

### 2️⃣ 大模型压缩、稀疏化与高效微调  

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **[2] Rethinking Pruning for Vision‑Language Models** | 对 **VLM** 进行稀疏化与 **SparseLoRA**（在 LoRA 权重上直接施加稀疏）提出系统方案；在 **2:4** 与 **70% 非结构化** 稀疏下分别提升 11.3% 与 47.6%。 | 打通稀疏化和 LoRA 微调的兼容性，解决 LoRA 在稀疏模型上失效的问题。 | 在公开 VLM 基准上实验，代码已开源。 |
| **[28] BAdam: A Memory Efficient Full Parameter Optimization Method for Large Language Models** | **Block‑coordinate Descent + Adam**（BAdam）实现全参数微调时显著降低显存；在 **Llama 3‑8B / 70B** 上使用单卡或 4 卡进行实验。 | 理论收敛分析（确定性情形），并在 **MT‑bench** 与数学基准上超越 LoRA。 | 对比显存、运行时、下游表现。 |
| **[42] PiSSA: Principal Singular Values and Singular Vectors Adaptation of Large Language Models** | 以 **SVD 主成分** 初始化 LoRA 的 A、B 矩阵（**PiSSA**），并把剩余成分冻结为 residual；在 12 种模型、5 NLG 与 8 NLU 任务上系统评估。 | 快速收敛、显著提升准确率（如 Mistral‑7B 在 GSM8K 上提升 5.16%），兼容量化（QPiSSA）。 | 与 LoRA、QLoRA 对比，展示在大模型上更高效的微调。 |

**共性**：三篇均围绕 **参数高效、显存受限、稀疏/低秩适配**，针对 **大模型微调** 的痛点提出新颖初始化或优化框架。  
**差异化**：

- **[2]** 针对 **多模态 VLM**（视觉 + 语言）稀疏化，首次在 LoRA 层面直接加入稀疏。  
- **[28]** 通过 **块坐标下降** 结构实现 **完整参数微调**，显存开销比 LoRA 更低。  
- **[42]** 用 **主特征分解** 取代随机初始化，显著加速收敛，且对 **量化** 友好。  

> **趋势洞察**：**稀疏 + 低秩适配** 组合正成为大模型部署的主流路线，未来可能出现 **统一的稀疏‑低秩微调框架**，兼顾显存、收敛速度和下游性能。

---

### 3️⃣ 离线强化学习（Offline RL）与安全约束  

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **[3] AD4RL: Autonomous Driving Benchmarks for Offline Reinforcement Learning** | 发布 **19 份真实驾驶数据**（包括人类驾驶）与 **7 种主流离线 RL 算法** 的基准；提供统一的 **决策模型框架** 供社区复现。 | 促进离线 RL 从游戏向真实交通迁移，填补数据与基准的空白。 | 自动驾驶三种真实场景，评估各算法的样本效率与稳健性。 |
| **[10] Grid‑Mapping Pseudo‑Count Constraint for Offline Reinforcement Learning** | 将离散计数约束扩展到 **连续状态‑动作空间**（Grid‑Mapping Pseudo‑Count, GPC），并与 **Soft Actor‑Critic** 结合形成 **GPC‑SAC**。 | 理论证明 GPC 在更少假设下提供合适的不确定性约束；实验显示比同类方法更低计算成本。 | D4RL 基准（MuJoCo、Adroit等）上对比。 |
| **[13] Transformer‑based Stagewise Decomposition for Large‑Scale Multistage Stochastic Optimization** | 将 **Transformer** 引入 **Stagewise Decomposition**（类似 SDDP），利用自注意力序列建模子梯度切平面，实现大规模 **多阶段随机规划**（MSP）求解。 | 通过 Transformer 结构高效聚合切平面，显著缩短计算时间同时保持解的质量。 | 大规模能源调度、金融资产组合等 MSP 实例。 |
| **[48] Model‑based Reinforcement Learning for Parameterized Action Spaces** | 提出 **DLPA**：学习参数化动作的动力学模型并用 **改进的 MPPI** 进行规划；给出 **Lipschitz 连续性** 下的轨迹误差界。 | 针对 **Parameterized Action MDP**（动作+连续参数）提供模型‑基方法，实验展示样本效率提升。 | 标准 PAMDP 基准（如 2D‑Navigation, Robot‑Arm）上对比。 |

**共性**：全部聚焦 **离线或模型基** 的 **安全/约束** 设计，以避免 OOD 引发的 Q 值失真。  
**差异化**：

- **[3]** 为 **行业真实数据** 提供统一基准，推动离线 RL 向真实自动驾驶迁移。  
- **[10]** 创新 **离散化 → 连续伪计数** 方法，理论与实践兼顾。  
- **[13]** 将 **Transformer** 融入 **随机规划**，跨界强化学习与运筹学。  
- **[48]** 关注 **参数化动作** 的模型学习与预测控制，填补 PAMDP 研究的空白。  

> **趋势**：**离线 RL 正在从游戏走向真实工业**（自动驾驶、能源调度），并且 **约束机制（计数、风险、梯度切平面）** 成为提升鲁棒性的关键技术。

---

### 4️⃣ 基于自监督的结构化/白盒模型  

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **[4] Masked Completion via Structured Diffusion with White‑Box Transformers** | 首次在 **大规模无标签** 场景下实现 **白盒 Transformer**（层级显式结构），构建 **CRATE‑MAE**：每层都有明确的 **数据分布 ↔ 结构化表示** 转换解释。 | 只用约 30% 参数量即可匹配标准 MAE，且学习到的表示具语义结构。 | 大规模图像数据集（ImageNet‑1K 等）上评估。 |
| **[6] On the Efficiency and Robustness of Vibration‑based Foundation Models for IoT Sensing** | 将 **自监督预训练的振动 FM（FOCAL）** 应用于 **车辆分类**（声学+地震），展示在 **噪声、环境变化** 下的鲁棒性与收敛优势。 | 演示 **FM‑style 预训练 → 少量有标签微调** 在 IoT 场景的可行性。 | 真实道路实验，比较与传统监督 DNN 的表现。 |
| **[39] Foundation Models for Structural Health Monitoring** | 使用 **Transformer + Masked Auto‑Encoder** 作为 **结构健康监测（SHM）** 基础模型；通过 **知识蒸馏** 将大模型压缩至边缘节点。 | 在 **异常检测** 与 **交通负荷估计** 两大任务上均取得近 100% 准确率或 R²>0.97 的突破。 | 三座
