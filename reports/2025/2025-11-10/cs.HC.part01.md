# 2025-11-10 · cs.HC · Part 1/1

> 论文数：14 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑11‑10 cs.HC 每日研究动态报告  

**报告目的**：基于当日公开的 14 篇计算机‑人机交互（Human‑Computer Interaction, HCI）论文摘要，梳理当前研究热点、提炼代表性工作、阐释创新方法并捕捉可能的技术走向。报告全程使用中文撰写，专有名词、模型、数据集、系统名称等保持原英文形式，避免任何未在摘要中出现的推断。

---

## 一、热点方向概览  

| 方向 | 涉及论文（序号） | 主要关注点 |
|------|------------------|------------|
| **1. 可及性与身障用户的数字服务** | 1、11 | 公共仪表盘、课程大纲的 WCAG/ADA 合规、机器可读性、治理模式 |
| **2. 情感/情绪感知与情绪化交互** | 2、5、10 | 跨受试 EEG 情绪识别、情绪感知对话机器人、心率数据可视化 |
| **3. 大语言模型（LLM）在专业工具中的协同** | 3、6、7、12、13、14 | 交互式交通仿真、声学手势、笔记本代码上下文、AI‑原生教育游戏、理论心理模型、Trust & Safety |
| **4. 人机协作的认知与社会心理** | 9、13 | “幻影成本”与自主机器人倾向、LLM 的 Theory‑of‑Mind 能力 |
| **5. 低成本嵌入式健康系统** | 4 | 低功耗微控制器实现的门诊排队与生命体征采集 |
| **6. AI 对弱势语言群体的健康支持** | 8 | 语言障碍（LEP）患者的社会技术障碍与 AI 介入框架 |

> **整体趋势**：  
> - **可及性**从网页/PDF 级别向**系统整体治理**延伸，强调“机器可读 + 组织机制”。  
> - **情绪/情感**研究逐步从**单模态（EEG）**跨向**多模态（心率、对话）**并加入**用户个体差异**。  
> - **LLM**不再仅是文本生成，而是**桥接专业工具与非专业用户**的交互层（Agentic、Context‑aware、Zero‑shot）。  
> - **安全/伦理**议题在 **Trust & Safety** 与 **人机信任** 两侧同步升温，呼吁 **防御‑进攻共生** 的技术治理框架。  

下面按方向展开详细分析。

---

## 二、方向一：可及性与身障用户的数字服务  

### 1) 共性洞察  
- **评估框架**：两篇工作均采用**WCAG 2.1 AA** 及**ADA Title II** 作为合规基准，对**机器可读性**、**键盘可访问性**、**语义标签**、**纯文本摘要**等维度进行系统化检查。  
- **数据来源**：均基于**公开网页或 PDF**（政府仪表盘、大学课程大纲），对**跨机构、跨层级**的可访问性表现进行横向比较。  
- **核心结论**：**功能完整度**（如实时更新的仪表盘）与 **可访问性实现** 常呈负相关；即**“运营快”**的系统往往缺失辅助技术所需的标记与交互。

### 2) 论文 1 – “Accessibility Gaps in U.S. Government Dashboards for Blind and Low‑Vision Residents”  

- **研究对象**：6 份美国政府公开仪表盘（CDC、HUD、加州 HCD、NYC、休斯顿、芝加哥）。  
- **审计维度**：5 项基于屏幕阅读器需求的核查（可发现性、键盘访问、语义标签、纯文本状态/趋势、机器可读表格或 CSV）。  
- **关键发现**  
  - 多数图表缺失**键盘导航**或依赖**悬停**，导致屏幕阅读器无法获取信息。  
  - **纯文本状态**在 CDC 与芝加哥较常见，HUD 与休斯顿几乎缺失。  
  - **机器可读数据**在 NYC、加州、HUD 较好，休斯顿则模糊不清。  
  - **政策层面**：部分系统承诺公共服务，却在描述中没有提及可及性。  
- **建议**：3 步简化路径——（1）同步更新简短状态/趋势文本；（2）发布对应机器可读的表格/CSV；（3）在页面显著位置声明**可及性承诺**。

### 3) 论文 11 – “Accessibility, Safety, and Accommodation Burden in U.S. Higher Education Syllabi for Blind and Low‑Vision Students”  

