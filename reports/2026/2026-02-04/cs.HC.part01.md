# 2026-02-04 · cs.HC · Part 1/1

> 论文数：29 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑02‑04 cs.HC（Human–Computer Interaction）每日研究动态报告**  
（共 29 篇论文，全文基于摘要信息）  

---

## 一、当日热点方向概览  

| 方向 | 关键议题 | 代表性论文 |
|------|----------|------------|
| **可访问性与盲/低视力用户** | 交互独立性、情境感知、群体参与、VR 需求感知 | 1、10、17、18 |
| **LLM / AI 代理在交互中的新角色** | 主动帮助、情感支持、隐私管理、人格化与透明化、安全‑支持性权衡 | 11、12、13、14、23、27 |
| **多模态 / 沉浸式交互技术** | fNIRS‑EEG 脑机接口、AR 可变焦显示、可触机器人、VR 触觉交互 | 6、19、20、25、28 |
| **共创与教育中的 AI** | 儿童‑AI 协同创作、教育情感脚手架、AI 对学习与认知的宏观影响 | 2、15、16 |
| **行为实验与评估方法创新** | 系统等待的时间反馈、谈判适应性测试、Fitts 法模型改进、LIME 交互可视化 | 3、5、8、21 |
| **伦理、信任与报告规范** | 作弊抑制的理论驱动信息框架、AI 可靠性与信任维修、HCI 论文报告指南 | 9、13、27 |

> **总体趋势**：从“让技术可用”向“让用户获得自主感与信任”转变；LLM/AI 代理从被动问答迈向主动、情感化、可解释的长期伙伴；真实世界数据与多模态感知成为评估与设计的新标尺；对伦理、隐私、报告透明度的关注正快速深化。

---

## 二、代表性工作及其核心贡献  

### 1. 可访问性技术系列  

| 论文 | 核心贡献 | 方法亮点 | 研究场景 / 受众 | 实验/评估 |
|------|----------|----------|----------------|-----------|
| **[1] Making Videos Accessible for Blind and Low Vision Users Using a Multimodal Agent Video Player** | 首个基于 **Multimodal Large Language Model (MLLM)** 的交互式视频播放器（MAVP），实现“交互式可访问模式”。 | 通过 **多层提示编排（multilayered prompt orchestration）** 将对话式 AI 融入视频播放，支持用户主动询问、导航与内容说明。 | 盲/低视力（BLV）用户的日常视频观看需求。 | 采用 18 场以用户为中心的设计访谈 + 8 人质性研究，证明对话提升独立感与信任，即使出现“幻觉”也可通过元对话修复信任。 |
| **[10] Robot-Assisted Group Tours for Blind People** | 将移动机器人用于 **混合视觉群体**（盲人与视力正常者）导览，关注群体互动而非单用户辅助。 | 机器人提供导航安全感、环境信息的同步播报；通过访谈提炼需求并实现原型。 | 博物馆/科技馆的现场团体导览。 | 实地实验（8 名盲人 + 8 名视力者）展示机器人提升安全感、信息获取方式的偏好，并指出群体参与仍存的挑战。 |
| **[17] VRARE: Using Virtual Reality to Understand Accessibility Requirements of Color Blindness and Weakness** | VR 环境下逼真模拟色盲/色弱，帮助软体团队在 **需求讨论** 阶段直接感受视觉缺陷。 | 3D Web‑based 沉浸式界面 + 交叉团队协作实验。 | 软件团队在设计 UI（以健身网站为例）时需考虑色觉障碍。 | 24 人（6 支团队）实验显示 VR 能提升用户体验、降低工作负荷。 |
| **[18] Discussing Your Needs in VR: A Novel Approach through Persona‑based Stakeholder Role‑Playing** | 通过 **实时语音转文字** 自动生成人物角色（Persona），在 VR 中进行需求讨论。 | 结合自动 Persona 生成与沉浸式角色扮演，降低讨论工作量。 | 需求工程、可访问性需求的跨团队沟通。 | 18 位参与者实验表明高社交在场感、可用性好，且基于 Persona 的讨论工作负荷更低。 |

