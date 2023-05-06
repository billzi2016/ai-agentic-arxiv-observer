# 2023-05-02 · cs.IT · Part 1/1

> 论文数：11 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑05‑02  cs.IT 论文每日研究动态报告  

---

## 一、整体热点概览  

| 方向 | 涉及论文 | 关键技术/概念 |
|------|----------|--------------|
| **无线物理层融合与增益** | ①、⑤、⑧、⑪ | Integrated Sensing‑and‑Communication (ISAC)；Reconfigurable Intelligent Surface (RIS) + Full‑Duplex；天线簇的效率‑相关性权衡；Sub‑THz / mmWave NYUSIM 通道模型 |
| **空间/时域抗干扰与安全** | ③、⑦、⑥ | MASH（时域子空间嵌入）对抗智能干扰；多址信道强保密 (SD‑MAC)；基于谱图的多方密钥协商通信复杂度下界 |
| **编码与序列设计** | ②、④、⑨、①0 | Rate‑compatible Polar Code + Automorphism Ensemble Decoding；大规模 Type‑II Z‑Complementary Code Set (ZCCS)；对称 Z‑Complementary Code Set (SZCCS)；补图熵与 AND‑product、并集的结构关系 |
| **系统优化与算法** | ①、⑤、⑧、⑪ | 联合波束赋形 + 目标波形匹配；RIS 相位矩阵的 CCM / SCA 求解；凸优化控制天线功率分配；NS‑3 中的 NYUSIM 实现与仿真平台 |

> **总体趋势**：  
> 1. **感知‑通信一体化**（ISAC）与 **可重构智能表面**（RIS）正从概念走向系统层面的联合优化，重点在于通过空间/时间资源分离来规避自干扰（SI）以及降低硬件成本。  
> 2. **灵活码率与低复杂度译码** 需求推动了极化码的自动同构（automorphism）解码框架及更大集合的 Z‑Complementary 序列的构造。  
> 3. **信息安全** 正在从传统的密码学转向 **信息论安全**（强保密、无条件安全）和 **通信复杂度** 的谱方法，以对抗日益智能化的干扰与窃听。  
> 4. **仿真基础设施**（如 NS‑3 + NYUSIM）得到完善，为 6G 级别的 Sub‑THz/ mmWave 系统提供统一、可复现的评估平台。  

下面分别对每篇论文的创新点、方法细节、实验验证以及潜在应用进行细致解读。  

---

## 二、热点方向与代表性工作  

### 1. 集成感知‑通信（ISAC）与多站雷达架构  
**代表论文**：① *Integrated Sensing and Communication in Coordinated Cellular Networks*  

**核心贡献**  
- 提出 **多站（multistatic）雷达架构**：在同一协同小区网络中，**不同基站**分别负责 ISAC 信号的 **发送** 与 **回波接收**，实现空间上对发送/接收的分离，从根本上消除了传统单站（monostatic）雷达中产生的 **自干扰（SI）**。  
- 设计 **联合发射/接收波束赋形**（joint transmit‑receive beamforming）优化问题：**最小化感知波束模式失配误差**，同时满足 **通信 QoS**（速率、误码）约束。  
- 该优化为 **非凸**，作者采用 **交替优化（alternating optimization）** 的子最优化算法，得到可行的次优解。  

**实验验证**  
- 通过数值仿真对比两种 **传统单站 ISAC 方案**（未分离发射/接收）以及 **改进的多站方案**。结果显示 **感知误差显著降低**，且在相同通信 QoS 下 **系统总体性能提升**。  

**意义解读（科普）**  
在未来的 6G 网络中，基站不再单纯只发信或只收信，而是像“雷达+通信双模”伙伴一样合作。把发射和接收交给不同的基站，就像把左耳和右耳分别交给两个朋友，互不干扰，从而让网络既能把信号发出去，又能精准“听到”目标的回波。  

---

### 2. RIS‑助力全双工（FD）网络  
**代表论文**：⑤ *Next-Generation Full Duplex Networking System Empowered by Reconfigurable Intelligent Surfaces*  

**核心贡献**  
- 将 **可重构智能表面（RIS）** 部署在 **小区边界**，利用其可编程相位对入射波进行 **反射波形调控**，主动 **塑造无线环境**，从而降低 **自干扰（SI）** 对 FD 基站的影响。  
- 构建 **系统 sum‑rate 最大化** 的联合优化模型：**FD 基站与用户的发射预编码（TPC）矩阵** 与 **RIS 相位移矩阵** 同时设计。  
- 为解决 **非凸** 的原问题，作者先利用 **MMSE–SR 关系** 将目标函数分解为两部分：  
  1. **TPC** 的闭式最优解（矩阵伪逆形式）  
  2. **RIS 相位** 的子问题，用 **复圆流形（Complex Circle Manifold, CCM）** 与 **逐次凸近似（SCA）** 两种算法迭代求解。  

