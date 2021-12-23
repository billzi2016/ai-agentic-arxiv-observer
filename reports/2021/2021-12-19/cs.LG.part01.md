# 2021-12-19 · cs.LG · Part 1/1

> 论文数：17 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑12‑19 cs.LG 研究动态报告**  
（共 17 篇论文，全部基于摘要撰写，未加入任何未出现的信息）

---

## 1. 当日热点方向概览

| 热点方向 | 涉及论文（序号） | 主要驱动因素 |
|----------|------------------|--------------|
| **生成模型与条件分布学习** | 1 | 通过 **Wasserstein 距离** 对条件分布进行无偏采样，提供非渐近误差界，兼顾高维数据的低维嵌入假设。 |
| **数据分布偏移与迁移学习** | 3、9、12 | 包括 **对抗验证**、**重要性加权的最新联合/动态估计** 与 **因果机制迁移**，针对实际业务（信用评分、结构化剪枝）中的分布漂移问题。 |
| **图神经网络与联邦学习** | 2、10 | 复合空间嵌入（RotatE / ComplEx）用于实体类型预测； **FedNI** 将 **GAN‑ driven 网络补全** 与 **联邦 GCN** 结合，实现跨机构医学预测。 |
| **时间序列预测与不确定性量化** | 5、13、15 | 从 **自监督去噪标签**、**Transformer + State‑Space**（SSDNet）到 **连续时间强化学习的探索‑利用平衡**，侧重可解释性与概率预测。 |
| **低位数量化与高效训练** | 17 | **Logarithmic Unbiased Quantization (LUQ)** 在前向+反向均实现 4‑bit 训练，保持 ResNet‑50 仅 0.32% 的精度损失。 |
| **结构化模型压缩与因果推断** | 12、16 | 通过 **最大熵扰动下的互信息** 进行 **结构化剪枝**，以及利用 **多模态代理**（用户画像、交互）估计在线评论多维因果效应。 |
| **高阶交互与动态网络** | 8、7 | **时间点过程 + 动态表示学习** 预测超边；**转移学习** 引入到 **Evidential C‑Means**（TECM）提升噪声/少样本聚类。 |
| **系统辨识与硬件热建模** | 4 | 多种 **系统辨识**（线性状态空间、NARX、RNN‑FIR）在异构 SoC（Odroid‑XU4）上验证，凸显轻量模型在硬件设计中的价值。 |
| **金融数据标签质量** | 5 | 将 **图像去噪自编码器** 迁移至金融时间序列，生成“去噪标签”，提升分类与二元交易策略表现。 |
| **其它** | 11、14 | **ML 工具链对分子通信信号建模**（Azure ML vs Python）与 **深度逆向设计** 在人工电磁材料（AEM）中的 benchmark 与方法比较。 |

---

## 2. 代表性工作细分

### 2.1 生成模型与条件分布  
**[1] Wasserstein Generative Learning of Conditional Distribution**  
- **核心贡献**：构建 **conditional generator**，通过最小化 **Wasserstein 距离** 在 **joint distribution** 层面匹配生成分布与真实条件分布。  
- **理论突破**：给出 **非渐近误差界**，并证明在数据分布位于低维流形时可缓解维度灾难。  
- **实验场景**：涵盖 **条件样本生成、非参数条件密度估计、预测不确定性量化、双响应数据、图像重建/生成**，展示方法的通用性。

### 2.2 知识图谱实体类型预测  
**[2] CORE: A Knowledge Graph Entity Type Prediction Method via Complex Space Regression and Embedding**  
- **方法要点**：分别在 **RotatE** 与 **ComplEx** 两个复数空间中嵌入 **实体** 与 **类型**，随后用 **复数回归模型** 将两空间关联。  
- **联合优化**：通过共同最小化嵌入损失与回归误差，实现端到端学习。  
- **实验结论**：在多个公开 KG 实体类型数据集上 **显著超越** 传统基准（如 ProjE、TransE 等），并提供对不同方法 **强弱点** 的系统性分析。

