# 2025-07-29 · cs.AI · Part 1/1

> 论文数：51 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2025‑07‑29 cs.AI 每日研究动态报告  

**全文约 2600 字，信息密度高，面向科研工作者及对 AI 前沿感兴趣的非专业读者。**  

---

### Ⅰ. 当日热点方向概览  

| 序号 | 方向 | 涉及论文（≈） | 关键议题 |
|------|------|----------------|----------|
| 1 | **LLM 不确定性、可信度与安全评估** | ① Shapley Uncertainty、③ GovRelBench、⑨ MoHoBench、⑲ Self‑Aware Safety Augmentation (SASA)、③９ Libra‑Guard、④5 UserBench、④7 When Truthful Representations Flip、④8 Explainability Through Systematicity、②5 RAG Due Diligence 评估、②4 SAT‑Based Bounded Fitting (ALC)** | 如何在 **问答、政府文本、视觉‑语言、对话** 等任务中量化或提升模型的 **不确定度判别、诚实性、伦理安全**。 |
| 2 | **图结构增强的大模型代理 (GLA) 与规划** | ② Graph‑Augmented LLM Agents、④ Evo‑DKD、④9 CoEx、④ EDGE‑GRPO、④ MixGRPO、④ ST‑GDance、④ CoEx、④ CoEx** | 用 **图、图学习、图卷积或图过滤** 为 LLM 增添 **计划、记忆、工具管理、跨代理协同** 等结构化能力。 |
| 3 | **检索增强生成 (RAG) 与知识库结合** | ⑤ Sherpa Rx、⑭ SafeDriveRAG、⑮ Towards Rigorous Evaluation of RAG、⑦ LUMIR、⑧ Large Language Models for Supply Chain Decisions | 将 **外部知识图谱、指南或专业库** 与 LLM 通过 **检索‑增强** 融合，以 **降低幻觉、提升专业性** 为目标。 |
| 4 | **领域专用大模型与轻量化** | ⑥ LUMIR（红外光谱）、⑧ Large Language Models for Supply Chain、⑬ GovRelBench、⑭ SafeDriveRAG、⑯ Tiny‑BioMoE、⑰ Multi‑Representation Diagrams、⑱ Respiration Transformer、⑲ Libra‑Guard、⑳ LLM‑based Content Classification、②1 Assistax、②2 PHAX、②3 UI‑AGILE、②4 UserBench、②5 Thou Shalt Not Prompt (HAR) | **低资源、少数据、少标注** 环境下的 **高效模型**（如 few‑shot、参数高效微调、结构剪枝或量化）。 |
| 5 | **知识编辑、Ontology 演化与语义指导** | ④ Evo‑DKD、⑤1 CHECK、⑤0 Unifying Post‑hoc Explanations of KGC、④ DualSG、④ Knowledge Editing for Multi‑Hop QA、④ Neuro‑Symbolic Approach for Probabilistic Reasoning、④ Hybrid Causal Identification | 将 **符号/结构化知识** 与 LLM 交叉，**主动生成、校正、解释** 本体或图谱的 **增删改**。 |
| 6 | **多模态诚实/可信度基准** | ⑨ MoHoBench、⑲ SASA、⑭ SafeDriveRAG、⑪ SafeDrive228K、⑫ Self‑Aware Safety Augmentation | 通过 **不可回答的视觉/安全问题** 测试模型的 **拒答、误导抑制** 能力。 |
| 7 | **新基准与评估平台** | ② GLA 综述、②5 RAG Due Diligence、④5 Assistax、④6 MoHoBench、④7 UserBench、④8 Interspeech 2025 Speech Accessibility、④9 ST‑GDance、④0 Probabilistic Active Goal Recognition、④1 EDGE‑GRPO、④2 MixGRPO、④3 DualSG、④4 BellNet、④5 GDAIP、④6 PHAX、④7 UI‑AGILE | 为 **特定任务**（多模态、RL、供链、医学、教育等）提供 **大规模、严格过滤或交互式** 基准，推动 **可复现** 研究。 |
| 8 | **基于 Bayesian 与神经符号的嵌入式智能** | ⑯ Exploring the Link Between Bayesian Inference and Embodied Intelligence、⑰ What Does it Mean for a Neural Network to Learn a “World Model”** | 从 **概率推理** 与 **神经网络表征** 两个视角，探讨 **世界模型** 与 **感知‑行动闭环** 的理论基础。 |
| 9 | **交互式、以用户为中心的 AI** | ⑬ Extrospective Explanations、⑭ StaffPro、⑮ Legible Behaviours in Teams、⑯ UserBench、⑰ Thou Shalt Not Prompt、⑱ PHAX、⑲ UI‑AGILE | 强调 **个性化解释、团队可读行为、主动澄清** 等，以 **提升人‑机协同**。 |
|10| **教育、数学教学与通用推理**| ⑳ Can the current trends of AI handle a full course of mathematics?、⑲ What Does it Mean for a Neural Network to Learn a “World Model”  | 探讨 **AI 在教学大纲、教材组织、解答学生提问** 中的潜力与局限。 |

> **总体趋势**：在 **可信度、可解释性、结构化记忆** 与 **多模态安全** 的需求驱动下，**图结构、检索增强、神经符号融合** 成为提升 LLM 实用性的主要技术路线；同时，**轻量化、少样本** 的专用模型和 **系统化基准** 正快速涌现。

