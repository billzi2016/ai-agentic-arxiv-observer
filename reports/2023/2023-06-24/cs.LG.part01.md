# 2023-06-24 · cs.LG · Part 1/1

> 论文数：38 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑06‑24 cs.LG 每日研究动态报告**  
（共38篇论文）  

---

## Ⅰ. 当日热点方向概览

| 热点方向 | 涉及篇目（序号） | 关键技术关键词 |
|----------|------------------|----------------|
| **图神经网络（GNN）创新与加速** | 1、6、12、31、34、27、30、24 | 聚合函数（GenAgg）、对抗对比学习（SP‑AGCL）、优化/泛化分析、几何嵌入（SPD）、模型压缩（PG‑k‑means）、KV‑Cache 重用（H₂O） |
| **大模型 / Transformer 在决策/强化学习中的应用** | 8、17、36、29、38、35、33 | Action Q‑Transformer、序列模型综述、Waypoint Transformer、非参数约束策略优化、Score‑Guided Planning、Diffusion‑based 天气集合、离线RL评估 |
| **隐私保护、去中心化与跨设备协同** | 9、20、30、27、31 | 差分隐私‑去中心化学习、移动‑云协同推理、KV‑Cache 重用、量化压缩、GNN 加速综述 |
| **可解释性与安全性** | 4、8、16、21、28、24、32 | 预训练 vs 元学习、Action Q‑Transformer 可视化、Dead‑end 规避、交叉验证噪声检测、随机数后门攻击、N‑BEATS 医疗预测、深度声明式网络梯度近似 |
| **高效数据利用（少样本、主动/合成、度量学习）** | 2、10、13、14、23、25、26、15、18 | 弱监督度量学习、主动模拟数据采集、GAN 合成数据、深度时间序列预测、任务亲和度提升、神经特征分解、结构化信息准则、结构学习调参、PurpleAirSF 气象数据集 |
| **生成模型在新场景的突破** | 19、35、28、30、34、37、38 | DiffDTM 双靶点分子生成、Diffusion‑based 天气集合、随机数后门攻击、Heavy‑Hitter KV‑Cache、SPD‑GNN、卷积式时间点过程、Score‑Guided Planning |

> **整体趋势**：  
> 1. **GNN 仍是跨领域热点**，从基础聚合算子（GenAgg）到几何嵌入（SPD），再到系统级加速（PG‑k‑means、H₂O）形成了完整的“算法‑理论‑系统‑硬件”链路。  
> 2. **大规模 Transformer 正从自然语言向决策/强化学习迁移**，伴随对**可解释性**（Action Q‑Transformer、N‑BEATS）和**安全性**（Dead‑end、随机数后门）需求的同步提升。  
> 3. **隐私/去中心化学习**和 **移动‑云协同推理** 显示出在资源受限、数据敏感的实际场景中的落地潜力。  
> 4. **数据稀缺与标签噪声** 仍是推动 **度量学习、主动采样、GAN 合成** 等技术的主要动力。  

---

## Ⅱ. 代表性工作细分

### 1. 图神经网络（GNN）系列

