# 2018-10-05 · cs.NI · Part 1/1

> 论文数：31 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2018‑10‑05 cs.NI（网络基础设施）研究动态报告  

## 一、整体热点概览  

| 主题 | 涉及篇数 | 主要关注点 |
|------|----------|-----------|
| **异构网络中的小基站（Femtocell）及干扰/资源管理** | 15 篇（3、4、6、7、8、9、10、11、13、14、15、16、17、19、21、27、29） | 动态频率复用、ON‑Demand/Idle‑Mode、分层频率重用（FFR）、游戏理论、CAS、智能手over、功率控制、能耗优化、带宽预留等。 |
| **QoS、呼叫接纳控制（CAC）与带宽分配** | 12 篇（2、5、8、9、10、11、13、15、21、28、31、26） | 软QoS、基于流行度的视频带宽分配、动态信道借用、分级频率复用、Guard‑band、优先级/实时/非实时流量分类、可变码率视频、功率/接口选择。 |
| **光无线（Optical Wireless）与多接入融合** | 4 篇（20、22、23、30） | 可见光通信（LiFi/VLC）、光摄像通信（OCC）、自由空间光（FSOC）、光‑RF融合、室内定位、毫米波协作。 |
| **频谱管理与认知无线电** | 1 篇（1） | TV Black‑Space 动态频谱接入、实时频道撤离约束、中心化/分布式频谱管理架构。 |
| **网络性能分析工具与算法** | 2 篇（24、25） | 循环依赖网络的网络演算（Network Calculus）稳定性、滑动窗口重击者（Heavy‑Hitters）检测（Memento）。 |
| **移动/车载定位与车联网** | 2 篇（18、22） | 基于光摄像通信（OCC）与摄影测量的车辆定位、车内/车际光‑RF融合。 |
| **能源与智能电网** | 1 篇（14） | 通过智能电网驱动的 femtocell 部署实现基站关停、能耗降低。 |
| **毫米波/全双工中继** | 1 篇（30） | 采用全双工中继的毫米波随机存取网络，评估延迟‑吞吐权衡。 |

> **总体趋势**：  
> 1. **自组织、动态与按需**（On‑Demand、Idle‑Mode、动态频率复用、动态信道借用）成为提升密集小基站网络可扩展性和干扰抑制的主流思路。  
> 2. **多业务分层与优先级调度**（实时/非实时、流行度、Guard‑band、FFR）在保证 QoS 的前提下，大幅提升频谱/带宽利用率。  
> 3. **光无线技术的融合**（LiFi+femtocell、OCC+定位）被视为未来 5G/6G 容量与低时延的补强手段。  
> 4. **算法层面的理论保障**（网络演算的环路稳定性、滑动窗口重击者检测）正逐步渗透到实际网络运维中，为大规模实时监控提供可验证的性能上界。  

---

## 二、代表性工作细分  

### 1. TV Black‑Space 与认知无线电的实时频谱管理  
- **论文**：*Meeting Real-Time Constraint of Spectrum Management in TV Black‑Space Access*（[1]）  
- **核心贡献**：在 ATSC 3.0 标准中引入的 TV set‑feedback 机制，使得次级用户（Cognitive Radio）可以在 TV 正在使用的频道上临时接入（即 “black‑space”），从而在城市高频谱拥挤区显著提升可用频谱。  
- **方法亮点**：通过实测网络延迟与数据库响应时间，对四种频谱管理架构（全分布、城市‑级中心化、全国‑级中心化、半全国‑级中心化）进行建模与仿真，评估“撤离时间”（即 secondary user 必须在 TV user 出现时释放频道）的平均值。  
- **实验/结论**：全国‑级中心化无法满足严格的实时撤离要求；半全国‑级中心化（多个共址独立频谱管理器）兼具实时性和集中式运维优势。  
- **非专业解释**：想象在繁忙城市里，电视节目“抢占”频道时，其他无线装置必须立刻让位。研究表明，只把频谱管理的“指挥中心”拆成几个区域性小中心，才能够足够快地完成让位操作。

