# 2024-11-30 · cs.LG · Part 1/1

> 论文数：29 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑11‑30 cs.LG 每日研究动态报告  

**总览**  
本日 arXiv 共收录 29 篇机器学习（cs.LG）论文，涵盖 **带宽学习 / 强化学习、图神经网络、跨模态对齐、大模型与时序预测、推理加速与压缩、主动学习与数据选择、联邦学习与噪声标签、模型鲁棒性与可证性、理论分析、物理仿真数据集、异常检测与公平性** 等多个热点方向。以下按照研究主题进行归类、概括共性，并对每篇论文的核心贡献、技术细节、实验场景与值得关注的趋势进行详尽阐释，力求让非专业读者也能把握每项工作的创新点和潜在影响。

---

## Ⅰ. 带宽学习（Bandit）与强化学习（RL）在资源分配与受限情境中的新进展  

| 编号 | 论文标题 | 核心贡献 & 方法 | 任务场景 & 实验 | 关键亮点 |
|------|----------|----------------|----------------|----------|
| **[1]** | *Bandit Learning in Matching Markets: Utilitarian and Rawlsian Perspectives* | 将**两侧匹配市场**建模为 **多臂强盗（MAB）**，首次从**福利主义**视角出发，优化 **Utilitarian welfare**（总福利） 与 **Rawlsian welfare**（最小福利最大化） 同时保持 **市场稳定性**。提出基于 **epoch Explore‑Then‑Commit (ETC)** 的双侧福利算法并给出 ** regret 上界**。 | 学校选位、医学生实习、充电桩分配、拼车、推荐系统等匹配场景。通过仿真评估两类福利指标及匹配稳定性。 | 首次在匹配市场中系统性考虑 **公平福利** 与 **稳定性** 的折中；提供理论 regret 证明，为实际平台在未知偏好下实现更均衡的匹配提供算法框架。 |
| **[2]** | *BOTS: Batch Bayesian Optimization of Extended Thompson Sampling for Severely Episode‑Limited RL Settings* | 将 **线性 Thompson Sampling** 拓展为 **状态‑动作效用函数**（即时奖励估计 + 动作偏置），并在 **批量 Bayesian Optimization** 框架下对 **偏置项** 进行学习，目标是最大化 **扩展 Thompson Sampler** 的累计回报。 | 应用于 **真实世界的自适应健康干预**（如行为改变实验），该环境仅允许极少的 **episode**（实验成本高）。对比标准 Thompson Sampling、值函数方法、策略梯度方法，显著提升总回报并降低所需 episode 数。 | 创新点在于 **将偏置学习视为黑箱函数** 并通过 **批量 BO** 优化，突破传统 bandit 只能依赖即时奖励的局限；对 **episode‑limited RL** 场景提供了实用的“少样本”解决方案。 |

### 趋势点评  
- **福利导向的带宽学习**：从单侧优化转向双侧公平（Utilitarian / Rawlsian），显示出学界对 **平台公平性** 越来越敏感。  
- **批量 BO + Thompson**：在极度受限的交互预算下，**混合式探索**（探索‑偏置‑利用）成为提升 RL 效率的主流思路。  

---

## Ⅱ. 图神经网络（GNN）及其在公平性、可解释性、跨域迁移和结构生成中的多维突破  

