# 2022-04-05 · cs.LG · Part 1/1

> 论文数：28 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑04‑05 cs.LG 当日研究动态报告  
**共 28 篇论文（第 1/1 部分）**  

---

## Ⅰ 热点方向概览  

| 方向 | 涉及论文 | 主要研究动机 |
|------|----------|--------------|
| **主动学习 / 少样本学习** | 1、9、18、22 | 传统机器学习往往受限于标注成本或稀有事件的出现频率，本文围绕如何 **主动挑选最有价值的数据**（或利用极少的标注）来提升模型的鲁棒性或预测极端现象。 |
| **强化学习（RL）及其元学习** | 3、6、8、14、16、19、25 | 让系统 **快速适应用户/环境的个体差异**（如驾驶风格、编译器寄存器分配、机器人复位）或 **在稀疏奖励/长时延的多智能体竞争** 中实现有效学习。 |
| **二值神经网络（BNN）与模型压缩** | 4、5 | 在资源受限的嵌入式/边缘设备上，**仅使用 ±1 权重**仍能保持精度；本文提出基于 **离散因子图推理** 与 **双峰分布正则化** 的新训练策略。 |
| **跨域/不平衡学习** | 2、21 | 当数据分布 **跨多个业务域或受偏差影响** 时，如何 **把相似域的正向迁移放大**、抑制 **负向迁移**，或 **让网络倾向更简洁的假设**（OccamNets）。 |
| **可解释性 / 可靠性** | 15、21、7、20 | 通过 **集合成员方法**、**网络结构偏置** 或 **系统化的 Dropout 综述**，提升模型对 **特征重要性、偏差与透明度** 的认知。 |
| **自监督学习 & SSL** | 12、10 | 在标注稀缺的 **农业遥感** 和 **无监督对象发现** 场景，探索 **利用未标记数据的潜在结构** 进行特征学习。 |
| **隐私保护联邦学习** | 24 | 在 **跨终端协同训练** 时，使用 **随机矩阵加密 + 系统浸入**，既保证模型性能，又阻断对本地数据的逆向推断。 |
| **其他新颖算法** | 13、23、26、27、28 | 包括 **带时变约束的 FTRL**、**原始 Deterministic Information Bottleneck（DIB）**、**改进 RDF2vec 步行策略**、**多任务非平行 SVM**、以及 **增量不完整多视图特征选择**。 |

> **科普提示**：上述方向大多围绕 *“在数据稀缺、资源受限或安全隐私受约束的真实世界*”，**通过新颖的算法结构或学习范式** 来提升模型的 **效率、适应性与可信度**。

---

## Ⅱ 代表性工作及其核心贡献  

### 1. 主动学习在情感表征与极端事件中的新尝试  
| 论文 | 核心贡献 | 方法亮点 | 实验与数据 |
|------|----------|----------|------------|
| **[1] An Exploration of Active Learning for Affective Digital Phenotyping** | - 首次在 **儿童自闭症治疗游戏** 中模拟主动学习；<br>- 提出针对 **主观情感标签** 的两种主动学习策略：① 利用游戏元数据；② 基于 ** crowdsourced 标签熵** 的选择。 | *元数据引导* 与 *熵驱动* 两种采样准则，分别对比随机采样展示出 **5%~10%** 的交叉熵降低。 | 使用 **GamePlay frames**（真实手机游戏）以及 **CAFE**（Child Affective Facial Expression）两套公开数据集。 |
| **[9] Spread Spurious Attribute (SSA)** | - 在 **最差组（worst‑group）准确率** 场景中，仅用 **0.6%‑1.5%** 的标注样本即可逼近 **全标注** 的效果。<br>- 通过 **伪属性预测** 先训练属性模型，再用其标签强化主任务。 | 采用 **属性预测 → 伪标签 → 鲁棒模型** 的两阶段管线，显式利用少量标注的 **spurious attribute**。 | 在 **Waterbirds、CivilComments** 等公开基准上，worst‑group 准确率提升 **3‑7%**，接近全标注基线。 |
| **[18] Too Big to Fail? Active Few‑Shot Learning Guided Logic Synthesis** | - 在 **逻辑综合**（EDA）中提出 **Bulls‑Eye**：对已有模型进行 **少量微调**（few‑shot）即可预测 **合成配方** 质量。<br>- 实现 **2‑10×** 运行时加速且质量优于现有 ML 方法。 | 将 **预训练模型** 与 **活跃数据采样** 结合，避免从零训练大规模 netlist。 | 在 **公开逻辑网表** 上评估，QoR（质量-结果）提升 **5‑12%**，预测时间显著下降。 |
| **[22] Discovering and forecasting extreme events via active learning in neural operators** | - 将 **贝叶斯实验设计（BED）** 与 **深度神经算子（DNO）** 融合，主动挑选最能揭示 **极端事件** 的样本。<br>- 与传统 **高斯过程** 对比，**浅层 2‑成员 ensemble** 达到最佳表现，且摆脱 “double‑descent”。 | **BED‑驱动的采样策略 + DNO 集成**，实现 **高维** 参数空间的高效探索。 | 在 **海浪、疫情传播、结构失效** 三类模拟环境中，预测误差相对降低 **15‑30%**。 |

