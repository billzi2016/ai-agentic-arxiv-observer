# 2024-05-02 · cs.IT · Part 1/1

> 论文数：21 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑05‑02 cs.IT 每日研究动态报告  

**总体概览**  
本日共收录 21 篇 cs.IT 类论文，研究主题聚焦在以下四大热点：  

1. **集成感知与通信（ISAC）与可重构/全息智能表面**（包括 IOS、RHS、SIM 等），侧重波形设计、硬件失真建模与能效优化。  
2. **极大天线阵列（XL‑MIMO / Massive MIMO）与近场定位/波束形成**，涉及无需 CSI 反馈的 FDD 系统、近场定位算法以及可动天线阵列。  
3. **编码与信息论前沿**（Reed‑Solomon、Golay、子空间码、哈希函数误差更正、Wyner‑Ziv 单次压缩等），强调复杂度降低、结构通用性以及新型度量（Waste Factor）。  
4. **系统稳定性、资源调度与机器学习驱动的优化**，包含放大中继网络的稳定增益分析、动态波束成形的 EMF 曝露评估、深度展开（deep‑unfolding）在 RSMA 资源分配中的应用以及聚类稳定性理论。

下面分主题对每篇论文的核心贡献、技术手段、实验场景与创新亮点进行详细梳理，并在章节末给出值得关注的趋势与研究前景。

---

## 1. 集成感知与通信 / 可重构/全息智能表面（ISAC、IOS、RHS、SIM）

### 1.1 代表性工作概览  

| 编号 | 论文标题 | 关键技术 | 主要贡献 | 场景/实验 |
|------|----------|----------|----------|-----------|
| **[1]** | *Can FSK Be Optimised for Integrated Sensing and Communications?* | 频移键控 (FSK) 波形、模糊函数 (AF) 旁瓣抑制、相位最小‑最大优化 | 通过对随机 FSK 的 AF 旁瓣水平进行概率分布分析，发现独立频率调制会产生不可控的旁瓣峰值 (PSL)。提出基于最小‑最大优化的子脉冲初始相位设计，使 AF PSL 接近传统雷达波形，而不影响数据速率或接收复杂度。 | 数值仿真验证相位优化在大子脉冲数和调制阶数下对误码率的影响可忽略。 |
| **[6]** | *Multi‑user ISAC through Stacked Intelligent Metasurfaces: New Algorithms and Experiments* | 堆叠智能超表面 (SIM)、联合波束成形、CRB 最小化、交替优化 (AO) 与半正定松弛 (SDR) | 将 SIM 引入 ISAC，建立扩展目标响应矩阵模型；在保证通信用户 SINR 与发射功率约束的前提下，联合优化基站波束和 SIM 端到端传输矩阵，以最小化目标参数的克拉美–罗下界 (CRB)。实现了算法–实验一体化平台。 | 实验平台验证所提 AO/SDR 算法在通信速率与目标估计误差上均优于基线方案。 |
| **[7]** | *Achievable Rate Analysis of Intelligent Omni‑Surface Assisted NOMA Holographic MIMO Systems* | 全向式智能表面 (IOS)、全息 MIMO、NOMA、硬件失真 (HWIs) | 建立 IOS 辅助的全息 MIMO 系统模型，推导基于矩匹配近似的 NOMA **Ergodic Rate Lower Bound**；对无限 IOS 元件与连续孔径进行渐近分析；揭示硬件失真导致高 SNR 区间速率饱和。 | 仿真对比 NOMA 与 OMA，证实 NOMA 在全息系统中获得更高速率。 |
| **[8]** | *Energy‑Efficient Reconfigurable Holographic Surfaces Operating in the Presence of Realistic Hardware Impairments* | 可重构全息表面 (RHS)、开关控制、能效最大化、特征值分解 (ED) 与奇异值分解 (SVD) | 首次把能效最大化问题拆分为 RHS 元件系数、数字波束、总功率与功率分配四个子问题；提出低复杂度 **ED** 方法最大化特征通道增益；在考虑 HWIs 的前提下，用 SVD 设计数字波束；理论给出能效上界并通过仿真证明优于全数字波束和基于相移阵列 (PSA) 的混合波束。 | 数值实验显示在 HWIs 影响下，开关‑RHS 能效提升约 30%~45%。 |
| **[9]** | *Performance Analysis of Reconfigurable Holographic Surfaces in the Near‑Field Scenario of Cell‑Free Networks Under Hardware Impairments* | RHS 近场、Cell‑Free 网络、相位移误差 (PSE) 与硬件失真 (HWI)、随机几何学 | 提出基于局部 CSI 的 RHS 近场波束设计与中心处理单元的 MMSE 数字波束；利用随机几何学推导近场 **Spectral Efficiency** 解析式；分析 PSE 与 HWI 对高 SNR 区间的限制，并给出通过增大 BS 数目抵消失真的方案。 | 仿真对比近场与远场模型，证实近场模型在大 RHS 尺寸下提供更高的 ergodic SE。 |
| **[10]** | *Ergodic Spectral Efficiency Analysis of Intelligent Omni‑Surface Aided Systems Suffering From Imperfect CSI and Hardware Impairments* | IOS、两时尺度波束设计、最小均方误差 (MMSE) 估计、统计 CSI | 建立完整的 **CSI 误差 + HWIs** 统计模型，先用线性 MMSE 估计等价通道；在两时尺度协议下，分别对 AP 主动波束 (MMSE 合成) 与被动 IOS 波束 (统计 CSI 最大化上界) 进行设计；理论与仿真展示 HWIs 在高功率区对 SE 的显著削弱，可通过增加 AP 天线数进行补偿。 | 通过 Monte‑Carlo 验证两时尺度方案在不同 HWIs 级别下的 SE 表现。 |

