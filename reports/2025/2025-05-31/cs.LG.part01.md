# 2025-05-31 · cs.LG · Part 1/1

> 论文数：77 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑05‑31  cs.LG  研究动态报告**  
（共 77 篇论文，全文基于摘要原文，未进行任何捏造或推断）

---

## 1️⃣ 本日热点方向概览  

| 序号 | 方向 | 关键关键词（保留英文） | 论文数量 |
|------|------|------------------------|----------|
| 🔹 | **大语言模型（LLM）高效训练、适配与评估** |  Layer‑wise Fisher, Generalized Gaussian (GG), LoRA, PEFT, Prompt‑mixing, Zero‑shot Forecasting, Model‑Decay Diagnosis, BenchHub, SafeTuneBed, ExplainBench, Unlearning Evaluation  | 13 |
| 🔹 | **联邦学习（FL）与隐私保护** |  Blockchain, Population Stability Index (PSI), FedCurv, ModelNet, Robust Aggregation, Optimized Local Updates (RL), RUL Prognostics  | 8 |
| 🔹 | **图神经网络（GNN）及时空图学习** |  Dynamic Graph Transformer, Temporal‑Interactive Dynamics, Topological Meta‑Learning, Physics‑Informed GCN, Graph Evidential Learning, Sparse‑Tensor Acceleration, TSP‑GCN, O‑RAN‑LLM  | 11 |
| 🔹 | **医学/生物时序信号与可解释性** |  Channel‑Imposed Fusion (CIF), Temporal Convolutional Network (TCN), DP‑SGD, EEG/ECG, Stress‑EEG, BatteryBERT, Eye‑Movement Imputation, Multimodal Clinical Foundation (QoQ‑Med)  | 9 |
| 🔹 | **强化学习（RL）新范式** |  Hanabi, Energy‑Storage Control, Preference‑based RL, RL‑Ensemble for LLMs (RLAE), Central‑Path PPO, Nonlinear Attention, Churn‑Reduction (C‑CHAIN), RL for DeFi, RL‑guided Plane Reformatting (AdaPR)  | 10 |
| 🔹 | **优化/数值计算与新理论** |  Active Learning beyond Realizability, Feasibility‑Seeking NN (FSNet), Perforated Backpropagation, Matrix‑Inverse Limitation, Neural ODE for Point Cloud (PointODE), Multiple‑Shooting ODE (condensing), Neural Entropic MOT (NEMOT), Slow Feature Analysis ⇔ VI, Linear Representation Transferability (LRT)  | 10 |
| 🔹 | **多模态/跨域生成与推理** |  Foresight (adaptive layer reuse for Text‑to‑Video), M2WLLM (LLM‑based wind‑power prediction), Hybrid Quadratic‑Linear Transformers, Assembly‑of‑Experts (AoE), Meta‑Learning for Dynamic Link Prediction, Contrastive Learning for scRNA‑seq (JojoSCL)  | 6 |
| 🔹 | **评测/工具平台** |  BenchHub, SafeTuneBed, ExplainBench, ModelNet (FL benchmark), AALpy Passive Learning, RelDiff (Graph‑based diffusion), ST‑TTC (test‑time calibration)  | 5 |

> **总体趋势**：从“**大模型体量**”向“**高效适配、可解释、隐私安全**”转变；**跨模态**、**时空图** 与 **强化学习** 的深度融合日益显著；**理论分析**（如 NTK、信息论、拓扑持久性）渗透到实际系统设计中。

---

## 2️⃣ 代表性工作细分（按方向展开）

### 2.1 大语言模型（LLM）高效训练与评估

