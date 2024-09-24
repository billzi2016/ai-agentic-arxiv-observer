# 2024-09-20 · cs.LG · Part 1/1

> 论文数：70 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑09‑20 cs.LG 每日研究动态报告  
（共 70 篇论文，全文基于摘要原文撰写，未进行任何推断或捏造）

---

## Ⅰ. 研究热点概览

| 热点方向 | 代表性论文（篇号） | 关键技术/概念 | 主要实验/数据 | 备注 |
|---|---|---|---|---|
| **联邦学习‑隐私保护** | ① CorBin‑FL、③0 Noise‑Robust ADMM‑FL、31 Global Outlier Detection FL、34 Flotta、44 DP²‑FedSAM、61 Data Distribution Shifts in Industrial FL | 参数级本地差分隐私 (PLDP)、安全多方计算、ADMM‑改进、双服务器架构、Sharpness‑Aware Minimization、分布变化检测 | MNIST、CIFAR‑10、真实工业基准、随机调度的 WLS 回归 | 隐私与通信效率的平衡仍是核心挑战 |
| **联邦学习‑标签/数据分布不均** | ② FedLMD、17 Mixup + Artificial Noise、5 Local SGDM/Adam、45 OATS（模型压缩） | 标签掩码蒸馏、Mixup + 未训练 StyleGAN 生成噪声、局部更新的自适应优化、稀疏‑低秩分解 | MNIST、CIFAR‑10、ImageNet‑规模模型压缩实验 | 侧重提升异构/非 i.i.d. 环境下的模型效能 |
| **大模型 / 多模态基础模型** | 12 ChemDFM‑X、40 Prithvi WxC、25 SLaVA‑CXR、35 Towards Long‑Context Time Series FMs、45 OATS、70 ControlMath | 跨模态对话、气象/气候、医学影像‑语言、长上下文时间序列、二进制扩散、可控数学题生成 | 化学多模态任务、MERRA‑2 气象数据、胸片报告、MOMENT 与压缩记忆、Tabular 数据、190k 数学题 | 向“通用 AI”迈进的同时注重数据效率与可解释性 |
| **时序预测 & 互联网流量** | 9 ConvLSTMTransNet、10 Transfer‑Learning + Wavelet Aug., 19 INF‑GNN、35 Long‑Context TSFMs | CNN + LSTM + Transformer、Seq2Seq + Attention、信息子图、记忆缓冲、压缩记忆 | 真实运营商流量、Juniper 大规模流量、动态数据漂移场景 | 多模态/多尺度时空建模方法正快速迭代 |
| **硬件/高层次综合（HLS）** | 3 compareXplore | 对比学习 + 节点差异注意力、二阶段 DSE | 设计空间探索、HLS 基准 | 将 ML 与硬件编译交叉融合，重点解决 pragma 之间的非线性耦合 |
| **物理信息学习（PINN 等）** | 11 ASPINN、18 Energy‑Minimization‑STRONG‑DISCONTINUITY、43 Schwarz‑type PECANN、20 DeepONet 随机采样、62 Physics‑Informed Variational State‑Space GP | 渐近分解、能量最小化、域分解、随机采样 Trunk 网络、变分 GP | 边界层问题、弹塑性应变定位、Poisson/Helmholtz、三大基准 | 追求更高精度、可解释性与可拓展性的统一框架 |
| **可解释性 / 稳健性** | 6 Hidden Activations are Not Enough、37 Partition‑based Randomized Smoothing、16 Uncertainty vs Adversarial Attacks、39 Neurosymbolic Conformal Classification、33 Deterministic vs Stochastic Dynamical Classifiers | 量子表示理论、像素分区平滑、SHAP/LIME、形式化证明、噪声‑辅助分类 | MNIST/FashionMNIST、标准 CV 任务、合成对抗攻击 | 兼顾理论证据与实证，向“可验证 AI”迈进 |
| **推荐系统审计 & 资源分配** | 7 RPAF、14 Causal Auditing Framework、66 Causal Feature Selection for CMAB、57 Segment Discovery (Uplift) | 强化学习预测‑分配、因果可达性指标、异质处理效应特征筛选、约束优化提升用户价值 | 大规模推荐、实时缓存、广告投放实验 | 从因果视角审计、提高用户 agency 与系统公平性 |
| **图神经网络在生命科学** | 32 Higher‑Order Message Passing for Glycans、48 GATv2 for GRNs | 高阶复合体、注意力机制、图注意网络 | GlycanML 基准、基因表达与布尔模型 | 通过更丰富的图结构捕获复杂生物序列 |
| **对抗与后门安全** | 60 Persistent Backdoor Attacks in Continual Learning、61 Data Distribution Shifts as Privacy Issue、24 Ring‑Based Distributed BN Learning（安全性） | 持久型后门、分布漂移探测、分布式结构学习 | 多任务 Continual Learning、工业联邦学习、400‑1000 变量 BN | 与隐私保护交叉的安全威胁进行系统性评估 |
| **其他创新方法** | 13 ReGNN (回归引导 NN)、22 OMG‑RL (医疗剂量 IRL)、23 DNA Fragmentation Prediction、28 Credit Card Fraud DL、49 DiffFluid (Diffusion‑Flow)、65 Intuitive Physics Priors for Games、58 Gated Perceptron、69 Learning Recourse Costs from Pairwise Comparisons | 结合回归与 NN、离线逆强化学习、图像‑无染色 DNA 区分、自动编码器‑异常检测、普通 Diffusion + Transformer、对象‑基表示+物理先验、乘积特征感知感知感知、Bradley‑Terry 成本学习 | 真实金融、医疗、海量化学/物理仿真、游戏环境、实验室行为数据 | 展示了跨领域的算法迁移潜力 |

