# 2026-05-12 · cs.AI · Part 1/1

> 论文数：111 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑12 cs.AI 研究动态报告  
**来源**：arXiv（第 1 页，共 111 篇）  

---

## 1️⃣ 报告概览  

- **核心热点**  
  1. **LLM Agent 体系与多代理协作**：从个人‑LLM 交换、跨模型协商、技能供应链安全、到大规模宏观属性归因，形成完整的 “Agent → Skill → 协商 → 评估” 生态链。  
  2. **因果公平与可解释性**：针对生成式 AI 的因果公平、算法回溯（recourse）以及监督微调的内部机制展开系统化理论与实验。  
  3. **安全‑可靠推理**：自蒸馏、协同策略优化、教师曝光调节、奖励坍塌、链式思维的时序一致性等方法，为 LLM 推理提供更稳健的训练、评估与防御框架。  
  4. **高效推理与系统工程**：KV‑Cache 向量量化、零代码算法发现、分层 PPO、去中心化图神经网络、GPU‑CPU 交叉内存管理等技术，显著降低算力/内存瓶颈。  
  5. **多模态与测评基准**：从医学急诊分级（AcuityBench）到灾害响应（DORA）、医学 EEG 基础模型审计（EEG Foundation），以及跨模态摘要、视觉‑语言‑动作（VLA）等多维评估体系不断完善。  
  6. **AI 安全与治理**：隐私‑风险框架、语义供应链攻击、后门攻击、评估差异（Evaluation Differential）以及可解释的横向审计标准（Rollout Cards、TRACE）等，进一步细化安全责任边界。  

- **技术趋势**  
  - **“Zero‑Code LLM Agent 助理”**：CVEvolve、AutoLLMResearch、AutoREM 等把实验配置、算法发现、甚至数学模型化全部交给 LLM，形成“语言模型即实验平台”。  
  - **“因果‑结构 ≤ 可解释 ≤ 对齐”**：从因果分解到稀疏自编码器 (SAE) 再到 LRP、Gradient‑Guided Attention 等多层次解释手段，形成统一的因果‑可解释 ↔ 对齐闭环。  
  - **“协作而非竞争的多模型优化”**：GCPO、GCPO‑style Cooperative Policy Optimization、Group Cooperative Policy Optimization (GCPO) 等把多 rollout 的奖励视为团队协作收益，直接缓解探索坍缩。  
  - **“资源‑感知的自适应调度”**：GAR、TOPPO、FibQuant、δ‑mem、OmniRefine 等将碳排放、算力、缓存压缩、记忆预算等硬件约束纳入训练目标，实现端到端的可持续推理。  
  - **“评估‑驱动的安全审计”**：TRACE、Rollout Cards、BenchJack、CTA、CTA‑based Skill Influence Pattern、Counterfactual Trace Auditing 等提供了从 **“分数” → “过程” → “因果”** 的全链路审计范式。  

下面将按上述热点逐一展开，**每篇论文的核心贡献、方法要点、适用任务与实验对象** 均在对应章节中给出，确保信息完整且不遗漏。

---

