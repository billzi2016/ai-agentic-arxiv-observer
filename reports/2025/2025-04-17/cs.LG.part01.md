# 2025-04-17 · cs.LG · Part 1/1

> 论文数：75 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑04‑17 机器学习（cs.LG）每日研究动态报告  

**报告撰写原则**  

- 仅依据各篇摘要中的信息进行归纳，严禁捏造。  
- 所有模型、数据集、方法名称均保留原英文写法，不做翻译。  
- 从宏观热点出发，先概括同一研究方向的共性，再逐篇点出各论文的独特贡献、技术细节、实验任务与应用场景。  
- 章节结构：  
  1. **热点方向概览**（安全 RL、联邦学习、图学习、跨模态大模型、科学计算等）  
  2. **代表性工作深度解析**（按方向分组，分别说明方法创新点、任务及实验）  
  3. **新颖方法亮点**（突出第一次出现的技术或理论）  
  4. **值得关注的趋势与未来方向**（从本日论文中提炼的研究走向）  
- 报告面向非专业读者，加入科普性解释，使核心贡献易于理解。  

---

## 1️⃣ 热点方向概览

| 方向 | 关注的核心问题 | 今日出现的关键论文 |
|------|----------------|--------------------|
| **安全强化学习 & 可信决策** | 在安全约束未知或稀疏的环境下，让 RL 代理学会辨别哪些行为会导致风险。 | TraCeS①、Evolutionary Policy Optimization④ |
| **联邦学习 & 数据质量 / 作弊防护** | 服务器难以准确获知每个客户端的真实数据量，导致聚合偏差，或出现后门攻击。 | FedDua⑥、DEPOSITUM⑜、FedX⑲、CollaPois③③ |
| **图神经网络与图学习** | 如何在保持模型表达力的同时提升训练/推理效率、实现更好的不确定性估计、或在大语言模型中测试图推理能力。 | Plain Transformers Can be Powerful Graph Learners⑨、Hierarchical VQ Graph Autoencoder⑲、Uncertainty Quantification with Shallow Ensembles⑭、GraphOmni⑮ |
| **跨模态大模型安全 & 对齐** | 多模态模型（视觉‑语言）在安全性、鲁棒性方面的隐蔽风险；通过提示、推理驱动的前置校正提升安全。 | VLMGuard‑R1⑰、Quantum‑Supported Adversarial‑Resilient AV Perception⑮ |
| **科学与工程中的机器学习加速** | 将深度学习用于化学动力学、洪水预报、特征选择等高维、稀疏或噪声数据的任务。 | ChemKANs⑦、Fine Flood Forecasts⑧、Kernel Ridge Regression for Hopfield Networks③、TimeCapsule⑲、ALT⑳ |
| **半监督 / 开集学习、对比学习新范式** | 充分利用未标记数据，同时检测未知类别，防止特征崩塌。 | Let the Void Be Void⑪、SkipAlign⑫ |
| **理论分析与算法收敛** | 对 SGD、梯度下降、隐式偏置、In‑Context Learning 等基本算法进行更宽松的收敛条件或几何解释。 | SGD with Relaxed Step‑Size⑬、Mirror, Mirror of the Flow⑮、Exact Learning Dynamics of ICL⑯ |
| **自监督 / 预训练新框架** | 通过压缩、对比、生成等自监督技术提升跨任务迁移与少样本学习。 | PSG‑MAE⑲、Bird‑MAE⑳、Mask‑Based Pre‑training（Bird‑MAE）⑱、MLP‑Friendly Graph Compression⑭ |
| **自动化机器学习 & 结构搜索** | 为大模型或 NAS 提供更高效的代理、蒸馏、或低位宽编译技术。 | Transferrable Surrogates⑲、Tilus⑲、Auto‑FEDUS⑲、NNTile⑲ |

以上八大方向基本覆盖了本日 75 篇论文的研究重点。下面逐方向展开，重点阐述每篇工作。

---

## 2️⃣ 代表性工作深度解析  

### 2.1 安全强化学习 & 可信决策  

