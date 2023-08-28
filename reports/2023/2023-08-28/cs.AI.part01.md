# 2023-08-28 · cs.AI · Part 1/1

> 论文数：26 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑08‑28   cs.AI（人工智能）每日研究动态报告**  
*共计 26 篇论文（第 1/1 部分）*  

---

## Ⅰ 热点方向概览  

| 方向 | 代表性论文 | 主要驱动因素 |
|------|-----------|--------------|
| **大语言模型（LLM）认知、文化与推理能力** | [1] The Cultural Psychology of Large Language Models<br>[9] Cognitive Effects in Large Language Models<br>[21] Bayesian artificial brain with ChatGPT | 研究 LLM 是否具有人类‑类的认知偏差、人格特征或文化思维模式，帮助评估模型可靠性与潜在偏见。 |
| **AI 安全、风险治理与伦理框架** | [2] The Promise and Peril of Artificial Intelligence – Violet Teaming<br>[23] Identifying and Mitigating the Security Risks of Generative AI | 对抗性测试、蓝队安全措施以及跨学科治理（法律、伦理、宏观战略）被系统化为 **Violet Teaming**，旨在提供“一站式”风险管控思路。 |
| **强化学习（RL）在交通、机器人与对抗系统中的实用落地** | [4] Prompt to Transfer: Sim‑to‑Real Transfer for Traffic Signal Control<br>[5] Traffic Light Control with Reinforcement Learning<br>[7] Spread Control Method on Unknown Networks<br>[18] Learning Visual Tracking and Reaching … UR10e<br>[25] Transfusor: Transformer Diffusor for … Lane Changing<br>[26] Maneuver Decision‑Making Through PPO & MCTS | 通过 **Deep Q‑Network、DQN、PPO、Monte‑Carlo Tree Search** 等算法，探索 **仿真‑真实迁移、层次式探索、跨域策略组合** 等关键技术。 |
| **模型可解释性、特征重要性与因果推断** | [14] Causality‑Based Feature Importance Quantifying Methods<br>[20] Hierarchical Time Series Forecasting with Bayesian Modeling | 将 **因果概率（PN、PS、PNS）** 与 **贝叶斯预测融合** 引入特征选择与层次预测，提升解释性与决策可信度。 |
| **AI 在健康、福祉与社会服务中的应用** | [6] Artificial Intelligence in Career Counseling – ResumAI<br>[13] ASCAPE – AI ecosystem for cancer patients<br>[19] DeepHealthNet – Adolescent Obesity Prediction | 关注 **AI 辅助职业规划、癌症患者生活质量、青少年肥胖预测**，强调数据隐私、个性化反馈与伦理约束。 |
| **跨模态感知、语音情感与自监督表示** | [10] Effect of Attention and Self‑Supervised Speech Embeddings on Non‑Semantic Speech Tasks | 通过 **HuBERT‑Large + 轻量注意力序列模型** 在多语言、多标签情感感知任务上实现显著提升，展示自监督语音模型的跨任务迁移能力。 |
| **系统层面的 AI 基础设施与可靠性验证** | [11] Mobile Foundation Model as Firmware<br>[22] Distributionally Robust Statistical Verification with Imprecise Neural Networks | 探索 **手机 OS‑硬件协同的统一基础模型（固件化）** 与 **不精确神经网络 + 主动学习** 以提供高维系统的鲁棒性保证。 |
| **其他新兴议题** | [8] Towards solving ontological dissonance using network graphs<br>[12] Model‑based learning for location‑to‑channel mapping<br>[15] Interactive Multi Interest Process Pattern Discovery<br>[16] Context‑Aware Composition of Agent Policies…<br>[24] Proceedings ICLP 2023 | 数据空间本体对齐、通信信道高频映射、交互式流程模式发现、基于知识图谱的策略组合、逻辑编程最新进展。 |

---

## Ⅱ 细分领域深度解读  

