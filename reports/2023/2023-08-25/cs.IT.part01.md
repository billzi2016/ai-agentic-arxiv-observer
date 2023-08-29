# 2023-08-25 · cs.IT · Part 1/1

> 论文数：9 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑08‑25 cs.IT 每日研究动态报告**  
（共 9 篇论文，涵盖物理层安全、能量信息共传、宽带高频通信、代数编码、深度学习在无线中的落地等前沿方向）

---

## 一、热点方向概览

| 方向 | 关键技术关键词 | 典型代表论文 | 研究动机 |
|------|----------------|--------------|----------|
| 物理层安全·有限块长 | Finite‑Blocklength (FBL)、Average Information Leakage (AIL)、Artificial‑Noise (AN) Beamforming、Average Secrecy Throughput (AST) | 【1】 | 在 5G/6G 超高可靠性场景，传统的无限块长、完美 CSI 假设失效，需要在实际的短码、未知窃听 CSI 条件下量化安全泄漏并兼顾可靠性。 |
| SWIPT · 混沌波形 | Chaotic Waveform、Differential Chaos Shift Keying (DCSK)、非线性能量收集模型、Success‑Rate / Harvested‑Energy 区域 | 【2】 | 同时满足信息传输与无线能量收集的冲突需求，特别是对非相干接收机的低复杂度实现。 |
| 码域多址·空间多样性 | Sparse Code Multiple Access (SCMA)、Signal Space Diversity (SSD)、Quadrature‑Component Delay、Modified Minimum Product Distance (MMPD) | 【3】 | 大规模机器型通信（mMTC）要求高接入密度，但 SCMA 受限于低分集阶，需要在码本层面提升误码性能。 |
| THz · 近场 Massive MIMO | Terahertz (THz) wideband、Near‑Field Beam‑Split、Frequency‑Dependent Near‑Field Dictionary、Deep‑Unfolding、Unitary Approximate Message Passing‑Sparse Bayesian Learning (UAMP‑SBL) | 【4】 | THz 频段提供极宽带，然而近场效应使得传统的远场角域字典失效，亟需在字典构造与低复杂度估计上取得突破。 |
| 代数编码与列表解码 | Skew Polynomial Ring、Gröbner Basis、Dual‑Containing Cyclic Left Module Codes、Generalized Singleton Bound、List‑Decoding | 【5】【6】 | 通过代数工具系统化构造可用于量子纠错或安全通信的循环左模码；同时探索在列表解码框架下的极限性能与字母表规模的根本关系。 |
| 神经网络驱动的硬件‑级信道处理 | Complex‑Valued Neural Network (CVNN)、Phase‑Transmittance Radial Basis Function (PT‑RBF)、OFDM 无循环前缀 (CP) | 【7】 | 在追求更高光谱效率的 OFDM 系统中，摆脱 CP 仍需高精度且低功耗的信道估计，复数神经网络提供了全新实现路径。 |
| RIS 在宽带 OFDM 中的相位‑频率协同设计 | Reconfigurable Intelligent Surface (RIS)、Phase‑Frequency Profile、Unit‑Cell Control Bits、Joint Power‑Allocation & Profile Optimization | 【8】 | 随着宽带 OFDM 与多用户 MISO 场景的普及，RIS 单元的相位随频率变化不可忽视，精细化的单元级设计可显著提升覆盖与速率。 |
| 大规模张量的压缩感知 | Low‑Memory Compressive Sensing、Tucker‑Rank Approximation、Kronecker / Khatri‑Rao Structured Measurements、Sub‑Linear Runtime | 【9】 | 在 AI/大数据时代，张量往往尺寸巨量，传统存储与分解不可行；压缩感知结合结构化测量实现“一遍扫描”即得低秩分解。 |

> **整体趋势**：2023 年 8 月的研究重点正向 **“实用化的高频/大规模系统 + 兼顾安全/能量需求 + 以深度/代数/优化工具实现低复杂度”** 方向倾斜。从理论分析（如 AIL、List‑Decoding 极限）到系统级实现（如 RIS 单元配置、THz 近场字典），学术界正努力把“理想模型”转化为可在 **有限块长、未知 CSI、资源受限** 条件下仍保持 **高可靠性/高效能** 的实际方案。

---

## 二、代表性工作深入解读

### 1. 物理层安全的块长视角（论文【1】）

