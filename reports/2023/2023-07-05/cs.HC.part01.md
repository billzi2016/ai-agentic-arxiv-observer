# 2023-07-05 · cs.HC · Part 1/1

> 论文数：6 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑07‑05 cs.HC（Human‑Computer Interaction）研究动态报告  

**数据来源**：2023 年 7 月 5 日该日 cs.HC 类别下共 6 篇经审稿的论文标题与摘要。  

---

## 一、整体概览  

本期 cs.HC 论文集中体现了 **“AI 与人机交互的深度融合”**、**“协同设计工具的可用性探索”**以及 **“跨学科知识基础设施的构建与评估”** 三大热点方向。  

| 方向 | 代表论文 | 关键主题 |
|------|----------|----------|
| AI 在众包与自动化环境中的角色 | 【1】Power‑up! What Can Generative Models Do for Human Computation Workflows? / 【5】The Effects of Interaction Conflicts… | 大语言模型（LLM）在众包工作流、智能家居中的信任与接受 |
| 可解释、可用的 AI 驱动移动端交互 | 【6】UX Heuristics and Checklist for Deep Learning powered Mobile Applications with Image Classification | 深度学习图像分类移动应用的用户体验（UX）启发式与检查表 |
| 协同设计与版本控制的交叉点 | 【3】User Perspectives on Branching in Computer‑Aided Design | CAD 中的 *branching*（分支）功能及其对硬件设计协作的潜在价值 |
| 跨学科知识映射与社会技术风险 | 【2】Co‑creating a Transdisciplinary Map of Technology‑mediated Harms… | “online harms” 的跨学科地图建设、方法论与治理 |
| 数字人类学视角的历史学 | 【4】Homo‑Loggatus. The anthropological condition of historians in the digital world | 数字生态对历史学者认知与学术实践的影响 |

> **值得注意的趋势**：  
> 1. **生成式 AI 作为工作流“齿轮”**，从支持任务发起人到帮助平台运行，逐步从“工具”向“协作伙伴”转变。  
> 2. **人机信任与冲突** 仍是智能环境（尤其是智能家居）可接受性的关键变量。  
> 3. **UX 体系化** 逐渐从传统交互原则向 **AI‑specific heuristics** 迁移，形成针对深度学习模型的专属评估框架。  
> 4. **跨学科映射** 采用开放、非共识驱动的方式，强调“方法‑介质‑挑衅”三位一体的功能，提示 HCI 社群在治理数字危害时应关注知识基础设施的社会政治维度。  

---

## 二、热点方向详细梳理  

### 1. 生成式 AI 与众包 / 自动化环境的融合  

#### 1.1 代表性工作  
- **【1】Power‑up! What Can Generative Models Do for Human Computation Workflows?**  
  - **核心贡献**：提出一套 **“LLM + 众包工作流”** 的全景视图，系统化识别了在 **任务请求者 (requesters)、众包工作者 (workers)、平台 (platforms)、最终用户 (end‑users)** 四类利益相关者的痛点与需求，并指出 LLM 可介入的具体环节（如任务拆解、示例生成、质量评估、结果后处理等）。  
  - **方法特征**：采用 **“stakeholder‑centric”** 的概念框架，结合已有众包文献与大语言模型的能力描绘潜在交互点；并在文献回顾基础上提出 **“augmented design patterns”**（增强化设计模式），为后续实证研究提供理论蓝图。  
  - **任务场景**：医学信息抽取、金融文本分析、常识知识图谱构建、传统众包任务（标注、分类）等。  
  - **实验/评估**：摘要中未提供实验数据，定位为 **“vision paper”**，侧重概念化与研究议程的制定。  

- **【5】The Effects of Interaction Conflicts, Levels of Automation, and Frequency of Automation on Human Automation Trust and Acceptance**  
  - **核心贡献**：通过 **3×2×2** 因子实验（Level of Automation = LoA、Frequency of Automated responses = FoA、Conflict Intensity = CI），量化这些变量对 **智能家居环境中用户信任 (trust)** 与 **接受度 (acceptance)** 的单独及交互效应。  
  - **实验设计**：324 名在线参与者在 **3D 智能家居仿真** 中完成任务；收集主观信任量表、接受度评价以及行为指标（如手动干预频率）。  
  - **关键发现**：  
    1. **LoA 与 FoA** 均显著提升用户对自动化系统的信任；  
    2. **高强度冲突**（automation failure / interaction conflict）显著降低接受度；  
    3. **交互效应** 表明在高 LoA 情境下，频繁自动响应能够稍微缓冲冲突带来的负面影响。  
  - **应用方向**：为智能家居、自动驾驶舱、工业协作机器人等需要 **人‑机信任管理** 的系统提供设计参考。  