- **研究对象**：5 所美国高校公开/统一（master）课程大纲，覆盖**精英私立 R1**、**大型公立 R1**、**社区学院**、**技术学院**。  
- **编码维度**：① 关键物流信息的机器可读性；② 安全程序的可读性；③ 住宿措辞（权利‑导向 vs. 负担‑导向）；④ 治理模型（教师自制 vs. 中央模板）；⑤ 是否出现**通用设计语言**。  
- **核心发现**  
  - 大多数大纲在**物流 & 安全**上已实现可选文本（selectable text），但**住宿说明**在不同机构差异显著：研究型大学倾向使用**权利‑导向**措辞，社区/技术学院则更强调**文件提交**和**机构酌情**。  
  - **治理差异**导致可及性实现不均：集中式 master syllabus 在一致性方面有优势，但若缺乏 **通用设计**的明确指引，仍可能对 BLV 学生产生障碍。  
- **贡献**：提出**“可及的 master syllabus”模板**，指出提升可及性的高杠杆点在于**文档结构治理**而非单纯的 PDF 标签。

### 4) 趋势解读  
- **从技术标记向制度设计转移**：仅改进代码层面的 ARIA/标签已不足以满足可及性，需要**组织治理**（统一模板、责任声明）配合。  
- **跨平台审核工具**的需求上升：研究提供了基于**WCAG**的审计维度，可进一步发展成**自动化可及性测评平台**，帮助政府和高校在发布前进行合规检查。  

---

## 三、方向二：情感/情绪感知与情绪化交互  

### 1) 共性洞察  
- **目标**：提升机器对 **人类情绪状态** 的感知与适配，涵盖 **生理信号**（EEG、心率）和 **对话行为**（情绪化聊天机器人）。  
- **方法趋势**：从 **传统特征+迁移学习** 向 **结构化原型 + 对抗适配**（Hard‑Easy Dual Network）以及 **用户特征驱动的交互策略**（性别、人格、文化）转变。  

### 2) 论文 2 – “HEDN: A Hard‑Easy Dual Network with Source Reliability Assessment for Cross‑Subject EEG Emotion Recognition”  

- **挑战**：跨受试 EEG 情绪识别受 **个体差异** 影响显著，传统 MSDA（Multi‑Source Domain Adaptation）假设所有源域质量相同，导致 **negative transfer**。  
- **核心创新**  
  - **Source Reliability Assessment (SRA)**：在训练期间对每个源域结构完整性进行动态打分。  
  - **Hard‑Easy 双分支**：  
    - **Easy Network**：专门处理高可靠源，构建细粒度、结构感知的 **prototype** 用于 **pseudo‑label** 生成。  
    - **Hard Network**：对低质量源施加 **adversarial** 训练以对齐特征空间。  
  - **Cross‑network Consistency Loss**：强制两支网络预测保持语义一致性。  
- **实验**：在 **SEED、SEED‑IV、DEAP** 三大公开情绪 EEG 数据集上，完成 **跨受试** 与 **跨数据集** 评估，均获得 **state‑of‑the‑art** 准确率，并显著降低计算复杂度（相比多支分支的 MSDA 方案）。  

### 3) 论文 5 – “Personalizing Emotion‑aware Conversational Agents? Exploring User Traits‑driven Conversational Strategies for Enhanced Interaction”  

- **研究对象**：情绪感知对话代理（CA）原型，具备 **5 种情绪**（neutral、happy、sad、angry、fear），分别采用**男性/女性**配音。  
- **实验设计**：通过 **定性 + 定量** 两种方法，考察 **性别、人格、文化背景** 对用户在不同情绪情境下的交互策略与满意度的影响。  
- **主要发现**  
  - **用户特征**显著调节 **情感表达接受度**：例如，某些文化背景的用户更倾向于在 **悲伤** 场景中期待 **同理心式应答**。  
  - **个性化**（依据 Big‑Five 人格维度）可以提升用户 **互动质量** 与 **满意度**。  
- **贡献**：首次提供 **用户特征驱动的情绪化 CA 交互模型** 的实证证据，为后续 **情绪自适应对话系统** 提供设计指引。

### 4) 论文 10 – “Look into your Heart — Prototypes for a Speculative Design Exploration of Personal Heart Rate Visualization”  

- **动机**：可穿戴设备产生的 **心率时序** 已被简化为单一指标（如平均 BPM），忽略了 **复杂的时空模式**。  
- **方法**：基于 **LLM 生成的合成心率数据**，探索 **5 种可视化原型**：  
  1. **Pattern/Variability Heatmaps**  
  2. **Recurrence Plots**  
  3. **Spectrograms**  
  4. **t‑SNE** 降维投影  
  5. **Poincaré Plots**  
