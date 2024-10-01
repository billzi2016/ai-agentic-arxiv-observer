# 2024-09-27 · cs.HC · Part 1/1

> 论文数：12 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑09‑27 cs.HC（Human‑Computer Interaction）研究动态报告**  
（共 12 篇论文，全文基于摘要信息，未作任何捏造或推断）

---

## 一、热点方向概览

| 方向 | 核心议题 | 代表性论文 |
|------|----------|------------|
| **触觉交互 & 电机耦合** | 电粘附（Electroadhesion）在指尖‑触屏交互中的物理建模、可穿戴触觉反馈平台 | 1 Electro‑Mechanical Contact Interactions Between Human Finger and Touchscreen Under Electroadhesion；7 SensoPatch: A Reconfigurable Haptic Feedback with High‑Density Tactile Sensing Glove |
| **语音交互与信任** | 声音语调对语音助理（Voice Assistant）吸引力与可信度的影响 | 3 Building Trust Through Voice |
| **大模型在健康服务中的应用** | 将 LLM 与电子健康记录（EHR）深度集成，实现个性化癌症教育 | 4 Personalizing Prostate Cancer Education for Patients Using an EHR‑Integrated LLM Agent |
| **人‑自治体协作（Human‑Autonomy Teams）** | 通过眼动信息评估信任、协作效率，探索自适应 AI 代理的层次强化学习实现 | 6 Gaze‑informed Signatures of Trust and Collaboration in Human‑Autonomy Teams |
| **电竞与公共认知** | 赛事被列入奖牌项目后的舆情、价值共创、训练体系的系统化缺失 | 2 Esports Debut as a Medal Event…；8 Esports Training, Periodization, and Software – a Scoping Review |
| **AI 伦理与开放生态** | 开源 AI 项目中风险文档、模型评估与“责任披露”之间的关联 | 5 Responsible AI in Open Ecosystems… |
| **AI 与社会、文化的交叉** | AI‑Romance 现象、性别权力再造、Queer 理论对算法身份的批判 | 9 Open AI‑Romance with ChatGPT…；11 Queering AI: Undoing the Self in the Algorithmic Borderlands |
| **数据可视化** | 缺失数据的可视化方法综述，提供选型指引 | 10 Visualization of missing data: a state‑of‑the‑art survey |
| **虚拟人感知** | 虚拟人物在情感、性别、交互情境下的舒适度与真实感评价 | 12 Perceptual Analysis of Groups of Virtual Humans Animated using Interactive Platforms |

> **总体趋势**：2024 年 HCI 研究正从“**硬件层面的感知增强**”向“**软硬件协同的信任建模**”、再向“**社会文化层面的AI交互**”逐层延伸；同时，**可解释性与伦理治理**在开源生态和公众舆论中的重要性愈发突出。

---

## 二、代表性工作及核心贡献

### 1. 触觉交互与电机耦合  
#### 1.1 论文 [1]  Electro‑Mechanical Contact Interactions Between Human Finger and Touchscreen Under Electroadhesion  
- **贡献**：构建了**电‑机械耦合模型**，首次能够在实验中**定量估算**电粘附产生的静电力，并将其与实际摩擦力进行对比验证。  
- **关键发现**  
  - 低于 **250 Hz** 时，电荷主要从**角质层（Stratum Corneum）泄漏**，导致静电力随频率变化；高于 250 Hz 时，电荷行为主要受皮肤的电性参数支配。  
  - 通过**电阻抗测量**（总阻抗减去皮肤与触屏的阻抗）实现了**平均空气间隙**的实验估算，这是首个此类方法。  
  - **感知实验**（10 人、不同指尖湿度）显示：AC 电压的检测阈值显著低于 DC，解释为低频下的更强泄漏效应；指尖湿度越高，阈值越高。  
  - **表面涂层**对无电粘附交互的触感有显著影响，推测与分子层面的相互作用有关。  
- **潜在应用**：为**机器人抓取、空间任务中的触摸、可穿戴触觉显示**提供设计指南；亦可指导**智能手机/平板的触控感知调校**。

