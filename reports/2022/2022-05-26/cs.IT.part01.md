# 2022-05-26 · cs.IT · Part 1/1

> 论文数：11 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑05‑26 cs.IT 每日研究动态报告**  
（共 11 篇论文，全部基于提供的标题与摘要撰写，未加入任何猜测或未出现的内容）

---

## 一、热点方向概览

| 方向 | 代表性论文 | 研究核心 | 主要贡献 |
|------|-----------|----------|----------|
| **编码理论与可靠存储** | 1. New Explicit Good Linear Sum‑Rank‑Metric Codes  <br>7. Sub‑Rate Linear Network Coding <br>8. Optimal Repair/Access MDS Array Codes with Multiple Repair Degrees <br>11. On the Construction of New Toric Quantum Codes and Quantum Burst‑Error Correcting Codes | 新型线性码、网络编码、分布式存储修复、量子纠错 | ① 三种显式构造的线性 **Sum‑Rank‑Metric** 码，突破已有最小距离界限；<br>② **Sub‑Rate** 编码概念，使得低流量汇点也能解码局部信息；<br>③ 提出通用的 **多修复度 MDS** 数组码构造，显著降低子分包水平；<br>④ 基于 **循环码** 的 **Toric Quantum Code** 族及其交织技术，实现更高码率和突发错误纠正能力。 |
| **可重构智能表面（RIS）在新场景的应用** | 2. Hybrid Spherical‑ and Planar‑Wave Channel Modeling and Estimation for Terahertz Integrated UM‑MIMO and IRS Systems <br>3. Coverage Probability Analysis of RIS‑Assisted High‑Speed Train Communications <br>5. Ergodic Achievable Rate Maximization of RIS‑assisted Millimeter‑Wave MIMO‑OFDM Communication Systems | THz UM‑MIMO+IRS、 高速列车、 mmWave MIMO‑OFDM | ① 提出 **HSPM**（Hybrid Spherical‑ and Planar‑Wave Model）捕获近/远场混合传播，配合 **SSE** 与 **DSE** 两种压缩感知信道估计算法，显著降低估计误差；<br>② 解析 RIS 辅助下高速列车的 **覆盖概率**，给出闭式表达并量化功率、SNR 阈值、基站‑RIS 距离等关键参数的影响；<br>③ 在仅拥有统计 CSI 条件下，利用 **Riemannian 共轭梯度** 优化 RIS 反射系数，配合 **空间‑频率水填充** 设计发射协方差矩阵，实现宽频段 mmWave MIMO‑OFDM 系统的 **长期可达率** 最大化。 |
| **高频/超大规模天线系统** | 2.（同上） | THz 频段的 **UM‑MIMO + IRS** 集成 | 在 0.1‑10 THz 频段构建 **近场/远场混合波前模型**，并证明该模型的容量与精确球面波模型的偏差仅为 $5\times10^{-4}$ bits/s/Hz（256 天线阵列），为 6G 以上系统的系统级设计提供可靠依据。 |
| **频谱共享与网络空间随机几何** | 6. Stochastic Geometry Analysis of Spectrum Sharing Among Multiple Seller and Buyer Mobile Operators | 多运营商 **非正交频谱共享** | 采用 **泊松点过程** 建模基站/用户分布，推导 **downlink SINR 覆盖概率** 与 **平均速率** 的闭式表达式，并用数值实验验证 **最大干扰阈值** 对整体网络总和速率的调节作用。 |
| **信息论·多用户信道容量** | 10. On the separation of correlation‑assisted sum capacities of multiple access channels | 多发射机 **MAC** 的 **和容量** 计算与相关性辅助 | 给出基于 **非局部游戏** 的上界框架，可区分 **经典、量子、无信号**（no‑signalling）相关对和容量的提升；提出针对 **Lipschitz‑like** 函数的非凸优化算法，能够在 **准多项式** 时间内以固定精度计算任意二发射机 MAC 的和容量。 |
| **生成模型与多层AMP** | 9. Multi‑layer State Evolution Under Random Convolutional Design | **生成式神经网络先验** 的 **信号恢复** 理论 | 把 **随机卷积层** 与 **空间耦合感测矩阵** 关联，证明两者同属 **Gaussian** universality class；在此基础上严谨推导 **ML‑AMP**（Multi‑layer Approximate Message Passing） 的 **状态演化**，为实际卷积生成网络的恢复算法提供理论保障。 |

