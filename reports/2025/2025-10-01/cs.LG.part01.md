# 2025-10-01 · cs.LG · Part 1/1

> 论文数：141 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑10‑01 cs.LG 每日研究动态报告  

（本文全部采用中文撰写，严格依据论文摘要内容，所有模型、数据集、方法等专有名词均保留原英文写法，力求信息密度高、结构清晰，兼顾科研工作者与非专业读者的理解需求）

---

## Ⅰ. 当日研究热点概览  

| 热点方向 | 涉及篇数 | 关键关键词 |
|----------|----------|------------|
| **持续学习 / 元学习** | 4 | query‑only attention、meta‑learning、plasticity、catastrophic forgetting、Hessian spectrum |
| **Transformer 与注意力机制新解 / 可解释性** | 7 | query‑only attention、Transformer Cookbook、Differential Attention、Mamba ICL、eNTK特征、Sparse Autoencoder、AbsTopK |
| **图学习与图相似度 / 子图匹配** | 5 | GDLNN、Graph2Region、NC‑Iso、LEAP、VDW‑GNN |
| **大语言模型（LLM）微调、优化器、数据选择** | 9 | Train‑on‑Validation、ZO Fine‑tuner、AbsTopK、Efficient Prompt Refinement、PromptLoop、Train‑on‑Validation、Zero‑order optimizer、CurES、Prompt Curriculum Learning |
| **生成模型（Diffusion / Flow / Tensor Networks）** | 9 | PromptLoop、Diffusion Alignment (DAV)、Efficient Probabilistic Tensor Networks、Riemannian Consistency Model、Selective Underfitting、SCOPED、Temporal Score Rescaling、Random Feature Spiking NN、Neural Diffusion Processes |
| **强化学习（RL）在 LLM / 控制中的新方法** | 10 | TD‑JEPA、RiskPO、AlphaRL、CAPO、M2PO、BroRL、CurES、Reinforcement Learning with Verifiable Rewards、Risk‑based Policy Optimization、RL‑VR 噪声校正 |
| **基于物理/微分方程的学习（端到端、PINN、Physics‑Informed）** | 5 | MS‑PHS GP、UrbanGraph、PIELM、Gated X‑TFC、RheOFormer |
| **贝叶斯 / 主动学习 / 分布鲁棒** | 4 | Bayesian Active ML of Working Memory、Bayesian Distributional Models、DALE、Structural Causal Optimal Transport |
| **应用层面（医学、能源、金融、城市、材料等）** | 12 | 自动放射报告、气候预测、药物设计、人口合成、预测糖尿病视网膜病变、LRM安全、金融风险预测、碳排放预测、医学决策支持、图像去噪、基因表达分类、微波路网分析 |
| **系统/硬件/算法效率提升** | 7 | Composer（混合架构搜索）、Randomized Matrix Sketching、Matrix Sketching for Gradient Monitoring、Panorama（ANNS 加速）、EF21‑Muon（分布式 LMO 优化）、ThinKV（KV 缓存压缩）、Fast frequency reconstruction（Ring Laser） |

> **总体趋势**：  
> 1. **Meta‑Learning 与简化注意力** 正在被重新审视，表明完整的 Transformer 注意力并非实现元学习所必需；  
> 2. **LLM 训练的低成本、高效化**（零阶优化、训练‑验证反转、动态数据挑选）成为热点；  
> 3. **生成模型的可控性与鲁棒性**（Diffusion Alignment, SCOPED, Selective Underfitting）持续受到关注；  
> 4. **物理先验与神经网络的深度融合**（Port‑Hamiltonian GP、UrbanGraph、Gated X‑TFC）在工业、城市、医学等领域展现价值。  

---

## Ⅱ. 细分方向深度分析  

### 1. 持续学习（Continual Learning） & 元学习（Meta‑Learning）  

