# 2025-07-12 · cs.NI · Part 1/1

> 论文数：8 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑07‑12 cs.NI 每日研究动态报告  

**数据来源**：本日 arXiv cs.NI（网络与信息）分类下全部 8 篇论文的标题与摘要。  
**撰写原则**  

- 仅依据摘要中的信息进行解读，严禁自行推断或补充未出现的内容。  
- 专有名词、模型、数据集、方法等均保留原英文，避免翻译歧义。  
- 对同一技术方向的多篇工作先概括共性，再逐篇指出差异与亮点。  
- 章节层次清晰，兼具学术深度与面向非专业读者的科普解释。  

---  

## 一、热点方向概览  

| 方向 | 代表性技术/关键词 | 关键问题 | 主要应用场景 |
|------|-------------------|----------|--------------|
| **空天地协同通信 & 高空平台** | Fluid Antenna System (FAS)、High‑Altitude Platform Station (HAPS)、3D UAV定位、光/THz 混合链路 | 实时定位误差、灾害后网络快速恢复、后背传输瓶颈 | 无人机编队、紧急救援、灾后应急网络 |
| **AI + RAN 融合的 6G 资源编排** | O‑RAN、xApp、Near‑Real‑Time RIC、Soft Actor‑Critic (SAC)、Multi‑Instance GPU (MIG) | 同时满足实时无线接入(RAN)与计算密集型 AI 任务的资源分配、预测性调度 | 未来 6G 基站、面向 AI 推理的边缘算力平台 |
| **语义通信 + RIS 辅助的 NOMA** | Semantic extraction factor、Reconfigurable Intelligent Surface (RIS)、Non‑Orthogonal Multiple Access (NOMA) | 能耗最小化、不同用户语义需求的动态匹配、被动波束成形 | 物联网/AIoT 场景下的低功耗大规模接入 |
| **边缘计算任务调度（车载 & 通用 MEC）** | Deep Reinforcement Learning (DQN、PPO)、Pointer Network、Transmission Diversity、Jamming‑aware scheduling、Particle Swarm Optimization (PSO) | 严格的时延/截止期限、任务掉帧、无线干扰（如干扰攻击） | 车联网 (VEC)、工业/移动 IoT、任务关键业务 |
| **网络审查与数字自由** | stealth Internet blackout、deep packet inspection、DNS poisoning、TLS interception | 在保持全球路由可达的前提下，对国内用户进行隐蔽封锁 | 国家层面网络治理、数字人权监测 |

> **趋势解读**：本日稿件呈现出“AI‑驱动的自适应编排 + 空天地融合”两大主线。AI 通过强化学习或指针网络在 RAN、边缘计算、甚至 UAV 轨迹规划中实现“预测‑控制”闭环；而流体天线、HAPS、RIS 等硬件创新则为上述算法提供了更灵活的物理层资源。与此同时，网络审查技术的演进提醒学术界关注网络安全与数字权利的跨学科研究。

---  

## 二、代表性工作详述  

### 1. 空天地协同与高精度定位  
**论文 ① – Transformer based Collaborative Reinforcement Learning for Fluid Antenna System (FAS)-enabled 3D UAV Positioning**  

- **任务场景**：多架受控 UAV（主动 UAV）通过向目标 UAV（被动 UAV）发射测量信号并利用目标的反射，协作实时估计目标 UAV 的三维坐标。  
- **核心难点**：目标 UAV 在执行任务时会移动，受控 UAV 必须在保证定位精度的前提下同时规划轨迹并决定使用哪一个流体天线端口（FAS 的可动天线阵列）。  
- **方法亮点**  
  - **AR‑MARL（Attention‑based Recurrent Multi‑Agent Reinforcement Learning）**：每架 UAV 维护本地 Q‑函数，并通过 **RNN** 融入自身历史状态‑动作对；随后利用 **attention 机制** 对历史信息重要性进行加权，提高全局 Q 函数的近似精度。  
  - **无需共享其它 UAV 的轨迹或端口选择**，实现真正的分布式协同。  
  - **性能**：相较于基准 VD‑MARL，定位误差降低 **17.5%**；若不使用 FAS，则误差进一步降低 **58.5%**（即 FAS 带来的额外提升）。  