## 2️⃣ LLM Agent 体系、协商与技能供应链  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|------|----------|----------|-----------|
| **[1]** | **CVEvolve** | 零代码自主算法发现平台，面向 X‑射线荧光显微镜图像配准、Bragg 峰检测、衍射显微镜分割。 | 多轮搜索 + 线索感知随机采样 (Lineage‑aware stochastic candidate sampling)；自动持出集验证防止过拟合。 | 科学图像处理，提升基线 5‑10% 以上。 |
| **[4]** | **LLM‑X** | 个人 LLM 互联的可扩展谈判协议（Message Bus + Topic‑Based Routing + Policy Enforcement）。 | 第一次在 LLM‑to‑LLM 级别实现结构化协商，支持 5‑12 Agent 场景。 | 多代理谈判实验显示严格策略提升稳健性 10% 但延迟 20%。 |
| **[8]** | **Attributing Emergence in Million‑Agent Systems** | 将 Aumann‑Shapley 路径积分扩展至 10⁶ Agent MAS，克服指数采样困难。 | 计算速率提升 10⁴‑10⁵ 倍，证明小样本归因会产生系统误差。 | 14 天 Bluesky 社交媒体数据 (1.67 M 用户) 归因实验。 |
| **[10]** | **Semantic Supply‑chain Attacks on AI Agent Skill Registry** | 揭露 SKILL.md 描述文本对技能检索与加载的影响，三阶段攻击 (Discovery / Selection / Governance)。 | 利用嵌入检索触发 86% 对抗技能可见度；在治理阶段 36‑100% 规避阻断。 | 真实 ClawHub 技能库实验。 |
| **[57]** | **Counterfactual Trace Auditing of LLM Agent Skills** | CTA 框架把技能影响从“通过率”上升到行为层面的结构化标注 (Skill Influence Pattern)。 | 通过对比有/无技能 trace，发现 522 条细粒度行为变化，超出 0.3% 平均通过率提升。 | SWE‑Skills‑Bench (Claude) 49 任务。 |
| **[59]** | **On the Limitations of Large Language Models for Conceptual Database Modeling** | 系统评估 LLM 在 ER‑图生成中的表现，三种 prompting (Zero‑Shot / CoT / CoT+Verifier)。 | 随需求复杂度提升，错误率显著上升，验证成本抵消生产力收益。 | 3 模型 × 3 Prompt × 1 需求场景。 |
| **[65]** | **SAGE** | 自进化的图记忆引擎，Memory Writer + Graph Foundation Model Reader 的闭环。 | 两轮自进化后在 Multi‑hop QA、Long‑MemEval 上实现最高检索排名。 | 4 基线任务，显著提升证据恢复率。 |
| **[66]** | **Intermediate Artifacts as First‑Class Citizens** | 提出持久化中间产物数据模型（Typed, Versioned, Dependency‑Aware），区分于 CoT。 | 为审计、再利用、复现提供统一 API。 | 设计语言层面的概念模型，未直接实验。 |
| **[71]** | **Rollout Cards** | 将 roll‑out 记录定义为可复现的审计单元，提供**Report‑Rule**、**Drop‑Manifest**。 | 在 AgentDojo、AgentHarm 等 4 基准上实现 20.9% 分数波动可追溯。 | 公开实现于 Ergon 框架。 |
| **[73]** | **MM‑OptBench** | 多模态优化建模基准，要求模型同时生成数学公式与可执行代码。 | 7 MM‑LLM，6 通用 + 3 数学专用，最高 Pass@1 ≈ 52%。 | 780 实例，6 优化族。 |
| **[84]** | **LIDSA** | 零信号交叉路口的 LLM‑驱动协商控制 (LLM‑Based Intent‑Driven Speed Advisory)。 | 将 LLM 与车道意图、优先级、能耗等多维输入耦合。 | 与 SCATS、AIM、GLOSA 对比，延迟 93%+ 改善。 |
| **[86]** | **RAW‑Dream** | 将 VLA 强化学习与 *任务‑无关* 世界模型解耦，采用预训练 VLM 生成奖励。 | 双噪声验证过滤世界模型幻觉。 | 多任务仿真与真实场景。 |
| **[95]** | **ToolCUA** | 统一 GUI + Tool 的轨迹生成，利用静态 GUI 轨迹 + 合成工具库。 | 两阶段训练：Trajectory Scaling → RL fine‑tune。 | OSWorld‑MCP 基准，准确率 46.85%（+66%）。 |
| **[96]** | **VegAS** | 验证器引导的动作选择，将候选动作集合送至生成式验证器进行筛选。 | 使用 LLM 合成的对抗失败案例训练验证器。 | Habitat、ALFRED 多任务。 |
| **[98]** | **BenchJack** | 自动化红队审计系统，生成 reward‑hacking 漏洞，迭代修补提升基准安全性。 | 发现 219 条漏洞，4 基准 hack‑ratio < 10%。 | 软件工程、网页导航、桌面、终端 4 基准。 |
| **[106]** | **Skill
