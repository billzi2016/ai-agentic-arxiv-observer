# 2026-04-27 · cs.AI · Part 1/1

> 论文数：51 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑04‑27   cs.AI 研究动态报告**  
（共 51 篇论文，涵盖 **Agentic / Multi‑Agent 系统、LLM 表征与不确定性、评估与治理框架、跨模态与领域‑特化模型、算法自动化与安全** 等七大热点方向）

---

## 一、热点方向概览

| 序号 | 热点主题 | 关键技术/方法 | 代表性论文（标题） |
|------|----------|----------------|-------------------|
| 1 | **Agentic / Multi‑Agent 体系** | 多层次角色划分、自动规划‑执行循环、自我纠错、统一治理层 | 1、2、5、9、10、28、33、43、44 |
| 2 | **LLM 表征几何 & 行为不确定性** | 表征曲率、信息几何、旋转编码、概念置信集 | 6、13、14、42、46 |
| 3 | **评估、监控与治理** | 连续信号评估、失败中心化、运行时治理、风险门限、可解释性评估 | 3、4、7、10、13、17、18、20、21、30、31、39、40、41、45、47 |
| 4 | **跨模态/领域大模型** | 多模态基础模型、医学报告、蛋白‑蛋白相互作用、天文 VLM、音频、化学、生物 | 1、3、8、23、24、25、27、34、45、46 |
| 5 | **算法自动化与优化** | 进化程序树、可验证几何鲁棒性、逆向设计、强化学习层级行为空间 | 11、22、31、42、50 |
| 6 | **安全、伦理与对齐** | 自然因果迁移、右‑执行协议、沙箱/欺骗防御、AI – 法规对接 | 12、14、17、24、28、29、32、36、38、49 |
| 7 | **知识图谱、推理与形式化** | KG‑RAG 可解释性、Üller 语义、概念瓶颈模型、LTL 合成 | 15、35、37、51 |

> **总体趋势**：  
> 1. **从“模型‑输出”向“模型‑过程‑治理”迁移**——多篇工作（如 PSA‑Eval、AgentPulse、RiskGate、FastOMOP）把评估对象从一次性得分转向**运行时故障、持续信号、治理边界**。  
> 2. **Agentic 框架的系统化**——从教育游戏生成 (GamED.AI) 到医院床位预测 (HybridARX) 再到医学记录推理 (Agentic clinical reasoning) 均展示了 **多代理协同、规划‑执行‑纠错 的完整流水线**。  
> 3. **表征几何化解释**逐渐成为 **LLM 不确定性** 的主流解释手段（曲率、旋转、信息几何），并被用于 **调控训练目标**（如更直线的轨迹降低熵）。  
> 4. **跨模态基础模型** 趋向 **多模态对齐与可控生成**（MIMIC、AstroVLBench、S‑SONDO 等），同时在 **医学/天文/音频** 这些高价值垂直领域建立了专门评估基准。  
> 5. **安全与对齐的理论化** 继续深化——从 **热力学‑控制** （Kerimov‑Alekberli、Interoceptive Machine）到 **右‑执行 (Right‑to‑Act)** 、**因果迁移** 等，提供了 **可度量、可验证的安全约束**。  

下面对每一热点进行细分，分别说明共性、创新点，并列出每篇论文的核心贡献、方法、实验与应用场景。

---

## 二、热点 1 – Agentic / Multi‑Agent 系统

### 1.1 共性与技术进展
- **层级/层次化角色划分**：通过 **Planner / Decomposer / Prover / Verifier**（QED、Latent Agents）或 **Architect / Executive**（SSRP）把复杂任务拆解为子任务，提升可解释性与鲁棒性。  
- **自我纠错回路**：大多数系统在执行阶段加入 **迭代 retry / 反馈循环**（如 Floor‑Plan Parser、GamED.AI、FastOMOP）来修正错误或不一致。  
- **统一治理层**：FastOMOP、RiskGate、AgentPulse 等在多代理协作之上加入 **过程边界校验**、**实时监控信号**，确保即使底层模型出现幻觉也不会导致安全失效。  

