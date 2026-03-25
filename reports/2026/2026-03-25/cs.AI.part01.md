# 2026-03-25 · cs.AI · Part 1/1

> 论文数：31 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑25 cs.AI 每日研究动态报告**  
（共 31 篇论文）

---

## 一、当日热点研究方向概览

| 方向 | 关键主题 | 代表性论文（编号） |
|------|----------|-------------------|
| **多智能体规划 / 路径搜索** | 终身多机器人路径规划、优先级分配、搜索‑学习混合、机器人协同、工具协议形式化 | 1、5、6、9、13、18、21、25 |
| **大语言模型（LLM）在工程/设计中的 Agent 化** | 代码生成、知识库自进化、模拟器自动化、实验仪器控制、跨域设计协同 | 7、19、22、27、28 |
| **评估基准与不确定性量化** | 多模态模型不确定性、医学多选题校准、通用多目标搜索基准、物理生成推理、热力学推理、剂量错误检测、推理稳定性度量 | 2、3、12、14、15、16、29、30、31 |
| **强化学习环境与任务生态** | 环境谱系化、语义‑先验 vs. 领域‑特化、规模律、记忆‑驱动长期学习 | 8、18 |
| **安全、法务与信任治理** | AI 幻觉的法律后果、演化博弈中的信任与监管、前端人性化伦理、监督式研究框架 | 4、20、24、13 |
| **形式化方法与可验证协议** | 过程演算对工具协议的形式化、搜索算法完备性、自指语义的正规化、概率‑盲区分析 | 15、16、21、17 |
| **记忆、长期适应与经验学习** | 多用户长期记忆、经验学习的自我反思、意图感知迁移 | 2、10、17 |

---

## 二、重点论文深度解读（按主题分组）

### 1. 多智能体规划与路径搜索  

| 编号 | 论文标题 | 核心贡献 | 方法要点 | 任务场景 & 实验 |
|------|----------|----------|----------|-----------------|
| **1** | *Learning‑guided Prioritized Planning for Lifelong Multi‑Agent Path Finding in Warehouse Automation* | 首次把强化学习 (RL) 与基于优先级的搜索 (Prioritized Planning, PP) 融合，实现终身 MAPF。 | 将动态优先级分配建模为 POMDP；使用注意力网络自回归解码优先级序列；PP 负责单代理顺序规划。 | 在仿真仓库中整体吞吐量最高，能在不同机器人密度、规划视野、布局下良好泛化；通过可解释分析发现系统主动为拥堵代理提升优先级并引导流向。 |
| **5** | *The DeepXube Software Package for Solving Pathfinding Problems with Learned Heuristic Functions and Search* | 开源 Python 包，将深度强化学习与启发式搜索相结合，提供端到端的 “学习‑启发‑搜索” 流水线。 | 采用有限视野贝尔曼学习、后验经验回放、批量启发式搜索 (batch weighted A*、Q*、beam search)；目标可用 ASP 描述。 | 支持 CPU 并行生成训练数据、GPU 加速学习；提供可视化、剖析、进度监控功能，适用于机器人、游戏、网络路由等多类路径问题。 |
| **6** | *DUPLEX: Agentic Dual‑System Planning via LLM‑Driven Information Extraction* | 把 LLM 仅用于结构化信息抽取，剩余规划交给经典符号规划器，显著提升可靠性。 | 双系统：Fast System → 轻量 LLM → PDDL 生成；Slow System → 当计划失败时，利用诊断信息驱动高容量 LLM 进行迭代反思与修复。 | 在 12 种经典/家居规划基准上成功率与鲁棒性均超过所有端到端或其它混合 LLM 方法，证明“让 LLM 做它擅长的事”是关键。 |
| **9** | *Language‑Grounded Multi‑Agent Planning for Personalized and Fair Participatory Urban Sensing* | 引入 LLM‑驱动的多智能体框架 (MAPUS) 解决参与式城市感知的公平性与个性化需求。 | 参与者建模为拥有个人日程与偏好的自治体；协调代理利用语言协商进行感知路径分配；通过语言提示实现公平约束的动态调节。 | 在真实城市感知数据集上实现与传统集中式优化相当的覆盖率，同时显著提升参与者满意度与公平指标。 |
| **13** | *AI‑Supervisor: Autonomous AI Research Supervision via a Persistent Research World Model* | 提出持续的“研究世界模型”(Knowledge Graph) 供多代理协作，实现端到端的 AI 研究监督循环。 | 三大创新：结构化缺口发现、自动纠错探索回路、跨域机制搜索；所有代理在一致性共识机制下更新模型。 | 在多个公开 AI 研究任务上（文献综述 → Gap 发现 → 方法实现 → 论文撰写）展示了比传统线性流水线更高的创新度与可重复性。 |
| **18** | *When Is Collective Intelligence a Lottery? Multi‑Agent Scaling Laws for Memetic Drift in LLMs* | 提出 **Quantized Simplex Gossip (QSG)**，阐释 LLM 多体系统中 “记忆漂移” (memetic drift) 对共识的随机性与选择性双重影响。 | 代理内部信念受他人输出采样驱动；通过规模律推导漂移‑选择交叉点；实验验证在命名游戏与 LLM 人口中均成立。 | 为评估大规模 LLM 群体决策的可靠性提供了理论与实证基础，提示在无偏 bias 环境下共识可能仅是“彩票”。 |
| **21** | *Formal Semantics for Agentic Tool Protocols: A Process Calculus Approach* | 首次用过程演算形式化 **Schema‑Guided Dialogue (SGD)** 与 **Model Context Protocol (MCP)**，证明两者在结构上同构但 MCP 失语表达能力不足。 | 将两套协议映射为同构的进程语义；给出 **MCP+**（类型系统扩展）实现完整等价。 | 为 LLM‑Agent 调用外部工具的安全验证提供理论框架，突显“协议完整性”是可验证 AI 系统的关键。 |
| **25** | *SentinelAI: A Multi‑Agent Framework for Structuring and Linking NG9‑1‑1 Emergency Incident Data* | 将多代理流水线用于 NG9‑1‑1 紧急事件数据的实时标准化与关联，输出 NENA‑compliant JSON。 | 采用专职 EIDO Agent 解析原始语音/文本通信，生成结构化 Incident Data Object；支持持续流式更新与跨机构推理。 | 在真实 9‑1‑1 现场日志实验中实现 100% 结构化输入利用率，显著降低人工整理成本，展示了多代理在公共安全信息流中的实用价值。 |