---

## Ⅱ. 代表性工作深度解读

### 1. 联邦学习‑隐私保护（①、③0、31、34、44、61）

| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|---|---|---|---|
| **CorBin‑FL** (①) | 首次使用**相关二元随机量化**实现**参数级本地差分隐私 (PLDP)**，并推出 **AugCorBin‑FL** 兼顾用户级、样本级中心 DP。 | ① 使用安全多方计算（MPC）实现量化关联；② 给出 PLDP 与均方误差（MSE）之间的渐近最优 trade‑off 证明。 | 在 **MNIST、CIFAR‑10** 上对比 Gaussian/Laplacian DP‑FL，模型精度领先。 |
| **Noise‑Robust ADMM‑FL** (③0) | 在 **通信噪声** 场景下，改进 ADMM：去除对偶变量、仅使用单次噪声全局更新，从而提升 **噪声鲁棒性** 与 **通信效率**。 | ① 随机调度的 WLS 回归示例；② 证明均值与均方收敛。 | 仿真验证噪声环境下的收敛速度与精度提升。 |
| **Global Outlier Detection FL** (31) | 引入 **双服务器 + 掩码** 机制，使跨‑silo 场景下可安全执行 **Isolation Forest** 检测全局异常。 | ① 数据掩码 + 随机置换保证 **隐私**；② 兼容 Isolation Forest 与其扩展版。 | 与中心化 Isolation Forest 对比，检测效果相当。 |
| **Flotta** (34) | 类 Spark 的 **安全、可扩展的联邦学习框架**，支持 **仅内部机器** 运行，面向生物医学等高安全需求。 | ① Python 包实现，灵活的算子调度；② 参考 Spark 的 RDD 抽象，兼容多种后端。 | 通过实际生物医学实验展示安全性与易用性。 |
| **DP²‑FedSAM** (44) | 将 **Sharpness‑Aware Minimization (SAM)** 与 **个性化部分模型共享** 融合到 **差分隐私联邦学习** 中，显著提升 **隐私‑效用 trade‑off**。 | ① 通过降低噪声剪切对模型的冲击；② 提供严密的隐私与收敛理论。 | 在 **MNIST、CIFAR‑10** 等基准上对比传统 DP‑FL，准确率提升明显。 |
| **Data Distribution Shifts in Industrial FL** (61) | 站在 **隐私攻击视角**，展示工业 FL 中 **分布漂移** 能被竞争对手通过模型内部状态检测出来，导致 **商业机密泄露**。 | ① 利用已有的 **模型内部度量**（梯度、激活分布等）追踪漂移；② 实证证明即使是细微漂移也可被检测。 | 基准数据集上模拟竞争者攻击，提前捕获漂移数轮。 |

