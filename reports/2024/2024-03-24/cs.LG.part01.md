# 2024-03-24 · cs.LG · Part 1/1

> 论文数：23 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑03‑24 cs.LG 每日研究动态报告  

**总览**  
本日共收录 23 篇论文，涵盖 **图神经网络、知识引导机器学习、隐私保护与联邦学习、生成模型加速、可解释与公平学习、鲁棒性与不确定性量化、以及若干跨学科应用** 等热点方向。以下报告按照主题分块，先概括每个热点的共性与发展趋势，再逐篇阐释核心贡献、技术要点、实验设置及可能的影响，力求让非专业读者也能把握主要创新点。

---

## Ⅰ. 知识引导与科学建模（Knowledge‑guided Machine Learning）

### 1）代表性工作  
| 编号 | 论文标题 | 关键贡献 | 研究场景 |
|------|----------|----------|----------|
| **[1]** | **Knowledge‑guided Machine Learning: Current Trends and Future Prospects** | 系统梳理了 **KGML（Scientific Knowledge‑guided Machine Learning）** 的研究现状，提出了三大分类维度：①使用的科学知识类型（物理定律、结构约束等），②知识与模型的融合方式（约束、特征增强、后处理），③知识嵌入方法（软约束、硬约束、混合）。并给出环境科学中的若干典型用例（大气模型、海洋模拟等）。 | 环境科学、气候建模等需要兼顾物理一致性与数据驱动预测的领域。 |

### 2）关联工作  
- **[15] Systematic construction of continuous‑time neural networks for linear dynamical systems**：从 **LTI（Linear Time‑Invariant）** 系统的数学结构出发，直接构造 **连续时间神经网络（CT‑NN）** 的稀疏拓扑与参数，避免了传统的“从数据中学习结构”过程。该思路与 **KGML** 的“将领域知识硬编码进模型”理念高度吻合，展示了在**严格物理/工程约束**下的网络设计路径。  
- **[23] Stochastic parameter reduced‑order model based on hybrid machine learning approaches**：把 **卷积自编码器 + Reservoir Computing + Normalizing Flow** 组合，用于 **粘性 Burgers 方程** 的降阶建模。模型先用 **物理方程的降阶结构**（latent空间）再通过数据驱动的随机动力学捕捉残余误差，体现了 **“知识＋数据”** 的混合建模思想。

### 3）趋势与展望  
- **从后验校正向前向约束迁移**：未来 KGML 将更多采用硬约束或混合约束，使模型在训练早期就满足已知物理规律，提升**可解释性**与**泛化能力**。  
- **自动化知识抽取**：结合 **图谱（knowledge graph）** 与 **自监督预训练**，实现从文献或实验数据中自动抽取约束，降低人工标注成本。  

---

## Ⅱ. 图神经网络、图 Transformer 与自监督基础模型

### 1）共性概述  
本方向聚焦 **大规模图结构的高效表示学习**，核心挑战包括 **计算复杂度、跨域/跨结构的联邦协同、以及自监督预训练**。从 **[2]、[4]、[5]、[9]、[10]** 等论文可以看出三大技术趋势：

| 趋势 | 说明 |
|------|------|
| **① 参数共享与层级聚合**：在联邦场景（[2]）中，仅共享部分层的参数即可实现跨结构图的协同训练，显著降低通信开销。 |
| **② 稀疏/局部注意力**：**VCR‑Graphormer**（[4]）通过 **PPR（Personalized PageRank）** 采样产生每个节点的 Token 列表，仅对 Token 做多头自注意力，克服了传统 Graph Transformer **O(N²)** 的瓶颈。 |
| **③ 跨尺度知识融合**：**SSA‑GCN**（[5]）将 **语义特征（knowledge‑graph 视角）** 与 **结构特征（complex‑network 视角）** 通过 **cross‑attention** 融合；**AKBR**（[9]）则在 **R‑convolution** 核心上叠加 **feature‑channel attention**，实现 **端到端可学习的自适应核**。 |
| **④ 自监督预训练系统化**：**[10]** 提出基于 **微观/中观/宏观** 知识的 **9 类知识 + 25+ 预文本任务** 分类体系，为 **Graph Foundation Models（GFMs）** 的体系化发展提供了框架。 |

