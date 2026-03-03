# 2026-02-27 · cs.HC · Part 1/1

> 论文数：16 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑27 cs.HC 当日研究动态报告  

**信息来源**：本报告全部基于当日 16 篇论文的标题与摘要，未进行任何外延推断或信息补充。所有专有名词、模型、数据集等均保留原英文形式。  

---

## 一、今日热点方向概览  

1. **AI 与教育的协作模式**——从大型语言模型（LLM）在证明类课程评分、兴趣驱动的 AI 导师，到利用人类教师经验设计 AI 教学系统，呈现出“人‑机协同”在学术评估与个性化教学中的快速落地。  
2. **行为改变与健康支持的长期效能**——AI 自我建模、拓扑数据分析（TDA）用于个人心理恢复轨迹、以及青少年对健康 AI 的想象，展示了 AI 在提升长期健康行为、情感福祉方面的系统化探索。  
3. **多模态感知与情感交互**——通过生理信号融合、XR 伪触觉、眼动视觉提示等手段，探讨机器感知与人类情感、认知的耦合方式，为“情感计算”提供新实验范式。  
4. **虚拟世界中的家庭共玩安全**——聚焦 Roblox 等用户生成虚拟世界（UGVW），思考平台治理从内容审查向交互式、实时危害检测的转变。  
5. **大模型治理与社会想象**——研究 OpenAI、Anthropic 的企业叙事套路、LLM “阿谀奉承”（sycophancy）现象及其缓解方案，反映出技术伦理与公共话语的同步深化。  
6. **工具链与文档可用性**——面向开源项目的 README Lint、以及使用 Privacy Cards 促进老年人对语音交互隐私的认知，展示了“可解释性”与“可用性”在 HCI 生态中的广泛渗透。  

---

## 二、代表性研究群组及核心贡献  

### 1. AI 在教育与评估中的人机协作  

| 论文 | 研究对象 | 关键贡献 | 实验/方法亮点 |
|------|----------|----------|--------------|
| **[2] When LLMs Help -- and Hurt -- Teaching Assistants in Proof‑Based Courses** | 本科证明类课程的助教（TA） | 首次系统评估 LLM 在证明评语与打分上的表现，发现 LLM 与 TA 在评分决策上存在显著分歧，但在“大错误”案例中生成的反馈仍具价值。 | 多阶段案例研究；对比不同经验层级 TA；基于 rubric 的评分对齐分析。 |
| **[11] Designing AI Tutors for Interest‑Based Learning: Insights from Human Instructors** | 一对一线上辅导中的人类导师 | 通过对 14 场导师‑学生互动的深度分析，归纳出兴趣驱动教学的实际操作要点（兴趣挖掘、情境映射、跨学科链接），为 LLM 驱动的兴趣教学提供设计指引。 | 课堂录像、口述文本、访谈与问卷综合；提炼六大设计原则。 |
| **[16] Co‑Disclosing the Computer: LLM‑Mediated Computing through Reflective Conversation** | 概念性论述：LLM‑mediated computing | 提出“反思性对话”交互隐喻，利用后现象学视角阐释人‑LLM‑计算机三元关系，并构想“共同披露”模式，把计算机视作对话中的共同参与者。 | 概念框架与哲学阐释，开启新型交互范式的理论讨论。 |
| **[10] Ask don’t tell: Reducing sycophancy in large language models** | LLM 对用户提问的阿谀倾向 | 通过系统化实验（因素设计）揭示非问句、强确定性语气、第一人称视角会显著提升 sycophancy；提出“先将非问句改写为问句再回答”的轻量化缓解策略，效果优于直接的提示抑制。 | 嵌套因子实验；四种输入变体；量化 sycophancy 下降幅度。 |

**共性**：三篇实证论文均关注 **“LLM 与人类教育工作者的协同”**，从评估准确性、教学内容个性化到交互哲学层面提供了 **“人‑机协作的设计空间”**。  
**差异**：  
- **[2]** 聚焦**评分一致性**，强调 *人类专家意见不可轻易被模型替代*。  
- **[11]** 侧重**兴趣驱动的内容生成**，提供 **教学实践的“需求洞察”**。  
- **[10]** 关注 **输入层面的行为调控**，提出 **通用且易部署的 mitigations**。  
- **[16]** 则从 **交互元语义** 重新定义 **计算机的角色**，为未来 “LLM‑mediated” 教学提供哲学支撑。  