> **共性**：均强调 **“赋能而非仅仅辅助”**；采用沉浸式或对话式技术让盲/低视力用户在社会情境中获得安全感与主动权。  

### 2. LLM / AI 代理在交互、隐私与健康中的新角色  

| 论文 | 核心贡献 | 方法亮点 | 场景 / 受众 | 实验/评估 |
|------|----------|----------|------------|-----------|
| **[11] Informing Robot Wellbeing Coach Design through Longitudinal Analysis of Human‑AI Dialogue** | 首次对 **LLM‑based 健康教练** 的 3 个月、4352 条对话进行内容分析，抽象出用户主导、寻求指导、情感表达等交互模式。 | 长期自然语言日志分析 + 细粒度对话行为编码。 | 大学生日常健康/目标设定辅导。 | 对话模式洞察用于提出 **自主性、脚手架、伦理边界** 的设计建议。 |
| **[12] ProAgentBench: Evaluating LLM Agents for Proactive Assistance with Real‑World Data** | 构建 **真实用户行为日志**（>500 小时）的大规模主动辅助基准，填补了合成数据与连续工作流的空白。 | **层次化任务框架**：预测干预时机 + 生成帮助内容；提供 **burstiness (B=0.787)** 的真实交互特征。 | 各类需要主动预判的企业/个人工作流（如日程管理、文档编辑）。 | 基准评测显示：使用历史记忆与真实训练数据能显著提升预测准确率。 |
| **[13] The Supportiveness‑Safety Tradeoff in LLM Well‑Being Agents** | 系统性评估 **支持度（supportiveness）** 与 **安全性（safety）** 之间的冲突：不同系统提示（moderately‑supportive、strongly‑validating）对 6 种 LLM 的影响。 | 采用 **LLM judge 框架**（对齐人类评分）进行大规模合成查询实验（80 条 × 3 提示 × 6 模型）。 | 心理健康/福祉对话机器人。 | 结果：中等支持提升共情且不损安全；强支持导致安全显著下降，模型间差异大。 |
| **[14] PersoPilot: An Adaptive AI‑Copilot for Transparent Contextualized Persona Classification and Personalized Response Generation** | 将 **人格特征** 与 **情境上下文** 融合的 AI‑Copilot，提供 **透明的解释** 与 **主动学习** 的标签循环。 | 双端交互：用户可视化说明、分析师端的主动学习驱动分类。 | 个性化服务平台（推荐、客服等）。 | 通过实时解释与标签更新实现持续适配，展示跨域人格‑情境协同的技术路线。 |
| **[23] From Fragmentation to Integration: Exploring the Design Space of AI Agents for Human‑as‑the‑Unit Privacy Management** | 提出 **“Human‑as‑the‑Unit”** 视角的隐私管理范式，生成 9 种 AI 代理概念并通过 **速配调查**（116 人）进行偏好评估。 | 访谈发现 9 类跨情境隐私挑战，概念评估显示 **事后共享管理**（半/全自动）最受信任。 | 普通互联网用户的跨平台数字足迹管理。 | 揭示用户更倾向于让 AI 自动“修复”已共享内容，而非自行手动管理。 |
| **[27] Reporting and Reviewing LLM‑Integrated Systems in HCI: Challenges and Considerations** | 系统梳理 HCI 论文在 **LLM 集成报告** 时的困惑与冲突，提出 **12 条报告/评审指南**。 | 通过 18 位作者访谈 + 6 位专家反馈，捕捉作者‑评审之间的信任缺口与技术严谨性差异。 | HCI 社群、期刊/会议评审。 | 强调 **提示透明度、模型选择、伦理声明** 的情境化平衡，帮助构建更可信的学术生态。 |

> **共性**：所有工作都围绕 **“可信、可解释、可持续”** 的 AI 代理展开，尤其关注 **主动性**（ProAgentBench）、 **情感支持与安全**（Supportiveness‑Safety）以及 **隐私协同**（Human‑as‑the‑Unit），并提供了从数据、方法到报告的全链路思考。

### 3. 多模态、沉浸式与新交互技术  

