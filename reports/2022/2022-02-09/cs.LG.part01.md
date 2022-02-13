# 2022-02-09 · cs.LG · Part 1/1

> 论文数：53 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑02‑09 cs.LG 当日研究动态报告  

（共 53 篇论文，全文基于摘要原文，未增添未经声明的信息）  

---

## 1. 当日热点方向概览  

| 方向 | 论文数量（约） | 关键关键词 |
|------|----------------|------------|
| **鲁棒/不平衡学习** | 2 | 故障诊断、WGAN、CLSTM‑ELM、噪声、类不平衡 |
| **主动/在线学习 & 核心集 / 带宽反馈** | 5 | 核心集、uncertainty‑scaled distance、Bandit Online Clustering、Optimal Clustering with Bandit Feedback、Mixing‑time‑oblivious SGD |
| **多模态 / 知识驱动医学诊断** | 2 | 多模态融合、规则权重、解释性 |
| **联邦学习（垂直）** | 1 | 垂直 Federated Learning、隐私、通信开销 |
| **强化学习（离线、稀疏、目标条件、情境）** | 6 | 目标条件监督学习、离线 RL、稀疏奖励、演示指导、情境 RL、策略学习 |
| **模型鲁棒性 & 对抗性** | 2 | ReLU 深层网络的隐式偏置、梯度下降的非鲁棒性 |
| **不确定性校准 & 可信预测** | 4 | MBCT、Prediction Sensitivity、概念发现、解释型光谱预测 |
| **公平性、战略分类** | 3 | 战略分类、DyadicOT（最优传输公平）、多校准/均衡 |
| **模型压缩 / Tiny‑AI** | 1 | TinyM²Net、混合精度、跨模态 |
| **图神经网络 / 拓扑视角** | 1 | Neural Sheaf Diffusion、异质/同质图 |
| **贝叶斯神经网络 & 架构搜索** | 1 | BNN‑NAS、在分布外的鲁棒性 |
| **符号回归 & 语法导向** | 1 | RBG2‑SR（基于强化学习的文法约束） |
| **理论突破（收敛、学习率、无免费午餐、Leverage‑Score 采样等）** | 7 | 几乎必然收敛率、学习率调度、No‑Free‑Lunch、张量乘积采样、Optimal Transport、Buckingham π、非线性谱降维 |
| **其他应用驱动（包装箱聚类、交通事故聚类、血液兴奋剂检测、储备计算等）** | 4 | 决策树包装箱、AP 交通事故、血液兴奋剂、Reservoir Computing |

> **整体趋势**：2022‑02‑09 的 cs.LG 版块呈现出“从算法理论走向系统落地”的两极化格局。一方面，收敛速率、学习率调度、信息论下界等基础理论继续深化；另一方面，围绕**不平衡/噪声数据、主动学习、跨模态医学诊断、隐私联邦学习、Tiny‑AI** 的系统级解决方案快速涌现。强化学习从“离线‑目标条件”向“稀疏‑演示引导”转变，显示出对真实工业/医疗场景的适配需求。

---

## 2. 代表性工作及核心贡献  

### 2.1 鲁棒/不平衡学习  
- **[1] Fault Detection and Diagnosis with Imbalanced and Noisy Data**  
  - 提出 **GAN‑CLSTM‑ELM** 三层混合框架：① 采用 Fourier 与小波变换提取故障特征；② 用 **Wasserstein GAN (WGAN)** 合成少数类样本；③ 设计 **Convolutional LSTM + Weighted Extreme Learning Machine (WELM)** 组合分类器。  
  - 在不同不平衡程度与噪声水平下的实验表明，GAN‑CLSTM‑ELM 超越所有现有 FDD 基准。  
  - 贡献在于把 **生成式样本增强 + 时序卷积‑LSTM** 与 **加权 ELM** 融合，针对工业转子机械的噪声与类不平衡双重难题提供端到端方案。  

### 2.2 主动/在线学习 & 核心集  
- **[2] Improving greedy core‑set configurations for active learning with uncertainty‑scaled distances**  
  - 在核心集（core‑set）选取时，引入 **uncertainty scaling**：把模型预测不确定性作为距离的放大因子，促使采样倾向低置信区间样本。  
  - 在 CIFAR‑10/100、SVHN 上实验显示，尤其在 **大批量采样** 场景下，样本效率显著提升。  
  - 理论上证明该修改等价于 **二次收敛加速**（probabilistic quadratic speed‑up）。  

