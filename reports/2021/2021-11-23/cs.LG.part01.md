# 2021-11-23 · cs.LG · Part 1/1

> 论文数：50 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2021‑11‑23 cs.LG 每日研究动态报告  
**共 50 篇论文（第 1 部分）**  

> 本报告遵循 **“不捏造、不推断，只写摘要中出现的信息”** 的原则，保留所有专有名词、模型、数据集的英文原名。为帮助非专业读者理解，文中对核心概念作了通俗解释，并在每个方向下尽量覆盖所有论文的贡献、方法特点、实验场景与主要结果。

---

### Ⅰ. 本日热点研究方向概览  

| 方向 | 涉及论文（序号） | 主要关注点 |
|------|-------------------|------------|
| **1. 可解释且高效的无损压缩** | 1 | 通过 **Probabilistic Circuits (PCs)** 实现对任意特征子集的快速边际化，从而支持 **O(log D·|p|)** 复杂度的算术编码。 |
| **2. 图神经网络（GNN）体系的深化与扩展** | 2、16、31、50、7、8 | ‑ **NGNN**（在每层 GNN 中插入前馈网络）提升深度而不产生过平滑；<br>‑ **SPEN** 通过在子图上做置换等变操作提升表达力与内存效率；<br>‑ **Feature‑Propagation** 用 Dirichlet 能量实现在极端缺失特征情况下的快速标签传播；<br>‑ **Node‑level DP‑GNN** 为图节点提供差分隐私保障；<br>‑ **Link‑Analysis + Embeddings** 评估结构‑only 方法在本体异常检测中的可行性。 |
| **3. 噪声标签、半监督与对比学习的融合** | 3、25 | ‑ **CoDiM**（Contrastive DivideMix）在多种噪声情形下实现 SOTA；<br>‑ **MetaQNL** 用 **MetaInduce** 自动学习 **MetaQNL** 规则，实现自然语言与形式逻辑的统一推理。 |
| **4. 物理‑感知神经网络与科学计算** | 5、9、14、15、24 | ‑ 将 **浅水方程 (SWEs)** 与 **VAE/ROM** 结合实现河床逆推与快速流速预测；<br>‑ **FINN**（Finite‑volume INN）把 PDE 的各项（对流、扩散、反应）模块化为可学习子网，显著提升外推能力；<br>‑ **Variance‑Reduction via Multi‑Momentum** 将数据聚类结构用于深度学习优化，加速收敛；<br>‑ **Adversarial ML** 探讨对抗样本在假新闻与社交机器人检测中的防御价值。 |
| **5. 强化学习 / 模仿学习的样本效率提升** | 8、10、12、26、27、38 | ‑ **MRFIL** 用训练好的 **Ensemble 动态模型** 直接作为奖励函数，减少环境交互次数；<br>‑ **Q‑learning 研究** 揭示数据分布（熵、覆盖度、质量）对离线学习的决定性影响；<br>‑ **TD(λ)‑Schedule** 让 λ 随时间步变化，实现更灵活的多步回报加权；<br>‑ **AdaGoal** 通过不确定性驱动的目标选择实现 **近似最优** 多目标探索；<br>‑ **Pairwise OGD 改进** 只配对相邻实例，大幅降低存储与计算；<br>‑ **安全约束的 Best‑Arm Identification** 给出线性与单调模型下的上/下界与安全学习算法。 |
| **6. 模型训练、初始化与鲁棒性的理论与算法创新** | 11、13、22、35、42 | ‑ **不匹配模型下的不确定性估计** 说明误判贝叶斯不确定性的风险；<br>‑ **超边缘装置上的心律检测** 通过极致特征工程把内存占用降低 10⁵ 倍；<br>‑ **HERO** 最小化 **Hessian** 特征实现兼顾泛化与量化鲁棒性；<br>‑ **Partial Jacobians** 为深层网络提供快速、低成本的 **Critical 初始化** 检测；<br>‑ **ICGN**（Input Convex Gradient Network）直接学习凸函数梯度，比传统 **ICNN** 更具表现力。 |
| **7. 领域无关的自监督 / 聚类 / 迁移学习** | 30、40、41、45、48、49 | ‑ **DABS** 建立七大跨域基准，推动 **Domain‑Agnostic SSL** 研究；<br>‑ **Self‑Distillation 聚类** 通过暗知识提升无增强聚类效果；<br>‑ **GAN‑RFMap** 用生成对抗网络在空间上补全射频测量；<br>‑ **机器人 + BO**（Clio + Dragonfly）实现电解质快速优化；<br>‑ **光子 PIC** 中 **Physics‑vs‑NN** 模型对比，证明数据驱动在热串扰情形下更优。 |
| **8. 联邦学习、模型撤回与隐私** | 29、37、50 | ‑ **Forget‑SVGD** 通过局部 **SVGD** 更新实现联邦环境下的“忘记”功能；<br>‑ **联邦 + 中心数据混合** 缓解分布漂移；<br>‑ **Node‑level DP‑GNN** 为图节点提供差分隐私。 |
| **9. 综合性综述与方法论回顾** | 20、36、44、34 | ‑ **Continual Learning** 从 **Stability‑vs‑Plasticity** 角度系统梳理；<br>‑ **Meta‑Learning + Transfer + Multi‑Task** 融合的全景式评述；<br>‑ **多目标 HPO** 调研 2014‑2020 年的算法与评价指标；<br>‑ **特征选择 Filter 方法** 超过 58 种在 R 环境中的基准比较。 |