#### 1.2 共同技术趋势  

1. **硬件失真 (HWIs) 与相位误差 (PSE) 成为系统性能瓶颈**。[7]、[8]、[9]、[10] 均在模型中显式加入收发端硬件失真的统计描述，并发现高 SNR 区间速率/谱效能出现饱和。研究趋向于：  
   - 设计 **失真感知的波束/相位优化**（如[8]的 ED 方法、[9]的局部 CSI 设计），  
   - 通过 **部署密度**（增大 BS/天线数）或 **双时尺度协议**（[10]）来缓冲失真影响。  
2. **全息/全向智能表面 (RHS / IOS) 的能效提升**。[8] 将 **开关控制** 与 **特征值分解** 结合，实现比传统全数字或相移阵列更高的 EE。该思路在硬件成本受限的 6G 场景中极具吸引力。  
3. **ISAC 与可重构表面深度耦合**。[6] 首次在 **Stacked Intelligent Metasurfaces** 上实现对目标响应矩阵的完整估计，表明 **表面层级化** 能够同时满足高精度感知与多用户通信的 SINR 需求。  
4. **波形层面的雷达/通信融合**。[1] 通过 **相位最小‑最大优化** 在 FSK 波形中平衡感知旁瓣与通信速率，提供了传统频率编码雷达与现代调制技术融合的一个可行方向。  

#### 1.3 未来值得关注的研究方向  

- **联合硬件失真建模与机器学习**：当前多采用统计模型（Gaussian、随机变量），可探索基于 **深度生成模型** 对真实 HWIs 进行端到端学习，提高鲁棒性。  
- **多层次 (stacked) 超表面网络的协同设计**：在大规模部署下，如何在 **网络层面**（如 Cell‑Free）统一管理多个 SIM / RHS，实现全局 CRB 最小化或能效最优。  
- **全息 MIMO 与 NOMA / RSMA 融合**：[7] 的 NOMA 与全息 MIMO 结合展示潜在高频段多用户接入优势，后续可进一步考虑 **RSMA** 与 **短距全息** 结合，以兼顾频谱效率与鲁棒性。  

---

## 2. 极大天线阵列、近场定位与可动天线  

### 2.1 代表性工作  

