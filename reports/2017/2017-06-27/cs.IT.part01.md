# 2017-06-27 · cs.IT · Part 1/1

> 论文数：16 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2017‑06‑27 cs.IT 研究动态报告  

## 一、整体概览与热点方向  

本日共收录 16 篇论文，围绕 **低分辨率 (1‑bit) 采样与量化、稀疏矩阵/稀疏逆、预编码与波束成形、以及信息论/编码新方法** 等四大主题展开。  

1. **1‑bit ADC/DAC 与低分辨率信号处理**：8 篇论文（[2]‑[5], [7], [8]）针对 massive MIMO、单天线、波形设计等场景，探讨如何在仅有 1‑bit 采样的情况下仍保持功率效率、频谱效率以及误码率 (BER) 的可接受水平。  
2. **稀疏矩阵与稀疏广义逆**：第 1 篇论文提出 “sparse pseudoinverse”，为传统 Moore‑Penrose 逆提供更稀疏且数值稳定的替代方案。  
3. **预编码 / 波束成形 / 混合预编码**：从传统线性 MMSE、Tomlinson‑Harashima (TH) 到基于图着色的调度，再到 mmWave 的 codebook‑based hybrid precoding（[2],[3],[5],[6],[10],[16]），呈现了在不同硬件约束下的创新方案。  
4. **NOMA 与随机接入**：两篇综述/新方法论文（[12],[13]）展示了非正交多址（NOMA）在上行随机接入的潜力以及其在信息论层面的最新研究进展。  
5. **信息分解与编码理论**：涉及 fountain codes（[9]）、常数组成码（[14]）以及三元变量信息分解的精细化结构（[15]），体现了信息论在可靠传输与复杂依赖建模方面的持续深化。  
6. **云射频接入 (C‑RAN) 的低复杂度消息传递**：第 11 篇提出集中式与分布式稀疏化方案，以降低上行大规模矩阵运算的计算与传输开销。  

以下分别对每一主题进行详细解读，并在主题内部对各篇论文的 **核心贡献、方法特点、实验/仿真对象、区别与亮点** 作系统性归纳。  

---

## 二、低分辨率（1‑bit）量化在无线系统中的新进展  

### 2.1 主题共性  

- **背景动机**：在 massive MIMO、mmWave 与功率受限的射频前端，使用 1‑bit DAC/ADC 可显著降低硬件成本、功耗以及高速数据转换的复杂度。  
- **核心难点**：1‑bit 量化会导致 **非线性失真**、**信号幅度受限**，从而降低误码率 (BER) 与频谱效率。  
- **普遍思路**：在 **发射端** 通过 **非线性预编码 / 空间编码** 把量化失真“提前补偿”；在 **接收端** 采用 **专门的检测或均衡** 来恢复信息；在系统层面通过 **功率放大器 (PA) 与脉冲整形滤波器共同优化** 来提升功率‑频谱效率的综合指标 (FOM)。  

### 2.2 逐篇解读  

