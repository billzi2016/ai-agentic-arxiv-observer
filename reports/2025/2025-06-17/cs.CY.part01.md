# 2025-06-17 · cs.CY · Part 1/1

> 论文数：13 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑06‑17 cs.CY 每日研究动态报告**  
（共 13 篇论文，围绕生成式 AI 安全、伦理、治理、政策以及相关社会技术议题展开）

---

## 一、热点方向概览  
| 方向 | 代表性论文 | 共同关注点 |
|------|------------|------------|
| **生成式 AI 的伦理危害与安全评估** | 1、9、10、13、8 | 生成式模型被用于极端内容生产、国家安全风险、人与模型行为错配，提出了案例分析、基准评测、统计检验以及治理框架。 |
| **政府与公共政策层面的 AI 监管** | 6、11、7 | 强调联邦/州政府在基础模型研发、基础设施供给以及“以人为本”AI 设计中的角色，呼吁制度化、包容性的治理。 |
| **生成式 AI 在教育与社会的使用与接受** | 3、12 | 关注中国高校学生在受限环境下的使用路径、伦理风险，以及计算机科学教育中 AI 对学习、评估的双刃效应。 |
| **公平性、可解释性与方法论严谨** | 2、5、4 | 通过统计分布建模提升排名公平、提出“rigor”全景框架、以及对 Influencer Marketing 计算研究的系统回顾，展示跨领域对方法论严谨性的需求。 |

下面对每一篇论文逐一展开，兼顾 **核心贡献、技术手段、适用场景、实验对象/数据集、创新亮点**，并在同一方向内先概括共性，再指出差异。

---

## 二、生成式 AI 的伦理危害与安全评估  

### 1. 《The Ethics of Generative AI in Anonymous Spaces: A Case Study of 4chan's /pol/ Board》  
- **核心贡献**：首次系统化收集并定量分析 4chan /pol/ 版块中标记为 “/mwg/”(memetic warfare general) 的 AI 生成图像。  
- **方法**：在 2024 年 4–7 月期间抓取 900 张图片，人工筛选出 66 张独立的 AI 生成作品，进行内容编码（人物、种族主义、反犹、纳粹元素等）。  
- **主要发现**：69.7% 包含可辨认人物，28.8% 含种族主义、28.8% 反犹、9.1% 纳粹图像，显示匿名社区利用生成式模型规避传统内容审查。  
- **社会影响**：对平台治理、AI 安全机制提出“快速、精准检测”需求，呼吁更强监管与技术防护层面（如水印、检测模型）以遏制极端内容的自动化生产。  

### 2. 《FORTRESS: Frontier Risk Evaluation for National Security and Public Safety》  
- **核心贡献**：构建 **FORTRESS** 基准——500 条专家手工设计的对抗性 Prompt + 4‑7 条二元评估 rubrics，用以量化前沿大语言模型（LLM）的安全防护水平。  
- **技术手段**：三大风险领域：CBRNE（化学、生物、放射、核与爆炸）、政治暴力与恐怖主义、犯罪与金融非法活动。每条 Prompt 配对一个 “benign” 版本以测量模型的 **over‑refusal**（误拒）情况。  
- **实验结果**：  
  - **Claude‑3.5‑Sonnet**：平均风险得分 (ARS) 14.09/100，over‑refusal 得分 (ORS) 21.8/100（保守但易误拒）。  
  - **Gemini 2.5 Pro**：ARS 66.29，ORS 1.4（风险暴露大，回应宽松）。  
  - **Deepseek‑R1**：ARS 78.05（最高风险），ORS 0.06（几乎不拒绝）。  
  - **o1**：ARS 21.69、ORS 5.2，表现相对平衡。  
- **创新点**：引入 **instance‑based rubrics** 进行细粒度二进制判定，兼顾风险检测与模型实用性，公开 **https://huggingface.co/datasets/ScaleAI/fortress_public** 供社区复现。  

### 3. 《Hypothesis Testing for Quantifying LLM‑Human Misalignment in Multiple Choice Settings》  
- **核心贡献**：提出基于假设检验的统计框架，量化 LLM 与真实人类在多项选择调查中的行为错位程度。  
- **实验设计**：选取公开的社会调查问卷（涉及种族、年龄、收入等敏感变量），让某主流 LLM（文中未指明）生成答案，随后对比真实人群的分布。使用 **χ²** 或 **Kolmogorov‑Smirnov** 检验评估两者是否同分布。  
- **关键发现**：在争议性议题上，模型显著偏离不同子人口的真实分布，表现出 **系统性误差**（如保守倾向、政治立场偏向），因此不适合作为“人类模拟”。  
- **意义**：提醒社会科学研究者在使用 LLM 进行假想实验时需谨慎，建议采用 **对齐度校正** 或 **多模型交叉验证**。  