| 编号 | 论文 | 主要贡献 & 方法 | 任务/实验 |
|------|------|------------------|-----------|
| **30** | *It Takes a Good Model to Train a Good Model* | 提出 **Generalized Gaussian (GG)** 统计模型用于权重/激活/梯度；基于 GG 构建 **GG‑based 初始化**, **ACT (Activation‑Constrained Training)**, **GCT (Gradient‑Constrained Training)**；理论上在分布匹配层面加速收敛，降低通信。 | 在多种 LLM 架构上验证，模型体积更小、训练更快，分布式通信成本显著下降。 |
| **31** | *FLoE: Fisher‑Based Layer Selection for Efficient Sparse Adaptation of Low‑Rank Experts* | 用 **Fisher 信息** 对每层重要性打分，稀疏选择适配层；配合 **贝叶斯优化** 自动决定 LoRA‑rank。 | 在多任务基准上，参数量下降 30% 仍保持或提升 Accuracy，尤其在资源受限环境表现突出。 |
| **19** | *RLAE: Reinforcement Learning‑Assisted Ensemble for LLMs* | 将 **LLM 集成** 视为 MDP，RL 代理动态调节权重（单/多代理 PPO/MAPPO），考虑输入上下文和中间生成状态。 | 在多任务集合上实现最高 3.3% 准确率提升，且延迟更低。 |
| **29** | *BenchHub: A Unified Benchmark Suite for Holistic and Customizable LLM Evaluation* | 自动聚合 38 个子基准、303K 条问答；支持 **领域定制** 与 **持续更新**。实验展示不同 LLM 在特定子域表现差异显著。 | 为后续 LLM 发展提供统一、可复现的评估平台。 |
| **40** | *AutoMixAlign: Adaptive Data Mixing for Multi‑Task Preference Optimization in LLMs* | 通过 **min‑max** 目标让通用模型追随 **专用模型** 的损失；提出 **AMA‑R**（重新加权） 与 **AMA‑S**（采样比例）两种自适应算法，并给出 **O(1/√T)** 收敛率。 | 在多任务 DPO 对齐实验中显著超越单一总损失优化与模型合并方法。 |
| **58** | *Existing Large Language Model Unlearning Evaluations Are Inconclusive* | 系统性审查现有 **LLM Unlearning** 评估，发现 **信息注入** 与 **任务依赖** 两大缺陷；提出 **最小信息注入** 与 **下游任务感知** 两条评估原则。 | 通过实验展示违反原则会导致误判；为后续可靠的忘记评估奠定基础。 |
| **54** | *Linear Representation Transferability Hypothesis* | 提出 **LRT 假设**：不同规模模型的表征可通过仿射变换对应；在 **steering vector** 迁移实验中验证。 | 证明小模型的行为向量可在大模型上保持语义，开启“用小模型指挥大模型”的新思路。 |
| **64** | *Pitfalls in Evaluating Language Model Forecasters* | 报告 **LLM 预测** 评估中常见的 **时间泄漏** 与 **实际可迁移性** 问题；提供案例分析并呼吁更严谨的评估框架。 | 对现有 LLM 预测文献提出批判，提醒社区避免误导。 |
| **70** | *“Who experiences large model decay and why?”* | 提出 **SHIFT** 框架：层次化子群扫描 → 变量层面解释，用于定位 **性能漂移** 的根因。 | 在真实业务数据上成功识别高漂移子群并提供改进方案。 |
| **57** | *SafeTuneBed* | 构建 **LLM 安全对齐** 的统一基准，提供多任务数据、攻击/防御评测、统一评估指标（攻击成功率、拒绝一致性等）。 | 用于比较多种微调与防御技术，提升安全对齐研究的可复现性。 |
| **56** | *Differential privacy for medical deep learning* | 系统回顾 DP‑SGD 等 **DP** 技术在医学 DL 中的近期进展，重点分析 **隐私‑性能‑公平** 三者权衡。 | 为医疗 AI 隐私保护提供研究路线图。 |
| **34** | *Ultra‑Quantisation* | 将浮点向量压缩至 **{-1,0,1}** 三值（约 1.58‑bit），基于 **高维凸多面体** 结构实现。 | 在相似度检索任务上保持强相关性，极大降低存储与算子成本。 |
| **75** | *Assembly of Experts* | **AoE** 线性插值法在 **Mixture‑of‑Experts** 模型上实现 **线性时间** 子模型构建；生成的 **Chimera** LLM 在保持 40% token 速率的同时，保留 R1 级别智能。 | 证明无需微调即可得到功能完整的子模型，降低模型部署成本。 |
| **55** | *Permutation‑Invariant Transformer for Indoor Localization* | 将 **RSSI** 读取当作 **集合** 输入，使用 **Set Transformer** 捕捉 AP 之间关系；对比 **LSTM**、MLP 等基线。 | 在跨楼层、跨建筑的定位任务中误差低至 2.23 m，展示集合建模的优势。 |
| **41** | *Neural Estimation for Scaling Entropic Multimarginal OT* | 引入 **NEMOT**：使用小批量训练的神经网络代替传统 **Sinkhorn**，把复杂度从 **O(n^k)** 降到 **O(batch)**。 | 在多边际对齐与 Gromov‑Wasserstein 任务上实现量级加速。 |

