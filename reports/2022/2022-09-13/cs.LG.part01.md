# 2022-09-13 · cs.LG · Part 1/1

> 论文数：34 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑09‑13 cs.LG 每日研究动态报告  
（共 34 篇论文）

---

## 一、当日热点研究方向概览  

| 方向 | 关键论文（代表） | 研究动机与应用场景 |
|------|------------------|-------------------|
| **强化学习 / 元强化学习在工业与组合优化中的跨域迁移** | 1️⃣ *Skip Training for Multi‑Agent RL Controller for Industrial Wave Energy Converters*、15️⃣ *A new Reinforcement Learning framework to discover natural flavor molecules*、21️⃣ *Learning to Solve Multiple‑TSP with Time Window and Rejections via Deep Reinforcement Learning*、22️⃣ *Meta‑Gradients in Non‑Stationary Environments* | 将 RL 从游戏、机器人扩展到波能发电、食品风味设计、车辆路径调度以及随环境漂移的长期学习。 |
| **生成模型与分子/药物/生物序列设计** | 8️⃣ *MDM: Molecular Diffusion Model for 3D Molecule Generation*、23️⃣ *Normalizing Flows for Interventional Density Estimation*、27️⃣ *Designing Biological Sequences via Meta‑Reinforcement Learning and Bayesian Optimization*、28️⃣ *MLT‑LE: predicting drug‑target binding affinity with multi‑task residual neural networks* | 通过扩散、流模型或元学习在高维化学空间快速迭代，目标是 **de novo** 3 D 分子、精准药物亲和力预测以及功能性蛋白序列。 |
| **联邦学习的安全、能效与可重复性** | 9️⃣ *Concealing Sensitive Samples against Gradient Leakage in Federated Learning*、20️⃣ *Investigating the Predictive Reproducibility of Federated Graph Neural Networks using Medical Datasets*、24️⃣ *Scheduling Algorithms for Federated Learning with Minimal Energy Consumption* | 解决 **梯度泄漏**、**模型可复现性** 与 **能源成本** 三大瓶颈，尤其在医疗、边缘计算环境下。 |
| **对抗鲁棒性与可解释性** | 4️⃣ *Class‑Level Logit Perturbation*、10️⃣ *Rényi Divergence Deep Mutual Learning*、14️⃣ *Adversarial Coreset Selection for Efficient Robust Training*、17️⃣ *Adversarial Inter‑Group Link Injection Degrades the Fairness of Graph Neural Networks*、5️⃣ *Concept‑Based Explanations for Tabular Data* | 从 **logit 层扰动**、**Rényi 散度**、**核心集** 到 **图结构公平攻击**，探讨提升模型 **安全** 与 **可解释** 的新算法。 |
| **大模型训练与推理的系统/硬件层面优化** | 19️⃣ *An Analysis of Collocation on GPUs for Deep Learning Training*、32️⃣ *Revisiting Neural Scaling Laws in Language and Vision* | 关注 **GPU 分区（MIG）**、**多进程服务（MPS）** 对训练吞吐的提升以及 **规模律** 的更可靠估计方法。 |
| **自监督学习理论化与新范式** | 2️⃣ *Unsupervised representation learning with recognition‑parametrised probabilistic models*、25️⃣ *Improving Self‑Supervised Learning by Characterizing Idealized Representations*、29️⃣ *Optimization without Backpropagation* | 通过 **RPM**、**理想化表征条件**、**前向梯度** 等手段，探索 **SSL** 的概率解释和计算图以外的优化路径。 |
| **社会媒体/情境感知** | 33️⃣ *Socially Enhanced Situation Awareness from Microblogs using Artificial Intelligence: A Survey*、3️⃣ *CovidMis20: COVID‑19 Misinformation Detection System on Twitter Tweets using Deep Learning Models* | 处理 **大规模社交文本** 的谣言检测与情境感知，提供跨领域的 **AI‑Driven SA** 框架。 |

> **总体趋势**：本日论文集中，**跨域迁移学习**、**安全/公平对抗防御** 以及 **生成模型在化学/生物** 的落地应用最为集中，显示机器学习正从单一任务向 **多模态、多目标、系统化** 方向快速演进。

---

## 二、代表性工作细分（每篇核心贡献、方法与实验）

### 1. 强化学习与元学习
| 编号 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **1** | **Skip Training**（跳步训练）让 **MARL** 在**波能转换器**上突破传统弹簧‑阻尼控制的上限。 | - 使用 **Asynchronous Advantage Actor‑Critic (A3C)**<br>- **STHTI**：先对每个 agent 进行基于传统控制器的单独预训练，再逐步或一次性联合训练；<br>- 通过跳步（skip）在训练过程中跳过收敛瓶颈。 | 在真实波能平台仿真中实现 **两位数** 能效提升。 |
| **15** | 用 **Scientific Machine Learning** 框架自动生成 **天然风味分子**。 | - 将 **RL 环境** 建模为化学合成可达空间；<br>- 采用 **合成可达性、原子数、自然相似度** 作为奖励；<br>- 采用 **模型‑自由 RL** 在离线数据上进行策略搜索。 | 生成的分子在 **synthetic accessibility** 和 **自然相似度** 双指标上均优于基线。 |
| **21** | **Manager‑Worker** 双层 DRL 解决 **多车 TSP 带时间窗与拒单**（mTSP‑TWR）。 | - **Manager** 用 **Graph Isomorphism Network (GIN)** 为每辆车划分子任务；<br>- **Worker** 通过 **序列模型** 最小化路径长度 + 拒单率，最大化的子任务成本回传给 Manager；<br>- 支持 **未见更大实例** 的迁移。 | 在公开 TSP 变体基准上，比传统启发式和单级 DRL 提升 **10%‑15%** 解质量，计算时间下降 30%。 |
| **22** | 系统性研究 **Meta‑Gradients** 在 **非平稳 RL** 环境中的行为。 | - 将 **元参数** 设为 **上下文特征函数**（如奖励变化率、策略性能等）；<br>- 通过 **学习的元优化器** 自动产生随环境变化的调度；<br>- 证明仅有上下文信息时元梯度优势消失。 | 在 **非平稳 Atari** 环境与自定义金融交易任务中，加入上下文后累计奖励提升 **≈12%**。 |