**实验验证**  
- 仿真展示在 **多小区** 环境下，引入 RIS 可 **显著提升整体 sum‑rate**，尤其是 **cell‑edge** 用户的吞吐量提升明显。  
- 进一步分析表明，**RIS 相位优化** 能 **降低对 SI 抑制（SIC）精度的需求**，并 **削减基站天线数量**，从而 **降低硬件成本与功耗**（在反射元件数足够多的情况下尤为显著）。  

**意义解读**  
全双工就像“一边说话一边听”。如果说话声太大，自己听不清——这就是自干扰。RIS 相当于把房间的墙壁调成“吸音/导声”材料，让说话声被“巧妙折射”走开，留给自己足够的听觉空间。这样，即使硬件的干扰抑制不够强，系统也能正常工作，成本更低。  

---

### 3. 天线簇的效率‑相关性权衡  
**代表论文**：⑧ *Trade-off Between Optimal Efficiency and Envelope Correlation Coefficient for Antenna Clusters*  

**核心贡献**  
- 构建 **天线簇（cluster antenna）多端口 MIMO 性能评价理论**，重点量化 **总效率（total efficiency）**、**包络相关系数（ECC）** 与 **功率分配比例（Power Ratio）** 之间的相互制约。  
- 提出 **基于凸优化的馈线系数（feeding coefficients）求解**，并在约束中加入 **功率比例**，允许使用者在 **固定簇间功率分配** 的前提下 **同步优化效率与相关性**。  
- 通过 **四元件阵列** 与 **移动终端天线** 两个实例验证：展示 **效率↑、相关性↓** 的相互冲突关系，并提供 **Pareto 前沿** 曲线用于设计取舍。  

**实验验证**  
- 在 **MATLAB** 环境下进行数值求解，结果表明在 **功率比例固定** 时，提升 **效率** 必然导致 **ECC** 上升（即相关性变差），反之亦然。  
- 对比 **未加功率约束的传统优化**，新方法能更好地 **控制簇间功率不均衡**，满足实际硬件（如功放）对功率分配的限制。  

**意义解读**  
在 MIMO 天线阵列里，若两个天线“太像”会相互干扰（相关性大），但若让它们“各自发力”又可能导致能量浪费。该工作提供了一个数学工具，让设计师在 **“能源利用率”** 与 **“干扰程度”** 之间找到最合适的平衡点。  

---

### 4. Sub‑THz / mmWave 频段的 NYUSIM 实现（ns‑3）  
**代表论文**：⑪ *ns-3 Implementation of Sub-Terahertz and Millimeter Wave Drop-based NYU Channel Model (NYUSIM)*  

**核心贡献**  
- 在 **NS‑3** 网络仿真平台上实现 **NYU Drop‑based Channel Model (NYUSIM)**，覆盖 **0.5‑150 GHz** 频段，支撑 **UMi、UMa、RMa、InH、InF** 五大场景。  
- 解决了 **3GPP 统计通道模型（SCM）** 只能覆盖 **0.5‑100 GHz**、且 **模型简化** 的局限，提供更 **细粒度的时空簇落点（drop‑based）** 统计特性。  
- 开放源码，配套 **API** 与 **使用示例**，便于研究者在 **协议层、资源调度、波形设计** 等层面进行 **跨层仿真**。  

**实验验证**  
- 与原版 NYUSIM（MATLAB）对比，NS‑3 实现的 **路径损耗、时延扩展、角度扩展** 等关键指标保持 **误差 < 2 %**，验证了模型的准确性。  
- 在 **多用户上行、下行** 场景下展示了 **频谱效率随频率提升** 的趋势，为后续 **6G Sub‑THz** 频谱规划提供实验依据。  

**意义解读**  
想象在城市里用 **毫米波/亚太赫兹** 进行高速无线传输，信号会被建筑、车辆、人体等多种物体散射、衰减。NYUSIM 能像 **“天气预报员”** 为我们提供 **“信道地图”**，而 NS‑3 实现则让我们可以把这张地图直接放进 **网络仿真** 中，快速评估新协议或新算法的表现。  

---

## 三、编码理论与序列设计  

### 1. 自动同构（AED）下的率兼容极化码  
**论文**：② *Rate‑Compatible Polar Codes for Automorphism Ensemble Decoding*  

