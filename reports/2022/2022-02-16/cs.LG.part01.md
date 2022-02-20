# 2022-02-16 · cs.LG · Part 1/1

> 论文数：55 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑02‑16 cs.LG 当日研究动态报告  

**数据来源**：本日 arXiv cs.LG 类别共 55 篇论文（标题+摘要）。  
**编写原则**：严格依据摘要信息，不添加未出现的推断；专有名词、模型、数据集、方法等均保留英文原词；面向非专业读者进行科普式解释；结构层次分明、信息密度高。  

---

## 一、热点研究方向概览  

| 序号 | 方向 | 涉及论文（编号） |
|------|------|-------------------|
| 1 | **图神经网络（GNN）与图学习的安全/预训练** | 3、11、13、19、26、38、48、49 |
| 2 | **强化学习（RL）与在线控制** | 2、10、14、18、21、32、41 |
| 3 | **模型压缩与知识蒸馏** | 6、16、31 |
| 4 | **系统性能预测、资源受限推理与能耗优化** | 1、4、23、25、34、42 |
| 5 | **聚类、异常检测与时间序列分析** | 4、5、7、8、9、15、24、25、29、30 |
| 6 | **联邦学习、隐私与公平** | 23、35、36、39、45、50 |
| 7 **理论分析与算法改进** | 20、21、27、28、31、52、54 |
| 8 **跨学科应用（结构健康监测、医学、劳动力分析等）** | 5、14、33、34、42、51、55 |

下面分别对每个热点方向进行**系统性整理**：先概述共性，再逐篇说明贡献与创新点，最后给出**值得关注的趋势**。

---

## 二、热点方向详述  

### 1. 图神经网络（GNN）与图学习的安全/预训练  

#### 1.1 共同挑战与研究趋势  
- **尺度不均衡（Scale‑Free）**：传统 GCN 假设邻居信息等权重，但在度分布呈幂律的图中 hub 节点信息应被加权。  
- **预训练与迁移**：受 NLP 中 BERT 的启发，图领域出现 **Pretrained Graph Models (PGMs)**，目标是从海量无标签图数据中捕获通用表示。  
- **安全攻击**：**Graph Injection Attack (GIA)** 通过注入少量恶意节点实现对 GNN 的破坏，防御手段依赖 **同质性 (homophily)** 恢复。  
- **可解释性**：Spectral GNN 何时失效、如何通过 **数据驱动的滤波器库** 改进等理论分析受关注。  

#### 1.2 代表性工作  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|----------|-----------|
| **3** | **CenGCN** | 针对 **尺度自由图** 提出中心性‑驱动的 GCN 框架，使用 **hub attention** 对 hub‑邻居边进行加权/自环。 | 两种变体 **CenGCN_D**（基于度中心性） 与 **CenGCN_E**（基于特征向量中心性） | 在 **节点分类、连边预测、聚类、可视化** 四大基准上显著超越 SOTA。 |
| **11** | **A Survey of Pretraining on Graphs** | 首次系统化 **PGM** 的全景综述，提出四维 **taxonomy**（任务、模型、训练目标、数据）并讨论社交推荐、药物发现等应用。 | 为后续工作提供统一语言与研究空白的定位。 |
| **13** | **When Does A Spectral Graph Neural Network Fail in Node Classification?** | 给出 **同质性度** 与 **响应效率** 两个图指标，理论揭示 **低响应效率的滤波器** 易导致分类失败。 | 提出 **数据驱动的滤波器库** 设计策略，并通过轻量模型验证。 |
| **19** | **Out‑Of‑Distribution Generalization on Graphs: A Survey** | 首次系统化 **OOD** 在图上的研究，划分为 **数据层 / 模型层 / 学习策略层**，并提供理论与数据集列表。 | 为提升实际部署下的鲁棒性指明方向。 |
| **26** | **Understanding and Improving Graph Injection Attack by Promoting Unnoticeability** | 通过 **homophily unnoticeability** 约束打造 **HAO** 攻击，使 GIA 在保持同质性的同时仍能突破防御。 | 实验表明相较于旧式 GIA，成功率提升显著。 |
| **38** | **Data Augmentation for Deep Graph Learning: A Survey** | 将 **图数据增强** 按 **信息模态** 划分（结构、特征、标签等），并系统评估在 **可靠学习** 与 **低资源学习** 两大场景的效果。 |
| **48** | **Self‑Supervised Representation Learning via Latent Graph Prediction** | 提出 **LaGraph**：在 **latent graph prediction** 上构造上界的自监督目标，摆脱负样本需求。 | 在 **图级/节点级** 任务上实验验证优于对比学习。 |
| **49** | **Task‑Agnostic Graph Explanations** | **TAGE** 通过 **self‑supervised** 方式学习通用解释器，可对 **多任务** 与 **自监督** GNN 产生解释，显著提升解释效率。 |

#### 1.3 亮点与差异  
- **CenGCN** 与 **Spectral GNN 失效分析** 均关注 **图结构不均衡**，但前者在 **模型层面** 引入 **中心性加权与注意力**；后者更侧重 **理论层面** 给出 **何时失败** 的判据并提出 **滤波器库**。  
- **HAO** 与 **GIA** 系列工作对 **攻击可检测性** 进行深入分析，首次提出 **同质性不可察觉** 的约束，使攻击更具实用性。  
- **PGM 调研**（11）与 **图 OOD 调研**（19）分别从 **模型预训练** 与 **分布迁移** 两大维度梳理图学习的前沿，为后续算法提供“需求清单”。  

