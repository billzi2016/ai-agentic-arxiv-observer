# 2025-08-01 · cs.NI · Part 1/1

> 论文数：14 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑08‑01 cs.NI 研究动态报告  

**数据来源**：当日 arXiv（cs.NI）共 14 篇论文的标题与摘要。  
**撰写原则**  

- 完全基于摘要内容，严禁新增、推断未出现的信息。  
- 所有模型、数据集、算法名保持原文（英文）不译。  
- 结构化、层次分明，兼顾技术细节与科普化解释，使非专业读者亦能把握核心贡献。  

---

## 一、热点方向概览  

| 方向 | 代表性论文（编号） | 关键技术/概念 | 主要应用场景 |
|------|-------------------|---------------|--------------|
| **高吞吐‑低时延网络传输与资源调度** | ①、⑧、⑫ | XRootD‑HTTPS、O‑RAN CPU dApp、Data Movement Manager（DMM） | 高能物理实验数据迁移、软硬件解耦的5G/6G基站资源管理 |
| **大模型（LLM / LVM / LAM）驱动的网络智能** | ②、③、⑤、⑥ | 交叉注意力的DRL路由、LLM‑强化学习奖励、Mamba 时空模型、Large Vision Models | 边缘 LLM 服务、低空无线网络安全、无线资源分配、IoT 视觉感知 |
| **移动空天地平台的协同计算/通信** | ④、⑦、⑨ | 多 UAV‑MEC、UAV‑mounted SIM、关键性驱动的拓扑优化 | UAV 辅助边缘计算、移动智能超表面、海空协同群智网络 |
| **学习驱动的协议与拓扑优化** | ⑬、⑭、⑨、⑪ | Deep Q‑Network TCP、MAAC‑SAM 多智能体注意力、SurBi‑Ranking GNN、PYROLYSE 重组审计 | 拥塞控制、卫星‑车辆融合网络、抗攻击网络拓扑、协议实现安全 |
| **卫星/低轨通信的端到端优化** | ⑩、⑭ | 可适配 DJSCC、注意力‑增强的多智能体强化学习 | 小卫星遥感数据传输、卫星‑车联网络连通性 |
| **网络安全与协议实现审计** | ③、⑪ | 大模型生成安全特征、IP/TCP 重叠重组政策审计 | LAWNs 安全、NIDS 与操作系统一致性验证 |

> **整体趋势**：  
> 1. **大模型逐步渗透网络层面**——从数据平面（Mamba、LVM）到控制面（LLM‑强化学习）再到安全层（LAM‑安全通信、PYROLYSE）。  
> 2. **强化学习在系统层面的深度集成**——不仅用于路径/资源调度，还用于协议窗口、拓扑结构甚至多智能体协同。  
> 3. **空天地一体化与移动平台**——UAV‑MEC、UAV‑SIM、卫星‑车辆协同等方案把计算/传输“搬到空中”，并通过 AI 自动化管理。  
> 4. **软硬件协同的可编程资源管理**——O‑RAN dApp、DMM 等展示了在不改动底层专有代码的前提下实现细粒度能效控制。  

---

## 二、代表性工作详解  

### 1. 高吞吐‑低时延网络传输与资源调度  

#### 1.1 Benchmarking XRootD‑HTTPS on 400 Gbps Links (①)  
- **目标**：为 HL‑LHC（高亮度 LHC）时代的 400 Gbps 数据需求做软件准备。  
- **方法**：在美国 CMS Tier‑2 站点搭建多条 400 Gbps 链路，模拟真实 WAN 中的时延波动（通过跨多交换机的网络“环路”）。实验变量包括：  
  - 每个集群的源站（origin）数量  
  - 每个 origin 分配的 CPU 核心数  
- **贡献**：系统化评估 XRootD HTTP 第三方拷贝在极端带宽/时延组合下的性能瓶颈，为后续硬件升级和软件调优提供基准。  

#### 1.2 Energy‑Aware CPU Orchestration in O‑RAN (⑧)  
- **背景**：O‑RAN 将基站功能解耦成 DU / CU / RU，CPU 资源调度与实时性冲突严重。  
- **核心方案**：在 DU 上部署轻量级 **dApp**，闭环采集线程层面指标（上下文切换、IPC、缓存命中等），实时调节：  
  - 线程亲和性（Affinity）  
  - 核心隔离（Isolation）  
  - 频率调节（DVFS）  
- **优势**：不依赖专有 RAN 软件、硬件特征或内核修改；符合 O‑RAN 标准；实验采用商用 srsRAN，展示了 **显著的能耗下降** 且 **实时性能不受影响**。  

