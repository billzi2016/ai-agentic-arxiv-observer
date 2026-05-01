# 2026-04-27 · cs.HC · Part 1/1

> 论文数：16 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑04‑27 **cs.HC（人机交互）** 日报  
**共计 16 篇论文**  

> 本报告基于当天公开的 16 篇标题+摘要，完整、客观地提炼每篇工作的核心贡献、技术要点、实验场景和潜在影响。全文采用中文，专有名词、模型、数据集、方法名称均保持英文原形，力求信息密度高、结构清晰，兼顾学术与科普读者。

---

## 一、热点方向概览  

| 序号 | 方向 | 涉及论文（编号） |
|------|------|----------------|
| 1 | **多模态感知与身份辨识**（头部运动、视频‑语言、声纹/说话人识别） | 1、4、16 |
| 2 | **社会化 AI 与不确定性处理**（LLM 对模糊社交情境的解释、隐私倡导、用户同理心） | 2、9、15 |
| 3 | **协作感知与评价量表**（人‑AI 合作感知、团队感知） | 8 |
| 4 | **可视化交互与显示适配**（移动健康可视化、视频在 Grammar of Graphics 中的集成、模糊对指向任务的影响） | 7、13、10 |
| 5 | **游戏化、众包与参与式科研**（公民科学游戏、诈骗对话对齐、推荐系统多代理） | 5、3、6 |
| 6 | **非侵入式安全与风险感知**（诈骗对话对齐、头部运动定位用于噪声环境语音增强） | 1、3 |
| 7 | **面向可解释/可控的对话系统**（身份感知记忆、PersonaFlow） | 9、16 |

> *整体趋势*：**跨模态与多代理技术在提升感知、个性化及安全性方面表现出强劲增长**；与此同时，**对人工智能系统在社交、伦理和合作感知层面的“可解释性”和“不确定性保持”提出了更细致的研究需求**。在交互设计层面，**移动端健康可视化、模糊显示适配以及视频可视化的声明式编程**逐渐走向成熟。  

---

## 二、代表性工作与细分解读  

### 1️⃣ 多模态感知与身份辨识  

| 编号 | 论文 | 关键贡献 | 方法要点 | 实验/评估 |
|------|------|----------|----------|-----------|
| **1** | *Towards Localizing Conversation Partners using Head Motion* | 首次利用 **智能眼镜的 IMU**（惯性测量单元）实现 **“声学兴趣区”**（Acoustic Zones of Interest）定位；提出 **HALo**（Head‑orientation‑based Acoustic zone localization) 网络 + **CoCo**（Conversation Count classifier）两段式系统。 | - 将头部姿态视作行为线索，结合事先估计的对话人数； <br> - HALo 将 IMU 序列映射到空间方向； <br> - CoCo 仅用 IMU 判断对话伙伴数量（准确率 0.74）。 | - 与现有空间音频定位方法比较，提升 21%； <br> - 在多噪声、多人对话情境中展示端到端语音增强的可行性。 |
| **4** | *IntentVLM: Open‑Vocabulary Intention Recognition through Forward‑Inverse Modeling with Video‑Language Models* | 在 **人‑机器人交互** 中实现 **开放词汇意图识别**，首次引入 **前‑逆模型**（Forward‑Inverse Modeling）概念，显著降低生成式推理的幻觉。 | - 先用 VLM（Video‑Language Model）生成候选目标集合（Forward）； <br> - 再通过结构化推理网络进行目标筛选（Inverse），形成闭环。 | - 在 **IntentQA** 与 **Inst‑IT Bench** 两大基准上达到最高 80% 的准确率，较基线提升约 30%，逼近人类水平。 |
| **16** | *AFA: Identity‑Aware Memory for Preventing Persona Confusion in Multi‑User Dialogue* | 解决 **共享语音助理** 中的 *persona confusion*（身份混淆）问题，提出 **Adaptive Friend Agent (AFA)** 框架。 | - 将 **说话人识别** 与 **每用户独立记忆库** 结合，实现身份感知路由； <br> - 构造了 **PAT**（Personalized Agent chaT）数据集：58 k 条对话、133 个角色、12 种真实场景。 | - 在 5 种 LLM（包括 LLaMA‑2‑70B）上评测，PAT‑微调模型在 **Persona Attribution Accuracy (PAA)** 上从 35.7% 提升至 61.3%； <br> - 人工标注的主观评测显示“个性化感受”显著提升。 |

