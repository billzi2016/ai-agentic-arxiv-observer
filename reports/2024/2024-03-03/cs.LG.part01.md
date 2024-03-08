# 2024-03-03 · cs.LG · Part 1/1

> 论文数：37 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑03‑03 **cs.LG** 当日研究动态报告  

---  

## 一、关键研究热点（热点概览）

| 热点方向 | 涉及篇数 | 主要技术/方法 | 应用场景 |
|----------|----------|---------------|----------|
| **联邦学习 & 分布式训练** | 7 (5,8,12,22,24,28,30) | 多层次/层次化聚合、双向模型聚合、源自由/多源自由适配、部分数据上送、模型压缩与隐私 | 物联网、智能电网、移动端、跨机构协作、物理仿真加速 |
| **图神经网络 & 图领域适配** | 6 (7,14,16,19,21,23) | 任务集成‑加权‑选择 (WAS)、双向结构适配 (GraphCTA)、方向性邻域注意 (DGAT)、自监督对比学习、潜在扩散生成、Transformer‑驱动的在线持续学习 | 社交网络、网络安全、分子/结构生成、跨域知识迁移 |
| **扩散模型理论与应用** | 4 (11,33,34,21) | SE(3)‑不变扩散、关键窗口理论、扩散引导的统计分析、潜在扩散图生成 | 3D 分子/点云生成、生成式 AI 可解释性、图结构合成 |
| **模型压缩、量化与高效推理** | 4 (4,36,37,25) | 量化后压缩可迁移性、线性变换的轻量注意、结构化通用剪枝、Mamba‑注意等价解释 | 边缘/移动设备、资源受限环境、可解释的高效模型 |
| **主动学习与不确定性采样** | 2 (2,29) | 贝尔曲线加权的主动采样、机器学习 vs 深度学习的外推能力 | 标注成本高的场景（垃圾邮件、医学数据） |
| **时间序列与预测** | 3 (17,27,20) | 层级纯卷积、在线递归学习、树模型长程死亡预测 | 多变量时间序列分析、放射治疗呼吸预测、心血管长期风险评估 |
| **增强学习、策略梯度理论** | 1 (26) | 对数密度梯度估计、最小‑最大优化 | 强化学习样本效率提升 |
| **其他新兴方向** | 包括室内定位(1)、多视图聚类(13)、合成数据生成(15)、医学大模型解释(31)、LLM 语法约束生成(32)、传感器阵列能效优化(35) 等。  

> **总体趋势**：**分布式学习**（联邦、部分/层次化）继续突破跨行业壁垒；**图学习**从单任务向多任务、多视角、跨域自适应快速迭代；**扩散模型**的理论洞察（关键窗口、引导机制）正转化为更可控的生成与解释；**模型高效化**（量化、结构剪枝、轻量注意）在边缘计算中的需求日益迫切。  

---  

## 二、代表性工作（按方向细分）

### 1. 联邦学习与分布式训练
| 编号 | 题目 | 创新点 | 实验/评估 |
|------|------|--------|-----------|
| **5** | *A Comprehensive Survey of Federated Transfer Learning* | 首次系统化梳理 **FTL**（Federated Transfer Learning）的挑战、方法、数据集与应用；提出统一的场景划分并汇总了近 100 篇文献。 | 综述层面，无实验；提供公开数据集表与对比图。 |
| **8** | *Asyn2F: An Asynchronous Federated Learning Framework with Bidirectional Model Aggregation* | 引入 **双向聚合**：服务器在接收到局部模型后即时更新全局模型，同时工作节点在训练 epoch 中途也能同步最新全局模型；实现了 **异步** 与 **双向** 的结合。 | 在 CIFAR‑10/100、EMNIST、语言模型等六个数据集上对比 FedAvg、FedAsync，显示 1–3% 精度提升并显著降低延迟。 |
| **12** | *Privacy-Preserving Collaborative Split Learning Framework for Smart Grid Load Forecasting* | 将 **Split Learning** 与 **联邦** 思想融合，智能电网侧使用 **Transformer** 作为基模型，将模型切分为本地（网关）与云端两部分，仅传输激活；加入 **差分隐私** 评估泄露。 | 在实际上海电网 3 天的智能表数据上，误差 RMSE 与中心训练模型持平，隐私泄漏率 < 0.01%。 |
| **22** | *A Hierarchical Federated Learning Approach for the Internet of Things*（QHetFed） | **层次化** 联邦学习：在 **设备集内部** 进行梯度聚合，在 **集间** 进行模型聚合；提供 **闭式最优学习参数** 在给定时限下的解析解。 | 在模拟 10k 设备、3 层网络拓扑上，对比 HFL、FedAvg，在非 i.i.d. 数据分布下收敛速度提升 30% 且精度提升 2.5%。 |
| **24** | *Selection, Ensemble, and Adaptation: Advancing Multi-Source-Free Domain Adaptation via Architecture Zoo*（Zoo‑MSFDA） | 扩展 **MSFDA** 为 **模型架构多样** 的 “Zoo” 场景；提出 **SUTE**（Source‑Free Unsupervised Transferability Estimation）用于跨架构模型选择； **SEA** 框架实现选择‑集成‑适配。 | 在 DomainNet、Office‑Home 上，对比基线 (SHOT, SFDA‑MI) 提升 13.5% 绝对精度。 |
| **28** | *Partial Federated Learning* | 首次正式定义 **PartialFL**：只允许部分模态（或中间表征）上送服务器，标签始终留在端侧；采用 **对比学习** 目标以避免标签泄漏。 | 在多模态 SLU（语音+文本）和视觉问答数据集上，取得与全局 FL 相近的准确率（≤ 2% 差距）且提升隐私保障。 |
| **30** | *ML4PhySim : Machine Learning for Physical Simulations Challenge (The airfoil design)* | 组织 **ML4PhySim** 竞赛，聚焦 **工业物理仿真** 的 ML 代理（AirfRANS），评价指标兼顾 **ML 性能、OOD 能力、物理一致性**。 | 公开基准数据、评测平台，吸引 120+ 参赛团队，推动 ML 在 CFD 领域的落地。 |

