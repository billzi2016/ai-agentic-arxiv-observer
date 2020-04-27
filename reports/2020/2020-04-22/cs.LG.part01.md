# 2020-04-22 · cs.LG · Part 1/1

> 论文数：29 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2020‑04‑22 **cs.LG** 当日研究动态报告  

本文基于 arXiv 当天 29 篇论文的标题与摘要，系统梳理 **机器学习（Learning）** 方向的最新研究热点、代表性工作、创新方法以及值得关注的趋势。所有专有名词、模型、数据集均保留原英文写法，力求信息完整且不作任何超出摘要的推断。

---

## 一、热点方向概览  

| 序号 | 关键主题 | 涉及论文（标题） |
|------|----------|-------------------|
| 1 | **联邦学习（Federated Learning）与公平/隐私** | “Hierarchically Fair Federated Learning”、 “A Framework for Evaluating Gradient Leakage Attacks in Federated Learning” |
| 2 | **强化学习（Reinforcement / RL）及行为模仿** | “Policy Gradient from Demonstration and Curiosity”、 “Sequential Anomaly Detection using Inverse Reinforcement Learning”、 “AutoEG: Automated Experience Grafting for Off‑Policy Deep Reinforcement Learning”、 “Mean‑Variance Policy Iteration for Risk‑Averse Reinforcement Learning”、 “Chip Placement with Deep Reinforcement Learning” |
| 3 | **生成模型的鲁棒性与训练稳定性** | “Stabilizing Training of Generative Adversarial Nets via Langevin Stein Variational Gradient Descent”、 “Provably robust deep generative models”、 “CodNN – Robust Neural Networks From Coded Classification” |
| 4 | **模型压缩与量化（Quantization）** | “Up or Down? Adaptive Rounding for Post‑Training Quantization”、 “QUANOS – Adversarial Noise Sensitivity Driven Hybrid Quantization of Neural Networks”、 “Quantifying With Only Positive Training Data” 中的量化模型复用 |
| 5 | **域适应与风险分解** | “Representation Bayesian Risk Decompositions and Multi‑Source Domain Adaptation” |
| 6 | **统计学习与理论分析** | “Practical calibration of the temperature parameter in Gibbs posteriors”、 “A New Metric for Lumpy and Intermittent Demand Forecasts”、 “A Neural Scaling Law from the Dimension of the Data Manifold”、 “Bayesian nonparametric modeling for predicting dynamic dependencies in multiple object tracking” |
| 7 | **可解释性、评估与安全** | “Assessing the Reliability of Visual Explanations of Deep Models with Adversarial Perturbations”、 “How to compare adversarial robustness of classifiers from a global perspective”、 “A Framework for Evaluating Gradient Leakage Attacks in Federated Learning”（隐私泄漏评估） |
| 8 | **垂直应用（Citation Parsing、时序分类、网页内容抽取等）** | “Synthetic vs. Real Reference Strings for Citation Parsing…”、 “Applications of shapelet transform to time series classification of earthquake, wind and wave data”、 “Boilerplate Removal using a Neural Sequence Labeling Model” |
| 9 | **贝叶斯/不确定性量化** | “Deeply Uncertain: Comparing Methods of Uncertainty Quantification in Deep Learning Algorithms”、 “Bayesian Optimization with Output‑Weighted Optimal Sampling” |

上述主题相互交叉（例如量化与鲁棒性的结合、RL 与安全评估），体现了 *“算法创新 ↔ 系统安全 ↔ 真实任务落地”* 的整体趋势。

---

## 二、代表性工作细分与核心贡献  

### 1. 联邦学习（Federated Learning）  

#### 1.1 Hierarchically Fair Federated Learning  
- **核心问题**：在竞争的多方（agents）之间，如何依据各方实际贡献提供公平奖励，防止自私行为导致联邦学习崩溃。  
- **方法**：提出 **Hierarchically Fair Federated Learning (HFFL)** 框架，奖励比例基于**预先协商的贡献水平**；进一步扩展为 **HFFL+**，支持 **heterogeneous models**（即各方可以使用不同网络结构）。  
- **实验**：在多个公开数据集上验证，理论分析与实证均表明框架能够维持公平性并提升参与意愿。  