- **核心贡献**  
  1. 引入 **Average Information Leakage (AIL)** 作为有限块长（Finite Blocklength, FBL）下的安全度量，突破传统的“误差概率”或“泄漏率”只能在无限块长假设下使用的局限。  
  2. 给出 **Gaussian signaling** 在 **任意衰落（Rayleigh / Rician）** 通道上 **AIL 的精确与近似解析式**，并实现 **无窃听者瞬时CSI** 的分析。  
  3. 通过 **人工噪声 (Artificial Noise, AN) 波束成形** 案例，展示 **块长、AN功率分配** 对 AIL 与 **Average Secrecy Throughput (AST)** 的双向影响。  
  4. 提出 **非自适应** 与 **自适应** 两种 **AST 优化** 框架，分别在固定/动态块长、AN功率分配情形下取得全局最优解。

- **实验与洞见**  
  - 仿真验证解析式在 **宽范围 SNR、块长、AN 预算** 下误差 ≤ 10⁻³。  
  - 关键结论：**容忍极小的 AIL（如 10⁻⁴ bits/Hz）即可显著提升可靠率**，即安全与可靠可通过块长/AN 的精细权衡实现“共赢”。  

- **应用场景**  
  - 5G/6G 关键业务（智能制造、车联网）对 **低时延+高可靠** 的需求；安全侧重于 **窃听抵抗** 而非传统加密，适合 **资源受限终端**。

---

### 2. 用混沌波形平衡信息与能量（论文【2】）

- **创新点**  
  1. 设计 **DCSK‑based 多天线 SWIPT 接收机**，每根天线可在同一时隙内 **切换信息传输 (IT) 与能量收集 (EH)** 模式。  
  2. 在 **频率选择性 Nakagami‑m 衰落** 与 **EH 非线性模型**（采用经典的二次/三次非线性方程）下，推导 **闭式 BER 与直流 (DC) 收获功率** 表达式。  
  3. 提出 **“成功率—收获能量” 可达域**（Success‑Rate / Harvested‑Energy region），用来量化 **信息–能量冲突**。  
  4. 根据 **目标 BER** 或 **目标 DC**，给出 **波形参数 (如混沌序列幅度、频率扩展因子)** 的优化方法。

- **主要实验**  
  - 通过 Monte‑Carlo 试验验证：在 **天线数目 = 4**、**Nakagami‑m = 3** 条件下，**提升 1 dB 发射功率** 能让 **BER 从 10⁻³ 降至 10⁻⁵**，而 **收获 DC 则下降约 12%**，体现典型的 **信息‑能量权衡曲线**。  

- **实际意义**  
  - 对 **IoT 传感节点**（需要供电且要上报少量数据）提供 **波形层面的自适应** 设计思路，避免在硬件层面大量增加可变匹配网络。

---

### 3. 提升 SCMA 空间多样性（论文【3】）

- **方法概述**  
  - 在下行 SCMA 码本中引入 **Quadrature Component Delay**（即在同一符号的 I 与 Q 分量上施加不同的时间延迟），形成 **SSD‑SCMA** 系统。  
  - 分析 **平均互信息 (AMI) 下界** 与 **成对错误概率 (PEP)**，从理论上证明 **延迟可提升分集阶**。  
  - 根据 **AMI 下界** 与 **Modified Minimum Product Distance (MMPD)** 两个指标，分别构造 **两套最优码本**，并说明两者在 **高 SNR 与低 SNR** 区间的互补性。

- **实验结果**  
  - 在 **Rayleigh 衰落、码本大小=4、用户数=6** 场景下，**未加延迟的 SCMA** 与 **SSD‑SCMA** 的 BER 在 10⁻³ 处相差约 **3 dB**。  
  - 对 **Turbo‑coded** 系统，**SSD‑SCMA** 的 **码块误码率 (BLER)** 下降约 **40%**，验证了理论预测的 **分集增益**。

- **潜在应用**  
  - 面向 **mMTC** 与 **超密集网络**（Ultra‑Dense Networks），可在不增加天线或功率的前提下提升链路可靠性，适合 **低功耗终端**。

---

### 4. THz 近场 Massive MIMO 的深度展开估计（论文【4】）

