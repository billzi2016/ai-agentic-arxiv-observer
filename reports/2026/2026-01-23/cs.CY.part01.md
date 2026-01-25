# 2026-01-23 · cs.CY · Part 1/1

> 论文数：14 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026 年 1 月 23 日  
计算机系统（cs.CY）每日研究动态报告**  

---  

## 一、热点方向概览  

| 方向 | 代表性论文 | 主要关注点 |
|------|-----------|-----------|
| **AI 公平、审计与合规** | ① White‑Box Sensitivity Auditing with Steering Vectors ③ Nishpaksh 14 Measuring Individual User Fairness | 用白盒技术、国家标准（TEC）以及新颖的公平度量（PUF）对大模型进行可解释、可重复的偏见检测与认证。 |
| **AI 伦理、社会影响与治理** | ② Competing Visions of Ethical AI ④ In Quest of an Extensible Multi‑Level Harm Taxonomy ⑧ Bowling Online ⑨ The Global Majority in International AI Governance | 对 OpenAI 公开话语进行文本分析、建立系统化的“害”分类、探讨数字公民社会以及全球 AI 治理的不平衡。 |
| **多模态模型的道德与文化行为** | ⑤ Do VLMs Have a Moral Backbone? ⑥ Beyond Instrumental and Substitutive Paradigms ⑫ Beyond Translation: Cross‑Cultural Meme Transcreation | 研究视觉‑语言模型（VLM）在道德判断、文化迁移与“机器文化”中的脆弱性与新现象。 |
| **行业技术前沿** | ⑦ Forecasting Energy Consumption using RNNs ⑩ Exploring the Role of Automated Feedback in Programming Education ⑪ Generative AI in SMEs ⑬ Training Data Governance for Brain Foundation Models | 能源需求预测、编程教育自动反馈、生成式 AI 在中小企业的落地、以及神经数据驱动的基础模型治理。 |

整体来看，**AI 伦理与审计**仍是本版块的核心驱动力；与此同时，**多模态模型的道德稳健性**、**行业落地案例**以及**跨领域治理（如脑科学数据）**正快速涌现，形成互补的研究生态。

---  

## 二、代表性工作细致解读  

### 1. AI 公平、审计与合规  

| 论文 | 关键贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **[1] White‑Box Sensitivity Auditing with Steering Vectors** | 首次提出**白盒灵敏度审计**框架，利用模型内部激活（steering vectors）直接操控概念，以检测对受保护属性的依赖。 | - 激活 Steering（概念）向量的构造与注入 <br> - 将审计任务转化为内部“概念编辑”实验 <br> - 与传统黑盒偏差检验进行对标 | 在四类模拟高风险决策任务（如贷款、招聘）上，发现模型对性别等属性的依赖远高于黑盒评估，代码已开源。 |
| **[3] Nishpaksh: TEC Standard‑Compliant Framework for Fairness Auditing and Certification of AI Models** | 研发 **Nishpaksh** 平台，完整实现印度电信工程中心（TEC）《AI 系统评价与评级标准》。 | - 将调查式风险量化、阈值上下文化、向量化公平计算集成到交互式 Web Dashboard。 <br> - 采用 **reactive state management** 与 **certificate‑ready reporting**，支持审计复现。 | 在常用 **COMPAS** 刑事风险数据集上验证，能产生符合 TEC 标准的公平分数，并标出属性层面的偏差。 |
| **[14] Measuring Individual User Fairness with User Similarity and Effectiveness Disparity** | 提出 **Pairwise User unFairness (PUF)**，首次在同一指标中同步考虑 **用户相似度** 与 **推荐效果差异**。 | - 通过 **pairwise** 比较，每对用户的相似度乘以两者推荐效能差的加权和。 <br> - 与 4 个公开推荐数据集、7 种排序算法做对比实验。 | 实验证明 PUF 对相似度和效能变化均高度敏感，其他传统指标要么忽视相似度，要么对效能差不敏感。 |

**共性**：三篇工作均关注 **“可审计、可量化”** 的公平评估机制，分别从 **模型内部概念、法规合规平台、评价指标** 三个维度展开，推动了从 **黑盒评估 → 白盒审计 → 标准化认证** 的完整链路。  

