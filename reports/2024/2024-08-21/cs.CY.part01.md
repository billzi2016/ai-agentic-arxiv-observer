# 2024-08-21 · cs.CY · Part 1/1

> 论文数：8 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑08‑21  cs.CY（计算与社会）研究动态报告**  
（共 8 篇最新论文，覆盖 AI 伦理、可持续合规、教育智能化、沉浸式行为测量、疫情仿真与碳排放评估等前沿议题）

---

## Ⅰ. 当日研究热点概览

| 热点方向 | 代表论文 | 关键技术/概念 | 应用场景 |
|----------|----------|--------------|----------|
| AI 伦理与透明度 | 【1】Gender Bias Evaluation in Text‑to‑Image Generation、【6】Why am I Still Seeing This | 偏见评估指标、Few‑shot LLM、解释性广告控制 | 文本‑图像生成、社交媒体广告 |
| LLM 跨域落地 | 【2】EU Taxonomy for BPM、【3】ChatGLM for Question Generation、【7】Historical KG Construction、【8】Complex Assembly Embedding | Few‑shot学习、Prompt Engineering、LLM‑驱动实体/关系抽取、属性图嵌入 | 可持续业务流程、教育测评、数字人文、企业 Scope 3 碳核算 |
| 沉浸式行为测量 | 【4】Pedestrian Stress in VR | VR+GSR（Electrodermal Activity）监测、混合效应模型 | 城市道路设计、交通安全 |
| 室内空气传播仿真 | 【5】VIRIS | 基于 topologicpy 的 Agent‑Based 模型、快速空间‑时间风险预测 | 课堂、商超、养老院的防疫决策 |

整体来看，**“大型语言模型 (LLM) 与可解释/可审计 AI”** 继续渗透到社会治理、教育、企业可持续性等多个层面；与此同时，**沉浸式实验平台和高效仿真工具** 为政策制定提供了更细粒度的行为与传染风险数据。

---

## Ⅱ. 主题一：AI 伦理、偏见与透明度

### 1. 代表性工作一 – 《Gender Bias Evaluation in Text‑to‑Image Generation: A Survey》  

- **核心贡献**：系统梳理了近一年针对文本‑图像生成模型（尤其是 **Stable Diffusion** 与 **DALL‑E 2**）的性别偏见评估工作。  
- **评估框架**：从 **bias evaluation setup**（数据集、prompt 设计）、**bias evaluation metrics**（出现比例、对比偏差、重现率）到 **findings & trends**（模型倾向于把 “software developer”、 “computer scientist” 等职业描述生成为男性形象）。  
- **挑战指明**：缺乏统一的偏见度量标准、与图像质量指标（如 FID、IS）不兼容，且多数现有研究仅关注性别或肤色，未覆盖年龄、文化等交叉属性。  
- **未来指路**：呼吁构建多维度、跨模态的 bias benchmark，结合 **CLIP** 的文本‑图像对齐能力进行更细粒度的偏差检测。

### 2. 代表性工作二 – 《Why am I Still Seeing This: Measuring the Effectiveness Of Ad Controls and Explanations in AI‑Mediated Ad Targeting Systems》  

- **核心贡献**：首次在大规模真实用户实验中检验 Meta “See less” 控制与广告解释的实际效能。  
- **实验设计**：随机分配用户对 **Body Weight Control** 与 **Parenting** 两类主题执行 “See less”，收集干预前后展示的广告及系统提供的 **targeting explanations**。  
- **主要发现**：  
  - “See less” 并未显著降低相应主题的广告曝光，且对某些人口统计学子群（如年龄、性别）效果更差。  
  - 超过 70% 的本地广告解释未提及任何 **location‑specific** 定向因素，导致用户难以理解为何仍收到相同主题的广告。  
- **根因分析**：AI‑mediated 定向在内部使用 **大规模预训练模型** 自动生成受众匹配，现有的透明度工具（基于显式特征）无法追溯模型内部决策路径。  
- **启示**：需要 **可解释 AI** 的新方法（如模型内部 attention 可视化、因果解释模型）来配合平台级的用户控制机制。

### 3. 共同点与差异  

