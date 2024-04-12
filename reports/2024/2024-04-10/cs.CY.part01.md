# 2024-04-10 · cs.CY · Part 1/1

> 论文数：8 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑04‑10 cs.CY（计算与社会）每日研究动态报告  

**时间**：2024 年 4 月 10 日  
**类别**：cs.CY（Computers and Society）  
**收录论文**：8 篇（标题 / 摘要已完整列出）  

---

## 一、热点方向概览  

| 序号 | 热点方向 | 代表性论文（标题） | 关注核心 |
|------|----------|--------------------|----------|
| 1 | **算法公平与种族/族裔分类** | 1. *Racial/Ethnic Categories in AI and Algorithmic Fairness* | 种族类别的选取、种族化过程的透明化、对模型公平性的影响 |
| 2 | **生成式大语言模型在公共健康与舆情分析中的应用** | 2. *Accuracy of a Large Language Model in Distinguishing Anti- And Pro‑vaccination Messages…* | 用 ChatGPT 自动识别疫苗态度，探讨精度与提示策略 |
| 3 | **前沿 AI 伦理：语言模型代理的社会影响** | 3. *Frontier AI Ethics: Anticipating and Evaluating the Societal Impacts of Language Model Agents* | 语言模型代理（LLM + 工具）的潜在危害与治理议题 |
| 4 | **开源模型在法律文本处理中的落地** | 4. *Leveraging open‑source models for legal language modeling and analysis* | 用 Hugging‑Face、LangChain、Flan‑T5‑XXL 对《印度宪法》进行结构化抽取 |
| 5 | **社交媒体数据获取渠道的变迁** | 5. *RIP Twitter API: A eulogy to its vast research contributions* | Twitter API 付费壁垒导致的学术产出下降 |
| 6 | **文本到视频生成模型的治理挑战** | 6. *“Sora is Incredible and Scary”: Emerging Governance Challenges of Text‑to‑Video Generative AI Models* | Sora 等模型带来的版权、真实性、环境等新型治理需求 |
| 7 | **从 Actor‑Network Theory（ANT）审视生成式 AI 伦理** | 7. *An ethical study of generative AI from the Actor‑Network Theory perspective* | 以 ANT 框架梳理 ChatGPT 伦理争议的“演员”与关系网络 |
| 8 | **数字化教育的系统化转型** | 8. *Digital Transformation of Education, Systems Approach and Applied Research* | 基于系统论的数字教育模型、公共政策实验、AI 角色预判 |

> **总体趋势**：  
> 1. **从技术实现转向治理与伦理**——多篇论文聚焦生成式 AI（文字、视频）在版权、真实性、种族公平等方面的社会风险。  
> 2. **透明化与可解释性工具化**——出现 *CIRCSheets*、ANT 演员映射、开源向量检索等方法，旨在让数据、模型选择过程可审计。  
> 3. **数据来源变动对研究生态的冲击**——Twitter API 收费导致研究数量骤降，提醒学界必须寻找或构建替代数据管道。  
> 4. **跨学科合作深化**——法律、公共卫生、教育政策等传统领域正快速引入大型语言模型、向量数据库等前沿技术。

---

## 二、代表性工作详解  

### 1.  算法公平与种族/族裔分类  

**论文 1**：《Racial/Ethnic Categories in AI and Algorithmic Fairness: Why They Matter and What They Represent》  

- **核心贡献**  
  1. **实证展示**：作者指出若种族类别的假设不清晰、缺乏依据，会导致训练数据中群体被模糊或遗漏，进而使模型在这些群体上的表现下降。  
  2. **框架创新**：推出 **CIRCSheets**，一种文档化模板，用来记录数据集或模型开发者在选取种族类别、定义种族化过程时所做的假设、选择依据与限制。  
- **方法特点**  
  - 通过对比不同“模糊”种族标签的实验数据，量化标签选择对模型公平性的影响。  
  - CIRCSheets 包含 **“Who”, “How”, “Why”** 三大维度的记录字段，便于后续审计与复现。  
