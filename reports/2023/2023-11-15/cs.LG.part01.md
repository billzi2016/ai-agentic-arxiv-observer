# 2023-11-15 · cs.LG · Part 1/1

> 论文数：48 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑11‑15 cs.LG 日度研究动态报告**  
（共 48 篇论文，按研究主题归类，力求完整、细致、面向非专业读者）

---

## 一、热点方向概览

| 方向 | 涉及篇数 | 关键问题 |
|------|----------|----------|
| **隐私保护与联邦学习** | 1, 5, 8, 35, 47 | 如何在不泄露原始数据的情况下完成高效训练、推理及模型压缩。 |
| **模型效率 / 加速 / 压缩** | 11, 15, 36, 38, 44, 45 | 通过算法、硬件或数值技巧降低计算、存储、功耗，保持或提升精度。 |
| **自监督、表征学习与数据增强** | 10, 12, 14, 30, 33, 43 | 设计更强的特征空间，利用结构化增强或跨模态信息提升下游任务。 |
| **图/时空–点过程模型** | 2, 25, 34 | 捕获交通、医学或生物网络的空间结构与时间演化。 |
| **可解释性、归因与公平** | 3, 13, 23, 29, 46, 18 | 为模型决策提供透明、可追溯的解释，或在训练阶段识别困难样本。 |
| **强化学习（RL）理论与鲁棒性** | 16, 17, 20, 21, 22, 31 | 解决策略优化的局部极值、离线分布漂移、对抗攻击及自动课程生成。 |
| **统计学习、Ising 与图模型** | 9, 32, 38 | 对非凸目标函数或高维离散模型（Ising、Spin Glass）提供可证明的学习方法。 |
| **医疗健康与多模态生物医学** | 6, 14, 19, 27, 30, 34, 25, 39, 41 | 利用 NLP、时间序列、图网络等手段提升诊断、风险评估和药物反应预测。 |
| **公平分配、数据选择与核心集** | 4, 24, 11, 36 | 在保证模型性能前提下，最小化训练数据规模或实现公平资源分配。 |
| **新颖算法框架与工具** | 15, 33, 40, 48 | 端到端的加速堆栈、自动上下文生成、合成少数类数据、扩散式高保真模拟等。 |

---

## 二、代表性工作与核心贡献（按主题展开）

### 1. 隐私保护、同态加密（HE）与联邦学习
| 编号 | 题目 | 核心创新 | 场景/实验 |
|------|------|----------|-----------|
| **1** | **Converting Transformers to Polynomial Form for Secure Inference Over Homomorphic Encryption** | 首次将 **Transformer** 转化为多项式形式，使其可在 **Homomorphic Encryption** 上安全推理；提出专为 HE 设计的 transformer 架构与操作符多项式化方法；系统性消融证明各组件贡献。 | 在 **WikiText‑103**（语言模型）以及 **CIFAR‑100 / Tiny‑ImageNet**（图像分类）上实现与传统模型相近的性能，展示 HE 在大模型上的可行性。 |
| **5** | **Federated Learning for Sparse Principal Component Analysis** | 将 **Sparse PCA** 纳入 **Federated Learning** 框架，采用 **ADMM** 求解共识优化；加入平滑函数并使用最小二乘近似实现解析解，显著提升计算效率。 | 在合成数据和公开数据集（IID 与 non‑IID）上验证，表明在保持稀疏性的同时实现分布式训练。 |
| **8** | **Scalable Federated Learning for Clients with Different Input Image Sizes and Numbers of Output Categories** | 提出 **ScalableFL**：根据每个客户端的 **输入图像尺寸** 与 **类别数** 动态调节局部模型的 **深度/宽度**；给出新的 **泛化误差上界** 解释其有效性。 | 在异构客户端设置下（图像分类、目标检测）实验，显著提升精度并降低通信/计算负担。 |
| **35** | **FedCode: Communication-Efficient Federated Learning via Transferring Codebooks** | 客户端仅传输 **Codebook（聚类中心）**，周期性同步完整权重，极大压缩上行/下行流量（≈12×）。 | 在 **ResNet‑20** 与 **MobileNet** 上的多数据集实验显示，仅 1.3%（IID）~2.0%（non‑IID）精度下降。 |
| **47** | **Exploring the Privacy‑Energy Consumption Tradeoff for Split Federated Learning** | 系统性分析 **Split Federated Learning（SFL）** 中 **cut‑layer** 对 **能源消耗** 与 **隐私泄漏风险** 的双向影响；提出基于能耗预算的层级选择策略。 | 通过案例演示在保持隐私的前提下最小化客户端能耗，指出未来需在隐私‑能耗两端共同优化。 |

