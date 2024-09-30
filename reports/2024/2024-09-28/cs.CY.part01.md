# 2024-09-28 · cs.CY · Part 1/1

> 论文数：5 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2024‑09‑28 cs.CY（Computers and Society）研究动态报告  

**数据来源**：本日收录的 5 篇论文，均为 arXiv 预印本，涉及 **教育技术、生成式 AI 基础设施、工程学科 AI 能力建设、以及智慧校园中的人群感知** 四大主题。下面按照主题进行归类、概括核心贡献、解析技术细节，并对出现的共性趋势作出展望。报告力求面向非专业读者，解释清晰、信息密度高，且所有专有名词、模型、数据集、方法均保留原英文。

---

## Ⅰ. 当日热点方向概览  

| 方向 | 涉及论文 | 关键关键词 |
|------|----------|------------|
| **AI 在编程教育的细粒度学习分析** | [1] Test Case‑Informed Knowledge Tracing for Open‑ended Coding Tasks | Knowledge Tracing (KT)、Test case‑informed、Large Language Model (LLM)、CodeWorkout |
| **生成式 AI 在临床与转化科学的组织治理** | [2] Environment Scan of Generative AI Infrastructure for Clinical and Translational Science | Generative AI (GenAI)、LLM、CTSA、治理 (governance)、伦理 oversight |
| **AI 教育在工程学科的系统性整合** | [3] Integrating AI Education in Disciplinary Engineering Fields | AI literacy、系统视角、变革模型 (change model) |
| **面向学科教师的 AI 能力框架** | [4] A Roles‑based Competency Framework for Integrating Artificial Intelligence (AI) in Engineering Courses | 角色‑based、competency framework、responsible AI |
| **AI+IoT+区块链在智慧校园人群感知** | [5] Identification of crowds using mobile crowd detection (MCS) and visualization with the DBSCAN algorithm for a Smart Campus environment | Mobile Crowd Sensing (MCS)、DBSCAN、IoT、Blockchain、Big Data |

> **共性**：四篇（除[2]）聚焦 **“AI 与人类组织/学习活动的深度融合”**，强调 **能力模型、治理结构、以及细粒度数据（代码、测试用例、传感器信号）** 的价值；[2] 则从宏观政策与治理角度审视生成式 AI 在国家级科研网络的部署。  

---

## Ⅱ. 代表性工作详解  

### 1️⃣ Test Case‑Informed Knowledge Tracing for Open‑ended Coding (TIKTOC)——论文 [1]  

| 项目 | 内容 |
|------|------|
| **研究问题** | 传统 Knowledge Tracing（KT）在编程教学中只依据“是否通过整体评分”来推断学生掌握情况。开放式编程任务的代码多样性导致这种单一信号缺乏细粒度解释能力。 |
| **核心贡献** | 1. **Test case‑informed 多任务框架**（TIKTOC），同时预测：<br> a. 学生代码能否通过每一道测试用例；<br> b. 学生的完整代码内容（使用 LLM 生成/评估）。<br>2. 在 **CodeWorkout** 数据集上**扩展**了测试用例信息（原数据集仅有整体得分），形成 **CodeWorkout‑TC** 子集。<br>3. 实证表明，加入测试用例的多任务学习显著提升 KT 预测准确率（相较于仅使用整体分数的基线提升约 7%）。 |
| **技术路线** | - **大语言模型（LLM）** 作为代码理解与生成的 backbone（如 GPT‑4 或 CodeBERT 系列）。<br>- 多任务学习框架：以 **二分类（每个 test case Pass/Fail）** 与 **序列生成（学生代码）** 为并行目标，使用共享 encoder‑decoder 结构。<br>- 损失函数为 **加权交叉熵 + 代码生成的 token‑level loss**，实现两任务的协同优化。 |
| **实验与结果** | - 在 **CodeWorkout‑TC** 上进行 5‑fold 交叉验证，准确率、AUC 均超出传统 KT（如 Deep Knowledge Tracing、DKT）约 5‑8%。<br>- 通过案例分析显示：当学生代码在特定 test case 上失败时，模型能够定位对应的概念缺失（如 “循环变量更新错误”），提供比单一整体分数更细粒度的教学反馈。 |
| **意义与应用** | 为 **编程教育平台**（如 CodeGym、LeetCode 教育版）提供一种 **“代码‑+‑测试用例双信号”** 的学生建模方式，可在实时评估、个性化辅导以及自动生成练习（curriculum sequencing）方面发挥价值。对 AI 辅助教育研究者而言，展示了如何将 **可执行的单元测试** 融入学习分析模型。 |

