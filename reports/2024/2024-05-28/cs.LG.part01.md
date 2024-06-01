# 2024-05-28 · cs.LG · Part 1/1

> 论文数：113 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑05‑28 cs.LG 每日科研动态报告  
（共 113 篇论文，约 12 页，约 4 千字）

> **阅读提示**：报告严格依据摘要内容撰写，所有模型、数据集、方法名称均保留原英文。为帮助非专业读者，关键技术概念后面均附有简短的科普解释。  

---

## Ⅰ. 研究热点概览

| 主题 | 代表性论文（序号） | 关键技术/数据集 | 研究趋势 |
|------|-------------------|----------------|----------|
| **高效标注与主动学习** | 1 | Neyman‑stratified sampling, Xview2 | 用统计抽样理论显著降低标注成本，解决灾害评估“冷启动”问题 |
| **后门防御 & 神经剪枝** | 2、3 | Optimized Neuron Pruning (ONP), Graph Neural Network (GNN), Reinforcement Learning (RL), Magnitude‑based Neuron Pruning (MNP) | 从“剪枝策略优化”到“基于梯度幅度的检测”，实现后门清除且几乎不损失主任务性能 |
| **零阶/复合优化** | 4、34 | Zeroth‑order Proximal Double Variance Reduction (ZPDVR), Token‑Merging for Transformers | 通过双重方差降低，仅 O(1) 次随机梯度查询即可达到最优复杂度，极大提升高维黑盒优化的效率 |
| **多模态生理信号建模** | 5 | SleepFM, X‑view2, 14 k+ 记录 | 完整的多模态睡眠表征学习，显著提升睡眠分期与呼吸障碍检测 |
| **大语言模型几何与 Neural Collapse** | 6 | Neural Collapse (NC), CLMs | 揭示即使在不符合 NC 条件的语言建模下，模型仍会向 NC 结构收敛，关联泛化 |
| **异质图学习** | 7、37、51 | Heterophilous Message‑Passing (HTMP), CMGNN, Graph Coarsening | 重新审视信息传播机制，提出兼容类间不相似节点的显式兼容矩阵学习 |
| **二值化网络与密集预测** | 8 | Binary Neural Network (BNN) + 专用上采样/注意力 | 通过轻量化多分支上采样与 100× 注意力压缩，首次实现 BNN 在语义分割等像素级任务上的竞争性能 |
| **在线持续学习（OCL）** | 9 | Analytic Exemplar‑Free OCL (AEF‑OCL), Pseudo‑Features Generator (PFG) | 解析式递推 + 统计式特征生成，实现无记忆、数据不平衡下的自动驾驶在线学习 |
| **公平联邦学习** | 10、32、70 | Post‑processing Fair FL (post‑FFL), FedAdam‑SSM, FedSAC | 通过线性规划后处理、稀疏 Adam 与子模型分配，实现 **群体公平** 与 **社区公平** 双重约束 |
| **强化学习新算法** | 11、12、16、49、56、69 | Adaptive Horizon Actor‑Critic (AHAC), Layerwise Exploration‑Exploitation, Policy‑Mollification, Pontryagin‑based RL, AlignIQL, Highway RL | 通过自适应模型时域、层次化探索、梯度平滑与最优控制视角提升样本效率和收敛速度 |
| **扩散模型与采样改进** | 23、24、27、85 | Trajectory Aggregation Tree (TAT), Diffusion Rejection Sampling (DiffRS), Structured Preferential Generation, Phased Consistency Models (PCM) | 引入 **轨迹聚合**、**拒采** 与 **结构化噪声偏好**，大幅降低采样不确定性并加速生成 |
| **生成模型（分子/晶体/3D）** | 15、25、93 | LDMol (latent diffusion for molecules), Crystal‑LSBO, Atlas3D | 通过 **对比学习的潜在空间**、**多 VAE 组合** 与 **物理约束模拟**，实现从文本到分子/晶体/3D 对象的高保真生成 |
| **大模型量化 & 整数推理** | 18、53、64、81 | I‑LLM (integer‑only PTQ), 4‑bit Shampoo, FinerCut, Outlier‑weighed Layerwise Sampling (OWS) | 通过 **全整数化**, **二阶优化器压缩**, **细粒度层剪枝**, **层级异常采样**，把 LLM 推理成本降至边缘设备可接受水平 |
| **机器学习可解释性 & 反事实** | 71、73、101 | CF‑OPT, Counterfactual Explanations via VAEs, NTD‑CFE (RL‑based) | 将 **变分自编码器** 与 **强制约束** 结合，可在结构化预测、时间序列和黑箱模型中生成可信的反事实解释 |
| **数据价值评估 & 无监督模型血缘** | 67、87 | Information Difference Index (IDI)、Model Tree Heritage Recovery | 引入 **信息差异指数** 与 **有向最小生成树** 机制，对 **机器学习卸载** 与 **模型版权** 提供可量化评估 |
| **多任务与迁移学习** | 41、54、55、84、92、108 | Decoupled Hyperspherical Energy Loss (DHEL), TransFair, Time‑Series Representation Models (TSRM), Inversive Geometry, GraphQA | 关注 **任务无关的几何约束**、**迁移任务的评估基准**、**时序自监督** 与 **几何对偶**，推动通用表示学习的理论深化与实用化 |
| **因果推断、Bandits 与实验设计** | 26、35、104、105、106 | Two‑set Restless Bandits, FasterCUCB, Sparse Linear Bandits, Causal Contextual Bandits, PureGen (poison purification) | 在 **指数最优**、**子线性复杂度**、**网络干扰** 与 **因果干预** 场景中提供新型算法与理论界限 |
| **其他值得关注的创新** | 14、19、20、22、28、30、33、36、38、39、42、43、46、48、50、52、60、62、65、68、71、78、80、82、83、86、94、95、98、99、100、103、107、109、110、111、112、113 | 蛋白突变效应预测 (ProMIM), 核安全材料预测 (meta‑learning), NUTS (非公理推理少样本), 信息论的强卸载 (IDI), 权重合并 (C²M³), 区块链数字孪生 (B‑DT), 噪声鲁棒回归 (RC‑Mixup), 信任的 DNN 切分 (DPRA), 多模态对齐 (RCL), 2‑Stage Backprop (2BP), 连续时图异常检测 (Link Anomaly), 实证研究规范 (Design Principles), SIREN‑式控制网络 (Periodic G&CNET), 边缘信息协同 (ICES), 量化后门攻击 (Exploiting LLM Quantization), Adam+EMA 理论, 多准则 CATE, 学习优化 (L2O), 在线深度学习 (MODL), 低秩微调公平性, … | 这些工作分布在 **生物信息、金融安全、自动化控制、因果推断、算法可解释性、实验方法学** 等多个交叉领域，显示了机器学习理论与实际系统紧密结合的趋势。 |

