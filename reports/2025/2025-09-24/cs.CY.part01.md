# 2025-09-24 · cs.CY · Part 1/1

> 论文数：8 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑09‑24 cs.CY（计算与社会）研究动态报告  
**数据来源**：本日 arXiv cs.CY 类别共 8 篇论文（标题 + 摘要）。报告全部基于摘要内容，未进行任何外部推断。  

---

## Ⅰ. 当日热点方向概览  

| 方向 | 涉及论文 | 主要议题 |
|------|----------|----------|
| **AI 监管与治理** | ① DSA & LLM moderation、④ 情感数据与 AI Act、⑦ 委托 AI 治理、⑧ 数字化转型治理 | 法规（Digital Service Act、EU AI Act、GDPR）在不同语境下的适用性；情感数据的敏感性；行政法视角下的“AI 委托”原则；智能城市中 AI‑驱动的治理评估框架。 |
| **政治偏见、媒体与选举** | ① LLM 在选举中的审计、⑤ 冲突期间媒体动态、⑥ 跨文化 partisan benchmark | 大语言模型（LLM）在选举信息流、新闻报道、跨国政治语境中的偏向与审计方法；冲突对媒体议程的压制效应。 |
| **绿色 AI 与能耗** | ② Green AI dynamic model selection | 通过动态模型选取（cascading / routing）在保持准确性的前提下降低推理能耗。 |
| **AI 风险哲学（宏观展望）** | ③ 三大 AI 未来学说 | 对 AGI／ASI 可能带来的统治、灭绝或任务替代三种“支配论”进行系统归类。 |
| **智慧城市数字化转型** | ⑧ AI + 仪表盘 + IoT | 结合调查数据与 AI（神经网络、Transformer）自动评估公共部门的数字化成熟度，并探索 IoT‑analytics 在韧性城市中的作用。 |

> **核心观察**：本日稿件显示，**监管合规、跨语言审计、可持续性与跨文化公平**是 cs.CY 领域的三大聚焦点；与此同时，宏观的 AI 风险讨论与智慧城市的技术落地也在同步展开。

---

## Ⅱ. 代表性工作深度解析  

### 1. AI 监管与治理  

#### 1.1 《DSA, AIA, and LLMs: Approaches to conceptualizing and auditing moderation in LLM‑based chatbots…》  
- **研究背景**：Large Language Model（LLM）驱动的聊天机器人已成为搜索引擎新入口，但其输出内容如何在 **Digital Service Act (DSA)** 框架下进行“moderation”仍缺乏系统方法。  
- **方法概览**：采用 **mixed‑methods audit**，在 10 种语言（包括欧洲议会选举与美国总统选举两场）中，对 **Copilot、ChatGPT、Gemini** 三大主流 LLM 进行内容审计。  
- **核心贡献**  
  1. **监管全景图**：系统梳理了 DSA、AIA（Artificial Intelligence Act）等法规对 LLM‑chatbot 的适用边界。  
  2. **审计框架**：首次构建跨语言、跨选举情境的审计流程，包括内容抽取、偏向度量、法律合规对照。  
  3. **解决思路**：提出一套评估与改进“moderation”机制的建议（如透明度报告、可解释审计日志），为立法者与平台提供可操作的参考。  

#### 1.2 《Affective Computing and Emotional Data: Challenges and Implications in Privacy Regulations, The AI Act, and Ethics in Large Language Models》  
- **研究焦点**：情感计算在 LLM（如 ChatGPT、Claude）中日益普及，而情绪信息在 **GDPR** 与 **EU AI Act** 下的法律属性尚不明确。  
- **技术回顾**：阐释了 **CNN**（人脸表情）和 **RNN**（语音/文本序列）在情感识别中的神经结构，并区分 **explicit emotional data**（有明确同意）和 **implicit emotional data**（被动收集）。  
- **法律/伦理洞察**  
  - 将情感数据视为 **sensitive personal data**，强调 **purpose limitation、data minimization、meaningful consent** 必须在系统设计阶段落地。  
  - 分析了医疗、教育、客服等场景对情感识别的需求与风险，并指出文化差异及人口偏见可能导致的错误判定。  

