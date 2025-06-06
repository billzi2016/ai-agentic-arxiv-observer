# 2025-06-02 · cs.LG · Part 1/1

> 论文数：131 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑06‑02 cs.LG 每日研究动态报告**  
（共 131 篇论文，全文摘要已完整解读，以下内容严格依据原文，未进行任何捏造。为方便阅读，报告按研究主题归类，并在每个主题下先给出概览，再对各篇论文的核心贡献、方法要点、实验场景与主要结果作具体说明。所有模型、数据集、算法名称均保留英文原词。）

---

## Ⅰ 热点方向概览

| 方向 | 关注点 | 代表性子方向 | 关键趋势 |
|------|--------|--------------|----------|
| **① 模型可靠性与隐私** | 对抗性数据腐蚀、机器取消学习（unlearning）、差分隐私、后门防御、模型指纹 | - 数据质量/结构化腐蚀（SAVAGE）<br>- 过度取消与再学习攻击（Spotter）<br>- 不变性在 LLM 取消学习中的作用（ILU）<br>- 结构化模型指纹（TensorGuard） | 趋向 **系统化评估**（SAVAGE、ThinkEval）和 **理论化防护**（Spotter、ILU、SGD‑based防御），并出现 **跨模型/跨任务鲁棒性** 的统一框架（如 ILU、Spotter）。 |
| **② 大模型训练与推理的资源/能耗优化** | 通信压缩、激活量化、低秩/量化混合、模型并行、CPU 推理、能耗度量 | - 模型并行压缩（Protocol Models）<br>- 激活量化 TAH‑Quant<br>- 低秩/量化协同（ODLRI）<br>- 训练/推理能耗度量（Energy Considerations） | 从 **数据并行到模型并行** 的通信瓶颈突破（Protocol Models、TAH‑Quant），向 **硬件友好**（CPU‑Cache、TAH‑Quant、NoiseAR）和 **能耗透明化**（Energy Considerations）发展。 |
| **③ 生成模型与扩散/采样新范式** | 初始噪声先验、后训练奖励对齐、破坏‑恢复采样、跨任务控制 | - NoiseAR（自回归初始噪声）<br>- Ψ‑Sampler（SMC‑导向奖励对齐）<br>- Adaptive Destruction（可学习破坏过程）<br>- DIME（多结果医疗分布） | **从固定高斯噪声向可学习、可条件化的噪声先验**迁移（NoiseAR），并将 **后训练奖励对齐** 通过 SMC、破坏‑恢复等方式系统化。 |
| **④ 图神经网络与结构化学习** | 高效的 GNN‑NAS、统一搜索框架、药物发现、关系数据库图建模、动态图卷积 | - UGAS+GC（Few‑shot 图 NAS）<br>- GNN 在药物发现的综述（Recent Developments in GNNs for Drug Discovery）<br>- RDB2G‑Bench（自动 RDB‑to‑graph 建模）<br>- TimeGraph（时序因果合成数据）<br>- SOC‑DGL（双图学习用于 DTI） | **统一搜索+分割梯度贡献**（GC）提升可扩展性；**从单一任务转向跨任务、跨数据的自动图建模**（RDB2G‑Bench、TimeGraph）。 |
| **⑤ 大模型微调/指令调教与数据选取** | Token‑级信息量、层次式筛选、强化学习+知识蒸馏、推理时自检 | - T‑SHIRT（Token‑Selective Hierarchical Data Selection）<br>- Incentivizing LLMs to Self‑Verify Their Answers<br>- REASONING COMPILER（LLM‑驱动编译器）<br>- KDRL（统一 KD+RL） | 把 **细粒度数据质量评估**（T‑SHIRT）和 **自我验证**（Self‑Verify）结合到 **指令调教的闭环学习**，并引入 **LLM‑驱动的系统级优化**（REASONING COMPILER）。 |
| **⑥ 强化学习方法论创新** | Actor‑Critic 更新顺序、双向 KL、二阶优化、可解释性、鲁棒性 | - FedRAC（PPO 在联邦 RL 中的更新顺序）<br>- Bidirectional SAC（前向+逆向 KL）<br>- Policy Newton (RKHS)<br>- Leveraging Analytic Gradients in Provably Safe RL | 从 **算法细节（更新顺序、KL 方向）** 出发提升收敛/鲁棒性，同时 **将非参数 RKHS 与二阶优化结合**（Policy Newton），展示对安全、样本效率的双重关注。 |
| **⑦ 可解释性、可解释评估与模型审计** | Shapley 时序解释、编辑后泄漏评估、L‑P解释、软最大温度效应 | - ShaTS（时间序列 Shapley）<br>- ThinkEval（编辑后知识泄漏）<br>- Revisiting LRP（加入位置编码）<br>- Unpacking Softmax（温度导致表示压缩） | 将 **解释方法拓展到时序、结构化、编辑后** 场景，**洞察表示压缩机制**（Softmax）并提供 **审计基准（ThinkEval）**。 |
| **⑧ 理论分析与学习几何** | 软最大温度、注意力索引模型、等变网络的通用性、相对黎曼几何 | - Unpacking Softmax<br>- Bayes optimal learning of attention‑indexed models<br>- On universality classes of equivariant networks<br>- Connecting Neural Models Latent Geometries with Relative Geodesic Representations | **从宏观理论层面解释深度网络的几何/统计属性**，为后续方法提供 **可证明的分析框架**。 |