- **科普解释**：想象一群无人机用“声呐”相互探测，通过记忆过去的探测路径和“注意力”挑选最关键的历史信息，从而在移动的目标上快速锁定位置；而流体天线相当于可调方向的天线阵列，让探测更灵活。

### 2. AI + RAN 融合的 6G 资源编排  
**论文 ② – Proactive AI-and-RAN Workload Orchestration in O‑RAN Architectures for 6G Networks**  

- **总体框架（CAORA）**：在 O‑RAN 规范上构建 **Converged AI‑and‑ORAN Architectural (CAORA)**，实现 RAN 实时业务与算力密集型 AI 任务在同一硬件平台上的动态共存。  
- **关键技术**  
  - **自定义 xApp** 部署在 **Near‑Real‑Time RAN Intelligent Controller (NRT‑RIC)**，实时采集 RAN KPI（如 PRB 利用率、时延）并通过新提出的 **Y1 接口** 把无线分析结果送给 **End‑to‑End Orchestrator**。  
  - **工作负载预测 + 异常检测** 模块生成未来流量趋势；基于此，采用 **Soft Actor‑Critic (SAC)** 强化学习代理主动调度资源，包括 **Multi‑Instance GPU (MIG) 分区**（即在同一 GPU 上划分多个算力实例）。  
- **实验**：使用巴塞罗那真实 5G 流量追踪进行仿真，CAORA 在几乎 **99%** 的 RAN 需求满足率下，同时支持 AI 工作负载，保持高资源利用率。  
- **意义**：首次从系统层面提供 **预测‑驱动的资源编排** 方案，为 6G “AI‑RAN 融合”提供可落地的蓝图。  

### 3. HAPS 在灾害响应中的快速部署  
**论文 ③ – On‑Demand HAPS‑Assisted Communication System for Public Safety in Emergency and Disaster Response**  

- **挑战**：自然灾害导致地面 Radio Access Network (RAN) 与回程(backhaul) 同时失效，传统的移动基站、卫星或云端方案难以兼顾快速部署与高容量。  
- **解决思路**：利用 **High‑Altitude Platform Stations (HAPS)** 作为空中中继，提供 **光/THz 混合链路**（光链路用于大容量回程，THz 链路补足短距离高带宽），在 **S‑ / Ka‑波段** 构建本地 RAN。  
- **功能**：  
  - 连接灾区移动用户与灾害管理中心，实现 **实时信息收集、指挥调度**。  
  - 在地面网络彻底瘫痪时，担任 **回程桥梁**，恢复上行/下行业务。  
- **仿真结果**：HAPS 的混合链路显著提升回程容量与抗恶劣天气的鲁棒性；S/Ka‑波段的 RAN 能够满足第一线救援人员的可靠通信需求。  
- **科普解释**：把 HAPS 想象成漂浮在平流层的“空中基站”，它可以在几分钟内部署，像桥梁一样把地面残破的通信网络重新连接起来，同时提供巨大的数据吞吐。  

### 4. 语义感知 RIS‑辅助 NOMA 网络  
**论文 ④ – Joint Traffic Reshaping and Channel Reconfiguration in RIS‑assisted Semantic NOMA Communications**  

- **系统模型**：多个 **Semantic Users (SUs)** 同时向接入点 (AP) 发送 **语义信息**（如压缩后的特征向量），采用 **Non‑Orthogonal Multiple Access (NOMA)** 进行功率域复用。  
- **创新点**  
  - **Traffic reshaping**：SUs 通过调节 **semantic extraction factor**（即从原始数据中提取的语义比例）改变自身的流量需求。  
  - **RIS 被动波束成形**：根据当前的流量分布主动调节相位，以优化信道条件，帮助 AP 更容易分离 NOMA 的叠加信号。  
- **优化目标**：在满足每个 SU 语义流量需求的前提下，**最小化系统整体能耗**。  
- **求解思路**：将原始难解的耦合约束分解为两阶段子问题，分别采用 **近似算法**（如交替优化、梯度近似）求解，得到 **解码顺序、语义控制、RIS 相位** 的联合配置。  
- **结果**：相较于不进行流量重塑或不使用 RIS 的基线方案，能耗下降显著，验证了 **语义层面 + 物理层面协同** 的优势。  

### 5. 边缘计算任务调度的深度强化学习探索  
#### 5.1 车载边缘（VEC）实时任务卸载  
**论文 ⑤ – Meeting Deadlines in Motion: Deep RL for Real‑Time Task Offloading in Vehicular Edge Networks**  