### 2）逐篇核心贡献

| 编号 | 论文标题 | 主要方法 | 任务 & 数据集 | 亮点 |
|------|----------|----------|---------------|------|
| **[2]** | **A Federated Parameter Aggregation Method for Node Classification Tasks with Different Graph Network Structures** | 提出 **FLGNN**：在每层分别共享参数（层级聚合），并在 **heterogeneous graph federation** 场景下验证；加入 **membership inference attack** 和 **差分隐私（DP）** 防御实验。 | 节点分类（Cora、PubMed 等真实图） | 在异构图结构下仍保持 **优异的分类准确率**，并通过 DP 将隐私泄露率显著降低。 |
| **[4]** | **VCR‑Graphormer: A Mini‑batch Graph Transformer via Virtual Connections** | 1）利用 **PPR** 生成每节点的 **token list**；2）引入 **结构/内容超节点** 形成 **Virtual Connection Ranking**，实现本地与全局信息的统一编码。 | 大规模图分类（OGB‑Products、OGB‑MolPCBA） | 取得 **近乎线性** 的显存/时间开销，同时在 **长程交互** 与 **异质图** 上表现优于传统 Graph Transformer。 |
| **[5]** | **Node Classification via Semantic‑Structural Attention‑Enhanced Graph Convolutional Networks** | 将 **knowledge‑graph‑style 语义特征** 与 **complex‑network‑style 结构特征** 通过 **cross‑attention** 融入 GCN。 | Cora、CiteSeer（节点分类） | 在 **隐私设置**（如数据加噪声）下仍保持高精度，证明对 **特征层面的鲁棒性**。 |
| **[9]** | **AKBR: Learning Adaptive Kernel‑based Representations for Graph Classification** | 引入 **feature‑channel attention** 以加权不同子结构的重要性，再基于 **R‑convolution** 计算 **自适应核矩阵**，直接作为 **Softmax** 分类器的输入，实现 **端到端** 学习。 | 多个标准图分类基准（PROTEINS, ENZYMES, MUTAG） | 在 **准确率** 与 **训练效率** 上均超越传统图核与多数 GNN 方法。 |
| **[10]** | **A Survey on Self‑Supervised Graph Foundation Models: Knowledge‑Based Perspective** | 归纳 **microscopic / mesoscopic / macroscopic** 三层次知识，对 **25+ 预文本任务** 进行系统化分类，并对 **多模态 GFM**（如 Graph Language Models）进行展望。 | 综述 | 为后续 **自监督 GNN 预训练** 提供统一语言与评估基准。 |

### 3）趋势解读  
- **稀疏注意力将成为主流**：PPR‑Token 与虚拟连接的思路显示，**离线图结构抽取 + 在线局部注意力** 能在保持表达力的同时显著降低计算资源。  
- **跨模态知识融合**：SSA‑GCN 的语义‑结构交叉注意力暗示，未来 **图+文本/图+知识图** 的统一表征将更受关注。  
- **自监督范式走向标准化**：基于 **[10]** 的知识层次划分，预计会出现 **“知识‑驱动的预文本库”**（类似于 BERT 的 MLM），帮助构建通用 **Graph Foundation Models**。

---

## Ⅲ. 隐私保护、联邦学习与机器学习可删（Unlearning）

| 编号 | 论文标题 | 方法亮点 | 场景 |
|------|----------|----------|------|
| **[2]**（已述） | **FLGNN** | 层级参数聚合 + DP 防御 | 联邦 Graph Neural Networks |
| **[11]** | **One Masked Model is All You Need for Sensor Fault Detection, Isolation and Accommodation** | 采用 **masked self‑supervised** 训练，在序列预测时随机掩蔽相当于“故障”，统一 **检测‑诊断‑纠正** 流程；在 **GE 海上风机** 与公开数据集上验证。 | 传感器故障（风电、工业 IoT） |
| **[18]** | **Partially‑Blinded Unlearning (PBU)** | 从 **贝叶斯视角** 推导 **log‑likelihood** 损失 + **Fisher 信息矩阵** 与 **L2** 稳定正则，实现 **只对目标类别** 进行信息删除，且不需要全体训练数据。 | 类别级机器学习模型的合规删减（GDPR） |

