# 2024-12-09 · cs.CY · Part 1/1

> 论文数：10 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑12‑09 cs.CY（计算机与社会）研究动态报告  

**数据来源**：本日 arXiv cs.CY 类别共收录 10 篇论文（标题 + 摘要）。报告严格依据摘要内容撰写，未出现的细节一概不写。所有专有名词、模型、数据集、方法名称均保留原英文形式。  

---

## 一、热点方向概览  

1. **AI 基础设施与公共健康**  
   - 关注 AI 计算需求带来的能源与空气污染，以及其对社区健康的经济负担。  
2. **城市数字孪生（Digital Twin）与公民参与**  
   - 将传统的城市数字孪生升级为 **Civic Digital Twin (CDT)**，强调社会行为建模与共创治理。  
3. **生成式 AI 的法律与伦理治理**  
   - 通过诽谤法与数据保护法评估生成式模型（如 ChatGPT）对个人声誉的潜在侵害，并探讨系统性治理路径。  
4. **教育领域的 LLM 应用与评估**  
   - 包括 AI 自动批改（Fobizz）与学生代码解释诊断的两类研究，聚焦效果可靠性与公平性。  
5. **关键基础设施的数字孪生与智能化运维**  
   - 以 **Water Distribution System (WDS)** 为案例，展示 IoT、AI/ML（LSTM、Prophet、LightGBM、XGBoost）在实时监测、需求预测及维护调度中的应用。  
6. **AI 政策制定平台的开源协同**  
   - 提出融合多模态大模型与经济时间序列的 “政策大模型”，并探索算法化的多元观点收集与透明平台建设。  
7. **生成式 AI 对劳动力市场的影响**  
   - 利用文本挖掘与主题模型捕捉招聘广告中出现的 **ChatGPT** 相关技能需求，描绘新兴职业画像。  
8. **AI 安全的上下游一体化视角**  
   – 对比 **upstream safety**（前沿模型的本体风险）与 **downstream safety**（具体应用情境风险），探讨两者交叉的潜在协同。  
9. **大模型在医学机构的参与式评估**  
   – 通过多方利益相关者参与，系统梳理 LLM 在临床场景的可行性、法规约束与技术局限。  

整体来看，**“AI 与社会系统的双向嵌入”**（从基础设施、城市治理、公共健康，到教育、劳动力、医疗）是本日最为突出的跨学科趋势。技术探索与治理论证同步进行，显示学术界对生成式 AI 的外部效应正从点状关注向系统性评估转型。

---

## 二、代表性工作详细梳理  

### 1. 数据中心公共健康影响评估  
- **论文**：《The Unpaid Toll: Estimating and Addressing the Public Health Impact of Data Centers》  
- **核心贡献**  
  - 提出 **principled methodology** 用于量化数据中心的 **criteria air pollutant emissions**，并将其转化为 **public health cost**（美元计）。  
  - 预测 2028 年美国数据中心的年度健康负担将超过 **$20 billion**，且在最受影响的县份，单户家庭的健康负担可达全国平均的 **7 倍**。  
  - 设计 **health‑informed computing framework**：在数据中心资源调度（空间、时间维度）中显式考虑健康外部性，实现成本降低与可持续性的双赢。  
- **应用场景**：能源监管、城市规划、企业社会责任（CSR）报告。  
- **后续建议**：在能源报告中加入健康影响指标，关注受影响社区的公平性。  

### 2. Civic Digital Twin（CDT）框架  
- **论文**：《Towards Civic Digital Twins: Co‑Design the Citizen‑Centric Future of Bologna》  
- **核心贡献**  
  - 将 **Urban Digital Twins** 演进为 **Civic Digital Twin**，在感知层加入 **social data**（行为、态度、偏好），并在仿真层能够 **model and simulate social dynamics**。  
  - 强调 **co‑design**：公民、民间组织、公共事业和经济主体共同参与城市未来的数字化决策。  
  - 提出了两大 **use cases**：  
    1. **Urban mobility**（如交通需求预测、出行模式评估）  
    2. **Urban development**（土地利用、公共设施规划）  
- **研究挑战**：多源异构数据融合、社会行为模型的可解释性、隐私保护与公平参与机制。  

### 3. 生成式 AI 与声誉/隐私法律框架  
- **论文**：《Reputation Management in the ChatGPT Era》  
- **核心贡献**  
  - 系统梳理 **defamation law** 与 **data protection law** 在应对生成式 AI 对真实人物产生的错误信息时的适用性。  
  - 认为 **libel law** 受限于各国法律不统一、侧重损害赔偿，难以提供系统性预防。  
  - 强调 **data subject rights**（删除权、纠正权）在技术层面仍面临可执行性难题。  
  - 提出需超越个体救济的 **environmental approach**，构建对信息空间整体的治理机制。  

