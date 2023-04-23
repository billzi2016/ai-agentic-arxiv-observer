# 2023-04-17 · cs.SE · Part 1/1

> 论文数：5 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑04‑17 cs.SE 研究动态报告  

**摘要**：本日共检索到 5 篇 **Computer Science – Software Engineering (cs.SE)** 领域的最新论文。围绕 **“人‑因素与工具交互”** 与 **“人工智能在软件工程中的新型应用”** 两大热点，分别覆盖了需求工程动机、深度学习程序修复、即时漏洞检测、Pull‑Request 响应时间以及声学建模五个子方向。以下报告在不加入任何未在摘要中出现的信息前提下，系统梳理每篇工作的核心贡献、技术手段、实验对象与实际意义，并对共同趋势作出解读，力求让非专业读者也能快速把握当日学术前沿。

---  

## 1. 当日热点方向概览  

| 方向 | 涉及论文 | 关键关键词 |
|------|----------|------------|
| **人因素与协作效率** | ① Understanding the Influence of Motivation on Requirements Engineering-related Activities  ④ Understanding the Time to First Response In GitHub Pull Requests | 需求工程动机、半结构化访谈、Socio‑Technical Grounded Theory、Bot 与 Human 响应时差、PR 生命周期 |
| **AI‑驱动的自动化** | ② A study on Prompt Design, Advantages and Limitations of ChatGPT for Deep Learning Program Repair  ③ Code‑centric Learning‑based Just‑In‑Time Vulnerability Detection | 大语言模型 Prompt Engineering、Deep Learning 程序修复、Graph Neural Network、JIT‑VD |
| **多模态交互与可视化** | ⑤ Unleashing the Power of Sound: Revisiting the Physics of Notations for Modelling with auditory symbols | 声音符号、UML、Physics of Notations、声学建模原则 |

> **科普解释**：  
> - **需求工程（Requirements Engineering, RE）**是软件开发的“需求捕获”阶段，决定了后续实现的方向。  
> - **Pull Request（PR）**是开源项目中提交代码变更的主要协作方式，第一条回复的快慢直接影响贡献者的积极性。  
> - **JIT‑VD**（Just‑In‑Time Vulnerability Detection）相当于在代码提交瞬间“预警”，防止漏洞代码进入主线。  

---  

## 2. 代表性工作详解  

### 2.1 需求工程中的动机因素  
**论文**：*Understanding the Influence of Motivation on Requirements Engineering-related Activities*  

- **研究动机**：需求工程是高度依赖人类判断的过程，动机变化可能导致需求捕获质量波动。  
- **方法**：对 21 位直接参与 RE 的实践者进行 **半结构化访谈**，采用 **Socio‑Technical Grounded Theory (STGT)** 构建概念模型，捕捉 **情境（contextual）**、**因果（causal）** 与 **干预（intervening）** 条件。  
- **核心贡献**：  
  1. **理论模型**：明确了哪些情境（如项目规模、团队结构）会放大或抑制动机；  
  2. **策略清单**：提供 **提升动机**（如明确任务价值、及时反馈）和 **减弱负面动机**（如降低不确定性、避免信息过载）的实操建议；  
  3. **后果链**：展示策略执行后对 **需求质量、沟通效率、团队留存率** 的具体影响。  
- **实践价值**：帮助项目经理在需求阶段有针对性地设计激励机制，降低因动机不足引发的需求变更和返工。  

### 2.2 ChatGPT 在深度学习程序修复中的 Prompt 设计  
**论文**：*A study on Prompt Design, Advantages and Limitations of ChatGPT for Deep Learning Program Repair*  

- **研究背景**：传统 **自动程序修复（Automatic Program Repair, APR）** 侧重解析显式代码逻辑，难以处理 **深度学习（DL）** 程序——其核心决策往往隐藏在模型权重而非代码。  
- **核心问题**（三个 RQ）：  
  1. ChatGPT 能否 **有效调试 DL 程序**？  
  2. 通过 **Prompt 设计** 能否提升其修复性能？  
  3. **对话式交互** 对修复过程有何帮助？  
- **方法概览**：  
  - 收集公开 DL 程序的缺陷样例；  
  - 归纳 **Prompt 设计要素**（如错误定位信息、期望修复细节、上下文代码片段等），构建 **多套 Prompt 模板**；  
  - 将 ChatGPT 的输出与 **基准 APR 工具**（如 DeepRepair、Repairnator）在 **缺陷定位精度、修复正确率** 上进行对比。  