| 维度 | 【1】性别偏见评估 | 【6】广告控制评估 |
|------|-------------------|-------------------|
| 研究对象 | **文本‑图像生成**（视觉内容） | **广告推荐**（信息流） |
| 评估方式 | 文献综述 + 实证实验（bias metrics） | 大规模随机实验 + 统计分析 |
| 数据来源 | 固定 Prompt + 公开模型输出 | 实际用户浏览日志 + Meta 提供的解释 |
| 主要结论 | 偏见普遍且评估体系不成熟 | 控制与解释在 AI‑mediated 场景下失效 |
| 共性 | 均揭示 **AI 系统在迁移到高度自动化后**，传统的 **人为可控/可解释手段** 难以发挥作用。 | — |
| 差异 | 偏见关注 **社会公平**，强调 **模型训练/数据**；<br>广告控制关注 **用户自主权** 与 **平台透明度**，强调 **后置调节**。 |

### 4. 趋势洞察  

- **评估标准化** 正在形成需求：从单一偏见维度向 **多属性、多模态** 的 bias benchmark 转变。  
- **透明度工具** 必须渗透到 **模型内部**，仅靠 UI 层面的解释已不足以满足监管与用户需求。  
- **监管议程**（欧盟 AI 法规、美国 FTC 指导）可能在近期对 **Bias Auditing** 与 **Ad Explainability** 设立强制性技术要求。

---

## Ⅲ. 主题二：LLM 在业务、教育、文化遗产与碳排放评估中的跨域落地

### 1. 《Unlocking Sustainability Compliance: Characterizing the EU Taxonomy for Business Process Management》

- **任务**：将 **EU Taxonomy** 的可持续性约束转化为 **业务过程合规检测**（conformance checking）。  
- **方法**：  
  1. 使用 **few‑shot prompting** 让大型语言模型（LLM）把法规条文映射到 **过程维度**（如资源使用、排放、能源来源）。  
  2. 生成结构化约束规则后，结合 **事件日志**（process mining）进行数据驱动的合规验证。  
- **实验**：在能源、制造、交通三大行业的真实业务日志中，约 **70%** 的 Taxonomy 约束可被成功抽取并用于检查。  
- **意义**：为企业提供 **自动化、可扩展** 的可持续报告前置工具，降低手工审计成本。

### 2. 《Research on the Application of Large Language Models in Automatic Question Generation: A Case Study of ChatGLM in the Context of High School Information Technology Curriculum》

- **任务**：让 **ChatGLM** 自动生成符合高中信息技术课程标准的试题。  
- **关键技术**：  
  - 通过 **Prompt Engineering**（示例‑plus‑constraint 提示）引导模型产出多样化题型（选择、填空、编程）。  
  - 采用 **四维评分体系**（Hitting、Fitting、Clarity、Willingness）由学科专家进行人工评审。  
- **结果**：ChatGLM 在 **Clarity** 与教师 **Willingness** 两项显著优于人工出题，其他两项与人工差异不显著。  
- **启示**：LLM 可在 **教育评测** 中承担“草稿生成”角色，降低教师负担；仍需在 **命题契合度**（Fit）上进行微调。

### 3. 《Automatic knowledge‑graph creation from historical documents: The Chilean dictatorship as a case study》

- **任务**：从 1973‑1990 年间的智利独裁时期史料中自动构建 **知识图谱 (KG)**。  
- **技术路线**：  
  1. 以 **LLM（如 GPT‑4/Claude）** 为核心进行 **实体/关系抽取**。  
  2. 引入 **四类实体、七类关系** 的简易本体（ontology）约束，防止 **hallucination**。  
  3. 通过 **实体对齐 / 消歧** 生成最终图谱。  
- **评估**：相较于人工金标准，自动 KG 在 **实体召回** 上达 **≈85%**，未识别的实体大多因 **粒度差异**（细节层级）而非模型失误。  
- **价值**：展示 LLM 在 **数字人文** 领域的可行性，为历史研究提供快速结构化工具。

### 4. 《Representation Learning of Complex Assemblies, An Effort to Improve Corporate Scope 3 Emissions Calculation》