#### 1.3 Data Movement Manager (DMM) for the SENSE‑Rucio Interoperation Prototype (⑫)  
- **系统**：将 CERN 的 **Rucio**（大规模科学数据管理）与 ESNet 的 SDN 服务 **SENSE** 互联。  
- **功能**：  
  - 基于 **传输优先级** 的带宽分配（避免关键实验数据被抢占）。  
  - 细粒度监控：从网卡层面采集吞吐量、从 FTS（文件传输服务）获取作业级别指标。  
- **意义**：为全球 LHC 计算格网提供 SDN‑驱动的 QoS 控制，提升跨站点数据流的可靠性与效率。  

---

### 2. 大模型（LLM / LVM / LAM）驱动的网络智能  

#### 2.1 Quality‑of‑Service Aware LLM Routing for Edge Computing (②)  
- **挑战**：边缘部署的多种 LLM（“专家”）在响应质量、时延、资源占用上差异大，传统路由无法兼顾 **异构性、请求干扰、动态工作负载**。  
- **创新**：  
  - 使用 **深度强化学习（DRL）** 进行路由决策。  
  - **动态状态抽象**：采用 **异构图注意力网络（HAN）** 将全局网络、设备、任务特征压缩为紧凑向量。  
  - **动作影响估计器** + **定制奖励函数**：在确保 QoS（避免时延违约）的同时提升资源利用率。  
- **实验**：在泊松流和真实工作负载下，QoS 平均提升显著，资源利用率优于基线。  

#### 2.2 Large AI Model‑Enabled Secure Communications in LAWNs (③)  
- **场景**：低空无线网络（Lawns）因移动性强、使用未授权频段而面临 **安全风险**。  
- **方案**：构建 **基于大语言模型（LLM）** 的强化学习奖励生成框架：  
  - LLM 为手工特征生成 **增强状态特征**。  
  - 基于这些特征设计 **内在奖励**，提升 RL 在安全通信任务（如干扰检测、信号调度）中的学习效率。  
- **案例**：模拟实现显示该框架在安全指标上优于传统 AI 方法。  

#### 2.3 Mamba for Wireless Communications and Networking (⑤)  
- **模型**：**Mamba**（基于“状态空间模型 + 长时依赖捕获”的时空模型），已在语言、音乐等序列任务中表现突出。  
- **应用框架**：  
  1. **传统算法替代**：用 Mamba 替代 DSP 中的 FIR、FFT 等模块，提升长程依赖捕获。  
  2. **新范式使能**：在资源分配、源‑信道联合编码等需要复杂交互的任务中，利用 Mamba 的 **高速推理 + 轻量化**。  
- **案例**：在 **智能资源分配** 与 **联合源‑信道译码** 两个实验中，Mamba 同时提升 **特征表达** 与 **计算效率**。  

#### 2.4 Enhancing Wireless Networks for IoT with Large Vision Models (⑥)  
- **模型**：**Large Vision Models (LVMs)**（如 CLIP、Segment‑Anything），具备强大的视觉理解与跨模态能力。  
- **挑战**：模型体积大、在无线网络中迁移学习成本高。  
- **解决方案**：提出 **渐进式微调框架**：  
  - 先在大规模通用视觉数据上预训练，随后 **增量微调** 以适配多任务（物理层波束成形、网络层定位等）。  
- **实验**：在 **低空经济网络（LAENets）** 的 **联合波束成形 + 定位** 任务上，相比传统 CNN，LVM 显著提升定位精度与波束增益，验证了 “大模型 + 渐进微调” 的可行性。  

---

### 3. 移动空天地平台的协同计算/通信  

#### 3.1 Energy Efficient Trajectory Control and Resource Allocation in Multi‑UAV‑assisted MEC (④)  
- **系统**：多 UAV 提供 **移动边缘计算（MEC）** 服务，面向 IoT 终端。  
- **优化目标**：在 **offloading 数量**、**总延迟**、**UAV 能耗** 三个方面实现权衡（**TCRAMOP**）。  
- **算法**：提出 **DPPOIL**（Distributed Proximal Policy Optimization with Imitation Learning），在 PPO 基础上加入 **生成对抗模仿学习（GAIL）**，提升策略收敛速度与稳健性。  
- **结果**：仿真显示 DPPOIL 在延迟、能耗、任务完成率上均优于基准（如独立 PPO、传统启发式）方案。  

