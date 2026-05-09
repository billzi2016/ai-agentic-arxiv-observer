# 2026-05-05 · cs.LG · Part 1/1

> 论文数：120 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑05‑05 cs.LG 每日研究动态报告**  
（共 120 篇论文，以下内容严格依据摘要撰写，未作任何捏造或推断，所有专有名词、模型、数据集、方法均保留原英文写法）

---

## Ⅰ 热点方向概览  

| 序号 | 方向 | 代表性论文（标题） | 关键关键词 |
|------|------|-------------------|-----------|
| 1 | **视觉‑语言自监督与特征预测** | Text‑Conditional JEPA for Learning Semantically Rich Visual Representations | I‑JEPA、TC‑JEPA、跨模态特征预测、稀疏交叉注意力 |
| 2 | **偏后验驱动的物理场仿真** | Posterior‑First Neural PDE Simulation: Inferring Hidden Problem State from a Single Field | 神经 PDE、后验‑first、歧义屏障、PDEBench |
| 3 | **LoRA 与专家化在扩散模型中的新结构** | Ortho‑Hydra: Orthogonalized Experts for DiT LoRA | DiT、LoRA、Mixture‑of‑Experts、Cayley‑orthogonal |
| 4 | **大语言模型认知层面的理论探索** | Do LLMs have core beliefs?、The Right Answer, the Wrong Direction…、Task Vector Geometry Underlies Dual Modes of Task Inference… | 核心信念、计数瓶颈、任务向量几何 |
| 5 | **核方法与通用 RKHS 构造** | A Universal Reproducing Kernel Hilbert Space from Polynomial Alignment and IMQ Distance | Yat kernel、IMQ、恒正定 |
| 6 | **结构化因果模型的扩展** | Partially Observed Structural Causal Models | POSCM、Kolmogorov‑Arnold‑Sprecher、结构‑机制可辨性 |
| 7 | **无线通信基础模型的 Prompt‑适配** | RFPrompt: Prompt‑Based Expert Adaptation of the Large Wireless Model for Modulation Classification | LWM、深度 Prompt、OOD 鲁棒性 |
| 8 | **图神经网络的隐私删除与安全** | Stable Multimodal Graph Unlearning via Feature‑Dimension Aware Quantile Selection、Graph Reconstruction from Differentially Private GNN Explanations、GRAFT | FDQ、DP‑解释、全局特征归因 |
| 9 | **能源经济‑图神经网络分析** | Will the Carbon Border Adjustment Mechanism Impact European Electricity Prices? A GNN‑Based Network Analysis | CBAM、时空 GNN、功率排序 |
| 10 | **分布式学习中的对抗梯度扰动** | Distributed Learning with Adversarial Gradient Perturbations | L‑smooth 凸函数、子最优间隙、查询复杂度 |
| 11 | **强化学习的细粒度信用分配** | DGPO: Distribution Guided Policy Optimization for Fine Grained Credit Assignment | LoRA‑on‑Attention Q/V、Hellinger 距离、无价值网络 |
| 12 | **增材制造‑LLM 异常检测框架** | LLM‑ADAM: A Generalizable LLM Agent Framework for Pre‑Print Anomaly Detection in Additive Manufacturing | Extractor‑LLM、Reference‑LLM、Judge‑LLM |
| 13 | **多模态专家化的结构化学习** | Toward Structural Multimodal Representations: Specialization, Selection, and Sparsification via Mixture‑of‑Experts | S3、MultiBench |
| 14 | **Mean‑Field 博弈中的模仿学习** | Population‑Aware Imitation Learning in Mean‑field Games with Common Noise | MFG、共性噪声、行为克隆、对抗 Divergence |
| 15 | **大气/光谱 Trace‑Gas 检测全自动化** | Fully Automatic Trace Gas Plume Detection | EMIT、形态学习+光谱拟合、CO、NH₃、NO₂ |
| 16 | **零阶优化（ZO）学习动力学理论** | Learning Dynamics of Zeroth‑Order Optimization: A Kernel Perspective | ZO‑SGD、eNTK、Johnson‑Lindenstrauss |
| 17 | **DP 优化器与噪声校正** | FIBER: A Differentially Private Optimizer with Filter‑Aware Innovation Bias Correction、ELAS、Nora、FiBeR | DP‑AdamW、过滤器感知、2:4 稀疏 |
| 18 | **高维表格学习的新范式** | DynaTab: Dynamic Feature Ordering as Neural Rewiring for High‑Dimensional Tabular Data、TabSurv、CERSA | 动态特征排序、Tabular Transformer、Survival Analysis |
| 19 | **量子‑强化学习** | Quantum Hierarchical Reinforcement Learning via Variational Quantum Circuits | 变分量子电路、Option‑Critic |
| 20 | **自监督跨模态生成与流模型** | PODiff、Flow Matching on Symmetric Spaces、PerFlow、Stable Diffusion 相关 | POD‑空间、对称流、Rectified Flow |
| 21 | **大模型压缩、调优与稀疏化** | Rethinking the Rank Threshold for LoRA Fine‑Tuning、Budgeted LoRA、Echo‑LoRA、HeadQ、LoRA‑Rank 研究 | LoRA‑rank、低秩、KV‑cache 量化 |
| 22 | **算法可解释性与全局解释** | GRAFT、GEM‑FI、Gated Evidential Mixtures、GEM‑CORE、Task Vector Geometry、Jordan‑RoPE | 特征重要性、贝叶斯解释、相对位置编码 |
| 23 | **高效推理、预测与差分方程求解** | LTE‑ODE、PerFlow、Local Truncation Error‑Guided Neural ODEs、Learning Dynamics of ZO、Neural ODE 逆向 | 连续‑离散混合、局部误差引导 |
| 24 | **多任务与共享‑任务特化** | Disentangling Shared and Task‑Specific Representations from Multi‑Modal Clinical Data、Orthogonal Task Decomposition、Multimodal Transformer | OrthTD、医学多模态 |
| 25 | **对齐、RLHF 与策略坍塌** | Explaining and Preventing Alignment Collapse in Iterative RLHF、DASE、Foresighted Policy Optimization、Two‑Call Vote‑Accuracy Curve | RLHF、策略‑RM 交互、投票提升 |
| 26 | **大模型的自我监督理论框架** | Understanding Self‑Supervised Learning via Latent Distribution Matching | LDM、对比、非对比、预测 |
| 27 | **图模型、层级抽样与复杂图学习** | Graph Neural Network based Hierarchy‑Aware Embeddings of Knowledge Graphs、AdaGraph、GRIFDIR、GRIFDIR、GNN‑解释 | 知识图、层次嵌入、图‑卷积、FEM‑Diffusion |
| 28 | **贝叶斯、后验抽样与策略鉴别** | Optimal Posterior Sampling for Policy Identification in Tabular MDP、Bandits on Graphs and Structures、Adaptive Consensus in LLM Ensembles | PAC‑MDP、图‑Bandit、LLM‑集成 |
| 29 | **概率模型、生成式流与采样** | Flow Sampling、Quantile Geometry Regularization for Distributional RL、A Few‑Step Generative Model on Cumulative Flow Maps | Flow‑Matching、无偏采样、R‑离散 |
| 30 | **物理‑驱动方程求解的机器学习** | GRIFDIR、Physics‑Modeled Neural Networks、Deep Wave Network for Modeling Multi‑Scale Physical Dynamics、Learning‑to‑Theorize、Neural Theorizer | FEM‑Diffusion、ODE‑PINN、理论学习 |
| 31 | **强化学习在自动化与策略搜索** | Discovering Reinforcement Learning Interfaces with Large Language Models、Quantum‑HRL、Boolean‑RNN、Heterogeneous R‑Learning | LLM‑接口、RL‑任务接口 |
| 32 | **大模型的安全、隐私与数字取证** | Graph Reconstruction from Differentially Private GNN Explanations、PRIVX、PRIVF、DP‑解释 | 高斯 DP、逆扩散攻击 |
| 33 | **大模型的推理、计数与输出几何** | The Right Answer, the Wrong Direction…、Two Calls, Two Moments…、Task Vector Geometry Underlies Dual Modes… | 计数内部表示、输出头几何、投票‑准确曲线 |
| 34 | **新型优化理论与近似** | Covariance‑Aware Goodness for Scalable Forward‑Forward Learning、On Adaptivity in Zeroth‑Order Optimization、Learning Dynamics of ZO… | 前向‑前向、适应性 ZO、协方差‑好度 |
| 35 | **跨模态、动态图与多任务学习** | S3 框架、S3‑MoE、Specialization‑Selection‑Sparsification、Multimodal Graph Unlearning、Multi‑Bench | 结构化多模态、稀疏化 |
| 36 | **量化、缓存与 KV‑Cache 低位** | HeadQ、KV‑Cache Quantization、Model‑Visible Distortion | 低位量化、分数空间校正 |
| 37 | **其他交叉新颖方向**（如多智能体延迟、分布式学习、生成式模型的少步、GNN‑解释 & 迁移学习）——见后续细分章节。

