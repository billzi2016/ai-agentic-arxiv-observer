# 2023-12-04 · cs.LG · Part 1/1

> 论文数：60 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑12‑04  cs.LG（机器学习）每日研究动态报告  

**文献总览**：本日共收录 60 篇论文（第 1/1 部分），涉及**控制与强化学习、跨模态/视觉语言、量子机器学习、贝叶斯树结构、模型压缩与高效推理、优化器与神经 ODE、数据标注与高效评估、图神经网络与子图匹配、时序预测与异常检测、长尾/不平衡学习、分布外（OOD）泛化、安全与对抗、联邦/持续学习、符号回归与物理发现以及若干行业应用**等热点方向。以下按照主题进行归类，先概括该方向的共性趋势，再逐篇阐述核心贡献、方法亮点、实验场景及潜在影响，力求让非专业读者亦能把握技术要点。

---

## 1️⃣ 控制与强化学习新进展  

| # | 论文 | 关键技术 | 任务/实验 | 亮点/贡献 |
|---|------|----------|-----------|-----------|
| 1 | **KEEC: Koopman Embedded Equivariant Control** | 利用 Koopman 算子学习线性化的潜在动力学并保持控制效果等价性 | 图像‑Pendulum、Lorenz‑63、波动方程等控制基准 | ① 同时嵌入状态与向量场，使潜在空间的线性方程完整表达原系统；② 通过在潜空间保留度量，控制策略的有效性得以保持；③ 解析的贪婪控制策略能直接利用学习到的微分信息；实验显示在多种控制域显著优于基线。 |
| 10 | **GVFs in the Real World: Making Predictions Online for Water Treatment** | 将 **General Value Functions (GVF)** 视作强化学习的预测目标，用 **TD‑learning** 在线微调 | 实际饮用水处理厂的多传感器、季节性、非平稳数据 | 与传统 n‑step 预测相比，TD‑agent 在归一化均方误差上更低；进一步证实在线学习能够显著提升非平稳大规模系统的预测质量。 |
| 26 | **Energy‑based Potential Games for Joint Motion Forecasting and Control** | 将动态博弈、最优控制与能量模型统一为 **Energy‑based Potential Game**，并在端到端网络中学习博弈参数 | 自动驾驶的多车运动预测与控制（2 个仿真 + 2 真实数据集） | 引入可微分博弈层提升解释性并改善预测准确性，展示了游戏理论在端到端学习中的可行性。 |
| 31 | **Foundations for Transfer in Reinforcement Learning: A Taxonomy of Knowledge Modalities** | 对 RL 中 **动力学、奖励、价值函数、策略、原始数据** 等六类知识模态进行系统化分类 | 综述性工作 | 为不同转移需求提供“知识模态”视角，帮助研究者在 **减少交互、提升计算效率、增强泛化** 之间权衡。 |
| 35 | **Action Inference by Maximising Evidence: Zero‑Shot Imitation from Observation with World Models** | 两阶段：① 用变分 ELBO 学习世界模型；② 通过 **最大证据** 推理得到模仿策略 | DeepMind Control Suite 中的 Walker 与 Cheetah 任务（零样本） | 零样本模仿不需要额外环境交互；相比 SOTA 基线在两项任务上表现更好。 |
| 55 | **When is Offline Policy Selection Sample Efficient for Reinforcement Learning?** | 通过 **Bellman‑error (BE) 估计** 与 **离线策略评估 (OPE)** 的关系给出 **OPS（离线策略选择）** 的硬件与算法下界 | Atari 离线基准 | 提出 **IBES**（Identifiable BE Selection）方法，并证明在特定条件下 BE‑based 方法比 OPE‑based 更高效；实验验证了离线策略选择的难点。 |
| 58 | **Deep Reinforcement Learning for Community Battery Scheduling under Uncertainties of Load, PV Generation, and Energy Prices** | 采用 **Soft Actor‑Critic (SAC)** 并加入 **NoisyNet** 探索噪声；对比 PPO、DDPG | 社区电池在负荷、光伏、实时电价不确定性下的调度 | SAC 在成本最小化、峰值削减和能量套利方面优于其他 RL 与传统优化基准。 |