### 2.3 数据集漂移与信用评分  
**[3] Managing dataset shift by adversarial validation for credit scoring**  
- **问题定位**：信用评分中的 **时间序列漂移**（宏观经济、风控策略、借款人行为变化）导致模型离线评估与线上表现不符。  
- **技术方案**：利用 **对抗验证** 选取训练子集，使其分布最接近待预测数据；随后 **拼接** 与目标分布不匹配的样本，保持数据利用率。  
- **实验验证**：在 **Lending Club** 数据上与多种数据划分方式比较，证明 **显著提升** 预测鲁棒性并避免数据泄漏。

### 2.4 异构 SoC 热预测的系统辨识  
**[4] Evaluating System Identification Methods for Predicting Thermal Dissipation of Heterogeneous SoCs**  
- **三种模型**：① 线性 **state‑space + 多项式回归**；② **NARX** 神经网络；③ **RNN**（FIR 结构）。  
- **实验平台**：Odroid‑XU4（Exynos 5422），使用 **核心频率** 与 **利用率** 作为输入。  
- **结果**：在仅 1 h/6 h 训练数据下，**多项式回归** 的预测误差最小，显示传统线性模型在数据稀缺情形下的优势。

### 2.5 金融时间序列的标签去噪  
**[5] Denoised Labels for Financial Time‑Series Data via Self‑Supervised Learning**  
- **创新点**：把 **图像去噪自编码器** 思路迁移至 **金融序列**，将标签生成视为 **自监督前置任务**。  
- **实验**：将 **噪声标签** 与 **去噪标签** 同跑下游方向预测（价格涨跌），在小/大数据集上均提升 **分类准确率** 与 **二元交易收益**。  
- **意义**：提供一种 **系统化的金融标签清洗** 方法，为后续监督学习奠定更可靠的标注基础。

### 2.6 概念漂移下的流式分类  
**[6] Active Weighted Aging Ensemble for Drifted Data Stream Classification**  
- **框架**：**Chunk‑based** 结构 + **加权老化集成** + **预算受限的主动学习**，只标记对模型最有价值的样本。  
- **评估**：在真实与合成漂移数据流上均超过最新 **概念漂移检测/适应** 方法（如 ADWIN、Learn++.NSE），表现出 **更稳健的整体精度**。

### 2.7 转移学习驱动的 Evidential C‑Means  
**[7] TECM: Transfer Learning‑based Evidential C‑Means Clustering**  
- **核心思想**：把 **源域知识**（聚类中心、隶属度）通过 **转移学习** 融入目标域的 **ECM 目标函数**，实现 **跨域/跨任务聚类**。  
- **优化**：交替迭代求解约束优化问题，支持 **源/目标簇数相同或不同** 的情形。  
- **实验**：在合成与真实数据上对比 ECM、MTC、MTCL 等，显著提升 **聚类准确率** 与 **鲁棒性**。

### 2.8 动态高阶交互预测  
**[8] Dynamic Representation Learning with Temporal Point Processes for Higher‑Order Interaction Forecasting**  
- **问题**：传统图模型只能捕捉 **二元、静态** 交互；实际社交、蛋白质等系统常出现 **多元、时变** 超边。  
- **模型**：在 **神经时间点过程** 框架下，利用 **动态节点表示学习** 预测 **超边出现的类型与时间**。  
- **贡献**：首次将 **Temporal Point Process** 用于 **动态超图** 预测，提供 **时间查询**（下一交互何时）能力，设定基准。

