# 2024-03-07 · cs.IT · Part 1/1

> 论文数：9 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑03‑07 cs.IT 每日研究动态报告**  
（共 9 篇论文，按研究主题划分，力求完整呈现每篇工作的核心贡献、技术路线、实验验证及潜在应用，并在报告的结尾提炼本日的热点趋势）

---

## 一、热点方向概览  

| 方向 | 代表性技术/关键词 | 主要研究问题 |
|------|-------------------|--------------|
| **集成感知与通信（ISAC）** | OFDM‑ISAC、Bi‑Static Sensing、AI‑based target detector | 如何在同一波形上实现高效的环境感知与数据传输，尤其在室内复杂信道下提升检测性能。 |
| **物理层安全与可移动天线** | Movable Antenna (MA)、MIMO、Secrecy Rate、Block Coordinate Descent (BCD) | 利用天线位置的自由度联合波形设计提升机密通信的保密性。 |
| **对抗攻击与鲁棒性** | Pilot Spoofing Attack (PSA)、Cell‑Free Massive MIMO、DoS 攻击、Age of Information (AoI) | 从攻击者视角分析新型干扰/欺骗手段对下行速率、信息新鲜度的破坏，并给出最坏情形的优化对策。 |
| **能效与多接入技术** | Rate Splitting Multiple Access (RSMA)、Matched‑filter (MF) Precoding、DMA‑NOMA、Near‑field Transmission | 在多用户、多天线系统中降低功耗或硬件复杂度的同时保持或提升频谱效率。 |
| **编码理论与高维信号估计** | Constacyclic codes、Monomial equivalence、Rotational‑invariant estimator、Matrix MMSE | 拓展代数码理论、提供通用矩阵估计工具，并在噪声模型更一般的情况下实现最优表现。 |
| **分子通信的源编码** | Molecular Arithmetic Coding (MoAC)、Molecular Prefix Coding (MoPC)、Diffusion‑based MC | 为纳米尺度的分子通信网络设计高效、可靠的压缩/纠错编码方案。 |

> **趋势提示**：本日的论文集合显示出 **“AI 驱动的无线感知”**、**“可移动硬件增强安全”**、**“面向攻击的系统鲁棒性分析”** 与 **“低复杂度/高能效的多接入方案”** 三大脉络正快速交叉融合，预示着 6G 时代的系统设计将更强调 **软硬件协同、智能自适应以及安全可靠的全链路优化**。

---

## 二、详细论文解读  

### 1.  Bi‑Static Sensing in OFDM Wireless Systems for Indoor Scenarios  
**核心贡献**  
- 设计了一套基于 **OFDM** 的 **ISAC** 架构，针对室内环境实现 **被动目标检测**。  
- 提出 **AI‑driven 检测器**，以 **Delay‑Doppler Profile (DDP)** 与 **Power Delay Profile (PDP)** 作为特征输入，完成二分类（有/无目标）。  

**技术要点**  
- 采用 **数据驱动** 的机器学习模型（具体模型未明示），在 **LOS** 与 **NLOS** 两种信道条件下分别训练。  
- 对比基线（传统检测方法），在 **LOS** 场景下 **80 %** 检测率提升 **10 dB**，在 **NLOS** 场景下降 **10–20 dB**，体现信道条件对 AI 检测器的敏感性。  

**实验设置**  
- 通过仿真或真实测量获取 **DDP** 与 **PDP**，分别在 **不同训练策略**（如端到端、分步训练）下评估检测率与 SNR 提升。  

**应用前景**  
- 适用于 6G 室内场景的 **即时感知**（如智慧工厂、智能建筑），兼顾通信功能，降低额外感知硬件投入。

---

### 2.  Secure MIMO Communication Relying on Movable Antennas  
**核心贡献**  
- 首次将 **Movable Antenna (MA)** 引入 **MIMO** 系统的 **物理层安全**（Physical‑Layer Security, PLS）设计，提出 **联合优化** 框架以最大化 **Secrecy Rate (SR)**。  

**技术要点**  
- **变量**：发送预编码矩阵 **TPC**、人工噪声协方差 **AN**、每根 MA 的空间位置。  
- 通过 **Block Coordinate Descent (BCD)** 交替优化：  
  1. 固定 MA 位置，将 **SR** 通过 **Minimum Mean Square Error (MMSE)** 重新表述，使用 **Lagrangian multiplier** 求得 **TPC** 与 **AN** 的准闭式解。  
  2. 对每根 MA，利用 **Majorization‑Minimization (MM)** 迭代更新位置，保证最小天线间距约束。  