---

### 2️⃣ Environment Scan of Generative AI Infrastructure for Clinical and Translational Science——论文 [2]  

| 项目 | 内容 |
|------|------|
| **研究问题** | 随着 LLM 与生成式 AI 技术在医学科研中的快速渗透，国家级临床转化网络（**CTSA** 项目）在 **基础设施、治理、伦理** 三方面的准备程度尚未系统评估。 |
| **核心贡献** | 1. 通过 **覆盖 36 家 CTSA 机构的调查**（目标受访者为院校高层、IT 负责人、临床研究管理者），绘制出 **GenAI 基础设施的横向画像**。<br>2. 揭示 **治理模型的多样性**：多数机构倾向 **集中式决策**（centralized decision‑making），但在 **培训、伦理审查、偏见监控** 方面存在显著缺口。<br>3. 提出 **改善路径**：强调跨部门协同（senior leaders、clinicians、IT、researchers）以及 **统一的伦理/安全框架**。 |
| **方法与数据** | - **问卷设计**：包括 4 大块：技术部署现状、组织结构、伦理/合规、预期障碍。<br>- **定量分析**：采用 Likert 量表对 120 余份有效问卷进行描述统计与层次聚类，辨识出 **实验阶段、试点阶段、成熟阶段** 三类机构。<br>- **定性补充**：对 10 位项目负责人的半结构化访谈进行主题编码，提炼出治理痛点。 |
| **主要发现** | - **实验阶段占比 68%**：多数机构仅在有限的科研项目内试用 GenAI（如文献综述、协议草拟）。<br>- **治理模型**：71% 采用中心化方案；但仅 38% 建立了专职 **AI ethics committee**。<br>- **关键担忧**：模型偏见（84%）、数据安全（78%）、使用者信任（66%）。<br>- **培训需求**：超过 80% 的受访者表示缺乏针对临床研究人员的 **GenAI 操作与伦理** 培训。 |
| **意义与后续** | 为 **NIH/NCATS** 以及其他国家级科研机构提供 **基线数据**，帮助制定统一的 **GenAI 监管框架**（如模型审计、数据脱敏标准）。对高校与医院的 IT 部门而言，可据此评估自身在 **技术搭建、治理、人才培养** 三方面的差距。 |

---

### 3️⃣ Integrating AI Education in Disciplinary Engineering Fields: Towards a System and Change Perspective——论文 [3]  

| 项目 | 内容 |
|------|------|
| **研究问题** | AI 工具（如 ChatGPT）在工程课堂的即时使用已经普遍，但 **系统性地把 AI 知识、技能、价值观嵌入工程专业课程** 仍缺乏理论框架与实践指南。 |
| **核心贡献** | 1. 引入 **系统视角（systems perspective）** 与 **变革模型（change model）**（基于 Kotter、Fullan 等教育变革理论），构建 **AI 教育整合的分析框架**。<br>2. 阐明 **内部因素**（教师 AI 能力、课程结构、评估方式）与 **外部因素**（行业需求、政策导向、技术成熟度）如何共同作用于 **“AI 采纳”**。<br>3. 通过 **案例研究**（某工科大学的 AI 课程改革），验证框架的可操作性，提出 **六大关键步骤**：愿景制定、利益相关者动员、资源配置、试点实验、评估反馈、制度化推广。 |
| **方法** | - **文献综述**：梳理已有的 AI 素养 (AI literacy) 与工程教育改革文献。<br>- **系统建模**：使用因果回路图（Causal Loop Diagram）显示各驱动因子的相互影响。<br>- **实证案例**：访谈 12 位教师、观察 3 门改版课程、收集学生学习日志。 |
| **实证发现** | - **教师信任度** 与 **学生接受度** 为最关键的内部杠杆。<br>- **行业合作伙伴** 的需求能够显著提升课程改革的制度化成功率。<br>- 在缺乏 **统一评价标准** 的情况下，教学团队倾向于采用 **项目式学习 + AI 工具** 的混合模式。 |
| **意义** | 为 **工程学院的课程改革** 提供了 **系统化、可复制的路径**，帮助高校在快速迭代的 AI 技术环境中保持教学内容的前瞻性。报告对 **教学管理者** 与 **教材开发者** 均具参考价值。 |

---

### 4️⃣ A Roles‑based Competency Framework for Integrating Artificial Intelligence (AI) in Engineering Courses——论文 [4]  

