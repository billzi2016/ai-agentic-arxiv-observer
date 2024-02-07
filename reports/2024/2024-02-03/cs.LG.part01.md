# 2024-02-03 · cs.LG · Part 1/1

> 论文数：64 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑02‑03 cs.LG 当日研究动态报告  

**报告撰写原则**  
- 完全依据摘要内容，未出现的信息不做臆测。  
- 所有专有名词、模型/数据集名称均保留原英文。  
- 章节结构：**热点方向 → 代表性工作 → 方法亮点 → 趋势与展望**，并在每篇论文后给出核心贡献、任务场景、实验对象的简要说明。  
- 为非专业读者提供科普解释，使其能够把握每项技术的意义与潜在应用。

---

## 一、热点方向概览（截至本日 64 篇论文）

| 序号 | 主题 | 论文数量（占比） | 关键关键词 |
|------|------|-------------------|------------|
| 1️⃣ | **图机器学习（Graph‑ML）** | 13 | Temporal graph, Graph condensation, Graph Transformer, Graph foundation model, Graph scaling law, GNN解释, Graph sampling |
| 2️⃣ | **生成式扩散模型（Diffusion）** | 5 | Score‑based diffusion, Convex analysis, Risk‑sensitive SDE, Multi‑concept erasure, Theoretical convergence |
| 3️⃣ | **时间序列预测与异常检测** | 8 | 长序列预测, 对比学习, 异常状态检测, 鲁棒预测, 超参数生成, 线性高维映射 |
| 4️⃣ | **强化学习（RL）安全/鲁棒/离线** | 7 | 安全约束、Bellman∞‑误差、Q‑Aid、过估计校正、离线RL、鲁棒Q‑learning |
| 5️⃣ | **边缘/物联网 (Edge/IoT) 与混合现实** | 6 | 路损增强、Tiny‑AI 传感、局部自适应量化、模拟增强、IoT 数据安全 |
| 6️⃣ | **迁移/在线学习在医疗/健康** | 4 | 多源自适应权重、ECG 迁移、RSV 检测、临床事件预测 |
| 7️⃣ | **大模型（LLM / VLLM / foundation）效率与安全** | 5 | Lookahead 解码、PresAIse、视觉 LLM 安全微调、对抗鲁棒性、LLM 与 HPC 的结合 |
| 8️⃣ | **理论/算法框架（优化、元学习、主动学习等）** | 6 | 多任务 ExcessMTL、主动学习 CAL、投影‑自由 OCO、贝叶斯优化高维、图机器学习理论、概念瓶颈模型 |
| 9️⃣ | **其他应用领域** | 6 | 机器学习路径损预测、分子属性预测、自动工作流 EvoFlow、PM2.5 高分辨成图、概念学习、隐私‑联邦学习等 |

> **主要趋势**  
1. **图模型向“大规模、可解释、可迁移”** 方向聚拢：从动态图表示（No‑Looking‑Back）到图凝聚（graph condensation）再到图基础模型（GFMs）与神经尺度律的系统性研究，显示出社区正构建可在上百亿参数、上千万节点规模上可靠运行的通用图模型。  
2. ** diffusion 模型正从经验走向“可分析、可容错”**：从两层网络的凸优化分析，到对噪声样本的风险感知 SDE，再到多概念可分离擦除，凸显理论安全性与实际生成质量的双重关注。  
3. **时间序列预测面向“长时段、噪声鲁棒、在线”**：自监督对比学习、超维映射、异常状态的单类判别、以及“模拟‑增强+真实测量” 的混合数据方式，都在缓解传统短窗滑动造成的信息遗漏。  
4. **强化学习安全化进入细粒度设计阶段**：从约束形式统一的综述到 Bellman‑∞‑误差的理论证明，再到 Q‑Aid 与过估计校正的实证，表明安全 RL 已不再是“加约束” 的粗糙做法，而是通过数学结构改进算法本身。  
5. **边缘 AI 趋势：轻量化 + 软硬协同**：Tiny‑AI 模块、局部自适应量化以及模拟‑增强数据扩增，展示出在资源受限的传感/通信场景中，机器学习正通过模型压缩、数据生成和硬件‑软件共设计实现可观的能效提升。  
6. **大模型（LLM、VLLM）“加速‑安全‑跨域”**：Lookahead 并行解码、PresAIse 通过 LLM‑驱动的因果推断与可解释推荐、以及视觉‑LLM 的安全微调，说明行业对大模型的部署已经从“能跑”转向“跑得快且跑得稳”。

