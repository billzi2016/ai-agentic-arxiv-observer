# 2025-11-20 · cs.LG · Part 1/1

> 论文数：78 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2025‑11‑20 cs.LG 每日研究动态报告  
（共 78 篇论文，按主题聚类并逐篇概括核心贡献）

---

### Ⅰ. 报告概览  
本日的 cs.LG 论文围绕 **四大热点**展开：

| 热点 | 包含的子方向 | 代表性工作 |
|------|--------------|-----------|
| **① 大规模表格 / 结构化数据模型** | 基于树‑嵌入的统一表格大模型、表格数据增强、表格稀疏学习 | iLTM、Boosting Predictive Performance on Tabular Data…、AssayMatch、Data‑Efficient and Robust Trajectory Generation (间接涉及表格嵌入) |
| **② 图神经网络与图结构学习** | 低阶/高阶图卷积、度量‑稳定的谱 GNN、图‑对抗/解释、图‑对比学习、图‑因果发现 | GESC、L‑JacobiNet / S‑JacobiNet、HybSpecNet、Graph Diffusion Counterfactual Explanation、GCL‑OT、When Structure Doesn’t Help、Gauge‑Equivariant Graph Networks, 等 |
| **③ 因果推断 / 反事实与决策支持** | 因果发现、时间序列因果估计、因果生成、因果模型在 LLM 中的融合 | CARE、Synergizing Deconfounding and Temporal Generalization, CausalMamba, Causal Synthetic Data Generation in Recruitment, Counterfactual explanations (Graph Diffusion) |
| **④ 基础模型的可编辑性、节能与高效推理** | 机器删除、结构化剪枝、低秩适配、模型蒸馏、并行进化体、少样本学习、LLM‑驱动奖励/解释 | Descend or Rewind? Stochastic Gradient Descent Unlearning, Change‑of‑Basis Pruning via Rotational Invariance, ILoRA, Agent0, CARE, ODE‑ViT, FlashCache, BlockCert, Evolution Strategies at the Hyperscale |
| **⑤ 时序、预测与控制** | 长期时间序列 forecasting、物理约束的预测、强化学习在预测/控制中的应用 | FreqFlow、DDTime、Physics‑Guided Inductive Spatiotemporal Kriging, Optimal Control via RL (Optimizing Operation Recipes), Wind Power Probabilistic Forecasts, TD‑Error‑Driven Regularization, etc. |
| **⑥ 联邦学习、隐私与安全** | 异构客户端聚合、差分隐私 SGD、动态参与、攻击检测 | ILoRA、Dynamic Participation in Federated Learning, DP‑SGD Almost‑Sure Convergence, Robust Federated Learning for IoT, etc. |
| **⑦ 多模态与大模型推理加速** | 多模态 KV‑Cache 压缩、流匹配、跨模态推理、奇异向量生成 | FlashCache, Revise Multimodal KV Cache Compression, TLT (Adaptive Drafter), FMPlug, FM‑based Inverse Problems, etc. |
| **⑧ 其它新颖应用** | 医疗/环境/能源预测、化学/CAD 生成、自动化招聘/裁判、动物监测等 | SPIN (PM2.5), Critical Heat Flux diffusion, MamTiff‑CAD, AI‑enhanced lobster acoustic classification, Breast Cancer prediction with LLM‑inferred confounders, etc.  

以下章节将 **逐热点**展开，先概述该方向的共性趋势，再对每篇论文的 **核心贡献、方法要点、实验对象与评估** 进行简要而完整的描述。所有专有名词、模型与数据集均保留原英文。

---

## Ⅱ. 热点细分与代表性工作

### 1️⃣ 大规模表格学习与数据增强  

