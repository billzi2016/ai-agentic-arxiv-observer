# 2023-07-10 · cs.LG · Part 1/1

> 论文数：45 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑07‑10 cs.LG 每日研究动态报告  

本报告依据 arXiv 当日 45 篇 **cs.LG** 论文的标题与摘要，系统梳理了当日的研究热点、代表性工作、创新方法以及值得持续关注的趋势。为帮助非专业读者理解，每个技术点均给出通俗的解释；所有专有名词、模型、数据集均保留原文英文写法，避免信息失真。

---

## Ⅰ 总体概览  

- **主题分布**：本批次论文围绕 **（1）图机器学习与几何/公平建模**、**（2）跨表格/跨模态大模型预训练**、**（3）对抗鲁棒性与安全强化学习**、**（4）联邦学习、持续学习与公平**、**（5）可解释性、模型压缩与资源高效训练**、**（6）科学机器学习与物理建模** 六大方向。  
- **方法趋势**：① **微分方程/连续动力学** 与 **图神经网络** 的深度融合（GG‑ODE、Weighted‑PM）；② **扩散模型** 在安全防御、生成与约束采样中的多样化应用（ScoreOpt、SRDP、Geometric‑Diffusion）；③ **大模型预训练** 正从单表格向 **跨表格/跨模态** 演进（CM2）；④ **公平/隐私** 仍是联邦学习的核心驱动（FFALM、Fed‑CPrompt、DBFed）；⑤ **自适应网络结构** 与 **混合精度/位宽** 动态调度（Self‑Expanding NN、QBitOpt）受到关注；⑥ **可解释模型**（功能线性模型、SHAP@k）以及 **信息分解** 正在向工程化工具转化（LINFA、ECS、badgers）。

下面按主题展开，先给出该方向的共性概括，再逐篇介绍各论文的核心贡献、任务场景、实验数据及创新亮点。

---

## Ⅱ 热点方向一：**图机器学习 – 几何、隐私与公平的深度建模**  

### 1. 共性概括  
- **图神经网络（GNN）** 已成为多模态实体关系建模的主流工具。近期工作聚焦 **（a）几何嵌入空间的弹性表达**（如混合曲率、产品流形），**（b）跨环境/跨系统的共享物理规律**（ODE‑GNN），以及 **（c）隐私/公平约束**（联邦、对抗、因果反事实）。  
- 方法上普遍采用 **可微分的约束投影、正则化损失或对抗学习**，并在 **分子动力学、医学知识图谱、建筑空间建模、社交网络** 等真实场景进行验证。

### 2. 代表性工作及亮点  

| 编号 | 论文 | 关键技术 | 任务/数据集 | 创新点 |
|------|------|----------|------------|--------|
| **[1]** | **Generalizing Graph ODE for Learning Complex System Dynamics across Environments** (GG‑ODE) | **Neural ODE + GNN**；环境特定的潜在外部因子通过信息最小化与对比学习正则化 | 多体物理仿真（温度、重力等可变环境） | 通过共享 ODE 函数捕获共通物理法则；对每个环境学习独立外源因子；两种正则化提升稀疏环境预测的长时序精度。 |
| **[4]** | **Privacy‑Preserving Graph Machine Learning from Data to Computation: A Survey** | 综述 + 方法分类（隐私图数据生成、私密参数传输） | 各类图神经网络应用（CV、NLP 等） | 系统化梳理从 **数据层** 到 **计算层** 的隐私技术，提供统一的安全图学习框架展望。 |
| **[14]** | **Improving Heterogeneous Graph Learning with Weighted Mixed‑Curvature Product Manifold** (WEIGHTED‑PM) | **加权混合曲率产品流形**；利用拓扑特征自动调节每个子流形的权重 | 合成图、真实异构图（推荐、知识图谱） | 首次将 **不同几何成分的贡献度** 通过学习权重显式建模，显著降低几何失真并提升 **词相似、推荐、KG 嵌入** 等下游任务。 |
| **[15]** | **SAGC‑A68: a space access graph dataset for the classification of spaces and space elements in apartment buildings** | 数据集构建 + GAT 基线 | 68 套公寓建筑 3D 布局生成的 **access graph** | 为 **建筑空间功能/元素** 分类提供首个大规模图数据，加速 GDL 在建筑信息模型（BIM）领域的落地。 |
| **[10]** | **Multi‑modal Graph Learning over UMLS Knowledge Graphs** (MMUGL) | **多模态 UMLS 图 + GNN**；结点嵌入聚合后喂入序列模型 | MIMIC‑III 医疗记录 | 将 **统一医学语言系统（UMLS）** 的结构知识与多模态（实验室、文本）信息融合，提升对 **多次住院预测** 的准确性。 |
| **[20]** | **Interpreting and Generalizing Deep Learning in Physics‑based Problems with Functional Linear Models** | **功能线性模型（FLM）** 作为可解释的深度学习替代 | 固体力学、流体力学、输运问题 | 通过 **后置或前置** 训练方式，从深网提取稀疏核函数，实现 **可解释、OOD 泛化** 与原网络相当的精度。 |
| **[22]** | **On the power of graph neural networks and the role of the activation function** | 理论分析：**piecewise polynomial vs 非多项式激活** 对 GNN 表达能力的影响 | 构造根树对比实验 | 证明 **ReLU 等线性激活** 限制了有界 GNN 的判别能力；而 **sigmoid、tanh 等非多项式激活** 能在两层内区分任意深度根树，提示激活函数是提升 GNN 表达力的关键设计维度。 |
| **[40]** | **Towards Fair Graph Neural Networks via Graph Counterfactual** (CAF) | **因果图反事实选取** + 对抗式公平学习 | 合成与真实图数据集（节点分类） | 通过 **从训练数据中挑选真实可行的反事实**，避免生成不合理的扰动，显著提升公平性（统计与因果层面）且保持高准确率。 |
| **[41]** | **DBFed: Debiasing Federated Learning Framework based on Domain‑Independent** | **敏感属性显式编码** + 联邦去偏训练 | 三个真实数据集（金融、医疗等） | 在 **客户端本地** 加入公平约束，实现 **精准去偏**，在 Accuracy 与多项公平指标上均优于对比方法。 |

