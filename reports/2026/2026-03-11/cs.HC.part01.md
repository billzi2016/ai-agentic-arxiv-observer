# 2026-03-11 · cs.HC · Part 1/1

> 论文数：20 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑03‑11 cs.HC 当日研究动态报告  

**报告结构**  
1. 本日热点方向概览  
2. 代表性工作（按主题划分）——核心贡献、方法要点、实验对象与应用场景  
3. 新颖方法与技术亮点  
4. 未来值得关注的趋势与研究方向  

---

## 1. 本日热点方向概览  

| 方向 | 涉及论文（编号） | 关键关键词 |
|------|-------------------|------------|
| **自然语言交互与大规模知识检索** | ①、⑥、⑫、⑭ | function‑calling LLM、word‑scale graphics、cross‑reality cursor、Reading Activity Traces |
| **人机协同、信任与决策机制** | ④、⑩、⑬、⑯、⑧、⑭、⑲、⑳ | Reactive Writing、efficacy belief、delegation cues、AI‑under‑reliance plateau、platform‑agnostic DHM、Ghost Framing Theory |
| **可穿戴/多模态感知系统** | ③、⑧、⑫ | 鼻桥语音/振动融合、OpenBCI Galea、World Mouse |
| **场景化交互设计（实体介入）** | ⑤、⑦、⑫ | 动画手机、终端‑centric 交互、跨现实光标 |
| **教育与评估中的 AI 辅助** | ④、⑪、⑤、⑲ | AI‑co‑writing、rubric generation、group facilitation、bias‑nudged 对话 |
| **健康/临床情境中的 AI 与认知分析** | ②、⑯、⑰ | Situational Awareness、LLM‑assisted SNAP 判定、线上健康社群支持组 |
| **组织/创业语境中的 AI 影响** | ⑳ | Ghost Framing Theory、创业合法化 |

从整体上看，**自然语言驱动的检索/交互**、**人机协同中的透明度与信任**、以及**可穿戴/多模态传感**是本日最为密集的研究热点。几乎所有工作都围绕 **“让 AI 更易被普通人直接使用、并且在使用过程中保持可解释、可控”** 这一核心诉求展开。

---

## 2. 代表性工作（按主题划分）

### 2.1 自然语言交互与大规模知识检索  

| 编号 | 论文标题 | 核心贡献 | 方法/技术要点 | 实验对象/评估 |
|------|----------|----------|----------------|----------------|
| ① | Conversational AI‑Enhanced Exploration System to Query Large‑Scale Digitised Collections of Natural History Museums | 首次将 **function‑calling 大语言模型** 用于 **近 170 万标本记录** 的实时自然语言查询；提供交互式地图 + 对话式检索两大前端。 | - 人本中心设计流程  <br> - 基于 LLM 的函数调用（function‑calling）动态调用外部 API，检索结构化标本信息。 <br> - 前端实现地图可视化与对话窗口联动。 | 在澳大利亚博物馆的真实标本数据库上进行功能验证，用户体验实验表明对话查询显著降低了对专业 schema 的学习成本。 |
| ⑥ | Graphing Inline: Understanding Word‑scale Graphics Use in Scientific Papers | 首次系统性量化 **word‑scale graphics**（文字大小的图形/图标）在 126 797 篇学术论文中的出现频率与功能。 | - 构建 909 张 word‑scale graphics 的语料库。 <br> - 提出 **位置‑功能‑表现** 三维框架（where、why、how）。 <br> - 统计分析显示图标占比最高，且常用于 **数据标注**。 | 通过大规模文献抓取与手工标注，提供可复现的数据集；提出的框架可用于后续编辑工具的自动化建议。 |
| ⑫ | World Mouse: Exploring Interactions with a Cross‑Reality Cursor | 在 **XR** 环境中引入 **“World Mouse”**——把熟悉的 2D 桌面鼠标映射到 3D 实体/虚拟空间，实现精准交互。 | - **within‑object interaction**：利用表面法线计算光标落点。 <br> - **between‑object navigation**：基于插值在空白空间平滑移动。 <br> - 依赖 **语义分割 + 网格重建** 将真实物体转化为交互表面。 | 在原型系统中完成对象操作、屏幕‑→‑世界转换等任务，用户评估显示比传统 gaze‑based 交互更精确、学习成本更低。 |
| ⑭ | Chasing RATs: Tracing Reading for and as Creative Activity | 提出 **Reading Activity Traces (RATs)** 作为一种 **把阅读过程本身视为创作** 的可视化、可追溯的艺术与研究资产。 | - 将阅读、导航、关联、反思的轨迹保存为可检查的“轨迹对象”。 <br> - 实现 **WikiRAT**：在 Wikipedia 上记录用户的浏览与编辑路径。 | 通过案例演示，展示 RATs 能帮助 **读者建模、集体意义建构**、以及评估自动化摘要/推荐系统削弱的人类解释性。 |

**共性与差异**  
- **共性**：均利用自然语言或用户行为的**结构化抽象**（函数调用、图形框架、光标映射、阅读轨迹）来降低用户的专业门槛，实现“**自然交互**”。  
- **差异**：① 侧重**大规模真实数据库**的查询，技术核心是 LLM‑function‑calling；⑥ 与 ⑭ 更偏向**信息呈现与元认知**；⑫ 则在 **交互硬件层面**（空间映射）提供新型输入模式。

### 2.2 人机协同、信任与决策机制  

