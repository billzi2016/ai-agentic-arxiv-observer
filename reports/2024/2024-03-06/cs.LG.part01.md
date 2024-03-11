# 2024-03-06 · cs.LG · Part 1/1

> 论文数：64 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑03‑06  cs.LG  当日研究动态报告**  
（共 64 篇论文，全部基于摘要信息撰写，未添加任何未出现的推断）

---

## 1️⃣ 本日热点方向概览  

| 方向 | 关键关键词 | 代表性论文（篇号） |
|------|------------|-------------------|
| **时间序列预测与金融 / 需求预测** | 加密货币、时间序列OOD、可控生成、Probabilistic Forecasting、车价定价 | ①、13、26、19、36 |
| **Out‑of‑Distribution（OOD）检测与数据质量** | OOD‑R、ActFun、数据净化、AUROC、FPR95 | ② |
| **图神经网络（GNN）与图结构学习** | 结构学习、异质性、鲁棒图、聚类、图自蒸馏、GNN 表达上界 | 8、21、22、23、24、25、31、38、40、43 |
| **大模型与预训练** | PDE‑Foundation、DPOT、KG‑TREAT、GaLore、DeepONet‑UQ、Diffusion‑Protein | 14、12、5、27、35 |
| **优化算法与学习‑to‑Optimize** | Deep Augmented Lagrangian、Fast Natural Gradient、Ensemble Kalman Inversion、ALEG、AcceleratedLiNGAM | 7、10、5、15、32 |
| **生成模型与连续扩散** | Diffusion on LM encodings、GUIDE、ENOT、Score‑Based Acceleration、DiMA、NowcastingGPT | 27、45、34、40、44 |
| **强化学习与安全** | 安全RL、对抗RL、约束MDP、贝叶斯RL、可解释RL | 24、49、57、58、47 |
| **多任务/多目标学习** | Few‑shot、Meta‑Training、Many‑Objective Transport、AutoDP、Multi‑Solution Transport | 9、62、61、63 |
| **可解释性、因果推断、特征选择** | Counterfactual Robustness、Causal DAG、Feature Selection as Generative,  | 33、32、38、52、41 |

> **趋势提示**  
> 1. **跨模态/多模态指导**：从 3D‑ToMolo（分子）到 DPOT（PDE）再到 KG‑TREAT（医学），“多模态先验 + 预训练”正成为解决数据稀缺的主流思路。  
> 2. **数据质量即模型性能**：OOD‑R 与 ActFun 直接从“数据净化+激活函数设计”出发提升 OOD 检测，说明社区正把注意力从单纯模型结构转向 **数据‑模型协同**。  
> 3. **大模型训练记忆瓶颈**：GaLore 通过 **梯度低秩投影** 在消费级 GPU 上完成 7B 参数预训练，预示了 **内存高效训练** 将成为未来大模型研发的关键竞争点。  
> 4. **安全/鲁棒性融合**：从对抗攻击的“维度差距解释”(48) 到安全 RL 的“一阶段采样约束”(49)，安全性正被系统化为算法设计的核心约束，而非事后防御。  

---

## 2️⃣ 代表性工作细分（按方向组织）

### 2.1 时间序列预测与金融应用  

| 论文 | 核心贡献 | 方法特点 | 任务/数据 | 实验亮点 |
|------|----------|----------|-----------|----------|
| **①** *Prediction Of Cryptocurrency Prices Using LSTM, SVM And Polynomial Regression* | 对比 LSTM、SVM（线性核）和多项式回归在加密货币价格预测上的表现，使用均方误差 (MSE) 评估。 | 传统时序模型 + 经典机器学习回归模型。 | 加密货币日收盘价 | SVM 获得最小 MSE 0.02，说明在噪声较大的金融序列中，线性核 SVM 仍具竞争力。 |
| **13** *EXPRTS: Exploring and Probing the Robustness of Time Series Forecasting Models* | 搭建可视化分析平台，使用分解+解析函数生成 **可解释的 OOD 时序**，帮助用户对模型鲁棒性进行交互式评估。 | 采样 + 解析函数 + 交互式可视化（EXPRTS）。 | 单变量预测模型 | 在三个真实案例中，利用合成 OOD 序列显著提升模型鲁棒性。 |
| **26** *Towards Controllable Time Series Generation* | 首次提出 **可控时序生成 (CTSG)** 任务，框架 CTS 将条件（外部因素）与潜在特征 **解耦**，提供 VAE‑agnostic 的生成方式。 | 条件‑解耦学习 + VAE‑agnostic 训练 | 多个真实时序数据集 | 在三套数据上实现高质量、可控的合成序列；迁移至图像域展示了跨模态可解释性。 |
| **19** *Marginalize, Rather than Impute: Probabilistic Wind Power Forecasting with Incomplete Data* | 将缺失特征视为 **未观测随机变量**，学习完整的联合生成模型，在推断时 **边缘化** 未观测特征而非先填补。 | 生成模型 + 边缘化推断 | 风力发电功率（缺失传感器） | 连续评分 CRPS 相比 impute‑then‑predict 方案显著提升，计算开销也大幅降低。 |
| **36** *ProbSAINT: Probabilistic Tabular Regression for Used Car Pricing* | 在二手车定价任务中引入 **概率回归**（不确定性量化），并实现 **动态预测**（随上市天数变化的价格分布）。 | 基于 SAINT 的 Tabular 模型 + 变分推断 | 二手车交易数据 | 在高置信度样本上误差显著下降，证明不确定性估计提升了业务可信度。 |

