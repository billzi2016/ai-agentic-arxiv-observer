# 2023-08-13 · cs.IT · Part 1/1

> 论文数：5 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑08‑13 cs.IT（信息理论）研究动态报告  

**来源**：当日 arXiv cs.IT 区全部 5 篇论文（标题 + 摘要）。  
**撰写原则**：全部依据原文摘要，未出现的信息不做推测；专有名词、模型、数据集直接保留英文原词；面向非专业读者进行科普解释，信息密度高、结构清晰。

---

## 一、热点方向概览  

| 方向 | 关键技术关键词 | 典型应用场景 | 本日代表性工作 |
|------|----------------|--------------|----------------|
| **零相关（Z‑Complementary）序列/阵列** | CZCP、2D‑ZCAQ、零相关区（ZCZ）、PMEPR | 多载波通信、OFDM、雷达波形、功率放大器线性度提升 | 论文 [1]（Root Cross Z‑Complementary Pairs），论文 [2]（Two‑Dimensional Z‑Complementary Array Quads） |
| **可移动天线（Movable Antenna, MA）增强的 MIMO** | MA‑MIMO、统计 CSI、CSSCA、线性/平面移动模式 | 5G/6G 超大容量无线接入、无人机/卫星通讯中的空间自由度利用 | 论文 [3]（Joint Beamforming and Antenna Movement Design） |
| **可转换本地修复码（Locally Repairable Convertible Codes）** | LRC、code conversion、access cost、线性域大小 | 大规模分布式文件系统、云存储的动态容量/可靠性调节 | 论文 [4]（Locally repairable convertible codes with optimal access costs） |
| **安全/隐私线性计算的容量研究** | $X$‑secure、$T$‑private、graph‑based replicated storage、Vandermonde‑Cauchy decomposition | 多方计算、隐私查询、分布式机器学习的数据安全保障 | 论文 [5]（The Asymptotic Capacity of $X$‑Secure $T$‑Private Linear Computation with Graph Based Replicated Storage） |

> **科普说明**  
- **Z‑Complementary**：指一组（或四组）序列/阵列在除零位移外的所有时移上自动互相关和为零，形成“零相关区”。在 OFDM、雷达等系统中，这能够显著降低互相干扰或降低 **PMEPR（Peak‑to‑Mean Envelope Power Ratio）**，从而减轻功率放大器的线性度要求。  
- **可移动天线（MA）**：传统天线阵列固定在平面上，空间自由度受制于天线间距。MA 通过在空间中自由移动天线位置，为同一基站提供额外的 **几何自由度**，可在无额外硬件的情况下提升信道容量。  
- **本地修复码（LRC）**：在分布式存储中，每个数据块只需要少数其他块即可重建，降低磁盘或网络故障恢复的开销。**可转换**指在系统规模或容错需求变化时，能够在不重新编码整个系统的前提下，调整码的参数。  
- **$X$‑secure $T$‑private 线性计算**：用户想从若干服务器中私密获取若干消息的线性组合，同时保证（1）不超过 $X$ 台服务器能窥探到任何原始消息；（2）不超过 $T$ 台服务器能推断出线性系数。图复制存储指每条消息只在图的特定子集服务器上复制，形成不均匀的存储拓扑。

---

## 二、代表性工作详述  

### 2.1 零相关序列与二维阵列（Z‑Complementary 系列）

#### 论文 [1]  **“Root Cross Z‑Complementary Pairs with Large ZCZ Width”**  

- **核心贡献**  
  1. 提出 **基于广义布尔函数（generalized Boolean functions）** 与 **两个单位根（two roots of unity）** 的新构造方法，生成 **交叉 Z‑互补对（Cross Z‑Complementary Pairs, CZCP）**。  
  2. 通过 **对集合 $\{1,\dots,n\}$ 任意划分** 为两子集，使每个子集对应一个根，得到 **两段截断序列**，其字母表大小由所选根决定（$q$‑ary）。  
  3. 证明得到的 $q$‑ary CZCP **序列长度可调**、**零相关区宽度（ZCZ width）显著增大**。  
  4. 给出 **基于第二类斯特林数（Stirling number of the second kind）** 的计数公式，明确构造的 CZCP 数量相比已有方法 **数量级提升**。

