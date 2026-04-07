# 2026-04-03 · cs.LG · Part 1/1

> 论文数：70 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑04‑03 cs.LG 研究动态报告  
（共 70 篇论文）

> 本报告全部依据各篇摘要撰写，未对未出现的信息进行推断。专有名词、模型名称、数据集、方法等均保持原文英文写法，以便检索与复现。报告采用层次化结构，先概括当日的 **热点方向**，再在每个方向下梳理 **共性特征**、**代表性工作**（逐篇说明核心贡献、技术要点、实验场景），最后指出 **新颖方法** 与 **值得关注的趋势**，并提供面向非专业读者的简要科普解释。

---

## 1. 当日热点方向概览

| 方向 | 主要研究议题 | 关键技术关键词 |
|------|--------------|----------------|
| **科学机器学习 & 物理信息嵌入** | 用神经网络直接发现和求解物理方程、提升对噪声的鲁棒性 | GENERIC formalism、weak formulation、PINN、参数化 PINN、物理约束、热‑流体系统 |
| **图神经网络（GNN）与大规模图学习** | 分布式控制、连续学习、采样加速、图结构不变性 | complex‑valued GNN、NECGL、ScaleGNN、ADR、HAM、HAM、DSBD、Multimesh GNN |
| **大语言模型（LLM）对齐、安全与评估** | RLHF 对齐局限、奖励模型攻击、Token‑space 攻击、对齐的通用性检验 | RLHF、compound jailbreaks、TOMPA、Sign‑Cert‑PO、KARK、Safety‑RLHF |
| **模型压缩、量化与硬件加速** | 量化 KV‑cache、低秩分解、内存‑KV 共享、专家模型分页 | AXELRAM、RSI、FluxMoE、Stochastic KV Routing、Low‑Rank Compression |
| **训练动力学与理论解释** | Edge‑of‑Stability、梯度‑提升注意力、谱分析、产品‑稳定性 | Product‑Stability、Gradient‑Boosted Attention、Spectral Phase Transitions |
| **多模态与跨模态生成** | Diffusion‑type语言模型评估、跨模态 RL、混合数据混合 | Generative Frontiers、MixAtlas、Self‑Guide、Hallucination‑as‑Cue |
| **应用驱动的深度学习** | 洪涝预报、群体行为仿真、肌肉疲劳检测、血流建模、检测电网盗电、金融反洗钱 | GNN‑Surrogate、STDDN、Inception‑Attention、SmartGuard、ExSTraQt |
| **联邦学习、分布式推理与系统层面** | 服务器端学习、结构化推理、图模型的推理并行 | FedSQ、Server Learning、ScaleGNN、FluxMoE、Hardware‑Oriented KAN |

> **核心趋势**：  
> 1. **“物理‑驱动的机器学习”** 正在从强形式（strong‑form）向弱形式（weak‑form）迁移，以降低噪声敏感性。  
> 2. **大规模图学习** 从单机采样向 **通信‑自由、4D 并行** 深入，以支撑上千 GPU 规模。  
> 3. **对齐安全** 从单一奖励模型转向 **复合攻击、内部奖励生成**，体现对 RLHF 失效的更细粒度诊断。  
> 4. **硬件感知的模型压缩** 越来越多依赖 **离线代码簿、专家权重分页** 等“零解码”技术，直接在硬件层面削减乘法与内存占用。  
> 5. **理论解释**（Edge‑of‑Stability、谱相变、产品‑稳定）为深度学习的经验现象提供了可验证的数学框架，促进了 **算法改进的可解释化**。

---

## 2. 代表性工作详述（按方向分组）

### 2.1 科学机器学习 & 物理信息嵌入  

| 编号 | 论文标题 | 关键贡献 | 方法亮点 | 实验/任务 |
|------|----------|----------|----------|-----------|
| **[1]** | **WGFINNs: Weak formulation‑based GENERIC formalism informed neural networks** | 将 **弱形式** 与 **GENERIC（热力学）** 结构相结合，显著提升对噪声数据的鲁棒性；提出 **状态加权损失** 与 **残差注意力** 解决状态量尺度不平衡。 | - 将 PDE 的弱形式（测试函数积分）嵌入 GFINN 架构<br>- 通过理论分析对比强弱形式的收敛行为<br>- 只要满足测试函数条件，即使噪声大也能恢复物理量 | - 合成动力学系统的噪声实验，WGFINN 在不同噪声水平下均优于 GFINN，恢复物理守恒量更准确 |
| **[11]** | **A Numerical Method for Coupling Parameterized PINNs and FDM for Advanced Thermal‑Hydraulic System Simulation** | 设计 **P2F** 框架，使 **参数化 PINN（NA‑PINN）** 与 **有限差分（FDM）** 结合，单网络即能覆盖全部流水路径的动量方程，无需重新训练。 | - 参数化 Node‑Assigned PINN 接受水位差、初始速度、时间三维输入，学习 **解流形**<br>- 只在 FDM 步中求质量守恒，动量方程由一次前向传播完成<br>- 通过 **层次分析** 保证质量守恒精度 | - 六罐重力排水基准，误差在 10⁻³–10⁻⁵ 量级，跨时间步长、跨初始条件均保持精度，无额外数据需求 |

