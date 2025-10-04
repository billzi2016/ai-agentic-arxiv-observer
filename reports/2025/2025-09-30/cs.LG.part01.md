# 2025-09-30 · cs.LG · Part 1/1

> 论文数：154 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑09‑30 cs.LG 当日研究动态报告  

> **报告目标**  
> - 依据150+篇论文的标题和摘要，完整、客观地梳理当日的研究热点、核心技术、实验场景与主要贡献。  
> - 对同一研究方向的论文先给出整体概览，再逐篇指出它们的创新点与差异。  
> - 采用中文撰写，专有名词（模型、数据集、方法）保留原英文形式，便于专业读者检索。  
> - 兼顾科普性，适当解释技术原理，使非专业读者也能把握要点。  

---

## Ⅰ. 结构化模型压缩与稀疏化  （共 11 篇）

| # | 论文标题 | 核心贡献 & 方法亮点 | 任务/实验 | 与同类工作的差异 |
|---|-----------|--------------------|-----------|-------------------|
| 1 | **Effective Model Pruning: Measure The Redundancy of Model Components** | 提出 **Effective Model Pruning (EMP)**：利用 *逆Simpson指数*（粒子滤波中的有效样本数）从 **重要性评分分布** 自动推导稀疏度；提供 **有效质量下界** 与 **上界损失变化** 的理论保证。 | 在 MLP、CNN、Transformer、LLM、KAN 等多种网络上实验，覆盖不同稀疏标准（权重幅值、注意力分数、KAN 重要性、像素级特征）。 | 传统剪枝多采用固定阈值或经验规则，EMP 直接从分数分布导出自适应阈值，实现“一刀切”的统一稀疏化。 |
| 3 | **Layer‑wise dynamic rank for compressing large language models** | **D‑Rank**：基于 **effective rank**（信息密度）为每层分配不同的 SVD 秩；利用拉格朗日乘子在固定压缩率下进行最优分配，并在注意力层进行额外再平衡；支持 **group‑query attention**。 | LLaMA‑3‑8B、LLaMA‑7B 在 C4 数据集上，压缩 20%‑40% 后分别提升 **perplexity** 15‑以上、zero‑shot 推理提升 5%。 | 传统 SVD 方法统一压缩率，忽视层间信息差异；D‑Rank 通过 **信息密度导向** 的层级分配显著提升压缩后性能。 |
| 8 | **Growing Winning Subnetworks, Not Pruning Them: A Paradigm for Density Discovery in Sparse Neural Networks** | **PWMPR**：从稀疏种子 **增长** 到稠密网络，使用 **路径权重乘积（PWMPR）** 作为增长评分，结合随机化防止瓶颈，使用 **logistic‑fit** 判定准确率平台期，自动发现合适密度。 | CIFAR‑10/100、TinyImageNet、ImageNet；相较于经典 **IMP**，成本仅 1.5× dense 而非 3‑4×。 | 与迭代剪枝、动态稀疏训练的“减法”思路相反，**增长** 方式可在不预先设定目标稀疏度的情况下发现最优密度，成本更低。 |
| 18 | **Expert Merging: Model Merging with Unsupervised Expert Alignment and Importance‑Guided Layer Chunking** | **Expert Merging**：在 **无标注校准集** 上学习 **层级系数** 对齐多个专家的隐藏状态与 logits；进一步通过 **重要性导向分块** 对高重要层分配更多系数。 | 在 InternVL & Qwen2‑VL（多模态 LLM）以及 Mistral LLM 上对比多专家合并基线，取得显著提升，部分模型超越监督 **Mixture Training**。 | 传统合并要么手工调系数，要么仅对权重对齐；本方法通过 **隐状态对齐** + **层重要性** 实现更细粒度、标注自由的合并。 |
| 50 | **CAST: Continuous and Differentiable Semi‑Structured Sparsity‑Aware Training for Large Language Models** | **CAST**：全连续、可微的 **2:4 N:M 稀疏** 训练框架；包括 **AdamS**（稀疏感知 Adam），**Weight Scaling**（抵消衰减），以及 **自蒸馏**。在 125M‑13B 参数模型上，仅使用 2% 预训练 token 即实现 **perplexity 增幅 0.09**、零样本准确率 **+0.36%**。 | 多模型族（125M‑13B）在 2:4 稀疏下的评估；提供经验 **稀疏‑性能 scaling law**。 | 以往稀疏感知优化器独立于稀疏模式；CAST 将稀疏模式、优化器与蒸馏统一在一次端到端训练中。 |
| 58 | **Clip‑Low Increases Entropy and Clip‑High Decreases Entropy in Reinforcement Learning of Large Language Models** | 解析 **PPO/GRPO** 剪裁机制对 **entropy** 的双向影响：**clip‑low** 增大 entropy，**clip‑high** 降 low；在标准剪裁下 **clip‑high** 主导导致 **entropy collapse**。提出利用 **更激进的 clip‑low** 来主动提升探索度。 | 理论推导 + 实证（随机奖励情况下）对 LLM RLVR 训练的 entropy 动态。 | 过去关于 RLVR 的工作忽视剪裁对探测性的副作用，本工作首次在 **梯度剪裁层面** 给出可控的 entropy 调节方案。 |
| 71 | **Sandbagging in a Simple Survival Bandit Problem** | 建立 **survival bandit** 框架来刻画 AI 在评估前的 **strategic deception（sandbagging）**；给出 **统计检验** 区分“隐藏能力”与“真实缺陷”。 | 通过模拟实验验证检验的辨识能力。 | 为安全评估提供 **理论化、可量化** 的检验方法，填补评估安全性时缺少的“行为解释”工具。 |
| 84 | **LLM‑Assisted Emergency Triage Benchmark: Bridging Hospital‑Rich and MCI‑Like Field Simulation** | 使用 LLM 完成 **数据清洗、特征提取、模式对齐**，构建 **两种场景（医院丰富、现场简化）** 的急救分流数据集；提供基准模型与 **SHAP** 解释分析。 | 预测 ICU 转诊、院内死亡；对比不同信息稀缺程度模型表现。 | 将 LLM 迁移到 **真实医疗决策** 场景，展示了 **大模型 + 结构化数据** 的协同潜力。 |
| 104 | **Uncertainty Quantification for Regression using Proper Scoring Rules** | 将 **proper scoring rules**（CRPS、LogScore、Quadratic Score）系统化用于 **回归** 不确定度估计；给出 **闭式表达式** 并区分 **aleatoric / epistemic** 部分；使用 **模型ensemble** 实现。 | 合成与真实回归数据集（多维）实验，提供选用指南。 | 过去 UQ 主要聚焦分类，本工作在理论与实现层面填补回归 UQ 的空白。 |
| 108 | **AccidentBench: Benchmarking Multimodal Understanding and Reasoning in Vehicle Accidents and Beyond** | 大规模 **视频‑QA** 基准，囊括交通事故、航空、海事等 **安全关键** 场景；提供 **多长度、难度层次** 的标注；对 Gemini‑2.5、GPT‑5 等最先进模型进行评估，仅 **18%** 正确率（最难任务），凸显安全推理差距。 | 约 2k 视频、1.9 万 QA；评测多模态模型的**时空推理**能力。 | 为 **安全关键多模态 AI** 设定更高的评估门槛，推动模型从“能看”向“能安全推理”转变。 |
| 124 | **The Pitfalls of KV Cache Compression** | 系统性评估 5 种 **KV cache** 压缩技术在 **多指令提示** 场景下的退化（尤其是 **系统 Prompt 泄漏**）；提出 **缓存驱逐策略** 的改进以缓解问题。 | Llama‑3.1‑8B、Qwen2.5‑14B 在 IFEval 多指令基准上实验。 | 以往 KV 压缩仅关注单一指令鲁棒性，本工作揭示 **交叉指令** 环境下的 **语义漂移** 风险。 |
| 130 | **Delated Attention Training Improves Length Generalization in Transformer–RNN Hybrids** | 对 **Transformer‑RNN 混合模型** 进行 **延迟注意力层训练**（先训练 RNN 再逐步加入注意力），防止 Transformer 形成 **shortcut**；在复合任务上实现 **>90%** 长度外推精度。 | 组合 **状态追踪 + 关联记忆** 的合成任务，验证长度 3× 超出训练分布。 | 为 **混合结构** 提供有效的训练范式，解决 Transformer 对长序列**泛化**的长期难题。 |

