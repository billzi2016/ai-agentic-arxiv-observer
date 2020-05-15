# 2020-05-11 · cs.LG · Part 1/1

> 论文数：25 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑05‑11  cs.LG（机器学习）每日研究动态报告**  
**共计 25 篇论文**  

---

## 一、热点方向概览  

| 方向 | 代表性论文 | 主要技术亮点 | 可能的应用场景 |
|------|------------|--------------|----------------|
| **联邦学习 & 分布式优化** | 1、16 | 迁移学习在 Federated NWP 中的预训练 / 基于算子拆分的 FedSplit，确保收敛到原问题的最优点 | 移动端键盘、IoT 设备、隐私保护训练 |
| **黑盒攻击与查询效率** | 4、2、21、22 | 低维子空间约束的 Spanning Attack / 多尺度 UCB（LP‑GP‑UCB） / 延迟感知的模型‑基强化学习 | 对抗安全评估、真实系统控制 |
| **图/超图结构学习** | 3、18、24 | 超图 **Line Expansion** 将顶点‑超边对映射为单图节点 / 环形 Reservoir 设计 / 抽象拓扑图 TOMA | 社交网络、推荐系统、机器人导航 |
| **序列模型与自然语言处理** | 5、1 | 多编码器层级注意力的 Spell‑Correction Transformer / 预训练词向量助力 Federated Next‑Word‑Prediction | 手机输入法、键盘纠错 |
| **特征选择、模糊/熵方法** | 6、11、13 | 基于模糊熵的特征筛选、bootstrap+模糊集合加权组合、在不完整信息下的 “Certain Predictions” 机制 | 生物医学特征挖掘、数据清洗 |
| **哈希检索与多核学习** | 7、8 | 语义相似度＋经验 KL‑散度的哈希损失 / SimpleMKKM 的平滑最小化求解 | 大规模图像检索、聚类 |
| **保结构物理系统建模** | 9、20 | **Taylor‑nets**：Taylor 系列+对称结构的辛网络 / 多层生成对抗的部分标签学习 | 天体力学、化学反应动力学 |
| **贝叶斯神经网络 & 不确定性** | 10 | 系统性比较不同先验对分类、OOD 检测的影响 | 医疗诊断、自动驾驶感知 |
| **因果推断 & 半监督 ITE** | 12 | **Counterfactual Propagation**：匹配+标签传播的首个半监督 ITE 方法 | 个性化医疗、营销策略 |
| **可逆网络 & 记忆高效训练** | 14、17 | 完全可逆 U‑Net（iUNet）与可学习上下采样 / 利用几何结构对网络进行剪枝（CupNet） | 3D 医学影像、几何模型压缩 |
| **时序信号（ECG）深度分割** | 15 | 将 1‑D 心电图映射到 U‑Net，结合低质量标签预训练和强正则化 | 移动健康监测 |
| **过程知识驱动的变更点检测** | 19 | PD‑CPD 将仿真+神经网络迭代优化，用于动态系统的关键点发现 | 医院急诊流、生产线监控 |
| **延迟感知强化学习** | 21、22 | Delay‑Aware MDP/Markov Game 的形式化定义与模型‑基/多智能体算法 | 机器人控制、车联网 |
| **布尔函数、鲁棒拟合** | 23 | 将单调布尔函数的 Influence 用于 MaxCon 搜索，提供新算法视角 | 计算机视觉鲁棒模型估计 |
| **开源工具与平台** | 25 | **deepSELF**：多模态信号的端到端深度学习工具箱，支持 1/2/3‑D CNN、RNN 等预训练模型 | 学术实验、跨模态研究 |

> **整体趋势**：  
> 1. **迁移学习+联邦学习** 正在向实际移动端任务渗透，强调在不增通信开销的情况下提升模型性能。  
> 2. **多尺度/局部多项式** 与 **低维子空间** 的思想被用于提升黑盒优化与攻击的效率，说明对“查询预算”仍是核心约束。  
> 3. **图结构的统一化与抽象**（Line Expansion、Ring‑Reservoir、TOMA）表明社区在寻求既保留高阶关系又降低计算复杂度的通用框架。  
> 4. **保结构物理建模**（Symplectic Taylor‑nets）与 **可逆网络** 体现了对 **数值稳定性** 与 **显存效率** 的持续关注。  
> 5. **不确定性建模** 与 **因果推断** 方向的工作凸显了机器学习向 **安全可靠** 与 **决策解释** 方向的转移。  

