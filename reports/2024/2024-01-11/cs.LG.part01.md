# 2024-01-11 · cs.LG · Part 1/1

> 论文数：38 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑01‑11  cs.LG 当日研究动态报告**  
（共 38 篇论文，全部基于摘要原文撰写，未加入推测或未出现的信息）

---

## 一、整体热点概览

| 序号 | 主题关键词 | 代表方向 |
|------|------------|----------|
| 1、12、36 | **图神经网络 / 图结构学习** | 组合优化、异常检测、图on 采样 |
| 2、6、14、17、19 | **强化学习（RL）安全、鲁棒与解释** | 控制屏障函数、噪声奖励、概念瓶颈、隐上下文安全、乐观离线 RL |
| 5、27、28、30、10 | **模型压缩、知识迁移、机器“忘记”** | 稀疏持续学习、极端量化、忘记基准、剪枝/再初始化、知识翻译 |
| 9、22、23、7、24 | **RL 与深度学习在实际系统中的落地** | HVAC 控制、执法巡检、交通预测、室内定位、体育博彩 |
| 3、4、13、18、31 | **行业应用与可解释性** | 营销绩效、能效根因、存储噪声、所有权保护、危机事件多模态 |
| 15、25、26 | **评估、聚类、度量方法** | Silhouette 聚类评估、GPU 单链接层次聚类、AUROC/AUPRC 争议 |
| 33、34、35、37、38 | **生成模型、表示学习、理论工具** | 文档语义、特征划分、扩散式生成、变分扩散理论、神经网络稳健性验证 |
| 8、36、37、38 | **理论与方法论** | 正则化常数估计、图on 采样、变分扩散模型解释、局部稳定性验证 |

> **总体趋势**：  
> - **安全/鲁棒 RL** 与 **自监督/物理感知** 方法快速增长；  
> - **稀疏/极端压缩** 继续突破，尤其针对大模型的 2‑3 bit 量化；  
> - **图/时序方法** 正在跨领域融合（如图神经网络 + 控制、图on 采样 + 大规模图）；  
> - **可解释/可审计** 的需求在模型所有权、特征可视化、聚类度量上日益凸显；  
> - **行业落地实验**（HVAC、交通、博彩、危机事件等）逐步形成标准化基准，推动方法从“实验室”向“真实环境”迁移。

下面按照上述主题逐一展开。

---

## 二、主题细分与代表性工作

### 1. Graph Neural Networks (GNN) 与组合/时序优化  
| 章节 | 论文 | 核心贡献/方法 | 任务/实验 |
|------|------|----------------|-----------|
| **1.1** | **Graph Q‑Learning for Combinatorial Optimization** (1) | 将 GNN 作为策略网络，通过 **Q‑Learning** 学习在图上逐步构造解；把组合优化（如旅行商、最大割等）映射为序列决策。 | 在若干公开组合优化基准上，取得接近传统启发式求解器的性能，且参数量和训练时间显著更小。 |
| **1.2** | **Graph Spatiotemporal Process for Multivariate Time Series Anomaly Detection with Missing Values** (12) | 首次将 **神经控制微分方程（Neural CDE）** 与图时空过程结合，形成 **GST‑Pro**；同时引入基于分布的异常得分，缓解缺失观测导致的模型偏差。 | 在工业电网、交通流、压缩空气系统等多源缺失数据集上，ANOM 检测准确率优于 SOTA 方法。 |
| **1.3** | **Sampling and Uniqueness Sets in Graphon Signal Processing** (36) | 将 **可去除/唯一集** 概念从离散图信号推广到 **graphon**（无限大图的极限对象），并给出 **Λ‑removable** 集的形式化定义；提出基于 graphon 的近似最优采样集求解算法。 | 通过数值实验，验证在大规模随机图上采样集的近似最优性，为跨图规模的采样理论提供统一框架。 |

> **共性与差异**  
> - **共性**：均围绕 **图结构** 表达 “依赖关系”，利用 **神经网络的端到端学习** 来克服传统离散优化或采样的 NP‑hard 难题。  
> - **差异**：1 侧重 **离散组合** 的决策学习，12 关注 **时空序列异常** 并处理缺失，36 则提供 **理论采样集合**，从根本上回答 “该在何处采样” 的问题。

---

