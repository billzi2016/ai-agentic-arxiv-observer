# 2024-11-13 · cs.LG · Part 1/1

> 论文数：52 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑11‑13 cs.LG 研究动态报告  
**类别**：机器学习（Computer Science → Learning）  
**篇幅**：共 52 篇论文（第 1/1 部分）  

> 本报告全程使用中文，严格依据各篇摘要，避免任何捏造或推断。所有专有名词、模型名称、数据集名称均保留英文原词。文中力求信息密度高、结构清晰，使非专业读者亦能把握每项工作的核心贡献、方法特征、实验场景与应用方向。  

---  

## Ⅰ. 当日热点研究方向概览  

| 序号 | 方向 | 涉及论文 (标题) | 关键关键词 |
|------|------|----------------|-------------|
| 1 | **可解释/可控的大语言模型 (LLM) 与决策树结合** | 1‑GPTree、38‑LLMStinger、43‑Refusal in LLMs is an Affine Function | 解释性、Expert‑in‑the‑loop、Jailbreak、Affine 编辑 |
| 2 | **公平性、偏见与去偏后处理** | 4‑TowerDebias、12‑Properties of fairness measures、48‑Optimisation Strategies for Ensuring Fairness | Tower Property、后处理、类不平衡、无敏感属性 |
| 3 | **机器忘记 / 数据删除** | 13‑Machine Unlearning on Pre‑trained Models、15‑Towards Operationalizing Right to Data Protection | LoRA、残差对齐、RegText、不可学习数据 |
| 4 | **图神经网络 (GNN) 的新范式与跨域应用** | 9‑Federated Graph Learning with Graphless Clients、17‑GNN in Supply Chain、23‑GNN Generalization with GMM Augmentation、24‑Estimating unknown parameters in DEs with RL‑PSO、32‑ScaleNet、33‑Flow reconstruction with GNN、34‑Mapping Methane、36‑Locally Private Sampling with Public Data、39‑Unsupervised Outlier Detection (HDBSCAN*), 45‑Transformer‑based Time‑Series Biomarker, 46‑Anomaly Detection in Large‑Scale Cloud Systems, 49‑Continuous GNN‑based Anomaly Detection on Edge, 51‑Boolean‑aware Boolean Circuit Classification, 52‑Physics‑Informed Neural Networks for Electrical Circuit Analysis | 多环境 Q‑learning、联邦学习、图数据增强、尺度不变、稀疏表示、隐私采样 |
| 5 | **物理信息/微分方程 + 深度学习** | 2‑Least Squares Training of Quadratic CNN、6‑Conditional Variable Flow Matching、7‑Neural Conjugate Flows、10‑Physics Informed Distillation for Diffusion Models、27‑Diagnosing Neural Convergence with Topological Alignment Spectra、31‑Bayesian Comparisons Between Representations、37‑Learning Gaussian Multi‑Index Models、40‑Inconsistencies In Consistency Models、41‑Sparse Upcycling、42‑Lynx、44‑Cut Cross‑Entropy、45‑Transformers for COPD, 52‑PINNs for Electrical Circuits | 二次激活、最小二乘、流匹配、拓扑诊断、贝叶斯度量、记忆/能量模型 |
| 6 | **生成模型与高效推理** | 10‑PID、21‑Hopfield‑Fenchel‑Young Networks、30‑Searching Latent Program Spaces、38‑LLMStinger、40‑Direct CMs、41‑Sparse Upcycling、42‑Lynx、44‑Cut Cross‑Entropy | 蒸馏、能量函数、潜在程序、MoE 运行时、内存削减 |
| 7 | **药物合成与分子可合成性评估** | 3‑Hashing for Protein Structure Similarity Search、5‑Evaluating Molecule Synthesizability、11‑Material Property Prediction with Knowledge Graph、26‑UniMat、29‑MVKTrans | 二进制哈希、回溯规划、知识图谱、多模态学习 |
| 8 | **强化学习在噪声/金融环境的稳健化** | 22‑Robot See, Robot Do、24‑DERLPSO (RL‑PSO) | 模仿奖励、粒子群、RL‑PSO |
| 9 **自监督/对比学习与表示学习的新工具** | 14‑Learning Model‑Agnostic Explanations via CP、19‑LAMINAR、20‑DeepUQ、27‑Topological Alignment Spectra、31‑Bayesian Comparisons、45‑Transformer‑based COPD biomarker | 约束规划、局部自适应度量、Aleatoric 不确定性、Jensen‑Shannon 距离 |
| 10 | **大模型/数据安全与隐私** | 15‑RegText、38‑LLMStinger、43‑ACE、44‑CCE、45‑COPD、46‑云系统异常检测、47‑SAFELOC | 隐私噪声、攻击/防御、MoE 推理、安全约束 |

