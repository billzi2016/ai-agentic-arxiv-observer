# 2022-07-12 · cs.LG · Part 1/1

> 论文数：54 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑07‑12 cs.LG 每日研究动态报告  
（共 54 篇论文）  

---

## 1. 本日热点方向概览  

| 序号 | 研究主题 | 论文数量（本日） | 关键关键词 |
|------|----------|----------------|------------|
| A | **联邦学习、隐私保护与去中心化** | 4 | Federated Learning、Pseudo‑value、Unlearning、Differential Privacy、Linear Bandits |
| B | **生存分析（单一/多状态）与医疗 AI** | 2 | Survival analysis、Pseudo value、Deep neural networks、Cox, Federated |
| C | **合成/仿真数据质量评估与生成** | 2 | TabSynDex、dpart、差分隐私、autoregressive、synthetic tabular |
| D | **因果公平、长期公平与模型不公** | 3 | Causal fairness、Distributionally robust、Unfair model mining、RUMIE |
| E | **图神经网络与异构图建模** | 3 | GCN、SIGN、heterogeneous graph attention、DDI prediction |
| F | **Transformer 与时序/地球系统预测** | 3 | Dateformer、Earthformer、TransTTE、Cuboid Attention、Patch‑wise |
| G | **强化学习（多策略、表示解耦、终身学习）** | 7 | DGPO、TED、Reactive Exploration、BCRL、PAC‑RL、PSR、Contextual Bandits、Smooth Regret |
| H | **对抗鲁棒性与 NAS** | 2 | Bi‑fidelity NAS、Adversarial examples、Mutual information |
| I | **可解释性、模型安全与隐私攻击防御** | 5 | Explainable Boosting Machine、BASED‑XAI、RUMIE、AGBoost、RelaxLoss |
| J | **新数据集/基准与真实世界应用** | 6 | USPTO Open Data、MetroPT、AIS fishing detection、COVID‑19 Spain/ Bangladesh、Mars impact detection、Contemporary art recommendation |
| K | **其他新颖方法与理论** | 12 | Monotone neural nets、Markovian GP‑VAE、Kernel Filtering Linear Over‑parameterization、Improved ODE‑RNN batching、Learning Classifier System、SemiCon (online continual), etc. |

> **总体趋势**：  
> 1. **隐私/联邦学习** 仍是热点，出现了 **伪值‑联邦生存分析**、**联邦忘记（Unlearning）**、**差分隐私线性 Bandits** 等多种切入。  
> 2. **因果公平** 进一步细化，阐明了 **几乎必然的 Pareto‑dominated 决策**，并提出 **分布式鲁棒优化** 作为长时公平的补救。  
> 3. **生成式合成表格数据** 进入标准化评估阶段，**TabSynDex** 与 **dpart** 均提供统一评分或自动化差分隐私实现。  
> 4. **Transformer 与 patch‑wise / cuboid‑wise 处理** 成为突破 **长期/高维时序** 预测的关键思路（Dateformer、Earthformer）。  
> 5. **强化学习** 从单一最优策略转向 **多策略发现** 与 **表示解耦**（DGPO、TED、BCRL、PAC‑RL for PSR），并兼顾 **终身学习** 与 **大动作空间**（Reactive Exploration、Contextual Bandits）。  
> 6. **可解释性/安全防护** 继续渗透各类任务：从 **EBM 在产科风险** 到 **BASED‑XAI 的消融实验规范**，再到 **RelaxLoss** 对 **成员推断攻击** 的防御。  

---

## 2. 代表性工作（每个热点挑选 2–3 篇最具代表性的论文）  