### 2. 强化学习（RL）安全、鲁棒与可解释  
| 章节 | 论文 | 核心创新 | 任务/实验 |
|------|------|----------|-----------|
| **2.1** | **Learning Performance‑Oriented Control Barrier Functions Under Complex Safety Constraints and Limited Actuation** (2) | 通过 **自监督学习** 把布尔安全约束平滑化，使用 **Hamilton‑Jacobi PDE** 物理损失训练 **神经 CBF**，在保证安全的同时最大化可控集合体积。 | 在 2‑D 双积分系统与 7‑D F‑16 飞机模型上验证，展示更大安全域与更少手工调参。 |
| **2.2** | **The Distributional Reward Critic Framework for Reinforcement Learning Under Perturbed Rewards** (6) | 引入 **奖励分布估计器**，在训练中同步估计噪声/对手扰动；框架兼容任何 RL 算法，适用于 **未知、非保守** 的奖励扰动。 | 在 48 种噪声设置（包括对手攻击）中，胜率 44/48 超过或持平最强基线。 |
| **2.3** | **Interpretable Concept Bottlenecks to Align Reinforcement Learning Agents** (14) | **SCoBots**：在策略网络中层层加入 **概念瓶颈（Concept Bottleneck）**，不仅捕捉对象属性，还捕捉对象间 **关系**；通过概念层可视化帮助专家诊断策略误差。 | 在多种 RL 环境（包括 Pong）中实现与原始网络相当的表现，同时发现并纠正了 “Pong 中的对齐错误”。 |
| **2.4** | **Safe reinforcement learning in uncertain contexts** (17) | 针对 **离散上下文变量**（不可直接观测）提出 **频率论保证** 的多类别分类估计，并通过实验性实验识别上下文，实现安全学习。 | 在带有不同负载的 Furuta 摆实验中演示，在未观测上下文下仍能保持安全约束。 |
| **2.5** | **Optimistic Model Rollouts for Pessimistic Offline Policy Optimization** (19) | 将 **乐观 MDP（O‑MDP）** 与 **悲观 MDP（P‑MDP）** 结合：在 O‑MDP 中训练乐观 rollout policy 产生 OOD 样本，再在 P‑MDP 中用惩罚奖励优化。理论上在线性 MDP 上给出下界；实验证明在 D4RL 等离线基准上提升约 **30%**。 | 对比传统 P‑MDP 离线 RL，显著提升泛化能力。 |

> **共性**：全部围绕 **安全/可靠** 的 RL 设计——或显式约束（CBF、上下文安全），或对 **奖励噪声** / **离线分布外** 的鲁棒性，或通过 **概念可解释** 降低黑箱风险。  
> **差异**：2 用 **控制理论（Hamilton‑Jacobi）**；6 用 **分布式奖励估计**；14 强调 **可解释概念层**；17 处理 **离散、未观测上下文**；19 则在 **离线 RL** 中引入 **乐观采样**，打破传统悲观保守的思路。

---

### 3. 模型压缩、知识迁移与机器“忘记”  
| 章节 | 论文 | 方法概述 | 关键实验 |
|------|------|----------|----------|
| **3.1** | **EsaCL: Efficient Continual Learning of Sparse Models** (5) | 提出 **方向性剪枝（SDP）** 基于 **损失函数锐度**，以及 **智能数据选择（IDS）** 挑选关键样本估计 loss landscape；实现 **无需重新训练** 的稀疏模型连续学习。 | 在 3 大 CL 基准（如 SplitMNIST、SeqCIFAR‑10）上，内存/计算显著降低且精度接近 SOTA。 |
| **3.2** | **Extreme Compression of Large Language Models via Additive Quantization** (27) | **AQLM**：在 **多码本量化（MCQ）** 框架下推广 **Additive Quantization**，实现 **2‑3 bit/参数** 极端压缩；每层独立学习 **输入自适应量化**，并联合优化跨层码本。 | 在 LLaMA‑7B、OPT‑6.7B 上，2bit 量化后性能与 FP16 相近，且 GPU/CPU 推理速度超过 FP16 实现。 |
| **3.3** | **TOFU: A Task of Fictitious Unlearning for LLMs** (28) | 建立 **忘记基准任务**，构造 200 个合成作者档案（每档 20 QA），划分 “忘记集合”；提供 **多维度评估指标**（保真度、残留记忆、功能退化等），并给出若干已有忘记方法的基线。 | 所有基线均未实现真正的 “从未学习过” 效果，凸显忘记仍是未解难题。 |
| **3.4** | **Scissorhands: Scrub Data Influence via Connection Sensitivity in Networks** (30) | 通过 **连接敏感度** 定量数据对模型参数的影响，重新初始化 Top‑k 影响最大的参数后 **梯度投影微调**，实现高效机器忘记。 | 在 CIFAR‑10/100 分类与 GAN 生成任务上，忘记后保留原有性能，且比现有方法更快、更省算力。 |
| **3.5** | **Knowledge Translation: A New Pathway for Model Compression** (10) | 将 **“大模型 → 小模型”** 的压缩过程类比为 **语言翻译**：训练一个 **翻译网络** 接收大模型参数并输出压缩参数；结合 **数据增强** 提升少量训练数据的效果。 | 在 MNIST 上实现 99%+ 准确率压缩，展示“参数翻译”概念的可行性。 |

