# 2024-11-04 · cs.HC · Part 1/1

> 论文数：28 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑11‑04 cs.HC（人机交互）当日研究动态报告  

**报告结构**  
1️⃣ 热点方向概览  
2️⃣ 代表性工作与共性分析（按研究主题划分）  
3️⃣ 新颖方法与技术亮点  
4️⃣ 值得关注的趋势与未来研究方向  

> 本报告严格基于 28 篇论文的标题与摘要撰写，未进行任何超出原文信息的猜测。所有模型、数据集、系统名称均保留英文原词，确保学术准确性。  

---

## 1️⃣ 热点方向概览

| 主题 | 涉及论文（序号） | 研究重点 |
|------|----------------|----------|
| **以弱势群体为中心的生活支持与社会融合** | 1、3、5、6、16、17、25 | 老年人自我照护、难民早期安置、政治价值在社交平台的嵌入、公共卫生中 LLM 采纳风险、难民/移民女性的技术共创、体育患者的远程医疗对话系统 |
| **沉浸式/情境感知交互技术** | 4、7、9、10、18、19、22、23 | 工业元宇宙 VR 消防演练、游戏引擎在科学可视化中的迁移、电影动画机机电、情感电振感知、青少年 AR 创作需求、XR 内容自适应布局、智能 AR 架构与上下文建模、自动驾驶车内触觉提示 |
| **AI/ML 在安全、隐私、决策支持中的应用** | 2、8、13、14、15、21、24、27 | 文本毒性检测与个性化改写（DeMod）、EEG‑BCI 对抗性鲁棒性（ABAT）、异步硬件故障排查（SplatOverflow）、社交情境下的 RAG（Social‑RAG）、多预测可视化设计、生成式 AI 在交互设计全流程的助力、在线课堂学生 disengagement 检测、EEG 身份隐私保护 |
| **方法学/评估工具与理论框架** | 11、12、26、28 | AHP 的顺序保持约束（COP）优化、AI 行为应当“挑战而非服从”概念、生成式 AI 时代的后美学、波斯语空间导航问卷翻译与验证 |

总体来看，**人本价值、情境感知、AI 可解释与隐私保护** 成为当天的三大研究热点。几乎所有工作都围绕“**技术如何更好地服务于人类真实需求、并在使用过程中体现伦理与社会价值**”展开。

---

## 2️⃣ 代表性工作与共性分析  

下面按上述四大主题逐篇展开，先概括该主题内部的共性，再对每篇论文的独特贡献进行说明。

### 2.1 以弱势群体为中心的生活支持与社会融合  

**共性**  
- **以深度访谈/参与式设计** 为主要需求捕捉手段（1、3、17）。  
- **从单一技术视角转向多维度生活/社会价值**（身体、情感、社交、精神等），并试图将这些价值转化为技术设计指引。  
- **强调“设计即介入”**：通过设计工作坊或框架帮助政策制定者、医疗工作者或技术开发者更好地理解目标群体的真实需求。  

**单篇亮点**  

