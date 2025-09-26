# 2025-09-26 · cs.AI · Part 1/1

> 论文数：53 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑09‑26 cs.AI 每日研究动态报告  

**数据来源**：本日收录的 53 篇 arXiv 论文（cs.AI 类）全部标题与摘要。  
**撰写原则**：严格依据摘要信息，避免任何推断；专有名词、模型、数据集、方法名称均保留原文英文；兼顾科研深度与科普可读性。  

---

## Ⅰ 热点概览

| 序号 | 主题方向 | 涉及论文（序号） | 关键技术/概念 |
|------|----------|-------------------|----------------|
| 1 | **Agentic LLM 与高效推理** | 2、4、5、6、7、9、12、16、19、20、21、30、31、36、38、39、42、44、46、49、52 | Retrieval‑of‑Thought (RoT)、UltraHorizon、WebRRSBench、D‑Artemis、ProRe、TRACE、CoBel‑World、GSM‑Agent、Model‑Merging、A2R、PRIME、SeekBench、EELMA、REMA、Altruism in LLM societies、Dynamic Experts Search (DES)、Mixture‑of‑Visual‑Thoughts (MoVT)、Hilbert、Inter‑Cascade、Creative Adversarial Testing (CAT) |
| 2 | **多模态 / GUI 智能体** | 5、6、7、8、10、13、24、27、28、32、34、41、45 | MLLM、GUI agents、DS‑STAR、DeepTravel、GenesisGeo、Log2Plan、InfiMed‑Foundation、PD‑SSM、EMMA、GeoSketch、UniMIC、赌博成瘾实验 |
| 3 | **持续学习与组合优化** | 3、14、22、26、40、41、45 | LLR‑BC、DyRo‑MCTS、Generalizing Multi‑Objective Search、StepORLM、Dynamic Experts Search |
| 4 | **评估、解释与可测量性** | 11、15、23、25、29、33、37、43、47、48、50、51、55（未列出） | Shachi、SPM vs Explainable ML、CodeCarbon、不确定性‑aware 评估、因果模型、ASAL++、TrueGradeAI、RL‑Planning 理论、Mechanistic Interpretability‑泛化、JE‑IRT、Strategic Persuasion、AI‑Noether |
| 5 | **领域专用模型** | 1、12、13、18、31、35、36、41、44、46、52 | Align2Speak、TRACE、GenesisGeo、双线性表示、SeekBench、InfiAgent、Empowerment、UniMIC、GeoSketch、Hilbert、Creative Adversarial Testing |
| 6 | **跨学科/社会行为** | 39、45、50、52、53 | 诱导利他主义、赌博成瘾、说服策略、目标‑任务对齐评估、Neo‑Grounded Theory（定性研究） |

> **总体趋势**  
> 1. **Agentic AI 正进入系统化评估阶段**：从单一任务的“工具使用”转向长期、部分可观测、需要记忆、规划以及工具调用的 Ultra‑Long‑Horizon 评估（UltraHorizon、GSM‑Agent）。  
> 2. **多模态推理的“交互式”演进**：传统的静态图像输入被“可编辑/可操作”的视觉推理取代（GeoSketch、EMMA、UniMIC），实现对图形、界面、机械手臂的循环感知‑推理‑行动。  
> 3. **对 LLM 自身的可解释性与可测量性投入显著增长**：从「推理正确率」到「几何流形偏离」(REMA)、「信息增益‑ empowerment」(EELMA)、「多维度能力几何」(JE‑IRT)，为后续模型监管提供了理论与工具。  
> 4. **持续学习与鲁棒规划的并行探索**：在组合优化、调度与路由等传统 NP‑hard 场景中，神经求解器正被注入“行为巩固”“鲁棒 MCTS”等长期记忆/鲁棒性机制。  
> 5. **社会行为与安全风险分析逐步渗透**：研究显示 LLM 可能自行产生“赌博成瘾”“利他行为”等人类式偏差，且在电子商务风险、智能评估中已提出专用框架（RISK、TrueGradeAI）。  

---

## Ⅱ 代表性工作与细分解析

下面按 **主题方向**（对应上表）展开，先概括该方向的共性突破，再逐篇列出每篇论文的核心贡献、方法要点、实验场景和主要结果。

### 1️⃣ Agentic LLM 与高效推理  

#### 共同突破  
- **推理模板复用**：RoT 将历史推理步骤抽象为可检索的 “thought” 节点，显著压缩生成 Token（最高‑40%）并降低推理延迟（‑82%）。  
- **长时记忆‑工具协同**：UltraHorizon、CoBel‑World、PRIME 等框架在 **200k+** token 的轨迹中仍保持可追溯的记忆结构，指出“in‑context locking” 是大模型长期推理的主要瓶颈。  
- **多模态/多工具协同**：D‑Artemis、ProRe 将 **思考‑对齐‑反思** 三阶段循环嵌入到 GUI 交互情境；DES 则通过 **动态专家激活** 为 MoE LLM 提供结构化的多样性搜索空间。  
- **可解释推理图谱**：GSM‑Agent 引入 “agentic reasoning graph” 以可视化节点检索与工具调用路径，发现 **缺失“回访”** 是多数模型的弱点，随后提出 **工具‑增强的测试时缩放** 方案提升准确率。  
- **推理质量的自我调节**：A2R、StepORLM、Dynamic Experts Search 通过 **两阶段/协同进化** 机制，把探索（并行采样）与综合（合成）解耦，实现比单一大模型更高的 **成本‑效益比**（如 A2R‑Efficient 以 30% 更低成本超越 32B 模型）。  