> **总体趋势**：  
> 1. **把物理先验嵌入深度模型**（PC、FINN、VAE‑ROM）已从实验验证走向实际工业应用。  
> 2. **图模型的可扩展性和隐私安全** 成为热点——从更深的 GNN（NGNN、SPEN）到缺失特征的快速传播，再到差分隐私与联邦撤回。  
> 3. **对比学习、半监督与噪声标签的统一框架**（CoDiM）表明跨领域技术的融合正在加速。  
> 4. **训练效率与鲁棒性的新工具**（HERO、Multi‑Momentum VR、Partial Jacobians）正在推动大模型在边缘设备上的落地。  
> 5. **“通用”自监督基准**（DABS）以及 **无增强聚类** 正在推动机器学习从“领域专属”向“领域无关”转型。  

---

### Ⅱ. 代表性工作详细拆解  

#### 1️⃣  **Lossless Compression with Probabilistic Circuits**  
- **创新点**：把 **Probabilistic Circuits (PCs)** 作为可 **边际化** 的生成模型，支持在 **O(log D·|p|)** 时间内完成算术编码/解码，远快于传统 **VAE**‑based 或 **bits‑back** 方法。  
- **实验**：在 **MNIST** 以及自然图像上实现与最新神经压缩相近的比特率，但 **5‑40 倍** 速度提升。  
- **意义**：展示“非标准学习结构”在数据压缩领域的潜在影响，打开了深度模型在 **无损压缩** 场景的可能性。  

#### 2️⃣  **Network In Graph Neural Network (NGNN)**  
- **核心思路**：在每层 **GNN**（如 **GraphSage**）内部插入 **非线性前馈层**，实现模型“深度”提升而不扩大隐藏维或层数，避免过拟合和过平滑。  
- **表现**：<br>• **ogbn‑products** 节点分类提升 **1.6 %**；<br>• **SEAL** 在 **ogbl‑ppa** 上 **hits@100** 提升 **7.08 %**；<br>• **GraphSage+Edge‑Attr** 在 **ogbl‑ppi** 上 **hits@20** 提升 **6.22 %**；并在 OGB 链接预测榜单占据 **两项第一**。  
- **稳健性**：对节点特征或结构扰动保持稳定，证明方法具备较强的 **鲁棒性**。  

#### 3️⃣  **CoDiM: Contrastive DivideMix**（CSSL → CoDiM）  
- **目标**：同时利用 **对比学习**、**半监督学习** 与 **噪声标签学习** 的优势。  
- **技术**：在 **DivideMix** 的基础上加入 **Contrastive Semi‑Supervised Learning (CSSL)**，形成 **Contrastive DivideMix**。  
- **结果**：在多个噪声标签基准上取得 **state‑of‑the‑art** 提升，展示了三类学习范式的协同效应。  

