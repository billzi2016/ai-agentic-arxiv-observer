# 2025-07-06 · cs.LG · Part 1/1

> 论文数：36 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑07‑06 cs.LG 当日研究动态报告  

**报告撰写原则**  
- 只依据摘要内容阐述，绝不捏造信息。  
- 所有模型、数据集、方法名称均保留英文原文（不译）。  
- 结构分为“热点方向”“代表性工作”“新颖方法”“值得关注的趋势”，并在每个小节对涉及的论文逐一展开说明。  
- 兼顾学术深度与科普可读性，力求让非专业读者也能把握核心贡献。  

---

## 1. 热点方向概览  

| 序号 | 方向 | 关键关键词（英文） |
|------|------|---------------------|
| ① | **大语言模型（LLM）对齐、效率与安全** | alignment, unlearning, over‑refusal, evolutionary strategies, sampling‑aware attacks, model inversion, LoRA speed, Quick Feedforward (QF) |
| ② | **大模型训练/推理加速与压缩** | power attention, DOTResize, LoSiA, LoRA inefficiency, parameter‑efficient fine‑tuning |
| ③ | **联邦学习的通信与异构协同** | Prototype Normalization (ProtoNorm), TinyProto, heterogeneous FL |
| ④ | **可微分物理仿真与逆建模** | JAX‑MPM, geophysical inverse modeling |
| ⑤ | **强化学习的结构化创新** | hierarchical RL with causal interventions, RLHF visualisation, domain adaptation for drag‑reduction, hierarchical RL, RL for malware detection |
| ⑥ | **可解释性、鲁棒性与安全** | over‑refusal reduction (ACTOR), adversarial sampling attacks, model inversion, information‑theoretic feature importance, contextual anomaly detection |
| ⑦ | **机器学习在科学与工程中的跨学科应用** | cyclic peptide design, tensor recovery, diffusion model theory, MOF property prediction, agricultural SSL, Alzheimer detection from retinal imaging, micro‑array classification, metal‑organic frameworks, disease‑treatment recommendation, crop‑selection decision support |
| ⑧ | **理论与方法论的深化** | DDPM noise‑predictor explicit formula, first‑order methods for agnostic RL, transfer learning in infinite‑width networks, probabilistic circuits (APC), conditional average treatment effect (CATE) consistency, information‑theoretic Hi‑Fi, IRL via revealed preferences |

> **总体趋势**：2025 年的 cs.LG 版面显示，LLM 相关的 **对齐安全、训练效率与压缩** 仍是最热话题；同时 **联邦学习的通信成本**、**可微分仿真**以及 **强化学习的层次/因果结构** 也得到快速发展。跨学科应用继续呈现“机器学习+物理/材料/医学/农业”组合的强劲增长势头。

---

## 2. 代表性工作与核心贡献  

### 2.1 大语言模型（LLM）对齐、效率与安全  

| 编号 | 论文标题 | 主要贡献 |
|------|----------|----------|
| **[4]** | *Model Collapse Is Not a Bug but a Feature in Machine Unlearning for LLMs* | 提出 **Partial Model Collapse (PMC)**：通过有意触发生成模型的分布坍塌，使目标私有数据从模型中“消失”。不在目标数据上显式优化，而是让模型自我“忘记”。理论证明收敛到期望的未学习状态，实验表明在保持整体性能的前提下更彻底地删除隐私信息。 |
| **[8]** | *Just Enough Shifts: Mitigating Over‑Refusal in Aligned Language Models with Targeted Representation Fine‑Tuning* | 开发 **ACTOR** 框架，仅在模型内部激活层面微调单层（极低算力）即可显著降低对无害请求的错误拒绝率，同时保持对有害指令的抵御能力。|
| **[25]** | *Sampling‑aware Adversarial Attacks Against Large Language Models* | 将 **采样** 纳入对抗攻击的资源分配模型，证明在多次抽样后（而非单点贪婪生成）攻击成功率可提升 **37 %**，并提出基于 **entropy maximization** 的标签‑自由攻击目标。|
| **[28]** | *Model Inversion Attacks on Llama 3: Extracting PII from Large Language Models* | 实证展示对 **Llama 3.2**（多语言模型）进行精心提示即可恢复密码、邮箱等个人信息，呼吁在模型训练阶段加入 **差分隐私/数据清洗** 等防御。|
| **[27]** | *ESSA: Evolutionary Strategies for Scalable Alignment* | 采用 **进化策略（Evolutionary Strategies）** 对 LLM 的 **LoRA** 适配层进行 **SVD‑压缩后只优化奇异值**，实现梯度‑免费对齐。实验在 **INT4/INT8** 量化环境下显著提升训练速度（在 32 B 参数模型上 2×‑6× 加速）且效果优于 PPO/GRPO。|
| **[36]** | *LoRA Is Slower Than You Think* | 通过系统性基准测评发现 LoRA 在部分模型/硬件设置上并未带来预期的加速，分析瓶颈来源（矩阵乘法调度、内存访问），并提出 **改进的稀疏算子、批量调度** 方案，使得在相同硬件上实现 **更一致的速度提升**。|
| **[11]** | *QF: Quick Feedforward AI Model Training without Gradient Back Propagation* | 创新 **Quick Feedforward (QF) Learning**：利用 **闭式解** 将指令‑微调的知识直接注入前向激活，无需反向传播，参数改动极小，训练过程与推理同在一个运行时环境，提供一种 **类神经‑人脑** 的高效微调方式。|

