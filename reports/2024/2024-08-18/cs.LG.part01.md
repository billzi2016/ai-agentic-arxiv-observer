# 2024-08-18 · cs.LG · Part 1/1

> 论文数：30 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑08‑18 cs.LG 当日研究动态报告  

**报告撰写原则**  
- 仅依据摘要内容进行阐述，严禁增添未出现的信息。  
- 所有专有名词、模型、数据集、方法名称均保留原英文拼写。  
- 用通俗的语言解释技术要点，使非专业读者也能领会核心贡献。  
- 对同一研究方向的论文先概括共性，再逐篇指出差异与亮点。  

---

## 一、热点方向概览  

| 方向 | 涉及论文（编号） | 研究动机/核心问题 |
|------|------------------|-------------------|
| **1️⃣ 公平‑域泛化** | 1 | 同时应对 **covariate shift** 与 **correlation shift** 并兼顾模型公平性。 |
| **2️⃣ 图神经网络 (GNN) 持续学习 / 联邦学习** | 6、8、16、21、22、23、24 | 处理 **图结构演化**、**数据异构**、**拜占庭攻击** 与 **公平/偏差** 等挑战。 |
| **3️⃣ 物理驱动机器学习 / PDE 求解** | 5、11、12、19 | 让神经网络在 **噪声**、**多尺度**、**参数化** 或 **可解释性** 场景下更可靠。 |
| **4️⃣ 大模型微调与参数高效适配** | 4、27、30 | 提升 **Supervised Fine‑Tuning (SFT)** 效率、降低 **parameter** 开销、探索 **无反向传播** 的信息传播方式。 |
| **5️⃣ 强化学习与任务规范化** | 17、18 | 将 **零阶优化** 与 **遗传算法** 融合，或利用 **线性时序逻辑 (LTL)** 提供更丰富的探索奖励。 |
| **6️⃣ 基础理论与训练动力学** | 9、19 | 用 **粒子模拟 / 力场** 或 **偏微分方程 (PDE)** 视角解释神经网络内部结构的自组织与稳定性。 |
| **7️⃣ 多模态学习与信息估计** | 7、13、14、25 | 设计 **互信息** 估计器、**多分辨率卷积**、**分子属性预测** 与 **Markov Random Field VAE**，提升跨模态建模能力。 |
| **8️⃣ 环境感知与低质量感知数据** | 2、20 | 对 **共享单车出行需求** 与 **细粒度空气质量** 进行时空预测，克服数据噪声与稀疏标签。 |
| **9️⃣ 可信性、偏差与幻觉消除** | 10、24 | 系统评估 **多模态大语言模型 (MLLM)** 的 **关系幻觉**，并提供 **bias discovery** 框架。 |
| **🔟 隐私保护与联邦学习噪声抑制** | 15、21 | 在 **差分隐私联邦学习 (DP‑FL)** 中利用 **预训练** 与 **归一化梯度聚合** 减轻噪声冲击。 |

---

## 二、代表性工作与详细解读  

### 1️⃣ 公平‑域泛化  
**共性**：均关注 **domain generalization**（从已知训练域到未知测试域的迁移），并在 **公平性**（group / individual fairness）上提出约束。  
- **[1] Learning Fair Invariant Representations under Covariate and Correlation Shifts Simultaneously**  
  - **核心贡献**：首次在同一框架下同时处理 **covariate shift**（特征分布变化）与 **correlation shift**（特征与标签关系变化），并在此基础上学习 **公平感知的不可变内容表示**。  
  - **方法要点**：先在潜在空间将数据分离为 **content** 与 **style** 两个因素；随后通过 **消除敏感信息**（如性别、种族）来得到 **fair‑invariant** 表征，同时保留尽可能多的非敏感信息。  
  - **实验**：在多个基准数据集上，同时提升 **分类准确率** 与 **group / individual fairness** 指标，超越现有最先进方法。  

**趋势**：未来研究可能进一步探索 **多维公平属性**、**跨任务共享不可变特征**，以及 **可解释的公平表示**。

---

### 2️⃣ 图神经网络的持续学习与联邦学习  

#### 2.1 持续学习（Continual Graph Learning）  
- **[6] E‑CGL: An Efficient Continual Graph Learner**  
  - **挑战**：图数据的 **时间演化** 与 **跨图相互依赖** 导致灾难性遗忘与计算瓶颈。  
  - **创新**：  
    1. **Replay + 双重采样**（节点重要性 + 多样性）缓解旧图信息遗忘。  
    2. **共享 MLP 与 GCN 权重**，在训练阶段绕过昂贵的 **message‑passing**，实现 **≈15.8×** 训练加速、**≈4.9×** 推理加速。  
  - **效果**：在四个图持续学习数据集上，平均忘记率降至 **-1.1%**，显著优于九个基线。  

