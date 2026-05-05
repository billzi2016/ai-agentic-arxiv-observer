# 2026-05-05 · cs.AI · Part 1/1

> 论文数：45 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑05‑05 cs.AI 日度研究动态报告**  
*共 45 篇论文（第 1/1 部分）*  

---

## 目录
1. 📌 热点概览  
2. 🔎 代表性工作逐篇解读  
3. 🆕 新颖方法与技术亮点  
4. 📈 值得关注的趋势与未来方向  

---

## 1. 📌 热点概览  

| 热点方向 | 涉及篇数 | 关键技术/概念 | 典型代表 |
|----------|----------|--------------|----------|
| **智能体安全、记忆与道德推理** | 8 | ROME/ARISE 安全基准、记忆电路分析、机器伦理路由、恢复补偿 (RAC)、记忆层级 (MEMTIER) | ① ROME & ARISE、④ Agent Memory Circuit、⑭ Moral Routing、⑦ RAC、⑧ UFCOD（跨域 OOD）与⑭‑⑮ 伦理控制 |
| **长程规划、任务分解与自我提升** | 9 | 原子能力拆解、Self‑Improvement、TraceLift、Evol‑LM、LaF‑MCTS、Coarse‑to‑Fine 工作流、GLANCE 探索、SOAR (仓储调度) | ② Travel‑Planning、⑮ Fast High‑Quality Plan、⑯ AdapShot、⑲ MEMTIER、⑬ Workspace‑Bench、⑳ GLANCE、⑳‑②⁴ SOAR |
| **多模态检索与感知** | 7 | ReasonAudio（音频‑文本推理）、Experience‑RAG、Search‑Agent (OpenSeeker‑v2)、Pro²Assist（AR 视觉‑语言）、视觉曝光 (Visual Exposome)、VLM 可靠性探针 | ⑤ ReasonAudio、③² Experience‑RAG、③⁵ OpenSeeker‑v2、③⁸ Pro²Assist、⑽ Visual‑Exposome、④⁵ VLM‑Reliability |
| **大规模组合优化与工具协同** | 6 | LLM‑辅助的 Flexible‑MCTS、分层记忆、任务‑驱动工具调用、Agent‑Orchestrated Multi‑Agent Evolution (ROME)、实时调度 (SOAR) | ③ LaF‑MCTS、⑨ Covert SemCom、⑳‑②⁴ SOAR、⑦ RAC、⑭ Moral‑Routing、⑩ MoR（异构 VLM 联邦） |
| **跨域 OOD 检测 & Few‑Shot 泛化** | 2 | UFCOD‑基于扩散轨迹的几何能量、Contextual Multi‑Objective Optimization | ⑧ UFCOD、③⁰ Contextual Multi‑Objective |
| **联邦学习与持续适应** | 2 | Preference‑Based Federated Alignment (MoR)、CASCADE（部署时持续学习） | ⑩ MoR、④⁴ CASCADE |
| **金融时序推理 & 医疗对话** | 3 | FinSTaR（金融时间序列推理）、SymptomAI（日常症状诊断） | ⑪ FinSTaR、③³ SymptomAI、⑽ Visual‑Exposome（健康关联） |
| **神经符号、推理与生成加速** | 4 | 规范化不一致信号 (PIS)、并行前缀验证 (PARSE)、隐式演绎 Scaling、Attention‑Based Neuro‑Symbolic Rule Extractor (ANDRE) | ③⁹ PIS‑Neuro‑Symbolic、④⁰ PARSE、④² Implicit Deductive Scaling、③⁷ ANDRE |
| **系统评估、基准与行为分析** | 6 | 预测基准 OracleProto、Agent Island 动态游戏基准、Workspace‑Bench、LongMemEval‑S、Agent‑Island、记忆诊断 | ⑲ OracleProto、④¹ Agent Island、⑬ Workspace‑Bench、⑫ Real‑Time Autonomous Driving Robustness、④⁶ Agent‑Island (重复) |

> **整体感受**：本日的论文集中，**“智能体安全/记忆”** 与 **“长程规划/自我提升”** 两大主题最为集中，显示学界正从 **安全基准 → 机制解释 → 体系化补偿** 形成完整闭环；在 **多模态检索** 与 **大规模组合优化** 方向，LLM 与外部工具的深度协同（工具增强、检索管道、搜索轨迹）正成为标准配置；**跨域 OOD 检测**、**联邦对齐** 与 **持续适应** 则提供了 **“从实验室到真实部署”** 的可行路径。

---

## 2. 🔎 代表性工作逐篇解读  

> **说明**：以下每篇均严格基于摘要，仅摘录核心贡献、方法特点、实验对象或应用场景，未进行任何推断。

### 1️⃣ Enhancing Agent Safety Judgment (ROME / ARISE)  
- **问题**：现有安全基准只关注明确风险，难以评估模型在 *隐蔽*、*歧义* 场景下的判断能力。  
- **方法**：  
  - **ROME**：Red‑team Orchestrated Multi‑agent Evolution。通过 **受控重写** 将 100 条已知不安全轨迹转化为 300 条更具欺骗性的评估实例，保持原风险标签。  
  - **ARISE**：Analogical Reasoning for Inference‑time Safety Enhancement。检索外部 “ReAct‑style” 类比安全轨迹，作为结构化推理示例注入，提升推断安全判断而无需再训练。  
- **实验**：在最新前沿模型上，ROME 挑战集显著降低安全判断准确率，尤其是隐藏风险案例。ARISE 在不改变模型本体的情况下提升判断质量，但仅作为任务特定的鲁棒性增强。  