> **总体趋势**：  
> 1. **RIS** 正从传统室内/室外覆盖向 **高移动性（高速列车）** 与 **THz UM‑MIMO** 方向渗透，研究重点从 **硬件实现** 转向 **精细化信道模型** 与 **低复杂度估计算法**。  
> 2. **编码理论** 正在突破 **子包尺寸** 与 **多修复度** 的传统限制，既有 **经典线性码**（Sum‑Rank、MDS）也有 **量子码**（Toric）在存储/量子通信中的新应用。  
> 3. **随机几何** 与 **非凸优化** 成为 **频谱共享** 与 **多用户容量** 分析的核心工具，凸显系统层面 **资源协同** 与 **信息论极限** 的交叉研究热度。  
> 4. **生成式模型** 的理论分析正从全连接 Gaussian 权重拓展到更实际的 **卷积结构**，为计算成像、压缩感知等实际任务提供更可信的性能预测。

---

## 二、代表性工作详解

### 1. 编码理论与可靠存储
| 论文 | 关键概念 | 方法亮点 | 实验/分析 |
|------|----------|----------|-----------|
| **New Explicit Good Linear Sum‑Rank‑Metric Codes** | **Sum‑Rank Metric**（兼顾 Hamming 与 Rank 距离），**MSRD**（Maximum Sum‑Rank Distance） | ① 三种 **显式线性构造**，可在相同最小距离下得到更大码长；<br>② 在 **块大小 2×2**、字段 $q=2,3,4$ 的情况下，通过把已有最佳线性码嵌入得到 **更佳** 线性码；<br>③ 给出 **任意字段**、满足 **$n_i \ge \sum_{j>i} n_j^2$** 条件的 **通用 MSRD** 构造，无需限制块数 $t$ 与总维度 $N$。 | 在 **有限长度** 区域展示了大量比现有构造更大的码；在 **渐近** 情况下逼近 **Gilbert‑Varshamov‑like** 边界。 |
| **Sub‑Rate Linear Network Coding** | **Sub‑Rate Sink**（流量小于源码率的接收点） | 在 **线性网络编码** 框架下提出 **子速率编码/解码** 概念，证明了 **不削弱** 传统 LNC 接收点的最大可达率的前提下，低流量接收点仍能恢复 **部分** 信息。 | 建立了 **子速率接收点的可行性条件**（节点与网络结构必须满足的代数约束），为实际网络中 **异构需求** 提供理论依据。 |
| **Optimal Repair/Access MDS Array Codes with Multiple Repair Degrees** | **MDS**（Maximum Distance Separable）数组码，**Repair Degree $d$**（帮助节点数） | ① 提出 **通用转化方法**：把已有 **单修复度** MDS 码转化为 **多修复度** 码；<br>② 给出 **显式构造**，在同样 $(n,k)$ 参数下 **子分包水平**（sub‑packetization） **显著降低**（相较于 Ye‑Barg 方案）。 | 通过 **有限域** 上的显式构造示例，展示了 **所有节点** 均拥有 **最优访问**（optimal access）属性，且只需 **小字段** 即可实现。 |
| **On the Construction of New Toric Quantum Codes and Quantum Burst‑Error Correcting Codes** | **Toric Quantum Code**、**Quantum Interleaving**、**Burst‑Error** | ① 基于 **整数格 $\mathbb{Z}_q \times \mathbb{Z}_q$** 上的 **循环码**，构造 **无限族**（所有奇数 $q\ge5$）的 **Toric 量子码**；<br>② 提供 **平铺多边形**（polyomino）对应的 **格子镶嵌**，保证 **自对偶** 性质；<br>③ 设计 **量子交织**（interleaving）技术，使得 **码率** 与 **编码增益** 均优于 **Kitaev** 与 **Bombin‑Martin‑Delgado** 的经典方案，且可用于 **突发错误** 与 **有记忆通道**。 | 通过理论分析证明新码在 **对称信道** 中的 **误码率** 与 **码率** 超越现有方案；给出 **具体 $q$** 的 **多边形形状** 以供实际实现。 |

> **科普解读**：  
> - **Sum‑Rank‑Metric** 同时衡量符号错误（Hamming）和矩阵秩错误（Rank），适用于 **分布式存储** 中的多节点错误纠正。  
> - **子速率网络编码** 类似于在高速公路上为小车辆开设 **专用车道**，即使整体流量受限，仍然可以让部分车辆（信息）快速到达。  
> - **MDS 数组码** 是“**最优冗余**”的存储码，**多修复度** 让系统在节点失效时可以灵活选择 **不同数量** 的帮助节点进行恢复，降低了对特定节点的依赖。  
> - **Toric 量子码** 利用拓扑结构把错误映射到 **格子上的环**，交织技术相当于把信息“**穿针引线**”分散到更广阔的空间，从而抵御 **突发错误**。  

