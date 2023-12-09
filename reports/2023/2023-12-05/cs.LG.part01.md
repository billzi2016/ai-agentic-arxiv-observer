# 2023-12-05 · cs.LG · Part 1/1

> 论文数：65 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑12‑05 cs.LG 每日研究动态报告  

**数据来源**：本日 cs.LG 类别下共 65 篇论文（标题＋摘要）。报告依据摘要原文撰写，未作任何捏造或推断。  

---

## 一、全局热点方向概览  

| 序号 | 热点方向 | 主要研究议题 | 代表性技术/方法 |
|------|----------|--------------|----------------|
| 1 | **隐私、公平与安全** | 差分隐私训练、群体公平后处理、隐私感知数据市场、对抗鲁棒性（等变任务） | DP‑SGD‑Global‑Adapt‑V2‑S、FRAPPE、UTBoost、Projection Regret |
| 2 | **联邦学习、持续学习与数据异构** | 异构数据导致的遗忘、增量/伪回放、知识锚、跨设备知识共享 | FedKA、Pseudo Replay‑based Continual Learning、mLoRA、UTBoost |
| 3 | **图神经网络（GNN）与动态图/自监督** | 动态图训练框架、负样本消除的自监督、GNN 初始化、跨任务规划 | NeutronStream、SGCL、Virgo、MASP、SAMSGL |
| 4 | **时序/多变量异常检测与预测** | 记忆‑导向 Transformer、时序重建、非局部流量模型、变分自编码、动力学模式识别 | MEMTO、Bi‑LSTM‑VAE‑WDC、Non‑local LWR (Physics‑informed NN)、Deep Parameter Calibration |
| 5 | **大模型（LLM）对齐、提示优化与可解释性** | 点式偏好学习、Prompt‑adv‑ICL、LLM‑驱动的流程图纠错、内部激活审计 | ULMA、adv‑ICL、Generator‑Born‑from‑Classifier、Detect‑Hallucination‑Activations |
| 6 | **鲁棒性与对抗攻击** | 对抗激活攻击、对抗鲁棒性证书、对抗性梯度方法 | Scaling Laws for Adversarial Attacks, Provable Adversarial Robustness for Equivariant Tasks |
| 7 | **强化学习/规划与机器人** | 多智能体导航、通用 humanoid 规划、离线/持续 RL、任务迁移 | MASP、H‑GAP、Similarity‑based Knowledge Transfer, Curiosity Buffers |
| 8 | **科学建模与仿真** | 燃烧振荡模式识别、气候因果表征、交通非局部动力学、疫情模型参数校准 | Bi‑LSTM‑VAE‑WDC、CDSD、Non‑local LWR, Neural Parameter Calibration |
| 9 | **系统层面的训练效率与资源利用** | LoRA 并行流水线、MIMO 超级并行推理、稀疏训练、动态 Transformer 架构 | mLoRA、MIMOConv/MIMOFormer、REST、DHT |
| 10| **基础模型/大模型在特定领域的应用** | 气候/天气基础模型、THz 元表面谱预测、流水线实验设计、自动化实验设计 | Foundation Models Survey, THz Metasurface Prediction, Adaptive Instrument Design |

上述十大方向覆盖了本日大多数工作，下面对每个方向进行**共性归纳**，随后**逐篇阐释**其独特贡献、实验设置与应用场景。

---

## 二、方向详解与代表性工作  

### 1️⃣ 隐私、公平与安全  

**共性**：  
- 多篇工作关注 **差分隐私**（DP）在深度学习中的实用性，尝试在 **精度** 与 **公平** 之间取得更好平衡。  
- 另有研究从 **后处理层面** 将已有的公平正则化方法转化为 **通用的后处理框架**（FRAPPE），以及 **隐私感知数据市场**（Privacy‑Aware Data Acquisition）。  
- 对 **对抗鲁棒性** 的研究考虑 **任务等变性**（e.g. 图同构、点云旋转），提供 **可证鲁棒性** 方法。  

