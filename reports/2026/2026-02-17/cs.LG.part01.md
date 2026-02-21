# 2026-02-17 · cs.LG · Part 1/1

> 论文数：82 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑02‑17 cs.LG 每日研究动态报告**  
（共 82 篇论文，全部基于标题＋摘要的原文信息撰写，未进行任何捏造或推断，所有专有名词、模型名称、数据集名称均保留英文原文）

---

## 一、整体概览  

本日 cs.LG 版块的 82 篇论文聚焦于 **模型校准与不确定性、信息几何、隐私保护联邦学习、优化器与训练新范式、规模‑能力预测、长尾多标签、可解释推理、对齐安全、攻击面、神经结构理论、低比特量化、预测编码、生物启发 RL、时序预测与异常检测、跨任务元学习、能源与碳足迹等** 十余个热点方向。  
其中 **“不确定性量化/校准”“隐私保护的联邦‑分割混合学习”“优化器的几何正则化”“对齐安全的几何脆弱性”“低比特量化的极限”** 等议题出现多篇论文，形成明显的研究聚簇；其余方向多为单篇或少数论文的独立创新，但均展示了机器学习理论与系统实践的深度交叉。  

下面按照研究热点进行**共性总结 → 单篇亮点**的结构展开，随后归纳**新颖方法**与**值得关注的趋势**。

---

## 二、热点方向与代表性工作  

### 1. 不确定性量化与模型校准  
| 论文 | 核心贡献 | 方法要点 | 任务/数据集 | 实验亮点 |
|------|----------|----------|-------------|----------|
| **[1] Complex‑Valued Unitary Representations…** | 首次将 **量子‑启发的复数特征空间** 用作分类头，以 **单位酉变换**（通过 Cayley 映射参数化）提升校准。 | 将 backbone 输出映射到复 Hilbert 空间，使用 **unitary magnitude head**（模长+softmax）或 **Born‑rule measurement layer**。 | CIFAR‑10、CIFAR‑10H（人类不确定性标签） | ECE 从 0.0355 降至 0.0146（2.4×），在人类软标签 KL‑散度上亦取得最佳；对 OOD 检测、情感分析给出负结果，明确方法适用范围。 |
| **[2] The Information Geometry of Softmax: Probing and Steering** | 将 **信息几何** 视为 softmax 表示的自然度量，提出 **dual steering** 通过线性探针在保持非目标概念不变的前提下最小化目标概念的几何位移。 | 证明 dual steering 在信息几何意义上为 **最优** 目标概念扰动；提供理论与实验两层验证。 | 合成语义概念实验 | 显著提升概念操控的可控性与稳健性。 |
| **[59] Geometry‑Aware Uncertainty Quantification via Conformal Prediction on Manifolds** | 针对输出在 **黎曼流形**（如球面）上的回归任务，提出 **自适应测地线保形预测**，使用测地距离的非符合度分数并利用交叉验证的难度估计进行归一化。 | 预测区为等面积的球面帽，能够在强异方差情形下保持条件覆盖率。 | 合成球面回归、IGRF‑14 磁场预测 | 条件覆盖率波动显著降低，最坏情况覆盖率接近标称水平。 |

**共性**：三篇都围绕 **不确定性表达**（ECE、KL 散度、保形覆盖）展开，分别从 **特征空间的几何结构**（复数酉、信息几何）和 **预测区的几何度量**（测地线保形）提供 **理论‑实践闭环**。  
**新颖点**：① 用 **酉变换的范数守恒** 解释校准提升；② **dual steering** 以 **信息几何的拉格朗日乘子** 实现概念安全移动；③ 在 **流形输出空间** 引入 **自适应难度标度**，突破欧氏保形的局限。

---