---

## 二、代表性工作详解  

### 1. 联邦学习与分布式优化  

| 编号 | 题目 | 核心贡献 | 方法要点 | 实验/数据 |
|------|------|----------|----------|-----------|
| 1 | **Pretraining Federated Text Models for Next Word Prediction** | 将 **预训练词向量** 与 **全模型预训练** 融入 Federated NWP，显著提升性能且不增加训练轮次或内存 | - 对比随机初始化 vs. 预训练词嵌入 vs. 整体模型预训练 → 联合微调 <br>- 采用 Stack Overflow 帖子数据集 | 在 Stack Overflow 数据上实现 **提升**（具体数值未给出），观察到中心预训练模型的表现随数据源变化而显著不同 |
| 16 | **FedSplit: An algorithmic framework for fast federated optimization** | 通过 **算子拆分（operator splitting）** 设计的 FedSplit 类算法，保证固定点即原优化问题的最优点，并给出收敛速率 | - 形式化分析过去的 Federated 方法的错误固定点 <br>- 提出两类基于 **ADMM / Douglas‑Rachford** 的拆分算法 <br>- 可容忍本地计算误差 | 小规模实验验证了收敛性与通信效率提升（细节略） |

**小结**：两篇工作分别从 **模型预训练** 和 **算法框架** 两个维度提升 Federated 学习的实用性，表明该领域正从“如何分布计算”转向“如何在保持隐私的同时提升模型表达”。

---

### 2. 黑盒攻击、零阶优化与延迟感知强化学习  

| 编号 | 题目 | 核心贡献 | 方法要点 | 实验 |
|------|------|----------|----------|------|
| 4 | **Spanning Attack: Reinforce Black-box Attacks with Unlabeled Data** | 引入 **低维子空间**（由未标记数据生成的 spanning set）约束扰动，极大降低查询次数，兼容软/硬标签攻击 | - 先对未标记数据做 PCA / 核化得到子空间 <br>- 在子空间内搜索对抗样本 <br>- 与已有黑盒攻击（e.g., ZOO、NES）组合 | 在 CIFAR‑10、ImageNet 上的查询效率提升显著 |
| 2 | **Multi-Scale Zero-Order Optimization of Smooth Functions in an RKHS** | 将 **局部多项式（Local Polynomial, LP）** 与 GP‑UCB 结合，形成 **LP‑GP‑UCB** 多尺度上置信上界，实现更紧的 **regret** 绑定 | - 对 Hӧlder 平滑函数在 RKHS 中的上界进行理论分析 <br>- 对 SE、Matérn、Rational‑Quadratic、Gamma‑Exponential 等核给出专属 Hӧlder 参数 <br>- 实验：合成函数 + CNN 超参数调优 | 在 Matérn 核下实现接近下界的累计 regret；在 CNN 调优任务中优于传统 GP‑UCB |
| 21 | **Delay-Aware Model-Based Reinforcement Learning for Continuous Control** | 定义 **Delay‑Aware MDP**，转化为加入延迟状态的标准 MDP，提出基于模型的 RL 框架 **DAMBRL**，在 Gym 与 MuJoCo 中显著提升样本效率 | - 使用已学模型预测多步延迟 <br>- 采用 **模型预测控制（MPC）** 进行规划 <br>- 通过延迟状态增强的 MDP 保持马尔科夫性 | 对比模型自由的 Off‑policy 方法，训练速度提升 2‑3 倍，延迟鲁棒性好 |
| 22 | **Delay-Aware Multi-Agent Reinforcement Learning for Cooperative and Competitive Environments** | 将 **Delay‑Aware Markov Game** 引入多智能体场景，使用 **集中训练/分散执行** 结构缓解非平稳性 | - 延迟信息在全局状态中共享 <br>- 采用多智能体版本的 **MADDPG** 进行训练 <br>- 在多智能体粒子、交通场景中验证 | 在存在 0.1s‑0.5s 动作/观测延迟时，性能下降 < 5%（显著优于基线） |

