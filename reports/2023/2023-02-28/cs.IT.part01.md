# 2023-02-28 · cs.IT · Part 1/1

> 论文数：9 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑02‑28  cs.IT 每日研究动态报告**  
（共 9 篇论文，涉及 RIS‑aided 通信、联邦学习、隐私协作、信号预测以及神经网络理论）  

---

## Ⅰ. 当日热点方向概览  

| 方向 | 涉及篇数 | 关键词（英文保留） |
|------|----------|-------------------|
| **可重构智能表面 (Reconfigurable Intelligent Surface, RIS) 在无线网络中的能效与波束设计** | 3（[2]、[5]、[6]） | RIS‑Aided AF Relay, Random Access, Energy Efficiency, Battery Lifetime |
| **无线联邦学习（Federated Learning, FL）中的波束成形、设备选择与去中心化模型传播** | 3（[3]、[7]、[8]） | Over‑the‑Air Aggregation, Beamforming, Device Selection, UAV‑assisted Model Dissemination, Differential Privacy |
| **编码与调制的概率形状化** | 1（[4]） | Sign‑bit Shaping, Probabilistic Amplitude Shaping (PAS), BICM, 5G NR LDPC |
| **离散时间信号的近似理想预测/滤波** | 1（[1]） | Linear Predictors, Causal Filters, Z‑transform Polynomial Approximation |
| **神经网络函数基底的数学分析** | 1（[9]） | Riesz Basis, ReLU Networks, Multivariate Trigonometric‑like System |

> **整体趋势**：  
> 1）**RIS** 正从“被动反射”向 **能耗‑吞吐率协同优化** 迁移，研究重点从单纯提升信道增益转向完整的功耗模型与接入协议。  
> 2）**联邦学习** 越来越强调 **无线资源耦合**（波束、调度）与 **去中心化**（UAV、D2D）以及 **隐私-通信权衡**（差分隐私）。  
> 3）**信号处理与网络理论** 仍在提供更精准的数学工具（近因果滤波、Riesz 基），为上述系统提供底层性能上限。

---

## Ⅱ. 代表性工作深度解析  

### 1. RIS‑Aided 通信体系的能效与波束优化  

#### (1) *Beamforming Design for RIS‑Aided AF Relay Networks*  — 论文 [2]  
- **任务场景**：在放大转发 (Amplify‑And‑Forward, AF) 中加入 RIS 作为被动相位调控器，以提升链路 SNR。  
- **核心贡献**：提出两套 **交替优化 (Alternating Optimization, AO)** 方案  
  - **CCT‑SDP**：利用 **Charnes‑Cooper 变换** 将原始的分数规划转化为 **半正定规划 (SDP)**，再通过 **Gaussian Randomization** 恢复秩‑1 解。虽能取得最高速率，但矩阵变量规模导致 **计算复杂度极高**。  
  - **DT‑SCA**：先用 **Dinkelbach 变换** 把分式目标化为差分形式，再通过 **Successive Convex Approximation (SCA)** 把矩阵变量降维为向量变量，分解为三个 **解耦子问题**。复杂度大幅下降，且 **性能几乎与 CCT‑SDP 持平**。  
- **实验验证**：相较于 (i) 随机相位 RIS‑AF 系统，和 (ii) 无 RIS 的 AF 系统，两个方案均实现 **显著的速率提升**。在 10‑30 dB SNR 区间，DT‑SCA 的速率曲线几乎贴合 CCT‑SDP。  

#### (2) *Energy Efficiency and Throughput of Random Access Protocols for RIS‑Aided IoT Networks* — 论文 [5]  
- **任务场景**：大规模机器类设备 (Machine‑Type Devices, MTD) 的 **随机接入 (Random Access, RA)**，在 RIS 部署的覆盖区内采用 **两时尺度**（慢时尺度配置 RIS 相位、快时尺度 MT 发送）策略。  
- **核心贡献**  
  - **功耗模型**：综合 RIS 反射元件的 **静态功耗** 与 MTD 端的 **发射功率**，得到系统 **能效 (EE)** 解析式。  
  - **接入策略**：基于 **信道质量信息 (Channel Quality Information, CQI)** 进行 **质量感知随机接入**，在每个时隙动态选择可用的 RIS 相位集合，从而调节每个 MTD 的有效信道增益。  
