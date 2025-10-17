# 2025-10-13 · cs.LG · Part 1/1

> 论文数：114 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑10‑13 cs.LG（机器学习）每日研究动态报告  

**总览**  
本日收录了 114 篇最新预印本文献，覆盖了 **LLM 训练与对齐、强化学习、模型压缩与高效推理、图神经网络、时序异常检测、隐私保护与可解释性、因果/结构学习以及跨模态/生成模型等** 多个热点方向。下面按研究主题对全部工作进行归类、概括核心贡献，并在每个主题中挑选代表性论文进行深度解读，最后指出值得关注的趋势和未来研究动向。  

> 为方便阅读，文中**保留所有专有名词、模型名称、数据集名称及算法缩写**（如 **MoE、LoRA、RLVR、GNN、OT、DPNet** 等），并严格依据摘要内容撰写，未出现的内容均未捏造。  

---

## Ⅰ. 关键热点方向概览  

| 方向 | 涉及论文数量（≈） | 主要技术突破 |
|------|-------------------|--------------|
| **LLM 训练、对齐与推理增强** | 22 | ① **自适应熵正则化**（AER）提升 RLVR 稳定性；② **ENIGMA** 将信息几何引入统一的推理/对齐目标；③ **QeRL**、**Q‑RL**、**BGPO** 通过量化、边界引导降低 RL 计算成本；④ **MATH‑Beyond**、**ReLook**、**Cog‑Rethinker**、**Representation‑Based Exploration** 推动更高效的样本探索和跨任务泛化；⑤ **Chronologically‑consistent LLM** 关注数据泄露与时间截断。 |
| **强化学习（RL）在系统、机器人、自动驾驶等** | 13 | ① **Neutral‑Agent‑Based 对抗策略** 在多方开放系统实现非直接交互攻击；② **Strong‑MAS**、**AT‑GRPO** 在多智能体 LLM 协作中实现 on‑policy 训练；③ **cMask**、**Gym‑TORAX**、**ADARL**、**AdaRL** 探索上下文感知与低秩策略；④ **RL‑after‑next‑token** 解释 RL 对大模型推理的根本优势。 |
| **模型压缩、低精度、存储/推理加速** | 15 | ① **MC#** 为 MoE‑LLM/VLM 通过 **PMQ** 与 **OTP** 实现 6× 压缩；② **ELaTTA**、**LouisKV**、**Not All Bits**、**Rescaling‑Aware Training**、**ELM​O**、**NWC**、**Neural Weight Compression**、**Quantization‑enhanced RL** 等在不同层面（KV‑Cache、权重量化、激活压缩）减少显存/算力；③ **ELaTTA**、**DFTopK** 提出渐进式无梯度的单样本适配方案。 |
| **图神经网络（GNN）与异构图学习** | 11 | ① **HeroFilter** 用 **自适应谱图滤波** 处理异质关系；② **ProjNet** 引入 **CAD** 投影实现约束满足；③ **Event‑Aware Prompt (EVP)**、**Quest‑GNN** 为动态图/多跳检索提供 **事件适配** 与 **层内/层间信息聚合**；④ **MFP**、**FUSE**、**DUAL**、**Janus** 等提升隐私、鲁棒性与多核对比。 |
| **时序/时间序列异常检测与生成** | 9 | ① **LPCVAE** 将 **长时依赖 + 时频概率融合** 引入 VAE；② **Forecasting‑Based 框架（NAB）** 归一化评估四类预测模型；③ **DiffTSST** 用 **扩散 + 注意力** 实现时序风格迁移；④ **WaveletDiff** 用 **小波系数** 训练多层次扩散模型；⑤ **Causal‑Disentangled AD**、**Causal‑Trimming TACT**、**MISTAKE** 探索因果‑异常关联；⑥ **PhysioME**、**MIEO**、**MEET‑Sepsis** 等跨模态/多源数据自监督。 |
| **隐私、信息泄露与“不可转移”数据** | 5 | ① **Gradient Uniqueness (GNQ / BS‑Ghost GNQ)** 为 LLM 训练提供可计算的 **信息泄露上界**；② **Catch‑Only‑One** 通过 **低灵敏子空间** 实现模型专属性；③ **Z0‑Inf** 采用 **零阶近似** 高效估计数据影响；④ **APLOT** 用 **OT‑驱动自适应 margin** 增强奖励模型的鲁棒性；⑤ **Non‑transferable examples** 为数据层面授权提供训练‑无关机制。 |
| **自监督、表示学习、信息几何** | 6 | ① **Barlow Twins** 在 **信息几何** 视角下实现 **最优表示效率**；② **Redundancy as Structural Principle** 将冗余视为 **信息组织几何**；③ **Sculpting Latent Spaces with MMD** 提出 **可编程先验**；④ **Algorithmic Primitives & Compositional Geometry** 揭示 LLM 推理的 **原语向量**；⑤ **Neural Weight Compression** 探索 **神经编解码器** 对权重的压缩。 |
| **跨模态/多模态大模型** | 8 | ① **ST‑Vision‑LLM** 将交通时空矩阵视作 **视觉‑语言输入**；② **Locaris** 直接使用 **LLM** 处理 Wi‑Fi 测量；③ **Vision‑LLM for Traffic Forecast**、**Vision‑LLM for Sarcasm Detection**、**Vision‑LLM Finetuning (CW‑DPO)** 推动 **视觉‑语言对齐**；④ **ReLook** 将 **多模态 LLM** 作为视觉评判器；⑤ **PhysioME** 作 **多模态自监督**；⑥ **Diffusion‑DFL** 将 **扩散模型** 用于决策‑聚焦优化。 |
| **算法/理论突破** | 10 | ① **Optimistic Hedge** 实证 **对数‑对数** 上界的 **紧致上下界**；② **Adam Generalization** 给出 **批大小‑权重衰减** 对 Adam 泛化的首次理论阐释；③ **Straight‑Line Sampling (Eulerian)** 给出 **常微分方程** 的 **直线采样** 条件；④ **Sparse Compositionality** 证明 **有效图灵可计算函数** 可由 **稀疏深网** 表示；⑤ **Superposition‑Adversarial** 将 **特征叠加** 与 **对抗脆弱性** 关联；⑥ **Causal‑Trimming** 用 **PCA 方差** 定位非因果特征；⑦ **Generative Trajectory Policies (GTP)** 统一 **扩散／流／一致性** 生成策略的 ODE 框架；⑧ **Gradient‑based RL‑after‑next‑token** 的 **数学证明**；⑨ **Boundary‑Guided Policy Optimization** 为 **dLLM** RL 设计 **线性‑等价** 下界；⑩ **Reinforced SMC** 将 **序贯蒙特卡罗** 与 **最大熵 RL** 结合。 |

