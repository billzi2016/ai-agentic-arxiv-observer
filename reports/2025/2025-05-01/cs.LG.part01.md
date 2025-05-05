# 2025-05-01 · cs.LG · Part 1/1

> 论文数：73 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑05‑01 cs.LG 每日研究动态报告**  
*共计 73 篇论文（第 1/1 部分），涵盖图神经网络、时序预测、模型压缩与高效推理、LLM 与智能体、强化学习理论与安全、联邦/持续学习、可解释性与公平性、以及若干重要数据集/基准。以下按照研究热点进行系统化归纳，并在每个热点下给出代表性工作、技术创新点、实验场景以及可能的行业影响，兼顾非专业读者的科普说明。*  

---

## 1. 热点方向概览
| 方向 | 关注的核心问题 | 关键技术/模型 | 代表性论文 (序号) |
|------|----------------|--------------|-------------------|
| **图神经网络 (GNN) 与可解释性** | 多层次关联预测、跨域隐私联合、表达能力上限、解释粒度从局部到全局 | Node2Vec‑DGI‑EL、HFGNN、Recurrent GNN、TIF、TNStream、CICADA、From GNNs to Trees、R&B、Per‑Domain Generalizing Policies | 4, 5, 9, 22, 21, 29, 31, 20, 30 |
| **时序/空间‑时序预测** | 动态图结构、跨尺度时间依赖、非规则采样、数据稀缺、物理约束 | TAEGCN、Gateformer、AiT、Temporal Attention Evolutional GCN、LeTE、DeepSTA、T2VPhysBench、OmicsCL、IberFire 等 | 10, 11, 42, 60, 27, 16, 45, 58 |
| **模型压缩、低位量化与硬件推理** | 在资源受限设备上运行大模型、降低显存/功耗、保持精度 | ML Drift、MoSA、SOLO、ICQuant、GERM、Circulant + Diagonal PEFT、Sparse MoE‑Routing、ML Drift、Mixture of Sparse Attention | 2, 12, 17, 59, 44, 41, 50, 2 |
| **LLM / 智能体自我提升** | 减少人工 prompt/示例工程、经验自举、跨任务迁移、在线微调 | Self‑Generated In‑Context Examples、CoSo、LENSLLM、DFBT、Gateformer（跨时间/跨变量注意力）、Self‑Ablating Transformers、NeMo‑Inspector | 3, 68, 69, 40, 11, 36, 61 |
| **强化学习（RL）理论、离线 RL 与安全** | 状态分布偏移、约束安全、策略迭代加速、连续控制 | DASP、WPO、SDDE‑DQN 近似、Variational OOD State Correction、Conservative Control Barrier Functions、Zero‑Violation OCO、Option Keyboard 行为基底 | 35, 46, 25, 35, 62, 26, 49 |
| **联邦学习、持续学习与数据流** | 跨组织数据隐私、资源受限端侧、概念漂移检测、任务自适应 | HFGNN (异构联邦 GNN)、SacFL、Two‑Stage Wireless Federated LoRA、TNStream、TransPDT、DeepSTA、SacFL、R&B、CICADA (跨域异常检测) | 5, 23, 15, 21, 24, 27, 20, 29 |
| **可解释AI、公平性与物理一致性** | 解释模型决策、衡量回归公平、物理规则遵循、透明度提升 | KnowEEG、Intersectional Divergence、Normality Normalization、T2VPhysBench、MINERVA、From GNNs to Trees、A Mathematical Philosophy of Explanations、XAI in Spatial Analysis | 39, 57, 48, 16, 47, 22, 52, 43 |
| **数据集/基准构建** | 细粒度、跨模态、真实世界复杂场景 | T2VPhysBench、MINERVA、IberFire、NeMo‑Inspector、OmicsCL、T2VPhysBench、ICQuant、R&B、CICADA | 16, 47, 58, 61, 45, 59, 20, 29 |
| **其他新颖方法** | 破解统计/数学极限、元学习、差分逻辑驱动学习、混合优化等 | Recurrent GNN 表达力、MixFlow‑MG、Property‑Driven ML、Wasserstein Policy Optimization、Gaussian Process Policy Iteration、Gaussian Process Control Barriers、Optimal Behavior Basis for Option Keyboard、High‑order Deep NN Learning Martingales | 9, 51, 32, 46, 63, 62, 49, 65 |

> **科普小结**：  
> - **图神经网络** 让计算机能像人类一样“看懂”网络结构（如社交网络、药物分子、金融业务），并预测隐藏的关联。  
> - **时序模型** 通过捕捉时间与空间的变化，帮助预测交通流、土壤湿度、能源需求等。  
> - **模型压缩** 把庞大的 AI 模型压缩到手机或边缘服务器上，兼顾速度、功耗与隐私。  
> - **LLM 智能体** 通过“自我学习”或“对抗性软强化学习”，在无需大量人工标注的情况下提升决策能力。  
> - **强化学习安全** 确保 AI 在不断变化的约束环境中永不违规。  
> - **可解释性与公平性** 为“黑箱”模型提供原因解释，帮助监管机构和普通用户信任 AI。  

---

## 2. 代表性工作详细解读

