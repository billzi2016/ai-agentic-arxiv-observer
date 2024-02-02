# 2024-01-29 · cs.LG · Part 1/1

> 论文数：61 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑01‑29 cs.LG 每日研究动态报告  
（共 61 篇论文，按研究主题归类并给出核心贡献、方法要点、实验场景与应用方向）

---

## 一、热点主题概览

| 主题 | 代表性方向 | 关键趋势 |
|------|------------|----------|
| **医疗与健康信息学** | 药物推荐、患者分层、药品稀疏学习 | 结合医学本体（ontology）与联邦学习缓解数据稀缺；利用随机森林的无监督特性实现跨机构病人聚类。 |
| **时序事件与点过程** | 元学习预测、对比‑生成混合、归一化流 | 元学习用于短序列快速适应；对比与生成两种自监督方式互补；对抗学习抑制条件流的模式坍塌。 |
| **强化学习（RL）与策略优化** | 环境噪声注入、RBF‑Q 网络、无约束策略优化、离线软体拼接 | “Indoor‑Training Effect” 表明噪声环境训练可提升鲁棒性；RBF‑Q 网络降低超参数调优负担；Simple Policy Optimization（SPO）在保守性与实现简洁性之间取得新平衡。 |
| **联邦学习与可信删除（Unlearning）** | 区块链可信删除、编码分片、三重公平、光谱蒸馏 | 区块链提供不可抵赖的删除证明；编码‑分片显著降低存储与计算开销；公平客户端选择（FedFair³）兼顾参与次数与模型精度；光谱蒸馏实现个性化联邦学习的高效知识迁移。 |
| **图神经网络 / 图 Transformer** | 循环‑混合块、时空注意、对比学习、结构保留、分子属性 | Cy2Mixer 通过循环子图强化拓扑信息；时空注意图网络（ST‑Attn GNN）实现 RUL 预测新 SOTA；GPS 通过自适应多尺度池化自动生成挑战性正样本；结构保留图 Transformer 综述提供系统化分类。 |
| **可解释性与归因** | 随机化标签的特征/数据归因、双向解释、交互原语提取 | 通过噪声标签的 **Stochastic Amortization** 达到 10× 以上加速；Dual‑explanation 采用凸包‑系数生成对抗解释；交互原语方法提取跨模型共享的交互模式。 |
| **优化与元学习** | 双层约束优化、阈值小差分臂识别、层级位置编码 | LV‑HBA 在不依赖海森矩阵的情况下求解约束双层优化；lil'HDoC 在阈值间隙极小的 Good‑Arm‑Identification 场景显著降低样本复杂度；BiPE 通过层级位置编码提升序列模型的长度外推能力。 |
| **生成模型可识别性 & 物理感知** | 对比/生成混合、可辨识 DGMs、物理感知对比学习 | 通过理论拓展的非线性 ICA，比较 DGMs 在 Piece‑wise‑Affine 混合函数下可识别；PICL 通过物理感知对比预训练提升神经算子在多 PDE 上的泛化。 |
| **其它应用** | 电池寿命预测、足球压力图、蚊媒监测、教学平台、数据可视化 | FPNN 用灵活并行结构实现 0.88% MAP​E 的电池寿命预测；Player Pressure Map 为教练提供基于姿态数据的压力可视化；MosquIoT 将 IoT+TinyML 融合到蚊卵自动监测系统。 |

> **总体趋势**：  
> 1. **元学习 / 少样本** 逐渐渗透到时序点过程、强化学习和药物推荐等需要快速适应的场景。  
> 2. **联邦学习** 正在从“隐私保护”向“可审计、可删除、可公平”演进，区块链、编码分片和公平调度是关键技术。  
> 3. **图结构学习** 继续深化：从纯注意力到融合拓扑循环的 **Cy2Mixer** 再到 **GPS** 的自动多尺度视图生成，体现对图结构保真度的更高要求。  
> 4. **自监督与混合学习** 在事件序列与生成模型中得到验证，M​LEM 和 **AdvNF** 展示了对比‑生成与对抗‑流的协同效益。  
> 5. **可解释性** 趋向于 **高效、可扩展**（如噪声标签学习）和 **双模**（特征+实例）两路并进。

---

## 二、代表性工作详解

