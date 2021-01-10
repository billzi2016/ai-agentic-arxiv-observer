# 2021-01-06 · cs.IT · Part 1/1

> 论文数：6 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑01‑06 cs.IT 每日研究动态报告**  
（共计 6 篇论文，涵盖 UAV 通信、认知无线、毫米波‑NOMA、媒体基调制、浅海声学‑OFDM、联邦学习等前沿方向）

---

## Ⅰ. 当日热点技术概览

| 热点方向 | 关键技术关键词 | 代表性论文数量 |
|----------|----------------|-----------------|
| 空天地协同与干扰抑制 | Cellular‑connected UAV、Aerial‑Ground Interference、Hybrid Beamforming、Statistical CSI | 2（[1]、[4]） |
| 新型调制与检测算法 | Media‑Based Modulation (MBM)、Massive‑MIMO、Iterative Interference Cancellation | 1（[3]） |
| 能量‑信息共存的认知网络 | Cognitive Radio、Hybrid‑SWIPT、Amplify‑and‑Forward、Particle Swarm Optimization | 1（[2]） |
| 高频‑毫米波多址技术 | mmWave、MIMO‑NOMA、Max‑Min Fairness、Zero‑Forcing、SLNR | 1（[4]） |
| 水声通信与频谱效率 | Underwater Acoustic (UWA)、OFDM、Inter‑Channel Interference (ICI)、Stochastic Geometry | 1（[5]） |
| 联邦学习的通信可靠性 | Federated Learning (FL)、Noisy Uplink/Downlink、Convergence Analysis、Transmit Power Control、Diversity Combining | 1（[6]） |

> **科普提示**：在 5G/6G 时代，**干扰**是决定系统容量的关键瓶颈；**能量收集**（SWIPT）让终端在传输信息的同时自给自足；**新型调制**（如 MBM）通过改变传播通道本身来承载信息，突破了传统调制的频谱上限；**联邦学习**则把模型训练搬到终端侧，通信质量直接影响学习收敛。

---

## �Ⅱ. 代表性工作细分与共性分析

### 1. 空天地协同与干扰抑制  （[1] & [4]）

**共性**  
- **干扰是核心挑战**：两篇论文均指出 **Aerial‑Ground Interference**（[1]）或 **Inter‑Cluster / Inter‑User Interference**（[4]）在高频/高空场景下显著放大。  
- **采用统计或感知信息**：利用 **Statistical CSI**（[4]）或 UAV/关闭基站的 **sensing capability**（[1]）进行干预，避免对全局精确 CSI 的依赖。  
- **追求光谱效率 + 公平性**：二者均在 **Spectral Efficiency** 的基础上加入 **fairness（max‑min）** 或 **用户公平** 的约束。

**细化论文贡献**

| 论文 | 研究场景 | 关键方法 | 实验/仿真重点 | 主要结论 |
|------|----------|----------|---------------|----------|
| **[1] Aerial‑Ground Interference Mitigation for Cellular‑Connected UAV** | UAV 作为空中 UE 接入现有蜂窝网络 | - 利用 UAV 自身的 **sensing**（如位置、视线）<br>- 动员 **inactive BS**（暂时关闭的基站）进行 **干扰消除/协同波束** | 通过系统级仿真比较 **传统 terrestrial‑interference mitigation** 与提出方案的 **频谱效率提升** | 在同等网络负载下，提出方案可实现 **显著的频谱效率提升**（数倍）并有效降低对地面 UE 的干扰 |
| **[4] Statistical CSI Based Hybrid mmWave MIMO‑NOMA with Max‑Min Fairness** | mmWave + NOMA 多用户系统（5G+） | - 基于 **Statistical CSI** 的 **用户分组** 与 **混合波束成形**（模拟/数字两级）<br>- 两种数字波束方案： **Zero‑Forcing (ZF)** 与 **SLNR**<br>- **Quadratic Transform (QT)** + **二分查找** 用于功率分配的求解 | 在不同 **用户数、天线规模、信噪比** 条件下，比较 **ZF / SLNR** 与已有算法（如传统全 CSI 方案）的 **公平性（max‑min）** 与 **吞吐量** | 提出的 **SCSI‑based** 混合波束在 **用户公平性** 上优于基于全 CSI 的方案，且无需实时获取完整信道信息，降低信道估计开销 |

> **技术亮点**：  
> - **[1]** 把 **“关闭基站”** 视作可利用的干扰源，创新性地将网络资源的“空闲”转化为干扰抑制手段。  
> - **[4]** 首次在 **mmWave‑NOMA** 场景下引入 **统计 CSI** 与 **SLNR** 结合的数字波束设计，突破了对精确 CSI 的强依赖。

