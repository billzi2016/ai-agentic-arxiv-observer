# 2024-10-17 · cs.LG · Part 1/1

> 论文数：122 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑10‑17 cs.LG 当日研究动态报告**  
（共 122 篇论文，全文基于摘要原文，未添加任何推测信息）

---

## 1. 本日热点方向概览  

| 序号 | 方向 | 代表性论文（标题） | 关键关键词 |
|------|------|-------------------|------------|
| Ⅰ | **模型驱动的设计与分子/材料优化** | Cliqueformer、AgentDrug、Text‑guided Multi‑property Molecular Optimization (TransDLM) | functional graphical models、agentic workflow、LLM‑guided编辑、结构约束 |
| Ⅱ | **内容推荐‑用户黏性 / 多目标公平** | Algorithmic Content Selection and the Impact of User Disengagement、ManyFairHPO、Fairness‑Enhancing Ensemble in Water Distribution Networks | 多臂赌博、动态规划、modified demand elasticity、many‑objective fairness |
| Ⅲ | **可控生成与约束采样** | Controllable Generation via Locally Constrained Resampling、Coherent & deterministic constrained decoding（Sudoku、LLM‑detox） | 贝叶斯条件采样、局部因子化、全局约束满足 |
| Ⅳ | **联邦科学机器学习（SciML）** | Federated scientific machine learning for approximating functions and solving differential equations…、On‑device Federated Learning for Depression Detection (Reddit) | FedPINN、FedDeepONet、1‑Wasserstein 数据异构度、权重散度理论 |
| Ⅴ | **LLM 在科学工作流中的 agentic 应用** | AgentDrug、SBI‑RAG (Schema‑Based Instruction + RAG)、Integration of LLM + RL for Non‑Linear Reasoning、Preference‑Pretrained Transformer (PPT) | 多层次反馈循环、梯度‑基准目标、in‑context 偏好学习 |
| ⑥ | **Transformer 记忆/稀疏 & 参数效率** | An Evolved Universal Transformer Memory、AsymKV、LLM‑Rank、Quamba (SSM‑Quant)、Progressive Mixed‑Precision Decoding (PMPD) | 记忆网络 (NAMM)、键‑值不对称量化、图中心度剪枝、阶段式精度降低 |
| Ⅶ | **扩散模型在气象/时序预测中的多模态融合** | TCP‑Diffusion、Hiformer、Precipitation Nowcasting Using Diffusion Transformer with Causal Attention、SSD‑TS (State‑Space + Diffusion) | 变化感知 (ARP)、多模态环境编码、因果注意、线性 SSM 作为去噪骨干 |
| Ⅷ | **图神经网络的异构/同质挑战** | Addressing Graph Heterogeneity and Heterophily (H2SGNN)、GDeR（图数据修剪）、TGPA（图 Prompt Backdoor） | 局部独立滤波、图训练调试、原型‑驱动软剪枝 |
| Ⅸ | **公平‑多目标与模型选择** | ManyFairHPO、Fairness‑Enhancing Ensemble Classification in Water Distribution Networks、A Human‑in‑the‑Loop Fairness‑Aware Model Selection (ManyFairHPO) | 多目标公平、交互式人机决策、群体公平定义 |
| X | **时序/时间序列预测的解耦/混合模型** | Conditional Denoising Meets Polynomial Modeling (CDPM)、SSD‑TS、Fast Estimation of Partial Dependence Functions (FastPD) | 趋势‑季节解耦、扩散‑线性混合、树‑快速 PD 估计 |
| XI | **低概率/极端行为估计** | Estimating the Probabilities of Rare Outputs in Language Models、Limits to scalable evaluation at the frontier (LLM‑as‑Judge) | 重要抽样 vs 激活外推、评估偏差下限 |
| XII | **可解释性‑中间层 / Cohort 解释** | CohEx、TabSeq（特征排序）、Similarity‑Dissimilarity Loss for Multi‑label Supervised Contrastive Learning、Koopman‑based Temporal GNN解释 | 监督聚类生成 cohort、序列化特征排序、相似‑不相似损失、DMD/SINDy 解释 |
| XIII | **新理论视角** | Generation through the lens of learning theory、Theory on Score‑Mismatched Diffusion Models、Decoupled Straight‑Through Estimator、Ornstein‑Uhlenbeck Adaptation | Closure dimension、分数不匹配偏差、前向/后向温度解耦、噪声‑驱动学习 |
| XIV | **边缘/资源受限推理** | Quamba (SSM‑Quant)、Progressive Mixed‑Precision Decoding (PMPD)、LLM‑Rank (图‑中心度剪枝) | 8‑bit KV‑Cache、阶段式量化、结构化稀疏 |
| XV | **跨模态/多模态生成** | DPLM‑2 (多模态蛋白语言模型)、Arbitrarily‑Conditioned Multi‑Functional Diffusion (ACM‑FD) | 序列离散化 token、GP‑噪声、随机 mask 条件生成 |
| XVI | **应用侧突破** | CrystalX (全自动晶体结构分析)、Scaling Wearable Foundation Models (LSM)、Nutrition Coaching Agentic Workflow、ArrivalNet (公交到站预测) | 大规模可穿戴时序、行为科学‑LLM、二维时序分解 |