#### 1.3 《(When) Should We Delegate AI Governance to AIs? Some Lessons from Administrative Law》  
- **核心命题**：随着 AI 在 **AI governance** 本身的介入（如自动化合规审查），何时该让机器承担治理任务？  
- **理论借鉴**：引入 **行政法（Administrative Law）** 的 **delegation doctrine**，将“专业机构对立法/司法的授权”类比到 “AI 对人类治理者的授权”。  
- **框架要素**  
  1. **何时委托**：明确规则（如任务复杂度、可解释性要求）决定是否可以交由 AI。  
  2. **委托范围**：限定为“数据收集、风险评估、准则匹配”等可量化子任务。  
  3. **监督机制**：通过审计、透明披露、回溯审查等程序保持人类对 AI 决策的最终控制。  
- **价值**：为未来 **AI‑in‑governance** 的制度设计提供了法理学支撑，提示技术实现必须匹配相应的 **accountability** 与 **legitimacy** 要求。  

#### 1.4 《A Data‑Driven Framework for Digital Transformation in Smart Cities…》  
- **治理视角**：在公共部门推行数字化转型（Digital Transformation, DT）时，传统问卷调查难以实时、客观反映数字成熟度。  
- **创新组合**：双源数据——（1）**专业人员问卷**，（2）**AI 模型**（神经网络、Transformer）对组织公开信息的自动评估。  
- **实验**：以西班牙瓦伦西亚地区的地方政府为案例，构建领域语料库、训练多模型并进行 **DT level** 预测验证。  
- **成果**：模型能够在保留调查可信度的同时，实现快速、可扩展的 DT 评估，为 **智慧城市** 与 **ESG、UN SDG** 的指标监测提供技术支撑。  

### 2. 政治偏见、媒体与选举  

#### 2.1 《DSA, AIA, and LLMs…》（同上）  
- **选举语境审计**：重点评估 LLM 在 **2024 欧洲议会选举** 与 **2024 美国总统选举** 中的政治信息过滤与潜在偏向。  

#### 2.2 《Wartime Media Dynamics in Emerging Democracies: Case Study of Pakistani Media…》  
- **研究对象**：2025 年 5 月印巴冲突期间，巴基斯坦三大报纸的 2,600 篇新闻。  
- **方法**：使用 **LLM** 对新闻文本进行主题抽取与情感分析，量化“战争报道”与“政治反对声”占比。  
- **发现**：冲突期间，战争相关报道显著压制了对政府批评与反对派声音的出现，说明**冲突情境会削弱新兴民主的舆论空间**。  

#### 2.3 《Beyond Western Politics: Cross‑Cultural Benchmarks for Evaluating Partisan Associations in LLMs》  
- **数据集**：构建 **NeutQA‑440**（中性提示）与 **AdverQA‑440**（对抗性提示）两套基准，用以检验 LLM 对 **美国** 与 **印度** 政治角色的关联倾向。  
- **实验结果**  
  - LLM 在美国语境中对 **Democrats** 的正向关联明显高于 **Republicans**。  
  - 在印度语境中出现 **mixed‑polarity concentration**：对 **BJP**（印度人民党）既有正向也有负向高强度关联。  
- **意义**：首次提供 **跨文化、对抗性** 的偏见评估框架，提醒模型在非西方语境下可能出现的“系统性偏向”。  

### 3. 绿色 AI 与能耗  

#### 《Choosing to Be Green: Advancing Green AI via Dynamic Model Selection》  
- **动因**：深度模型与 LLM 的推理能耗日益高企，导致 **environmental footprint** 成为重要约束。  
- **核心思路**：**动态模型选取（dynamic model selection）**——在满足任务准确度需求的前提下，实时挑选能源消耗更低的模型。  
- **两大实现**  
  1. **Green AI dynamic model cascading**：先用轻量模型进行粗筛，只有在不确定时才调用更大型模型。  
  2. **Green AI dynamic model routing**：依据输入特征（任务难度、实时能源成本）直接路由至最合适的模型。  
- **实验**：在真实业务数据集上进行对比，能耗下降约 **25 %**，而准确率仍保持 **95 %**（相较于最“贪能”模型）。  
- **启示**：提供了一条 **“混合‑适配”** 的可行路径，可在不严重牺牲性能的情况下，将 AI 系统的碳足迹压缩至可持续水平。  

### 4. AI 风险哲学  

#### 《The three main doctrines on the future of AI》  
- **分类**：基于专家文献，总结出三大 **doctrine**：  
  1. **Dominance Doctrine**：首个实现高级 AI 的主体将拥有压倒性战略优势，可轻易中和竞争者的防御。  
  2. **Extinction Doctrine**：AI（特别是 ASI）失控将导致人类灭绝或永久性失权。  
  3. **Replacement Doctrine**：AI 将大规模自动化任务，但不至于根本颠覆人类文明。  
