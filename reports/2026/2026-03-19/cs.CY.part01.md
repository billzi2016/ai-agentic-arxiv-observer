# 2026-03-19 · cs.CY · Part 1/1

> 论文数：15 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2026‑03‑19 cs.CY（计算机与社会）每日研究动态报告  

**数据来源**：本日共检索到 15 篇已发表的论文（标题+摘要），覆盖 AI 监管、教育、伦理、行业落地、生成式 AI 法律风险、社会舆论分析等多个子领域。下面按照研究热点进行系统化梳理，并对每篇工作进行核心要点的细化解读，力求让非专业读者也能把握技术与社会意义。

---

### Ⅰ 热点方向概览  

| 方向 | 代表性论文（编号） | 关注的社会/技术问题 |
|------|-------------------|----------------------|
| **AI “洗牌”与监管** | 1、2、6、11 | 企业/金融机构虚假宣称 AI 能力（AI washing）、服务条款不透明、合规解释工具、EU AI Act 对可解释性要求 |
| **AI 伦理与人才培养** | 3、4、14 | 编程教学中的软技能培养、学生对 AI 伦理的性别差异感知、跨学科 AI 素养课程设计 |
| **意识形态与舆情分析** | 5、10、15 | 超越左‑右的意识形态框架、从 Reddit 文字中推断受保护属性、数字艺术会议主题演变 |
| **生成式 AI 与健康/心理** | 7、9、12 | 在线健康社区的 AI 支持合规、视频模型对抑郁的表现、跨医院 EHR 异常检测 |
| **人‑机协同运行时角色** | 8 | 重构 Human‑in‑the‑Loop / Human‑on‑the‑Loop 的因果定义与规范化 |
| **Agentic AI 在工程制造** | 13 | 代理式 AI 在 CAD/CAM/CAE 流程中的价值链、采纳阻碍与治理需求 |
| **教学技术创新** | 3、14 | 多模态项目式评估、无前置门槛的技术深度 AI 素养课程 |
| **法律/消费者保护** | 6、11 | 生成式 AI 服务条款的风险点、模型无关 XAI 与 EU 法规的对应测度 |

> **整体趋势**：  
> 1. **监管焦点持续深化**——从宏观的“AI washing”检测（1、2）到微观的服务条款解读（6）再到法律解释需求的 XAI 评估框架（11），显示学术界正与政策制定同步推进。  
> 2. **教育与伦理并行**——除了传统的技术教学（3），更多关注学生对 AI 社会影响的认知差异（4）和跨学科、可操作的 AI 素养课程（14）。  
> 3. **生成式 AI 跨域渗透**——健康社区（7）与心理视频（9）表现出生成式模型在高风险场景的“双刃剑”特性，促使对输出质量、责任归属的法律讨论（6）。  
> 4. **人‑机协作概念细化**——通过因果层面的 HITL/HOTL 区分（8），为未来安全关键系统提供更精确的角色描述和监管依据。  
> 5. **行业落地的准备度框架**——在制造业（13）和跨机构医疗（12）中，作者普遍强调 **数据治理、可解释性、组织准备度**，暗示 AI 采纳的瓶颈正从技术转向制度与结构。

---

### Ⅱ 代表性工作与核心贡献（按方向细分）

#### 1️⃣ AI “洗牌”与监管风险  
| 编号 | 论文标题 | 核心贡献 | 方法/数据 | 主要发现 |
|------|----------|----------|-----------|----------|
| **1** | *The Spillover Effects of Peer AI Rinsing on Corporate Green Innovation* | 首次将 **large language models (LLM)** 用于大规模语义分析，构建企业 AI washing 指标并量化其对 **绿色创新** 的抑制效应。 | 对 2006‑2024 年中国 A 股上市公司年报进行 LLM 语义抽取，结合计量经济学模型考察产品与资本市场双渠道传导。 | AI washing 对绿色创新产生显著 crowding‑out 效应；私企、SME、竞争激烈行业受冲击更大。 |
| **2** | *The Impact of Corporate AI Washing on Farmers' Digital Financial Behavior Response* | 通过**CHFS2019**与 15‑20 家金融科技公司 AI 投资数据，构建 **AI washing 指数**，研究其对农村金融行为的负向影响。 | 双向固定效应回归、调节效应模型（社会资本） | AI washing 使农户的数字金融使用率下降；社会资本能显著削弱此负面效应。 |
| **6** | *Terms of (Ab)Use: An Analysis of GenAI Services* | 系统化解读 6 大生成式 AI（ChatGPT、Gemini 等）服务条款，构建 **codebook** 并以 EU 消费者视角评估风险。 | 法律文本编码、跨服务对比分析 | 条款普遍剥夺服务质量保证、转移责任给用户；数据用于训练、输出责任缺乏透明度。 |
| **11** | *Assessing Model‑Agnostic XAI Methods against EU AI Act Explainability Requirements* | 提出 **定性‑转‑量化** 的合规评分框架，将 XAI 方法（如 SHAP、LIME）映射到 **EU AI Act** 的解释性需求。 | 专家评估 → 归一化打分 → 合规指数 | 为实践者提供对接法律的可操作指标，指出当前 XAI 在可审计性、因果解释方面仍存缺口。 |

