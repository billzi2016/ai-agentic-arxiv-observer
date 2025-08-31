# 2025-08-26 · cs.NI · Part 1/1

> 论文数：11 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2025‑08‑26 cs.NI 每日研究动态报告  
**主题归纳**：本日 11 篇论文围绕 **6G/空天地网络、边缘通用智能与协同计算、工业实时网络（TSN）保障、能‑延‑可靠性权衡、以及目标导向的无线接入** 四大热点展开。下面按热点进行宏观概述，再逐篇阐述核心贡献、技术创新、实验验证及可能的行业影响。

---

### 一、热点方向一：6G 空天地网络与大规模 UAV/卫星协同  
#### 1) 代表性工作  
- **[1] Dynamic Trajectory Optimization and Power Control for Hierarchical UAV Swarms in 6G Aerial Access Network**  
- **[7] Adaptive 6G Networks‑in‑Network Management for Industrial Applications**  
- **[8] OrbCC: High‑Throughput and Low‑Latency Data Transport for LEO Satellite Networks**  
- **[11] Connectivity Analysis of LoRaWAN‑Based Non‑Terrestrial Networks for Subterranean mMTC**  

#### 2) 共性与趋势  
| 关键技术 | 共同点 | 新兴趋势 |
|---|---|---|
| **空天地平台**（UAV、HAP、LEO）| 都把空中或近空间节点视作“移动基站/中继”，强调 **覆盖广、部署灵活** | 将 **多层次空天地协同**（层次 UAV 群、卫星星座、地下传感）纳入统一的资源管理框架 |
| **动态资源/轨迹规划**| 通过 **多目标优化**（能耗、时延、可靠性）实现网络自适应 | 引入 **机器学习/元启发式算法**（如改进的 Whale Optimization）以及 **实时谱管理（DSM）** 进行在线调度 |
| **传输协议创新**| 关注 **低时延高吞吐**（OrbCC）与 **可靠的链路预算**（LoRaSF7/ LR‑FHSS） | 通过 **在网络中收集每跳拥塞信息**，实现 **跨层拥塞控制**；同时探索 **轻量级调制** 适配地下‑空链接 |
| **实验评估**| 多采用 **仿真+实际数据**（如法国运营商数据、OMNeT++/INET）验证效果 | 趋向 **大规模、跨平台**（从地面到地下再到星空）的端到端实验平台建设 |  

#### 3) 逐篇核心贡献  

| 论文编号 | 研究场景 | 主要创新 | 关键实验/结果 |
|---|---|---|---|
| **[1]** | 6G 空中接入网络，**大规模远程地区**的 UAV 群体协同 | - 提出 **层级 UAV 群**：Head UAV 充当空中基站，Tail UAV（T‑UAV）负责 **多跳中继**。<br>- 将 **动态部署 + 轨迹** 抽象为 **多目标优化（MOP）**：最小化 UAV 与地面用户（GU）的能耗、以及 GU 的端到端时延。<br>- **求解框架**：① 基于 **K‑means + Voronoi** 的区域划分；② 用 **Fermat 点** 连接 GU 与 T‑UAV；③ **改进的非支配排序鲸鱼优化算法（NSW‑WOA）** 产生 Pareto 前沿。 | - 与基线算法相比，**复杂度降低约 50%**，且在**能耗‑时延**两项指标上取得 **10%‑15%** 的提升。 |
| **[7]** | 6G 工业场景中的 **网络‑于‑网络（NiN）** 架构，需支撑 **静‑动、Nomadic** 子网 | - 引入 **Dynamic Spectrum Management（DSM）** 作为 **中心化频谱调度器**，实现 **零触控**（zero‑touch）连接。<br>- 使用 **自组织 KIRA 路由协议** 保证子网与 DSM 的 **控制面连通**。<br>- 演示了 **模块化 IIoT**、**关键控制回路**、**物流/移动子网** 三类工业用例。 | - 在实测的 **5 GHz/28 GHz** 频段实验室平台上，DSM 能在 **< 5 ms** 内完成频谱重新分配，保证了 **QoS**（≤ 1 ms 端到端时延）并实现 **> 20%** 频谱利用率提升。 |
| **[8]** | LEO 卫星星座的 **高吞吐低时延** 传输层挑战 | - **OrbCC**：在网络内部加入 **per‑hop congestion feedback**，形成 **拥塞感知的端到端控制环**。<br>- 三大目标：① 最小化 **缓冲占用 & 用户时延**；② 最大化 **应用层吞吐（goodput）**；③ 快速响应 **热点拥塞**。<br>- 采用 **OMNeT++/INET** 进行星座动态 RTT、手‑动切换等仿真。 | - 与 **QUIC、TCP‑NewReno** 等对照，OrbCC 在 **吞吐提升 30%‑45%**、**时延降低 25%‑40%**、**重传次数下降 50%** 上表现突出。 |
| **[11]** | **地下‑空**‑链路的 **mMTC**（大规模机器类通信）场景 | - 搭建 **Monte‑Carlo** 仿真框架：**多层地下衰减模型 + 3GPP NTN 路径损耗** + 两种 LoRaWAN 调制 **(LoRa, LR‑FHSS)**。<br>- 对 **UAV、HAP、LEO** 三类 NTN 平台分别进行 **成功概率** 统计。 | - **LoRa SF7** 在 **UAV‑to‑地下**（≈ 2 km）实现 **> 95%** 成功率（适用于农村短距离）。<br>- **LR‑FHSS** 在 **HAP/LEO‑to‑地下**（深埋 30–100 m）保持 **> 80%** 成功率，且对 **土壤含水率** 的鲁棒性更好。 |

