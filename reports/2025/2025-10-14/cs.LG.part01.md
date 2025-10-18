# 2025-10-14 · cs.LG · Part 1/1

> 论文数：87 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2025‑10‑14 cs.LG 每日研究动态报告  
**共 87 篇论文**（第 1/1 部分），在 **机器学习理论、生成模型、图神经网络、强化学习、联邦学习、数据属性评估、模型安全与可解释性** 等多个前沿方向涌现大量新颖工作。下面按主题对当日热点进行系统梳理，兼顾每篇论文的核心贡献、方法细节、实验对象与评测结果，力求让非专业读者也能把握关键技术要点。

---

### Ⅰ 热点总览  

| 主题 | 代表性子方向 | 关键技术/方法 | 主要实验/数据集 |
|------|--------------|---------------|-------------------|
| **高效序列与生成模型** | 线性‑时间序列模型、状态空间模型、扩散采样加速 | Mamba、Chimera、Hierarchical Koopman Diffusion、Noise Awareness Guidance (NAG) | GLUE、ImageNet‑1k、Long‑Range Graph Benchmark、ImageNet、Diffusion‑based生成 |
| **图神经网络的几何对齐与少样本学习** | 多几何空间编码、半径压缩、图少样本、对抗鲁棒性 | GraphShaper、H4G、GRACE、IMDGA、MoRA | Cora、PubMed、OGB‑Citations、MoleculeBench、TAG |
| **强化学习的可扩展训练与安全** | 动态稀疏训练、模块化优化、演化奖励、剪枝证据、异步后训练 | Module‑Specific Training (MST)、DeepSPI、演化奖励收敛分析、Pruning‑Certified Robustness、Laminar | Atari‑57、MuJoCo、D4RL、OpenAI Gym |
| **域泛化 / 多模态适配** | 多尺度最小充分表示、LoRA 路由、协变量感知适配 | MEASURE、HiLoRA、CoRA、MoRA、GRACE | SleepEDF‑20、MASS、SST‑2、化学反应预测、图少样本 |
| **联邦学习与公平/隐私** | 公平攻击、文本‑图多模态联邦、发布/订阅异步VFL、类增量联邦 | Fairness‑Constrained Attack、FedMMKT、PubSub‑VFL、FedGTEA、层次联邦 | FEMNIST、CIFAR‑10、MIMIC‑IV、农业产量数据 |
| **数据属性、影响力与主动学习** | 训练数据归因、在线数据估值、元‑AFA、预算约束存活学习 | Stagewise Data Attribution、Layer‑Aware Influence、Learning‑to‑Measure (L2M)、预算‑主动学习 | GPT‑2、语言模型、真实生存数据、Tabular 基准 |
| **大模型安全、可解释与推理** | 自检反射、概念对齐、对抗检测、混合思维、Jailbreak 抑制 | Self‑Verifying Reflection、CALM、KoALA、Hybrid Thinking、IMDGA | 整数乘法、Sudoku、LLM‑Jailbreak、图‑LLM |
| **理论与方法论突破** | 噪声标签元学习、平坦/尖锐最小、执行正则化、Omniprediction、Cautious Weight Decay、信息‑Koopman | Meta‑Reweighting理论、Flat‑Sharp再解释、Optimal Regularization、Sample‑Efficient Omniprediction、CWD | 合成/真实噪声数据集、ImageNet、回归基准 |

> **总体趋势**：*几何感知* 与 *多模态对齐* 成为图模型的显著突破；*低计算/低延迟* 仍是生成模型的核心驱动（Mamba、Chimera、Koopman‑Diffusion、NAG）；强化学习正从“更大更深”转向 **模块化稀疏、演化奖励与安全剪枝**；联邦学习关注 **公平/隐私的攻击面及系统层面的异步效率**；在 **可解释推理** 与 **元学习** 方面，**自验证/自校正的轻量框架**（Self‑Verifying Reflection、CALM）展现出与大模型同等的能力。

