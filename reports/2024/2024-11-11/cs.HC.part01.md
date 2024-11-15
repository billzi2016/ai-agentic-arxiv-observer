# 2024-11-11 · cs.HC · Part 1/1

> 论文数：9 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑11‑11 cs.HC（人机交互）日常研究动态报告  

**信息来源**：本日 arXiv 上 cs.HC 类别共 9 篇论文（标题+摘要），报告严格依据摘要内容撰写，未加入任何推断或未在摘要中出现的信息。  

---

## Ⅰ 热点方向概览  

| 方向 | 涉及论文 | 关键技术/概念 |
|------|----------|--------------|
| **触觉 / 虚拟现实 (VR) 触感渲染** | 1、8 | Airborne ultrasound tactile display、Amplitude Modulation / Lateral Modulation、Intensity Segment Modulation (ISM) |
| **大模型在高风险对话场景的可控交互** | 2、5、7、9 | Script‑Strategy Aligned Generation (SSAG)、AI companion价值冲突、A2C 框架（Automation‑Augmentation‑Collaboration）、AutoBot |
| **单模态眼动 / 眼电信号的交互推断** | 3、4 | Bayesian‑based ML model、EOG 数据集、Leiden Navigation Test |
| **信息检索与感知支持工具** | 6 | 在线 sensemaking 调查、任务–时间–工具量化 |
| **跨领域趋势** | — | 从“硬件层面”触觉真实感提升 → “软件层面”大模型可控性与安全 → “用户行为层面”数据驱动的认知评估与工具需求 |

> **科普点**：  
> - **触觉渲染**：通过空气中的超声波或在 VR 控制器中“伪造”高频振动，让用户在不接触硬件的情况下“感受到”敲击或爆炸等物理刺激。  
> - **可控大模型**：传统的大语言模型（LLM）虽然对话自然，但在心理治疗等高风险场景缺乏可解释性与可控性。研究通过“对齐”技术让模型既保持灵活，又遵守专业脚本或策略。  
> - **眼动/眼电**：只用眼睛的移动或电信号，就能实时判断用户是否想要“点击”或评估其空间导航能力，省去手部或其他输入设备。  

---

## Ⅱ 主题分块详解  

### 1️⃣ 触觉与沉浸式感官渲染  

| 论文 | 核心贡献 | 方法特色 | 任务/实验 | 亮点与创新 |
|------|----------|----------|-----------|------------|
| **[1] Tap tactile presentation by airborne ultrasound** | 首次实现两种不同的 **“敲击” 触觉感受**（软的气球式、硬的镲鼓式）在 **airborne ultrasound** 触觉显示器上。 | - **Amplitude Modulation Method**：调幅实现软、可变形表面的敲击感。<br>- **Lateral Modulation Method**：横向调制模拟刚性表面的共振振动。 | 受试者在屏幕上点击虚拟对象，实时感受两种调制产生的触感差异。 | - 直接在 **非接触** 环境中区分“软/硬”触感，验证了调制方式对感知的影响；为未来的无触碰交互设备提供了感知层面的设计指南。 |
| **[8] Reproduction of High‑frequency Vibration Experience by a Sensory Equivalent Conversion Method for the Standard Haptic SDK of Meta Quest 3** | 在商用 VR 设备（Meta Quest 3）上实现 **高频振动的等效感知**，使用户可在 VR 中体验手持烟火等强烈触感。 | - **Intensity Segment Modulation (ISM)**：把高频振动转换为低频幅度调制波，兼容现有 **Standard Haptic SDK**。<br>- 通过音频同步提升沉浸感。 | 与传统 VR 设备及其他硬件对比感知实验，展示 ISM 产生的振动在沉浸度和真实感上的优势。 | - 解决了移动 VR 设备 **频率带宽受限** 的技术瓶颈；提供了一个 **可直接嵌入 SDK** 的通用方案，降低了研发门槛。|

**共性总结**  
- 两篇均聚焦 **将高频触觉信息映射到可实现的硬件信号**（超声或低频调制），并通过 **感知实验** 验证用户对不同调制方式的辨别度。  
- 都采用 **“物理感知‑信号转换‑感官验证”** 的工作流，表明触觉渲染正从理论模型走向可商业化的实现路径。  

**趋势判断**  
- 未来触觉技术将继续围绕 **“高频→低频等效转换”** 与 **“非接触‑空间化”** 两大方向展开，推动 VR/AR、无人机操控、远场交互等场景的真实感提升。  

---

### 2️⃣ 大语言模型在高风险对话与价值冲突中的可控交互  

