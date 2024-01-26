# 2024-01-22 · cs.IT · Part 1/1

> 论文数：18 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑01‑22 cs.IT 每日研究动态报告**  
（共 18 篇论文，涵盖天线系统、智能表面、MIMO‑OFDM、UAV、优化理论、信息论与隐私、边缘计算、联邦学习、语义通信等前沿方向）

---

## Ⅰ‑概览

2024‑01‑22 的 cs.IT 板块呈现出 **“智能天线‑感知‑优化”** 的强烈聚焦。  
- **智能/可重构天线（RIS、Fluid Antenna、Dynamic Metasurface Antenna）** 相关工作 7 篇，占比近 40%。  
- **大规模/分布式天线系统**（Distributed Antenna、Massive MIMO、Near‑Field定位） 4 篇。  
- **无线资源优化与新型算法**（非凸/全局/分布式优化、GRAND 解码、代码本生成） 5 篇。  
- **6G/THz、UAV、全双工、边缘计算、弹性计算** 作为系统层面的实验平台出现 4 篇。  
- **信息论/隐私、感知‑失真‑感知权衡** 与 **联邦学习** 形成两个跨学科的热点。

以下内容按研究方向进行归类、先概述共性，再逐篇阐释核心贡献、技术要点、实验场景与应用前景，并在最后提出值得关注的趋势。

---

## Ⅱ‑热点方向与代表性工作

### 1. 可重构智能表面 (RIS) 与 可编程元表面（Metasurface）技术  

| 编号 | 工作题目 | 关键技术 | 主要贡献 |
|------|----------|----------|----------|
| **[7]** | Maximizing Spectral and Energy Efficiency in Multi‑user MIMO OFDM Systems with RIS and Hardware Impairment | 3 类 RIS：Reflective‑Passive、STAR‑RIS、Multi‑Sector BD‑RIS | 建立 **联合MIMO预编码 + RIS 参数优化** 的数理模型；在多子载波 OFDM 中证明 **即使 RIS 元件数目有限** 也能显著提升 SE/EE；提出 **STAR‑RIS 与 BD‑RIS 的资源分配算法**，展示其优于传统 RIS 的表现。 |
| **[12]** | Personalized Over‑the‑Air Federated Learning with Personalized Reconfigurable Intelligent Surfaces | 多用户自适应 RIS、OTA‑FL、跨层资源调度 | 首个将 **个性化 RIS** 引入 **OTA‑FL** 场景；提出 **PROAR‑PFed** 算法，联合优化 **发射功率、局部迭代次数、RIS 相位**；给出 **非凸、非 i.i.d.** 数据集下的收敛分析，并在 **Fashion‑MNIST** 上实现显著误差降低。 |
| **[10]** | Joint Near‑Field Target Tracking and Communications with Full Duplex Holographic MIMO | 全双工全息 MIMO、Dynamic Metasurface Antennas (DMA) | 将 **近场 Fresnel 近似** 扩展到 **元表面**；设计 **子空间跟踪 + DMA‑混合 A/D** 接收、**DMA‑混合 A/D** 发送的 **和比率最大化** 方案；在仿真中展示 **同时完成多用户通信与目标跟踪** 的可行性。 |
| **[9]** | Near‑Field Localization with 1‑bit Quantized Hybrid A/D Reception | 超大尺寸 DMA、1‑bit ADC、混合 A/D | 采用 **伪谱扫描 + DMA‑模拟组合** 定位方法，利用 **1‑bit ADC** 仍能在 **近场** 达到 **三维定位**；模拟结果表明 **DMA 尺寸扩大** 时定位误差显著下降。 |
| **[4]** | Performance Analysis of Fluid Antenna‑aided Backscatter Communications Systems | **Fluid Antenna (FA)**、背散射通信 (BC) | 首次对 **FA 读取端** 的等效信道 **CDF** 进行解析；推导 **Outage Probability (OP)** 与 **Delay Outage Rate (DOR)** 的闭式表达式；高 SNR 近似表明 **FA 能显著降低 OP 与 DOR**，相较于单天线读端提升约 2‑3 dB。 |
| **[1]** | Massive Synchrony in Distributed Antenna Systems | 分布式天线系统（DAS）相位校准 | 采用 **信号处理的严谨误差分析**，揭示 **“谁测谁”拓扑** 在规模扩大时标定误差可能无界；证明 **全局统一标定**（一次求解）在任意拓扑下都是最优方案，提供 **线、环、二维面** 三类拓扑的具体数值示例。 |
| **[3]** | Simultaneous Blind Demixing and Super‑resolution via Vectorized Hankel Lift | 向量化 Hankel 矩阵、凸优化 | 将 **盲去混合+超分辨率** 转化为 **低秩矩阵分离**，利用 **每个向量化 Hankel 矩阵的低秩结构** 提出 **Convex Recovery** 方法；理论上要求样本数 $n \gtrsim K s r \log(sn)$ 即可实现精确恢复；实验验证了 **恢复质量与运算时间** 的双重优势。 |

