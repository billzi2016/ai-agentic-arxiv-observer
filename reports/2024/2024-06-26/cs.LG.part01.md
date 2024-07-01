# 2024-06-26 · cs.LG · Part 1/1

> 论文数：59 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑06‑26 cs.LG 日度研究动态报告**  
（共 59 篇论文，按研究主题划分，兼顾理论、方法、实验与应用，面向非专业读者的科普说明）

---  

## Ⅰ. 热点方向概览

| 方向 | 核心驱动 | 代表性贡献 |
|------|----------|-----------|
| **1. 神经网络可解释性与稀疏激活理论** | 解释为什么深层网络在训练后会出现 **动态激活稀疏**（即同一输入只激活少量神经元），并探索稀疏性对学习效率的潜在好处。 | *Learning Neural Networks with Sparse Activations*（PAC‑learnability 证明）<br>*Local Linear Recovery Guarantee of Deep Neural Networks at Overparameterization*（“局部线性恢复”概念） |
| **2. 多模态分子表征 & 结构‐基于生成模型** | 兼顾 **SMILES**、分子图与蛋白质结构等多种信息，提高药物属性预测、逆向合成与对接评分的准确性。 | *MolFusion*（分子‑层与原子‑层双层对齐）<br>*Molecular Diffusion Models with Virtual Receptors*（引入 “Virtual Receptor” 与蛋白语言模型）<br>*RetroGFN*（利用 GFlowNet 对单步逆合成进行多样化、可行性搜索） |
| **3. 强化学习（RL）效率、稳健性与层次控制** | 通过 **值函数界、软 Q‑learning、对抗平滑、反馈图** 等手段提升样本效率、鲁棒性以及长时程任务的可解释性。 | *Boosting Soft Q‑Learning by Bounding*（双向价值函数界）<br>*Breaking the Barrier*（S‑DQN / S‑PPO，提升平滑鲁棒性）<br>*Bidirectional‑reachable Hierarchical RL*（BrHPO，实现双向子目标信息流）<br>*Reinforcement Learning with Intrinsically Motivated Feedback Graph*（针对失销库存的样本强化）<br>*Preference Elicitation for Offline RL*（Sim‑OPRL，用模型模拟生成偏好） |
| **4. 联邦学习（FL）通信压缩 & 隐私保护** | 采用 **自适应量化、差分隐私、偏置初始化** 等技术在带宽受限的边缘网络中降低通信开销并提升安全性。 | *FedAQ*（上行/下行联合自适应量化）<br>*Enhancing FL with Adaptive Differential Privacy*（基于客户端影响因子自适应噪声）<br>*QBI*（量化偏置初始化，提高逆向重构能力） |
| **5. 超大规模图神经网络（GNN）与可解释性** | 用 **Kolmogorov‑Arnold 网络（KAN）** 替代传统 MLP，提升表达能力并提供天然解释；同时关注 **等变性、物理约束** 与 **冰盖动力学模拟**。 | *Kolmogorov‑Arnold Graph Neural Networks*（GKAN，边上样条激活）<br>*KAGNNs*（KAN‑GNN 层实现 GCN / GAT / GIN）<br>*Graph Neural Networks for Emulation of Finite‑Element Ice Dynamics*（EGCN）<br>*Graph Neural Network as Computationally Efficient Emulator of Ice‑sheet and Sea‑level System Model*（基于 GCN 的 ISSM 加速器） |
| **6. LLM 训练、对齐与安全** | 在 **人类偏好、分步优化、路由、个性化** 维度上提升大模型的准确性、成本效益与安全防护（防 jailbreak、检测脆弱样本）。 | *Step‑DPO*（一步步偏好优化，提升数学推理）<br>*RouteLLM*（基于偏好数据的模型路由，降低推理成本）<br>*Few‑shot Personalization of LLMs with Mis‑aligned Responses*（Fermi，利用错误回复进行个性化）<br>*Learning to Correct for QA Reasoning with Black‑box LLMs*（CoBB，黑盒纠错）<br>*Jailbreaking LLMs with Arabic Transliteration and Arabizi*（发现阿拉伯语变体的安全漏洞） |
| **7. 解释性、可置信度与不确定性估计** | 通过 **分布压缩、共形预测、margin consistency** 等手段在解释、置信区间与鲁棒分类上实现更高精度与更少计算。 | *Efficient and Accurate Explanation Estimation with Distribution Compression*（CTE，用 kernel‑thinning）<br>*Conformalized Link Prediction on GNNs*（基于共形预测的链接置信区间）<br>*Detecting Brittle Decisions for Free*（margin consistency，实现脆弱样本检测）<br>*Unified Uncertainties*（一次性统一输入/数据/模型不确定性） |
| **8. 机器学习理论与算子学习** | 采用 **信息论、样本复杂度、PAC** 等框架解析深度学习在 **过参数化** 与 **Lipschitz 算子** 情形下的学习极限。 | *Operator Learning of Lipschitz Operators*（信息论视角下的参数复杂度下界）<br>*Learning Neural Networks with Sparse Activations*（稀疏激活的 PAC 学习）<br>*Local Linear Recovery Guarantee…*（局部线性恢复） |
| **9. 数据驱动气候与天气建模** | 通过 **球面神经算子、潜在扩散模型** 等方法提升 **中期全球天气预报** 与 **海冰/极地系统** 的长时程预测与计算效率。 | *DeepExtremeCubes*（多模态气候极端数据集）<br>*Towards diffusion models for large‑scale sea‑ice modelling*（潜在扩散 + 物理约束）<br>*Spherical Harmonic Neural Operator*（SHNO，解决球面卷积失真） |
| **10. 超参数优化、自动化与元学习** | 结合 **检查点权重、灰盒搜索、自动调参框架** 在降低 HPO 成本的同时保持搜索质量。 | *Forecasting Model Search*（FMS，用检查点的图结构嵌入 GP）<br>*Improving Hyperparameter Optimization with Checkpointed Model Weights*（同上）<br>*Fast Optimizer Benchmark*（FOB，统一基准评测） |
| **11. 其他新颖方向** | 包括 **早期时间序列分类调研**、**多任务到单任务学习**、**混合核 SVM 自动调优**、**量子隧道网络** 等，展示了机器学习在不同细分领域的活跃探索。 | *Early Classification of Time Series: A Survey and Benchmark*（系统性综述）<br>*MT2ST*（多任务到单任务框架）<br>*An Autotuning‑based Optimization Framework for Mixed‑kernel SVM*（SVM 超参数自动量化）<br>*Quantum‑tunnelling deep neural network*（利用量子隧穿激活函数） |

