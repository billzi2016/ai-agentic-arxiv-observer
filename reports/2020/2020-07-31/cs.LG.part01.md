# 2020-07-31 · cs.LG · Part 1/1

> 论文数：28 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2020‑07‑31 cs.LG 每日研究动态报告  

**总览**  
本日共收录 28 篇 arXiv 论文，涵盖 **神经网络理论与优化、模型安全与鲁棒、轻量化/结构化剪枝、图与张量表示学习、自动化模型搜索以及若干具体应用**。以下按主题进行归纳，随后对每篇工作做简要但完整的核心贡献说明，最后给出值得关注的趋势与展望。报告全部使用中文，专有名词、模型/数据集名称保持原英文。

---  

## 1️⃣ 热点方向一：**神经网络理论、训练机制与优化器改进**  

| 论文 | 关键贡献 | 方法要点 | 实验/评估 |
|------|----------|----------|-----------|
| **[1] Finite Versus Infinite Neural Networks: an Empirical Study** | 大规模实证对比 **有限宽度网络** 与 **无限宽度（NNGP、NTK）** 的预测行为，给出一套 **“最佳实践”**（包括层级权重衰减、集成、正则化等），并实现 CIFAR‑10 上的 **kernel‑SOTA**。 | 1. 系统评测 kernel 方法 vs. 有限宽度 FC 与 CNN；<br>2. 发现 **NNGP kernel 通常优于 NT kernel**；<br>3. 提出 **层‑wise 权重衰减比例**；<br>4. 新的 **ensemble** 技术提升后验方差。 | 100+ 实验，覆盖不同网络结构、学习率、权重衰减、浮点精度等，均使用 CIFAR‑10、CIFAR‑100。 |
| **[10] The Kolmogorov‑Arnold representation theorem revisited** | 对 **Kolmogorov‑Arnold 定理** 进行 **平滑性保留改写**，证明可用 **ReLU 网络** 近似外层函数，解释为何 **深层**（而非两层）网络更自然地实现该表示。 | 1. 将外层函数的平滑传递至网络可学习的形式；<br>2. 给出对应 **ReLU** 近似构造。 | 主要理论推导，配合数值实验展示近似误差随层数递增的趋势。 |
| **[11] Towards Deep Robot Learning with Optimizer applicable to Non‑stationary Problems** | 提出 **d‑AmsGrad**：在 **AmsGrad** 的最大二阶矩估计上加入 **慢衰减**，使优化器能够适应 **非平稳**（噪声、异常）学习场景，特别是机器人在线采样。 | 对比 **Adam、AmsGrad、d‑AmsGrad**；在真实机器人任务（如抓取、导航）中评测。 | 在多个机器人基准上，d‑AmsGrad 在收敛速度和最终回报上均优于基线。 |
| **[21] On the Convergence of SGD with Biased Gradients** | 形式化 **带偏差的 SGD**（如 **top‑k** 梯度压缩、导数自由估计）的收敛性，对 **非凸** 与 **PL（Polyak‑Lojasiewicz）** 条件分别给出 **收敛率**，量化偏差幅度对最终精度的影响。 | 推导两类函数的 **误差界**；给出 **偏差容忍阈值**。 | 通过分布式学习和零阶优化的实验验证理论预测。 |
| **[25] Deep Reinforcement Learning using Cyclical Learning Rates** | 将 **循环学习率（Cyclical LR）** 引入 **深度强化学习（DRL）**；提出一种 **通用的循环 LR 生成函数**，在不做精细调参的情况下实现与手工调参相当或更好的表现。 | 在 **Atari、MuJoCo** 等 7 项基准上对比固定 LR、Cyclical LR。 | 平均提升 **2%–8%** 的最终得分，且训练时间略有下降。 |
| **[26] An Investigation on Deep Learning with Beta Stabilizer** | 将 **beta stabilizer**（原用于 Sigmoid 网络的学习率鲁棒化技术）扩展到 **ReLU‑DNN** 与 **LSTM**，证实其能够 **降低对初始学习率的敏感度**，但在 ReLU/LSTM 上提升幅度有限。 | 采用 **beta 参数** 调节梯度尺度；在 **MNIST、CIFAR‑10、TIMIT** 上做对比实验。 | 在 Sigmoid 网络上提升显著；在 ReLU/LSTM 上仅略有提升。 |
| **[19] Rethinking Default Values: a Low Cost and Efficient Strategy to Define Hyperparameters** | 基于 **少量优化过的默认值**（而非全局搜索），提出 **低成本的默认超参数生成策略**；在 30+ 数据集上实验表明新默认值的 **预测性能** 可媲美或超越传统调参。 | 用 **小规模网格搜索 + 简单规则** 提炼 5‑10 组 “新默认”。 | 与 **Optuna、Random Search** 比，时间成本下降 **90%**，精度下降不超过 **1%**。 |

