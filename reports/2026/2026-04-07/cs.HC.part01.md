# 2026-04-07 · cs.HC · Part 1/1

> 论文数：24 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑04‑07  cs.HC （人机交互）当日研究动态报告  

**报告结构**  
1. 热点方向概览  
2. 代表性工作及其核心贡献（按主题分类）  
3. 新颖技术与方法细览  
4. 值得关注的趋势与未来研究机会  

---  

## 1. 热点方向概览  

| 主题 | 主要关注点 | 代表论文（编号） |
|------|------------|-----------------|
| **Human‑in‑the‑Loop / Human‑AI 协同** | 交互式参数调优、报告撰写、对话式决策支持、可追溯的机器学习管理 | 1、2、15、18、24 |
| **AI 在健康与康复中的多模态应用** | 步态/生理信号分析、情绪识别、老年人安全、月经健康、外籍家庭护理 | 2、10、12、23、5、7 |
| **社会技术、伦理与公平** | 非暴力沟通、数字非使用、移民与母亲学习、AI 生成非自愿亲密影像、AI 伴侣平台责任 | 5、6、16、14、17 |
| **信任、合法性与制度层面** | 集体决策合法性、技术信任度标定、区域性学生信任差异 | 3、8、19 |
| **可解释性、特征可理解性** | 特征可理解度量化、面向设计的解释优化 | 9 |
| **大规模基准与安全评估** | 情感识别基准（FEEL）、老年人聊天机器人安全基准（GrandGuard）、真实用户模拟基准（RealUserSim） | 10、23、24 |
| **交互技术创新** | AR UI 位置感知、语言驱动的触觉纹理合成、气象学 AI 规模张力、简化风险信号模型 | 13、22、11、4 |
| **情感调节与自我反思技术** | 反思‑行动系统、情绪调节流程模型 | 21 |

> **总体趋势**：2026 年 HCI 研究继续深化“AI + 人类”协同的细分场景，重点从 **技术性能** 向 **过程透明、伦理安全、社会公平** 迁移；同时出现大量 **多模态、可解释、可评估** 的工具与基准，形成从 **实验室原型 → 行业落地 → 社会治理** 的完整链路。

---  

## 2. 代表性工作及其核心贡献  

### 2.1 Human‑in‑the‑Loop 与协同调优  

| 编号 | 题目 | 核心贡献 | 方法特点 | 场景与实验 |
|------|------|----------|----------|------------|
| **1** | **Symetra: Visual Analytics for the Parameter Tuning Process of Symbolic Execution Engines** | 首个可视化系统支撑人类在**符号执行引擎**（如 KLEE）参数调优的交互过程。提供两套 **覆盖率影响概览**（整体趋势、局部模式），并支持 **配置组对比** 与 **集体分析**。案例研究显示专家在 **覆盖率** 与 **调优效率** 上均优于全自动调优。 | 交互式 **可视化** + 多视角概览；采用 **参数‑覆盖率映射**；支持 **对比分析** 与 **群体决策**。 | 符号执行引擎实验（KLEE），专家用户（n≈8）调优任务。 |
| **2** | **OGA‑AID: Clinician‑in‑the‑loop AI Report Drafting Assistant for Multimodal Observational Gait Analysis in Post‑Stroke Rehabilitation** | 在**中风康复**步态评估中实现 **多代理 LLM 系统**，自动整合视频、动作捕捉及临床档案，生成结构化报告。对比单通道基线，误差显著降低；加入临床医生的简短前置笔记后进一步提升质量。 | 3 个专职 **LLM 代理**（视频理解、运动轨迹、临床语言生成）协同工作；**Clinician‑in‑the‑loop** 框架。 | 真实患者数据（n≈30），专家物理治疗师评审。 |
| **15** | **MAESTRO: Adapting GUIs and Guiding Navigation with User Preferences in Conversational Agents with GUIs** | 将 **用户偏好记忆** 融入对话式任务型 GUI，提供 **基于偏好强度的 GUI 适配**（增/删/过滤/高亮）以及 **冲突检测‑回溯** 功能，帮助用户避免死路。实验表明在电影预订场景中，任务完成时间与满意度均优于基线。 | **Preference‑Grounded GUI Adaptation** 与 **Preference‑Guided Workflow Navigation** 双层机制；自然语言偏好抽取模型。 | 33 名参与者，文本/语音两种交互方式的对比实验。 |
| **18** | **Reproducibility Beyond Artifacts: Interactional Support for Collaborative Machine Learning** | 将 **可重现性** 从“仅记录技术产物”扩展到 **交互层面**，提出两层系统：① 生命周期感知的 **artifact 基础设施**；② **AI‑mediated 语义交互层**，帮助团队解释实验意图、对齐组件、协同调试。基于 19 个月的临床研究部署案例，展示了即使技术层面完整记录，仍会出现交互失效导致的重现危机。 | 结合 **结构化 artifact 管理** 与 **自然语言交互**（AI 辅助解释）。 | 临床研究项目（跨学科团队）。 |
| **24** | **RealUserSim: Bridging the Reality Gap in Agent Benchmarking via Grounded User Simulation** | 首次利用 **真实对话数据**（14 k+ 人‑LLM 对话）抽取 **7 275 条行为画像**，为 LLM‑based 用户模拟提供 **数据驱动的行为约束**。在 **PT3** 真实度基准上，匹配率从 24.2% → 45.3%。在 **TauBench** 上的任务成功率下降 3.2%–3.5%，揭示了传统模拟的 **指令放大** 与 **形式化天花板** 问题。 | 从 **WildChat** 数据集合抽取行为特征，构建 **行为画像库**；提供 **多维度匹配评估**。 | 5 种模拟模型、71+ 任务域的评测。 |

