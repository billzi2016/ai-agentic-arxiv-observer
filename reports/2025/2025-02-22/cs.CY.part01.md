# 2025-02-22 · cs.CY · Part 1/1

> 论文数：6 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑02‑22 cs.CY（Computers and Society）研究动态报告  

## 一、当日研究热点概览  

本日共收录 6 篇论文，围绕 **人工智能伦理治理、法律合规、模型安全评估以及 AI 在公共与行业场景的社会影响** 四大主题展开。  

| 热点方向 | 涉及论文 | 主要议题 |
|----------|----------|----------|
| **数据伦理与去殖民化** | ① “African Data Ethics: A Discursive Framework for Black Decolonial Data Science” | 提出面向萨哈拉以南非洲（SSA）的数据伦理框架，凸显权力不对称、数据自决、社区主义等六大原则。 |
| **AI 法律与版权** | ② “Interrogating LLM design under a fair learning doctrine” | 从模型训练过程的结构视角出发，引入“公平学习”（fair learning）概念，探讨大语言模型（LLM）在版权法下的记忆行为及其法律评估标准。 |
| **跨模态模型安全** | ③ “A Framework for Evaluating Vision‑Language Model Safety: Building Trust in AI for Public Sector Applications” | 构建面向公共部门的视觉‑语言模型（VLM）安全评估框架，提出噪声/对抗攻击实验及 **Vulnerability Score** 综合指标。 |
| **AI 生成内容的社会影响** | ④ “Exploring AI Writers: Technology, Impact, and Future Prospects” | 系统调查 AI 写作工具在新闻、金融、体育等创意领域的实际能力、行业冲击以及作者身份与版权等伦理争议。 |
| **行业宏观动态建模** | ⑤ “Examining the Dynamics of Local and Transfer Passenger Share Patterns in Air Transportation” | 采用时间序列聚类分析 3900+ 美国内航 OD 对的 **local share** 变化，揭示宏观经济、低成本航空等因素对客运结构的同步影响。 |
| **AI 法规实施的学术贡献** | ⑥ “ADAPT Centre Contribution on Implementation of the EU AI Act and Fundamental Right Protection” | ADAPT Centre 向爱尔兰 DE​TE 提交的针对 EU AI Act 的技术与人权保护建议，展示学术界对政策落地的直接参与。 |

从整体来看，**“从技术输出到训练过程、从模型安全到制度治理”的全链路审视正在成为本领域的显著趋势**，并且 **跨学科方法（法律、社会学、数据科学）与实证实验相结合** 已成为主流研究路径。

---

## 二、代表性工作深度解读  

### 1️⃣ African Data Ethics: A Discursive Framework for Black Decolonial Data Science  

- **研究动机**：全球数据伦理正从单一视角转向多元化，尤其需要把“全球多数”（Global Majority）尤其是 SSA 的声音纳入，以抵消数据殖民与反黑人（anti‑blackness）现象。  
- **方法**：对 50 份跨学科文献（政策报告、学术论文、社区手册等）进行 **主题分析（thematic analysis）**，提炼概念并归纳出六大原则：  
  1. **Challenge Power Asymmetries**（挑战权力不对称）  
  2. **Assert Data Self‑Determination**（宣示数据自决）  
  3. **Invest in Local Data Institutions & Infrastructures**（投资本土数据机构与基础设施）  
  4. **Utilize Communalist Practices**（运用社区主义实践）  
  5. **Center Communities on the Margins**（聚焦边缘社区）  
  6. **Uphold Common Good**（维护公共利益）  
- **比较研究**：同七个已有的特例主义（particularist）数据伦理框架进行概念覆盖度比对，发现虽在价值取向上大体相同，但在解释与落地机制上出现显著分歧。  
- **价值主张**：框架不仅是概念集合，更提供 **操作性（operational）** 的实践指引，帮助 SSA 成为负责数据科学的“关键节点”。  
- **对非专业读者的科普**：可以将其想象为一套“数据权利宣言”，类似于《世界人权宣言》，但专门针对数据的收集、使用与治理，确保非洲社区能够掌握自己的数据，防止外来企业或政府把数据当作“资源”随意掠夺。

### 2️⃣ Interrogating LLM design under a fair learning doctrine  