**代表性论文**  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|------|----------|----------|-----------|
| [1] | DP‑SGD‑Global‑Adapt‑V2‑S | 在 DP‑SGD 中引入 **step‑decay 噪声乘子** 与 **step‑decay 上限裁剪阈值**，显著提升准确率（MNIST +0.98%）与公平性。 | 通过 **tCDP** 推导隐私预算的精确计算公式。 | 多数据集（MNIST、CIFAR10/100、Thinwall）实验。 |
| [18] | FRAPPE | 将任意 **in‑processing 公平正则化**（如正则化的 Lagrangian）转化为 **post‑processing** 步骤，兼容更广任务。 | 理论证明保持公平‑误差权衡；实验显示在 **部分群标签** 情形下表现更佳。 | 多公共数据集（Adult、COMPAS 等）实验。 |
| [20] | Privacy‑Aware Data Acquisition | 在 **回归数据市场** 中建模 **数据相似性** 与 **局部差分隐私** 的交互，对 **价格机制** 进行 Stackelberg 博弈分析。 | 提供 **闭式解** 的隐私预算计算与最优价格策略。 | 数值仿真展示相似性对参与度的影响。 |
| [30] | Provable Adversarial Robustness for Group Equivariant Tasks | 为 **等变任务**（图、点云、分子）提出 **等变随机平滑** 证书框架；首次给出 **图编辑距离** 的鲁棒性证书。 | 兼容任意模型结构，提供 **理论上可证明** 的安全性。 | 在 MoleculeNet、ModelNet40 等基准上验证。 |
| [22] | Projection Regret | 基于 **diffusion model 投影** 的新颖 **novelty detection** 方法，削弱背景信息偏差。 | 通过递归投影对比消除背景噪声，提升 OOD 检测 F1。 | 五大真实时序数据集实验。 |

---

### 2️⃣ 联邦学习、持续学习与数据异构  

**共性**：  
- **数据分布不均**（缺失/非占优类别）导致 **本地遗忘**，进而影响全局模型。  
- 通过 **知识锚**、**伪回放** 与 **高效 LoRA 并行** 改善 **收敛速度** 与 **模型容量**。  

**代表性论文**  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|------|----------|----------|-----------|
| [3] | Towards Fast and Stable Federated Learning: Confronting Heterogeneity via Knowledge Anchor | 系统分析 **类别遗忘程度**，提出 **FedKA**：利用每类共享样本构造 **knowledge anchor**，在本地梯度中校正遗忘。 | 只需 **单样本共享**，无需额外通信。 | 多个联邦基准（CIFAR‑10、FEMNIST）显著提升收敛速度与精度。 |
| [10] | Pseudo Replay‑based Class Continual Learning for Online New Category Anomaly Detection | 结合 **类增量学习** 与 **过采样生成**，在不保存全部历史数据的情况下，生成 **高质量伪样本** 进行连续学习。 | **伪回放** 兼具数据存储节省与检测性能提升。 | 三个制造业异常检测案例实验。 |
| [11] | mLoRA: Fine‑Tuning LoRA Adapters via Highly‑Efficient Pipeline Parallelism in Multiple GPUs | 为 **多 LoRA 任务** 引入 **LoRA‑aware pipeline 并行** 与 **LoRA‑efficient operator**，显著降低通信开销。 | 在 4×RTX A6000 上同时 fine‑tune 两个 Llama‑2‑13B，FSDP 无法实现。 | AntGroup 生产环境部署。 |
| [12] | Simplifying Neural Network Training Under Class Imbalance | 通过 **调参**（batch size、数据增强、优化器、标签平滑）即可在 **不使用专门不平衡技巧** 下达到 SOTA。 | 给出 **实用处方**，解释为何传统不平衡方法有时失效。 | 多个公开不平衡数据集实验。 |

---

### 3️⃣ 图神经网络（GNN）与动态图/自监督  

**共性**：  
- **动态图** 需要捕获 **时空依赖**，传统批处理不适用，出现 **流式训练框架**（NeutronStream）。  
- **自监督对比学习** 正在从 **负样本依赖** 向 **负样本消除** 迁移，出现更轻量的 **SGCL**。  
- **GNN 初始化** 与 **变异激活方差** 的匹配被系统化（Virgo），提升训练稳定性。  