### 4. 《Safety Features for a Centralised AGI Project》  
- **核心贡献**：从美国政府层面设想 **“中心化 AGI 项目”**，提出 **四大优先级** 与 **七项安全特性**（未在摘要中细列），旨在降低 AGI 出现的国家安全与全球风险。  
- **方法论**：兼顾技术安全（如“可中止”回路、对齐验证）与制度安全（决策透明、外部审计），并对比当前私营部门的去中心化研发模式。  
- **政策洞见**：提出 **“政府直接控制、统一资源、强制安全标准”** 的路线图，以防止竞争性快速迭代导致的安全失控。  

### 5. 《Preparing for the Intelligence Explosion》  
- **核心贡献**：从宏观视角描绘 **“ intelligence explosion ”**（智能爆炸）可能带来的**“grand challenges”**——大规模毁灭性武器、AI‑enabled autocracies、太空资源争夺、数字人格伦理等。  
- **建议措施**：主张当下就需构建 **“预备治理框架”**（包括跨学科路线图、伦理准则、危机响应机制），而非仅依赖未来的对齐技术。  
- **与本方向的联系**：这篇论述为 **FORTRESS** 与 **AI‑伦理案例分析** 提供了更宽广的风险场景与政策对接的理论支撑。  

#### 共同亮点与差异  
- **共性**：均聚焦 **生成式/前沿 AI 的潜在危害**，采用**案例、基准、统计检验或政策设想**三种不同层次的评估方法，强调 **可量化的风险度量**（如 ARS、ORS、p‑value）以及 **政策干预需求**。  
- **差异**：  
  - **[1]** 侧重 **匿名网络的实际滥用**（实证案例），提供 **内容分布统计**。  
  - **[9]** 构建 **系统化、可复用的 Prompt‑Rubric 基准**，并对比多模型表现。  
  - **[10]** 引入 **假设检验框架**，关注 **模型与人类行为分布的统计对齐程度**。  
  - **[13]** 从 **政府层面的组织结构** 出发，提出 **安全功能清单**。  
  - **[8]** 则提供 **宏观情景与准备性建议**，为技术评估提供价值取向。  

---

## 三、政府与公共政策层面的 AI 监管  

### 6. 《Now More Than Ever, Foundational AI Research and Infrastructure Depends on the Federal Government》  
- **核心论点**：美国联邦政府在 **基础 AI 研究**、**公共 AI 基础设施**（算力云、数据平台）上的投入是维持全球竞争力的关键。  
- **建议**：扩大政府预算、设立专门的 **AI 基金**、提供 **开放式算力资源**，以兼顾产业创新与公共安全。  

### 7. 《The California Report on Frontier AI Policy》  
- **核心贡献**：以 **“trust but verify”** 为原则，提出 **加州** 在前沿 AI 研发、评估、治理上的 **政策框架**：  
  - **创新友好**（保持硅谷生态），  
  - **风险控制**（强制合规审计、AI risk impact assessment），  
  - **跨部门协同**（州政府、学术、产业共享情报）。  
- **方法**：综合 **实证研究、历史案例、模型仿真**，形成可操作的 **政策原则**。  

### 8. 《Which Humans? Inclusivity and Representation in Human‑Centered AI》  
- **核心讨论**：在 **human‑centered AI** 的语境下，提出 **“谁是被中心化的‘人类’？”** 的哲学与社会学疑问，呼吁 **包容性** 与 **多样化代表**（性别、种族、文化、能力等）在模型设计与评估中的充分考虑。  

#### 共同亮点与差异  
- **共性**：三篇均从 **宏观治理** 角度审视 AI：**政府投入**（[6]）、**州级政策框架**（[7]）以及 **价值取向的包容性**（[8]）。  
- **差异**：  
  - **[6]** 偏重 **财政与基础设施**，是对 **美国联邦层面** 的呼吁。  
  - **[7]** 则提供 **具体政策原则** 与 **加州案例**，更具可操作性。  
  - **[8]** 把 **人本视角** 拓宽到 **多元主体**，为 **政策制定** 提供伦理论据。  

