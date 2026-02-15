# 2026-02-12 · cs.HC · Part 1/1

> 论文数：16 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑12 人机交互（cs.HC）每日研究动态报告  

**全文中文撰写，依据摘要原文，所有专有名词、模型、数据集、方法均保留英文原词。**  
报告结构如下：

1. **本日热点研究方向概览**  
2. **主题聚类与代表性工作**  
   - 2.1 AI‑驱动的说服与信任交互  
   - 2.2 可解释性与可理解性支撑的交互界面  
   - 2.3 扩展现实（XR）中的情感与多模态交互  
   - 2.4 嵌入式/体感交互与新输入技术  
   - 2.5 价值导向的技术创新与社会传播研究  
3. **创新方法与技术亮点**  
4. **值得关注的趋势与后续研究建议**  
5. **单篇论文核心贡献速览（便于快速检索）**  

---

## 1. 本日热点研究方向概览  

| 方向 | 核心议题 | 主要涉及论文（编号） |
|------|----------|---------------------|
| **AI‑驱动的人机说服、信任与过度依赖** | 生成式社交体（GSAs）如何影响态度、医学/教育场景的可信度、用户对LLM的依赖行为 | 1、4、5 |
| **可解释性与交互设计** | 解释型智能家居、Level‑3 自动驾驶的接管交互、决策支持系统、对齐界面的系统化建模 | 3、8、9、10 |
| **情感/情绪与XR** | 生物数据驱动的情感XR、XR 多对象选择的眼/手/语音交互模式 | 7、15 |
| **嵌入式/体感输入创新** | 低维动力学建模全身运动、键盘式触屏输入、蓝领工作场景的具身AI  | 2、13、16 |
| **社会媒体与价值评估** | Near‑Death Experience（NDE）在 TikTok 上的精神表达、选举相关有害内容的 LLM 标注、模拟社交平台进行实验 | 6、12、14 |

以上五大方向相互交叉：例如 **AI‑驱动的说服** 与 **可解释性** 在教育、医疗、自动驾驶等高风险场景共同出现；**情感 XR** 与 **多模态输入** 在 XR 交互的效率和用户体验上形成呼应；**价值导向创新** 与 **社会媒体实验平台** 为人机系统的伦理评估提供数据基础。

---

## 2. 主题聚类与代表性工作  

### 2.1 AI‑驱动的说服与信任交互  

| 编号 | 题目 | 研究核心 | 关键贡献 |
|------|------|----------|----------|
| **1** | *Understanding Persuasive Interactions between Generative Social Agents and Humans: The Knowledge‑based Persuasion Model (KPM)* | 提出 **KPM**，阐释生成式社交体（GSAs）在知识层面（自我、用户、情境）如何驱动说服行为，从而影响人类态度与行为。 | - 系统性理论框架，兼顾伦理与社会规范；<br>- 明确“动机而非操控”目标，为教育/医疗等应用提供设计指引。 |
| **4** | *Implications of AI Involvement for Trust in Expert Advisory Workflows Under Epistemic Dependence* | 在专家工作流中引入 AI，探讨用户对 **专家**、**AI** 与 **人‑AI 组合** 的信任差异。 | - 通过 77 人的课程规划任务实验发现，AI 使用方式会显著影响用户对专家专业性的感知；<br>- 为混合团队的界面与流程设计提供实证依据。 |
| **5** | *Behavioral Indicators of Overreliance During Interaction with Conversational Language Models* | 检测用户在与 LLM 交互时的 **过度依赖** 行为模式。 | - 收集 77 名参与者的交互日志，注入可信但错误信息；<br>- 使用语义聚类划分五类行为模式，揭示高过度依赖用户的“复制‑粘贴”“跳过理解”等特征；<br>- 为 LLM UI 设计提供降低误信风险的建议。 |

**共性**：三篇均聚焦 **人对 AI 的心理/行为反应**，但研究视角不同——①理论建模（KPM），②实验验证信任转移（第4），③行为日志分析（第5）。它们共同指出 **透明度、交互方式和责任感** 是防止“操控”或“盲目信任”的关键要素。

**差异亮点**：  
- 第1篇侧重 **知识结构**（self / user / context）作为说服的驱动因子；  
- 第4篇聚焦 **任务结果 vs 过程感知**，揭示专家使用 AI 的方式对信任的二次塑造；  
- 第5篇提供 **可观测的行为指示器**（copy‑paste、频繁引用等），为实时监测过度依赖提供技术路径。

---

### 2.2 可解释性与可理解性支撑的交互界面  

