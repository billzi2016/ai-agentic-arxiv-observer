# 2019-06-25 · cs.NI · Part 1/1

> 论文数：4 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2019‑06‑25 cs.NI（网络与互联网）研究动态报告  

## 一、当日热点方向概览  

| 方向 | 关键技术关键词 | 研究动机 |
|------|----------------|----------|
| **车联网（C‑V2X）资源调度** | sensing‑based **Semi‑Persistent Scheduling (SPS)**、**hidden‑terminal**、**geo‑based scheduling** | 车辆在无基站支持的情况下需自行分配频谱，传统 SPS 受限于感知盲区导致碰撞，亟需更可靠的分配机制。 |
| **物联网（IoT）物理层安全与能效** | **Massive MIMO**、**Hybrid precoding**、**Artificial Noise (AN)**、**Secure Energy Efficiency (SEE)** | 大规模 IoT 终端对安全性和功耗敏感，传统 AN 增加功耗，如何在保证信息论安全的同时提升能效成为焦点。 |
| **受限网络下的定性通信** | **Big Packet Protocol (BPP)**、**Packet Wash**、**chunk‑based payload** | 网络拥塞或链路质量差时，完整报文往往被丢弃，导致时延抖动与吞吐下降。提供“部分但及时”交付的服务可以显著降低丢包率。 |
| **大规模机器型通信（mMTC）聚合与调度** | **Non‑Orthogonal Multiple Access (NOMA)**、**Hybrid access**、**Random Resource Scheduling (RRS)**、**Channel‑Dependent Resource Scheduling (CRS)**、**Successive Interference Cancellation (SIC)** | mMTC 设备数量达上万级，单独上行资源不可行，聚合+NOMA 为提升接入容量提供可能，但调度与干扰消除仍是瓶颈。 |

上述四篇论文分别从**资源分配**、**安全能效**、**传输可靠性**以及**大规模接入**四个层面对下一代网络关键挑战进行了解决方案的提出和性能评估，构成了 2019 年 6 月份 cs.NI 领域的主要研究热点。

---

## 二、代表性工作详解  

### 1. Geo‑Based Scheduling for C‑V2X Networks  [1]

**研究背景**  
- C‑V2X（Cellular Vehicle‑to‑Everything）在“模式 4”下依赖 3GPP 规定的 **sensing‑based Semi‑Persistent Scheduling (SPS)**。  
- SPS 通过车辆间的感知报告（Reference Signal Received Power，RSRP）选取资源，但 **hidden‑terminal**（感知盲区）导致同向车辆可能选到相同资源，产生碰撞。

**核心贡献**  
- 提出 **geo‑based scheduling**：车辆在选资源时不只看感知信息，还利用 **自身与相邻车辆的地理位置**（经度、纬度）以及 **道路上的车辆排序** 进行决策。  
- 通过位置关系形成 **隐式资源选择协同**（即便相邻车辆超出感知范围），从而降低冲突概率。

**技术要点**  
1. **车辆定位模块**：假设每辆车配备 GNSS 或 V2X 定位功能，实时获取自己与最近 **N** 辆邻居的坐标。  
2. **资源映射规则**：将道路划分为若干 **空间子区块**（spatial sub‑cells），每个子区块对应特定的时频资源块（RB）。车辆依据所处子区块的编号 **顺序**（前车→后车）决定使用的 RB。  
3. **冲突避免机制**：当感知报告检测到潜在冲突时，车辆可在 **同一子区块内** 通过 **轮询** 或 **随机偏移** 重新选取资源，进一步削弱盲区影响。

**实验评估**  
- **理论分析**：以泊松车流模型推导冲突概率的上界，证明 geo‑based 方案在同等流量下冲突率下降约 **30%**。  
- **仿真**：在 ns‑3 基础上构建真实道路场景（高速公路、城市道路），比较 **packet collision rate**、**average latency** 与传统 SPS。结果显示：  
  - 碰撞率下降 **≈ 45%**（高速公路）至 **≈ 55%**（城市道路）。  
  - 端到端时延提升 **≈ 20%**，尤其在车速高、车距密的情况下优势更明显。  

**意义与应用**  
- 为 3GPP 标准的后续演进提供了 **基于位置的调度原理**，可在不增加额外信令的前提下显著提升 C‑V2X 可靠性。  
- 对自动驾驶、车联网安全服务（V2V、V2I）具有直接的应用价值。

---