**代表性论文**  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|------|----------|----------|-----------|
| [8] | NeutronStream: A Dynamic GNN Training Framework with Sliding Window for Graph Streams | 把动态图抽象为 **事件流**，采用 **滑动窗口** 捕捉时空依赖，提供 **并行执行引擎** 与 **增量图存储**。 | 相比最先进实现提升 **1.48×‑5.87×** 速度，精度提升 **3.97%**。 | 多个动态图基准（Reddit、Wikipedia）实验。 |
| [23] | Rethinking and Simplifying Bootstrapped Graph Latents | 从 **实例层去相关化** 视角，提出 **SGCL**：仅使用 **单个图增强** 与 **单一编码器**，去掉复杂的负样本结构。 | 参数更少、时间/空间成本显著降低，收敛加速。 | 多图基准（ogbn‑arxiv、ogbn‑products）对比。 |
| [24] | On the Initialization of Graph Neural Networks | 分析 **前向/后向方差** 在 GNN 中的传播，提出 **Virgo** 初始化方案，使方差在层间保持平衡。 | 在 15 个任务上提升 **节点分类、链接预测、图分类** 的表现。 | 代码已开源。 |
| [13] | MASP: Scalable GNN‑based Planning for Multi‑Agent Navigation | 将 **多智能体导航** 建模为 **层次图规划**：高层 Goal Matcher 与低层 Coordinated Action Executor，利用 **Self‑Encoder / Cross‑Encoder** 进行图匹配。 | 在 **10+ agents** 场景中超过 RL 与传统规划基线。 | 多种仿真环境（3D、复杂障碍）实验。 |
| [25] | SAMSGL: Series‑Aligned Multi‑Scale Graph Learning for Spatio‑Temporal Forecasting | 引入 **Series‑Aligned Graph Convolution** 处理 **传播时延**，并采用 **多尺度图结构学习** 与 **Graph‑FC** 融合。 | 在气象与交通预测上效果优于最新基线。 | 多个公开时空数据集。 |

---

### 4️⃣ 时序/多变量异常检测与预测  

**共性**：  
- 采用 **记忆‑导向 Transformer**（MEMTO）或 **变分自编码**（Bi‑LSTM‑VAE）对高维时空数据进行 **降维‑重建**，解决 **背景偏差** 与 **模式重叠**。  
- **物理感知** 与 **数据驱动** 方法结合（如 **非局部 LWR**），强化 **解释性** 与 **预测精度**。  

**代表性论文**  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|------|----------|----------|-----------|
| [5] | Dimensionality Reduction and Dynamical Mode Recognition of Circular Arrays of Flame Oscillators Using Deep Neural Network | 使用 **Bi‑LSTM‑VAE** + **2‑D Wasserstein Distance Classifier** 对燃烧振荡模式进行无监督识别，优于 VAE、PCA。 | 生成 **非重叠相位空间分布**，便于模式区分。 | 数值模拟的环形火焰振荡数据。 |
| [14] | MEMTO: Memory‑guided Transformer for Multivariate Time Series Anomaly Detection | 引入 **记忆模块**（学习每条记忆的更新程度）及 **双维偏差检测**，在 5 大真实数据集上取得 **95.74%** F1。 | 两阶段训练 + K‑means 初始化记忆。 | 传感器网络、金融、医疗时序等。 |
| [34] | Learning “Look‑Ahead” Nonlocal Traffic Dynamics in a Ring Road | 通过 **Physics‑informed NN** 同时学习 **基本图** 与 **look‑ahead kernel**，验证 **非局部效应** 与最佳窗口长度（≈35‑50 m）。 | 融合 **数据误差** 与 **模型误差** 的混合损失。 | 环路实验轨迹数据。 |
| [57] | Neural parameter calibration and uncertainty quantification for epidemic forecasting | 用 **神经网络** 替代 MCMC，对 **ODE 疫情模型**（SIR）进行 **参数后验学习**，在柏林 COVID‑19 数据上显著提升校准速度（分钟 vs 小时）与预测可信区间。 | 通过 **神经后验采样** 与 **误差传播** 计算不确定性。 | 疫情预测。 |
| [59] | Deep Learning for Fast Inference of Mechanistic Models' Parameters | 将 **深度网络** 与 **机械模型**（ODE）耦合，直接映射观测到模型参数，实现 **数倍率加速** 的参数估计。 | 先用 NN 估计，再用梯度微调，效果优于纯拟合。 | 多个工业生物过程模型实验。 |

---

### 5️⃣ 大模型（LLM）对齐、提示优化与可解释性  

**共性**：  
- **点式偏好学习**（ULMA）弥补了 **RLHF/DPO** 只能利用 **成对偏好** 的局限。  
- **对抗式 In‑Context Learning**（adv‑ICL）在 **不改模型参数** 前提下，通过 **生成‑判别‑修改** 三模型循环优化 **prompt**。  
- **从分类器逆向生成器**（Generator Born from Classifier）展示