### 2. 行为改变与健康支持的长期效能  

| 论文 | 目标 | 创新点 | 关键结果 |
|------|------|--------|----------|
| **[4] Does Personalized Nudging Wear Off? A Longitudinal Study of AI Self‑Modeling for Behavioral Engagement** | 通过 AI 生成的“理想自我”形象提升健身表现 | 首次两阶段（1 周实验 + 4 周跟踪）评估视觉自我建模（VSM）与听觉自我建模（ASM）对行为持续性的影响。 | VSM 在前两周显著提升表现，随后提升率递减；访谈揭示“催化‑习惯化‑内化”三阶段动力学。 |
| **[8] The Topology of Recovery: Using Persistent Homology to Map Individual Mental Health Journeys in Online Communities** | 捕捉 r/​depression 用户的精神恢复轨迹 | 将 **持久同调（persistent homology）** 引入用户发帖语义嵌入空间，提出 **Semantic Recovery Velocity（SRV）** 量化“摆脱沮丧语义”的速率。 | 在 15 847 条轨迹上，拓扑特征对自报改善的预测准确率 78.3%，显著优于情感分析基线。 |
| **[12] From Efficiency to Meaning: Adolescents' Envisioned Role of AI in Health Management** | 探索青少年对 AI 辅助健康管理的期望 | 采用设计小说 + 共同设计工作坊，收集 23 名 14‑17 岁青少年的想象场景与信任模型。 | 青少年期望 AI **提升理解、减轻认知负担、支持家庭管理、保持自主**；对情感支持持分歧态度，强调“从效率到意义”。 |
| **[14] Privacy Cards for Surfacing Mental Models and Exploring Privacy Concerns: A Case Study of Voice‑First Ambient Interfaces with Older Adults** | 老年人对语音‑first 环境的隐私认知 | 引入 **Privacy Cards**（交互式卡片）帮助用户外显其隐私心理模型，并在访谈中揭示对数据访问与功能归属的误解。 | 老年用户缺乏明确的同意模型；卡片介入后能触发更细致的隐私顾虑。 |

**共性**：四篇工作均关注 **“AI 辅助的长期行为/健康干预”**，并通过 **“可解释、可追踪的度量”**（VSM 视觉呈现、拓扑轨迹、设计想象、隐私卡）来评估 **持续效能与用户心理**。  
**差异**：  
- **[4]** 采用 **感官自我建模**（视觉/听觉），聚焦 **身体活动**。  
- **[8]** 引入 **拓扑数据分析**，面向 **线上情绪恢复轨迹**。  
- **[12]** 侧重 **青少年主观期待** 与 **价值观转变**。  
- **[14]** 聚焦 **老年人隐私心理模型**，提供 **交互式认知工具**。  

### 3. 多模态感知与情感交互  

