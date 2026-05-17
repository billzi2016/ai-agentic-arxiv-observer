# 2026-05-13 · cs.LG · Part 1/1

> 论文数：193 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑05‑13 机器学习（cs.LG）每日研究动态报告**  
*共 193 篇论文（按主题聚类、每篇核心贡献均已保留原始专有名词）*  

---

## Ⅰ. 非自回归生成与扩散模型的最新进展  

| # | 论文标题 | 核心贡献与方法 | 任务/实验 | 亮点 |
|---|----------|----------------|----------|------|
| 1 | **Discrete Stochastic Localization for Non‑autoregressive Generation** | 提出 **Discrete Stochastic Localization (DSL)**：在连续状态空间中使用单位球 token 嵌入，使 Bayes‑optimal 去噪器对 SNR 不敏感；同一网络可支撑整族 per‑token SNR 路径，兼容随机顺序自回归采样。 | 在 OpenWebText 上的非自回归文本生成（T=48~1024 步） | 通过对已有 **MDLM** 检查点进行微调，即可在所有步数预算上显著提升 MAUVE，且无需蒸馏或再训练。 |
| 31 | **Understanding and Accelerating the Training of Masked Diffusion Language Models** | 系统分析 MDM 训练慢的根因——语言的局部信息偏置；提出 **bell‑shaped time sampling** 训练策略。 | One Billion Word Benchmark（LM1B） | 训练速度提升约 4×，生成 perplexity、下游任务表现同步提升。 |
| 51 | **The Efficiency Gap in Byte Modeling** | 对比字节级建模与子词/MDM 的计算成本；发现对 MDM 来说，字节建模的 scaling overhead 更大，归因于上下文脆弱性。 | 多种规模实验 | 为未来的跨模态生成模型提供 “结构化先验” 设计指引。 |
| 151 | **Support‑Before Frequency in Discrete Diffusion** | 证明离散扩散在小噪声极限下先学习 **support**（句法合法性）再学习 **frequency**（细粒度概率），并在 Uniform 与 Absorbing diffusion 上给出机制差异。 | 合成语言任务 + 掩码语言扩散模型 | 为解释扩散模型为什么先捕获语法结构提供理论依据。 |
| 48 | **Do Heavy Tails Help Diffusion?** | 对比 **Heavy‑Tailed (HT)** 与 **Light‑Tailed (LT)** 噪声在扩散/flow‑based 生成中的统计误差界；结果显示 HT 噪声会加大估计难度，导致更差的采样误差。 | 合成与真实数据实验 | 对当前流行的 HT 噪声设计提出警示。 |
| 109 | **Sampling from Flow Language Models via Marginal‑Conditioned Bridges** | 为 **Flow Language Models (FLMs)** 设计基于每步 **token margin‑conditioned bridge** 的采样器，保持每一步的后验边缘分布，避免传统 DDPM 采样导致的单点坍塌。 | 多语言生成基准 | 在质量‑多样性权衡上取得显著提升，且无需额外训练。 |
| 92 | **Path‑independent Flow Matching** | 将 **Flow Matching** 扩展到多参数情形，学习路径无关的向量场并提供 ** Wasserstein Barycenter** 近似。 | 合成和真实数据 | 为多模态/多任务生成提供更稳健的流匹配方案。 |
| 75 | **Support‑Conditioned Flow Matching Is Kernel Smoothing** | 将 cross‑attention 条件流匹配解释为 **Nadaraya–Watson** 核平滑，并预测三种失效模式（高维最近邻坍塌、核与数据几何不匹配、支持不足）。 | 多模态特征实验 | 为理解条件流匹配的局限提供明确的理论视角。 |
| 57 | **Teacher‑Guided Policy Optimization for On‑Policy Reasoning Distillation** | 在 **RLVR** 框架下的 **on‑policy distillation** 中，教师直接在学生上下文上进行 **token‑level 引导**，缓解大政策差距带来的负面采样。 | 推理基准 | 在多项基准上统一超越 RKL‑based OPD 方法。 |
| 140 | **Beyond Perplexity: A Geometric and Spectral Study of Low‑Rank Pre‑Training** | 对 **GaLore、Fira、CoLA、SLTrain、ReLoRA** 五种低秩预训练在 60M‑350M 规模模型的 **loss landscape、谱结构、激活相似度** 进行系统对比。 | 16 项指标、4 维度 | 揭示低秩方法并非单一“等价”方案，每种方法都有独特的几何特性。 |
| 79 | **When is Warmstarting Effective for Scaling Language Models?** | 通过大量实验发现 **保留基模型初始化性能并非必须**；提出 **增长因子 g** 上限概念，超过该上限从头训练更高效。 | 稠密 MLP 与语言模型 | 为模型增长（growth）提供实用的经验法则（≈2×增长最可靠）。 |
| 106 | **Scale‑Sensitive Shattering: Learnability and Evaluability at Optimal Scale** | 证明 **fat‑shattering** 在精确尺度下等价于可学习性，清晰划分了 **估计/可评估** 的边界。 | 理论贡献 | 对学习理论的长期基石提供新解。 |
| 111 | **A Hierarchical Language Model with Predictable Scaling Laws and Provable Benefits of Reasoning** | 通过 **树广播过程** 构造合成语言，验证 **有限上下文** 与 **推理模型** 的抽样行为，给出 **Ω(n)** 上下文需求的下限。 | 合成语言实验 | 为解释为何推理模型在上下文受限时表现更好提供理论依据。 |