### 2. QoS 参数层次化与软‑QoS 方案  
- **论文**：*Characterizing QoS Parameters and Application of Soft‑QoS Scheme for 3G Wireless Networks*（[2]）  
- **核心贡献**：从协议层与业务场景出发，对 QoS 参数（如时延、抖动、丢包率、带宽等）进行重要性排序，提出软‑QoS（soft‑QoS）机制，以降低 **掉话率**（drop call rate），即所有业务最在意的指标。  
- **方法**：基于层次化优先级的参数映射关系，构建了一个可动态调整的 QoS 权重体系；随后通过数值分析验证在不同业务组合下软‑QoS 能显著降低掉话率。  

### 3. 小基站（Femtocell）干扰抑制与频率复用  
- **共同点**：大量论文围绕 **动态频率复用（Dynamic Frequency Reuse）**、**自组织网络（SON）**、**On‑Demand 频段激活** 等手段，解决密集 femtocell 与宏基站之间的相互干扰。  

| 论文 | 关键方案 | 适用场景 | 实验/结果 |
|------|----------|----------|-----------|
| **[3]** *Interference Mitigation Using Dynamic Frequency Re‑use* | 动态频率复用 + SON 架构 | 超高密度住宅 femtocell | 通过数值分析展示 outage probability 明显下降 |
| **[7]** *Intelligent Interference Management Based on On‑Demand Service Connectivity* | “femto‑idle‑mode / femto‑active‑mode” | 多层建筑、住宅 | 仿真表明 SINR 与吞吐量显著提升 |
| **[16]** *Interference Mitigation and Capacity Enhancement based on Dynamic Frequency Reuse* | 频率复用 + 边缘用户保护方案 | femtocell‑embedded macrocell | 与文献中其他频率规划方案对比，吞吐量更高、outage 更低 |
| **[10]** *On Demand Cell Sectoring Based Fractional Frequency Reuse* | 动态小区分区（中心/边缘）+ 动态扇区化 | 多用户热点时段 | 提升 SINR、降低 call blocking，同时保持带宽利用率 |
| **[21]** *Interference Management Based on RT/nRT Traffic Classification for FFR‑Aided Small Cell/Macrocell HetNets* | 将实时/非实时流量分别分配到低/高干扰子频段 | 兼顾移动业务与大流量业务 | 在仿真中实现更低的呼叫阻塞率和更高的频谱利用率 |
| **[13]** *Class‑Based Interference Management* | 通过实时流量抢占非实时占用的空闲信道 | 拥塞网络 | 取得更好 SINR 与系统容量 |
| **[8]** & **[9]** *Dynamic Channel Borrowing (with Interference Declination)* | 邻区频道借用 + 频段划分（bifurcation）或空闲信道屏蔽 | 传统宏蜂窝间的频谱共享 | 结果显示整体 call blocking、SINR、系统容量均优于传统方案 |
| **[11]** *New Guard‑Band CAC based on Acceptance Factor* | 在 Guard‑channel 中引入“接受因子”提升新呼叫接入率 | 高负荷时段 | 在保持掉话概率稳定的前提下降低阻塞率 |

- **技术共性**：  
  - **频率复用**：在同一频段上让宏、微、小基站共享，通过**实时功率控制**、**分区/扇区化**或**流量分类**降低交叉干扰。  
  - **动态/按需激活**：只有当用户需求出现时才点亮 femto‑active‑mode，空闲时保持 idle‑mode，显著降低功耗和干扰。  
  - **自组织（SON）**：利用测量信息自动调度频率、功率与小区形状，避免人工配置。  

### 4. 移动/车载 femtocell 与能效提升  
| 论文 | 方案核心 | 场景 | 关键指标 |
|------|----------|------|----------|
| **[4]** *Service Quality Improvement of Mobile Users in Vehicular Environment by Mobile Femtocell Network Deployment* | 在车辆内部署小型 FAP，用外部强发射机链接宏/卫星网 | 车内乘客 | 模拟表明容量提升、outage 降低 |
| **[14]** *Energy‑Efficient Cellular Communications Powered by Smart Grid Technology* | 通过在关键位置部署 femtocell，关闭冗余宏基站，实现 **基站关停概率** 的提升 | 城市/郊区宏站密集区 | 能耗降低约 30% 以上，SINR 亦得到改善 |
| **[29]** *Group Handover Management in Mobile Femtocellular Network Deployment* | 为移动 femtocell 设计 **组切换** 资源管理（带宽自适应 + 动态预留） | 高速列车、公交 | 大幅降低 group handover 的掉话概率，保持带宽利用率 |
| **[27]** *Handover between Macrocell and Femtocell for UMTS based Networks* | 提出 concentrator 与无 concentrator 两种架构的切换流程，加入 **信噪比** 触发的 handover 优化 | UMTS‑Femtocell 整合 | 通过仿真验证不必要的手over 被显著削减。 |