**共性与趋势**  
- **硬件‑算法协同**：所有 work 均围绕 **“硬件可编程（RIS/FA/DMA）+ 信号/算法优化”** 进行系统级设计，体现 6G 时代 **软硬一体化** 的研发路径。  
- **全双工/混合 A/D** 与 **低分辨率 ADC**（如 1‑bit）逐渐被证实在 **近场感知** 场景中仍能保持可接受的性能，预示 **低功耗、低成本** 接收前端的潜力。  
- **全局标定/统一相位配置**（[1]）与 **统一码本共享**（[18]）表明 **系统尺度化** 关键在于 **一次性全局优化** 而非分散迭代。  

---

### 2. 大规模/分布式天线系统与近场感知  

| 编号 | 工作题目 | 关键系统 | 核心创新 |
|------|----------|----------|----------|
| **[1]** | Massive Synchrony in Distributed Antenna Systems | Distributed Antenna System (DAS) | 通过 **信号处理误差界** 证明 **全局校准最优**，并给出 **拓扑依赖的误差上界**。 |
| **[4]** | Performance Analysis of Fluid Antenna‑aided Backscatter Communications Systems | Fluid Antenna (FA) + Backscatter | 解析 **FA 读取端的等效信道 CDF**，并给出 **OP 与 DOR** 的闭式解，展示 **FA 在 BC 中的增益**。 |
| **[9]** | Near‑Field Localization with 1‑bit Quantized Hybrid A/D Reception | 超大 DMA + 1‑bit ADC | 通过 **伪谱 + DMA 模拟组合** 实现 **三维近场定位**；验证 **DMA 尺寸** 与 **定位精度** 成正比。 |
| **[10]** | Joint Near‑Field Target Tracking and Communications with Full Duplex Holographic MIMO | Full‑Duplex Holographic MIMO + DMA | 将 **Fresnel 近似** 与 **DMA 子空间跟踪** 结合，实现 **通信 + 跟踪** 双任务。 |
| **[15]** | Performance Analysis of 6G Multiuser Massive MIMO‑OFDM THz Wireless Systems with Hybrid Beamforming under Intercarrier Interference | THz Massive MIMO‑OFDM + Hybrid Beamforming | 引入 **载波频偏 (CFO) → ICI** 的三维宽带 THz 信道模型，提出 **两阶段宽带混合波束成形**（Riemannian‑优化 + ZF），并通过 **降低干扰的目标函数** 实现 **低时延、较高 SE**。 |

**共性**：这些工作围绕 **“大规模天线阵列在近场/THz/背散射等非常规信道下的信道建模、性能分析与波束/定位算法”** 展开，体现了 **从宏观系统设计到微观硬件细节** 的完整链路研究。  

---

### 3. 资源分配、优化方法与算法框架  