---

## Ⅱ. 详细代表性工作

### 1. 稀疏激活与过参数化的理论进展
| 编号 | 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|------|----------|----------|-----------|
| 1 | **Learning Neural Networks with Sparse Activations** | 首次给出 **PAC 可学习性** 证明，说明在隐藏层激活稀疏（每个样本仅少数神经元激活）的 MLP 可以在计算与样本需求上优于同等规模的稠密网络。 | 通过**动态激活稀疏**的形式化模型，构造了若干上界与下界；分析了稀疏度对误差收敛的影响。 | 理论分析，无具体实验；为后续稀疏激活的实际利用奠定基础。 |
| 5 | **Local Linear Recovery Guarantee of Deep Neural Networks at Overparameterization** | 引入 **局部线性恢复 (LLR)** 概念——在过参数化 regime 下，只要目标函数在局部呈线性即可从 **少于参数数目的样本** 完全恢复。 | 对两层 tanh 网络给出 **乐观样本量上界** 的紧致证明；对更宽网络给出可实现的上界。 | 仅理论贡献，提供了以后分析 **深层网络可恢复性** 的新工具。 |

**共性与趋势**  
- 两篇工作均从 **统计学习理论** 出发，试图解释 **深度网络为何在实际中表现远好于传统的参数/样本比例**。  
- 未来可能出现 **稀疏激活的实际压缩/加速实现**（如稀疏算子硬件、动态路由），因为理论已经表明其潜在优势。

### 2. 多模态分子表征与药物设计
| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验 |
|------|------|----------|----------|------|
| 2 | **MolFusion** | 提出 **多粒度（分子层 + 原子层）对齐** 的融合框架，克服仅在分子层对齐导致的内部对齐信息缺失。 | - **MolSim** 实现跨 SMILES / 图的分子级对齐。<br>- **AtomAlign** 通过原子级对齐提升细粒度信息利用。 | 在多个分类与回归基准（Tox21、FreeSolv 等）上显著提升 3‑10% 的指标。 |
| 19 | **Molecular Diffusion Models with Virtual Receptors** | 在 **扩散模型** 中加入 **Virtual Receptor**（压缩的受体表示）以及 **蛋白语言嵌入**，解决药物‑受体尺寸差异导致的学习难题和推理慢的问题。 | - 虚拟受体保持 **群等变性**。<br>- 结合 **蛋白语言模型**（如 ESM‑1b）提升结构信息。 | 生成质量、计算速度均优于原始扩散模型，实验在 **PDBbind** 数据集上展示 20% 以上加速。 |
| 43 | **RetroGFN** | 将 **GFlowNet** 用于 **单步逆合成**，并结合一个 **可行性代理模型** 以在训练时鼓励模型产生多样且可实现的反应。 | - 通过 **概率流** 探索未见反应空间。<br>- 引入 **Round‑trip accuracy** 作为更贴合真实可行性的评估指标。 | 在 **USPTO‑50K** 上保持传统 top‑k 精度，同时在 **round‑trip** 上领先 10%+。 |

