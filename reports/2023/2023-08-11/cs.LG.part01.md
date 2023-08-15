# 2023-08-11 · cs.LG · Part 1/1

> 论文数：25 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2023‑08‑11 cs.LG 每日研究动态报告  
**共 25 篇论文**（第 1 / 1 部分）  

---

### 一、整体热点概览  

| 方向 | 关键关键词 | 代表性论文 | 近期趋势 |
|------|------------|-----------|----------|
| **预测‑后‑优化（Decision‑Focused Learning）** | 预测‑优化、KKT、分布自由 | \[1\] DF2 | 正在突破传统模型假设的限制，转向直接学习 **期望目标函数**，以降低模型匹配、采样与梯度近似误差。 |
| **不确定性量化（Uncertainty Quantification, UQ）** | 可信区间、校准误差、贝叶斯NN、Deep Ensembles、MC‑Dropout | \[2\] | 评估方法越发系统化，**频率学派**的覆盖率与宽度指标成为标准；MCMC 仍是“金标准”。 |
| **图结构 / 因果学习** | DAG、HSIC、Hawkes、Granger‑delay、逻辑规则、点过程 | \[4\]、\[10\]、\[12\] | 结合 **高阶统计依赖** 与 **强化学习/搜索**，在可解释性与结构恢复上取得显著进步。 |
| **模型迁移与可解释的迁移学习** | 迁移度量、特征方差、Foundation Model、Multi‑Task Selector、Transformer 扩展 | \[5\]、\[11\]、\[20\]、\[25\] | 迁移测度从 **分类判别** 迁向 **特征方差**、**标签嵌入**；模型规模可增量扩展（function‑preserving）已成趋势。 |
| **联邦学习 / 边缘持续学习** | FedIns、实例自适应、层次记忆、Miro、通信效率 | \[7\]、\[8\] | 关注 ** intra‑client 异构** 与 **能源约束**，通过 **轻量化微调**（SSF）和 **层次记忆调度** 实现低通信、低功耗。 |
| **科学计算与基准** | AI for Science、ML‑Force‑Field、SAIBench、Mirror Diffusion、Monte‑Carlo 边缘 | \[6\]、\[22\]、\[23\] | 传统 AI 基准被 **分布外 (OOD)** 场景挑战，出现 **约束/离散扩散** 与 **Monte‑Carlo 边缘化** 等专用框架。 |
| **理论学习 / 隐私 / 大模型下限** | Occam、PAC、样本压缩、DeepONet、差分隐私 | \[3\]、\[19\]、\[21\] | 将 **经典学习理论** 与 **隐私/大模型容量** 结合，提供 **样本压缩** 与 **下界** 的新视角。 |
| **自适应优化与变分化** | SPS、SLS、AdaSPS、AdaSLS、方差约减 | \[9\] | 在 **非插值**（non‑interpolation）设置下实现 **收敛到全局最优**，并兼顾 **方差降低** 与 **实现简便**。 |
| **工业/社会应用** | 软传感、过滤、交通、洪涝、加密市场、激活函数 | \[14\]、\[15\]、\[16\]、\[18\]、\[24\]、\[25\] | 深度学习继续渗透 **制造、交通、灾害预警、去中心化金融** 等领域，注重 **可解释性** 与 **真实数据** 的鲁棒性。 |

---

### 二、热点方向细分报告  

#### 1. 预测‑后‑优化与 Decision‑Focused Learning  
**核心问题**：在“先预测后决策”（predict‑then‑optimize）任务中，传统做法先训练预测模型，再把预测值代入优化求解，导致 **模型误配**、**采样误差** 以及 **梯度近似误差**。  

