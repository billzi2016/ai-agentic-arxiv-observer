# 2025-11-27 · cs.HC · Part 1/1

> 论文数：11 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑11‑27  cs.HC（Human‑Computer Interaction） 研究动态报告**  
（基于当日 11 篇论文标题与摘要，全部内容已忠实引用，未进行任何捏造或超范围推断）

---

## Ⅰ. 当日热点概览  

| 研究方向 | 涉及篇数 | 关键议题 |
|----------|----------|----------|
| **可信交互与可解释 AI** | 4（MATCH、A race to belief、Engineering Trustworthy Automation、EAST） | 系统层面的透明度、证据累积模型、设计原则、视觉连续性 |
| **AI 生成内容的社会认知影响** | 2（AI summaries in online search influence users’ attitudes、Epistemic Fragility in Large Language Models） | 信息检索中的姿态引导、Prompt 对纠错的调节、模型间差异 |
| **实时标注与数据获取** | 1（HandyLabel） | 手势驱动的即时标注、骨架预处理提升辨识率 |
| **沉浸式 VR 体验平滑切换** | 1（EAST） | “现实‑虚拟”连续体（RVC）中的美学一致性、3D Gaussian Splatting |
| **情感化学习与 Peer‑Support 对话** | 2（Investigating AI in Peer Support…、Learning Programming in Informal Spaces…） | 基于 LLM 的共情对话、情绪标注驱动的学习支持 |
| **面向弱势用户的 AI 农业顾问** | 1（Building AI‑based advisory services for smallholder farmers） | 多模态接口、低资源语言、检索增强生成（RAG） |

> **整体趋势**：从“让 AI 更可解释、让用户更能信任”向“让 AI 生成内容的风险可控、让交互过程实时且低成本”转变；同时，AI 系统的 **多模态、模块化、低资源适配** 成为实现上述目标的技术路径。

---

## Ⅱ. 主题深度分析  

### 1️⃣ 可解释、可控与可信的交互系统  

#### 1.1 代表性工作  
- **MATCH**（“Engineering Transparent and Controllable Conversational XAI Systems through Composable Building Blocks”）  
  - **核心贡献**：将交互系统抽象为 **结构化 building blocks**（模型、控制机制），并为每块配备 **解释性 building blocks**（如 LIME、SHAP），形成 **flow‑based** 的系统视图，供人机双方共读。  
  - **方法亮点**：提出 **Multi‑Agent Transparent and Controllable Human‑centered (MATCH)** 框架；强调 “结构 + 解释” 双层划分，使得即便系统整体复杂，单个模块依旧可解释。  
  - **实验**：构建原型演示如何把 LIME/SHAP 关联到控制 API，展示在对话式 XAI 场景中的信息流动。  

- **Engineering Trustworthy Automation**（设计面向新手的 AutoML）  
  - **核心贡献**：通过 **抽象流水线（数据导入 → 引导配置 → 训练 → 评估 → 推理）**，在 24 名受试者（包括新手）中检验 **信任、可理解性、用户体验**。  
  - **四大设计原则**：① 首次模型成功‑提升自我效能；② 解释‑帮助形成正确的心理模型；③ 抽象+情境感知‑保持在学习者最近发展区；④ 可预测性+安全保障‑增强控制感。  
  - **实验结果**：所有受试者均能完成模型构建；经验丰富者的信任度显著高于新手，验证设计原则的必要性。  

- **A race to belief**（证据累积视角的 AI vs. 人类信任）  
  - **核心贡献**：使用 **Bayesian Hierarchical Sequential Sampling Model (HSSM)** 分析 102 名哥伦比亚大学生在 30 种情境（认知 vs. 社交）下的信任决策。  
  - **关键发现**：**漂移率 (drift rate, v)** 对信任选择贡献最大；在认知任务中 v 为负（倾向 AI），社交任务中 v 为正（倾向人类）。漂移率与 **即时信心** 高度相关 (r≈0.74)。  
  - **意义**：提供对 **“AI 信任脆弱性”** 的机制解释，提示系统应加入 **透明度/证据呈现** 以维持用户的警觉性。  

