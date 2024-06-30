# 2024-06-25 · cs.LG · Part 1/1

> 论文数：68 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑06‑25 cs.LG 每日研究动态报告**  
（共 68 篇论文，按照研究主题聚类并给出每篇核心贡献、方法要点、实验场景与评价）

---

## 1️⃣ 数据质量、数据生成与高效采样  

| 编号 | 论文标题 | 核心贡献 & 方法 | 任务 / 实验 | 主要结论 |
|------|----------|-------------------|------------|----------|
| 1 | **Geometric Median (GM) Matching for Robust Data Pruning** | 提出 **GM Matching**：一种基于几何中位数的贪婪 “herding” 采样算法，保证子集均值逼近几何中位数。理论上相较于均匀采样实现 **\(O(1/k)\) 收敛**（而非 \(O(1/\sqrt{k})\)），且在 **任意 ½ 的破坏点**（breakdown point）下仍保持鲁棒。 | 数据剪枝（pruning），在 CIFAR‑10、ImageNet、LLM 预训练等大规模深度学习基准上进行高比例噪声和强剪枝的对比实验。 | 在高噪声、强剪枝情形下显著提升模型精度，被提出为“鲁棒数据剪枝的强基线”。 |
| 4 | **Generative Expansion of Small Datasets: An Expansive Graph Approach** | 利用 **expander graph** 结构映射与 **Koopman operator** 将非线性潜在空间线性化，结合自注意力自动编码器与 **optimal transport** 进行分布对齐，能够从极少样本生成大规模、信息丰富的数据集。 | 在多个小样本视觉分类基准（CIFAR‑10、SVHN 等）上训练分类器，仅使用合成数据进行微调并与使用真实数据的基线比较。 | 生成数据的分类性能与真实数据相当，表明在 **数据稀缺** 场景下该扩张模型可有效替代传统增强。 |
| 13 | **Generative Modelling of Structurally Constrained Graphs** (ConStruct) | 为 **图扩散模型** 注入硬结构约束（平面、无环等）——通过 **edge‑absorbing noise** 与 **投影算子** 保证 **整个正向/逆向过程** 均满足约束。 | 在合成结构约束基准及真实属性图（数字病理学）上评估，比较生成合法性与质量。 | 达到 **+71.1%** 的合法图比例提升，验证硬约束的实用性。 |
| 28 | **CDQuant: Greedy Coordinate Descent for Accurate LLM Quantization** | 将 **GPTQ** 的层级重建问题改为 **坐标下降**（greedy coordinate descent），在每层最小化重建误差。实现 **2‑4bit** 量化时超越 GPTQ，并可直接替换 QuIP、FrameQuant 等 PTQ 方法的核心模块。 | 对 **Gemma、PaLM‑2** 系列模型做 2‑4bit 量化，报告在 GLUE、语言建模等指标上的性能提升。 | 在极低位宽下保持或提升原始模型精度，展示了 **可扩展到百亿参数** 的量化方案。 |
| 36 | **Data curation via joint example selection further accelerates multimodal learning** (JEST) | 将 **多模态对比学习** 的批次选择问题视为 **joint learnability**，利用 **超批次** 评估每个子批的协同增益，提出 **JEST**：一次性挑选最有价值的子批以加速训练。 | 在大规模图像‑文本对比学习（CLIP‑like）上对比 **单点优先** 与 **JEST** 的收敛速度。 | 以 **13×** 更少迭代、**10×** 更少计算达到相同或更佳性能，突显 **批次协同选择** 的潜在 scaling law。 |

**共性趋势**：  
- **鲁棒采样 / 约束生成** 正在变得更加理论化（GM Matching 的破坏点、ConStruct 的硬约束），并通过 **图结构**（expander / edge‑absorbing noise）实现可控扩增。  
- **高效量化** 进入 **坐标下降** 轨道，摆脱 GPTQ 的二次近似限制。  
- **数据协同选择** 被视为提升 **多模态大模型** 训练效率的关键新维度。

---

## 2️⃣ 图结构学习、对比学习与生成  

