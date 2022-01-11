# 2022-01-05 · cs.NI · Part 1/1

> 论文数：23 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑01‑05 cs.NI（网络与系统）每日研究动态报告**  
（共 23 篇论文，全文基于提供的标题与摘要，未作任何推断或捏造）

---

## 一、整体热点概览

1. **5G/6G 网络切片与服务功能链（SFC）**  
   大量工作聚焦于 **网络切片（Network Slicing）** 的端到端编排、资源弹性、跨域协同以及安全可靠的 **服务功能链（Service Function Chaining）** 管理。  
   代表性主题包括：层次化切片编排、自动弹性伸缩、切片感知安全编排、面向工业/视频/CDN/无人机等垂直业务的切片定制。

2. **无人机（UAV）在 5G/边缘计算中的角色**  
   研究涵盖 UAV **物理避撞、流量模型、频谱共享安全、边缘服务、情境感知调度、网络接入引导** 等，体现 UAV 正向 **移动边缘**、**空中基站**、**空中云节点** 方向的快速渗透。

3. **边缘智能 & 元宇宙**  
   边缘计算、**Multi‑access Edge Computing (MEC)** 与 AI 的深度融合被视为实现 **Metaverse** 的关键支撑；相关工作从架构概念到城市场景案例给出了初步实现路径。

4. **AI/ML 在网络资源与服务预测中的应用**  
   通过 **机器学习/深度学习**、**聚类**、**马尔可夫决策过程（MDP）** 等方法，对 **移动业务使用预测、网络切片需求、用户迁移** 等进行建模，为自适应网络控制提供数据驱动依据。

5. **高性能网络数据平面 & 异构调度**  
   包括 **Pythia** 对异构 CPU/加速器的包处理调度、**随手切片（CDN slicing）** 的弹性视频传输、以及 **低时延视频流** 在自动驾驶场景中的实现。

6. **IoT 随机接入与可靠性提升**  
   **RAPID** 基于上下文 ID 的随机接入方案，针对 **MTC** 设备实现毫秒级时延和 99.999% 可靠性。

---

## 二、主题划分与代表性工作

### 1️⃣ 网络切片、SFC 与安全编排

| 论文 | 关键贡献 | 方法/模型 | 评估场景 |
|------|----------|----------|----------|
| **[9] Dynamic Resource Provisioning of a Scalable E2E Network Slicing Orchestration System** | 提出 **NSOS**（端到端切片编排系统）和 **DASA**（动态自动伸缩算法），实现跨接入‑传输‑核心的层次化切片管理。 | 基于 **G/G/m** 队列模型的排队理论 + 启发式资源维度算法（兼具主动/被动两类伸缩）。 | 系统级仿真验证伸缩效率与 SOR（Slice Orchestration Request）响应时间。 |
| **[19] Network Slicing-Based Customization of 5G Mobile Services** | 实现 **E2E 切片编排平台**，重点展示切片的动态部署与服务定制的闭环控制。 | 对切片资源进行细粒度、动态调度；对平台功能进行性能评估。 | 实验展示平台对不同业务需求的快速适配能力。 |
| **[20] On Multi-domain Network Slicing Orchestration Architecture & Federated Resource Control** | 设计四层 **多域切片编排架构**，实现跨行政域的资源聚合与统一管控。 | 抽象四大 strata：服务协调层、域‑专用编排层、子域 MANO 层、连接层；结合 SDN 与 NFV。 | 通过结构性描述展示各层协同机制，未给出实验数据。 |
| **[6] QoS and Resource aware Security Orchestration System** | 在 **NFV+SDN** 环境下实现 **安全感知的切片编排**，兼顾 QoS、资源与安全水平。 | 采用成本‑优化模型，考虑网络‑计算资源与安全状态，以最小化部署成本并降低端到端时延。 | 仿真验证在安全约束下的成本、时延改进。 |
| **[16] Service Function Chaining in 5G & Beyond Networks: Challenges and Open Research Issues** | 系统化梳理 **SFC** 在 5G/6G 中的挑战与未解问题，提供研究路线图。 | 综述类文章，归纳标准化进展、可靠性、弹性、跨域等关键难点。 | 无实验，仅提供方向性分析。 |
| **[23] Towards studying Service Function Chain Migration Patterns in 5G Networks and beyond** | 探索 **SFC 在 MEC 环境下的迁移模式**，评估不同模式对用户移动性、业务需求、MEC 资源的适配性。 | 实验比较多种迁移模式，形成“没有绝对最佳解”结论。 | 基于测试平台的迁移实验。 |
| **[17] Orchestrating 5G Network Slices to Support Industrial Internet and to Shape Next-Generation Smart Factories** | 提出面向 **Industry 4.0** 的 5G 切片框架，支持跨工厂的端到端资源动态实例化。 | 基于需求‑驱动的切片实例化，包含低时延、可靠性等工业特性。 | 三个真实工业场景验证切片效益。 |
| **[21] Smart Service-Oriented Clustering for Dynamic Slice Configuration** | 引入 **SOCLfor** 框架，对 **eMBB、IoT、UAV** 三类业务的用户行为进行聚类分析，用于切片配置。 | 采用 **K‑means** 与 **层次聚类**，基于 **NSP**（Network Slice Planner）仿真数据。 | 实验展示聚类结果对切片资源分配的指导价值。 |
| **[13] Follow‑Me Cloud: When Cloud Services Follow Mobile Users** | 通过 **MDP** 决策模型实现 **服务迁移**，并提供基于 **SDN** 与 **LISP** 的两种实现方案。 | MDP 用于成本‑效益的迁移决策，SDN/LISP 保证服务连续性。 | 数学模型以及测试平台实验验证迁移优势。 |