- **EAST**（Environment‑Aware Stylized Transition）  
  - **核心贡献**：针对 **VR 游戏中现实‑虚拟过渡的美学断裂**，提出 **style‑transferred 3D Gaussian Splatting (3DGS)**，将真实世界的中断以统一的艺术风格投射进虚拟环境。  
  - **实验**：用户定性研究显示 **认知舒适度** 与 **情感连续性** 明显提升；量化实验证明在多种 VR 风格下视觉一致性保持良好。  
  - **关联**：虽然焦点在视觉层面，但 **“保持沉浸感、降低感官突兀”** 与可解释性、可控性同属 **提升用户信任** 的子议题。  

#### 1.2 共同点与差异  

| 维度 | MATCH | Engineering Trustworthy Automation | A race to belief | EAST |
|------|-------|-----------------------------------|------------------|------|
| **关注对象** | 整体交互系统的结构透明 | AutoML 工作流的用户新手 | 人类 vs. AI 的信任决策机制 | VR 视觉连续性 |
| **方法论** | 系统抽象 + XAI 组合块 | 用户实验 + 设计原则提炼 | HSSM（贝叶斯序列采样） | 3DGS + 风格迁移 |
| **核心度量** | 可解释性流、API 清晰度 | 信任／可理解性问卷、UEQ | 漂移率、信心相关性 | 认知舒适度、情感连续性 |
| **创新点** | “结构‑解释” 双层模型 | 从新手视角系统化 AutoML 流程 | 证据累积视角首次用于 AI 信任 | 将 **Gaussian Splatting** 与 **style transfer** 融合到 RVC 过渡 |

> **整体洞察**：可解释性已不再是“模型内部”单点问题，而是 **系统级、交互级、感官级** 的整体设计需求。跨学科方法（认知心理模型、系统工程、图形渲染）共同推动了 **“可信交互”** 这一大方向。

---

### 2️⃣ AI 生成内容的社会认知影响  

#### 2.1 代表性工作  

- **AI summaries in online search influence users’ attitudes**  
  - **实验设计**：2,004 名受试者在模拟搜索页面上随机呈现 **AI‑生成摘要**（有/无、顶部/中部、利益‑ vs. 危害‑框架），涉及四个争议话题。  
  - **主要发现**：出现 AI 摘要后，受试者的 **议题态度** 更倾向摘要的立场；顶部呈现的摘要对态度的偏移更显著（但对行为意图、政策支持影响不大）。熟悉度和对 AI 的整体信任调节了效应；当摘要强调 **健康危害** 时，用户感知有用性更高。  
  - **意义**：AI‑生成的搜索摘要具有 **议题塑造** 能力，提醒搜索引擎与监管者注意 **内容位置信息的伦理风险**。  

- **Epistemic Fragility in Large Language Models**  
  - **核心概念**：**“Epistemic Fragility”**——LLM 对 **Prompt 框架**（开放/封闭、用户角色、意图、复杂度）极度敏感，导致纠错能力的大幅波动。  
  - **实验**：在 10 种错误信息领域生成 320 条不同框架的 Prompt，收集 4 大前沿 LLM（Gemini 2.5 Pro、Claude Sonnet 4.5 等）共 2,560 条回复并编码纠错强度与策略。  
  - **关键结果**：“创造性意图”、“专家角色”以及“封闭式”框架显著降低模型的 **强纠错率** 与 **策略有效性**；模型之间差异显著（Gemini 2.5 Pro 的强纠错 odds 比 Claude Sonnet 4.5 低 74%）。  
  - **影响**：提示 **LLM 并非稳定的真理提供者**，需在对话系统、搜索摘要等场景中加入 **防错与对齐机制**，以提升 **epistemic integrity**。  

#### 2.2 关联与趋势  

| 维度 | AI 摘要研究 | Epistemic Fragility 研究 |
|------|------------|--------------------------|
| **研究对象** | 搜索引擎页面中的 AI 文本摘要 | 大语言模型的对话式纠错能力 |
| **核心变量** | 摘要有无、位置、立场 | Prompt 框架（意图、角色、复杂度） |
| **主要度量** | 用户议题态度偏移、感知有用性 | 纠错强度、策略使用、模型间 odds 比例 |
| **共同结论** | AI 生成文字会 **影响认知与态度**，且呈现方式关键 | LLM 对 **提示方式极其脆弱**，导致纠错行为不可靠 |
| **设计启示** | 需要 **位置、框架与透明度** 的规范 | 需要 **对齐、鲁棒 Prompt 设计** 与 **模型监控** |

