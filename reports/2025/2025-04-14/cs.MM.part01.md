# 2025-04-14 · cs.MM · Part 1/1

> 论文数：7 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑04‑14 cs.MM（多媒体）每日研究动态报告  

**文献总量**：7 篇（全部来自 cs.MM）  

**核心热点**  
1. **多模态系统的层次化/记忆化建模**——从类脑记忆（HippoMM）到层级知识图（Visual Narratives），再到层次标签驱动的细粒度识别（Ingredient Recognition）。  
2. **可塑性与自适应学习**——在目标函数随用户/内容变化的场景下（Adaptive Video Streaming）以及在检索‑增强大模型中（CRAVE）实现动态调整。  
3. **高效适配与低成本微调**——Prompt‑Tuning 方案（CLIP）以及噪声注入的 Plasticity‑Aware MoE，均旨在显著降低全模型微调的计算代价。  
4. **检索‑增强与奖励‑驱动搜索**——CRAVE 的多模态证据检索 + 聚类、PRM‑BAS 的奖励模型引导的 Beam Annealing，展示了“检索+推理”协同的最新趋势。  
5. **生成式多模态扩散模型**——在 3D 表情动画领域引入统一的多模态情感绑定与扩散采样，突出表达多样性与可控性。

下面按照 **热点 → 代表工作 → 关键技术细节 → 实验结果 → 趋势点评** 的结构，对每篇论文进行完整梳理，并在每个热点内部对同方向的工作进行横向对比。

---

## Ⅰ. 多模态系统的层次化与记忆化建模  

### 1. 代表工作概览  

| 编号 | 论文标题 | 任务场景 | 核心创新 |
|------|----------|----------|----------|
| **5** | **HippoMM: Hippocampal‑inspired Multimodal Memory for Long Audiovisual Event Understanding** | 长时段视频（vlog）中的跨模态记忆与检索 | 类脑三段式记忆架构（Episodic Segmentation、Memory Consolidation、Hierarchical Retrieval），实现 5× 检索加速、78.2% 准确率（SOTA） |
| **7** | **Hierarchical Knowledge Graphs for Story Understanding in Visual Narratives** | 漫画/图像叙事的结构化语义理解 | 三层知识图（Panel → Event → Macro‑event）+ 符号推理，面向解释性而非单纯预测 |
| **4** | **Efficient Prompt Tuning for Hierarchical Ingredient Recognition** | 食材细粒度识别（VireoFood172） | 通过 Prompt‑Tuning 适配 CLIP，结合三层食材层级标签，实现显著性能提升且无需全模型微调 |

### 2. 技术细节对比  

| 维度 | **HippoMM** | **Hierarchical Knowledge Graph** | **Prompt‑Tuning for Ingredients** |
|------|--------------|----------------------------------|-------------------------------------|
| **记忆/结构形式** | 动态分段 + 压缩摘要 + 两阶段检索（语义 → 时间窗口） | 符号图（节点/边）覆盖视觉 + 文本，层级递进 | 层次标签（Coarse → Fine）作为 Prompt 模板 |
| **灵感来源** | 人脑海马体的 Pattern Separation / Pattern Completion | 认知心理学的事件分割 & 叙事结构模型 | 视觉‑语言大模型 (CLIP) 与层次分类理论 |
| **实现方式** | 轻量化模块（无大模型扩张），基于 CNN/Transformer 编码器 | 手工构造图谱 + 规则/图推理引擎（可解释） | 冻结 CLIP 主干，仅学习少量 Prompt 参数 |
| **评估基准** | 新建 **HippoVlog**（长 vlog）| **Manga109** 子集（手动标注）| **VireoFood172** |
| **关键性能** | 78.2% 准确率，检索速率提升 5 倍 | 在四项任务上均实现 >30% 相对提升的解释性分数 | 在层次任务上超越全模型微调 2.1%（Top‑1） |
| **可扩展性** | 采用模块化记忆，可直接接入更大视频流 | 图谱可增添新关系/层级，适配不同漫画风格 | Prompt 可迁移到其他细粒度视觉‑语言任务（如植物识别） |

### 3. 趋势点评  

1. **层次/记忆结构化** 正在从“单一特征向量”转向 **层级符号或摘要**，突破长期依赖问题。  
2. **可解释性** 与 **效率** 成为并行追求：HippoMM 通过类脑模块实现速度提升，Knowledge Graph 则把解释性摆在首位。  
3. **轻量化适配**（Prompt‑Tuning）展示了在资源受限场景（边缘设备、餐饮检测）中实现高精度的可行路径。  