- **研究缺口**：当前关于 LLM 与版权争议大多停留在“输出相似度”层面，即比较模型生成文本与训练语料的相似程度。这种 **行为（behavioral）** 视角难以用算法客观界定“实质相似”。  
- **核心概念**：提出 **“公平学习”（fair learning）**——判断模型在训练过程中的任何决策（如数据筛选、抽样、微调等）是否导致了 **记忆（memorization）** 的显著增加。  
- **技术手段**：以开源 LLM **Pythia** 为案例，使用 **因果分析（causal analysis）** 与 **相关性分析（correlational analysis）** 检测不同训练阶段、不同数据子集对模型记忆行为的影响。  
- **法律贡献**：构建一个 **法律标准（legal standard）**，帮助法官在版权诉讼中评估“公平学习”是否达标，从而在判决时兼顾创作者权益与技术发展。  
- **未来展望**：主张将该标准进一步规则化（rule‑like），并与外部技术指南（如机器学习可解释性指南）结合，使其更具可操作性。  
- **科普解释**：想象一本书在出版前需要经过“编辑审查”，如果编辑在挑选章节时把原文直接复制进去，出版社就会被指责侵犯版权。该论文把这种“编辑审查”搬到 LLM 训练上，提出一种“公平编辑”原则，帮助司法机关判断模型是否“偷了别人的话”。

### 3️⃣ A Framework for Evaluating Vision‑Language Model Safety  

- **应用场景**：公共部门（如政府部门的智慧城市监控、灾害应急信息系统）正逐渐采用 **Vision‑Language Models (VLMs)**，但其安全性直接关系到公共安全与舆论导向。  
- **实验设计**：  
  - **噪声攻击**：分别在输入图像上叠加 **Gaussian、salt‑and‑pepper、uniform** 随机噪声，测算模型误分类阈值。  
  - **对抗攻击**：生成 **复合噪声补丁（composite noise patches）** 与 **显著性模式（saliency patterns）**，并与 **Fast Gradient Sign Method (FGSM)** 对比，以评估哪种攻击更具破坏性。  
- **度量指标**：提出 **Vulnerability Score**，将**随机噪声影响**和**对抗攻击影响**加权融合，形成单一数值用于跨模型、跨任务的鲁棒性比较。  
- **实验对象**：主要评估对象为主流公开的 VLM（如 CLIP、BLIP 等），但文中未限定具体模型名称，重点在方法可复用性。  
- **公众科普**：可以把 VLM 想象成能“看图说话”的智能助手，若只在正常光照下测试，它可能在雨天、雾天或被涂鸦的路标前出现错误。该框架则像是为它装上“防摔”与“防水”两层保险，保证在各种“恶劣环境”下仍能可靠工作。

### 4️⃣ Exploring AI Writers: Technology, Impact, and Future Prospects  

- **研究范围**：从技术层面评估 AI 生成文本在 **新闻、金融、体育、自然灾害报道** 四大内容类别的表现；从行业层面探讨对 **传统媒体** 与 **学术写作** 的冲击；并对 **伦理、作者身份、版权** 等争议进行梳理。  
- **方法概览**：综合 **案例实验**（实际使用 ChatGPT、Claude、Gemini 等写作模型生成稿件）、**问卷调查**（针对媒体学专业学生的感知与接受度）以及 **文献综述**（已有的版权与作者身份争议）。  
- **主要发现**：  
  - AI 能在**时效性**（如突发灾害）上显著提升稿件产出速度；在**结构化数据**（如财经报表）上表现尤为精准。  
  - **学生态度两极化**：约 55% 表示 AI 能“解放双手”，提升效率；约 38% 担忧 “内容同质化、失业风险”。  
  - 伦理讨论聚焦 **“谁是作者（authorship）”** 与 **“作品归属（copyright）”**，尤其是当模型使用受版权保护的训练语料时。  
- **非专业解释**：把 AI 写手想象成一位“速记员”，它能把会议记录、新闻素材快速转化为完整稿件，但谁拥有这篇稿件的版权、谁该署名，就是当前需要社会共识的法律与伦理问题。

### 5️⃣ Examining the Dynamics of Local and Transfer Passenger Share Patterns in Air Transportation  

- **核心概念**：**Local share** = 本地乘客数 ÷ 总乘客数，反映航空网络中 **本地需求占比**。  
- **数据规模**：覆盖 **3900+ Origin‑Destination (O&D) 对**（美国国内航线），时间跨度跨越新冠疫情前后。  
- **方法论**：  
  - 运用 **时间序列聚类（time‑series clustering）**（包括基于距离的 K‑Shape、DTW、基于特征的层次聚类等）对每条 O&D 的 local share 轨迹进行分组。  
  - 通过 **可视化（visualization）**、**聚类评估指标（silhouette, Davies‑Bouldin）** 与 **案例分析** 验证聚类质量。  