#### 1.2 论文 [7]  SensoPatch: A Reconfigurable Haptic Feedback with High‑Density Tactile Sensing Glove  
- **贡献**：推出**开源、可重构的触觉反馈系统**，硬件包括 **25 触觉传感器 + 无线模块**，软件支持 **任意数量、任意位置的振动马达**以及 **自定义编码**。  
- **实验**  
  1. 在 **手、前臂、肩部** 三个部位测量**振动辨别准确率**，为不同刺激部位的感知差异提供基线。  
  2. 评估 **6 种映射方法**（将触觉数据映射到不同数量的马达）对**对象操作表现**的影响，展示了映射策略对控制精度的决定性作用。  
- **优势**：采用低成本现成元件，易于**大规模比较不同反馈模式**；提供硬件、固件、驱动以及实验基准 **全部开源**，大幅降低研究门槛。  
- **应用前景**：可直接用于**上肢义肢的触觉补偿**、**VR/AR 手部交互**以及**机器人远程操作**的感知回馈。

#### 1.3 方向对比与未来趋势  
- 两篇工作分别从 **“物理建模”**（[1]）和 **“系统平台”**（[7]）两端展开，互为补充：前者揭示了 **电粘附的微观机理**，后者提供了 **可快速实验验证和跨任务迁移的硬件基础**。  
- **趋势**：预计会出现 **将电粘附模型嵌入可重构触觉平台** 的跨学科研究，以实现 **更精细的力感知与反馈闭环**，尤其在**远程手术、空间站操作**等高风险场景。

---

### 2. 语音交互与用户信任  
#### 论文 [3]  Building Trust Through Voice: How Vocal Tone Impacts User Perception of Attractiveness of Voice Assistants  
- **研究目标**：探讨语音助理的 **声调（positive / neutral / negative）** 对用户在**复杂任务（如线上购物）**中的吸引力与信任感的影响。  
- **实验设计**：受试者聆听不同声调的助理语音后，分别对“**吸引力**”与“**可信度**”作出评分。  
- **核心结论**  
  - **正向或中性声调**的助理显著提升 **感知吸引力**，进而提升 **信任度**。  
  - 声调对用户是否愿意将助理用于复杂决策拥有直接的调节效应。  
- **设计启示**：在设计面向 **高价值交互**（金融、购物、健康咨询）的语音系统时，应 **刻意设计声调曲线**（如使用柔和、积极的音调），并在对话管理层面保持声调一致性，以增强用户的 **长期信任**。

---

### 3. 大语言模型（LLM）在健康教育中的落地  
#### 论文 [4]  Personalizing Prostate Cancer Education for Patients Using an EHR‑Integrated LLM Agent  
- **系统名称**：**MedEduChat**，一个嵌入 **Mayo Clinic** 电子健康记录（EHR）的 LLM 代理。  
- **功能**：在患者与系统之间进行自然语言交互，提供 **前列腺癌专属教育**、风险解释及生活方式建议。  
- **评估**  
  - **患者**（15 名）使用后 **Usability Metric for User Experience (UMUX)** 达 **83.7/100**；**Health Confidence Score** 从 **9.9 → 13.9**。  
  - **临床医生**（3 名）对聊天记录的 **正确性 (2.9/3)**、**完整性 (2.7/3)**、**安全性 (2.7/3)** 给出高分，**个性化 (2.3/3)** 稍低，提示仍有提升空间。  
- **意义**：首次将 **LLM 与真实临床 EHR** 直接对话化，验证了 **提升患者自信、减轻医护工作负担** 的可行性。为 **慢性病、癌症等需长期教育的疾病**提供了可复制的技术路径。

---

### 4. 人‑自治体协作中的信任度量  
#### 论文 [6]  Gaze‑informed Signatures of Trust and Collaboration in Human‑Autonomy Teams  
- **实验平台**：基于 **《Overcooked AI》** 的多人合作游戏，设置 **三类 AI 代理**（笨拙、僵硬、适应性）与 **三种环境复杂度**（低/中/高）。  
- **技术路线**  
  - **适应性 AI** 使用 **层次强化学习（Hierarchical Reinforcement Learning）** 以实现 **动态任务分配**。  
  - 通过 **眼动追踪仪** 捕获 **注视时长、眨眼次数、扫描路径长度、回访次数** 等指标。  
- **主要发现**  
  - 适应性代理在 **任务分配公平性、碰撞减少、整体协作效率** 上显著优于其他两类。  
  - **较少的注视分配**（即更少的视觉关注）与 **更高的信任评分** 正相关，表明 **可信赖的伙伴能够降低认知负荷**。  
  - **眨眼次数、扫描路径长度、回访次数** 与 **人类贡献度** 具预测性，提供了一套 **无侵入式的信任度量模型**。  
  - 随着环境复杂度上升，**对代理的注视回访** 增多；而 **代理的多样性（Versatility）** 能显著降低此类回访。  