**共性趋势**  
- **模型‑可解释性**：KEEC、Energy‑based Games、GVF 都强调在潜在空间或能量层面的解释性，使控制策略可验证。  
- **在线/增量学习**：GVF 与 Energy‑based Games 在真实系统中展示了 **online adaptation** 的必要性。  
- **跨模态知识转移**：Foundations for Transfer 对知识模态进行系统化，有助于 **少交互** 或 **多任务** 场景的快速转移。  
- **零样本/低样本策略**：AIME、IBES 对 **极少标注** 场景提供了理论与算法支撑。  

---

## 2️⃣ 多模态与视觉‑语言模型  

| # | 论文 | 方法 | 任务 | 主要贡献 |
|---|------|------|------|-----------|
| 2 | **APoLLo: Unified Adapter and Prompt Learning for Vision Language Models** | **Adapter + Prompt**（跨模态交叉注意力）+ 一致性正则 | 10 个图像识别数据集的 **新类别、跨数据集、域迁移** | 在 10 个数据集上相对 MaPLe 提升最高 **6.03%**；通过跨模态适配层与一致性约束显著提升少样本泛化。 |
| 43 | **Improving Multimodal Sentiment Analysis: Supervised Angular Margin‑based Contrastive Learning for Enhanced Fusion Representation** | **监督角度对比学习**（Angular Margin）+ 融合表示正则 | 多模态情感分析（文本+视觉+音频） | 在两大基准上展示了更紧凑的类间、类内特征分布，提升情感预测的判别力与鲁棒性。 |
| 31 (同上) | **Foundations for Transfer in Reinforcement Learning** | 统一的 **知识模态** 框架 | 强调 **跨模态（策略、价值、环境模型）** 的迁移 | 为多模态 RL（视觉、语言）提供了理论视角。 |
| 52 | **Visual Encoders for Data‑Efficient Imitation Learning in Modern Video Games** | 对比 **端到端训练** 与 **预训练 DINOv2、CLIP 等视觉编码器** 在 **Minecraft、CS:GO、Minecraft Dungeons** 中的模仿学习 | 通过图像学习游戏控制 | 证明预训练视觉编码器在 **仅几分钟演示** 的情况下显著降低数据需求，提升可访问性。 |

**共性趋势**  
- **Adapter + Prompt** 成为少样本微调的主流，能够在保持大模型通用性的同时快速适配新任务。  
- **对比学习**（尤其是**监督/角度对比**）在 **融合表示** 上表现出强大的类间分离能力。  
- **预训练视觉编码器** 正向 **数据效率** 方向倾斜，降低了高质量演示的获取门槛。

---

## 3️⃣ 量子变分机器学习（Quantum VML）

| # | 论文 | 方法 | 任务 | 结果 |
|---|------|------|------|------|
| 3 | **Toward Automated Quantum Variational Machine Learning** | **MUSE**：多局部性并行搜索算法，自动寻找初始点与参数集合 | 5 个分类数据集、2 个回归数据集 | 分类准确率提升 **2.3×**（相对最低基线），回归决定系数从负提升为正；性能可与经典模型持平。 |

**趋势**：量子变分电路的 **自动化搜索**（而非手工调参）正成为提升量子机器学习实用性的关键；MUSE 展示了在真实数据集上的 **可比经典** 表现，为后续硬件实现奠定基础。

---

## 4️⃣ 贝叶斯树模型与结构学习  

| # | 论文 | 方法 | 目标 | 亮点 |
|---|------|------|------|------|
| 4 | **RJHMC‑Tree for Exploration of the Bayesian Decision Tree Posterior** | **Hamiltonian Monte Carlo (HMC)** 结合全局几何更新 | 提高 **贝叶斯决策树** 的采样效率 | 与传统 MCMC 相比，在预测准确度、接受率、树复杂度上都有优势。 |
| 22 | **Divide‑and‑Conquer Strategy for Large‑Scale Dynamic Bayesian Network Structure Learning** | 复用 **静态 BN** 的分治策略，针对 **2‑TBN**（两时段 DBN） | 在上千变量的 DBN 上学习结构 | 减少 93.65% 运行时间，准确率提升 74‑111%（两个指标）。 |
| 29 | **Correlation and Unintended Biases on Univariate and Multivariate Decision Trees** | 对比 **轴平行（univariate）** 与 **斜面（multivariate）** 切分 | 调研基准数据集的 **特征相关性** 对两类 DT 的影响 | 发现现有基准偏向于 **univariate DT**，因预处理去相关导致多变量树优势被掩盖。 |

