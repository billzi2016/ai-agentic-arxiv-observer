# 2023-05-26 · cs.LG · Part 1/1

> 论文数：92 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑05‑26 cs.LG 当日研究动态报告  

**总体概览**  
本日共收录 92 篇 cs.LG（机器学习）论文，涵盖 **图学习、强化学习、跨模态学习、模型鲁棒性、优化与训练效率、组合/子模优化、理论学习分析、具体行业应用、可解释性与公平性** 等多个热门方向。以下报告按照 **热点方向 → 代表性工作 → 方法创新 → 发展趋势** 的结构进行系统梳理，力求对每篇论文的核心贡献、技术要点、实验设置与实际意义均有完整呈现，兼顾非专业读者的可读性。

---

## 1. 热点方向一：图学习与图结构建模  

| # | 论文题目 | 核心贡献与方法 | 实验与结论 |
|---|----------|----------------|------------|
| 1 | **Inductive detection of Influence Operations via Graph Learning** | - 提出 **归纳学习框架**：从内容特征与图结构抽取非特定于任何行动的指标；<br>- 采用 **图神经网络** 编码跨账号协同操作的抽象签名；<br>- 跨语言（俄、汉、伊朗）操作的 **跨任务泛化** 实验。 | 在俄罗斯/中国/伊朗三类已标注的干预图上，模型显著超越传统基于同构的检测（Transductive）方法，展示了 **跨域通用指示器** 的可视化解释。 |
| 12 | **Confidence-Based Feature Imputation for Graphs with Partially Known Features** | - 引入 **通道级置信度** 概念，针对缺失节点特征进行 **伪置信度**（基于最短路径）估计；<br>- 设计 **跨通道、跨节点扩散** 的特征填充机制，能够在 99.5% 缺失率下仍保持性能。 | 在多种公共图数据集（如 Cora、PubMed）上的半监督节点分类与链路预测任务均取得 SOTA，证明了高缺失率场景下的鲁棒性。 |
| 22 | **Graph Neural Convection‑Diffusion with Heterophily** | - 将 **对流‑扩散方程（CDE）** 融入 GNN，显式建模 **同质性（diffusion）** 与 **异质性（convection）** 两种信息流；<br>- 提出基于 CDE 的信息传播层，可自适应调节两者权重。 | 在 8 个异质图基准（如 Squirrel、Chameleon）上实现与最先进异质 GNN（H₂GCN、WRGAT）相当或更佳的节点分类准确率。 |
| 78 | **GC‑Flow: A Graph‑Based Flow Network for Effective Clustering** | - 用 **正态流（Normalizing Flow）** 替代 GCN 传播层，实现 **生成式图模型**，同时学习 **p(x|y)** 与 **p(y)**；<br>- 保留图卷积结构，输出高斯混合的嵌入空间。 | 在 Cora、Citeseer、Pubmed 等数据上保持 GCN 水平的分类精度，同时显著提升聚类的 NMI 与 ARI。 |
| 41 | **Levin Tree Search with Context Models** | - 将 **Levin 树搜索（LTS）** 与 **上下文模型**（来源于在线压缩）结合，证明 **LTS 损失在该模型下是凸的**；<br>- 替代神经网络策略，使用 **解析可优化的上下文模型**。 | 在 Sokoban、The Witness、24‑Puzzle 等搜索基准中，计算扩展次数比 LTS+NN 快数倍，尤其在 24‑Puzzle 上实现 **亚秒级求解**。 |
| 43 | **Theoretical and Practical Perspectives on what Influence Functions Do** | - 系统分析 **影响函数（Influence Functions）** 五大假设失效的原因；<br>- 提出 **参数发散** 对 IF 性能的根本限制，并给出 **微调少量影响样本** 可纠错的实证。 | 在 BERT 与 ResNet 上的文本/视觉任务中，使用少量有影响力样本的微调即可显著提升错误样本的预测准确率。 |
| 53 | **Adversarial Attacks on Online Learning to Rank with Click Feedback** | - 为 **OLTR** 设计算法级 **攻击策略**（针对 UCB、位置‑基模型、级联模型），实现 **O(T)‑级攻击代价**；<br>- 证明在点击反馈模型下可以让目标项被频繁展示。 | 在 合成与真实搜索日志上均可将目标项展示次数提升至 **T‑o(T)**，凸显 OLTR 在安全性上的薄弱环节。 |