| 编号 | 题目 | 核心贡献 | 方法特点 | 实验/仿真场景 |
|------|------|----------|----------|----------------|
| **[2]** | **PSK Precoding in Multi-User MISO Systems** | 提出 **符号级最小平方误差 (SMSE)** 为目标的 **恒幅 (CE) 预编码**，兼顾低分辨率 PSK 量化失真与能效。 | - 三套求解算法（迭代投影、近似闭式、贪心）<br>- 对不同 PSK 量化位数（1‑4 bits）进行性能比较<br>- 复杂度与实现细节讨论 | 多用户 MISO（Tx = 4 天线，Rx = 单天线），PSK（BPSK/QPSK），与理想未量化方案对比 |
| **[3]** | **Minimum BER Precoding in 1‑Bit Massive MIMO Systems** | 设计针对 **1‑bit DAC** 的 **BER 最小化预编码**，通过 **查找表 (LUT)** 将信号映射到量化后可实现的发射向量。 | - 每次信道实现后更新 LUT<br>- 直接在离散 QPSK 空间搜索，避免线性化假设<br>- 与传统线性预编码（ZF、MMSE）对比显著提升 BER | Massive MIMO (64 Tx antennas, 8 users), QPSK, 1‑bit DAC，仿真 BER 曲线 |
| **[4]** | **Power- and Spectral Efficient Communication System Design Using 1‑Bit Quantization** | 在 **单输入单输出 (SISO) AWGN** 环境下，**联合优化 PA 与脉冲整形滤波器**，目标为功率效率 × 频谱效率的乘积（FOM）。 | - 采用 **1‑bit ADC/DAC + 过采样** 的系统模型<br>- 通过参数扫描寻找最优滤波器阶数、带宽与 PA 工作点<br>- 结果以 FOM 曲线展示不同参数组合的折衷 | SISO AWGN，采样率 2×、4×，PA 非线性模型（Rapp），不同滤波器 (RC, RRC) |
| **[5]** | **MMSE precoder for massive MIMO using 1‑bit quantization** | 提出 **两阶段（数字+模拟）MMSE 预编码**，显式将 **1‑bit 量化非线性** 融入优化目标。 | - 将原始非凸问题分解为 **数字预编码**（线性 MMSE）+ **模拟预编码**（相位阵列）<br>- 采用交替优化迭代逼近全局最小 MSE<br>- 与文献 [3] 的 LUT 方法、[2] 的 CE 预编码进行对比 | Massive MIMO (128 Tx, 16 users), QPSK, 1‑bit DAC/ADC，BER 与 MSE 曲线 |
| **[7]** | **Spatial Coding Based on Minimum BER in 1‑Bit Massive MIMO Systems** | 引入 **空间编码 (Spatial Coding)**：在高维离散输入集合上先 **基于最小 BER 选子集**，再配合非线性预编码降低误码率。 | - 将输入向量空间按 BER 贡献排序，保留 “好” 子集<br>- 结合预编码使误码率下降，克服 1‑bit 量化导致的误码 floor<br>- 与仅使用预编码的基线作对比 | Massive MIMO (256 Tx, 8 users), QPSK, 1‑bit DAC/ADC，BER‑vs‑SNR 结果 |
| **[8]** | **Spectral shaping with low resolution signals** | 探索 **1‑bit DAC/ADC + 过采样** 下的 **单载波波形设计**，目标是 **最小化频谱占用 + 所需 SNR**。 | - 通过优化脉冲整形 (e.g., 低通滤波) 与接收端的匹配滤波<br>- 采用仿真评估 **带宽扩展** 与 **噪声容忍度**<br>- 结果显示即使 1‑bit 仍能实现 3 dB 以上的频谱压缩 | 单天线、AWGN、过采样率 8×，显示功率谱与误码率 |
| **[2]‑[5], [7], [8]** 的 **共性亮点**：  
  1. **统一目标**：在硬件极限下保持可接受的 BER 与功率/频谱效率。  
  2. **方法多样**：从 **符号级最小二乘**（[2]）到 **BER‑导向查找表**（[3]）再到 **双阶段 MMSE**（[5]）以及 **空间子集选择**（[7]），体现了在 1‑bit 条件下 **非线性优化** 的丰富探索。  
  3. **实验平台**：均使用 **Monte‑Carlo 仿真**，以 **QPSK/PSK** 为调制基准；天线规模从 **单天线到 256 天线** 不等，展示了可扩展性。  

---

## 三、稀疏矩阵、稀疏逆与消息传递的前沿工作  

### 3.1 稀疏广义逆——“Sparse Pseudoinverse”  

| 编号 | 题目 | 核心贡献 | 方法与理论工具 | 关键结论 |
|------|------|----------|----------------|----------|
| **[1]** | **Beyond Moore‑Penrose Part II: The Sparse Pseudoinverse** | 将 **entrywise p‑norm（1 ≤ p ≤ 2）最小化** 作为稀疏广义逆的准则，系统化 **稀疏伪逆的唯一性、非零计数、稳定性**。 | - 证明 **稀疏伪逆在几乎所有矩阵上唯一且最稀疏**。<br>- 使用 **凸分析** 与 **随机矩阵理论**（Convex Gaussian Min‑max Theorem）给出 **Frobenius 范数的浓缩界**。<br>- 归纳若干 **稀疏表示/凸规划的 folklore 结果** 并提供正式证明。 | 为在大规模线性系统（如信号恢复、机器学习）中替代 Moore‑Penrose 逆提供了 **计算更轻、稀疏度更高且数值稳定** 的理论保障。 |

> **科普解释**：传统的莫尔‑彭罗斯逆在矩阵不满秩或维度不匹配时仍能提供最小二乘解，但它通常是“满”矩阵，乘以它会产生大量非零元素，计算和存储成本高。稀疏伪逆通过让矩阵中尽可能多的元素为零，使得实际运算更快，同时理论上仍保持与最小二乘解相近的误差水平。

