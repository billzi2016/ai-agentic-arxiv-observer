# 2025-04-15 · cs.LG · Part 1/1

> 论文数：63 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑04‑15 cs.LG 每日研究动态报告  

**数据来源**：本报告基于 arXiv 当日（2025‑04‑15）cs.LG 版块共 63 篇论文的标题与摘要，全部信息均直接摘自作者提供的摘要，未作任何推断或补充。  

---  

## 一、当日热点技术方向概览  

| 方向 | 涉及篇数（≈） | 关键技术关键词 | 研究动机/痛点 |
|------|--------------|----------------|----------------|
| **隐私‑安全的协同学习** | 9 | 联邦学习（Federated Learning, FL）、垂直联邦学习（Vertical FL）、差分隐私合成数据（DP‑SDG）、自适应 Dropout、Wasserstein Barycenter、ProtoNorm、FedHSA | 多机构数据无法直接共享（数据隐私、法规限制），但仍需联合训练高性能模型；同时面对 **数据异构**、**资源受限**、**分布漂移** 的真实场景。 |
| **大模型（LLM/Foundation Model）训练、推理与压缩** | 12 | 任务算术（Task Arithmetic）、任务向量（Task Vector）、RL‑fine‑tuning、Prompt Tuning、R‑TPT、Fluid‑Guided Scheduling、DataDecide、DFloat11、Trelawney、Reinforce‑Rej、Nemotron‑CrossThink | 大模型参数量庞大、算力成本高、推理延迟与显存瓶颈、对下游任务的快速适配以及 **可解释/可控** 的需求日益迫切。 |
| **高维/黑箱优化（Bayesian Optimization, BO）** | 3 | 协作 BO、Wasserstein Barycenters、AdaDropout、Score‑based Generative Models、Power‑scaled Bayesian Inference | **黑箱函数** 评价成本高、维度诅咒、数据隐私约束以及对 **噪声/先验-似然平衡** 的精细控制需求。 |
| **图/时序/时空基础模型** | 9 | Graph Transformer、ProtoNorm、GFSE、Fast‑Powerformer、Temporal Link Prediction (TLP)、Trajectory Encoding TGN、Proto‑guided Normalization、Time‑marching Neural Operator、Multiscale DeepONet、Mscale‑DeepOnet | 图结构和时序信号在不同领域（社交网络、气候、金融、地震等）表现出 **分布不匹配** 与 **多尺度** 特性，传统单一任务预训练难以迁移。 |
| **可解释性、概念解释与公平性** | 4 | Concept‑based Explanation, SURF, U‑CBEM, AtlasD, InfoClus | 解释方法往往在 **解释完整性** 与 **忠实度** 之间权衡，缺少统一、可量化的评估基准。 |
| **物理驱动/科学机器学习** | 5 | DeepONet、Physics‑based Loss, Score‑based Generative Models, KAN vs MLP, Hybrid‑Rule TPP, Time‑marching Operator, MI2A | 在 PDE、波动、流体等科学计算中，**长时预测误差累积** 与 **高频谱学习** 是核心障碍。 |
| **强化学习（RL）与离线 RL** | 4 | Offline RL, Reward Distance, Federated RL, Policy‑gradient变体, Risk‑averse PG | **离线** 场景无法实时交互，需在 **固定数据** 上获得稳健策略；同时对 **风险/安全** 的度量手段仍在探索。 |
| **跨模态与生物信息** | 3 | 多模态蛋白语言模型、ProtFlow、SCONE、Vertical DP‑SDG | 蛋白序列/结构、单细胞多组学等多模态数据稀缺且高维，模型需要 **跨模态对齐** 与 **隐私合成**。 |
| **其他新颖方法** | 6 | Spike Encoding 框架、Mamba‑based WBC 分类、错误广播（EBD）、动态归一化（ProtoNorm、Frequency‑Layer‑Norm）、自适应 LoRA、R‑TPT 等 | 主要围绕 **硬件友好实现**、**高效特征选择**、**新型正则化** 等。 |