| 论文 | 核心贡献 | 方法/模型 | 实验/评测 |
|------|----------|-----------|-----------|
| **[1] Generalised f‑Mean Aggregation for GNN** | 提出 **GenAgg**，一种可参数化的通用聚合算子，覆盖 mean、sum、max 等所有标准聚合，并能在训练中学习最优聚合形式。 | 通过 f‑mean 框架对聚合函数空间进行数学刻画，使用可微分的参数化实现。 | 在节点分类、图分类等多任务上，将 GenAgg 替换原有聚合后，性能提升显著（多数任务提升 2‑8%）。 |
| **[6] Similarity Preserving Adversarial Graph Contrastive Learning** | 兼顾对抗鲁棒性与节点特征相似性，提出 **SP‑AGCL**：在对比学习中同时使用“相似性保持视图”和“对抗视图”。 | 采用两路对比损失： (i) 保持原图特征相似； (ii) 对抗扰动视图进行对比；并引入相似性正则化。 | 在 Cora、Citeseer、PubMed 等图上，对抗攻击下准确率提升 5‑12%，在噪声标签、异质邻居场景同样表现出色。 |
| **[12] Quantifying the Optimization and Generalization Advantages of GNNs Over MLPs** | 从 **信号‑噪声模型** 出发，给出 GNN 在优化与泛化上相较于 MLP 的 **定量优势**：学习信号的速率提升 $D^{q-2}$（$D$ 为节点期望度，$q>2$ 为 ReLU 幂次）。 | 两层 GCN 与等价 MLP 的梯度动力学分析；追踪信号学习与噪声记忆轨迹。 | 合成数据与真实网络数据实验验证理论预测，GNN 在低噪声、高度连通图上优势尤为明显。 |
| **[31] Survey on GNN Acceleration** | 系统梳理 **算法‑系统‑硬件** 三层面的加速技术，提供统一的 **taxonomy**（稀疏算子、采样、分布式、专用加速器等）。 | 对 150+ 论文做细粒度归类，评估加速比、能耗、精度损失。 | 通过对比多个基准（OGB、GraphSAGE、GAT）展示加速可达 10‑100×，并指出仍缺乏统一评测平台。 |
| **[34] Modeling Graphs Beyond Hyperbolic: GNNs in SPD Matrices** | 将图嵌入空间从欧氏/双曲提升到 **对称正定（SPD）流形**，利用 **SPD gyro‑calculus** 实现五大主流 GNN（GCN、GAT 等）在 SPD 上的等价实现。 | 构建 SPD‑4GNN 库，基于矩阵对数/指数映射保持流形几何。 | 在复杂拓扑图（如化学分子、社交网络）上，节点/图分类精度提升 3‑7% 超过 Euclidean/Hyperbolic 基线。 |
| **[27] Partitioning‑Guided K‑Means for Extreme Model Compression** | 解决 **Iterative Product Quantization (iPQ)** 中的 **空簇** 问题，提出 **PG‑k‑means**：预分配+慎重拆分+可选聚类合并三阶段改进。 | 通过分区预先保证每簇非空，以 8× 更少迭代完成空簇消除，随后合并稠密簇。 | 在 RoBERTa‑base 上的 GLUE 任务，模型压缩率相同的情况下，准确率提升最高 12%，空簇数量降低约 100 倍。 |
| **[30] H₂O: Heavy‑Hitter Oracle for Efficient Generative Inference of LLMs** | 观察到注意力计算中 **Heavy‑Hitters (H₂)**（少数高贡献 token）占主导，设计 **H₂O** 动态缓存淘汰策略，使 KV‑Cache 大幅截断。 | 将 KV‑Cache 抽象为子模优化问题，使用近似贪心算法保持近期 + H₂ token。 | 在 OPT‑6.7B/30B 上，实现 **吞吐提升 3‑29×**、延迟下降至 0.5‑0.6×（相对 DeepSpeed 等基线），且生成质量几乎无损。 |
| **[9] Generalizing Differentially Private Decentralized Deep Learning** | 将 **差分隐私** 嵌入 **去中心化深度学习** 框架，提供对 **Subgradient** 与 **ADMM** 两类协议的收敛证明。 | 每轮本地梯度加噪声、基于图拓扑的消息聚合；分析隐私预算 $\epsilon$ 与网络拓扑（度分布）关系。 | 在 CIFAR‑10、MNIST 分类任务中，隐私保护下的精度仅下降 1‑2%，且对图结构的敏感性低于阈值后基本不变。 |
| **[20] Mobile‑Cloud Inference for Collaborative Intelligence** | 通过 **特征张量** 分段推理，将前置网络部署在移动端，后端在云端完成深层推理，实现 **低延迟、低功耗、隐私保护**。 | 采用 **可压缩特征张量**（量化 + 吞吐感知编码）并配合 **带宽感知调度**。 | 在 ImageNet‑ResNet50、SpeechTransformers 场景中，端到端延迟下降 30‑45%，移动端功耗降低约 40%。 |

### 2. 大模型 / Transformer 在决策/强化学习中的突破