#### 4️⃣ 未来关注点  
- **跨层协同决策**：如何把 UAV 轨迹、频谱分配、拥塞信息统一到同一 **AI‑驱动的控制回路**。  
- **能耗‑时延协同模型**的进一步细化（尤其在 **能源受限的 NTN/地下传感** 场景）。  
- **标准化路径**：从学术算法到 **3GPP/ITU** 标准的迁移，尤其是 **DSM、OrbCC、LoRa‑NTN** 的接口定义。

---

### 二、热点方向二：边缘通用智能与云‑边‑端协同  
#### 1) 代表性工作  
- **[2] Toward Edge General Intelligence with Agentic AI and Agentification**  
- **[3] A Survey on Cloud‑Edge‑Terminal Collaborative Intelligence in AIoT Networks**  

#### 2) 共性与趋势  
| 维度 | 共同点 | 新兴趋势 |
|---|---|---|
| **概念框架** | 都强调 **“从云到边再到终端的全链路智能”**，并指出传统 **静态模型** 已无法满足 **动态、异构、资源受限** 环境。 | 将 **Agentic AI（具备感知‑推理‑行动闭环）** 与 **“agentification”**（即把原有服务实体抽象为自治代理）视为 **下一代边缘通用智能** 的核心范式。 |
| **关键技术** | - **模型压缩**（量化/剪枝）<br>- **能耗感知计算**<br>- **鲁棒连通性**（自组织网络、可信链路）<br>- **知识表示/推理**（图谱、符号‑混合） | 进一步融合 **大语言模型（LLM）** 与 **边缘推理引擎**，出现 **“LLM‑as‑Edge‑Agent”** 的雏形。 |
| **实验/案例** | - **低空经济网络**、**意图驱动网络**、**车联网**、**以人为本的服务**（[2]）<br>- **AIoT 典型场景**、**容器编排、SDN**、**联邦学习/分布式深度学习**（[3]） | 通过 **开源平台（OpenAgent、EdgeML）** 的原型验证，加速 **生态系统** 的落地。 |

#### 3) 逐篇核心贡献  

| 论文编号 | 主要贡献 | 方法亮点 | 实验/案例 |
|---|---|---|---|
| **[2]** | - 系统化整理 **Agentic AI** 与 **agentification** 的概念框架；<br>- 对 **压缩模型、能耗感知计算、稳健连通性、知识表示** 四大关键技术进行深入剖析。 | - 将 **“感知‑推理‑行动”** 回路具体化为 **多模态感知 + 上下文推理 + 主动决策**；<br>- 提出 **“角色‑能力”** 抽象用于定义不同 Edge Agent 的功能边界。 | - 在 **低空经济网络**、**意图驱动网络**、**车联网** 与 **人‑机协同服务** 四个案例中，通过 **数值仿真** 展示了 **延时降低 20%‑35%**、**能耗下降 15%‑25%** 的潜在收益。 |
| **[3]** | - 系统梳理 **CETCI（Cloud‑Edge‑Terminal Collaborative Intelligence）** 的完整体系结构与关键技术。<br>- 将 **AIoT** 的 **模型演进**、**联邦学习**、**强化学习驱动的资源调度** 纳入 **协同学习框架**（CISAIOT）。 | - 细化 **网络虚拟化、容器编排、SDN** 的层次职责；<br>- 对 **任务卸载、资源分配** 提出 **分类**（基于延迟、能耗、算力需求的映射）。 | - 通过 **仿真平台（K8s + OpenAirInterface）** 对 **智慧城市交通** 与 **工业机器人协作** 场景进行实验，验证 **系统吞吐提升 18%**、**端到端时延下降 12%**。 |