### 1. 医疗健康与稀疏药物学习
| 编号 | 题目 | 核心贡献 | 方法特点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **[1]** | **OntoMedRec** | 将医学本体（ontology）用于药物推荐的 **逻辑预训练**，解决药物出现次数少导致的表示学习不足。 | Model‑agnostic Ontology Encoder；在各种基线模型上作为插件使用。 | 在公开药物推荐基准数据集上，整体 EHR 与 few‑shot 药物场景均提升表现。 |
| **[21]** | **Federated unsupervised random forest for privacy‑preserving patient stratification** | 首个 **联邦无监督随机森林** 用于多组学患者分层，兼顾隐私与特征重要性解释。 | 随机森林的无监督分裂准则；支持跨机构模型聚合。 | 在 TCGA 多组学数据上与 SOTA 方法竞争，同时提升解释性。 |

**趋势解读**：医学本体的逻辑信息被显式注入深度模型，帮助克服稀疏药物数据；而联邦随机森林则把 **可解释性**（特征重要性）与 **隐私保护** 直接融合，为精准医学提供可落地的技术路线。

---

### 2. 时序事件建模 & 自监督学习
| 编号 | 题目 | 关键创新 | 任务/场景 | 实验 |
|------|------|----------|-----------|------|
| **[2]** | **Meta‑Learning for Neural Network‑based Temporal Point Processes** | 元学习 + **Monotonic Neural Networks (MNNs)** 捕获周期性；从 **短序列** 学习任务表示并转移到新任务。 | 预测出租车、单车、犯罪、传染病等人类活动事件；长期预测。 | 多真实数据集对标现有模型，显著提升预测精度。 |
| **[10]** | **MLEM: Generative and Contrastive Learning as Distinct Modalities for Event Sequences** | 首次把 **对比学习** 与 **生成学习** 视为独立模态，并在 **Embedding 对齐** 上进行协同训练。 | 事件序列分类、下一个事件预测、嵌入质量评估（银行、电商、医疗）。 | 在多个基准数据集上，混合模型显著优于单一对比或生成方法。 |
| **[12]** | **A Class‑aware Optimal Transport Approach with Higher‑Order Moment Matching for Unsupervised Domain Adaptation** | **类感知 OT** + **高阶矩匹配** 处理数据/标签漂移；使用神经网络 amortized 估计运输概率。 | 跨域视觉任务（源有标注、目标无标注）。 | 在多个 UDA 基准上超过当前 SOTA。 |
| **[11]** | **AdvNF: Reducing Mode Collapse in Conditional Normalising Flows using Adversarial Learning** | 对抗训练抑制 **Conditional Normalising Flow** 的模式坍塌与高方差；采用低维合成与 XY 自旋模型实验。 | 生成模型的高效抽样（配合 Metropolis‑Hastings）。 | 在二维合成数据与二维 XY 模型上验证改善。 |

**趋势解读**：  
- **元学习** 为点过程提供了在数据稀缺情况下的快速适配能力。  
- **对比‑生成混合** 认识到二者互补，推动 **MLEM** 的出现，预示未来会有更多 **多模态自监督** 框架。  
- **对抗** 仍是提升生成模型稳健性的有效手段（AdvNF）。

---

### 3. 强化学习（RL）与策略改进
| 编号 | 题目 | 新颖现象/方法 | 主要实验平台 | 结果亮点 |
|------|------|--------------|--------------|----------|
| **[3]** | **The Indoor‑Training Effect** | **Noise Injection**（δ‑环境）显示在噪声环境下测试的 **训练‑噪声分离** 能提升表现，挑战 “相同环境最优” 传统认知。 | 60+ ATARI 变体（PacMan、Pong、Breakout） | 训练在清洁环境、测试在噪声 δ‑环境时表现更好。 |
| **[5]** | **A Deep Q‑Network Based on Radial Basis Functions for Multi‑Echelon Inventory Management** | 将 **RBF** 作为 Q‑网络的基函数，结构更易构造，减少超参数搜索。 | 多层级库存网络仿真（包括序列系统） | 对比基准基准库存策略，综合实验显示更优的订货政策。 |
| **[19]** | **Simple Policy Optimization (SPO)** | 基于 **PPO** 的比例裁剪轻微改动，使得 **无约束一阶** 方法拥有更强的理论保证（更严格的 trust‑region 约束）。 | 多种大规模网络结构实验 | 在复杂网络上超越 PPO，且实现更简洁。 |
| **[47]** | **ContextFormer** | 将 **轨迹拼接** 抽象为 **专家匹配**，通过 **上下文条件序列模型** (IL + DT) 实现离线 RL 的高质量拼接。 | D4RL 基准，IL 与 DT 对比 | 在所有任务中均优于现有 DT 变体。 |
| **[31]** | **Effective Communication with Dynamic Feature Compression** | 将远程 POMDP 中的 **VQ‑VAE** 量化层级作为 **动态通信压缩** 策略，DRL 代理自适应调节量化水平。 | CartPole 环境 | 相比传统固定压缩方案显著提升控制性能。 |