### 2.9 重要性加权的迁移学习再思考  
**[9] Rethinking Importance Weighting for Transfer Learning**  
- **回顾**：阐述传统 **importance‑weighting**（训练损失乘以 $p_{test}/p_{train}$）的理论基础。  
- **最新进展**：系统综述 **Joint Importance‑Predictor** 与 **Dynamic Importance‑Predictor** 估计方法，并引入 **因果机制迁移**（把因果结构纳入权重学习）。  
- **展望**：指出在 **高维、时变** 环境中，单一静态权重已难以满足，需要 **联合/动态** 与 **因果** 视角的综合方案。

### 2.10 联邦图学习与网络填补  
**[10] FedNI: Federated Graph Learning with Network Inpainting for Population‑Based Disease Prediction**  
- **两阶段框架**：① 用 **GAN‑based missing node/edge predictor** 在每个机构本地完成 **网络补全**；② 在 **联邦平台** 上训练全局 **GCN 分类器**。  
- **实验**：在两个公开 **神经影像** 数据集上，FedNI 相比 **本地 GCN** 与传统 **FedAvg** 基线提升 **显著**（准确率提升 5%+），验证 **跨机构数据共享** 与 **缺失信息恢复** 的协同效应。

### 2.11 分子通信信号建模的 ML 工具对比  
**[11] Modelling of Received Signals in Molecular Communication Systems based machine learning: Comparison of azure machine learning and Python tools**  
- **任务**：预测 **分子通信** 系统在时刻 $t$ 的接收信号 **mAP**，输入包括 **接收器/发射器半径、距离、扩散系数**。  
- **模型**：在 **Azure ML** 平台试验 **Boosted Decision Tree、Bayesian Linear Regression、Neural Network、Decision Forest**，挑选表现最佳的模型。  
- **结论**：Azure ML 在 **自动化调参、可视化** 方面优势明显，且在同等硬件上 **比本地 Python 实现** 更快收敛，提供了 **云端+本地混合** 的建模思路。

### 2.12 因果视角的结构化剪枝  
**[12] On Causal Inference for Data‑free Structured Pruning**  
- **思路**：以 **最大熵扰动** 产生的噪声为实验对象，测量 **互信息** 在网络层之间的传播，得到每个通道/结构的 **因果重要性评分**。  
- **实现**：不依赖任何标注数据或微调，仅基于 **数据自由** 的统计量完成 **结构化裁剪**。  
- **实验**：在两组数据集（CIFAR‑10、ImageNet 子集）与多种网络规模上，剪枝后 **精度下降** 与已有 **Grad‑Cam、L1‑norm** 方法相当，展示了 **因果推断** 在模型压缩中的潜在价值。

### 2.13 时间序列的 Transformer + State‑Space  
**[13] SSDNet: State Space Decomposition Neural Network for Time Series Forecasting**  
- **架构**：将 **Transformer** 用于捕捉长程依赖，同时直接 **预测 State‑Space 模型参数**（趋势、季节性、噪声），省去 **Kalman 滤波**。  
- **优势**：提供 **概率预测** 与 **可解释的分解组件**（trend、seasonality），在 **5 大基准数据集** 上 **超越** 最新深度模型（N‑BEATS、Informer）与传统统计模型（ETS、Prophet）。  
- **速度**：因 Transformer 并行特性，训练/推断速度大幅提升。

### 2.14 人工电磁材料的逆向设计基准  
**[14] Inverse deep learning methods and benchmarks for artificial electromagnetic material design**  
- **综述**：系统归纳 **直接逆向网络**、**条件可逆网络**、**神经邻接（Neural Adjoint）**、**Mixture Density Network**、**Conditional VAE** 等在 **AEM** 设计中的表现。  
- ** benchmark**：提出 **Ill‑Posedness 指标**（基于仿真次数限制），帮助选择最合适的逆向方法。  
- **实验**：在 **不同难度** 的 AEM 任务上，**Neural Adjoint + Boundary loss** 在高度 ill‑posed 情形下最快收敛且解质量最佳；对简单任务 **直接 NN** 更具效率。

### 2.15 连续时间强化学习的探索‑利用  
**[15] Exploration‑exploitation trade‑off for continuous