> 以上是对 120 篇论文的宏观聚类，后文会逐一细化每一类中的 **共性**、**代表性工作**、**创新点与区别**，并对 **值得关注的趋势** 进行展望。

---

## Ⅱ 详细主题拆解

### 1. 视觉‑语言自监督：从特征预测到语义丰富

#### 1.1 代表性工作  
- **Text‑Conditional JEPA (TC‑JEPA)**  
  - 通过 **image captions** 作为细粒度文本条件，利用稀疏交叉注意力 (**sparse cross‑attention**) 调制被遮挡 patch 的特征预测。  
  - 解决 **I‑JEPA** 在视觉不确定性下难以学习语义表征的瓶颈。  
  - 实验显示 TC‑JEPA 在下游任务（尤其需要细粒度视觉理解的任务）上优于对比学习方法，且在 **规模化**（training stability、scaling）方面表现更好。

#### 1.2 关键共性 & 研究趋势  
- **跨模态信息作为先验**：将自然语言描述直接引入视觉自监督，减少遮挡位置的预测不确定性。  
- **稀疏跨模态注意力** 成为连接文本‑视觉的主要技术桥梁，后续可能向 **多语言/多任务** 扩展。  
- **纯特征预测**（feature‑prediction‑only）已被证明能够替代对比学习的正负对构造，预示 **跨模态 Self‑Supervised** 将成为新主流。