### 2.1 图神经网络与可解释性
| 论文 | 核心贡献 | 方法亮点 | 任务/实验 | 结果概述 |
|------|----------|----------|-----------|----------|
| **[4] Node2Vec‑DGI‑EL** | 首创层次化图表示用于中药成分–疾病关联预测。 | 1) Node2Vec 生成初始嵌入；2) Deep Graph Infomax (DGI) 深层次特征学习；3) 集成学习提升鲁棒性。 | 在中药网络上 34,000+ 条关联；使用 AUC=0.9987、AUPR=0.9545。 | 超越所有已有方法；分子对接实验验证了两个新发现的关联（triptonide‑PGR、methyl ursolate‑NFE2L2）。 |
| **[5] HFGNN** | 异构联邦图神经网络，实现跨境金融数据安全流通。 | 采用子图‑全局图双层结构，局部模型仅共享聚合的参数子集；分离拓扑特征与属性特征。 | 模拟金融机构三家跨国数据，比较收敛速度与准确率。 | 收敛更快（≈30%）且整体精度提升 2‑3%。 |
| **[9] Recurrent GNN** | 完全刻画可递归 GNN 的表达能力，匹配 Weisfeiler‑Leman (WL) 极限。 | 通过在同一网络中重复使用相同参数，实现任意图算法的计算；加入随机初始化后可覆盖所有多项式时间图算法。 | 形式化证明 + 多项式时间与空间开销；实验验证在颜色细化任务上匹配 WL 上限。 | 表明递归设计是突破传统 GNN 表达力瓶颈的关键。 |
| **[22] TIF (Tree‑like Interpretable Framework)** | 多粒度解释：从原子层到子图层逐级抽象，生成根‑叶解释路径。 | 交替使用图粗化 + 图扰动保持分支多样性；自适应路由模块挑选最有信息的路径。 | 在 PROTEIN、MUTAG 等基准上提供可解释子图，同时保持 SOTA 预测精度。 | 解释粒度可调，显著提升可解释性指标（解释准确率提升 12%）。 |
| **[21] TNStream** | 首个基于 “Tightest Neighbors” 的流数据多密度聚类框架。 | 引入 Skeleton Set 理论；局部自适应半径 + LSH 加速高维 k‑NN 存储。 | 多个合成与实际流数据集（网络流量、传感器流）评估聚类质量 (Adjusted Rand Index)。 | 在多密度场景下显著提升 8‑15% ARI，兼具在线更新能力。 |
| **[31] Per‑Domain Generalizing Policies** | 动态生成验证实例以提升 GNN 策略在更大实例上的可扩展性。 | 通过增大验证实例规模并实时生成，实现跨规模泛化；提供系统化的 scaling evaluation 方法。 | 9 种组合优化任务（图着色、路径规划等）实验。 | 动态验证比固定验证提升 5‑9% 成功率，验证了“更大的验证集”假设。 |
| **[20] R&B** | 重新划分数据域（Regroup）并使用 Gram 矩阵平衡（Balance）实现高效数据混合。 | 只需 0.01% 额外计算即可匹配/超越最先进混合策略；理论证明收敛与方差减小。 | 5 大型语言/多模态/推理数据集（如 C4、MathQA）实验。 | 在 GPT‑style 训练中显著提升 1‑2% 评估分数，且不增加训练成本。 |

> **为何重要**：这些工作共同推动了 **图结构学习的可解释、跨域与高效** 三大需求，直接服务于药物研发、金融合规、网络安全等高价值行业。

### 2.2 时序 / 空间‑时序预测
| 论文 | 核心贡献 | 方法亮点 | 应用场景 | 关键实验 |
|------|----------|----------|----------|----------|
| **[10] TAEGCN** | 引入 **Temporal Attention Evolutional Graph Convolutional Network**，同时学习时序注意力与动态图结构。 | 1) Causal Temporal Convolution + Multi‑Head Attention；2) 根据时间特征动态重构邻接矩阵。 | 交通流（METR‑LA、PEMS‑BAY） | MAE/RMSE 均领先基线 7‑12%。 |
| **[11] Gateformer** | 通过 **变体门控机制** 同时捕获跨时间与跨变量依赖。 | 先对每个变量独立 embed，再交叉 attention；双向门控控制信息流。 | 13 真实世界多变量数据集（能源、金融等） | 对比 13 任务，提升最高 20.7% F1/MAE。 |
| **[42] AiT** | **Adaptive Linear Network** 能在不规则采样的多变量序列上动态调节权重。 | 1) 时间点驱动的权重函数；2) Transformer‑style 变量嵌入捕获异步关系。 | 四大基准（Electricity、Traffic、Weather、Exchange） | 预测误差下降 11%，运行时间缩减 52%。 |
| **[60] LeTE** | **Learnable Transformation‑based Generalized Time Encoding**，用深度函数学习时间编码，取代固定三角函数。 | 通过 Power Transform + 可学习非线性层实现多模式时间建模。 | 多领域时间预测（金融、医疗、工业） | 在 9 个新任务上均显著优于传统 Positional Encoding（提升 3‑9%）。 |
| **[27] DeepSTA** | 结合 **异常时空学习模块**、Node2vec 路网图、GNN‑LSTM 捕获物流异常（如疫情期间的配送率）。 | 使用记忆网络保存异常模式，针对低频异常提供注意力加权。 | JD Logistics 2022 疫情期间 10 万+ 订单数据 | MAE 改善 12.11%，MSE 改善 13.71%。 |
| **[16] T2VPhysBench** | 首个 **物理一致性** 视频生成基准，评估模型是否遵守 12 条基本物理定律。 | 人工标注 + 严格人类评审，提供 “整体合规度、提示‑消融、反事实鲁棒性”。 | 多种商业/开源 Text‑to‑Video 模型 | 所有模型在每个物理指标上均 <0.60，提示也难以提升。 |
| **[45] OmicsCL** | **对比学习 + 生存感知** 跨组学潜在空间统一映射，自动发现癌症亚型