> **趋势概述**：  
> - **非自回归生成** 正在突破传统离散扩散的瓶颈，DSL、bell‑shaped time sampling 等技巧显著提升效率与分布保真度。  
> - 对 **扩散噪声分布**（HT vs LT）以及 **采样策略**（Marginal‑Conditioned Bridge、Path‑independent Flow Matching）进行的细粒度分析，为下一代生成模型的理论与实践提供了统一框架。  
> - **低秩预训练** 与 **模型增长** 的实证研究显示，资源受限环境中混合使用 **混合秩**、**微调技巧** 能显著降低成本而不牺牲性能。  

---

## Ⅱ. 模型合并、后合并校准与多任务融合  

| # | 论文 | 方法要点 | 实验与结果 |
|---|------|----------|------------|
| 2 | **Bayesian Model Merging** | **BMM**：双层优化——内层在强锚模型的先验下进行 **激活‑贝叶斯回归**（闭式解），外层通过 **贝叶斯优化** 搜索模块级超参数。提供 **无数据** 版（仅估计 Gram 矩阵）。 | 在视觉（ViT‑L/14，8‑task）和语言（5‑task）上均超越 TA、WUDI‑Merging、TSV；单模型在 8‑task ViT‑L/14 上达到 95.1%（接近 95.8% 的专家平均）。 |
| 32 | **FeatCal** | 利用 **特征漂移** 理论，将 **层级正向校准**（前向闭式解）应用于已合并模型，依据少量校准样本对每层权重进行修正。 | 在 CLIP‑ViT‑B/32 TA 与 GLUE 上分别提升至 85.5% 与 85.2%，显著快于 Surgery/ProbSurgery（仅 4× 训练时间）。 |
| 5 | **Descriptive Collision in Sparse Autoencoder Auto‑Interpretability** | 发现 **描述碰撞**（多个 SAE 特征共享同一自然语言解释）并提出 **collision‑adjusted detection** 与 **discrimination scoring** 两个衡量指标。 | 在 Gemma‑2‑2B 与 Pythia‑70M 上，平均每条注释被 3.07 条特征共享；提出的纠正指标将解释质量提升约 1/3 信息量。 |
| 33 | **Decision Pattern Shift (DPS)** | 用 **GradCAM 通道‑贡献向量** 表征内部决策模式，定义 **DPS** 为该向量与类均值的偏差；DPS 与 **generalization gap** 高度线性相关 (r>0.8)。 | 多模型多数据集实验证明 DPS 能统一解释 **ID / OOD / shortcut** 等多种失效模式。 |
| 19 | **Controlling Logical Collapse in LLMs via Algebraic Ontology Projection over F₂** | 将 LLM 隐层投影到 **F₂** 上形成代数本体结构，提出 **Semantic Crystallisation (SC)** 评估指标；发现 **Late‑layer Collapse** 在多数模型中普遍存在。 | 在 Gemma‑2‑Instruct 上零样本准确率 93.33%（42 对键），跨模型一致。 |
| 43 | **KAST‑BAR** | 为 **EEG 基础模型** 引入 **Dual‑Stream Hierarchical Attention (DSHA)** 捕获非欧几何拓扑，并通过 **Knowledge‑Anchored Semantic Profiler (KASP)** 与 **STAR** 融合专家查询，实现跨任务统一解码。 | 在 6 大下游任务上均显著优于现有 EEG 基础模型。 |
| 71 | **Contextual Bandits for Resource‑Constrained Devices using Probabilistic Learning** | 将 **HD‑CB** 中的累积更新改为 **概率子集更新**（时间衰减），实现 3‑bit 低精度且避免溢出。 | 在 Open Bandit Pipeline 上较二进制 HD‑CB 有显著提升，接近全精度 HD‑CB。 |
| 84 | **Rescaled Asynchronous SGD** | 通过 **按计算时间重新缩放学习率** 解决异构数据导致的偏向问题，保持标准 ASGD 框架不变。 | 理论证明收敛到全局目标，在非凸设置下匹配已知下界；实验验证对数据与系统异构均有效。 |
| 115 | **Tight Sample Complexity Bounds for Entropic Best Policy Identification** | 在 **风险敏感 RL** 中，通过 **KL‑based 探索奖金** 与 **指数效用光滑性** 获得与下界匹配的 **ε⁻²** 采样复杂度。 | 与前沿上界仅相差常数因子。 |
| 102 | **Deep Learning as Neural Low‑Degree Filtering** | 提出 **Neural LoFi**：在梯度下降极限下，层间特征学习等价于 **低阶谱过滤**，解释深层特征的层层构建过程。 | 在 Fully‑Connected 与 ConvNet 上实验验证，能够解释开创性的层级学习现象。 |
| 123 | **High‑Rate Quantized Matrix Multiplication II** | 将 **水位分配（water‑filling）** 与 **WaterSIC** 结合，实现 **基于协方差的高比特率量化**，在 LLaMA‑3‑8B 上比 GPTQ 只差 0.1‑0.2bit。 | 实验证实在高比特率下几乎达到信息论极限。 |
| 131 | **Provable Quantization with Randomized Hadamard Transform** | 在 **TurboQuant** 框架中加入 **dither + HD**，证明与纯随机旋转等价的无偏均方误差界。 | 误差常数逼近理论下限。 |
| 138 | **Rethinking Molecular OOD Generalization via Target‑Aware Source Selection** | 提出 **SCOPE‑BENCH**（按物理化学描述子聚类划分）与 **POMA**（检索‑组合‑适配）框架，实现在极端 OOD 情况下显著降低 MAE（最高 ↓11.2%）。 | 在 3D 分子基准上验证。 |
| 149 | **Neural Fields for NV‑Center Inverse Sensing** | 对 **NV‑center 磁噪声谱** 建立 **tensor‑power‑summed dipolar operator**，并用 **NeTMY**（神经场 + 多尺度优化）实现稀疏源定位。 | 在合成任务中显著超越标量近似。 |
| 167 | **CSI‑JEPA** | 采用 **JEPA** 结构在 **Wi‑Fi CSI** 上做自监督预测；采样 **时‑频变化感知掩码**，提升 10.64% 准确度并实现 98% 标注成本节省。 | 7 项真实任务验证。 |
| 170 | **Mask‑Morph Graph U‑Net** | 在 **Mesh‑based Crash 代理** 中使用 **特征对齐的重心映射** 将固定粗层图结构动态 morph 到每个输入网格，提高了在 OOD 与跨部件迁移上的鲁棒性。 | 实验证明在 3 大基准上误差显著降低。 |
| 172 | **StampFormer** | 融合 **几何（CAD）+材料** 信息，使用 **MAGN** + **HMEIU** 注入材料嵌入，对 **Sheet Metal Stamping** 的 5 大场域实现 <8.5% 相对误差，推理时间 <1 s。 | 对比 FEA 基准。 |
| 181 | **Graph‑Driven Cross‑Industry Real‑Time Monitoring for AML** | 构建 **CIHG** 异构图并通过 **Temporal Dual‑GAT**、对比学习的子图推理提升 17.8% F1，降低误报率。 | 实际金融‑能源数据集。 |
| 185 | **Exact Linear Attention (ELA)** | 通过 **exact kernel decomposition** 实现线性复杂度注意力，提出 **Hadamard‑Exp / Summation‑SE Kernel** 等确保非负、可区分；配合 **Hyper‑Link** 与 **Memory Lobe** 解决梯度爆炸和记忆稀释。 | 在语言 & 视觉任务上比传统线性注意力快 6×、显存省 75%。 |

> **整体观察**  
> - **模型合并** 方向呈现 **贝叶斯层面** 的系统化（BMM）与 **后合并微调**（FeatCal）的双驱动；在大模型的实际部署（如 CLIP、ViT、LLMs）中已展现可观的性能回收。  
> - **可解释性** 研究从 **稀疏自动解释**（Descriptive Collision）深入到 **代数本体投影**（Algebraic Ontology Projection）与 **决策模式漂移**（Decision Pattern Shift），形成对内部表征的多层次诊断体系。  
> - **跨模态对齐** 趋势显著：从 **SMA**（子模态对齐的子模优化）到 **SMA‑derived Submodular Mutual Information**，再到 **TAB‑CF**（Tabular Foundation Model 上下文优化）与 **VIP‑COP**（价值导向的上下文选取），体现 **集合化、子模态信息学** 正在取代传统一对一配
