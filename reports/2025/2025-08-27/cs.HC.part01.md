# 2025-08-27 · cs.HC · Part 1/1

> 论文数：13 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑08‑27 **cs.HC（Human‑Computer Interaction）** 研究动态报告  

> 本报告基于当日 13 篇论文的标题与摘要，严格按原文信息撰写，力求完整、客观、易懂。为帮助非专业读者理解，我们在每篇工作后加入简要的业务场景说明，并在章节层面归纳共性与趋势。

---

## 一、热点方向概览  

| 方向 | 关键关键词 | 主要关注点 | 代表性论文 |
|------|------------|------------|------------|
| **生成式 AI 与上下文编排** | “context orchestration”, “prompt management”, “agentic AI” | 如何在多轮、多模型、跨会话的创意项目中保持 AI 与用户意图一致；提供显式/隐式的上下文引用与监控手段 | Orchid、Athena、EUPHORIA‑RETINA |
| **个人化与情境感知** | “personalised notification urgency”, “user preference”, “biophilic design” | 利用用户当前活动、认知负荷、情感需求等情境信息，动态调节交互方式或内容展示 | PersoNo、CapTune、Lessons from Biophilic Design |
| **多模态交互与沉浸感** | “haptic tracing”, “embodied virtual agents”, “mixed reality”, “eye‑tracking” | 将触觉、视觉、语音、非语言行为等多通道信息统一呈现，提升沉浸感与交互自然度 | Haptic Tracing、Can LLMs Generate Behaviors、EUPHORIA |
| **信任、透明度与错误感知** | “real‑time warning”, “interpretability”, “trust”, “false negative reduction” | 向用户实时反馈技术局限或测量误差，避免误用并提升系统可信度 | Real‑Time Warning for PPG HR, PersoNo |
| **人‑AI 协作的工作流创新** | “human‑AI collaborative”, “crowd‑curation”, “socially interactive agents” | 通过 AI 辅助完成传统上成本高、需要专家经验的任务，如知识沉淀、社交内容分发、室内建模 | Burst、FlyMeThrough、Socially Interactive Agents |
| **可视化与信息解读** | “interactive visualization”, “force‑directed graph”, “legislation” | 将高度结构化、抽象的法规或政策信息转化为可交互图形，降低阅读门槛 | LegiScout |
| **可持续/自然启发的交互设计** | “biophilic design”, “affective interaction”, “built environment” | 把自然空间的多样性、感官渗透等特性引入智能建筑交互，以实现更具情感深度的体验 | Lessons from Biophilic Design |

> **总体趋势**：生成式 AI 正从“生成内容”向“管理上下文、协同工作流”转变；多模态、情境感知与用户个人化需求日益被系统化；透明度、错误感知与信任机制成为可交付产品的必备特性；人‑AI 协作的范式正从工具化向伙伴化升级。

---

## 二、代表性工作分组与详细解读  

### 1. 生成式 AI 与上下文编排  
#### 1.1 Orchid: Orchestrating Context Across Creative Workflows with Generative AI  
- **核心贡献**：提供三类上下文（项目、个人、风格）并支持**显式提及、内联选择、隐式落地**三种引用方式；实时监控每一次交互的上下文分配。  
- **方法亮点**：在 UI 中加入“Context Panel”，用户可以把文字、文件、风格示例等绑定为“Context Tokens”。AI 每轮生成前自动检索对应 Tokens，确保响应与意图相符。  
- **实验**：12 名创意工作者的 **within‑subjects** 对比实验（Orchid vs. 传统工具——网页搜索+LLM聊天+笔记本）。结果显示：Orchid 产生的作品在**新颖度**与**可实现性**均显著提升；主观感受上**意图对齐度**、**控制感**、**透明度**均高于基线。  
- **业务场景**：广告文案、电影剧本、交互原型等跨阶段、跨模型的创意项目。  

#### 1.2 Athena: Intermediate Representations for Iterative Scaffolded App Generation with an LLM  
- **核心贡献**：引入 **Storyboard、Data Model、GUI Skeleton** 三种 **intermediate representations**，帮助开发者以 **迭代、分步骤** 的方式驱动 LLM 完成完整 UI 代码生成。  
- **方法亮点**：  
  - 通过结构化的中间表示把 **多文件、跨页面** 的复杂 UI 拆解为可循环的 Prompt。  
  - LLM（未指明具体模型）在每一步只负责生成对应子文件，降低错误率。  