- **非专业解释**：把一个小小的基站装进公交车或列车里，让乘客在车里使用的信号更强、更稳定。与此同时，这些车载基站可以在不需要时关闭，帮助整个网络省电。

### 5. 视频/多媒体带宽分配与自适应  
| 论文 | 方案 | 场景 | 结果 |
|------|------|------|------|
| **[5]** *Popularity based Bandwidth Allocation for Video Broadcast/Multicast* | 根据视频节目 **热度** 动态分配带宽，而不是平均分配 | 无线视频广播/组播 | 平均用户满意度提升，少数用户略受质量下降影响 |
| **[28]** *Bandwidth Adaptation for Scalable Videos over Wireless Networks* | 在拥塞时对 **MBS**（多媒体广播服务）动态减配带宽，同时为非 MBS 流量保留资源 | 多业务网络 | 大幅降低强制掉话率与手over 掉话率，提升整体带宽利用率 |
| **[31]** *Dynamic Channel Allocation for QoS Provisioning in Visible Light Communication* | 通过实时监测各业务类的呼叫到达率，动态预留 **Guard‑channel** 给高优先级业务 | VLC 系统 | 在保持通道利用率的前提下降低高优先级业务的阻塞概率 |

### 6. 固网‑移动融合（Fixed‑Mobile Convergence）  
- **[12]** *Fixed‑Mobile Convergence in the 5G era: From Hybrid Access to Converged Core*  
  - 讨论 **Hybrid Access**（固定 + 移动双接入）向 **统一核心网**（Converged Core）迁移的技术路径。  
  - 通过 **Broadband Forum** 与 **3GPP** 的测试平台，对 **数据速率、链路利用率、会话建立时延** 进行实验验证，表明聚合接入能够显著提升用户体验与网络资源调度灵活性。  
- **[22]** *Integrated RF/Optical Wireless Networks for Improving QoS in Indoor and Transportation Applications*  
  - 将 **LiFi**（光纤+RF） 与 **femtocell** 融合，形成室内光‑RF 混合网络；同时提出 **车内/车际** 的 RF/光无线一体化架构，涵盖 **handover、干扰管理、链路可靠性** 等关键技术。  

### 7. 光无线技术概览与应用  
- **[20]** *A Comparative Survey of Optical Wireless Technologies*  
  - 综合评述 **Visible Light Communication (VLC)、LiFi、Optical Camera Communication (OCC)、Free‑Space Optical (FSO)、LIDAR** 等技术的频谱特性、体系结构、适用场景。  
  - 给出 **100 Gb/s** 实验示例，比较光无线与传统 RF 在覆盖、功耗、成本层面的优势与局限，为后续光‑RF 融合提供参考框架。  

### 8. 网络性能理论与实时监测工具  
| 论文 | 内容 | 关键贡献 |
|------|------|----------|
| **[24]** *Stability and performance guarantees in networks with cyclic dependencies* | 在 **网络演算（Network Calculus）** 框架下，提出一种 **树形网络** 的 **紧凑背压界** 计算算法，进而推广至带环路（cyclic）拓扑，证明 **环形网络** 在演算意义下是 **稳定** 的。 | 为工业控制网、车载网等实时环形拓扑提供可验证的时延/背压上界。 |
| **[25]** *Memento: Making Sliding Windows Efficient for Heavy Hitters* | 引入 **Memento** 系列滑动窗口算法，针对 **Heavy Hitters (HH)** 与 **Hierarchical Heavy Hitters (HHH)** 检测，显著提升检测速度（最高 273×）并保持精度。 | 在 HAProxy
