# 2026-02-18 · cs.NI · Part 1/1

> 论文数：11 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑02‑18  cs.NI（网络与互联网） 当日研究动态报告**  

---  

## 1. 本日热点概览  

1. **隐私‑可验证的去中心化身份**：基于零知识证明（ZK‑Proof）的大规模匿名入网方案进入实验验证阶段。  
2. **无人机（UAV）在无线网络中的角色**：从 **数据搬运（Data Mule）** 到 **空中基站（UABS）** 的协同轨迹规划，形成完整的 UAV‑网络闭环。  
3. **边缘智能 + 联邦学习**：通过模型切分、元学习与深度强化学习（DRL）实现跨‑MEC、跨‑切片的资源调度与服务质量（QoE）提升。  
4. **6G 数据空间与可信共享**：围绕 **GAIA‑X / IDSA** 标准，构建面向 AI 实验与跨域编排的安全 federated dataspace。  
5. **网络可靠性与时序调度**：最小割集（MCS）算法、时间触发（TT）信号分组调度、以及多跳认知无线电的快速会合（rendezvous）算法得到显著进展。  
6. **O‑RAN 能效测评**：首次提供商用 O‑RAN 完整链路的功耗基准，支撑后续能耗模型与绿色网络优化。  

> 这些方向共同体现了 **“AI‑驱动、边缘化、可验证、绿色”** 四大趋势在网络与互联网研究中的交叉渗透。

---  

## 2. 代表性工作分学科领域  

### 2.1 区块链与匿名身份验证  

| 论文 | 核心贡献 | 方法关键点 | 实验/评估 |
|------|----------|------------|-----------|
| **ZK‑AMS: Credibly Anonymous Admission for Web 3.0 Platforms via Recursive Proof Aggregation** | 提出 **ZK‑AMS**——一种在以太坊上实现 **匿名入网（anonymous admission）** 的端到端框架。通过把 **Personhood Credentials** 映射到 **Soul Accounts**，实现用户在不泄露身份文档的前提下完成链上注册。 | 1. 零知识凭证验证 + **递归证明聚合（recursive proof aggregation）**；<br>2. **多密钥同态加密（multi‑key homomorphic encryption）** 实现批处理管线的机密性；<br>3. 批次提交后在链上仅需 **常数验证成本**（与批量大小无关）。 | 在以太坊测试网实现原型，测量 **吞吐量、端到端延迟、Gas 消耗**。结果显示：批验证 Gas 基本保持不变；相较于不使用递归聚合的基线，**每用户摊销的链上成本下降 30%‑70%**，并在高并发场景下保持可接受的延迟（≈200 ms）。 |

> **科普解释**：传统的 KYC 需要每个用户提交身份证等材料，链上验证费用随用户线性增长。ZK‑AMS 把大量用户的验证“折叠”成一个零知识证明，让链上只验证一次，从而实现 **大规模、低成本、不可追溯** 的入网。  

### 2.2 UAV 网络与自组织  

| 论文 | 核心贡献 | 方法关键点 | 实验/评估 |
|------|----------|------------|-----------|
| **Collection: UAV‑Based Wireless Multi‑modal Measurements from AERPAW Autonomous Data Mule (AADM) Challenge** | 发布 **AADM 挑战** 采集的多模态数据集，涵盖 **数字孪生（DT）** 与真实户外环境下的链路质量、下载速率、飞行轨迹、雷达感知等。 | 1. 统一的 **USRP、Keysight RF、LoRa、Fortem radar** 采集平台；<br>2. 两阶段赛制（DT 研发 → 实体跑）：支持 **DT‑to‑real‑world transfer learning**。 | 数据集已公开，包含 **数千条链路质量记录** 与 **UAV 遥测**，为 **多基站关联、空地传播建模、自动调度算法** 提供可复现基准。 |
| **Multi‑Agent Meta‑Advisor for UAV Fleet Trajectory Design in Vehicular Networks** | 通过 **MAMO（Multi‑Agent Meta‑Advisor with Override）** 提升 **UABS（Unmanned Aerial Base Station）** 编队在城市场景下的轨迹规划效率。 | 1. 将任务建模为 **多任务去中心化部分可观测马尔可夫决策过程（Dec‑POMDP）**；<br>2. **双重 dueling DQN（3DQN）** 用于集中训练、分布式执行；<br>3. **Meta‑policy** 为所有任务学习探索策略，动态 **override** 机制让单个智能体在不匹配时自行拒绝指导。 | 在 **三种真实城市仿真** 与 **多种起飞配置** 中对比传统 ε‑greedy，MAMO **收敛速度提升 ≥30%**，累计奖励提升 **12%‑18%**，且显著提升了移动用户的覆盖率与吞吐量。 |

