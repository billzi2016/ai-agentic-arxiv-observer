# 2026-02-18 · cs.AI · Part 1/1

> 论文数：30 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑18 **cs.AI** 当日研究动态报告  

> 本报告严格依据 30 篇论文的摘要撰写，绝不添加未出现的信息。所有模型、数据集、方法名称均保留原英文，便于读者检索。报告采用 **热点 → 代表性工作 → 方法亮点 → 发展趋势** 的结构，兼顾科研工作者与非专业读者的理解需求。

---

## Ⅰ. 当日热点方向概览  

| 方向 | 论文数量 | 关键问题 | 主要技术手段 |
|------|----------|----------|--------------|
| **LLM 在现实世界任务中的推理与安全** | 13 | 地理坐标推理、工具调用安全、长程攻击、跨语言 jailbreak、文本‑工具安全差距、意图漂移检测 | GPSBench、Proxy State‑Based Evaluation、AgentLAB、GAP、DeepContext、IndicJR、SourceBench |
| **持续个性化与记忆机制** | 4 | 用户偏好随时间漂移、长期经验存储、记忆容量与检索速度 | PAHF、Memory‑then‑on‑demand、Agent Skill 框架、Node Learning |
| **多智能体协作与通信可验证性** | 4 | 合作学习、语义漂移、共享词汇认证 | In‑context Co‑player Inference、Verifiable Semantics、Multi‑agent Causal AFE、CAFE |
| **高保真强化学习环境与通用代理** | 2 | 环境逼真度对通用能力的影响 | CoreCraft (EnterpriseBench)、OpenSage ADK |
| **自动化特征工程 / 因果发现** | 2 | 迁移鲁棒性、因果先验 | CAFE、LLM‑Driven Causal ABA |
| **创新的推理/编程框架** | 4 | 动态推理结构、代码进化基线、代数/几何计算、可验证奖励 | Framework of Thoughts、Simple Baselines, Proxy State‑Based Evaluation、LLM‑WikiRace、LLM4Cov |
| **AI 可靠性、评估指标与基准饱和** | 4 | 评估单一成功率的局限、基准失效、对齐退化 | AI Agent Reliability, Benchmark Saturation, SourceBench, Mind the GAP |
| **特定行业/科学工作流** | 3 | 结晶学、视觉‑语言安全、边缘 AI | NeuDiff Agent、Narrow Fine‑Tuning Erodes Safety Alignment, Node Learning |
| **攻击与防御技术** | 2 | 结构化模板注入、长程攻击检测 | Phantom、AgentFixer |
| **其他** | 2 | 3D 场景生成、模糊集评分 | RoboLayout、An order‑oriented approach to scoring hesitant fuzzy elements |

> **总体趋势**：  
1. **从“模型 → 任务”向“模型 + 环境/工具/记忆”迁移**——大量工作不再只评测 LLM 本体，而是构建 **可交互的仿真/工具系统**（CoreCraft、Proxy State、OpenSage、NeuDiff）或 **持续记忆结构**（PAHF、Node Learning）。  
2. **安全评估细分化**：传统的单轮文本拒绝已无法覆盖 **多轮、工具调用、跨语言、长程攻击**，于是出现 **GAP、DeepContext、AgentLAB、IndicJR** 等细粒度基准。  
3. **因果/结构先验的复兴**：CAFE 与 LLM‑Driven Causal ABA 把因果图作为 **软约束** 注入特征工程与因果发现，提升鲁棒性。  
4. **可验证、可解释的多智能体交互**：通过 **in‑context 学习**、**刺激‑意义模型**、**多代理 RL**，在不增加硬编码假设的前提下实现合作与语义对齐。  

---

## Ⅱ. 代表性工作及核心贡献  

### 1. **GPSBench: Do Large Language Models Understand GPS Coordinates?**  
- **贡献**：构建 57 800 条、覆盖 17 项的 **GPSBench** 数据集，系统评估 LLM 在 **几何坐标运算**（距离、方位）和 **地理常识** 两大维度的能力。  
- **实验发现**：  
  - 大模型在 **国家层级** 的定位表现不错，但 **城市层级** 明显下降。  
  - 对 **噪声坐标** 的鲁棒性表明模型真的在“理解”坐标，而非记忆。  
  - 通过 **坐标增强** 能提升下游地理任务；**微调** 会在几何计算与世界知识之间产生权衡。  
- **意义**：首次提供统一、规模化的 **地理推理基准**，帮助定位 LLM 在实际导航、机器人等场景的限制。