| 编号 | 题目 | 研究场景 | 创新点 |
|------|------|----------|--------|
| **3** | *An Educational Human Machine Interface Providing Request‑to‑Intervene Trigger and Reason Explanation for Enhancing the Driver's Comprehension of ADS's System Limitations* | Level‑3 自动驾驶系统的 **请求接管（RtI）** 场景。 | - 声音驱动的教育 HMI，提供 **触发线索 + 原因解释**；<br>- 实验显示可显著提升驾驶员对系统局限的理解，降低接管冲突。 |
| **8** | *Building Intelligent User Interfaces for Human‑AI Alignment* | 人机对齐中的 **用户界面** 作用。 | - 建立 **参考模型（reference model）** 与 **系统化分类法**，明确 UI 在对齐流程中的切入点；<br>- 通过两个案例和六种 UI 原型的初步实验，证明 UI 能显著影响对齐效果。 |
| **9** | *V‑SHiNE: A Virtual Smart Home Framework for Explainability Evaluation* | 智能家居决策的 **解释评估**。 | - 浏览器端 **模拟平台**（V‑SHiNE），可配置环境、行为与解释引擎；<br>- 支持大规模、可重复的解释质量实验（159 人参与）; |
| **10** | *Decision Support System for Technology Opportunity Discovery: An Application of the Schwartz Theory of Basic Values* | 技术机会发现的 **价值导向决策**。 | - 将 **TRL** 与 **Schwartz 基本价值理论** 结合，提供价值视角的技术评估框架；<br>- 工作坊实验揭示 **价值宽度** 与技术成功的关联。 |

**共性**：都在 **提升用户对系统内部逻辑的可理解性**，并通过 **实验验证** 其对行为或决策的正向影响。  

**差异亮点**：  
- 第3篇聚焦 **实时安全**（自动驾驶），通过**语音解释**增强危机感知；  
- 第8篇从 **宏观对齐层面** 抽象出 UI 的 **功能模块**，提供可复用的设计指南；  
- 第9篇提供 **仿真平台**，把解释质量的评测标准化；  
- 第10篇则把 **价值心理学** 融入技术评估，开启了“价值‑技术匹配”的新视野。

---

### 2.3 扩展现实（XR）中的情感与多模态交互  

| 编号 | 题目 | 关注点 | 方法/评测 |
|------|------|--------|-----------|
| **7** | *Mapping the Landscape of Affective Extended Reality: A Scoping Review of Biodata‑Driven Systems for Understanding and Sharing Emotions* | 对 **情感 XR** 生态进行系统性梳理（生物数据、情感识别、情感共享）。 | - 综述 82 篇文献，构建技术、交互与评估三维映射；<br>- 指出情感共享的 **未充分利用** 手段与未来研究空白。 |
| **15** | *Eyes on Many: Evaluating Gaze, Hand, and Voice for Multi‑Object Selection in Extended Reality* | XR 中 **多对象选择** 的 **眼、手、语音** 三种输入方式。 | - 4 种模式切换 + 3 种子选择技术的组合实验；<br>- 发现 **DoublePinch + Gaze+Pinch** 效率最高，Voice 在模式切换上有优势但在子选择时因口令冗余被低估。 |

**共性**：两篇都在探索 **XR 环境下的多模态交互**，且均以 **用户实验** 为核心评估手段。  

**差异亮点**：  
- 第7篇为 **宏观地图**，揭示了 **情感生物反馈**（心率、皮肤电等）在 XR 中的多样化应用，强调设计维度的系统划分；  
- 第15篇提供 **细粒度的输入组合性能数据**，对实际交互界面设计提供了可操作的“最佳实践”。

---

### 2.4 嵌入式/体感输入创新  

| 编号 | 题目 | 研究对象 | 创新技术 |
|------|------|----------|----------|
| **2** | *Data‑driven modelling of low‑dimensional dynamical structures underlying complex full‑body human movement* | 棒球投球的全身运动 | - 使用 **Neural Ordinary Differential Equations (NODEs)** 捕获低维潜在动力学；<br>- 验证了 **仅用前 8% 时间序列** 可预测后半段动作（R²>0.45）。 |
| **13** | *Embodied AI Agents for Team Collaboration in Co‑located Blue‑Collar Work* | 蓝领现场协作（工业、维修） | - 提出 **具身 AI** 作为团队成员的概念性框架；<br>- 探索 **情境感知、经验层次共享** 的设计问题。 |
| **16** | *KeySense: LLM‑Powered Hands‑Down, Ten‑Finger Typing on Commodity Touchscreens* | 触屏上 **全键盘输入** | - 通过 **认知‑运动计时模式** 区分意图敲击与休息噪声；<br>- 使用 **微调 LLM 解码器** 将噪声序列恢复为正确单词；<br>- 实验显示工作负荷大幅下降（NASA‑TLX 1.5 vs 4.0）且速度提升。 |