**共性**：三篇皆关注 **跨模态**（SMILES、图、蛋白序列） **对齐** 与 **生成/预测协同**，并通过 **新颖的对齐/压缩机制** 改善 **数据稀疏/尺寸不匹配** 的瓶颈。趋势上，**自监督/语言模型的预训练特征** 将继续渗透至药物发现流水线。

### 3. 强化学习（RL）效率、稳健性与层次结构
| 编号 | 论文 | 主要创新 | 关键技术 | 实验场景 |
|------|------|----------|----------|----------|
| 4 | **Boosting Soft Q‑Learning by Bounding** | 证明任何 **值函数估计** 可导出 **最优值函数的上下界**，并据此设计 **双向 Q‑更新**，显著提升收敛速度。 | 通过 **双侧界** 将已有的价值估计转化为更紧的目标函数。 | 在 MuJoCo 与 Atari 基准上提升 15‑30% 学习速率。 |
| 8 | **Breaking the Barrier** | 为 **随机平滑 (randomized smoothing)** 提供两种新算法 **S‑DQN**、**S‑PPO**，在保持鲁棒性保证的同时，大幅提升干净奖励。 | - 采用 **噪声注入 + 对抗训练** 的平滑技术。<br>- 引入 **Smoothed Attack** 评估鲁棒性。 | 在 **CartPole, LunarLander, Atari** 上对比最强攻击，奖励提升 2.16×；鲁棒性提升 2.13×。 |
| 7 | **Bidirectional‑reachable Hierarchical RL (BrHPO)** | 在层次强化学习中加入 **双向信息共享** 与 **互相响应机制**，解决子目标不可达导致的局部最优陷阱。 | - 采用 **Mutually Responsive Policies**；<br>- 通过 **双向可达性** 进行子目标重新规划。 | 在 **MiniGrid‑MultiRoom, Ant‑Maze** 等长期任务中超越 SOTA HRL 基线。 |
| 23 | **Reinforcement Learning with Intrinsically Motivated Feedback Graph** | 为 **失销库存 (lost‑sales inventory)** 设计 **Feedback Graph**，提供大量侧经验；并引入 **内在动机奖励** 引导探索。 | - 形式化 **Feedback Graph** 以降低样本复杂度。<br>- 结合 **乐观/悲观** 采样策略。 | 在 **Inventory Control** 仿真环境中实现 2‑3× 样本效率提升。 |
| 30 | **Preference Elicitation for Offline RL** | 将 **偏好学习** 与 **离线 RL** 结合，利用 **模型预测的轨迹** 生成偏好对，避免在线交互。 | - **Sim‑OPRL**：基于模拟回滚的偏好采样。<br>- **悲观** 处理 OOD；**乐观** 提升信息量。 | 在 **D4RL** 基准上取得与在线偏好学习相当的性能。 |
| 15 | **Combining Automated Optimisation of Hyperparameters and Reward Shape** | 发现 **超参数** 与 **奖励函数** 高度耦合，提出 **联合优化框架**（包括方差惩罚）来同步搜索。 | - 同时搜索 **PPO / SAC** 的学习率、折扣率、奖励形状等。 | 在 **HalfCheetah, Walker2d, AntMaze, FetchPick** 中 4/8 环境显著提升。 |

**共性**：这些工作聚焦 **样本效率（利用过去经验、侧经验或模型模拟）** 与 **对抗稳健性（随机平滑、价值界）**，并通过 **层次/双向信息流** 或 **内在动机** 打破传统 RL 的单向、数据稀缺限制。可预见的趋势是 **结合模型预测、图结构或价值界的多模态 RL** 将成为主流。

### 4. 联邦学习（FL）通信压缩与隐私防护
| 编号 | 论文 | 关键技术 | 贡献点 | 实验 |
|------|------|-----------|--------|------|
| 12 | **FedAQ** | **上行/下行自适应量化**（上行递减位数、下行递增位数），并在 **通信能耗约束** 下求解最优位宽。 | - 理论证明位宽随 **梯度/权重幅度** 的变化而最优。<br>- 经验上 **节能 66.7%**。 | 在 FEMNIST、Cifar‑10 等联邦基准上验证。 |
| 32 | **Enhancing FL with Adaptive Differential Privacy** | 基于 **客户端影响因子** 的