### 2️⃣ Revisiting the Travel Planning Capabilities of LLMs  
- **任务拆解**：将旅行规划细分为 **约束抽取、工具使用、计划生成、错误识别、错误纠正** 五个原子子能力。  
- **评估方案**：使用 **oracle** 中间上下文，隔离每个子任务的错误来源。  
- **发现**：LLM 在显式约束抽取上表现良好，**隐式、开放世界需求** 抽取差；计划生成出现结构性偏差；自我纠错表现为 “过度敏感 + 错误坚持”。  

### 3️⃣ Automated Large‑scale CVRP Solver Design via LLM‑assisted Flexible MCTS (LaF‑MCTS)  
- **难点**：LSCVRP（上千节点）对传统求解器仍然困难，且 **分解策略** 与 **子求解器配置** 需要大量人工经验。  
- **框架**：  
  - **三层决策层级**：自动生成 **节点划分策略 → 子求解器选择 → 参数配置**。  
  - **语义剪枝**：消除冗余代码片段；**分支再生** 维持搜索多样性。  
- **结果**：在 CVRPLib 上，LaF‑MCTS 自动合成的求解器超越多种最先进的 CVRP 求解器。  

### 4️⃣ What Happens Inside Agent Memory? Circuit Analysis from Emergence to Diagnosis  
- **目标**：解析 LLM‑agent 记忆的内部 **写‑管理‑读** 回路。  
- **发现**：  
  1. **路由电路** 在 0.6B 参数模型就已出现；**内容电路** 需要 ≥4B 参数才可检测。  
  2. **共享枢纽**（后层）在基础模型中已经存在，记忆框架只是对其进行方向性调度。  
- **工具**：基于该电路结构，研发 **无监督阶段级诊断器**，在记忆失效定位上达 **76.2%** 准确率，领先有监督基线 13% 点。  

### 5️⃣ ReasonAudio: A Benchmark for Evaluating Reasoning Beyond Matching in Text‑Audio Retrieval  
- **数据**：1k 查询 + 10k 复合音频，覆盖 **否定、顺序、重叠、时长、混合** 五大推理任务。  
- **实验**：10 大 SOTA 检索模型均在 **否定** 与 **时长** 任务上表现极差，说明当前对 **推理** 的捕获能力不足。  
- **洞见**：即使是基于 **Multimodal LLM** 的嵌入模型，也未能通过对比学习保留后端 LLM 的推理能力。  

### 6️⃣ GeoDecider: A Coarse‑to‑Fine Agentic Workflow for Explainable Lithology Classification  
- **创新**：将岩性分类转化为 **专家式多阶段工作流**（粗分类 → 工具增强推理 → 地质后处理），全程 **无需微调 LLM**。  
- **结果**：在四个基准上超越代表性基线，且预测过程可解释，兼顾 **性能‑效率** 权衡。  

### 7️⃣ Robust Agent Compensation (RAC)  
- **概念**：在现有 Agent 框架（如 LangGraph）之上加入 **日志式恢复层**，实现 **真实执行的自动补偿**。  
- **实现**：基于 LangChain 扩展点，可在不修改业务代码的情况下启用。  
- **评估**：在 τ‑bench 与 REALM‑Bench 上，RAC 在 **延迟** 与 **token 经济** 上提升 1.5‑8 倍。  

### 8️⃣ Geometry over Density: Few‑Shot Cross‑Domain OOD Detection (UFCOD)  
- **任务**：仅用 **~100 条** 未标记的 ID 样本，跨任意新领域完成 OOD 检测，无需再训练。  
- **核心**：利用 **扩散模型轨迹** 中的 **Path Energy** 与 **Dynamics Energy**（即离散 Sobolev 范数）作为特征。  
- **效果**：在 12 项跨域基准上达到 **93.7% AUROC**，相当于使用 50k‑163k 样本的检测器的表现，样本效率提升约 **500×**。  

### 9️⃣ Adaptive Dual‑Path Framework for Covert Semantic Communication  
- **区别**：传统隐蔽通信在功率层面叠加隐藏信息；本框架在 **语义层** 通过 **双路径编码**（Explicit + Stego）实现隐蔽。  
- **机制**：Gumbel‑Softmax‑驱动的自适应块选择在任务需求变化时激活相应路径，**对抗攻击** 准确率降至 **56.12%（接近随机）**，且不牺牲公开任务性能。  

### 🔟 Replacing Parameters with Preferences: Federated Alignment of Heterogeneous Vision‑Language Models (MoR)  
- **难点**：在极度异构的 VLM 客户端之间，传统 **参数聚合** 不适用。  
- **方案**：  
  - 客户端 **本地训练奖励模型**（基于偏好标注）。  
  - **Mixture‑of‑Rewards** 与 **GRPO** 在服务器端融合，利用 KL 惩罚保持与参考模型一致。  
- **实验**：在多个公开 VLM 基准上，MoR 超越所有联邦对齐基线，表现出更好的 **跨客户端适应性** 与 **泛化**。  

### 1️⃣1️⃣ FinSTaR: Towards Financial Reasoning with Time Series Reasoning Models  
- **能力划分**：**单‑实体/多‑实体** × **状态评估/未来预测** → 2×2 共四类。  
- **数据集**：FinTSR‑Bench，基于 S&P 股票的 **10** 项金融推理任务。  
- **模型**：针对 **评估** 使用 **Compute‑in‑CoT**（程序化链式思考），
