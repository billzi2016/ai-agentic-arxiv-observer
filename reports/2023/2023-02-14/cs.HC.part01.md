# 2023-02-14 · cs.HC · Part 1/1

> 论文数：11 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑02‑14 cs.HC（Human‑Computer Interaction）日度研究动态报告**  
（共 11 篇论文，依据摘要原文撰写，所有专有名词、模型、数据集等均保留英文原文）

---

## 一、总体概览

本日的 HCI 论文聚焦 **四大热点**：

| 热点方向 | 代表性论文（标题） | 关键共性 |
|--------|-------------------|----------|
| **文献/引用探索的交互创新** | ComLittee: Literature Discovery with Personal Elected Author Committees；CiteSee: Augmenting Citations in Scientific Papers with Persistent and Personalized Historical Context | ① 以 **用户的长期知识** 为中心进行推荐；② 融合 **可视化交互** 与 **后台推荐模型**；③ 通过实验验证对发现新作者/文献的效率与质量提升。 |
| **人‑AI 协同的可视化/解释支撑** | Anchorage；AI Chat Assistants can Improve Conversations about Divisive Topics；Trust Explanations to Do What They Say；Generation Probabilities Are Not Enough: Uncertainty Highlighting in AI Code Completions | ① 关注 **不确定性**、**信任** 与 **情感** 的可视化表达；② 通过 **实时建议** 或 **高亮** 帮助用户作出判断；③ 实验均显示对任务绩效或用户感受的正向影响。 |
| **面向专业科学任务的交互系统** | Lessons from the Development of an Anomaly Detection Interface on the Mars Perseverance Rover using the ISHMAP Framework；Augmenting Pathologists with NaviPath；The Programmer's Assistant；ScatterShot | ① 将 **AI 算法** 嵌入 **特定工作流**（火星谱学、病理图像、软件开发、文本转换）；② 强调 **可解释性**、**交互式示例构建**、或 **多轮对话**；③ 通过 **用户/实验室研究** 评估系统在真实任务中的提升程度。 |
| **生成式内容对情感/沉浸的影响** | The Exploration and Evaluation of Generating Affective 360° Panoramic VR Environments Through Neural Style Transfer | ① 使用 **Neural Style Transfer (NST)** 生成全景 VR；② 探索 **视觉风格** 对 **情感（valence & arousal）** 的调节；③ 通过用户实验提供生成式内容的设计指引。 |

> **趋势洞察**：  
> 1. **从“文献/代码”单一输出** 向 **“交互式、可解释、可持续”** 的人‑AI 协同平台转变。  
> 2. **不确定性/信任的可视化** 成为提升 AI 辅助系统可靠性的关键手段。  
> 3. **领域专家参与的共同设计**（如 ISHMAP、NaviPath）正在成为 AI 技术在高风险科学任务中落地的必经路径。  

下面对每篇论文进行**详尽解读**，并在相同方向下进行**对比分析**。

---

## 二、文献与引用探索的交互创新

### 1. ComLittee: Literature Discovery with Personal Elected Author Committees

- **核心贡献**：提出 **作者中心** 的文献探索系统，首次将 **用户自行挑选的作者委员会** 融入推荐循环，取代传统的“文献中心”交互模式。  
- **方法特点**  
  - 结合 **paper recommender** 与 **curated authors’ authorship graphs**（作者合作网络）产生混合信号。  
  - 支持 **研究线（research threads）** 的手工组织，帮助用户在作者层面链接新老论文。  
- **任务场景**：学者在追踪特定研究主题时，需要快速发现 **未知作者** 与 **新颖论文**。  
- **实验评估**：在 **within‑subjects 实验** 中与 **author‑highlighting 基线** 对比，结果显示 ComLittee 在 **效率、发现质量、创新性**（novelty）上显著提升。  
- **价值解读**：通过让用户直接管理“作者委员会”，系统能够动态捕捉用户对作者的 **知识演化**，更贴合学术研究的实际流程。

### 2. CiteSee: Augmenting Citations in Scientific Papers with Persistent and Personalized Historical Context

- **核心贡献**：构建 **CiteSee**，在阅读论文时实时为每个 **inline citation** 添加 **个人化的历史上下文**（用户的阅读、保存、发表记录）。  
- **方法特点**  
  - 两层增强：① **已知引用** 高亮（用户曾引用或打开过的文献）；② **未知但相关的引用** 基于阅读/保存历史进行推荐。  
  - 提供 **可视化** 标记帮助用户快速定位并评估引用价值。  