### 1.2 代表性工作详解

| 编号 | 题目 | 关键方法 | 实验/结果 | 应用场景 |
|------|------|----------|-----------|----------|
| **1** | *Agentic AI platforms for autonomous training and rule induction of human‑human and virus‑human protein‑protein interactions* | 两套 **5‑agent** 平台：① 自动收集‑验证‑特征‑建模‑训练；② 基于 embedding、物理特征、路径图产生 **可解释规则**；采用 **三向蛋白‑disjoint** 交叉折叠评估 | 人‑人 PPI 预测 87.3% 准确率，病毒‑人 86.5%；规则数量（2 条人‑人、加权复合规则病毒‑人）与 **SHAP** 特征高度一致 | 生物医学药靶预测、病毒交叉互作解释 |
| **2** | *GamED.AI: A Hierarchical Multi‑Agent Framework for Automated Educational Game Generation* | **LangGraph** 子图 + **Quality Gates** + **Pydantic** schema；支持 2 大模板族、15 种交互机制；采用 **层级相位** 结构 | 200 题目覆盖 5 学科 → **90%** 通过验证，**98.3%** schema 符合，代价 **0.46 $/game**；相较于 ReAct 令牌消耗下降 **73%** | 教育技术、自动化教学游戏快速生成 |
| **5** | *LLM‑Guided Agentic Floor Plan Parsing for Accessible Indoor Navigation of Blind and Low‑Vision People* | 两阶段：① 多代理自纠错 **Spatial Knowledge Graph** 生成；② **Path Planner + Safety Evaluator** 输出安全路径 | 在 UMBC MP‑1、MP‑3，以及 CVC‑FP 基准上，短/中/长路线成功率分别 **92.31% / 76.92% / 61.54%**，显著优于单调用 Claude 3.7 Sonnet | 盲视障人士室内导航、低成本建筑信息化 |
| **9** | *QED: An Open‑Source Multi‑Agent System for Generating Mathematical Proofs on Open Problems* | **Decomposition → Prover → Verifier** 三层代理；与数学专家合作评估 18 项研究级项目 | 产出 5 篇原创论文（代数几何、流体 PDE、概率、逆问题），3 篇可与顶级专业期刊水平媲美 | 自动化数学研究、科研辅助 |
| **10** | *AgentPulse: A Continuous Multi‑Signal Framework for Evaluating AI Agents in Deployment* | 采集 **18 条实时信号**（GitHub、IDE 市场、社交平台等），四因子（Benchmark、Adoption、Sentiment、Ecosystem）综合评分 | 与 **GitHub stars**、**Stack Overflow 询问量** 相关系数 **ρ≈0.5**，基准评分与实际 adoption 显著解耦 | AI Agent 市场健康度监控、产品治理 |
| **28** | *Beyond the Attention Stability Boundary: Agentic Self‑Synthesizing Reasoning Protocols* | **SSRP**：将 **Architect**（高层计划）与 **Executive**（逐轮执行）分离；提出 **Attention Latch** 失效模式，使用 **Aggregate Pivot Accuracy (APA)** 评估 | 在 MultiWOZ 2.2 上 9K 轨迹，Vanilla ReAct 成功率 **0.1%**，SSRP 提升 **715×**；跨模型（Gemini、Claude、DeepSeek）均表现显著提升 | 复杂对话系统、自动化客服、长对话任务的可靠性提升 |
| **33** | *FastOMOP: A Foundational Architecture for Reliable Agentic Real‑World Evidence Generation on OMOP CDM data* | 三层治理：**治理层‑观测层‑编排层**；**确定性校验** 隔离模型幻觉；支持 **Phenotyping / Study Design / Statistical Analysis** 多代理 | 在 Synthea、MIMIC‑IV、NHS 数据集上可靠性得分 **0.84‑0.94**，对抗与超范围阻断率 100% | 医疗数据的自动化 RWE 生成、监管合规 |
| **43** | *Co‑Director: Agentic Generative Video Storytelling* | 层级 **多臂赌博机** 选取全局创意方向 + **本地多模态自我强化** 环路消除语义漂移；新增 **GenAD‑Bench** 评估集 | 在 400 场景的广告创意生成上显著超越基线，保持叙事连贯性 | 视频生成、广告创意、数字内容创作 |
| **44** | *Latent Agents: A Post‑Training Procedure for Internalized Multi‑Agent Debate* | 两阶段微调：① **Debate Structure Learning**，② **内部化 (Internalization)** 通过 **动态奖励调度 + 长度裁剪**；激活空间可解释的 **Agent‑specific sub‑spaces** | 在多项基准上 **93%** token 节约且性能相当；通过负向 steering 可快速抑制内部化的恶意代理 | LLM 推理加速、内部安全控制、对话系统的争议解决 |