**科普解读**  
- **无限宽网络**（如 NNGP、NTK）本质上等价于 **核方法**，但在实际有限宽度网络中仍有差距。论文[1] 通过系统实验发现，**卷积结构的有限网络** 在很多任务上仍然领先于对应的 kernel，同时给出 **层级权重衰减** 的经验法则，帮助实践者在有限算力下获得更好结果。  
- **Kolmogorov‑Arnold** 定理曾被用来解释为何 **两层** 神经网络足够表达任何函数。本文[10] 通过让外层函数保持平滑，证明 **更深的网络** 更容易实现理论上的分解，从而提供了从 **数学定理到深度学习** 的桥梁。  
- **d‑AmsGrad** 和 **Cyclical LR**、**beta stabilizer** 均属于 **训练技巧**：前者针对 **非平稳** 数据分布（机器人实时采样），后者则通过 **学习率周期性波动** 或 **梯度尺度调节** 降低调参成本。  
- **带偏差的 SGD** 解释了在 **通信受限的分布式学习**（如梯度压缩）中为何仍能收敛，提供了理论依据。  

---  

## 2️⃣ 热点方向二：**模型安全、对抗与后门检测**  

| 论文 | 关键贡献 | 方法要点 | 评估 |
|------|----------|----------|------|
| **[2] Practical Detection of Trojan Neural Networks: Data‑Limited and Data‑Free Cases** | 首次系统化 **仅凭模型权重**（无或极少数据）检测 **Trojan（后门）网络**；分别提出 **data‑limited** 与 **data‑free** 两种检测器。 | - **Data‑limited**：利用 **预测规避攻击** 与 **全样本通用攻击** 的相似性；<br>- **Data‑free**：利用 **隐藏层对随机噪声的异常响应**。 | 在 **CIFAR‑10、GTSRB、ImageNet** 上，检测准确率均超过 **95%**，且不依赖标记数据。 |
| **[6] TEAM: We Need More Powerful Adversarial Examples for DNNs** | 提出 **Taylor Expansion‑Based Adversarial Method (TEAM)**，通过 **二阶泰勒展开** 近似 DNN，在 **极小扰动** 下实现 **100%** 攻击成功率，且能突破 **防御蒸馏**。 | - 目标函数：最小化真实类置信度（无目标攻击）或最大化目标类置信度（有目标攻击）；<br>- 使用 **Lagrange 乘子** + **Gauss‑Newton** 求解。 | 与 **PGD、C&W** 对比，在多模型上扰动幅度更小且成功率更高。 |
| **[20] Towards Class‑Oriented Poisoning Attacks Against Neural Networks** | 将 **可用性（availability）攻击** 细化为 **每类（class‑oriented）中毒**：能够强制模型把 **victim 类** 错误分类，同时保持其它类的准确率。 | 基于 **梯度显式构造** 的特征操纵；在 **LeNet‑5、Vgg‑9、ResNet‑50** 上对 **MNIST、CIFAR‑10、ImageNet** 进行验证。 | 在 **victim→supplanter** 场景下，误分类率可达 **90%**，且非受影响类的总体准确率下降不到 **1%**。 |
| **[24] Noise‑Response Analysis of Deep Neural Networks Quantifies Robustness and Fingerprints Structural Malware** | 通过 **噪声滴定曲线（titration curve）** 对 DNN 进行 **噪声响应分析**，快速（秒级）检测 **后门（backdoor）**；发现后门模型对噪声极为敏感，能够定位 **触发模式** 与 **目标类**。 | 对每个输入添加不同强度的噪声，记录分类置信度变化；构造 **robustness fingerprint**。 | 在 **CIFAR‑10、ImageNet** 上，检测时间从 **小时** 降至 **秒**，准确率 > **98%**。 |