| 编号 | 论文标题 | 核心贡献 | 方法细节 | 任务与实验 |
|------|----------|----------|----------|------------|
| **[1]** | *TraCeS: Trajectory Based Credit Assignment From Sparse Safety Feedback* | **安全模型**：在只提供二元安全标签（安全/不安全）的稀疏轨迹数据上，学习每一步的“安全分数”。 <br> **信用分配**：将整体安全标签分配到单步决策，形成时间步的安全得分。 | 1. 架构：基于序列模型（细节未明，但能输出每个时间步的安全分数）。 <br> 2. 将该安全模型嵌入安全 RL 的约束中，重新表述目标为在满足未知安全定义的前提下最大化奖励。 | 通过多种连续控制任务（如 MuJoCo）验证：在未知安全约束下能够满足安全性且提升奖励；展示了方法的可扩展性。 |
| **[4]** | *Evolutionary Policy Optimization* | **混合进化‑策略梯度**：结合进化计算（全局探索）与策略梯度（局部利用）解决 RL 的探索‑利用悖论。 | 1. 在进化阶段生成一批策略（基因），使用遗传算子进行全局搜索。 <br> 2. 在每代内部使用策略梯度对每个个体进行微调（利用）。 <br> 3. 共享经验池以提升样本效率。 | 在 Atari **Pong** 与 **Breakout** 上对比纯 PG 与纯 EC，EPO 显著提升策略质量并降低样本需求，表明在需要兼顾探索与精细调优的任务中效果突出。 |

**科普解释**：传统 RL 只靠梯度往最优方向爬，容易卡在局部最优；进化算法像在山谷中跳来跳去寻找全局最高点。EPO 把两者的“跳”和“爬”结合，使得算法像在山丘上先大步跳到高处，再细致地往顶峰爬。  

---

### 2.2 联邦学习、模型聚合与攻击防御  

| 编号 | 论文标题 | 核心贡献 | 方法细节 | 任务与实验 |
|------|----------|----------|----------|------------|
| **[6]** | *Local Data Quantity‑Aware Weighted Averaging for Federated Learning with Dishonest Clients* | **FedDua**：用客户端上传的梯度 **逆向推断** 客户端真实数据量，避免恶意客户端因虚报数据量导致的聚合偏置。 | 1. 服务器根据梯度的统计特征（幅度、方向）估计每个客户端的训练样本数。 <br> 2. 将此估计值作为加权系数进行 **Federated Averaging**。 <br> 3. 可无缝接入任何现有 FL 框架。 | 在三大基准（CIFAR‑10、FEMNIST、SVHN）上对比四种经典聚合方式，FedDua 在存在数据量虚报的情况下平均提升 **3.17%** 的全局模型精度。 |
| **[14]** | *Decentralized Nonconvex Composite Federated Learning with Gradient Tracking and Momentum* （DEPOSITUM） | **DEPOSITUM**：在去中心化 FL 中解决 **非凸复合目标**（含不可微正则）并加入 **动量** 与 **梯度追踪** 以降低通信成本。 | 1. **Proximal stochastic gradient tracking**，每个节点本地估计全局梯度。 <br> 2. 动量替代显式追踪变量，降低随机梯度方差。 <br> 3. 支持 **本地多步更新**，显著压缩通信。 | 通过理论分析得到 **O(1/ε²)** 的迭代复杂度；在真实数据集（CIFAR‑10、EMNIST）上实验表明相较于四种基准方法收敛更快、通信更少。 |
| **[31]** | *FedX: Adaptive Model Decomposition and Quantization for IoT Federated Learning* | **模型拆分+量化**：针对资源异构的 IoT 端设备，将全局模型**切分成子网络**并按设备能力分配 **不同位宽** 量化。 | 1. 服务器端完成子网络划分和量化（高位宽→高效，低位宽→轻量）。 <br> 2. 客户端只接收适合自身算力的子网络，减少本地计算与通信。 <br> 3. 使用正则化项在服务器端与本地数据上共同最小化损失。 | 在真实 IoT 场景（移动健康、资产跟踪）实验显示：量化时间提升 **8.43×**，本地计算 **1.5×**，端到端训练时间 **1.36×** 加速，并提供收敛理论保证。 |
| **[33]** | *A Client‑level Assessment of Collaborative Backdoor Poisoning in Non‑IID Federated Learning* | **CollaPois**：提出一种 **协作后门攻击**，在少数被控制客户端之间共享同一受污染的模型，使得全局模型在不显著下降原始性能的前提下学习到后门。 | 1. 预训练带后门的模型并分发给一组受害客户端。 <br> 2. 受控客户端在本地训练时产生的梯度倾向于该后门模型的低损失区域。 <br> 3. 攻击不依赖大规模恶意客户端，且在 **非 IID** 环境下更易成功。 | 在 MNIST、CIFAR‑10 等基准上，CollaPois 能在仅 **少量**（<10%）恶意客户端的情况下实现 **高成功率**，并且能规避现有防御（例如 Krum、Median）。 |

**科普解释**：在联邦学习里，每台手机（客户端）把本地模型梯度发给服务器聚合。若某些手机告诉服务器它们有 100 条数据但实际上只有 10 条，就会导致服务器给它们过大的权重，最终模型偏向这些不真实的数据。FedDua 正是通过“看梯度的大小”，估计真实的数据量，防止这类欺诈。  