**共性**：这些工作均围绕“**人‑机协作**”展开，强调 **透明度、可解释性、交互式反馈**，并通过 **真实用户实验** 验证系统相较于全自动方案的 **效能提升** 与 **使用体验改进**。  

**差异亮点**：  
- Symetra 聚焦 **参数空间可视化**；  
- OGA‑AID 引入 **多代理协同** 的报告生成；  
- MAESTRO 将 **偏好记忆** 显式化并作用于 **GUI 动态适配**；  
- Reproducibility Beyond Artifacts 强调 **协作性语义交互** 而非单纯 artifact；  
- RealUserSim 通过 **行为画像** 把“真实用户”直接注入评估链路，突破了传统 LLM‑simulator 的抽象层。

---

### 2.2 AI 在健康、康复与老年人支持的多模态应用  

| 编号 | 题目 | 核心贡献 | 方法与数据 | 实验与评估 |
|------|------|----------|------------|------------|
| **2** | OGA‑AID（同上） | 跨模态（视频+运动捕捉+临床文本）报告生成，提升临床工作流效率。 | 多代理 LLM 框架，使用 **GPT‑4**（或同等）进行视频帧特征抽取、运动轨迹解析、结构化语言生成。 | 与单通道基准对比，误差下降 23%；加入临床前置笔记后误差再降 15%。 |
| **5** | **SpeakSoftly: Scaffolding Nonviolent Communication in Intimate Relationships through LLM‑Powered Just‑In‑Time Interventions** | 将 **非暴力沟通（NVC）** 原则转化为 **LLM 实时干预**，包括攻击检测与情感需求解析两大功能，提供三层干预深度（提醒、导向、同理）。实验表明 **同理导向** 在真实冲突情境下显著促进行为与认知改变。 | 基于 **ChatGPT‑style LLM** 的文本分类 + 生成；通过 **情感标签** 判定攻击；对话回顾生成 **感受‑需求** 报告。 | 18 对情侣，模拟与真实冲突两套场景；行为变化通过问卷与对话日志量化。 |
| **7** | **Foreign Domestic Workers' Perspectives on an LLM‑Based Emotional Support tool for Caregiving Burden** | 首次对 **外籍家政工作者（FDW）** 使用 **LLM 聊天机器人** 进行情感支持进行定性研究，发现工具在 **心理安全、语言可及、功能多样** 三方面得到认可。 | 采用 **ChatGPT‑3.5**（或同类）构建情绪支持聊天机器人；通过访谈 + 引导交互收集数据。 | 新加坡 FDW（N≈12）访谈与使用日志，归纳 **三大设计议题**。 |
| **10** | **FEEL: Quantifying Heterogeneity in Physiological Signals for Generalizable Emotion Recognition** | 提供 **19 个公开数据集**（EDA + PPG）上的 **跨数据集大规模基准**，评估 16 种模型（传统、深度、对比自监督），发现 **对比信号‑语言预训练（CLSP）** 在跨域上表现最优；手工特征仍在低资源、噪声场景中具竞争力。 | 4 大建模范式：① 传统机器学习；② 深度时序网络；③ 自监督对比学习；④ 多模态融合。 | F1 分数最高 0.81（跨设备）；公开 **FEEL Benchmark** 网站。 |
| **12** | **Designing Around Stigma: Human‑Centered LLMs for Menstrual Health** | 在巴基斯坦文化语境下，基于 **WhatsApp** 开发 **LLM + RAG** 聊天机器人，支持 **Roman Urdu**，并通过 **专家验证** 构建知识库。部署两周后，用户通过聊天挑战文化禁忌、获取健康信息，暴露出 **信任、验证、性别形象** 的张力。 | LLM（GPT‑4） + Retrieval‑Augmented Generation；共创工作坊（N=30）+ 2‑周部署（N=13）。 | 403 条消息，半结构化访谈；提出 **污名感知设计框架**。 |
| **23** | **GrandGuard: Taxonomy, Benchmark, and Safeguards for Elderly‑Chatbot Interaction Safety** | 为 **老年人使用 LLM 聊天机器人** 构建 **三层风险分类**（共 50 类），并提供 **10 404 条标注数据**。评测显示多款主流 LLM 在老年人特定情境下安全表现不足（>50% 失误），随后通过 **Llama‑Guard‑3** 与 **gpt‑oss‑safeguard‑20b** 两套防护提升检测准确率至 96.2% 与 90.9%。 | 分类体系包括 **心理、财务、医疗、毒性、隐私** 五大领域；基于 **真实事故/社区讨论** 构建。 | 公开 **GitHub** 基准，安全评估实验。 |
| **21** | **Breaking Negative Cycles: A Reflection‑To‑Action System For Adaptive Change** | 结合 **Transtheoretical Model（TTM）** 与 **Gross 情绪调节模型**，设计基于 **语音日记 + Counterfactual‑If‑Then 计划** 的 **反思‑行动系统**，在 15 天真实使用中显著提升 **应对灵活性** 与 **情绪调节**。 | 语音转文字 + LLM 生成 **If‑Then** 计划；两种提示模式（自由式 vs. Gross‑guided）。 | 20 名参与者，前后问卷以及日志分析。 |