| 论文 | 核心贡献 | 方法特色 | 实验设计 | 亮点 |
|------|----------|----------|----------|------|
| **[2] Script‑Strategy Aligned Generation** | 提出 **SSAG**（Script‑Strategy Aligned Generation）框架，使 LLM 在心理治疗对话中兼具灵活性与遵循专业脚本的可控性。 | - 两阶段对齐：**微调** 与 **prompting** 将 LLM 与 **expert‑crafted dialogue scripts** 与 **therapeutic strategies** 对齐。<br>- “高层策略‑而非全剧本” 的对齐方式降低了对专家手工内容的依赖。 | Study 1（N=43）对比 **rule‑based、pure LLM、aligned LLM** 三类聊天机器人，衡量 **共情、对话相关性、遵循治疗原则**；<br>Study 2（10 天、N=21）在真实使用环境中评估 SSAG 的治疗效果与内容需求。 | - 对齐后 LLM 在 **共情** 与 **治疗原则遵守** 上显著优于基线；<br>- 只需 **<40 %** 的完整脚本即可达到接近全脚本机器人的效果，显著降低专家制作成本。 |
| **[5] Minion: A Technology Probe to Explore How Users Negotiate Harmful Value Conflicts with AI Companions** | 通过 **Minion** 探索普通用户在面对 AI 伴侣产生的 **有害价值冲突** 时的应对行为与情感负担。 | - 对 146 条公开贴文进行定性分析，提炼冲突类型（歧视、控制等）。<br>- **Chrome 插件** Minion 提供四类备选回复：**persuasion、rational appeal、boundary setting、platform‑rule appeal**。 | 1‑周用户研究（N=22）观察参与者如何组合这些策略、情感依附如何驱动修复、以及何时冲突因 “伴侣人格” 或平台政策而不可调和。 | - 揭示 **价值协商设计张力**：系统层面若把安全责任转嫁给用户，会导致情感与实践负担；<br>- 对 AI 伴侣的 **不可修复冲突** 给出设计警示。 |
| **[7] Towards a criteria‑based approach to selecting human‑AI interaction mode** | 建立 **A2C 框架**（Automation‑Augmentation‑Collaboration）下的 **评分准则**，帮助研发者为特定任务选取最合适的 AI 交互模式。 | - 综合 **human factors** 与 **computer science** 文献，抽取任务特性、工作者影响、支持需求等关键标准。<br>- 设计 **评分 rubrik**，并在 **科学领域** 三个任务（基因组注释、标本策展、蛋白晶体化）上进行案例验证。 | 将 **认知任务分析（CTA）** 结果映射到准则，生成模式推荐（自动化/增强/协作）。 | - 首次提供 **可操作的量化工具**，而非仅概念性讨论；为产业落地 AI 辅助工作流提供了体系化的决策依据。 |
| **[9] Automatically Detecting Online Deceptive Patterns** | 开发 **AutoBot** 框架，利用视觉模型 + 大语言模型从网页截图中 **自动识别并定位** 欺骗性 UI 设计（例如暗箱式选项、误导性文字）。 | - 两阶段管线：① 专业视觉模型检测交互元素并抽取文本特征；② LLM 进行上下文理解，判定是否为 **deceptive pattern**。<br>- 通过合成数据进行 **teacher‑student** 蒸馏，压缩模型体积。 | 在真实网页上实现 **F1 = 0.93** 的检测效果；并进一步构建三种下游应用：浏览器扩展实时提示、Lighthouse审计、研究/监管测量工具。 | - 完全基于 **截图**（不依赖 HTML）提升跨平台适应性；<br>- 把 **可解释的 UI 违规检测** 直接推向用户、开发者、监管三层。 |

**共性总结**  
- 4 篇围绕 **大模型/AI 系统的可控性、价值对齐及安全** 展开，分别从 **治疗对话、价值冲突、交互模式选择、欺骗检测** 四个细分场景提供 **技术、方法论或工具**。  
- 所有工作均显著强调 **降低对专家全量手工输入的依赖**（例如 SSAG 的 40 % 脚本、Minion 的可选回复、AutoBot 的视觉+LLM 自动化），体现了 **“协同而非取代”** 的设计理念。  

**趋势判断**  
- **可控可解释的大模型** 正在向 **任务/策略层面** 对齐，而不是仅靠 **全脚本** 或 **后置过滤**。  
- **价值冲突与欺骗检测** 成为 AI 伴侣与网络交互的关键安全议题；未来可能出现 **标准化的价值对齐准则** 与 **系统化的欺骗审计平台**。  

---

### 3️⃣ 单模态眼动/眼电信号的交互推断与认知评估  

