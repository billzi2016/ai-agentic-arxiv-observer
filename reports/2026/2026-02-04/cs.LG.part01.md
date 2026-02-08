# 2026-02-04 · cs.LG · Part 1/1

> 论文数：161 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑04 cs.LG 当日研究动态报告  

**统计**：本日共 161 篇论文，涵盖 **可解释性、联邦学习、扩散生成、评估指标、信息论、最优传输、微分方程学习、图与多模态基础模型、LLM 推理与安全、模型压缩与量化、稀疏训练、鲁棒性验证、以及多项新颖方法** 等热点方向。下面按主题进行归类、概括每篇工作的核心贡献、方法要点、实验范围，并提供面向非专业读者的简要科普说明。  

---

## 1️⃣ 可解释性与联邦学习  

| # | 论文 | 核心贡献 & 方法 | 任务/实验 | 科普要点 |
|---|------|----------------|-----------|----------|
| 1 | **Federated Concept‑Based Models: Interpretable models with distributed supervision** | 将 **Concept‑based Models (CMs)** 与 **Federated Learning (FL)** 结合，提出 **F‑CMs** —— 在跨机构共享概念标签的同时保持隐私。方法通过在服务器端聚合概念级信息，并在客户端动态增删概念集合，以适配概念集合的演化。 | 在多个真实数据集上对比全概念监督、非自适应联邦基线，展示准确率与概念干预效果几乎不降，且在没有本机构概念时仍能进行可解释推断。 | 传统深度模型像“黑盒”，CMs 让模型的每一步决定都有对应的可解释概念；F‑CMs 让不同医院或公司共享这些概念而不泄露原始数据。|
| 12 | **Generative Neural Operators through Diffusion Last Layer** | 为 **Neural Operator**（学习 PDE 映射的模型）加入 **Diffusion Last Layer (DLL)** 作为概率输出头。DLL 在系数空间上建模低秩扩展的 **Karhunen‑Loève** 系数，并利用条件扩散对系数进行生成。 | 在随机迫动的 PDE 基准上评估分布匹配、在长时滚动预测任务上比较误差增长与不确定性估计。 | 神经算子原本只能给出单一确定解，DLL 让它们输出一系列可能的解并量化不确定性，类似给天气预报提供“置信区间”。|
| 13 | **Training Data Efficiency in Multimodal Process Reward Models** | 通过理论分析发现 **MPRM**（多模态过程奖励模型）训练时信息主要来自 “正负步骤比例” 与 “正步骤标签可靠性”。提出 **Balanced‑Information Score (BIS)**，在不增加标注成本的前提下挑选训练子集。 | 在 InternVL2.5‑8B 与 Qwen2.5‑VL‑7B 两个视觉‑语言骨干上，使用仅 10% 数据即可匹配全数据表现，优于随机抽样 4.1% 相对提升。 | 训练大模型常需要海量数据，BIS 像“挑选最有价值的标签”，让模型用更少的数据学得更好。|
| 15 | **BPDQ: Bit‑Plane Decomposition Quantization on a Variable Grid for Large Language Models** | 设计 **Bit‑Plane Decomposition Quantization (BPDQ)**：通过把每个权重量化为若干比特平面并使用二阶 Hessian 信息迭代优化，可在 **2‑bit** 量化下把 72‑B 参数的 Qwen2.5‑72B 在单卡 RTX 3090 上运行，保持 83.85% 的 GSM8K 正确率。 | 对比 4‑bit PTQ 与 2‑bit BPDQ，展示在显存受限设备上大幅提升可部署性。 | 传统量化只把数值映射到固定的格子，BPDQ 让格子随权重形状而变，像在“自适应网格”上压缩，效果更好。 |
| 16 | **Topology‑Aware Revival for Efficient Sparse Training** | 一次性后复活（**Topology‑Aware Revival, TAR**）在静态稀疏训练后，重新分配少量预算并在每层随机激活少量被剪掉的连接，随后保持该稀疏结构不变。 | 在 SAC 与 TD3 连续控制任务上提升最高 **+37.9%** 收益，且超过动态稀疏训练基线 **+13.5%**。 | 稀疏训练像是“先把不重要的枝剪掉”，但早期剪枝可能误伤关键枝，TAR 在关键时刻“重新长出”一点枝，提升稳健性。 |
| 51 | **Forget to Generalize: Iterative Adaptation for Generalization in Federated Learning** | 提出 **Iterative Federated Adaptation (IFA)**：训练分代（generation）后随机或仅重初始化后层参数，使模型“忘记”局部最优并重新进化，从而缓解非 IID 客户端导致的泛化下降。 | 在 CIFAR‑10、MIT‑Indoors、Stanford‑Dogs 三个跨域数据集上平均提升 **21.5%** 准确率。 | 类似于“每隔一段时间让模型重新学习”，帮助在不同用户设备间保持通用能力。 |