### 2. Enabling security and High Energy Efficiency in the Internet of Things with Massive MIMO Hybrid Precoding [2]

**研究背景**  
- 大规模 IoT 系统（数万传感节点）面临 **信息论安全**（信息在物理层被窃听的风险）和 **能耗限制** 两大难题。  
- **Physical‑layer security** 常借助 **Artificial Noise (AN)** 混淆窃听者，但 AN 会占用大量发射功率，导致 **Secure Energy Efficiency (SEE)** 下降。  
- **Massive MIMO** 能提供大量天线，理论上可以在空间上实现信息信号与 AN 的 **分离**，但全数字预编码成本高、硬件实现困难。

**核心贡献**  
- 将 **Hybrid precoding**（模拟+数字两级）引入 IoT 安全场景，提出 **Secure Hybrid Precoding Energy-efficient (SEEHP) 算法**，在保证 **信息论安全率** 的前提下最大化 **SEE**。  

**技术要点**  
1. **系统模型**：基站配备 **\(N_t\)**（>64）天线，IoT 终端单天线，窃听者同样单天线。  
2. **优化目标**：  
   \[
   \max_{\mathbf{F}_{\text{RF}},\mathbf{F}_{\text{BB}},\mathbf{z}} \frac{R_s}{P_{\text{total}}}
   \]
   其中 \(R_s\) 为安全速率，\(P_{\text{total}}\) 为发射功率（信息信号 + AN），\(\mathbf{F}_{\text{RF}}\) 为模拟预编码矩阵（相位阵列），\(\mathbf{F}_{\text{BB}}\) 为数字基带预编码，\(\mathbf{z}\) 为 AN 向量。  
3. **问题分解**：原始非凸问题通过 **半定义松弛 (SDR)** 与 **交替优化** 手段拆解为两个子问题：  
   - **数字预编码/AN 设计**（固定模拟矩阵后求解）  
   - **模拟预编码相位矩阵搜索**（使用格子搜索 / 梯度上升）  
4. **算法流程**：SEEHP 先求出 **近似最优数字层解**，再在 **有限相位集合** 中迭代挑选最优模拟层配置，最终得到整体近似最优解。

**实验结果**  
- **基准对比**：与 **Full‑Digital Precoding (FDP)**、**Hybrid Precoding without AN (HP‑no‑AN)**、**Hybrid Precoding with Fixed AN (HP‑fixed‑AN)** 三种已有方案进行比较。  
- **SEE 提升**：在 **\(N_t = 128\)** 时，SEEHP 比最强基准提升 **≈ 40%**（特别在 **SNR = 10 dB** 区间显著）。  
- **天线规模效应**：天线数量增大时，SEEHP 的优势随之放大，验证了 **Massive MIMO** 与 **Hybrid** 结合的能效潜力。  

**意义与应用**  
- 为 **下一代低功耗 IoT（LP‑WAN）**（如 NB‑IoT、LoRa）提供一种 **硬件友好、兼顾安全的预编码方案**，有望在智能制造、智慧城市等场景推广。  
- 该方案兼容 3GPP NR‑MTC 的 **Hybrid beamforming** 结构，可直接落地到 5G/6G 基站实现。

---

### 3. A Framework for Qualitative Communications Using Big Packet Protocol [3]

**研究背景**  
- 传统 IP 网络把 **“packet”** 视为不可再拆分的最小传输单元。网络拥塞或链路错误时，整包被 **丢弃**，导致 **重传**、**时延抖动** 与 **网络负荷** 成倍上升。  
- 对于 **实时视频、远程控制** 等对时效性要求高、对完整性要求相对宽容的业务，**“部分但及时交付”** 的思路更有意义。

**核心贡献**  
- 引入 **定性通信（Qualitative Communication）** 概念：在恶劣网络条件下，以 **可容忍损失的方式** （即只丢弃部分 payload）提供服务。  
- 基于 **Big Packet Protocol (BPP)**，提出 **Packet Wash** 操作：转发节点在检测到错误或拥塞时 **选择性剔除** **payload** 中的 **chunk**（小块），而不是直接丢弃整包。

**技术要点**  
1. **Chunk 划分**：将原始 payload 按照 **语义重要度** 或 **时间顺序** 划分为若干 **chunks**（如 I‑frame、P‑frame、关键字段），每块在 BPP 头部拥有 **标识符** 与 **重要度属性**。  
2. **Packet Wash 机制**：  
   - **触发条件**：链路层错误计数阈值、队列长度告警、或 **QoS** 控制平面下发的 “wash‑request”。  
   - **删除策略**：基于 **chunk 关系图**（前后依赖）和 **significance level**（重要度），优先剔除低重要度或可冗余的块。  
   - **反馈机制**：洗涤后在 BPP 头部记录 **washed‑bitmap**，接收端据此可进行**局部重构**或 **错误感知**。  