- **发现**：  
  - **宏观力量同步效应**：经济增长、低成本航空（LCC）扩张、以及疫情冲击在不同地区的 O&D 上表现出相似的趋势转移（如局部下降后统一回升）。  
  - **模式划分**：出现 **基于幅度（magnitude）** 的分层（高/中/低 local share）以及 **基于趋势（trend）** 的分组（持续上升、波动下降、疫情期间显著跌落后恢复等）。  
- **实用价值**：为航空公司提供 **预测模型（predictive modeling）** 的特征工程参考，可用于 **网络规划、资源配置**（机位、航线频次）以及 **基础设施投资决策**。  
- **科普解释**：把每条航线的 local share 看作是“城市之间的客流温度计”。该研究帮助航空公司预测哪些城市的本地出行需求会“升温”，从而提前调配飞机和航线，提升运营弹性。

### 6️⃣ ADAPT Centre Contribution on Implementation of the EU AI Act and Fundamental Right Protection  

- **提交主体**：爱尔兰 **ADAPT Centre**（人工智能与数字技术跨学科研究中心）。  
- **文档性质**：针对 **欧盟 AI 法案（EU AI Act）** 的公开咨询（public consultation），提供技术实现建议与 **基本权利（fundamental rights）** 保护措施。  
- **核心要点**（摘要层面）：  
  - 强调 **透明度、可解释性** 与 **风险评估** 在合规系统中的关键位置。  
  - 推荐 **跨国数据治理框架** 与 **本地监管沙盒（regulatory sandboxes）**，以实验性方式验证合规技术。  
  - 提出 **“权利影响评估（rights impact assessment）”** 机制，用于在 AI 系统部署前审视对隐私、歧视、防止算法偏见等基本权利的影响。  
- **意义**：展示学术机构在 **AI 法规制定** 中的主动参与，从技术可行性角度为政策提供实证支持，促进 “法规‑技术” 双向迭代。  
- **非专业解读**：相当于让一支AI“专家团队”给政府写了一份“操作手册”，告诉政府怎样在不侵犯公民权利的前提下，让 AI 产品合法上路。

---

## 三、新颖方法与技术要点  

| 论文 | 创新方法 | 关键技术细节 | 实验/案例 |
|------|----------|--------------|------------|
| ① | **Discursive Framework**（基于主题分析的伦理框架） | 通过对 50 份跨学科文献进行编码 → 聚类 → 提炼六大原则 | 框架与七个现有特例主义框架的概念覆盖对比 |
| ② | **Fair Learning Doctrine**（结构视角的版权评估） | 将 **因果分析** 与 **相关性分析** 应用于训练日志，测量记忆度变化 | 以开源 LLM **Pythia** 为案例，验证记忆影响的可量化 |
| ③ | **Vulnerability Score**（综合安全指标） | 采用 **Gaussian / salt‑and‑pepper / uniform** 噪声 + **FGSM** 对抗噪声 → 计算误分类阈值 → 加权融合 | 在主流 VLM（CLIP、BLIP）上进行噪声/对抗实验 |
| ④ | **多维影响评估框架**（技术‑行业‑伦理三维） | 实机运行多个 AI 写作模型 → 主题新闻生成 → 问卷调查 → 版权/作者身份案例分析 | 覆盖金融、体育、自然灾害等四大新闻场景 |
| ⑤ | **时间序列聚类+可视化诊断** | 使用 **K‑Shape、DTW‑based 层次聚类** 对 3900+ O&D 的 local share 轨迹进行分组 → 可视化趋势 & 聚类质量评估 | 对比经济增长、LCC 进入、COVID‑19 三大宏观因素的同步效应 |
| ⑥ | **政策技术桥接**（学术‑政府协同） | 建议 **透明度报告、风险评估框架、权利影响评估**，并提出 **监管沙盒** 实验路径 | 作为对 EU AI Act 公共咨询的正式提交材料 |

> **技术共性**：均采用 **跨学科方法**（法律/社会学+机器学习）和 **实证实验**（案例拆解、噪声测试、聚类分析），表明 **“方法论的多元化”** 正在成为 cs.CY 研究的标配。

---

## 四、值得关注的趋势与未来展望  

1. **从“行为”到“结构”的版权与