### 2. **Learning Personalized Agents from Human Feedback (PAHF)**  
- **框架**：三步循环：① **前置澄清**（消除歧义），② **记忆检索**（将偏好嵌入动作），③ **后置反馈**（更新记忆）。  
- **评测**：在 **嵌入式操作** 与 **在线购物** 两个新设基准中，PAHF 能在 **首次交互** 后快速捕获用户偏好，并在 **偏好漂移** 时实现 **快速适应**。  
- **核心发现**：单一记忆或单向反馈的基线均被 PAHF **显著超越**，证明 **显式记忆 + 双向反馈** 对持续个性化至关重要。

### 3. **EnterpriseBench Corecraft: Training Generalizable Agents on High‑Fidelity RL Environments**  
- **环境**：**CoreCraft**——模拟一个拥有 2 500+ 实体、14 类实体、23 种工具的企业客服系统。  
- **关键点**：采用 **Group Relative Policy Optimization (GRPO)** 与 **adaptive clipping** 对 **GLM‑4.6** 进行一次 epoch 训练，任务通过率从 **25.37 % → 36.76 %**。  
- **跨分布迁移**：同一训练提升在 **BFCL Parallel、Tau2‑Bench Retail、Tool Decathlon** 等 OOD 基准上均有 **+4.5%~+7.4%** 增益。  
- **启示**：高保真、任务中心化的仿真环境是实现 **跨任务、跨领域** 通用能力的关键因素。

### 4. **Revolutionizing Long‑Term Memory in AI: New Horizons with High‑Capacity and High‑Speed Storage**  
- **观点**：对比 **“提取‑再保存”**（Extract‑then‑store）与 **“存储‑再提取”**（Store‑then‑on‑demand​）两大记忆范式。  
- **实验**：简单实验表明保留原始经验（而非仅提取关键信息）在多任务迁移和 **经验共享** 场景下更具优势。  
- **挑战与方向**：提出 **“深度经验抽象”** 与 **“经验共享效率”** 两大研究空白，呼吁社区关注 **大容量、低延迟** 的记忆架构设计。

### 5. **Toward Scalable Verifiable Reward: Proxy State‑Based Evaluation for Multi‑turn Tool‑Calling LLM Agents**  
- **创新**：不再依赖 **完全确定性后端**，而是让 LLM **自行追踪** 交互过程，生成 **结构化代理状态**（Proxy State），随后用 **LLM 判官** 检查目标完成度和工具/用户幻觉。  
- **效果**：在多模型、不同推理预算下均能产生 **稳定、可区分的排名**；同时生成的 **on‑policy / off‑policy** 轨迹可直接用于后续强化学习。  
- **价值**：提供一种 **成本低、可扩展** 的评估方案，适合工业生产线中频繁迭代的 LLM 代理。

### 6. **Multi‑agent cooperation through in‑context co‑player inference**  
- **核心**：利用 **序列模型的 in‑context 学习**，无需硬编码对手学习规则或显式的时间尺度划分。  
- **机制**：在训练时让模型面对 **多样化的共玩家**，自然学习 **内省的 best‑response**；在面对 extortion‑type 对手时，模型会自发出现 **互相塑形 → 合作** 的行为。  
- **意义**：展示了 **普通去中心化强化学习 + 序列模型** 已足以产生 **可扩展的合作行为**，为多智能体系统降低了设计复杂度。

### 7. **Verifiable Semantics for Agent‑to‑Agent Communication**  
- **方法**：提出 **stimulus‑meaning** 认证协议：通过共享可观测事件来统计 **词义一致性**，若不一致率低于阈值，则该词语被 **认证**（core‑guarded）。  
- **实验**：在模拟环境中，使用 **core‑guarded 推理** 可将 **语义漂移** 降低 **72‑96%**；在 fine‑tuned LLM 上也实现 **51%** 的一致性提升。  
- **贡献**：首次给出 **可统计保证** 的多代理通信语义一致性框架，为安全协同提供了可验证的基础。

### 8. **Causally‑Guided Automated Feature Engineering with Multi‑Agent Reinforcement Learning (CAFE)**  
- **思路**：把 **因果结构学习**（软 DAG）与 **多代理 Deep Q‑Learning** 结合：先估计 **因果优先级**（直接/间接/无因果），再让 **多个代理** 在每个因果组上选择变换算子。  
- **结果**：在 15 个公开数据集上，宏观 **F1** / **IRAE** 提升最多 **7%**，且在 **协变量转移** 场景下相较于非因果基线 **性能下降 4 倍**。  
- **价值**：证明 **因果先验** 能显著提升 **特征工程的稳健性与效率**，为 AutoML 开辟因果驱动的新方向。

