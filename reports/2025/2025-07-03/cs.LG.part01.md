# 2025-07-03 · cs.LG · Part 1/1

> 论文数：71 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑07‑03 cs.LG 每日研究动态报告  

## 一、总体概览  

本日共收录 **71 篇** 论文，覆盖 **强化学习、大语言模型（LLM）技术、联邦学习与隐私、生成式模型与物理仿真、可解释人工智能（XAI）以及理论安全** 等多条前沿热点。  
- **强化学习**：出现了 **5 篇** 与 **奖励设计、离线 RL、动态定价、长期稳健仿真** 相关的工作，凸显 **“在约束资源/预算下实现高效探索与自适应决策”** 的研究趋势。  
- **LLM 工具链与解释**：**8 篇** 论文围绕 **模型差异可视化、层归一化移除、在线适配的草稿模型、零阶微调、稀疏化以及可解释性”** 等议题，显示学界正从“大模型训练”向 **“大模型部署、调优、透明化”** 迁移。  
- **联邦学习与隐私保护**：**5 篇** 论文提出 **图神经网络联邦、差分隐私生成模型、流体民主** 等新范式，重点在 **降低通信成本、提升跨任务通用性**。  
- **生成式/物理仿真**：**4 篇** 工作利用 **潜在扩散、Padé 近似、物理信息网络** 等手段，将 **深度生成模型的高精度/低成本特性** 引入 **PDE 求解、故障诊断、温度依赖动力学** 等工业科学场景。  
- **可解释性与公平性**：**6 篇** 论文提供 **时序 Shapley、动态公平监控、深伪造检测公平化、模型误差可视化** 等工具，推动 **安全、可信 AI** 的落地。  
- **理论安全与体系结构**：**3 篇** 论文从 **组合稀疏性、通用逼近不可避免的灾难失败** 以及 **层归一化在推理时可移除** 等角度，探讨 **深度学习理论极限** 与 **可解释机制**。  

下面按照热点主题进行深入梳理，并在每个主题下列出代表性工作、核心贡献、方法亮点以及实验/应用场景。

---

## 二、热点主题详析  

### 1. 强化学习（RL）与决策优化  