> **趋势解读**：主动学习从 **计算机视觉** 延伸到 **系统设计、物理极端现象**，且 **少量标签** 已能够支撑 **鲁棒最差组学习**，说明 “标签稀缺” 已不再是不可逾越的瓶颈。

---

### 2. 强化学习与元学习的快速适配与多任务协同  
| 论文 | 核心贡献 | 方法亮点 | 实验与任务 |
|------|----------|----------|------------|
| **[3] Online No‑regret Model‑Based Meta RL for Personalized Navigation** | - 提出 **无后悔（no‑regret）** 在线模型‑基 RL，能够在 **数十次交互** 内学习用户特有的驾驶动态。<br>- 实验表明 **碰撞率降低 60%+**。 | 采用 **模型预测控制（MPC）** + **元学习的在线更新**，理论上给出 **agnostic** 环境下的收敛率。 | 使用 **60 小时真实驾驶模拟数据**（不同车辆、驾驶风格）进行离线评估。 |
| **[6] RL4ReAl: Reinforcement Learning for Register Allocation** | - 将 **寄存器分配**（编译器关键后端任务）交给 **多智能体 RL**，实现对 **x86 与 ARM AArch64** 两大 ISA 的无差别优化。<br>- 与 LLVM 原生分配器持平或超越。 | 在 **LLVM** 中嵌入 **gRPC 框架**，实现 **跨平台、可插拔** 的学习模块。 | 在 **SPEC CPU** 基准上对代码体积、运行时间进行比较，提升 **3‑8%**。 |
| **[8] Automating Reinforcement Learning with Example‑based Resets** | - 引入 **自监督“重置代理”**，自动为机器人提供 **回到安全初始状态** 的能力，显著降低人工干预。 | 双代理结构：**前向学习代理** + **学习式重置代理**；重置代理隐式形成 ** curriculum**。 | 在 **MuJoCo 连续控制** 与 **真实机器人抓取** 任务上，手动重置次数下降 **≈70%**。 |
| **[14] Model Based Meta Learning of Critics for Policy Gradients** | - 通过 **双层模型‑基元学习**，在 meta‑training 阶段学到 **逼近真实 Q‑函数** 的 critic。<br>- 迁移到新任务时，只需 **模型无关的** policy‑gradient 即可快速收敛。 | **Bi‑level optimization**：外层更新 critic 参数，内层用该 critic 训练 policy。 | 在 **CartPole、Acrobot、MuJoCo** 等 7 项任务中，收敛速度提升 **2‑3×**。 |
| **[16] Learning to Bid Long‑Term: Multi‑Agent RL with Long‑Term and Sparse Reward** | - 设计 **稀疏长时奖励** 与 **短期竞争奖励** 的平衡机制，实现在 **拍卖游戏** 中兼顾个人收益与社会福利。 | 通过 **奖励混合系数** 学习自适应权重，且仅使用 **局部信息**。 | 与 **Q‑learning + ε‑greedy**、**WoLF‑PHC** 基线比较，社会福利提升 **12%**。 |
| **[19] Jump‑Start Reinforcement Learning (JSRL)** | - 提出 **双策略框架**：guide‑policy 生成 **起始状态 curriculum**，exploration‑policy 执行学习。<br>- 为 value‑based RL 提供 **指数级样本复杂度** 优化。 | **Guide‑policy** 通过离线数据/演示生成 *Curriculum*，理论上将 **指数 → 多项式** 采样复杂度。 | 在 **OpenAI Gym‑Robotics** 6 项任务中，样本需求下降 **≈80%**。 |
| **[25] Deep RL for IoT‑based Health Information Service** | - 在 **IoT 健康服务平台** 中嵌入 **深度 RL**，实现基于 **用户交互行为** 的资源动态分配。 | 使用 **Actor‑Critic** 与 **价值函数** 预测用户参与度，实时调度计算与带宽。 | 仿真环境下，资源利用率提升 **15%**，用户满意度提升 **10%**。 |