#### 4️⃣  **Multi‑task manifold learning for small sample size datasets**  
- **问题**：每个任务只有极少样本，导致传统流形学习难以泛化。  
- **方法**：两种信息转移——**实例转移**（相似任务数据合并）和 **模型转移**（流形模型取平均），在 **纤维束（fiber bundle）** 框架下统一。  
- **实验**：在人工数据和人脸图像上均成功恢复流形，即使样本数极少。  

#### 5️⃣  **Deep learning‑based fast solver of the shallow water equations**  
- **两阶段流程**：<br>① 用 **Principal Component Geostatistical Approach (PCGA)** 从流速推断 **bathymetry** 的后验分布；<br>② 用 **ML**（ **PCA‑DNN**, **Supervised Encoder (SE)**, **Supervised Variational Encoder (SVE)**）构建快速 **SWEs** 求解器。  
- **优势**：在 **Savannah River** 案例中实现 **orders‑of‑magnitude** 的计算加速，且能够随后续直接测量的 bathymetry 增量更新。  

#### 6️⃣  **A Contextual Latent Space Model (CLSM) for Music Subsequence Modulation**  
- **任务**：在交互式创作中，用户希望对 **子序列**（如乐句）进行方向性编辑（插值、变体）。  
- **模型**：**Context‑informed prior & decoder** + **Context‑position‑informed encoder** 形成 **CLSM**。  
- **实验**：在单声部符号音乐数据集上，插值平滑度优于基线，生成质量也更高。  

#### 7️⃣  **Link Analysis meets Ontologies**  
- **研究**：系统评估 **结构‑only** 链路分析方法（13 种）在 **8** 大本体（Gene Ontology、Food Ontology 等）上的异常检测与潜在新关系发现能力。  
- **发现**：对部分本体，可仅凭结构实现可扩展的异常检测；结合 **符号节点嵌入** 可提供可解释的预测。  

#### 8️⃣  **Sample Efficient Imitation Learning via Reward Function Trained in Advance (MRFIL)**  
- **关键**：利用 **ensemble dynamics model** 作为提前训练好的奖励函数，对专家轨迹进行长期匹配奖励。  
- **理论**：给出新目标函数的收敛保证。  
- **实验**：在多任务控制环境中显著降低交互次数，仍保持与最新 **IL** 方法相当的性能。  

#### 9️⃣  **Variational Encoder Geostatistical Analysis (VEGAS) for Riverine Bathymetry**  
- **模型**：在 **Shallow Water Equations** 前向模型上构建 **VAE**‑基的 **ROM**，在低维潜在空间进行 **贝叶斯逆推**。  
- **优势**：训练一次后，逆推速度比 **PCA**, **PCGA** 等传统方法快 **数个数量级**，且在 **Savannah River** 上即使测量稀疏也能保持准确。  

#### 🔟  **The Impact of Data Distribution on Q‑learning with Function Approximation**  
- **贡献**：提出 **四状态 MDP** 用于剖析 **离线 Q‑learning** 中数据分布对学习的影响。  
- **结论**：高熵分布有助离线学习；**覆盖率** 与 **接近最优策略的质量** 共同决定学习效果。  

#### 1️⃣1️⃣  **Uncertainty estimation under model misspecification in neural network regression**  
- **发现**：在 **模型不匹配**（假设的概率分布与真实不符）时，贝叶斯方法对 **aleatoric** 不确定性估计失真，对 **epistemic** 不确定性产生误导。  

#### 1️⃣2️⃣  **Schedule Based Temporal Difference Algorithms**  
- **新概念**：**λ‑schedule** 让 **TD(λ)** 中的 λ 随时间步变化，用户可自行指定 **不同 n‑step 回报的权重**。  
- **算法**：提出 **TD(λ)‑schedule**, **GTD(λ)‑schedule**, **TDC(λ)‑schedule**，并在 **马尔科夫噪声** 框架下证明 **几乎必然收敛**。  

#### 1️⃣3️⃣  **End‑to‑End Optimized Arrhythmia Detection
