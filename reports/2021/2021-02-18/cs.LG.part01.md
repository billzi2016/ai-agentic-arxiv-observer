# 2021-02-18 · cs.LG · Part 1/1

> 论文数：61 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑02‑18 cs.LG 每日研究动态报告**  
（共 61 篇论文，全文基于摘要撰写，未加入任何推断或杜撰信息）

---

## 一、热点方向概览

| 方向 | 关键技术 / 方法 | 代表性论文（编号） |
|------|----------------|-------------------|
| **对抗鲁棒性与隐私** | 区域自适应鲁棒分类、随机投影、差分隐私+鲁棒均值、形式化概率规格验证 | 1、5、14、36 |
| **强化学习在实际系统中的落地** | 批量 RL、离线策略约束、记忆‑演示混合、资源分配多任务学习、数据中心拥塞、无人机协作、物流竞价、隐私‑Kickstarting | 3、12、13、17、25、26、28、31、34、49 |
| **无监督/聚类与表示学习** | 神经形态时序网络、边稀疏基网络、模糊聚类与度量学习、交互筛选的连续指数族、时间序列聚类、基于约束的 CP 求解 | 7、9、10、40、8、41 |
| **生成模型与自监督预训练** | 可组合生成模型、条件能量 GAN、改进的 DDPM、弱解码器的自编码器、对比预训练（信用评级） | 16、20、58、11、61 |
| **优化、在线学习与带宽/带宽约束** | 在线 k‑means、交替梯度降‑升、在线 Boosting、黑盒指标权重、带约束的模仿学习、Bandit 信息比率、Permutation‑Invariant 多任务学习、离线‑在线贪心转化 | 2、23、35、22、6、38、51、60 |
| **硬件/能效与数值算子** | Posit 近似乘法、渐进位配置、分布式自动微分、控制变量近似、低功耗时序网络 | 19、22、52、53、55 |
| **跨学科应用** | EEG 源定位、心率变异‑心肌梗死、抑郁‑自杀文本分类、呼吸率 PPG 推估、情感障碍语音检测、DNA 甲基化癌症分型、电动车充电模式、知识超图嵌入、药物发现数据平台 | 7、32、33、37、50、46、18、45、43 |

---

## 二、代表性工作深度解读

### 1. 对抗鲁棒性与差分隐私的交叉进展  
* **Consistent Non‑Parametric Methods for Maximizing Robustness**（1）提出 **neighborhood‑optimal classifier**，在保持 Bayes 最优准确率的前提下，以**最近支撑点标签**最大化每个样本的鲁棒区域半径。作者给出非参数加权函数收敛条件，证明 **k‑NN** 与 **核分类器** 在满足这些条件时可逼近该极限。此工作突破了传统固定鲁棒半径 $r$ 的“一刀切”假设，提供了理论上最宽鲁棒区的构造。  
* **Robust and Differentially Private Mean Estimation**（5）针对共享数据（联邦/元学习）中的**隐私**与**鲁棒性**双重需求，提出 **PRIME**：首个在广义分布族上同时实现 $(\epsilon, \delta)$‑差分隐私与 $\alpha$‑鲁棒性的均值估计算法。随后给出指数时间的改进算法，证明在 **隐私+鲁棒** 两个目标上没有额外的样本复杂度损失——即 **隐私不增加统计代价**。  
* **Random Projections for Improved Adversarial Robustness**（14）提出 **RP‑Ensemble**（多投影网络集合）和 **RP‑Regularizer**（投影正则化）两种训练手段，利用 **随机低维投影** 同时实现维度压缩与对抗扰动的几何抑制，实验表明对多种攻击均有显著提升。  
* **Make Sure You're Unsure: A Framework for Verifying Probabilistic Specifications**（36）扩展 **Lagrangian 双层优化** 至 **函数乘子**，实现对 **贝叶斯网络 / MC‑Dropout** 的**概率规格**（如对抗鲁棒性、OOD 检测）的**完整（sound & complete）**验证。对 CIFAR‑10/100、MNIST 实验表明，验证下界可提升约 **30%**（AUC）以上。

> **趋势**：在鲁棒性研究中，“自适应局部半径” 与 “随机投影” 正成为理论与实践的两大突破口；隐私与鲁棒的统一算法已从概念验证走向 **可供大规模部署**（PRIME）。