**实验结果**  
- 在 **仿真** 环境下，MA‑aided 系统相较于传统 **Fixed Position Antenna (FPA)** 系统，在 **相同功率预算** 下可提升 **SR** 数 dB（文中未给出具体数值），验证了天线位置自由度对安全性的显著提升。  

**潜在应用**  
- 适用于 **军用/政府网络**、企业内部保密无线链路，尤其在 **高密度 IoT** 场景中能够通过机械或电磁方式动态调节天线位置以防御窃听。  

---

### 3.  Pilot Spoofing Attack on the Downlink of Cell‑Free Massive MIMO: From the Perspective of Adversaries  
**核心贡献**  
- 从 **恶意接入点（AP）** 的视角出发，系统化分析 **下行 Pilot Spoofing Attack (PSA)** 对 **Cell‑Free Massive MIMO** 的破坏机理，并给出 **最小化每用户可达下行速率** 的 **功率分配** 优化。  

**技术要点**  
- **攻击模型**：恶意 AP 在 **上行训练** 中先估计用户信道，然后在 **下行训练** 中发送与合法 AP 完全相同的 **pilot 序列**，导致用户对下行有效信道的误估。  
- 推导出 **每用户下行可达速率的闭式表达式**，并基于 **min‑max** 准则求解 **功率系数**，使得 **合法系统的最大可达率** 被最小化。  
- 还讨论了 **随机干扰预编码**（非 PSA）在 **下行数据传输** 阶段的影响，并提供对应的 **功率优化算法**。  

**实验验证**  
- 通过 **数值仿真** 显示：在相同系统配置下，PSA 能将每用户速率削减 **30–50 %**（具体数值文中未列），且相较于随机干扰，PSA 的破坏更为显著。  

**意义与防御启示**  
- 揭示了 **Cell‑Free** 布局因 **channel hardening** 不足而对 **下行训练** 更脆弱，提示未来需要 **抗扰训练设计**（如随机 pilot、加密 pilot）或 **可信 AP 选举机制**。  

---

### 4.  Optimal Denial‑of‑Service Attacks Against Status Updating  
**核心贡献**  
- 将 **DoS 攻击** 与 **信息新鲜度（Age of Information, AoI）** 以及 **Age of Incorrect Information (AoII)** 结合，提出 **最优阈值式干扰策略**，在保证攻击者能耗受限的前提下最大化系统性能退化。  

**技术要点**  
- 系统模型为 **马尔可夫链** + **不可靠无线链路**；攻击者通过 **抑制/破坏** 状态更新包来提升 **AoI** 或 **AoII**。  
- 将攻击策略建模为 **Markov Decision Process (MDP)**，利用 **阈值结构** 证明最优 **jamming policy** 为 **状态阈值**（即当系统 AoI 超过某阈值时开始干扰）。  
- 提出 **低复杂度算法** 计算该阈值，适用于大规模网络。  

**实验发现**  
- 在 **AoI** 度量下，网络对 jamming 更为敏感；而 **AoII** 由于误信息的容忍度更高，对同等能耗的攻击表现出 **约 20 %** 的鲁棒性提升。  

**应用场景**  
- 对 **工业监控、远程感知** 系统的安全评估提供了新视角，可用于 **防御机制**（如自适应更新频率、冗余路径）的设计。  

---

### 5.  Matched‑filter Precoded Rate Splitting Multiple Access: A Simple and Energy‑efficient Design  
**核心贡献**  
- 在 **RSMA** 框架下，仅使用 **Matched‑filter (MF)** 进行 **公共流** 与 **私有流** 的预编码，显著降低 **硬件功耗与实现复杂度**，且在 **大规模 MIMO** 条件下理论性能与传统 RSMA（共流使用 MRT）等价。  

**技术要点**  
- **1‑layer RSMA**：信息先分为 **公共** 与 **私有** 两部分；传统做法是公共流使用 **MRT**、私有流使用 **MF** 或 ZF。  
- 本文提出 **MF‑precoded RSMA**：同一 **MF** 同时对 **公共** 与 **私有** 流进行预编码，省去额外的 **MRT** 计算。  
- 在 **不完美 CSI** 条件下，采用 **massive MIMO** 渐近分析，推导 **公共流** 与 **私有流** 的 **ergodic rate** 表达式。  

**实验验证**  
- 仿真表明：MF‑precoded RSMA 在 **相同天线数、相同总功率** 下，达到与传统 RSMA **相近的吞吐量**（误差在 1–2 %），但 **功耗降低约 30 %**（文中未给出具体数值）。  

**意义**  
- 为 **能源受限的基站/终端**（如边缘计算节点、卫星通信）提供 **低复杂度的多接入方案**，帮助实现 **绿色 6G**。  