### 2. 生成模型与化学/药物设计  
| 编号 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **8** | **MDM**：首个在 **3D 分子** 生成中显式建模 **原子间相互作用力** 的扩散模型。 | - **双等变编码器** 捕获不同强度的力场；<br>- 在 **Langevin 动力学** 采样步加入 **分布控制变量**，提升探索性和多样性；<br>- 直接在 **点云** 上操作，避免传统图‑to‑3D 转换的误差。 | 在 **QM9、MOSES** 等基准上，定量评估 **novelty、diversity、validity** 均超过前沿模型 10‑15%。 |
| **23** | **Interventional Normalizing Flows**：首次提供 **完整参数化** 的潜在结果 **密度估计**（而非均值）用于因果推断。 | - 两段流水线：**Nuisance Flow** 估计协变量分布；**Target Flow** 学习 **潜在结果密度**；<br>- 基于 **一次偏差校正** 的 **双稳健** 目标函数；<br>- 可处理 **高维混杂** 与 **大样本** 场景。 | 在合成和真实 **医疗干预** 数据上，KL 效率提升约 **0.2‑0.3**，且显式给出 **潜在分布**。 |
| **27** | **MetaRLBO**：将 **元强化学习** 与 **贝叶斯优化** 联合，解决 **生物序列** 大空间搜索。 | - 用 **自回归生成模型** 作为策略网络，经过 **元学习** 在多分布 MDP（不同实验子集）上快速适应；<br>- 生成的序列作为 **BO** 的候选点，提高样本利用率。 | 在 **蛋白酶抑制剂** 与 **DNA‑折叠能** 两个基准上，收敛次数比传统 **BO‑only** 方案减少约 **30%**。 |
| **28** | **MLT‑LE**：采用 **多任务残差网络** 同时预测 **多种药‑靶亲和力**。 | - 共享底层特征，任务特定的 **残差头** 进行细粒度预测；<br>- 通过 **任务间正则化** 抑制过拟合。 | 在 **BindingDB** 多任务实验中，平均 **R²** 提升 **6%**，且对稀疏任务有显著帮助。 |

### 3. 联邦学习：安全、能效、可重复性  
| 编号 | 核心贡献 | 方法亮点 | 实验结论 |
|------|----------|----------|----------|
| **9** | **Gradient Concealing**：利用 **隐蔽样本** 在梯度层面混淆敏感数据，防止 **模型逆向攻击**。 | - 隐蔽样本在 **梯度空间** 与真实样本高度相似，却在视觉上截然不同；<br>- 与 **DP‑SGD** 等防御相比，保持 **≥98%** 的全局模型精度。 | 在 **CIFAR‑10** 与 **医学影像** 联邦实验中，攻击成功率从 **≈70%** 降至 **<5%**。 |
| **20** | 首次系统评估 **联邦 GNN** 在 **医学影像/脑连通** 数据上的 **特征可复现性**。 | - 引入 **特征可重复性指标**（如 **Jaccard 相似度**）评估跨医院模型的 **生物标记物** 稳定性；<br>- 对比 **集中式** 与 **联邦** 训练。 | 联邦方案在 **准确率** 提升 **2‑3%** 的同时，关键特征 **Jaccard** 提升 **≈15%**，证明 **联邦学习** 能增强 **可重复性**。 |
| **24** | **Minimal Cost FL Schedule**：将 **任务分配** 建模为 **Multiple‑Choice Minimum‑Cost Maximal Knapsack Packing**，得到 **伪多项式** 最优调度。 | - 对每个 **设备** 给出 **单调递增** 成本函数；<br>- 提出 **四种** 近似算法（贪心、动态规划等）适用于不同成本形态。 | 在 **真实移动设备**模拟中，总能耗减少 **≈25%**，并显著降低 **CO₂ 当量** 排放。 |

### 4. 对抗鲁棒性与可解释/公平性  
| 编号 | 核心贡献 | 方法亮点 | 实验表现 |
|------|----------|----------|----------|
| **4** | **Class‑Level Logit Perturbation (LPL)**：系统化 **logit 层** 的正/负扰动，统一 **数据增强** 与 **损失修改** 的视角。 | - 通过 **学习式** 的 **logit 噪声生成器** 直接在 **logit** 上做 **正负扰动**；<br>- 兼容 **单标签** 与 **多标签** 分类。 | 在 **CIFAR‑100、ImageNet‑LT** 长尾数据上，Top‑1 提升 **1‑2%**，且无需额外特征网络。 |