| 编号 | 论文 | 关键方法 | 任务 / 数据 | 亮点 |
|------|------|----------|------------|------|
| 2 | **Contrastive General Graph Matching with Adaptive Augmentation Sampling** (GCGM) | 对比学习 + **Boosting‑inspired Adaptive Augmentation Sampler (BiAS)**，在无需任何 side‑information 的情况下挑选最具挑战性的图增强。 | 图匹配（多个公开图匹配数据集） | 超越所有自监督基线，展示 **无侧信息的通用图匹配** 可行。 |
| 6 | **TopoGCL: Topological Graph Contrastive Learning** | 引入 **拓扑不变性** 与 **extended persistence landscapes (EPL)** 作为对比视图，捕获高阶子结构；提供理论 **稳定性** 证明。 | 11/12 图分类基准（生物、化学、社交） | 在 **噪声鲁棒** 场景显著提升，验证了 **拓扑信息** 在 GCL 中的价值。 |
| 9 | **Efficient Graph Optimization via Distance‑Aware Graph Representation Learning** (DRTR) | **Distance Recomputator**（自适应注意力剪枝）+ **Topology Reconstructor**（动态重连远距离节点），实现 **深层多跳** 信息流。 | 多种图分类、图回归基准 | 计算开销 ≤ 20% 额外，兼顾 **表达力** 与 **可扩展性**。 |
| 10 | **BlockLLM: Memory‑Efficient Adaptation of LLMs by Selecting and Optimizing the Right Coordinate Blocks** | 基于 **块坐标下降**（Block Coordinate Descent）只更新极少参数块（<5%），不改变模型结构。 | GLUE 微调、Llama‑2 C4 预训练 | 在极低显存下保持 **state‑of‑the‑art** perplexity，强化 “参数不变” 的微调思路。 |
| 14 | **Stacked Confusion Reject Plots (SCORE)** | 将 **reject curve** 与 **混淆矩阵** 叠加，提供 **层次化可视化**，帮助非专家直观理解模型在不同置信度阈值下的错误分布。 | 人工高斯数据、真实分类任务 | 代码已开源，可直接用于安全关键系统的风险评估。 |
| 18 | **SE‑VGAE: Unsupervised Disentangled Representation Learning for Interpretable Architectural Layout Design Graph Generation** | **Style‑based Edge‑augmented VGAE**，配合 **Transformer‑encoder**、**latent disentanglement** 与 **style‑based decoder**，实现属性图（多模态）生成并可解释。 | 新建建筑布局图数据集（大规模真实 floor‑plan） | 首个针对 **建筑布局** 的 **可分解潜因子** 方法，生成多样且结构合理的图。 |
| 19 | **CuDA2: An approach for Incorporating Traitor Agents into Cooperative Multi‑Agent Systems** | 将 **Trait Markov Decision Process (TMDP)** 与 **Curiosity‑Driven Adversarial Attack (RND‑driven intrinsic reward)** 融合，使 “叛徒” 通过碰撞间接扰乱合作系统。 | SMAC 多智能体对抗基准 | 在 **不直接干扰** 的前提下实现同等甚至更强的攻击效果。 |
| 20 | **A Critical Analysis of the Theoretical Framework of the Extreme Learning Machine** | 通过 **反例构造** 与 **证明反驳**，指出 ELM 两大核心定理缺乏严谨数学依据，并提供 **可解释的替代陈述**。 | 经典回归/分类数据集 | 为 **ELM** 的理论完善提供方向，提醒社区审慎使用。 |
| 21 | **Mind the Graph When Balancing Data for Fairness or Robustness** | 基于 **因果图** 分析数据平衡对公平/鲁棒性的影响，指出 **不考虑图结构** 时平衡可能导致 **干扰其他缓解手段**。 | 合成与真实公平基准 | 强调在 **因果图** 框架下进行 **数据平衡** 的必要性。 |
| 24 | **WAVE: Weight Templates for Adaptive Initialization of Variable‑sized Models** | 将 **模型初始化** 看成 **多任务学习**，使用 **Learngene** 中的 **Kronecker‑约束蒸馏** 生成 **size‑agnostic weight templates**，配合 **轻量化 weight scalers** 实现跨深宽的快速适配。 | 变宽/变深的 ResNet、Transformer 基准 | 在 **不同规模模型** 上均取得 **SOTA** 初始化效果，支持 **跨任务迁移**。 |
| 25 | **Preserving Node Distinctness in Graph Autoencoders via Similarity Distillation** | 通过 **KL‑约束** 将原图的 **pairwise similarity** 蒸馏至重构图，防止节点表示塌陷。 | 三类图任务（节点分类、链接预测、图生成） | 简单 plug‑and‑play 方法显著提升 GAEs 的 **表示多样性**。 |
| 30 | **Distributed Training of Large Graph Neural Networks with Variable Communication Rates** | **可变压缩** 方案：在压缩率与梯度误差之间进行 **自适应调节**，理论证明收敛到 **全通信等价** 解。 | 大规模分布式 GNN（OGB‑Products、Reddit） | 在任意通信预算下均优于固定压缩率的基线。 |
| 55 | **Efficient and Effective Implicit Dynamic Graph Neural Network** (IDGNN) | 将 **隐式 GNN** 推广至 **时变图**，使用 **双层优化**（等价于 **bilevel**）并保持 **fixed‑point** 稳定性，实现 **单循环** 训练，理论上加速 **≤1600×**。 | 动态节点分类/回归基准（UCI‑Dynamic） | 首个 **隐式‑时序 GNN**，克服了迭代梯度的高成本。 |
| 58 | **GraphSnapShot: Caching Local Structure for Fast Graph Learning** | 将 **局部子图快照** 缓存于内存，提供 **快速读取 / 更新** 接口，显著降低 **消息传递** 计算与显存占用。 | 大规模动态图（社交、推荐） | 训练加速 **30%**，显存削减 **73%**，代码已开源。 |