**共性**：均围绕 **“从运动学/认知角度捕获高维人类动作”**，并借助 **深度学习或大模型** 实现 **低维表示或噪声恢复**，为更自然的人机协同奠定基础。  

**差异亮点**：  
- 第2篇聚焦 **运动科学**（运动动力学）并验证在 **复杂非循环运动** 中的可预测性；  
- 第13篇则从 **社会‑技术** 角度提出具身 AI 在 **蓝领协作** 中的潜在角色，更多是概念性探索；  
- 第16篇直接面向 **日常交互**（触屏打字），创新点在于 **LLM 作为后处理解码器**，突破传统统计语言模型的准确率限制。

---

### 2.5 价值导向的技术创新与社会传播研究  

| 编号 | 题目 | 研究对象 | 关键发现 |
|------|------|----------|----------|
| **6** | *"I Was Told to Come Back and Share This": Social Media‑Based Near‑Death Experience Disclosures as Expressions of Spiritual Beliefs* | TikTok 上的 **NDE** 视频 | - 200 条视频显示 **精神/宗教主题** 主导叙事；<br>- 该类视频获得更高互动、促进深层信仰讨论；<br>- 对设计支持 **特殊兴趣社区** 的平台提出启示。 |
| **12** | *Wisdom of the LLM Crowd: A Large Scale Benchmark of Multi‑Label U.S. Election‑Related Harmful Social Media Content* | 2024 年美国大选期间的 **X（Twitter）** 帖子 | - 构建 **USE24‑XD**（≈100k）多标签数据集；<br>- 使用 **6 个 LLM** 自动标注并通过 **wisdom‑of‑the‑crowd** 聚合，得到与人工相当的标注质量（Recall ≤0.90）；<br>- 人类标注者的政治立场显著影响标签分配。 |
| **14** | *VIRENA: Virtual Arena for Research, Education, and Democratic Innovation* | 虚拟社交媒体实验平台 | - 提供 **无代码** 可视化界面，支持多人同步在 Instagram、Facebook、Reddit、WhatsApp 等模拟环境中实验；<br>- 引入 **LLM‑驱动 AI 代理** 与真实用户交互，支持内容审查、舆论干预等研究；<br>- 开放源码、可自行部署，已在苏黎世大学投入使用。 |

**共性**：三篇都聚焦 **社会层面的价值、信念与信息传播**，且均提供 **数据或平台**，为后续 **价值‑技术评估** 与 **政策实验** 提供基础设施。  

**差异亮点**：  
- 第6篇是 **内容分析**，揭示精神叙事在社交媒体中的传播特性；  
- 第12篇则是 **大规模标注与数据集构建**，展示 LLM 在高效标签任务中的协同潜力；  
- 第14篇提供 **实验平台**，将社交媒体的封闭性问题转化为可控的研究环境，并加入 **可配置 AI 角色**。

---

## 3. 创新方法与技术亮点  

| 编号 | 方法/技术 | 亮点解释 |
|------|-----------|----------|
| **1** | **Knowledge‑based Persuasion Model (KPM)** | 首次将 **自我/用户/情境知识** 体系化为说服行为的因子，兼顾伦理目标。 |
| **2** | **Neural Ordinary Differential Equations (NODEs)** | 将 **连续时间动力学** 融入全身运动建模，实现对非循环、复杂动作的低维预测。 |
| **5** | **行为日志语义聚类** | 通过 **语义编码 + 聚类** 自动挖掘用户在 LLM 交互中的过度依赖模式，提供可量化的行为指标。 |
| **8** | **Reference Model for Human‑AI Alignment UI** | 建立 **系统化分类框架**，明确 UI 在对齐流程的输入、反馈、调参等节点的角色，填补了 UI 在对齐研究中的空白。 |
| **9** | **V‑SHiNE 解释评估框架** | 可 **模块化配置** 环境、行为与解释引擎，支持 **大规模、可重复** 的解释质量实验。 |
| **10** | **价值‑技术决策支持框架**（TRL + Schwartz 基本价值） | 将 **心理价值结构** 引入技术可行性评估，提供“价值宽度”与市场成功的关联度量。 |
| **12** | **LLM‑crowd Wisdom Annotation** | 多模型协同标注、内部一致性验证，使 **高质量、多标签** 社交媒体内容标注成本大幅下降。 |
| **15** | **多模态输入组合实验** | 系统化比较 **眼/手/语音** 在 **模式切换** 与 **子选择** 两个层面的交互效率，得到实证的设计推荐。 |
| **16** | **LLM‑Powered 错误恢复解码** | 通过 **认知‑运动时序特征** 分离噪声，利用 **微调 LLM** 完成文字纠正，实现 **“无硬件” 十指打字**。 |

---

## 4. 值得关注的趋势与后续研究建议  

1. **从“可信度”到“可解释