#### 关联与趋势
- **多项式化 + HE** 为大模型（Transformer）开启了安全推理的新路径；随后 **联邦学习** 方向通过 **稀疏化、可伸缩结构、代码本** 等手段进一步降低通信与计算开销。  
- **SFL** 的能耗‑隐私权衡提示，硬件层面的能耗约束正在成为隐私学习的新瓶颈，后续可能出现 **能耗感知的隐私协议**。

---

### 2. 模型效率、加速与压缩
| 编号 | 题目 | 创新点 | 实验/评估 |
|------|------|--------|----------|
| **11** | **Frequency Domain-based Dataset Distillation** (FreD) | 采用 **频域变换** 对每个合成样本进行参数化，仅优化解释方差最高的频率子集；极大降低合成样本的预算。 | 在多基准数据集上与现有空间域蒸馏方法对比，显示在相同预算下信息保留更佳，且易与其他蒸馏技术叠加。 |
| **15** | **DLAS: An Exploration and Assessment of the Deep Learning Acceleration Stack** | 建立 **Deep Learning Acceleration Stack** 跨层分析框架；系统性评估 **模型压缩、稀疏/密集算子、编译调度** 在 7 种网络、4 种硬件上的相互作用。 | 13 条关键观察（如压缩收益高度硬件相关、编译器自动调参可颠覆最优算法选择）为 **co‑design** 提供实证依据。 |
| **36** | **Linear time Evidence Accumulation Clustering with KMeans** | 将 **Evidence Accumulation Clustering** 的二次矩阵成本降至 **线性**；证明 **k‑means** 本质上最大化密度指标。 | 在多基准数据集上证明 NMI 与最先进方法相当，且计算时间显著降低。 |
| **38** | **Improved Sparse Ising Optimization** | 针对 **Gset** 大规模稀疏 Ising 基准（最高 20k 变量），提出新的启发式算法；在多数实例上实现 2–4 数量级加速，并在两例上刷新最佳解。 | 与 **Toshiba Simulated Bifurcation Machine**、**Breakout Local Search** 等对比，展示在 **组合优化** 场景的突破。 |
| **44** | **Alternatives to the Scaled Dot Product for Attention in the Transformer** | 提出除 **√d** 缩放外的 **Σ|k|** 缩放方案；通过模拟实验展示在避免 **softmax** 饱和导致的梯度消失方面更稳健。 | 主要是理论/仿真分析，为后续 **Transformer** 变体提供新思路。 |
| **45** | **Striped Attention: Faster Ring Attention for Causal Transformers** | 解决 **Ring Attention** 在 **因果** 场景下的工作负载不均衡：将 token 划分为 **条纹（striped）** 分布，使每块设备负载均匀。 | 在 **A100** 与 **TPUv4** 上实现 **1.45×–1.65×** 吞吐提升（序列长度 256k–786k），公开代码。 |

#### 关联与趋势
- **频域蒸馏**、**线性证据聚合**等方法显示 **数据/模型压缩** 正从 **空间** 向 **频域、统计特性** 迁移。  
- **DLAS** 交叉验证了 **硬件‑算法‑编译** 的强耦合关系；**Striped Attention** 与 **Attention 替代缩放** 共同说明 **Transformer** 仍在 **算子层面** 深耕底层优化。  

