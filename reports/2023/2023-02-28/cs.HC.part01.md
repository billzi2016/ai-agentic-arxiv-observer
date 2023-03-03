# 2023-02-28 · cs.HC · Part 1/1

> 论文数：8 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑02‑28 cs.HC（人类‑计算机交互）每日研究动态报告**  
（共 8 篇论文，涵盖电竞生理监测、交互式 AI 舒适度、手势控制、残障直播可达性、跨代 VR 通信、可穿戴传感器开源平台、网络恋爱诈骗系统综述以及可解释推荐系统的信任感研究）

---

## 一、热点方向概览  

1. **多模态生理与行为监测**  
   - 《Measuring arousal and stress physiology on Esports, a League of Legends case study》与《WEARDA: Recording Wearable Sensor Data for Human Activity Monitoring》分别从**电竞选手的自主神经系统响应**与**可穿戴传感器数据采集平台**两条主线出发，展示了对人类生理信号的精准捕获与分析在 HCI 中的应用潜力。  

2. **交互式 AI 与用户感知**  
   - 《A Study of Comfortability between Interactive AI and Human》、《Continuous interaction with a smart speaker via low‑dimensional embeddings of dynamic hand pose》以及《Steering Recommendations and Visualising Its Impact: Effects on Adolescents' Trust in E‑Learning Platforms》聚焦**用户对 AI 系统的舒适度、可控性与透明度**，强调“控制感”(control) 与“可解释性”(explainability)是提升接受度的关键因素。  

3. **包容性与可达性设计**  
   - 《Sparkling Silence: Practices and Challenges of Livestreaming Among Deaf or Hard of Hearing Streamers》、以及《Bridging the Generational Gap: Exploring How Virtual Reality Supports Remote Communication Between Grandparents and Grandchildren》分别从**听障直播者**与**跨代虚拟现实沟通**两个弱势群体出发，探讨了交互介面在多感官、文化与代际差异下的适配需求。  

4. **社会计算与网络安全**  
   - 《Tainted Love: A Systematic Review of Online Romance Fraud》提供了对**网络恋爱诈骗**文献的系统梳理，为技术防护、政策制定与受害者援助提供了结构化的研究基线。  

整体来看，2023‑02‑28 的 cs.HC 研究呈现出**“多模态感知+用户赋能+包容性设计+社会风险评估”**四大趋势交叉融合的格局。

---

## 二、代表性工作细分与深度解读  

### 1. 多模态生理监测  

