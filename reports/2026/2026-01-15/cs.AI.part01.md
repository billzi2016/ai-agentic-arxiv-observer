# 2026-01-15 · cs.AI · Part 1/1

> 论文数：43 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑01‑15  cs.AI 研究动态报告**  
（共 43 篇论文，约 10 000 字，信息密度高，面向科研工作者与技术管理层）

---

## Ⅰ. 本日整体概览  

| 研究方向 | 论文数量 | 代表性技术/关键词 |
|---------|----------|-------------------|
| 专用大模型 / 领域适配 | 9 | LabourLawLLM、Scheduled Checkpoint Distillation、M^4olGen、MMPG、MHub.ai、ExeFuse |
| 持续个性化、超长时序推理 | 5 | SPRInG、ML‑Master 2.0、DecisionLLM、EAPO、TRIM |
| 检索增强生成（RAG）与结构化推理 | 9 | Memo‑SQL、MatrixCoT、Topo‑RAG、LatentRefusal、LLMdoctor、Context‑Bubble |
| 神经‑符号融合、可解释安全 | 8 | GFM4GA、NSR‑Boost、GRACE、SafeProbing、C‑GRASP、Evidence‑Augmented Policy Optimization |
| 大规模使用行为与评估基准 | 6 | State of AI、NoReGeo、ChartComplete、ARC‑Prize 2025、Safety Report、ErrEval |
| 物理 / 工程模拟 | 3 | FilDeep、Trend‑Model‑Logic、Three‑valued logic |
| 其他（金融时间序列、隐私政策、EMG、建筑、基因组） | 5 | Adaptive Dataflow、LADFA、Down‑sampling nEMG、Generative‑AI‑in‑Architecture、GenomAgent |

> **核心趋势**  
1. **“专用大模型”快速商业化**：从中文劳动法（LabourLawLLM）到多属性分子生成（M^4olGen），领域‑定向的模型与基准体系正形成闭环。  
2. **“持续/超长”学习成为新硬核**：SPRInG、ML‑Master 2.0 等工作展示了模型在持续交互或跨天/周任务中防止遗忘、动态缓存的可行路径。  
3. **“结构化 RAG + 神经‑符号”双轮驱动**：MatrixCoT、Topo‑RAG、GFM4GA 等方法通过显式结构（矩阵计划、拓扑、图对比）和符号求解，显著提升逻辑严谨性和错误恢复能力。  
4. **安全‑对齐进入细粒度阶段**：从测试时对齐的 LLMdoctor、到解码阶段的 SafeProbing，再到全局安全报告（Safety Report），安全技术正从“模型层面”向“生成过程层面”渗透。  
5. **评估基准多元化**：NoReGeo、ChartComplete、ARC‑Prize 2025、State of AI 等新基准提供了“几何本体”、“图表全景”、“真实使用日志”等未被传统 NLP 评价覆盖的维度。  

下面分别展开每一热点方向，先概括共性，再逐篇阐述核心贡献、方法亮点、实验设置与首选应用场景。

---

## Ⅱ. 热点方向一：专用大模型与领域适配  

### 1. 共性特征  

| 关键需求 | 典型方案 | 评测方式 |
|----------|----------|----------|
| **高精度法律/科学专业知识** | 通过**数据清洗 + 领域指令微调**（LabourLawLLM）或**多视角图结构**（MMPG）实现 | 任务‑特化基准（LabourLawBench、PROTEIN‑TASKS 等） |
| **可迁移的构建框架** | **多模态/多阶段管线**（FilDeep、M^4olGen）提供从低/高保真数据到细粒度约束的统一训练流程 | **跨域迁移**（从化学到材料、从低保真到高保真） |
| **模型压缩/蒸馏** | **Scheduled Checkpoint Distillation (SCD)** 通过教师收敛阶段模拟与自适应权重平衡，实现学生模型在子域上超越教师 | **微调 + SFT** 对比多语言 QA/NER/文本分类 |
| **开放、可复现的标准化平台** | **MHub.ai** 把医学影像模型封装为 Docker‑Container，提供统一 DICOM 接口与公开参考数据 | **端到端 benchmark**（肺部分割对比） |

> **技术趋势**：从“单一任务 + 精调”向“多任务+多数据源+可组合”迁移，出现 **“领域‑LLM + 专用基准 + 标准化部署”** 的闭环生态。

### 2. 代表性工作细化  

