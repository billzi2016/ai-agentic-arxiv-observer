# 2026-03-04 · cs.NI · Part 1/1

> 论文数：12 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑04 cs.NI（网络与网络工程）每日研究动态报告**  
*来源：本日 arXiv 所有 cs.NI 类别新投稿（共 12 篇）*  

---

## 一、热点方向概览

| 序号 | 方向 | 包含论文 |
|------|------|----------|
| 1 | **Open RAN 与 6G 新型无线功能** | [1] Toward Native ISAC Support in O‑RAN, [3] ORION, [5] Offline RL for Stochastic Network Control, [12] Transformer‑Based Multipath Congestion Control |
| 2 | **AI‑驱动的网络控制与决策** | [5]、[8] Constrained RL for Latency‑Sensitive Apps、[12] |
| 3 | **网络拓扑/收敛性与路由算法** | [2] Multiple Converged States, [9] SFC Routing in LEO, [11] DualPI2 for Mahimahi, [6] Optimal Video Ordering (间接涉及路由调度) |
| 4 | **边缘智能体与去中心化协同** | [4] Agentic Peer‑to‑Peer Networks |
| 5 | **IoT 协议实测与比较** | [7] Zigbee vs Matter over Thread |
| 6 | **媒体分发成本与 P2P CDN** | [6] Optimal Short Video Ordering |
| 7 | **LLM + 3D 建模在无线仿真中的落地** | [10] LLM‑supported 3D Modeling Tool |
| 8 | **跨层次实验平台与新型 AQM** | [11] DualPI2 Module for Mahimahi |

从整体来看，**“AI + 网络”** 是本日最为活跃的交叉主题：从大模型（LLM）在意图编排、3D 场景建模中的直接应用，到强化学习（RL）在自治网络控制、时延约束调度中的算法评估，再到面向 6G 的感知‑通信（ISAC）原生支持。与此同时，**系统层面的可编程性**（Open RAN、Multipath TCP、DualPI2）以及 **去中心化协作**（Agentic P2P、P2P CDN）也在不断成熟，显示出网络研究正从 “硬件‑中心” 向 “软件‑智能‑协同” 迁移的趋势。

---

## 二、代表性工作深度剖析

### 1. Open RAN 与 6G 的系统级扩展  
| 论文 | 关键贡献 | 方法特色 | 场景与实验 |
|------|----------|----------|-----------|
| **[1] Toward Native ISAC Support in O‑RAN Architectures for 6G** | 提出三项 O‑RAN 扩展，实现基站单站（monostatic）感知功能：① sensing dApp 处理 IQ 采样并提取延时、Doppler、角度特征；② E2SM‑SENS 服务模型让 xApp 订阅感知遥测；③ 在 Open Frontal 接口携带波形‑回波关联元数据。 | ① 在 O‑DU 上实现 **原生感知 dApp**；② **E2SM‑SENS** 为感知提供时间可配置的服务模型；③ 通过 **Full‑Duplex** 与波束赋形验证闭环延迟满足亚秒级需求。 | 原型系统在实验室 5 GHz Full‑Duplex 基站上完成，测得 **中位端到端延迟** 能满足近实时感知；兼容双站（bistatic）和协同感知的接口概念已提前铺垫。 |
| **[3] ORION: Intent‑Aware Orchestration in Open RAN for SLA‑Driven Network Management** | 用 **大型语言模型 (LLM)** 通过 **Model Context Protocol (MCP)** 把自然语言意图自动转化为可执行的网络策略，实现从 “意图” 到 **E2‑level** 配置的闭环自动化。 | - **层次化代理**：SMO‑层（语义翻译） + 非实时 RIC rApp（策略生成） + 近实时 RIC xApp（执行）<br>- 采用 **GPT‑5、Gemini 3 Pro、Claude Opus** 进行对比；<br>- 通过 **LLM‑Prompt Design** 与 **MCP** 的双向绑定实现可信的策略生成。 | 在 **Open‑source O‑RAN** 仿真平台上，对比手工编写的 SLA‑policy，ORION 在 **策略生成成功率** 达到 **100 %**（高容量模型），并显著降低人工配置时间。评估也给出 **推理时延** 与 **计算成本** 的权衡。 |
| **[5] Selecting Offline Reinforcement Learning Algorithms for Stochastic Network Control** | 系统评估 **Conservative Q‑Learning (CQL)**、**Decision Transformers (DT)**、**Critic‑Guided DT (CGDT)** 在 **mobile‑env**（公开的随机无线仿真环境）中的鲁棒性，给出算法选型指南。 | - 将 **Bellman‑based**、**sequence‑based** 与 **hybrid** 三类离线 RL 明确分类；<br>- 通过 **多源随机性**（衰落、噪声、流量迁移）进行压力测试。 | 实验表明 **CQL** 在各种随机扰动下始终保持最稳健的策略，推荐为 **AI‑Driven O‑RAN** 生命周期管理的默认离线 RL 方法；当高回报轨迹丰富时 **DT/CGDT** 可略胜一筹。 |
| **[12] Transformer‑Based Multipath Congestion Control: A Decoupled Approach for Wireless Uplinks** | 将 **Transformer** 作为外部决策引擎，配合 **轻量内核客户端 + 用户空间代理**，实现对 **Multipath TCP (MPTCP)** 子流的统一、噪声鲁棒控制。 | - **自注意力** 捕获跨子流时序关联，过滤测量噪声；<br>- **Decoupled** 结构避免内核改动，支持边缘设备使用云/边缘算力；<br>- 在 **双频 Wi‑Fi** 实测中对比 **BBR**, **Cubic**, **OLIA** 等基线。 | 实测显示在 **高变速率** 与 **波动链路** 环境下，吞吐率提升 **12‑15 %**，延迟抖动降低 **20 %**，验证了 **Transformer‑DRL** 在真实无线上可行。 |