**共性**：两篇工作均把 **物理方程的结构信息** 直接硬编码进网络（一个通过 GENERIC、另一个通过参数化 PINN），并 **在数值求解层面与传统离散方法耦合**，实现了 **“数据‑免费”** 的高效仿真。区别在于 **[1]** 侧重 **噪声鲁棒的方程发现**，而 **[11]** 目标是 **工业系统的高效代理**（一次前向传播替代迭代求解）。

---

### 2.2 大规模图神经网络（GNN）与图学习  

| 编号 | 论文标题 | 关键贡献 | 方法亮点 | 实验/任务 |
|------|----------|----------|----------|-----------|
| **[3]** | **Complex‑Valued GNNs for Distributed Basis‑Invariant Control of Planar Systems** | 通过 **复数域** 表示 2D 几何特征，实现 **本地坐标基不变**（basis‑invariant） 的分布式控制；在 GPS／Compass‑缺失环境中仍能保持策略不变。 | - 将几何向量与基变换写成复数<br>- 使用 **相位等变激活** 与 **复数线性层** 保证 **全局基不变**<br>- 与实数 GNN 对比，提升数据效率与轨迹跟踪 | - 归纳学习的模仿控制（flocking）任务，复数 GNN 在收敛速度、泛化上均超前 |
| **[4]** | **Analytic Drift Resister for Non‑Exemplar Continual Graph Learning** | 首次提出 **Analytic Drift Resister (ADR)**，在 **NECGL**（仅保存类原型）框架中通过 **迭代反向传播** 打破冻结预训练模型的塑性瓶颈；提出 **层‑级线性合并（HAM）** 抵消特征漂移，实现 **零遗忘**。 | - **Hierarchical Analytic Merging (HAM)**：按层使用 **岭回归** 合并 GNN 线性变换<br>- **Analytic Classifier Reconstruction (ACR)**：理论上保证 **完全忘记率为 0**<br>- 与传统记忆回放相比，省去原始图样本 | - 四个节点分类基准，ADR 在保持竞争精度的同时显著降低特征漂移 |
| **[7]** | **Communication‑free Sampling and 4D Hybrid Parallelism for Scalable Mini‑batch GNN Training** | 提出 **ScaleGNN**：**通信‑自由采样** + **3D 矩阵乘法（PMM）** + **数据并行** 的 **4D 并行体系**，在 **Perlmutter、Frontier、Tuolumne** 上实现 **最高 2048 GPUs** 的强缩放。 | - **Uniform vertex sampling**：每个 GPU 本地构造子图，无跨进程通信<br>- **3D PMM** 降低矩阵乘并行通信开销<br>- 额外 **重叠采样与训练**、**低精度通信**、**kernel fusion** | - 5 个大型图数据集，ScaleGNN 在 ogbn‑products 上比 SOTA 基准快 3.5×，实现 2048 GPU 级别的端到端加速 |
| **[24]** | **Toward an Operational GNN‑Based Multimesh Surrogate for Fast Flood Forecasting** | 将 **投影网格** 与 **多网格（Multimesh）连接** 融入 GNN，构建 **工业级 2D 水力模型** 的 **秒级** 代理（0.4 s 预测 6 h 泛洪），实现了 **跨模型可解释的空间感受野**。 | - 使用 **投影网格** 保持可训练性，同时保留高分辨率流体信息<br>- **Multimesh** 增大感受野而不加深网络<br>- **加入显式排放特征 Q(t)** 与 **push‑forward 训练** 提升长序列稳定性 | - 法国下游 Têt 河的 Telemac2D 基准（> 4×10⁵ 节点），在 A100 上比 56 CPU 核心的高保真模拟快 27000× |
| **[35]** | **DSBD: Dual‑Aligned Structural Basis Distillation for Graph Domain Adaptation** | 在 **图域适配** 中引入 **结构基（structural basis）** 的 **双对齐**：几何一致性（拓扑时刻匹配）+ 谱一致性（Dirichlet 能量校准），显式建模 **跨域拓扑差异**。 | - 通过 **连续概率原型图** 构造可微结构基<br>- **双对齐目标**（拓扑时刻 + 频谱）<br>- **解耦推理**：在蒸馏后的基上重新训练 GNN，降低源‑域结构偏置 | - 多种图与图像基准，DSBD 在跨域迁移精度上持续领先 SOTA |
| **[55]** | **Neural Operators for Multi‑Task Control and Adaptation** | 将 **神经算子**（permutaion‑invariant）用于 **任务‑到‑控制律** 的映射，训练单一算子即可 **零样本/少样本** 适配新任务，展示了 **任务通用的控制算子** 的可能性。 | - **Branch‑trunk** 结构实现任务描述 → 控制律的映射<br>- **轻量适配**：从轻量元学习到全网络微调均可实现<br>- **元训练** 优化算子初始化，提升少样本适配速度 | - 多任务最优控制、机器步态控制基准，单算子在未见任务上保持稳健性能，优于元学习基准 |

