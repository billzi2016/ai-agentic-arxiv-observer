# 2019-11-25 · cs.LG · Part 1/1

> 论文数：45 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2019‑11‑25   cs.LG  研究动态报告（第 1/1 部分，共 45 篇论文）**  

> 本报告基于当日 arXiv 上传的全部 45 篇标题与摘要，严格遵循原文信息，未进行任何捏造或推断。为帮助非专业读者理解，特在每个技术点后加入简要科普解释。章节结构如下：  
> 1) **热点方向概览**——从数量和创新度上归纳当前 cs.LG 社区的主流研究线索；  
> 2) **代表性工作**——对每一大方向挑选最具代表性的论文，阐述核心贡献与实验设置；  
> 3) **新颖方法细览**——列举所有出现的关键方法、模型、数据集名称，并说明其技术要点；  
> 4) **值得关注的趋势**——基于本批论文的整体走向提出未来可能的研究热点。  

---

## 1. 热点方向概览

| 方向 | 涉及篇数（≈）| 主要研究问题 | 典型任务/应用 |
|------|---------------|--------------|----------------|
| **医学生物信息与跨域预测** | 2 (①, ⑳) | 多模态医学影像的特征迁移、功能磁共振图（fMRI）在精神疾病诊断中的特征选择 | Parkinson 病预测、自动诊断自闭症谱系障碍（ASD） |
| **在线学习与大规模凸优化** | 4 (②, ②9, ②3, ②9) | 高维流式数据的二次回归、在线主成分分析、在线多臂赌博（IM） | 推荐系统、特征交互、异常检测 |
| **深度强化学习（DRL）与层次控制** | 6 (③, ⑬, ⑭, ③9, ④1, ④1) | 多阶段/层级控制、策略迁移、城市驾驶、车队调度、量子电路参数优化 | 机器人控制、自动驾驶、共享出行、组合优化 |
| **神经网络鲁棒性 & 对抗防御** | 5 (⑤, ⑮, ③4, ③7, ③7) | 架构层面的抗攻击能力、对抗样本生成、在不确定输出上做出“放弃”决策 | 图像分类安全、对抗训练、鲁棒性评估 |
| **神经架构搜索（NAS）与模型压缩** | 4 (⑤, ⑮, ③0, ③1) | 自动发现鲁棒/少样本友好网络、稀疏训练、结构化哈希压缩 | 轻量化模型、边缘部署 |
| **图/序列核方法与全局对齐** | 3 (⑥, ⑲, ⑳) | 多组件图卷积、全局对齐图核、全局字符串核 | 推荐系统、图匹配、序列分类 |
| **可解释/可验证的深度感知** | 3 (④, ⑨, ⑩) | 信息论视角的激活图、形式化规格验证、噪声结构化建模 | 目标定位、自动驾驶感知安全 |
| **生成模型与多模态学习** | 2 (⑯, ⑱) | 条件先验 VAE、可逆网络在逆问题中的记忆常数 | 多模态生成、医学成像重建 |
| **公平、校准与安全** | 4 (②2, ③3, ③4, ④1) | 失效模式分类、无监督温度缩放、带放弃选项的鲁棒性、因果公平预测 | 法律合规、实际部署安全 |
| **其它新兴应用** | 7 (③5, ③6, ③5, ③2, ④5, ④6, ④5) | 半导体缺陷检测、六边形图像处理、交通流预测、机器学习软件失真等 | 工业质检、视觉感知、城市交通 |