- **\[1\] DF2: Distribution‑Free Decision‑Focused Learning**  
  - **创新**：直接在训练阶段学习 **期望的优化目标函数**（Expected Optimization Function），不依赖任何特定的概率分布假设。  
  - **技术手段**：设计了 **基于注意力机制的网络结构**，其灵感来源于 “distribution‑based parameterization”。该结构能够在数据驱动下逼近期望目标。  
  - **实验**：在 2 项合成任务 + 3 项真实任务上均显著优于传统 DFL（基于 KKT 的梯度），验证了 **分布自由** 的有效性。  

**趋势解读**：从“先学习概率分布再进行优化”转向“直接学习优化目标”。这让模型在 **分布迁移**、**小样本** 环境中更具鲁棒性，也降低了对 **KKT 可用性** 的依赖——对工业调度、物流网络等实际决策系统意义重大。  

---

#### 2. 神经网络不确定性量化（UQ）与评估方法  
**核心问题**：深度分类模型通常只输出 **点预测**，缺少可信度信息；而在高风险场景（遥感目标检测、医疗诊断）里，**误差的可信度** 是必须的。  

- **\[2\] Comparing the quality of neural network uncertainty estimates for classification problems**  
  - **评估指标**：  
    1. **频率学派置信区间覆盖率（coverage）** 与 **区间宽度（width）**，衡量 **可信区间** 的可靠程度。  
    2. **期望校准误差（Expected Calibration Error, ECE）**，直接评估 **预测概率** 与实际准确率的一致性。  
  - **比较对象**：  
    - **贝叶斯神经网络（BNN）**（MCMC、变分推断 VI）  
    - **Bootstrap NN**  
    - **Deep Ensembles (DE)**  
    - **Monte‑Carlo Dropout (MC‑Dropout)**  
  - **实验**：在高光谱图像目标检测任务中，各方法表现差异显著。通过构造 **全参数化的模拟数据集**（金标准 MCMC），发现 **MCMC** 综合表现最佳，**Bootstrap NN** 紧随其后且与 DE 计算成本相当。  
  - **结论**：不同 UQ 方法在同一数据集上会产生 **质量差距**，因此亟需 **统一、可解释的评估框架**。  

**趋势解读**：UQ 正从 **“是否提供不确定性”** 转向 **“不确定性质量如何评估”**；未来可能出现 **标准化基准套件**（类似 ImageNet 对分类），推动行业在安全关键领域的应用落地。  

---

#### 3. 图结构与因果学习（DAG、Hawkes、逻辑规则）  

| 论文 | 任务 | 关键技术 | 亮点 |
|------|------|----------|------|
| **\[4\] Learning nonparametric DAGs with incremental information via high‑order HSIC** | 学习有向无环图（DAG）| 两阶段 **Optimal‑Tuning (OT) 算法**：<br>① 基于一阶 HSIC 得到 **骨架（skeleton）**；<br>② 高阶 HSIC 增量式 **局部调优**（删、增、DAG‑化） | 在 40 维 Sigmoid‑Mix 合成图上，SID（结构干预距离）比 CAM 小 329.7，显著提升对 **间接依赖** 边的捕获能力。 |
| **\[12\] Hawkes Processes with Delayed Granger Causality** | 多变元 Hawkes 过程建模时间延迟因果 | 将 **延迟参数** 视为潜在变量，用 **Variational Auto‑Encoder (VAE)** 近似其后验分布；理论证明 **延迟可辨识**。 | 能同时预测 **事件到达时间** 与 **因果延迟分布**，对根因分析（root‑cause analysis）具有实际意义。 |
| **\[10\] Reinforcement Logic Rule Learning for Temporal Point Processes** | 使用逻辑规则解释时序事件 | **主‑子问题交替**：<br>① 主问题采用 **凸优化** 更新规则权重；<br>② 子问题用 **强化学习** 的 **神经搜索策略** 生成新规则（序列动作）。 | 将 **符号逻辑** 与 **深度强化学习** 结合，实现 **可解释的时序点过程** 推断，已在合成及真实医疗数据上验证。 |

