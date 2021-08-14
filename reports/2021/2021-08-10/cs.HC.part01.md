# 2021-08-10 · cs.HC · Part 1/1

> 论文数：11 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑08‑10  cs.HC（人机交互）研究动态报告  

**信息来源**：本报告基于 arXiv 于 2021‑08‑10 发布的 11 篇全部全文标题与摘要，全文严格忠实原文，未进行任何推断或增补。  

---

## 一、热点方向概览  

| 方向 | 代表论文 | 主要议题 |
|------|----------|----------|
| 在线有害内容治理 | 【1】A Framework of Severity for Harmful Content Online | 通过“严重程度”框架系统化不同类型与维度的网络伤害，为政策与内容审查提供量化依据。 |
| 可解释性 & 信任 | 【4】Modeling and Evaluating Personas with Software Explainability Requirements、【7】Examining correlation between trust and transparency with explainable artificial intelligence | 从用户模型（Persona）到实证信任实验，探索解释性技术在提升透明度、信任感方面的机制。 |
| 可视化/视觉感知 | 【5】Exploring the Effect of Visual Cues on Eye Gaze…、【6】3D Visualisations Should Not be Displayed Alone、【8】Toward Systematic Considerations of Missingness in Visual Analytics、【9】Visualization Equilibrium、【11】How Learners Sketch Data Stories | AR 引导视觉线索、3D 多视角、缺失感知、战略决策中的信息展示平衡、数据故事草图等多维视觉交互研究。 |
| 感知显示技术 | 【10】Gaze‑Contingent Retinal Speckle Suppression for Perceptually‑Matched Foveated Holographic Displays | 将人眼视网膜特性融入全息显示的斑点噪声抑制，提升 VR/AR／HUD 的感知质量。 |
| 触觉感知增强 | 【2】Haptic Situational Awareness Using Continuous Vibrotactile Sensations | 连续振动提示提升在视觉/听觉受限情况下的情境感知，面向驾驶、飞行等安全关键场景。 |
| 身体化会话代理的手势生成 | 【3】SGToolkit: An Interactive Gesture Authoring Toolkit for Embodied Conversational Agents | 融合神经生成模型与交互式控制的手势创作工具，兼顾自动化质量与设计师可调性。 |

---

## 二、代表性工作详细解读  

### 1. 在线有害内容的“严重程度”框架（Paper 1）  

- **研究动机**：社交平台上有害信息种类繁多，传统内容审查往往缺乏统一的“轻重”标准，导致资源分配与政策制定不够精准。  
- **方法论**：采用 **Grounded Theory**（扎根理论）进行质性研究。研究者在 **10 个月**内对 **52 名受访者**（包括受害者、平台运营者、政策制定者等）进行 **深度访谈 + 卡片分类（card‑sorting）**。  
- **核心产出**：  
  - **四类伤害（Types of Harm）**：Physical（身体）、Emotional（情感）、Relational（关系）、Financial（经济）。  
  - **八个严重性维度（Dimensions）**：Perspective（视角）、Intent（意图）、Agency（主体性）、Experience（体验）、Scale（规模）、Urgency（紧迫性）、Vulnerability（脆弱性）、Sphere（领域）。  
- **应用场景**：  
  - **研究层面**：为学术界提供统一的描述语言，方便跨学科比较（例如比较网络骚扰与金融诈骗的严重性）。  
  - **政策层面**：帮助监管机构在制定平台内容审查政策时，对不同伤害类型进行优先级排序。  
- **科普解释**：想象把所有网络不良信息放进一个“体检报告”，报告上会标明“伤害的种类”和“有多严重”，这样平台和监管者就能先处理“最危急”的情况。  

---

### 2. 可解释性与信任的双轨探索（Paper 4 & Paper 7）  

| 共同点 | 具体贡献 |
|--------|----------|
| **目标**：提升软件/AI 系统的可解释性，使用户能够更好地理解系统行为，从而产生信任。 | - 两篇论文均通过 **用户实验** 验证可解释性对用户感受的正向影响。 |
| **方法**：结合 **定量评估**（问卷、量表）与 **质性分析**（用户访谈、情感映射）。 | - 均使用 **Persona** 或 **Explainable AI**（XAI）技术作为研究载体。 |

#### 2.1 Persona‑驱动的解释需求建模（Paper 4）