---

## 二、代表性工作与核心贡献

### 1️⃣ 图机器学习

| 编号 | 标题 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|------|----------|----------|-----------|
| **[2]** | Scalable and Efficient Temporal Graph Representation Learning via Forward Recent Sampling | 提出 **No‑Looking‑Back (NLB)**，用前向近期采样 + GPU‑可执行哈希表消除回溯采样 | O(1) 维护、全 GPU 并行、显著降低推理延迟 | 链接预测、节点分类（6 数据集），训练 1.3‑4.4× 加速 |
| **[9]** | A Survey on Graph Condensation | 给出 **图凝聚(Graph Condensation)** 正式定义与三类目标分类，区分 “修改原图” 与 “生成全新图” 两种生成方式 | 系统化数据集、评估指标、挑战与未来方向 | 综述，供后续方法基准 |
| **[10]** | Topology‑Informed Graph Transformer (TIGT) | 引入 **拓扑位置嵌入**（基于非同构通用覆盖），提升图同构判别能力 | 双路径消息传递 + 全局注意力 + 通道校准 | 合成同构测试 + 多基准图分类 |
| **[29]** | Towards Neural Scaling Laws on Graphs | 首次在 **模型规模 (≤100M 参数) 与数据规模 (≤50M 样本)** 上测量图模型的 scaling law，发现 **深度** 与 **节点/边数** 才是关键度量 | 重新定义数据规模度量、对比 GNN 与 Graph Transformer | 多任务 (节点分类、链路预测、图分类) 实验 |
| **[45]** | Position: Graph Foundation Models are Already Here | 以 **graph vocabulary** 为视角，提出构建 **Graph Foundation Models** 的新框架，呼应 CV/NLP 基础模型的 “大数据 + 大模型” 经验 | 关注网络分析、表达性、稳定性，提供资源链接 | 位置性倡议，未提供实验 |
| **[41]** | Enhancing Cross‑domain Link Prediction via Evolution Process Modeling (DyExpert) | 使用 **decode‑only transformer + 条件链接生成** 对跨域动态图进行迁移学习 | 大规模 6M 边训练、并行推理 | 8 条未见图，AP 提升 11.4% |
| **[23]** | Generating In‑Distribution Proxy Graphs for Explaining GNNs | 通过 **信息论目标** 生成 **代理图**，弥补解释子图分布漂移问题 | 参数化图生成器 + 代理图训练目标 | 多数据集解释准确率提升 |
| **[30]** | Variance Alignment Score (VAS) | 为 **多模态对比学习** 设计了 **Σ_test 与 Σ_i** 的对齐得分，兼顾分布信息 | 理论证明、结合 CLIP 分数提升 1.3%‑2.5% | 38 评估集、VTAB 数据集 |
| **[31]** | Lookahead Decoding | 通过 **并行前瞻** 方案在不使用草稿模型的前提下加速 LLM 解码 | 与 FlashAttention 兼容、每步 FLOPs 可调 | MT‑bench（1.8×）与多 GPU 代码生成（4×） |
| **[57]** | Future Directions in the Theory of Graph Machine Learning | 综述现有 **表达能力、泛化、优化** 三大理论缺口，倡导 **平衡理论** 方向 | 侧重随机一阶优化的泛化分析 | 位置性意见稿 |
| **[47]** | Vanilla Bayesian Optimization Performs Great in High Dimensions | 提出 **GP 长度尺度随维度线性缩放** 的改进，使普通 Bayesian Optimization 在高维 (≥100) 上优于专用算法 | 仅改动先验，无结构约束 | 多真实高维基准 |
| **[58]** | Eliminating Information Leakage in Hard Concept Bottleneck Models (SupCBM) | 用 **监督概念学习 + 层次概念集合** 抑制 CBM 的信息泄漏 | 设计干预矩阵、仅保留相关概念 | 多数据集、不同 backbone 实验 |

> **科普解读**  
- **图同构判别**：类似于判断两张地图是否全然相同，即使节点编号不同。TIGT 通过拓扑位置嵌入把每张图的“指纹”唯一化。  
- **图凝聚**：把上亿条社交连线压缩成数万条“核心”连线，保持社交结构的关键信息，便于下游任务快速运行。  
- **Graph Scaling Law**：类似于人类学习经验，模型的表现随“模型大小”和“数据量”呈幂律增长；此工作发现 **深度** 在图模型中比参数量更关键。  

