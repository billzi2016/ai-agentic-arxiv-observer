# 2026-04-01 · cs.LG · Part 1/1

> 论文数：96 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑04‑01 cs.LG 论文日度研究动态报告  

> **文献数量**：96 篇  
> **报告原则**  
> - 仅依据摘要中出现的内容撰写，禁止臆造。  
> - 保留所有专有名词、模型、数据集、方法的原始英文写法。  
> - 结构化呈现：**热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势**，并在每一方向下先概括共性，再对每篇论文进行细化说明。  
> - 兼顾技术细节和科普解释，让非专业读者也能把握核心贡献。  

---

## 一、热点研究方向概览

| 方向 | 涉及论文（编号） | 主要议题 | 关键技术/模型 |
|------|----------------|----------|----------------|
| **1️⃣ 结构化特征工程与可解释预测** | 1、4、5、6、22、31、45 | 对稀疏、高噪声或低标签数据的预测、解释与信号上限 | XGBoost、RL (CQL‑BC)、Gradient‑based data valuation (TracIn)、Sparse Identification Graph Neural Network (SIGN) |
| **2️⃣ 大模型与图结构融合** | 2、7、46、50、56、65、66、73、94 | 将图神经网络 (GNN) 或图表示与 LLM、强化学习、时序预测相结合 | G‑Retriever、CTP、Spectral GNN, EmbedPart, LAPIS‑SHRED, DySCo, RWKV‑Belief State |
| **3️⃣ 大语言模型 (LLM) 的安全、隐私与鲁棒性** | 8、29、33、58、70、71、84、88、93、95、96 | 会员推断、静默数据错误、后门、推理长度、对抗风险、模型合并等 | G‑Drift MIA、SVD‑LLM、ThoughtSteer、ORCA、JetPrism、soft MPCritic、BLEG、Matche​d‑LR analysis、CGCMA |
| **4️⃣ 机器学习在科学与工程中的高效代理/仿真** | 3、10、14、27、30、42、43、44、47、54、55、57、59、61、68、78、80、86、90、92 | 物理系统的代理、方程发现、超分辨率、能源系统、气候/海面温度、医疗/交通等 | Deep‑Learning‑Accelerated Surrogate Optimization, Lagrangian Descriptors, DB‑GEN, Neural Operator vs Polynomial Surrogate, Spectral Compact Training, Flow‑matching SR, MIRANDA, SIGN, NeuroDDAF, Foresight Learning, PI‑JEPA, D4 (PPG) benchmark, CuTeGen |
| **5️⃣ 强化学习与决策优化（含RL‑VR、RLHF、RL‑GCPO 等）** | 4、11、13、16、18、21、24、25、28、41、49、52、53、56、62、67、76、85、89 | 基于RL的行为支持、策略改进、离线RL、RL中对抗/安全等 | GUIDE, Lipschitz Dueling Bandits, Multi‑Task Linear Bandits, Policy Improvement RL (PIRL/PIPO), Flow‑based Policy (FP‑DRL), Model‑Based POMDP, Residuals‑based Offline RL, Fatigue‑Aware L2D, Snyder‑style RL, etc. |
| **6️⃣ 多模态、跨模态与提示学习** | 12、15、17、19、20、22、23、32、35、36、37、38、40、56、63、64、68、72、77、81、86 |  Prompt、few‑shot、跨域适应、解释性、对话系统、多模态表示、Mixture‑of‑Experts (MoE) 设计 | Low‑Rank Adaptation (LoRA), MOON3.0, Multi‑Format QAT, Synapse Consolidation (SyCo), HabitatAgent, On‑Policy Distillation Survey, ActivityNarrated, Aurora‑Optimus, MIRANDA, Routing‑Free MoE, FMA‑Orchestrated MoE, Meta‑TTL, etc. |
| **7️⃣ 统计学习理论与可解释性** | 13、30、46、48、52、55、60、70、73、84、89、94、99 (无) | 理论上界、梯度估计、信息几何、隐私差分、通用化、范数分析 | Initialization‑dependent bounds, Spectral GNN Generalization, Differentially Private Manifold Denoising, POMDP Sample Complexity, Information‑Geometric analysis of Dependency Networks, ORCA, etc. |
| **8️⃣ 机器学习系统与硬件/算力** | 30、35、39、41、45、64、67、74、75、79、82、87、94、97 (无) | 大模型训练压缩、GPU 计算、余弦相似度、硬件容错、分布式优化 | Spectral Compact Training, Aurora Supercomputer (Optimus), Optimal Brain Decomposition, Policy Improvement RL, Orthogonal Learner, Recipe‑Based Scaling, Sven (SV‑descent), Model‑Merging, SECURE, Residuals‑based Offline RL, Test‑time Compute, YC Bench 等 |
| **9️⃣ 评价与可视化工具** | 11、15、22、36、42、45、49、56、65、66、73、77、86、90、94、98 (无) | 可解释性、可视化、Rashomon 集、LD 诊断、对比学习、主动学习、实验平台 | Rashomon Set for DR, LD‑based Diagnostics, MBE3.0 benchmark, Concept‑Alignment Regularization, Hierarchical Frequency‑Enhanced Decomposition, Benchmark Shadows, etc. |