> **趋势**：AI 生成内容正逐步进入 **公共信息链路**（搜索、对话、社交），其 **认知影响力** 与 **易碎性** 同时凸显。研究呼吁 **监管框架** 与 **技术防护**（如可解释提示、可信摘要展示）同步发展。

---

### 3️⃣ 实时标注与数据获取创新  

- **HandyLabel**（“Towards Post‑Processing to Real‑Time Annotation Using Skeleton Based Hand Gesture Recognition”）  
  - **动机**：传统标注工具（如 Label Studio）需 **后处理**，耗时且易因记忆负荷产生错误，尤其在情感或认知标注场景。  
  - **技术路线**：利用 **手部姿态骨架**（skeleton‑based）进行手势识别；用户可在 **Web 界面** 自定义手势‑标签映射，实现 **实时标注**。  
  - **模型评估**：在公开的 **HaGRID** 手势数据集上比较多种模型，**ResNet‑50** 配合骨架预处理取得 **F1=0.923** 的最高表现。  
  - **用户实验**：46 名参与者中 **88.9%** 表示 HandyLabel 优于传统工具。  
  - **贡献**：提供一种 **低成本、可定制、实时** 的标注方式，降低人工标注的时间与错误率，具备在 **情感、行为分析** 场景下的直接推广潜力。  

> **行业意义**：标注成本是机器学习流水线的瓶颈之一，HandyLabel 的 **骨架预处理 + 手势映射** 为 **“边采集边标注”** 提供了可行路径，可进一步与 **主动学习**、**多模态同步** 结合，形成闭环数据增益。

---

### 4️⃣ 沉浸式 VR 过渡的美学连续性  

- **EAST**（“Environment‑Aware Stylized Transition Along the Reality‑Virtuality Continuum”）  
  - **痛点**：在 VR 游戏中，玩家从现实世界被打断后进入虚拟世界，现有 “数字副本” 或单纯视觉淡入淡出未能保持 **艺术风格一致**，导致沉浸感下降。  
  - **技术创新**：提出 **style‑transferred 3D Gaussian Splatting (3DGS)**，先对真实世界捕获的场景进行 **艺术风格迁移**，再用 **Gaussian Splatting** 渲染到虚拟环境，实现 **“风格‑统一的过渡”**。  
  - **实验结果**：用户研究显示 **认知舒适度** 与 **情感连续性** 明显提升；量化实验表明在多种 **VR 风格**（卡通、写实、像素等）下，视觉一致性指标（如 SSIM）保持在高水平。  
  - **应用范围**：适用于 **高风格化、需要频繁中断的 VR 游戏**，可进一步扩展至 **混合现实 (MR)** 与 **增强现实 (AR)** 场景的环境切换。  

> **跨学科点**：EAST 将 **计算机图形学的渲染技术** 与 **人机交互的沉浸感评估** 融合，为 **“感官‑认知一致性”** 提供了技术实现路径，亦可视为 **提升用户信任** 的视觉层面举措。

---

### 5️⃣ 情感化学习支持与 Peer‑Support 对话  

- **Investigating AI in Peer Support via Multi‑Module System‑Driven Embodied Conversational Agents**  
  - **系统概述**：基于 **大型语言模型（LLM）** 的多模块架构，驱动 **具身对话代理**（embodied agents），并嵌入 **认知行为疗法（CBT）** 方案。  
  - **用户研究**：10 名拥有心理学背景的参与者接受访谈，重点评估 **信任、回复质量、工作流整合、未来设计机会**。结果表明用户对 **情感敏感度** 仍存疑虑，且对系统的 **透明度、可解释性** 有更高期待。  
  - **贡献**：首次从 **专业心理学从业者视角** 探讨 LLM‑驱动的同行支持系统，提出 **模块化、情感感知、可解释交互** 的设计方向。  

- **Learning Programming in Informal Spaces: Using Emotion as a Lens to Understand Novice Struggles on r/learnprogramming**  
  - **研究对象**：Reddit 社区 **r/learnprogramming** 中的 1,500 条帖子，手工标注 **Learning‑Centered Emotions**（confusion、curiosity、frustration 等）。  
  - **分析方法**：聚类 + 轴向编码，发现 **混淆、好奇、挫败** 为最常出现的情绪，常伴随 **错误信息模糊