### 2. 媒体基调制 (MBM) 与低复杂度检测  （[3]）

**核心挑战**：MBM 在提升 **spectral efficiency** 的同时，引入 **大量的镜像激活模式（MAP）**，导致接收端的 **检测维度指数增长**。

**创新点**  

| 方法 | 核心思路 | 复杂度/性能权衡 |
|------|----------|----------------|
| **MAP‑selection based Modified Iterative Sequential Detection (MISD)** | 先在所有可能的 MAP 中挑选**最有利的**一个，再检测对应的调制符号；每一步都进行可靠性校验后再更新 | 与传统全搜索相比 **复杂度降低**（仅需评估少量 MAP），而误码率几乎保持不变 |
| **K‑MAP‑IIC (K‑favorable MAP Search based Iterative Interference Cancellation)** | 引入 **K‑favorability** 选择规则，保留前 K 大概率 MAP 进行 **迭代干扰消除**，随后采用 **greedy update** 逐用户检测 | 在 **K** 较小（如 2‑4）时实现 **接近最优** 的误码性能，同时复杂度仅为全 MAP 搜索的 **1/K** 量级 |

**实验验证**：基于 **massive‑MIMO** 仿真平台（用户数 8‑16、天线数 64‑128），两算法分别在 **BER‑SNR** 曲线中显著优于已有的 **ML‑based** 检测和 **OMP** 类稀疏恢复方案，且计算时间降低 30‑50%。

### 3. 认知无线网络 + Hybrid‑SWIPT  （[2]）

**系统概貌**  
- **双向覆盖（Bidirectional Overlay）**：两主用户（PUs）与两次用户（SUs）形成 **四相位** 的 **信息 + 能量传输** 循环。  
- **Hybrid‑SWIPT**：在每个相位中同时使用 **Power‑Splitting** 与 **Time‑Switching** 两种能量收集方式，实现 **非线性** 能量收集模型（更贴合实际能量转换特性）。  
- **中继增益**：SUs 采用 **Amplify‑and‑Forward (AF)** 为 PUs 提供 **双向中继**，PUs 使用 **Selection Combining (SC)** 合并来自不同 SUs 的信号。

**理论贡献**  

| 项目 | 内容 |
|------|------|
| **闭式 Outage Probability** | 在 **Nakagami‑m** 衰落下推导 **主/次链路** 的精确中断概率公式，兼顾 **能量收集** 与 **信息传输** 两端。 |
| **吞吐量 & 能效分析** | 基于上述概率，给出 **系统吞吐** 与 **能源效率** 随 **频谱共享因子** 与 **SWIPT 参数**（功率分割比例、时间比例）的函数关系。 |
| **参数优化** | 使用 **Particle Swarm Optimization (PSO)** 在 **多维非凸** 参数空间（频谱共享、SWIPT 参数）中搜索，使 **系统吞吐** 与 **能效** 同时最大化。 |
| **数值验证** | 通过 Monte‑Carlo 仿真验证理论推导，并展示 **PSO 优化** 相比随机搜索提升 15‑25% 的系统性能。 |

### 4. 浅海水声 OFDM 与 ICI 影响  （[5]）

**研究动机**：水声信道的 **多径扩展** 与 **水面/海底散射** 产生 **高时变多普勒**，导致 **相邻子载波间的 ICI** 严重下降 **UWA‑OFDM** 的 **容量**。

**建模与仿真**  

| 步骤 | 关键要素 |
|------|----------|
| **Stochastic Geometry‑based Channel** | 将 **水面湍流** 与 **底部粗糙度** 通过随机过程建模，得到 **宽带时变冲击响应**。 |
| **SINR 计算** | 基于 **仿真信道** 与 **子载波间 ICI 系数** 构造 **Signal‑to‑Interference‑plus‑Noise Ratio (SINR)**，随后求得 **Shannon 容量**。 |
| **参数敏感性分析** | 改变 **子载波间隔、系统带宽、OFDM 符号时长**，以及不同 **Doppler 频率**（0‑30 Hz）来评估对 **容量** 的影响。 |

**主要发现**  

- 当 **子载波间隔** 过窄（< 1 kHz）时，**ICI** 主导 SINR，容量下降 30‑40%。  
- 增加 **带宽** 并不一定提升容量，若 **Doppler** 较大，ICI 随之增长，收益抵消。  
- 合理选取 **符号时长**（如 100 ms）可在保持 **时频资源** 的同时抑制 ICI，提升 **有效容量**。

### 5. 联邦学习在噪声信道下的收敛性  （[6]）