#### 2.2 联邦图学习（Federated Graph Learning）  
- **[8] Federated Graph Learning with Structure Proxy Alignment (FedSpray)**  
  - **难点**：各客户端的 **标签分布不均** 与 **少数类邻居偏差** 阻碍节点分类的收敛。  
  - **方案**：每个客户端学习 **类‑wise 结构代理（structure proxies）**，服务器端对这些代理进行对齐，形成 **全局结构代理**；利用 **全局特征‑结构编码器** 生成 **软目标**，对本地 GNN 进行 **个性化正则**。  
  - **结果**：在四个真实数据集上显著提升收敛速度与分类精度，代码已公开。  

#### 2.3 异构图结构分布漂移（Heterophilic Graphs）  
- **[16] Leveraging Invariant Principle for Heterophilic Graph Structure Distribution Shifts (HEI)**  
  - **背景**：异质图往往混合 **同质** 与 **异质** 局部结构，传统 **Invariant Risk Minimization** 受限于数据增强。  
  - **方法**：通过 **无增强的潜在环境推断**，利用 **heterophily 信息** 构造 **环境变量**，实现 **不变节点表示**；理论上保证在结构分布漂移下的性能上界。  
  - **实验**：在多种基准与不同 GNN 骨干网络上均超越最先进方法。  

#### 2.4 联邦学习中的鲁棒聚合与拜占庭防御  
- **[21] Efficient Federated Learning against Byzantine Attacks and Data Heterogeneity via Aggregating Normalized Gradients (Fed‑NGA)**  
  - **核心思路**：对每个客户端的梯度先 **归一化**（去除尺度差异），再进行 **加权平均**。  
  - **理论**：在非凸损失下收敛至 **stationary point 的邻域**，在特定条件下可实现 **零最优差距**；时间复杂度为 **O(pM)**（p 为模型维度，M 为客户端数），显著低于传统鲁棒聚合。  
  - **实验**：在公开数据集上兼顾 **时间效率** 与 **收敛质量**，优于现有 Byzantine‑robust方法。  

#### 2.5 客户端接入与生产环境异质性  
- **[22] Seamless Integration: Sampling Strategies in Federated Learning Systems**  
  - **问题**：新客户端不断加入导致 **数据分布漂移** 与 **训练不稳定**。  
  - **提出**：系统性 **客户端抽样策略** 与 **可伸缩性/稳定性** 方案，案例基于 **光学质检图像**。  

- **[23] Addressing Heterogeneity in Federated Learning: Challenges and Solutions for a Shared Production Environment**  
  - **综述**：从 **非 IID**、**数据量不均**、**质量差异** 四个层面阐释异构性对 **制造业联邦学习** 的冲击，并评析 **个性化模型、鲁棒聚合、客户端选择** 等对策。  

#### 2.6 偏差发现工具  
- **[24] Say My Name: a Model's Bias Discovery Framework (SaMyNa)**  
  - **功能**：提供 **语义层面的偏差解释**（而非仅聚类），支持 **训练阶段** 与 **后置验证** 两种使用场景。  
  - **优势**：能够 **区分任务相关信息** 与 **无关偏差特征**，帮助开发者更有针对性地进行 **去偏**。  

**共性总结**：这些工作共同推动 **图模型在持续、联邦、异构、以及可信领域** 的可扩展性与鲁棒性。方法层面呈现 **从数据层面的 replay / proxy 对齐**，到 **模型层面的归一化聚合 / 结构代理**，再到 **理论层面的误差界与收敛分析** 的多维创新趋势。

---

### 3️⃣ 物理驱动机器学习与微分方程求解  