#### 1.2 A Framework for Evaluating Gradient Leakage Attacks in Federated Learning  
- **核心问题**：即使只上传梯度或权重更新，联邦学习仍可能被攻击者逆向重建本地训练数据。  
- **方法**：构建 **系统化评估框架**，从 **formal analysis**、**hyper‑parameter 影响**（如学习率、批量大小）以及 **梯度压缩比例** 三个维度量化攻击成功率与成本。  
- **实验**：对多种攻击形式（基于梯度、基于权重）以及多种压缩策略进行实验，并给出 **初步的防御策略**（如噪声注入、梯度裁剪）。  
- **意义**：提供了评估联邦学习隐私泄露的统一基准，对后续防御研究具有指导价值。

### 2. 强化学习与行为模仿  

| 论文 | 任务场景 | 方法亮点 | 实验对象 |
|------|----------|----------|-----------|
| **Policy Gradient from Demonstration and Curiosity** | 稀疏奖励环境；仅一条专家示例轨迹 | 在 **policy gradient** 中加入两项激励：① **Jensen‑Shannon divergence** 衡量当前策略与专家的差距；② **环境不确定性**（curiosity） | 多种模拟任务，显著提升探索效率并保持高回报 |
| **Sequential Anomaly Detection using Inverse Reinforcement Learning** | 连续监控数据中的异常（可能是有意的攻击） | 使用 **Inverse Reinforcement Learning (IRL)** 逆向推断正常行为的 **reward function**；采用 **贝叶斯 IRL** 捕获异常置信度 | 公共真实序列数据集，证明在捕捉 Goal‑oriented 异常方面有效 |
| **AutoEG: Automated Experience Grafting for Off‑Policy Deep Reinforcement Learning** | 机器人控制任务，经验质量参差不齐 | **Experience Grafting (EG)**：从少量高质量轨迹中切片重新拼接生成大量合成轨迹； **AutoEG** 自动学习何时使用 grafting | 6 种机器人控制环境，学习速度提升 ≥30%（对比 DDPG） |
| **Mean‑Variance Policy Iteration for Risk‑Averse Reinforcement Learning** | 风险规避的连续控制（Mujoco） | 将 **Mean‑Variance** 目标嵌入 **augmented MDP**，支持 **任意 policy‑evaluation** 与 **risk‑neutral 控制** 组件；实现 **Risk‑averse TD3**（确定性策略 + off‑policy） | Mujoco 机器人任务，在风险感知指标上优于 vanilla TD3 与已有风险规避方法 |
| **Chip Placement with Deep Reinforcement Learning** | 电子芯片布局（PPA 优化） | 将布局视为 **RL** 任务；利用 **supervised placement‑quality predictor** 生成 **特征嵌入**，实现 **迁移学习**（对未见 netlist 仍能快速收敛） | 真实加速器 netlist，6 小时可产生 **superhuman** 或 **可比** 布局，显著缩短传统数周的手工设计周期 |

**共性**：均围绕 **稀疏/高风险信号** 、**少量专家数据** 或 **经验质量不均** 提出 **利用额外结构信息（奖励函数、示范、风险度量）** 来提升学习效率或安全性。  

**差异**：  
- **Policy Gradient + Curiosity** 强调 **奖励函数重构 + 探索激励**；  
- **IRL 异常检测** 把异常检测转化为 **逆向奖励学习**，并加入 **贝叶斯置信度**；  
- **AutoEG** 侧重 **数据层面的增强**（经验拼接），而非策略层面的正则化；  
- **MVPI** 将 **风险度量（均值‑方差）** 嵌入 **MDP**，实现 **风险规避的 off‑policy** 学习；  
- **Chip Placement** 将 **RL 与监督特征学习** 结合，解决 **跨任务迁移** 的实际工业需求。

### 3. 生成模型的鲁棒性与训练稳定性  

| 论文 | 目标 | 创新点 | 关键实验 |
|------|------|--------|----------|
| **Stabilizing Training of Generative Adversarial Nets via Langevin Stein Variational Gradient Descent** (LSVGD) | 解决 GAN 训练不稳定、模式崩溃 | 将 **SVGD** 与 **Langevin 动力学** 结合，引入 **噪声扰动** 使粒子（生成器参数）模拟目标分布；理论证明噪声方差合适时收敛到 **目标分布**。 | 在 **CIFAR‑10、Tiny‑ImageNet、CelebA** 上显著提升多种 GAN（不同 loss） 的性能与稳定性 |
| **Provably robust deep generative models** | 为 **VAE** 设计可证鲁棒性（对抗扰动） | 先给出 **鲁棒下界**（certified lower bound）于 **变分下界**，随后在训练中 **优化该下界**，得到 **鲁棒 VAE**。 | 在简单合成任务上验证，可显著提升对抗扰动下的 likelihood 稳定性 |
| **CodNN – Robust Neural Networks From Coded Classification** | 通过 **误差纠正码** 硬件层面提升 DNN 抗噪声能力 | 将 **二进制数据或内部层** 编码为 **线性/奇偶校验码**；对噪声模型进行 **理论分析**并给出 **鲁棒性保证**（无需更改训练流程） | 主要针对 **二值网络** 与 **parity code**，给出 **数学保证** 而非仅经验验证 |

