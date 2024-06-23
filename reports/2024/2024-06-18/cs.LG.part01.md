# 2024-06-18 · cs.LG · Part 1/1

> 论文数：78 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑06‑18 cs.LG 每日研究动态报告**  
（共 78 篇论文，约 9 千字）  

---

## 一、整体热点概览

| 方向 | 关键关键词 | 代表性论文 (数量) | 研究趋势 |
|------|-----------|------------------|----------|
| 大语言模型（LLM）对齐、RLHF 与偏好学习 | Preference Optimization, RL‑LOW, GW‑MoE, ArmoRM, BPO | 5 | 从离线偏好数据向**在线、信任域**的对齐迁移；对 **奖励模型可解释性** 与 **隐私保护** 的关注日益增强。 |
| 大模型效率、压缩与结构创新 | TroL, BinaryMoS, LayerMerge, Mixture of Scales, Parallelized MLP‑Mixer | 6 | 通过 **层遍历、分层二值化、专家混合** 等手段在 **参数量/推理速度** 与 **性能** 之间寻找更佳平衡；同時探索 **对称性破缺** 对模型表现的理论意义。 |
| Transformer 与 MLP‑Mixer 理论化 | Hierarchical Associative Memory, Parallelized MLP‑Mixer, Demystifying Recency Heuristic | 3 | 将 **Hopfield 网络**、**关联记忆** 与 **注意力替代** 统一到理论框架；对 **TD 学习的时间递归** 进行严谨证明。 |
| 强化学习（RL）探索、元学习与离线学习 | Approximate Sampling + FGTS, More Efficient Randomized Exploration, RL‑LOW, Meta‑RL Memory Sequence, Discovering Minimal RL Environments | 5 | **近似采样** 与 **感知信任域** 成为提升深度探索的核心；离线 RLHF 与 **指数收敛** 的实例依赖下界首次出现。 |
| 时间序列、层次预测与多尺度 Forecasting | ARIMA→Transformers, GMP‑AR, SAGDFN, TDDPM, TSI‑Bench | 5 | 深度模型（尤其 **PatchTST**）在噪声、稀疏医用信号上显著超越传统模型；**层次消息传递** 与 **自适应对齐** 成为提升精度的关键。 |
| 图神经网络（GNN）可扩展性、异构性与多标签特征选择 | Access‑MFS, SAGDFN, Heterophilic Snowflake, Multi‑label GNN datasets, Influence Maximization via Graph Neural Bandits | 5 | 大规模 **千节点图** 通过 **自适应扩散** 与 **稀疏采样** 获得可伸缩性；对 **异质图**（非同质、异构）建模的理论假设首次系统化。 |
| 联邦学习、隐私与安全 | SFedCA, FedMpa, UIFV, Federated Diffusion, Privacy‑Preserving FL in Medical Imaging | 5 | **主动客户端选择**、**跨子图特征传播** 与 **梯度/特征泄露** 的风险评估成为重点；针对 **生成模型** 的联邦训练实现了 **高效参数压缩**。 |
| 模型压缩、二值化与稀疏激活 | BinaryMoS, LayerMerge, MOYU理论, Attention BarrierNet (ABNet) | 4 | **混合尺度二值化** 与 **层合并 + 剪枝** 在保持模型精度的前提下实现显著推理加速；对 **大模型激活过度**（MOYU）进行理论剖析。 |
| 对抗鲁棒性、后验解释与可信 AI | MaskPure, NoiSec, Dissecting Adversarial Robustness, PACE, Villain‑RL (Go AI) | 5 | **随机噪声净化** 与 **噪声特征检测** 成为跨模态防御的共同思路；对 **大模型解释** 要求提出 **多层次、稀疏、可置信** 等新准则。 |
| 自监督、数据增强、少样本学习 | LATAD, VIRL, Contrastive Learning for Anomaly Detection, In‑Context Learning of Energy Functions, TDDPM (diffusion) | 5 | **可学习的数据增强** 与 **跨模态预训练** 为 **少数据** 场景提供了新突破。 |
| 其它理论与方法创新 | SCORE (1D Reparam), Demystifying Recency Heuristic, Generalization for Mixing Processes, Fast Rates for Bandit PAC, Variational Diffusion Distillation (VDD) | 5 | 通过 **维度压缩**、**延迟在线‑PAC 转换**、**多臂带噪** 等技术提升 **样本效率** 与 **收敛速率**。 |