| 编号 | 工作题目 | 研究范式 | 主要贡献 |
|------|----------|----------|----------|
| **[8]** | A Survey of Recent Advances in Optimization Methods for Wireless Communications | 综述 | 完整梳理 **非凸、全局、整数、分布式、学习驱动** 四大类优化技术在 1G‑5G‑6G 场景中的 **问题特征、算法实现、结构利用**；提出 **“算法匹配问题结构”** 的设计原则。 |
| **[6]** | ORBGRAND: Achievable Rate for General Bit Channels and Application in BICM | 信息解码 (GRAND) | 将 **ORBGRAND** 的可实现率从 **AWGN** 推广到 **任意二进制输入、任意输出分布的记忆无关比特通道**；给出 **可计算的可实现率下界**，并在 **BICM** 中展示 **容量逼近误差** 极小。 |
| **[5]** | The complexity of elliptic normal bases | 代数基 (椭圆正规基) | 给出 **椭圆正规基** 乘法表的 **上界复杂度**，并分析 **特殊向量的权重**；为 **低复杂度有限域算术** 提供理论依据。 |
| **[16]** | Approximation of Pufferfish Privacy for Gaussian Priors | 隐私保护 (Pufferfish) | 使用 **Monge 最优传输** 推导 **Laplace 噪声尺度** 使 **$(\epsilon,\delta)$‑pufferfish** 成立；扩展至 **高斯混合模型 (GMM)**，实现 **统计不可区分** 的隐私保障。 |
| **[14]** | Rate‑Distortion‑Perception Tradeoff Based on the Conditional‑Distribution Perception Measure | 信息‑感知权衡 (RDP) | 在 **无共享随机性** 前提下，给出 **离散/连续源** 的 **单字母 RDP 函数**；证明 **零感知损失** 伴随 **3 dB** 失真惩罚；针对 **高斯向量** 提出 **逆水填 (reverse water‑filling) 方案**。 |
| **[11]** | Energy‑aware Trajectory Optimization for UAV‑mounted RIS and Full‑duplex Relay | UAV 轨迹 + 能耗模型 | 为 **UAV‑RIS** 与 **UAV‑FDR** 建立 **重量‑功耗耦合模型**；提出 **TDMA‑调度 + 轨迹优化** 的 **最小能耗 / 最小率** 组合问题；仿真显示 **能耗约束** 对最优航线有决定性影响。 |
| **[13]** | Uncoded Storage Coded Transmission Elastic Computing with Straggler Tolerance in Heterogeneous Systems | 弹性计算 + 异构资源 | 引入 **USCTEC** 框架，在 **不同计算/存储速率** 与 **容错** 条件下 **最小化期望完成时间**；提供 **最优解（放宽存储）** 与 **启发式算法（异构存储）**，仿真表明相对 **循环存储** 有 **显著加速**。 |
| **[17]** | Computation Rate Maximization for Wireless Powered Edge Computing With Multi‑User Cooperation | 无线供电 MEC + 多用户协作 | 设计 **多设备协作‑分段任务划分** 模型，联合 **时间/数据/功率** 资源分配；提出 **内点法 + 优先级迭代** 以及 **深度学习加速** 三层求解框架，性能接近 **枚举搜索**，但计算时间缩短数十倍。 |

**共性**：这些论文均强调 **“算法‑模型‑实现闭环”**：先给出 **精细的系统/能耗/隐私/感知模型**，再通过 **凸/非凸、全局、分布式或学习驱动** 的 **求解技术** 获得 **可执行解**，并通过 **数值实验或仿真** 验证。  

---

### 4. 物联网（IoT）与低时延/高可靠传输  

| 编号 | 工作题目 | 关键技术 | 亮点 |
|------|----------|----------|------|
| **[2]** | Data‑oriented Coordinated Uplink Transmission for Massive IoT System | CKM（Channel Knowledge Map）+ 侧信息协作 | 使用 **位置‑基 CKM** 或 **稀缺信道侧信息** 实现 **集群上行协作**；通过 **数据‑导向短包性能指标**（数据量、带宽）评估；结果显示 **CKM** 对范围提升依赖 **静态分量强度**，而 **侧信息** 更稳健但对错误敏感。 |
| **[15]**（同上） | … | THz‑MIMO‑OFDM + CFO/ICI | 关注 **频偏导致的跨子载波干扰**，对 **大规模 IoT**（如 VR/AR）场景的 **时延‑频谱‑能效** 进行系统评估。 |

**共性**：两篇工作都聚焦 **“极短报文、极低时延、极高可靠”** 的 **URLLC‑IoT** 场景，分别从 **空间协作**（CKM）和 **频域干扰**（CFO‑ICI）角度提供 **系统层面的性能上限** 与 **实现建议**。

---

### 5. 图像/语义通信与生成式学习  

| 编号 | 工作题目 | 关键概念 | 创新点 |
|------|----------|----------|--------|
| **[18]** | Codebook‑enabled Generative End‑to‑End Semantic Communication Powered by Transformer | 代码本 + Transformer + 生成式语义通信 | 提出 **“向量‑到‑索引 Transformer”**，利用 **高质量代码本** 抵消 **信道噪声** 对索引的破坏；在 **图像生成** 任务上实现 **视觉感知显著提升**，优于 **JPEG+LDPC** 与传统 **JSCC**。 |
| **[6]**（同上） | ORBGRAND … | 软信息解码 | 虽然主要聚焦在 **错误控制**，但其 **几乎达到信道容量** 的特性为 **低功耗、低时延的语义层传输** 提供了可靠的 **硬件实现** 基础。 |

**共性**：通过 **“语义/生成”+“硬件友好的编解码”** 的组合，突出 **在极端信道噪声下仍能保持感知质量** 的需求，预示 **未来通信将从比特可靠性