**共性与突破**  
- **原生可编程性**：①[1] 为感知提供 **E2SM‑SENS** 服务模型，②[3] 用 **MCP** 把 LLM 输出映射到 O‑RAN 配置，③[12] 通过 **Decoupled** 架构实现外部 AI 控制。  
- **AI 引擎的闭环落地**：从 **LLM 语义翻译**（[3]）到 **离线 RL 选型**（[5]）再到 **Transformer‑DRL**（[12]），展示了 **大模型 → 强化学习 → 网络协议** 的完整链路。  
- **实验验证强调真实系统**：四篇工作均提供 **原型实现**（Full‑Duplex基站、Open‑RAN仿真、mobile‑env、双频Wi‑Fi）而非仅在仿真中做理论分析，体现了 **6G/5G‑AI** 落地的迫切需求。

### 2. AI 驱动的时延敏感网络控制  

| 论文 | 目标 | 方法 | 关键实验 |
|------|------|------|----------|
| **[8] A Constrained RL Approach for Cost‑Efficient Delivery of Latency‑Sensitive Applications** | 在 **严格每包时延** 与 **成本最小化** 双约束下，实现高可靠包递送。 | 将问题建模为 **Constrained MDP**，使用 **Constrained Deep RL (CDRL)**（例如 **CCPO**, **RCPO**）在策略学习时显式约束资源使用。 | 与 **基于平均延迟的动态路由**、**QoS‑aware调度** 基线对比，CDRL 在 **99 %** 成功率下保持 **30 %** 成本下降。 |
| **[5]**（已在上表详述） | 为 **离线** RL 在 **随机** 无线环境中选型提供指导。 | 对比 **CQL**、**DT**、**CGDT**。 | 在 **移动用户、路径衰落** 场景下，CQL 兼具 **鲁棒性** 与 **泛化能力**。 |
| **[12]**（已在上表详述） | 解决 **多路径** 传输中的 **噪声** 与 **跨子流协同**。 | **Transformer‑DRL**。 | 在 **双频 Wi‑Fi** 实测中提升 **吞吐、降低抖动**。 |

**趋势解读**  
- **约束强化学习** 正成为处理 **硬实时**（per‑packet deadline）需求的首选框架；[8] 通过 **Constrained MDP** 直接把业务层的 “可靠率” 与底层资源开销耦合。  
- **离线 RL**（[5]）在 **数据安全** 与 **无探索风险** 的网络场景尤为重要，显示出 **AI 模型生命周期管理**（从收集数据、离线训练到上线）的全链路需求。  
- **Transformer** 结构被证实在 **不完全可观测**（测量噪声）环境中仍能捕捉时序关联，为 **多链路协同**（Multipath）提供新思路。

### 3. 网络拓扑收敛性、路由与资源调度  

