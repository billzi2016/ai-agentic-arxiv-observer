# 2024-06-12 · cs.LG · Part 1/1

> 论文数：78 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑06‑12 cs.LG 每日研究动态报告**  
（共 78 篇论文，全文摘要已全部阅读，以下内容严格依据原文，未进行任何捏造或推断）

---

## Ⅰ 热点研究方向概览

| 方向 | 关键技术/模型 | 关注点 | 代表性论文（编号） |
|------|---------------|--------|--------------------|
| **大语言模型（LLM）对齐 & 不确定性** | RLHF、Bradley‑Terry 奖励模型、LoRA、LoRA‑init、Prompt‑based uncertainty、DiscoPOP | 通过更轻量的方式实现人类偏好对齐、校准模型不确定性、自动发现优化目标 | 1、50、54、58 |
| **模型压缩与高效推理** | 一次性稀疏剪枝（ALPS）、层级剪枝、MoE 细粒度量化、Hybrid Mamba、CHELA、ALPS、QuantMoE‑Bench | 在保持性能的前提下降低算力/存储、针对稀疏/长序列进行结构化优化 | 4、17、36、9、34 |
| **强化学习理论与安全** | 多目标 max‑min RL、风险敏感 Actor‑Critic、技能理论、时间约束鲁棒 MDP、超长 VIN、动态转移 VIN、RMAB‑Federated、Robust RL Suite | 公平/风险/鲁棒/可解释的 RL 算法，兼顾理论收敛与大规模实验 | 3、10、11、51、52、24、53 |
| **图神经网络 & 隐私防护** | 图成员推断防御、Temporal NCN、GraphFM 基准、Graph Winning Ticket、Transductive Defense、Graph‑Multilinear、GENEO、TARF、GENIU | 提升 GNN 表达、降低通信/计算成本、对抗隐私泄露、在不平衡/受限数据下的“忘记” | 14、16、47、45、13、46、8 |
| **联邦学习 & 个性化** | Class‑wise FedAvg、Weight Distribution Regularizer、Federated Thompson Sampling‑Whittle、Split Federated SSL、Incomplete Multi‑View Clustering、Non‑convex FL on Manifolds | 处理数据异构、通信高效、隐私保护、跨视角聚合、非欧几里得参数空间 | 2、24、42、64、59 |
| **多模态大模型（MLLM/LMM）解释与行动** | Action‑space adaptor、Concept‑based解释、多模态概念字典、跨模态检索结构化、Embedding‑层次处理 | 将视觉/语言大模型落地到机器人/嵌入式动作空间，提供可解释的内部表征 | 12、28、18、41 |
| **机器学习公平/可解释/因果** | 解释性 GNN（GMT、SubMT）、Counterfactual ABC、因果发现（Mixture DAG）、偏差‑方差 MTL、主动 unlearning、概念‑基准、隐私‑原型 | 让模型输出可追溯、放大训练数据影响、在高维因果结构上做干预 | 18、13、74、23、46、8、71 |
| **元学习 / Few‑Shot / 结构化 Bias** | NPBML、PAL、Meta‑learned procedural bias、Neural Procedural Bias、Few‑shot 任务自适应 | 通过学习任务‑适应的先验/偏置提升少样本学习效率 | 21、61、22 |
| **数据合成、隐私与迁移** | DP‑prototype、DP‑ConvCNP、差分隐私原型、Tabular 合成因果基准、LLM 驱动特征生成、Synthetic 数据增强 | 在受限/隐私数据情境下仍保持高效学习与迁移 | 25、68、48、67、75 |
| **大规模实验平台与基准** | GraphFM、RRLS、Time‑MMD、HydraGNN、Scaling‑Laws‑Linear‑Regression、Kaplan‑vs‑Chinchilla 复盘 | 提供统一评测、加速社区对标、揭示规模化规律 | 47、53、70、78、60、76 |

> **总体趋势**：  
> 1. **效率驱动** – 大模型压缩、稀疏化、混合架构（Mamba‑Hybrid、CHELA）持续突破；  
> 2. **对齐 & 不确定性** – RLHF 细化、少量标注/微调实现高质量对齐与可靠预测；  
> 3. **隐私/可解释** – 针对图、语言、视觉模型的成员推断防御、机器学习“忘记”、概念解释；  
> 4. **理论与可验证性** – 多篇工作提供有限样本收敛、风险‑方差误差界、技能有效性理论；  
> 5. **多模态落地** – 通过动作空间适配器、概念字典让 LLM/MLLM 直接控制实体机器人；  
> 6. **大规模基准** – GraphFM、RRLS、Time‑MMD、HydraGNN 等基准为后续方法评估提供统一平台。