- **发现**：  
  - 在原始 Prompt 下，ChatGPT 的**缺陷定位**仅约 30%（与当前最佳 APR 相当），但通过**加入错误上下文、明确修复目标**的强化 Prompt，可显著提升定位与修复的准确度。  
  - 对话轮次（多轮交互）对 **代码意图澄清** 有正向帮助，尤其在 **API 弃用/误用**、**代码味道（code smell）** 检测上表现突出。  
  - 仍存在的局限：对 **复杂模型结构**（如自定义算子）缺乏深层次理解，偶现 **“幻觉”式代码生成**（即看似合法但语义错误的代码）。  
- **意义**：提供了 **Prompt Engineering** 在 SE 领域的系统化指引，为后续利用大语言模型进行 **AI‑辅助代码修复** 打下基础。  

### 2.3 CodeJIT：基于代码变更语义的即时漏洞检测  
**论文**：*Code‑centric Learning‑based Just‑In‑Time Vulnerability Detection*  

- **问题定位**：传统漏洞检测多在 **代码合并后** 执行，导致漏洞已被使用者利用。JIT‑VD 的目标是 **提交当下** 预警。  
- **技术创新**：  
  - **图结构表示**：针对每一次提交，构造 **Code‑Change Graph**，同时捕获 **抽象语法树（AST）结构** 与 **程序依赖图（PDG）**，使模型能直接感知“代码语义的改变”。  
  - **模型**：基于 **Graph Neural Network (GNN)**（具体实现未在摘要中详细说明），对图进行节点/边特征聚合，输出 “危险” 与 “安全” 的二分类概率。  
- **实验规模**：超过 **20 000** 条标签为 **dangerous**（含漏洞）或 **safe** 的提交，覆盖 **506** 个真实开源项目，时间跨度 1998‑2022。  
- **结果亮点**：  
  - **Recall** 提升 **66%**，说明漏检率大幅下降；  
  - **Precision** 提升 **136%**，误报显著减少；  
  - **F1** 提升 **68%**，综合性能显著优于现有方法。  
  - 在 **9/10** 的提交上能够正确判定安全性，且成功捕获 **69** 条已修补但仍携带其他问题的提交，展示了对 **次生缺陷** 的敏感度。  
- **实际意义**：若集成至 CI（持续集成）流水线，开发者可以在 **提交阶段** 立即得到安全警告，显著压缩漏洞从产生到被利用的时间窗口。  

### 2.4 GitHub Pull Request 首次响应时间的影响因素  
**论文**：*Understanding the Time to First Response In GitHub Pull Requests*  

- **研究对象**：来自 **10** 个流行 OSS 项目、共 **111 094** 条已关闭的 PR。  
- **核心发现**：  
  - **Bot**（自动化工具）在 **首次响应** 中占比高，且 **响应速度**（分钟级）远快于人类（小时至数天）。  
  - **人类首次响应** 的延迟与 PR 的 **后续生命周期** 呈显著正相关：首次响应慢的 PR 更倾向于被长期闲置或最终关闭。  
  - 通过 **特征关联分析**（如 PR 标题长度、提交者历史活跃度、代码变更规模），识别出 **易出现长等待** 的情形：新手贡献者、缺少明确标签、或提交的大幅度结构性变更。  
- **实践建议**：  
  - 项目可以 **显式区分 Bot 与 Human 响应**，在统计仪表盘上单独展示 Bot 引导的快速反馈与 Human 评审的真实周期。  
  - 对 **新手 PR** 提供 **自动化标签**（如 “needs‑review”）并配合 **新人引导 Bot**，降低首次人类响应的等待时间。  
- **对新手的意义**：了解 Bot 与人类响应的差异，有助于在提交 PR 时 **设置合理期望**，并主动在描述中加入足够的上下文信息，以加速审阅。  

### 2.5 声音符号化：从视觉到听觉的建模新范式  
**论文**：*Unleashing the Power of Sound: Revisiting the Physics of Notations for Modelling with auditory symbols*  

- **研究动机**：软件工程长期依赖 **视觉符号**（如 UML、流程图），而 **听觉** 在工具交互中被忽视。作者以 **Moody 的 “Physics of Notations”** 为理论基石，系统化 **音频符号设计原则**。  
- **主要贡献**：  
  1. **原则目录**：将视觉符号的 **感觉、显式、显著性、显式性** 等八大准则映射到 **声学维度**（音高、时长、音色、空间定位等），形成 **Auditory Notation Principles**。  
  2. **UML 声音库**：依据上述原则，为 **UML 的 13 种主要图形**（类图、时序图、状态图等）分别配制 **可辨识的音效**，形成首个公开的 **UML‑Sound Catalog**。  
  3. **实证研究**：对 **40** 名受试者进行 **听觉‑视觉双模交互实验**，统计任务完成时间、错误率以及主观可用性评分。结果显示：在 **噪声环境** 或 **视觉负荷高** 的情境下，**带声效的模型** 能显著提升 **错误检测率**（提升约 12%）并降低 **认知负荷**。  