| 论文 | 核心贡献 | 方法与实验 | 关键发现 |
|------|----------|------------|----------|
| **Measuring arousal and stress physiology on Esports, a League of Legends case study** | 首次在**电竞竞技场**中系统测量**皮肤电反应(Electrodermal Activity, EDA)** 与 **心率(Cardiac Activity)** 两类自主神经指标。 | - 在真实的 **Esports stadium** 中布置 **EDA** 与 **心电图(ECG)** 传感器。<br>- 采集 30 位职业选手的多局 **League of Legends** 对局数据。<br>- 依据游戏事件（如 *Killing*, *Dying*, *Destroying Turret* 等）进行时间对齐并进行统计检验。 | - **输赢状态**对生理指标有显著影响：失败选手的 EDA 与心率显著升高，表现出更强的**压力反应**。<br>- **关键游戏事件**（杀敌、死亡、摧毁防御塔）触发的生理峰值明显高于**低关联事件**（放置视野、摧毁防御塔板）<br>- 不同**角色（Top, Jungle, Mid, etc.）**的生理曲线呈现差异化趋势，为后续大规模电竞生理研究提供基线。 |
| **WEARDA: Recording Wearable Sensor Data for Human Activity Monitoring** | 开源 **WEARDA** 软件包，实现对 **智能手表** 多传感器原始数据的同步采集（加速度、陀螺仪、气压、GPS），并针对**隐私、可重复性、实验流程**提供完整解决方案。 | - 基于 **Samsung Galaxy Watch（Tizen OS）**，利用其底层 API 获取四路原始信号。<br>- 软件层面实现 **数据预处理、时间同步、元信息标注、隐私遮蔽** 等功能。<br>- 在“**Dementia back at the heart of the community**”项目中部署，收集老年用户的日常活动轨迹。 | - 通过统一 **JSON**/**CSV** 导出，实现跨平台数据共享与二次分析。<br>- 解决了**传感器校准、掉线恢复、实验日志**等常见痛点，为**能源消耗估算、运动轨迹挖掘**提供可靠原始材料。<br>- 开源许可证促进社区二次开发，提升**科研透明度**与**可复现性**。 |

**共性与差异**：两篇工作都关注**高质量生理/行为数据的获取**，但侧重点不同——前者聚焦**实验场景（电竞）中的即时生理波动**，强调心理压力与游戏事件的关联；后者则提供**通用采集框架**，强调数据质量、隐私与可复现性。二者的结合可以在未来实现**大规模电竞选手的长期健康监测**（例如将 WEARDA 部署于选手手表，实时捕获电竞对局期间的多模态信号）。

---

### 2. 交互式 AI 与用户感知  

| 论文 | 核心贡献 | 方法 | 实验与结果 |
|------|----------|------|------------|
| **A Study of Comfortability between Interactive AI and Human** | 首次系统化探讨 **意图预测 AI**（intent‑predicting AI）在**控制感与隐私**维度上对用户舒适度的影响。 | - 设计 **交互实验协议**，让 12 位受试者与能够提前预测用户意图的对话系统交互。<br>- 通过问卷（Likert 量表）测量 **控制感、隐私担忧、舒适度**。 | - 当用户拥有 **控制权**（可随时接受/拒绝 AI 建议）且 **隐私未受侵害**时，舒适度显著提升。<br>- 受试者能够区分 **AI 与人类的回复**，但这种区分并未显著改变舒适度。 |
| **Continuous interaction with a smart speaker via low‑dimensional embeddings of dynamic hand pose** | 提出 **基于 MediaPipe Hands** 的 21 点关键点 → **2 维姿态嵌入**（auto‑encoder）→ **PointNet 分类** 的端到端手势控制框架，实现对 **智能音箱** 的连续、无触摸交互。 | - 使用 **MediaPipe Hands** 捕获 2 帧图像，提取 21 关键点。<br>- 通过 **auto‑encoder** 将高维姿态压至 2 维空间；同步将 **音乐轨道特征**（高维）映射至同一 2 维空间，实现姿态 ↔ 音乐情绪的对应。<br>- 采用 **PointNet** 完成手势分类，联合训练提升嵌入可分性。 | - 在 **12 名经验用户** 中验证，能够通过不同手势切换音乐情绪（如“放松”“激昂”）。<br>- 联合优化的嵌入空间显著提升了 **手势辨识率**（相较于仅使用 auto‑encoder 的基线提升约 12%）。 |
| **Steering Recommendations and Visualising Its Impact: Effects on Adolescents' Trust in E‑Learning Platforms** | 通过 **交互式推荐控制**（steering）与 **控制影响可视化**（impact visualisation）提升 **青少年** 对 e‑learning 推荐系统的信任感与透明感。 | - 与教师、学生共同进行 **迭代式 UI 设计**，实现 “**掌控推荐**” 按钮与 “**影响可视化图**”。<br>- 采用 **随机对照实验**（76 名中高学生）比较 **控制+可视化**、**仅控制**、**对照（无控制）** 三组。 | - **可视化组**的信任度显著高于其他两组（p < .01），且对推荐系统的 **透明度感知** 提升。<br>- 受试者在 “**掌控熟练度**”（mastery level）后更倾向于 **适度挑战** 自身，表现出更高的 **自我调节学习** 行为。 |

**共性**：三篇均以 **用户对 AI/系统的感知** 为核心，强调 **控制感** 与 **可解释性** 对接受度的重要性。  
**差异**：  
- 论文 [2]关注 **隐私与主动控制** 在 **意图预测** 场景下的舒适度；  
- 论文 [3]聚焦 **多模态交互（手势 + 音乐）**，技术贡献在 **低维嵌入 + PointNet**；  
- 论文 [8]则从 **教育推荐** 出发，验证 **可视化** 对 **信任** 的提升机制。  

这些工作共同指向 HCI 未来的**“可控、可解释、可感知”**设计范式：系统需让用户感受到 **“我在掌控”** 与 **“我懂系统为何这么做”**。

---

### 3. 包容性与可达性设计  

| 论文 | 核心贡献 | 方法 | 关键发现 |
|------|----------|------|----------|
| **Sparkling Silence: Practices and Challenges of Livestreaming Among Deaf or Hard of Hearing Streamers** | 首次采用 **半结构化访谈** 深入了解 **DHH（Deaf or Hard of Hearing）直播者** 在主流直播平台的工作流与障碍。 | - 访谈 **12 位 DHH 直播者**，内容覆盖直播动机、交互方式（手语、文字、口型、背景音乐）以及观众特性。<br>- 归纳出 **可达性挑战**（缺乏实时字幕、手语阅读窗口过小、手语误读）并提出 **设计建议**。 | - DHH 直播者的**主要动机**是打破社会对聋障的刻板印象。<br>- **多感官交互**（手语+文字）与 **观众属性**（如是否了解手语）形成强耦合，影响观看体验。<br>- 设计建议包括：**实时自动字幕**、**放大手语阅读区**、**手语误读检测**等。 |
| **Bridging the Generational Gap: Exploring How Virtual Reality Supports Remote Communication Between Grandparents and Grandchildren** | 利用 **沉浸式 VR** 探索 **跨代亲情沟通** 的交互需求与设计要点，提供 **8 条设计启示**。 | - 采用 **参与式共创设计**（participatory design）与 **12 对祖孙** 的 **家访式访谈** 和 **原型评估**。<br>- 通过 **VR 会议室** 原型，让祖孙在同一虚拟空间进行游戏、聊天、共同操作。 | - VR 能通过 **空间共享** 与 **共同活动** 缩小代际距离，实现“**平等且随意的沟通**”。<br>- 受访者倾向于使用 **相似外貌的化身** 来表达健康状态；但也会创建 **理想化的化身** 来增加**游戏感**与**情感释放**。<br>- 设计启示覆盖 **头像一致性、动作捕捉、交互简易性、情感表达工具** 等。 |

**共性**：两篇均聚焦 **弱势或特殊用户群体**（聋障用户、老年人与青少年），强调 **多感官交互** 与 **情感联结** 在提升平台包容性中的关键作用。  
**差异**：  
- 论文 [4]侧重 **实时音视频直播** 的可达性技术（实时字幕、手语窗口），面对的是 **公共、开放的观众平台**。  
- 论文 [5]则着眼于 **私密的沉浸式交互环境**（VR），更关注 **空间同在感** 与 **化身设计**，致力于提升 **亲情互动的质量**。  

两者共同提示：在 HCI 设计中，**“感官补偿 + 情感共鸣”** 将是提升**弱势用户体感与社会参与**的关键方向。

---

### 4. 社会计算与网络安全  

| 论文 | 核心贡献 | 方法 | 结论 |
|------|----------|------|------|
| **Tainted Love: A Systematic Review of Online Romance Fraud** | 首次依据 **PRISMA** 流程对**网络爱情诈骗**文献进行系统性综述，梳理 **受害者画像、诈骗手段、干预措施** 三大主题。 | - 在 **10 大学术数据库** 与公开网站检索包含 “romance fraud”、“online dating scams”等关键词；<br>- 经过 **标题/摘要筛选 → 全文评估**，最终纳入 **44 篇** 研究（共筛选 232 篇）。 | - **受害者因素**包括情感孤独、低自尊、社交网络缺乏等；<br>- **诈骗手段**多为 “**情感投资 → 金钱勒索**”。<br>- **防范对策**涵盖 **平台监控算法、法律监管、公众教育**，但实证研究仍显不足。<br>- 提出未来研究应聚焦 **跨平台数据共享、受害者心理干预、实时欺诈检测模型**。 |

该综述为 HCI 研究者提供了 **“人机交互中的欺诈风险”** 的全景视图，提示在设计交互系统时必须考虑 **防欺诈机制** 与 **用户心理保护**。

---

## 三、新颖方法与技术亮点  

1. **低维姿态嵌入 + PointNet**（论文 [3]）  
   - 将 **21 点手势关键点** 压缩至 **2 维空间**，并与 **音乐特征的同维映射** 形成统一交互坐标系，实现手势与音乐情绪的对应控制。此类“**跨域嵌入对齐**”的思路可推广至手势控制的其他媒体（如视频编辑、游戏指令）。  

2. **实时生理事件标注**（论文 [1]）  
   - 通过将 **游戏内事件日志** 与 **EDA/心率时间序列** 同步，首次实现 **细粒度** 的“**事件‑生理响应映射**”。该方法为后续 **情绪计算**、**压力预测** 提供了标注框架。  

3. **WEARDA 开源数据采集框架**（论文 [6]）  
   - 完整解决了 **多传感器同步、隐私脱敏、实验日志** 三大痛点，特别是 **基于 Tizen API 的四路原始信号同步**，在学术与工业界均具备复用价值。  

4. **控制感可视化**（论文 [8]）  
   - 通过 **简洁的影响轨迹图** 让用户直观看到 **自己操作对推荐结果的贡献**，显著提升 **系统透明度** 与 **信任度**。该交互概念可扩展至 **新闻推荐、内容过滤** 等领域。  

5. **参与式共创设计与跨代 VR 原型**（论文 [5]）  
   - 采用 **家庭访谈 + 原型迭代** 的双循环方法，深入挖掘 **