- **问题背景**：车辆在路边单元 (RSU) 覆盖范围内停留时间极短，需在极限时延内决定是否将计算任务卸载至 RSU。  
- **方法路径**  
  - **理论上限**：使用 **Particle Swarm Optimization (PSO)** 在静态环境下求得最优任务分配，作为性能上界。  
  - **在线调度**：分别实现 **Deep Q‑Network (DQN)**、**Proximal Policy Optimization (PPO)** 与 **动态 PSO**，在实际移动场景中实时决策。  
- **核心指标**：**任务掉帧率**、**端到端 (E2E) 延迟**（包括传输 + 计算）。  
- **实验发现**：  
  - DQN 相比动态 PSO 将执行时间缩短 **99.2%**，任务掉帧率降低 **2.5%**，E2E 延迟降低 **18.6%**。  
  - 说明 **深度强化学习** 能在高速移动环境中快速适应，并显著提升服务可靠性。  

#### 5.2 通用 MEC 的指针网络调度  
**论文 ⑥ – Fast and Adaptive Task Management in MEC: A Deep Learning Approach Using Pointer Networks**  

- **任务对象**：动态 IoT 任务在 **Mobile Edge Computing (MEC)** 环境下的排序与分配。  
- **模型设计**：采用 **Pointer Network**（一种可变长度序列输出模型），从 **遗传算法** 产生的最优调度序列中学习“指针”，实现任务排序的端到端映射。  
- **性能**：  
  - **Drop ratio** 与 **等待时间** 均低于传统启发式或混合整数规划（MIP）方法。  
  - **软序列准确率** 达 **89.2%**；推理时间 **< 2 s**（相比 MIP 的 **≈18 s**、二进制规划的 **≈90 s**）。  
  - 在任务规模和负载变化下表现出强鲁棒性和实时适应能力。  
- **科普比喻**：指针网络就像一个记忆力极佳的调度员，观察过去的任务完成情况，快速决定下一个该处理的任务，而不需要像传统算法那样遍历所有可能的排列组合。  

#### 5.3 考虑干扰的 MEC 可靠卸载  
**论文 ⑦ – Reliable Task Offloading in MEC through Transmission Diversity and Jamming‑Aware Scheduling**  

- **新问题**：在 **jamming**（主动干扰）环境下，任务卸载不仅要考虑计算资源，还要保证链路的可靠性。  
- **核心技术**  
  - **Transmission Diversity**：在多个分布式 gNB（基站）之间进行冗余传输，提高信号抵抗干扰的概率。  
  - **Jamming‑aware scheduling**：联合任务调度与 **资源块 (RB) 分配**，依据当前的 **Signal‑to‑Jamming‑and‑Noise Ratio (SJNR)** 调整传输策略。  
- **实验对比**：在 SJNR = 4 dB 时：  
  - 提出方案的 **任务掉帧率** 为 **0.26**，显著优于无传输多样性方案 (**0.50**) 与传统 **STF**、**FCFS**（分别 **0.52**、**0.63**）。  
- **意义**：为 **任务关键、环境易受干扰** 的工业控制或公共安全等 MEC 场景提供了具备抗干扰保障的调度框架。  

### 6. 网络审查与数字自由的测量研究  
**论文 ⑧ – Iran's Stealth Internet Blackout: A New Model of Censorship**  

- **现象描述**：2025 年中期伊朗实施了一种“隐蔽”互联网封锁：国内用户被深度包检测 (DPI)、流量限速、协议白名单等手段隔离，而外部路由仍保持可达。  
- **测量方法**：利用 **DNS 投毒、HTTP 注入、TLS 拦截、协议白名单** 等主动网络探针，定位到 **单点边界网关** 为封锁核心节点。  
- **结果**：  
  - VPN 使用需求暴增约 **707%**，体现用户对规避审查的迫切需求。  
  - 描绘了多层次审查基础设施的结构，为后续 **circumvention** 工具研发和 **digital rights** 监测提供数据支撑。  
- **科普提示**：该研究像是用“网络显微镜”观察政府在不让外界看到的情况下，悄悄在“入口”关卡装上了看不见的“过滤网”。  

---  

## 三、创新方法深度拆解  

| 方法 | 创新点 | 适用场景 | 与已有技术