**共性**：这些工作均聚焦 **模型可解释性、跨域/分布式学习以及资源受限的高效训练**，通过 **概念层次信息聚合、信息论衡量、结构化稀疏恢复** 等手段提升 **透明度、隐私保护和算力适配**。  

**差异**：  
- 1 与 12/13/15/16/51 分别从 **解释/概念、概率输出、数据筛选、量化、稀疏复活、迭代遗忘** 四个独立维度切入。  
- 1 侧重 **跨机构概念共享**（联邦解释），12/13/15 关注 **模型输出的概率/不确定性**，16 与 51 则针对 **模型结构稀疏化** 的训练技巧。  

---

## 2️⃣ 扩散模型（Diffusion）与生成  

| # | 论文 | 核心贡献 & 方法 | 任务/实验 | 科普要点 |
|---|------|----------------|-----------|----------|
| 2 | **CORE: Context‑Robust Remasking for Diffusion Language Models** | 在推理阶段通过 **Context‑Robust Remasking (CORE)** 检测“上下文脆弱” token：对目标 token 所在上下文进行有针对性遮罩，看概率变化是否大。把最不稳的 token 重新采样，形成鲁棒优化目标。 | 8B LLaDA‑Base 在推理推理基准上提升 MBPP **+9.2%**，对代码与推理任务均有提升。 | 传统扩散语言模型在生成早期会“盲目自信”，CORE 让模型先“尝试删除”上下文，确认哪些词真正可信。|
| 8 | **Learning to Reason in 13 Parameters** | 将 **TinyLoRA** 极度压缩 LoRA 适配器至 **13 个 bf16 参数**（仅 26 Byte），在 Qwen2.5‑8B 上通过 **RL** 训练，仍能在 GSM8K 达 **91%** 正确率。展示 **1‑rank LoRA** 已非必要，甚至 **rank = 1** 也可实现。 | 在 GSM8K、AIME、AMC、MATH500 等数学推理基准上均保持 **≈90%** 的性能提升。 | LoRA 以前像是“给模型装上可调节的外挂”，TinyLoRA 把外挂压到极小，只用几条指令就能让模型推理。|
| 43 | **Theory of Speciation Transitions in Diffusion Models with General Class Structure** | 给出 **speciation transition**（生成过程在何时“决定”属于某类）的通用理论，使用 **Bayes 分类、自由熵差** 表征转变时间，可覆盖非均值可分的混合分布（如一维 Ising、协方差不同的高斯）。 | 通过两类解析模型验证理论；提供离散时间的 speciation 时间公式。 | 之前只知道“高斯混合”会在某个噪声水平分支，本文把此现象推广到更广泛的 **类结构**，帮助设计更可靠的生成过程。|
| 45 | **EMA Policy Gradient: Taming Reinforcement Learning for LLMs with EMA Anchor and Top‑k KL** | 在 RLHF 中加入 **EMA（指数移动平均）anchor** 代替固定 anchor，且使用 **Top‑k KL** 估计让 KL 计算在采样子集上更准确且可调。 | 对 Qwen‑1.5B、Qwen‑3B 在数学推理（OlympiadBench）和检索增强问答（HotpotQA 等）上分别提升 **+3.1%** 与 **+16.4%**。 | 类比深度 Q‑学习中使用的 “目标网络”，EMA‑anchor 让策略更新更平稳。Top‑k KL 让正则更贴近真实分布。|
| 48 | **Mixture of Masters: Sparse Chess Language Models with Player Routing** | 将 **Mixture‑of‑Experts (MoE)** 融入棋类语言模型，每个小专家对应一个世界级棋手风格，使用 **learnable gating** 根据局面自动路由。 | 与 Stockfish 对弈时超越单一专家模型与基线 GPT。 | 类似于在棋盘上“切换教练”，每步都找最匹配的棋手风格来下子。|
| 49 | **RASA: Routing‑Aware Safety Alignment for Mixture‑of‑Experts Models** | 对 MoE 进行安全对齐：先识别在 **jailbreak** 时被激活的 **Safety‑Critical Experts**，仅在固定路由下对它们微调，防止通过路由绕过安全。 | 在两种 MoE 架构与多种 jailbreak 攻击上实现几乎 **100%** 的鲁棒性，同时保持 MMLU、GSM8K、TruthfulQA 水平。 | 通过“只修理被利用的老师”，避免整体模型被“换老师”逃避安全检查。|
| 59 | **QUATRO: Query‑Adaptive Trust‑Region Policy Optimization for LLM Fine‑tuning** | 直接在 RLHF 中实现 **Exact Trust‑Region**（不再使用经验性的 KL 剪切），并对每个查询自适应约束强度，得到更明确的优化目标和梯度控制。 | 在数学推理基准上展示更平稳的训练曲线，尤其在 **policy staleness** 与 **大学习率** 下依旧收敛。 | 把 “不让模型跑太远” 的安全围栏写成数学公式，让训练不再靠经验调参。|
| 63 | **Rethinking the Design Space of Reinforcement Learning for Diffusion Models** | 对比 **policy‑gradient**, **likelihood estimator**, **sampling scheme** 三大要素，发现 **ELBO‑based模型似然估计**（仅用最终样本）是提升 RL 效率的关键，远超改动复杂的奖励函数。 | 在 SD 3.5‑Medium 上对多项视觉基准提升 **GenEval** 从 0.24→0.95，显著节约 GPU 费用。 | 将 **“先算好似然再帮模型学”** 视作最重要的技巧，像是先把“答案的真实性”算准，再教模型怎么生成。|
| 84 | **Dynamical Regimes of Multimodal Diffusion Models** | 用 **耦合 Ornstein‑Uhlenbeck** 过程建模多模态扩散，揭示 **同步间隙 (synchronization gap)**：不同模态的谱模式在逆向生成时会在不同时间收敛，解释多模态生成的失步现象。 | 在 MNIST 多模态实验中验证 speciation 与 collapse 时间的预测。 | 解释了为什么在多模态文本‑图像生成时，图像细节往往“滞后”文字的原因。|
| 102 | **Temporal Pair Consistency for Variance‑Reduced Flow Matching** | 在 **Flow Matching** 目标上引入 **Temporal Pair Consistency (TPC)**：在同一概率路径上两时刻的速度预测进行配对约束，理论上形成二次轨迹正则，显著降低梯度方差。 | 在 CIFAR‑10、ImageNet 上对比基线实现 **更低 FID** 与更少迭代次数。 | 把“画线的两头要对齐”写进训练，让模型在整个生成过程更平滑。|
| 155 | **Duality Models: An Embarrassingly Simple One‑step Generation Paradigm** | 采用 **“一输入双输出”** 结构：同一输入同时预测 **velocity vₜ** 与 **flow‑map uₜ**，把多步目标的几何约束映射到每个样本上，避免多目标训练的预算分割。 | 在 ImageNet 256 上使用 679 M 参数 Diffusion Transformer，2 步即可得到 **FID 1.79**（SOTA）。 | 相当于让模型一次性学会 “我该往哪走”和 “从哪里来”，一步完成多步推演。|