- **研究对象**：软件系统需要向用户解释其内部运行机制。  
- **研究步骤**：  
  1. **问卷收集**：对 **61 位用户** 进行需求与感知的调查。  
  2. **Empathy Map**（同理心图）绘制，捕获用户在**感受、思考、言行**等维度的解释需求。  
  3. 基于聚类将同理心图分组，生成 **5 个 Persona**。  
  4. 通过 **Persona Perception Scale** 对 Persona 的 **代表性** 与 **质量** 进行评估（60 名普通用户、38 名设计师参与）。  
- **评估结果**：普通用户平均打分 **3.7/5**，设计师平均 **3.5/5**，多数维度的中位数为 **4/5**。  
- **意义**：提供一种 **可复用的流程**，帮助产品团队在早期就把 **解释需求** 融入需求分析。  

#### 2.2 解释性 AI 与信任提升的实验验证（Paper 7）

- **实验任务**：使用 AI 辅助系统预测 **Yelp 评论星级**。实验设置两组：  
  - **Explainable AI**（提供决策过程的可视化解释）。  
  - **Non‑Explainable AI**（仅给出预测结果）。  
- **信任度量**：使用 “对系统影响的感知（influence）” 作为信任指标。  
- **结果**：在同一任务下，**Explainable AI** 显著提升了用户的信任感。  
- **科普解释**：想象在购物网站上，系统告诉你“因为这家店的评分高且最近好评多，所以推荐”。用户看到解释后，会更愿意接受系统的建议。  

#### 2.3 小结  

- 两篇工作分别从 **用户画像（Persona）** 与 **交互实验** 两条路径验证了 **解释性 → 信任** 的因果链。  
- 未来可将 **Persona** 与 **XAI** 融合：为不同 Persona 提供定制化的解释深度与形式（例如技术专家需要细粒度解释，普通消费者只需概要）。  

---

### 3. 可视化与视觉感知的前沿研究  

#### 3.1 AR 引导视觉线索对眼动的影响（Paper 5）  

- **实验设计**：使用 **头戴式显示器（HMD）** 的增强现实（AR）环境，让参与者完成 **挑拣+装配** 任务。视觉线索分为：  
  - **视场内 vs. 视场外**（in‑view / out‑of‑view）  
  - **静态 vs. 动态**（static / dynamic）  
  - **顺序显示 vs. 同时显示**（sequential / simultaneous）  
- **测量指标**：**视线分布、凝视时长、视线路径距离**。  
- **主要发现**：所有线索均显著改变眼动行为；不同线索对眼动的影响差异显著（例如，**动态、视场外**的线索更容易吸引视线并缩短任务路径）。  
- **实际意义**：为 **工业现场、远程维修** 等需要 AR 辅助的工作提供线索设计的经验指南，帮助降低操作错误率与时间。  

#### 3.2 3D 可视化的“多声”（Multivocality）主张（Paper 6）  

- **核心论点**：单一的 3D 视图只能传递有限的 “故事”。通过 **并行、协调的多个视角**（例如 2D 投影、剖视图、交互式切片）可以让用户获得 **更丰富、跨维度的解释**。  
- **案例分析**：从 **居家客厅场景** 推演到 **数据可视化**：同一个 3D 数据集可以通过不同的展示方式暗示 **职业、生活水平、兴趣爱好** 等多元信息。  
- **对开发者的建议**：在 **VR/AR/MR** 环境中，应设计 **“主视图 + 辅助视图”** 的交互布局，鼓励用户随时切换视角，以获得 **多重叙事**。  

#### 3.3 视觉分析中的缺失感知系统化（Paper 8）  

- **研究视角**：区分 **数据‑中心** 与 **人‑中心** 两类缺失（Missingness）。  
  - **数据‑中心**：  
    1. **Data Composition**（组成缺失）  
    2. **Data Relationship**（关系缺失）  
    3. **Data Usage**（使用缺失）  
  - **人‑中心**：  
    1. **Observed‑level**（观察层）  
    2. **Inferred‑level**（推断层）  
    3. **Ignored‑level**（忽略层）  
- **讨论内容**：如何利用 **可视化**（如不完整图、显式缺失标记）帮助用户感知并补救缺失，防止因“看不见的”导致的错误决策。  
- **研究前景**：提出 **可视化‑缺