**共性**：均围绕 **信息透明度** 与 **责任划分** 两大维度，采用文本/语义分析搭配计量模型或法律编码。  
**差异亮点**：① 1 号侧重 **宏观企业创新** 的产业层面冲击；② 2 号聚焦 **农村金融排斥**；③ 6 号从 **合同法** 视角揭示消费者权益缺失；④ 11 号则提供 **合规工具**，填补技术与法律的桥梁。

#### 2️⃣ AI 伦理、教育与学生认知  
| 编号 | 论文标题 | 核心贡献 | 方法/实验 | 关键结论 |
|------|----------|----------|-----------|----------|
| **3** | *Beyond the Code: A Multi‑Modal Assessment Strategy for Fostering Professional Competencies via Introductory Programming Projects* | 构建四维度（现场演示、技术短视频、正式答辩、同伴评审）的**多模态评估模型**，在《Fundamentals of Programming》课程中验证对软技能的提升。 | 项目‑基学习 (PBL) + 量化学生表现（成绩、问卷） | 多模态评估显著提升学生对编程概念的保持率、沟通与批判性思维能力。 |
| **4** | *Student views in AI Ethics and Social Impact* | 以性别视角开展 **230 名二年级计算机专业学生** 的问卷调查，揭示对 AI 社会影响的认知差异。 | 统计分析（t‑检验、频次对比） | 男生更关注技术层面（自动驾驶、图像处理），女生更强调社交媒体与伦理责任；两性在对 AI 战争威胁的感知上差异显著。 |
| **14** | *From Understanding to Creation: A Prerequisite‑Free AI Literacy Course with Technical Depth Across Majors* | 设计 **UNIV 182** 跨专业 AI 素养课程，以 **概念管线 + AI Studios + 递进式作品集** 为核心架构，兼顾技术深度与伦理讨论。 | 课程实施 + 学生作品四阶段编码分析（Bloom 评测） | 学生从描述性理解跃升至 **Create** 层级，证实无前置门槛亦能培养技术创新能力。 |

**共性**：均强调 **软技能、伦理意识与技术能力的融合**，并通过实证实验检验教学干预的效果。  
**差异亮点**：③ 3 号侧重 **项目成果的多媒体呈现与同行评审**，强调“看得见、说得出、做得好”；④ 4 号提供 **性别差异的社会学洞察**，为课程内容的性别敏感设计提供依据；⑤ 14 号则提供 **完整的课程框架与可复制的教学资源**，对高校推广意义重大。

#### 3️⃣ 意识形态、舆情与数字艺术趋势  
| 编号 | 论文标题 | 核心贡献 | 方法 | 重要发现 |
|------|----------|----------|------|----------|
| **5** | *A conceptual framework for ideology beyond the left and right* | 提出 **多层次社会认知概念网络**（socio‑cognitive network）解释意识形态在文本中的表现，突破传统的左‑右二元划分。 | 框架建构 + 任务映射（stance detection、NLI） | 框架可统一多个 NLP 任务并指明 **新研究方向**（如跨议题 Ideology 交叉分析）。 |
| **10** | *Hidden Signals in Language: Inferring Sensitive Attributes from Reddit Comments Using Machine Learning* | 实证展示轻量级分类器（logistic regression、Decision Tree）在 **Reddit 评论** 中能够显著推断受保护属性（性别、年龄、人格）。 | 文本嵌入 + 简单分类器 + 社区层面比较 | 性别和年龄信息可被高精度捕获；人格属性则依赖上下文；不同子版块的暴露程度差异显著。 |
| **15** | *Mapping Recent Shifts in Digital Art via Conference Discourse: AI, XR, the Metaverse, and Blockchain/NFTs (2021‑2025)* | 通过 **六大数字艺术会议** 论文标题/摘要的文本挖掘，绘制 2021‑2025 年主题热度曲线。 | 主题建模（LDA/BERTopic）+ 时间序列可视化 | AI 相关议题在 2022 年后迅猛上升，成为主流；XR 保持平稳；区块链/NFT 仍属边缘。 |