**共性**：均从 **理论层面** 给出 **鲁棒或稳定性保证**（噪声分布、对抗扰动、编码错误），并在 **常用视觉数据集** 上做实证。  

**差异**：  
- **LSVGD** 面向 **GAN**，通过 **粒子变分推断** 引入噪声；  
- **Provably robust VAE** 则是 **变分下界** 的鲁棒化；  
- **CodNN** 采用 **硬件层面的错误纠正码**，不改变训练过程，适合 **二值网络** 与 **嵌入式实现**。

### 4. 模型压缩与量化  

| 论文 | 目标 | 方法 | 关键结果 |
|------|------|------|----------|
| **Up or Down? Adaptive Rounding for Post‑Training Quantization** (AdaRound) | 在 **不进行微调** 的情况下提升量化精度 | 将 **权重四舍五入** 视为 **二次无约束二进制优化**，利用 **Taylor 展开** 近似任务损失；对每层局部损失进行 **软松弛优化**，得到 **AdaRound** | 对 **ResNet‑18/ResNet‑50** 进行 4‑bit量化，精度下降 ≤1%，显著超越 nearest‑round 方法 |
| **QUANOS – Adversarial Noise Sensitivity Driven Hybrid Quantization** | 同时兼顾 **能耗**、**对抗鲁棒** 与 **精度** | 首先提出 **Adversarial Noise Sensitivity (ANS)** 度量每层对对抗噪声的敏感度；依据 ANS 进行 **层级混合量化**（不同位宽），不依赖预训练模型；配合 **MAC** 硬件的 **data gating** 与 **sub‑word 并行** | 在 **CIFAR‑10/100** 上实现 **3‑4%** 对抗鲁棒提升、>5×压缩、>2×能耗下降，且保持等精度 |
| **Quantifying With Only Positive Training Data**（间接关联） | 通过 **Positive‑only** 数据实现 **量化模型复用** | 提出 **Passive Aggressive Threshold (PAT)** 与改进的 **Exhaustive TIcE (ExTIcE)**，可在仅有正例的情况下进行 **One‑class Quantification**；量化模型可 **复用** 于不同样本 | 在负例与正例高度相似的场景下，ExTIcE 的量化误差低于 PAT 与其他 PUL 方法 |

**共性**：围绕 **后训练量化**（不需要全量微调）以及 **对抗鲁棒性** 进行 **层级感知** 的位宽分配。  

**差异**：  
- **AdaRound** 通过 **优化任务损失的近似二进制问题** 提升量化精度；  
- **QUANOS** 则依据 **对抗噪声敏感度** 决定位宽，兼顾 **能耗** 与 **鲁棒性**；  
- **PAT/ExTIcE** 关注 **单类计数（quantification）**，展示量化模型的 **可复用性**（跨样本）。

### 5. 域适应与风险分解  

#### Representation Bayesian Risk Decompositions and Multi‑Source Domain Adaptation  
- **研究空白**：已有的 **domain‑invariant representation** 理论解释分散，缺乏统一视角。  
- **贡献**：对 **单源** 与 **多源** 域适应给出 **精确风险分解**（等式），将目标风险拆解为三项：  
  1. **源风险**；  
  2. **表示条件标签散度**（representation conditional label divergence）；  
  3. **表示协变量偏移**（representation covariate shift）。  
- **洞察**：从分解可看出 **DANN** 仅正则化第 (3) 项，忽视 (2)； **IRM** 关注 (2) 而未考虑 (3)。  
- **实验**：在若干标准数据集上验证，说明两者的局限性与分解的解释力。

### 6. 统计学习与理论  

| 论文 | 主要理论/指标 | 实验验证 |
|------|----------------|----------|
| **Practical calibration of the temperature parameter in Gibbs posteriors** | 为 **PAC‑Bayesian / Gibbs** 后验的 **温度参数 α** 提供 **样本划分** 与 **自助法** 两种快速校准方案；比较 **SafeBayes** 与标准 Bayes；验证在 **模型错配** 与 **大规模变分近似** 场景下
