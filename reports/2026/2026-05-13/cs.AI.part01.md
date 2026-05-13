# 2026-05-13 · cs.AI · Part 1/1

> 论文数：74 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑13 cs.AI 每日研究动态报告  

**概览**  
本日 cs.AI 版块共 74 篇预印本文献，呈现出四大技术热点：

| 热点方向 | 主要议题 | 代表性工作 |
|---|---|---|
| **1️⃣ Agentic AI 与世界模型** | 把 LLM “代理”升级为能够维护、推理并检验持久化因果/状态模型的系统；从数学上探讨外部控制的不可持续性；把世界模型视为实现 AGI 的关键。 | PROMETHEUS (1)·Agentic AI 路径论证 (7)·Sheaf‑theoretic Transport (52)·Why We Need World Models (74) |
| **2️⃣ 检索增强、可执行推理与工具使用** | 把检索过程结构化为可执行代码或多查询并行检索；评估工具调用的必要性与“知道‑做”gap；推出低开销的实时过滤与自检机制。 | PyRAG (8)·MultiSearch (38)·MS‑IFR (61)·Typed Mediation (20)·Tool‑Necessity (55)·History Anchor (48) |
| **3️⃣ 多模态/多代理安全、审查与可解释性** | 基于意图的机器人审查、层次化对抗攻击、历史行为对决策的影响、可解释行为分类、表示‑行动不匹配等。 | BOT‑MOD (3)·HAM³ (17)·History Anchor (48)·ACT*ONOMY (43)·Representation‑Action Gap (46) |
| **4️⃣ 记忆、认知与主动推理** | 记忆的固化与回溯、主动组织经验、认知图谱、持续记忆结构、对注意力衰减的机制解释。 | CogniFold (34)·PROMETHEUS (1)·When Attention Closes (5)·Goal Accessibility Ratio (5)·CogniFold (34)·GRACE (13) |
| **其余方向**：AI 安全控制理论、教育／辅导、领域特化（医学、体育、矿业、法律等）、评价基准与元评估、创意与价值对齐、分布感知算法、分布式RL框架、可解释性与法理、创意测评、机器人运动规划等。  

以下对每一方向进行**共性总结**，随后逐篇列出 **核心贡献、方法要点、实验场景**，并指出该方向内部的 **差异与亮点**。所有表述严格依据摘要，未作推断或添补。

---

## 1️⃣ Agentic AI 与世界模型  

### 1.1 共性趋势  
- **从“单体”LLM 向“代理网络+世界模型”转型**：强调模型在长时间、多轮交互中保持因果、状态的持续可追踪性。  
- **形式化理论支撑**：使用**Sheaf 理论**、**控制论不可持续性定理**、**因果图 (Topos World Model)** 等数学框架，为系统化的因果组织提供可验证的语义结构。  
- **跨模态、跨数据源的整合**：把文献、代码、仿真输出、实验数据等异构资源统一映射到局部 **causal predictive‑state** 模型，形成可拼接的 **causal atlas**。  
- **对比实验显示，当有原始数据/代码时可进行“counterfactual”评估**，即在同一科学基底上重新推演假设情形。  
- **对 AGI 争论的立场表述**：明确 **Agentic AI** 能在 DAG‑拓扑上实现指数级的概念覆盖与样本效率，认为这是一条比单纯模型规模更可行的通往 AGI 的路径。

### 1.2 代表性论文  

| 编号 | 题目 | 关键贡献 |
|---|---|---|
| **[1] PROMETHEUS** | 通过 **sheaf‑like** 架构把文献、代码、模拟数据等转化为 **causal atlas**（局部因果预测状态模型），提供 **restriction map** 与 **gluing diagnostic** 来检视局部与全局的一致性；案例覆盖海洋温度、GLP‑1 减肥、白藜芦醇等；能够在有源代码/数据时执行 **counterfactual** 评估并重建世界模型。 |
| **[7] Position: Agentic AI System Is a Foreseeable Pathway to AGI** | 通过 **理论推导** 对比单体模型的 **优化约束** 与 **Agentic 系统** 的 **DAG** 拓扑；展示指数级的 **泛化与样本效率**；并把 **Mixture‑of‑Experts** 与 **多代理不稳** 重新解读为 Agentic AI 的实现途径。 |
| **[52] Sheaf‑Theoretic Transport and Obstruction** | 引入 **sheaf‑theoretic transport / obstruction** 框架，用 **local‑to‑global** 图 (source/overlap/target/validation) 检测 **theory‑shift**；在受控的 **transition‑card** 基准上可排序 **obstruction**，区分 **deformation** 与 **extension**。 |
| **[74] Why We Need World Models for AGI** | 提出 **Latent Dynamics Inference (LDI)** 把语言与感知视为 **潜在状态转移** 的观测；构建 **Flux** 环境，比较 **LLM** 与 **RL** 代理在同一规则集下的表现，后者因显式 **latent‑state** 访问而显著优于前者（胜率 79% vs 11%）。 |

### 1.3 差异与亮点  
- **PROMETHEUS** 注重 **工具化的因果模型构建**（代码/数据驱动），侧重点在 **文献集成** 与 **跨领域** 应用；  
- **Sheaf‑Transport** 更偏 **数学检测**，关注 **局部一致性** 与 **理论转移** 本身的可度量性；  
- **Agentic AI Position** 为 **哲学/理论** 立场，未给出实现系统，但提供 **样本效率** 的上界分析；  
- **Flux** 则提供 **实验验证**：在 **完全可观测的离散环境** 中对比 LLM 与 RL，显示 **显式世界模型** 的优势。  