### 1. 大语言模型的认知与文化心理  
| 论文 | 研究问题 | 方法/实验设计 | 关键发现 | 价值与后续方向 |
|------|----------|----------------|----------|----------------|
| **[1] The Cultural Psychology of Large Language Models** | ChatGPT 是否表现出东方整体‑思维或西方分析‑思维的文化倾向？ | 采用 **Analysis‑Holism Scale (AHS)**、**Triadic Categorization Task (TCT)** 测量认知过程；使用 **Dialectical Self Scale (DSS)**、**Self‑construal Scale (SCS)** 测量价值判断；对 ChatGPT 进行多轮问答实验。 | 在认知过程测试中，ChatGPT 显著倾向 **整体思维**（类似东方），但在价值判断上并无显著东西方倾向。 | 结果暗示 LLM 的思维方式可能受 **训练范式** 与 **数据分布** 共同影响，为后续 **数据多样性** 与 **文化对齐** 研究提供依据。 |
| **[9] Cognitive Effects in Large Language Models** | LLM（GPT‑3）是否会重现人类认知实验中常见的效应（如 priming、SNARC 等）？ | 将人类实验转化为 **文本‑基准**，让 GPT‑3 回答；对比 **priming、distance、SNARC、size congruity、anchoring** 五种效应的表现。 | GPT‑3 在 **priming、distance、SNARC、size congruity** 四种效应上均出现与人类相似的偏差，但 **anchoring effect** 并未出现。 | 揭示 LLM 在语言处理上会自然产生人类认知偏差，提示模型安全与公平评估时需关注 **系统性认知偏见**。 |
| **[21] Bayesian artificial brain with ChatGPT** | ChatGPT 在 **贝叶斯推理** 任务上的表现如何？ | 复刻 Zhu & Gigerenzer（2006）关于儿童贝叶斯推理的 10 题实验，直接向 ChatGPT 提问并记录答案。 | ChatGPT 对全部 10 题均给出 **正确答案**，显示其在结构化信息表示下能够进行准确的贝叶斯推理。 | 证明大模型在 **结构化推理** 上已具备相当水平，为 **可解释推理** 与 **决策支持系统** 打下基础。 |

> **科普解释**：这些工作把 ChatGPT 当作“认知实验对象”，像心理学家对人类受试者做实验一样，探测它在思考方式、偏差以及概率推理上的表现。发现它在某些认知效应上模仿人类，但在价值判断上更中性，这说明模型的“人格”并非固定，而是由训练数据和任务设定塑造。

---

### 2. 人工智能安全、风险治理与伦理框架  

| 论文 | 核心概念 | 结构/方法 | 对现实 AI 系统的意义 |
|------|----------|----------|----------------------|
| **[2] The Promise and Peril of Artificial Intelligence – Violet Teaming** | **Violet Teaming**：将 **Red‑Team（对抗性漏洞探测）** 与 **Blue‑Team（防御/安全加固）** 融合，并加入 **伦理、法律、宏观战略** 维度。 | 1）回顾红、蓝、紫团队演化历程；2）提出 **Violet 实施框架**；3）以 **生物安全（AI 在生物科技中的风险）** 为案例演示。 | 为 AI 开发提供 **全生命周期** 的风险管控蓝图，帮助组织在技术层面与社会层面同步推进安全与负责任的研发。 |
| **[23] Identifying and Mitigating the Security Risks of Generative AI** | 生成式 AI（LLM、Diffusion）可能被 **攻击者用于自动化攻击**（代码生成、钓鱼、深伪等）。 | 1）Google 主持、斯坦福 & 威斯康星大学联合组织工作坊；2）归纳 **短期（检测/防御）** 与 **长期（治理、法规）** 研究议题。 | 为学术界与工业界提供 **议题清单** 与 **合作方向**，推动生成式 AI 的 **双‑用风险** 评估与治理框架建设。 |

> **科普解释**：红队像是“黑客”，专门找系统漏洞；蓝队是“防守者”，想办法堵住漏洞。**Violet Teaming** 把两者合在一起，还把伦理、法律“穿上盔甲”，让 AI 在成长过程中不偏离人类价值。

---

### 3. 强化学习在交通、机器人与对抗系统中的落地  

#### 3.1 交通信号控制（TSC）  
| 论文 | 关键技术 | 实验设置 | 结果亮点 |
|------|----------|----------|----------|
| **[4] Prompt to Transfer: Sim‑to‑Real Transfer for Traffic Signal Control with Prompt Learning** | 利用 **LLM** 的 **Prompt‑based Grounded Action Transformation (PromptGAT)**，在原有 RL（DQN）策略之上加上基于天气、交通状态、道路类型的文字提示，帮助模型感知真实系统动态差异。 | 在 **DQN** 框架中加入 PromptGAT，对仿真训练的控制策略进行 **sim‑to‑real** 调整。 | 实验显示 PromptGAT **显著降低** 仿真‑真实性能差距，使得在真实路口的拥堵改善更接近仿真结果。 |
| **[5] Traffic Light Control with Reinforcement Learning** | **Deep Q‑Learning** 与 **Phase‑gate** 结构（把信号相位作为子任务）；加入 **Memory Palace** 机制缓解样本不平衡。 | 离线使用固定时序数据进行预训练；在线阶段实时接收杭州某路口的真实流量数据。 | 与传统固定时序相比，车辆等待时间 **降低 57.1%‑100%**，排队长度 **降低 40.9%‑100%**，总行程时间 **降低 16.8%‑68%**。 |