### 2. 强化学习向真实系统迁移的系统化尝试  
| 论文 | 任务场景 | 方法亮点 | 实验/结果 |
|------|----------|----------|-----------|
| **Distributed Algorithms for LSOC in Networked MAS**（3） | 多无人机协作 | 将 **线性可解最优控制 (LSOC)** 任务分解为局部子系统；离散版转化为线性方程，连续版使用 **路径积分 + 相对熵策略搜索**；利用 **组合性** 实现跨任务迁移 | 仿真 UAV 团队展示了通信/计算开销显著下降 |
| **Learning Memory‑Dependent Continuous Control from Demonstrations**（12） | 部分可观测 (POMDP) 连续控制 | **Recurrent Actor‑Critic with Demonstration & Experience Replay (READER)**：将演示重放与 LSTM‑Actor‑Critic 结合；仅需少量演示即可显著降低交互次数 | 多项记忆关键任务（如抓取、倒立摆）实现 **30%‑50%** 的样本效率提升 |
| **Continuous Doubly Constrained Batch Reinforcement Learning**（13） | 离线数据驱动 RL | 引入 **策略约束** 与 **价值约束** 两层惩罚，抑制离线策略偏离数据分布导致的 **外推** 错误 | 在 32 组连续动作基准上超越 **CQL、BCQ** 等最先进离线 RL 方法 |
| **Strategic Bidding in Freight Transport using Deep RL**（17） | 多智能体物流竞标 | 采用 **多智能体策略梯度**，双方（托运人与承运人）分别学习 **Bid/Ask**；使用 **中立经纪人** 依据价差分配货物，检验 **Nash 均衡** 与 **公平性** | 在确定性与高噪声环境中分别达到 **95%/85%** 的均衡符合率 |
| **Reinforcement Learning for Datacenter Congestion Control**（26） | 数据中心网络拥塞 | 设计 **多目标**（延迟、吞吐）RL‑agent，克服 **部分可观测** 与 **非平稳** 环境；利用 **奖励梯度结构** 提升学习稳定性 | 在真实数据中心仿真中比 **DCQCN、TIMELY** 提升 **10%‑15%** 的吞吐与延迟 |
| **Adaptive Rational Activations to Boost Deep RL**（31） | Atari / DQN 系列 | 证明 **有理函数激活** 在残差网络下闭合，引入 **recurrent‑rational** 单元；在 **DQN** 基础上实现 **与 DDQN、Rainbow 同量级** 的性能 | 多款 Atari 游戏显著提升收敛速度与最终分数 |
| **Privacy‑Preserving Kickstarting Deep RL**（49） | 教师‑学生 RL | 将 **差分隐私噪声** 注入教师演示，学生端 **privacy‑aware loss** 与教师噪声预算同步；实现 **在隐私约束下仍可加速学习** 的目标 | 在 Bench‑Mark 环境中学生收益提升 **≈20%**，并在教师停止演示后保持性能 |
| **State Entropy Maximization with Random Encoders for Efficient Exploration (RE3)**（34） | 高维观测（视觉）RL | 使用 **随机固定卷积编码器** + **k‑NN 熵估计** 计算状态熵，作为 **内在奖励**；无需学习编码器即可稳定估计 | 对 **DeepMind Control** 与 **MiniGrid** 任务的样本效率提升 **2‑3×** |

> **趋势**：强化学习正从**纯粹模拟**向**离线/少样本**、**多任务**、**隐私保护**以及**硬件约束**方向收敛；**随机投影**、**策略/价值约束**、**记忆‑演示混合**是提升真实系统可部署性的关键技术。

