# 2022-07-06 · cs.IT · Part 1/1

> 论文数：11 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑07‑06 cs.IT 研究动态报告**  
（共 11 篇论文，按研究主题归类并详细概述）

---

## Ⅰ‑热点方向概览

| 方向 | 代表论文 | 关键技术关键词 |
|------|----------|----------------|
| 编码理论 / 量子纠错 | 【1】、【10】 | Galois hull、Self‑orthogonal、MDS、EAQECC、LRC、\(t\)-spread |
| 序列集与互补序列设计 | 【2】、【3】 | Cross Z‑Complementary Sequence Set (CZCSS)、Type‑II Z‑CCS、PMEPR、Kronecker product、Barker 序列 |
| 可重构智能表面 (RIS) / 太赫兹 / 全息 MIMO | 【4】、【5】、【6】、【7】、【8】 | NRIS、Graphene、A‑GD、MTL‑ABS、Cell‑Free Massive MIMO、RRS、Tensor‑PARAFAC、局部缺陷 |
| 时空信息新度量 | 【9】 | Age of Incorrect Information (AoII)、MDP、超时模型 |
| 机器学习在 5G 接收机中的应用 | 【11】 | Interference‑whitening、DMRS、监督学习、复杂度 \(\mathcal{O}(N)\) vs \(\mathcal{O}(N^{3})\) |

上述五大方向构成了本日 IT 领域的技术前沿：**从基础的码理论到硬件级的纳米表面，再到算法层面的机器学习与信息度量**，呈现出“理论‑实现‑智能‑可靠”全链条的研究趋势。

---

## Ⅱ‑编码理论与量子纠错（【1】、【10】）

### 1. 代表工作概述

| 论文 | 主要贡献 | 研究方法/技术 | 实验/验证 |
|------|----------|---------------|-----------|
| 【1】《On Galois hulls of linear codes…》 | • 揭示 Galois hull 维度的对称性<br>• 给出 Galois self‑orthogonal、self‑dual、LC‑dual 的**必要充分条件**<br>• 提出 **显式构造** 方法，可从已有 Galois self‑orthogonal 码得到更长码<br>• 基于 Hermitian 内积构造两类 **Hermitian self‑orthogonal MDS 码**<br>• 将上述结果映射为 **Entanglement‑Assisted Quantum Error‑Correcting Codes (EAQECCs)**，得到大量 **\(q\)‑ary / \(\sqrt{q}\)‑ary EAQECCs**，其码率 ≥ ½，且净率为正；对长度 \(n>\sqrt{q}+1\) 的 MDS EAQECC，最小距离 ≥ ⌈\(\sqrt{q}/2\)⌉。 | 代数编码理论、Galois 对偶、Hermitian 内积、构造性证明 | 通过理论推导给出参数表；未包含仿真，以 **参数分析** 为主 |
| 【10】《Some results on locally repairable codes…》 | • 对 **最小距离 \(d\ge 7\)、局部恢复度 \(r=2\)** 的 LRC 给出 **维数上界**<br>• 证明 **长度上界** 为 \(q^{2}+q+3\)（几乎最优）<br>• 基于 **\(t\)-spread 结构** 设计算法，构造 **几乎最优** 的 LRC，长度满足 \(n \ge 3\lceil\frac{\sqrt{2}q}{3}\rceil\)（\(q\ge 4\)）并实现上界维数。 | 组合设计、\(t\)-spread、构造性算法 | 通过理论证明给出完整参数范围；同样以 **数学推导** 为核心，未报告实际存储系统实验 |

### 2. 关键技术解读（面向非专业读者）

- **Galois hull**：把一段线性码与其 Galois 对偶码的交集看作“自我保护层”。若 hull 为零，则码本身已经是自正交的，适合量子纠错。作者发现该交集的维度在码长变化时呈对称规律，这为构造更长的自正交码提供了理论依据。  
- **EAQECC**：在量子纠错中，允许使用事先共享的纠纠缠资源。论文利用 Galois hull 的结构直接生成大量满足 **高率（≥½）** 且 **正净率** 的量子码，意味着在实际量子通信系统中可用更少的纠缠资源实现可靠传输。  
- **LRC（局部可修复码）**：在分布式存储中，若某个磁盘失效，只需要读取少数（如 2）个其他磁盘即可恢复。文献【10】通过 **\(t\)-spread**（一种在有限域向量空间中划分子空间的结构）设计出接近理论极限的 LRC，说明在 **高可靠性与低修复代价** 双方面取得了平衡。

### 3. 趋势与展望

- **从码结构到量子实现的直接桥接**：Galois hull 与 EAQECC 的工作展示了代数码理论在量子通信中的即时落地，预示未来会有更多 **自伴随/自正交** 码用于 **纠缠辅助** 场景。  
- **高距离 LRC 的构造手段**：利用 **\(t\)-spread** 等组合结构在理论上逼近极限，后续工作可能会把这些构造与 **实际存储阵列的工程实现** 结合，探讨硬件实现与 编码复杂度 的权衡。

---

## Ⅲ‑序列集与互补序列设计（【2】、【3】）

### 1. 代表工作概述