> **共性**：两篇工作均把 **RL 与领域知识融合** 视为突破口。[4] 用 **语言模型** 提供“文字化的系统认识”，[5] 则通过 **结构化网络（Phase‑gate）** 与 **记忆机制** 直接提升策略学习效率。

#### 3.2 机器人与机动决策  

| 论文 | 任务 | 方法 | 关键发现 |
|------|------|------|----------|
| **[18] Learning Visual Tracking and Reaching … UR10e** | 让工业机械臂同时完成 **视觉追踪** 与 **抓取** 任务。 | 构建 **UR10e 专用的 RL 环境**；比较 **Deep Q‑Learning** 与 **Proximal Policy Optimization (PPO)**。 | PPO 在样本效率和策略稳定性上明显优于 DQN，能够在真实机器人上快速收敛。 |
| **[26] Maneuver Decision‑Making Through PPO & MCTS** | 空中格斗（air combat）中的 **机动决策**。 | 先用 **PPO** 训练价值网络；再用 **Monte‑Carlo Tree Search (MCTS)** 结合价值估计与访问次数，引导搜索更优动作。 | 与纯 PPO 相比，加入 MCTS 后，智能体在不同状态下能做出更具针对性的决策，克服了早期随机探索导致的奖励稀缺问题。 |
| **[25] Transfusor: Transformer Diffusor for Controllable Human‑like Generation of Vehicle Lane Changing Trajectories** | 生成 **人类驾驶员的换道轨迹**，用于高保真仿真测试 (VST)。 | 将 **Transformer** 与 **Diffusion** 相结合，形成 **Transfusor**；并在高速公路实车数据上做条件控制（如车速、相邻车距）。 | 生成轨迹在空间‑时间特征上与真实人类换道行为高度吻合，为 **ADS/ADAS** 场景提供可控且逼真的对手车模型。 |
| **[7] Spread Control Method on Unknown Networks Based on Hierarchical Reinforcement Learning** | 在 **未知网络结构** 上控制疫情蔓延。 | **层次式 RL**：① Policy Selection（探索结构或删除节点）② Explore Module（选节点探索）③ Remove Module（选节点封锁）。 | 在仅局部观测的网络上也能有效抑制传播，优于传统基于完整网络信息的基准。 |

> **共性趋势**：  
- **仿真‑真实桥接**：通过 **Prompt**、**知识图谱** 或 **层次探索** 将仿真中学到的策略迁移到真实环境。  
- **混合搜索**：将 **策略梯度**（PPO）与 **树搜索**（MCTS）结合，提升在高风险、奖励稀缺任务中的学习效率。  
- **生成式对手模型**（Transfusor）让仿真场景更贴近人类行为，提升安全评估的可信度。

#### 3.3 对抗测试与安全验证  

| 论文 | 目标 | 方法 | 实验结果 |
|------|------|------|----------|
| **[17] ReMAV: Reward Modeling of Autonomous Vehicles for Finding Likely Failure Events** | 在不接触真实车辆的情况下，快速定位 **自动驾驶系统的薄弱状态**。 | 1）使用离线轨迹构建 **行为抽象模型**（奖励建模）；2）通过 **阈值筛选** 识别 “低置信度” 状态；3）在这些状态上施加 **最小扰动** 进行攻击。 | 在三种城市驾驶场景中，碰撞、行人碰撞、路面脱轨等失败事件的出现率分别提升 **35%‑50%**，显著超过两种基线。 |
| **[22] Distributionally Robust Statistical Verification with Imprecise Neural Networks** | 为高维自主系统提供 **分布鲁棒** 的统计安全保证。 | 采用 **不精确概率** 构建 **Imprecise Neural Networks（INN）** 产生不确定性区间；配合 **主动学习**（利用 **Sherlock** 进行样本探索）扩大覆盖。 | 在 Mujoco 多任务强化学习控制器上实现可伸缩的置信区间，验证了对未知分布的鲁棒性。 |

> **趋势**：从 **黑盒对抗攻击**（ReMAV）到 **分布鲁棒的统计验证**（INN），安全评估正从 **单点漏洞** 向 **全分布保障** 迁移。

---

### 4. 模型可解释性、特征重要性与因果推断  

| 论文 | 贡献 | 方法细节 | 评估 |
|------|------|----------|------|
| **[14] Causality‑Based Feature Importance Quantifying Methods: PN‑FI, PS‑FI and PNS‑FI** | 引入 **因果概率**（PN、PS、PNS）到 **特征重要性** 度量，分别对应 **Necessity（必要性）**、**Sufficiency（充分性）** 与 **两者兼具**。 | 在图像识别、生成任务中，以 **狗的鼻子、眼睛、嘴巴** 为案例，计算对应的 **区间上限/下限**。 | 实验表明 **狗眼** 最重要，且 **PNS/PN** 的置信区间更紧凑，说明因果尺度的特征解释更可靠。 |