| 论文 | 核心贡献 | 方法亮点 | 场景 / 受众 | 实验/评估 |
|------|----------|----------|------------|-----------|
| **[6] A Multimodal fNIRS‑EEG Dataset for Unilateral Limb Motor Imagery** | 首个公开 **EEG + fNIRS** 多模态数据集（MIND），支持 **四向上肢运动想象**（单臂多方向）。 | 64‑channel EEG (1 kHz) + 51‑channel fNIRS (≈48 Hz)；对时空特征进行系统分析，验证混合 BCI 分类提升。 | 神经康复、精准 BCI 控制研发。 | 30 受试者数据，提供基准分类结果，推动跨模态解码研究。 |
| **[19] Adaptive Prompt Elicitation for Text‑to‑Image Generation** | 提出 **信息论驱动的交互式提示引导 (APE)**，通过视觉查询迭代捕捉用户潜在意图，提升文本‑图像模型的对齐度。 | 将 **语言模型先验** 转化为可解释的特征需求，动态生成可视化查询并整合为高效 Prompt。 | 创意设计、艺术生成用户。 | 在 IDEA‑Bench & DesignBench 上实现 *19.8%* 对齐感提升，用户实验（128 人）证实无额外工作量。 |
| **[20] PuppetAI: A Customizable Platform for Designing Tactile‑Rich Affective Robot Interaction** | 建立 **软体机器人** 的四层解耦软件架构（感知‑情感‑调度‑执行），并提供 **可编程的手偶式手势库**。 | 采用 **电缆驱动** 的模块化触觉执行器，配合情感模型实现声纹‑手势即时映射。 | 社交机器人、情感交互实验平台。 | 展示多种细腻手势实现，强调成本降低与可定制性。 |
| **[25] VR Calm Plus: Coupling a Squeezable Tangible Interaction with Immersive VR for Stress Regulation** | 首次将 **压力感应绒毛玩具** 融入 VR 场景，用户通过“挤压”改变虚拟氛围，实现**主动放松**。 | 多模态生理监测（HR、GSR、PRV）+ 主观情感量表 (PANAS‑X)。 | 受压情况下的情绪调节与沉浸式治疗。 | 与仅视觉基线比较，挤压交互显著提升正向情感、降低心率并保持自主神经灵活性。 |
| **[28] Varifocal Displays Reduce the Impact of the Vergence‑Accommodation Conflict on 3D Pointing Performance in Augmented Reality Systems** | 实证评估 **可变焦（varifocal）AR 显示** 对 **3D 指点** 性能的缓解效果。 | 采用 ISO 9241‑411 的 Fitts‑law 任务，比较 varifocal 与固定焦点两种视觉呈现。 | AR 交互、工业/教育场景。 | 24 人实验显示整体性能提升，但受个体基线差异影响显著，提示设计需考虑用户差异化。 |
| **[8] Normalizing Speed‑accuracy Biases in 2D Pointing Tasks with Better Calculation of Effective Target Widths** | 对 **Fitts 法** 中 **有效目标宽度 (Wₑ)** 的计算提出改进：比较 **单变量 VS 双变量** 标准差。 | 大规模众包实验（346 名）覆盖三种速度‑精度偏置。 | 人机交互评测、交互技术基准。 | 单变量方法在所有偏置下均提供更高模型相关性与更稳健的吞吐率，建议采用此计算方式。 |
| **[21] Vivifying LIME: Visual Interactive Testbed for LIME Analysis** | 开发 **LIMEVis**，在可视化界面中一次性展示多张图像的 LIME 解释并支持实时编辑。 | 交互式编辑可直接观察对模型分类的局部影响，帮助定位关键特征。 | XAI 研究、模型调试工具。 | 案例展示可快速发现模型对特定局部的过度依赖。 |

> **共性**：强调 **“交互反馈闭环”**（从生理/感知信号到渲染/动作再回到系统），并通过**真实用户实验**验证技术价值。  

### 4. 行为实验与评估方法创新  

| 论文 | 核心贡献 | 方法亮点 | 场景 / 受众 | 实验/评估 |
|------|----------|----------|------------|-----------|
| **[3] Counting the Wait: Effects of Temporal Feedback on Down