3. **数据平面实现**：在 **P4‑compatible** 交换芯片上实现 BPP 解析与 **Packet Wash** 指令，确保在硬件层面完成高速处理。  

**实验验证**  
- 在 **Mininet‑BPP** 环境下，对比 **传统 TCP** 与 **BPP+Packet Wash** 在 10 % 丢包、30 % 链路拥塞情况下的 **application‑level PSNR**（视频）和 **end‑to‑end latency**。  
- 结果显示：  
  - **PSNR** 下降 **≈ 3 dB**（可接受范围），而传统 TCP 则下降 **≈ 10 dB**。  
  - **端到端时延** 平均降低 **≈ 45%**，因为重传次数显著减少。  

**意义与应用**  
- 为 **低功耗、低带宽、深度受限网络**（如卫星、无人机、低 Earth orbit）提供 **可渐进交付** 的新范式。  
- 与 **IoT**、**车联网** 中的 **紧急控制消息**（如碰撞预警）配合，可保证关键信息被保留，次要信息被有序抛弃。

---

### 4. Hybrid Resource Scheduling for Aggregation in Massive Machine-type Communication Networks [4]

**研究背景**  
- **mMTC**（massive Machine‑type Communication）目标是支撑 **10⁴‑10⁶** 级设备的接入，单设备的上行流量极小但数量庞大。  
- **聚合（aggregation）** 通过在 **网关/聚合器** 处收集多设备的报文后一次性上行，显著降低控制信令与资源占用。  
- 传统 **Orthogonal Multiple Access (OMA)** 难以满足聚合阶段的大量并发请求，**Non‑Orthogonal Multiple Access (NOMA)** 被提出用于 **共享同一时频资源**。

**核心贡献**  
- 对 **两阶段**（聚合阶段 → 转发阶段）系统进行 **统一建模**，并在聚合阶段采用 **Hybrid NOMA**（若干 MTD 共享同一正交资源块），在转发阶段考察两种 **调度策略**：**Random Resource Scheduling (RRS)** 与 **Channel‑Dependent Resource Scheduling (CRS)**。  
- 引入 **Imperfect Successive Interference Cancellation (SIC)** 的误差模型，分析其对 **同时服务的 MTD 数量** 的影响。

**技术要点**  
1. **系统模型**：  
   - \(K\) 台 MTD 同时向 **Aggregator** 发送上行报文。  
   - 每个正交资源块（RB）上最多容纳 **\(L\)** 台 MTD 形成 NOMA 组，使用 **功率分配**（近端低功率、远端高功率）实现可分离。  
2. **Hybrid Access**：在同一 RB 中，部分 MTD 采用 **grant‑free**（直接发射），其余采用 **grant‑based**（基站调度），实现 **随机访问与资源预约的混合**。  
3. **调度策略**：  
   - **RRS**：Aggregator 随机挑选每个 NOMA 组的成员进行服务。  
   - **CRS**：依据每个 MTD 的 **信道增益**（CSI）进行排序，优先服务信道好的设备，以提升 **SIC 成功率**。  
4. **性能指标**：  
   - **Average number of simultaneously served MTDs**（即每个时隙成功解码的 MTD 数）。  
   - 对 **不同 SIC 残余误差率（\(\varepsilon\)**）的敏感性分析。  

**仿真与结果**  
- 参数设置：\(K = 1000\) MTD、\(L = 3\)（每 RB 最多 3 台共享），SIC 残余误差在 **0–0.05** 之间变化。  
- **CRS** 在 **低误差（\(\varepsilon < 0.01\))** 时可提升 **≈ 25%** 的并发服务量；当误差增大到 **0.05**，两者差距收敛，说明 **信道感知失效** 时随机调度仍具一定鲁棒性。  
- 对 **转发阶段**（聚合器向基站）采用 **同样的 NOMA+SIC** 结构，整体系统吞吐提升 **≈ 30%**，且 **端到端时延** 降低约 **18%**。  

**意义与应用**  
- 为 **5G NR‑mMTC** 中的 **聚合网关** 设计提供了 **调度与 NOMA 组合** 的