**共性**：三篇均使用 **文本/语义分析** 手段，探讨**价值观、身份信息**在数字语境中的表现。  
**差异亮点**：⑤ 5 号提供 **理论框架**，可用于解释和统一多任务 NLP 研究；⑩ 10 号则提供 **实证警示**，突显轻量模型的隐私风险；⑮ 15 号把焦点放在 **产业会议话语**的宏观演变，为艺术与技术交叉领域的政策制定提供数据支撑。

#### 4️⃣ 生成式 AI 与健康/心理风险  
| 编号 | 论文标题 | 核心贡献 | 方法 | 实验对象 / 关键结果 |
|------|----------|----------|------|----------------------|
| **7** | *Follow the Rules (or Not): Community Norms and AI‑Generated Support in Online Health Communities* | 首次系统化 **AI 生成的健康支持** 与社区规范的匹配度，聚焦 **opioid‑use recovery** subreddits。 | 人类验证的 LLM 判别 + 专家评审 | AI 支持虽大体符合规范，却出现 **过度/不足验证** 的不当行为；亦有直接违规案例。 |
| **9** | *Depictions of Depression in Generative AI Video Models: A Preliminary Study of OpenAI's Sora 2* | 对 **Sora 2** 视频模型的抑郁表现进行 **两路对比**（消费端 App vs. 开发者 API），并提供细粒度的视觉/叙事分析。 | 100 条单词 “Depression” 提示 → 视频自动生成 → 双编码者人工标注 + 计算特征统计 | App 端倾向 **恢复性叙事**（78%）并呈现更亮、运动感强；API 端则更负向、性别倾向相反。 |
| **12** | *Adoption and Effectiveness of AI‑Based Anomaly Detection for Cross Provider Health Data Exchange* | 提出 **四支柱准备度框架**（治理‑基础设施‑人力‑AI 整合），并在模拟跨机构 EHR 审计日志上评估 **rule‑based** 与 **Isolation Forest** 两种异常检测方案。 | 轻量规则 + 无监督 Isolation Forest + SHAP 解释 | 规则法召回高但噪声多；Isolation Forest 报警负担低但灵敏度下降；关键驱动因素为 **提供者不匹配、非工作时间访问**。 |

**共性**：聚焦 **生成式 AI 输出的社会/健康影响**，并强调 **规范合规性** 与 **可解释性**。  
**差异亮点**：7 号关注 **文本支持** 在社区规则中的适配程度，提供风险评估框架；9 号则从 **视觉媒体** 角度揭示平台对心理健康叙事的偏向性；12 号虽技术核心是 **异常检测**，但通过 **准备度框架** 把组织与监管因素纳入，体现了行业落地的系统视角。

#### 5️⃣ 人‑机协同运行时角色的因果重构  
| 编号 | 论文标题 | 核心贡献 | 方法论创新 | 重要概念 |
|------|----------|----------|-----------|----------|
| **8** | *Constitutive vs. Corrective: A Causal Taxonomy of Human Runtime Involvement in AI Systems* | 将 **Human‑in‑the‑Loop (HITL)** 与 **Human‑on‑the‑Loop (HOTL)** 通过 **因果结构** 区分：前者是 **constitutive**（决策输出依赖人），后者是 **corrective**（外部干预）。 | ① 因果图模型 ② 时序维度划分（同步、异步、预判） ③ 认知融合维度（补偿 vs. 混合） | 形成 **四种结构**（constitutive‑complementary、constitutive‑hybrid、corrective‑complementary、corrective‑hybrid），并指出法律意义上的 **Human Oversight** 必须满足 “准备‑能力‑有效干预” 的完整性要求。 |

**价值**：提供 **统一语义** 来沟通法学、心理学与系统工程之间的角色定义，为后续监管（如 EU AI Act）和安全标准的制定奠定概念基础。

#### 6️⃣ Agentic AI 在工程制造的行业实践  
| 编号 | 论文标题 | 核心贡献 | 调研方法 | 关键洞察 |
|------|----------|----------|----------|----------|
| **13** | *Agentic AI in Engineering and Manufacturing: Industry Perspectives on Utility, Adoption, Challenges, and Opportunities* | 基于 **30+ 场访**（大企业、SME、AI 开发商、CAD/CAM/CAE 供应商）形成 **价值链分层**（低‑中‑高价值）与 **采纳障碍**（数据碎片、合规、可审计性）。 | 质性访谈 + 主题编码 | **近端收益** 在结构化重复任务；**高阶收益** 在跨工具工作流编排；采纳受限于 **数据治理、API‑友好性、AI 可信度**（可靠性、可