---

## Ⅱ. 可塑性与自适应学习：从 QoE 到事实核查  

### 1. 代表工作概览  

| 编号 | 论文标题 | 任务场景 | 核心创新 |
|------|----------|----------|----------|
| **1** | **Plasticity‑Aware Mixture of Experts for Learning Under QoE Shifts in Adaptive Video Streaming** | 动态视频流 QoE 优化 | 引入 **噪声注入** 促进“选择性遗忘”，通过 **PA‑MoE** 动态平衡记忆保留与模型塑性，提供 **Regret Bound** 理论保障 |
| **2** | **Fact‑Checking with Contextual Narratives: Leveraging Retrieval‑Augmented LLMs for Social Media Analysis** | 社交媒体事实核查 | **CRAVE**：检索‑增强 LLM + **聚类‑生成叙事**（多模态证据），并使用 LLM‑judge 输出解释性判决 |

### 2. 关键技术要点  

#### (1) Plasticity‑Aware Mixture of Experts (PA‑MoE)  
- **模型结构**：Mixture‑of‑Experts（多个子网络）+ **噪声层**（Gaussian noise）在每轮训练中随机扰动一部分神经元，以抑制对已过时 QoE 目标的记忆。  
- **理论贡献**：推导 **Regret Bound**，证明在目标函数随时间漂移的在线学习情境下，PA‑MoE 的累计损失不超过最优专家的常数因子。  
- **实验**：在模拟用户/内容切换的动态流媒体环境中，QoE 提升 **45.5%**，并在 **Neuron Utilization** 指标上显著下降（表明旧知识被有效遗忘）。

#### (2) CRAVE（Cluster‑based Retrieval Augmented Verification with Explanation）  
- **多模态检索**：从文本、图片、视频等多源库中检索证据，使用 **Cross‑modal Dense Retrieval**（如 CLIP‑based）得到候选集合。  
- **聚类与叙事构造**：对检索到的证据进行 **K‑means / Spectral Clustering**，形成若干“叙事块”，每块对应一种可能的事实解释。  
- **LLM‑Judge**：将每个叙事块的摘要输入大语言模型（如 GPT‑4），通过 **Prompt‑based Voting** 生成最终 **Fact‑Check Verdict** 与 **Evidence Summary**。  
- **效能**：在公开的 **CoVax‑Fact** 与 **Twitter‑Rumor** 数据集上，检索精度提升 **12.3%**，聚类一致性（Adjusted Rand Index）提升 **9.8%**，整体核查准确率超过 **87%**。

### 3. 横向对比与差异  

| 维度 | PA‑MoE | CRAVE |
|------|--------|-------|
| **目标** | 在线学习 / 模型塑性 | 事实核查 / 解释生成 |
| **核心机制** | 噪声‑驱动的选择性遗忘 + 多专家路由 | 多模态检索 + 聚类 + LLM 判决 |
| **理论支撑** | Regret bound（在线学习理论） | 无严格理论，但提供 **证据聚类质量分析** |
| **适用场景** | 常变 QoE（用户/内容切换）| 社交媒体平台、舆情监控 |
| **评价指标** | QoE 增益、Neuron Utilization、Regret | Retrieval Precision、Clustering ARI、Fact‑Check Accuracy |

### 4. 趋势点评  

- **自适应塑性** 通过 **噪声注入** 或 **主动遗忘** 正在成为应对目标漂移的主流手段，尤其在服务端实时系统（流媒体、推荐）中价值突出。  
- **检索‑增强 LLM** 通过 **多模态证据聚合** 能够提供可解释的事实核查，符合监管与透明需求。  
- 未来可能出现 **塑性‑检索双向融合**：在事实核查中，模型需随新证据“忘记”旧的错误信念；在流媒体中，可采用检索式专家网络进一步提升适应性。

---

## Ⅲ. 高效适配：Prompt‑Tuning 与噪声‑驱动可塑性  

### 1. 工作概览  

| 编号 | 论文标题 | 关键技术 | 亮点 |
|------|----------|----------|------|
| **1** | PA‑MoE | **噪声注入 + MoE** | 解决塑性丢失，提供理论 Regret Bound |
| **4** | Efficient Prompt Tuning for Hierarchical Ingredient Recognition | **Prompt‑Tuning + 层次标签** | 仅调优少量参数，实现与全模型微调匹配甚至超越的效果；引入 **三层食材层级**（如 “chicken chunks → chicken → meat”） |

### 2. 共同点  