> **总结**：本日 cs.LG 领域呈现出 **四大宏观趋势**  
> 1. **从“预测”向“设计/优化”迁移** —— 通过结构化模型（Cliqueformer、AgentDrug、TransDLM）直接把黑盒预测转化为可解释、可约束的设计搜索。  
> 2. **效率‑可扩展‑隐私并行** —— 联邦学习、低位量化、混合精度、记忆网络以及 SSM‑based 加速共同塑造在资源受限设备（手机、边缘）上部署大型模型的可行路径。  
> 3. **多目标/公平‑解释‑可信评估的系统化** —— 多目标公平模型选择（ManyFairHPO）、 cohort 解释框架（CohEx）、低概率输出估计及 LLM‑as‑Judge 理论极限，为实际系统的安全、合规和透明提供方法论支撑。  
> 4. **多模态扩散与时序解耦** —— 气象、金融、医学等领域出现大量 **扩散+时序/分解** 的融合模型（TCP‑Diffusion、Hiformer、CDPM、SSD‑TS），标志着生成式 AI 正向高维、物理一致的预测任务渗透。

---

## 2. 代表性工作深度拆解  

### 2.1 模型驱动的设计与分子/材料优化  

| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **Cliqueformer: Model‑Based Optimization with Structured Transformers** | 首次将 **功能图模型（FGM）** 融入 Transformer，实现对黑盒目标函数结构的学习，以缓解离线 MBO（Model‑Based Optimization）中的分布漂移。 | 1）结构化图注意力捕获变量间依赖；2）无需保守/惩罚式约束；3）采用端到端训练的 **Clique‑former** 架构。 | 在化学分子设计、蛋白质工程以及基因设计等 5+ 任务上均超过当前最先进的 RL 与生成式 MBO 方法。 |
| **AgentDrug** | 将 LLM（Qwen‑2.5‑3B/7B）嵌入 **两层嵌套的迭代精炼循环**，外层提供基于梯度目标的属性提升指引，内层利用化学工具包的结构合法性反馈。 | 1）**Agentic workflow**：LLM ↔ cheminformatics 交叉迭代；2）显式 **梯度‑驱动目标** 代替纯提示；3）对单‑/多属性编辑均提供 **Loose / Strict** 两种评价阈值。 | 在 6 项单属性、8 项多属性编辑任务上，Qwen‑2.5‑7B 相比基线提升 20–30%。 |
| **Text‑guided Multi‑property Molecular Optimization with a diffusion language model (TransDLM)** | 首次将 **化学名称文本** 融入 **Transformer‑Diffusion** 生成框架，实现属性引导的 **离散扩散**。文本作为语义属性描述，避免外部属性预测器的误差累积。 | 1）使用 **标准化化学命名** 直接在扩散的噪声预测中注入属性信息；2）对结构相似度与属性提升进行双重优化。 | 在公开基准数据集上，结构相似度保持最高、属性提升领先 10‑15%。 |