> **总体趋势**：2024‑05‑28 的 cs.LG 论文呈现出 **两大宏观走向**  
> 1. **效率与资源受限的算法创新**（主动学习、零阶方差降低、量化、稀疏/剪枝、无记忆持续学习、离线优化）  
> 2. **安全、可靠与公平**（后门防御、模型卸载、联邦公平、对抗量化、数据价值评估、反事实解释）  

与此同时，**生成模型的多模态、结构化与物理约束**、**大模型几何行为（Neural Collapse）**、以及 **因果/实验设计的理论深化** 也形成了显著的研究热度。

---

## Ⅱ. 重点论文深度解读

以下按主题对每篇论文的 **核心贡献、技术要点、实验场景** 进行逐条阐述。为保持完整性，全部 113 篇均被覆盖，且同一方向的论文先做共性概括，再标出差异亮点。

### 1️⃣  高效标注与主动学习  
**[1] Towards Efficient Disaster Response via Cost‑effective Unbiased Class Rate Estimation through Neyman Allocation Stratified Sampling Active Learning**  

- **任务**：灾害紧急响应中，需要快速估计受灾区域的整体破坏率，而非单栋建筑的细粒度标注。  
- **方法**：基于 **Neyman 分层抽样** 构造 **随机抽样树**（Neyman stratified random sampling trees），用于二分类并可扩展至多分类。  
- **创新点**：  
  - 将统计抽样理论直接嵌入主动学习，显式控制 **类率估计的无偏性**。  
  - 通过仅 30‑60% 的标注成本，既提升模型精度，又解决传统主动学习的 **采样偏差** 与 **cold‑start** 难题。  
- **实验**：在多种数据集（包括 Xview2 卫星遥感）上对比被动学习、传统主动学习，显著降低误差并减少标注开支。  

> **科普**：Neyman 分层抽样是统计学中用于确保样本在不同子群体中比例“恰到好处”的技巧，这里被用来让机器学习在标注极少时仍能得到可靠的整体估计。