#### 科普解读  
LLM 对齐的核心难点在于 **“忘记”** 敏感信息、**“不过度拒绝”** 正常查询、以及 **“防御对抗”**。本轮工作从 **模型内部动力学（PMC、ACTOR）**、**外部攻击视角（Sampling‑aware、Model Inversion）**、以及 **更高效的对齐/微调手段（ESSA、QF、LoRA 优化）** 三条路径展开，展示了当前学术界兼顾 **隐私安全** 与 **算力经济** 的多元方案。

---

### 2.2 大模型训练/推理加速与压缩  

| 编号 | 论文标题 | 方法亮点 |
|------|----------|-----------|
| **[7]** | *Scaling Context Requires Rethinking Attention* | **Power Attention**：一种 **线性‑成本** 的注意力层，状态大小可独立于参数规模，配套 **GPU kernel fusion** 解决带宽瓶颈。实验表明在超长序列（> 10k）上比 **exponential attention** 与 **linear attention** 均有显著优势。 |
| **[33]** | *DOTResize: Reducing LLM Width via Discrete Optimal Transport‑based Neuron Merging* | 将 **离散最优传输（DOT）** 用于 **神经元宽度合并**，通过 **熵正则化 + 矩阵分解** 生成传输映射，将整个宽度层的特征重新投影到更窄的维度，而不是简单删除。实验显示在保持性能的前提下实现 **真实算力降低**，并能与传统剪枝方法叠加使用。 |
| **[30]** | *LoSiA: Efficient High‑Rank Fine‑Tuning via Subnet Localization and Optimization* | 通过 **梯度稀疏性分析** 动态定位 **子网络**，仅对该子网络进行 **高秩适配**（相较 LoRA 的低秩），显著降低额外矩阵乘法开销。实现 **~27 %** 训练延迟降低，且在忘记效应（catastrophic forgetting）方面表现更佳。 |
| **[36]** | *LoRA Is Slower Than You Think* | 同上，提供细粒度性能剖析与改进建议，为后续 **PEFT** 方法的加速提供基准。 |
| **[11]** | *QF: Quick Feedforward AI Model Training without Gradient Back Propagation* | 同上，提供 **无梯度** 的高效微调思路，可与 **PEFT** 互补。 |

#### 科普解读  
随着 **上下文长度** 与 **模型宽度** 的指数增长，传统 **O(n²)** 的注意力与 **全参数微调** 已经不再经济。**Power Attention** 通过让注意力的 **状态**（状态向量）与 **参数** 解耦，使得计算随序列长度线性增长。**DOTResize** 与 **LoSiA** 则分别从 **“宽度压缩”** 与 **“子网络定位”** 两个角度重新组织模型参数，兼顾 **性能保留** 与 **算力节约**。这些技术为 **大模型在资源受限环境**（如移动端、边缘服务器）提供了可行路径。

---

### 2.3 联邦学习的通信与异构协同  

| 编号 | 论文标题 | 创新点 |
|------|----------|-------|
| **[13]** | *Heterogeneous Federated Learning with Prototype Alignment and Upscaling* | **ProtoNorm** 框架：① **Prototype Alignment (PA)** 将全局原型分布映射到 **单位球** 上，实现最大角度分离（受 **Thomson problem** 启发）；② **Prototype Upscaling (PU)** 在欧氏空间放大原型幅度，提升判别性。保持 **PBFL** 的轻量通信（仅发送每类均值激活），适用于 **资源受限** 环境。|
| **[14]** | *TinyProto: Communication‑Efficient Federated Learning with Sparse Prototypes in Resource‑Constrained Environments* | 引入 **Class‑wise Prototype Sparsification (CPS)**：对每类原型进行 **结构化稀疏**，只传输非零维度；配合 **自适应原型缩放**。实验显示 **通信成本降低 4×**，且在 **异构模型** 场景下仍保持精度。|
| **[13] + [14]** 共同趋势 | 两篇工作均围绕 **prototype‑based FL**（仅共享“原型”而非完整模型）展开，分别从 **全局几何对齐** 与 **稀疏编码** 两个维度进一步压缩通信。对 **边缘设备** 与 **跨机构协作** 场景尤为重要。|