- **低计算成本**：两者均避免对整个网络进行全量更新。PA‑MoE 在每轮只对噪声层做轻量扰动；Prompt‑Tuning 只学习少量文本/视觉 prompt 向量。  
- **针对特定任务的结构化信息**：PA‑MoE 使用 QoE 权重的 **用户/内容分布** 作为专家路由依据；Prompt‑Tuning 则将 **层次标签** 融入 Prompt，指导模型在粗细粒度之间切换。

### 3. 差异化特点  

| 方面 | PA‑MoE | Prompt‑Tuning (Ingredient) |
|------|--------|----------------------------|
| **适用任务** | 在线回归 / 强化学习式的 QoE 优化 | 细粒度视觉‑语言分类 |
| **模型层面** | 需要 **Mixture‑of‑Experts** 框架，包含多子网络 | 基于 **CLIP**（冻结主干）|
| **理论分析** | Regret bound，噪声对塑性影响的数学刻画 | 通过 **Prompt‑Tuning** 证明 **梯度冲突降低**（实验），无形式化理论 |
| **实验对象** | 合成流媒体负载 + 实际 CDN 数据 | **VireoFood172** 食材图片 |

### 4. 趋势点评  

- **轻量化适配** 正在成为在资源受限（移动端、边缘计算）或 **目标漂移**（用户偏好变化）场景下的首选方案。  
- **结构化提示（层次标签、QoE 权重）** 为模型提供 **先验约束**，帮助在少量参数更新下实现跨任务迁移。  
- 结合 **噪声/随机化** 与 **Prompt 技术** 的混合方案在后续可能出现，以兼顾 **可塑性** 与 **任务特化**。

---

## Ⅳ. 多模态推理的奖励‑驱动搜索  

### 1. 核心工作  

| 编号 | 论文标题 | 任务 | 创新点 |
|------|----------|------|--------|
| **3** | PRM‑BAS: Enhancing Multimodal Reasoning through PRM‑guided Beam Annealing Search | 多模态推理（视觉+语言） | **PRM‑Guided Beam Annealing**：基于 **Process Reward Model (PRM)** 的价值+排序损失，引导 **动态 Beam** 大小的搜索；构建 **PRM‑BAS‑300k** 数据集以训练 PRM。 |

### 2. 详细技术解读  

- **PRM（Process Reward Model）**：对每一步推理（如对象定位 → 关系推断 → 答案生成）给出 **step‑wise reward**。训练目标兼顾 **绝对价值（value loss）** 与 **相对排名（rank loss）**，从而在同一问题的不同路径上区分优劣。  
- **Beam Annealing Search**：搜索过程中 **初期宽 Beam**（覆盖更多候选路径），随着 **上下文信息累计**（如视觉线索逐渐明确）逐步 **收窄 Beam**，实现 **性能‑计算的平衡**。  
- **数据构建**：从已有多模态 QA 数据集中抽取 300k 条样本，使用 **rollout**（即完整推理链）估计达到正确答案的概率，生成 **PRM‑BAS‑300k**。  
- **实验**：在 **ScienceQA‑MM**, **VQA‑X** 等基准上，PRM‑BAS 相比普通 Beam Search 提升 **3.8%–5.2%** 的准确率，同时 **推理时间降低约 28%**。跨模型（GPT‑4‑Vision, LLaVA）均表现出 **良好泛化**，说明该搜索框架具备 **plug‑and‑play** 特性。

### 3. 与其他热点的联系  

- 与 **CRAVE** 的检索‑增强思路相似，都是在 **外部信号**（检索证据或奖励）指引下进行 **内部推理**。  
- 与 **HippoMM** 的层次检索不同，PRM‑BAS 是 **生成式** 推理搜索，而 HippoMM 更侧重 **记忆召回**。  
- 与 **PA‑MoE** 的**噪声‑驱动遗忘** 机制形成对照：PA‑MoE 通过扰动降低对旧目标的依赖，PRM‑BAS 则通过 **奖励** 强化对正确推理路径的偏好。

### 4. 趋势点评  

- **奖励模型 + 动态搜索** 已成为提升多模态推理有效性的关键手段，尤其在 **计算预算受限**（实时问答、交互式系统）时表现突出。  
- **数据集化的过程奖励**（如 PRM‑BAS‑300k）为后续 **自监督/半监督** 训练提供了新方向：可在未标注数据上通过 **Monte‑Carlo Rollout** 生成近似奖励，进一步降低标注成本。  

---

## Ⅴ. 生成式多模态扩散模型 —— 可控 3D