- **适用场景**  
  - 任何涉及种族/族裔属性的机器学习任务（如信用评估、招聘筛选、健康风险预测）。  
- **非专业读者解读**  
  - 想象一张问卷里把“亚洲人”细分为中国、印度、日本等，如果研究者只标记为“亚洲”，则模型难以反映每个国家的真实差异。CIRCSheets 就是提醒研究者在使用这种标签时要写明“我们为什么把这些人划进‘亚洲’，背后的依据是什么”。  

---

### 2.  LLM 在公共健康舆情分析的实用性  

**论文 2**：《Accuracy of a Large Language Model in Distinguishing Anti‑ And Pro‑vaccination Messages on Social Media: The Case of Human Papillomavirus Vaccination》  

- **核心贡献**  
  1. 首次系统评估 **ChatGPT** 在 **HPV 疫苗** 话题上进行情感（支持/反对）分类的准确率。  
  2. 探索 **多实例 prompting**（即对同一条信息让模型给出多次回复）对分类稳健性的提升效果。  
- **实验设计**  
  - 数据来源：Facebook（长文本）与 Twitter（短文本），共选取 **1,000 条** 已经由人工标注的消息。  
  - 对每条消息让 ChatGPT 生成 **1、3、20** 条独立的分类结果，取多数票作为机器最终决策。  
  - 用 **准确率 (Accuracy)** 评估机器决策与人工标注的一致性。  
- **关键结果**  
  - **20 次实例**时：  
    - 反疫苗长文本 **0.882**、正疫苗长文本 **0.750**；  
    - 反疫苗短文本 **0.773**、正疫苗短文本 **0.723**。  
  - **仅 1‑3 次实例**也能保持相对较高的准确率，只是长文本的正面信息识别显著下降。  
- **意义**  
  - 证明 LLM 可以在 **大规模社交媒体监测** 中充当初步过滤器，减轻人工标注负担。  
  - 同时提醒：模型对 **正面长篇信息**的辨识仍有局限，需结合专题知识或额外提示。  
- **非专业读者解读**  
  - 想象我们要快速了解公众对 HPV 疫苗的态度，传统做法需要大量人工阅读。作者让 ChatGPT “多次思考”同一条推文，然后把多数意见当作最终答案，结果发现这种做法已经能把大约 80% 的判断弄对。  

---

### 3.  前沿生成式 AI 伦理与社会影响  

**论文 3**：《Frontier AI Ethics: Anticipating and Evaluating the Societal Impacts of Language Model Agents》  

- **核心贡献**  
  - 定位 **“Language Model Agents”**（LLM 与工具交互的自主动能体）为未来 5‑10 年最可能产生深远社会影响的技术形态。  
  - 梳理七类关键影响：自动化决策、信息真实性、劳动市场、隐私安全、法律责任、价值观偏移、极端风险（如自我改进的 AI）。  
- **方法特点**  
  - 采用 **情景预演**（scenario‑based）与 **规范性分析**（normative analysis）相结合的理论框架，兼顾技术可行性与伦理价值判断。  
- **适用场景**  
  - 政策制定者、AI 伦理研究者、企业产品经理在规划 **LLM‑Agent**（如自动客服、智能助理、科研助理）时的风险评估。  
- **科普说明**  
  - 相比过去大多数 LLM 只能“聊天”，未来的 LLM 可能会直接调用外部工具（搜索、代码执行、机器人控制），自行完成一连串任务。作者提醒我们要在技术成熟前，先思考其对工作、隐私、法规的冲击。  

---

### 4.  开源模型在法律文本处理的探索  

**论文 4**：《Leveraging open‑source models for legal language modeling and analysis: a case study on the Indian constitution》  

- **核心贡献**  
  1. 端到端 **法律语言模型（LLM）** 构建流程示例，全部基于 **开源生态**（Hugging Face、LangChain、Sentence‑Transformers、ChromaDB）。  
  2. 用 **Google/Flan‑T5‑XXL** 对 **《印度宪法》** 进行章节划分、关键词抽取、问答检索等任务。  