#### 1.2 共同点与差异  
- **共同点**：两篇均关注 **AI/自动化系统如何与人类协同工作**，强调 **信任、效率、质量** 三大指标，并以 **人机交互的视角** 探讨系统设计。  
- **差异**：  
  - 【1】侧重 **概念框架** 与 **工作流层面的潜在介入点**（偏理论、偏宏观），并未进行实证实验；  
  - 【5】则提供 **严格的实验方法**（Factorial design）和 **量化结果**，聚焦 **特定交互情境（智能家居）**。  
- **创新亮点**：【1】的 **多利益相关者视角** 与 **augmented design patterns** 为众包平台未来引入 LLM 提供了系统化思路；【5】的 **交叉因子实验** 则首次在智能家居情境下同时检验 **自动化层级、频率和冲突强度** 对信任的复合影响。  

### 2. 人机交互中的 UX — AI 专属启发式  

- **【6】UX Heuristics and Checklist for Deep Learning powered Mobile Applications with Image Classification**  
  - **核心贡献**：在对现有文献与实际移动端图像分类应用的 **系统性审查** 基础上，提出 **“AIX heuristics”**（AI‑enabled UX）并将其细化为 **可操作的 checklist**，旨在帮助设计师进行 **启发式评估**。  
  - **方法步骤**：  
    1. 文献综述 → 梳理常见 UX 关注点（可解释性、错误反馈、数据隐私等）与深度学习特性（模型不确定性、推理延迟）。  
    2. 案例分析 → 分析 5‑10 款已有的图像分类移动应用，提炼出 **9‑12 条核心启发式**。  
    3. 产出 **在线课程** 与 **Web‑tool**，帮助实践者快速使用 checklist 进行评估。  
  - **任务场景**：面向 **普通消费者** 的 **移动图像识别**（如植物识别、商品扫描、健康监测）以及 **企业内部** 的 **质量检测** 类应用。  
  - **实验/评估**：摘要未提及用户实验，仅通过 **案例对比** 与 **专家评审** 验证启发式的适用性。  

#### 2.1 所属趋势  
- **AI‑specific UX** 正在从传统通用启发式（如 Nielsen 的十条原则）向 **模型感知、可信度、交互延迟** 的专属维度迁移。  
- 该工作展示了 **“工具化”**（online course、web‑tool）的方法论，使得研究成果可以 **快速落地**，符合 HCI 对 **可实践性** 的长期追求。  

### 3. 协同设计工具的可用性探索  

- **【3】User Perspectives on Branching in Computer‑Aided Design**  
  - **核心贡献**：首次系统化地 **挖掘并分析** 来自 **CAD 在线社区（719 条帖子）** 的用户视角，提出 **CAD branching 的使用场景分类**，并指出 **现有 CAD 软件** 在分支功能上的 **缺陷**。  
  - **研究方法**：采用 **内容分析** 与 **定性编码**：  
    1. 数据抓取 → 选取公开论坛的用户帖子。  
    2. 编码过程 → 将帖子归类为 “需求动机、使用方式、痛点与期望”。  
    3. 构建 **taxonomy**（分支使用案例）与 **deficiency list**（功能不足）。  
  - **发现**：  
    - 设计师希望 **在硬件产品开发流程** 中利用分支实现 **概念探索、并行迭代、版本回滚**。  
    - 目前 CAD 软件的分支功能 **缺乏冲突解决机制、跨文件同步、可视化历史追踪**。  
  - **潜在影响**：为 **CAD 开发者** 提供了明确的产品需求方向，也帮助 **硬件团队** 认识到分支工具在提升协作效率方面的潜在价值。  

#### 3.1 与软件开发的对比  
- 在软件领域，**Git** 等分布式版本控制系统已成熟，**branching** 成为协作的基石。本文显示 **CAD** 正在 **“借鉴”** 这一成功经验，但仍停留在 **“概念层面”**，缺乏完整的实现。  

### 4. 跨学科知识基础设施与技术风险映射  

- **【2】Co‑creating a Transdisciplinary Map of Technology‑mediated Harms, Risks and Vulnerabilities**  
  - **核心贡献**：基于大型研究计划的实践经验，提出 **“map‑as‑method‑medium‑provocation”** 三重功能模型，说明 **映射过程本身** 既是 **研究方法**（提供结构化视角），也是 **知识媒介**（促进跨域对话），还能 **挑起争议**（激发政治/伦理反思）。  
  - **研究背景**：**online harms**（网络危害）议题日益受到政策与公共舆论关注，涉及 **伦理、社会、技术、法律** 等多维度。  
  - **方法**：  
    1. **文献回顾** → 归纳已有的 **harm taxonomy**；  
    2. **共创工作坊** → 与多学科专家、政策制定者共同编辑 **online harms map**；  
    3. **反思性分析** → 讨论映射过程的**开放性、非共识性** 对研究合作的价值。  
  - **结论**：开放式映射虽不保证共识，却能 **促进争论、激活新视角**，从而在 **CSCW（Computer‑Supported Cooperative Work）** 领域提供一种 **“促进性基础设施”** 的创新思路。  