---

## Ⅱ 详细分主题报告  

### 1️⃣ 高效序列建模与生成模型  

| 编号 | 题目 | 核心贡献 | 方法要点 | 实验与结果 |
|------|------|----------|----------|------------|
| **[1]** | **Mamba Can Learn Low‑Dimensional Targets In‑Context via Test‑Time Feature Learning** | 首次对线性时间序列模型 **Mamba** 的 **in‑context learning（ICL）** 能力提供 **严格理论分析**，证明其在 **单指数模型**（单一特征向量 β）上能够通过 **测试时特征学习** 自动提取相关方向，样本复杂度优于线性 Transformer，且可匹配非线性 Transformer 的信息论极限。 | 通过 **梯度预训练 + 非线性 gating** 机制实现特征抽取；理论证明 **非线性 gating** 是关键驱动。 | 在单指数合成任务上展示 **样本复杂度** 与 **非线性 Transformer** 接近，且显著好于传统线性 Transformer（类似 kernel 方法）。 |
| **[8]** | **Chimera: State Space Models Beyond Sequences** | 把 **State‑Space Models（SSM）** 推广至 **任意图拓扑**，取消了对位置嵌入的依赖，提供统一的 **拓扑感知** 模型。 | 对 **DAG** 采用 **线性递归** 实现 **O(N)**；对一般图使用 **数学松弛** 达到 **Transformer 的二次复杂度**，无需手工设计的 bias（position、随机游走）。 | 在 **GLUE** 上比 BERT 提升 **0.7**，在 **ImageNet‑1k** 上比 ViT 提升 **2.6%**，在 **Long‑Range Graph Benchmark** 上超越所有基线。 |
| **[16]** | **Hierarchical Koopman Diffusion: Fast Generation with Interpretable Diffusion Trajectory** | 将 **Koopman Operator** 引入扩散模型，使得 **非线性扩散动力学在潜在空间线性化**，实现 **一步采样** 同时保留 **可解释的中间轨迹**。 | 多层次 **Koopman 子空间** 对不同空间分辨率进行分解，基于 **全局线性算子** 求闭式解；引入 **scale‑specific Koopman subspace** 捕获粗‑细特征。 | 在 **ImageNet** 上实现 **单步采样**，生成质量接近多步扩散；提供 **谱分析** 进行手动干预。 |
| **[38]** | **Mitigating the Noise Shift for Denoising Generative Models via Noise Awareness Guidance** | 发现 **diffusion** 采样期间 **噪声水平与预定义噪声表之间的错位（noise shift）** 普遍存在，导致 OOD 生成质量下降。 | 提出 **Noise Awareness Guidance (NAG)**，通过 **噪声条件/无条件两模型** (classifier‑free 变体) 在采样路径上显式校正噪声尺度；实现 **噪声‑条件 dropout** 训练。 | 在 **ImageNet** 生成、以及若干监督 fine‑tune 任务上显著提升 **FID** 与 **CLIP‑Score**，同时不增加采样成本。 |
| **[9]** | **nuGPR: GPU‑Accelerated Gaussian Process Regression with Iterative Algorithms and Low‑Rank Approximations** | 结合 **预条件共轭梯度**、**输入聚类得到块对角结构** 与 **低秩近似**，并使用 **数值梯度** 替代精确求导，显著降低 GPR 的 **时间与显存** 开销。 | CUDA 实现的全流程加速，训练时间最高 **2×** 加速，显存占用降低 **12×**。 | 在 **Synthetic** 与 **真实**（UCI、Kaggle）数据集上相较于现有 GPU‑GPR 实现获显著提升。 |

**趋势解读**  
- **线性‑时间序列模型**（Mamba）正从经验走向 **可解释理论**，凸显 **门控非线性** 的特征学习能力。  
- **状态空间模型** 正向 **图结构通用化** 跨模态扩展，提供 **“无位置嵌入”** 的统一感知。  
- **Koopman 与噪声感知** 让 **扩散采样** 既 **加速** 又 **可解释**，为实际部署（如 Edge）奠定理论与工程基础。  

