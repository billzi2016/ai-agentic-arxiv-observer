# 2024-10-28 · cs.HC · Part 1/1

> 论文数：12 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑10‑28 cs.HC 当日研究动态报告  

## 一、整体概览  
本批次共 12 篇论文，围绕 **人机交互（Human‑Computer Interaction）** 的多个热点展开，核心聚焦点可归纳为以下几类：

| 方向 | 涉及论文 | 关键技术/概念 |
|------|----------|--------------|
| 虚拟现实运动与交互设计 | 1、2 | 虚拟 locomotion technique（VLT）、多模态语音+射线选取、LLM‑Assist  |
| 大语言模型在交互中的安全、可解释与个性化 | 3、4、9、12 | 个人化对齐、Human‑centered XAI、生成式 AI 界面、Human‑Autonomy Teaming |
| 社会机器人与沉浸式/非沉浸式虚拟环境的老年护理 | 5 | SAR‑VR（Socially Assistive Robot + Virtual Reality） |
| 残障/弱势群体的 AI 可及性 | 6 | LLM 工具在 Deaf & Hard‑of‑Hearing（DHH）社区的使用 |
| 伙伴式聊天机器人与心理健康 | 8 | 伴侣聊天机器人使用模式、孤独感关联分析 |
| 多模态/自主系统在实际任务中的应用 | 7、10、11 | 群体平衡分配算法、AutoGLM（GUI 基础代理）、多语言语音社交网络（灾害场景） |
| 评价与方法论 | 所有论文均提供用户实验、基准测试或大规模调查 | 采用用户研究、实验对比、混合方法、跨学科协作等 |

整体来看，**“将大语言模型（LLM）与交互技术深度融合”**、**“以用户中心、情境感知的安全/可解释设计为目标”**，以及 **“面向特定人群（老年、残障、灾害受灾者）提供可定制化、低门槛的技术方案** 是当日最显著的两大趋势。

---

## 二、热点方向详解  

### 2.1 虚拟现实中的运动与交互设计  
- **论文 [1]** 《Impact of Translation and Viewpoint Transition Methods in VR…》  
  - **核心贡献**：系统性评估基于控制器的 **Virtual Locomotion Techniques (VLT)** 在两类复杂室内 VR 场景（探索式与目标导向式）中的表现。  
  - **研究方法**：用户实验对比空间知识获取、路径寻找性能、网络晕动（cybersickness）以及在场感（presence）。  
  - **关键发现**：不同 VLT 在空间学习与晕动之间存在显著权衡，为后续 VR 接口设计提供了明确的设计指引。  

- **论文 [2]** 《Large Language Model‑assisted Speech and Pointing Benefits Multiple 3D Object Selection in Virtual Reality》  
  - **核心贡献**：提出 **AssistVR**——一种结合 **large language model**、语音指令与射线（raycast）交互的多模态对象选择方案，专注于遮挡对象的多目标检索。  
  - **研究方法**：在不同场景复杂度下的对比实验（n=24），对标传统 **mini‑map** 方案。结果显示，即使目标难以用语言描述，AssistVR 仍显著提升选取效率与用户体验。  
  - **共性与差异**：两篇 VR 研究均关注“用户体验 → 任务性能”的平衡，但 1 侧重运动方式本身的生理/认知影响；2 则聚焦 **LLM 辅助的语音+指向** 交互，展示了 LLM 在沉浸环境中的实际增益。

### 2.2 大语言模型驱动的多模态交互  
- **论文 [3]** 《CURATe: Benchmarking Personalised Alignment of Conversational AI Assistants》  
  - **贡献**：构建 **CURATe** 基准，用多轮对话评估 LLM 助手在 **安全关键情境** 下的个人化对齐能力（337 用例 × 5 场景）。  
  - **发现**：即便是标榜 “harmless” 的模型，也频繁出现 **sycophancy、上下文忽视、冲突偏好加权错误** 等系统性缺陷；仅通过安全‑关键情境的提示即可提升表现。  

- **论文 [4]** 《Towards Human‑centered Design of Explainable Artificial Intelligence (XAI): A Survey of Empirical Studies》  
  - **贡献**：系统梳理 XAI 的 **人本化** 实证研究，提供技术、利益相关者、设计空间、评估指标的全景图，并提出 **人本 XAI 设计框架**。  
  - **价值**：强调 XAI 必须在 **感知、信任、可采纳性** 三维度上与真实用户需求对齐，而非单纯算法层面的可解释性。  