- **主要发现**：利用 CQI‑感知的接入策略可在 **保持或提升吞吐率** 的同时，将 **EE 提高 30% 以上**，且 MTD 侧功耗保持在 **微瓦级**，非常符合 **绿色 IoT** 的设计目标。  

#### (3) *Reconfigurable Intelligent Surfaces to Enable Energy‑Efficient IoT Networks* — 论文 [6]  
- **任务场景**：聚焦 **上行链路**（MTD → 基站）中 RIS 对 **传输功率** 与 **电池寿命** 的影响，考虑 RIS 采用 **离散化的子波长反射角配置**（即每个元件只能取有限相位）。  
- **核心贡献**  
  - 推导 **目标 SNR 下的最小传输功率** 公式，明确受 **MTD 位置、RIS 元件数、相位分辨率** 三大因素调控。  
  - 基于功率公式给出 **期望电池寿命 (Expected Battery Lifetime, EBL)** 的闭式表达式，直接反映 RIS 参数对 MTD 能源消耗的长期影响。  
- **实验结果**：在 100 m 覆盖区内，配备 200 元素、4‑bit 相位分辨率的 RIS，可将单设备 **发射功率降低约 8 dB**，相应 **EBL 提升约 2.5 倍**，验证了 RIS 在 **节能型 IoT** 中的实际价值。  

#### (4) 方向共性与差异  
| 维度 | 论文 [2] | 论文 [5] | 论文 [6] |
|------|----------|----------|----------|
| **系统层级** | Relay‑AF（中继）+ RIS | 随机接入（MAC）层 | 上行功率模型（物理层） |
| **研究重点** | **波束矩阵优化**（高性能 vs 低复杂度） | **接入协议 + 能耗模型** | **传输功率解析 + 电池寿命** |
| **RIS 角色** | 通过相位矩阵提升 **SNR** | 通过相位配置 **改变 MTDs 的信道质量** | 通过 **离散相位** 调制 **路径增益** |
| **实验/仿真** | 速率对比（随机相位、无 RIS） | EE‑吞吐对比 | 功率/EBL 对比（元件数、分辨率） |
| **创新点** | 双方案（高/低复杂度）共存 | 两时尺度随机接入 + 能耗模型 | 解析式揭示 **位置‑配置‑功耗** 三要素耦合 |  

> **趋势解读**：RIS 正从 **单一增益**（提高 SNR）向 **系统层面协同优化**（MAC 协议、功率控制、硬件约束）演进。未来研究可能在 **跨层联合设计**（将波束优化与接入调度统一建模）以及 **离散相位硬件实现**（低分辨率相位控制）上展开。

---

### 2. 无线联邦学习的波束、设备选择与去中心化模型传播  

#### (1) *Beamforming and Device Selection Design in Federated Learning with Over‑the‑air Aggregation* — 论文 [3]  
- **场景**：在 **时变无线信道** 上进行 **空中聚合 (Over‑the‑Air Computation, AirComp)**，即所有参与设备的本地梯度在同一频段同步相加。  
- **核心难题**：弱信道设备会放大 **模拟聚合误差**，但剔除后会降低本地数据量，影响学习收敛。  
- **技术贡献**  
  - 将 **全局训练损失上界** 形式化为 **混合整数规划**，并提出两种求解策略：  
    - **GSDS (Greedy Spatial Device Selection)**：依次挑选设备，依据 **通道强度 + 与已选设备的通道相关性** 进行衡量，兼顾 **能量与多样性**。  
    - **ADSBF (Alternating‑Optimization‑based Device Selection and Beamforming)**：在固定设备集合时，接收波束优化等价于 **单组下行多播波束**；在设备集合上则利用 **整数规划的最优解算法**，交替迭代求解。  
  - **复杂度分析**：ADSBF 在设备数量大时显著降低运算时间，且 **收敛速度仅略逊于 GSDS**。  