- **[5] Optimal Clustering with Bandit Feedback**  
  - 设定 **online clustering + bandit feedback**：每拉一次臂得到该臂所属分组的观测，目标是以最少拉臂次数发现真实分区（误差 ≤ δ）。  
  - 给出 **信息论下界** 与 **Bandit Online Clustering (BOC)** 算法：通过 **自适应顺序检测** 的新停机准则，避免在子程序中求解 NP‑hard 加权聚类。  
  - 实验在合成与真实数据集（病毒变体聚类、在线市场细分）上匹配下界，显著优于非自适应基线。  

- **[20] Adapting to Mixing Time in Stochastic Optimization with Markovian Data**  
  - 针对 **马尔可夫链产生的数据**，传统方法需要已知混合时间 τ。该工作提出 **混合时间不可知的 SGD 变体**，结合 **多层蒙特卡罗 (MLMC) 梯度估计** 与 **自适应学习率**，在凸问题上实现 **最优渐近收敛率**。  
  - 同时可推广至（i）非凸求 stationary point，（ii）TD 学习，以 **更好依赖 τ** 的方式提升效率。  

- **[46] New Projection‑free Algorithms for Online Convex Optimization with Adaptive Regret Guarantees**  
  - 传统投影式 OCO 受限于投影耗时，本文基于 **Online Gradient Descent + infeasible projection**，利用 **线性优化 oracle (LOO)** 或 **分离 oracle** 实现 **投影‑free**。  
  - 首次得到 **自适应 regret**（对任意子区间均有效），在全信息与 bandit 设置下分别获得 **O(T^{3/4})** 与 **O(T^{3/4})**（LOO）/ **O(√T)**（分离 oracle） 的上界。  

### 2.3 多模态 / 知识驱动医学诊断  
- **[3] MMLN: Leveraging Domain Knowledge for Multimodal Diagnosis**  
  - 将 **权威临床指南** 编码为诊断规则，并用 **电子病历 (EMR) 文本** 学习规则权重；随后与 **胸片 (CXR) 图像** 融合，预测肺部疾病的边缘概率。  
  - 在真实医院数据上，较现有多模态基线 **提升准确率并显著提升可解释性**（规则可直接映射至医学解释）。  

- **[8] TinyM²Net: A Flexible System Algorithm Co‑designed Multimodal Learning Framework for Tiny Devices**  
  - 针对 **资源受限的 Tiny 设备**，共设计 **网络结构压缩 + 混合 8‑bit/4‑bit 量化**。  
  - 两个案例（COVID‑19 音频诊断、战场多模态目标检测）显示，压缩后模型 **仍能超越单模态基线**（COVID‑19 提升 14.5%，战场提升 3.9%）。  
  - 通过在 **Raspberry Pi 4** 实测，验证了在算力极限设备上运行多模态学习的可行性。  

### 2.4 垂直联邦学习（VFL）  
- **[9] Vertical Federated Learning: Challenges, Methodologies and Experiments**  
  - 系统性梳理 **Vertical FL** 与传统水平 FL 的根本区别：数据属性在不同客户端垂直分割，模型通过 **子模型切分** 进行联合训练。  
  - 把挑战归纳为 **安全/隐私、计算/通信开销、模型结构破坏、系统异构** 四大类，并针对每类提出 **安全协议、压缩通信、结构自适应分割、异构容错** 的解决方案。  
  - 在真实数据集上进行大规模实验，验证所提方法在 **准确率、通信/算力开销、隐私泄漏** 三方面的改进。  

### 2.5 强化学习（离线、稀疏、目标条件、情境）  