| 编号 | 论文标题 | 研究焦点 | 方法创新 | 评价实验 |
|------|----------|----------|----------|----------|
| **[3]** | *One Model for One Graph: A New Perspective for Pretraining with Cross‑domain Graphs* | **跨域图预训练**：针对不同领域图结构差异，避免“一刀切”架构。 | 预训练 **专家模型库**（每个数据集一个专家），推理时 **门控函数** 选择子集专家进行加权组合，防止负迁移。 | 在 **link prediction** 与 **node classification** 两类任务上，对比从零训练的单任务 GNN，显著提升准确率。 |
| **[4]** | *HiMoE: Heterogeneity‑Informed Mixture‑of‑Experts for Fair Spatial‑Temporal Forecasting* | **空间‑时间预测的公平性**：不让节点间差异导致系统性偏差。 | 设计 **HiGCN** 捕捉趋势异质性；加入 **Node‑wise Mixture‑of‑Experts (NMoE)** 处理节点基数异质性；并推出 **STFairBench** 公平性评估基准。 | 四大真实数据集上 **改善 9.22%** 以上的所有评价指标，证明兼顾 **准确性** 与 **公平性** 可实现。 |
| **[8]** | *Toward Fair Graph Neural Networks Via Dual‑Teacher Knowledge Distillation* | **GNN 偏见缓解**：同时利用节点特征与图结构信息。 | **FairDTD**：双教师（特征教师、结构教师）通过 **因果图模型** 引导 **双向蒸馏**；加入 **图层蒸馏** 与 **节点温度模块** 强化公平知识传递。 | 在多个公开基准（如 **Cora、Citeseer**）上实现 **公平性指标最优** 且 **保持高效用**。 |
| **[21]** | *A Self‑Explainable Heterogeneous GNN for Relational Deep Learning* | **异构图（多表）解释性**：自动发现有意义的 meta‑path。 | 采用 **自解释机制**，从 **多个 meta‑path** 中聚合信息，能够捕获 **路径出现次数** 对类别的贡献；不需要人工标注 meta‑path。 | 在合成与真实关系数据库上显著超过传统 Heterogeneous GNN，且能可视化解释路径。 |
| **[20]** | *Graph‑to‑SFILES: Control structure prediction from process topologies using generative AI* | **化工流程图 → 控制结构** 自动化生成。 | 将 **流程拓扑图** 编码为 **图输入**，使用 **GNN 编码器 + Transformer 解码器** 生成 **SFILES 2.0** 序列；对比四种图编码器（自研 GNN 表现最佳）。 | 在 **10k** 小数据集上 **Top‑5 准确率 73.2%**，小样本下图‑AI 显著优于纯序列模型；大数据集（100k）仍需进一步提升。 |
| **[22]** | *Towards Fault Tolerance in Multi‑Agent Reinforcement Learning* | **MARL** 的容错机制。 | 在 **actor‑critic** 中加入 **attention 模块** 自动检测故障代理并调节注意力；采用 **优先采样** 解决 replay buffer 中的 **样本不平衡**。 | 在多种故障类型、随机故障时间的实验中显示稳健性提升。 |
| **[23]** | *Exact Certification of (Graph) Neural Networks Against Label Poisoning* | **标签投毒鲁棒性** 的**精确认证**。 | 利用 **Neural Tangent Kernel (NTK)** 将宽 GNN 的训练动力学线性化，进而把 **双层对抗优化** 转化为 **MILP** 求解，得到 **样本级** 与 **集合级** 证书。 | 实证证书展示了 **激活函数、深度、残差** 等设计对鲁棒性的细粒度影响，并发现 **鲁棒性平台现象**（中等扰动预算下的性能平台）。 |
| **[24]** | *Rank It, Then Ask It: Input Reranking for Maximizing the Performance of LLMs on Symmetric Tasks* | **LLM 对称任务**（无序集合）输入顺序敏感。 | 建立 **输入重排** 任务：估计每个元素对答案的贡献以及每个位置的注意力偏好；使用 **辅助 LLM** 高效求解。 | 在synthetic 与真实数据集上提升 **准确率至接近最优上界的 99%**，说明输入顺序是提升 LLM 对称任务的关键杠杆。 |

### 综合评述  
1. **公平性与异质性**：从 **HiMoE**、**FairDTD**、**Dual‑Teacher** 到 **STFairBench**，学界正系统化地把 **节点/空间差异** 融入模型结构与评估框架，展示了 “公平预测” 正从概念走向可操作的算法层面。  
2. **跨域/多任务预训练**：**One Model for One Graph** 引入 **专家库 + 门控** 的思路，为 **图模型的通用化** 提供了新范式；与 **Graph‑to‑SFILES** 的小样本生成任务互为呼应，表明 **图‑Transformer** 组合在工业流程设计中潜力巨大。  
3. **可解释性**：**Self‑Explainable Heterogeneous GNN** 通过自动 meta‑path 学习，让 **复杂异构图** 的决策过程可视化，提升业务落地的信任度。  
4. **鲁棒性认证**：**Exact Certification** 用 **NTK + MILP** 的组合首次对 **GNN** 的 **标签投毒** 给出 **严格可证** 的安全保证，为安全关键领域（金融、医疗）提供了理论支撑。  

---

## Ⅲ. 大模型与时序/动力系统的跨域预训练及微调  