### 4. AI 自动批改工具在中学课堂的实证评估  
- **论文**：《Chatbots im Schulunterricht: Wir testen das Fobizz‑Tool zur automatischen Bewertung von Hausaufgaben》  
- **核心贡献**  
  - 实测 **Fobizz AI Grading Assistant** 的功能适配性，采用两轮测试对比机器评分与人工评分。  
  - 发现 **数值评分** 与 **定性反馈** 多为随机，且只有 **ChatGPT 生成的文本** 能获得较高评分。  
  - 工具对 **假冒、胡说八道** 的作业难以识别，评分准则的实现不透明且不可靠。  
  - 结论：当前 LLM 本身的局限导致该类工具在短期内难以实现真正的客观、节时的批改目标，呼吁对 AI 教育工具进行系统性评估与学科专题审查。  

### 5. 水务系统数字孪生平台（CAUCCES）  
- **论文**：《Digital Transformation in the Water Distribution System based on the Digital Twins Concept》  
- **核心贡献**  
  - 构建 **CAUCCES** 平台，融合 **IoT** 传感、**AI/ML**（LSTM、Prophet、LightGBM、XGBoost）进行 **water consumption forecasting**。  
  - 引入 **Constraint Programming** 进行维护调度优化，最小化运营成本并降低环境冲击。  
  - 关注 **cybersecurity**，提供数据完整性与平台可靠性的防护方案。  
- **实验对象**：历史与气象数据驱动的水需求预测实验，展示在真实水务运营中的可行性提升。  

### 6. 开源协同式 AI 政策平台构想  
- **论文**：《Creating a Cooperative AI Policymaking Platform through Open Source Collaboration》  
- **核心贡献**  
  1. **大规模多模态文本 + 经济时间序列基础模型**：整合政策文献、经济指标，以提升预测与决策支持能力。  
  2. **算法机制** 用于 **eliciting diverse perspectives**，实现基于数据的公共政策建议生成。  
  3. **AI‑driven web platform**：实现透明、包容、数据驱动的政策制定过程。  
- **创新点**：将 LLM 与经济计量模型融合，提供跨学科决策支撑；通过开源协作降低治理壁垒。  

### 7. ChatGPT 在招聘广告中的技能需求分析  
- **论文**：《Generative AI Impact on Labor Market: Analyzing ChatGPT's Demand in Job Advertisements》  
- **核心贡献**  
  - 采集 **May–Dec 2023** 的美国招聘广告，使用 **text mining** 与 **topic modeling** 提炼 **ChatGPT‑related skill sets**。  
  - 识别出 **5 大类**技能：  
    1. **General familiarity**（基本认知）  
    2. **Creative content generation**（创意写作）  
    3. **Marketing**（营销应用）  
    4. **Advanced functionalities**（如 **prompt engineering**）  
    5. **Product development**（产品研发）  
  - 进一步关联 **occupation titles、学历要求、薪资区间**，展示该技术在多行业的渗透趋势。  

### 8. 上游 vs. 下游 AI 安全概念融合探讨  
- **论文**：《Upstream and Downstream AI Safety: Both on the Same River?》  
- **核心贡献**  
  - 定义 **downstream safety**（面向特定应用的操作设计域）与 **upstream safety**（针对前沿模型本体风险，如逃逸控制、危险内容生成）。  
  - 探索 **common mode failures**（下游安全概念）在评估 **AI guardrails** 时的适用性。  
  - 提出 **frontier AI 能力** 对 **downstream safety** 场景（如 LLM 为自动船舶生成航线计划）的潜在影响。  
  - 阐明实现两类框架协同的 **挑战**：语义差异、评估尺度不一致、跨社区协作障碍。  

### 9. LLM 辅助学生代码解释诊断  
- **论文**：《Can LLMs Identify Gaps and Misconceptions in Students' Code Explanations?》  
- **核心贡献**  
  - 实验比较 **zero‑shot prompting、Supervised Fine‑Tuning (SFT)、Odds Ratio Preference Optimization (ORPO)** 三种技术在识别学生代码解释漏洞方面的效果。  
  - **GPT‑4** 在 **zero‑shot** 条件下表现优于 **LLaMA‑3** 与 **Mistral**。  
  - **Fine‑tuned** 模型整体上比 **few‑shot**/zero‑shot 更能捕捉概念缺口，且 **ORPO** 优化进一步提升检出率。  
  - 通过 **human evaluation** 验证模型判断的准确性，为自动化教学评估提供可行路径。  

### 10. 医疗机构参与式 LLM 应用评估  
- **论文**：《Participatory Assessment of Large Language Model Applications in an Academic Medical Center》  
- **核心贡献**  
  - 采用 **系统化参与式方法**，与 **30 位**（临床、护理、患者）利益相关者共同梳理 **LLM** 在 **Lausanne University Hospital** 的潜在用例（共 11 个科室）。  
  - 从 **监管、数据保护、偏见、幻觉、部署约束** 四大维度评价每项用例的 **技术准备度（TRL）**。  
  - 提供了一套 **框架**，帮助医疗机构在伦理与合规前提下评估并推进 LLM 技术的落地。  