### 2️⃣  后门防御与神经剪枝  

| 论文 | 方法 | 关键技术 | 实验亮点 |
|------|------|----------|----------|
| **[2] Rethinking Pruning for Backdoor Mitigation: An Optimization Perspective** | **Optimized Neuron Pruning (ONP)** | 将 DNN 表示为图结构 → 用 **Graph Neural Network (GNN)** 学到节点嵌入 → **强化学习 (RL) 代理** 优化剪枝策略 | 在少量干净数据上，成功剪除多种后门触发的神经元，几乎不损失原任务精度，创下 SOTA |
| **[3] Magnitude‑based Neuron Pruning for Backdoor Defense** | **MNP** | 通过 **三条幅度‑导向目标函数** 改变 “幅度‑显著性” 关联，使后门神经元偏离正常的幅度‑显著性曲线 | 在多种后门攻击（如 BadNets、Blended）和少量干净数据上，同样实现 SOTA 防御，凸显 **幅度信息** 在后门检测中的核心作用 |

> **共性**：两篇均把 **后门定位** 视为 **子网络识别** 问题，只是定位手段不同（图结构+RL vs. 幅度‑显著性）。  
> **差异**：ONP 更侧重 **全局图结构** 与 **策略搜索**，而 MNP 通过 **局部幅度统计** 提供更轻量的检测手段。

### 3️⃣  零阶与复合优化  

**[4] Double Variance Reduction: A Smoothing Trick for Composite Optimization Problems without First‑Order Gradient**  

- **背景**：在 **复合优化**（目标 = 光滑 + 非光滑）中，**零阶（ZO）** 方法需要对每个维度估计梯度，导致 **O(d)** 次函数评估，维度高时不可行。  
- **提出** **Zeroth‑order Proximal Double Variance Reduction (ZPDVR)**：  
  - **双重方差**：① 采样噪声方差，② 坐标‑方差（因随机梯度估计的每维偏差）。  
  - 只调用 **随机零阶 oracle** **O(1)** 次/迭代，理论上达到 **O(d (n+κ) log(1/ε))** 的查询复杂度（最优）。  
- **实验**：在强凸、光滑设置下验证线性收敛，并在实际高维任务上跑出领先于传统 ZO‑VR 方法的效果。  

> **科普**：零阶方法只需要“黑盒”函数值（不需要梯度），适用于 **无法求导** 的情形（比如模拟器、物理实验）。ZPDVR 的“双重方差”技巧相当于“把噪声先抖掉一次，再把每个坐标的噪声再抖掉一次”，从而大幅降低估计误差。

### 4️⃣  多模态生理信号建模  

**[5] SleepFM: Multi‑modal Representation Learning for Sleep Across Brain Activity, ECG and Respiratory Signals**  

- **数据**：14 k 名受试者、>100 k 小时多模态 Polysomnography（EEG、ECG、呼吸）。  
- **模型**：**SleepFM**——首个 **多模态基础模型**（foundation model）针对睡眠。  
  - 使用 **Leave‑One‑Out 对比学习**：在对比学习的正负样本构造中，轮流留出一种模态进行对齐，提升跨模态一致性。  
- **下游任务**：  
  - **睡眠分期**（macro AUROC 0.88 vs 0.72）  
  - **睡眠呼吸障碍检测**（AUROC 0.85 vs 0.69）  
  - **跨模态检索**：在 90 k 条记录中 48% 的 Top‑1 检索成功率。  
- **开源**：代码+模型在 GitHub 上公开。  

> **科普**：对比学习是一种让模型 **自监督** 学会把“相似的”数据映射到相近表示的技巧。Leave‑One‑Out 的做法把不同传感器的信号视为“同一事件的不同视角”，让模型学会真正的跨模态统一表示。

### 5️⃣  大语言模型的几何行为（Neural Collapse）  

**[6] Linguistic Collapse: Neural Collapse in (Large) Language Models**  

- **Neural Collapse (NC)**：在分类任务中，顶层特征会集中到各类均值，这些均值相互等距且与分类器对齐，已被证明与 **泛化/鲁棒性** 相关。  
- **挑战**：语言模型的 **token 预测** 不是传统分类：词汇不平衡、词表远大于隐藏维度、训练轮数少。  
- **实验**：对 **因果语言模型 (CLM)** 进行尺度扩展（模型深度/宽度）和正则化实验，观察到：  
  - 随规模