| 论文 | 核心贡献 | 方法要点 | 任务/实验 |
|------|----------|----------|-----------|
| **[1] Continual Learning with Query‑Only Attention** | 提出**query‑only attention**（只保留 Query，不使用 Key/Value），在不增加计算的前提下显著降低塑性丢失与灾难性遗忘。理论上把该机制与完整 Transformer Attention 与 MAML 关联，形成元学习的统一视角。通过 Hessian 秩的实验发现，保持更高曲率秩的模型塑性更好。 | 简化的注意力层；概念上等价于 **Model‑Agnostic Meta‑Learning**；使用 **selective re‑initialization** 作为基线。 | 在多个连续学习基准（Permuted MNIST、Split CIFAR‑100 等）上超越基准；Hessian 谱分析提供解释。 |
| **[23] Rehearsal‑free and Task‑free Online Continual Learning With Contrastive Prompt** | 通过 **Contrastive Prompt** 与 **Nearest Class Mean (NCM)** 分类器，实现 **无记忆、无任务标签** 的在线持续学习。 | Prompt 产生对比特征；NCM 直接使用类中心进行分类。 | 在两大在线持续学习基准上取得与有记忆基线相当的性能。 |
| **[25] Diagnosing Shortcut‑Induced Rigidity in Continual Learning: The Einstellung Rigidity Index (ERI)** | 引入 **ERI** 评估指标，量化持续学习中“shortcut”导致的刚性（学习新任务的困难）。提供 **Adaptation Delay (AD)、Performance Deficit (PD)、Relative Suboptimal Feature Reliance (SFR_rel)** 三维度解释。 | 在 CIFAR‑100 两阶段任务（第 2 阶段加入伪装蓝紫贴片）上比较 Naive、EWC、DER++、GPM、DGR 等方法。 | 发现多数 CL 方法在有 shortcut 时出现“rigidity”，提示需要更好地防止 shortcut 迁移。 |
| **[55] Are Time Series Foundation Models Susceptible to Catastrophic Forgetting?** | 通过多任务微调实验检验 **TSFM**（时间序列大模型）在连续适应新数据集时的 **灾难性遗忘**。 | 基于 5 种合成周期性数据集，比较微调前后性能。 | 发现虽在新任务上提升，但旧任务性能显著下降，突出现有 TSFM 缺乏稳定‑塑性平衡。 |

> **解读**（科普）：持续学习指机器在“看到新东西”时不忘记已学知识。传统做法需要保存旧数据或明确任务划分，而本文提出的 **query‑only attention**、**contrastive prompt**、以及 **ERI** 指标分别从网络结构、无记忆对比学习和评价体系三个层面探索 **如何在一次性数据流中保持记忆**。  

---

### 2. Transformer 与注意力机制新解 / 可解释性  

| 论文 | 核心贡献 | 方法要点 | 任务/实验 |
|------|----------|----------|-----------|
| **[2] The Transformer Cookbook** | 将散落在文献中的 **Transformer 算法** 汇集成**完整配方**，包括算术实现、数据路由等，提供统一的 **recipes**，帮助新人快速入门并为理论/解释性工作提供基准。 | 系统化的 **feed‑forward 算术、self‑attention 路由** 方案。 | 兼容多种 Transformer 变体的实验验证，兼顾理论复杂度分析。 |
| **[30] Understanding Sensitivity of Differential Attention** | 对 **Differential Attention (DA)** 进行 **对抗鲁棒性** 分析，证明 DA 的 **负梯度对齐** 机制导致对抗扰动放大（梯度范数 ↑、Lipschitz 常数 ↑）。 | 通过理论负梯度对齐推导、实验验证（ViT/DiffViT、CLIP/DiffCLIP）以及深度依赖性实验。 | 在 5 数据集上对比 DA 与标准注意力的攻击成功率。 |
| **[12] Can Mamba Learn In Context with Outliers?** | 首次理论分析 **Mamba**（线性注意 + 非线性门控）在 **In‑Context Learning (ICL)** 下的 **鲁棒性**，指出门控层可抑制异常点，尽管收敛迭代次数略高于线性 Transformer。 | 线性注意 + 门控层；与线性 Transformer 对比理论收敛条件。 | 在二分类 ICL 基准上实验验证。 |
| **[31] Spectral Scaling Laws in Language Models** | 提出 **Spectral Utilization Index (SUI)** 评估 FFN（前馈网络）利用潜在空间的程度，发现 **soft rank** 与 FFN 宽度呈严格幂律增长，**hard rank** 增长缓慢且方差大，暗示大模型的宽度大多被低能量方向占据。 | 四种光谱度量（Hard Rank、Soft Rank、Spectral Concentration、SUI）。 | 在 LLaMA、GPT‑2、nGPT 系列模型上实验。 |
| **[14] AbsTopK: Rethinking Sparse Autoencoders For Bidirectional Features** | 从 **proximal gradient** 视角统一 **SAE**（稀疏自编码器）族，指出现有 SAEs 的 **非负正则化** 只能捕获单向概念（如 male），提出 **AbsTopK** 通过 $\ell_0$ 硬阈值保留绝对值最大的激活，实现 **双向概念**（male ↔ female）。 | 单步近似的 **hard‑thresholding**；在 4 个 LLM 与 7 项 probing/steering 任务上验证。 | 与 **Difference‑in‑Mean**（监督）相当甚至更好。 |
| **[24] Feature Identification via the Empirical NTK** | 通过 **eNTK**（经验神经切线核）特征分解，展示在 **1‑layer MLP/Transformer** 以及 **Gemma‑3‑270M** 中，前几大特征方向与已知 **Fourier、语法** 特征高度对齐，且对 **grokking** 现象的导数呈峰值。 | 计算 **eNTK** 并做特征子空间对齐；跨三种模型层级实验。 | 为 **mechanistic interpretability** 提供新工具。 |
| **[76] Meaningless Tokens, Meaningful Gains** | 揭示在 LLM 推理前插入 **无意义长 token 序列** 能提升激活分布（弱激活被抑制，强激活被放大），从而提升推理准确率。提出 **Activation Redistribution Module (ARM)** 直接在激活层做数值平移，达到同等或更好效果而无需额外 token。 | 统计激活分布、线性平移、实验验证（多模型、多任务）。 | 在数学推理基准上提升 0.5%–1.2% 之类的细微增益。 |
| **[89] Rethinking Thinking Tokens: LLMs as Improvement Operators** | 将 **长链思考 (long CoT)** 看作 **改进算子**，提出 **Parallel‑Distill‑Refine (PDR)**：并行生成多个草稿 → 在文本工作区 **distill** → 基于工作区 **refine**。该流程使 **上下文长度** 与 **推理质量** 可独立调节，甚至在 **并行度 1** 时的 **Sequential Refinement** 仍优于传统长 CoT。 | PDR 框架、并行草稿、工作区压缩、实验对比。 | 在 AIME、MATH 等数学推理集合上实现 +9%~+11% 的准确率提升。 |
| **[95] Prosperity before Collapse: How Far Can Off‑Policy RL Reach with Stale Data on LLMs?** | 对 **离线 RL** 中 **stale rollouts**（旧策略生成的样本）进行理论与实证分析，提出 **Second‑Moment Trust Policy Optimization (M2PO)**：只约束 **importance weight 的二阶矩**，抑制极端离群样本，保持信息量。 | 二阶重要性权重约束；对比 **ProRL** 的收敛表现。 | 在 1.7B‑32B LLM 多任务上验证，数据滞后 256 步仍保持性能。 |