> **总体趋势**：  
1. **解释性与可控性正成为 LLM 研究的热点**——从从可解释决策树 (GPTree) 到对拒绝行为进行仿射编辑 (ACE)；同时，攻击生成 (LLMStinger) 与防御生成 (RegText) 并行出现。  
2. **公平性与去偏后处理** 仍是机器学习社会责任的核心，出现了 **Tower Property** 这种概率论新工具以及对 **类不平衡** 对公平度量的系统性分析。  
3. **图神经网络** 正从通用算法向行业垂直化迁移：供应链、联邦学习、异常检测、规模不变等多维度创新。  
4. **物理信息与微分方程的深度学习结合** 在“物理感知流结构”“最小二乘二次网络”等方向继续深化，体现了 **AI for Science** 的快速进展。  
5. **高效推理**（MoE 动态批处理、交叉熵削减、蒸馏）针对大模型训练/部署成本的挑战提供了多种范式。  

---  

## Ⅱ. 代表性工作与核心贡献（按方向细分）

### 1. 可解释 LLM 与决策树融合  
| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **GPTree** (1) | 首次将 **LLM** 的推理能力嵌入 **决策树** 框架，实现解释性与高维非线性建模的双赢。提出 **expert‑in‑the‑loop** 机制，允许人类专家在训练后对决策路径进行精细修正。 | - 只需任务特定 Prompt，无需手工特征工程。<br>- 动态树结构根据样本划分自动生长。<br>- 使用 LLM（暗指 gpt‑4o）作为节点分裂的语言推理器。 | 在“独角兽”初创企业预测任务上，实现 **7.8%** 的精度，显著超越 few‑shot gpt‑4o 与人类专家（3.1‑5.6%）。 |

### 2. 大模型安全与攻击/防御  
| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **LLMStinger** (38) | 通过 **RL** 微调攻击者 LLM，自动生成 **后缀式 jailbreak**，在 HarmBench 基准上对多模型（LLaMA2‑7B‑chat、Claude 2、GPT‑3.5、Gemma‑2B‑it）实现 **ASR** 提升 50%‑99%。 | - RL 循环自动优化 suffix；<br>- 与 15 种最新红队方法对比显著优势。 | 攻击成功率分别为 **57.2%**（LLaMA2‑7B‑chat）和 **99.4%**（Gemma‑2B‑it）。 |
| **RegText** (15) | 提出 **文本层面不可学习** 数据生成框架——在自然语言数据中注入 **不可感知的伪相关**，使模型在训练时损失下降但在测试时失去泛化能力。 | - 只需对原始文本微扰，保持语义不变；<br>- 不依赖目标模型结构或参数。 | 在 GPT‑4o、Llama 等大模型上，测试精度明显下降，验证了对公共数据的“自我保护”。 |
| **ACE (Affine Concept Editing)** (43) | 将模型激活空间的 **仿射分解** 作为概念编辑的理论基底，统一了已有的激活编辑方法并提出 **Affine Subspace Projection + Activation Addition** 双重控制手段，用于精准调节 LLM 的 **拒绝** 行为。 | - 通过 **仿射函数** 对激活进行直接线性变换；<br>- 在 10 种模型（含 Llama 3 70B）上实现更细粒度、跨模型的拒绝行为控制。 | LLM‑based 评分显示，对有害/无害提示的拒绝率提升且误伤率下降。 |

### 3. 公平性、偏差与后处理  
| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **TowerDebias (tDB)** (4) | 利用 **概率论 Tower Property** 设计的 **后处理** 方法，能够在不重新训练黑盒模型的前提下削弱敏感属性（种族、性别）对预测的影响。 | - 只需要模型输出与敏感属性的联合分布统计；<br>- 适用于回归与分类多种任务。 | 在多个真实数据集（未列举）上验证公平性提升，并给出正式的 **公平改进定理**。 |
| **公平度量随类不平衡的性质** (12) | 系统分析 **6 种主流组公平度量**（如 Equal Opportunity、Positive Predictive Parity、Accuracy Equality）在 **类别不平衡** 与 **受保护组比例** 变化下的敏感性。 | - 给出概率质量函数解析；<br>- 通过 **完美公平概率** 曲线评估度量鲁棒性。 | 结果表明 **Equal Opportunity** 与 **Positive Predictive Parity** 对类不平衡更敏感，推荐在高度不平衡场景中使用 **Accuracy Equality**。 |
| **公平性优化框架** (48) | 两大框架：① **算子‑valued 最小化‑最大化** 目标处理时间序列公平（在 COMPAS 数据集上实现 SOTA）；② **无敏感属性的群体盲偏差修复**（在 Adult Census 数据集上消除偏差）。 | - 提供 **收敛保证**；<br>- 对缺失敏感属性场景提供 **group‑blind** 解决方案。 | 实验显示在不使用敏感特征的情况下仍能显著降低偏差。 |

