# 2023-09-28 · cs.NI · Part 1/1

> 论文数：10 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑09‑28 cs.NI（Networking and Internet）研究动态报告  

**数据来源**：当日 arXiv cs.NI 类别共 10 篇论文的标题与摘要（全部全文未公开，仅依据摘要撰写）。  

---

## 一、热点方向概览  

| 方向 | 论文数量 | 主要研究议题 |
|------|----------|--------------|
| **去中心化与数据隐私** | 2（三篇涉及去中心化） | IPFS 网络结构的中心化倾向、针对去中心化个人数据库 (PDS) 的隐私保护计算 |
| **5G/B5G 网络功能化与自动化** | 3 | 分层网络数据分析框架（H‑NDAF）、5G/6G 侧链（sidelink）在战术多跳网络中的作用、微型运营商（Micro‑Operator）商业模式 |
| **新协议及高性能传输** | 2 | QUIC 在 10 G 级高速链路上的表现、Wi‑Fi 8 对毫米波 (mmWave) 的拥抱 |
| **实时媒体与资源调度** | 2 | 视频流率控制（Vidaptive）与批量作业的近最优调度（FUT/EDD/FCFS） |
| **仿真平台与开放创新** | 1 | JiuTian 智能网络仿真平台的设计与开放服务 |

> **共性**：所有工作均围绕“更高效、更安全、更灵活的网络资源利用”展开，既关注底层协议与硬件的性能极限，也关注系统级的业务模型与自动化管理。  

---

## 二、代表性工作详解  

### 1. 去中心化存储与隐私计算  

#### (1) *The Cloud Strikes Back: Investigating the Decentralization of IPFS*  
- **核心发现**：通过大规模、多模态测量（拓扑、流量、内容提供者、传统互联网入口），作者发现 IPFS 网络仍然高度集中，**云端节点占比显著**。  
- **挑战提示**：作者列出了导致中心化的多重因素（如云服务成本、节点可达性、生态系统关键角色），警示这些力量可能阻碍 Web3 去中心化的长期愿景。  

#### (2) *Libertas: Privacy‑Preserving Collective Computation for Decentralised Personal Data Stores*  
- **问题背景**：Solid 等去中心化个人数据存储（PDS）让用户对数据拥有主权，但在需要多用户协同计算时，传统方案难以兼顾 **自主性** 与 **隐私**。  
- **技术创新**：提出 **Libertas**——一种模块化架构，将 **Secure Multi‑Party Computation (MPC)** 嵌入 PDS 而无需改动底层协议。核心思想是把信任模型从“全知 omniscient”转向“用户中心 user‑centric”。  
- **实验亮点**：在两种真实用例（帮助零工经济的协同计算、生成差分隐私合成数据）中，Libertas 展现 **线性可扩展性**、可观的 **计算优化**，并在差分隐私合成数据质量上取得显著提升。  

> **对非专业读者的解释**：IPFS 本来是想让网络文件像 P2P 那样分布式存放，但实际运行中大部分服务器是放在云厂商的“大数据中心”。Libertas 则像是把多个人的文件放进一个“安全的黑盒子”，大家在不泄露各自数据的前提下一起算出想要的结果，类似于多人一起做数学题，但每个人只看到自己的笔记。

### 2. 5G/B5G 网络功能化、自动化与商业创新  

#### (1) *Hierarchical Network Data Analytics Framework for B5G Network Automation: Design and Implementation*  
- **背景**：3GPP 引入 **NWDAF**（Network Data Analytics Function）为网络功能（NF）提供数据驱动的决策支持。传统单体 NWDAF 需要同时做 **推断 (inference)** 与 **训练 (training)**，在请求激增时难以满足时延要求。  
- **创新架构**：提出 **H‑NDAF**，采用 **层次化** 设计：根节点负责离线模型训练，多个叶子 NWDAF 负责在线推断。  
- **评估**：基于开源 5G 核心 **free5GC** 的仿真显示，H‑NDAF 在保持预测精度的前提下，可显著缩短分析结果的提供时间（相较于传统 NWDAF）。  

#### (2) *On the Role of 5G and Beyond Sidelink Communication in Multi‑Hop Tactical Networks*  
- **技术综述**：系统回顾 3GPP 对 **sidelink (SL)** 的标准化历程，指出 SL 已从仅用于 D2D（设备到设备）通信，演进为可支撑 **多跳（multi‑hop）战术网络**。  
- **研究内容**：探讨多跳路由技术、开源仿真工具（如 ns‑3、OpenAirInterface）在 SL 环境下的适配；进一步提出 **RF 感知 + 定位** 与 **联邦/去中心化学习**（federated & decentralized learning）在资源分配和路由优化中的潜在价值。  
- **前景提示**：作者把 **RF sensing**、**机器学习** 与 **SL 多跳** 组合，预示未来战术网络将更加自组织、感知驱动。  

