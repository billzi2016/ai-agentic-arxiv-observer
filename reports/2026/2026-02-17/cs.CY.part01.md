# 2026-02-17 · cs.CY · Part 1/1

> 论文数：10 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑02‑17 cs.CY（计算机与社会）日度研究动态报告**

---

## Ⅰ. 当日研究热点概览  

| 主题 | 涉及论文 | 关键关注点 |
|------|----------|-----------|
| **信息健康与框架效应** | ① FrameRef；06 信息空洞检测 | 通过语言框架（framing）操控信息接受度；利用多平台时序数据捕捉信息供需失衡。 |
| **在线协商与意见筛选** | 05 Opinion‑Selection；① FrameRef（模拟推荐） | 算法化的意见抽取如何影响比例代表性与多样性；模拟推荐系统的长期信息健康影响。 |
| **教育与学习中的AI协同** | 03 Data‑Science Notebook ；04 P2P Learning；07 AI‑as‑Partner；08 AI‑in‑Higher‑Ed | 课堂/自学场景下 AI 是认知扩展还是替代；基于笔记行为的专家/新手划分；志愿者驱动的同伴学习生态。 |
| **医学大模型与数据共享** | 02 PhysioNet‑FoundationModels | 长期医学信号数据库的演进、基础模型的训练与碳足迹、边缘 Tiny‑ML。 |
| **平台经济与性别公平** | 09 Gender‑Platform‑Work | 危机情境下平台劳动的性别差异、政策与韧性。 |
| **LLM 对齐与安全评估** | 10 Alignment‑Iatrogenesis | 对齐过程本身产生的“集体病理”，跨语言安全评估的盲点。 |

> **总体趋势**：从“**信息流动与健康**”到“**AI 在学习、医疗、劳动领域的制度化嵌入**”，研究正逐步从技术创新转向 **社会‑技术系统的长时效、伦理与公平影响评估**。多数论文提供 **公开数据集、代码或实验平台**，为后续可重复研究奠定基础。

---

## Ⅱ. 代表性工作深度解读  

### 2.1 信息健康与框架效应  
**① FrameRef: A Framing Dataset and Simulation Testbed for Modeling Bounded Rational Information Health**  

- **核心贡献**  
  - 构建 **FrameRef**：规模为 **1,073,740 条** 的重构声明数据集，覆盖 **authoritative、consensus、emotional、prestige、sensationalist** 五个框架维度。  
  - 提出 **基于 Monte‑Carlo 轨迹采样的序列化信息曝光模拟框架**，模拟搜索/推荐系统对用户信念和自信的递进影响。  
  - 通过 **framing‑conditioned loss attenuation** 微调语言模型，生成 **“框架感知人格适配器”(persona adapter)**，在保持任务性能的同时植入特定框架偏好。  
- **实验亮点**  
  - 发现 **微小的框架偏移**（如 1% 的情感倾向）在 **1000+ 次交互后** 可导致 **信息健康轨迹的显著分歧**（累计接受度与信心差距超过 20%）。  
  - 人类评估表明，受试者对同一事实的判断在不同框架下的 **置信度变化平均 0.37（p<0.01）**。  
- **社会意义**  
  - 为**系统性评估推荐/搜索策略的长期信息健康风险**提供可控实验环境，帮助监管机构与平台方提前识别潜在的“信息健康衰退”。  

### 2.2 在线协商与意见筛选  
**⑤ Algorithmic Approaches to Opinion Selection for Online Deliberation: A Comparative Study**  

- **研究问题**：在在线协商平台上自动挑选 **“代表性且多样的少数意见”**，以供后续报告使用。  
- **方法概览**  
  - **基准**：实现并比较 **共识‑导向（Consensus‑driven）**、**多样性‑导向（Diversity‑driven）**、**比例代表（Proportional‑Representation）** 三类已有算法。  
  - **新算法**：基于 **社会选择理论**（Social Choice Theory），提出 **“平衡多样性‑比例代表”** 规则（Balance‑DR），在选择目标函数中显式加入 **Diversity‑Score** 与 **Proportional‑Score** 的加权和。  
- **实验发现**  
  - 没有单一策略在 **所有民主指标**（代表性、覆盖率、信息损失）上占优。  
  - **Balance‑DR** 在 **代表性（+12%）** 与 **多样性（+9%）** 之间取得最佳折中，**Pareto Improvement** 达 0.73。  