> **趋势解读**：从 **单一中心聚合** 向 **层次化、双向、部分上送** 的更细粒度、隐私感知的协同学习演进；同时 **模型选择/集成** 与 **架构多样性** 成为新挑战，SUTE 等无标签可转移度估计方法极具前景。

### 2. 图神经网络与跨域适配
| 编号 | 题目 | 创新点 | 实验/评估 |
|------|------|--------|-----------|
| **7** | *Decoupling Weighing and Selecting for Integrating Multiple Graph Pre‑training Tasks*（WAS） | 首次在 **实例层面** 同时进行 **任务选择** 与 **任务加权**，使用 **解耦 siamese 网络** 学习每实例的最优任务组合，再自适应加权。 | 在 16 个图数据集（节点/图级）上，WAS 只用少数经典任务即可匹配 SOTA（如 GraphCL、GROVER）性能。 |
| **14** | *Collaborate to Adapt: Source‑Free Graph Domain Adaptation via Bi‑directional Adaptation*（GraphCTA） | **源自由** 场景下，提出 **模型适配 + 图结构适配** 双向循环：节点邻域预测 → 图结构/属性对比学习 → 更新图 → 再适配。 | 在 Cora‑Cite、Amazon、OGB‑Dataset 等上，超越 SOURCE‑FREE 基线 6–12% 绝对精度。 |
| **16** | *Representation Learning on Heterophilic Graph with Directional Neighborhood Attention*（DGAT） | 引入 **方向性邻域注意** 与 **拓扑引导的邻居剪枝/边添加**，基于新构造的 **Laplacian 矩阵** 减小扩散距离；兼顾长距离信息。 | 在 7/8 个异质图（如 Cornell, Texas, Actor）上，DGAT 在精度上领先 SOTA（如 H2GCN） 4–6%。 |
| **19** | *Applying Self‑supervised Learning to Network Intrusion Detection for Network Flows with Graph Neural Network*（NEGSC） | 首个 **GNN‑自监督** 框架用于 **多类** 网络流入侵检测；利用 **边特征对比** 与 **中心节点子图采样** 生成正负样本。 | 在 NF‑Bot‑IoT、CSE‑CIC‑IDS2018 四个真实数据集上，比最新监督模型提升 3–5% F1，且不依赖标签。 |
| **21** | *Neural Graph Generator: Feature‑Conditioned Graph Generation using Latent Diffusion Models*（NGG） | 将 **潜在扩散模型** 与 **变分图自编码器** 结合，实现 **特征条件化图生成**；可通过统计向量调控生成图属性。 | 在 QM9、PROTEIN、synthetic 随机图上，NGG 在匹配目标度分布、谱属性方面优于 GraphRNN、E-GFN。 |
| **23** | *Transformers for Supervised Online Continual Learning* | 利用 **Transformer‑XL** 的 **上下文记忆** 与 **经验回放**，在 **在线连续学习** 环境下实现快速 **in‑context** 适应与长期参数学习。 | 在 CLOC 大规模图像定位数据集上，误差下降 12% 超过 CL‑Replay、EWC。 |