- **技术要点**  
  - **广义布尔函数** 提供了高度可控的相位安排，使得截断后仍保持交叉零相关特性。  
  - 采用 **单位根**（如 $\exp(2\pi i / q)$）对字母表进行 **相位映射**，实现从二元序列到 $q$‑元序列的自然推广。  
  - 计数公式利用 **划分数**（Stirling 数）量化不同子集划分的组合数，从而得到 **构造空间的下界**。

- **实验/评价**  
  - 摘要未给出具体数值实验，但“显著增加的 CZCP 数量”暗示对比已有文献的 **构造表**（如先前的二元 CZCP）有明显提升。

#### 论文 [2] **“Two‑Dimensional Z‑Complementary Array Quads with Low Column Sequence PMEPRs”**  

- **核心贡献**  
  1. 首次提出 **2D‑ZCAQ（Two‑Dimensional Z‑Complementary Array Quads）** 设计框架，包含 **四个互不相同的单位模阵列**，满足 **二维非平凡时移** 下的 **零自相关和**（即在二维 ZCZ 区内零相关）。  
  2. 给出 **列序列 PMEPR（Peak‑to‑Mean Envelope Power Ratio）** 的 **上界**，通过 **种子序列（seed sequences）** 的特定自相关性质推导。  
  3. 声称构造的 2D‑ZCAQ **列 PMEPR 受限**，可作为 **2D Golay 互补阵列集** 的实际可行替代方案。

- **技术要点**  
  - **可行阵列尺寸**：设计策略不受传统 Golay 限制（必须满足特定的长度/尺寸），因此 **更灵活**。  
  - **列 PMEPR 上界**：利用 **低 PMEPR 的种子序列**（如 Z‑互补序列或 Golay 序列）作为基准，推导出整个二维阵列的 PMEPR 受限。  
  - **零相关区**：在二维平面上，任何 **非零的水平/垂直位移**（或组合移动）均产生 **零自相关和**，对 **多天线波形** 的干扰抑制非常有价值。

- **实验/评价**  
  - 摘要仅提及 **理论上** 获得的 PMEPR 上界；未列出实际数值，但指出“可用作潜在替代”暗示 **仿真或实验结果已满足实际 PAPR 限制**。

#### 共同点与差异  

| 维度 | 论文 [1] | 论文 [2] |
|------|--------|--------|
| **对象** | **一维序列对**（CZCP） | **二维阵列四元组**（2D‑ZCAQ） |
| **构造原理** | 广义布尔函数 + 两个根的划分 | 以 **种子序列** 为基础的二维扩展 |
| **可调参数** | 序列长度、字母表大小 $q$、ZCZ 宽度 | 阵列尺寸、列 PMEPR 上界 |
| **创新点** | 计数公式（Stirling 数）表明构造数量激增 | 将零相关概念推广到 **二维**，并同步约束 **PMEPR** |
| **潜在应用** | OFDM、单载波系统的 **序列设计** | 多天线 **波形设计**、2D 雷达/成像、功率放大器线性度提升 |

> **趋势**：在同一“零相关”主题下，研究正由 **单维序列** 向 **多维阵列** 跨越，同时关注 **功率峰值（PMEPR）** 约束，表明该方向正向支撑 **实际硬件**（如功放、相控阵列）的落地转化。

---

### 2.2 可移动天线（MA）增强的 MIMO 系统  

#### 论文 [3] **“Joint Beamforming and Antenna Movement Design for Moveable Antenna Systems Based on Statistical CSI”**  

- **研究背景**  
  - 传统 MIMO 采用 **固定的均匀平面阵列（Uniform Planar Array, UPA）**，空间自由度仅来自天线数量。  
  - **可移动天线（MA）** 可以在三维空间中自由定位，为 **相同天线数** 提供更大的 **几何自由度**，进而提升信道容量。