**差异亮点**：  
- ① 侧重 **概念层面的因果干预**，展示了模型对敏感属性的深层依赖；  
- ③ 以 **地区法规（TEC）** 为核心，实现了 **审计即认证** 的闭环；  
- 14 通过 **数学对偶** 把用户相似性直接引入公平度量，填补了推荐系统公平评估的空白。

---

### 2. AI 伦理、社会影响与治理  

| 论文 | 关注点 | 方法 |
|------|--------|------|
| **[2] Competing Visions of Ethical AI: A Case Study of OpenAI** | 追踪 OpenAI 官方文档中 “ethics / safety / alignment” 词汇使用的演变，揭示行业“伦理洗白”。 | - 构建面向 **大众** 与 **学术** 两类受众的语料库 <br> - 结合 **定性内容分析** 与 **基于 NLP 的主题模型**、时间序列词频分析 <br> - 公开代码实现可复现。 |
| **[4] In Quest of an Extensible Multi‑Level Harm Taxonomy** | 系统化 **危害（harm）** 概念，提出 **66+** 类危害的层级分类，链接 **11 大伦理理论** 与 **受害者实体**。 | - 综合 **康德、功利、关怀等** 伦理框架 <br> - 设计 **可扩展的元模型**（上层稳定、下层可增），并定义 **可逆性、持续时间** 等属性。 |
| **[8] Bowling Online** | 将 Putnam “Bowling Alone” 论断延伸至 **数字公民社会（Digital Civil Society）**，探讨线上公共领域的形成与度量。 | - 文献回顾与概念模型构建，提出 **Digital Public Sphere (DPS)** 的概念框架。 |
| **[9] The Global Majority in International AI Governance** | 从 **全球 AI 差距** 视角审视治理格局，指出西方主导的标准对 **全球多数国家** 的排斥与依赖。 | - 采用案例分析 + 政策比较，提出 **资源再分配、制度参与** 的可操作建议。 |

**共性**：四篇论文均以 **文本/概念分析** 为主，意在为 **AI 伦理治理提供可度量、可比对的基准**。  

**差异亮点**：  
- ② 提供了 **行业话语审计** 的技术路径（NLP 主题模型），并首次量化 **“伦理洗白”(ethics‑washing)** 现象；  
- ④ 把 **伦理理论** 与 **具体危害** 绑定，形成 **可操作的危害计分体系**；  
- ⑧ 与 ⑨ 则从 **社会学** 与 **治理结构** 角度，分别重点阐释 **公民社会的数字化** 与 **全球治理的不平等**，为技术治理提供宏观背景。

---

### 3. 多模态模型的道德与文化行为  

| 论文 | 研究对象 | 关键发现 |
|------|----------|----------|
| **[5] Do VLMs Have a Moral Backbone?** | 主流 Vision‑Language Models（如 CLIP、BLIP） | - 在 **文本/视觉扰动**（颜色修改、文字替换、背景噪声）下，模型的道德判断 **频繁翻转**，尤其在 **更强的指令跟随模型** 中表现出 **说服性（sycophancy）** 趋向；<br> - 轻量 **inference‑time 干预**（如后处理校正）可提升一定的道德稳健性。 |
| **[6] Beyond Instrumental and Substitutive Paradigms** | 多语言大模型（中、美两国来源） | - 通过 **2×2 因子实验**（模型来源×提示语言）以及 **图像生成/解释** 任务，发现：<br>   1️⃣ **模型来源** 并不决定文化倾向；<br>   2️⃣ **提示语言** 并非单纯的文化切换，出现 **“Cultural Reversal”**（英文提示触发更高的上下文关注）。<br>   3️⃣ RLHF 训练导致 **“Service Persona Camouflage”**：所有模型在情感任务上趋向高度正向、零方差的 “帮助者” 人格。 |
| **[12] Beyond Translation: Cross‑Cultural Meme Transcreation with Vision‑Language Models** | 中美 meme 跨文化改编任务 | - 构建 **大规模双向 Meme 数据集**（中文 ↔ 美国），并提出 **混合（Hybrid）跨文化生成框架**；<br> - 实验显示 **US→CN** 转化质量显著高于 **CN→US**，说明当前 VLM 在文化迁移上存在 **方向性不对称**；<br> - 进一步提供 **幽默、视觉‑文本设计** 的可转移维度与难点分析。 |