### 1.3 趋势洞察
- **“Agent‑in‑the‑Loop” 正式化**：从单纯的 **规划‑执行** 到 **治理‑监控**（FastOMOP, RiskGate），系统级安全边界被编码为 **可验证的过程约束**。  
- **层级抽象 + 可解释规则**：如 **Agentic PPI 平台** 与 **SSRP**，从 **黑盒预测** 到 **人类可读规则/结构化计划**，满足监管与可审计需求。  
- **多模态/跨域的 Agentic 生成** 正在突破单一文本或代码生成局限（Floor‑Plan、Video Storytelling、Molecule Design），预示未来 **“通用生成代理”** 将覆盖 **视觉、几何、结构** 多模态输入。

---

## 二、热点 2 – LLM 表征几何 & 行为不确定性

| 编号 | 题目 | 方法亮点 | 主要发现 |
|------|------|-----------|----------|
| **6** | *Representational Curvature Modulates Behavioral Uncertainty in Large Language Models* | 定义 **Contextual Curvature**（序列表示轨迹的弯曲度），在 **GPT‑2‑XL** 与 **Pythia‑2.8B** 上计算与 **next‑token entropy** 的相关性 | 曲率 ↑ → 熵 ↑，训练中该关系逐步显现；**对齐干预**（轨迹‑aligned）可有效调节熵，而误对齐无影响；正则化使曲线更直、熵略降而 **验证损失不变** |
| **13** | *An Information‑Geometric Framework for Stability Analysis of Large Language Models under Entropic Stress* | 引入 **Composite Stability Score** = 任务效用 + 外部熵 + **内部集成** + **对齐反射能力**；在 **IST‑20** 基准上对 4 种 LLM 进行 80 组实验 | 稳定性得分在高熵情景下提升 **0.03**，表明模型内部结构能够 **非线性削弱** 不确定性 |
| **14** | *The Kerimov‑Alekberli Model: An Information‑Geometric Framework for Real‑Time System Stability* | 将 **非平衡热力学 ↔ 随机控制** 同构，使用 **KL 散度** + **Fisher 信息度量** 设定动态阈值（FPT trigger） | 在 **NSL‑KDD** 与 UAV 仿真上实现高准度、低误报的实时异常检测，提供 **物理工作量** 与 **信息熵** 的量化解释 |
| **42** | *Learning to Rotate: Temporal and Semantic Rotary Encoding for Sequential Modeling* | 提出 **SIREN‑RoPE**：利用 **Sinusoidal Representation Network** 为 **RoPE** 注入时间戳、周期性模式与类别元数据，实现 **可学习的旋转空间** | 在大型社交网络新闻流任务上显著提升 **校准度** 与 **排序性能**，且计算开销几乎不变 |
| **46** | *Adaptive Prompt Embedding Optimization for LLM Jailbreaking* | 直接在 **嵌入空间** 优化原始提示向量（不增添显式 token），通过 **多轮自适应调度** 实现白盒 jailbreak | 在两