**研究问题**：在 **上下行均存在误码/噪声** 的实际无线网络中，**Federated Learning (FL)** 是否仍能保持原有的 **O(1/T)** 收敛速率？

**理论分析**  

| 场景 | 关键假设 & 结果 |
|------|----------------|
| **全/部分客户端参与** | 对 **FedAvg** 的更新公式加入 **上/下行 SNR** 项，推导 **收敛条件**：若 **直接模型传输** 的 SNR 随轮数 **t** 按 **O(t²)** 递增，则误差不因通信噪声放大。 |
| **模型差分（Model Differential）传输** | 对 **差分**（即 Δw）进行编码，可让 **SNR** 保持 **常数**（不随 t 增），仍可维持 **O(1/T)** 速率。 |
| **非 IID 本地数据** | 通过 **梯度噪声** 与 **通信噪声** 的叠加分析，得到 **噪声上限** 条件，同样满足上述 SNR 要求即可。 |

**设计示例**  

- **Transmit Power Control**：依据轮次 **t** 动态提升功率，使 **SNR ∝ t²**，实现理论条件。  
- **Diversity Combining**（如 **MRC**）：在收端使用多天线或多路径组合提高有效 SNR，亦能保持常数 SNR 条件。

**实验验证**：在 **MNIST**、**CIFAR‑10** 与真实 **金融预测** 任务上，分别比较 **理想通道**、**固定 SNR**、**动力 SNR** 与 **差分传输** 四种方案。结果显示，**差分 + 多样性** 方案在 **10‑20%** 的功率预算下即可接近理想收敛曲线，而 **固定低 SNR** 则显著拖慢收敛。

---

## Ⅲ. 创新方法亮点汇总

| 方向 | 创新点 | 对该领域的潜在推动作用 |
|------|--------|------------------------|
| **UAV 干扰抑制** | 利用 **inactive BS** 进行 “干扰源‑协同消除”<br>融合 **UAV 端感知** 与网络层干预 | 为 **空天地一体化** 网络提供低成本、可扩展的干扰治理思路，降低对全网 CSI 的依赖。 |
| **统计 CSI‑Hybrid Beamforming** | **SCSI‑驱动** 的 **两级波束**（模拟+数字）+ **SLNR** 设计<br>采用 **Quadratic Transform + Bisection** 解决非凸功率分配 | 为 **mmWave‑NOMA** 在**大规模天线**场景下实现 **公平性** 提供可实现的算法框架。 |
| **MBM 检测** | **MAP‑selection + K‑MAP‑IIC** 两阶迭代，结合 **可靠性检查** 与 **贪心更新** | 将 **MBM** 向 **实际 massive‑MIMO** 终端靠拢，降低检测复杂度的关键一步。 |
| **Hybrid‑SWIPT 认知网络** | **非线性能量收集模型** + **PSO 参数优化** 在 **双向叠加** 系统中的统一分析 | 为 **能量自供** 的 **认知共享** 场景提供 **闭式中断概率** 与 **全局性能优化** 方法。 |
| **UWA‑OFDM ICI 分析** | 基于 **随机几何** 的 **双向非平稳信道模型**，系统化 **SINR‑容量** 评估 | 为 **海底物联网** 与 **声学监测** 系统提供 **参数选型** 的科学依据。 |
| **FL 噪声通道收敛** | “**Flying under the radar**” 原理：**通信噪声** 只要不主导 **SGD 本身噪声** 即可<br>两种实现：**功率递增** 与 **差分传输 + 多样性** | 为 **无线边缘 AI** 在 **低功耗、噪声环境**（如 LoRa、NB‑IoT）提供 **可操作的收敛保障**。 |

---

## Ⅳ. 值得关注的研究趋势与前瞻

1. **从全 CSI 向统计/感知 CSI 迁移**  
   - 受限于 mmWave、UAV 高移动性，**精准 CSI** 难以实时获取。本文中 **[1]、[4]** 已展示基于 **统计或感知信息** 的干扰抑制与波束设计已经能够取得可观的性能提升。未来可能出现 **机器学习驱动的统计 CSI 预测** 与 **自组织干扰管理**。

2. **能量‑信息共存的多层网络**  
   - **Hybrid‑SWIPT**（[2]）与 **UAV**（[1]）在同一网络内的潜在组合值得探索：无人机本身可以充当 **能量收集节点**，并利用 **空中感知** 完成频谱共享与协作中继。

3. **调制层面的“空间自由度”利用**  
   - **Media‑Based Modulation**（[3]）通过改变 **RF 镜像激活状态** 来扩展信号空间，预示着未来无线系统可能把 **硬件可配置