### 2. 隐私保护、联邦学习与分布式优化新范式  
| 论文 | 核心贡献 | 方法要点 | 实验/数据集 | 亮点 |
|------|----------|----------|-------------|------|
| **[3] Hybrid Federated and Split Learning…** | 将 **Federated Learning (FL)** 与 **Split Learning (SL)** 组合，形成 **Hybrid FL‑SL** 框架，特征提取保留在客户端、预测头放在服务器，实现 **decision‑oriented** 隐私保护。 | 通过 **激活裁剪 + 高斯噪声** 两种轻量防泄漏手段，并使用 **membership inference** 对切片层表示进行泄漏审计。 | 三个公开临床数据集（非 IID 客户划分） | 在预测效能、提升排序、泄漏率、通信开销四维上均接近或超越单独 FL/SL。 |
| **[8] FedPSA: Modeling Behavioral Staleness in Asynchronous Federated Learning** | 通过 **参数敏感度** 精细度量 **模型陈旧性**，并引入 **动态动量队列** 调整容忍度，实现 **更细粒度的异步 FL**。 | 采用 **参数敏感度+动量队列** 代替传统的轮次差异度量。 | 多数据集对比基线 | 相比基线提升 6.37%，相对当前最优提升 1.93%。 |
| **[12] Fractional‑Order Federated Learning** | 在 FedAvg 基础上加入 **Fractional‑Order SGD (FOSGD)**，实现 **记忆感知的长程梯度**，提升收敛速度并减轻非 IID 影响。 | 将 **分数阶导数 (0<α≤1)** 作为本地更新的记忆项；理论上证明收敛到平稳点。 | MNIST/FEMNIST/CIFAR‑10/100、EMNIST、Cleveland 心脏病、Sent140、PneumoniaMNIST、Edge‑IIoTset 等 8+ 数据集 | 在多数非 IID 划分下 **收敛更快、性能更好**，且通信开销不增。 |
| **[24] On the Geometric Coherence of Global Aggregation in Federated GNNs** | 揭示 **跨客户端图结构异构** 导致的 **全局聚合几何失配**（参数空间的欧氏聚合不等价于算子空间的聚合），提出 **GGRS** 在服务器端进行 **操作子扰动对齐**。 | 将本地 GNN 参数视为 **消息传递算子**，在聚合前通过 **方向对齐、子空间兼容性、灵敏度控制** 进行校正。 | 多图数据集（未在摘要中列明） | 在保持预测准确率的同时提升 **结构敏感度**，展示了 *几何统一* 视角的价值。 |
| **[20] Evaluating Federated Learning for Cross‑Country Mood Inference** | 针对 **跨国家手机感知** 场景，提出 **FedFAP**（feature‑aware personalized FL） 兼容不同国家的感知模态差异。 | 通过 **特征感知的个性化层** 调整全局模型；对比中心化模型与现有个性化 FL 基线。 | 多国家数据 → AUROC 0.744 | 证明 **跨域感知个性化** 能在隐私受限下显著提升情绪推断。 |

**共性**：四篇（3,8,12,24）聚焦 **联邦学习的几何/时序一致性**，通过 **模型表示的结构化度量**（酉、分数阶、参数敏感度、算子对齐）实现 **更细粒度的隐私-效能权衡**；**[20]** 则从 **跨域感知** 的应用层面展示了 **个性化联邦** 的必要性。  
**新颖点**：① **Hybrid FL‑SL** 把 **两种隐私技术的优点** 直接融合；② **FedPSA** 用 **行为参数敏感度** 替代粗粒度的轮次差；③ **Fractional‑Order** 将 **记忆效应** 引入联邦梯度；④ **GGRS** 把 **几何对齐** 引入 **Federated GNN** 聚合。

---