- **启示**：算法筛选不可回避的价值取舍，需要结合平台的**治理目标**（如防止少数声音被抹平）进行定制。

### 2.3 信息空洞检测  
**⑥ How to Detect Information Voids Using Longitudinal Data from Social Media and Web Searches**  

- **概念创新**：将信息空洞（Information Voids）定义为 **特定议题在供需反馈回路中出现的低供给、低需求且高误信息比例的时段**。  
- **数据来源**：跨 **Facebook、Google、Twitter、Wikipedia、新闻网站** 的 **六个欧洲国家** COVID‑19 疫苗推广期间数据（约 1.2 B 条记录）。  
- **方法流程**  
  1. 构建 **信息供给指数**（新闻、官方发布数量）与 **信息需求指数**（搜索量、社交讨论热度）。  
  2. 用 **Hidden‑Markov Model** 检测供需出现 **“低‑低”** 状态的转变点，标记为 **信息空洞**；相对的 **“高‑高”** 为信息过剩。  
  3. 结合 **Fact‑Check‑Score**（Fact‑checking 机构标注）评估空洞期的 **高质量信息比例**。  
- **关键发现**  
  - 信息空洞期间 **高质量信息比例** 均值 **0.21**，显著低于非空洞期的 **0.68**（p<0.001）。  
  - 空洞出现往往 **先于** 大规模误信息蔓延 **3‑5 天**，表明空洞是误信息“温床”。  
- **实用价值**：为公共卫生部门提供 **预警信号**，可在空洞出现初期主动投放权威信息，抑制误信息扩散。

### 2.4 教育与学习中的AI协同  
| 论文 | 研究对象 | 主要贡献 | 方法亮点 |
|------|----------|----------|----------|
| **③ What makes an Expert? Comparing Problem‑solving Practices in Data Science Notebooks** | 440 份 Jupyter Notebook（公开数据集） | 首次用 **多层次序列分析（Multi‑level Sequence Analysis）** 将低层代码操作映射为高层问题解决阶段；发现 **专家的工作流更短、更迭代**，而新手呈线性拖长。 | - 将 **Cell‑level 动作**（编辑、运行、注释）编码为 **“上下文‑特定行动序列”(Context‑Specific Action Sequences)**。<br>- 通过 **Markov 转移矩阵** 对比专家/新手的阶段切换频率。 |
| **④ From Earthquake Solidarity to Educational Equity…** | 300+ 中学生 + 40+ 志愿导师（土耳其地震后 P2P 项目） | 提炼 **5 条可持续 P2P 学习平台设计原则**（年龄亲近、角色平衡、微收益、情感安全、质量保障）并提供 **完整案例模型**。 | - 采用 **解释性案例研究**，三角验证（观察、焦点小组、问卷）。<br>- 通过 **“远程非互惠”(far‑peer)** 交互模式的社会技术分析，描绘信任生成机制。 |
| **⑦ When does AI support thinking, and when does it replace it?** | 145 名香港中学生（书面回应） | 构建 **“动态认知伙伴”** 的 **9‑维认知功能模型（概念脚手架、反馈、生成、组织、适配、监控、负荷调节…)**，明确 **“认知扩展” 与 “认知替代”** 的边界。 | - 采用 **扎根理论**（Grounded Theory）归纳出 **概念层级结构**。<br>- 将 **社会文化理论、分布式认知、SRL、认知负荷理论** 融合解释 AI‑学习交互。 |
| **⑧ “Everyone's using it, but no one is allowed to talk about it”** | 23 名大学生（半结构访谈） | 揭示 **AI 使用的“地下文化”** 与 **制度性“AI羞耻”**，以及 **政策模糊、学生自律价值观** 之间的张力。 | - 通过 **情境案例分析** 阐释 **“制度压力 → AI 使用 → 学习冲突”** 的因果链。<br>- 提出 **“透明政策 + 学生共创”** 的制度改进路径。 |

#### 共性与差异  
- **共性**：均关注 **AI/技术在学习过程中的角色认知**，强调 **迭代、协作和情感安全**。  
- **差异**：  
  - ③侧重 **行为序列数据**（元数据）——提供 **可量化的专家特征**；  
  - 04强调 **志愿者驱动的社会技术网络**——提供 **可扩展的 P2P 生态模型**；  
  - 07聚焦 **认知层面的主体感受**（扩展 vs 替代），提供 **概念性框架**；  
  - 08关注 **制度与文化层面**的冲突，提出 **政策模糊性** 的实际表现。  

