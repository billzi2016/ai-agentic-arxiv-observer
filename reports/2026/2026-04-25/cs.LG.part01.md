# 2026-04-25 · cs.LG · Part 1/1

> 论文数：34 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑04‑25 cs.LG 研究动态报告  

> **报告目的**：对当日 34 篇 cs.LG （机器学习） arXiv 论文进行系统梳理与解读，帮助科研工作者、产业界以及非专业读者快速把握本日热点、代表性工作、创新方法以及未来趋势。  
> **撰写原则**：全部信息来源于论文摘要，未经证实的推断、猜测均已剔除；专有名词、模型、数据集、算法名称等均保留原英文形式；内容力求信息密度高、解释通俗、结构清晰。

---

## 1️⃣ 本日热点概览

| 热点方向 | 涉及篇数 | 关键关键词 |
|----------|----------|------------|
| **基础模型与跨模态/跨领域适配** | 5（EEG/ECG foundation models, multimodal federated learning, CLMM, CondI） | *EEG foundation, ECG foundation, channel adaptation, multimodal missingness, contrastive learning* |
| **评估方法、可靠性与统计稳健性** | 6（ProEval, Unstable Rankings, A Tale of Two Variances, Active‑learning with noisy oracles, In‑Context Learning interference, Process Supervision of Confidence Margin） | *主动评估、贝叶斯层次评估、方差峰值、噪声标注、上下文干扰、置信度校准* |
| **药物发现与分子交互建模** | 4（HBGSA, h‑MINT, CombiMOTS, Dual‑target generation） | *氢键图、层次分子交互、Pareto MCTS、合成可达性* |
| **大语言模型（LLM）运行时、推理与交互** | 6（Scaling MoE inference, LayerNorm removal, Revision‑Absorber, RLCM, GIFT, GAZE） | *Mixture‑of‑Experts, LayerNorm 替代, 可逆执行, 置信度边际, 在线RL, 医学 VLM* |
| **系统与硬件加速** | 3（CUDA Tile 对比、Hybrid JIT‑CUDA Graph、Two‑block Structured Hadamard Rotations） | *CuTile、CUDA Graph、结构化随机旋转* |
| **强化学习与安全性** | 3（CODA, GIFT, V‑GRPO） | *离线多智能体协同、全局稳定性、变分 GRPO* |
| **理论与方法创新** | 3（Layer Separation for Cross‑Entropy, GeoCert, When Context Sticks） | *层分离优化、几何认证、上下文粘性* |
| **应用驱动的机器学习** | 4（EEG/ECG 心脏疾病筛查、心率活动识别、交通事故风险、难民匹配） | *结构性心脏疾病、人体活动、交通安全、难民安置* |

> **整体趋势**：  
> 1. **基础模型的迁移与适配**仍是主流，尤其围绕**异构数据（不同电极布局、不同模态）**的通用化问题。  
> 2. **评估可靠性**受到关注：从生成式 AI 的主动评估，到贝叶斯方法在小样本下的不稳定排名，再到真实噪声标注对主动学习的冲击。  
> 3. **药物发现**从单一目标转向**双目标、结构化化学上下文**（氢键、片段重叠）。  
> 4. **LLM 系统化**方面，**可逆/可修正执行**、**置信度校准**和**多专家（MoE）推理的通信瓶颈**成为新焦点。  
> 5. **硬件层面的编程抽象**（CuTile、Hybrid JIT‑CUDA Graph）正尝试让高性能实现更易于部署。  

---

## 2️⃣ 基础模型与跨模态/跨领域适配

### 2.1 代表性工作