### 趋势与展望  
1. **“一模型多任务”**：如 **[11]** 所示，将 **mask‑based** 方式统一为检测、定位、修复三大任务，降低系统复杂度。  
2. **差分隐私 + 联邦协同**：**FLGNN** 证明在 **heterogeneous graph** 环境下仍能实现低泄露率，暗示 **联邦图学习** 将继续结合 **DP、Secure Multi‑Party Computation** 等技术。  
3. **机器学习可删的贝叶斯框架**：**PBU** 的优势在于 **只需要待删样本**，为 **法规遵从**（如欧盟《数据治理法》）提供了更高效的技术路径。  

---

## Ⅳ. 生成模型与时序预测的加速与新范式

| 编号 | 论文标题 | 关键技术 | 目标任务 | 实验/数据 |
|------|----------|----------|----------|-----------|
| **[3]** | **A Unified Module for Accelerating STABLE‑DIFFUSION: LCM‑LORA** | 结合 **Diffusion Synthetic Acceleration** 与 **GPU‑aware 优化**，在 **离散方向（Discrete Ordinates）** 问题上实现 **无条件稳定** 的加速；同时探索 **LCM‑LoRA**（Low‑Rank Adaptation）在大模型推理中的加速潜力。 | 科学计算（辐射输运）与大规模扩散模型推理 | 在 **光学厚度** 场景下显著提升收敛速度；GPU 实验显示 **推理延迟** 降低 30%‑40%。 |
| **[8]** | **A Transformer approach for Electricity Price Forecasting** | 纯 **Transformer**（无 RNN）捕获电价时间序列的长期依赖；使用 **EPF Toolbox** 进行公平对比，开源代码提升 reproducibility。 | 电力系统价格预测 | 在公开电价数据集上超过传统 ARIMA、LSTM、CNN‑based 方法，误差降低约 12%。 |
| **[9]**（已述） | **AKBR** | 端到端自适应核学习可视作 **在图分类中引入高效的“相似度推理”**，间接提升对 **离散结构** 的快速推断。 | 图分类 | 与基准模型相比提升 2‑4% 准确率，且推理时间与传统核方法相当。 |
| **[6]** | **Improving Demand Forecasting in Open Systems with Cartogram‑Enhanced Deep Learning** | 将 **cartogram（空间畸形映射）** 与 **Spatial‑Temporal Convolutional Graph Attention Network** 结合，解决 **新建自行车站点** 的预测冷启动问题。 | 公共自行车租还需求（首尔） | 引入 **batch attention** 与改进节点特征更新后，在 **长时间跨度（30‑60 天）** 的预测误差降低约 15%。 |

### 趋势解读  
- **加速“扩散‑类”模型** 正向两端伸展：**[3]** 在传统科学计算中使用 **Diffusion Synthetic Acceleration**，而在大模型推理中通过 **LoRA** 进行 **低秩适配**，体现了 **跨领域加速技术的迁移**。  
- **纯 Transformer 已能胜任时序预测**：**[8]** 的实验证实，仅依赖自注意力即可捕获电价等复杂序列的规律，对 **去除循环网络** 的趋势提供了实证。  
- **空间映射（Cartogram）+图注意力** 为 **开放系统**（如共享单车、共享单车）提供了 **冷启动** 解决方案，预示 **地理信息 + 图神经网络** 的进一步融合。  

---

## Ⅴ. 鲁棒性、可解释性与公平性

| 编号 | 论文标题 | 关注点 | 方法核心 |
|------|----------|--------|----------|
| **[13]** | **Subspace Defense: Discarding Adversarial Perturbations by Learning a Subspace for Clean Signals** | 对抗样本的 **低维子空间** 与 **干净