---

### 2️⃣ 图神经网络的几何对齐与少样本学习  

| 编号 | 题目 | 核心贡献 | 方法要点 | 实验与结果 |
|------|------|----------|----------|------------|
| **[5]** | **GraphShaper: Geometry‑aware Alignment for Improving Transfer Learning in Text‑Attributed Graphs** | 纠正 **统一欧氏空间** 编码导致的 **结构边界退化**（>20% 准确率下降），通过 **多几何专家网络**（欧氏、超球面、双曲面）实现 **局部结构自适应对齐**。 | 每种几何空间对应 **专家网络**；基于 **结构特征** 动态计算 **fusion 权重**；对齐后再与 **LLM 文本嵌入** 进行对比学习。 | 在 **Citation**（Cora、PubMed）上提升 **9.47%**，在 **Social**（Reddit）上提升 **7.63%**（zero‑shot）。 |
| **[6]** | **H4G: Unlocking Faithful Inference for Zero‑Shot Graph Learning in Hyperbolic Space** | 揭示 **过度抽象**（large radius）导致 **细粒度局部模式** 丢失的问题；提出 **半径压缩**（learnable block‑diagonal scaling + Möbius 矩阵乘）实现 **faithful 多尺度表示**。 | 通过 **可学习的半径缩放** 将嵌入靠近原点，保持全局感受野同时恢复局部结构。 | 在 **异质图** 上提升 **12.8%**，在 **同质图** 上提升 **8.4%**，零样本任务显著改进。 |
| **[10]** | **Graph Few‑Shot Learning via Adaptive Spectrum Experts and Cross‑Set Distribution Calibration** (GRACE) | 针对 **图少样本**，首次结合 **自适应频谱专家**（局部谱滤波）与 **跨集分布校准**（support 与 query 分布不匹配）。 | 动态选取 **频谱专家** 对不同子结构进行增强；使用 **分布校准** 缓解 support‑query 差距。 | 在 **OGB‑‑FewShot** 系列基准上稳居 **SOTA**。 |
| **[17]** | **Unveiling the Vulnerability of Graph‑LLMs: An Interpretable Multi‑Dimensional Adversarial Attack on TAGs** (IMDGA) | 首个 **结构‑文本统一** 的 **可解释多维对抗攻击** 框架，针对 **结构扰动** 与 **文本扰动** 同时优化，展示 **TAG**（text‑attributed graph）模型在安全性上的薄弱环节。 | 三模块：① 结构扰动生成，② 文本扰动生成，③ 可解释性评估；攻击在 **对抗效果、隐蔽性、鲁棒性** 三方面均优于现有方法。 | 在 **Cora‑TAG、PubMed‑TAG** 等数据集上实现 **>90%** 成功率，且可视化解释突显关键节点/词。 |
| **[18]** | **MoRA: On‑the‑fly Molecule‑aware Low‑Rank Adaptation Framework for LLM‑based Multi‑Modal Molecular Assistant** | 为 **LLM + 分子图** 交叉任务提供 **实例级低秩适配**：每个分子产生唯一的 **LoRA 权重** 注入冻结 LLM，实现 **结构感知推理**，避免 **灾难性遗忘**。 | 通过 **分子图 encoder** 生成 **低秩适配向量**，动态注入 LLM 中间层。 | 在 **化学反应预测** 上提升 **14.1%**（Exact‑Match），在**量子属性** 预测误差下降 **22%**。 |
| **[30]** | **Enhanced Pre‑training of Graph Neural Networks for Million‑Scale Heterogeneous Graphs** | 设计 **结构感知 + 语义感知** 的自监督预训练任务，分别捕获 **异构结构属性** 与 **语义相邻**，并通过