### 9. **Leveraging Large Language Models for Causal Discovery: a Constraint‑based, Argumentation‑driven Approach**  
- **技术**：将 **Causal Assumption‑based Argumentation (ABA)** 与 LLM 结合，LLM 作为 **“不完美专家”** 提供 **语义结构先验**（变量名称、描述），再与 **条件独立** 证据共同推理因果图。  
- **创新**：提出 **防止记忆偏差** 的评估协议，以保证 LLM 并非凭记忆直接输出图。  
- **实验**：在标准基准与语义合成图上达到 **state‑of‑the‑art** 性能，显示 LLM 能在 **符号推理** 与 **数据驱动** 之间架起桥梁。

### 10. **Framework of Thoughts (FoT): A Foundation Framework for Dynamic and Optimized Reasoning based on Chains, Trees, and Graphs**  
- **功能**：提供统一的 **结构化思考框架**，内置 **超参数搜索、提示优化、并行执行、智能缓存**，可快速实现 **Chain / Tree / Graph of Thoughts** 以及 **ProbTree**。  
- **实验**：在多个任务上证明 **执行速度提升、成本下降、分数提升**，且代码已开源，方便后续研究者在此基础上构建更灵活的推理策略。

### 11. **Creating a digital poet**  
- **实验**：在七个月的 **“workshop‑style”** 交互中，通过 **in‑context 专家反馈** 让 LLM **无需微调** 生成具有统一风格的诗歌。  
- **评测**：在人类盲测中，AI 作品的“人类认知率”约 **52%**（与人类诗歌 **54%** 相当），表明 **长时程创意塑形** 已可逼近人类水平。  
- **影响**：为 **生成式创作** 提供了 **交互式提示工程** 的新范式，也激起关于 **艺术所有权** 与 **作者身份** 的伦理讨论。

### 12. **Agent Skill Framework: Perspectives on the Potential of Small Language Models in Industrial Environments**  
- **研究**：系统评估 **小模型 (SLM)**（12B‑30B 参数）在 **Agent Skill** 流程中的表现，涵盖 **两大开源任务** 与 **保险理赔真实数据**。  
- **发现**：  
  - 极小模型（<5B）难以可靠选择技能。  
  - 中等规模模型在 **Skill 选择、错误减半** 上表现显著提升。  
  - **80B 代码专用变体** 在 **GPU 效率** 上可匹配闭源基线。  
- **意义**：为 **资源受限** 企业提供了 **模型规模‑技能框架** 的选型指南。

### 13. **Towards a Science of AI Agent Reliability**  
- **贡献**：提出 **12 项可靠性指标**，覆盖 **一致性、鲁棒性、可预测性、安全** 四大维度。  
- **实验**：在两套代理基准上评估 14 种模型，发现 **最新能力提升** 并未显著改善 **可靠性**，部分指标甚至出现倒退。  
- **价值**：提供 **系统化、可量化** 的评估框架，帮助研发者在 **追求准确率** 的同时关注 **行为可控性**。

### 14. **When AI Benchmarks Plateau: A Systematic Study of Benchmark Saturation**  
- **分析**：审视 60 条 LLM 基准的 **饱和度**，并使用 **14 种属性**（任务设计、数据构造、评估形式）解释饱和原因。  
- **结论**：约 **50%** 基准已出现饱和；**专家策划** 基准相对不易饱和；**公开/私有测试集** 区别对饱和影响不大。  
- **建议**：提升基准寿命的关键在于 **任务多样性、难度递增** 与 **评估多模态**（如工具调用、长程规划）。

### 15. **Simple Baselines are Competitive with Code Evolution**  
- **工作**：对比 **代码进化**（基于 LLM 的变异搜索）与 **两种极简基线** 在 **数学界限、代理脚手架、机器学习竞赛** 三类任务上的表现。  
- **发现**：简易基线在 **所有任务** 上 **匹配或超越** 复杂进化方法；主要瓶颈在于 **搜索空间设计** 与 **领域专家提示**，而非搜索算法本身。  
- **建议**：未来的代码进化研究应侧重 **更好的任务建模、评估稳定化** 而非仅优化搜索策略。

### 16. **NeuDiff Agent: A Governed AI Workflow for Single‑Crystal Neutron Crystallography**  
- **系统**：在 SNS TOPAZ 设施部署 **受治理的 LLM 工作流**，从 **数据 reduction → 积分 → 精修 → 验证** 全链路自动化，采用 **工具白名单 + 失效闭环** 以及 **完整可追溯性**。  
- **性能**：整体壁钟时间从 **435 min** 降至 **约 86‑95 min**（约 **4.6‑5.0×** 加速），且得到 **无 CheckCIF A/B 警报** 的有效 CIF。  
- **意义**：展示了 **高安全性、可审计的 LLM 代理** 在 **高价值科学实验** 中的实用性。

### 17. **Node Learning: A Framework for Adaptive, Decentralised and Collaborative Network Edge AI**  
- **概念**：提出 **Node Learning** —— 每个边缘节点本地学习、保存模型状态，并在 **有价值的时机** 与邻近节点