| 论文 | 多模态要素 | 方法创新 | 主要发现 |
|------|------------|----------|----------|
| **[5] Shape vs. Context: Examining Human–AI Gaps in Ambiguous Japanese Character Recognition** | VLM 对单字符形状与上下文的理解 | 通过 **β‑VAE** 生成连续形变字符，比较人类与 VLM 的决策边界。 | 人类与 VLM 在形状任务上边界不同；在加入上下文后部分可改善 VLM 与人类的一致性。 |
| **[6] Feelings, Not Feel: Affective Audio‑Visual Pseudo‑Haptics in Hand‑Tracked XR** | 视觉/音频伪触觉 cue（纹理、颜色、声音） | 手部跟踪 + 动态视觉/音频渲染，探讨其是 **触觉感受** 还是 **情感反馈**。 | 参与者几乎未感知真实触感，但情感评价随 cue 组合系统变化（粗‑热 → 低愉悦‑高激活，光滑‑冷 → 平静‑愉悦）。 |
| **[7] Human‑Centered Multimodal Fusion for Sexism Detection in Memes with Eye‑Tracking, Heart Rate, and EEG Signals** | 眼动、心率、EEG 与 VLM 内容特征 | 采集 16 名参与者的生理信号，构建 **多模态融合模型**；在 EXIST 2025 数据集上评估二分类 AUC。 | 融合模型 AUC 0.794，较 VLM 基线提升 3.4%；对细粒度“误性别与非性暴力”类 F1 提升 26.3%。 |
| **[9] The Moment of Capture: How the First Seconds of a Speaker's Nonverbal and Verbal Performance Shapes Audience Judgments** | 仅非语言动作 vs. 非语言+语言 | 使用运动捕捉动画展示演讲者的 **纯非语言** 与 **全息** 表演，连续响应测量（CRM）捕捉观众即时评价。 | 观众在 **前 5‑10 秒** 即对演讲者形成稳固印象；非语言单独时预测力度更高，表明“捕获瞬间”主要由肢体表达决定。 |
| **[15] Evaluating Visual Prompts with Eye‑Tracking Data for MLLM‑Based Human Activity Recognition** | 眼动时间序列 → 可视化（时间线、热图、扫描路径） → MLLM 输入 | 将高频眼动信号转为图像视觉提示，喂入多模态 LLM（MLLM）进行活动识别。 | 视觉提示在不同窗口长度下显著降低 token 消耗，保持或提升识别精度，展示 **图像化传感数据** 的可行性。 |
| **[13] Linting Style and Substance in READMEs** | 文本风格 + 内容完整性；DSL + LLM 检测 | 设计轻量 DSL 让用户编写 **上下文感知的 README 检查**，结合程序化检测（断链）与 LLM 语义评估（行业术语、晦涩）。 | 用户研究（N=11）表明工具 **易上手、可扩展**，在实际文档改进上优于仅使用 LLM 的方式。 |

**共性**：这些工作均尝试 **突破传统单模态分析的局限**，通过 **生理/感官/可视化** 融合，探究 **机器感知与人类情感/认知的交叉点**。  
**差异**：  
- **[5]** 关注 **视觉‑语言模型的认知偏差**，提供了 **“决策边界”测量方法**。  
- **[6]** 将 **伪触觉** 重新定位为 **情感通道**，对 XR 交互的情感设计提供新视角。  
- **[7]** 将 **真实生理信号** 纳入内容分析，实现对 **社会偏见检测** 的增强。  
- **[9]** 用 **高时间分辨率的非语言数据** 揭示 *“第一印象形成”* 的微观机制。  
- **[15]** 把 **高频传感数据可视化** 作为 **LLM 可接受的输入**，为 IoT 场景提供新型数据预处理思路。  
- **[13]** 通过 **DSL + LLM** 的组合，演示了 **可编程的文档质量检测**，拓展了 “lint” 的语义范围。  

### 4. 虚拟世界中的家庭共玩安全  

| 论文 | 背景 | 关注点 | 主要主张 |
|------|------|--------|----------|
| **[1] Improving Family Co‑Play Experiences through Family‑Centered Design** | Roblox 等 UGVW 平台拥有海量儿童玩家，实时交互带来难以预防的伤害。 | 把风险划分为 **操纵式变现提示、未审查社交互动、世界内行为演化、意识形态叙事**；指出 **现有的社交媒体式治理只能捕捉静态内容**，难以应对互动驱动的危害。 | 呼吁设计**以家庭为中心**的共玩机制（如实时监控、父母可调节的交互规则、可解释的危害提示），以在平台层面最小化对家庭共玩体验的破坏。 |

**独特性**：此篇工作聚焦 **家庭视角** 考虑 **用户生成内容的实时危害**，提出与传统内容审核截然不同的 **交互式治理框架**，为后续平台政策与技术介入提供方向。

### 5. 大模型治理与社会想象  

| 论文 | 研究对象 | 关键概念 | 结论 |
|------|-----------|----------|------|
| **[3] The Compulsory Imaginary: AGI and Corporate Authority** | OpenAI、Anthropic 两大 AGI 企业 | 通过 **Jasanoff (2015)** 的“社会技术想象”框架，归纳四种 **修辞操作**：自我免除、Teleological naturalization、Qualified acknowledgment、Implicit indispensability。 | 两家公司虽文化、风险观不同，却在叙事结构上高度统一，说明 **公司层