---

### 2. RIS 在新场景的建模、优化与性能评估

| 论文 | 研究场景 | 主要模型/算法 | 性能结论 |
|------|----------|----------------|----------|
| **Hybrid Spherical‑ and Planar‑Wave Channel Modeling and Estimation for Terahertz Integrated UM‑MIMO and IRS Systems** | **THz (0.1‑10 THz) UM‑MIMO + IRS**（6G 以上） | ① **HSPM**（Hybrid Spherical‑ and Planar‑Wave Model）捕捉 **近场**（球面波）与 **远场**（平面波）混合特性；<br>② **SSE**（Separate‑Side Estimation）与 **DSE**（Dictionary‑Shrinkage Estimation）两种 **压缩感知** 信道估计方案；<br>③ 采用 **256 天线** 的仿真验证模型精度。 | HSPM 产生的容量仅偏离基准球面波模型 $5\times10^{-4}$ bits/s/Hz；在噪声环境下 **DSE** 比 **SSE** 低 **0.8 dB** 的 NMSE，表现更稳健。 |
| **Coverage Probability Analysis of RIS‑Assisted High‑Speed Train Communications** | **高速列车（HST）** 场景，RIS 部署在沿线基站与列车之间 | **闭式解析** 计算 **覆盖概率**；分析 **发射功率、SNR 阈值、基站‑RIS 水平距** 对覆盖的影响。 | 仿真显示引入 RIS 显著提升 HST 系统的 **覆盖概率**，验证理论模型的有效性。 |
| **Ergodic Achievable Rate Maximization of RIS‑assisted Millimeter‑Wave MIMO‑OFDM Communication Systems** | **mmWave (sub‑THz) MIMO‑OFDM**，仅拥有 **统计 CSI** | ① **Saleh‑Valenzuela** 渠道模型；<br>② 利用 **majorization** 与 **Jensen** 不等式得到 **ergodic 可达率** 近似表达；<br>③ **交替优化**：发射协方差矩阵 → **空间‑频率水填充**；RIS 反射系数 → **Riemannian 共轭梯度**。 | 数值实验表明所提交替算法在 **宽频段** 环境下能够显著提升 **长期平均速率**，并在不同 **天线规模** 与 **子载波数** 下保持收敛。 |

> **科普解读**：  
> - **RIS** 相当于在无线信号路径上装上一面“**可编程镜子**”，可以把信号“反射”到原本盲区。  
> - 在 **THz** 与 **mmWave** 超高频段，信号的 **波前形状**（球面 vs 平面）对系统容量影响很大，**HSPM** 能同时描述两者，像是把 **航海仪** 的两种测距方式融合在一起。  
> - **压缩感知**（Compressive Sensing）在信道估计中的作用类似于 **“只看少量线索就能还原全貌”**，SSE 侧重 **分侧** 估计精度，DSE 通过 **字典收缩** 抵抗噪声。  
> - **统计 CSI** 意味着只能使用 **长期均值** 信息，故需通过 **水填充**（为不同子载波、空间维度分配功率）与 **Riemannian 梯度**（在复数球面上高效搜索）共同提升系统吞吐。  

---

### 3. 超大规模天线系统的 THz 信道模型（与 RIS 联动）

- **核心贡献**：在 **0.1‑10 THz** 频段，**UM‑MIMO** 天线数目巨大会显著扩大 **近场区域**，而传统 **平面波** 模型在该区域失效。论文 2 提出了 **HSPM**，在 **近场** 使用 **球面波** 描述，在 **远场** 采用 **平面波**，并给出两者的 **分段切换** 规则。  
- **技术细节**：通过 **数值模拟**（256 天线阵列）验证容量与真实球面波模型的误差仅为 $5\times10^{-4}$ bits/s/Hz，说明 **模型误差可忽略**。  
- **意义**：为后续 **6G+** 系统的天线布局、波束设计、以及 **IRS** 与 **UM‑MIMO** 的协同提供了 **统一的信道基准**。

---

### 4. 频谱共享的随机几何分析

| 论文 | 场景 | 关键假设 | 主要分析 |
|------|------|----------|----------|
| **Stochastic Geometry Analysis of Spectrum Sharing Among Multiple Seller and Buyer Mobile Operators** | 多卖家、多买家运营商的 **非正交频谱共享