| 序号 | 论文标题 | 关键贡献 | 目标场景 / 受众 |
|------|----------|----------|-----------------|
| **1** | *Self‑Care Practices in the Context of Older Adults Living Independently* | - 通过对 12 名 65 岁以上老年人的半结构化访谈，提出 **跨身体、情感、社交、休闲、精神** 五大域自我照护框架<br>- 为未来 **自我照护助理技术** 给出 **六条具体设计启示**（如支持情感慰藉、灵活的提醒机制） | 老年人独居生活、健康技术设计者 |
| **3** | *On Arrival: Challenges and Opportunities Around Early‑Stage Resettlement of Refugees in Australia* | - 使用 **照片日记 + 半结构化访谈** 捕捉新抵达难民的 **三个阶段**（即刻服务、初始定居、持续定居）<br>- 阐明 **服务链条中的信息鸿沟与情感需求**，提出针对 CSCW 研究者的 **设计概念**（如及时信息共享、情感支持网络） | 难民服务提供者、政策制定者、CSCW 研究者 |
| **5** | *Imagining Better AI‑Enabled Healthcare Futures: The Case for Care by Design* | - 通过 **设计思维** 推动 AI 与 **人本关怀** 的共生，指出 **隐私/安全** 与 **“患者沦为数据点、医生沦为聚合者”** 的风险<br>- 提出 **“Care by Design”** 框架：让患者、医护人员、社区 **共同参与 AI 系统的共创** | 医疗AI研发者、护理设计师、健康政策制定者 |
| **6** | *Affordances and Design Principles of The Political Left and Right* | - 组织 **4 场共创工作坊**（左、右、混合）让芬兰政党代表提出 **价值导向的社交媒体功能**<br>- 发现 **右倾组倾向市场化可见度、左倾组偏好开放式个人资料**，并对 **自由‑保守维度** 的细微差异进行编码 | 社交媒体平台、政策研究者 |
| **16** | *A Risk Taxonomy and Reflection Tool for Large Language Model Adoption in Public Health* | - 通过 **焦点小组**（公共卫生专家 + 受影响人群）围绕 **疫苗、阿片危机、伴侣暴力** 三大议题，构建 **四维风险分类**（个人、护理、信息生态、技术问责）<br>- 提供 **反思问题清单**，帮助公共卫生从业者在采用 LLM 前进行 **风险评估与缓解** | 公共卫生机构、LLM 产品经理 |
| **17** | *Building New Clubhouses: Bridging Refugee and Migrant Women into Technology Design and Production by Leveraging Assets* | - 两轮 **社区主导的共创工作坊** 让 **WRAMs（难民/移民女性）** 参与 **e‑textiles** 制作<br>- 提炼 **5 条策略**（资产导向、文化安全、商业可行性、组织伙伴、去中心化叙事）以建立 **“新俱乐部”** | 社区组织、STEM 教育者、技术设计研究者 |
| **25** | *MICA: Medical Intelligent Conversational Agent – How to optimize medical teleconsultations for sports patients via a conversational agent?* | - 开发 **MICA** 对话助手，实现 **病患在远程会诊前的关键信息预收集**，提升医生诊断效率<br>- 通过 **结构化问答** 帮助患者“聚焦”描述问题，降低沟通成本 | 远程体育医学、健康 AI 研发团队 |

> **共性总结**：这些工作均将 **“技术 → 生活情境 → 社会价值”** 的闭环闭合在一起，强调 **需求导向的共创**、**多维度人类福祉** 与 **负责任的技术落地**。

---

### 2.2 沉浸式/情境感知交互技术  

**共性**  
- **利用已有的游戏/渲染引擎**（Unreal Engine、AR/VR 框架）实现 **高沉浸感**、**情境自适应** 的交互原型。  
- **强调“设计指南/框架”** 而非单一系统实现，提供可复用的 **设计空间** 与 **评估方法**（用户实验、案例研究）。  
- **跨学科融合**：机械、电子、材料科学与交互设计的协同（尤其在动画机机电、触觉感知、汽车触觉预警等）。  

**单篇亮点**  