> **科普解释**：这些工作共同面对“**数据分布漂移**”与“**缺失/噪声**”的现实问题，提出了“**生成式数据增强**”“**条件可控合成**”以及“**边缘化**”等技术，让模型在面对未见情形时仍能保持可靠预测。

---

### 2.2 OOD 检测与数据净化  

| 论文 | 核心贡献 | 方法特点 | 实验/提升 |
|------|----------|----------|-----------|
| **②** *Advancing Out-of-Distribution Detection through Data Purification and Dynamic Activation Function Design* | 发布 **OOD‑R**（去噪 OOD 数据集）并提出 **ActFun**（自适应激活函数），显著提升 GradNorm AUROC (+18.42%) 与 Energy FPR95 (‑16.93%). | 数据过滤 + 激活函数调节降低隐藏单元影响 | 多种公开 OOD 基准 | 通过噪声过滤提升模型辨别 OOD/ID 的准确度至 2.5% 以上。 |

> **科普解释**：在实际部署中，模型经常会遇到“从未见过的输入”。如果训练/评估用的 OOD 数据本身带有噪声，会误导算法。该工作通过先“**清洗**”数据，再让网络的激活函数对异常输入更“温柔”，从而让模型更稳健。

---

### 2️⃣3 图神经网络与图结构学习  

| 论文 | 研究主题 | 关键技术 | 任务/数据 | 主要结果 |
|-----|----------|----------|----------|----------|
| **8** *Self‑Attention Empowered Graph Convolutional Network for Structure Learning and Node Embedding* | 长程依赖 & 异质图 | **GCN‑SA**：边缘自注意力 + Transformer‑式特征融合 | 节点分类（多种同质/异质基准） | 对比现有 GNN 显著提升，尤其在低同质性图上。 |
| **21** *Robust Graph Structure Learning under Heterophily* | 异质图结构学习 | 高通滤波 + 自适应范数 + 正则化 | 异质图聚类/半监督分类 | 在异质图上显著优于同质假设的基线。 |
| **22** *Provable Filter for Real‑world Graph Clustering* | 实际图的同质/异质混合 | 两张极端图 → 低/高通滤波 + Squeeze‑Excitation | 图聚类 | 理论证明 + 在同质/异质图上优于 SOTA。 |
| **23** *CDC: A Simple Framework for Complex Data Clustering* | 多模态/非欧几里得聚类 | 图过滤 + 动态 Anchor 学习 + 相似度保留正则化 | 大规模图（111M 节点） | 线性复杂度，处理多视图、关系数据。 |
| **24** *Learning Constrained Optimization with Deep Augmented Lagrangian Methods* | 学习约束优化 | 直接学习 **dual** 解 → 通过 **Augmented Lagrangian** 改进收敛 | 凸/非凸约束问题 | 在学习可行解方面优于仅学习 primal 的方法。 |
| **25** *Simplified PCNet with Robustness* | 异质图的 **PCNet** 简化版 | 连续滤波阶数 + 自适应邻域 + 鲁棒性理论 | 同质/异质半监督 | 参数更少，鲁棒性提升。 |
| **31** *SUPClust: Active Learning at the Boundaries* | 主动学习 | 选取决策边界点进行标注 | 多种不平衡数据集 | 在强类不平衡情况下仍显著提升性能。 |
| **38** *Feature Selection as Deep Sequential Generative Learning* | 特征子集生成 | 变分 Transformer + 自动梯度指引 + Autostop 解码 | 各类监督任务 | 省去离散搜索，兼容多任务。 |
| **40** *Accelerating Convergence of Score‑Based Diffusion Models, Provably* | Diffusion 采样加速 | 高阶近似 → **O(1/T²)** 对 Deterministic (DDIM)；**O(1/T)** 对 Stochastic (DDPM) | 生成模型采样 | 理论证明收敛速率提升，兼容训练‑free。 |
| **43** *Almost Surely Asymptotically Constant Graph Neural Networks* | GNN 表达极限 | 证明在随机图族上预测收敛常数 | 多种随机图模型 | 解释为何深层 GNN 在大图上表现饱和。 |
| **44** *Extreme Precipitation Nowcasting using Transformer‑based Generative Models* | 气象极端降雨预报 | **NowcastingGPT** + **Extreme Value Loss** (EVL) | 荷兰 KNMI 极端降水数据 | 与传统方法相比在极端事件预测上误差显著下降。 |