**小结**：本组工作围绕 **查询/信息预算**（黑盒攻击、零阶优化）以及 **系统延迟**（RL）展开，提出的 **低维子空间约束** 与 **延迟状态扩展** 成为提升真实系统可用性的关键技术。

---

### 3. 图/超图学习与抽象  

| 编号 | 题目 | 核心贡献 | 方法要点 | 实验 |
|------|------|----------|----------|------|
| 3 | **Semi-supervised Hypergraph Node Classification on Hypergraph Line Expansion** | 首次提出 **Line Expansion (LE)** 将超图转化为等价的 **simple graph**，使得现有图学习算法直接可用，且保留超图对称性 | - 将每个 **顶点‑超边** 对视作 “line node” <br>- 通过双射保持原始高阶关系 <br>- 统一多种已有超图展开为 LE 框架 | 在 5 个超图数据集上，准确率显著超过 SOTA 基线 |
| 18 | **Ring Reservoir Neural Networks for Graphs** | 将 **Reservoir Computing** 与 **环形拓扑** 结合，形成轻量、无需梯度的图嵌入模型 | - 隐层采用环形连接，保持周期性信息流 <br>- 只训练线性 readout层 <br>- 对比 GCN、GraphSAGE 等深层方法 | 在图分类基准（PROTEINS、NCI1 等）上表现更好且训练时间更短 |
| 24 | **TOMA: Topological Map Abstraction for Reinforcement Learning** | 生成 **抽象拓扑图** 代表 MDP，显著降低记忆和计算开销并提升探索效率 | - 学习抽象节点的 **Vertex Memory** 经验回放 <br>- **Planning‑to‑Explore**：利用抽象图引导探索未知状态 <br>- 抽象图本身可用于快速路径规划 | 在 Atari、Mini‑Grid 等环境中取得 SOTA 探索效果，内存消耗下降 70% |

**小结**：通过 **结构抽象**（LE、TOMA）或 **轻量化的循环 Reservoir**（Ring‑Reservoir），研究者正在努力让 **高阶图信息** 与 **计算资源** 之间取得更佳平衡，尤其适用于资源受限的边缘或实时系统。

---

### 4. 序列模型与自然语言处理  

| 编号 | 题目 | 核心贡献 | 方法要点 | 实验 |
|------|------|----------|----------|------|
| 5 | **Hierarchical Attention Transformer Architecture For Syntactic Spell Correction** | 提出 **多编码器‑单解码器** 结构，分别处理 1‑gram、2‑gram、3‑gram 字符输入，层次化注意力提升拼写纠错 | - 三个字符 n‑gram 编码器并行 <br>- 解码器中采用 **Hierarchical Attention** 融合三路上下文 <br>- 参数量仅为对手的 1/3，训练速度提升 ≈ 7.8× | 在 Samsung Research 提供的拼写纠错数据上，CER/WER/SER 分别下降 0.11%、0.32%、0.69% |
| 1 | **Pretraining Federated Text Models for Next Word Prediction** | （已在第 1 部分详述） | 通过 **预训练词向量** 与 **全模型预训练**，在 Federated 环境中提升 NWP | 同上 |

**小结**：在移动端文本输入的实际需求驱动下，**模型轻量化** 与 **预训练迁移** 成为提升用户体验的关键手段。  

---

### 5. 特征选择、模糊/熵方法与不完整信息  

| 编号 | 题目 | 核心贡献 | 方法要点 | 实验 |
|------|------|----------|----------|------|
| 6 | **Performance Optimization of a Fuzzy Entropy based Feature Selection and Classification Framework** | 系统评估 **理想向量计算、相似度分类器、模糊熵函数** 的组合，提出最优配置并证实对三类生物医学数据的鲁棒性 | - 9 种组合（3×3×3） <br>- 通过 **特征移除顺序** 实验比较 <br>- 与 **Correlation**、**ReliefF** 等 6 种经典过滤法对比 | 在 3 个公开生物医学数据集上，性能稳居前列且对特征删除最稳 |
| 11 | **A Novel Weighted Combination Method for Feature Selection using Fuzzy Sets** | 首次将 **Bootstrap** 与 **模糊集合** 结合，提出 **加