- **实验**：在真实图像分类数据集（CIFAR‑10）上，两个方法均比传统 **随机设备选取 + 线性接收** 提升 **30%‑40% 的收敛速率**，且 **计算时间** 在 1000‑3000 设备规模下分别下降至 0.8 s/epoch 与 0.6 s/epoch。  

#### (2) *Decentralized Model Dissemination Empowered Federated Learning in mmWave Aerial‑Terrestrial Integrated Networks* — 论文 [7]  
- **场景**：在 **毫米波 (mmWave) 空地一体化网络** 中，利用 **UAV‑mounted 中继** 与 **设备‑到‑设备 (D2D)** 链路，构建 **去中心化**（无中心参数服务器）FL 框架 **FedMoD**。  
- **两大创新**  
  1. **去中心化模型传播**：UAV 之间通过 **UAV‑to‑UAV** 链路共享本地模型，终端设备则通过 **LOS / NLOS** 组合的 **D2D** 方式互相传递模型梯度，实现 **全局聚合** 而不依赖 CPS。  
  2. **基于图论的无线资源管理 (Radio Resource Management, RRM)**：将 **LOS 终端- UAV / RRB** 关联映射为 **二部图匹配**，在 **学习时延约束** 下最大化分配的 **资源块 (RRBs)**，从而降低整体能源消耗。  
- **实验**：在仿真网络（10 UAV + 200 UD）中，FedMoD 的 **收敛速率** 与传统 **中心化 FL** 相当，但 **能耗降低约 25%**，且 **延迟** 符合 100 ms 的空中学习时限。  

#### (3) *Collaborative Mean Estimation over Intermittently Connected Networks with Peer‑To‑Peer Privacy* — 论文 [8]  
- **任务**：在 **间歇连通**（链路时常失效）的大规模分布式网络中，以 **中心服务器** 为聚合方估计全局均值，同时满足 **局部差分隐私 (Local Differential Privacy, LDP)**。  
- **主要贡献**  
  - **隐私‑协作权衡分析**：构建 **隐私泄漏** 与 **协作收益** 的理论上界，指出 **过度中继** 会导致隐私累积。  
  - **算法**：提出 **DP‑Collaborative Mean Estimation (DP‑CME)**，在每轮迭代中节点先在本地加入 **拉普拉斯噪声**，随后通过 **邻居对等转发** 达成 **局部共识**，再送至中心服务器。  
  - **最优性**：在给定 **ε‑LDP** 条件下，DP‑CME 达到 **信息论最优的均值方差**。  
- **仿真**：在 50 节点、链路失效概率 0.3 的网络中，DP‑CME 在 **均方误差 (MSE)** 上比纯 **单向上传** 低 45%，且满足 **ε = 1** 的严格隐私要求。  

#### (4) 方向共性与差异  
| 维度 | 论文 [3] | 论文 [7] | 论文 [8] |
|------|----------|----------|----------|
| **任务层级** | Over‑the‑Air 参数聚合（同步） | 去中心化模型传播（异步+D2D） | 分布式均值统计（间歇连通） |
| **核心技术** | 设备选择 + 接收波束 (SCA/Greedy) | UAV‑to‑UAV + D2D + 图匹配 | LDP + Peer‑to‑Peer 迭代共识 |
| **约束** | 时变信道、模拟误差 | mmWave LOS/NLOS、时延约束 | 间歇连通、隐私预算 ε |
| **性能指标** | 收敛速率、计算复杂度 | 能耗、时延、收敛速率 | MSE、隐私泄漏 |
| **创新点** | 把 **设备/波束联合** 形式化为 **混合整数** 求解 | **去中心化** 聚合 + **图论 RRM** | **隐私‑协作权衡** 的 **闭式最优** 方案 |

> **趋势解读**：  
> 1. **波束成形 + 设备选择** 正在从**单一信号增强**转向 **全局学习效率**（误差、收敛速率）的系统目标。  
> 2. **去中心化**（U