| 序号 | 论文标题 | 关键贡献 | 目标场景 |
|------|----------|----------|----------|
| **4** | *Towards the Industrial Metaverse: A Game‑Based VR Application for Fire Drill and Evacuation Training for Ships and Shipbuilding* | - 构建符合 **SOLAS** 标准的 **VR 消防演练**，采用 **游戏化关卡**（不同火势强度）<br>- 通过 **初步用户评估** 探索决策与风险评估能力提升 | 船舶建造与运营安全培训 |
| **7** | *Game Engines for Immersive Visualization: Using Unreal Engine Beyond Entertainment* | - 记录实验室从 **传统可视化工具** 向 **Unreal Engine** 迁移的 **技术考量、使用案例、挑战**<br>- 为科研可视化团队提供 **迁移路线图与实践经验** | 科学可视化实验室、交互可视化工具研发 |
| **9** | *Toward Realistic Cinema: The State of the Art in Mechatronics for Modern Animatronic* | - 回顾 **现代电影 animatronic** 中机械、电子、控制系统的最新进展<br>- 通过 **案例分析**（经典电影角色）展示 **高自由度运动与行为的实现** | 电影特效制作、机器人技术研发 |
| **10** | *Grounding Emotional Descriptions to Electrovibration Haptic Signals* | - 采集 12 位用户对 32 条 **电振感** 的自然语言描述<br>- 使用 **GPT‑3.5 Turbo** 与词向量进行 **情感/感官关键词提取 → 语义聚类 → 与触觉特征关联** 的全链路管线<br>- 为后续 **情感触觉模型** 打下数据与方法基础 | 触觉交互设计、情感化 HCI |
| **18** | *Understanding Young People's Creative Goals with Augmented Reality* | - 通过 **8 场工作坊**（阿根廷、美国）收集 17 位青少年的 AR 创作需求<br>- 抽象出 **4 大创作动机**：叙事融合、可视化痕迹、社交邀请、信息不对称学习<br>- 给出 **面向青少年的 AR 授权工具设计指引** | 青少年 AR 创作平台、教育技术 |
| **19** | *Towards Context‑Aware Adaptation in Extended Reality: A Design Space for XR Interfaces and an Adaptive Placement Strategy* | - 提炼 **XR 界面设计空间**（呈现层、交互层、参考系等）<br>- 提出 **Environment‑referenced**（基于环境中相关中介物体的）自适应放置策略，配合 **Hybrid FoR**（混合参考框架）<br>- 通过 **4 种情境实验** 验证 **任务效率、准确性、可用性** 的提升 | XR 应用开发者、交互设计师 |
| **22** | *Towards Intelligent Augmented Reality (iAR): A Taxonomy of Context, an Architecture for iAR, and an Empirical Study* | - 构建 **iAR 上下文感知的 taxonomy**（感官、任务、环境、用户状态等）<br>- 提出 **iAR 系统架构**（感知层、推理层、适配层）<br>- 通过 **情境切换实验** 收集用户行为数据，形成 **首批 iAR 训练集** | iAR 开发平台、上下文感知研究 |
| **23** | *Nudge: Haptic Pre‑Cueing to Communicate Automotive Intent* | - 设计 **3 种触觉预提示原型** 用于自动驾驶车辆向乘客传递 **即将执行的操作**（加速、转向、停车）<br>- 采用 **Wizard‑of‑Oz** 实验验证 **不干扰驾驶任务的前提下提升感知** | 自动驾驶车内 HCI、触觉交互 |

> **共性总结**：这些工作在 **“沉浸感 + 情境感知”** 的交叉点上展开，提供 **可迁移的框架、设计空间或技术管线**，为工业、教育、娱乐、交通等领域的下一代交互系统奠定基础。

---

### 2.3 AI/ML 在安全、隐私、决策支持中的应用  

**共性**  
- **多模态或文本的可解释性**（DeMod、Social‑RAG）以及 **对抗性/隐私防护**（ABAT、User‑wise Perturbations）成为主要技术挑战。  
- **系统化的需求调研**（毒性审查、硬件排障、学生 disengagement）驱动 **端到端工具原型** 的构建。  
- **评估方式从离线指标向真实工作流（如微信群、远程维修）迁移**，强调 **可用性与实际效能**。  

**单篇亮点**  

| 序号 | 论文标题 | 关键贡献 | 目标场景 |
|------|----------|----------|----------|
| **2** | *DeMod: A Holistic Tool with Explainable Detection and Personalized Modification for Toxicity Censorship* | - 基于 **ChatGPT** 构建检测 + 解释 + 内容修改三位一体的 **DeMod** 系统<br>- 通过需求调研得出 **“解释性检测”和“个性化改写”** 为用户关键需求<br>- 35 位微博用户实验表明 **功能丰富、检测准确、易用性高** | 社交平台内容审查、社区治理 |
| **8** | *Alignment‑Based Adversarial Training (ABAT) for Improving the Robustness and Accuracy of EEG‑Based BCIs* | - 将 **EEG 数据对齐**（跨域分布校正）与 **对抗训练** 结合，提升 **分类准确率** 与 **对抗鲁棒性**<br>- 在 **5 大 EEG 数据集**、3 类 CNN