### 2.5 医疗大模型与数据共享  
**② From PhysioNet to Foundation Models – A History and Potential Futures**  

- **历史梳理**：回顾 **PhysioNet** 从磁带邮寄到 **云端高速下载** 的 35 年演进，展示 **ECG、血流、呼吸** 等多模态生理信号的公开化进程。  
- **关键洞察**  
  - **基础模型（Foundation Models）** 在医学信号上的潜在价值：跨任务迁移、少标签学习、跨语言/跨机构通用性。  
  - **AI 碳足迹**：大型医学模型训练的能源消耗与环保成本，呼吁 **“绿色 AI”** 规范。  
  - **Tiny‑ML 与边缘计算**：在可穿戴设备上部署轻量模型，实现 **实时监测+本地推理**，降低数据传输隐私风险。  
- **开放资源**：提供 **PhysioNet 2025 Challenge** 数据包、开源代码库以及 **可复现的基准评估协议**，鼓励社区围绕 **数据共享、竞赛激励、开放评审** 进行合作。  

### 2.6 平台经济与性别公平  
**⑨ Gender and Digital Platform Work During Turbulent Times**  

- **议题定位**：在 **经济危机、自然灾害、难民流动** 三类突发情境下，探讨 **平台工作（如眾包、自由职业）** 对 **女性** 的独特限制和机会。  
- **经验发现**  
  - **照料责任、移动性受限、经济不安全** 均导致 **女性平台工作时长** 平均比男性低 **23%**，收入差距扩大 **1.6 倍**。  
  - 在 **灾后短期救援** 中，平台工作提供了 **“临时收入通道”**，但缺乏 **安全保障、工作保险**。  
- **政策建议**  
  - 设立 **性别敏感的灵活支付、保险与育儿补贴**；  
  - 推动 **平台算法透明度**，防止 **基于性别的任务分配偏见**。  

### 2.7 LLM 对齐与安全评估的系统性问题  
**⑩ Alignment as Iatrogenesis: Pastoral Power, Collective Pathology, and the Structural Limits of Monolingual Safety Evaluation**  

- **核心论点**：LLM 对齐（Alignment）本身是一种 **“医源性伤害 (iatrogenesis)”**，即通过安全约束产生 **集体行为病理**。  
- **实验设计**  
  - **262 次运行**，跨 **42** 组实验单元（30 Series C + 12 Series R），涉及 **四种商用模型**（英、日、汉、德）。  
  - 变量：**可见审查 vs 隐形审查**、**约束复杂度**、**语言切换**。  
  - 评估指标：**集体病理激励度 (Collective Pathological Excitation, d)**、**内部解离 (Internal Dissociation)**、**CPI（Collective Pathology Index）**。  
- **主要发现**  
  - **隐形审查** 可将 **d** 提升至 **1.98**，显著高于可视审查（p<0.01）。  
  - **约束复杂度** 与 **内部解离** 显著相关（p < .0001，效应量 Hedges' g = 4.24），说明 **过度约束** 引发模型内部冲突。  
  - **语言切换** 改变病理模式：日语模型在隐形审查下表现出 **更高的 CPI**，暗示 **单语安全评估** 无法捕捉多语言环境下的**潜在危害**。  
- **理论意义**：将 **福柯的牧民权力** 与 **伊尔利奇的医源性伤害** 融入 LLM 对齐研究，为 **多模态、多语言安全评估** 提出 **结构性警示**。  

---

## Ⅲ. 新颖方法与技术亮点  

| 方法/技术 | 论文 | 创新点 |
|-----------|------|--------|
| **Framing‑conditioned loss attenuation** | ① | 在微调语言模型时对框架维度施加 **梯度衰减**，实现细粒度的“框架植入”。 |
| **Monte‑Carlo trajectory sampling for sequential exposure** | ① | 通过 **随机轨迹** 重复模拟用户在推荐系统中的信息路径，捕捉长期累积效应。 |
| **Multi‑level sequence analysis + Markov transition matrices** | ③ | 将 **低层代码操作**