> **总体趋势**：  
> 1. **“隐私‑协同”** 成为统一的底层需求，既体现在联邦学习、差分隐私合成数据，也体现在 **不共享原始数据的协作贝叶斯优化**。  
> 2. **大模型的效率突破** 方向从 **调度、压缩、轻量化 LoRA／Adapter**（如 EPFL、R‑TPT）到 **结构层面的任务算术/子模块线性化**（Task Vector、Sub‑module Linear）不断深入。  
> 3. **跨域基础模型**（时间序列、图、物理）通过 **原型‑导向归一化（ProtoNorm）**、**多尺度网络**、**结构编码** 等方式，显著缓解 **分布漂移** 与 **多尺度频谱偏差**。  
> 4. **解释与评估** 正在从“视觉好看”转向 **可度量的忠实度**（SURF、InfoClus）以及 **多标签/多任务的聚合理论**（Bipartite Ranking）。  
> 5. **RL 与 LLM 的融合**（如 Offline Learning & Forgetting、Nemotron‑CrossThink）展示了 **离线学习+RL** 的组合能显著提升推理速度与准确性。

下面分方向详细点评每篇论文的核心贡献、方法特点、实验场景及亮点。

---  

## 二、方向‑细分报告  

### 1️⃣ 隐私‑安全的协同学习与联邦学习  

| 编号 | 论文标题 | 关键贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|----------|-----------|
| **[1]** | Collaborative Bayesian Optimization via Wasserstein Barycenters | 在 **不共享原始数据** 的前提下，提出 **Wasserstein Barycenter** 融合多个 Gaussian Process 代理模型，以实现协作式贝叶斯优化。 | 中央模型通过 **Wasserstein Barycenter** 合成 GP；新型 **协作 acquisition function** 能平衡探索/利用。 | 与多基线协作 BO 框架对比，实验显示在隐私约束下接近集中式性能。 |
| **[4]** | FHBench: Towards Efficient and Personalized Federated Learning for Multimodal Healthcare | ① **FHBench**——首个真实多模态医疗 FL 基准；② **EPFL**（Efficient Personalized FL with Adaptive LoRA）——基于 **LoRA** 的轻量化个性化 FL 框架。 | 数据覆盖 **神经、心血管、呼吸** 四大系统；支持 **图像+结构+文本** 多模态。 | 在 FHBench 上对比多种 FL 方法，EPFL 在 **通信/计算成本** 与 **诊断精度** 上均显著领先。 |
| **[7]** | ICAFS: Inter‑Client‑Aware Feature Selection for Vertical Federated Learning | 针对 **垂直联邦学习** 中特征跨客户端交互稀缺的问题，提出 **多阶段集成特征选择**（Conditional feature synthesis + 多个可学习选择器）。 | 通过 **合成嵌入** 实现 **跨客户端特征交互**，避免私有梯度泄露。 | 在真实垂直联邦数据集上对比 SOTA，ICAFS 在 **预测精度** 与 **通信开销** 上均有提升。 |
| **[28]** | FedDiverse: Tackling Data Heterogeneity in Federated Learning with Diversity‑Driven Client Selection | 首次系统化 **6 项异构度量**（类不平衡、属性不平衡、伪相关等），并提供 **7 套异构 CV 数据集**；提出 **FED‑DIVERSE** 客户端选择策略，鼓励 **互补分布** 的客户端协同。 | 客户端选择基于 **分布多样性** 而非仅利用损失或梯度；兼容多种 FL 主体算法。 | 在7套异构数据集上显著提升收敛速度与全局模型 **鲁棒性**。 |
| **[60]** | Achieving Tighter Finite‑Time Rates for Heterogeneous Federated Stochastic Approximation under Markovian Sampling | 解决 **马尔可夫采样 + 本地算子异构** 的联邦随机逼近问题，提出 **FedHSA**，在不使用投影步骤的情况下实现 **M‑倍线性加速** 与 **有限时间收敛**。 | 兼容 **策略评估/控制** 以及 **函数逼近**；对 **时间相关数据**（如 RL）尤为适用。 | 理论证明 + 实验验证（RL 环境、推荐系统），展示比现有算法更快收敛且无需投影。 |
| **[18]** | Leveraging Vertical Public‑Private Split for Improved Synthetic Data Generation | 将 **水平公共‑私有** 的 DP‑SDG 框架拓展到 **垂直属性划分**（即部分特征公开、部分特征私有），并对比 **条件生成** 与 **公共‑辅助** 两条路径。 | 打通 **公共属性** 在 **合成数据质量提升** 中的作用，提出未来 **属性级安全协同** 方向。 | 在多个表格数据集上评估，显示改进但亦暴露了 **公共辅助方法的局限**。 |
| **[40]** | An Adaptive Dropout Approach for High‑Dimensional Bayesian Optimization | 针对 **高维 BO** 中 acquisition 函数的优化困难，提出 **AdaDropout**：在迭代过程中逐步 **dropout** 变量，降低维度。 | 简单实现（dropout）却在高维基准上超越 **state‑of‑the‑art** 高维 BO 方法。 | 实验覆盖 10+ 高维函数，显示 **收敛速率** 与 **最终误差** 明显改善。 |
| **[41]** | Offline Learning and Forgetting for Reasoning with Large Language Models | 将 **搜索生成的成功/失败路径**（Learning / Forgetting）直接离线微调 LLM，缓解 **在线搜索成本**。 | 采用 **更小学习率** 防止搜索能力退化；从 **Game‑of‑24**、**Countdown** 两类算术任务验证。 | 结果显示 **成功率提升 23%**，且 **推理时间降低 180×**。 |
| **[31]** | Reconstructing Fine‑Grained Network Data using Autoencoder Architectures with Domain Knowledge Penalties | 通过 **带约束的自编码器**（domain‑knowledge penalties）实现从 **粗粒度特征向量** 到 **细粒度 PCAP 包** 的重建。 | 整合 **形式化约束**（如协议合法性）提升稀有攻击样本的重建精度。 | 在多种网络流数据集上证实对 **分类/检测** 任务的 **数据效率** 贡献。 |
| **[57]** | Towards a Universal Vibration Analysis Dataset: A Framework for Transfer Learning in Predictive Maintenance and Structural Health Monitoring | 提出 **类 ImageNet** 的 **振动分析** 大规模标注数据框架（首批 bearing 振动光谱），并展示 **预训练→微调** 能显著提升故障诊断。 | 为 **预测性维护** 与 **结构健康监测** 提供统一数据基准，促进 **迁移学习**。 | 实验表明在小样本目标任务上 **精度提升 5‑10%**。 |