| 论文 | 关键创新 |
|------|----------|
| **[21] Rethinking Goal‑conditioned Supervised Learning and Its Connection to Offline RL** | 将 **Goal‑Conditioned Supervised Learning (GCSL)** 的目标函数提升为 **Weighted GCSL (WGCSL)**，引入 **discounted、优势、最佳优势三重权重**，在离线目标条件 RL 中实现 **单调改进**。实验覆盖 7 种点/机器人任务，显著优于原 GCSL 与最新离线 RL 方法。 |
| **[36] Reinforcement Learning with Sparse Rewards using Guidance from Offline Demonstration** | 提出 **LOGO**（Learning Online with Guidance Offline）算法：在稀疏奖励情境下，利用 **子最优离线演示** 进行 **policy guidance**（非模仿），并在每轮更新中加入 **policy improvement** 步骤。理论上给出 **性能提升下界**，并在 **移动机器人轨迹跟踪** 与多个基准中取得领先。 |
| **[11] Scenario‑Assisted Deep Reinforcement Learning**（work‑in‑progress） | 将 **情境建模 (scenario‑based modeling)** 融入 **奖励计算**，让工程师可直接在奖励层面注入约束。案例：**互联网拥塞控制**，验证了场景约束提升策略合规性的潜力。 |
| **[24] Contextualize Me – The Case for Context in Reinforcement Learning** | 定义 **Contextual RL (cRL)** 框架，提供 **CARL** 基准库（在常见 RL 环境上加入上下文扩展），展示即使是最简单的任务，在加入上下文后也会显著提升 **泛化难度**。强调 **上下文信息是实现零样本泛化的关键**。 |
| **[38] Offline Reinforcement Learning with Realizability and Single‑policy Concentrability** | 通过 **原始对偶 (primal‑dual)** 形式建模，使用 **密度比函数** 估计访问分布；只需 **realizability** 与 **single‑policy concentrability** 两个弱假设，即可获得 **多项式样本复杂度** 的离线 RL 理论保证。 |
| **[45] Transfer Q‑learning** | 在 **时变有限‑horizon MDP** 中引入 **跨任务、跨阶段的再目标 (re‑targeting)** 步骤，实现 **离线‑to‑online** 的 **Q‑函数加速收敛** 与 **低 regret**，理论与实验证明在医疗/商业动态决策场景中的有效性。 |

### 2.6 模型鲁棒性 & 对抗性  

- **[12] Gradient Methods Provably Converge to Non‑Robust Networks**  
  - 对 **两层 ReLU 网络** 进行 **梯度流 (gradient flow)** 分析，证明在自然的 **最大间隔 (max‑margin)** 隐式偏置下，收敛的网络必然 **非鲁棒**（对 $\ell_2$ 小扰动易受攻击），即使存在鲁棒解。  

- **[13] MBCT: Tree‑Based Feature‑Aware Binning for Individual Uncertainty Calibration**  
  - 给出 **基于特征意识的多树分箱 (Multiple Boosting Calibration Trees, MBCT)**，在每个树节点使用 **线性函数** 完成 **个体化校准**，并通过 **多视图校准损失** 优化。实验表明在 **校准误差** 与 **顺序准确性** 上均领先现有 **分箱/标度** 方法。  

### 2.7 公平性、战略分类  

- **[14] Generalized Strategic Classification and the Case of Aligned Incentives**  
  - 将传统 “用户只想得到正向预测” 的 **Strategic Classification** 进行 **广义化**，加入 **用户利益与系统利益对齐** 子类。提出 **新型 max‑margin 框架**，在理论上证明能在 **任意行为策略** 下实现 **单调改进**。实验验证该框架在多种真实数据上优于标准 max‑margin。  

- **[29] Obtaining Dyadic Fairness by Optimal Transport**  
  - 针对 **图链接预测** 中的 **二元公平 (dyadic fairness)**，提出 **DyadicOT**：将公平性视为 **条件分布对齐**，利用 **最优传输** 求解。实验在两大图基准上显示出 **显著更好的公平度**，且保持预测性能。  

- **[31] An Exploration of Multicalibration Uniform Convergence Bounds**  
  - 从 **ERM** 的样本复杂度出发，重新参数化得到 **多校准 (multicalibration) 误差的统一收敛界**，揭示 **模型结构** 与 **数据分布** 对多校准收敛的影响，并通过实验证实理论预测。  

### 2.8 模型压缩与 Tiny‑AI  

- **[8] TinyM²Net**（已在 2.3 中概述）  

- **[49] Coarsening the Granularity: Towards Structurally Sparse Lottery Tickets**  
  - 在 **Lottery Ticket Hypothesis** 框架中引入 **结构化稀疏**（通道/组），通过 **IMP 后的后处理**（重新填充重要通道、重新分
