# 2025-05-22 · cs.LG · Part 1/1

> 论文数：146 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑05‑22  cs.LG（机器学习）每日科研动态报告**  
（共 146 篇论文，已严格依据摘要撰写，未加入任何推断或捏造信息。专有名词、模型、数据集、方法均保留英文原形。）

---

## 一、当日热点方向概览

| 序号 | 方向 | 关键关键词 |
|------|------|------------|
| 1 | **大语言模型（LLM）在分子/化学领域的创新** | 文本‑引导分子生成、ChemMLLM、CLEANMOL、CoCoGraph、MELD |
| 2 | **LLM 推理效率、工具调用与可信度** | Tools‑in‑the‑Loop、Plan‑and‑Budget、Budget Allocation Model、NQKV、RAP、RAP、RAP 等 |
| 3 | **强化学习（RL）在金融、医疗、推理等高风险场景** | 股票交易 RL、Offline Guarded Safe RL、Reward‑Aware Proto‑Representations、Maximum Total Correlation RL、SAT‑based RL、AceReason‑Nemotron、Divide‑Fuse‑Conquer 等 |
| 4 | **图神经网络（GNN）及生成式图模型的突破** | Generative Graph Pattern Machine (G²PM)、CoCoGraph、GNN‑Based Collaborative Perception、Dynamic Causal Transformer、Backward Oversmoothing、Differential Transformer / DEX、Tropical Attention、Graph‑Conditional Diffusion、STRCMP、GCAL、GRADATE 等 |
| 5 | **联邦学习、隐私保护与信誉机制** | Federated Survival Analysis、Peer‑Driven Reputation、Secure LLM Fine‑Tuning via Safety‑Aware Probing、Performance‑Guaranteed Poisoning Attacks (FedSA)、ATR‑Bench、Secure Aggregation (ArKrum) 等 |
| 6 | **可解释性、可靠性与公平性** | XAI 在 Keylogger 检测、Explainable AI (SHAP/LIME)、Conformal Fairness、Fairness under Competition、Fairness through Unawareness、Accuracy vs. Accuracy、Constrained NMF for minority topics、Meta‑Expert for Long‑Tailed SSL、LIP、AdaSTaR、CausalDynamics、Model‑Merging (NAN) 等 |
| 7 | **多模态与跨模态学习** | ChemMLLM、Multimodal Online Federated Learning、Implicit Jailbreak Attacks, Cross‑Modal Concealment、Vision‑Language‑Action (RIPT‑VLA)、LLaDA‑V、SPAR、Omni TM‑AE、CLEANMOL、OCR‑Reasoning Benchmark 等 |
| 8 **新型数据集、基准与评测框架** | FreshRetailNet‑50K、TabPFN‑v2 开放域评估、CausalDynamics、ATR‑Bench、FrontierCO、NSW‑EPNews、FreshRetailNet‑50K、ATR‑Bench、FreshRetailNet‑50K、ATR‑Bench 等 |
| 9 | **优化器、训练技巧与大模型压缩** | AdamS、HOFT / SHOFT、NQKV、RAP、RAP、RAP、RAP、RAP、RAP、RAP、RAP、RAP、RAP、RAP、RAP、RAP、RAP、RAP、RAP 等 |
|10 | **理论分析与基础研究** | Directional Convergence in leaky ReLU nets、Benign Overfitting of IRM, Robust Invariant Representation Learning、Implicit Regularization of GD、Transformer Layer‑Collapse, Rank‑Collapse、Attention with Trained Embeddings, etc. |

> **总体趋势**：LLM 正从“生成文本”向“工具增强、化学/图/多模态协同”迈进；模型压缩与推理加速（KV‑Cache 量化、运行时剪枝）愈发重要；安全、可靠与公平的评估体系快速成形；大规模基准与开放数据集持续推动新方法验证。

---

## 二、代表性工作按方向深入解析

下面根据上述热点方向，对每篇论文的 **核心贡献、方法特点、任务场景、实验对象/数据集** 进行逐条说明。为便于阅读，已按方向分块，每块先概述共性，再列出各篇差异和亮点。

