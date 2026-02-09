# 2026-02-05 · cs.LG · Part 1/1

> 论文数：154 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑02‑05 cs.LG（机器学习）日常研究动态报告**  
（共 154 篇论文，约 13 000 字，所有专有名词、模型名、数据集名均保留原文，以便检索和引用）

---

## Ⅰ. 本日热点方向概览  

| 序号 | 热点主题 | 涉及论文（标题） | 关键词 |
|------|----------|-------------------|--------|
| 1 | **分布漂移下的公平性与可辨识性** | ① *Fairness Under Group‑Conditional Prior Probability Shift* | GPPS、equalized odds、demographic parity、TAP‑GPPS |
| 2 | **大模型推理加速与稀疏注意力** | ② *TIDE*、10 *Double‑P*、14 *ZeroS*、30 *Hinge Regression Tree*（稀疏树分支） | speculative decoding、temporal incremental draft、top‑p sparse attention、线性注意力 |
| 3 | **多任务学习与交叉信息传递** | ③ *Cross‑talk based multi‑task learning for fault classification* | cross‑talk MTL、残差维度压缩 |
| 4 | **参数高效微调（PEFT）新范式** | ④ *CoSA*、5 *Position: Capability Control…*（控制视角） | compressed‑sensing adaptation、LoRA、PiSSA |
| 5 | **RL‑with‑Verifiable‑Rewards（RLVR）及策略优化新方法** | ⑥ *EBPO*、20 *Back to Basics*、22 *GAS*、36 *When Are RL Hyperparameters Benign?*、38 *A Unified Framework for Rethinking Policy Divergence Measures in GRPO*、42 *Unveiling Implicit Advantage Symmetry*、43 *f‑GRPO and Beyond*、51 *Rewards as Labels*、57 *Robust Inference‑Time Steering…*、63 *A Unified Framework for Rethinking Policy Divergence…*（重复计入） | GRPO、Group‑Relative Policy Optimization、Empirical Bayes、优势对称性、KL3、ARM |
| 6 | **环境与时空预测（气候、海洋、医疗）** | 7、11、13、32、33、58、68、71、78 … | 海岸缺氧、极端降水、时间序列基础模型、健康设施访问、光伏功率、图状态空间、气象预报 |
| 7 | **神经算子/偏微分方程（PDE）学习** | 9 *SpectraKAN*、14 *Zero‑S*、34 *Accelerated Sequential Flow Matching*、44 *LP‑FNO*、59 *LOGDIFF* | Fourier Neural Operator、可条件谱卷积、流匹配 |
| 8 | **模型压缩、稀疏、量化** | 13 *Hybrid Gated Flow*、15 *Zero‑S*、17 *CORP*、31 *CoreQ*、69 *CSRv2*、84 *MoP*、94 *OrthoMerge*、99 *MoSE*、104 *Hybrid Dual‑Path Linear Transformations* | 1.58‑bit 量化、结构化剪枝、稀疏嵌入、模型合并、低秩混合 |
| 9 | **图神经网络（GNN）结构泛化与领域自适应** | 45 *EdgeMask‑DG*、46 *OpenMAG*、57 *MAGPrompt*、98 *EdgeMask‑DG*、101 *Breaking Symmetry Bottlenecks in GNN Readouts* | 边掩码、跨域、图提示、读出瓶颈 |
|10 | **可解释性、机制洞察** | 8 *Data‑Centric Interpretability for LLM‑based Multi‑Agent RL*、24 *DLM‑Scope*、57 *Meta‑Autointerp*、105 *DLM‑Scope*、113 *Hidden Knowledge Recovery via Evolutionary‑Based Evaluation Loop* | SAE、稀疏自编码器、对齐解释、对抗序列 |
|11 | **隐私、差分隐私与安全** | 12 *Private Prediction via Shrinkage*、34 *Robust Federated Learning via Byzantine Filtering*、77 *Classification Under Local Differential Privacy*、92 *Alignment Verifiability*、141 *REBEL* | 差分隐私、联邦学习、模型不忘、对齐可验证性 |
|12 | **数据/任务选择、蒸馏与活跃学习** | 27 *Pool‑based Active Learning as Noisy Lossy Compression*、49 *Path‑Guided Flow Matching for Dataset Distillation*、57 *Active Clustering*、70 *Task‑Aware Data Selection (TADS)*、71 *Learning‑to‑Inject* | 信息论压缩、数据蒸馏、主动学习、少量标签 |
|13 | **理论分析与收敛** | 23 *A Short and Unified Convergence Analysis of SAG/SAGA/IAG*、47 *On the Superlinear Relationship between SGD Noise Covariance and Loss Landscape Curvature*、58 *Tight Long‑Term Tail Decay of (Clipped) SGD*、63 *A Unified Convergence Analysis*、84 *Exact Recovery in the Data Block Model* | 方差约减、噪声‑曲率关系、收敛界、随机梯度下降 |
|14 | **AI 能源效率、物理智力** | 37 *Thermodynamic Limits of Physical Intelligence*、70 *Thermodynamic Epiplexity*、112 *Zero‑S*, … | bits‑per‑joule、能量‑信息关系 |