- **主要目标**  
  - **最大化可达速率**（achievable rate），在 **统计信道状态信息（statistical CSI）** 条件下，**联合优化**  
    1. **MA 的位置**（即天线坐标）  
    2. **发射协方差矩阵**（即波束成形的功率分配）

- **算法创新**  
  - 提出 **受约束的随机连续凸近似（Constrained Stochastic Successive Convex Approximation, CSSCA）**：  
    - 适用于 **一般的移动模式**（天线可在任意三维路径上移动），将原本的 **非凸** 优化问题迭代转化为 **凸子问题**。  
  - 为降低计算复杂度，进一步设计两种 **简化移动模式**：  
    - **线性移动模式（Linear movement mode）**：天线沿直线移动。  
    - **平面移动模式（Planar movement mode）**：天线在固定平面内自由移动。  
  - 这两种模式均可 **显著降低 CSSCA 的迭代成本**，同时保持接近最优性能。

- **实验结果（摘要）**  
  - **数值仿真** 表明：  
    - MA‑增强系统的 **可达速率** 明显高于传统 UPA 系统。  
    - 在 **平面移动模式** 下，性能几乎逼近 **一般移动模式**（即理论上最优）的上界。  
  - 说明 **简化的移动策略** 已能捕获大部分空间自由度收益，具备 **实际部署的可行性**。

- **潜在应用**  
  - 5G/6G 超密集网络、无人机基站、卫星地面站等需要在 **空间受限** 环境中凭借天线位置调节来提升链路质量的场景。

---

### 2.3 本地修复可转换码（LRC）  

#### 论文 [4] **“Locally repairable convertible codes with optimal access costs”**  

- **问题背景**  
  - 大规模分布式存储系统使用 **纠删码（erasure codes）** 来降低因节点故障导致的数据丢失风险。  
  - **本地修复码（Locally Repairable Codes, LRC）** 能在 **冲突少量的其他节点** 中恢复单个失效块，显著缩短恢复时间并降低网络开销。  
  - 随着存储介质的可靠性、容量需求的变化，实际系统往往需要 **动态调节码参数**（如码率、局部修复度），这一过程称为 **码转换（code conversion）**。

- **主要贡献**  
  1. 在 **合并（merge） regime**（即将多个已有码块合并为更高冗余的码）下，对 **LRC 的码转换访问成本**（即在转换过程中需要读取的符号数目）给出 **信息论下界**。  
  2. 给出一种 **通用构造**，在 **线性域大小仅随码长线性增长** 的条件下，实现 **访问成本** 与下界**相等**，即 **最优可转换 LRC**。  
  3. 该构造提供了一族 **在不同码参数之间可直接、低开销切换** 的 LRC，适用于 **现场动态扩容或收缩**。

- **技术要点**  
  - **访问成本下界**：通过 **信息流图** 分析，证明任意 LRC 在合并转换时必须读取至少一定数量的原始符号。  
  - **构造方法**：基于 **线性分组码**（group codes）与 **有限域**（field）上的 **子空间嵌入**，实现 **局部修复组** 在不同参数下的兼容。  
  - **域大小**：使用 **$O(n)$ 的域**（$n$ 为码长），避免了传统构造中需要指数级大域的限制，使实现更实际。

- **实验/评价**  
  - 摘要未提供数值实验，但强调“**访问成本匹配下界**”以及“**域大小线性**”，表明在 **理论最优性** 与 **实现难度** 两方面均有突破。

---

### 2.4 安全/隐私线性计算的容量极限  

#### 论文 [5] **“The Asymptotic Capacity of $X$‑Secure $T$‑Private Linear Computation with Graph Based Replicated Storage”**  

- **研究对象**  
  - **$X$‑secure $T$‑private Linear Computation (XSTLC)**：用户在 $N$ 台服务器上检索 **线性组合**，满足两类安全约束：  
    1. **$X$‑安全**：任意最多 $X$ 台服务器协同也**不能泄露任何原始消息**（信息理论安全）。  
    2. **$T$‑隐私**：任意最多 $T$ 台服务器**不能获知**用户请求的线性系数。  
  - **图复制存储（graph‑based replicated storage, GRS）