- **实验**：用户研究显示 **75%** 受试者偏好 Athena 胜过传统 Chatbot‑style 的“一键生成”方式。  
- **业务场景**：快速原型开发、低代码平台、教学辅助。  

#### 1.3 EUPHORIA‑RETINA：Attention‑aware 设计协作框架  
- **核心贡献**：将 **VR 中的眼动追踪**（EUPHORIA）与 **AI 代理流水线**（RETINA）结合，实现从 **隐式注意** 捕获到 **自动化设计产出** 的闭环。  
- **方法亮点**：  
  - 使用 **eye‑tracking** 捕捉设计师的视觉注意点，映射为**审美偏好向量**。  
  - RETINA 接收该向量后以 **agentic AI**（未指明具体 LLM）生成完整的 3D 设计渲染。  
- **实验**：设计师使用四种工作流（全手工→全自动）完成同一任务，EUPHORIA‑RETINA 流程在 **时间效率** 上提升 **>4 倍**；专家评审（50 人）给出的 **Worthiness** 与 **Design Effectiveness** 均最高。  
- **业务场景**：工业产品外形、概念艺术、虚拟展厅设计的“设计师‑助理”协同。  

> **共性**：三篇工作都把生成式 AI 与 **结构化/显式的中间层** 结合，以 **提升可控性、透明度** 为目标；实验均采用 **真实用户任务**，验证了 **效率与质量双提升**。

---

### 2. 个人化与情境感知  
#### 2.1 PersoNo: Personalised Notification Urgency Classifier in Mixed Reality  
- **核心贡献**：构建首个 **MR 通知紧急度数据集**（含自标注与交互行为）；提出 **多代理（multi‑agent）** 架构，利用 **大语言模型（LLM）** 分析用户回复行为模式。  
- **性能**：整体 **81.5%** 准确率，**假阴性率** 降至 **0.381**（相较基线显著下降）。  
- **关键发现**：在 MR 中，**活动情境** 与 **内容、发送者** 同等决定通知紧急度，区别于传统移动端。  
- **业务场景**：企业级 MR 会议、沉浸式教学、AR 导航中的通知过滤。  

#### 2.2 CapTune: Adapting Non‑Speech Captions With Anchored Generative Models  
- **核心贡献**：为 **DHH（聋哑）观众** 提供 **可定制的非语音字幕**，通过 **anchor‑based** 生成空间（作者提供安全转换示例）让用户在 **细节层次、表达方式、声效呈现、体裁匹配** 四个维度进行个性化。  
- **实验**：7 位字幕作者、12 位 DHH 受试者参与。结果表明：系统在维持 **创作者控制** 的同时提升 **观众情感投入**。发现了 **信息丰富度 ↔ 认知负荷** 的权衡以及 **解释性 vs. 描述性** 声音表征的张力。  
- **业务场景**：流媒体平台、在线教育、会议记录的多模态字幕服务。  

#### 2.3 Lessons from Biophilic Design: Rethinking Affective Interaction Design in Built Environments  
- **核心贡献**：通过对 **建筑师** 的访谈，提炼出三条 **情感交互设计原则**：  
  1. **空间体验多样性**  
  2. **自我反思的复杂性与摩擦**  
  3. **与外界的渗透感官交换**  
- **价值**：强调 **自然环境的多样感官** 可驱动 **自导式情感体验**，为 **智慧建筑** 的情感层面提供全新视角。  

> **共性**：三篇工作都把 **用户情境/个体差异** 放在系统决策的核心，采用 **机器学习或大语言模型** 捕捉细粒度偏好，并在实验中证实 **用户满意度** 与 **任务绩效** 的提升。

---

### 3. 多模态交互与沉浸感  
#### 3.1 Haptic Tracing: A new paradigm for spatialized Haptic rendering  
- **核心贡献**：突破传统 **触发/事件驱动** 的触觉渲染方式，推出 **“Haptic Tracing”**：借鉴 **视觉/音频渲染管线**，在 **3D 场景** 中 **传播触觉信息**，不依赖物理仿真。  
- **实现要点**：通过 **scene graph** 传播触觉属性，支持 **多振动执行体** 同步渲染；提供 **vibrotactile rendering** 框架。  
- **用户研究**：对比实验表明，加入 **触觉传播 + 多执行体** 后，用户感知的 **真实感** 与 **表现力** 明显提升。  
- **业务场景**：VR/AR 游戏、远程手术训练、数字孪生交互。  