- **挑战**  
  - **近场 Beam‑Split**：在宽带 THz 系统中，不同子载波的波束方向随频率显著偏离，导致传统的 **far‑field 角域字典**（如 DFT）失去稀疏性。  

- **技术方案**  
  1. **频率依赖的近场字典**：将每个子载波的 **波前曲率** (near‑field spherical wave model) 编进字典，使得 **稀疏度** 与 **稀疏结构** 在变频下保持不变。  
  2. **UAMP‑SBL** 迭代框架：在 **Unitary Approximate Message Passing** 基础上加入 **Sparse Bayesian Learning**，实现高精度估计。  
  3. **Deep Unfolding**：把每一次迭代的更新规则视为可学习的 **层**，用 **针对性 DNN**（含卷积与门控单元）对参数进行端到端优化。  
  4. **混合训练策略**：结合 **多配置（天线数、子载波数）** 的仿真数据与 **自适应损失函数**（加权 NMSE + 稀疏度惩罚），提升模型对不同硬件平台的迁移能力。

- **性能对比**  
  - 与 **传统 OMP**、**GL‑AMP** 以及 **纯 UAMP‑SBL**（无学习）相比，**Proposed Deep‑Unfolding** 在 **SNR=10 dB** 时 NMSE 提升约 **5‑7 dB**，且迭代次数从 30 降至 **8–10**，计算复杂度降低 **≈60%**。  

- **意义**  
  - 为 **6G 超宽带、近场 MIMO** 提供了 **兼具高精度、低时延、硬件友好** 的通道估计方案，可直接嵌入基站数字前端。

---

### 5. 代数编码的 Gröbner 基础（论文【5】）

- **研究对象**  
  - **左模循环码** $\mathcal C = Rg / Rf \subset R/Rf$，其中 $R = A[X; \theta, \delta]$ 是 **带扭曲 $\theta$、导数 $\delta$ 的非交换多项式环**，$A$ 为 **有限可交换 Frobenius 环**。  

- **主要成果**  
  1. 在仅利用 **非交换多项式环理论** 的前提下，推导 **奇偶校验矩阵** 的显式构造公式（不需额外的矩阵代数工具）。  
  2. 当基环 $A = B[a_1,\dots,a_s]$ 且 $\theta,\delta$ 在子环 $B$ 上为 **多项式映射** 时，若 **在 $B$ 上可计算 Gröbner 基**，则所有 **欧几里得/埃尔米特对偶包含码** 均可通过 **Gröbner 基** 直接得到。  
  3. 给出 **判断对偶码是否仍为左模循环码** 的判别算法，并实现了 **环阶 = 4、非平凡 $\theta$** 与 **特征 4 的 Galois 环** 两个实例的全流程演示。

- **实验与示例**  
  - 对 **$A = \mathbb Z_4$** （四元环）与 $\theta(x)=x+2$、$\delta=0$ 的情形，成功生成 **(7,4)** 双偶码，并验证其 **自纠错能力** 符合理论预期。  

- **潜在价值**  
  - 为 **量子纠错码**、**安全多方计算** 中的 **环码结构** 提供系统化的构造工具；同时拓宽 **代数几何码** 与 **环码** 在 **小字母表、分布式存储** 场景的应用空间。

---

### 6. 列表解码极限与代数几何码（论文【6】）

- **理论命题**  
  - **Generalized Singleton Bound for List‑Decoding**：对列表大小 $L$，码率 $R$ 的上界为  
    \[
    \text{错误分数} \le \frac{L}{L+1}\,(1-R).
    \]  
  - 作者证明：若要在误差分数 **$\frac{L}{L+1}(1-R-\varepsilon)$** 处实现该界（任意 $\varepsilon>0$），**字母表规模必须至少是 $\exp\big(\Omega_{L,R}(1/\varepsilon)\big)$**，即 **指数级**。

- **对比**  
  - 对 **唯一解码**（$L=1$）而言，已有 **代数几何码 (AG codes)** 只需 **$O(1/\varepsilon^2)$** 大小的字母表即可达到接近 **$ \frac{1-R}{2}$** 的纠错半径。  
  - 该论文指出 **列表解码的极限** 与 **字母表大小** 之间存在根本性差距，除非采用指数大的符号集合，否则 **无法逼近 generalized Singleton bound**。

- **严谨性**  
  - 证明适用于 **任意常数 $L>1$、任意 $R\in(0,