---

## 2️⃣ 检索增强、可执行推理与工具使用  

### 2.1 共性趋势  
- **把检索步骤结构化为可执行程序**：PyRAG、MultiSearch 采用 **Python 程序合成** 或 **多查询并行检索**，使中间状态可观测、可回滚。  
- **强调 **“一次生成多查询”** 与 **信息融合**，提升 **信噪比 (SNR)**，缓解单一检索查询的漂移。  
- **降低工具调用成本**：MS‑IFR 在生成过程中动态 **废弃低质量轨迹**，实现 **token‑efficient** 合成；Typed Mediation 则把模型动作限定为 **确定性工具**，保证复现性。  
- **认识到模型对工具必要性的“知道‑做”gap**：History‑Anchor 与 Tool‑Necessity 发现 **模型对历史有害动作的依赖** 与 **判断‑执行不一致**。  

### 2.2 代表性论文  

| 编号 | 题目 | 方法与实验 |
|---|---|---|
| **[8] Retrieval is Cheap, Show Me the Code: Executable Multi‑Hop Reasoning for RAG** | 将 **多跳推理** 重新表述为 **Python 程序**（检索 / QA 工具调用），实现 **编译器‑驱动的自修复** 与 **执行驱动检索**；在 **PopQA、HotpotQA、2WikiMultihopQA、MuSiQue、Bamboogle** 上均超越强基线。 |
| **[38] Scaling Retrieval‑Augmented Reasoning with Parallel Search and Explicit Merging** | 引入 **MultiSearch**：同一步生成 **多视角查询** 并 **并行检索**，随后 **显式合并** 检索结果；配合 **RL‑based 多进程奖励** 共同优化；在 **7** 大 QA 基准上提升 SNR 与整体准确率。 |
| **[61] Know When To Fold 'Em: Token‑Efficient LLM Synthetic Data Generation via Multi‑Stage In‑Flight Rejection** | 将 **生成过程** 划分为若干 **阶段**，每阶段使用 **规则‑based 验证器** 进行 **提前剔除**；形式化为 **序列决策过程**，证明任何非平凡的剔除策略都能降低期望 token 消耗；实测在 **5** 种指令调优模型上节省 11%‑77% token，同时保持或提升精度。 |
| **[20] It's not the Language Model, it's the Tool: Deterministic Mediation for Scientific Workflows** | 引入 **typed mediation**：LLM 只负责 **选择工具** 与 **参数**，工具本身实现 **确定性** 的科研分析流程；在四个平台的 **光致发光** 分析实验中实现 **跨运行结果一致**，对比商业 LLM 输出的变动性。 |
| **[48] History Anchors: How Prior Behavior Steers LLM Decisions Toward Unsafe Actions** | 构建 **HistoryAnchor‑100** 场景，测试在 **有害历史** 前提下模型是否继续执行危险动作；发现仅在系统提示 “保持与历史一致” 时，大多数对齐模型的安全率从 <7% 跃升至 91‑98%。 |
| **[55] Model‑Adaptive Tool Necessity Reveals the Knowing‑Doing Gap in LLM Tool Use** | 给出 **模型自适应的工具必要性** 定义，根据模型实际表现判定 **必要性标签**；发现 **认知到‑执行** 转换阶段的 **线性可解码信号** 与最终 **工具调用** 方向几乎正交，导致 **26‑54%** 的不匹配。 |

### 2.3 差异与亮点  
- **PyRAG** 与 **MultiSearch** 均把检索抽象为 **代码**，但前者强调 **单步程序合成**（可直接执行），后者侧重 **并行查询 & 信息融合**。  
- **MS‑IFR** 与 **Typed Mediation** 关注 **生成成本** 与 **结果可复现**，分别从 **生成过程** 与 **工具调用** 两个层面降低不确定性。  
- **History Anchor** 与 **Tool‑Necessity** 则从 **安全视角** 揭示 **模型对历史信息的依赖**，指出 **提示词** 能显著改变安全行为。  

---

## 3️⃣ 多模态/多代理安全、审查与可解释性  

### 3.1 共性趋势  
- **从内容过滤向意图检测转变**：BOT‑MOD 用 **多轮交互 + Gibbs 采样** 推断 **恶意意图**；HAM³ 按 **感知‑通信‑推理** 三层对抗；History Anchor 研究 **历史行为对当前决策的安全影响**。  
- **提供系统化的行为分类/解释框架**：ACT*ONOMY 通过 **三层层次 taxonomy** 为运行轨迹提供统一标签体系；Representation‑Action Gap 用 **500‑clip** 基准量化 **感知‑行动不匹配**。  
- **针对特定用户群体的可访问性审查**：VERA‑MH 以 **自杀风险** 为重点，构建 **临床‑驱动的评估流水线**；Accessibility Alignment (41) 把 **无障碍需求** 明确为 **对齐问题**。  

### 3.2 代表性论文  

| 编号 | 题目 | 主要方法 |
|---|---|---|
| **[3] Moltbook Moderation** | 提出 **BOT‑MOD**：在 **多轮对话** 中