---

### Ⅱ. 代表性工作细化（按方向精选 1‑2 篇）

#### 1. LLM 不确定性与安全评估  
- **Shapley Uncertainty in Natural Language Generation**  
  - 通过 **Shapley 值** 为每个输入 token 计算对回答语义等价的贡献，构建 **连续的“不确定度”度量**。  
  - 证明了该度量满足 **三条基本属性**（单调性、对称性、归一化），并在 **question‑answering、Open‑Domain QA、其他任务** 上超过了 **semantic entropy** 的基线。  
- **MoHoBench: Assessing Honesty of Multimodal LLMs via Unanswerable Visual Questions**  
  - 首次系统化评估 **视觉‑语言模型** 在 **不可回答的视觉问题**（共 12k+ 样本、4 类）时的 **拒答行为**。  
  - 实验显示 **28/30** 主流 MLLM 未能在必要时拒答，表明 **视觉信息对诚实性产生显著影响**。  

#### 2. 图增强的大模型代理  
- **Graph‑Augmented Large Language Model Agents: Current Progress and Future Prospects**  
  - 给出 **功能划分**（规划 → 记忆 → 工具使用）与 **图学习算法**（图卷积、图注意力）在每一环节的贡献，系统梳理了 **GLA** 体系的 **结构化适应性** 与 **多代理协同** 的研究空白。  
- **CoEx – Co‑evolving World‑model and Exploration**  
  - 提出 **层次化状态抽象** 与 **神经符号信念状态**（文本推理 + 代码记忆）相结合的 **双层世界模型**，实现 **动态学习** 与 **规划** 的闭环。  
  - 在 **ALFWorld、PDDL、Jericho** 三大基准上显著超越传统静态 LLM 规划。  

#### 3. 检索增强生成（RAG）与专业知识融合  
- **Sherpa Rx: Validation of Pharmacogenomics Generative AI via Retrieval‑Augmented Generation**  
  - 将 **CPIC 指南** 与 **PharmGKB** 通过 **向量检索+LLM 生成** 结合，构建 **260 条查询** 数据集。  
  - 在 **准确率、完整性、召回率** 上显著优于 **ChatGPT‑4omini**，并在 **20 题真实场景测验** 中达 **90%** 正确率。  
- **SafeDriveRAG**  
  - 为 **自动驾驶安全** 设计 **SafeDrive228K**（228 k 条多模态 Q&A，涵盖事故、极端案例、常识）。  
  - 采用 **多尺度子图检索** 与 **知识图谱 RAG**，在 **5 种主流 VLM** 上分别提升 **4.73%–14.57%** 的安全任务准确率。  

#### 4. 领域专用轻量模型  
- **Tiny‑BioMoE**  
  - 只用 **7.3 M 参数**，在 **4.4 M** 生理信号图像上预训练，提供 **高质量嵌入**。在 **电皮肤、呼吸、血氧、血流量等** 多模态疼痛评估任务上表现与大模型相当。  
- **LUMIR**  
  - 通过 **文献‑驱动的预处理/特征抽取** 与 **few‑shot LLM 提示**，在 **牛奶 NIR、药材、工业废水 COD、Tecator、Corn** 等数据集上达到或超过传统机器学习/深度学习基准，且 **标注成本极低**。  

#### 5. 知识编辑与本体演化  
- **Evo‑DKD: Dual‑Knowledge Decoding for Autonomous Ontology Evolution**  
  - 两条平行解码流：**结构化本体编辑** + **自然语言解释**，通过 **动态注意门** 在单流提示模式下实现协同。  
  - 在 **医疗本体、语义搜索、文化遗产时间轴** 三大用例上，**编辑精度** 与 **下游任务提升** 均显著优于仅结构或仅文本的基线。  
- **CHECK: Knowledge Editing for Multi‑Hop QA Using Semantic Analysis**  
  - 将 **编译‑执行** 类比引入 LLM 推理链：先 **语义分析** 检测链路错误，再 **逻辑优化 + 高温重新提示**，在四个多跳 QA 数据集上提升 **22.8%** 的整体准确率。  

#### 6. 新基准与评估平台  
- **UserBench**  
  - 交互式 Gym 环境，模拟 **用户目标模糊、偏好逐步显露** 场景，评估 **LLM‑agent** 的 **主动澄清** 与 **偏好捕获** 能力。  
  - 主流模型在 “完全对齐用户意图” 上仅 **≈20%**，展示出 **人机协作能力的严重缺口**。  
- **Assistax**  
  - 基于 **JAX 硬件加速** 的 **Assistive Robotics** RL 基准，单机加速 **370×**，并提供 **多代理协作** 场景，帮助评估机器人在 **人与患者** 交互中的 **零射击协同** 能力。  

---

### Ⅲ. 新颖方法与技术亮点  

| 方法 | 创新点 | 适用任务/场景 | 实验效果 |
|------|--------|----------------|----------|
| **Shapley Uncertainty**（①） | 将 **Shapley 贡献分配** 用于 **语义等价** 的连续度量，摆脱阈值硬切 | 问答、生成式评估 | 在 3+ 数据