### 趋势与展望  
- **归纳 vs 传递**：从传统的 transductive（图全体已知）向 **可推广到未见子图/新操作** 的归纳学习迁移。  
- **物理方程嵌入**：CDE、连续流网络（LFlows）等把 **偏微分方程** 直接映射到图信息传播层，提升对 **异质图** 的建模能力。  
- **生成式图模型**：GC‑Flow、Levin‑Context 等将 **生成式概率建模** 引入图学习，预示着 **图结构生成/采样** 的新方向。  
- **可解释性**：影响函数与攻击研究揭示了图模型在 **安全审计** 与 **因果溯源** 中的潜在风险，未来需要结合 **鲁棒训练** 与 **可解释框架**。

---

## 2. 热点方向二：强化学习（RL）与决策模型  

| # | 论文题目 | 创新点 | 关键实验 |
|---|----------|--------|----------|
| 3 | **Emergent Agentic Transformer from Chain of Hindsight Experience** | - 引入 **Chain‑of‑Hindsight** 重标记技术，将多个子最优轨迹按累计奖励排序；<br>- 训练 **自回归 Transformer**（Agentic Transformer, AT）在同一模型中学习 **目标回报** 与 **任务完成标记**；<br>- 实现 **从子最优数据中自我提升**。 | 在 D4RL 与 ExoRL 基准上，AT 的表现与 TD3、SAC 等 **TD/IL** 方法相当，且随模型规模增长表现持续提升。 |
| 7 | **Accelerating Value Iteration with Anchoring** | - 提出 **Anchoring** 加速机制（不同于 Nesterov），对 **Bellman 一致性** 与 **最优性** 操作均有效；<br>- 在 γ≈1 时获得 **O(1/k)** 收敛率，理论上接近下界。 | 与标准 VI、Gauss‑Seidel VI 对比，收敛速度提升约 2‑3 倍，且在实验的 GridWorld 与 Random MDP 中验证了 **近似 VI** 的同样加速。 |
| 9 | **The Curious Price of Distributional Robustness in RL with a Generative Model** | - 在 **RMDP**（分布鲁棒 MDP）框架下，给出 **TV 与 χ²** 两种不确定集的 **样本复杂度** 上界；<br>- 分析表明 **TV‑RMDP** 的样本复杂度**低于** 标准 MDP，而 **χ²‑RMDP** 则**远高于**。 | 采用 **Distributionally Robust Value Iteration**（基于生成模型）在 D4RL 环境中验证，说明 **不确定集形状** 决定学习难度。 |
| 17 | **Future‑conditioned Unsupervised Pretraining for Decision Transformer** | - 设计 **预训练任务**：使用 **未来轨迹的嵌入** 作为特权上下文来预测当前动作；<br>- 在无奖励、次优离线数据上实现 **自监督预训练**（PDT），后续可通过 **返回条件微调**。 | 在 Atari、MuJoCo 中，PDT 在子最优数据上显著超过基准 return‑conditioned DT，且在微调后可主动采样高回报行为。 |
| 34 | **Distributional Reinforcement Learning with Dual Expectile‑Quantile Regression** | - 同时学习 **expectile**（二次）与 **quantile**（一阶）回报分布，保持 **分布估计** 的完整性并避免 **分布坍缩**；<br>- 提供 **收敛至分布 Bellman 操作** 的理论证明。 | 在 Atari 100K 训练中表现与基于 Huber 的 IQN‑1 相当，但保持全分布信息，且对噪声更稳健。 |
| 56 | **Reinforcement Learning with Simple Sequence Priors** | - 将 **序列可压缩性** 作为先验，引入 **自回归模型** 与 **通用压缩算法** 两种简易序列先验；<br>- 基于信息论目标鼓励策略生成 **高可压缩序列**。 | 在 DeepMind Control Suite 中，提出的方法比 PPO、SAC 快 30%‑50% 收敛，并在噪声观测下表现更鲁棒。 |
| 68 | **A Model‑Based Solution to the Offline Multi‑Agent RL Coordination Problem** | - 首次提出 **离线多智能体协同** 的模型‑based 框架 **MOMA‑PPO**，在策略同意（SA）与细调（SFT）两阶段生成合成交互，用 **World Model** 提供虚拟环境。 | 在 MuJoCo 多智能体任务中，显著优于所有 **model‑free** 離線 MARL 方法，即使在 **部分可观测** 环境亦能收敛。 |
| 74 | **Self‑Supervised Reinforcement Learning that Transfers using Random Features** | - 用 **随机特征** 作为 **自监督奖励** 进行预训练，学习 **隐式长程动力学模型**；<br>- 通过 **模型预测控制** 在新任务上快速适配。 | 在 Manipulation 与 Locomotion 的新任务上，迁移学习比从头训练快 5‑10 倍，且不需要环境奖励标签。 |

