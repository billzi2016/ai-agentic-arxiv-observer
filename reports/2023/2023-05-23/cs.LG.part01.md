# 2023-05-23 · cs.LG · Part 1/1

> 论文数：81 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑05‑23 cs.LG 每日研究动态报告**  
（共 81 篇论文，按主题归类，突出核心贡献、方法特点、实验对象及应用场景；对同一方向的多篇工作先概括共性，再对每篇亮点进行区分）

---

## 1️⃣ 动态图与图学习的热点突破  

### 1.1 共同趋势  
- **动态/时序图** 正在从 **静态图‑GNN** 向 **连续流‑图学习** 迁移，重点关注 **时序记忆、半监督利用** 与 **灾难遗忘**。  
- **解释型/可解释图模型**（如 rationalization）与 **结构表达能力**（Graph Transformers）并行发展。  
- **效率提升**（去除 GNN、轻量化实现）成为竞争焦点，尤其在 **大规模链接预测** 与 **极端实时** 场景。

### 1.2 代表性工作  

| 论文 | 关键贡献 / 方法 | 任务 / 数据集 | 亮点 |
|------|----------------|---------------|------|
| **[1] SAD: Semi‑Supervised Anomaly Detection on Dynamic Graphs** | 端到端 **SAD** 框架 → **时间记忆库** + **伪标签对比学习**，充分挖掘未标记流数据 | 动态异常检测（4 真实流图） | 首个兼顾 **半监督** 与 **动态图** 的异常检测，显著超越静态‑GNN 基准 |
| **[8] Link Prediction without Graph Neural Networks** | **Gelato**：拓扑启发式 + 属性增强的 **图学习**，使用 **N‑pair loss** 纠正类不平衡 | 多图链接预测（标准基准） | 训练 11×快、推理 6 000×快，参数量减半，证明 **非‑GNN 方法** 可匹敌甚至超越 GNN |
| **[20] Continual Learning on Dynamic Graphs via Parameter Isolation** | **PI‑GNN**：参数 **扩展+冻结**，每个新图模式对应独立参数块 | 8 大动态图数据集 | 通过 **参数孤立** 解决 **灾难遗忘‑容量平衡**，优于同规模固定参数方法 |
| **[32] On Structural Expressive Power of Graph Transformers** | 提出 **SEG‑WL** 测试，理论上界定 Graph Transformer 的 **结构辨识能力**，并给出 **SPIS** 编码 | 合成/真实图实验 | 证明 **结构编码** 决定 Transformer 超越 WL 测试的条件，提供可实现的 **Shortest‑Path‑Induced‑Subgraph** 编码 |
| **[37] Do Not Train It: A Linear Neural Architecture Search of Graph Neural Networks** | **NAC**：基于 **稀疏编码** 的 **无更新** NAS，权重保持随机初始化，线性时间搜索 | 多 GNN 基准 | **200×** 超快、**18.8%** 提升精度，展示 **GNN 天然表达** 可无需训练即选结构 |
| **[30] Data‑Dependent Bounds for Online Portfolio Selection Without Lipschitzness and Smoothness**（虽不是图任务，但方法可迁移至图‑online 学习） | 首个 **非 Lipschitz、非平滑** 损失的 **小损失/渐变‑变差** 上界，使用 **FTRL** 与自协同正则化 | 投资组合模拟 | 为 **动态图‑在线学习** 提供理论保障，可用于 **流图‑交易/资源分配** 场景 |

### 1.3 小结  
- **记忆‑对比学习**（SAD）与 **参数孤立**（PI‑GNN）分别从 **数据利用** 与 **模型结构** 两侧破解动态图的灾难遗忘。  
- **非‑GNN 链接预测**（Gelato）与 **线性 NAS**（NAC）展现 **轻量化图学习** 可能取代传统 GNN，尤其在 **大规模实时** 需求下。  
- **理论层面的结构表达**（SEG‑WL）为 **Transformer‑based 图模型** 的设计提供了 **可操作的编码指南**（SPIS），预计将推动更加 **结构敏感** 的图神经网络出现。

---

## 2️⃣ 半监督与异常检测的最新进展  