> **总体趋势**：  
> 1. **从离线向在线、从全局向局部** 的对齐与探索策略不断深化。  
> 2. **模型规模与算力的矛盾** 促使层遍历、二值化、专家混合等“**结构重构**”技术快速迭代。  
> 3. **安全、隐私与可解释性** 已不再是边缘议题，而是所有新方法的必备评估项。  
> 4. **跨模态、跨任务的自监督** 与 **少样本预训练** 成为提升实际应用适配性的关键手段。  

下面对每篇论文做 **分组 + 详细解读**，兼顾 **核心贡献、技术要点、实验验证与潜在应用**，并在每个小节末提供 **简明科普说明**，帮助非专业读者快速把握要点。

---

## 二、LLM 对齐、偏好学习与人类反馈（RLHF）

| 编号 | 论文 | 关键贡献 | 方法要点 | 实验/结果 | 科普要点 |
|------|------|----------|----------|-----------|----------|
| **[1]** | **BPO: Staying Close to the Behavior LLM Creates Better Online LLM Alignment** | 首次提出 **在线偏好优化**（online Preference Optimization）在 **信任域**（trust‑region）内进行，确保学习模型保持与收集数据的 **行为 LLM**（行为模型）相近 | - 通过**行为 LLM**产生在线偏好样本<br>- 在**BPO** 中构造**距离约束**（trust region）使得更新步长受限 | 在 TL;DR、Anthropic Helpfulness 两大任务上，离线基线从 **72.0%→80.2%**、**82.2%→89.1%**（win‑rate）显著提升；仅增加一次在线收集即可 | 对齐 LLM 就像让学生在老师的“监督范围”内练习，既能利用新数据，又不至于跑偏。 |
| **[5]** | **On the Exponential Convergence for Offline RLHF with Pairwise Comparisons** | 提出 **RL‑LOW**（RL with Locally Optimal Weights），在 **离线人类反馈** 环境中实现 **指数收敛** 的 **简单 regret** 限制；给出 **实例依赖下界**，匹配上界 | - 将隐式奖励建模为 **线性函数**<br>- 设计 **局部最优权重** 更新规则<br>- 扩展到 **(ε,δ)-差分隐私**，硬度参数 H 不随 n 增大而改变 | 理论上证明 **exp(−Ω(n/H))** 收敛；在合成数据与真实对齐任务上实验验证收敛快于传统 **O(1/√n)** 方法 | 类比为“只要收集足够多的用户比较，就能很快找出最优决策”。 |
| **[22]** | **GW‑MoE: Resolving Uncertainty in MoE Router with Global Workspace Theory** | 针对 **MoE** 中路由不确定性（多个专家分数相近）引入 **全局工作空间理论**（GWT），在微调阶段 **广播不确定 token**，让其学习跨专家知识，无额外推理开销 | - 识别 **不确定 token**<br>- 在微调期间将其复制至 **全部 expert**，共享梯度<br>- 不改变正式推理结构 | 在 650M、8B 参数模型上，六大任务（文本分类、QA、摘要、代码生成、数学）均显著提升；对路由不确定性指标有明显降低 | 想象一次“全体专家一起讨论”后再决定，以避免单一专家导致的错误。 |
| **[67]** | **Interpretable Preferences via Multi‑Objective Reward Modeling and Mixture‑of‑Experts** | 首个 **可解释的奖励模型**（RM）：使用 **多维绝对评分**（honesty、verbosity 等）训练 **ArmoRM**，再用 **MoE** 根据上下文自动挑选最相关维度 | - 采集 **多目标绝对评分** 数据<br>- 训练 **ArmoRM** 预测每个维度的分数<br>- **MoE** gating 网络在推理时选择维度 | 在 RewardBench 上超越 **LLM‑as‑judge (GPT‑4)**，并逼近更大模型 **Nemotron‑4 340B**；代码公开 | 类似让模型在“诚实度、简洁度”等多维尺度上“自我打分”，并在不同情境下突出最重要的尺度。 |
| **[67]**（续）| **ArmoRM‑Llama3‑8B** | 同上，展示 **Llama‑3 8B** 通过多目标 MoE 获得 SOTA 奖励模型 | 同上 | 同上 | 同上 |
| **[14]** | **VIRL: Volume‑Informed Representation Learning towards Few‑shot Manufacturability Estimation** | 将 **体积信息** 融入 **3D 几何编码器** 预训练，提升 **少样本制造可行性估计**（SM、AM、应力、碰撞）性能 | - 预训练阶段使用 **体积特征** 作为监督信号<br>- 采用 **LoRA** 与 **微调** 两种下游适配方式<br>- 引入 **静态/动态归一化** 机制 | 在四大制造指标上均显著提升；LoRA 在少数据时表现稳定、在大数据时超越全微调 | 想象让模型先“熟悉材料体积”，再用极少的真实仿真数据完成预测。 |