---

### 3. 自监督、表征学习与数据增强
| 编号 | 题目 | 关键技术 | 适用任务 |
|------|------|----------|----------|
| **10** | **Self‑Supervised Disentanglement by Leveraging Structure in Data Augmentations** | 构建 **多个 style 嵌入空间**，每个空间对除一种 augment 外全部保持不变；最大化 **联合熵**；从 **因果潜变量模型** 视角证明 **content + style** 可辨识。 | 在合成与真实数据上提升对 **style** 信息的保留，适用于跨任务迁移。 |
| **12** | **Data Augmentations in Deep Weight Spaces** | 系统化 **权重空间** 的数据增强（包括 **Mixup‑style**），缓解 **权重空间学习** 的数据匮乏问题。 | 对 **网络编辑、剪枝、量化** 等需要在权重层面进行学习的场景有直接帮助。 |
| **14** | **On the Importance of Step‑wise Embeddings for Heterogeneous Clinical Time‑Series** | 将 **表格时间序列模型**（如 TabNet、FT‑Transformer）用于 **ICU** 数据；重点评估 **step‑wise embedding** 与 **特征分组** 对预测的提升。 | 在 **MIMIC‑III** 与 **HiRID** 上对多任务（死亡、AKI 等）表现均优于传统树模型。 |
| **30** | **Approaching adverse event detection utilizing transformers on clinical time‑series** | 使用 **STraTS** 自监督 Transformer 对 **ICU** 监测信号进行 latent 表征；随后聚类发现潜在患者表型。 | 初步结果表明可对 **异常临床轨迹** 进行检测，后续需加入人口统计信息提升可解释性。 |
| **33** | **Auto‑ICL: In‑Context Learning without Human Supervision** | 自动生成 **few‑shot 示例 + 指令**，让大型语言模型自行构造**上下文**；在多个基准上超越手工 few‑shot、CoT 等。 | 对 **LLM** 在缺少标注的任务上提供更省力的部署方案。 |
| **43** | **Banach‑Tarski Embeddings and Transformers** | 提出 **Banach‑Tarski** 方式嵌入递归结构到高维向量，可在 **Transformer** 中直接解码、在嵌入空间完成计算。 | 为 **结构化数据（如 parse tree）** 在 Transformer 中的原生操作提供理论基础。 |

#### 关联与趋势
- **结构化数据增强**（style‑wise、权重空间、步骤嵌入）正逐步突破 **“仅在输入空间”** 的局限，帮助模型在 **稀缺/高维** 场景下保持泛化。  
- **Auto‑ICL** 与 **Banach‑Tarski** 等工作暗示 **自生成上下文** 与 **嵌入层面的算子** 将是下一代 **大模型自适应** 的关键。

---

### 4. 图/时空–点过程与跨模态模型
| 编号 | 题目 | 方法亮点 | 实验数据 |
|------|------|----------|----------|
| **2** | **Spatio‑Temporal Graph Neural Point Process for Traffic Congestion Event Prediction** | 采用 **图神经网络 + 神经点过程**；在 **spatio‑temporal 图学习模块** 中捕获长程依赖；引入 **周期门控** 改进强度函数；同时预测 **拥堵发生时间 & 持续时长**。 | 在两个真实交通数据集上显著超越 SOTA。 |
| **25** | **HEALNet: Multimodal Fusion for Heterogeneous Biomedical Data** | **Hybrid Early‑fusion Attention Learning**：保持模态结构、共享跨模态注意力、支持缺失模态；用于 **TCGA** 上的 **Whole‑Slide Image + Multi‑omic** 生存预测。 | 在四种癌症数据上取得 SOTA，且对缺失模态鲁棒。 |
| **
