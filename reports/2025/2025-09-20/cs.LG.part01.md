# 2025-09-20 · cs.LG · Part 1/1

> 论文数：30 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑09‑20 cs.LG 日度研究动态报告  

**数据来源**：本日 arXiv cs.LG 类别共收录 30 篇论文（标题+摘要）。报告全部基于摘要原文撰写，未进行任何推断或捏造。  

---

## 一、全局热点概览  

| 主题 | 代表性关键词 | 主要驱动因素 |
|------|--------------|--------------|
| **公平‑偏差消除 & 兼容表示** | Mutual Information, Group‑DRO, λ‑Orthogonality, KAN, GMC | 社会责任、跨模型迁移、法规要求 |
| **LLM + 检索/外部知识融合** | Retrieval‑Augmented Generation (RAG), Graph‑Retriever, Soft‑Embeddings, DISCO, Selective Sampling, Co‑Training | 解决 LLM 幻觉、提升专业领域准确性、降低算力成本 |
| **生成模型稳健性与采样理论** | Model Collapse, Entropy‑based data selection, τ‑leaping, Hyperbolic optimization | 大规模 AI‑generated 数据循环使用、离散/连续扩散模型效率 |
| **高维控制‑强化学习** | Multi‑Agent RL, Hypernetworks, Parametric PDEs, Process Reward Models | 复杂物理系统（流体、密度）需分布式控制，提升 sample‑efficiency |
| **时序预测 & 长尾学习** | Heavy‑rainfall, Long‑tail, PCA‑PR‑Seq2Seq‑Adam‑LSTM | 天气、能源等关键基础设施对极端事件的预测需求 |
| **可解释/可审计模型** | Kolmogorov‑Arnold Networks (KAN), Positional Encoding, Geometric Mixture Classifier (GMC) | 医疗、金融等高风险领域的透明度要求 |
| **跨模态合成与安全** | mmWave radar synthesis, Graph‑based intrusion detection | 传感成本高、网络安全威胁日益严峻 |
| **理论综述与新工具** | Learning‑from‑Observation (LfO) survey, Hyperbolic optimisation | 为后续研究提供系统化框架与新算法基石 |

> **简要科普**：  
> - **公平/偏差**：在机器学习中，模型如果只对“有优势”的群体表现好，可能会放大社会不公平。本文系列通过约束 **互信息** 或 **基于群体的鲁棒优化** 来削弱这种偏差。  
> - **检索‑增强生成**：让语言模型在回答时先去外部知识库“查资料”，能显著降低“幻觉”。新方法让检索过程直接在 **图结构** 中进行，并与 LLM **端到端联合训练**。  
> - **模型坍塌**：当模型不断在自己生成的合成数据上再训练时，生成的内容会从“创新”逐渐退化为“记忆”已有样本。  
> - **高维控制**：传统强化学习在 10⁶ 维的 PDE 系统上几乎不可能直接训练，**多智能体** 与 **超网络** 让每个局部代理只负责自己位置的状态，从而突破维度诅咒。  

---

## 二、主题细分与代表性工作  

### 1️⃣ 公平‑偏差消除 & 兼容表示  

| 论文 | 任务/场景 | 关键技术 | 主要贡献 |
|------|-----------|----------|----------|
| **[1] Towards Universal Debiasing for Language Models‑based Tabular Data Generation** | 表格数据生成（高风险金融、招聘等） | 同时最小化 **advantaged** 与 **protected** 属性的 **mutual information**；基于 LLM 的 **autoregressive** 与 **analytic sampling** 直接计算 MI；两种实现 **UDF‑DPO**（Direct Preference Optimization） 与 **UDF‑MIX**（不调参） | 提出首个 **统一** 的信息论去偏框架，可在保持生成质量的同时显著提升公平性，且计算开销低于数值估计。 |
| **[3] FairTune: A Bias‑Aware Fine‑Tuning Framework Towards Fair Heart Rate Prediction from PPG** | 心率预测（ICU、可穿戴、手机） | 在 **PPG‑GPT** 基础模型上加 **class‑weight (IF)**、**GroupDRO**、**adversarial debiasing (ADV)** 三种公平化策略；系统评估 **MAE** 与 **性别公平差距** | 证明普通 Fine‑tuning 可大幅降低误差，却可能扩大性别公平差距；引入 **FairTune** 后在不牺牲精度的前提下降低公平差距，且内部 **embedding** 表现出更少的群体聚类。 |
| **[15] λ‑Orthogonality Regularization for Compatible Representation Learning** | 表征兼容性（模型升级、跨模型检索） | 在 **仿射变换** 上加入 **λ‑Orthogonality** 正则，使变换既能 **适配** 新分布，又保留 **原始几何结构** | 在多种网络与数据集上证明能够保持 **zero‑shot** 性能，同时实现新旧模型之间的 **兼容性**，为实际系统升级提供低成本解决方案。 |

> **趋势**：公平化已从 “后处理” 走向 **训练阶段即约束**（MI、GroupDRO），并兼顾 **可扩展性**（无需对大模型全参微调）。兼容表示正通过 **松散正交约束** 让模型升级更平滑。

---

### 2️⃣ LLM + 检索 / 外部知识融合  