> **共性**：三篇工作均通过**行为信号（头部姿态、视频、说话声纹）**为传统的语音或文字模型提供额外的约束，实现更精准的**意图/身份定位**；并都在 **真实噪声/多用户** 场景下进行端到端评估，展示了从实验室到真实使用的可迁移性。  

> **差异亮点**：  
> - 1 侧重 **低功耗惯性传感**（适用于可穿戴设备），并直接与 **语音增强** 结合；  
> - 4 将 **视频‑语言** 与 **结构化推理** 融合，聚焦机器人对“开放词汇”意图的理解；  
> - 16 强调 **身份路由** 与 **记忆分离**，并贡献了大规模 **合成多用户对话** 数据集。  

---

### 2️⃣ 社会化 AI 与不确定性/隐私处理  

| 编号 | 论文 | 关键贡献 | 方法要点 | 实验/评估 |
|------|------|----------|----------|-----------|
| **2** | *What Did They Mean? How LLMs Resolve Ambiguous Social Situations across Perspectives and Roles* | 系统性分析 **LLM**（GPT、Claude、Gemini）在 **模糊社交情境**（如冷淡上司、暧昧朋友）中的解释倾向。 | - 设计 4 类情境（恋爱、师生、职场、友谊），每类 18 条案例； <br> - 编码 LLM 回答的“保留不确定性”(uncertainty‑preserving) 与“闭合解释”(closure) 方式。 | - 仅 12.5% 的回答真正保留不确定性；其余 87.5% 通过 **叙事对齐、叙事逆转、规范建议或带有暗示的语言** 达成单一结论。 <br> - 叙事视角（第一人称 vs 第三人称）显著影响闭合路径。 |
| **9** | *Putting a Face to the Issue: Fostering User Empathy of Open Source Software Developers With PersonaFlow* | 将 **可编辑用户画像** 自动生成并嵌入 OSS **issue tracker**，提升开发者对用户的同理心。 | - 基于 OSS 仓库的提交、评论等 **artifact** 自动抽取 persona（可编辑）； <br> - 在 13 名 OSS 开发者的实验中观察行为变化。 | - 大多数受试者报告对用户的认知方式发生了转变； <br> - 超过半数改写响应时加入了 **共情语言、定制解释或提升优先级**。 <br> - 通过两种路径（情感投入 vs 实务三角）实现同理心提升。 |
| **15** | *"We Wanted to Do Better Than the Law": Exploring UI/UX Designers' Privacy Advocacy in Practice* | 揭示 **UI/UX 设计师** 在团队协作中如何推动 **隐私保护**，并提出针对设计师的支持框架。 | - 12 位在职隐私倡导设计师的半结构化访谈； <br> - 分析个人价值观、组织文化、跨职能冲突等因素。 | - 发现 **个人/情境因素** 决定设计师对隐私的重视程度； <br> - 设计师面临的主要挑战：业务目标 vs 隐私、团队沟通不畅、技术实现限制。 <br> - 提出 **组织层面支持、设计师工具链、社区建设** 三大建议。 |

> **共性**：三篇工作从 **“人为因素”** 切入，关注 **AI 或设计系统在社会交互层面的价值取向**（是否保留不确定性、是否提升同理心、是否维护隐私）。  
> **差异亮点**：  
> - 2 通过 **大规模语言模型** 的答案结构化分析，提出 **“不确定性保持”** 作为新设计目标；  
> - 9 提供 **自动化 persona 生成工具**，实证表明技术可直接影响 **开发者的行为**；  
> - 15 侧重 **组织与流程层面**，提供 **政策与工具的双向建议**，补足技术层面以外的隐私保障。  

---

### 3️⃣ 协作感知与评价量表  

| 编号 | 论文 | 关键贡献 | 方法要点 | 实验/评估 |
|------|------|----------|----------|-----------|
| **8** | *Measuring Successful Cooperation in Human‑AI Teamwork: Development and Validation of the Perceived Cooperativity and Teaming Perception Scales* | 首次提供 **两套理论驱动的量表**（PCS、TPS）来量化 **人‑AI 合作的主观质量**，并实现 **跨域（人‑人、人‑AI）可比**。 | - PCS 基于 **Joint Activity Theory**，聚焦单次交互中的合作感知； <br> - TPS 基于 **Evolutionary Cooperation Theory**，捕获长期 “团队感” 的形成。 | - 三轮实验（总 N=409）涉及合作纸牌游戏、LLM 对话、决策支持系统； <br> - 量表显示 **高内部一致性 (α>0.85)**，并能区分不同合作伙伴的质量； <br> - 与客观表现指标（成功率、响应时间）呈显著相关。 |