- **技术路线**  
  - **文本预处理 → 分块 → 嵌入生成 (Hugging Face embeddings)** → **向量库构建 (ChromaDB + LangChainVectorStores)** → **大模型推理 (Flan‑T5‑XXL)**。  
  - 通过 **LangChain** 进行链式调用，实现查询 → 检索 → 生成答案的闭环。  
- **实验对象**  
  - 仅使用公开可得的 PDF 文件，未涉及额外标注数据。  
- **价值**  
  - 为法律行业提供 **成本低、可自行部署** 的智能检索与摘要工具，降低对商业闭源模型的依赖。  
- **易懂解释**  
  - 就像把一本厚厚的法律手册切成小段，把每段文字转成数字“指纹”，再用高速搜索引擎找出跟你提问最相关的段落，最后用强大的语言模型把答案写出来。  

---

### 5.  Twitter API 失效的学术影响评估  

**论文 5**：《RIP Twitter API: A eulogy to its vast research contributions》  

- **核心贡献**  
  1. **系统性统计**：2006‑2024 年间 **33 306** 篇使用 Twitter 数据的学术论文，覆盖 **8 914** 个期刊/会议，累计 **610 738** 次引用。  
  2. **趋势分析**：从 2006‑2023 年的 **年均 25%** 增长，到 2023‑2024 年因 **API 付费（每月 42 000 美元）**，发表数量出现 **13%** 的下滑。  
- **研究方法**  
  - 在八个学术数据库检索关键词 “Twitter API”，筛选出符合条件的文献，统计学科分布、研究主题、时间线。  
- **重要洞见**  
  - 社会科学、工程、数据科学、公共健康是主要受益学科。  
  - 主题集中在 **信息传播、可信度、危机响应、行为分析**。  
  - 目前 2024 年的研究仍多数基于 **历史抓取的数据**，未来缺乏实时数据的研究可能进一步萎缩。  
- **非专业读者解读**  
  - 想象过去研究者像是“免费自助餐”一样随时抓取 Twitter 上的公开推文，现在餐厅涨价后，只有少数有钱的团队还能继续用，整体学术“用餐”人数自然下降。  

---

### 6.  文本‑到‑视频生成模型的治理争议  

**论文 6**：《“Sora is Incredible and Scary”: Emerging Governance Challenges of Text‑to‑Video Generative AI Models》  

- **核心贡献**  
  - 对 **Sora（OpenAI）** 等 **文本‑到‑视频** 模型在社交媒体上的公众认知进行 **质性分析**（292 条评论）。  
  - 提炼出 **六大治理挑战**：利润驱动、真假内容边界模糊、人类自主性、数据隐私、版权、环境成本。  
  - 汇总 **公众建议**：强制性 AI 内容标识、AI 素养教育。  
- **方法**  
  - 通过 **主题编码**（thematic coding）与 **比较分析**（Sora 与 Midjourney 图像的对比）抽象出风险点。  
- **意义**  
  - 为监管机构提供 **早期预警**，提醒在模型正式对外开放前就要制定相应的 **标签制度** 与 **公众教育**。  
- **科普解释**  
  - 当你在社交平台看到一段“AI 生成”的视频时，可能会误以为是真实拍摄。作者调研发现大多数网友担心这会冲击影视、游戏等创意产业，甚至对环境产生不小的碳足迹；他们希望法律强制标明“这段视频是 AI 合成”。  

---

### 7.  Actor‑Network Theory（ANT）视角下的生成式 AI 伦理  

**论文 7**：《An ethical study of generative AI from the Actor‑Network Theory perspective》  

- **核心贡献**  
  - 以 **Actor‑Network Theory** 为分析框架，系统化梳理 **ChatGPT** 伦理争议的 **“演员”**（人类与非人类）与 **翻译过程**（translation）。  
  - 识别出 **9 个关键演员**（包括数据、算法、用户、监管机构等）以及它们之间的关联网络。  
- **方法特点**  
  - 将技术组件、组织主体、法律法规等抽象为 **“actors”**，分析它们如何共同构成伦理问题的产生与扩散。  
- **价值**  
  - 为 **AI 治理** 提供一种 **社会学层面的网络视角