> **共性**：均试图在 **模型规模、推理成本或数据隐私** 上做出“**压缩/忘记**”的突破；不同之处在于 **压缩方式**（量化、稀疏化、翻译网络）与 **忘记目标**（去除特定数据影响 vs. 参数整体压缩）。  
> **亮点**：5 的 **SDP+IDS** 通过梯度锐度实现无需重新训练的稀疏 CL，27 的 **Additive Quantization** 在极低位宽仍保持生成质量，28 首次系统化 **LLM 忘记基准**，30 用 **连接敏感度** 提供可解释的忘记依据。

---

### 4. RL 与深度学习的行业落地实验  
| 章节 | 论文 | 应用场景 | 方法亮点 |
|------|------|----------|----------|
| **4.1** | **An experimental evaluation of Deep Reinforcement Learning algorithms for HVAC control** (9) | 商业/住宅楼宇的 **HVAC** 能耗与舒适度调度 | 对比 SAC、TD3 等算法在 **Sinergym** 仿真平台的鲁棒性、适应性与增量学习能力，指出通用化仍具挑战。 |
| **4.2** | **Dynamic Indoor Fingerprinting Localization based on Few-Shot Meta-Learning with CSI Images** (7) | 室内定位（利用 Wi‑Fi CSI） | **Few‑Shot meta‑learning** 配合 **CSI 图像**，提出 **任务加权损失**，在少量测量下提升 23.13% 平均欧氏距离精度。 |
| **4.3** | **Spatial‑Aware Deep Reinforcement Learning for the Traveling Officer Problem** (22) | 城市 **停车执法** 动态调度（TOP） | 新 **状态编码器** 捕捉空间关系，**信息传递模块** 学习动作间的未来关联，实测可提升 22% 罚单数量。 |
| **4.4** | **Wavelet‑Inspired Multiscale Graph Convolutional Recurrent Network for Traffic Forecasting** (23) | 城市交通流预测 | 将 **离散小波变换** 与 **图卷积递归网络** 结合，构建多尺度时间‑频率流，提升预测解释性与精度。 |
| **4.5** | **XGBoost Learning of Dynamic Wager Placement for In‑Play Betting on an Agent‑Based Model of a Sports Betting Exchange** (24) | 体育赛事 **实时投注** 策略 | 利用 **Bristol Betting Exchange** ABM 生成对手数据，XGBoost 学习利润最高的动态下注策略，展示可超越训练来源的策略。 |
| **4.6** | **CrisisKAN: Knowledge‑infused and Explainable Multimodal Attention Network for Crisis Event Classification** (31) | 社交媒体 **危机事件** 分类（图文 + Wikipedia 知识） | 将 **外部 Wikipedia 知识** 融入 **跨模态注意力**，并使用 **Grad‑CAM** 解释预测，显著优于 SOTA。 |

> **共性**：这些工作都将 **深度学习或 RL** 与 **真实系统的约束/噪声** 结合，强调 **可验证、解释、以及对抗现实数据稀缺**（如少样本定位、模拟投注）。  
> **趋势**：从 **纯算法性能** 向 **仿真平台标准化**（Sinergym、ABM）转移，以便更客观地评估算法在 **能源、交通、金融** 等关键行业的可部署性。

---

### 5. 评估指标、聚类与可解释性工具  
| 章节 | 论文 | 关注点 | 结论/贡献 |
|------|------|--------|----------|
| **5.1** | **Revisiting Silhouette Aggregation** (15) | **Silhouette 系数** 的宏/微平均差异 | 发现宏平均对簇不平衡更鲁棒，提出 **每簇抽样** 方法克服现有库的抽样偏差。 |
| **5.2** | **P