> **科普解释**：传统 GNN 假设相连节点同类（同质），但实际社交、金融网络往往 **异质**（相连节点类别不同），导致性能下降。本日多篇论文通过 **高通滤波、对抗噪声、边缘自注意力、双向正则化** 等手段，让 GNN 能在 **异质、噪声、规模巨大的真实图** 上仍保持准确性与鲁棒性。

---

### 2.4 大模型预训练与记忆高效训练  

| 论文 | 目标 | 创新点 | 数据/规模 | 关键实验 |
|------|------|--------|-----------|----------|
| **12** *GaLore: Memory‑Efficient LLM Training by Gradient Low‑Rank Projection* | 降低 LLM 训练显存 | **梯度低秩投影** 替代完整 optimizer state，最多削减 65.5% 显存；8‑bit 版再削 82.5% | LLaMA‑1B/7B 预训练（C4，19.7B token） | 在 24 GB RTX‑4090 上实现 7B 模型单卡训练，无模型并行/检查点。 |
| **14** *DPOT: Auto‑Regressive Denoising Operator Transformer for Large‑Scale PDE Pre‑Training* | PDE 神经算子预训练 | **Auto‑Regressive denoising** + **Fourier attention**，规模 0.5B 参数，10+ PDE 数据集（>100k 轨迹） | PDE 基准 | 达到 SOTA，验证可迁移至 3D PDE 下游任务。 |
| **5** *Uncertainty quantification for DeepONets with Ensemble Kalman Inversion* | DeepONet 预测的不确定性 | 将 **Ensemble Kalman Inversion (EKI)** 与 DeepONet 结合，实现高效 UQ；引入 **mini‑batch EKI** 与 **动态协方差启发式** | 多个算子学习基准 | 在噪声/少量数据场景下提供有意义的置信区间。 |
| **27** *Diffusion on language model encodings for protein sequence generation* | 蛋白质序列生成 | **DiMA**：在 **Protein LM 表征**（ESM‑2、CHEAP、SaProt）上做连续扩散 | 多种蛋白质编码（8M–3B 参数） | 在质量/多样性/新颖性指标上均显著超越离散扩散、流模型等基线。 |
| **35** *KG‑TREAT: Pre‑training for Treatment Effect Estimation by Synergizing Patient Data with Knowledge Graphs* | 医疗因果效应估计 | **双向注意力** 融合患者表格 + 医学 KG，两个预训练任务 | 四个真实 TEE 基准 | AUC ↑7%，IF‑PEHE ↑9%，并与随机对照试验结论保持一致。 |
| **31** *SUPClust* 以及 **45** *GUIDE*（见下）也在生成式学习中提出 **主动/导向** 采样，提升持续学习与生成质量。 |

> **科普解释**：训练千亿参数模型时，最耗显存的不是模型本身，而是 **优化器状态**（梯度、动量等）。GaLore 通过把梯度压缩到低秩子空间，既节约显存又不牺牲精度，使得 **个人电脑就能跑 7B LLM**，这对学术和中小企业意义重大。

---

### 2.5 生成模型、扩散与持续学习  

| 论文 | 方向 | 创新点 | 关键实验 |
|------|------|--------|----------|
| **27** *DiMA*（已列） | 蛋白质序列生成 | 连续扩散在 **LM 表征** 上，跨编码器通用 | 多指标胜出 |
| **34** *ENOT* | Neural Optimal Transport | **Expectile 正则化** 替代传统 c‑transform 迭代，显著提升质量 & 速度 | Wasserstein‑2 基准提升 3‑10× |
| **40** *Accelerating Convergence of Score‑Based Diffusion Models* | 采样加速 | **高阶 ODE 近似** → 理论收敛率提升 | 在图像/机器翻译上实现 2×‑3× 加速 |
| **45** *GUIDE* | 连续学习（Generative Replay） | **Classifier‑guided diffusion** 生成“易忘样本”，代替随机抽样 | 在多任务 CL 基准显著降低遗忘率 |
| **44** *NowcastingGPT*（已列）
