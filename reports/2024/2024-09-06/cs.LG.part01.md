# 2024-09-06 · cs.LG · Part 1/1

> 论文数：46 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑09‑06 cs.LG（机器学习）当日研究动态报告**  
（共 46 篇论文，按主题归类并对每篇核心贡献、方法亮点、实验场景进行详细阐述）

---

## 1. 不确定性量化、校准与可靠预测  

| 论文 | 核心贡献 | 方法特色 | 实验/应用 |
|------|----------|----------|-----------|
| **[1] Epistemic Uncertainty and Observation Noise with the Neural Tangent Kernel** | 将 **非零观测噪声（aleatoric noise）** 纳入 NTK‑GP 框架；首次给出 **后验协方差估计器**，从而可量化 **epistemic uncertainty**。| 只需在常规梯度下降训练后额外训练少量均方误差预测器，几乎不改变现有流水线。| 在合成回归任务上展示了不确定性估计的有效性。|
| **[9] CUQ‑GNN: Committee‑based Graph Uncertainty Quantification using Posterior Networks** | 通过 **Committee‑based Uncertainty Quantification (CUQ‑GNN)** 改进了 GPN 在节点分类上的不确定性度量，克服了 GPN 三条公理在实际数据中失效的问题。| 将 **标准 GNN** 与 **Normalizing‑Flow‑based Posterior Networks** 结合，可根据具体领域需求灵活调节不确定性属性。| 在常用节点分类基准上超越 GPN 与其他 UQ 方法。|
| **[15] Calibration of Network Confidence for Unsupervised Domain Adaptation Using Estimated Accuracy** | 提出基于 **目标域准确率估计** 的置信度校准方案，使得在 **无标签目标域** 中的模型输出概率更可信。| 先在源域上计算准确率，再通过 **线性映射** 将其转化为目标域的估计准确率；最小化估计准确率与置信度之间的差距。| 在多项标准 UDA 数据集上显著优于基于 importance weighting 的校准方法。|
| **[18] CoxKAN: Kolmogorov‑Arnold Networks for Interpretable, High‑Performance Survival Analysis** | 将 **可解释的 KAN** 融入 **Cox比例风险模型**，实现了 **高性能+可解释** 的生存预测。| KAN 通过少量**可微分的基函数**实现符号化表达，能够自动进行特征选择并输出显式的风险函数公式。| 在 4 个合成数据集和 9 个真实医学/基因组数据集上，C‑index 提升最高 4%，并显式揭示了生物标志物交互。|
| **[20] Enhancing Uncertainty Quantification in Drug Discovery with Censored Regression Labels** | 将 **Tobit（截尾）模型** 引入 **ensemble、Bayesian、Gaussian** 等不确定性框架，利用 **部分可得的阈值标签**（censored labels）提升药物发现阶段的预测可靠度。| 兼容现有不确定性估计方法，利用 **左/右截断信息** 训练更稳健的概率分布。| 在真实药物实验数据上证明，使用 censored 信息能显著降低预测误差并提升不确定性校准质量。|
| **[29] Exploiting Missing Data Remediation Strategies using Adversarial Missingness Attacks** | 首次针对 **缺失数据处理技术**（完整案例、均值填充、回归填充）设计 **对抗缺失攻击**，展示了模型在缺失机制被恶意设计时的脆弱性。| 通过 **双层优化**，上层攻击生成缺失模式，下层近似目标缺失处理的可微实现；在 **Twins** 数据集上成功将 ATE 符号翻转并放大至 10%。| 实验证明即使缺失比例低于 20%，亦能显著误导因果估计。|

**趋势解读**  
- **从“后验均值”向完整不确定性分布**（协方差、置信度）迁移，NTK、图网络与生存分析等多模态任务均在引入更细致的 aleatoric 与 epistemic 成分。  
- **利用不完整或部分信息**（censored labels、缺失数据）提升模型鲁棒性，显示出 **偏少标签情况下的概率建模仍有巨大潜力**。  
- **校准与评估方法** 正从单一指标转向 **跨域、跨任务的一体化框架**，如 UDA 校准与图不确定性量化的相互借鉴。