**趋势解读**：  
- **高阶统计依赖（HSIC）** 与 **增量调优** 成为解决 **间接依赖缺失** 的新思路；  
- **时延因果**（Granger‑delay）被明确建模，拓展了传统 Hawkes 的因果解释能力；  
- **逻辑规则的自动搜索** 通过 **强化学习** 赋予了可解释模型在大规模规则空间中的可扩展性。  

---

#### 4. 迁移学习、模型选择与大模型可扩展性  

| 论文 | 目标 | 方法核心 |
|------|------|----------|
| **\[5\] Fast and Accurate Transferability Measurement by Evaluating Intra‑class Feature Variance (TMI)** | 估计 **预训练模型** 在新任务上的迁移能力 | 通过 **类内特征方差**（Intra‑class Variance）评估模型对目标任务的 **泛化适应性**，无需预训练分类器。实验表明在 13/17 组任务中效果最优。 |
| **\[11\] Composable Function‑preserving Expansions for Transformer Architectures** | 逐步 **放大 Transformer**，避免从头训练 | 提出 **六种可组合的结构变换**（如宽度/深度扩展、头数增减等），严格证明 **函数保持**（output 不变）且只需 **极小的初始化约束**。 |
| **\[20\] Foundation Model is Efficient Multimodal Multitask Model Selector (EMMS)** | 在 **多模态多任务** 场景下快速预测模型表现 | 利用 **大规模基础模型** 将多种标签（类别、文本、框）统一映射到 **噪声标签嵌入**，再通过 **加权线性回归** 与 **交替最小化** 估算迁移度。相较于 LogME，性能提升 9‑55% 且速度提升 3‑6 倍。 |
| **\[25\] Parametric Leaky Tanh (PLTanh)** | 设计兼具 **Tanh** 平滑性与 **Leaky‑ReLU** 非零负梯度的激活函数 | PLTanh 通过 **参数化** 实现两者优势的混合，实验表明在 5 项基准数据集上对 **ReLU / LReLU / ALReLU** 有显著提升。 |
| **\[17\] Automated Sizing and Training of Efficient Deep Autoencoders using Second Order Algorithms** | 自动化 **深度自编码器** 结构/层数/训练轮次的搜索 | 采用 **二阶（Hessian）算法** 与 **剪枝‑增长** 交叉策略，显式优化 **隐藏层规模** 与 **训练时长**，在公开数据集上实现 **十折误差** 优于同类线性/MLP 模型。 |

**趋势解读**：  
- **迁移度量** 正从“分类判别能力”转向 “**特征内部方差**” 与 “**标签统一嵌入**”，更能捕捉 **自监督模型** 的潜在迁移性。  
- **功能保持的增量扩展** 为 **大模型训练** 降低了从头训练的巨额算力消耗，使得 **Transformer** 可在训练期间 **动态增容**。  
- **新激活函数**（如 PLTanh）仍是提升模型表达力的低成本手段，尤其在 **小模型/移动端** 环境中价值凸显。  

---

#### 5. 联邦学习、边缘持续学习与资源感知系统  

| 论文 | 场景 | 方法要点 |
|------|------|----------|
| **\[7\] Towards Instance‑adaptive Inference for Federated Learning (FedIns)** | 多客户端 **数据非 i.i.d.** 与 **客户端内部异构** | 在每个客户端预训练 **Scale‑and‑Shift Feature (SSF)** 微调池；服务器聚合 SSF 池；推理时为每个样本动态挑选并加权 SSF，实现 **实例级自适应**，通信成本 <15% 的 Tiny‑ImageNet 任务上提升 6.64%。 |
| **\[8\] Cost‑effective On‑device Continual Learning over Memory Hierarchy with Miro** | 边缘设备 **能耗敏感**、需要 **持续学习** | 提出 **层次记忆 replay**（高速缓存 ↔ 主存 ↔ 外部存储）并设计 **系统运行时 Miro**，实时 **线上剖析** 能耗‑精度 trade‑off 参数，自动切换最优