**共性趋势**  
1. **对比学习** 越来越注重 **结构/拓扑增强**（TopoGCL、GCGM、DRTR），通过 **自适应增强采样** 或 **高阶子结构** 把图的潜在信息搬进表征。  
2. **生成式图模型** 正在向 **硬约束**（ConStruct）和 **可解释潜因子**（SE‑VGAE）方向发展，兼顾合法性与可解释性。  
3. **分布式与内存优化** 通过 **可变压缩**、**缓存快照**、**隐式固定点** 等技术，将 **大规模 GNN 训练** 的瓶颈进一步压缩。  

---

## 3️⃣ 连续学习（Continual Learning, CL）与灾难性遗忘  

| 编号 | 论文 | 方法核心 | 实验基准 | 关键结论 |
|------|------|----------|----------|----------|
| 5 | **Unlocking Continual Learning Abilities in Language Models** (MIGU) | 基于 **output magnitude** 的 **L1‑归一化** 约束，在 **线性层** 进行 **大幅度梯度更新**，无需 rehearsal 与任务标签。 | T5 / RoBERTa / Llama‑2 在 4 大 CL 基准（continual finetune / pre‑train） | 在 15‑task 基准上提升 **15.2%** 平均准确率，可直接嵌入现有 CL 框架。 |
| 16 | **Retrospective Feature Estimation for Continual Learning** | 引入 **Retrospector modules**（小型特征映射网络）逆向校正当前特征，使之回到 **旧任务特征空间**，实现 **特征回溯**。 | CIFAR‑10/100、Tiny‑ImageNet CL 任务 | 与代表性 CL 方法相比在保持旧任务性能上表现更好，展示了 **特征逆向对齐** 的潜力。 |

**趋势**：  
- **梯度 magnitude** 与 **特征逆向** 成为 **非 rehearsal** 的新方向，强调 **模型内部结构**（线性层、特征空间）的自适应利用。  
- 通过 **任务‑无关** 的约束实现 **跨模型、跨任务** 的通用 CL 能力。

---

## 4️⃣ 大语言模型（LLM）训练、适配、量化与内存优化  

| 编号 | 论文 | 方法亮点 | 适用场景 | 实验表现 |
|------|------|----------|----------|----------|
| 8 | **A Comprehensive Solution to Connect Speech Encoder and Large Language Model for ASR** | 提出 **部分微调 + LoRA** 方案、**matching loss** 增强语音‑文本对齐、并在 **insertion error** 上加入专门的 **训练/推理技巧**。 | Librispeech 语音识别 | 费用最低的 **部分微调** 达到最好效果，匹配损失显著降低插入错误。 |
| 10 | **BlockLLM** | **块坐标下降** 只更新 <5% 参数，保持原始训练流程，兼容 **预训练/微调** 两种任务。 | GLUE、Llama‑2 C4 预训练 | 在显存显著削减的同时，保持 **SOTA perplexity**。 |
| 28 | **CDQuant** | **坐标下降** 代替 GPTQ 重建误差最小化，提升 2‑4bit 量化质量。 | Gemma、PaLM‑2 | 在多数 PTQ 基准上超越 GPTQ，进一步提升 QuIP、FrameQuant。 |
| 32 | **Grass** | **结构化稀