### 2.1 联邦学习与隐私  
| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **FedPseudo** (论文 2) | 第一次在 **联邦学习** 框架下引入 **伪值（pseudo‑value）** 以实现**深度生存分析**，克服了传统 Cox 模型的线性假设与分布不均。 | - 伪值在 FL 中的快速计算方案<br>- 深度网络 + 伪值回归的端到端训练<br>- 与中心化深度模型性能持平 | 合成数据 + 多个真实医疗数据集（不同删失比例） |
| **Federated Unlearning** (论文 17) | 提出 **联邦忘记** 方案：在待删除客户端本地执行 **local unlearning**，随后用少量联邦轮次恢复全局模型。 | - 只需少量通信<br>- 不需要保存历史参数或全局数据<br>- 与从头重新训练的“金标准”性能相当 | 三个公开数据集（图像/表格）评估忘记效率与模型性能 |
| **DP‑DPE** (论文 44) | 结合 **差分隐私** 与 **分布式线性 Bandits**，在仅部分用户反馈的情形下实现 **次线性 regret** 与 **免费隐私**（privacy cost 为低阶项）。 | - 统一框架支持 **Central、Local、Shuffle DP**<br>- 通过 **phased elimination** 控制通信 | 合成和真实推荐/广告数据模拟实验，展示 regret 与通信成本均显著降低 |

### 2.2 生存分析与多状态模型  
| 论文 | 核心贡献 | 方法亮点 | 实验 |
|------|----------|----------|------|
| **FedPseudo** (2) | 同上，对 **单状态** 生存分析的联邦实现。 | 同上 | 同上 |
| **Pseudo‑value‑based Deep Neural Networks for Multi‑state Survival Analysis** (论文 4) | 将 **伪值** 推广至 **多状态** 生存模型（转移概率、状态占有概率），直接用 **深度网络** 替代传统 Aalen‑Johansen / Cox。 | - 基于一致估计器的伪值生成算法<br>- 可端到端预测多状态量 | 合成数据 + 真实医学多状态数据集（疾病进程） |

> 这两篇共同展示了 **伪值 + 深度学习** 在 **联邦 / 多状态** 环境的可行性与竞争力。

### 2.3 合成数据评估  
| 论文 | 核心贡献 | 方法亮点 | 实验 |
|------|----------|----------|------|
| **TabSynDex** (5) | 提出 **统一单分数指标** 来评估 **合成表格数据** 的质量，兼顾多维度相似性（统计、分布、相关性等）。 | - 组件化评分 + 隐式上界<br>- 可用于训练过程监控 | 与多种 GAN、VAE、Probabilistic 方法对比，展示更一致的评估效果 |
| **dpart** (42) | 开源 **差分隐私表格合成框架**，采用 **自回归（autoregressive）** 分解并支持多种子模型（LogReg、树、Histogram 等）。 | - 模块化、可扩展<br>- 实现了 **PrivBayes** 优化版 **Independent** 与新模型 **dp‑synthpop** | 在公开表格基准上对比隐私-效用曲线，提供代码与文档 |

### 2.4 因果公平与长期公平  
| 论文 | 核心贡献 | 方法亮点 | 实验 |
|------|----------|----------|------|
| **Causal Conceptions of Fairness and their Consequences** (6) | 系统化分类 **因果公平** 定义，证明两大族在 **几乎必然** 导致 **Pareto‑dominated** 决策（以大学录取为例）。 | - 测度论证明<br>- 解析示例：所有学生同等录取概率 | 实证评估多种公平约束下的政策劣势 |
| **Long Term Fairness for Minority Groups via Performative Distributionally Robust Optimization** (38) | 将 **performative prediction** 与 **分布式鲁棒优化** 结合，提出 **长时公平** 目标，克服传统公平准则的局限。 | - 引入 **performative distributional robustness**<br>- 理论收敛与公平性分析 | 合成实验展示少数群体长期收益提升 |
| **RUMIE** (43) | 任务是 **揭露已训练模型的不公平性**：通过 **可解释证据**（一组最受歧视实例 + 关键属性 + 决策规则）进行阐释。 | - 组合 **最大化差异实例搜索** 与 **可解释特征抽取**<br>- 与多种基线在可解释性、规模上均优 | 多真实高风险数据集（司法、医疗）验证 |