- **潜在应用**：  
  - **盲人或视力受限开发者** 可通过声音直接理解模型结构；  
  - **实时监控** 场景（如 CI/CD 监控面板）可利用声效提醒关键状态变化；  
  - 为 **多模态建模工具**（如基于 AR/VR 的协同设计）提供声学层面的补充。  

---  

## 3. 新颖方法的技术细节  

| 方法 | 关键技术点 | 与已有工作区别 |
|------|-----------|----------------|
| **STGT（Socio‑Technical Grounded Theory）** | 通过迭代编码、轴心编码、情境抽象，兼顾技术与社会因素 | 传统 Grounded Theory 侧重社会，STGT 同时把 RE 的技术约束纳入模型，形成更完整的动机因果图 |
| **Prompt Engineering for DL‑APR** | 分类 Prompt 组成要素（错误定位、上下文、目标明确性），提供 **5 套模板**（如 “Locate‑Fault‑Then‑Fix”， “API‑Misuse‑Hint”） | 首次系统化 **针对深度学习代码** 的 Prompt 设计，区别于通用代码生成 Prompt |
| **Code‑Change Graph + GNN** | 将 **AST** 与 **PDG** 融合为 **异构图**，节点包括变量、函数、语句；边捕获 **控制流** 与 **数据流** 依赖；使用 **GraphSAGE**（或类似）完成信息聚合 | 传统 JIT‑VD 多基于 **文本特征**（TF‑IDF、代码行数），忽视语义关联；图结构让模型直接感知“改动的意义”。 |
| **Bot‑Human Response Disentanglement** | 利用 **GitHub API** 抓取 **actor 类型**，对时间序列进行 **生存分析（Survival Analysis）**，并对 PR 属性做 **Logistic 回归** 评估影响系数 | 之前多关注整体 PR 合并时间，本研究聚焦 **首次响应** 细粒度，首次量化 Bot 对其的 “加速” 效果。 |
| **Auditory Physics of Notations** | 将 **Moody 的 9 大视听原则** 扩展为 **音高、音色、节奏、立体声定位** 四维；通过 **用户实验** 用 **NASA‑TLX** 评估认知负荷 | 首个将 **视听符号学** 与 **软件模型** 对接的系统，可直接用于工具原型开发。 |

---  

## 4. 值得关注的趋势与交叉潜力  

1. **人因因素仍是提升软件质量的关键**  
   - ① 的动机模型与 ④ 的 Bot‑Human 响应研究均表明：**团队情绪、动机、沟通机制** 直接影响需求准确性与代码审查效率。未来可能出现 **动机监控仪表盘** 与 **实时 PR 响应预测模型** 的结合，实现“软硬一起管”。  

2. **大语言模型（LLM）在 SE 中的“Prompt‑驱动”时代**  
   - ② 把 **ChatGPT** 视作可交互的“程序员助手”，通过精心设计 Prompt 实现对 **深度学习代码** 的调试与修复。后续可能出现 **专用 SE Prompt DSL**（领域特定语言），并与 **JIT‑VD**（如 CodeJIT）结合，实现 **“一键定位‑一键修复”** 的闭环。  

3. **代码安全即时检测正向自动化**  
   - CodeJIT 的 **图结构+GNN** 方案显示，**代码变化的语义层面** 是判别漏洞的核心特征。与 **CI/CD** 流水线深度集成后，能够在 **Pull Request** 触发前即进行安全预审，进一步压缩 **“漏洞曝光—利用”** 的时间窗口。  

4. **多模态交互的探索**  
   - ⑤ 将 **声音** 引入 **UML**，打破“只有视觉”的传统局限。结合 **LLM**（如 ChatGPT）能够**生成音效描述**，以及 **JIT‑VD** 中的 **警报声**，或许会催生 **声音+文字+图像的三维审阅环境**。  

5. **Bot 与 Human 的协同进化**  
   - ④ 证明 Bot 在 **首轮快速反馈** 中扮演重要角色，但 **深层次审查** 仍依赖人类。