| 编号 | 论文标题 | 核心贡献 | 方法/技术要点 | 实验对象/评估 |
|------|----------|----------|----------------|----------------|
| ④ | Reactive Writers: How Co‑Writing with AI Changes How We Engage with Ideas | 揭示 **AI 共同写作** 过程中出现的 **“Reactive Writing”**——写作者在阅读 AI 建议后先进行评估再决定是否采纳，导致传统的“先构思后生成”流程被打断。 | - 1 291 次 AI‑co‑writing session 的量化追踪。 <br> - 访谈 + 定量日志分析。 <br> - 定义 **engagement‑first**（评价导向）的写作模型。 | 19 名参与者的混合方法研究表明，大多数写作者并未察觉 AI 对观点的潜移默化影响，却显著偏向接受 AI 种子想法。 |
| ⑩ | Believing vs. Achieving – The Disconnect between Efficacy Beliefs and Collaborative Outcomes | 首次把 **一般效能信念 (efficacy belief)** 与 **AI‑human 协作绩效** 区分开来，发现人们的 **“AI optimism”**（高估 AI 能力）会在缺乏具体绩效信息时持续存在。 | - 240 人的委托决策实验。 <br> - 操纵 **AI 绩效信息、数据质量信息** 的可得性。 <br> - 统计分析效能信念对**委托行为**的影响。 | 实验结果显示：只有显式的 AI 性能信息能削弱偏见，其他信息反而放大效能信念对委托的影响。 |
| ⑬ | Task‑Aware Delegation Cues for LLM Agents | 在 **LLM‑agent** 与用户的协作中引入 **任务感知的能力/风险提示**，实现 **可审计、可协商的委托**。 | - 通过 **Chatbot Arena** 的对比实验生成 **Capability Profiles**（任务‑条件化胜率图） 与 **Coordination‑Risk Cues**（任务‑条件化争议率）。 <br> - 将这些信号嵌入在线委托协议，实现 **主‑审计者路由** 与 **透明理由披露**。 | 交叉验证显示，加入任务标签后模型对赢家预测与难度估计的误差显著下降，验证了“任务标签”在实际交互中的有效性。 |
| ⑯ | LLMs in social services: How does chatbot accuracy affect human accuracy? | 量化 **LLM‑chatbot** 对 **社会服务工作人员**（SNAP 案例管理）决策准确性的正负双向影响，提出 **“AI under‑reliance plateau”**——当 Chatbot 质量极高时，人类仍出现不完全依赖的瓶颈。 | - 构建 770 题多选基准，专家标注正确答案。 <br> - 随机化实验：控制组（无建议） vs. 不同 **Chatbot 准确率**（53%‑100%）的处理组。 <br> - 统计比较准确率提升与误导效应。 | 当 Chatbot 准确率 96‑100% 时，案员整体准确率提升 27%p；但在误导性建议下，尤其是容易题目，案员准确率下降约 66%。表现出 **“AI under‑reliance plateau”**：质量继续提升后提升幅度趋于饱和。 |
| ⑭ (再提) | Reading Activity Traces  | 提供 **RATs** 作为创意过程的可审计产出，间接对 **AI‑augmented 阅读/摘要** 的透明度提出需求。 | 同上 | 同上 |
| ⑲ | “I followed what felt right…” | 探讨 **AI‑mediated 对话** 中的 **偏见 Nudges** 对用户识别 ableist 微侵害的影响，检验不同 **引导策略**（Bias‑Directed、Neutral‑Directed、Self‑Directed、Reading）对认知转变的效果。 | - 4 条件实验，160 人参与。 <br> - 前后测量对偏见情境的标准度与情感冲击评分。 <br> - 定性访谈分析 **接受/拒绝** AI nudges 的动因。 | 结果显示：对话式条件整体优于纯阅读；**Bias‑Directed** 能提高辨别能力但伴随负面情绪提升；**Neutral‑Directed** 与 **Self‑Directed** 更平衡。 |
| ⑳ | Ghost Framing Theory | 从 **创业合法化** 的视角提出 **Ghost Framing Theory (GFT)**，阐释 **生成式 AI** 在创始人‑投资者间的 **共同框架建构** 与 **认知共振** 机制。 | - 归纳 **AI 生成的五大修辞性能力**（generativeness、combinatorics、tone repertoire、velocity/energy、shared substratum）。 <br> - 建立 **ghost pitching → ghost screening → ghost relationship‑building** 循环模型。 | 通过案例分析与理论推演，为 **AI‑augmented 创业叙事** 提供概念框架，打开研究 “AI 在组织合法性构建中的隐形角色” 的新视角。 |

**共性**  
- 均关注 **AI 对人的认知、决策、行为产生的微妙影响**。  
- 通过 **实验（实验室、线上、真实任务） + 定量模型** 来捕捉 **信任/依赖/偏见** 这种“隐形”的人机交互变量。  

**差异**  
- ④ 着眼 **写作过程** 中的**评估‑采纳**循环；  
- ⑩、⑬、⑯ 聚焦 **任务层面的委托与绩效评估**；  
- ⑲ 则专注 **价值观/偏见教育** 的对话干预；  
- ⑳ 从 **组织/创业语境** 将 AI 的修辞能力视为 “鬼影” 影响，拓展了人‑AI 交互的社会层面。

### 2.3 可穿戴 / 多模态感知系统  

| 编号 | 论文标题 | 核心贡献 | 方法/技术要点 | 实验对象/评估 |
|------|----------|----------|----------------|----------------|
| ③ | NasoVoce: A Nose‑Mounted Low‑Audibility Speech Interface for Always‑Available Speech Interaction | 首次在 **鼻梁** 位置集成 **麦克风 + 振动传感器**，实现对 **低音量（低声、耳语）** 语音的高质量捕获，兼顾噪声鲁棒性。 | - 传感器布局在智能眼镜鼻桥处。 <br> - **融合算法**：利用麦克风提供的高保真音频与振动传感器的抗噪声特性。 <br> - 与 **Whisper Large‑v2** 语音模型配合