| 论文 | 场景 | 创新点 | 实验亮点 |
|------|------|--------|----------|
| **[5] GRIL: Knowledge Graph Retrieval‑Integrated Learning with Large Language Models** | 多跳推理问答（开放域） | **端到端可训练** 的图检索器；**attention‑based grow‑prune** 动态扩展/裁剪子图；把结构信息 **软 Token** 与 **口语化图** 共同注入 LLM；使用 **LLM logits** 直接做检索器监督（无需显式实体标签） | 在 3 大 QA 基准上实现 **SOTA**，并首次在 **无标签** 开放域场景下跑通端到端图‑LLM 联合学习。 |
| **[6] Federated Learning with Ad‑hoc Adapter Insertions: The Case of Soft‑Embeddings for Training Classifier‑as‑Retriever** | Edge‑device 检索（资源受限） | **冻结小语言模型** (SLM) + **前置 Adapter** 生成 **soft embeddings**；**Classifier‑as‑Retriever** 替代向量搜索；配合 **联邦学习 + 差分隐私** 进行在线微调 | 理论证明 **非凸** 梯度收敛；实验显示软嵌入提升检索准确率，且 FL 能显著加速收敛，符合 **隐私‑算力** 双重需求。 |
| **[21] DISCO: Disentangled Communication Steering for Large Language Models** | LLM **steering**（概念控制） | 直接在 **attention query / value** 空间注入 **steering vectors**；通过 **线性可分性** 分析证明该空间更适合概念调控 | 在 LLaMA 3.1 8B 与 Gemma 2 9B 上相较于传统 **residual‑stream**/**head** 控制提升 **19.1%** 效能分数。 |
| **[30] Control the Temperature: Selective Sampling for Diverse and High‑Quality LLM Outputs** | 高温采样的 **质量‑多样性** 权衡（数学推理） | **风险度量** 判断当前 token 是否适合 **高温采样**；轻量 **分类器** 预测风险；实现 **动态 greedy ↔ high‑temp** 切换 | 在数学推理基准上显著提升 **准确率‑多样性** 折中，且仅带来极低推理延迟。 |
| **[7] LLM‑Guided Co‑Training for Text Classification** | 半监督文本分类（大量未标注） | 使用 **LLM 生成标签** 作为目标；两网络 **互相加权** 交叉更新；权重基于 **网络对 LLM 标签的置信度** 动态计算 | 在 5/5 基准上实现 **SOTA**（4/5 数据集），Friedman 检验排名第一，展示 **LLM 作为知识放大器** 的新范式。 |
| **[24] Conversational Orientation Reasoning (COR)** | 多模态空间指向（中英文对话） | **MCoT**：三步结构化链式思考 + **课程学习** 在 Taiwanese‑LLM‑13B‑Chat 上微调；支持 **ASR‑噪声**、**code‑switch** | 在干净转录上 100% 正确，在实际 ASR 转录上 98.1%，显著优于单模态或无结构基线，证明 **结构化 CoT** 在空间推理中的有效性。 |
| **[25] Solving Freshness in RAG: A Simple Recency Prior and the Limits of Heuristic Trend Detection** | RAG 时间新鲜度（网络安全） | **简单的 Recency Prior**（基于文档时间戳）| 在新鲜度任务上 **准确率 1.00**；对比的 **聚类趋势检测** 仅 0.08 F1，说明 **显式时间先验** 比复杂启发式更可靠。 |

> **趋势**：从 **“检索‑后处理”** 向 **“检索‑前置、端到端共同优化”** 演进；**轻量适配层**（Adapter、Soft‑Embeddings）与 **联邦学习** 成为在边缘设备部署的关键手段；**Steering** 与 **Selective Sampling** 把 **控制粒度** 推向更细的 **attention‑内部** 结构。

---

### 3️⃣ 生成模型稳健性与采样理论  

| 论文 | 关注点 | 方法要点 | 关键发现 |
|------|--------|----------|----------|
| **[4] A Closer Look at Model Collapse: From a Generalization‑to‑Memorization Perspective** | Diffusion 模型递归训练的 **模型坍塌** | 将坍塌视为 **entropy 下降 → 记忆化**；提出基于 **synthetic data entropy** 的 **数据筛选** | 通过熵阈值筛选显著提升递归生成的 **视觉质量 & 多样性**，成功阻断坍塌。 |
| **[19] Discrete Diffusion Models: Novel Analysis and New Sampler Guarantees** | 离散扩散（文本、图） | 用 **微分不等式** 替代 **Girsanov**，推导 **KL‑收敛** 上界；对 **τ‑leaping**、**Euler**、**Tweedie τ‑leaping** 给出 **线性**（而非二次）随词表大小的收敛率 | 首次提供 **词表规模线性** 的理论保证，极大提升大词表离散生成的可解释性。 |
| **[27] Hyperbolic Optimization** | 在 **双曲空间** 上的 **SGD/Adam** 与 **扩散模型** 训练 | 将 **Riemannian SGD** 推广为 **Hyperbolic Adam**；在 **Poincaré 球** 上对 **扩散模型** 的 **Langevin** 动力学进行时间离散 | 在若干数据集上实现 **更快收敛**（尤其在参数远离最优时），且不牺牲生成质量，展示 **非欧几里得优化** 的实际价值。 |

> **趋势**：对生成模型的 **退化机制**（从 “泛化” 到 “记忆”）进行 **信息论度量**，并通过 **entropy‑驱动的数据过滤** 或 **更严谨的采样理论** 对抗；同时 **几何优化**（双曲）正被引入到扩散训练，以提升早期收敛速度。

---

### 4️⃣ 高维控制‑强化学习  

| 论文 | 目标系统 | 创新方法 | 实验表现 |
|------|----------|----------|----------|
| **[16] HypeMARL: Multi‑Agent Reinforcement Learning For High‑Dimensional, Parametric, and Distributed Systems** | PDE‑约束的 **密度/流体** 控制 | **超网络 (Hypernetworks)** 为每个代理的 **policy/value** 生成参数；**正弦位置编码** 捕获相对坐标；**MB‑HypeMARL** 用 **surrogate dynamics** 大幅减少环境交互（≈ 10×） | 在多个高维控制任务上超越最先进的 **decentralized MARL