| 论文 | 核心贡献 | 方法亮点 | 任务/数据 |
|------|----------|----------|------------|
| **iLTM: Integrated Large Tabular Model** | 首个 **“Large Tabular Foundation Model”**，在 1,800+ 分类数据集上预训练，统一 **树嵌入 + 维度‑无关表征 + 超网络 + MLP + 检索** 五大模块。轻微微调即能迁移到回归任务，整体性能超过调优的 GBDT 与现有深度表格模型。 | - **Meta‑trained hypernetwork** 用于在微调阶段直接产生任务特定的权重。<br>- **检索模块** 利用已有数据表征进行相似任务检索，减少任务特定调参。 | 表格分类 & 回归（小到中等规模、稀疏高维），实验覆盖多数公开表格基准。 |
| **Boosting Predictive Performance on Tabular Data through Data Augmentation with Latent‑Space Flow‑Based Diffusion** | 提出 **树驱动的潜在空间扩散**（PCAForest / EmbedForest / AttentionForest），在潜在空间中利用 **GBDT** 学习向量场，实现少数类 **oversampling**。在 11 个医疗/金融/制造数据集上提升少数类召回率。 | - 采用 **条件流匹配** + **梯度提升树** 作为向量场学习器，避免传统 GAN/ VAE 在表格上不稳定的缺点。<br>- 三种嵌入策略分别在精度‑效率上提供不同折中。 | 极度不平衡的表格分类任务，重点评估少数类 Recall 与整体校准。 |
| **AssayMatch: Learning to Select Data for Molecular Activity Models** | **数据选择框架**：通过 **数据归因** 为每个 assay 打分，再用这些分数微调 **语言嵌入**（基于 assay 文本），在未知标签的测试集合上挑选最匹配的训练 assay。所选子集模型在 9/12 目标‑模型组合上优于全量数据模型。 | - 归因方法能够在 **未标记测试集** 上进行选择，贴合真实药物发现的“未知目标”情形。<br>- 语言模型对 assay 描述的微调捕获 **兼容性** 而非单纯语义相似。 | 分子活性预测（ChEMBL 之上），跨 2 种网络结构（GCN、MLP）验证。 |
| **Self‑supervised and Multi‑fidelity Learning for Extended Predictive Soil Spectroscopy** | 采用 **Variational Auto‑Encoder** 在大规模 MIR 光谱库上自监督预训练，得到 **潜在光谱嵌入**；随后冻结 MIR 解码器，将 **NIR 编码** 与 MIR 解码器拼接，实现 **NIR→MIR** 频谱转换并用于 9 种土壤属性预测。 | - 利用 **未标记 MIR 数据** 与重复扫描进行 **数据增强**。<br>- **跨频谱迁移** 通过冻结解码器实现低成本 NIR 预测的性能提升。 | 土壤光谱回归（NIR / MIR），评估基准为 KSSL 金标准测试集。 |
| **Data‑Efficient and Robust Trajectory Generation through Pathlet Dictionary Learning** | 通过 **Pathlet**（二元向量 + 词典）表示城市轨迹，结合 **VAE + 线性解码器** 学习 **路径段字典**，实现 **噪声鲁棒** 的轨迹生成，且相较于强基线提升 35.4%（精度）与 26.3%（召回）。 | - **概率图模型** 对路径生成过程进行显式建模。<br>- 条件模型能够在 **时间/空间约束** 下生成定制轨迹。 | 城市移动轨迹数据（两真实数据集），下游任务包括轨迹预测、数据去噪。 |

**共性趋势**  
- **统一大模型**（iLTM）与 **自监督预训练** 正在从根本上提升表格/结构化数据的特征表征能力。  
- **基于树的生成/增强**（AttentionForest、AssayMatch）体现了 **跨模态/跨任务信息共享**（文字⇔表格、光谱⇔土壤）在实际业务中的价值。  
- **任务无关的潜在空间** 成为少数类/噪声抑制的核心手段，且 **数据选择** 正向 “只训练有价值的实验” 方向迈进。

---

### 2️⃣ 图神经网络（GNN）与图结构学习  