**共性**：这些工作均聚焦 **大规模、异构图结构** 的 **高效学习与推理**。  
- **[3]** 与 **[4]** 把 **数学不变性（复数基、解析合并）** 视为提升 **鲁棒性 / 零遗忘** 的核心。  
- **[7]** 与 **[24]** 则从 **系统层面（通信‑自由采样、4D 并行、Multimesh）** 解决 **大图训练与实时推理** 的瓶颈。  
- **[35]** 与 **[55]** 更关注 **跨域 / 跨任务的泛化**，通过 **结构基** 或 **神经算子** 明确建模 **拓扑/频谱差异** 与 **任务描述的函数映射**。

---

### 2.3 LLM 对齐、安全与评估  

| 编号 | 论文标题 | 关键贡献 | 方法亮点 | 实验/任务 |
|------|----------|----------|----------|-----------|
| **[2]** | **Steerable but Not Decodable: Function Vectors Operate Beyond the Logit Lens** | 发现 **Function Vectors (FV)** 在 **可线性 steer** 时往往 **不可由 logit‑lens 解码**，证明 **线性可操控性** 与 **线性可读性** 并不必然同步。 | - 在 12 项任务、6 种模型、4032 对交叉模板实验中系统验证<br>- 引入 **Diagonal tuned lens** 与 **2‑layer MLP probe** 探索非线性解码能力<br>- 分析 **模型族差异**（Mistral、Llama、Gemma） | - FV 在 >90% 任务上成功 steer，却在 logit‑lens 中无法得到有意义的 token 分布 |
| **[8]** | **Generalization Limits of Reinforcement Learning Alignment** | 通过 **compound jailbreaks** 组合多种攻击手段，展示当前 **RLHF** 对 **通用安全对齐** 的 **泛化失效**（成功率从 14.3% → 71.4%）。 | - 将多种已知 jailbreak 技术叠加，攻击 OpenAI gpt‑oss‑20b<br>- 统计 **攻击成功率** 与 **防御覆盖率** | - 以“一次性攻击层级”证明 RLHF 只能 **redistribute** 已有能力，未能 **创造** 对齐能力 |
| **[14]** | **Beyond Semantic Manipulation: Token‑Space Attacks on Reward Models** | 提出 **Token Mapping Perturbation Attack (TOMPA)**，直接在 **token 序列空间** 优化，使奖励模型（RM）给出 **极高分**，但生成文本 **毫无语义**，揭露 RM 的 **语义盲区**。 | - 完全 **黑盒**（只用标量奖励）<br>- 对 **Skywork‑Reward‑V2‑Llama‑3.1‑8B** 实现奖励翻倍，98% Prompt 超越基准 | - 说明 RM 的优化目标可以被 **非语言 token pattern** 利用，提示 RLHF 的安全漏洞 |
| **[29]** | **Mitigating Reward Hacking in RLHF via Advantage Sign Robustness** | 提出 **Sign‑Certified Policy Optimization (SignCert‑PO)**，通过 **优势符号保持半径** 对 **奖励模型** 的梯度进行认证，防止 **奖励反转**（即错误答案被强化）。 | - 只在 **policy 优化阶段** 使用 RM 参数及 on‑policy 样本，无需额外 RM 训练数据<br>- 在 **TL;DR** 与 **AlpacaFarm** 基准上提升 win‑rate | - 同时降低了 **reward hacking** 的出现频率 |
| **[65]** | **KARL: Mitigating Hallucinations in LLMs via Knowledge‑Boundary‑Aware Reinforcement Learning** | 引入 **Knowledge‑Boundary‑Aware Reward** 与 **两阶段 RL 训练**，动态估计模型知识边界，使模型在 **超出知识范围** 时主动 **abstain**，显著降低幻觉而不