> 注：编号对应文献列表中的顺序（[1]–[96]），若同一方向下出现多篇，先给出整体概括，再逐篇指出细节。

---

## 二、代表性工作细分

下面按上述方向逐篇展开，**每篇摘要的核心贡献、方法特点、实验对象/任务、关键结果**均完整呈现。

### 1️⃣ 结构化特征工程与可解释预测  

| 编号 | 标题 | 核心贡献 | 方法亮点 | 实验/数据 | 结果 |
|------|------|----------|----------|-----------|------|
| **[1]** | *When Career Data Runs Out: Structured Feature Engineering and Signal Limits for Founder Success Prediction* | 首次系统性评估创业者职业数据的预测上限，提出 28 维结构化特征并用 XGBoost 提升 17.7 pp 的 F₀.₅。| 将原始 JSON 数据手动拆解为结构化特征；加入 deterministic rule layer 以捕获规则信息；对比 LLM (Claude Haiku) 生成的文本特征，证实其信息冗余且无增益。| 真实创始人职业数据（成功率 9%）| Val‑F₀.₅=0.3030, Precision=0.3333, Recall=0.2222；信息上限 CV≈0.25，Val≈0.30。|
| **[4]** | *GUIDE: Reinforcement Learning for Behavioral Action Support in Type 1 Diabetes* | 将 RL 融入胰岛素自动递送系统，提供 **行为（饮食）** 推荐而非仅 insulin。| 结构化动作空间 (干预类型、幅度、时机)；离线 CQL‑BC、在线 RL，统一环境；患者特定血糖预测模型。| 25 位 T1D 患者真实 CGM 数据| CQL‑BC 平均 Time‑in‑Range=85.49%，低低血糖，行为相似度 cosine=0.87±0.09。|
| **[5]** | *Gradient‑Based Data Valuation Improves Curriculum Learning for Game‑Theoretic Motion Planning* | 将 TracIn（梯度相似度）用于 **Curriculum Learning**，显著提升 GameFormer 的规划误差。| 通过梯度对每个 training scenario 估计对验证损失的贡献度；加权 curriculum 而非硬筛选子集。| nuPlan 数据集，三随机种子| ADE=1.704 m (±0.029) vs 元数据 curriculum 1.822 m (±0.014)。|
| **[6]** | *Deep Networks Favor Simple Data* | 发现深度模型在 **密度估计** 上系统性偏好低复杂度样本，跨架构、目标函数均成立。| 引入两类密度估计器：Jacobian‑based 与 Autoregressive self‑estimator；对 iGPT、PixelCNN++、Glow、Score‑based Diffusion、DINOv2、I‑JEPA 进行统一分析。| CIFAR‑10、SVHN、其它 OOD 对比| Spearman 相关系数显示低复杂度样本密度更高；即便只在最复杂样本上训练，模型仍倾向给简单样本更高密度。|
| **[22]** | *Predicting Dynamics of Ultra‑Large Complex Systems by Inferring Governing Equations* | 将 **稀疏辨识** 与 **图神经网络** 融合，实现 10⁵+ 节点系统的方程发现与长期预测。| 通过 SIGN：把方程搜索迁移到 edge‑level（每条边）进行稀疏回归，解耦规模；支持噪声、缺失、稀疏采样。| 混沌振子网络、神经动力学、疫情扩散；海表温度 71 987 站点 2‑年预测| 在 100 k+ 节点上恢复 governing equations，预测误差显著低于纯 NN 或稀疏辨识。|
| **[31]** | *BioCOMPASS: Integrating Biomarkers into Transformer‑Based Immunotherapy Response Prediction* | 在 Transformer‑based COMPASS 基础上加入 **生物标记物** 作为对齐损失，提高跨队列、跨癌种、跨药物的泛化。| 构建 treatment‑gating、pathway‑consistency 损失；采用 Leave‑One‑Cohort/ Cancer‑type/ Treatment‑out 测试。| 多癌种免疫疗法数据| 在所有留‑一‑实验中均显著提升 AUC/准确率，证明 biomarker 对齐提升了模型的可迁移性。|
| **[45]** | *Orthogonal Learner for Estimating Heterogeneous Long‑Term Treatment Effects* | 为 HLTE（长时效异质处理效应）提供 **Neyman‑orthogonal** 学习器，解决低 overlap 导致的高方差。| 引入自定义 overlap weight，重加权目标函数；兼容任意基模型；提供误差上界与 quasi‑oracle 速率。| 合成与半合成基准（营销、经济、医学）| 在低 overlap 场景下显著降低方差，保持稳健性。|