**共性**：全体聚焦 **扩散模型的推理鲁棒、训练效率、跨模态协同以及安全对齐**，通过 **上下文敏感重掩码、概率评估、信息论分析、结构化稀疏/路由** 等手段提升生成质量与安全性。  

**差异**：  
- 2、45、63、84 侧重 **推理阶段的修正与评估**；  
- 8、48、49、59、155 关注 **模型架构/路由的创新**（极端低参数、专家路由、信任区间）；  
- 12、13、15、16、51、43、102 则在 **量化、稀疏、信息论或变分框架** 上提供系统性理论与实践。  

---

## 3️⃣ 评估指标、系统效率与公平性  

| # | 论文 | 核心贡献 & 方法 | 任务/实验 | 科普要点 |
|---|------|----------------|-----------|----------|
| 3 | **Rethinking Perplexity: Revealing the Impact of Input Length on Perplexity Evaluation in LLMs** | 引入 **LengthBenchmark**：显式把 **输入长度**、评估协议（直接累计 vs 固定窗口滑动）以及系统成本（延迟、显存）纳入评估框架，展示不同长度导致的 **perplexity 偏差**（短句滑动窗口高估、长句累积低估）。 | 在多种 LLM（全精度与量化）上评测，验证 **滑动窗口** 对短输入有系统性膨胀。 | 类比“考试时只看最后几题会误导整体成绩”，提醒使用 perplexity 时要关注 **上下文规模**。|
| 4 | **Supervised Learning as Lossy Compression: Characterizing Generalization and Sample Complexity via Finite Blocklength Analysis** | 把学习视作 **有损压缩**，使用 **有限块长信息论** 计算 **样本复杂度下界**，区分 **过拟合项** 与 ** inductive‑bias mismatch**，并将过拟合拆解为已有信息论与稳定性指标的统一形式。