> 以上分组并非互斥，同一篇论文可能跨多个主题（如 **AER** 同时涉及 RL 与 LLM 推理），已在对应章节进行交叉说明。

---

## Ⅱ. 代表性工作深度解读  

下面挑选 **每个热点方向的 2–3 篇最具创新性或实验影响力的论文**，详细阐述其贡献、核心方法、实验对象与评测结果。

### 1. LLM 训练、对齐与推理增强  

| 编号 | 论文 | 关键贡献 |
|------|------|----------|
| **[9]** | **Revisiting Entropy Regularization: Adaptive Coefficient Unlocks Its Potential for LLM Reinforcement Learning** | 提出 **Adaptive Entropy Regularization (AER)**：①难度感知系数分配；②锚定初始目标熵；③全局系数自适应调节。实验在多数学推理基准上显著提升 **准确率** 与 **探索度**，缓解了传统熵正则化对系数敏感的缺陷。 |
| **[44]** | **ENIGMA: The Geometry of Reasoning and Alignment in Large‑Language Models** | 将 **策略对齐** 视为在 **信息流形** 上的方向移动，引入 **Group‑Relative Policy Optimisation (GRPO)**、**SAMI‑style 对称 InfoNCE** 与 **Sinkhorn OT 正则**，实现 **跨任务推理 + 对齐 + 鲁棒性** 的统一优化。实验证明小模型（1 B）在 **Sufficiency Index** 辅助下收敛更稳，性能超 GRPO 基线。 |
| **[76]** | **QeRL: Beyond Efficiency – Quantization‑enhanced Reinforcement Learning for LLMs** | 将 **NVFP4 4‑位量化** 与 **LoRA** 融合，显著降低 RL 采样阶段的显存消耗（单卡可训练 32 B LLM），并通过 **量化噪声提升策略熵**，实现 **1.5×** 采样加速、以及在 **GSM8K、MATH‑500** 上超越 16‑bit LoRA 与全参数微调。 |
| **[60]** | **How Reinforcement Learning After