### 4. 机器忘记与数据保护  
| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **Residual Feature Alignment Unlearning** (13) | 在预训练模型的 **LoRA**（Low‑Rank Adaptation）分解上进行 **残差特征对齐**，实现对指定子集数据的 **高效机器忘记**，且避免对保留数据的性能影响。 | - 只调节 **残差特征** 而不微调全模型；<br>- 目标是 **零残差**（保留集）与 **平移残差**（待忘记集）对齐。 | 多数据集实验显示在保持整体精度的前提下，实现了有效的数据删除。 |
| **RegText** (15) | 如前所述，生成 **不可学习文本** 以防止模型未经授权地学习公开数据。 | 同上 | 同上 |

### 5. 图神经网络（GNN）跨域创新  
#### 5.1 联邦图学习 + “无图”客户端  
| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **FedGLS** (9) | 首次在 **Federated Graph Learning** 环境中处理 **graphless clients**（仅有节点特征无结构），通过 **本地图学习器** 把结构知识从有图客户端迁移。 | - 每个 client 同时训练 **GNN** 与 **特征编码器**；<br>- 使用 **知识蒸馏** 将结构信息保存在 encoder 中并在全局聚合阶段转移。 | 在 5 种基准上显著优于 5 个已有方法，证明在结构不完整的联邦环境中仍能学习高质量 GNN。 |
#### 5.2 供应链中的 GNN  
| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **GNN in Supply Chain Analytics** (17) | 提供 **概念框架、真实业务数据集**（来自孟加拉国 FMCG 公司）以及 **6 项任务**（回归、分类、异常检测等）基准，系统评估 **同质/异质图** 上的 GNN 表现。 | - 详细的 **图结构映射** 与 **任务定义**；<br>- 基准显示 GNN 相比传统机器学习提升 **10‑40%**。 | 为供应链领域的 GNN 研究奠定标准基准，推动后续模型对真实业务的落地。 |
#### 5.3 图数据增强与泛化  
| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **GRATIN** (23) | 基于 **Rademacher 复杂度** 推导的 **泛化误差上界**，指导 **Gaussian Mixture Model (GMM)‑based** 数据增强算法的设计。 | - **理论→算法** 的闭环：上界决定增强策略；<br>- 采用 **GMM** 近似任意分布，兼具 **时间复杂度** 优势。 | 在多个图分类/回归任务上超越现有增强方法，显著提升 OOD 泛化。 |
#### 5.4 多尺度、尺度不变与动态图结构  
| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **ScaleNet** (32) | 将 **图的“缩放 ego‑graph”** 概念引入节点分类，提出 **ScaleNet** 架构通过 **多尺度特征** 实现 **尺度不变学习**。 | - 替代传统**单跳 ego‑graph** ；<br>- 通过 **scaled‑edges** 捕获长程依赖。 | 在 7 个基准（4 同质、3 异质）中 5 项 SOTA，说明尺度不变在异构图上的有效性。 |
| **GACN (Graph Attention Convolutional Network)** (33) | 用 **特征传播 + 二值有效掩码** 处理极稀疏输入，在 **时变几何**（发动机内部流场）上进行 **流场重建**。 | - 通过 **邻域特征插值** 填补缺失点；<br>- **注意力** 加权提升稀疏点的学习效率。 | 对比 CNN 与立方插值，误差更低，且在 **14 倍更大** 的未见域上保持优势。 |
#### 5.5 跨模态与知识图谱  
| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **UniMat** (26) | 在材料科学中统一 **晶体结构、XRD 谱、成分** 三种模态的表征，展示 **对齐** 与 **融合** 两种多模态学习策略的增益。 | - 使用 **对齐** 来提升结构图与 XRD 的相互信息；<br>- 融合后在 **属性预测** 上超越单模态基线。 | 为材料设计提供更鲁棒的联合嵌入。 |
| **MVKTrans** (29) | 为 **多组学** 数据构建 **Multi‑View Knowledge Transfer** 框架，包含 **图对比预训练** 与 **双向跨组