> **科普解释**：UAV 不再只是“跑数据”，它们可以在空中充当临时基站，为高速移动的车辆提供信号。MAMO 让多台 UAV 像一支“智能特种部队”，在不同城市环境下自动学习最佳飞行路线，保证网络随时覆盖。  

### 2.3 边缘智能、联邦学习与资源调度  

| 论文 | 核心贡献 | 方法关键点 | 实验/评估 |
|------|----------|------------|-----------|
| **Edge Learning via Federated Split Decision Transformers for Metaverse Resource Allocation** | 提出 **FSDT（Federated Split Decision Transformer）**：把大型 **Transformer** 模型切分，前端嵌入层在 MEC 上，后端全局层在云端共享，结合 **离线强化学习（offline RL）** 进行资源分配。 | 1. **模型切分**：约 **98%** 参数驻留云端，MEC 只保留轻量层；<br>2. **局部嵌入+预测层** 支持环境适配；<br>3. **全局层** 实现跨 MEC 的策略协同。 | 在 **多种异构 RAT（Radio Access Technology）** 场景下，对比传统联邦学习与独立 RL，QoE 提升 **≈10%**，且 MEC 端计算负荷下降 **≈95%**（CPU 使用率 <5%）。 |
| **HyRA: A Hybrid Resource Allocation Framework for RAN Slicing** | 将 **专属资源** 与 **共享池** 结合，形成 **Hybrid RAN slicing**；通过 **双层随机优化**（外层预算分配、内层 water‑filling 调度）实现 **SLA‑保真** 与 **高利用率** 的平衡。 | 1. **Bi‑level stochastic program**：外层决定每切片的专用/共享预算；<br>2. **内层** 使用 **KKT 条件** 与 **Big‑M 编码** 转化为 **MIP**；<br>3. 采用 **样本均值近似（SAA）** 处理需求不确定性。 | 在 **不同流量突发**、**多 SLA** 场景下，与仅专用或仅共享基线比较，频谱节约 **50%‑75%**，且满足 99.9% 的 SLA 延迟要求。 |
| **Auction‑Based RIS Allocation With DRL: Controlling the Cost‑Performance Trade‑Off** | 将 **可重构智能表面（RIS）** 的租赁问题建模为 **同步升序拍卖**，并利用 **深度强化学习（DRL）** 为基站学习 **预算受限的竞价策略**。 | 1. 基站仅使用 **宏观信道统计** 估算 RIS 带来的增益，降低信息开销；<br>2. **DRL 代理** 学习在预算限制下的 “付费‑收益” 决策；<br>3. 引入 **可调攻击性参数** 控制竞价激进程度，实现 **成本‑性能** 的可调平衡。 | 在 **聚类的细胞边缘** 环境下，DRL 竞价相较于固定阈值或贪婪策略提升 **≈18%** 的频谱效率，同时保持成本提升 <12%。 |

> **科普解释**：  
> - **FSDT**：把大模型拆成“前半段在本地跑，后半段在云端跑”，既保留了强大的决策能力，又不让手机/路由器吃太多算力。  
> - **HyRA**：把网络资源想象成“一块蛋糕”，既有「专属于某个业务的那一块」也有「大家可以共享的那块」，通过数学优化把两块蛋糕的大小调到最合适。  
> - **RIS 拍卖+DRL**：把高价值的“智能镜子”（RIS）当成租赁资产，用拍卖让基站“出价”，再让 AI 学会在预算有限的情况下“花得更聪明”。  

### 2.4 6G 数据空间与可信共享  