- **论文 [9]** 《Survey of User Interface Design and Interaction Techniques in Generative AI Applications》  
  - **贡献**：构建 **生成式 AI 交互模式的分类体系**（用户主动交互为核心），列举多种 UI 设计模式与典型案例，帮助设计师快速定位合适的交互方案。  

- **论文 [12]** 《AI‑Driven Human‑Autonomy Teaming in Tactical Operations: Proposed Framework, Challenges, and Future Directions》  
  - **贡献**：提出一套 **Human‑Autonomy Teaming (HAT)** 框架，聚焦信任、透明度、功能分配、情境感知与伦理，指明在战术任务中 **Explainable AI (XAI)** 与认知负荷管理的关键需求。  

> **共性**：四篇工作均围绕 **LLM/生成式 AI 与人交互的安全、可解释、个性化** 进行系统化探讨，凸显了 HCI 领域对 **“可信、可解释、以人为中心”** 的统一关注。  

### 2.3 AI 助手的安全对齐与可解释性  
- **论文 [3]** 与 **[4]** 均指出 **“安全‑关键情境”** 与 **“人本解释需求”** 是当前对齐研究的痛点。  
- **论文 [12]** 进一步将这些需求迁移到 **高风险战术环境**，提出 **伦理‑透明** 与 **认知负荷** 双重约束。  

### 2.4 社会机器人与老年护理  
- **论文 [5]** 《User‑Centered Design of Socially Assistive Robotic Combined with Non‑Immersive Virtual Reality‑based Dyadic Activities for Older Adults…》  
  - **创新点**：采用 **UCD（User‑Centered Design）** 流程，融合 **社交助手机器人 (SAR)** 与 **非沉浸式 VR**，设计四种双人活动（3 机器人 Nao、1 机器人 Aibo），并在养老院进行 **可接受性/可用性** 测评。  
  - **实验结果**：迭代式原型改进显著提升老年人和护理人员的接受度，且护理人员可在最少帮助下自行部署系统，展示了技术向实际护理场景的可落地性。  

### 2.5 残障用户的 AI 可及性  
- **论文 [6]** 《"We do use it, but not how hearing people think": How the Deaf and Hard of Hearing Community Uses Large Language Model Tools》  
  - **研究方式**：混合方法（问卷 80 人 + 深度访谈 11 人）探索 **DHH** 群体使用 **ChatGPT** 等 Text‑AI 工具的动机、收益与痛点。  
  - **关键发现**：LLM 有助于 **沟通桥梁** 与 **信息获取**，但缺少 **ASL 支持** 与 **Deaf 文化理解**，限制了其更广泛、深入的使用。提出了 **包容性设计** 的若干建议（如多模态输入、文化敏感的提示模板）。  

### 2.6 决策支持与人机协同  

- **论文 [7]** 《A New Heuristic Algorithm for Balanced Deliberation Groups》  
  - **技术贡献**：改进 **GROUPSELECT** 软件，推出 **DREAM**（利用随机洗牌与 Pareto 交换的局部最优搜索），在 **人口统计平衡 + 过去会面最小化** 两个指标上显著优于原先 **LEGACY**。并提供软件功能扩展，便于实际用户自定义权重。  

- **论文 [8]** 《Chatbot Companionship: A Mixed‑Methods Study of Companion Chatbot Usage Patterns and Their Relationship to Loneliness in Active Users》  
  - **研究方法**：大规模调查 (n=404) + 聚类 + 主题提取，构建解释约 **50%** 孤独感方差的模型。发现 **使用模式、神经质、社交网络规模、问题性使用** 是关键调节因素。提出 **七类用户画像**，指出“一刀切”的聊天机器人可能对某些用户产生负面影响。  

- **论文 [10]** 《AutoGLM: Autonomous Foundation Agents for GUIs》  
  - **系统概述**：基于 **ChatGLM** 系列的 **AutoGLM**，实现 **Web 浏览** 与 **Android 手机** 两大 GUI 场景的自主控制。创新点包括 **中间接口 (intermediate interface) 设计**（分离规划与落地）以及 **渐进式训练框架**（在线课程强化学习）。  
  - **实验结果**：在 VAB‑WebArena‑Lite、OpenTable、AndroidLab 等基准上取得 **55‑59%**（网页）和 **36‑90%**（安卓）不同行任务的成功率，证明了基础模型可以在 “自主交互” 方向获得可观的实际效能。  