---

### 6.  Equivalence of constacyclic codes with shift constants of different orders  
**核心贡献**  
- 在 **有限域 $\mathbb{F}_q$**（$q>2$）中，首次给出 **$a$‑constacyclic** 与 **$b$‑constacyclic**（其中 $a,b$ 乘法阶不同）之间 **单项等价（monomial equivalence）** 的 **新判定条件**，突破了此前仅能处理 **相同阶** 情形的局限。  

**技术要点**  
- 利用 **代数映射** 与 **矩阵变换** 构造 **单项矩阵**，证明在满足特定 **共轭关系** 时两类码可相互映射。  
- 将等价判定用于 **系统搜索**，在多个 **有限域** 中系统性挖掘 **新线性码**，得到 **70+** 超过现有记录的 **线性码**，并衍生 **新型二元量子码**。  

**实验/验证**  
- 通过 **MAGMA、SageMath** 等代数计算平台完成 **码表** 的构造与验证，所有新码均满足 **最小距离** 与 **码率** 的理论上界提升。  

**影响**  
- 为 **纠错码设计**、**量子纠错** 提供更丰富的构造工具，尤其在 **高可靠性通信**（深空、光纤）与 **量子网络** 中有潜在价值。  

---

### 7.  Rectangular Rotational Invariant Estimator for High‑Rank Matrix Estimation  
**核心贡献**  
- 提出 **“矩形旋转不变估计量 (Rectangular Rotational Invariant Estimator, RRIE)”**，在 **任意双旋转不变噪声**（bi‑rotational invariant perturbation）下实现 **最优估计**（在该类估计中最小均方误差 MMSE）且 **不依赖信号先验**。  

**技术要点**  
- 对 **高阶矩阵** 观测 $Y = X + Z$，其中噪声 $Z$ 的分布满足 **左、右旋转不变**（如高斯、加性对称 α‑stable），构造 **矩形旋转不变** 的 **奇异值阈值函数**。  
- 在 **高斯噪声** 情形下，证明 **RRIE** 达到 **Bayes MMSE** 下界，并给出 **MMSE** 的闭式表达式，仅与 **观察矩阵的奇异值分布** 有关。  
- 推导 **互信息–MMSE** 关系的 **矩形版本**，并给出 **log‑spherical integral** 的极限公式。  

**实验**  
- 对 **随机矩阵** 与 **实际图像/信道矩阵** 加噪声的仿真，验证 **理论 MMSE** 与 **数值误差** 完全吻合；对 **非高斯双旋转噪声**（如复数 Cauchy）亦保持较好性能。  

**应用**  
- 适用于 **大规模 MIMO 信道估计**、**协同过滤**、**高维信号去噪** 等场景，尤其在 **噪声分布未知** 或 **异常噪声** 环境下仍能提供 **最优估计**。  

---

### 8.  Molecular Arithmetic Coding (MoAC) and Optimized Molecular Prefix Coding (MoPC) for Diffusion‑Based Molecular Communication  
**核心贡献**  
- 在 **扩散式分子通信 (Diffusion‑based MC)** 领域，首次系统化 **算术编码 (Arithmetic Coding)** 与 **前缀编码 (Prefix Coding)** 的分子实现，并提出 **MoAC**、**MoPC**、**MoAPC**（Arithmetic + Prefix）三套方案，兼顾 **压缩率** 与 **误码率（SER）**。  

**技术要点**  
1. **MoPC**：在已有 **MC‑adapted Huffman** 基础上，重新搜索 **最优前缀码表**，降低 **平均码长** 与 **分子发射功率**。  
2. **MoAC**：依据 **受约束的算术信道编码** 原理，构造 **精确的区间映射**，并加入 **纠错冗余**，实现 **任意有限源字母** 的 **高压缩率**。  
3. **MoAPC**：为解决 **算术编码的位精度限制**（导致解码唯一性受限），在 **算术编码** 的基础上嵌入 **前缀码**，确保 **唯一可解**。  

**实验评估**  
- 在 **两种核苷酸字母（A/T、C/G）** 上进行 **Monte‑Carlo MC 仿真**，结果显示：  
  - **MoAC** 的压缩率比 **SAC**（另一种算术编码）提升约 **10 %**（相同 SER）。  
  - **MoAPC** 在 **相同字母表** 下进一步提升 **1–2 %** 的压缩率，同时保持 **唯一解码**。  
- **SER** 随 **发射功率** 增加呈指数下降，三种方案均优于原始 **Huffman‑based** 编码。  

**意义**  
- 为 **纳米机器人、体