---

## Ⅱ 代表性工作详解（按主题分组）

### 1️⃣ 模型可靠性与隐私

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **Self‑Refining Training for Amortized Density Functional Theory** | 通过**自我迭代采样‑训练**机制，降低对大规模 DFT 数据集的依赖，实现 DFT 输出的深度学习近似。 | 同步训练模型并生成用于训练的分子构象，目标是最小化 KL‑上界（Boltzmann 分布）。 | 与传统基于预采样的数据集的模型对比，展示在能量预测上同等或更好。 |
| **Stress‑Testing ML Pipelines with Adversarial Data Corruption (SAVAGE)** | 提出**因果图‑驱动的结构化数据腐蚀模型**并通过**双层优化**发现最具破坏性的子人口。 | 依赖依赖图与可参数化腐蚀模板，实现对整个管线（包括不可微模型）的黑箱评估。 | 在数据清洗、偏公平学习、uncertainty quantification 等任务上，仅 5 % 的结构化腐蚀即可显著削弱性能，比随机腐蚀更具破坏力。 |
| **Unlearning's Blind Spots** | 明确定义**过度取消 (over‑unlearning)** 与 **原型复学攻击**，并给出度量 OU@ε 与防护目标 Spotter。 | Spotter 结合遮蔽的知识蒸馏和类内离散 loss，抑制邻近忘记类的表现退化并防止原型复学。 | 在 CIFAR、TinyImageNet、CASIA‑WebFace 上实现 SOTA，显著降低 OU@ε 并抵御原型攻击。 |
| **Invariance Makes LLM Unlearning Resilient Even to Unanticipated Downstream Fine‑Tuning (ILU)** | 首次将 **不变风险最小化 (IRM)** 融入 LLM 取消学习，提升对任何下游微调的鲁棒性。 | 正则化框架 ILU，使得被取消的知识在特征空间上保持不可变；通过任务向量分析解释机制。 | 在 WMDP 与 MUSE 基准上超越 NPO、RMU，证明在多任务微调下保持强取消效果。 |
| **Gradient‑Based Model Fingerprinting for LLM Similarity Detection and Family Classification (TensorGuard)** | 提出 **基于梯度响应的指纹**，在不依赖水印或训练数据的前提下识别模型家族。 | 随机输入扰动后收集各层梯度统计，利用 K‑Means（带启发式中心）进行家族聚类。 | 对 58 个模型（8 种基模型）实现 94 % 分类准确率，展示在模型版权追踪中的可行性。 |
| **ThinkEval** | 建立 **跨事实因果图** 评估框架及 **KnowGIC** 基准，系统量化编辑技术的 **间接知识泄漏**。 | 通过构造编辑前后因果图，捕捉多步推理路径的泄漏。 | 对 AlphaEdit、RECT、ROME、MEMIT、PRUNE 在多模型上评估，发现现有方法难以兼顾抑制泄漏与保持相关知识。 |
| **Adversarial Causal Tuning (ACT)**（在 **Time‑Series** 篇） | 将 **GAN‑style 对抗训练** 与 **AutoML** 相结合，搜索最符合真实时序因果结构的因果模型。 | 多判别器 + 置换检验；将 BDF 隐式时间步数引入反向传播。 | 在真实/半合成/合成数据集上实现最佳因果模型选择，验证对时序生成的必要性。 |

> **趋势**：从 **数据层面的结构化攻击**（SAVAGE）到 **模型内部的梯度/信息流指纹**（TensorGuard），再到 **理论化的鲁棒正则化**（ILU、Spotter），形成完整的 **攻击‑防御‑审计闭环**。

### 2️⃣ 大模型训练、通信压缩与能耗

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **Protocol Models** | 首次在 **模型并行** 场景提出 **99 %** 激活/梯度压缩，保持与中心化 100 Gbps 数据中心等效收敛。 | 利用 Transformer 递归结构预定义低维子空间，用于前向/反向激活的 **投影‑重构**。 | 在 80 Mbps 消费级网路上训练数十亿参数模型，验证收敛不受影响。 |
| **TAH‑Quant** | 面向 **pipeline 并行** 的 **Tile‑wise Adaptive Hadamard Quantization**，在 3‑4 bit 量化下实现 4.3× 吞吐提升。 | 细粒度 Tile‑级自适应位分配 + Hadamard 变换 + pivot‑swap 抑制异常值。 | 在多种 Transformer 大模型训练中验证收敛速率 O(1/√T)。 |
| **NoiseAR** | 提出 **自回归初始噪声先验**，让初始噪声具备结构化、条件化（可随文本提示）属性。 | 将噪声先验的参数建模为 **空间/patch‑层自回归**，支持条件化控制。 | 在图像/文本→图像等任务上提升采样质量、文本一致性。 |
| **Ψ‑Sampler** | 将 **Sequential Monte Carlo (SMC)** 与 **pCNL**（预条件 Crank‑Nicolson Langevin）相结合，以奖励‑感知的后验初始化提升对齐。 | 通过 pCNL 采样高维后验，避免仅用高斯先验导致的低效。 | 在布局‑图像、数量感知、审美偏好等 3 项任务中显著提升对齐效果。 |
| **Energy Considerations for Large Pretrained Neural Networks** | 量化 **训练/压缩过程的电能消耗**，系统比较 **Steganographic Capacity Reduction、Pruning、Low‑rank