**科普解读**  
- **Trojan（后门）** 与 **poisoning（中毒）** 攻击本质上是在**训练阶段**植入恶意行为，使模型在特定输入下输出攻击者指定的结果。  
- 传统检测方法往往需要 **完整训练数据**，而[2] 只凭 **模型权重**（甚至无数据）即可发现异常，极大降低了实际部署的风险评估成本。  
- [6] 与 [20] 则站在 **攻击者视角**，提供 **更强的对抗样本** 与 **细粒度中毒** 手段，提醒防御研究必须考虑 **更细致的攻击目标**（单类误导）和 **更小的扰动**。  
- [24] 通过 **噪声响应** 的指纹化手段，能够在 **秒级** 发现后门，对工业界的模型审计提供了实用工具。  

---  

## 3️⃣ 热点方向三：**轻量化、结构化剪枝与默认超参数**  

| 论文 | 关键贡献 | 方法要点 | 结果 |
|------|----------|----------|------|
| **[17] Diet deep generative audio models with structured lottery** | 将 **Lottery Ticket Hypothesis** 推广到 **结构化裁剪**（而非无结构掩码），在 **Wavenet、SING、DDSP** 上去除 **95%** 参数，模型体积缩小 **100×**，仍保持或超过原始精度。 | - 基于 **全局互信息选择**；<br>- 只保留 **完整子网络块**（结构化），兼顾 **磁盘/推理时间**。 | 在生成音频质量（MSE、MOS）上基本不降，且可在 **Raspberry Pi、Arduino** 上实时运行。 |
| **[18] Ultra‑light deep MIR by trimming lottery tickets** | 同样利用 **结构化 lottery ticket**，在 **MIR（Music Information Retrieval）** 各任务（分类、转调、和弦提取等）上削减 **90%** 参数且 **不降精度**；在 **85% 剪枝** 场景下，轻模型甚至 **超越** 重模型。 | 与[17] 类似的 **全局互信息准则**，但专注于 **音频特征任务**。 | 所有 8+ MIR 基准均实现 **CPU 实时**，模型可部署于移动端。 |
| **[19] Rethinking Default Values** | 通过 **小规模优化** 直接生成更优默认值，降低 **超参数调优成本**；实验表明新默认值在 **多数任务** 上可媲美调参后性能。 | - 在 **30+ 数据集** 上做 **少量网格搜索**；<br>- 形成 **经验规则**（如学习率、正则化系数的比例）。 | 与传统 **tuned** 相比，训练时间缩短 **80%+**，精度损失 ≤ **1%**。 |
| **[27] IntelligentPooling: Practical Thompson Sampling for mHealth** | 将 **Thompson Sampling** 与 **跨用户共享** 结合，实现 **个性化 mHealth 决策**，在 **真实临床试验** 中比最先进方法降低 **26%** regret。 | - **层级贝叶斯** 结构捕捉用户间相似性；<br>- 动态调节 **个人化程度**；<br>- 处理 **非平稳** 反馈。 | 在 6 周临床数据上验证，效果显著。 |

**科普解读**  
- **Lottery Ticket 假设**（[17][18]）指出大模型内部隐藏着 **极小子网络**，这些子网络单独训练可达到（甚至超越）原模型性能。通过 **结构化裁剪**（去掉完整的卷积/全连接块），可以显著降低 **存储、计算与功耗**，使音频生成与音乐信息检索模型 **在