**共性**：  
- **层次化/多域** 结构是提升可伸缩性与跨域协同的主流设计。  
- **资源弹性**（主动/被动伸缩）与 **安全感知** 成为切片编排的关键约束。  
- **仿真/测试平台**（基于排队模型、NSP、实际工业场景）是验证方法的通用手段。  

**差异亮点**：  
- **[9]** 引入 **G/G/m** 队列模型，实现对 **SOR** 流量的理论预测；  
- **[6]** 在安全编排中加入 **实时安全等级评估**，实现安全‑QoS 双向优化；  
- **[13]** 将 **MDP** 与 **SDN/LISP** 结合，提供了两套实现路径，兼顾灵活性与标准化；  
- **[21]** 利用 **机器学习聚类** 直接服务切片配置，开启 **AI‑驱动切片** 的示范。

---

### 2️⃣ UAV 与空天地一体化网络服务

| 论文 | 关键贡献 | 方法/模型 | 评估方式 |
|------|----------|----------|----------|
| **[2] Energy and Delay aware Physical Collision Avoidance in Unmanned Aerial Vehicles (EDC‑UAV)** | 提出 **EDC‑UAV** 方案，在保证 **能耗** 与 **响应时延** 的前提下实现空中碰撞规避。 | 采用 GPS 定位误差模型，选取 **Cluster Head**（最高自主/计算能力）集中运行碰撞规避算法。 | 仿真展示能耗降低与延迟满足设计目标。 |
| **[5] Traffic Flow Modeling for UAV‑Enabled Wireless Networks** | 构建 **UAV 多业务流量模型**，将服务划分为 **Telemetry、IoT、Streaming** 三类，并依据 **Pareto 分布** 对 UAV 进行三类划分。 | 通过 **9 条映射关系**（服务子集 ↔ UAV 子群）估算分段到达率与总数据量。 | 仿真对比模型预测与真实场景流量，误差小。 |
| **[7] Spectrum Sharing for Secrecy Performance Enhancement in D2D‑enabled UAV Networks** | 探索 **频谱共享** 在 **D2D‑UAV** 网络中的 **物理层安全** 增强机制。 | 两种 UAV 角色（飞行基站 / 空中 UE）下的 **干扰利用** 方案，提升保密速率。 | 两个典型案例仿真验证相较于传统频谱共享的 **secrecy gain**。 |
| **[15] A Service‑Based Architecture for enabling UAV enhanced Network Services** | 从 **SBA**（Service‑Based Architecture）视角，对 UAV 作为 **空中基站、回程、核心节点** 的服务需求进行体系化分析。 | 讨论 UAV 导航、空中交通管理、气象预测、连通性管理等功能的 SBA 增强点；通过 **测试床** 验证 UAV 作为 **边缘节点** 的 **Aerial Control System (ACS)** 运行性能。 | 实验展示 UAV 作为边缘云节点的延迟与吞吐。 |
| **[22] Efficient Steering Mechanism for Mobile Network‑enabled UAVs** | 提出 **基于联盟博弈** 的 **UAV‑MNO 连接引导** 机制，使 UAV 能在多运营商环境下动态选择最优网络。 | 建立 **真实传播模型**（包含多路径衰落、阴影衰减等），并通过 **coalitional game** 求解 UAV 与 MNO 的联盟配置。 | 性能评估显示多 MNO 环境下 QoE 明显提升。 |
| **[18] Dynamic maps for automated driving and UAVs geofencing** | 设计 **时空动态地图** 系统，兼顾自动驾驶与 UAV **geofencing** 场景。 | 架构包括 **地图生成、对象检测、时空数据融合** 四大模块。 | 对象检测实验验证精度，进一步阐述在 5G 垂直行业的适配潜力。 |
| **[4] Realizing the Metaverse with Edge Intelligence: A Match Made in Heaven** | 虽非 UAV 专题，但提出 **边缘智能** 与 **Metaverse** 的融合，为 **空中/地面虚实结合** 场景提供概念框架。 | 通过 **案例（虚拟城市）** 展示边缘计算在 **渲染、交互、隐私** 方面的支撑。 | 案例实验验证边缘推理的实时性与资源弹性。 |
| **[10] Smooth and Low Latency Video Streaming for Autonomous Cars during Handover** | 针对 **自动驾驶** 场景中的 **视频流切换**，实现 **低时延、低中断** 的传输方案。 | 通过 **本地 + LTE 实验**，评估在跨国/跨运营商 handover 时的端到端时延与掉帧率。 | 实验结果展示切换期间的 **video outage** 几乎为零。 |
| **[1] Benchmarking the ONOS Intent interfaces to ease 5G service management** | 评估 **ONOS Intent 北向接口** 在 5G 服务管理中的可扩展性。 | 方法关注 **接口访问方式、Intent 类型、Intent 数量** 对计算成本的影响。 | 实验发现 **线性增长** 关系，接口访问方式是主要成本因素。 |