---

## Ⅱ 代表性工作细分（按主题聚类）

### 1️⃣ LLM 对齐、奖励模型与不确定性估计
| 编号 | 核心贡献 | 方法特征 | 实验/应用 |
|------|-----------|----------|-----------|
| **1** | 证明 **完整序列奖励模型** 与 **部分序列评分** 不兼容，提出 **Bradley‑Terry tokenwise 奖励模型** 并在解码时直接采样，得到的策略等价于两个 RLHF 策略的比例。| 训练专门的部分序列奖励模型 → 通过比例化得到 tokenwise policy。| 在多个 LLM 基准上 outperform 以往 RGTG 方法，几乎匹配离线 fine‑tuning。|
| **50** | 论证 **Prompt 仅靠** 不能校准 LLM 不确定性，利用 **少量（≈1k）标注** 对模型进行 **LoRA 微调**，实现高质量的不确定性估计。| LoRA + “graded” 正误对齐数据 → 直接在模型特征层面学习不确定性。| 在 8 种 LLM 上均显著提升校准度，用户实验显示对协作决策有帮助。|
| **54** | **LLM‑驱动的目标发现**：循环让 LLM 提议、实现、评估新 **偏好优化 loss**，最终自动发现 **DiscoPOP**（自适应混合 logistic‑exponential loss）。| LLM 生成 loss → 自动化实验循环 → 选出最优 loss。| 在多任务 Preference‑Optimization 基准上刷新 SOTA，且可迁移到未见任务。|
| **58** | 研究 **LoRA 参数初始化** 对微调动态的影响，发现 **B→0、A随机** 的初始化能使用更大学习率，从而收敛更快、性能更好。| 细致的理论学习率上界分析 + 大规模 LLM 实验。| 在多种 LLM（7B‑30B）上验证，推荐默认初始化方式。|

> **趋势解读**：对齐不再依赖“全模型 fine‑tuning”，而是通过 **奖励模型改进**、**少量高质量标注** 或 **LLM 自动目标搜索** 达到同等甚至更好的效果；同时 **不确定性校准** 成为高风险场景的必要配套。

---

### 2️⃣ 模型压缩、稀疏化与高效推理
| 编号 | 核心贡献 | 方法要点 | 实验/结果 |
|------|-----------|----------|-----------|
| **4** | 首次将 **算子分裂 + 预条件共轭梯度** 引入 **一次性稀疏剪枝（One‑Shot Pruning）**，实现对 **OPT‑30B (70% 稀疏)** 的 **13% perplexity** 下降和 **19% 零样本性能** 提升。| 通过优化框架 + GPU 向量化实现理论收敛保证。| 在 WikiText 与多项零样本基准上显著优于 SOTA。|
| **17** | **层级剪枝**：把网络划分为语义相近的 block，依据 **层贡献度** 选保留层后重组微调。| 对每块内部层的 **贡献度** 进行层级评估 → 只保留关键层。| 在 5 大通信系统信号分类数据集上超过所有已有层/通道剪枝基准。|
| **36** | **MoE 细粒度后训练量化**：针对 **共享专家** 与 **路由专家** 的激活差异，提出 **混合位宽** 方案与 **outlier‑aware scorer**，实现 **65.35%** 平均性能（比 GPTQ 64.30%）提升。| 从 MoE 层到线性层逐层分配位宽 → 数据驱动位宽分配。| 在两种 MoE（GPT‑style、Switch‑Transformer）和 6 项任务上验证。|
| **9** | 大规模对比 **Mamba 系列（8B）** 与 **Transformer**，并提出 **Mamba‑2‑Hybrid**（43% Mamba‑2 + 7% Attention + 50% MLP），在 12 项任务上 **+2.65** 分，推理速度 **最高 8×**。| 同等数据、相同 token 数训练 → 直接比较。| 在 8B 规模大模型以及 16K‑128K 长序列任务上均表现更佳。|
| **34** | **CHELA**：用 **短长卷积** 替换 SSM，配合 **硬件友好线性注意力** 的分块实现，保持 **线性复杂度** 且在 **Long‑Range Arena** 与语言建模上达到 SOTA。| 采用 tiling + hierarchical 设计，解决 SSM 稳定性 & GPU 实现难点。| 在 12 项 LRA 任务和语言建模基准上均有显著提升。|