#### 1.4 值得关注的趋势  
1. **中心性‑感知 GNN** 正在从 “所有邻居等权” 向 “hub‑aware” 迁移，未来可能结合 **动态图** 与 **异构网络**。  
2. **自监督图学习** 正在摆脱对比学习的负样本依赖（如 LaGraph），有望在 **大规模无标签图** 中实现更高效的预训练。  
3. **安全/鲁棒性** 研究从 **防御（homophily‑based）** 逐步转向 **攻击的可检测性** 与 **可解释性**（HAO、TAGE），暗示未来会出现 **对抗/防御共进** 的新范式。  

---

### 2. 强化学习（RL）与在线控制  

#### 2.1 共同挑战  
- **高方差估计**：传统 Monte‑Carlo 在策略评估/改进中方差大，影响学习稳定性。  
- **时变系统的在线控制**：系统参数随时间变化且未知，导致 **Regret** 难以控制。  
- **层次/分支轨迹**：在推荐或广告等场景下，一步动作会产生 **多分支** 后继状态，传统 RL 框架不适用。  
- **开放式（Open‑Ended）技能发现**：不依赖外部奖励，需内部 **神经奖励函数** 驱动多样化行为。  

#### 2.2 代表性工作  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|----------|-----------|
| **2** | **Policy Learning and Evaluation with Randomized Quasi‑Monte Carlo** | 用 **低差异点集** 替代 Monte‑Carlo，得到 **方差降低** 的策略梯度与 actor‑critic。 | 将 **Randomized Quasi‑Monte Carlo** 与 **Policy Gradient** 融合，实验在连续控制基准上超越 SOTA。 |
| **10** | **Online Control of Unknown Time‑Varying Dynamical Systems** | 证明时间变化系统的控制是 **更难** 的，提供 **下界** 与 **上界**（子线性 regret） 的算法。 | 对 **Disturbance Response**、**Disturbance Action**、**线性反馈** 三类策略给出差异化结果。 |
| **14** | **Can Deep Learning be Applied to Model‑Based Multi‑Object Tracking?** | 将 **Transformer** 引入 **模型‑based** MOT 场景，与传统贝叶斯方法对比。 | 在 **数据关联复杂** 与 **强非线性** 环境下表现更佳。 |
| **18** | **Temporal Difference Learning with Continuous Time and State in the Stochastic Setting** | 设计两种 **连续时间 TD(0)**（模型‑free 与模型‑based）并给出收敛率。 | 视作 **线性 PDE/BSDE** 求解的 RL 新视角。 |
| **21** | **Branching Reinforcement Learning** | 提出 **Branching RL**，轨迹为 **树结构**，并给出 **BranchVI** 与 **BranchRFE** 两套算法。 | 在 **层级推荐/在线广告** 场景实现 **近似最优** 的 regret 与探索上界。 |
| **32** | **A data‑driven approach for learning to control computers** | 在 **MiniWob++** 基准上，用 **RL + 行为先验** 达到 **人类水平**，展示跨任务迁移。 | 通过键盘/鼠标操作的自然语言指令实现多任务学习。 |
| **41** | **Open‑Ended Reinforcement Learning with Neural Reward Functions** | 用 **神经网络奖励函数** 递归学习，使机器人在 **高维环境**（Half‑Cheetah、Humanoid、Montezuma’s Revenge）产生丰富技能。 | 与 DIAYN、DADS 等信息最大化方法对比，展示更复杂行为。 |

#### 2.3 亮点与差异  
- **方差降低的核心**：论文 2 通过 **低差异采样** 减小估计噪声，这是对 **Monte‑Carlo** 的根本性改进；而 **Branching RL**（21）则在 **轨迹结构** 层面创新，提出 **树形 Bellman 方程**。  
- **时变系统控制**（10）提供 **复杂性度量**（系统变动量）与 **子线性 regret** 的关联，是对 **非平稳控制** 理论的首次系统阐释。  
- **模型‑based vs. model‑free**：14 与 32 展示 **深度模型** 在已有 **物理/测量模型** 环境中的竞争甚至优势；18 把 **TD** 推向 **连续时间**，为 **微分方程求解** 开辟新路。  

#### 2.4 值得关注的趋势  
1. **低差异采样** 正在成为 RL 中 **方差控制** 的重要手段，未来可能与 **分布式采样** 结合用于大规模并行 RL。  
2. **分支轨迹**（Branching RL）与 **层次推荐** 场景的匹配度高，预计会催生 **树形价值函数库** 与 **分支策略搜索** 的新算法。  
3. **Open‑Ended 与持续学习**（41）与 **连续时间 TD**（18）共同指向 **无需外部奖励的自驱动学习**，对 **机器人长期自治** 具有深远意义。  

---

### 3. 模型压缩、知识蒸馏与可训练稀疏化  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 |
|------|----------|----------|----------|
| **6** | **Knowledge Distillation with Deep Supervision** | 将 **教师的类预测 + 特征图** 同时用于 **学生的浅层**，并设计 **loss‑based 权重分配** 自动平衡各层学习。 |
| **16** | **Meta Knowledge Distillation** | 将 **温度参数** 设为 **可学习的 meta 参数**，在训练期间通过 **梯度** 动态调整，显著提升在 **强数据增强** 环境下的 KD 性能。 |
| **31** | **Prospect Pruning: Finding Trainable Weights at Initialization using Meta‑Gradients** | 通过 **元梯度** 预测 **前几步优化** 对权重的影响，挑选 **可训练子网**，实现单次剪枝的 SOTA 性能。 |

#### 3.1