| 论文 | 核心贡献 | 方法亮点 | 任务/数据 |
|------|----------|----------|-----------|
| **Gauge‑Equivariant Graph Network via Self‑Interference Cancellation (GESC)** | 用 **U(1) 相位连结 + 秩‑1 投影** 替代传统加法聚合，显式抑制 **自干扰**，在多种基准上显著提升对 **异构图** 的鲁棒性。 | - 首次在 **gauge‑equivariant GNN** 中引入 **干扰消除层**。<br>- 通过 **符号感知门** 调整负相关邻居的影响。 | 同质/异质图分类、节点回归等公开基准。 |
| **L‑JacobiNet and S‑JacobiNet** | 对比 **自适应 Jacobi 多项式滤波** 与 **层归一化的 ChebyNet**，发现 **[-1,1] 区间的数值稳定性**（K>20）优于 **[0,∞) 区间的适应性**，且 **S‑JacobiNet**（ChebyNet+LayerNorm）在 4/5 数据集上更好。 | - 细致的 **谱域分析**（α、β 可学习 vs. 固定）。<br>- 揭示 **“Stabilization才是ChebyNet的主因”** 的新认识。 | 5 大图基准（包括异构/同构）|
| **HybSpecNet** | 将 **稳定 ChebyNet** 与 **适应性 KrawtchoukNet** 通过 **Late Fusion**（梯度路径隔离）组合，克服 **Instability Poisoning**（高 K 时的 NaN/Inf 爆炸），在 K=30 仍保持 SOTA 性能。 | - 通过 **梯度隔离** 防止不稳定分支侵蚀整个模型。<br>- 对比 **Naïve concatenate** 的实验证明。 | 同质/异质图基准，尤其在高阶多项式 (K≥25) 场景。 |
| **GCL‑OT: Graph Contrastive Learning with Optimal Transport** | 对 **文本属性图** 引入 **多粒度异质性**（完整、部分、潜在同质），使用 **RealSoftMax**、**prompt‑based filter** 与 **OT‑guided 软监督**，实现对异构图的 **双向结构‑文本对齐**。 | - **Optimal Transport** 统一处理不同程度的异质性。<br>- 通过 **软监督** 发掘潜在同质邻居。 | 文本属性图 (7+ 基准)，显著超越 SOTA 对比学习方法。 |
| **When Structure Doesn't Help** | 系统实验显示 **仅使用节点文本** 已能取得强基线，绝大多数 **结构编码**（GNN、邻接矩阵、图模板）对 LLM 的图推理 **产生边际或负面增益**。 | - 对比 **文本‑only LLM**、**文本+GNN**、**模板‑LLM** 四类方案。<br>- 结果颠覆传统“结构必有帮助”的假设。 | 文本属性图（分子、引用、社交网络），任务包括节点/图分类。 |
| **Graph Diffusion Counterfactual Explanation** | 将 **离散扩散模型 + classifier‑free guidance** 用于 **图对抗解释**，能够生成 **结构最小变化** 的反事实（分类或连续属性），保持分布内性。 | - 首次将 **扩散** 与 **图结构** 结合生成 **可微** 的反事实。 | 分子属性预测、社交网络分类等；实验评估真实性与最小编辑距离。 |
| **HGCN2SP** | 将 **两阶段随机规划** 场景抽象为 **层级图**（每个场景为节点，场景之间关系为层级边），用 **层级图卷积 + 注意力解码器** 在强化学习框架下 **场景选择顺序** 学习，显著提升求解速度与可扩展性。 | - **强化学习**（策略网络）与 **图卷积** 同时优化，奖励由求解器的求解时间反馈。 | 经典 2‑stage stochastic programming 实例（物流、能源），大规模场景（上千情景）测试。 |
| **Agent0: Unleashing Self‑Evolving Agents from Zero Data via Tool‑Integrated Reasoning** | 提出 **双代理循环竞争**（Curriculum Agent 与 Executor Agent），外部工具（搜索、计算）被 **无数据** 环境下自行集成，推动 **任务难度自适应提升**；在 **Qwen3‑8B‑Base** 上实现 **数学推理 +24%**、**通用推理 +18%** 的提升。 | - **多轮共进化** 取代单轮 RL‑based 自演化。<br>- **工具感知** 任务生成与求解形成闭环。 | 各类推理基准（数学、常识），对比传统 RL‑based 自进化方法。 |
| **CARE: Turning LLMs Into Causal Reasoning Expert** | 通过 **监督微调** 将 **因果发现算法的输出**（结构统计量）教学给 **Qwen2.5‑1.5B**，显著超过传统因果算法与更大参数 LLM（千倍参数差距）。 | - 发现 **直接提示因果算法输出** 反而降低性能，需 **微调** 将其转化为模型内部知识。 | 多种因果结构数据集（模拟 & 实际）、对比 **PC、GES、NOTEARS** 等算法。 |
| **CausalMamba** | 结合 **Mamba（状态空间）+ GCN + NOTEARS**，在 **Twitter15** 传播链上同步学习 **序列表示** 与 **因果图**，实现 **高分类准确率 + 可解释的因果节点干预**。 | - **Mamba** 负责长序列建模（高效状态空间）。<br>- **NOTEARS** 在可微框架内学习因果结构，提供 **反事实干预**。 | 社交媒体谣言检测（Twitter15），评估分类与因果解释两方面。 |
| **Gauge‑Equivariant Graph Network via Self‑Interference Cancellation** 已在前表。 |
| **Multimodal KV‑Cache Compression (FlashCache)** | 对 **多模态大语言模型** 的 KV‑Cache 进行 **频域‑低通过滤 + Outlier‑KV 识别**，动态分配每层缓存预算，最终实现 **1.69× 加速、80% KV 内存削减**，且保持任务精度。 | - 通过 **频域能量** 判别关键 KV，避免仅凭注意力分数的传统方法。 | 多模态 LLM（视觉‑语言）在多任务基准。 |
| **ODE‑ViT** | 将 **ViT** 用 **常微分方程 (ODE)** 表示，提出 **TSRA（Two‑Subspace Radial Activations）** 使网络对 **正交变换** 不变，从而兼容 **Change‑of‑Basis 剪枝**；在 **CIFAR‑10/100** 上参数量下降 10‑倍仍保持竞争性能。 | - **Rotational invariance** 通过激活层实现。<br>- 与 **CoB** 结合实现 **结构化剪枝**。 | 视觉分类，结构化剪枝实验。 |
| **Change‑of‑Basis Pruning via Rotational Invariance** | **TSRA** 设计使网络对 **两子空间正交线性变换** 不变，允许 **CoB** 通过 **正交变换** 集中重要性，显著提升结构化剪枝的保留性能（最高 90‑96% 参数可剪）且无需后剪枝微调。 | - 只在 **激活函数** 引入 **旋转不变** 性，参数不增。 | VGG‑16 在