| 论文 | 关键贡献 | 方法/模型 | 实验/评测 |
|------|----------|-----------|-----------|
| **[8] Action Q‑Transformer** | 将 **Transformer Encoder‑Decoder** 融入 **Q‑learning**，解耦 **状态值** 与 **优势函数**，并使用 **action query** 产生可视化注意力。 | Encoder 输出状态值 $V(s)$，Decoder 用每个动作的 query 计算 $A(s,a)$；可视化 Attention 解释决策。 | 在 Atari 2600 8 款游戏中，部分游戏 (e.g. Breakout) 超越 DQN 基线，且注意力图清晰对应关键游戏对象。 |
| **[17] Large Sequence Models for Sequential Decision‑Making: A Survey** | 第一次系统化 **Transformer** 在 **RL** 中的研究进展，提供 **任务划分**（模仿学习、离线 RL、在线 RL）与 **模型分类**（纯 Transformer、Hybrid、RL‑aware）。 | 综述 70+ 论文，归纳 **Prompt‑Based RL**、**Decision Transformer**、**Trajectron++** 等。 | 通过对比实验（OpenAI Gym、D4RL），指出 **数据效率** 仍是瓶颈，提出 **混合结构** 与 **稀疏注意力** 为未来方向。 |
| **[36] Waypoint Transformer** | 为 **RvS（Reinforcement via Supervised Learning）** 引入 **中间目标（Waypoints）**，在 **Decision Transformer** 基础上显式替换子轨迹片段。 | 自动生成轨迹关键点，利用这些 waypoint 条件化 Transformer 生成动作序列。 | 在 **AntMaze Large**、**Kitchen Mixed** 等高难度离线 RL 基准上，最终回报提升 15‑30%，接近或超过 **TD3‑BC**、**CQL** 等 SOTA。 |
| **[29] Towards Optimal Pricing of Demand Response – Nonparametric Constrained Policy Optimization** | 提出 **非参数约束策略优化（NPC‑PPO）**，在 **RL** 中去除对策略分布的显式假设，实现 **闭式最优更新**。 | 基于 **Actor‑Critic**，使用拉格朗日乘子约束每步更新在 **KL** 范围内，并求解最优策略更新的解析式。 | 在两套 **需求响应** 场景（住宅、商业）中，策略收敛更快且账单波动更小，优于 **DDPG**、**PPO**。 |
| **[33] Offline Policy Evaluation with Adaptively Collected Data** | 对 **TMIS（Trajectory‑wise Marginalized Importance Sampling）** 在 **自适应采样** 环境下的误差上界进行 **实例依赖** 分析，提供 **最小化下界** 的理论保证。 | 通过 **高概率** 边界、**覆盖系数** 引入自适应数据的偏差度量。 | 在 **GridWorld**、**CartPole** 模拟实验中，误差在自适应采样情况下仍保持可控，优于常规 IS。 |
| **[38] Fighting Uncertainty with Gradients – Offline RL via Diffusion Score Matching** | 将 **Score‑Matching** 用于 **离线 RL** 的不确定性度量，直接学习 **数据距离梯度**（Score）并用于 **一阶规划**（Score‑Guided Planning）。 | 通过 **Diffusion Model** 训练数据分布的分数函数，结合 **梯度下降** 进行轨迹搜索。 | 在 **D4RL** 基准（AntMaze、HalfCheetah）上，较传统 **CQL**、**BCQ** 提升 5‑12% 回报，且收敛更快。 |

### 3. 隐私、去中心化与跨设备协同

| 论文 | 贡献要点 | 方法/模型 | 实验 |
|------|----------|-----------|------|
| **[9]**（已列） | 差分隐私‑去中心化学习，收敛证明；隐私‑精度-拓扑三方关系分析。 |
| **[20]**（已列） | 移动‑云协同推理，特征张量分段、压缩与安全性。 |
| **[30]**（已列） | KV‑Cache Heavy‑Hitter 机制，显著降低显存占用，兼顾生成质量。 |
| **[27]**（已列） | 通过 **PG‑k‑means** 解决量化压缩中的空簇，提升极端压缩下的准确率。 |
| **[31]**（已列） | GNN 加速全景综述，系统化算法‑系统‑硬件协同路径。 |

### 4. 可解释性、鲁棒性与安全性

| 论文 | 关键贡献 | 方法/模型 | 实验/评测 |
|------|----------|-----------|-----------|
| **[4] Is Pre‑training Truly Better Than Meta‑Learning?** | 首次使用 **