| 论文 | 主要贡献 | 关键技术 | 性能提升 |
|------|----------|----------|----------|
| 【2】《A Direct Construction of Cross Z‑Complementary Sequence Sets…》 | • 提出基于 **广义布尔函数** 的 **直接构造**，可生成 **非 2 的幂次** 长度的 CZCSS<br>• 集合规模为 \(2^{n+1}\)，每个码包含同样数量的子序列，显著超过现有 **SZCCS**（最大规模 8）<br>• 同时得到 **Cross Z‑Complementary pairs** 与 **大规模 CZCSS** | 布尔函数、Z‑零相关区间（Zero‑Correlation Zone） | 0 前/后移位区间的相关和为零，适用于 **低干扰多用户同步** |
| 【3】《A Construction of Type‑II ZCCS for the MC‑CDMA System…》 | • 通过 **Kronecker 积** 将 **Complete Complementary Code (CCC)** 与 **相互正交的单模序列** 组合，得到 **任意长度** 的 Type‑II Z‑CCS<br>• 引入 **Barker 序列** 降低 **PMEPR**（Peak‑to‑Mean Envelope Power Ratio），列序列 PMEPR 上界 < 2<br>• 产生 **新长度** 的 Type‑II Z‑Complementary Pair 与 Set，PMEPR 均低于已有方案 | Kronecker product、CCC、Barker 序列、PMEPR 优化 | 适用于 **多载波码分多址 (MC‑CDMA)**，提升功率效率并降低信号峰值干扰 |

### 2. 技术要点通俗解释

- **Z‑Complementary**：指一对（或多对）序列在一定的位移范围内（称为 **零相关区间**）其自相关与互相关的和为 **零**。这意味着在该区间内多用户的信号不会相互干扰，是 **宽带同步** 与 **多用户检测** 的理想工具。  
- **Cross Z‑Complementary Sequence Set (CZCSS)**：是对称 Z‑Complementary 的更广义版本，前后端均拥有零相关区间，能够更灵活地适配 **非对称信道**。  
- **Kronecker 积** 与 **Barker 序列**：Kronecker 积把两个已有的互补结构（如 CCC）组合成更大规模的序列集合；Barker 序列本身具有极低的自相关峰值，用来进一步抑制 **PMEPR**，即信号的功率峰值对功放的压制要求。

### 3. 研究趋势

- **从有限长度到可调长度的构造**：两篇工作均突破了传统 **2 的幂次** 限制，提供了 **可伸缩的序列长度**，对未来 **5G/6G** 需要的可变带宽与灵活帧结构更具适配性。  
- **功率效率与硬件实现并重**：通过 PMEPR 上界控制（论文【3】），为 **功放线性化** 与 **能耗降低** 提供了理论支撑。后续可能会将这些序列直接嵌入 **OFDM** 子载波映射，实现硬件级验证。

---

## Ⅳ‑可重构智能表面（RIS）及其在 THz / 全息 MIMO 中的应用（【4】‑【8】）

### 1. 方向概览

| 论文 | 关注层面 | 创新点 | 实验/仿真结果 |
|------|----------|--------|---------------|
| 【4】《Nanoscale Reconfigurable Intelligent Surface Design…》 | **硬件层**（纳米尺度 NRIS） | • 以 **石墨烯** 电导-电压关系为基础，构建 **Fabry‑Perot 共振** 硬件模型<br>• 相位可编程达 **306.82°**<br>• 提出 **自适应梯度下降 (A‑GD)** 用于实时相位矩阵优化 | 数值仿真显示相位调控精度高，系统吞吐量提升 |
| 【5】《Cooperative Beam Selection for RIS‑Aided THz MIMO…》 | **算法层**（波束选择） | • 将 **组合优化** 看作 **分类**，构建 **Multi‑Task Learning (MTL‑ABS)** 框架<br>• 采用 **残差网络** + **自注意力** 挖掘 THz 信道特征<br>• 通过 **块级收敛分析** 证明训练过程稳定 | MTL‑ABS 将波束选择开销降低 70% 以上，接近最优 sum‑rate |
| 【6】《Cooperative Beamforming for RIS‑Aided Cell‑Free Massive MIMO…》 | **协同波束成形**（基站‑RIS‑用户） | • 用 **分数规划** 将加权和速率 (WSR) 最大化问题转化为可处理的形式<br>• **交替优化**：BS 混合波束（ADMM + MO），RIS 被动波束（Primal‑Dual），用户结合（MO）<br>• 引入 **部分连接 CF‑mMIMO (P‑CF‑mMIMO)** 并将 **BS 选择** 表述为 **二元整数二次规划 (BIQP)**，提供 **线性松弛** 求解 | 与基线算法比较，WSR 提升 15%~30%，连接数下降 40% |
| 【7】《Reconfigurable Refractive Surfaces: An Energy‑Efficient Way…》 | **硬件‑能耗**（RRS 代替相控阵） | • 将 **RRS** 视作主动发射天线，摆脱相位器的高功耗<br>• 推导 **单用户下行速率** 表达式并对功耗进行建模<br>• 仿真表明在相同数据率下 RRS 能耗比传统相控阵低约 50% | 通过数值实验验证能效优势 |
| 【8】《Channel Estimation in RIS‑Assisted MIMO Systems…》 | **信道估计**（考虑硬件缺陷） | • **长时模型**：RIS 相位偏移视为静态，采用 **交替最小二乘 (ALS)** 进行联合估计<br>• **短时模型**：允许幅度 + 相位随时间变化，提供 **ALS** 与 **高阶奇异值分解 (HOSVD)** 两套算法<br>• 分析可辨识性与计算复杂度；探讨不同