| 编号 | 论文标题 | 技术要点 | 贡献点 | 实验/仿真 |
|------|----------|----------|--------|-----------|
| **[2]** | *Splitting Messages in the Dark – Rate‑Splitting Multiple Access for FDD Massive MIMO Without CSI Feedback* | 2D‑Newtonized OMP (2D‑NOMP) 重建 DL CSI、误差协方差矩阵 (ECM) 估计、RSMA 预编码 | 在 **无 CSI 反馈** 场景下，用上行导频恢复 DL 通道参数的部分不变性；提出基于 **Fisher 信息矩阵** 的 ECM 估计，并在此基础上进行 RSMA 预编码，显著抑制多用户干扰 (MUI)。 | 仿真显示在实际 FDD Massive MIMO 设置下，ECM 估计是实现 RSMA 增益的关键。 |
| **[3]** | *Low‑Complexity Near‑Field Localization with XL‑MIMO Sectored Uniform Circular Arrays* | sectored Uniform Circular Array (sUCA)、极坐标反投影、FFT 加速 | 通过极坐标下的 **后投影算法** 实现目标检测；解析 **角度/距离分辨率** 的零交叉点间隔并给出消除栅瓣的最小天线数；利用 FFT 实现 **百倍** 计算加速。 | 大规模仿真验证分辨率分析并对比传统算法，定位误差显著降低，运行时间在大天线数下提升数百倍。 |
| **[13]** | *Movable Antenna Enhanced Wireless Sensing Via Antenna Position Optimization* | 可动天线 (MA) 阵列、CRB 角度估计、闭式全局最优解、交替优化 | 推导天线位置对 **AoA** CRB 的显式影响；在 1D MA 中给出闭式全局最优位置；在 2D MA 中针对 **min‑max** CRB 提出圆形区域下的解析解以及一般形状的上下界；设计交替优化算法获得局部最优。 | 与固定位置 ULA/UPA 相比，1D/2D MA 在 CRB 与实际 MSE 上均有显著下降。 |
| **[12]** | *On the Impact of Dynamic Beamforming on EMF Exposure and Network Coverage: A Stochastic Geometry Perspective* | 动态波束成形、随机几何学、多余弦天线模型、SCAIU 指标 | 引入 **多余弦天线模式** 更精确捕捉主/侧瓣；利用 Gershgorin 类似的随机几何模型推导 EMF 曝露 (EMFE) 与覆盖概率的 CDF；提出 **SCAIU** 指标平衡 active 用户 SINR 与 idle 用户 EMFE；理论与仿真表明 64 天线时 idle EMFE 在 60 m 之外可忽略，活跃用户 SINR>10 dB 与 EMFE<‑50 dBm 需要 >256 天线。 | 同时验证了多余弦模型相较传统模型误差下降至 <2%。 |

### 2.2 共同技术趋势  

1. **近场效应的系统性建模与算法加速**：随着 XL‑MIMO 天线规模的提升，**近场定位** 成为必然需求。[3] 通过极坐标后投影和 FFT，将原本 O(N³) 的计算降至 O(N log N)。类似思路可推广到 [9] 中的 RHS 近场波束设计。  
2. **天线可动性 (Movable Antenna) 与阵列几何优化**：[13] 证明天线位置的 **几何自由度** 直接决定 AoA 估计的 CRB，提供闭式解析和交替优化方案，为 **可重构硬件平台**（如可伸缩天线阵）提供理论依据。  
3. **无需 CSI 反馈的 FDD Massive MIMO**：传统 FDD 系统受限于大量反馈开销，[2] 利用 **2D‑NOMP** 复用上行导频提取频率不变特性，并通过 **ECM** 评估误差，这在 **低功耗、低时延** 的新型网络（如 URLLC）中极具价值。  
4. **健康安全视角的波束设计**：[12] 从 **电磁辐射安全** 的角度出发，将 **EMF 曝露** 与 **覆盖概率** 同时建模，提出 **SCAIU** 指标，为监管机构制定 5G/6G 天线部署指南提供量化依据。  

### 2.3 未来值得关注的方向  

- **混合可动/固定天线的协同优化**：结合 [13] 的 MA 优化与 [3] 的 sUCA 近场定位，可在同一平台实现定位精度与波束增益的双重提升。  
- **端到端的近场感知‑通信闭环**：把 **感知误差模型**（如 CRB）反馈到 **波束形成/资源调度**（如 RSMA、NOMA），形成闭环自适应系统。  
- **大规模天线的健康安全约束下的算法设计**：在满足 SCAIU 指标的前提下，进一步研究 **低功耗波束切换**、**动态子阵列激活** 等方式，以兼顾能效与 EMF 安全。  

---

## 3. 编码理论、信息论与新度量  

### 3.1 主要创新工作  

| 编号 | 论文标题 | 编码/理论工具 | 创新点 | 实验/验证