**共性概括**  
- **特征工程**：结构化特征（[1]）与 **行为空间**（[4]）比原始/文本特征更具信息量。  
- **梯度信息利用**：TracIn（[5]）和 G‑Drift MIA（[8]）均通过梯度变化捕获隐式信号，表明 **梯度几何** 是深度模型可解释性的关键入口。  
- **可解释性 & 上限分析**：多篇工作（[1]、[6]、[22]）均提供 **信息上限** 或 **信号上限** 的诊断框架，为后续数据采集指明方向。  

**差异亮点**  
- **应用场景**：从创业成功预测（商业）→ 糖尿病行为推荐（医疗）→ 机器人路径规划（自动驾驶）→ 大规模物理系统方程辨识（科学）→ 免疫疗法响应（生物医药）。  
- **方法层级**：手工特征＋树模型（[1]） → RL 与离线/在线混合（[4]） → 梯度‑基准数据价值（[5]） → 结构化密度估计（[6]） → 图‑稀疏辨识（[22]） → 多任务‑正交学习（[45]）。  

---

### 2️⃣ 大模型与图结构融合  

| 编号 | 标题 | 主要贡献 | 方法要点 | 数据/任务 | 关键结果 |
|------|------|----------|----------|-----------|----------|
| **[2]** | *Is One Token All It Takes? Graph Pooling Tokens for LLM‑based GraphQA* | 将 **多‑token 图池化** 引入 LLM‑GraphQA，缓解单 token 信息瓶颈。| 评估 Top‑k、SAGPool、DiffPool、MinCutPool、VNPool 等层次池化；使用 LoRA 稳定化；引入 FandE Score 评估图特征贡献。| WebQSP GraphQA 基准| 多 token VNPool 在 Hit@1≈73% 与全图基线相当；LoRA 有效缓解了软提示调优的不稳定性。|
| **[7]** | *A Cross‑graph Tuning‑free GNN Prompting Framework* | **CTP**：在同构/异构图上无需任何参数调优即可直接迁移——实现 Plug‑and‑Play GNN 推理。| 通过 **图提示（Graph Prompt）** 将任务描述嵌入图的结构元信息，保持参数不变。| Few‑shot 图分类（Cora、Pubmed、Ogbn‑Products 等）| 平均提升 30.8%（最高 54%）准确率。|
| **[46]** | *Generalization Bounds for Spectral GNNs via Fourier Domain Analysis* | 在 **图傅里叶域** 给出深度 GNN（谱卷积）的一般化上界，明确 **深度 & 多项式阶数** 对泛化的影响。| 将每层视为频率系数更新，利用 Gaussian 复杂度不变性推导 Rademacher 上界。| 多种真实图（社交、化学）| 实验验证深度增加导致频率放大，导致上界恶化；提供实用的 “频率放大” 诊断指标。|
| **[50]** | *EmbedPart: Embedding‑Driven Graph Partitioning for Scalable GNN Training* | 把 **节点嵌入** 作为划分依据，实现 **100×** 超速分区并保持质量。| 在 GNN 正式训练期间实时收集 embeddings，使用密集聚类（K‑means）快速得出 partition；兼容动态图更新。| 大规模图（OGBN‑Products, Reddit）| 分区时间显著降低，分布式 GNN 训练加速 2‑3×。|
| **[56]** | *Toward Personalized Darts Training: A Data‑Driven Framework Based on Skeleton‑Based Biomechanical Analysis and Motion Modeling* | 将 **骨架运动捕捉 + 深度学习** 用于高精度飞镖训练，提供个性化投掷轨迹与偏差诊断。| 自动标记 18.4 k 投掷样本，提取 18 维运动特征；使用最小抖动原理构建最优轨迹模型；基于 Z‑score 的偏差推荐。| 18 名专业/业余选手| 现场案例显示能够检测躯干不稳、肘部偏移等细微问题。|
| **[65]** | *LAtent Phase Inference from Short time sequences using SHallow REcurrent Decoders (LAPIS‑SHRED)* | **短窗口感知** → **完整时空重建**：利用 SHRED（浅层递归解码器）先学习“