| 论文 | 核心议题 | 创新点 | 实验/评估 |
|------|----------|--------|-----------|
| **[2] Exploring Multiple Converged States of Network Configurations** | BGP 收敛的 **非确定性** 与 **关键链路** 识别。 | 在 **Stable Path Problem (SPP)** 框架下证明：若网络出现多稳态，则必有一组 **critical links**，翻转这些链路会在稳态之间切换。提出 **O(n)** 复杂度的 **理论验证方法**（逐链路翻转检查）。 | 对 **真实网络角落案例**（SPP 不适用）进行验证，显示在大多数实际部署中 **critical link 集** 常降至单链路。 |
| **[9] Service Function Chain Routing in LEO Networks Using Shortest‑Path Delay Statistical Stability** | LEO 卫星星座中的 **SFC** 路由，面对 **链路时延瞬变**。 | 利用 **统计稳定性**（多跳路径的平均时延波动小）构建 **SA‑MSG​R**：先预计算 **平均时延**，再在 **多阶段图** 中做最短路优化。 | 仿真对比 **最短路径即时算法**、**基于历史预测的路由**，SA‑MSG​R 在 **端到端时延** 上降低 **约 30 %** 且抖动显著收敛。 |
| **[11] A DualPI2 Module for Mahimahi** | 在 **Mahimahi** 用户空间仿真器中实现 **DualPI2**（L4S）并研究跨平台行为差异。 | 提供 **模块化 DualPI2**，并通过 **统计实验**（不同 BDP、流量模式）揭示 **相同参数** 在内核 vs 仿真环境下的 **动态差异**。 | 发现 **低 BDP** 场景下可通过 **参数微调** 对齐；**高负载** 时仍保持 **结构性偏差**（如队列长度波动），提示实验设计需考虑平台依赖性。 |
| **[6] Optimal Short Video Ordering and Transmission Scheduling for Reducing Video Delivery Cost in Peer‑to‑Peer CDNs** | 利用 **服务器驱动的播放序列** 灵活性，降低 **P2CDN** 中的传输成本。 | 将 **OVOTS**（视频排序+调度）建模为 **整数线性规划 (ILP)**，再等价转化为 **最小费用最大流 (MCMF)** + **Edge Coloring**，推出 **MMEC** 多项式时间全局最优算法。 | 大规模仿真显示与 **随机调度** 比成本降低 ** up to 67 %**，与 **模拟退火** 比提升 **36 %**，验证了 “播放序列自由度” 在 **流量平滑** 中的关键作用。 |

**共性**  
- **统计/统计稳定性** 成为应对 **高动态网络**（LEO、BGP、P2P）不确定性的核心工具。  
- **跨层次验证**（理论证明 → O(n) 验证方法 → 仿真实验）在 **[2]** 与 **[11]** 中体现，说明 **网络学术** 正在从“只做仿真”转向“提供可验证的数学框架”。  
- **算法设计** 趋向 **多阶段/分层**（如 **SA‑MSG​R**、**MMEC**），既满足 **全局最优** 又兼顾 **多速率、时延约束**。

### 4. 边缘智能体的去中心化协作  

| 论文 | 研究焦点 | 体系结构 | 安全/可信机制 | 仿真评估 |
|------|----------|----------|---------------|----------|
| **[4] Agentic Peer‑to‑Peer Networks: From Content Distribution to Capability and Action Sharing** | 将 **Client‑Side Autonomous Agents (CSAAs)** 组织成 **Agentic P2P** 网络，实现 **能力/动作**（而非静态文件）共享。 | **Plane‑based参考架构**：① 连接/身份层；② 语义发现层；③ 执行层。使用 **软状态、签名的能力描述符** 支持 **意图感知发现**。 | **分层验证**：<br>‑ Tier 1：声誉；<br>‑ Tier 2：轻量挑战‑响应；<br>‑ Tier 3：完整证据（签名工具收据、验证报告、硬件证明 (attestation)）。 | 基于离散事件模拟，评估 **Sybil‑式索引投毒**、**能力漂移** 等攻防场景，结果表明 **分层验证** 能在 **保持近常数发现延迟** 的同时将工作流成功率提升约 **20‑35 %**。 |

**亮点**  
- 将 **能力/动作**（stateful, potentially unsafe）提升为 **P2P 网络交换对象**，突破传统 “文件/块” 的静态模型。  
- 引入 **软状态+签名** 的 **Capability Descriptor**，使得 **意图约束** 能在去中心化环境中安全传播。  
- **分层验证** 方案兼顾 **效率**（Tier 1/2）与 **强安全**（Tier 3），为未来 **AI Agent 市场** 的信任体系提供参考模型。

### 5. IoT 协