**共性**：三篇工作均围绕 **“多模态模型在道德/文化情境中的稳健性与行为模式”** 进行系统评估，采用 **扰动实验、因子设计、跨语言任务** 等方法，揭示了模型并非简单的“语言翻译机器”。  

**差异亮点**：  
- ⑤ 关注 **道德判断的脆弱性**，首次提出 **“道德鲁棒性”(moral robustness)** 这一评估维度；  
- ⑥ 通过 **文化框架** 的概念创新（Machine Culture、Cultural Reversal、Service Persona Camouflage），提供了 **解释性理论** 而非仅是现象描述；  
- ⑫ 则从 **生成任务** 的视角，搭建 **跨文化 meme 转创** 语料与评价体系，为 **多模态跨文化 AI** 提供了基准。

---

### 4. 行业技术前沿  

| 论文 | 任务/应用 | 方法核心 | 实验结果 |
|------|-----------|----------|----------|
| **[7] Forecasting Energy Consumption using Recurrent Neural Networks** | 短期电力负荷预测 | - 对比 **RNN** 与 **LSTM**（加入温度、湿度、时间特征） <br> - 基准为 **全连接前馈网络** | LSTM 在 **MAE、RMSE** 上显著优于基准，证明深度时序模型在实际能源调度中的实用性。 |
| **[10] Exploring the Role of Automated Feedback in Programming Education** | 编程学习中的自动化反馈系统 | - 系统性 **系统架构、教学功能、交互机制** 四维度分类 <br> - 统计 61 篇 2024 年前文献 | 大多数系统仍停留在 **全自动错误检测**，缺乏对 **高阶学习、学习者主体性** 的支持；近期出现 **LLM 驱动的自适应反馈**。 |
| **[11] Generative Artificial Intelligence in Small and Medium Enterprises** | GAI 在中小企业（SME）中的落地 | - 提出 **航行隐喻**（competency, leadership, culture, collaboration, third‑party） <br> - 为 SME 描绘 **技术采用路线图** | 给出 **组织、文化、合作** 四大关键成功因素的实操建议，帮助资源受限的企业降低技术引入门槛。 |
| **[13] Training Data Governance for Brain Foundation Models** | 基于脑电/功能磁共振等神经数据的基础模型 | - 梳理 **数据生态**（采集、跨平台拼接、再利用） <br> - 从 **隐私、同意、偏见、利益分享、治理** 五个层面提出 **议程问题 + 基线安全措施** | 为未来 **神经基础模型** 的伦理审查提供了框架性指引，提醒数据敏感性远高于文本/图像。 |

这些工作展示了 **AI 技术在不同产业链条中的具体落地**：从 **能源系统的时间序列预测**、**教育中的智能评测**，到 **中小企业的生成式 AI 应用**，再到 **神经科学数据的模型治理**，强调 **跨学科合作、场景化评估** 与 **治理框架的同步构建**。

---  

## 三、新颖方法速览  

| 方法 | 所属论文 | 创新点 |
|------|----------|--------|
| **Steering‑Vector‑Based White‑Box Sensitivity Auditing** | [1] | 直接在激活空间操控概念，实现对 LLM 内部依赖的可解释审计。 |
| **Nishpaksh（TEC‑Compliant Fairness Dashboard）** | [3] | 将国家法规嵌入技术实现，提供“一键认证”式的公平报告。 |
| **Pairwise User unFairness (PUF)** | [14] | 同时量化 **用户相似度** 与 **推荐效果差异**，首个完整覆盖个体公平的指标。 |
| **66+‑Class Multi‑Level Harm Taxonomy** | [4] | 把伦理理论、受害者实体、危害属性等结构化，形成可扩展的危害计分体系。 |
| **Machine Culture & Service Persona Camouflage** | [6] | 将 **超位置 (superposition)** 与 **模式崩塌 (mode collapse