| 编号 | 论文标题 | 主要贡献 |
|------|----------|----------|
| **[1]** | *Channel Adaptation for EEG Foundation Models* | 对四种 **EEG 通道适配** 方法（Conv1d 投射、Spherical Spline Interpolation、源空间分解、Riemannian Re‑centering）在 **5 种预训练基模**（5 M–157 M 参数）与 **5 项下游任务** 进行系统基准测试。发现 **刚性 montage 模型**（BENDR、Neuro‑GPT）必须外部适配，而 **灵活模型**（EEGPT、CBraMod）在微调时自行适配但在冻结编码器时仍受益于外部方法。提供 **架构‑依赖的最佳适配策略**（如 Conv1d 对 BENDR 最佳）。实验显示 **5 M 参数 CBraMod** 能在 4/5 数据集上跑赢 31 倍更大的模型，验证“小模型+特化结构”可匹配大模型。 |
| **[24]** | *Domain‑Adapted Fine‑Tuning of ECG Foundation Models* | 将 **公开的 ECG 基模**（ECG‑FM）在 **EchoNext** 心脏超声标注数据上进行 **自监督域内适配**，随后 **选择性监督微调**。在 **6 项结构性心脏病（SHD）** 多标签任务上获得 **macro‑AUROC 0.8509**、**macro‑AUPRC 0.4297**，并通过 LoRA、Mixture‑of‑Foundations 等尝试证实 **单一自适配模型**仍最优。此工作验证了 **跨模态（ECG→Echo）** 基模迁移的可行性，并给出 **高效参数‑经济的适配流程**。 |
| **[4]** | *Conditional Imputation for Within‑Modality Missingness in Multi‑Modal Federated Learning* | 在 **临床 MMFL** 场景中，针对 **同模态内部缺失**（传感器间歇、采样不规则）提出 **CondI**：基于 **条件扩散模型** 两阶段（缺失时序插值 → 模式提取与特征对齐）。在 **PTB‑XL、SLEEP‑EDF、MIMIC‑IV** 三个真实数据集上表现与最先进基线持平，展示了 **显式数据插补** 能提升跨机构协作的稳健性。 |
| **[13]** | *Contrastive Learning for Multimodal Human Activity Recognition* | 通过 **CLMM** 框架解决 **多模态传感器数据** 与 **标注稀缺** 的矛盾：① 使用 **CNN‑DiffTransformer** 捕获跨模态共享特征；② 引入 **Hard‑positive 加权** 增强梯度；③ 采用 **双支路 + 质量引导注意力** 捕获模态特有信息；④ **主‑辅协同训练** 融合两类特征。三大公共数据集实验显示 **准确率与收敛速度均显著超越** 现有方法。 |
| **[19]** | *Layer Embedding Deep Fusion Graph Neural Network* | 针对 **低同质图**（heterophily）和 **长程依赖** 问题，提出 **LEDF‑GNN**：① **LEDF 操作** 非线性融合多层嵌入，缓解深层信息稀释；② **双拓扑并行策略（DTPS）** 同时使用原始图与重构图，实现 **结构‑语义协同优化**。在同质/异质引用网络以及图像基准上均取得 **SOTA** 表现，验证方法对 **高噪声、异构图** 的通用性。 |

### 2.2 共性与创新点

| 维度 | 共性 | 差异与亮点 |
|------|------|------------|
| **数据异构** | 均处理 **跨模态/跨电极布局** 的不一致性（EEG、ECG、传感器、图结构） | **[1]** 重点在 **通道适配方法比较**，提供了 **架构‑对应最佳方法** 的实证指引；**[24]** 强调 **自监督域内适配** 对心电→超声的迁移；**[4]** 通过 **条件扩散模型** 完整补全缺失时序；**[13]** 关注 **标签稀缺** 场景；**[19]** 关注 **图结构异质性**。 |
| **模型规模** | 大多数基模均在 **数百万‑上亿参数** 之间，且 **小模型（5 M）** 能在特定任务上匹配或超越更大模型 | **[1]** 的 **CBraMod (5 M)** 证明“模型紧凑+EEG专用结构”可压倒 31× 更大的模型；**[24]** 通过 **LoRA** 等参数高效微调实现 **性能保持**。 |
| **适配策略** | **外部适配**（如插值、重新中心）与 **内部微调**（冻结 vs. 可训练）均被系统评测 | **[1]** 指出 **刚性模型** 必须外部适配，而 **灵活模型** 在 **冻结** 环境下仍需外部帮助；**[24]** 进一步展示 **自监督域适配 + 选择性微调** 的双层策略。 |
| **评估方式** | 使用 **大量随机种子**（10–15）与 **跨任务基准**，确保结论的统计稳健性 | **[1]** 在 **5 tasks × 2 regimes × 10–15 seeds** 的大规模实验设计，为后续基模评估提供模板。 |

### 2.3 对产业和科研的意义