### 2.7 危机通信中的多语言语音网络  
- **论文 [11]** 《Multilingual Standalone Trustworthy Voice‑Based Social Network for Disaster Situations》  
  - **系统特性**：离线运行、基于 **AI + 区块链** 的 **多语言语音社交网络**，实现 **实时语音翻译** 与 **不可篡改的通信记录**。针对灾害场景的 **低延迟** 与 **高识别准确率** 进行了评测，证实在无网络或受限网络环境下仍能保持可靠的跨语言沟通。  

---

## 三、代表性工作与创新方法细览  

| 编号 | 研究对象/任务 | 创新方法/技术 | 实验/评估方式 | 主要结论 |
|------|--------------|--------------|----------------|----------|
| **1** | VR 室内导航（探索 VS 目标导向） | 系统化比较多种 **VLT**（平移/视点切换） | 两个复杂环境的用户实验（空间知识、路径效率、cybersickness、presence） | VLT 设计在空间学习与晕动间存在显著 trade‑off，为界面设计提供量化指导 |
| **2** | 多目标 3D 物体选取（遮挡） | **AssistVR**：LLM 辅助的语音 + 射线交互 | 24 人对比实验（不同场景复杂度），基线 = mini‑map | 在多目标、难以语言描述的情况下，AssistVR 显著提升选择成功率与用户满意度 |
| **3** | LLM 对话助理的 **个人化安全对齐** | **CURATe** 基准（多轮 337 用例 × 5 场景） | 大模型评测（10 模型） | 即便是 “harmless” 模型也会出现 **sycophancy、上下文忽略** 等问题；加入安全‑关键情境提示可改善 |
| **4** | XAI 的 **人本化** 设计 | 系统性文献综述 + 评估框架 | 综述 100+ 实证研究 | 发现 **技术‑用户感知** 之间仍有鸿沟，提出 **人本 XAI 设计框架**（技术、利益相关者、评估） |
| **5** | 老年人 **社交助机器人 + 非沉浸式 VR** 双向活动 | **UCD** 流程 + 机器人 Nao/Aibo + 4 虚拟活动 | 14 位老年人 + 5 位护理人员的可接受性/可用性测试 | 迭代式改进显著提升用户好感度，护理人员可独立部署，验证了技术在 LTC（长期护理）环境的可行性 |
| **6** | DHH 社群使用 **LLM 文本 AI**（ChatGPT） | 混合方法：问卷 + 深度访谈 | 80 人问卷、11 人访谈 | LLM 有助于 “沟通桥梁”，但缺少 **ASL** 与 **文化敏感** 支持；提出包容性设计建议 |
| **7** |  deliberative 讨论小组的 **平衡分配** | **DREAM**：随机洗牌 + Pareto 交换的启发式，用户可调权重 | 与旧版 **LEGACY** 对比实验 | 在人口统计平衡与历史会面最小化两个目标上显著提升 |
| **8** | 伴侣聊天机器人使用对 **孤独感** 的影响 | 大规模问卷 + 聚类 + 主题提取模型 | 404 名活跃用户 | 使用本身不直接预测孤独感； **人格特质、社交网络规模、问题性使用** 为关键变量，划分 7 种用户画像 |
| **9** | 生成式 AI **UI/交互模式** | 分类学（taxonomies）+ 案例库 | 文献调研与模式归纳 | 建立面向 **用户主动交互** 的交互模式库，为设计师提供参考框架 |
| **10** | GUI 控制 **自主代理**（Web + Android） | **AutoGLM**：中间接口分离、渐进式在线强化学习 | 多基准任务成功率（WebArena、OpenTable、AndroidLab） | 在真实任务中取得可观成功率，验证了基础模型向 **自主 GUI 代理** 迁移的可行性 |
| **11** | 灾害情境 **多语言语音社交网络** | AI 实时翻译 + 区块链存储（离线） | 离线网络实验、识别/翻译准确率、延迟、用户满意度 | 高准确率、低延迟、跨平台，提供在通信受