#### (3) *Business Model Canvas for Micro Operators in 5G Coopetitive Ecosystem*  
- **商业视角**：在 5G 超密集小区部署的背景下，**Micro‑Operator（微型运营商）** 作为本地频谱持有者和服务提供者出现。  
- **方法**：构建 **Business Model Canvas (BMC)** 框架，系统阐述微型运营商的价值主张、关键资源、伙伴关系、收入流等要素。  
- **意义**：为政策制定者、投资者和技术供应商提供了系统化的商业分析工具，帮助评估在 **coopetition（合作竞争）** 环境中微型运营商的可行性。  

> **非专业解释**：想象城市里每栋楼都有自己的“小型网络公司”，它们用当地的无线频段提供专业服务。本文把这种“小公司”该怎么赚钱、怎么合作、怎么跟大公司竞争的逻辑画了一张完整的图（BMC），帮助大家看清楚业务模式。  

### 3. 协议性能、硬件加速与新一代无线  

#### (1) *QUIC on the Highway: Evaluating Performance on High‑rate Links*  
- **实验平台**：扩展 **QUIC Interop Runner**，实现可在专用硬件上进行可重复的 QUIC 基准测试。  
- **实验结果**：在 10 Gbps 链路上，不同实现（语言、架构）之间的 **goodput** 差距从 **90 Mbit/s** 到 **4.9 Gbit/s**（约 55 倍）。  
- **系统调优**：发现操作系统默认的 **socket 缓冲区** 远小于需求，需**放大 10 倍以上**才能发挥潜力；相较于 TCP，QUIC 对 **NIC offloading** 与 **AES‑NI 硬件加速** 的受益更弱，而这两者对 TCP 能提升至约 **8 Gbit/s**。  
- **价值**：提供了一个统一的评测框架，帮助开发者定位实现差异、指导 OS 与硬件厂商改进。  

#### (2) *Wi‑Fi 8: Embracing the Millimeter‑Wave Era*  
- **研究目标**：评估在 802.11ac PPDU 基础上 **上搬频率至 60 GHz**（mmWave）对 Wi‑Fi 8 性能的提升。  
- **方法**：系统级仿真（考虑硬件功耗、天线阵列、链路预算等），并对 **协议兼容性**、**硬件实现限制** 进行分析。  
- **结果**：mmWave 能显著提升吞吐量与时延表现，验证 **Wi‑Fi 8** 在 VR/AR 等高带宽、低时延场景的可行性。  

> **通俗说明**：传统 Wi‑Fi 用 2.4 GHz/5 GHz 频段，传输速率受限。把 Wi‑Fi 推到 60 GHz（毫米波）就像把高速公路从单车道扩到十车道，能让 VR 眼镜等“超速”应用流畅运行。  

### 4. 实时视频与批处理调度  

#### (1) *Vidaptive: Efficient and Responsive Rate Control for Real‑Time Video on Variable Networks*  
- **痛点**：现有 **GCC（Google Congestion Control）** 等速率控制器对网络变化反应慢，导致带宽利用不足、时延抖动。  
- **核心思路**：**解耦** 视频编码器的输出和网络的发送决策：在网络空闲时注入 **dummy padding**，把视频流视作 **backlogged flow**，交给延迟敏感的拥塞控制器（如 TIMELY）来调度。随后根据该控制器的发送速率动态调节 **编码器目标比特率**。  
- **实验**：在 WebRTC 实现上，使用多条真实 **cellular trace**，Vidaptive 相比基线提升 **1.5× 视频比特率**，画质提升 **1.4 dB SSIM、1.3 dB PSNR、40% VMAF**，95% 分位帧延迟降低 **2.2 s**（中位延迟仅增加 17 ms）。  
- **意义**：展示了在保持低时延的前提下，如何通过协议层的“填充”与编码层的动态适配，实现更加“敏捷”的实时视频传输。  

#### (2) *Near Delay‑Optimal Scheduling of Batch Jobs in Multi‑Server Systems*  
- **问题设定**：每个作业拆成若干 **unit‑size 任务**，在多服务器系统上并行执行，服务时间服从 **New‑Better‑than‑Used (NBU)** 分布。  
- **提出的调度策略**：  
  - **FUT（Fewest Unassigned Tasks first）**：优先调度剩余任务最少的作业。  
  - **EDD（Earliest Due Date first）**：按截止时间排序。  
  - **FCFS（First‑Come, First‑Served）**：先到先服务。  