#### 方向小结  
- **数据隐私** 与 **跨机构协作** 已不再是单一技术点，而是从 **贝叶斯优化、特征选择、客户端选择、合成数据、模型压缩** 等多层面共同构建完整生态。  
- **测度异构度**（FedDiverse）与 **马尔可夫采样的理论突破**（FedHSA）为实际工业级联邦学习提供了 **可量化、可证明的收敛保证**。  
- **自适应 Dropout** 与 **Wasserstein Barycenter** 等方法展示了在 **高维、黑箱、隐私** 场景下仍能保持 **搜索效率** 的可能性。

---

### 2️⃣ 大模型（LLM / Foundation Model）训练、推理、压缩与自适应微调  

| 编号 | 论文标题 | 核心创新 | 关键技术 | 主要实验/结果 |
|------|----------|----------|----------|----------------|
| **[9]** | Leveraging Submodule Linearity Enhances Task Arithmetic Performance in LLMs | 发现 **子模块（层、Self‑Attention、MLP）** 线性度远高于整体模型，基于此提出 **子模块独立合并** 与 **闭式最优权重**。 | 通过 **线性度统计** 与 **闭式解**，显著提升 **任务算术**（多任务模型合并）效果。 | 在不同规模模型上均优于标准任务算术，尤其在 **小模型** 上表现突出。 |
| **[14]** | Can LLMs Leverage Observational Data? Towards Data‑Driven Causal Discovery with LLMs | 将 **观察数据** 直接嵌入 **Prompt**（pairwise & BFS），验证 LLM 能在因果发现上 **超越传统统计方法**。 | 两种 **Prompting** 方式 + **基准数据集**；F1 提升最高 **0.11**（pairwise/BFS），相对统计基线提升 **0.52**。 | 证实 LLM 可从 **原始观测值** 中提取因果结构，开启 **LLM‑驱动因果学习** 的新方向。 |
| **[15]** | When is Task Vector Provably Effective for Model Editing? A Generalization Analysis of Nonlinear Transformers | 首次对 **Task Vector**（权重差向量）在 **非线性 Transformer** 上进行 **理论可推广性** 分析，提供 **任务添加/任务否定** 的 **概率保证**。 | 在 **概念学习二分类** 场景下，证明 **线性系数选择** 能确保 **外域泛化**；实验在 **Phi‑1.5** 上验证。 | 为 **模型编辑、忘记、跨域** 提供理论支撑，帮助设计更稳健的 **任务向量** 方法。 |
| **[26]** | R‑TPT: Improving Adversarial Robustness of Vision‑Language Models through Test‑Time Prompt Tuning | 在