---

## 三、新颖方法与技术亮点  

| 方向 | 论文 | 新颖方法 / 技术 | 说明 |
|------|------|----------------|------|
| 公共健康评估 | [1] | **Health‑informed computing framework**（空间‑时间资源调度 + 健康成本约束） | 将公共健康外部性直接嵌入数据中心调度模型，首次实现成本‑健康双目标优化。 |
| 城市数字孪生 | [2] | **Civic Digital Twin**（社交行为模拟 + 共创交互接口） | 超越传统物理感知，引入社会动力学模型（行为、态度、偏好）并支持公民共设计。 |
| 法律治理 | [3] | **系统性环境治理思路**（跨法域的整体信息空间保护） | 超越单案诉讼，提出治理范式转向“信息生态系统”。 |
| 教育批改 | [4] | **AI Grading Assistant** 实证评估框架 | 通过两轮真实作业测试，揭示 LLM 在自动评分中的随机性与不可解释性。 |
| 基础设施数字孪生 | [5] | **多模型预测 + 约束规划调度**（LSTM/Prophet/LightGBM/XGBoost + CP） | 将时间序列预测与运维约束编程结合，实现水务系统的成本‑可持续优化。 |
| AI 政策平台 | [6] | **多模态政策大模型 + 观点激励机制** | 首次将经济时间序列与自然语言政策文本融合，辅以多元意见收集的算法实现。 |
| 劳动力市场分析 | [7] | **招聘广告文本挖掘 + 主题模型** | 系统抽取 5 类 ChatGPT 相关技能，关联职业属性，提供细粒度劳动力需求画像。 |
| AI 安全框架 | [8] | **上下游安全概念融合**（common mode failures → guardrails） | 在理论层面搭建两种安全评估的映射关系，为综合安全评估提供思路。 |
| 教学诊断 | [9] | **ORPO（Odds Ratio Preference Optimization）** 在教育误解检测中的应用 | 较传统 SFT 更有效捕捉学生解释中的概念缺口，展示偏好优化的潜力。 |
| 医疗参与式评估 | [10] | **多方利益相关者参与 + 技术准备度评估框架** | 将法规、伦理、技术约束统一到可操作的评估矩阵，适配医疗机构的决策流程。 |

---

## 四、值得关注的趋势与未来研究方向  

1. **从点到面的影响评估**  
   - 数据中心、AI 教育工具、LLM 医疗应用等个体案例的研究，正向 **系统级别（公共健康、行业生态、社会治理）** 拓展。未来可能出现更多跨部门、跨地区的 **外部性量化模型**（如健康、碳排放、就业结构）。  

2. **公民共创与数字孪生的深度融合**  
   - CDT 的提出标志着数字孪生不再只服务于城市规划部门，而是 **社会动力学的可视化、仿真与共创平台**。后续研究需解决 **行为模型可解释性、隐私保护、参与激励**。  

3. **法律与技术的交叉治理**  
   - 生成式 AI 的 **声誉侵害** 与 **数据保护** 双线审视，提示现有法律体系的碎片化与技术的快速演进之间的张力。**系统性信息空间治理**（environmental approach）或将成为立法新方向。  

4. **教育领域对 LLM 的审慎使用**  
   - 两篇教育类论文共同指出 **LLM 本身的随机性与可靠性不足**，暗示在大规模教学场景中 **监管标准、评估基准** 亟待建立。  

5. **多模态大模型在政策与决策支持的尝试**  
   - 将 **经济时间序列** 与 **政策文本** 融合的尝试，为 **AI‑augmented governance** 提供了技术原型。未来可能出现 **可解释的政策预测** 与 **多利益相关者协商平台**。  

6. **AI 安全的概念整合**  
   - “上游‑下游安全同流合污” 的思考开启了 **跨域安全评估框架** 的可能，即 **从模型本体风险到具体应用风险的全链路审计**。  

7. **劳动力市场的细分需求映射**  
   - 通过招聘广告文本挖掘识别的 **5 类 ChatGPT 技能**，为教育培养、职业培训与企业招聘提供了明确的 **技能画像**，预示着 **AI‑augmented 工作岗位** 将出现更细化的岗位描述和认证体系。  

8. **参与式技术评估的标准化**  
   - 医疗机构的案例展示了 **从需求共创到技术准备度评估的闭环流程**，这类方法有望在其他高风险行业（金融、能源）复制，形成 **行业级 AI 部署评估标准**。  

---

## 五、结语（面向非专业读者的科普解读）  

- **AI 不是只在电脑里跑的代码**：它需要庞大的数据中心，这些中心排放的空气污染会影响我们呼吸的空气，甚至让某些地区的家庭面临比全国平均高七倍的