**趋势洞察**：从“LLM 直接提示”向 **结构化反馈 + 目标梯度** 的 **agentic loop** 演进；图结构/文本属性被显式建模为 **约束/条件**，显著提升生成的可解释性与可靠性。

---

### 2.2 内容推荐、用户黏性与多目标公平  

| 论文 | 核心贡献 | 方法亮点 | 实验/发现 |
|------|----------|----------|-----------|
| **Algorithmic Content Selection and the Impact of User Disengagement** | 引入 **用户黏性状态模型**（k‑levels）到内容选择的多臂赌博框架，给出 **离线优化** 与 **在线学习** 两套算法。 | 1）针对 k‑level 用户离线 DP 采用 **O(k²)** 动态规划；2）在线学习提供 **无后悔** 保证；3）提出 **modified demand elasticity**（将再参与概率纳入需求弹性）。 | 在合成与真实数据上验证 **高摩擦**（低重新参与）虽降低整体收入，却在最优策略下提升用户黏性。 |
| **CohEx: A Generalized Framework for Cohort Explanation** | 系统化 **cohort‑level解释**，填补全局 vs 局部解释之间的空白。 | 基于 **监督聚类** 生成 cohort；正式定义 **cohort explanation 的期望属性**（可解释性、稳健性）。 | 通过实例展示在信贷、医疗风险等任务中提供了比传统 global/local 解释更具业务价值的洞察。 |
| **ManyFairHPO** | 把 **公平指标** 视为 **多目标**（MaO）问题，引入 **人机交互** 环路帮助决策者在冲突的公平目标之间做权衡。 | 1）使用 **Pareto 前沿探索** + 人类偏好可视化；2）在 **Law School Admissions** 案例中实现 **self‑fulfilling prophecy** 的风险缓解。 | 实验显示可在不显著牺牲准确率的前提下，显著降低 **race / gender** 失衡。 |
| **Fairness‑Enhancing Ensemble Classification in Water Distribution Networks** | 为 **基础设施**（漏水检测）定义 **protected group** 与 **group fairness**，并提出 **非可微 ensemble** 的公平提升方法。 | 通过 **后处理** 把公平约束嵌入到已有的 ensemble 决策中。 | 在实际水网仿真中实现公平指标提升 12% 以上且保持检测精度。 |

**趋势洞察**：内容推荐不再仅追求即时点击率，而是 **将长期黏性与公平约束共同建模**；cohort 解释提供业务层面的决策依据，**人机交互式公平多目标优化** 成为新范式。

---

### 2.3 可控生成与约束采样  

| 论文 | 核心贡献 | 方法亮点 | 评测 |
|------|----------|----------|------|
| **Controllable Generation via Locally Constrained Resampling** | 提出 **贝叶斯条件采样** 框架，对 **自回归模型** 生成的序列进行 **局部因子化** 并在全局约束下重采样。 | 1）从完整模型样本出发；2）构造 **局部独立分布**；3）使用 **bias‑correction + 重采样** 保证约束满足。 | 在 **LLM‑detox** 与 **数独** 两项任务中实现 **0% 违规**（数独 100% 正确），且超过 GPT‑4‑o 与 Gemini 1.5 的基线。 |
| **TabSeq** | 针对 **表格数据** 的特征异质性，提出 **基于聚类的特征序列化**（局部+全局排序），配合 **多头注意力去噪自编码器**。 | 通过聚类把相似特征放在相邻位置，降低噪声重建难度。 | 在抗体微阵列以及两个生物医学表格数据上均显著提升分类/回归性能。 |
| **Similarity‑Dissimilarity Loss for Multi‑label Supervised Contrastive Learning** | 解决 **多标签对比学习** 中正样本不明确的问题，提出 **Similarity‑Dissimilarity Loss** 自动对样本