---

## 2. 鲁棒性、偏差与公平性  

| 论文 | 主要发现 / 方法 | 关键实验 |
|------|----------------|----------|
| **[13] Reassessing the Validity of Spurious Correlations Benchmarks** | 对现有 **spurious‑correlation** 基准进行系统性对比，提出 **三条有效性准则**；发现部分基准并不能真实反映方法的稳健性。| 在多个基准上评测 10+ 方法，展示“最佳方法在某基准上表现差” 的现象。|
| **[24] AGR: Age Group fairness Reward for Bias Mitigation in LLMs** | 构建 **年龄公平奖励（ARG）**，并提供 **年龄偏见的指令‑fine‑tuning 数据集**，通过 **RLHF** 降低不同年龄段的响应质量差距。| 在公开 LLM 与工业模型上，ARG 显著提升回答准确率并缩小年龄组间的性能差距。|
| **[27] Evaluating Fairness in Transaction Fraud Models** | 首次对 **交易欺诈检测** 进行系统公平性审计；提出 **归一化后** 的公平性度量，揭示 **代理特征**（如性别去除）并未削弱偏差。| 在公开合成数据集上验证公平度量的敏感性，并对不同公平策略进行对比。|
| **[41] Privacy‑Preserving Race/Ethnicity Estimation for Algorithmic Bias Measurement in the U.S** | 提出 **PPRE** 框架：结合 **BISG**、稀疏自报样本、**安全两方计算 + 差分隐私**，在不泄露用户信息的前提下实现种族/民族估计。| 在 LinkedIn 真实成员数据上演示了可用的公平性测量工作流。|
| **[42] Generalization vs. Memorization in the Presence of Statistical Biases in Transformers** | 在合成算法任务中系统化加入 **统计偏差**，发现 Transformer 会强依赖这些偏差导致 **OOD 泛化显著下降**。| 对比不同 Transformer 结构与正则化方式，统计偏差对泛化的负面影响量化。|
| **[5] Ultra‑imbalanced classification guided by statistical information** | 定义 **Ultra‑imbalanced Classification (UIC)** 场景（少数类样本仍然很多），通过 **信息论视角** 分析 loss 在极端不平衡下的行为，并提出 **Tunable Boosting Loss**。| 在公共与工业（金融欺诈）数据集上验证新 loss 的稳健性。|

**趋势解读**  
- **公平性评估从单一维度（性别、种族）扩展到年龄、交易业务等更细分的现实场景**。  
- **基准有效性审查** 正逐步成为方法论的前置工作，避免“伪提升”。  
- **隐私保护与公平性** 开始共生：PPRE 在保证隐私的前提下提供种族/民族信息，用于后续公平性审计。  
- **极端不平衡（ultra‑imbalanced）** 与 **统计偏差** 被正式建模为 **信息理论问题**，促使新 loss（Tunable Boosting）出现。

---

## 3. 高效训练、优化器与硬件加速  