#### 4.1 对 HCI 的启示  
- **知识基础设施** 本身是 **交互系统**（如可视化地图平台），其设计必须兼顾 **可扩展性、透明度与参与性**。  
- 对 **在线危害** 的多维映射提供了 **案例**，展示 **技术治理** 需要 **跨学科协作与社会技术系统思考**，这正是 HCI 所关心的“技术‑社会‑组织”交叉点。  

### 5. 数字人类学视角的历史学  

- **【4】Homo‑Loggatus. The anthropological condition of historians in the digital world**  
  - **核心贡献**：从 **人类学** 与 **哲学** 视角探讨 **数字化环境** 对 **历史学者** 的认知、方法论与身份的冲击。提出 **“logged‑in agent”** 概念，认为数字平台通过 **“hyper‑datafication”** 重塑研究者的 **表观遗传 (Epigenetics)**。  
  - **理论框架**：引用 **Fichte** 与 **Schelling** 对 **心‑体‑世界** 关系的阐释，将其映射到 **数字生态位 (digital niche)** 中的 **人‑技术共生**。  
  - **主张**：历史学需 **突破“presentism”**（以当下视角解释过去），在 **数字工具**（如大数据、文本挖掘）帮助下 **重新定义研究方法**。  

#### 5.1 与 HCI 的关联  
- 虽然文章更偏哲学与人类学，但它触及 **“技术‑认知交互”**，提示 HCI 在 **工具设计** 时需考虑 **使用者的身份建构** 与 **认知层面的深层变迁**，尤其是对 **学术工作者** 这种高知识密集型人群。  

---

## 三、代表性工作深度解析  

### 1. **Power‑up!**（LLM + 众包）  

| 维度 | 内容 |
|------|------|
| **研究动机** | 众包领域已有大量 **人‑机混合** 研究，但 LLM 作为“生成式 AI”在 **任务拆解、示例生成、质量控制** 等环节的潜在作用未被系统化评估。 |
| **提出框架** | **四类利益相关者视角**（requester, crowd‑worker, platform, end‑user）→在典型工作流的 **任务发布 → 任务执行 → 结果整合 → 结果使用** 四阶段中标记 **LLM 可介入点**（如自动生成任务说明、实时质量评估、结果解释等）。 |
| **方法** | 主要为 **概念性文献综述 + 设计思路**（非实验），通过梳理已有 **human‑AI hybrid** 案例，归纳出 **“augmented design patterns”**（如 “LLM‑assisted micro‑task decomposition”。） |
| **潜在实验方向** | 后续可在 **真实众包平台（Amazon MTurk、Figure Eight）** 中插入 LLM 辅助模块，对 **任务完成时间、质量、工作者满意度** 进行 A/B 测试。 |
| **学术价值** | 为 **AI‑augmented crowdsourcing** 提供了 **理论蓝图**，填补了 **LLM‑crowd** 交叉领域的概念空白，为以后实证研究奠定了路径框架。 |

### 2. **The Effects of Interaction Conflicts…**（信任实验）  

| 维度 | 内容 |
|------|------|
| **实验设计** | 3（LoA）×2（FoA）×2（CI）因子实验，独立变量分别是 **自动化层级（Low / Medium / High）**、**自动化响应频率（Low / High）** 与 **冲突强度（None / High）**。 |
| **被试** | 324 名在线受试者，完成 **3D 智能家居仿真**（场景包括灯光、温度、安防等自动化控制）。 |
| **测量指标** | 主观信任量表（Likert）、接受度问卷、手动干预次数、任务完成时间、主观负面情绪评分。 |
| **主要发现** | - **LoA** 与 **FoA** 正向影响信任；<br>- **冲突**（Automation Failure）显著降低接受度；<br>- 高 LoA 下，高 FoA 能在一定程度上抵消冲突的负面效应。 |
| **理论贡献** | 提供了 **“自动化层级‑冲突交互模型”**（Automation‑Level × Conflict Interaction Model），为智能环境的 **信任管理** 提供了实证依据。 |
| **实践意义** | 为 **智能家居产品** 设计团队指出：**提升自动化层次** 与 **适度增强交互频率**（如系统状态提示）有助于