**创新点**  
- **Automorphism Ensemble Decoding (AED)**：利用极化码的 **对称性（automorphism group）** 进行并行子译码，降低 **SCL** 复杂度。  
- 首次系统化 **率兼容（rate‑compatible）** 码序列的构造方法：  
  - 证明 **“一位粒度”** 的码维度序列 **不可能** 保持所需的同构结构。  
  - 通过 **“更大步长”**（larger dimension steps）构造 **灵活的码率序列**。  
- 引入基于 **β‑expansion** 的 **合成信道排序**，确保每个子码均拥有 **预设的同构子群**。  

**实验**  
- 在 **5G NR** 设定的 **CRC‑aided SCL** 基准下，针对 **多种块长（128‑1024）**、**码率** 进行比较。  
- 在 **误码率（BER）** 与 **帧错误率（FER）** 上几乎匹配 **SCL** 性能，但 **解码复杂度下降约 30%–50%**。  

**意义**  
为 **无线系统**（尤其是 **5G/6G**）提供了 **“灵活码率”+“低功耗译码”** 的解决方案，可在 **用户速率变化**、**频谱资源调度** 时快速切换码率而无需重新设计码结构。  

---

### 2. 大规模 Type‑II Z‑Complementary Code Set（ZCCS）  
**论文**：④ *A Construction of Arbitrarily Large Type‑II Z Complementary Code Set*  

**创新点**  
- 采用 **扩展布尔函数（extended Boolean function）**、**Hamiltonian 路径** 与 **孤立顶点（isolated vertices）** 的组合，构造 **参数** 为  
  \[
  (p^{k+n},\,p^{k},\,p^{n+r}-p^{r}+1,\,p^{n+r})
  \]  
  的 **Type‑II ZCCS**（其中 \(p\ge2\) 为质数的幂）。  
- 与 **Type‑I ZCCS** 的传统上界  
  \[
  K \le M\Big\lfloor\frac{N}{Z}\Big\rfloor
 ]  
  \]  
  相比，**Type‑II** 提供 **\(K = M(N-Z+1)\)**，即 **码字数目更大**，提升 **多用户、多链路** 的资源分配能力。  
- 作为特例，能够直接产生 **\((p^{k},p^{k},p^{n})\)-CCC**（完备互补码集），对 **任意质数幂** 都适用。  

**意义**  
Z‑Complementary 序列在 **多载波调制（OFDM）**、**波形设计**、**雷达波形** 中用于 **降低互相干扰**（互相关）及 **提升峰均功率比（PAPR）**。本构造的 **规模可调、码字数多**，为 **大规模 MIMO** 与 **宽频带雷达** 提供了更丰富的序列库。  

---

### 3. 对称 Z‑Complementary Code Set（SZCCS）  
**论文**：⑨ *A Direct Construction of Optimal Symmetrical Z‑Complementary Code Sets of Prime Power Lengths*  

**创新点**  
- 通过 **多变量函数（Multi‑Variable Function, MVF）** 直接构造 **对称 Z‑Complementary Code Set（SZCCS）**，兼具 **前端** 与 **尾端** 零相关区（ZCZ）宽度。  
- 首次实现 **素数幂长度**（prime‑power length）下的 **最优 SZCCS**（码集大小达到理论上限），包含 **更大 ZCZ** 与 **更高集合规模**。  
- 证明 **已有的 ZCCS 与 SZCCS 构造** 都是该 MVF 方法的 **特例**，统一了之前分散的构造框架。  

**应用场景**  
- **宽频带广义空间调制（Generalized Spatial Modulation, GSM）** 训练序列：前后都有 ZCZ 可抑制 **插间干扰** 与 **尾部泄漏**，提升 **信道估计精度**。  
- **多用户上行同步** 与 **多路径雷达** 场景，能够在 **时频双端** 提供干扰抑制。  

---

### 4. 补图熵与图运算的结构等价  
**论文**：⑩ *Complementary Graph Entropy, AND Product, and Disjoint Union of Graphs*  

**创新点**  
- 在 **零错误 Slepian‑Wolf 编码** 中，**补图熵 \(\overline{H}\)** 是关键性能指标。该工作针对两类 **图运算**：**AND product (\(\wedge\))** 与 **并集 (\(\sqcup\))**，给出 **结构等价性**：二者的补图熵相差仅一个 **常数因子**。  
- 直接推导出 **两类情形下 \(\overline{H}\) 可线性化的条件** 完全一致，统一了此前分散的研究结果。  
- 进一步 **求解**：  
  1. **完美图的 AND product** 的