**趋势解读**：  
- **噪声注入策略** 暴露了强化学习对 **环境分布差异** 的潜在利用价值；  
- **结构化 Q‑网络**（如 RBF）提供了更易解释且计算更轻的解决方案；  
- **轻量化一阶策略优化**（SPO）在保持理论单调性的同时，降低实现门槛；  
- **离线 RL 拼接** 正在转向 **专家协同** 与 **上下文感知** 的混合框架。

---

### 4. 联邦学习、可信删除与公平
| 编号 | 题目 | 关键技术 | 目标/场景 | 实验结论 |
|------|------|----------|-----------|----------|
| **[9]** | **Blockchain‑enabled Trustworthy Federated Unlearning** | **Chameleon hash** 证明删除；自适应贡献‑重训练降低开销。 | “被遗忘权”在联邦学习中的实现。 | 删除效果优于现有框架，计算效率提升。 |
| **[13]** | **Scalable Federated Unlearning via Isolated and Coded Sharding** | **Isolation‑sharding** + **coded computing** 压缩模型参数存储。 | 大规模联邦删除的存储/计算效率。 | 在分类与生成任务上相比三大基线在精度、时间、存储、抗攻击上均有优势。 |
| **[39]** | **FedFair³: Unlocking Threefold Fairness in Federated Learning** | 三重公平：**客户端选择公平、参与轮次数公平、精度公平**；基于效用‑约束的选择策略。 | 非 IID/ IID 客户端环境。 | 减少 18%（IID）/54%（非 IID）精度方差，且无全局精度下降；训练时间下降 24%。 |
| **[60]** | **Spectral Co‑Distillation for Personalized Federated Learning** | **光谱蒸馏** 捕获全局‑本地模型频谱相似性；两路共蒸馏 + **wait‑free** 本地训练协议。 | 客户端数据异构，需求个性化模型。 | 在多数据集上均超越现有 PFL 方法，训练时延显著下降。 |

**趋势解读**：  
- **删除** 正在从“只要把参数保存下来再删”向 **区块链不可篡改证明** 与 **编码压缩** 双向演进，实现 **可审计、低存储**。  
- **公平** 维度被细化为 **选择、轮次、精度**，FedFair³ 证明了多目标公平可以在不牺牲全局性能的情况下实现。  
- **光谱蒸馏** 为 **个性化** 与 **通用** 之间的知识平衡提供新视角，并通过 **wait‑free** 机制解决客户端闲置时间浪费。

---

### 5. 图结构学习及其在时空、分子与交通中的应用
| 编号 | 题目 | 方法亮点 | 任务/数据集 | 关键结果 |
|------|------|----------|------------|----------|
| **[7]** | **Enhancing Topological Dependencies in Spatio‑Temporal Graphs with Cycle Message Passing Blocks** | **Cy2Mixer**：Temporal MLP + Spatial MPNN + **Cycle Message Passing** 捕获循环子图的拓扑信息；提供数学证明信息增益。 | 各类交通时空基准（METR‑LAB, etc.） | 多项指标 SOTA。 |
| **[14]** | **Spatio‑Temporal Attention Graph Neural Network for Remaining Useful Life Prediction** | 结合 GNN（空间）+ TCN（时间）+ 双层 Multi‑head Attention；统一 vs 聚类归一化对比实验。 | C‑MAPSS 数据集 | 统一归一化已达 SOTA，