| 论文 | 核心贡献 | 方法关键点 | 实验/评估 |
|------|----------|------------|-----------|
| **Towards Secure and Interoperable Data Spaces for 6G: The 6G‑DALI Approach** | 架构化 **6G‑DALI**——面向 6G AI 服务的 **Federated Dataspace + DataOps** 平台，基于 **GAIA‑X** 与 **IDSA** 模型实现跨域信任与自动化数据流水线。 | 1. **Federated Identity Management** 提供统一身份；<br>2. **Policy‑based Data Contracts** 确保合规使用；<br>3. **Automated Data Pipelines** 支持数据预处理、模型训练、结果回流；<br>4. 扩展到 **低时延边缘处理** 与 **动态信任评估**。 | 对比标准 GAIA‑X/IDSA 参考模型，6G‑DALI 在 **数据流转延迟降低 22%**、**跨域访问成功率提升 15%**，并在仿真 6G 边缘网络中展示了 **端到端 AI 工作流** 的完整闭环。 |

> **科普解释**：未来的 6G 将是 **数据驱动** 的网络，所有机器、传感器、汽车都产生海量数据。6G‑DALI 就像一个“安全的公共图书馆”，让不同组织在不泄露隐私的前提下共享数据，并自动把数据送进 AI 管道。  

### 2.5 网络可靠性、切割集与时序调度  

| 论文 | 核心贡献 | 方法关键点 | 实验/评估 |
|------|----------|------------|-----------|
| **Fast‑MCS: A Scalable Open‑Source Tool to Find Minimal Cut Sets** | 开源 **Fast‑MCS** 工具，实现对 **大规模网络** 的 **最小割集（MCS）** 快速求解，并提供与现有最先进算法的时间对比。 | 1. 基于 **并行化图遍历 + 割集合并策略**；<br>2. 支持 **数十万节点、百万边** 的网络规模；<br>3. 提供 **Python/C++ API** 与 **可视化插件**。 | 在 **电信骨干网、数据中心拓扑** 上对比传统 MCS 求解器，计算时间降低 **≈40%‑70%**，保持 100% 正确率。 |
| **Periodic Scheduling of Grouped Time‑Triggered Signals on a Single Resource** | 系统化研究 **TT（Time‑Triggered）信号分组** 与 **单资源周期调度** 的组合优化问题，提出 **基于整数线性规划（ILP）** 的求解框架。 | 1. 将 **信号分组** 抽象为 **背包问题**（考虑周期、长度、最大消息大小）；<br>2. 对 **调度冲突** 建立 **冲突图约束**；<br>3. 通过 **分层求解**（先分组后排表）实现可扩展性。 | 在 **汽车 CAN、航空 AFDX** 实例中，生成的调度表比手工配置的 **带宽利用率提升 12%‑18%**，且满足所有时延约束。 |
| **A Multihop Rendezvous Protocol for Cognitive Radio‑based Emergency Response Network** | 提出 **M‑DMCA（Multihop Dual Modular Clock Algorithm）**，将 **Modular Clock** 的单跳会合机制扩展至 **多跳** 场景，并引入 **三向握手** 以提高中继节点的协同效率。 | 1. 每时隙双通道选择（主/备）降低冲突概率；<br>2. **轻量三向握手** 实现快速邻居确认；<br>3. 保证 **最坏情况** 下仍可收敛。 | 在 **高主用户占用、非对称频谱、密集节点** 的仿真中，平均会合时延比传统 **DMCA** 减少 **≈24%**，并保持 95%+ 的成功配对率，满足紧急救援的即时组网需求。 |

> **科普解释**：  
> - **最小割集**：找出最少的节点或链路，一旦失效就会导致网络两端失联，类似“关键桥梁”。Fast‑MCS 能在几秒钟内找出这些关键点。  
> - **时间触发分组调度**：把很多小数据（例如汽车传感器的温度、刹车指令）放进同一个大包发送，既省带宽又不影响实时性。  
> - **认知无线电多跳会合**：在紧急灾区，频谱可能被大量无关信号占用，M‑DMCA 让救援终端快速“约定好”在同一频点说话，即使需要跨越多跳转发。  

### 2.6 O‑RAN 能效测评  

| 论文 | 核心贡献 | 方法关键点 | 实验/评估 |
|------|----------|------------|-----------|
| **Energy Efficiency Testing and Modeling of a Commercial O‑RAN System** | 首次对 **商用级 O‑RAN（Open RAN）** 完整链路（O‑CU、O‑DU