- **评估**：采用多文献的 **可视化评估量表**（包括可读性、洞察性、情感共鸣等），从 **多种健康素养** 视角审视原型。  
- **关键结论**：不同可视化在揭示 **短期波动、长期趋势、非线性动力学** 上各有优势；但在实际产品化时会面临 **信息过载** 与 **解释负担** 的设计张力。  

### 5) 趋势解读  
- **跨模态情感感知** 正在形成：从 **EEG → 心率 → 对话** 的链路逐渐闭合，提示未来可实现 **统一情感模型**。  
- **用户特征驱动的情感交互** 已从探索阶段迈向 **实证验证**，为**个性化 CA**、**情感健康监测**提供可操作的设计要点。  

---

## 四、方向三：LLM 在专业工具、交互与教育中的协同  

### 1) 共性洞察  
- **Agentic（代理式）工作流**：通过 **“推理层+规划层”** 将高层用户意图映射为具体执行指令（如 SUMO 场景、声学手势指令）。  
- **上下文感知 & 交互式**：利用 **LLM 的语言理解** 来自动抽取、组织 **代码/数据上下文**（NoteEx），或在 **零/少样本** 环境中进行 **信号分类**（Acoustic Gesture）。  
- **AI‑Native 内容生成**：在 **教育游戏** 与 **可视化原型** 中直接把 **检索增强生成（RAG）** 与 **文本‑到‑图像模型（DALL‑E 3）** 结合，实现 **跨媒体交互**。  

### 2) 论文 3 – “AgentSUMO: An Agentic Framework for Interactive Simulation Scenario Generation in SUMO via Large Language Models”  

- **背景**：SUMO 是专业的交通仿真平台，典型用户为 **城市规划师** 与 **交通政策研究者**，但配置过程需要深厚的专业知识。  
- **系统结构**  
  1. **Interactive Planning Protocol**：负责解析用户的 **高层政策目标**，评估任务难度，自动补全缺失的网络、OD（origin‑destination） 或参数。  
  2. **Model Context Protocol**：统一 **LLM 与 SUMO 接口** 的通信格式，实现 **指令序列化** 与 **仿真执行调度**。  
- **实验**：在 **首尔** 与 **曼哈顿** 两套真实道路网络上测试。相较于传统手工配置，AgentSUMO 能在 **交通流指标（如平均延迟、通行率）** 上实现 **显著改进**，同时显著降低非专家用户的学习曲线。  

### 3) 论文 6 – “Achieving Effective Virtual Reality Interactions via Acoustic Gesture Recognition based on Large Language Models”  

- **技术点**：使用 **不可闻高频声波** 采集 **Channel Impulse Response (CIR)**，并将 **差分 CIR**（而非原始 CIR）作为特征输入。  
- **LLM 应用**：将 **预训练的大语言模型** 迁移为 **CIR‑gesture 分类器**，实现**few‑shot/zero‑shot** 手势识别，避免大规模标注数据的成本。  
- **数据集**：真实采集的 **10 个人、15 种手势**（数字、字母、形状），每种手势 10 次重复。  
- **结果**：LLM‑based 分类器在 **准确率** 上与传统机器学习基线持平，却**无需专门的模型微调**，展示了 LLM 在 **非文本、时序信号** 领域的跨域适配潜力。  

### 4) 论文 7 – “NoteEx: Interactive Visual Context Manipulation for LLM‑Assisted Exploratory Data Analysis in Computational Notebooks”  

- **痛点**：在 Jupyter Notebook 中进行 EDA 时，LLM 需要的 **上下文** 常被埋在大量无关单元，导致 **Prompt Engineering** 困难。  
- **系统功能**  
  - **语义可视化**：将 notebook 的代码/数据流图形化，帮助用户外化“工作流的 mental model”。  
  - **交互式上下文选取**：通过拖拽或点击选取 **任务相关的单元**，自动生成 **LLM 输入**。  
- **用户研究**：对比基线（无可视化辅助）进行 **12 人实验**，结果显示 NoteEx 能显著提升 **上下文选择准确性** 与 **LLM 回答的相关度**，并帮助用户保持对分析流程的记忆。  

### 5) 论文 12 – “Designing and Evaluating Malinowski's Lens: An AI‑Native Educational Game for Ethnographic Learning”  

- **创新点**：首个 **AI‑native** 教育游戏，结合 **Retrieval‑Augmented Generation (RAG)** 与 **DALL‑E 3** 生成 **VGA‑style** 视觉素材，重现 **Malinowski** 在特罗布里恩群岛的田野工作。  
- **伦理设计**：为避免对原住民