---

### 2. 物理场仿真：后验‑first 视角

#### 2.1 代表性工作  
- **Posterior‑First Neural PDE Simulation**  
  - 传统 **field‑to‑future** 预测在仅观测单一 field 时会把不同潜在**problem state** 折叠成同一 deterministic 接口，导致歧义（**ambiguity barrier**）。  
  - 论文提出 **先推后验**：先学习 **posterior** over “最小任务充分的状态”，再基于该后验进行预测。  
  - 在 **PDEBench** 隐蔽元数据任务上将 **nRMSE** 从 0.175 降至 0.132，缩小 **direct‑to‑oracle** 差距 59.4%。  
  - 该框架也提供了 **Bayes downstream** 价值分解、proper scoring rule 训练等理论支撑。

#### 2.2 关键共性 & 研究趋势  
- 对 **单观测** 场景的仿真模型，必须显式建模 **后验分布**，否则会产生 **不可逆的歧义**。  
- **Bayesian 视角** 越来越多地渗透到 **神经 PDE** 与 **物理‑机器学习** 交叉领域。  
- 未来工作可能聚焦 **多模态观测**（图像 + 传感器）联合后验推断，或 **变分后验网络** 的高效实现。

---

### 3. 扩散模型 LoRA 与专家化：Ortho‑Hydra

#### 3.1 代表性工作  
- **Ortho‑Hydra**  
  - 解决 **DiT LoRA** 在 **多风格** 数据上出现的 **style bleed**：单一低秩残差无法容纳多个艺术家指纹，导致优化收敛到平均风格。  
  - 提出 **Cayley‑orthogonal 共享基** + **每个专家的互斥输出子空间**（从预训练权重的前 `Er` 左奇异向量中抽取），使得 **router** 在 **step‑0** 即拥有非退化的评分信号。  
  - 实验对比两种 **HydraLoRA** 基线（全零初始化、Gaussian jitter），显示 **Ortho‑Hydra** 在前 `1k` 步就脱离均匀先验，证明 **cold‑start** 路由机制的有效性。

#### 3.2 关键共性 & 研究趋势  
- **专家化（Mixture‑of‑Experts）** 与 **正交子空间** 共同解决 **低秩残差** 表示能力不足的问题。  
- **路由器梯度信号** 的 **冷启动** 是 LoRA‑MoE 关键瓶颈，未来可能通过 **结构化初始化**、**子空间正交化** 进一步提升。  
- 该工作未直接评估 **生成质量**，提示 **生成评估** 与 **训练动力学** 仍需更系统的对齐研究。

---

### 4. 大语言模型（LLM）认知层面的理论与实践

#### 4.1 核心论文  
| 论文 | 主要贡献 |
|------|-----------|
| **Do LLMs have core beliefs?** | 通过 **Adversarial Dialogue Trees (ADTs)** 在五大领域（science、history、geography、biology、math）探测 LLM 的 **核心信念** 稳定性；发现即便最新模型在争论技巧上提升，仍无法在对话压力下维持长期一致的世界观。 |
| **The Right Answer, the Wrong Direction** | 发现 **Transformer** 在计数任务中内部已有 **计数信息**（线性探针 `R²>0.99`），但与 **数字 token 输出头** 极度正交（`|cos| ≤ 0.032`），导致 **几何读出瓶颈**。两类干预：① 只调数字头的 **row**（小参数）提升约 **60‑100%** 的 constrained digit prediction，但不影响自由生成；② LoRA on Q/V（约 7.67M 参数）显著提升 **greedy** 计数生成（**83.1%**）。 |
| **Two Calls, Two Moments, and the Vote‑Accuracy Curve** | 对 **重复采样**（multiple LLM calls）进行 **二阶矩** 分析，