**共性亮点**  
- **统计建模 → 优化加速**：GG、GG‑based 初始化、Fisher 信息等将**模型内部分布**直接用于训练调度。  
- **自适应/策略化调度**：RL、min‑max、动态权重、PSI、AMP 等方法均在 **任务/数据不均衡** 场景下实现 **在线权衡**。  
- **评估标准化**：BenchHub、SafeTuneBed、ExplainBench、SHIFT 提供**统一基准**与**细粒度诊断**，显著降低成果对比的碎片化。  
- **模型剪枝/子模型快速生成**：AoE、FLoE、Ultra‑Quantisation 展示 **大模型“拆解‑重组”** 的可行性，为边缘部署提供新路径。

---

### 2.2 联邦学习（FL）与隐私保护

| 编号 | 论文 | 创新点 | 关键实验 |
|------|------|-------|----------|
| **11** | *Blockchain‑Enabled Privacy‑Preserving Second‑Order FL* | 将 **FedCurv**（基于 Fisher 信息）与 **Ethereum** 区块链结合，实现 **可验证、审计** 的二阶 FL；显著降低通信轮数。 | 在 MNIST、CIFAR‑10、PathMNIST 上验证效率与可扩展性。 |
| **20** | *PSI‑PFL* | 引入 **Population Stability Index (PSI)** 量化 client 数据分布差异，用于 **client 选择**，缓解 label‑skew。 | 在 Tabular、Image、Text 多模态任务中提升全局模型准确率最高 10%。 |
| **26** | *ModelNet* | 构建 **跨域 client‑specific 图结构数据集**（S/D/R 三种非 IID 场景），并提出 **模型参数匿名化** 方案。 | 在多种聚合策略下展示该基准对传统与图‑FL 算法的区分度。 |
| **32** | *Federated learning framework for collaborative RUL prognostics* | 为 **航空发动机 RUL** 研发 **去中心化验证** 与 **四种鲁棒聚合**，对噪声数据具备容错。 | 使用 N‑CMAPSS 数据，5/6 航空公司模型精度提升。 |
| **73** | *Optimized Local Updates in FL via RL* | RL 代理根据 **本地 loss 变化** 动态决定每轮训练样本比例，避免过度本地训练导致全局退化。 | 在多模态 FL 基准上实现显著性能提升。 |
| **23** | *Reinforcement Learning for Hanabi* | 系统比较 **Tabular vs Deep RL**（Expected SARSA、Deep Q‑Learning）在合作卡牌游戏中的表现，指出 **TD** 方法在整体得分和适配性上优于表格方法。 | 通过对抗实验显示 Deep Q‑Learning 在多种对手组合中保持最高平均分。 |
| **24** | *Comparing Traditional and RL Methods for Energy Storage Control* | 对比 **传统优化** 与 **生成式 RL** 在微网储能调度中的收益/成本；提供三类模型（理想、损耗、传输损耗）完整公式。 | 实验表明在复杂非凸情形下 RL 可匹配或略优传统方案，但计算成本更高。 |
| **33** | *From Rules to Rewards: RL for Interest Rate Adjustment in DeFi Lending* | 使用 **离线 RL**（CQL、BC、TD3‑BC）