#### 科普解读  
传统联邦学习需要把 **完整模型参数** 在客户端与服务器间来回传输，带宽消耗巨大。**Prototype‑based** 方法仅发送 **每类的特征均值**，大幅降低流量。**ProtoNorm** 通过数学上**最大化原型间角度**提升分类边界的清晰度；**TinyProto** 则通过 **稀疏化** 与 **自适应缩放** 让每次上传的向量更短、更高效。两者的出现让 **“模型协同”** 在 **IoT / 边缘** 环境中更具可行性。

---

### 2.4 可微分物理仿真与逆建模  

| 编号 | 论文标题 | 关键技术 |
|------|----------|-----------|
| **[1]** | *JAX‑MPM: A Learning‑Augmented Differentiable Meshfree Framework for GPU‑Accelerated Lagrangian Simulation and Geophysical Inverse Modeling* | 基于 **Material Point Method (MPM)** 实现 **全微分**（通过 **JAX** 自动求导），融合 **GPU 加速** 与 **深度网络**（可联合训练）。支持 **大变形、摩擦接触、非弹性材料**，并能够直接在时步求解器中进行 **梯度‑基优化**（如 **速度场重建、空间摩擦系数估计**）。 3D 2.7M 粒子 1000 步仅 **22 s**（单精度）展示了 **前所未有的速度**。|

#### 科普解读  
**可微分仿真** 让我们可以把“模拟”当作一个 **可导函数**，从而使用 **梯度下降** 来“逆向推断”系统内部的未知参数（如地下土壤摩擦系数）。**JAX‑MPM** 把 **网格自由的 MPM** 与 **JAX 的自动微分** 结合，不仅在 **GPU 上跑得快**，还能 **直接算梯度**，为 **地震、滑坡、坝破裂** 等灾害建模提供了 **高效的前向+逆向** 双向工具。

---

### 2.5 强化学习的结构化创新  

| 编号 | 论文标题 | 贡献概述 |
|------|----------|----------|
| **[12]** | *Domain Adaptation of Drag Reduction Policy to Partial Measurements* | 将 **全状态强化学习** 训练得到的 **气动阻力最小化策略** 通过 **Domain Specific Feature Transfer (DSFT)** 映射到 **仅有部分传感器** 的真实环境。DSFT 用历史局部观测预测完整状态，实现 **无缝迁移**。 |
| **[20]** | *Hierarchical Reinforcement Learning with Targeted Causal Interventions* | 把 **子目标结构** 视作 **因果图**，提出 **因果发现算法** 学习该图，并在探索阶段 **有针对性地干预** 关键子目标，从而显著削减训练样本需求。理论上证明对 **树形** 与 **Erdős‑Rényi** 随机因果图均有收敛加速。 |
| **[16]** | *Interactive Groupwise Comparison for Reinforcement Learning from Human Feedback* | 开发 **可视化交互界面**，让人类在 **层次聚类视图** 中浏览整个行为集合，并对 **成组样本** 进行比较，从而在 **RLHF** 中提供更高效的 **人类偏好信号**。实验在 6 项机器人任务上提升 **69.34 %** 的最终奖励。 |
| **[19]** | *Adaptive Malware Detection using Sequential Feature Selection: A Dueling Double Deep Q‑Network (D3QN) Framework* | 把 **恶意软件分类** 表述为 **马尔可夫决策过程**，使用 **D3QN** 通过 **自适应特征采集** 在每一步决定是否继续提取特征或直接输出分类，实现 **> 99 %** 的检测准确率且仅使用 **~60 个特征**（约 **96 %** 降维），推理速度提升 **30‑43 倍**。 |
| **[23]** | *Convergence and Sample Complexity of First‑Order Methods for Agnostic Reinforcement Learning* | 在 **agnostic RL**（不假设最优策略在策略集合中）场景下，以 **非欧氏梯度** 为工具，给出 **Steepest Descent Policy Optimization**、**Frank‑W