> **总体观察**：  
> - **强化学习** 与 **层次/多任务控制** 成为最活跃的子领域，出现了从“多阶段 Q‑网络”到“隐式 affordance”再到“量子电路参数学习”的多样化创新。  
> - **鲁棒性** 研究已不再局限于对抗训练，而是从 **NAS**（RobNets）到 **对抗样本自防御**（通过生成对抗样本的“逆向攻击”）再到 **放弃选项**（CARL），形成体系化探索。  
> - **在线学习** 与 **高维二次回归**（Projective Quadratic Regression）显著回应了工业级推荐系统、实时异常检测对 **低存储/线性时空复杂度** 的需求。  
> - **模型压缩** 方向出现两条主线：**可训练稀疏网络**（RigL）和**结构化多‑哈希**（Structured Multi‑Hashing），均显示在保持甚至提升精度的同时显著削减参数量。  
> - **可解释性** 与 **形式化验证**（infoCAM、CAMUS）开始与 **深度感知** 紧密结合，提供了从信息论估计到形式化规格验证的完整链路。  

---

## 2. 代表性工作细解

### 2.1 医学生物信息 & 跨域预测
| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **① “A Unified Deep Learning Approach for Prediction of Parkinson's Disease”** | 首次将 **Deep Convolutional Neural Networks (CNN)** 与 **Recurrent Neural Networks (RNN)** 共同训练在 **MRI** 与 **DaTscan** 两种医学影像上，实现跨医院、跨扫描仪的 **迁移学习 + 域适应** 框架。 | 1) 通过 DNN 的内部表示提取知识；2) 采用 **transfer learning** 与 **domain adaptation** 统一不同数据源；3) 端到端预测 Parkinson’s。 | 大规模真实临床影像数据集合（包括多家医院），实验显示在不同机构数据上均取得显著提升的预测准确率。 |
| **⑳ “Architectural configurations, atlas granularity and functional connectivity with diagnostic value in Autism Spectrum Disorder”** | 系统性分析 **深度网络结构（层数、隐藏单元数）** 与 **功能连接（FC）特征** 的关联，寻找对 **ASD** 诊断最有价值的 **脑区** 与 **模型配置**。 | 1) 通过 **概率分布比较** 选出高/低表现模型的结构差异；2) 使用 **三种脑区划分（granularity）**；3) **Permutation Feature Importance** 解释重要连接。 | 使用多中心 **fMRI** 数据，发现 **supplementary motor gyrus、语言关联皮层、以及小脑** 连通异常是跨尺度一致的诊断线索。 |

### 2.2 在线学习 & 大规模凸优化
| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **② “Projective Quadratic Regression for Online Learning”** | 提出 **PQR**：在 **online convex optimization (OCO)** 环境下的 **凸二次回归**，兼顾 **二阶特征交互** 与 **线性时空复杂度**。 | 1) 通过 **投影** 将二次模型转化为 **低秩矩阵**；2) 可直接套用 **Online Gradient Descent (OGD)**、**Follow‑The‑Regularized‑Leader (FTRL)**；3) 超参数调节使空间/时间复杂度与线性模型同阶。 | 与 **Factorization Machine**、**FM‑variants** 等对比，PQR 在推荐系统大规模稀疏特征上实现更高精度且训练更快。 |
| **②3 “ROIPCA: An online memory‑restricted PCA algorithm based on rank‑one updates”** | 两种 **rank‑one 更新** 的在线 PCA：**ROIPCA**（精度优）与 **fROIPCA**（速度快），并证明 **fROIPCA** 实际上是带 **最优学习率** 的梯度法。 | 1) 仅存储当前主成分，无需保存全部样本；2) 通过 **rank‑one** 调整快速适应流数据。 | 在合成与真实高维流数据上相较于 **Oja**、**Incremental PCA** 等算法表现更好。 |
| **⑧ “Automatic Ensemble Learning for Online Influence Maximization”** | 将 **组合博弈（Combinatorial Multi‑Armed Bandits）** 与 **种子节点选取** 融合，使用 **Thompson Sampling** 与 **Epsilon‑Greedy** 的 **自适应集成**，在 **edge‑level semi‑bandit** 反馈下实现稳健的 **IM**。 | 1) 自动调节两种策略的采样概率；2) 通过 **历史表现** 动态加权。 | 在标准社交网络模型上对比单一算法展现更高影响扩散率。 |
| **⑨ “Cumulative Sum Ranking”** | 为 **Ordinal Regression** 提出 **CumSum** 评分函数，将 **二元感知器** 的投票累加转化为 **结构化感知机**，并给出 **Passive‑Aggressive** 在线算法的 **错误界**。 | 1) 统一 **Ranking by Projection** 与新评分；2) 只需 **一次** 前向传播即可得到完整排序。 | 在公开的序列排序数据集上验证收敛速度与精度。 |

