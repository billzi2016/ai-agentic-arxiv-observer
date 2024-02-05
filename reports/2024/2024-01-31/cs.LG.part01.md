# 2024-01-31 · cs.LG · Part 1/1

> 论文数：51 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑01‑31  cs.LG 研究动态报告  
**文献总量：51 篇**（标题 + 摘要已完整收录）  

> 本报告严格依据各篇摘要，**不做任何推断或捏造**。为帮助非专业读者理解，所有技术概念均配有简要科普解释；专有名词、模型/数据集/方法名称保留英文原文。报告按照 **热点方向 → 代表性工作 → 新颖方法 → 发展趋势** 四大板块展开，力求覆盖每篇论文的核心贡献、技术要点、实验场景与应用领域，并在同一方向中先概括共性后点明差异。

---

## 一、热点研究方向概览  

| 方向 | 涉及篇数 | 代表关键词 |
|------|----------|------------|
| **1. 数据安全、隐私与高效预训练** | 7 | Unlearnable Example, Differential Privacy, Dataset Condensation, Data‑Effective Learning, Model Unlearning, Model Soups, KV‑Cache Quantization |
| **2. 图神经网络 / 图对比学习** | 8 | Graph Contrastive Learning, Cohesive Subgraph, Eigenformer, PF‑GNN, IGCN, GraphMSL, CTAug, Graph Transformers |
| **3. 时间序列预测与对比学习** | 6 | LIFT (leading indicator), DE‑TSMCL, RankSCL, Distillation‑enhanced forecasting, Contrastive learning for weather, Multi‑step forecasting |
| **4. 大模型高效推理与资源自适应** | 5 | Model Soups (RADIN), KVQuant, Dynamic Model Switching, Uniform‑PAC CMDP, Model‑based RL (PLSM) |
| **5. 生成模型与无梯度采样** | 3 | Gradient‑Free Score‑Based Sampling, Synthetic Health Data, SRGAN for seismic |
| **6. 强化学习 / 约束优化** | 2 | Uniform‑PAC for CMDP, Exploration in Policy Gradient |
| **7. 多模态/跨域学习** | 4 | Skill demand‑supply (CHGH), Multimodal AD subtyping (Tri‑COAT), Retrosynthesis augmentation (RetroWISE), Multi‑omics integration (IGCN) |
| **8. 可解释性、校准与安全 Prompt** | 4 | Calibration lens for IRM, Polysemanticity via coding theory, Prompt‑driven safeguarding (DRO), Calibration of OOD models |
| **9. 联邦/分布式学习与系统层面** | 4 | MP‑SL, DeCaPH, Parallel Split Learning, Model‑free unlearning (Dataset Condensation) |
| **10. 其他新颖方法** | 8 | Sobolev‑loss optimal depth/width, Spectral norm of convolutions, Continuous UDA with replay, MoDE (Mixture‑of‑Distilled‑Experts), Weakly‑supervised AI error corrector, etc. |

> **总体趋势**：2024 年 1 月份的 cs.LG 论文聚焦 **“高效、可解释且安全的学习”**。在数据规模日益爆炸的背景下，**以更少的数据或更低资源实现更强表现**（Data‑Effective Learning、Dataset Condensation、Quantization、Model‑Soups）成为显著热点；与此同时，**图结构、时间序列、医学多模态**等 **特定领域的表示学习** 继续深化，并辅以 **对抗性/隐私/校准** 的安全保障。  

---

## 二、代表性工作深度解读  

### 1. 数据安全、隐私与高效预训练  

| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|----------|
| **[1] Game‑Theoretic Unlearnable Example Generator (GUE)** | 将不可学习样本攻击建模为 **非零和 Stackelberg 博弈**；证明在普通训练与对抗训练下均存在均衡点，使受害模型的测试精度最低。 | (① 直接用一阶算法求 Stackelberg 均衡；② 使用 auto‑encoder‑style 生成网络作为 poison attacker；③ 提出新 payoff 函数评价 poison 效果。）| 在多种数据集、不同模型与不同训练比例下展示 poison 效果显著，且生成器能在仅使用 5% 训练数据的情况下泛化至未见样本。 |
| **[20] PrivPGD** | 首个把 **Optimal Transport + Particle Gradient Descent** 融入 **marginal‑based差分隐私合成** 的方法。 | 通过 OT 计算最优传输映射以降低合成误差；利用粒子梯度下降实现高效私有数据生成。 | 在大量公开 tabular 数据集上超越现有差分隐私合成基准，且可嵌入额外业务约束。 |
| **[39] Dataset Condensation Driven Machine Unlearning** | 将 **数据压缩（Dataset Condensation）** 用作机器“忘记”操作的核心，从而显著降低 **近似忘记** 的计算成本。 | ① 新的压缩技术；② 结合压缩后数据的删除/再训练实现快速忘记；③ 展示对 **membership inference / model inversion** 攻击的防御效果。 | 在图像分类任务上实现与全量再训练相近的隐私/效用平衡，且代码已开源。 |
| **[4] A Medical Data‑Effective Learning Benchmark** | 提出 **DataDEL**（31 医疗中心、数百万样本）与 **MedDEL** 基线、**NormDEL** 评估指标，用以衡量 **数据高效学习**（Data‑Effective Learning）在医学基础模型中的表现。 | 强调 **质量 > 数量**；仅用 5% 数据就能达到原始大数据的性能。 | 基准实验显示 MedDEL 在多任务医学预训练上几乎不损失 performance，提供社区统一评估平台。 |
| **[5] Trainable Fixed‑Point Quantization (QFX)** | **全定点量化**（包括 BatchNorm、残差等）在 FPGA 上实现，自动学习 **binary‑point 位移**，并提供 **无乘法器** 的量化方案。 | PyTorch 可微仿真 + HLS 自动生成硬件代码；实现高精度、低 DSP 使用。 | 在 CIFAR‑10 / ImageNet 上超越传统后训练量化；在 AMD Xilinx Ultra96 FPGA 上部署二值化网络时表现卓越。 |
| **[30] KVQuant** | 将 **KV‑Cache** 在大语言模型推理阶段的 **3‑bit量化** 方案化，提出 **Per‑Channel Key Quantization、Pre‑RoPE、非均匀量化、稀疏‑密集混合** 四大技术。 | 1. 通过对 Key 轴的分通道量化匹配分布；2. 在 Rotary Positional Embedding 前量化降低误差。 | 在 LLaMA‑2、Llama‑3、Mistral 系列上实现 <0.1 perplexity 损失，实现单卡 1M、8‑GPU 10M 上下文推理。 |
| **[17] RADIN: Souping on a Budget** | 为 **Model Soups**（多模型权重平均）提供 **资源自适应子集选择** 方案，以 **平均 ensemble logits** 近似 soup 表现并显著降低搜索开销。 | 理论证明 logits 与权重平均的等价性；提供可调预算的 **RADIN** 过程。 | 在 ImageNet 上比基线 greedy 方法提升 4% 性能，且搜索成本显著下降。 |

> **共性**：这些工作均围绕 **“在更少资源/更高隐私约束下保持或提升模型效能”** 进行创新，分别从 **对抗样本、差分隐私、数据压缩、定点硬件、缓存量化、模型融合** 四个层面提供解决方案，展示了 **从理论到系统实现的完整链路**。

---

### 2. 图神经网络与图对比学习  

| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|----------|
| **[7] Graph Contrastive Learning with Cohesive Subgraph Awareness (CTAug)** | 在 GCL 中加入 **子图凝聚感知**，通过 **Topology Augmentation Enhancement** 与 **Graph Learning Enhancement** 两个模块提升增强质量。 | 通过保留子图凝聚属性的图增强生成；理论证明提升下游表示学习的下界。 | 在社交网络、药物图等多种高密度图上实现 SOTA。 |
| **[18] Graph Transformers without Positional Encodings (Eigenformer)** | 提出 **Spectrum‑aware Attention**，直接让注意力层感知 **Laplacian 谱**，从而不需要显式的 **Positional Encoding**。 | 证明 Eigenformer 能表达多种结构连接矩阵，适用于小图。 | 在标准 GNN 基准上与 SOTA Graph Transformers 相匹配。 |
| **[15] PF‑GNN: Differentiable Particle Filtering for Universal Graph Representations** | 将 **个体化与细化 (IR) 搜索树** 的 **粒子过滤** 采样过程嵌入 GNN，近似 **图同构检测** 的指数搜索树。 | 端到端可微、只增加线性时间开销；可与任意 GNN backbone 结合。 | 在 1‑WL 极限数据集及真实图同构任务上持续领先。 |
| **[8] IGCN: Integrative Graph Convolution Networks for multi‑omics** | 为 **癌症分子子类型** 预测设计 **图卷积+注意力** 网络，能够 **患者级别解释**（每种 omics 的重要性）并挖掘 **生物标记**。 | 兼顾预测精度与可解释性；可输出显式的 omics 权重。 | 在多癌种多组学数据集上显著优于现有多模态方法。 |
| **[9] Graph Multi‑Similarity Learning for Molecular Property Prediction (GraphMSL)** | 引入 **无需正负样本划分的多相似度度量**，在多模态（图像、指纹、NMR、SMILES）中统一 **self‑similarity → generalized multi‑similarity**。 | 通过 **pair weighting function** 自动学习相对相似度权重，避免人为偏置。 | 在 MoleculeNet 上提升分子属性预测；在药物发现后置分析中验证有效。 |
| **[6] Rethinking Channel Dependence for Multivariate Time Series Forecasting: LIFT** | 虽然在图章节，但 **LIFT** 属于 **时序图结构**：从 **leading indicator**（局部平稳的前导‑滞后关系）出发，估计并利用 **lead‑lag 步长**。 | 可作为插件与任意时序预测模型耦合；显著提升 5.5% 预测精度。 | 在六个真实 MTS 数据集上验证。 |
| **[13] Graph Multi‑Similarity Learning**（已列） | — | — | — |

> **共性**：这些工作均在 **图结构信息的获取与利用** 上提出 **“不依赖显式手工设计的结构编码”**（如子图凝聚、谱信息、IR搜索树），或在 **图‑多模态融合**（IGCN、GraphMSL）上兼顾 **解释性**。整体趋势是 **用更“自然”的图本身属性替代人工 Positional Encoding**，并将 **可解释/可解释性** 融入图表示学习。

---

### 3. 时间序列预测与对比学习  

| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|----------|
| **[6] LIFT**（已在图章节） | — | — | — |
| **[19] Distillation Enhanced Time Series Forecasting Network (DE‑TSMCL)** | 将 **蒸馏** 与 **动量对比学习** 结合，提供 **learnable mask augmentation**、跨‑样本 & 跨‑时间对比；多任务共同优化提升长序列预测。 | 1. 自动学习时间戳屏蔽策略；2. 对比学习使用 momentum encoder；3. 同时加入监督任务。 | 在多套基准上相较 SOTA 提升最高 27.3%。 |
| **[29] Rank Supervised Contrastive Learning (RankSCL)** | 引入 **排序（rank）信息** 为对比学习加权；在嵌入空间中主动挑选更有信息的正/负样本并使用 **rank loss**。 | 通过 **targeted augmentation + ranking‐weighted loss** 捕获细粒度类内相似度。 | 在 128 个 UCR + 30 个 UEA 数据集上达到 SOTA。 |
| **[24] Efficient Subseasonal Weather Forecast using Teleconnection‑informed Transformers** | 在 **Pangu** 基础上仅调节 **1.1% 参数**，加入 **teleconnection‑aware temporal module**，显著提升两周预报的空间细粒度与物理一致性。 | 利用大气‑海洋遥相关信息；参数高效微调。 | 在四个表层变量、五个高层变量上提升可解释性与预测 skill。 |
| **[28] Epidemic Modeling: Time‑varying SIRD + PSO + Deep Learning** | 将 **ODE‑based SIRD** 与 **粒子群优化**（PSO）+ **Stacked‑LSTM** 融合，实现 **每周参数再估计**，捕捉多波疫情。 | 1. 周期性 ODE 参数估计；2. PSO 定向寻找最优；3. LSTM 预测未来参数。 | 在 USA、India、UK 三国 COVID‑19 数据上全面超越已有方法。 |
| **[30] KVQuant**（虽为 LLM 但与长序列缓存相关） | 为 **长上下文（10M）** 的 KV‑Cache 量化，间接提升 **序列模型的存储效率**。 | — | — |

> **共性**：时间序列方向出现 **对比学习 + 蒸馏**、**加入外部物理信息（遥相关）**、以及 **跨领域多模型融合（SIRD+PSO+LSTM）** 的趋势。**RankSCL** 与 **DE‑TSMCL** 体现了 **在数据稀缺或噪声较大时，通过更细粒度的相似度度量或多任务蒸馏来提升鲁棒性**。

---

### 4. 大模型高效推理与资源自适应  

| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|----------|
| **[30] KVQuant**（详见 1） | — | — | — |
| **[17] RADIN** | 通过 **ensemble logits** 近似 **Model Soups** 的性能，实现 **预算可调的子集搜索**。 | 理论证明 logits 与权重平均等价；提供 **资源‑可