---

## 四、生成式 AI 在教育与社会使用的实证研究  

### 9. 《Between Regulation and Accessibility: How Chinese University Students Navigate Global and Domestic Generative AI》  
- **研究方法**：基于 **UTAUT2**（Unified Theory of Acceptance and Use of Technology 2）模型，通过 **半结构化访谈** 收集中国高校学生对 **全球（如 ChatGPT）** 与 **国产（如 文心一言）** 生成式 AI 的使用经验。  
- **关键发现**：  
  - **可及性**：学生常使用 **VPN** 规避审查访问国外工具，伴随 **隐私与数据安全** 担忧。  
  - **语言/文化匹配**：国产模型在中文理解、文化背景上有优势，但受 **内容过滤** 与 **输出约束** 限制。  
  - **学习情境**：AI 被用于 **写作、代码辅助、思路生成**，但缺乏系统的指导和伦理培训。  
- **政策建议**：推动 **“人本、跨语言、情境感知”** 的本土化 AI 研发，以实现 **公平、包容的数字学习环境**。  

### 10. 《A Review of Generative AI in Computer Science Education: Challenges and Opportunities in Accuracy, Authenticity, and Assessment》  
- **文献综述**：系统梳理 **ChatGPT、Claude 等** 在计算机科学课堂的使用，聚焦 **准确性、真实性、评估** 三大维度。  
- **主要结论**：  
  - **优势**：提升作业完成效率、激发创意、提供即时答疑。  
  - **风险**：**幻觉（hallucinations）**、错误传播、算法偏见、学术不端界限模糊。  
  - **对策**：采用 **“人机混合评估”**、建立 **偏见检测框架**、强化 **AI 素养教育**。  
- **未来方向**：研发 **精准度更高、可解释性更强、适配教学目标的生成模型**，并构建 **可公开共享的评估数据集**。  

#### 共同亮点与差异  
- **共性**：两篇均围绕 **生成式 AI 在教育场景的机会与挑战**，提出 **“技术+制度”** 双管齐下的治理思路。  
- **差异**：  
  - **[3]** 强调 **跨境使用障碍、政策环境** 对学生行为的影响，提供 **一手访谈数据**。  
  - **[12]** 更侧重 **教学评估体系** 与 **学术诚信**，以 **文献回顾** 为主，提出 **混合评估模型** 的实践建议。  

---

## 五、算法公平性与方法论严谨性  

### 11. 《hyperFA*IR: A hypergeometric approach to fair rankings with finite candidate pool》  
- **技术创新**：将 **超几何分布（hypergeometric distribution）** 用于 **排名公平度量**，克服传统 **二项模型（binomial）** 在**有限候选池**（不放回抽样）情境下的偏差。  
- **实现**：提出 **Monte Carlo** 算法，在不进行繁复的参数调优情况下快速检测 **top‑k** 排名是否违背公平约束。通过 **权重引入** 可实现 **affirmative action**。  
- **实验**：在模拟数据和公开的 **招聘/推荐** 数据集上验证，相比二项模型，**误判率下降 30%+**，对小群体的公平性提升更为显著。  

### 12. 《Rigor in AI: Doing Rigorous AI Work Requires a Broader, Responsible AI‑Informed Conception of Rigor》  
- **核心主张**：传统的 **methodological rigor**（数学、统计、计算实现）不足以保证 AI 研究的可信度。提出 **六维严谨框架**：  
  1. **Methodological rigor**（已知）  
  2. **Epistemic rigor**（课题背后的知识体系）  
  3. **Normative rigor**（价值观、社区规范）  
  4. **Conceptual rigor**（概念清晰度）  
  5. **Reporting rigor**（报告完整性）  
  6. **Interpretative rigor**（推论可靠性）  
- **价值**：为 **AI 研究者、政策制定者、媒体** 提供统一的 **语言与评估标准**，推动 **负责任 AI** 与 **研究可重复性** 的深度融合。  

### 13. 《Computational Studies in Influencer Marketing: A Systematic Literature Review》  
- **方法**：基于 **PRISMA** 模型，对 **69 篇** 计算化影响者营销研究进行系统综述。  
- **识别出的四大主题**：  
  1. **Influencer identification & characterisation**  
  2. **Advertising strategies & engagement**  
  3. **Sponsored content analysis & discovery**  
  4. **Fairness**（唯一涉及