**共性**：这些工作均以 **多模态感知**（视频、运动、EEG/EDA/PPG、文字）和 **大型语言模型** 为核心，侧重 **提升专业人员效率**（OGA‑AID、Symetra）或 **提供情感安全支持**（SpeakSoftly、FDW、GrandGuard），并通过 **真实用户或真实环境实验** 验证实际价值。  

**差异**：  
- OGA‑AID 与 Symetra 聚焦 **专业任务自动化**；  
- SpeakSoftly 与 FDW 聚焦 **情感支持**，且分别关注 **情侣冲突** 与 **跨语言、跨文化** 场景；  
- FEEL 提供 **跨数据集基准**，强调 **模型泛化**；  
- GrandGuard 完全面向 **老年人安全**，首次构建细粒度风险分类；  
- Breaking Negative Cycles 为 **个人心理调节** 引入 **行为计划** 机制，融合理论模型。

---

### 2.3 社会技术、伦理与公平  

| 编号 | 题目 | 研究焦点 | 核心发现 / 设计建议 |
|------|------|----------|---------------------|
| **3** | **AI and Collective Decisions: Strengthening Legitimacy and Losers' Consent** | 使用 **AI 访谈 + 可视化** 让参与者了解他人经验，提升对不利决策的 **合法感** 与 **信任**。实验（n=181）表明即使结果不符合个人偏好，交互式可视化仍能提升对程序的接受度。 |
| **6** | **Transient Non‑Use: How People in Migration Experience Digital Disconnection** | 探索 **移民过程中的数字非使用**（设备、信息、保护性），提出 **三阶段模型**（了解‑协商‑解决）并给出 **非使用即设计条件** 的设计原则。 |
| **14** | **Understanding Educators' Perceptions of AI‑generated Non‑consensual Intimate Imagery** | 通过访谈 20 位美国教师，发现学校在 **AIG‑NCII** 方面缺乏培训、政策与资源，呼吁 **多方协同** 的教育与治理框架。 |
| **16** | **Navigating Marginalization: Toward Justice‑Oriented Socio‑Technical Design for Parent‑Child Learning among Southeast Asian Immigrant Mothers in Taiwan** | 关注 **东南亚移民母亲** 在家庭学习中的身份约束，提出 **识别‑互惠‑问责** 的正义导向设计，以提升她们的