#### 3.2 Joint Association and Phase Shifts Design for UAV‑mounted Stacked Intelligent Metasurfaces (⑦)  
- **技术**：**Stacked Intelligent Metasurfaces (SIMs)** 能在波前层面进行信号处理；将其装载于 UAV，使其拥有 **移动部署** 能力。  
- **问题**：三层耦合——**UAV‑SIM 与用户关联**、**UAV 位置**、**SIM 相位矩阵**——形成 **非凸、NP‑hard** 的 **USBJOP**。  
- **求解**：采用 **交替优化（AO）**：  
  - **AUUOP** 与 **ULOP** 通过凸化后用 **CVX** 求解；  
  - **USPSOP** 使用 **层层迭代** 的相位优化方式。  
- **验证**：仿真表明在不同部署密度下，网络容量提升显著。  

#### 3.3 Criticality‑Based Dynamic Topology Optimization for Enhancing Aerial‑Marine Swarm Resilience (⑨)  
- **场景**：海空混合群体（marine‑aerial swarm）在敌对环境中易受 **节点/链路攻击**。  
- **框架**：两步法  
  1. **三层结构图**（结构、通信、任务依赖） + **SurBi‑Ranking**（基于 GCN 的关键性评估）实时排序节点/链路。  
  2. 使用 **NSGA‑III**（多目标进化）在 **通信效率、整体连通性、任务成功率** 之间寻找最优拓扑。  
- **优势**：相较 K‑Shell 等传统排序方法，SurBi‑Ranking **更准确** 识别关键组件；优化后 **自然连通度下降 30%**，任务成功率提升。  

---

### 4. 学习驱动的协议与拓扑优化  

#### 4.1 A Deep Reinforcement Learning‑Based TCP Congestion Control Algorithm (⑬)  
- **模型**：**Deep Q‑Network (DQN)** 用于根据实时网络状态调节 **cWnd**（拥塞窗口）。  
- **实现**：在 **NS‑3** 环境下通过 **OpenGym** 接口训练与评估。  
- **表现**：  
  - 与 **TCP Cubic** 相比吞吐量差异不显著（-3.79%，p>0.05），但 **RTT** 降低 **46.29%**，且保持几乎 **零丢包**。  
  - 与 **TCP NewReno** 相比吞吐量略升 **0.38%**，RTT 降 **32.40%**。  
- **意义**：证明 **强化学习** 能在不牺牲带宽利用的前提下显著抑制 **bufferbloat**。  

#### 4.2 Connectivity Management in Satellite‑Aided Vehicular Networks with Multi‑Head Attention‑Based State Estimation (⑭)  
- **任务**：在 **V2S / V2I / V2V** 三种链路并存的 6G 场景下，实现车辆的自组织连通管理。  
- **创新**：  
  - **MAAC‑SAM**（Multi‑Agent Actor‑Critic with Satellite‑Aided Multi‑head self‑attention）：多智能体强化学习框架，利用 **多头注意力** 对不完整、波动的共享信息进行鲁棒状态估计。  
  - 融合 **自模仿学习（SIL）** 与 **指纹（fingerprinting）** 提升学习效率。  
- **实验**：基于 **SUMO** 交通仿真与 **3GPP** 参数配置，MAAC‑SAM 在 **传输效用** 上比最先进的地面/卫星基线提升 **≤14%**，在不同车密度和信息共享水平下保持高估计精度。  

#### 4.3 Overlapping IPv4, IPv6, and TCP data: PYROLYSE (⑪)  
- **问题**：IP 分片、TCP 分段的 **重叠** 处理在不同实现间差异大，导致 NIDS 与操作系统对同一流量的解释不同，出现安全漏洞。  
- **贡献**：  
  - **PYROLYSE**：系统化审计工具，枚举 **n ≤ 3** 个重叠块的所有组合，检测实现是否在 **重组** 时产生错误。  
  - 实验在 **23** 种实现中发现 **14‑20** 种不同行为；揭示 **8** 起实际错误（涉及 1 个 OS、2 个 NIDS、2 个嵌入式协议栈），并为其中一例分配了 **CVE**。  
  - 进一步表明 **二元对**（n=2）策略无法可靠推断 **三元以上** 重叠的行为，建议 NIDS 在多块重叠情形下采用 **完整 triplet** 检测。  

---

### 5. 卫星/低轨通信的端到端优化  

#### 5.1 Deep Joint Source‑Channel Coding for Small Satellite Applications (⑩)  
- **背景**：小卫星（如 Sentinel‑2）在 **低轨** 中因接触时间短、信道