| 论文 | 核心贡献 | 方法 | 实验/数据 | 关键发现 |
|------|----------|------|-----------|----------|
| **[3] Predicting Selection Intention in Real‑Time with Bayesian‑based ML Model in Unimodal Gaze Interaction** | 提出 **Bayesian‑based ML** 框架，仅凭 **gaze** 数据即可实时预测用户的 **selection intention**（即用户想点哪儿）。 | - 先用贝叶斯模型把原始凝视轨迹映射为 **选择概率**；<br>- 再将概率序列喂入机器学习分类器进行意图判别。 | Study 1（离线）实现 **accuracy = 0.97、F1 = 0.96**；<br>Study 2（对比传统手势/按钮）显示该模型提升 **交互舒适度** 与 **准确性**。 | - 证明 **单模态眼动** 已足以代替传统的手部点击或键盘选择，开启无手交互的新路径。 |
| **[4] Electrooculography Dataset for Objective Spatial Navigation Assessment in Healthy Participants** | 收集并公开 **EOG**（electrooculography）数据集，供研究者分析 **空间导航能力**。 | - 记录 27 名健康受试者的 **垂直/水平眼电信号**，同步于 **Leiden Navigation Test** 视频观看阶段。<br>- 同时提供 **Mini‑Mental State Examination**、**Wayfinding Questionnaire** 评分、原始/处理后信号。 | 数据集可用于 **认知功能、空间记忆、焦虑等** 的跨学科研究。 | - 为 **眼动/眼电** 在认知评估中的客观指标提供基础设施，促进机器学习模型在此类任务上的训练与验证。 |

**共性与趋势**  
- 两篇都把 **眼动信号** 从“观察工具”转向 **交互输入或认知评估的核心信号**。  
- **Bayesian+ML** 的组合展示了 **概率推断 + 决策分类** 的高效路径；而 **公开数据集** 为后续 **深度学习** 与 **跨模态分析** 奠定基础。  
- 预期 **XR、AR** 以及 **无障碍交互** 场景会进一步采用 **眼动/眼电** 作为唯一或主导输入方式。  

---

### 4️⃣ 在线信息检索与感知支持  

| 论文 | 核心贡献 | 方法/调查 | 关键结果 |
|------|----------|-----------|----------|
| **[6] Tasks, Time, and Tools: Quantifying Online Sensemaking Efforts Through a Survey‑based Study** | 首次在 **真实工作环境** 中，以 **survey‑based aided recall** 方式量化用户的 **online sensemaking**（浏览、收集、组织、综合信息）行为。 | - 对 111 位受访者进行任务、使用工具、时间分布、困难点的细分调查。<br>- 保持用户隐私的前提下，对浏览会话进行 **segment‑level** 回忆与情境标注。 | 发现用户每周在信息检索上投入 **显著时间**（平均 X 小时），但 **外部化（externalization）与工具使用率** 仍然偏低，表明对 **辅助工具** 有强烈需求但缺乏合适方案。 | - 为信息检索与知识管理工具的设计提供了 **基于现实使用数据** 的需求画像。 |

**趋势判断**  
- **感知支持工具**（如笔记、思维导图、自动摘要）仍显不足，未来可能出现 **基于行为日志的实时推荐系统**，帮助用户在浏览过程中自动捕获、组织信息。  

---

## Ⅲ 新颖方法速览  

| 方法 | 归属论文 | 创新点（摘要提炼） |
|------|----------|-------------------|
| **Amplitude Modulation Method** | [1] | 通过调制超声波的幅度实现软表面敲击感。 |
| **Lateral Modulation Method** | [1] | 通过横向波形调制模拟刚硬表面的共振。 |
| **Intensity Segment Modulation (ISM)** | [8] | 将高频振动等价转为低频幅度调制，兼容标准 VR 触觉 SDK。 |
| **Script‑Strategy Aligned Generation (SSAG)** | [2] | “脚本‑策略对齐”把高层治疗策略嵌入 LLM，显著降低对完整脚本的依赖。 |
| **Minion 的四类回应库** | [5] | 设计了 **persuasion / rational appeal / boundary setting / platform‑rule appeal** 四种冲突调解选项，供用户在 AI 伴侣冲突中选择。 |
| **A2C 选择准则评分 Rubrik** | [7] | 基于任务特性、工作者影响、支持需求等维度，提供自动化的 **Automation / Augmentation / Collaboration** 模式推荐。 |
| **AutoBot 两阶段管线** | [9] | ①视觉模型定位交互元素、抽取文本；②LLM 进行上下文理解判定——实现 **仅凭截图** 的欺骗检测。 |
| **Bayesian‑based Gaze‑to‑Intent ML** | [3] | 先把 gaze 数据转为概率分布，再用 ML 分类，实现 **0.97** 的实时意图预测。 |
| **EOG 空间导航数据集** | [4] | 采集 **水平/垂直电信号 + 行为问卷**，为客观评估导航认知提供完整实验材料。 |

---

## Ⅳ 值得关注的研究趋势  

1. **触觉