### 3. 小结  
- **几何视角**（Weighted‑PM）正在突破欧氏空间的容量限制，为 **异构/复杂图** 提供更自然的嵌入。  
- **跨环境动力学**（GG‑ODE）展示了 **共享 ODE 结构 + 环境特定外因子** 的强大泛化能力，预示未来在 **多系统、跨域仿真** 中的广阔应用。  
- **公平/隐私** 研究从 **统计约束**（FFALM、DBFed）向 **因果反事实**（CAF）迁移，说明 **公平性的因果解释** 将成为新标准。  

---

## Ⅲ 热点方向二：**跨表格/跨模态大模型预训练**  

### 1. 共性概括  
- **Tabular data** 在 Web、金融、工业等领域仍是最常见的数据形态，却缺乏类似 **BERT** 的统一预训练模型。  
- 关键挑战是 **跨表格**（不同 schema）之间的统一表示学习及 **大规模、参数高效** 的预训练框架。

### 2. 代表性工作  

| 编号 | 论文 | 方法/框架 | 关键创新 | 实验 |
|------|------|----------|----------|------|
| **[2]** | **Towards Cross‑Table Masked Pretraining for Web Data Mining** (CM2) | **语义感知 Tabular NN** + **Prompt Masked Table Modeling (pMTM)** | ① 构建真实世界跨表格数据集；② 统一编码异构表格；③ 用 **pMTM** 让模型在跨表格上进行掩码预测 | 在多个下游任务（表格分类、回归）上实现 **SOTA**，首次验证跨表格预训练的有效性。 |
| **[11]** | **Badgers: generating data quality deficits with Python** | 开源库 | 支持 **异常、漂移、类别不平衡等** 多模态数据质量缺陷自动生成；可用于 **AI/ML** 质量评估实验 | 代码与文档公开，便于 **AI 安全/质量** 社区快速复现。 |
| **[31]** | **SigOpt Mulch: An Intelligent System for AutoML of Gradient Boosted Trees** | **模型感知** 超参数优化平台 | 融合 **元学习 + 多保真** 优化；自动学习搜索空间，降低对用户专业知识的依赖 | 对 **GBDT** 在多个基准上的调参速度提升 2‑3 倍，显著超越通用黑盒调参系统。 |

### 3. 小结  
- **CM2** 开创了 **跨表格预训练** 的范式，预计未来会触发 **Tabular‑BERT** 级别的突破。  
- **badgers** 与 **ECS**（后文）等工具的出现显示 **数据质量/缺陷评估** 正在走向系统化、可编程化。  
- **Mulch** 证明 **模型感知的 AutoML** 能在传统树模型上取得显著提升，为 **行业化部署** 打下基础。

---

## Ⅳ 热点方向三：**对抗鲁棒性与安全强化学习**  

### 1. 共性概括  
- 对抗攻击与 **安全 RL** 仍是推动 **AI 可安全部署** 的核心研究。近来出现 **分数 (score) 基准的扩散防御**、**对抗生成模型的单步去学习**、以及 **安全探索的反例生成** 等技术。  
- 方法多聚焦 **测试时优化（ScoreOpt）**、**生成模型的梯度投影**、**扩散策略的状态重建**，并在 **CIFAR‑10/100、ImageNet、D4RL、机器人 UR10** 等基准上验证。

### 2. 代表性工作  

| 编号 | 论文 | 方法 | 任务/数据 | 亮点 |
|------|------|------|-----------|------|
| **[3]** | **Enhancing Adversarial Robustness via Score‑Based Optimization** (ScoreOpt) | **测试时基于分数 (score) 的优化**，直接把对抗样本向干净数据方向移动 | CIFAR‑10/100、ImageNet | 与现有扩散防御相比 **推理速度更快**，鲁棒性提升显著。 |
| **[19]** | **Gradient Surgery for One‑shot Unlearning on Generative Model** | **梯度投影至保留梯度的正交平面**（来源于多任务学习） | 生成模型（未指明） | 第一次提供 **理论可解释的单步去学习**，在保持生成质量的前提下实现高效删去指定样本影响。 |
| **[