| 论文 | 亮点 | 适用场景 |
|------|------|-----------|
| **[14] Fast Forwarding Low‑Rank Training** | 在 **LoRA** 等低秩微调设置中，引入 “Fast Forward” 阶段：复用最近一次优化器步长，直到在微验证集上 loss 不再提升。| 在多个大模型微调任务上可降低 **87% FLOPs**、**81% 训练时长**。|
| **[16] WarpAdam: A new Adam optimizer based on Meta‑Learning approach** | 在 Adam 中加入 **可学习的扭曲矩阵 P**（线性变换梯度），实现“元学习”层面的 **梯度畸变**，提升对不同数据分布的适配性。| 在图像、文本、时间序列等多任务上均表现出更快收敛与更好泛化。|
| **[32] Theory, Analysis, and Best Practices for Sigmoid Self‑Attention** | 理论证明 **sigmoid attention** 同样具备 **通用逼近** 能力；通过 **FLASHSIGMOID** 实现 **硬件感知、内存友好** 的实现，比 FLASHATTENTION2 在 H100 上快 17%。| 可直接作为 **softmax** 的 drop‑in 替代，在语言、视觉、语音多模态任务中保持或提升性能。|
| **[33] Accelerating Training with Neuron Interaction and Nowcasting Networks** | 通过 **图神经网络** 捕获神经元之间的连通性，改进 **Weight‑Nowcaster (WNN)** 为 **NiNo**，在 Transformer 等高维结构中仍能有效 nowcast 参数。| 在视觉与语言基准上提升 **Adam** 训练速度最高 **50%**。|
| **[30] Approximating Metric Magnitude of Point Sets** | 将 **metric magnitude** 的计算转化为 **凸优化**，提出 **迭代逼近** 与 **子集选择** 两大算法，使其在大规模数据上可用。| 可作 **神经网络正则化器** 与 **聚类准则**，在实验中验证了与 SGD 训练的 **generalization gap** 的相关性。|
| **[43] OPAL: Outlier‑Preserved Microscaling Quantization Accelerator for Generative LLMs** | 通过 **微尺度激活量化**（保留每块 4 个离群值）＋ **混合精度（5‑bit/3‑bit）**，配合专用 **FP 单元 + 向量化 INT 乘法器**，实现 **1.6‑2.2× 能效提升、2.4‑3.1× 面积缩减**，且 **perplexity 增长 <1**。| 针对 LLM **生成** 推理的硬件实现，适用于大模型部署。|
| **[44] Towards Narrowing the Generalization Gap in Deep Boolean Networks** | 引入 **逻辑跳连（skip）** 与 **空间保留采样**，显著提升基于 **1‑bit 逻辑门** 的深度网络在视觉任务上的性能。| 为 **硬件友好、低功耗 AI** 提供新选项。|
| **[45] Programming Refusal with Conditional Activation Steering** | 提出 **CAST**：在推理时检测激活模式，仅对特定敏感主题（如仇恨、成人内容）启用激活 steering，实现精细的 **拒绝/不拒绝** 控制。| 可用于内容审查、合规对话系统，且不需要权重微调。|
| **[37] CubicML: Automated ML for Large ML Systems Co‑design with ML Prediction of Performance** | 将 **机器学习模型** 用作 **系统性能预测代理**，在 **Meta** 超大规模推荐与语言模型训练中自动搜索并找到 **最优硬件‑算法配合**。| 在 73 B 参数广告推荐模型与 405 B 参数 LLM 上实现显著训练速度提升。|

**趋势解读**  
- **低秩微调 + 步长复用** 已成为主流的 **训练加速手段**（Fast Forward、NiNo）。  
- **优化器层面的元学习**（WarpAdam）显示出在跨域数据上更好的自适应能力。  
- **激活/权重量化的细粒度处理**（OPAL、CAST）在 **硬件层面** 与 **模型安全** 两条线索上同步发展。  
- **理论支撑**（sigmoid attention、metric magnitude）为新算子上板提供了 **可解释的保证**，并促使其快速进入工程实践。

---

## 4. 图结构、知识图谱与多视图学习  

| 论文 | 贡献摘要 | 关键实验 |
|------|----------|----------|
| **[6] The Role of Graph Topology in the Performance of Biomedical Knowledge Graph Completion Models** | 大规模 **生物医学 KG** 的拓扑特性（度分布、聚类系数等）与 **KG 完成** 精度之间的关联性系统性分析，提供 **公开预测与分析工具**。| 在多个公开生物医学 KG（药物‑靶点、疾病‑基因等）上验证拓扑‑性能映射。|
| **[9] CUQ‑GNN**（同上） | 关注 **不确定性** 在图任务中的表现，提供可调的 **后验估计**。| 与 GPN、其他 UQ 方法对比，展示更符合领域需求的置信