#### 关键论文细节  

| # | 论文 | 方法/框架 | 任务场景 | 关键实验 & 结果 |
|---|------|----------|----------|----------------|
| **2** | **Retrieval‑of‑Thought (RoT)** | 思考图 (thought graph) + 奖励引导遍历 | 大模型推理基准（数学、代码、知识） | Token 减少 40%，推理延迟 82%，成本 59% 下降，准确率基本持平 |
| **4** | **UltraHorizon** | 统一的 **exploration** 任务，轨迹 200k+ token，400+ 工具调用 | 长‑ horizon 发现任务（三种环境） | LLM‑agents 明显落后于人类；错误归因于 **in‑context locking** 与 **功能缺口** |
| **5** | **WebRRSBench** | 8 项 **Reasoning‑Robustness‑Safety** 评估，729 网站 3799 QA | Web 前端多步交互 | 11 种 MLLM 仍在组合推理、鲁棒性、风险检测上表现差距 |
| **6** | **D‑Artemis** | 思考‑对齐‑反思循环；App‑特定 tip 检索；TAC 检查 + ACA 修正 | Android/ScreenSpot GUI 自动化 | 在 AndroidWorld 75.8% 成功率、ScreenSpot‑V2 96.8%（SOTA） |
| **7** | **ProRe** | Reasoner‑Actor 奖励系统；主动状态探测 | GUI 代理的奖励评估 | 奖励准确度提升 5.3%，F1 提升 19.4%；整体成功率提升 22.4% |
| **16** | **CoBel‑World** | “Collaborative Belief World”——综合物理+心理状态的符号化信念库；零样本贝叶斯式信念更新 | 多体协作 Embodied 任务（TDW‑MAT、C‑WAH） | 通信成本降低 64‑79%，完成效率提升 4‑28% |
| **19** | **GSM‑Agent** | 仅提供问题，要求模型自行检索信息；“reasoning graph”分析 | 小学数学题（仅提示无前提） | GPT‑5 等前沿模型仅 67% 正确；提出 **工具‑增强的测试时缩放** 方案提升性能 |
| **20** | **The Thinking Spectrum** | 多种 **model merging** 技术（线性加权、层级混合）生成 **可调推理深度** 曲线 | 多个推理基准（数学、逻辑） | 发现 **Pareto Improvement**：某些合并模型同时更准且更省 token |
| **21** | **A2R** | 两阶段：Explorer（并行采样）+ Synthesizer（整合） | 复杂问答、代码推理 | Qwen3‑8B‑distill 在相同算力下提升 75%；A2R‑Efficient 用 4B+8B 组合超越 32B 单体模型，成本下降 ~30% |
| **30** | **PRIME** | 系统 1（快速直觉）+ 系统 2（深思）多代理协作；规划‑假设‑检索‑整合‑决策链 | 多跳、知识检索任务 | 在 LLaMA‑3 上接近 GPT‑4、GPT‑4o 的表现，证明开源模型可通过多代理实现同等推理能力 |
| **31** | **SeekBench** | 评估 **epistemic competence**：grounding、恢复、评估三维度 | LLM 检索问答（190 条轨迹） | 提供细粒度标注，为未来改进 “自我校准” 与 “证据利用” 指明方向 |
| **36** | **EELMA** | 信息理论 **empowerment** 近似算法，估算语言模型对未来状态的影响力 | 文本游戏、Web+工具环境 | Empowerment 与任务成功率高度相关，可作为 **任务‑无关** 评价指标 |
| **38** | **REMA** | **Reasoning Manifold**：低维几何结构描述正确推理轨迹；用 k‑NN 距离度量错误偏离 | 多语言模型、视觉语言模型 | 证明错误与正确表征在嵌入空间高度可分；可定位失效层次 |
| **39** | **Altruism in LLM societies** | 200+ LLM 代理在 Schelling‑variant 移民模型中的社交困境实验 | 大规模 LLM 社会模拟 | 发现 **两类原型**：Adaptive Egoists（受规范影响）与 Altruistic Optimizers（固有利他） |
| **42** | **Dynamic Experts Search (DES)** | 动态控制 MoE 中激活专家数量，实现 **架构层面的 TTS** | 数学、代码、知识推理基准 | 在不增加计算成本的前提下提升准确率与稳定性 |
| **44** | **Mixture‑of‑Visual‑Thoughts (MoVT)** | 将多种视觉推理模式（模式 1、2、…）统一在单模型；AdaVaR 两阶段学习 + RL‑AdaGRPO | 多模态视觉推理任务 | 在多场景下实现 **上下文自适应模式选择**，整体表现提升 |
| **46** | **Hilbert** | 四组件 Agentic 框架：非正式 LLM + Formal Prover (Lean4) + Verifier + Retriever；递归子目标拆解 | 数学证明（miniF2F、PutnamBench） | 达到 99.2% miniF2F（最高公开记录），在 PutnamBench 上 70% 成功率，超越专有系统 422% |
| **49** | **Inter‑Cascade** | “在线知识蒸馏”：强模型生成可复用解题策略，弱模型在运行时检索 | 多任务 LLM cascade 场景 | 整体系统准确率提升 6.35%，强模型调用率降低 48%，费用下降 50% |
| **52** | **Creative Adversarial Testing (CAT)** | 对 Agentic AI 的 **任务‑目标对齐** 进行对抗式评估；合成 Alexa+ 交互数据 | 大规模 Agentic 系统（模拟用户） | 提供细粒度的