### 科普小结
- **偏好学习**：模型通过观察人类对答案的喜好（哪一个更好），学习“人类喜欢的答案”。  
- **在线 vs 离线**：离线只使用已有数据，在线则实时收集新数据，让模型不断“修正”。  
- **信任域**：像在老师的监督范围内写作，避免跑偏。  
- **可解释奖励**：把“好”拆成多个维度，让人更能理解模型为何给出高分。  

---

## 三、提升大模型效率与结构创新

| 编号 | 论文 | 关键贡献 | 方法要点 | 实验/结果 | 科普要点 |
|------|------|----------|----------|-----------|----------|
| **[9]** | **TroL: Traversal of Layers for Large Language and Vision Models** | 通过 **层遍历（Traversal of Layers）** 让 **1.8B‑7B** 小模型在 **token 级别** 重复利用已有层，等价于更深的网络 | - 在推理时 **前向传递** 中的每个 token 反复进入同一层多次（模拟“回顾”）<br>- **无需增加参数**，仅改前向算法 | 在多个视觉‑语言基准上，以 1.8‑7B 参数模型 **超越** 34B、110B 开源模型，逼近闭源 GPT‑4V | 把同一层当成“老师”，让每个词反复“听老师讲课”，从而提升理解深度。 |
| **[16]** | **Mixture of Scales: Memory‑Efficient Token‑Adaptive Binarization for Large Language Models** | 首创 **Token‑Adaptive 二值化**（BinaryMoS），使用 **多尺度专家** 为每个 token 动态生成缩放因子，显著提升二值化 LLM 的表达能力 | - 为二值权重加入 **多个 scaling expert**<br>- 在每个 token 处 **软融合** 这些 expert，得到自适应的 scale | 在多项 NLP 任务上跑出比 **2‑bit 量化** 更好、与 **静态二值化** 相当的性能，模型体积保持二值化水平 | 类似于让每个词“自选放大倍数”，即使权重只有 0/1 也能表达细腻含义。 |
| **[62]** | **LayerMerge: Neural Network Depth Compression through Layer Pruning and Merging** | 将 **卷积层+激活层** 同时 **剪枝+合并**，并通过 **动态规划** 求解最优层删选，使深度压缩获得比仅剪枝更佳的 **推理时延** 与 **精度** 折中 | - 目标函数兼顾 **路径长度** 与 **准确率下降**<br>- 通过 **DP** 在指数搜索空间中找到近似最优方案 | 在图像分类/生成任务上实现 **最高 4× 推理加速**，精度下降 ≤ 0.5% | 把“层”看成“公交线路”，把不常用的站点合并，跑得更快且不掉点。 |
| **[45]** | **Probabilistic Conceptual Explainers (PACE)** | 为 **Vision Transformers** 提供 **可信、层次化的概念解释**，基于 **贝叶斯变分** 对 **Patch Embedding** 分布建模 | - 用 **变分贝叶斯** 估计每个 patch 的概念分布<br>- 同时满足 **faithfulness、stability、sparsity、multi‑level、parsimony** 五大准则 | 在合成/真实图像上超越现有方法；可得到 **图像‑级、数据集‑级** 统一解释 | 把模型看成“画画的艺术家”，PACE 给出每块画布背后的“概念颜色”。 |
| **[43]** | **Learning diffusion at lightspeed (JKOnet\*)** | **JKOnet\*** 通过 **简化的二次损失** 学习 **扩散过程** 的 **势能、相互作用、内部能**，在 **样本效率**、**计算复杂度** 上均领先 | - 将 **JKO 方案** 的第一阶最优性条件转化为 **闭式解**（线性参数