### 2.3 深度强化学习 & 层次控制
| 论文 | 核心贡献 | 方法亮点 | 实验/任务 |
|------|----------|----------|-----------|
| **③ “A Deep Reinforcement Learning Architecture for Multi‑stage Optimal Control”** | **Stacked Deep Q‑Learning (SDQL)**：将多线性阶段任务拆分为 **多个子‑Q‑网络**，并通过 **后向阶段回传** 实现整体最优。 | 1) **模块化**（每阶段独立状态/动作空间）；2) **透明的阶段‑wise 训练** 提升稳定性；3) 支持 **离散/连续** 动作混合。 | 在高维状态、稀疏奖励的控制任务上与传统 DQN、DDPG 对比，表现更快收敛且策略更稳。 |
| **⑬ “Disentangled Cumulants Help Successor Representations Transfer to New Tasks”** | 通过 **分离的累积量 (cumulants)** 学习 **Successor Representations (SR)** ，在 **目标‑无关** 的潜在空间中实现 **快速任务迁移**。 | 1) 两阶段学习：无奖励的 **内在目标任务** → **外部复杂任务**；2) 采用 **generalised policy improvement** 保证覆盖率。 | 在离散网格世界及复杂机器人任务上展示对 **指数级任务空间** 的快速适应。 |
| **⑭ “End‑to‑End Model‑Free Reinforcement Learning for Urban Driving using Implicit Affordances”** | 首次在 **CARLA** 挑战中使用 **Implicit Affordances**（从原始相机图像中隐式推断可行动作）实现 **全栈城市驾驶**（车道保持、行人/车辆规避、红绿灯识别）。 | 1) 将感知与控制统一为 RL；2) **无显式检测**，仅靠网络学到的潜在可行性。 | 在 **Camera‑Only** 赛道中获胜，显著提升对红灯的处理能力。 |
| **⑲ “Deep Reinforcement Learning for Multi‑Driver Vehicle Dispatching and Repositioning Problem”** | 将 **整个车队** 视为单一 **中心化 agent**，通过 **深度 RL** 同时学习 **订单调度** 与 **司机重定位**。 | 1) 系统级视角，避免独立司机的局部最优；2) 采用 **多任务奖励**（供需匹配、等待时长等）。 | 在仿真数据上超越基于 **独立agent** 的基线，显著提升总体收益。 |
| **④1 “Learning to Optimize Variational Quantum Circuits to Solve Combinatorial Problems”** | 将 **QAOA** 参数搜索视为 **学习任务**：① **强化学习** 代理学习调度策略；② **核密度估计(KDE)** 生成参数分布。 | 1) 在小规模实例上离线训练；2) 迁移至更大实例，**optimality gap** 减少最高 30×。 | 在 **IBM Qiskit Aer** 仿真器上对 **Max‑Cut**、**MIS** 等问题进行评测。 |
| **⑤0 “Meta‑Learning of Neural Architectures for Few‑Shot Learning”** | **MetaNAS**：将 **NAS** 与 **模型无关元学习 (MAML / REPTILE)** 融合，训练时同时优化 **元架构** 与 **元权重**，在 **few‑shot** 场景下自动适配网络结构。 | 1) **梯度‑based NAS**（如 DARTS）嵌入元学习循环；2) 任务适配只需少量梯度步。 | 在 **miniImageNet**、**tieredImageNet** 上