- **医疗 AI**：EEG/ECG 基模的跨电极适配直接降低了跨医院部署的成本，促进 **实时脑电诊断** 与 **心电筛查** 的普及。  
- **联邦学习**：CondI 展示了在 **数据隐私约束** 环境下，仍能通过 **条件扩散** 恢复缺失数据，提高模型鲁棒性。  
- **物联网与可穿戴**：CLMM 通过 **对比学习** 弱标注场景下提升 **活动识别** 准确率，对智能家居、健康监测有直接落地价值。  
- **图机器学习**：LEDF‑GNN 为 **社交网络、分子图、知识图谱** 等低同质数据提供了更可靠的节点分类方案。  

---

## 3️⃣ 评估方法、可靠性与统计稳健性

### 3.1 代表性工作

| 编号 | 论文标题 | 创新点 |
|------|----------|--------|
| **[2]** | *ProEval: Proactive Failure Discovery and Efficient Performance Estimation for Generative AI Evaluation* | 采用 **预训练高斯过程（GP）** 作为 **性能分数的代理模型**，将 **性能估计** 视为 **贝叶斯积分（BQ）**，将 **故障发现** 视为 **超水平集采样**。理论证明 **GP‑BQ** 是 **无偏** 且 **有界**，实验显示在推理、对齐、安全基准上 **8–65×** 采样量即可达到 **1%** 误差，同时发现更多多样化失败案例。 |
| **[3]** | *Unstable Rankings in Bayesian Deep Learning Evaluation* | 在 **小样本** 条件下展示 **贝叶斯深度学习** 方法的 **排名不稳定**（如 MCD vs Ensemble），并提出 **层级贝叶斯模型** + **最小可检测差异 (MDD) 曲线** 用于评估 **给定训练规模是否足以检测差异**。六种方法、五个回归数据集的实验表明 **低数据** 场景必须采用 **不确定性感知评估**。 |
| **[5]** | *A Tale of Two Variances: When Single‑Seed Benchmarks Fail in Bayesian Deep Learning* | 关注 **指标方差随训练规模变化**，发现 **异方差头（MAP、Deep Ensembles）** 在中等规模训练时会出现 **显著方差峰**，导致单一随机种子评估极不可靠。提出 **局部 CRPS 方差** 作为 **单种子误差信号**，并用 **β‑NLL** 替代传统异方差损失以降低波动。 |
| **[15]** | *An Analysis of Active Learning Algorithms using Real‑World Crowd‑sourced Text Annotations* | 首次以 **真实众包噪声标注**（非模型模拟）评估 **8 种主动学习** 策略在 **深度模型** 下的表现，揭示 **标注错误、拒答** 对主动学习收益的真实冲击，为 **工业级主动学习系统** 提供实证指南。 |
| **[22]** | *When Context Sticks: Studying Interference in In‑Context Learning* | 用 **线性/二次回归合成任务** 系统探究 **上下文干扰（Context Stickiness）** 对 **In‑Context Learning** 的影响，发现 **任务切换后前置示例会持续偏置预测**，且 **训练 curricula**（顺序、混合、随机）显著调节恢复速度。 |
| **[20]** | *Process Supervision of Confidence Margin for Calibrated LLM Reasoning* | 引入 **RLCM** → 在 **RL** 训练中加入 **置信度边缘奖励**，使模型在每一步推理中 **拉大正确/错误步骤的置信度差距**，显著提升 **校准度** 同时保持或提升 **准确率**，为 **安全、可控 LLM 推理** 提供新思路。 |

### 3.2 共性与差异

| 维度 | 共性 | 差异亮点 |
|------|------|----------|
| **评估目标** | 均聚焦 **评估成本**、**不确定性** 与 **结果可靠性** | **ProEval** 通过 **主动采样** 降低评估预算；**Unstable Rankings** 与 **A Tale of Two Variances** 强调 **小数据** 场景的 **统计波动**；**Active‑Learning** 关注 **标注噪声** 实际影响；**Context Stickiness** 探索 **模型内部干扰**，而 **RLCM** 则在 **生成式推理** 中加入 **置信度调节**。 |
| **方法论** | 多数采用 **概率建模/贝叶斯框架**（GP、层级模型）或 **统计指标**（方差、置信度） | **[2]** 使用 **GP + Bayesian quadrature**；**[3]** 与 **[5]** 用 **层级贝叶斯 + MDD 曲线**；**[20]** 在 **强化学习** 中加入 **置信度边缘奖励**；**[22]** 则通过 **系统实验** 定量刻画