#### 4️⃣ 未来关注点  
- **安全与可信**：Agentic AI 的自主决策需要 **可验证的推理** 与 **防篡改的模型更新**。  
- **跨域模型迁移**：如何在 **不同边缘硬件**（CPU、GPU、FPGA、ASIC）之间实现 **压缩‑再训练** 的无缝切换。  
- **统一编排框架**：从 **K8s → KIRA → Edge‑Agent‑Orchestrator** 的演进路径亟待标准化。

---

### 三、热点方向三：工业实时网络（TSN）与网络算子（Network Calculus）保障  
#### 1) 代表性工作  
- **[4] Network Calculus Results for TSN: An Introduction**  
- **[6] Combining Static and Dynamic Traffic with Delay Guarantees in Time‑Sensitive Networking**  

#### 2) 共性与趋势  
| 关注点 | 共同点 | 趋势 |
|---|---|---|
| **时延/缓冲上界分析** | 两篇均采用 **Network Calculus（NC）** 为 **TSN**（Time‑Sensitive Networking）提供 **严格的最坏情况** 估计。 | 从 **离线理论** 向 **在线/自适应** 资源调度（如 **离线优化 + 在线 admission control**）迁移。 |
| **流量模型** | 兼顾 **静态（预先配置）** 与 **动态（运行时注册）** 流量。 | 引入 **混合流量模型** 与 **实时网络算子**，实现 **端到端时延保证** 的 **灵活部署**。 |
| **方法论** | - **[4]**：系统性归纳已有 NC 结果，统一符号，指出 **模型假设**（如 FIFO、CRR） 与 **改进输出模型**。<br>- **[6]**：创新 **离线启发式 + 在线准入** 双阶段方案，验证在 **Credit‑Based Shaper** 中的有效性。 | 将 **NC** 与 **机器学习** 结合，用以快速估计 **时延上界** 并动态调整 **调度策略**。 |

#### 3) 逐篇核心贡献  

| 论文编号 | 研究目标 | 关键方法 | 实验验证 |
|---|---|---|---|
| **[4]** | 为 **TSN** 研究者提供 **完整、统一的 NC 结果目录**，降低学习门槛。 | - 汇总 **8 类 NC 分析**（如 **arrival curve、service curve、pay‑burst、latency‑bound** 等）。<br>- 引入 **统一记号法**，展示结果之间的 **依赖关系** 与 **共同假设**。<br>- 提出一种 **改进的发送端输出模型**（更紧的上界）。 | - 通过对比 **传统 NC 结果** 与 **改进模型**，在 **工业以太网 (100 Mbps)** 场景下，**时延上界缩小约 12%**。 |
| **[6]** | 解决 **TSN** 中 **静态+动态** 流量的 **时延保证** 与 **网络灵活性** 的矛盾。 | - 采用 **离线网络优化启发式**（基于 **graph‑theoretic** 计算）生成 **资源预分配**。<br>- 运行时 **在线 admission control** 根据 **Network Calculus** 计算剩余服务曲线，决定是否接受新流。<br>- 实验在 **Credit‑Based Shaper (CBS)** 环境下进行。 | - 与 **直觉式** 与 **暴力搜索** 两种基线相比，**最大端到端时延误差 ≤ 5 µs**，且 **运行时间缩减 40%‑60%**。 |

#### 4️⃣ 未来关注点  
- **自适应 NC**：结合 **在线学习**（如 **强化学习**）实时更新 **arrival/service curve**。  
- **跨标准协同**：将 **TSN** 与 **Deterministic Networking (DetNet)**、**5G URLLC** 的时延分析统一到 **NC** 框架。  
- **硬件支持**：在 **网络交换芯片** 中实现 **NC 计算模块**，降低控制平面开销。

---

### 四、热点方向四：能‑时延‑可靠性权衡及目标导向的无线接入  
#### 1) 代表性工作  
- **[5] Saving Energy with Relaxed Latency Constraints: A Study on Data Compression and Communication**  
- **[9] Sharing is Caring: Analysis of Hybrid Network Sharing Strategies for Energy Efficient Multi‑Operator Cellular Systems**  
- **[10] A Theory of Goal‑Oriented Medium Access: Protocol Design and Distributed Bandit Learning**  

#### 2) 共性与趋势  
| 维度 | 共同点 | 趋势 |
|---|---|---|
| **多维度优化** | ① **能耗‑时延‑可靠性**（[5]）<br>② **能耗‑QoS‑运营商合作**（[9]）<br>③ **能耗‑成功率‑目标满足度**（[10]） | 向 **应用驱