> **趋势解读**：强化学习正从 **单一任务** 向 **多任务、跨平台、实时自适应** 演进，**模型‑基元 + 元学习** 成为提升 **样本效率** 与 **跨域迁移** 的核心手段；同时 **安全/可操作性**（如自动重置、无后悔）也受到越来越多关注。

---

### 3. 二值网络与模型压缩的离散推理新视角  
| 论文 | 核心贡献 | 方法亮点 | 实验结果 |
|------|----------|----------|----------|
| **[4] Nonlocal optimization of binary neural networks** | - 将 BNN 训练视为 **离散因子图（factor graph）推理** 问题，提出 **随机 Belief Propagation (BP)** 与 **Survey Propagation (SP)**。<br>- 在 **参数欠参数化** 场景下取得更优解。 | 将 **梯度更新** 替换为 **消息传递**，克服梯度在二值空间的“稀疏”问题。 | 在 **MNIST、CIFAR‑10** 上，比常规 **Straight‑Through Estimator (STE)** 误差降低 **≈1‑2%**。 |
| **[5] Bimodal Distributed BNN (BD‑BNN)** | - 通过 **kurtosis 正则化** 强制权重呈 **双峰分布**，并提出 **Weight Distribution Mimicking (WDM)** 使二值权重更好地模拟全精度分布。<br>- 在 **ImageNet** 上显著缩小性能差距。 | 1) **双峰分布约束**；2) **模仿全精度权重统计**；3) **端到端二值化感知训练**。 | CIFAR‑10 Top‑1 提升 **2.3%**；ImageNet Top‑1 误差仅比全精度 **+3.5%**。 |

> **科普解释**：普通神经网络的每个权重是 32‑bit 浮点数，计算与存储成本高。二值网络把权重压缩到 **+1 / –1**，极大降低功耗和硬件需求。本文通过 **离散概率推理** 与 **统计分布约束**，让二值网络在保持极低资源占用的同时，接近全精度网络的准确率。

---

### 4. 跨域/偏差鲁棒学习  
| 论文 | 核心贡献 | 方法亮点 | 实验数据 |
|------|----------|----------|----------|
| **[2] Domain‑Aware Contrastive Knowledge Transfer for Multi‑domain Imbalanced Data (DCMI)** | - 针对 **多域不平衡**（类‑域双重失衡）提出 **对比式知识转移**：正向转移相似域，抑制负向转移异构域。 | **Domain‑aware contrastive loss** 同时学习 **shared** 与 **domain‑specific** 表征；自动识别 **head / tail** 域。 | 在 **Amazon Reviews、Office‑Home、DomainNet** 三套数据上，平均提升 **4‑9%**。 |
| **[21] OccamNets: Mitigating Dataset Bias by Favoring Simpler Hypotheses** | - 通过网络结构 **偏向更浅的深度** 与 **更少的激活位置**（即 **Occam’s Razor**），自然抑制对偏差特征的过拟合。 | 两大结构性 inductive bias：① **Depth‑adaptive gating**；② **Spatial sparsity mask**。 | 在 **Waterbirds、Cele