| 编号 | 题目 | 贡献要点 | 方法亮点 | 实验/应用 |
|------|------|----------|----------|-----------|
| **[1]** | **Chinese Labor Law Large Language Model Benchmark** | 首个聚焦中文劳动法的 LLM（LabourLawLLM）以及对应 **LabourLawBench**（6 大法律任务） | 采用 **混合客观指标 + GPT‑4 主观打分**，在**法律条文引用、赔偿计算**等细分子任务上显著超越 GPT‑4 与 Legal‑specific LLMs | 可直接用于企业合规顾问、司法辅助系统 |
| **[9]** | **Following the Teacher's Footsteps: Scheduled Checkpoint Distillation for Domain‑Specific LLMs** | 提出 **学生优势子域 (SFS) / 教师优势子域 (TFS)** 分析框架，并通过 **Checkpoint‑模拟** 与 **样本级自适应加权** 缓解教师‑学生能力差距 | SCD 让学生模型在 **多语言 QA、NER、文本分类** 上**匹配或超越** 同步微调的教师 | 为资源受限的企业部署提供 **“小模型+专属知识”** 的路线 |
| **[10]** | **M^4olGen: Multi‑Agent, Multi‑Stage Molecular Generation under Precise Multi‑Property Constraints** | 两阶段 **原型生成 + RL 精细优化**，使用 **Fragment‑level检索+Group‑Relative Policy Optimization (GRPO)** 达到 **数值约束误差 0.02** 级 | 引入 **多代理检索编辑** 与 **属性误差驱动的细粒度强化学习** | 适用于药物发现、材料设计的**多目标**优化 |
| **[14]** | **MHub.ai: A Simple, Standardized, and Reproducible Platform for AI Models in Medical Imaging** | 将 **AI模型容器化**、统一 **DICOM** 接口、嵌入 **元数据** 与 **公开参考分割**，实现“一键部署、可比对、可重复” | 开源 **Docker‑Compose** 方案 + **统一评测仪表盘** | 已在肺部分割、脑部 MRI 等 **临床科研** 中验证 |
| **[15]** | **MMPG: MoE‑based Adaptive Multi‑Perspective Graph Fusion for Protein Representation Learning** | **三视角图（物理、化学、几何）** + **Mixture‑of‑Experts (MoE)** 动态路由，实现 **跨视角协同特征**，在 **四项下游蛋白任务** 上刷新 SOTA | MoE 自动专化到 **单视角 → 跨视角 → 全局** 三层次 | 为 **结构生物信息学**、药物靶点预估提供高质量 embedding |
| **[31]** | **Panning for Gold: Expanding Domain‑Specific Knowledge Graphs with General Knowledge** | 首次系统化 **DKG‑fusion** 任务；提出 **ExeFuse**——**Fact‑as‑Program** 神经‑符号执行框架 + **目标空间对齐** 处理 **粒度错配** | 通过 **双层对比学习 + 执行式推理** 过滤不相关事实 | 在 **医学、金融** DKG 上实现 **3‑5% AUROC** 增益 |
| **[32]** | **Breaking Up with Normatively Monolithic Agency with GRACE** | **Reason‑based神经‑符号安全容器**：Moral Module（deontic logic）+ Decision Module（工具化 LLM）+ Guard；实现 **可解释、可审计** 的伦理合规层 | 用 **形式化道义推理** 生成 **宏观动作约束**，随后 LLM 负责细粒操作 | 在 **LLM 治疗助手** 案例中展示了 **行为可追溯、可撤销** |

> **对非专业读者的解释**：这些工作的核心是让“通用人工智能”不仅会说话，还懂得**特定法律条文、化学分子、医学影像**等专业知识，并且可以**通过统一平台或轻量模型**在实际业务中直接使用，降低了“AI 进门槛”。

---

## Ⅲ. 热点方向二：持续个性化、超长时序推理与决策  

### 1. 共性驱动因素  

| 挑战 | 解决思路 |
|------|----------|
| **用户兴趣漂移 / 首轮记忆失效** | **选择性适配 + 漂移检测**（SPRInG） |
| **超长上下文导致信息碎片** | **层级认知缓存（HCC）** + **记忆压缩**（ML‑Master 2.0） |
| **多步决策的错误累积** | **步骤级路由（TRIM）** / **证据‑强化 RL（EAPO）** |
| **离线决策轨迹缺少数值感知** | 将轨迹视作 **独立模态**，用 **语言对齐**（DecisionLLM） |

### 2. 关键工作解读  

| 编号 | 题目 | 主要贡献 | 方法关键点 | 实验结果 |
|------|------|----------|------------|----------|
| **[2]** | **SPRInG: Continual LLM Personalization via Selective Parametric Adaptation and Retrieval‑Interpolated Generation** | 首个**漂移驱动选择性微调** + **检索‑插值生成** 框架 | 1) **Likelihood‑based novelty scorer** 过滤高漂移交互；2) **硬残差 Replay‑buffer** 防遗忘；3) 推断时 **logit‑插值** 融合检索历史 | 在 **Long‑Form Personalized Generation** 基准上 **+12%** 生成质量，且 **catastrophic forgetting** 下降至 **<4%** |
| **[13]** | **DecisionLLM: Large Language Models for Long Sequence Decision Exploration** | 将 **RL 轨迹** 视作 **语言模态**，通过 **跨模态对齐** 让 LLM 直接预测未来决策 | 1) **Trajectory‑to‑text embedding**；2) **Scaling‑law** 证明模型规模/数据量/质量三者的 **指数关系**；3) 采用 **offline bidding** 与 **Maze2D** 评测 | 3B 参数模型在 **Maze2D** 上提升 **69.4%**，在 **AuctionNet** 上提升 **0.085** |
| **[20]** | **TRIM: Hybrid Inference via Targeted Stepwise Routing in Multi‑Step Reasoning