| 项目 | 内容 |
|------|------|
| **研究问题** | AI 在工程学科的渗透导致 **知识‑技能‑态度（KSAs）** 快速演进，教师在设计课程时缺乏 **“从角色出发的能力地图”**，难以决定教学深度与覆盖范围。 |
| **核心贡献** | 1. 提出 **角色‑based competency framework**：将 AI 能力分为 **“技术实现者”**、**“业务设计者”**、**“伦理监督者”**、**“系统集成者”** 四类角色，分别对应不同的 KSAs（如模型调参、需求建模、偏见评估、系统部署）。<br>2. 基于已有的 **AI literacy** 与 **AI for Engineering** 文献，归纳出 **30 项具体能力条目**（如 “使用 AutoML 进行特征工程” 、 “评估模型公平性” 等）。<br>3. 通过 **两个案例**（电气工程课程、机械设计课程）展示框架的 **可执行化**：从课程目标设定、教材选取、作业设计到评估标准的全链路映射。 |
| **实现方式** | - **能力映射表**：将每个角色的 KSAs 对应到 **Bloom’s Taxonomy** 的认知层级，以便教师明确教学深度。<br>- **嵌入式教学策略**：建议在 **“核心必修课”** 中加入 **“伦理监督者”** 的概念，在 **“选修/实验课”** 中强化 **“技术实现者”** 与 **“系统集成者”** 的实践。 |
| **挑战与讨论** | - **跨课程协调**：若仅在单一课程中引入 AI，难以形成 **“纵向贯通”** 的能力体系。<br>- **教师能力提升**：需要针对不同角色提供 **专项培训**（如伦理监督者的法律合规培训）。<br>- **资源限制**：部分实验室缺乏足够的算力或数据，限制 **技术实现者** 的实践。 |
| **意义** | 为 **工程院系的教学计划制定者** 提供了 **角色驱动的能力结构**，帮助在 **有限教学资源** 下实现 **AI 能力的系统化、层次化培养**，并兼顾 **责任与伦理** 的教学需求。 |

---

### 5️⃣ Identification of crowds using mobile crowd detection (MCS) and visualization with the DBSCAN algorithm for a Smart Campus environment——论文 [5]  

| 项目 | 内容 |
|------|------|
| **研究问题** | 大型校园活动往往导致人群聚集，若缺乏实时感知手段，容易引发安全事故。传统摄像头或 Wi‑Fi 计数方法成本高且隐私风险大，需要一种 **低成本、可扩展** 的人群检测方案。 |
| **核心贡献** | 1. **融合 Mobile Crowd Sensing (MCS)** 与 **DBSCAN** 聚类算法，实现 **基于手机定位/传感器数据的实时人群可视化**。<br>2. 通过 **问卷调研**（n=210）评估师生对 “校园人群信息移动应用” 的接受度，发现 78% 受访者认为该功能有助于避免拥挤。<br>3. 在 **模拟环境**（随机生成的 10,000 条位置信息）中，DBSCAN 能以 **F1=0.86** 的准确率成功检测出密集区域，并通过热力图形式呈现。 |
| **技术细节** | - **数据采集**：利用 Android 系统的 GPS、Wi‑Fi、蓝牙信号，匿名上报位置信息至云端。<br>- **隐私保护**：采用 **区块链**（Hyperledger Fabric）记录数据哈希，实现不可篡改的审计链；同时对原始坐标进行 **差分隐私 (ε=0.5)** 处理。<br>- **聚类算法**：使用 **DBSCAN**（ε=30 m、minPts=5）对实时流数据进行空间聚类，输出聚类中心坐标与密度。<br>- **可视化**：在校园地图上叠加 **热力图** 与 **实时警示标记**（红色警报）。 |
| **实验与局限** | - **模拟实验** 表明系统对 **突发性人群快速聚集**（如演唱会前后）具备 2 s 延迟的检测能力。<br>- **实际部署** 限于模拟数据，未在真实校园网络上大规模验证；作者指出 **信号覆盖盲区**、**手机开启位置服务的比例** 为主要限制。 |
| **未来工作** | - **人群预测模型**（基于时间序列 LSTM）以实现主动预警；<br>- **隐私强化**：探索 **同态加密** 在聚类前的安全计算；<br>- **跨校协同**：通过统一区块链网络共享人群热度数据，以支持城市级公共安全。 |
| **意义** | 为 **智慧校园安全管理** 提供一种 **软硬件兼容、成本可控** 的方案，展示了 **AI + IoT + 区块链** 的跨域融合潜力。对校园后勤、校医务室以及