---

### 2.3 图神经网络、图学习以及图‑大模型交叉  

| 编号 | 论文标题 | 核心贡献 | 方法特色 | 实验结果 |
|------|----------|----------|----------|----------|
| **[9]** | *Plain Transformers Can be Powerful Graph Learners*（PPGT） | **证明**：不需要复杂的 Graph‑Transformer 结构，**原始 Transformer** 通过三项极简改进即可在图任务上达到或超越高级 GT。 | 1. **L₂ attention** 替代点积注意力，用于度量向量幅度相似度。 <br> 2. **自适应 RMSNorm** 维持 token 幅度信息。 <br> 3. **MLP‑stem** 负责图的 **位置编码**（节点序号 → 向量）。 | 在 **Graph Expressivity Benchmark**、OGB、ZINC 等数据集上对比 **subgraph GNN、Higher‑order GNN**，PPGT 表现更佳，且实现代码极为简洁，易迁移到其他模态。 |
| **[21]** | *Hierarchical Vector Quantized Graph Autoencoder with Annealing‑Based Code Selection* | **VQ‑GNN 自动编码**：首次在图自监督学习中系统分析 **向量量化** 的 **代码本利用率** 与 **空间稀疏性** 两大痛点。 | 1. **Annealing‑based 编码策略**：训练早期广泛使用所有码本，后期逐渐聚焦最佳码。 <br> 2. **两层层次码本**：第二层捕获码之间的相似性，形成聚类结构。 | 在 **链接预测**、**节点分类**（Cora、PubMed、ogbn‑arxiv）上明显领先 16 种基线，尤其在大型稀疏图上提升 **10%+** 的 F1。 |
| **[14]** | *Uncertainty Quantification in Graph Neural Networks with Shallow Ensembles*（DPOSE） | **轻量不确定性估计**：利用 **浅层集合**（少量子网络）替代深度集合，显著降低计算成本，同时提供可靠的 **置信度**。 | 1. 将 **Direct Propagation of Shallow Ensembles (DPOSE)** 融入 **SchNet**（分子 GNN）。 <br> 2. 在 **QM9、OC20、Gold‑MD** 三大 DFT 数据集上评估。 | 在 OOD 样本（未见分子/材料）上不确定度更高，能够区分已知 vs 未知，表明 **DPOSE** 对提升 GNN 在材料科学中的鲁棒性具备实用价值。 |
| **[25]** | *GraphOmni: A Comprehensive and Extensible Benchmark Framework for Large Language Models on Graph‑theoretic Tasks* | **LLM‑图推理基准**：提供 **多种图表示**（邻接矩阵、序列化、JSON 等）与 **Prompting 策略** 的组合，系统评估 LLM 在自然语言描述的图任务上的表现。 | 1. 规模远超已有基准，涵盖 **图遍历、最短路、图同构** 等。 <br> 2. 通过 **强化学习** 框架动态选择最优序列化/Prompt。 | 实验显示 **Claude‑3.5**、**o4‑mini** 仍领先，然而在不同序列化或 Prompt 组合下表现波动显著，凸显 LLM 对图任务的 **“提示敏感性”**。 |

**科普解释**：传统图神经网络在每层都要遍历邻居，层数多了会导致“邻居爆炸”。**PPGT** 证明，只要把图节点当成普通的序列 token，使用普通 Transformer 并作三点小改（L₂ 注意力、RMSNorm、MLP‑Stem），就可以让 Transformer 本身直接学习图结构，摆脱繁复的图‑专用设计。  

---

### 2.4 跨模态大模型安全、对齐与提示优化  

| 编号 | 论文标题 | 关键贡献 | 方法概要 | 主要实验 |
|------|----------|----------|----------|----------|
| **[17]** | *VLMGuard‑R1: Proactive Safety Alignment for VLMs via Reasoning‑Driven Prompt Optimization* | **多模态安全前置校正**：在 **Vision‑Language Model**（VLM）输入阶段加入 **推理驱动的 Prompt 重写器**，在不改模型参数的情况下提升安全性。 | 1. 三阶段推理管线生成 **威胁标注数据**，训练 **重写器** 学会将潜在危险的图文输入改写为更安全的提示。 <br> 2. 采用 **Selective Skip**：只在高风险输入上触发重写。 | 在 **SIUO、VLM‑Bench、MM‑Safety** 三大基准上对 5 种 VLM（BLIP, CLIP‑VIT, etc.）进行评估，平均安全提升 **43.59%**，且对原始任务准确率影响甚微。 |
| **[15]** | *Quantum Computing Supported Adversarial Attack‑Resilient Autonomous Vehicle Perception Module for Traffic Sign Classification* | **混合量子‑经典