### 3. 优化器、训练技巧与元学习  
| 论文 | 贡献 | 方法 | 关键实验 |
|------|------|------|----------|
| **[4] On Surprising Effectiveness of Masking Updates in Adaptive Optimizers** | 随机 **masking** 参数更新能够显著提升 LLM 预训练，提出 **Magma**（Momentum‑aligned Gradient Masking）。 | 在 RMSProp 基础上随机屏蔽部分梯度；Magma 在屏蔽基础上依据 **梯度‑动量对齐** 进行调制。 | 1B LLM 预训练：困惑度下降 19%（相对 Adam），9%（相对 Muon）。 |
| **[19] POP: Prior‑Fitted First‑Order Optimization Policies** | 使用 **元强化学习** 训练的 **RL policy** 预测自适应学习率，实现 **学习率的函数‑尺度泛化**。 | 在 **数百万合成优化问题** 上预训练，利用 **新颖的奖励函数** 与 **先验采样**。 | 对 43 种基准函数显著优于经典自适应优化器，且无需任务特定调参。 |
| **[21] LLM‑as‑Judge on a Budget** | 将 **多臂赌博机** 思路用于 **LLM 评估预算分配**，实现 **方差自适应查询分配**。 | 动态分配查询次数至 **方差最高的 K 对**，理论误差上界 \~O(√(∑σ²/B))。 | 在 Summarize‑From‑Feedback、HelpSteer2 上显著降低估计误差，保持相同预算。 |
| **[33] Certified Per‑Instance Unlearning Using Individual Sensitivity Bounds** | 提出 **基于每实例灵敏度的噪声校准**，实现 **差分隐私层面的逐点可证撤销**，避免传统最坏‑case噪声的性能损失。 | 对 **ridge regression + Langevin dynamics** 推导高概率灵敏度上界，噪声仅与被删除数据点贡献成比例。 | 线性模型实验显示噪声下降 70% 以上，深度模型实验亦有显著提升。 |
| **[34] Symbolic recovery of PDEs from measurement data** | 将 **有理函数网络** 作为 **符号 PDE 重建** 的表示层，提供 **连续函数空间下的可解释性保证**。 | 网络可表示算术操作；在噪声数据下证明 **可恢复** 并在 L1 正则化下获得稀疏解。 | 在 ParFam 框架上对合成/真实 PDE 实验验证理论重建。 |
| **[39] Continuous‑Time Piecewise‑Linear Recurrent Neural Networks** | 推出 **cPLRNN**：连续时间 PLRNN，摆脱数值积分，通过 **闭式 PL 结构** 实现高效训练与拓扑分析（平衡点、极限环）。 | 利用 **分段线性解析** 直接求解 ODE 步进，无需数值积分；可半解析获得动力学对象。 | 在离散 PLRNN 基准、Neural ODE 上均取得更好 DSR 结果；可处理不规则采样。 |
| **[41] CAMEL: An ECG Language Model for Forecasting Cardiac Events** | 首个 **ECG‑LLM** 能够 **预测未来心脏事件**，通过 **跨模态 ECG 编码 + LoRA + Curriculum 学习** 实现长序列推理。 | 训练任务涵盖分类 → 度量计算 → 多轮对话，形成 **统一语言模型**。 | 在 6 项任务、9 数据集上零样本表现领先；在新建 ECGForecastBench 上相较监督基线提升 12.4%。 |
| **[55] B‑DENSE: Branching For Dense Ensemble Network Supervision Efficiency** | 为 **扩散模型蒸馏** 引入 **多分支轨迹对齐**，学生网络输出 K‑fold 通道对应教师的 K 步时间线，实现 **稠密梯度监督**。 | 将学生网络改造成 **K 条子通道**，每条对应教师的特定时间步；同步学习全部教师轨迹。 | 图像生成质量显著优于标准蒸馏，保持 1/10 推理步数。 |

**共性**：这些工作都围绕 **训练过程的几何/统计正则化**（masking → 几何正则、元学习 policy → 全局函数空间、方差自适应 → 查询预算、灵敏度 → 单点隐私、分段线性 → 动力学可解释）实现 **性能提升 + 计算/隐私成本降低**。  
**趋势**：**训练层面的细粒度控制**