**趋势**：隐私保障不再只关注噪声注入，而是结合 **安全多方计算、模型结构改造（如 SAM、ADMM）以及梯度/激活监控**，形成多层防御体系。未来可能出现 **统一的隐私‑鲁棒性‑可审计框架**。

---

### 2. 联邦学习‑标签/数据分布不均（②、17、5、45）

| 论文 | 关键贡献 | 方法细节 | 实验 |
|---|---|---|---|
| **FedLMD** (②) | 通过 **标签掩码蒸馏** 解决 **标签分布倾斜**：对多数类进行掩码，让全局模型聚焦少数类知识；提出轻量版 **FedLMD‑Tf**（无需教师模型）。 | ① 将标签划分为 **majority/minority**；② 蒸馏阶段仅保留少数类预测；③ 计算成本低。 | 在多种非 i.i.d. 设置下实现 **SOTA** 表现；代码已开源。 |
| **Mixup + Artificial Noise** (17) | 利用 **Mixup** 与 **未训练 StyleGAN 生成的自然噪声**（模拟自然场景功率谱）对 **标签不平衡** 进行 **数据增强**。 | ① 同时混合真实与伪图像；② 使用 DP‑Instahide 降低图像可解码性。 | 在 **CIFAR‑10、MNIST** 上少量增强即可显著提升非 i.i.d. 联邦训练。 |
| **Local SGDM / Local Adam** (5) | 首次理论证明 **局部更新的自适应优化器**（带动量的 Local SGDM、Local Adam）在 **凸/弱凸** 环境下可 **超越** 同步小批量基线。 | ① 新的 **局部迭代收缩** 技术；② 采用 **广义光滑** 假设与梯度裁剪。 | 通过合成与真实任务展示收敛优势。 |
| **OATS** (45) | 提出 **稀疏 + 低秩** 分解的 **后置剪枝** 方法，对 **大语言模型**（Llama‑3、Phi‑3）实现 **≥60% 参数削减**，且 **不需要再训练**。 | ① 利用 **输入嵌入的二阶矩** 进行分解；② 兼顾 CPU 加速（+1.37×）。 | 在 **LLM** 与 **Vision Transformer** 上均创下 SOTA 压缩‑性能平衡。 |

**趋势**：从 **单一数据平衡手段**（如 SMOTE）向 **模型结构与学习策略共同演进**（蒸馏、局部自适应、后置稀疏化）转变。尤其是 **轻量化、无教师的蒸馏方案**，在资源受限端（如移动端）具有广阔前景。

---

### 3. 大模型与多模态基础模型（12、40、25、35、45、70）

| 论文 | 应用/任务 | 创新点 | 数据/实验 |
|---|---|---|---|
| **ChemDFM‑X** (12) | 化学跨模态对话、任务指令微调 | ① **跨模态对话基础模型**；② **近似计算 + 任务模型** 自动生成 7.6M 多模态指令数据；③ 引入 **Chebyshev‑KAN** 替代 MLP。 | 在 **化学属性、反应预测等** 多任务上实现 **跨模态、跨任务** 的统一表现。 |
| **Prithvi WxC** (40) | 气象/气候多任务（预测、下采样、重力波参数化、极端事件） | ① 2.3B 参数 **Encoder‑Decoder**；② **混合掩码‑预测目标**；③ 支持 **超大 token 长度**（区域/全球） | 采用 **MERRA‑2** 160 变量数据；在四大下游任务上均表现出 **SOTA**。 |
| **SLaVA‑CXR** (25) | 胸片报告自动化（小模型） | ① **Re³Training**（Recognition‑Reasoning‑Reporting）模拟放射科医生学习流程；② **RADEX** 生成合规、隐私友好的训练语料。 | 基于 **2.7B** 骨干，在 **推理速度 6 倍**、准确性超大模型。 |
| **Towards Long‑Context TSFMs** (35) | 长时序、多变量时间序列 **Foundation Model** | ① 系统性对比 **上下文扩展技术**（语言模型与时序模型的混合）；② **压缩记忆机制** 让 **Encoder‑only** 模型捕获强 intra‑variate 依赖。 | 将 **MOMENT** 系列模型注入多变量上下文后，在多领域基准上提升显著。 |
| **OATS** (45) | 大