> **价值**：提供 **统一、可复用的测量工具**，为后续人‑AI 协作系统的用户研究提供标准化基线。  

---

### 4️⃣ 可视化交互与显示适配  

| 编号 | 论文 | 关键贡献 | 方法要点 | 实验/评估 |
|------|------|----------|----------|-----------|
| **7** | *Envisioning Mobile Data Visualization Libraries for Digital Health* | 提出 **专门面向移动健康（mHealth）** 的可视化库概念，指出现有库缺乏 **健康语义（正常范围、阈值、目标）** 与 **小屏幕交互** 的专属支持。 | - 设计原则：智能默认值、内建健康标注、流畅交互； <br> - 通过对比现有桌面/通用移动库的功能缺口进行论证。 | - 主要为 **概念性** 论文，未提供实现代码，但提供了 **需求模型** 与 **设计指南**，可直接指导后续框架实现。 |
| **13** | *Vega‑Video: Integrating Video into the Grammar of Graphics* | 将 **视频数据**（同步、标注、变换）纳入 **Vega** 声明式可视化语法，实现 **高性能、可组合** 的视频可视化。 | - 引入三类抽象：**同步 (synchronization)、注释 (annotation)、转换 (transformation)**； <br> - 采用 **split‑signal architecture** 将即时数据流与视频播放器状态解耦； <br> - 编译时检测 **连续抓取 (scrubbing)** 交互，实现 **4× 响应提升**； <br> - 利用 VOD 协议进行 **实时视频转码**，保持 <200 ms 延迟。 | - 通过基准用例（多小时长视频）验证 **子 200 ms 更新** 与 **高帧率渲染**。 |
| **10** | *Blur Effects on User Performance in Target‑Pointing Tasks* | 系统量化 **显示模糊**（焦距或视力差导致）对 **指向任务**（Fitts’ Law）表现的影响，并提出 **模糊感知的适配模型**。 | - 实验：不同模糊强度、目标大小、距离的组合； <br> - 结果表明 **运动时间 & 错误率** 随模糊增大而显著上升，且小目标受影响更大； <br> - 提出 **基于模糊的 Fitts‑law 拓展模型**，预测误差与时间。 | - 后续实验通过 **个体化目标大小调节** 减弱模糊影响，验证模型在 **自适应 UI** 场景的可行性。 |

> **共性**：三篇工作均关注 **“在受限感知条件下提升交互可用性”**，分别从 **库层面、声明式语法层面、行为模型层面** 提出解决方案。  

---

### 5️⃣ 游戏化、众包与参与式科研  

| 编号 | 论文 | 关键贡献 | 方法要点 | 实验/评估 |
|------|------|----------|----------|-----------|
| **5** | *From Players to Participants: Citizen Science and Video Games to Understand Cognition* | 综述 **游戏化公民科学** 在认知研究中的现状，系统阐释 **“玩家→参与者”** 的转化机制。 | - 归纳 **Sea Hero Quest**、**The Music Lab** 等案例的 **可扩展性、生态有效性、公众参与** 三大优势； <br> - 分析 **游戏设计、科学严谨性、伦理安全** 的冲突与平衡。 | - 通过访谈与文献回顾，总结成功关键因素（游戏化激励、数据质量控制、开放数据）与挑战（设计成本、伦理审查）。 |
| **3** | *Making Sense of Scams: Understanding Scam Conversations Through Multi‑Level Alignment* | 引入 **多层对齐（lexical/syntactic 与 semantic/situation‑model）** 作为 **诈骗对话检测** 的新信号，填补现有“快照式”检测的空白。 | - 基于 **Interactive Alignment Model**，构建 **低层对齐分数** 与 **高层对齐分数**； <br> - 真实诈骗对话实验显示：**高层对齐** 在对话逼近诈骗阶段时显著下降，低层对齐保持稳定。 | - 用户实验（30 人）对比 **无提示** 与 **多层对齐提示**：Precision ↑0.25、Recall ↑0.16、F1 ↑0.21； <br> - 消融实验证实 **跨层组合** 效果最显著。 |
| **6** | *How Personal Characteristics Shape User Exploration of Diverse Movie Recommendations with a LLM‑Based Multi‑Agent System* | 探讨 **LLM‑驱动的多代理推荐系统** 在提升 **推荐多样性** 方面的个体差异影响。 | - 构建 **单代理基线** 与 **多代理系统**（每个代理聚焦不同主题/风格）； <br