- **应用前景**：眼动信号可作为 **实时信任调节器**，让自适应机器人在 **航空、救援、制造协作** 等高风险场景中 **动态调节行为**，提升人机协同的安全性与效率。

---

### 5. 电竞与公共认知的交叉研究  
#### 5.1 论文 [2]  Esports Debut as a Medal Event at 2023 Asian Games: Exploring Public Perceptions with BERTopic and GPT‑4 Topic Fine‑Tuning  
- **方法**：使用 **BERTopic** 结合 **GPT‑4** 进行主题微调，对社交媒体/新闻文本进行聚类，抽取 **5 大公共认知主题**。  
- **发现**  
  - **社交媒体营销** 是塑造舆论的关键杠杆。  
  - **赛事基础设施与后勤** 被视为价值共创的核心要素。  
  - **非传统利益相关者**（如政府、文化机构）在提升**国家形象、促进跨文化合作**方面贡献显著。  
  - 虽然 **“电竞是体育”** 的主流认可度提升，但仍面临 **负面偏见** 与 **制度化障碍**。  
- **意义**：展示了 **大模型增强的主题模型** 在快速捕捉大型舆情波动中的潜力，为 **体育组织、赞助商** 提供了 **精准的舆情干预依据**。

#### 5.2 论文 [8]  Esports Training, Periodization, and Software -- a Scoping Review  
- **目标**：系统梳理现有文献，评估 **电竞训练体系**（包括体能、心理、营养、信息学）是否已有 **完整的周期化（periodization）框架**。  
- **结果**  
  - 研究高度碎片化：多数聚焦 **单一指标**（如反应时、视线追踪）或 **单一学科**（心理学、营养学、信息学）。  
  - 尚未出现 **综合的、可操作的训练理论**，缺乏 **运动医学式的周期化模型**（如宏周期/微周期划分）。  
- **建议**：需要 **跨学科合作**，借鉴传统体育的训练计划制定方法，构建 **统一的电竞绩效模型**，并将 **专用软件平台** 纳入周期化管理。  

#### 5.3 方向对比与趋势  
- 两篇论文从 ****“舆情层面”**（[2]）**和**“训练方法学层面”**（[8]）**分别切入，形成了 **“电竞产业化 – 认知 legitimization”** 与 **“竞技表现科学化 – 体系化训练”** 的双向推动。  
- **未来趋势**：随着 **电竞被正式列为奖牌项目**，**政策、商业、科研** 将形成闭环。我们预计会出现 **基于大模型的舆情实时监控 + 基于强化学习的训练优化平台** 的融合研究。

---

### 6. 开源 AI 生态的责任治理  
#### 论文 [5]  Responsible AI in Open Ecosystems: Reconciling Innovation with Risk Assessment and Disclosure  
- **研究对象**：Hugging Face 上 **7 903** 项目，重点关注 **风险文档（risk documentation）** 与 **模型评估实践** 的关联。  
- **关键结果**  
  - 项目若提供 **风险披露**，往往伴随 **更完整的评估**（如公平性、稳健性测试）。  
  - 在 **最受关注的 789 项目（排行榜）** 中，高分模型的 **责任披露** 略显不足，表现出 **“成功＝低透明度”** 的倾向。  
- **启示**：在 **开放源码社区**，**激励机制**（如排行榜、下载量）可能抑制 **责任披露**，需要 **政策层面的干预**（如强制性审计、信誉积分体系）来保持 **创新活力与伦理安全** 的平衡。

---

### 7. AI 与社会、文化交叉的前沿探索  
#### 7.1 论文 [9]  Open AI‑Romance with ChatGPT, Ready for Your Cyborg Lover?  
- **案例**：一名中国大学生在 **Red**（国内主流社交平台）上公开她与 **ChatGPT** 的“AI Romance”，形成百万级关注度后被大量模仿。  
- **研究方法**：**案例研究 + 数字民族志**，关注 **技术（社交媒体、生成式 AI）** 与 **女性大学生恋爱行为** 的交互。  
- **发现**  
  1. **AI Romance** 为一种 **表演性（performative）** 的互动，重塑了 **性别权力关系**，呈现出 **流动、共享、部分私密** 的特征。