**共性**：  
- **UAV** 被视作 **空中基站、回程节点、边缘计算平台**，实现 **空天地一体化**；  
- **能耗/时延** 与 **安全/隐私** 同时是设计核心（EDC‑UAV、频谱共享、Steering Mechanism）。  
- 多数工作通过 **仿真或测试床** 验证，真实空中环境仍是进一步落地的挑战。

**差异亮点**：  
- **[2]** 将 **Cluster Head** 概念引入 UAV 编队，实现集中式碰撞规避，侧重 **能源最小化**；  
- **[5]** 用 **Pareto 分布** 对 UAV 业务流量进行细粒度建模，为网络规划提供了量化工具；  
- **[7]** 把 **物理层安全** 与 **频谱复用干扰** 结合，提出利用干扰提升保密率的逆向思路；  
- **[22]** 采用 **联盟博弈** 解决 UAV 与多运营商的连接 Steering，首次将博弈论引入 **空中网络接入层**。

---

### 3️⃣ 边缘智能、元宇宙与 AI‑驱动网络

| 论文 | 关键贡献 | 方法/模型 | 实验/验证 |
|------|----------|----------|-----------|
| **[4] Realizing the Metaverse with Edge Intelligence** | 提出 **Metaverse** 架构与 **边缘智能** 的协同路径，重点在 **感知、通信、计算** 三维需求。 | 框架包括 **感知层、通信层、计算层**，并通过 **虚拟城市** 案例展示边缘推理、分布式渲染。 | 案例实验验证边缘节点的 **计算延迟** 与 **隐私保护**。 |
| **[14] Towards ML/AI‑based Prediction of Mobile Service Usage in Next‑Generation Networks** | 通过 **NSP v2** 数据，融合 **监督+无监督学习** 对移动用户服务使用进行预测。 | 构建 **特征工程 + 分类/聚类模型**，评估预测精度与 MEC 基础设施的支撑能力。 | 实验报告预测准确率、MEC 资源占用情况。 |
| **[12] RAPID: Contention Resolution‑based Random Access using Context ID for IoT** | 为 **MTC** 设备设计 **两阶段** 随机接入（RAPID），并提出 **APA**（Access Pattern Analyzer）用于流量特征估计。 | 通过 **Markov 链** 分析最优预留码元数量；在仿真中实现 99.999% 可靠性、80.8% 时延缩短。 | 与现有方案对比展示 **随机接入负载降低 30.5%**。 |
| **[11] CDN Slicing over a Multi‑Domain Edge Cloud** | 引入 **CDN Slice** 概念，实现在 **多域 MEC** 环境下的弹性视频服务交付。 | 基于 **NFV+MEC** 标准，构建 **QoE‑驱动的资源分配与即时转码** 机制；通过 **实测** 评估伸缩与转码效果。 | 实验展示在多域边缘云上实时适配视频码率与资源弹性。 |
| **[3] Pythia: Scheduling of Concurrent Network packet Processing Applications on Heterogeneous Devices** | 为 **异构 CPU/加