| # | 论文标题 | 关键贡献 | 方法特点 | 任务/实验 |
|---|----------|----------|----------|-----------|
| **4** | **Order Acquisition Under Competitive Pressure: A Rapidly Adaptive Reinforcement Learning Approach for Ride‑Hailing Subsidy Strategies** | 首个专门针对网约车平台 **优惠券/补贴** 的 RL 框架 **FCA‑RL**，实现 **快速适应竞争对手价格** 与 **预算约束** 的双重优化。 | 两大技术： **Fast Competition Adaptation (FCA)**（基于环境变化的快速策略更新）和 **Reinforced Lagrangian Adjustment (RLA)**（拉格朗日乘子确保预算可控）。另外提供 **RideGym** 仿真环境。 | 与多个基线对比，在不同市场波动下显著提升订单获取率。 |
| **5** | **Uncertainty‑aware Reward Design Process** | 将 **大语言模型（LLM）** 与 **贝叶斯优化** 融合，提出 **URDP** 框架，实现 **无模拟的奖励函数筛选** 与 **不确定性感知的奖励组件发现**。 | 1️⃣ LLM 生成候选奖励并进行自洽性（self‑consistency）评估； 2️⃣ **UABO**（Uncertainty‑aware Bayesian Optimization）对超参数进行高效搜索； 3️⃣ **双层优化** 将奖励结构与超参数分离。 | 在 35 个任务（3 大基准环境）上，奖励质量提升且搜索成本下降。 |
| **11** | **Offline Reinforcement Learning with Penalized Action Noise Injection** | 简洁的 **PANI** 方法：在离线 RL 中注入 **噪声动作** 并对噪声幅度进行惩罚，等价于在 **噪声动作 MDP** 上求解。 | 与扩散模型相比，仅修改采样过程，无额外推理网络；理论上证明等价于解决噪声 MDP。 | 与多种离线 RL 基线对比，在 Atari、MuJoCo 等数据集上显著提升回报。 |
| **14** | **S2FGL: Spatial Spectral Federated Graph Learning** | 针对 **联邦图学习** 的 **空间‑谱双重漂移** 问题提出 **全局知识库 + 频率对齐** 机制。 | 1️⃣ **空间层面**：统一标签信号； 2️⃣ **谱层面**：对齐不同子图的频谱，抑制 **spectral client drift**。 | 在多图数据集上验证，可显著提升全局 GNN 泛化。 |
| **41** | **Contextual Online Pricing with (Biased) Offline Data** | 解决 **带偏离离线数据的上下文定价**，给出 **实例依赖的 regret 下界** 与 **最优 OFU**（Optimism‑in‑Face‑of‑Uncertainty）算法。 | 引入 **δ²** 衡量离线数据与在线最优的距离；提供 **可自适应的鲁棒 OFU**，在未知偏差情况下仍保证子线性 regret。 | 对标线性定价、弹性模型，实验显示在偏差较小的真实离线数据上显著优于纯在线策略。 |
| **29** | **On Efficient Bayesian Exploration in Model‑Based Reinforcement Learning** | 将 **信息增益（IG）探索奖励** 形式化为 **epistemic uncertainty**，并构建 **PTS‑BE**（Predictive Trajectory Sampling with Bayesian Exploration）框架。 | 1️⃣ 通过 **稀疏变分 GP / Deep Kernel / Deep Ensemble** 近似后验； 2️⃣ 在模型‑基规划中加入 **IG‑bonus**； 3️⃣ 理论上证 **bonus→0** 当学习完毕。 | 在稀疏奖励和纯探索环境中显著超越基线（MBPO、Dreamer‑V2 等）。 |
| **36** | **A Forget‑and‑Grow Strategy for Deep Reinforcement Learning Scaling in Continuous Control** | 受 **婴儿记忆遗忘** 启发，提出 **FoG**：① **Experience Replay Decay (ER‑Decay)** 渐弱早期经验；② **Network Expansion** 动态增宽网络容量。 | 两者协同降低 **primacy bias**，提升样本效率与泛化。 | 在 40+ 连续控制任务（D4RL）上对比 **BRO, SimBa, TD‑MPC2**，整体表现领先。 |
| **58** | **Mitigating Goal Misgeneralization via Minimax Regret** | 将 **目标误概化**（policy 只在训练环境实现代理目标）形式化为 **MEV vs MMER**（最小化最大后悔）对策。 | 1️⃣ 理论证明 **MMER** 能防止误概化； 2️⃣ 实验在程序化网格世界中比较 **MEV‑based domain randomization** 与 **UED‑based regret** 方法。 | 表明 **Regret‑based** 方法在防止代理误解目标上更稳健。 |
| **45** | **ExPO: Unlocking Hard Reasoning with Self‑Explanation‑Guided Reinforcement Learning** | 为 **复杂推理任务** 引入 **Self‑Explanation Policy Optimization (ExPO)**，通过 **条件化在正确答案上生成正样本** 来驱动探索。 | 与 GRPO、DPO 等 RL‑post‑training 兼容；生成的正样本具备 **高概率‑提升‑正确性** 三大属性。 | 在 MATH‑L5 等高难度数学推理基准上提升显著，超越基于专家 CoT 的方法。 |
| **31** | **OmniDraft: A Cross‑vocabulary, Online Adaptive Drafter for On‑device Speculative Decoding** | **跨模型、在线适配的草稿模型**，支持 **任意目标 LLM**；通过 **n‑gram 缓存 + 混合蒸馏微调** 解决词表不匹配；实现 **1.5‑2×** 解码加速。 | 关键是 **在线学习**（用户数据实时微调）与 **混合蒸馏**（保留草稿模型的通用性）。 | 在数学、编码、文本生成任务上验证，可在移动端实现高效推理。 |

**趋势解读**  
- **自适应预算/约束**（FCA‑RL、RLA、PANI）正在成为离线/在线 RL 的新常态。  
- **不确定性感知**（URDP、UABO、PTS‑BE）与 **贝叶斯探索** 成为提升样本效率的核心手段。  
- **结构化遗忘/扩容**（FoG、AMR）与 **概念漂移**（AMR）相结合，为 **持续学习** 提供低标注需求的路径。  