| 论文 | 关键技术 | 目标任务 |
|------|----------|----------|
| **[5] Enhanced BPINN Training Convergence in Solving General and Multi‑scale Elliptic PDEs with Noise** | 将 **Hamiltonian Monte Carlo (HMC)** 替换为 **SGD**，并使用 **Fourier‑feature MscaleDNN** 构建 **多尺度深度网络** | 提升 **Bayesian Physics‑Informed Neural Networks (BPINN)** 在噪声环境下对 **一般/多尺度椭圆 PDE** 的收敛性与计算效率 |
| **[11] Parameterized Physics‑informed Neural Networks for Parameterized PDEs (P²INNs)** | 在 **PINN** 框架中显式编码 **PDE 参数的潜在向量**，实现一次训练覆盖 **整个参数空间** | 解决 **设计优化、UQ** 等需要大量参数采样的场景，实现 **高精度、参数高效** 的求解 |
| **[12] GraphSPNs: Sum‑Product Networks Benefit From Canonical Orderings** | 将 **SPN** 与 **图结构** 结合，利用 **canonical ordering** 实现 **图的可加性与全局概率**，保持 **exact inference** | 生成 **化学分子图**，在 **可解释性** 与 **生成质量** 上竞争甚至超越不可求解的深度生成模型 |
| **[19] Understanding Transformer Architecture through Continuous Dynamics: A PDE Perspective** | 将 **Transformer** 层映射为 **连续 PDE 系统**，把 **self‑attention** 视为 **非局部算子**、**FFN** 为 **局部反应**，并将 **残差连接** 与 **LayerNorm** 解释为 **数值稳定子** | 为 **Transformer** 设计提供 **理论依据**，解释为何这些“技巧”不可或缺 |

**整体趋势**：  
- **物理先验** 与 **概率推断** 正在向 **多尺度**、**参数化**、**可解释** 的方向深化；  
- **数值分析视角**（如 PDE、SPN）为 **深度模型的可解释性与稳定性** 提供新工具。

---

### 4️⃣ 大模型微调、参数高效适配与新型训练范式  

| 编号 | 方法 | 亮点 |
|------|------|------|
| **[4] Threshold Filtering Packing (TFP)** | 在 **Supervised Fine‑Tuning** 中只将 **上下文相关** 的样本打包，且保持 **多样性** | 在 **GSM8K** (+7%)、**HumanEval** (+4%) 取得显著提升；在 **bias benchmark** 上提升 **公平性** 及 **预测准确度 15%** |
| **[27] NoRA: Nested Low‑Rank Adaptation** | 在 **LoRA** 基础上加入 **双层 SVD** 的 **内‑外 LoRA** 结构，外层固定、内层可调 | 参数更少、能够更精细地 **继承预训练权重**；在 **commonsense reasoning**、**vision‑language** 与 **subject‑driven generation** 上均优于传统 LoRA 系列 |
| **[30] Rethinking Deep Learning: Propagating Information without Backpropagation** | 完全不使用 **误差反向传播** 或 **梯度优化**，采用 **step‑function** 激活、**向量相似度计分** 的前向推理方式 | 在 **MNIST** 上达到约 **80%** 准确率，展示 **信息传播** 本身即可完成基础分类任务，提示 **非统计学习** 方向的可行性 |

**共性**：均聚焦 **降低微调成本**（计算、参数或数据需求）并 **提升公平/鲁棒性**；方法从 **样本打包策略**、**低秩适配结构** 到 **完全放弃梯度**，展示了 **微调范式的多元化探索**。

---

### 5️⃣ 强化学习：任务规范化与种群搜索  

| 编号 | 方法 | 关键创新 |
|------|------|----------|
| **[17] Ancestral Reinforcement Learning (ARL)** | 将 **Zeroth‑Order Optimization (ZOO)** 的梯度估计与 **Genetic Algorithms (GA)** 的种群多样性相结合；利用 **祖先历史** 进行梯度估计 | 理论上等价于对目标函数施加 **KL 正则化**，提升探索性与收敛稳健性 |
| **[18] Directed Exploration in RL from Linear Temporal Logic** | 将 **LTL** 形式化为 **Limit Deterministic Büchi Automaton (LDBA)**，再视为 **Markov reward process**；通过 **贝叶斯先验** 估计 LDBA 动态，产生 **内在奖励** 用于探索 | 在 **高维连续控制** 与 **表格化** 环境中显著提升稀疏奖励任务的学习效率 |

**趋势**：**任务描述语言**（如 LTL）和 **种群进化** 正在成为 **强化学习** 探索策略的有力补充，尤其适用于 **稀疏奖励** 与 **安全约束** 场景。

---

### 6️⃣ 基础理论与训练动力学  

| 编号 | 研究内容 | 主要发现 |
|------|----------|----------|
| **[9] Clustering and Alignment: Understanding the Training Dynamics in Modular Addition** | 通过 **2‑维嵌入** 的小网络学习 **模加** 任务，观察嵌入自组织为 **网