**共性趋势**  
- **更高效的采样/搜索**（HMC、分治）正被用于克服贝叶斯树模型的 **高维、巨大后验空间**。  
- 对 **数据特性（特征相关）** 的深入分析揭示了 **评估基准的偏差**，提醒研究者在设计新数据集时需考虑此类因素。

---

## 5️⃣ 模型压缩、稀疏化与高效推理  

| # | 论文 | 方法 | 场景 | 主要结果 |
|---|------|------|------|-----------|
| 5 | **PLUM: Improving Inference Efficiency By Leveraging Repetition‑Sparsity Trade‑Off** | 统一 **量化 + 稀疏化** 的协同设计，利用张量重复性 | ResNet‑ImageNet 推理 | 在硬件上实现 **26% 加速、能效提升 2×、稀疏度 2.8×**，Top‑1 66.2%（接近全精度）。 |
| 12 | **An End‑to‑End Network Pruning Pipeline with Sparsity Enforcement** | **非标准初始化 → 预剪枝训练 → 后剪枝优化** 的三段式全流程 | 多种网络结构、不同剪枝技术组合 | 在多种基准上显著超越现有 SOTA 稀疏化方法。 |
| 14 | **AGD: an Auto‑switchable Optimizer using Stepwise Gradient Difference for Preconditioning Matrix** | 使用 **相邻梯度差** 构造对角预条件矩阵，配合 **自动在 SGD 与自适应优化器间切换** | NLP、CV、推荐系统 | 在 13 个公开数据集上表现优于 SOTA（Adam、AdaGrad 等），并提供切换机制的可解释性分析。 |
| 13 | **On Tuning Neural ODE for Stability, Consistency and Faster Convergence** | 将 **Nesterov‑accelerated Gradient (NAG)** 作为 ODE‑solver，满足 **CCS（稳定‑一致‑收敛）** 条件 | 分类、密度估计、时间序列三类任务 | 训练更快、精度相当或更好，验证了 ODE‑solver 对 Neural‑ODE 性能的关键影响。 |
| 45 | **Rethinking Adversarial Training with Neural Tangent Kernel** | 用 **NTK** 解析 AT 过程；提出 **归一化、无偏估计** 与 **频谱分析** | 对抗训练的收敛与灾难性过拟合 | 通过 NTK 动态改进训练时间与防止过拟合，首次将 NTK 用于提升 AT。 |

**趋势概括**  
- **硬件‑感知的协同设计**（PLUM）正成为提升边缘推理的主流思路。  
- **全流程稀疏化**（An End‑to‑End Pruning Pipeline）展示了从 **初始化到后训练** 的端到端优化价值。  
- **自适应预条件矩阵**（AGD）与 **加速 ODE‑solver**（NAG）等 **优化器创新** 直接提升训练速度、收敛性，并对 **泛化** 产生积极影响。  
- **理论工具（NTK）** 正被用于解析并改进 **安全相关** 的训练技术（对抗训练）。

---

## 6️⃣ 标注成本、模型排榜与数据生成  

| # | 论文 | 方法 | 评价指标 | 结果 |
|---|------|------|----------|------|
| 9 | **How Many Validation Labels Do You Need? Exploring the Design Space of Label‑Efficient Model Ranking** | **LEMR** 框架 + **MoraBench** 基准；利用不确定性采样、模型委员会等技术 | 23 个 NLP 任务的模型排序准确率、标注成本 | 在弱监督、半监督、Prompt 选择等场景显著降低标注需求，验证了 **抽样策略** 与 **集成** 的关键性。 |
| 34 | **Optimal Data Generation in Multi‑Dimensional Parameter Spaces, using Bayesian Optimization** | 通过 **Gaussian Process Regression** 预测不确定度，再用 **贝叶斯优化** 选取最具信息量的数据点 | 多维仿真任务的模型训练性能 | 使用约 **1/5‑1/10** 的数据点即可达到或超越传统采样方法的精度。 |
| 41 | **Hot PATE: Private Aggregation of Distributions for Diverse Task** | 为 **生成式任务** 设计的 **diversity‑preserving** PATE 采样器，保持 **输出多样性** 的同时不牺