> **趋势解读**：**优化‑驱动** 的稀疏/量化方法正在取代传统的经验启发式剪枝；混合架构（Mamba+Transformer、短长卷积+线性注意）在 **长序列、低延迟** 场景展现强大竞争力；**细粒度位宽分配** 成为 MoE 量化的关键突破口。

---

### 3️⃣ 强化学习理论、风险与鲁棒性
| 编号 | 核心贡献 | 方法/理论 | 关键实验 |
|------|-----------|-----------|---------|
| **3** | 将 **多目标 RL** 形式化为 **max‑min** 框架，给出公平性理论并实现 **模型无关的离线算法**，在多目标基准上显著超越已有方法。| max‑min 目标函数 → 直接求解 | 多目标 Atari、MuJoCo 任务实验 |
| **10** | 对 **Mean‑Variance** RL 提供 **有限样本 TD** 收敛分析（$O(1/t)$），并与 **SPSA‑Actor** 组合得到 **$O(n^{-1/4})$** 收敛率。| TD + Linear Function Approx + SPSA | 在风险敏感的金融/控制任务上验证 |
| **11** | 首次给出 **Skill 对 RL 带来的收益** 的 **压缩性理论**，证明在 **解的不可压缩** 环境中技能帮助有限，且 **宏动作** 可能有负面效果。| 通过 deterministic sparse‑reward 环境分析 | 合成环境实验验证 |
| **51** | 提出 **Time‑Constrained Robust MDP (TC‑RMDP)**，放宽传统矩形假设，考虑 **时间依赖、相关扰动**；给出 **三种算法** 并在连续控制基准上实现 **性能–鲁棒性** 双赢。| 未来不确定性模型 → 多种信息层级算法 | MuJoCo、Robotics 环境 |
| **52** | 将 **VIN** 深度提升至 **5000 层**（DT‑VIN），采用 **动态转移核** + **Adaptive Highway Loss** 解决梯度消失，成功在 **100×100 迷宫**、**Lunar Rover** 等极长规划任务上完成。| 动态 MDP 表示 + skip‑connection 设计 | 大规模规划实验 |
| **53** | **RRLS**：首个 **Robust RL 标准套件**，提供 6 个 **Mujoco** 连续控制任务 + 两类不确定集，配套基准代码，促进鲁棒 RL 可复现性。| 统一评测框架 | 多种鲁棒算法横向比较 |
| **24** | 将 **Restless Bandit** 与 **联邦学习** 结合，提出 **FedTS‑WI**（Federated Thompson Sampling‑Whittle Index），在 **多用户多信道** 场景实现 **$\mathcal{O}(\sqrt{T\log T})$** regret。| 联邦学习 + Whittle Index | 通信资源分配仿真实验 |
| **55** | **State Soup**：在 **Mamba‑2.8b** 上探索 **状态向量** 作为 “任务向量”，通过线性插值实现 **快速模型合并**，提升 Perplexity 与 in‑context 学习。| 直接在 recurrent state 空间插值 | 多任务语言模型实验 |
| **57** | **ASMR++**：把 **自适应网格细化** 表述为 **多智能体协作 RL**，每个 agent 负责局部 mesh 划分，使用 **局部奖励** 促使全局误差最小化，实验显示可比 **误差基准** 与 **启发式** 方法更好。| 多智能体协作 + 局部 reward | 2D/3D PDE 仿真场景 |

> **趋势解读**：强化学习正从 **仅追求高回报** 向 **公平、风险、鲁棒、可解释** 多维度展开；**理论收敛保证**（有限样本、max‑min、risk‑sensitive）与 **大规模实验平台**（VIN‑5000、RRLS）同步推进；**多任务/多智能体协同** 方法（如 ASMR++、FedTS‑WI）在资源受限的真实系统中崭露头角。

---

### 4️⃣ 图神经网络、隐私防护与联邦学习
| 编号 | 方向 | 关键创新 | 评测/数据 |
|------|------|----------|-----------|
| **14** | **Graph Transductive Defense (GTD)** | 两阶段：交替训练 + loss flatten，显著降低 **MIA AUROC**（‑9.42%）并提升 **任务效能**（+18.08%）。| 在多个 transductive GNN 基准上验证 |
| **16** | **Temporal Neural Common Neighbor (TNCN)** | 将 **NCN** 的对偶特征扩展至时间维度；使用 **邻居字典+多跳共邻**，在 **TGB** 大规模时序图上实现 **30×** 推