**共性归纳**  
- **学习‑搜索混合**：1、5 将 RL/深度学习的全局信息与搜索的严谨性结合，提升长期吞吐或搜索效率。  
- **LLM 角色划分**：6、9、13、18 均强调让 LLM 只承担语言/信息抽取或协商，关键推理交给符号或概率模型，以降低幻觉风险。  
- **多代理协同**：几乎所有论文都采用 *agent‑oriented* 架构，使用统一的协议或知识图谱实现信息共享与任务分解。  

### 2. LLM‑Agent 在工程/设计与实验自动化  

| 编号 | 标题 | 亮点 | 实验/应用 |
|------|------|------|-----------|
| **7** | *AnalogAgent: Self‑Improving Analog Circuit Design Automation with LLM Agents* | 多代理系统（代码生成‑优化‑知识策展）+ 自进化记忆 (SEM)；无需外部数据库即可跨任务迁移。 | 在公开模拟电路基准上 Gemini‑LLM 达 92% Pass@1，GPT‑5 达 97.4%；小模型 Qwen‑8B 仍提升 48.8%。 |
| **19** | *AutoSAM: an Agentic Framework for Automating Input File Generation for the SAM Code with Multi‑Modal Retrieval‑Augmented Generation* | 结合 LLM 与检索‑增强生成，处理 PDF、图片、表格等多模态文档，生成 SAM 热工水力代码输入文件。 | 四个核反应堆/盐堆案例全部生成可直接运行的 SAM 模型，自动标注缺失数据，结构化提取率 88%–100%。 |
| **22** | *Supervising Ralph Wiggum: Exploring a Metacognitive Co‑Regulation Agentic AI Loop for Engineering Design* | 引入 **Self‑Regulation Loop (SRL)** 与 **Co‑Regulation Design Agent Loop (CRDAL)**，通过元认知监控降低设计固执。 | 在电池包设计任务中，CRDAL 相比纯 RWL 提升设计性能显著，搜索空间覆盖率更高。 |
| **27** | *Multiverse: Language‑Conditioned Multi‑Game Level Blending via Shared Representation* | 共享潜在空间实现跨游戏关卡混合；使用多正对比学习将语义指令映射到结构特征。 | 实验显示在同类游戏内的混合质量提升，并能通过零样本文本指令生成跨游戏新关卡。 |
| **28** | *Toward Full Autonomous Laboratory Instrumentation Control with Large Language Models* | 展示 LLM（ChatGPT）如何自动生成仪器控制脚本，并扩展为自主 AI 代理完成实验闭环。 | 以单像素相机/扫描光电流显微镜为例，显著降低实验编程门槛，演示了完整的 “指令‑代码‑执行‑反馈” 循环。 |