### 3.2 稀疏化在 C‑RAN 消息传递（MP）中的应用  

| 编号 | 题目 | 核心贡献 | 方法分类 | 预期收益 |
|------|------|----------|----------|----------|
| **[11]** | **Centralized and Distributed Sparsification for Low‑Complexity Message Passing Algorithm in C‑RAN Architectures** | 提出 **中心化** 与 **分布式** 两套 **channel matrix sparsification** 方案，以降低 **Gaussian MP** 接收器的计算量与前传量。 | - 中心化：在 BBU 侧对完整信道矩阵做阈值截断、行/列删减等稀疏化手段。<br>- 分布式：在 RRH 端先做局部预处理（如局部压缩、子空间投影），仅发送稀疏化后的观测向量。 | 在仿真中显示 **MP 迭代次数降低 30‑50%**，且 **回传带宽需求显著削减**，对 5G 超大规模天线系统具有实际价值。 |

> **科普解释**：C‑RAN 把大量基站的天线（RRH）集中到云端处理，导致需要传输海量原始基站信号。通过把信道矩阵“稀疏化”，只保留对解码真正重要的链接，就像把一张密密麻麻的城市道路图简化成只保留主干道的地图，从而大幅降低交通（数据）负担。

---

## 四、预编码、波束成形与调度的创新方案  

### 4.1 预编码的不同视角  

| 编号 | 题目 | 方向 | 方法亮点 |
|------|------|------|----------|
| **[2]** | PSK Precoding in Multi‑User MISO Systems | **恒幅 (CE) 预编码** + **SMSE** 最优化 | 三种算法覆盖从低复杂度到接近最优的性能，适用于功率放大器受限的硬件 |
| **[3]** | Minimum BER Precoding in 1‑Bit Massive MIMO Systems | **BER‑导向 LUT** 预编码 | 将 1‑bit 量化约束直接嵌入查表，显著降低误码 |
| **[5]** | MMSE precoder for massive MIMO using 1‑bit quantization | **两阶段（数字+模拟）MMSE** | 交替优化数字与模拟部分，兼顾非线性量化 |
| **[6]** | DFE/THP duality for FBMC with highly frequency selective channels | **Tomlinson‑Harashima 预编码 (THP)** 与 **决策反馈均衡 (DFE)** 的 **MMSE 双重性** | 利用 MSE 双重性把 DFE 设计转化为 THP，实现对 FBMC/OQAM 的 ISI/ICI 抑制 |
| **[10]** | Beamforming and Scheduling for mmWave Downlink Sparse Virtual Channels | **图着色 + 水位分配** 的 **多用户调度** | 把 mmWave 虚拟通道稀疏性映射为干扰图，使用图着色选出正交用户子集；对固定速率用户采用水位算法 |
| **[16]** | Codebook Based Hybrid Precoding for Millimeter Wave Multiuser Systems | **混合 (RF+Baseband) 预编码** + **码本搜索** | 将原始混合预编码问题转化为 **JWSPD**（joint codeword selection & precoder design），分别优化光谱效率与能效 |

#### 4.2 方法对比与差异  

| 维度 | CE 预编码 ([2]) | LUT‑BER 预编码 ([3]) | 两阶段 MMSE ([5]) | THP‑DFE 双重性 ([6]) | 图着色调度 ([10]) | Codebook‑Hybrid ([16]) |
|------|-------------------|----------------------|-------------------|----------------------|-------------------|--------------------------|
| **硬件约束** | 只要每根天线的 **相位** 可控（CE），适用于低功率 PA | 需要 **1‑bit DAC**，强调离散化 | 兼顾 **1‑bit DAC/ADC** 与 **模拟相位阵列** | 关注 **FBMC/OQAM**，不特指量化 | 依赖 **有限 RF 链路**（mmWave） | 需要 **RF 码本** 与 **数字基带** 协同 |
| **优化目标** | SMSE（符号层） | 最小 BER（离散映射） | Minimum MSE 受 1‑bit 约束 | MMSE 双重性（等价 DFE/THP） | 加权和率（FR+VR） | 最大光谱/能效 |
| **算法复杂度** | 3 种 → 可根据需求选取 | 查表生成（一次性）+随信道更新 | 交替迭代 → 中等 | 解析式双重性 → 低 | 图着色 + 水位分配 → 多项式 | 码本搜索 + 迭代优化 → 中等 |
| **实验验证** | 多用户 M