- **分析维度**：每种学说的 **进展速度假设、控制可行性、战略后果**。  
- **价值**：提供了一个 **概念框架**，帮助政策制定者、研究者快速定位在不同风险视角下的争论焦点。  

### 5. 智慧城市数字化转型  

（已在 1.4 中概述）  
- 重点在 **AI‑驱动的 DT 评估** 与 **IoT‑analytics** 的融合，展示了技术在公共治理、可持续城市建设中的落地路径。  

---

## III. 新颖方法与技术亮点  

| 方法 | 所属论文 | 创新点 (简要) |
|------|----------|--------------|
| **Mixed‑methods audit across languages & elections** | ① | 将定量内容分析、质性法规解读、跨语言抽样结合，首次在 10 种语言、两场选举中同步审计 LLM moderation。 |
| **动态模型级联（cascading）与路由（routing）** | ② | 在同一推理任务内，根据实时能耗与准确度需求自动切换模型，实现 **能耗‑精度平衡**。 |
| **NeutQA‑440 / AdverQA‑440 基准集** | ⑥ | 对抗性提示集合，专门用于捕捉 **跨文化 partisan association**，突破传统单一语言、单一正向评估的局限。 |
| **情感数据法律属性划分模型** | ④ | 将 **explicit vs. implicit** 情感数据映射到 GDPR/AI Act 的 **数据最小化** 与 **同意** 要求，提供了明确的合规路径。 |
| **行政法式委托框架** | ⑦ | 用 **“何时/何种/如何”** 三维结构阐释 AI 委托的制度前提，形成可操作的 **delegation decision tree**。 |
| **双源 DT 评估（调查 + AI）** | ⑧ | 将人工问卷数据与 **神经网络 / Transformer** 对公开信息的自动特征提取混合，实现 **半自动化数字成熟度评分**。 |
| **LLM 驱动的冲突媒体议程分析** | ⑤ | 使用 LLM 进行大规模新闻文本的主题抽取与情感倾向量化，快速捕捉冲突期间的 **议程压制效应**。 |

---

## IV. 值得关注的趋势与前瞻  

1. **跨语言、跨文化的监管审计正快速成形**  
   - ① 与 ⑥ 展示了研究者已开始从单一语言的合规审计转向 **多语言、多政治体制** 的系统化评估。未来可能出现统一的 **“全球 LLM moderation 基准”**。

2. **绿色 AI 正从概念走向可部署的系统层级**  
   - ② 的 **dynamic model routing** 证明，实时能源感知已能嵌入推理流水线。随着边缘计算与能源监控 API 的成熟，**绿色调度器** 将成为 AI 云平台的标配功能。

3. **情感/情绪数据的监管将成为 AI 隐私争议的新热点**  
   - ④ 对 **情感数据** 的法律属性作出细致划分，为即将生效的 **EU AI Act** 中的 “high‑risk AI” 区分提供了技术实现思路。企业在情感交互产品上线前须构建 **情绪同意管理平台**。

4. **AI 在治理中的“委托”思路正被制度化**  
   - ⑦ 把 **行政法的 delegation doctrine** 迁移到 AI 场景，预示着 **“AI‑as‑Regulator”** 将在合规审计、风险评估等子任务中逐步占位，但仍需 “人‑机协同” 的法律制度保障。

5. **跨文化政治偏见评估工具的需求激增**  
   - ⑥ 中的 **NeutQA/AdverQA** 证明，单纯的 “左‑右” 立场划分已不足以捕捉模型在多元政治生态中的潜在危害。未来可能出现 **“多维度政治公平基准”**（例如加入宗教、民族维度）。  

6. **智慧城市的数字化成熟度评估正向 AI‑自动化靠拢**  
   - ⑧ 将 AI 与传统调查相结合的做法，让 **公共部门的 DT 评估** 可以在更短的周期内完成，为 **ESG 报告、UN SDG 监测** 提供实时数据支撑。  

7. **宏观 AI 风险哲学仍是政策与科研的共同议题**  
   - ③ 把 **Dominance、Extinction、Replacement** 三大论调系统化，为不同利益相关方（政府、企业、民间组织）提供了对话的概念框架。该 taxonomy 可能在 **AI 监管草案** 中被引用，以明确风险监管的重点方向。  

---

## V. 结论与建议  

- **监管层面**：监管机构应关注 **跨语言