- **任务**：为企业的 **Scope 3（供应链）碳排放** 估算提供更精准的 **部件替代识别**。  
- **方法创新**：  
  - **半监督学习框架**：利用 **BOM（Bill of Materials）** 与少量已标注的 **qualified substitutes**。  
  - 构建 **Machine Knowledge Graph (MKG)** 表示部件属性（形状、功能、性能），并采用 **属性图嵌入**（Attributed Graph Embedding）进行向量化。  
  - 引入 **biased negative sampling**（基于属性差异的负例生成）提升训练有效性。  
- **实验**：在电子硬件子组件上，模型在 **Top‑5 替代召回率** 上比现有公开基线提升 **≈12%**，且对新部件的泛化更稳健。  
- **意义**：为 **pLCA（过程生命周期分析）** 引入机器学习驱动的 **数据补全** 与 **相似部件检索**，解决了数据稀缺导致的碳核算误差。

### 5. 共同特征与差异

| 维度 | 业务合规（2） | 教育问答（3） | 历史 KG（7） | 碳排放图谱（8） |
|------|---------------|--------------|--------------|----------------|
| 主体模型 | LLM（few‑shot） | ChatGLM（指令微调） | LLM（抽取 + 本体约束） | 图神经网络 + LLM（实体抽取） |
| 数据来源 | 法规文本 + 业务日志 | 课程大纲 + 教师示例 | 原始历史文献 | BOM + 部件替代标注 |
| 关键技术 | Prompt → 约束映射 | Prompt Engineering → 多维评估 | Ontology 约束 → 消歧 | Attributed Graph Embedding + Biased Negative Sampling |
| 评估方式 | 合规率、覆盖率 | 人工评分（四维） | Gold KG 对比（召回/精确） | 替代召回率、跨域泛化 |
| 共同点 | **LLM** 作为 **知识抽取/规则生成** 的核心引擎；均关注 **可解释/可审计** 的输出（约束规则、题目质量、KG 结构、部件相似度）。 | — |
| 差异 | 2 侧重 **监管合规**，输出为 **可审计规则**；<br>3 侧重 **生成质量**，偏重 **语言流畅度**；<br>7 侧重 **结构化历史事实**，关注 **防止幻觉**；<br>8 侧重 **向量相似性** 与 **碳排放模型** 的 **业务嵌入**。 |

### 6. 趋势洞察

- **LLM+领域本体** 的组合正在成为 **跨行业知识抽取** 的标准化路径：先用大模型产生候选，再用轻量本体、约束或少量标注进行校正。  
- **半监督/少样本学习** 被视为解决 **标注成本高**（教育题目、碳排放替代、历史文献） 的关键；few‑shot prompting 与 biased negative sampling 展示了可行性。  
- **透明度与可审计性** 仍是落地瓶颈：尤其在合规（EU Taxonomy）与碳核算（Scope 3）场景，模型输出必须映射到 **可解释规则/图结构**，否则难以被审计机构接受。  

---

## Ⅳ. 主题三：沉浸式实验与行为测量

### 《Decoding Pedestrian Stress on Urban Streets using Electrodermal Activity Monitoring in Virtual Immersive Reality》

- **实验平台**：基于 **VR**（两向道路、无信号灯）构建的沉浸式行人过街情境。  
- **生理采集**：使用 **Galvanic Skin Response (GSR)** 传感器记录 **Electrodermal Activity (EDA)**，反映交叉时的情绪唤醒（arousal）。  
- **样本规模**：**171** 名参与者（年龄 18‑65），覆盖不同性别、教育背景。  
- **统计模型**：**混合效应模型**（Mixed Effects Model）评估 **社会人口变量、社会影响、车辆技术、环境、道路设计、交通变量** 对 EDA 的影响。  
- **关键发现**：  
  1. **街道中线隔离带**（median）显著降低过街压力。  
  2. **年轻组（18‑24）** 相比 **中老年组（55‑65）** 更平静。  
  3. 虚拟行人的 **冒险型人格** 使 EDA 上升。  
  4. **等待状态**（人行道）比实际跨步时压力低。  
  5. **事故恐惧** 与 **真实事故