| 论文 | 方法核心 | 实验 / 数据 | 创新点 |
|------|----------|-------------|-------|
| **[1] SAD**（已在 1.2 小节描述） | 记忆库 + 伪标签对比学习 | 4 实际动态图数据 | 半监督利用大量未标记样本，表现优于已有动态图异常检测 |
| **[15] Mitigating Label Noise through Data Ambiguation** | **Superset Learning**：根据模型置信度构造 **集合标签**（模糊化） | 合成噪声、真实噪声数据集 | 通过 **标签模糊化** 抑制网络对错误标签的记忆，兼顾 **鲁棒性** 与 **实现简洁** |
| **[24] Fair Oversampling Technique using Heterogeneous Clusters** | 生成 **类‑混合/群‑混合** 合成样本，加入 **异构簇分布** 控制噪声 | 5 真实数据集 + 3 分类器 | 在 **类不平衡 + 群体不平衡** 双重约束下提升公平性与效用，避免小簇过拟合 |
| **[31] Control of a simulated MRI scanner with deep reinforcement learning** | 将 MRI 序列设计抽象为 **强化学习游戏**，使用 **DRL** 生成有效采集策略 | 虚拟 MRI 环境（物体重建） | 首次展示 **DRL** 可在 **高维医学信号控制** 中取得有效的 **信号采集*‑*重建** 方案 |
| **[50] The Best Defense is a Good Offense: Adversarial Augmentation against Adversarial Attacks** | **A⁵**：在输入上事先加入 **防御扰动** 使任意后续攻击失效，结合 **证书化** 与 **防御网络 co‑training** | MNIST / CIFAR‑10 / FashionMNIST / Tiny‑ImageNet | 提出 **预防式对抗增强**，在 **证书化鲁棒性** 领域实现 **全新最优** 性能 |

---

## 3️⃣ 可解释性与自洽推理（Rationalization / Explainable AI）  

| 论文 | 贡献 | 关键技术 |
|------|------|----------|
| **[3] Decoupled Rationalization with Asymmetric Learning Rates** | 通过 **不对称学习率** 抑制 **预测器 Lipschitz 常数**，防止生成空洞 rationales | **DR** 方法：生成器‑预测器分离 + Lipschitz 约束 |
| **[40] Balancing Explainability‑Accuracy of Complex Models** | 引入 **相关影响 (Correlation Impact)** 度量，兼顾 **独立/关联特征** 的解释性与精度 | 为 **高维依赖特征** 提供 **上界复杂度** 估计 |
| **[53] Provably Learning Object‑Centric Representations** | 在 **组合性** 与 **不可约性** 假设下，证明 **无监督** 可恢复 **对象表示**，提供 **可验证的可解释性** 理论 | 与 **对象中心模型**（SlotAttention 等）对应的可识别性分析 |
| **[80] Faithful and Efficient Explanations for Neural Networks via Neural Tangent Kernel Surrogate Models** | 使用 **近似 eNTK** 构建 **核机器** 作为解释模型，提出 **投影‑eNTK** 变体平衡时间/内存 | 实现 **高效、可信** 的 **数据归因** |

### 小结  
- **Lipschitz‑约束**（[3]）展示了解释 rationales 退化的根本原因；  
- **核‑NTK 替代**（[80]）提供了 **可验证** 的 **后置解释** 方案；  
- **对象‑中心可证明学习**（[53]）为 **结构化解释** 提供了 **理论底层**，为后续 **视觉/图像分解** 打下基石。

---

## 4️⃣ 自动机器学习、模型选择与元学习  

| 论文 | 目标 | 方法亮点 |
|------|------|----------|
| **[35] Deep Pipeline Embeddings for AutoML** | 捕获 **pipeline 各阶段深层交互** | **组件编码器** → **pipeline embedding** + **深核高斯过程** + **元学习** |
| **[29] Clustering Indices based Automatic Classification Model Selection** | 利用 **聚类指标** 直接预测模型表现 | 构建 **回归器** 将聚类特征映射至 **预期分类性能**，实现 **Top‑3** 推荐率 75% |
| **[41] Combining Multi‑Objective Bayesian Optimization with Reinforcement Learning for TinyML** | 在 **TinyML** 场景下平衡 **精度‑内存‑计算** | **MOBOpt** + **ARS‑RL** 组合搜索，多目标平均提升 |
| **[44] Learning Relevant Contextual Variables Within Bayesian Optimization** | 对 **上下文变量** 进行 **相关性‑成本权衡** 选择 | **灵敏度分析** + **early‑stopping BO**，实现 **成本敏感 CBO** |
| **[66] Kernel Interpolation with Sparse Grids** | 将 **稀疏网格** 引入 **SKI** 加速 **高维 GP** | 近线性 **矩阵‑向量乘** 与 **单纯形插值**，显著降低维度灾难 |
| **[34] SMT 2.0**（Surrogate Modeling Toolbox） | 支持 **混合/层次变量** 的 **高效代理模型** | 首个 **开源** 能处理 **层次/混合** 输入的 **Kriging** 与 **采样** 包 |