- **实验评估**  
  - **实验室对比**（3 个基线）显示 CiteSee 在 **paper discovery** 任务上显著更有效。  
  - **现场部署** 结果表明，使用者在真实文献综述中对 **探索全局** 与 **保持情境感知** 的能力提升。  
- **价值解读**：在文献海量化的背景下，**个人历史** 成为过滤噪声、加速文献筛选的关键资源，CiteSee 将其自然嵌入阅读界面，实现“阅读即发现”。

#### 共同点与差异

| 维度 | ComLittee | CiteSee |
|------|-----------|----------|
| 交互焦点 | **作者**（通过作者网络组织） | **引用**（在论文正文内即时标注） |
| 推荐信号 | 论文推荐 + 作者合作图谱 | 用户阅读/保存/发表历史 |
| 评估方式 | 实验室 within‑subjects 交叉对比 | 实验室对比 + 现场部署长期观察 |
| 创新点 | 引入 **作者委员会** 作为可编辑的推荐源 | 将 **个人化历史** 融入 **inline citation**，实现即时上下文 |

两者均展示了 **“以用户长期知识为依据的交互化推荐”** 趋势，分别从 **作者** 与 **引用** 两个不同的学术单元切入，提供了 **可操作的系统原型** 与 **实验验证**。

---

## 三、人‑AI 协同的可视化/解释支撑

### 3. Anchorage: Visual Analysis of Satisfaction in Customer Service Videos via Anchor Events

- **任务**：评估 **客户服务视频** 中的用户满意度，克服缺乏自报告数据的难题。  
- **方法**  
  - 通过 **结构化事件（anchor events）** 抽取视频中的语义重要操作。  
  - 多模态行为特征（语音、表情、手势）汇总至 **可视化视图**，帮助分析者快速定位异常或低满意度环节。  
- **实验**：案例研究 + **精心设计的用户研究**（未详述规模），验证系统在 **满意度评估** 与 **操作异常定位** 上的 **有效性** 与 **易用性**。  
- **亮点**：首次将 **事件上下文** 引入满意度测量，使 **精度** 与 **标注工作量** 两者兼顾，可迁移至其它 **未标注、非结构化视频** 场景。

### 4. AI Chat Assistants can Improve Conversations about Divisive Topics

- **任务**：降低 **线上政治/社会争议** 对话的对立程度，提高对话质量。  
- **方法**：使用 **大型语言模型（LLM）** 实时生成 **基于证据的建议**，帮助对话者感受到 “被理解”。  
- **实验规模**：大规模随机对照实验（具体规模未披露），结果显示：  
  - **对话质量**（主观评分）提升；  
  - **政治分歧** 指标降低；  
  - **语气** 更友好；  
  - **对话内容、政策立场** 基本不变（即未产生信息操控）。  
- **意义**：证明 **AI 辅助的即时建议** 能在不干预真实观点的前提下改善 **线上沟通氛围**，对 **计算社会科学** 与 **AI 伦理** 研究提供新证据。

### 5. Trust Explanations to Do What They Say

- **核心命题**：对 **AI 决策** 与 **解释（xAI）** 的信任必须通过 **“使用合同”** 明确限定 **可被信赖的情境** 与 **不可被信赖的情境**。  
- **贡献**：提出 **“信任解释合同”（trust explanation contracts）** 概念，呼吁 AI 开发者在提供 **自动解释** 时同步提供 **适用范围声明**，以避免盲目信任或过度怀疑。  
- **实际影响**：为 **AI 解释系统** 的合规设计提供了概念框架，具备指导 **产品设计** 与 **监管审查** 的潜在价值。

### 6. Generation Probabilities Are Not Enough: Uncertainty Highlighting in AI Code Completions

- **背景**：AI 代码补全工具经常出现不可靠的建议，可能导致 **bug** 或 **安全漏洞**。  
- **研究问题**：不同的 **不确定性度量**（生成概率 vs. 预测编辑概率）对开发者的帮助效果如何？  
- **实验设计**：30 名程序员，三种条件对比：  
  1. **无高亮**（仅代码补全）  
  2. **生成概率低的 token 高亮**（模型生成不确定性）  
  3. **预测编辑概率高的 token 高亮**（基于人类编辑行为的预测）  
- **关键发现**：  
  - **编辑概率高的高亮** 能显著 **加快任务完成**、引导更精准的编辑，且被参与者主观偏好。  
  - **生成概率高亮** 并未提升效率或质量。  
  - 设计空间调查显示，**细粒度、信息丰富、可解释且不过载** 的高亮最受欢迎。  