### 3. 无监督/聚类、表达学习的新范式  
* **Edge Sparse Basis Network (ESBN)**（7）利用 **边稀疏先验 + 高斯基函数** 对 EEG 信号进行空间基分解，构建 **深度监督 + 无监督微调** 双阶段网络，在合成数据上超越传统数值方法，在真实运动任务上实现更聚焦的源定位。  
* **Learning Continuous Exponential Families Beyond Gaussian**（9）基于 **Interaction Screening** 设计 **可扩展的连续图模型学习** 框架，能够捕获 **高阶矩**（超越均值/协方差），在数值实验中在 **运行时** 上大幅优于 **条件似然最大化**。  
* **Unsupervised Clustering of Time Series Signals using Neuromorphic Energy‑Efficient Temporal Neural Networks**（10）提出 ** Neuromorphic Temporal NN**（基于事件驱动硬件位置信号的 **spiking** 近似），实现 **超低功耗（≈22 µW）** 在线聚类，实验在 **UCR** 数据集上与传统算法持平或更好。  
* **SeaPearl: A Constraint Programming Solver guided by Reinforcement Learning**（8）在 **Julia** 实现 **CP+RL** 框架，使用 **RL** 学习 **branching** 策略；虽然尚未匹配工业求解器，却提供了 **开放、可扩展** 的实验平台。  
* **Fuzzy Clustering with Distance Metric Learning and Entropy Regularization**（40）将 **欧氏/曼哈顿/马氏距离** 与 **熵正则** 融合，动态学习变量重要性与相关性；在 **噪声图像纹理分割** 中验证了自适应度量的优势。  

> **趋势**：**自适应度量学习** 与 **稀疏结构先验** 正成为时序/空间信号聚类的核心；**Neuromorphic** 与 **硬件友好的实现** 被视作在边缘设备上部署无监督学习的可行路径。

### 4. 生成模型与自监督预训练的进化  
* **Composable Generative Models (CGM)**（16）引入 **可组合** 的生成框架，任意 **条件生成子模型**（包括自身）均可嵌入，支持 **表格、图像、文本、时间序列** 多模态；在 13 组数据上显著超越现有 **GAN/VAE** 基准。  
* **DINO: A Conditional Energy‑Based GAN for Domain Translation**（20）构建 **双向条件能源 GAN**，对 **两方向** 进行同步监督，强化 **共享语义** 的保持，尤其在 **跨模态**（如视频‑语音）翻译中表现优秀。  
* **Less is More: Pre‑train a Strong Text Encoder for Dense Retrieval Using a Weak Decoder**（11）理论上指出 **高重构能力的解码器** 可能导致 **编码器表征退化**；因而采用 **容量受限的弱解码器** 强迫 **Encoder** 学习更具检索价值的向量，在 **Web Search、新闻推荐、QA** 三大任务上实现 **>8%** 的准确率提升或 **90%** 成本削减。  
* **Improved Denoising Diffusion Probabilistic Models**（58）对 **DDPM** 进行 **方差学习** 与 **少步采样**（可将采样步数降低 10 倍），在 **Log‑Likelihood** 与 **Sample Quality** 上实现同量级提升，并给出 **precision‑recall** 分析说明 **DDPM** 在覆盖目标分布上可比 **GAN** 更优。  
* **Contrastive Pre‑training for Imbalanced Corporate Credit Ratings (CP4CCR)**（61）在 **信用评级** 数据长期不平衡的背景下，引入 **特征遮蔽 / 置换** 两种 **对比自监督任务**，学习 **类别无关的特征表示**，随后微调传统评级模型，可显著提升 **少样本类别** 的预测准确率。  

> **趋势**：**对比/弱解码器自监督** 与 **可组合模块化生成** 已成为提升 **跨任务迁移** 与 **不平衡数据** 处理能力的关键；**DDPM** 与 **能效优化** 让生成模型更接近实际部署需求。

### 5. 优化算法、在线学习与带宽约束的前沿  
* **Online k‑means Clustering on Arbitrary Data Streams**（2）引入 **数据参数 $\Lambda(X)$** 描述流的难度，给出 **随机化** 算法在 **$O(k\!\operatorname{poly}(\log n))$** 空间/时间内实现 **$O(\Lambda(X)+L_{\text{OPT}})$** 的损失上界，是首个在 **无假设** 条件下给出多项式复杂度保证的在线聚类方法。  
* **Boosting for Online Convex Optimization**（23）将 **弱学习器** 的 **乘法近似 regret** 作为基石，构建 **在线 Boosting** 能在 **full / bandit 信息** 下对 **convex hull** 达到 **近最优 regret**；同时给出 **i.i.d.** 统计情形的对应结果，统一了 **online boosting** 与 **gradient boosting** 的理论框架。  
* **Near‑optimal Local Convergence of Alternating Gradient Descent‑Ascent**（35）在 **强凸‑强凹** (SCSC) 设定下证明 **交替 GDA** 的局部收敛率优于 **同步 GDA