> **趋势解读**：图学习正从 **单一预训练任务** 向 **多任务集成、源自由跨域、结构自适应** 方向快速迭代；**自监督对比** 与 **潜在扩散** 成为提升无标签适配能力的关键技术。

### 3. 扩散模型的理论与生成控制
| 编号 | 题目 | 关键贡献 | 实验/评估 |
|------|------|-----------|-----------|
| **11** | *On Diffusion Process in SE(3)‑invariant Space* | 在 **SE(3) 不变空间**（姿态/旋转+平移）下，给出 **投影‑自由的扩散 SDE/ODE** 推导，利用微分几何解析坐标与距离流形交互。 | 在 3D 分子生成基准（QM9）上，与原始 SE(3)‑Diffusion 相比，加速 30% 且保留或提升质量。 |
| **33** | *Critical windows: non‑asymptotic theory for feature emergence in diffusion models* | 提出 **关键窗口** 理论框架，证明在 **强对数凸混合** 分布下，特征出现的时间窗口可用 **类间/类内分离度** 上界界定；提供 **层次采样解释**。 | 合成高斯混合实验验证窗口预测；对 Stable Diffusion 进行案例分析，展示窗口可用于公平性/隐私检测。 |
| **34** | *Theoretical Insights for Diffusion Guidance: A Case Study for Gaussian Mixture Models* | 对 **diffusion guidance**（如文本引导）进行 **严格的概率微分方程** 分析，证明 **强指导** 提升分类置信度但降低 **差分熵**（多样性）。 | 在 2‑component GMM 上对比 DDPM 与 DDIM，展示指导强度对熵的定量影响。 |
| **21**（再次出现） | *Neural Graph Generator* | 将 **潜在扩散** 应用于图结构生成，首次在 **特征条件化**（如节点度分布）下展示可控生成能力。 | 同上。 |

> **趋势解读**：随着**扩散模型**从“黑盒”向“可解释、可控”迈进，**几何约束**（SE(3)）、**特征出现时间窗口**以及**引导强度的统计影响**正被系统化，为实际安全、公平、可调生成提供理论依据。

### 4. 模型压缩、轻量化与高效推理
| 编号 | 题目 | 主要技术 | 实验/评估 |
|------|------|----------|-----------|
| **4** | *On the Compressibility of Quantized Large Language Models* | 探讨 **量化后模型的可压缩性**，分析压缩率与性能的权衡；提出 **联合压缩‑性能优化** 思路。 | 以 Llama‑2‑7B、OPT‑6.7B 量化后 8‑bit 为例，展示压缩 30%‑40% 时的 perplexity 变化。 |
| **25** | *The Hidden Attention of Mamba Models* | 从 **注意力视角** 解释 **Mamba（Selective State Space Model）** 的内部机制，展示其等价的 **attention** 表达式；提供解释性可视化。 | 对比 Mamba‑1.0 与 Transformer‑BERT，在文本分类上保持 0.5% 差距的同时揭示注意力分布。 |
| **36** | *Cost‑Effective Attention Mechanisms for Low Resource Settings* | 三种 **轻量注意力** 变体：去除/新增线性变换，提出 **Super Attention**；在 NLP 与视觉基准上实现 25‑50% 参数削减，且在部分任务上 **提升 10%**。 | 在 GLUE、ImageNet‑1k 上对比原始 SDPA，显示相近或更好表现。 |
| **37** | *Structurally Prune Anything*（SPA） | 基于 **ONNX** 标准图，提出 **通用结构化剪枝** 框架，可在 **任意时点**（训练前/后）进行剪枝；推出 **OBSPA**（无需微调）。 | 在 ResNet‑50、ViT‑B/16、BERT‑Base 上实现 2‑3% 甚至 **0%** 精度下降的 50% 参数削减。 |

> **趋势解读**：模型压缩正从 **单一量化** 向 **结构化剪枝 + 轻量注意力** 组合演进；**可解释性**（Mamba）与 **标准化接口**（ONNX）为跨框架、跨平台部署提供了基础设施。

### 5. 主动学习、学习能力与通用化
| 编号 | 题目 | 核心贡献 | 实验/评估 |
|------|------|----------|-----------|
| **2** | *Improving Uncertainty Sampling with Bell Curve Weight Function* | 引入 **Bell Curve Sampling**，在不放弃非 0.5 区域的前提下，对不确定区域使用 **贝尔曲线权重