#### 3.2 Can LLMs Generate Behaviors for Embodied Virtual Agents Based on Personality Traits?  
- **核心贡献**：提出 **personality‑prompting** 框架，以 **LLM** 生成 **语言** 与 **非语言（姿态、表情）** 行为；实验聚焦 **外向性（extraversion）**。  
- **实验**：  
  - **Experiment 1**：在 **agent‑vs‑agent** 模拟中使用语言分析与人格分类验证生成文本的外向/内向特征。  
  - **Experiment 2**：用户实验评估人类观察者对虚拟代理人格的感知准确度。  
- **结果**：LLM 能生成与设定人格相匹配的语言与相应的非语言行为，且用户能够辨识。  
- **业务场景**：教育辅导机器人、商业谈判模拟、游戏 NPC。  

> **共性**：两篇工作通过 **统一的渲染/生成框架**（场景图或 LLM Prompt）让 **触觉/行为** 与 **情境/人格** 紧密耦合，推动 **沉浸式交互** 向 **多通道一致性** 迈进。

---

### 4. 社交平台与协同创作  
#### 4.1 Burst: Collaborative Curation in Connected Social Media Communities  
- **核心贡献**：提出 **“burst”** 概念——用户先在 **小型可信群体** 中发布内容，群体可主动 **将内容向更大、更匹配的群体** 推送。  
- **实现**：移动端应用实现内容路由与自动匹配算法（细节未披露）。  
- **田野实验**：10 天、36 名用户的现场研究显示平台促成 **参与式内容策展文化**，提升了内容的适配度与传播效率。  
- **业务场景**：企业内部知识共享、兴趣社群、社区新闻聚合。  

#### 4.2 LegiScout: A Visual Tool for Understanding Complex Legislation  
- **核心贡献**：把 **静态、密集的法规图** 转化为 **交互式力导向图**，并结合 **NLP + 计算机视觉** 自动抽取法规实体及其关系。  
- **价值**：帮助政策制定者、分析师、公众在 **复杂立法网络** 中快速定位关键部门、义务与依赖，降低理解门槛。  
- **业务场景**：政府透明化平台、法律教育、合规审查系统。  

> **共性**：两篇系统都关注 **信息过载** 与 **结构化展示**，通过 **交互式可视化** + **智能匹配/抽取** 提升用户在大规模社群或制度网络中的 **发现效率** 与 **决策质量**。

---

### 5. 人‑AI 协作的工作流创新  
#### 5.1 FlyMeThrough: Human‑AI Collaborative 3D Indoor Mapping with Commodity Drones  
- **核心贡献**：将 **消费级无人机** 与 **AI 辅助的 POI 标注** 结合，实现 **室内 3D 重建**（基于摄影测量）以及 **关键点（入口、楼梯等）** 的半自动标注。  
- **实验**：12 处不同规模的室内空间；对 5 位设施管理者和 5 位普通用户的访谈显示系统在 **空间规划、资源管理、导航** 需求上表现出 **高效率** 与 **精准度**。  
- **业务场景**：智慧建筑、紧急疏散规划、资产管理。  

#### 5.2 Socially Interactive Agents for Preserving and Transferring Tacit Knowledge in Organizations  
- **核心贡献**：提出 **SIAs（Socially Interactive Agents）** 作为 **AI‑驱动的隐性知识转移推动者**，具备 **多模态行为（语言、声调、姿势）**，并采用 **LLM + Retrieval‑Augmented Generation (RAG) + Chain‑of‑Thought (CoT) prompting** 实现结构化引导。  
- **关键技术点**：  
  - **信任建立**：通过隐私保护、情感共情对话提升用户分享意愿。  
  - **应用场景**：新人入职、退休专家访谈、组织知识库自动化更新。  
- **挑战**：数据隐私、算法偏见、组织文化阻力，需要 **透明度** 与 **伦理审视**。  

> **共性**：均展示 **AI 辅助的“人类专家工作”**（空间测绘、知识捕捉）向 **半自动化、交互式** 迁移的路径，强调 **人机协同** 与 **系统可解释** 的必要性。

---

### 6. 可穿戴健康监测的透明度提升  
#### 6.1 Towards a Real‑Time Warning System for Detecting Inaccuracies in Photoplethysmography‑Based Heart Rate Measurements in Wearable Devices  
- **核心贡献**：仅依据 **PPG 派生的 HR 信号**，训练 **深