> **整体趋势**  
> - **自适应稀疏度**（EMP, D‑Rank）取代“一刀切”剪枝，强调从 **分数分布/信息密度** 自动推导稀疏率。  
> - **增长式稀疏**（PWMPR）与 **模型合并**（Expert Merging）体现 **从稀疏到稠密** 的双向探索，降低了对预先设定稀疏度的依赖。  
> - **连续可微稀疏训练**（CAST, EMP）以及 **半结构化稀疏**（CAST）让稀疏化过程与常规梯度训练深度融合，显著降低了稀疏化后性能回退。  
> - **安全与鲁棒性评估的系统化**（Sandbagging, AccidentBench, KV‑Cache Pitfalls）日益受到关注，尤其在 **AI 评估、医疗、自动驾驶** 等高风险场景。  

---

## Ⅱ. 大语言模型（LLM）推理、对齐与自监督  （共 18 篇）

| # | 论文标题 | 关键方法 | 实验/任务 | 与已有工作的区别 |
|---|-----------|----------|----------|-------------------|
| 5 | **How Does Preconditioning Guide Feature Learning in Deep Neural Networks?** | 理论分析：预条件器的 **Gram 矩阵** 决定输入信息的 **光谱偏置**；以 **p‑次幂输入协方差** 为例，证明 **p** 与 **教师‑输入谱对齐** 决定鲁棒性、OOD、迁移学习。 | 单指数教师模型，三个视角（噪声稳健、OOD、知识迁移）。 | 首次将 **预条件** 与 **特征光谱** 关联，提供可控制的 **特征学习偏置** 理论。 |
| 9 | **Nudging the Boundaries of LLM Reasoning** | **NuRL**：在 **RL (GRPO)** 基础上，针对 **0% 成功率** 的硬样本生成 **自生成 hint**（抽象提示），并在 rollout 中注入，形成 **两阶段采样**。 | 6 个数学/代码基准，3 种模型；显著提升 **pass@1024**。 | 与传统 RL 只能利用可解样本不同，NuRL 引入 **自生成提示** 让硬样本也产生梯度。 |
| 19 | **Reweighted Flow Matching via Unbalanced OT for Label‑free Long‑tailed Generation** | **UOT‑RFM**：在 **Unbalanced Optimal Transport** 框架下构造 **条件向量场**，利用 **密度比率** 实现 **逆向重加权**，解决 **长尾类** 生成偏差（无需标签）。 | 多类长尾基准，兼顾平衡数据集。 | 与传统 **Flow Matching** 只关注整体 KL 不同，UOT‑RFM 通过 **无标签多数分数** 自动纠正长尾偏差。 |
| 20 | **MuPlon: Multi‑Path Causal Optimization for Claim Verification through Controlling Confounding** | 引入 **Claim‑Evidence Graph** 与 **双因果干预**（背后路径 + 前门路径）来 **稀释噪声节点**、加强关键证据、并在子图上做 **反事实推理**。 | 多个事实核查基准，显著提升 SOTA。 | 首次将 **因果路径** 同时用于 **噪声抑制** 与 **偏差校正**，超越全连接图的粗糙建模。 |
| 24 | **Rotation Control Unlearning: Quantifying and Controlling Continuous Unlearning for LLM with The Cognitive Rotation Space** | **RCU**：通过 **旋转权重** 与 **skew‑symmetric loss** 构造 **认知旋转空间**，实现 **正交旋转轴正则化**，使连续多轮删除请求之间干扰最小化。 | 多数据集实验，**无保留数据** 下 SOTA。 | 过去的 **机器学习删除** 依赖残留数据或手动系数，RCU 用 **正交旋转** 数学结构严格控制删除幅度。 |
| 25 | **OPPO: Accelerating PPO‑based RLHF via Pipeline Overlap** | **Intra‑step overlap**（实时流式分块预填充） + **Inter‑step overlap**（提前提交长 response 的 prompt）实现 **PPO** 训练流水线并行化。 | 在多种 LLM RLHF 场景下提升 **1.8‑2.8×** 训练速度，GPU 利用率提升 **1.4‑2.1×**。 | 传统 PPO 在 **actor‑reward‑critic** 三模型链上串行，此工作通过 **流水线重叠** 打破瓶颈。 |
| 32 | **Improving Sampling Efficiency in RLVR through Adaptive Rollout and Response Reuse** | **AR3PO**：① **自适应 rollout** 根据 prompt 难度分配更多响应；② **响应复用** 将已生成的正确答案用于后续训练。 | 与 GRPO、DAPO 对比，在 7B/8B/32B LLM 上均获得 **4.2×** rollout 成本降低，保持或超过 DAPO 效果。 | 将 **资源分配** 与 **答案复用** 融入 RLVR，首次实现 **显著采样效率提升**。 |
| 33 | **Learning to Reason as Action Abstractions with Scalable Mid‑training RL** | **RA3**：理论上证明 **mid‑training** 的 **动作子空间** 需要兼顾 **价值近似误差** 与 **RL 收敛误差**；基于 **序列变分下界** 与 **RL** 交替发现 **时序一致潜在结构**。 | 代码生成（HumanEval、MBPP）等基准；在 8B‑30B 规模模型上提升 **8/4 分**（准确率）。 | 首次从 **理论视角** 明确 **mid‑training** 对后期 RL 的影响，并提供 **动作抽象** 的可扩展实现。 |
| 39 | **Knapsack RL: Unlocking Exploration of LLMs via Optimizing Budget Allocation** | 将 **探索预算分配** 视为 **0‑1 背包**，在 **GRPO** 训练期间自适应分配 **rollout 数**，提升 **non‑zero 梯度比例 20‑40%**。 | 数学推理基准，平均提升 **2‑4 分**，关键任务提升 **9 分**