### 2️⃣ 生成式扩散模型（Diffusion）

| 编号 | 标题 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|------|----------|----------|-----------|
| **[3]** | Analyzing Neural Network‑Based Generative Diffusion Models through Convex Optimization | 将 **Score Matching / Denoising Score Matching** 重构为 **单一凸程序**，证明在有限数据下的收敛性 | 对两层网络给出精确预测分数表达式 | 纯理论，配合小规模实验验证 |
| **[33]** | Risk‑Sensitive Diffusion | 引入 **risk vector** 描述每个样本噪声程度；构建 **risk‑sensitive SDE** 抑制噪声样本对优化的负面影响 | 对 Gaussian 与非 Gaussian 噪声均给出解析形式 | 多表格、时间序列数据集实验，显著提升生成质量 |
| **[60]** | Separable Multi‑Concept Eraser (SepME) | 通过 **概念无关表示 + 权重解耦**，实现对多概念的独立擦除与恢复 | 线性组合已有概念的权重增量，保持生成质量 | 多种大模型（Stable Diffusion、Imagen）实验 |
| **[34]** | Contrasting Adversarial Perturbations: The Space of Harmless Perturbations | 发现 **无害扰动空间**：对网络输出不产生影响的高维子空间，来源于非单射层的零空间 | 理论推导、可用于数据隐私与模型指纹 | 实验验证无害扰动的构造方法 |
| **[43]** | Safety Fine‑Tuning at (Almost) No Cost: A Baseline for Vision Large Language Models | 在 VLLM 训练全过程中加入 **VLGuard** 安全指令集，实现几乎无代价的安全对齐 | 实验显示对安全攻击的成功率降至接近 0 | 视觉–语言任务评估 |

> **科普解读**  
- **Diffusion 模型**：把噪声逐步“去噪”以恢复原始数据，像把模糊图片逐层擦掉噪点的过程。  
- **Risk‑Sensitive SDE**：在去噪每一步，先判断该样本的噪声“风险”，高风险样本使用更保守的去噪步长，从而不让噪声“误导”模型。  

### 3️⃣ 时间序列预测与异常检测

| 编号 | 标题 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|------|----------|----------|-----------|
| **[4]** | Simulation‑Enhanced Data Augmentation for ML Pathloss Prediction | 将 **Cellular coverage simulator** 生成的合成数据与实测 LiDAR‑特征融合，使用 **CatBoost** 完成路径损失预测 | 只需极少实测数据即可提升 12 dB MAE | 农场、丘陵、住宅区三类环境实验 |
| **[8]** | A Novel Hyperdimensional Computing Framework for Online Time Series Forecasting on the Edge | 将时间序列映射至 **高维空间**，通过 **线性超维预测器 + 共训练机制** 实现快速在线预测 | 延迟低、模型轻量 | 多种短/长时序基准，优于 SOTA |
| **[12]** | Understanding Time Series Anomaly State Detection through One‑Class Classification | 将 **时序异常检测** 重新定义为 **OCC**，构建 38 种基准算法的统一评测平台 | 提供严格的统计定义 & 合成数据集 | 大规模实验比较 |
| **[18]** | Self‑Supervised Contrastive Learning for Long‑term Forecasting | 通过 **全局自相关对比损失** 捕获跨窗口长期变动，配合 **分解网络** 提升长预测 | 对比学习 + 分解架构 | 9 大长序列基准，超过 14 个 baselines |
| **[22]** | RobustTSF: Theory & Design of Robust Time Series Forecasting with Anomalies | 定义三类异常，给出 **损失鲁棒性 & 样本鲁棒性** 的理论分析，提出 **简单高效的鲁棒学习算法** | 代码开源，显著超越所有现有方法 | 多真实异常数据集实验 |
| **[20]** | Unlearnable Examples For Time Series | 首次为时间序列构造 **误差最小化噪声**（可选择片段）使其对 DNN **不可学习**，同时对人类仍可感知 | 兼容分类 & 生成任务 | 多数据集实验，证明防护有效 |
| **[24]** | Learning General Parameterized Policies for Infinite Horizon Average Reward Constrained MDPs | 首次给 **平均回报约束 MDP** 提供 **\tilde{O