### 小结  
- **元学习 + pipeline embedding**（[35]）以及 **聚类指标预测**（[29]）表明 **特征层次的元信息** 可以大幅提升模型选择效率。  
- **多目标 BO + RL**（[41]）为 **资源受限设备**（TinyML）提供了 **自动化的软硬件协同搜索** 框架。  
- **稀疏网格 SKI**（[66]）和 **SMT 2.0** 为 **高维代理建模**（尤其在 **混合/层次变量** 场景）提供了实用工具。

---

## 5️⃣ 强化学习与安全约束（Safe RL / Constrained RL）  

| 论文 | 场景 | 方法 |
|------|------|------|
| **[12] GUARD: A Safe Reinforcement Learning Benchmark** | 统一安全 RL 基准，覆盖 **多代理、约束规格** | 完备实现 **状态‑动作‑约束** 组合，提供 **可定制化** 环境 |
| **[13] Semantic‑aware Transmission Scheduling** | 6G 语义通信的 **调度** | 基于 **单调性** 的 **深度 RL**，加速训练、提升性能 |
| **[14] L‑SA: Learning Under‑Explored Targets in Multi‑Target RL** | 多目标导航任务中的 **目标稀疏** 问题 | **自适应采样 + 主动查询** 的循环 curriculum |
| **[19] Constrained Reinforcement Learning for Dynamic Material Handling** | 自动导引车调度（工业） | **RCPOM**：Lagrangian + **invalid‑action masking**，兼顾 **累计/瞬时约束** |
| **[52] Constrained Proximal Policy Optimization** | 通用约束 RL | 将 **CRL** 转化为 **概率推断**，E‑step 求可行分布（凸），M‑step 一阶更新 |
| **[53] (无) – 已在 3** | | |
| **[54] Federated Prompt Learning for Weather Foundation Models on Devices** | 气象预测的 **联邦+Prompt** | 通过 **自适应 Prompt** 与 **动态图建模** 抑制数据异构 |
| **[56] SEEDS: Exponential SDE Solvers for Fast High‑Quality Sampling from Diffusion Models** | 虽属生成模型，但 SDE 求解对 **RL‑based 采样** 亦有启示 | **Stochastic Exponential Integrator**，在 **噪声‑控制** 方面提供 **高效采样** |
| **[70] CongFu: Conditional Graph Fusion for Drug Synergy Prediction** | 虽非 RL，使用 **注意力融合** 为 **药物组合** 提供 **条件图** 计算 | 在 **药物-图** 交叉学习中体现 **条件生成** 的思路，可迁移至 **RL‑conditional policies** |
| **[71] Few‑shot Adaptation to Distribution Shifts By Mixing Source and Target Embeddings** | 分布迁移 | **MixPro** 通过 **线性混合** 扩增目标嵌入，轻量化适配 |

### 小结  
- **GUARD**（[12]）提供了 **统一基准**，为后续 **安全 RL 方法** 的对比提供了统一尺度。  
- **Lagrangian+Masking**（[19]）与 **EM‑based CPPO**（[52]）分别从 **约束投影** 与 **概率推断** 两个视角提出 **一阶实现**，降低了二阶或双层优化的复杂度。  
- **自适应采样/主动查询**（[14]）针对 **目标稀疏** 提出了 **Curriculum‑RL**，在 **多目标导航** 中显著提升成功率。  

---

## 6️⃣ 联邦学习、隐私与公平的交叉前沿  

| 论文 | 关注点 | 方法 |
|------|--------|------|
| **[10] Federated Variational Inference (FedVI)** | 统计 **个性化 + 泛化** | 层次生成模型 + **变分推断**，提供 **PAC‑Bayes** 泛化界 |
| **[22] Selective Pre‑training for Private Fine‑tuning** | **差分隐私** + **模型压缩** | 基于 **私有数据指导** 的子集预训练，显著提升小模型 DP‑FT 性能 |
| **[25] Fair Differentially Private Federated Learning Framework** | 同时保障 **公平** 与 **DP** | **剪枝 + 高斯噪声** + **偏差裁剪**，在缺少验证集情况下生成公平全局模型 |
| **[26] Leveraging Imperfect Sources to Detect Fairwashing in Black‑Box Auditing** | **公平洗白**（fairwashing）检测 | **2SAM**：两源审计 + **一致性代理**，在 **UCI Adult** 上 70% 检测率 |
| **[55] Weakly Supervised AUC Optimization (WSAUC)** | **弱监督 AUC** 最大化 | 统一 **rpAUC** 风险最小化框架，涵盖 **噪标签、PU、MI** 等情形 |
| **[57] Equivariant Neural Simulators for Stochastic Spatiotemporal Dynamics** | 虽属 **模拟**，但提供 **等变分布** 对 **联邦/隐私** 场景的**可拆分** 计算优势 |
| **[59] QLoRA: Efficient Finetuning of Quantized LLMs** | **低位量化 + LoRA** 以降低