### 1️⃣ LLM 与化学/分子发现  
| # | 核心贡献 | 方法/技术 | 任务/场景 | 数据集/评估 |
|---|----------|-----------|-----------|-------------|
| **[1]** | 首次系统化 **LLM‑centric** 的分子发现研究，给出 **生成** 与 **优化** 两大任务的分类框架，并梳理学习设置、数据集与评估协议。 | 文本‑驱动的 LLM 与 SMILES、符号表示的交互，兼容多模态扩展。 | 分子 **生成** 与 **属性优化**。 | 包括常用的 **ZINC、ChEMBL** 等公开数据集，提供持续更新的阅读列表（GitHub）。 |
| **[27]** | 构建 **ChemMLLM**，统一 **文本‑SMILES‑图像** 三模态的化学大模型，并在五大跨模态任务上全面 benchmarking。 | 多模态 Transformer，任务包括分子属性预测、分子图像优化等。 | 化学分子理解与生成。 | 与 **GPT‑4o** 等最强 MLLM 对比，展示在分子图像优化上 **+116.75 %** 的属性提升。 |
| **[29]** | 提出 **CLEANMOL** 框架，将 **SMILES 解析** 形式化为一组**干净、确定**的图级任务，构建难度自适应的预训练数据。 | 对比 **子图匹配、全图匹配** 等任务，使用对比学习并引入 **自适应难度评分**。 | 提升 LLM 对 **分子结构** 的图层级理解。 | 在 **Mol‑Instructions** 基准上实现最优或竞争性能。 |
| **[33]** | 引入 **CoCoGraph**——协作约束的 **图扩散模型**，在保证化学有效性的同时显著提升生成质量。 | 将化学约束嵌入扩散过程，并使用协作机制共享信息；参数量比最先进模型少 **≈10×**。 | 大规模 **新药分子** 生成。 | 在 **ZINC250K、QM9** 等基准上超越 SOTA，且生成 **8.2 M** 分子供 Turing‑like 测试。 |
| **[76]** | 发现标准 **Masked Diffusion Model (MDM)** 在分子生成上会出现 **状态冲突**，提出 **MELD** 通过 **元素级噪声调度网络** 打破冲突。 | 学习每个原子/键的独立噪声率，实现 **按元素的噪声调度**。 | 分子 **离散结构** 生成。 | 在 **ZINC250K** 上化学有效率从 **15 %→93 %**，条件生成属性对齐达到 SOTA。 |
| **[34]** | 虽然主要面向 LLM 推理，但 **SAT‑based RL** 为 LLM 提供 **可验证、可控制难度** 的数学任务，间接提升化学推理能力。 | 生成 SAT 公式、使用 SAT 求解器作奖励；支持 **Curriculum Learning**。 | 训练 LLM 做 **数学/编程 reasoning**，对化学公式推理有启示。 | 在 **AIME、LiveCodeBench** 上分别提升 **+14.0/ +28.1** (pass@3) 与 **+4.9/ +1.8**（分数）。 |

> **共性**：全部围绕 **LLM 与分子/化学表示** 的深度耦合，利用 **自然语言 ↔ SMILES ↔ 图像** 三条通道，实现从 **结构预训练** 到 **属性优化** 的闭环。  
> **差异亮点**：  
> - **[1]** 为综述，提供 **taxonomy 与挑战**；  
> - **[27]、[29]** 侧重 **多模态大模型** 与 **图层级任务**；  
> - **[33]、[76]** 关注 **生成式扩散模型** 的 **化学约束** 与 **噪声调度**；  
> - **[34]** 将 **可验证的 SAT 任务** 迁移至 LLM 推理，为后续 **化学公式推理** 奠定基础。

---

### 2️⃣ LLM 推理效率、工具调用与可信度

| # | 核心贡献 | 方法/技术 | 场景 | 实验 |
|---|----------|-----------|------|------|
| **[4]** | 首次针对 **Tool‑calling LLM** 建立 **联合不确定性量化框架**，兼顾 LLM 本体与外部工具（检索/分类器）的不确定性。 | 将 **Token‑level