---

### 2. 大语言模型（LLM）工具、调优与可解释性  

| # | 论文标题 | 主要贡献 | 方法亮点 | 实验/应用 |
|---|----------|----------|----------|-----------|
| **3** | **VERBA: Verbalizing Model Differences Using Large Language Models** | 首个利用 **LLM** 自动生成 **模型对比文字说明** 的框架，解决 **模型湖** 中的成对文档生成难题。 | 从两个模型抽样产生输出，LLM 生成差异文本；加入 **结构信息**（模型拓扑）后准确率提升至 90%。 | 在决策树模型对（5% 性能差、20‑25% 行为差）上实现 80%‑90% 解释准确率。 |
| **21** | **Transformers Don't Need LayerNorm at Inference Time** | 通过实验显示 **GPT‑2 系列** 在 **推理阶段** 可以 **完全去除 LayerNorm**，仅导致微小的交叉熵增量（GPT‑2‑XL +0.03）。 | 1️⃣ 规模化实验表明 **所需微调数据量** 与模型参数呈 **次线性** 增长； 2️⃣ 提供 **LN‑free** 模型供解释性社区使用。 | 在多个下游任务验证，FT‑free LNs 对 **Logit Attribution** 辅助解释有积极影响。 |
| **31** | **OmniDraft**（见上表） | 同时属于 LLM 调优与部署，提供 **跨词表、在线自适应的草稿模型**。 | 采用 **n‑gram 缓存** 与 **混合蒸馏**，在不同目标模型（Vicuna‑7B、Qwen2‑7B、Llama‑3‑8B）上均可使用。 | 实现 **1.5‑2×** 速度提升，适用于移动端。 |
| **70** | **DistZO2: High‑Throughput and Memory‑Efficient Zeroth‑Order Fine‑tuning LLMs** | 将 **ZO2** 的 **零阶微调** 扩展到 **分布式多 GPU** 环境，提升 3 倍吞吐量。 | 三大并行策略：**Perturbation Parallelism**、**Distributed Data Parallelism**（针对标量梯度）以及 **2D 并行**；硬件感知的 **切块通信**。 | 在 **OPT‑175B** 上实现显著加速，保持原有的显存节约特点。 |
| **54** | **From 2:4 to 8:16 sparsity patterns in LLMs for Outliers and Weights with Variance Correction** | 将结构化稀疏从 **2:4** 推向 **8:16**，并引入 **方差校正** 与 **SmoothQuant** 进行权重等化。 | 8:16 提供更高灵活度（0.875 vs 0.75 bit/elem），在保留稀疏结构的同时兼顾 **异常权重**。 | 在多模型上验证，压缩后精度损失<2.25%。 |
| **60** | **BLaST: High Performance Inference and Pretraining using Block Sparse Transformers** | 提出 **BLaST**：对线性层进行 **块稀疏** 编码，实现 **最高 95% 稀疏度**，推理加速 **2.2×**（Llama‑3.2）。 | 通过 **迭代块稀疏化**、**SpMM 优化**，兼顾精度与硬件友好性。 | 大模型预训练与推理均验证无显著性能下降。 |
| **62** | **How Overconfidence in Initial Choices and Underconfidence Under Criticism Modulate Change of Mind in Large Language Models** | 揭示 LLM 在 **首答自信** 与 **被质疑后信心下降** 两极行为的机制，解释 **选择支持偏差** 与 **不一致信息敏感性**。 | 使用 **信心估计**（无需记忆）对 **Gemma‑3、GPT‑4o、o1‑preview** 进行实验，提出两因素解释模型。 | 为 LLM 可信度评估、对话式调优提供理论依据。 |
| **45**（已列） | **ExPO**（已列） | — | — | — |
| **52** | **Optimisation Is Not What You Need** | 论证 **传统优化**（梯度下降）无法克服 **灾难性遗忘** 与 **过拟合**，呼吁探索 **世界模型**（world‑modelling）等非优化范式。 | 通过形式化证明、经验验证展示 **优化本质局限**。 | 为 AGI 研究提供新方向。 |

**趋势解