### 2.5 图神经网络与异构图  
| 论文 | 核心贡献 | 方法亮点 | 实验 |
|------|----------|----------|------|
| **From Spectral Graph Convolutions to Large Scale Graph Convolutional Networks** (26) | 系统回顾 GCN 的理论根基，分析 **梯度偏差** 与 **小批量采样** 的负面影响，复现 **Kipf et al.** 并实现 **SIGN‑style** **无采样** 方法。 | - 采样‑free **SIGN** 实现<br>- 对比采样与全图梯度的偏差 | 在 **Cora、Pubmed** 等半监督节点分类基准上验证等效性能 |
| **Tuning the Geometry of Graph Neural Networks** (52) | 将空间卷积算子划分为 **对称归一化** 与 **行归一化** 两大类，分析其对 **嵌入空间几何**（欧氏/双曲等）的隐式偏置，并提出 **可调节** 框架。 | - 通过几何视角解释 GNN 表现差异<br>- 提供 **geometry‑tuning** 实践指南 | 多数据集（社交、分子）实验展示不同几何设置的优势 |
| **DDI Prediction via Heterogeneous Graph Attention Networks** (27) | 构建 **异构药物图**（药物、基因、疾病等）并使用 **Heterogeneous Graph Attention Network (HAN‑DDI)** 进行 **药物‑药物相互作用** 预测。 | - 异构节点/边注意力编码<br>- 编码器‑解码器端到端学习 | 与最新基线（RGAT、DeepWalk 等）对比，显著提升 AUC/PR |

### 2.6 Transformer 与时序/地球系统预测  
| 论文 | 核心贡献 | 方法亮点 | 实验 |
|------|----------|----------|------|
| **Dateformer** (10) | 将时间序列 **按天切片为 patch**，实现 **patch‑wise** 而非点‑wise 处理，并通过 **time representations** 存储全局信息，使 Transformer 能预测 **最长至半年** 的范围。 | - Patch‑wise 输入提升信息容量<br>- 时间表示蒸馏（distillation） | 在 7 个真实时序数据集上提升 33.6% 相对误差，预测窗口扩大至 0.5 年 |
| **Earthformer** (45) | 提出 **Cuboid Attention**：对 **空间‑时间立方体** 进行并行自注意力，并通过 **global vectors** 互连，实现 **大规模地球系统**（降水、ENSO）预测。 | - 灵活的 **Cuboid** 划分<br>- 高效并行，显著降低显存 | 在 **MovingMNIST、N‑body MNIST、降水预报、ENSO** 上均创下 SOTA |
| **TransTTE** (46) | 基于 **Transformer** 的 **Travel Time Estimation**，融合 **物流图** 与 **时间特征**，直接对道路网络中的时间序列进行建模。 | - 将 **图结构 + Transformer** 相结合<br>- 优化时间‑空间注意力 | 大规模交通数据集实验显示误差显著下降 |

### 2.7 强化学习新方法  
| 论文 | 核心贡献 | 方法亮点 | 实验 |
|------|----------|----------|------|
| **DGPO** (23) | 通过 **信息论多样性奖励** 与 **约束优化** 在单次训练中 **共享网络** 同时学习 **多策略**，实现 **多样性与奖励兼顾**。 | - **Intrinsic reward** 基于 **KL‑多样性**<br>- **Probabilistic inference** 形式化约束 | 多任务 RL（MuJoCo、Atari）展示策略多样性提升且样本效率高 |
| **TED (Temporal Disentanglement)** (15) | 利用 **序列自监督任务** 将时间序列的 **时序因素** 与 **不变因素** 解耦，提升 **图像‑RL** 对背景、目标变化的鲁棒性。 | - 自监督 **时间差分** 任务<br>- 表征解耦提升泛化 | 在 **DeepMind Lab、Mini‑Grid** 中对背景颜色、目标位置变化的适应性显著提升 |
| **Reactive Exploration** (35) | 为 **终身学习** 设计 **反应式探索** 策略，能够检测并适应 **连续的环境漂移**；实验表明 **策略梯度** 相比 **Q‑learning** 更快适应。 | - 探