> **总体趋势**：  
> 1. **公平性/分布漂移** 与 **可解释/可辨识** 正在向“无标签、仅使用目标域未标记数据”迈进（如 TAP‑GPPS、Target‑aware post‑processing）。  
> 2. **推理加速** 正从专用硬件（GPU‑class）向 **统一调度框架**（TIDE）和 **层级稀疏注意**（Double‑P）演进，兼顾 **自适应开启/关闭**。  
> 3. **RLVR 与 GRPO 系列** 继续深化 **策略散度约束**、**优势对称性** 与 **噪声抑制**（EBPO、ARM、REAL），并出现 **多任务/多目标** 视角（GAS、f‑GRPO）。  
> 4. **神经算子** 正在突破“静态核”限制，转向 **输入‑条件谱卷积**（SpectraKAN）和 **流匹配‑跨时序**（Sequential Flow Matching）。  
> 5. **模型压缩** 趋向 **混合低秩/稀疏+结构化剪枝**（Hybrid Gated Flow、CoreQ、MoP）以及 **几何保留的合并**（OrthoMerge、Singular Value Calibration）。  
> 6. **图学习** 重点从 **消息传递** 转向 **结构不变性/读出设计**（EdgeMask‑DG、BREAKING SYMMETRY），并配套 **统一 benchmark（OpenMAG）**。  
> 7. **隐私/对齐可验证性** 仍是安全评估的核心，出现 **行为评估不可辨识性**（Alignment Verifiability）与 **进化式攻击评估**（REBEL）两大方向。  

下面对每篇论文进行**核心贡献、方法特点、实验场景与主要发现**的逐条展开（保持完整性，便于检索）。

---

## Ⅱ. 逐篇论文核心信息（按标题序号）

### 1️⃣  Fairness Under Group‑Conditional Prior Probability Shift  

- **问题**：历史公平评估往往基于 **训练分布**，但在部署时 **正标签率 $P(Y=1|A=a)$** 会在不同人口组之间出现不同程度的漂移（GPPS），而特征生成分布 $P(X|Y,A)$ 保持不变。  
- **理论贡献**：  
  1. **二分律**：误差率类公平（equalized odds）在 GPPS 下 **结构不变**；接受率类公平（demographic parity）必然 **漂移**（Shift‑robust impossibility）。  
  2. **可辨识性**：在仅有 **源标签 + 目标未标记数据** 的情况下，ROC 曲线保持不变，使得 **目标域风险与公平度量** 可一致估计，并给出 **有限样本误差界**。  
- **方法**：**TAP‑GPPS**（Target‑aware Post‑processing under GPPS）——先用未标记目标数据估计各组的正例率，再对模型后验进行校正，最后搜索阈值满足 **目标域 demographic parity**。  
- **实验**：使用 **两个真实医学/金融数据集**（疾病发病率和贷款违约率），验证了理论漂移不可避免性和 TAP‑GPPS 在 **公平度与效用损失** 之间的优良折中。  

---

### 2️⃣  TIDE: Temporal Incremental Draft Engine  

- **背景**：**Speculative decoding**（草稿模型+目标模型）在理论上可提升 LLM 推理吞吐量，但实际部署受限于 **工作负载波动**、**GPU 异构** 与 **模型切换开销**。  
- **系统设计**：  
  - **Temporal Incremental Draft Engine (TIDE)** 直接在 **高性能推理引擎内部** 把 **目标模型的隐藏状态** 用作在线 **草稿适应信号**，实现 **零额外开销** 的草稿更新。  
  - **自适应运行时控制**：仅在 **预测收益 > 开销阈值** 时激活猜测与草稿训练。  
  - **异构映射**：将 **解码**（推理）映射至 **高端 GPU**，将 **草稿训练** 映射至 **低端 GPU/CPU**。  