**共性**：所有工作都把 **LLM 作为通用接口**（自然语言 → 结构化指令），并通过 **专用工具/子代理** 完成高可信度的工程任务； **记忆/知识库**（SEM、检索库）在提升跨任务迁移和自我改进方面起决定性作用。

### 3. 评估基准、可靠性与不确定性量化  

| 编号 | 标题 | 贡献 | 方法/指标 | 实验结论 |
|------|------|------|----------|----------|
| **2** | *VehicleMemBench* | 首个面向车载多用户长期记忆的可执行基准，提供工具使用与记忆评估的客观对比。 | 通过“后行动作状态 vs. 目标状态”比较，实现自动评分；含 23 种工具、每条样本 80+ 记忆事件。 | 大模型在直接指令上表现良好，但在用户偏好随时间演化的记忆任务上显著下降，暴露出记忆机制的薄弱。 |
| **3** | *SCoOP* | 无需再训练的多‑VLM 系统不确定性量化框架，采用 **uncertainty‑weighted linear opinion pooling**。 | 将每个 VLM 视作概率专家，抽样多次输出、映射统一空间、加权聚合 → 系统级不确定度。 | 在 ScienceQA 上 AUROC 0.866（比基线高 10‑13%），AURAC 0.907（高 7‑9%），聚合仅增毫秒级开销。 |
| **12** | *Bridging the Evaluation Gap: Standardized Benchmarks for Multi‑Objective Search* | 首套涵盖四大域（道路、合成图、游戏网格、机器人路图）的 **MOS 标准基准**，提供统一的实例、查询与参考帕累托解。 | 通过固定图实例、起止点、精确 Pareto 前沿，兼容 exact 与近似算法。 | 解决了过去 MOS 研究中目标相关性、实例可比性差的问题，为以后公平评测奠定基础。 |
| **14** | *Multi‑Agent Reasoning with Consistency Verification Improves Uncertainty Calibration in Medical MCQA* | 将多专家 (四个医学子领域) 与 **Two‑Phase Verification + S‑Score 加权融合** 结合，显著提升置信度校准。 | 采用 Qwen2.5‑7B‑Instruct；衡量 Expected Calibration Error (ECE) 与 AUROC。 | 在 MedQA‑250 上 ECE 降至 0.091（↓74%），AUROC 提升至 0.630，证明一致性验证是校准关键。 |
| **15** | *From Liar Paradox to Incongruent Sets: A Normal Form for Self‑Reference* | 引入 **Incongruent Normal Form (INF)**，把自指句子转化为局部可满足但全局冲突的句子族。 | 给出形式化正确性定理、信息量‑能量的 Fourier‑分析模型。 | 证明信息丰富性与全局不一致性之间的必然联系，为自指逻辑提供量化框架。 |
| **16** | *Completeness of Unbounded Best‑First Minimax and Descent Minimax* | 对两类游戏搜索算法（未界限的 Best‑First Minimax 与 Descent Minimax）进行 **完备性证明**，并展示完成技术的实际提升。 | 通过理论推广与实验验证，证明加入 “completion technique” 后算法必能找到最佳策略。 | 在标准棋类对局中胜率显著提升，验证了理论上的必然性。 |
| **29** | *ThermoQA* | 三层次热力学推理基准（属性查找、部件分析、完整循环），提供 **程序化答案** 作为金标准。 | 293 题目，使用 CoolProp 生成真值；评测 Claude‑Opus、GPT‑5、Gemini 等前沿 LLM。 | 顶尖模型在整体准确率约 94% 以上；跨层级性能下降显示记忆 vs. 推理的差距，特别是对超临界水等难点的区分度高达 60%‑80%。 |
| **30** | *Automated Detection of Dosing Errors in Clinical Trial Narratives* | 基于 **LightGBM** 与 3451 条多模态特征（TF‑IDF、句子嵌入、医学模型分数）实现临床试验剂量错误自动检测。 | 5‑折集成 + 交叉验证；对极度不平衡 (4.9% 正例) 数据集达到 0.8725 ROC‑AUC。 | 句子嵌入贡献最大；特征子集 (500‑1000) 已足以超越全特征模型，表明特征选择是关键正则化手段。 |
| **31** | *Inference Headroom Ratio* | 提出 **Inference