### 趋势与展望  
- **从离线数据学习**：多数工作聚焦于 **无奖励或次优离线轨迹**（Chain‑of‑Hindsight、PDT、Random‑Feature SRL），显示出 **自监督预训练** 将是 RL 的重要突破口。  
- **分布鲁棒与安全**：RMDP 与分布式鲁棒性分析揭示 **不确定集形状** 对样本需求的根本影响，提示在安全关键系统中需精心设计不确定性模型。  
- **算法加速理论**：Anchoring‑VI、Accelerated VI 以及对 **Bellman误差** 的新界提供了 **最优收敛率** 的理论指引，未来可能与 **深度值函数逼近** 结合。  
- **生成式/模型‑基**：MOMA‑PPO 与 **World Model** 的结合表明 **模型‑基离线 RL** 有望解决 **协同** 与 **稀缺交互** 的瓶颈。

---

## 3. 热点方向三：跨模态、结构化与大规模预训练  

| # | 论文题目 | 方法亮点 | 实验重点 |
|---|----------|----------|----------|
| 4 | **LANISTR: Multimodal Learning from Structured and Unstructured Data** | - **Attention‑based** 框架同时处理 **语言、图像、结构化（表格/时间序列）**；<br>- **Masking‑based** 预训练跨模态和单模态；<br>- 引入 **相似度多模态遮蔽损失** 学习跨模态关系。 | 在 MIMIC‑IV（医疗）与 Amazon Review（电商）两大真实数据集上，0.1%/0.01% 标注数据的微调精度分别提升 **AUROC+6.6%** 与 **Accuracy+14%**。 |
| 6 | **Structured Latent Variable Models for Articulated Object Interaction** | - 采用 **Neural Statistician**（结构化潜变量）对 **门** 视频进行上下文‑实例分离；<br>- 预训练后在 **门属性（左右、尺寸、角度）** 预测任务上超越无上下文基线。 | 在视觉 Bandit 开门实验中，使用 NS 编码的策略比基线拥有更低 regret，展示了 **层次潜变量** 对 **动作预测** 的帮助。 |
| 10 | **A Multi‑Resolution Physics‑Informed Recurrent Neural Network** | - 使用 **Fast Wavelet Transform** 将 sEMG 与关节运动信号分层；<br>- 在每层使用 **GRU** 进行递进式微调，实现 **物理约束**（动力学平衡）并保留信息。 | 在 实验受试者的肘关节运动预测上，比单尺度 GRU 误差降低约 15%，并成功估计符合生理的肌肉参数。 |
| 13 | **Set‑based Neural Network Encoding Without Weight Tying** | - 设计 **SNE**，利用 **Set‑to‑Set / Set‑to‑Vector**