> **解读**（科普）：Transformer 体系的核心是 **注意力**，但最近的工作表明（1）注意力可以被 **极度简化**（只保留 Query）而仍保留学习效率；（2）对 **注意力的微调**（如 Differential Attention、Mamba 的门控）会带来 **对抗脆弱性**；（3）在 **LLM 解释性** 上，**eNTK** 与 **SAE/AbsTopK** 提供了从 **特征空间** 直接观察模型“内部概念”的工具；（4）**激活分布** 与 **冗余 token** 的关联说明了大模型内部的 “信息筛选” 机制。  

---

### 3. 图学习、图相似度与子图匹配  

| 论文 | 核心贡献 | 方法要点 | 任务/实验 |
|------|----------|----------|-----------|
| **[4] GDLNN** | 将专用图结构化语言 **GDL** 与神经网络结合，构建 **GDL layer** 生成可解释的图表示；在经典图分类基准上超越 GNN，解释成本低。 | 通过 **GDL** 语法生成图特征；利用现有解释技术（如 Grad‑CAM）直接解释。 | 多个公开图分类数据集（MUTAG、PROTEINS 等）。 |
| **[11] Graph2Region (G2R)** | 将图节点视作 **闭合区域**，在嵌入空间中恢复邻接模式，形状捕捉结构、体积捕捉规模，使用 **区域重叠** 近似 **MCS** 与 **GED**，一次性预测两者。 | 结构化区域嵌入、形状‑体积双重表征、利用 **MCS‑GED 关系** 推导近似。 | 在 7+ 图相似性基准上提升 60% 相对准确率。 |
| **[13] NC‑Iso** | 引入 **层级依赖** 的 **神经子图匹配**（hierarchy‑aware），通过 **相邻层级依赖图** 保持特征计数与相对位置，搭配 **相似度占优比**（dominance ratio）提升排序质量。 | 递归构建 **node‑rooted subtree** 层级，使用 **相似度占优比** 作为度量。 | 9 个子图匹配数据集，兼顾 **时间效率** 与 **排名准确度**。 |
| **[48] LEAP** | 将 **Euler Characteristic Transform (ECT)** 与其可微分近似 **DECT** 结合，生成 **局部 ECT（ℓ‑ECT）** 作为 **图位置编码**（PE），在多个真实图数据集上提升 GNN 表现。 | 计算几何‑拓扑不变量、局部化后可学习。 | 图分类、节点分类任务。 |
| **[75] VDW‑GNNs** | 引入 **Vector Diffusion Wavelets (VDWs)**，以 **向量扩散映射** 为核心构造 **几何图神经网络**，在合成点云、风场、神经活动等数据上展现鲁棒性与旋转/平移不变性