- **理论贡献**：证明上述三种低复杂度策略在 **随机序**（stochastic ordering）意义下是 **近最优** 的：  
  - FUT 与最优的平均延迟差距是常数（additive）界限。  
  - FCFS 的最大平均延迟和 **p‑norm** 延迟不超过最优的 **2 倍**。  
- **技术要点**：通过 **sample‑path ordering** 的新颖技巧，对多服务器队列的延迟路径进行精细比较。  

> **通俗化**：想象有一堆快递要送到不同的车间，每个包裹可以拆成若干小件并行处理。作者提供了三套简单的排队规则，证明即使不做复杂的全局优化，也能保证整体送达时间几乎和理论最佳一样快。  

### 5. 开放仿真平台  

#### *Design of JiuTian Intelligent Network Simulation Platform*  
- **平台定位**：为 **Open Innovation Platform** 提供无线通信仿真数据服务。  
- **功能特点**：  
  - 可伸缩的 **simulator** 集合（支持不同的网络层次、场景）。  
  - 开放 **API** 与 **云端服务**，让用户能够 **上传/更新参数配置**，在仿真环境中直接使用 **强化学习 (RL)** 算法进行模型训练与推理。  
  - 支持多业务场景的 **优化任务**（如频谱分配、路由决策），并提供数据回流用于后续模型迭代。  
- **前景**：平台的开放属性有望形成 “数据+模型” 的共享生态，促进学术界与产业界在 **AI‑驱动网络优化** 方向的协同创新。  

---

## 三、新颖方法与技术要点  

| 方法/技术 | 所属论文 | 创新点 | 适用场景 |
|----------|----------|--------|----------|
| **H‑NDAF（层次化 NWDAF）** | Hierarchical Network Data Analytics Framework | 将 **训练** 与 **推断** 明确分层，提升大规模分析请求的时延表现 | B5G/6G 核心网自动化 |
| **Libertas（MPC + PDS）** | Libertas | 在无需协议修改的前提下，将 **Secure MPC** 嵌入去中心化个人数据存储，呈现 **用户中心信任模型** | 多方协同数据分析、差分隐私合成 |
| **QUIC Benchmark Extension** | QUIC on the Highway | 可在专用硬件上进行 **可重复** 的 QUIC 实现对比，系统分析 **socket buffer、NIC offloading、AES‑NI** 对性能的影响 | 高速链路（10 G+）的协议性能评估 |
| **Wi‑Fi 8 mmWave Integration** | Wi‑Fi 8: Embracing the Millimeter‑Wave Era | 将 802.11ac PPDU **上搬至 60 GHz**，评估协议兼容性与硬件约束 | 高带宽低时延的 VR/AR 场景 |
| **Vidaptive（解耦式速率控制）** | Vidaptive | 引入 **dummy padding** 与后端 **delay‑based CC**，实现视频 **快速响应** 与 **高利用率** | 实时视频会议、直播、WebRTC |
| **Near‑Optimal Batch Scheduling（FUT/EDD/FCFS）** | Near Delay‑Optimal Scheduling | 使用 **sample‑path ordering** 证明低复杂度调度策略在多服务器系统下的 **近最优** 延迟表现 | 云计算作业调度、分布式批处理 |
| **JiuTian Simulation + RL API** | Design of JiuTian Intelligent Network Simulation Platform | 将 **强化学习** 训练/推理直接嵌入仿真平台，支持 **参数热更新** | AI‑驱动网络规划、算法验证 |

---

## 四、值得关注的趋势与前景  

1. **去中心化并非自然实现**  
   - IPFS 的实测结果提醒业界：即便在设计层面追求去中心化，**云平台的经济与运维优势** 仍然倾向于集中化。未来的去中心化技术需要在 **激励机制、节点自治、资源分配** 上进一步创新。  

2. **隐私计算与用户自主权的融合**  
   - Libertas 的出现展示了 **MPC** 在 PDS 场景的可行路径，表明 **隐私保护** 正向 **业务可用** 方向靠拢（如 gig‑worker 数据共享、差分隐私合成）。这对 GDPR、数据主权等监管环境尤为关键。  

3. **网络功能化 + AI 自动化的层次化架构**  
   - H‑NDAF 将 **云端模型训练** 与 **边缘推断** 分离，鲜明体现了 **边缘计算** 与 **中心化 AI** 的协同。随着 **B5G** 对时延与可靠性要求提升，这类层次化方案将成为标准化趋势。  

4. **协议实现多样性导致性能差距显著**  
   - QUIC 在不同实现之间的性能差距最高可达 **55 倍**，凸显 **实现质量、语言选择、内核交互** 对用户体验的决定性影响。对运营商与服务提供商而言，选型不仅是标准兼容，更是 **系统调参**（如 buffer、offload）和 **硬件加速** 的综合