| 编号 | 论文标题 | 目标任务 | 方法要点 | 实验验证 |
|------|----------|----------|----------|----------|
| **[9]** | *On Foundation Models for Dynamical Systems from Purely Synthetic Data* | 用 **Transformer** 预训练 **动力系统** 的通用模型。 | 在 **再现核 Hilbert 空间 (RKHS)** 中采样合成动力函数，构造大规模 **synthetic 数据库**；对 **Transformer** 进行 **自监督预训练**。 | 在 **cart‑pole** 与 **Furuta pendulum** 实物实验中，预训练模型在 **预测精度、数据效率、鲁棒性** 上均优于专用模型，并能快速 **微调** 到新系统。 |
| **[11]** | *Fine‑Tuning Pre‑trained Large Time Series Models for Prediction of Wind Turbine SCADA Data* | 风机 **SCADA** 时序预测。 | 使用在多域时序数据上预训练的 **Timer** 大模型，分别在 **两座风场** 的数据上进行 **few‑shot** 微调；评估 **数据量** 对性能的影响。 | 在大规模数据情形下并未显著超越基线，但在 **跨机组、少样本** 场景中表现更稳健，验证了 **大模型快速部署** 的优势。 |
| **[13]** | *AutoPQ: Automating Quantile estimation from Point forecasts in the context of sustainability* | 智能电网 **概率** 负荷预测。 | 将 **conditional Invertible Neural Network (cINN)** 训练为 **点预测 → 分位数** 的映射；自动搜索 **点预测模型** 与 **超参数**，提供 **默认** 与 **高级** 两种配置。 | 在多个智能电网基准上取得 **SOTA** 计量精度，同时显著降低 **能耗**（通过实验量化电力消耗），兼顾 **可持续性**。 |
| **[12]** | *QuAKE: Speeding up Model Inference Using Quick and Approximate Kernels for Exponential Non‑Linearities* | 推理加速（尤其 **Softmax / GELU / Logistic**）。 | 依据 **IEEE‑754** 浮点特性，构造 **快速近似指数算子**，无需硬件特化、预计算或额外内存。 | 在服务器 CPU 与移动 CPU 上对多种模型实现 **10‑35%（服务器）/5‑45%（移动）** 的加速，且 **性能损失 negligible**。 |
| **[14]** | *TAROT: Targeted Data Selection via Optimal Transport* | **目标域** 数据子集挑选。 | 通过 **whitened feature distance** 消除高维特征主导效应；随后最小化 **optimal transport** 距离以匹配目标分布，并可估计 **最优选择比例**。 | 在 **语义分割、运动预测、指令微调** 三类任务上均显著胜过基于 **influence‑greedy** 的方法，展示了 **OT‑驱动的数据选择** 的通用性。 |
| **[15]** | *On autoregressive deep learning models for day‑ahead wind power forecasting with irregular shutdowns due to redispatching* | **风电** 日前景预测（考虑 **redispatch** 停机不规则性）。 | 对比 **三种自回归 DL** 与 **基于风电曲线的模型**；后者不依赖历史功率，仅使用天气预报和物理曲线。 | 实验显示 **曲线模型** 在 **误差更低、计算更轻、对数据清洗需求更低**，提示在实际电网部署中 **传统物理模型仍具竞争力**。 |

### 趋势点评  
- **合成数据驱动的基础模型**（[9]）突破了 **动力系统** 领域缺乏大规模真实数据的瓶颈，表明 **Synthetic‑first** 策略在控制/机器人等高成本实验环境中的可行性。  
- **时序大模型**（[11]、[13]）在 **few‑shot** 与 **可持续性** 场景中展现出 **快速迁移** 与 **能耗感知** 的优势，对工业 IoT 与能源领域的落地提供了新路径。  
- **算子层面的推理加速**（[12]）把硬件底层的 **浮点特性** 直接转化为软件层面的加速手段，预示 **“系统级”** 优化将成为提升大模型部署效率的关键方向。  

---

## Ⅳ. 数据高效学习：主动学习、批量优化与数据选取  

| 编号 | 论文标题 | 关注点 | 创新技术 | 实验范式 |
|------|----------|--------|----------|----------|
| **[5]** | *On the Role of Noise in Factorizers for Disentangling Distributed Representations* | **向量符号系统 (VSA)** 中的 **因子分解**。 | 探讨 **初始化噪声** 与 **迭代噪声** 对 **Resonator Networks** 性能的影响；发现 **初始化噪声** 兼容数字硬件，实现 **≥50×** 运算容量提升。 | 在 2‑4 因子任务上对比 **baseline** 与 **噪声注入** 方法，验证 **噪声策略** 随因子数改变的最佳选择。 |
| **[6]** | *Random Cycle Coding: Lossless Compression of Cluster Assignments via Bits‑Back Coding* | **聚类标签** 的 **无损压缩**。 | **随机循环编码 (RCC)**：以 **置换循环** 形式顺序编码，每一步将新元素映射到已有循环，实现 **quasi‑linear** 计算复杂度；无需模型训练。 | 在向量数据库中可节约 **≈2 bytes/element**，整体系统存储降低 **≈70%**，对大规模相似搜索系统意义重大。 |
| **[10]** | *PAL — Parallel active learning for machine‑learned potentials* | **主动学习** 在 **高性能计算** 环境下的并行化。 | 开源 **MPI**‑驱动的 **PAL** 框架，支持 **异步并行** 的数据采集、模型不