- **实际建议**：代码补全系统应基于 **编辑行为预测** 而非 **模型生成概率** 来展示不确定性。

#### 共同点与差异

| 维度 | Anchorage | AI Chat Assistants | Trust Explanations | Uncertainty Highlighting |
|------|-----------|--------------------|-------------------|--------------------------|
| 目标 | **满意度** 与 **异常操作** 可视化 | **对话** 情感调节 | **解释** 可信度边界 | **代码** 编写过程中的不确定性 |
| 核心技术 | **结构化事件** + 多模态可视化 | **LLM 实时建议** | **合同式声明**（概念框架） | **不确定性高亮**（两种度量） |
| 评估方式 | 案例 + 用户研究 | 大规模实验（对照） | 论述性（概念） | 实验（30 人）+ 设计空间访谈 |
| 可迁移性 | 适用于 **未标注视频** | 适用于 **各类争议对话** | 适用于 **所有解释系统** | 适用于 **任意代码补全工具** |

这些工作共同展示了 **“可视化+交互”** 是提升 **AI 生成内容**（视频、对话、代码）可信度和可用性的关键路径。

---

## 四、面向专业科学任务的交互系统

### 7. Lessons from the Development of an Anomaly Detection Interface on the Mars Perseverance Rover using the ISHMAP Framework

- **领域**：火星探测（NASA **PIXL** 光谱仪）——寻找潜在的 **光谱异常**。  
- **创新点**  
  - 提出 **ISHMAP（Iterative Semantic Heuristic Modeling of Anomalous Phenomena）** 框架：在 **参与式设计**（participatory design）中迭代构造 **可解释的异常检测模型**。  
  - 通过 **18 个月** 的现场共创、**一年** 的现场部署，验证模型在 **高精度** 与 **透明解释** 之间的平衡。  
- **成果**：提供了 **跨学科合作**（AI + HCI + 行星科学）的完整案例，展示了 **可解释性** 对科学探索的重要性。

### 8. Augmenting Pathologists with NaviPath: Design and Evaluation of a Human‑AI Collaborative Navigation System

- **任务**：帮助病理学家在 **高分辨率肿瘤组织切片** 中快速定位感兴趣的病理模式。  
- **系统设计**  
  - 基于 **形式化的导航策略**（从 6 位病理学家访谈中抽取），构建 **AI‑辅助导航** 功能（如候选区域提示、路径推荐）。  
  - 采用 **交互式可视化** 与 **即时反馈**，让医师保持对 AI 建议的控制。  
- **评估**：对 15 位病理学专家进行实验，结果表明：  
  - **单位时间内检测的病理模式数** 增加 **2 倍以上**；  
  - **精度/召回** 均高于仅人工或仅 AI 的基线；  
  - 交互过程更 **一致**，整体检查质量提升。  
- **意义**：展示了 **AI 与专家经验的协同** 能有效突破 **手工浏览** 的瓶颈。

### 9. The Programmer's Assistant: Conversational Interaction with a Large Language Model for Software Development

- **背景**：现有 LLM 编程助手（如 Copilot）通常 **单轮调用**，缺乏对话历史与代码上下文的深度利用。  
- **系统原型**：**Programmer's Assistant**，提供 **多轮对话**，每轮都能 **感知前文交互** 与 **当前代码环境**。  
- **用户研究**：42 位不同经验层次的程序员参与。主要发现：  
  - 系统支持 **延伸的多轮讨论**，超出单纯代码生成的功能（如概念解释、调试思路）。  
  - 参与者对 **对话式编程** 的初始怀疑被 **答复质量** 与 **提升生产力的感受** 所消除。  
- **价值**：验证了 **“会话式”** 与 **“代码中心”** 两种交互范式的差异，凸显 **LLM 作为共创伙伴** 的潜力。

### 10. ScatterShot: Interactive In‑context Example Curation for Text Transformation

- **核心挑战**：使用 **few‑shot**（上下文学习）时，用户往往只挑选 **显而易见** 的示例，导致模型在未知模式上表现不佳。  
- **系统功能**  
  - 将未标记数据 **切片** 成不同的 **任务模式**；  
  - **主动学习** 采样未被充分覆盖的切片，提供 **信息量大的输入** 给用户标注；  
  - 利用当前示例集和 LLM **辅助标注**，提升标注效率。  
- **实验**：两种文本扰动任务的 **仿真** 表明，ScatterShot 采样比随机采样提升 **4–5%** 的函数准确率且方差更小；用户研究显示，使用者能够 **更全面覆盖输入空间**，并以更少的努力获得更好的 **in‑context 学习** 效果。  
- **