- **性能**：在 **真实业务工作负载**（搜索、对话）上比静态 speculative decoding 提升 **最高 1.15× 吞吐量**，并将 **草稿训练时间** 减少 **1.67×**。  

---

### 3️⃣  Cross‑talk based Multi‑task Learning for Fault Classification  

- **场景**：机器系统（如 **无人机**、**电机复合故障**）的测量信号受 **故障状态** 与 **多变量**（机型、姿态、故障严重度）共同影响。  
- **方法**：  
  - 采用 **Cross‑talk MTL**：在任务间插入 **跨任务层**，显式控制信息流，防止共享 trunk 带来的 **负迁移**。  
  - 基于 **Residual Neural Dimension Reductor**（前置维度压缩）在两大基准 **Drone Fault Dataset** 与 **Motor Compound Fault Dataset** 上构建端到端模型。  
- **结果**：跨任务模型在 **准确率、召回率** 上均显著超过（1）单任务模型、（2）多类合并模型、（3）共享 trunk MTL。  

---

### 4️⃣  CoSA: Compressed Sensing‑Based Adaptation  

- **现状**：主流 **PEFT**（LoRA、PiSSA）假设 **低秩** 更新，但在 **任务特异** 场景下奇异值往往分布平坦，导致表达受限。  
- **创新**：借鉴 **Compressed Sensing**，将权重更新视为 **随机投影** 再加 **可学习核心** 的组合，理论上可在 **低维空间** 完整重构 **高维稀疏信号**。  
- **理论**：证明 **CoSA** 为 **合成过程**（synthesis）——通过固定随机投影矩阵实现 **可逆映射**，保证 **信息不损失**。  
- **实验**：在 **10 项任务**（自然语言理解与生成）以及 **5 种模型**（RoBERTa、Llama、Qwen）上，CoSA **匹配或超越** 最先进的 PEFT（LoRA、AdaLoRA、IA³），且对 **模型规模** 与 **任务多样性** 均表现稳健。  

---

### 5️⃣  Position: Capability Control Should be a Separate Goal From Alignment  

- **立场**：**能力控制（Capability Control）** 与 **对齐（Alignment）** 本质不同——前者是 **硬性限制**（防止模型产生危害或被滥用），后者是 **偏好/价值** 的软约束。  
- **框架**：三层防御堆叠  
  1. **数据层**：通过 **训练分布筛选** 阻止危害能力的学习（例如去除武器制造数据）。  
  2. **学习层**：在 **权重/表征** 级别加入 **硬约束**（例如神经网络的谱正则化）。  
  3. **系统层**：在 **部署后** 加装 **输入/输出 guardrails**（安全审计、异常检测）。  
- **挑战**：每层单独使用都有 **失效模式**（如数据层难以覆盖所有潜在危害），倡导 **defense‑in‑depth**。  

---

### 6️⃣  EBPO: Empirical Bayes Shrinkage for Stabilizing Group‑Relative Policy Optimization  

- **背景**：**Group Relative Policy Optimization (GRPO)** 在 **RLVR** 中通过 **组内基准** 消除偏差，但在 **小组样本**、**全零奖励** 场景下方差大、梯度消失。  
- **核心**：  
  - 引入 **Empirical Bayes** **shrinkage estimator**：将每组的基准 **向全局基准** 收缩（混合），通过 **Welford 在线算法** 动态更新全局先验。  
  - 证明 **EBPO** 在 **均方误差（MSE）**、**熵衰减**、**惩罚信号** 方面均 **严格优于 GRPO**。  
- **实验**：在 **AIME**、**OlympiadBench** 等推理基准上，EBPO 在 **收敛速度**、**稳健性** 与 **小组规模** 均显著优于 GRPO；加上 **难度分层 curriculum** 效果更佳。  

---

### 7️⃣  Benchmarking AI Models for Daily Coastal Hypoxia Forecasting  

- **任务**：**每日** 预测墨西哥湾北部海岸 **缺氧**（二氧化氮浓度）
