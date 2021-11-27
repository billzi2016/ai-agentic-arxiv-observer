# 2021-11-23 · cs.IT · Part 1/1

> 论文数：9 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑11‑23 cs.IT 研究动态报告  

**数据来源**：该日期在 cs.IT（信息技术）类别下的 9 篇论文标题与摘要。  
**撰写原则**：严格依据摘要内容，不作臆断；保留所有专有名词、模型、数据集等英文原词；面向非专业读者进行科普解释；信息密度高、结构清晰。

---

## Ⅰ. 当日热点研究方向概览  

| 方向 | 关键词 | 关键技术/方法 | 代表性论文 |
|------|--------|----------------|-----------|
| **智能/可重构反射表面（IRS / RIS）在新场景中的应用** | active IRS、UAV‑mounted IRS、RIS‑assisted modulation、beamforming、covert communication | 主动放大、动态波束成形、能量效率优化、隐蔽通信、指数调制 | [1]、[3]、[4] |
| **无线供能与功率/能效优化** | Wireless Powered Communication Network (WPCN)、energy harvesting、propulsion energy | 交替迭代的 **successive convex approximation (SCA)**、**fractional programming**、能源公平约束 | [1]、[3] |
| **深度学习驱动的定位与感知** | CSI fingerprint、multiple base stations、uncertainty融合 | 分层神经网络、基于不确定性的加权融合 | [5] |
| **信息论与编码的基础突破** | MISO optical intensity channel、capacity bounds、self‑dual twisted GRS code、rate‑distortion (R‑D) sandwich bounds | 量化函数、止损变换、凸序、Lagrange 对偶、经验上界/下界估计 | [2]、[6]、[8] |
| **协同深度强化学习（CDRL）与无线资源分配** | semantic‑aware CDRL、heterogeneous federated DRL (HFDRL)、bandwidth allocation | 语义关联选择、联合训练损失+带宽优化、块迭代凸近似 (BSCA) | [7] |
| **分子通信的信道建模** | diffusion‑based MC、fully‑absorbing receivers、integral‑equation system | 负分子干扰模型、解析解+数值求解、粒子仿真验证 | [9] |

> **整体趋势**：  
> 1. **IRS 从被动向主动、从静态向移动平台迁移**（[1]、[3]），并结合 **高频（THz）**、**隐蔽** 与 **空间调制**（[4]）等新需求。  
> 2. **能效与公平性** 仍是系统设计的核心约束，采用 **交替凸优化** 与 **分数规划** 进行多目标权衡。  
> 3. **数据驱动方法**（深度学习、强化学习）正被引入传统通信物理层任务，如 **定位**（[5]）和 **协同学习**（[7]），并以 **不确定性度量** 或 **语义关联** 作为新型决策依据。  
> 4. **信息论基准** 通过更精细的数学工具（量化函数、凸序、止损变换）得到更紧的 **容量/压缩极限**（[2]、[8]），而 **代数编码** 通过结构化构造实现 **自对偶、MDS/NMDS** 性质（[6]）。  
> 5. **新兴通信介质**（分子）理论模型正向 **多接收器干扰** 与 **负分子源** 扩展，提供对微纳尺度网络的系统分析（[9]）。

---

## Ⅱ. 代表性工作详解  

### 1. **主动式 IRS 在无线供能网络中的首次引入**  
**论文**：*Throughput Maximization for Active Intelligent Reflecting Surface Aided Wireless Powered Communications*（[1]）  

- **系统设想**：在传统 **WPCN**（先能量收集、后信息上行）中，加入 **主动 IRS**（可以放大信号而非仅被动反射）。  
- **核心贡献**  
  1. **首个系统模型**：首次把 **active IRS** 与 **WPCN** 结合，提出 **加幅功率受限的加权和吞吐 (WST)** 最大化问题，以保证设备之间的公平性。  
  2. **算法框架**：使用 **successive convex approximation (SCA)** 与 **fractional programming** 交替求解，分别处理非凸约束与比值目标。  
  3. **三种波束成形方案**：  
     - **user‑adaptive**（针对每个用户单独调节）  
     - **uplink‑adaptive**（仅针对上行链路调节）  
     - **static**（固定波束）  
     为不同的实现复杂度提供了可选的折中方案。  
  4. **关键发现**：  
     - 与 **被动 IRS** 相比，**active IRS** 能显著提升 **WST**，并在相同功耗下实现更大覆盖范围。  
     - 对于 **部署位置**，主动 IRS 更适合放在靠近终端设备的位置，而非传统的对称放置。  

- **实验**：数值仿真展示了三种波束策略的性能差距，证实主动 IRS 的能效优势。

---

### 2. **UAV‑mounted IRS 与 THz 隐蔽通信的跨层设计**  
**论文**：*Aerial Intelligent Reflecting Surface Enabled Terahertz Covert Communications in Beyond‑5G Internet of Things*（[3]）  

- **系统设想**：在 **THz** 频段部署 **UAV‑mounted IRS (UIRS)**，实现 **IoT** 场景下的 **保密（covert）数据** 传输；另有一架 **协作干扰 UAV** 产生 **人工噪声 (AN)** 以欺骗潜在的未调度用户（即“对手”）。  

- **核心贡献**  
  1. **多目标能效模型**：提出 **minimum average energy efficiency (mAEE)** 优化目标，兼顾 **隐蔽吞吐** 与 **推进能耗**。  
  2. **完整的联合优化变量**：  
     - **二进制用户调度**、AP **功率分配**、AN **最大功率**、IRS **波束成形**、两架 UAV **轨迹规划**。  
  3. **求解方法**：因问题 **非凸**，采用 **block successive convex approximation (BSCA)** 将整体问题拆分为一系列 **凸子问题**，迭代求解至收敛。  
  4. **系统层级分析**：提供 **复杂度** 与 **收敛性** 分析，设计出 **低复杂度整体算法**。  

- **实验与结果**：相较于不使用 IRS、单 UAV、或不进行协同干扰的基线方案，所提方案在 **隐蔽吞吐** 与 **推进能耗** 上均实现显著提升。

- **创新点对比**：与 [1] 的 **主动放大** 不同，本文的 IRS 仍为 **被动**（仅调相）但通过 **UAV 动态部署** 与 **THz** 超宽带特性实现 **空间-频率** 双重隐蔽。

---

### 3. **RIS‑辅助的接收空间移位键控（RQSSK）**  
**论文**：*RIS‑Assisted Receive Quadrature Space‑Shift Keying: A New Paradigm and Performance Analysis*（[4]）  

- **系统设想**：在 **6G** 设想的 **RIS‑based index modulation (IM)** 中，引入 **接收端的复数（实、虚）维度**，形成 **RIS‑RQSSK**。  
- **核心技术**  
  1. **双维度指数调制**：利用 **RIS** 将信号同向 **实部** 与 **虚部** 两个接收天线分别映射，实现 **频谱效率** 的提升。  
  2. **低复杂度检测**：提出 **greedy detector (GD)**，只需比较每个天线在每个维度上的能量大小，即能实现 **最大能量判决**。  
  3. **波束优化**：构建 **max‑min** SNR 优化问题；通过 **拉格朗日对偶** 将原多变量问题化为 **单变量方程**，得到闭式解。  
  4. **误码率分析**：推导 **平均误比特率 (ABEP)** 的 **上界**，并通过仿真验证。  

- **实验**：数值结果显示，随着 **接收天线数** 增加，RQSSK 的 **ABEP** 明显低于传统 **RIS‑QSSK**、**RIS‑SISO‑IM** 等基准。

- **意义**：提供一种 **硬件友好、检测复杂度低** 的 RIS‑基 **空间调制** 方案，为 **6G** 中的 **高效频谱利用** 打开新思路。

---

### 4. **深度学习驱动的 CSI 指纹多基站定位**  
**论文**：*Reliable Deep Learning based Localization with CSI Fingerprints and Multiple Base Stations*（[5]）  

- **任务背景**：利用 **上行 CSI**（信道状态信息）进行 **UE（用户设备）定位**，已是经典的指纹定位方式。  

- **两种架构的对比**  
  1. **全局单网络**：把所有基站的 CSI 拼接成一个“大指纹”，喂给单一 **神经网络 (NN)**。  
  2. **分布式多网络**：每个基站单独训练一个 **NN** 估计 UE 位置信息，随后 **基于每站不确定性**（如预测方差）进行 **加权融合**。  

- **核心贡献**  
  - 证明 **分布式方式** 能在 **信道波动**、**多路径干扰** 情况下提供 **更高定位精度**。  
  - 引入 **不确定性量化**（如 **Monte‑Carlo dropout** 或 **贝叶斯 NN** 的方差）作为 **融合权重**，实现 **鲁棒的全局位置信息**。  

- **实验**：在公开的 **室内/室外 CSI 数据集** 上对比两种方案，分布式方式在 **均方根误差 (RMSE)** 上下降约 **15%**，尤其在 **信噪比低** 时优势更为显著。

- **科普要点**：该工作告诉我们，**让每座基站“自己先说好”，再结合每个人的自信程度来投票**，比“一口气把所有信息喂给同一个人”更可靠。

---

### 5. **MISO 光强信道容量的细致界定**  
**论文**：*On the Capacity of MISO Optical Intensity Channels With Per‑Antenna Intensity Constraints*（[2]）  

- **系统模型**：**多输入单输出 (MISO)** 的 **光强通道 (OIC)**，每根发光天线都有 **峰值强度约束** 与 **平均强度约束**（两种约束形式：等成本 EC‑OIC 与有上限的 BC‑OIC）。  

- **理论工具**  
  - 使用 **分位函数（quantile function）**、**止损变换（stop‑loss transform）** 与 **非负随机变量的凸序** 对 **输入信号分布** 进行 **等价变换**。  
  - 通过 **分解定理** 将 MISO 多天线问题降维为 **SISO**（单输入单输出）等价信道，并加入 **若干止损均值约束**。  

- **主要成果**  
  - 给出 **上下界**（capacity lower/upper bounds），并在 **高 SNR** 与 **低 SNR** 两端给出 **渐近表达式**。  
  - 解析表明：**每根天线的平均强度上限** 对整体容量的影响在 **低 SNR** 区域尤为显著，而 **峰值强度约束** 主导 **高 SNR** 区的容量极限。  

- **意义**：为 **可见光通信 (VLC)**、**LiFi** 等光学无线系统提供了 **更精细的容量分析框架**，帮助设计符合 **LED** 功率限制的调制方案。

---

### 6. **自对偶扭曲广义 Reed‑Solomon 编码**  
**论文**：*Self‑dual twisted generalized Reed‑Solomon codes*（[6]）  

- **编码背景**：**Reed‑Solomon (RS)** 码是经典的 **MDS (Maximum Distance Separable)** 码。**扭曲广义 RS (twisted GRS)** 通过在校验矩阵中加入 **“扭曲项”**，可获得更灵活的参数组合。  

- **核心技术**  
  1. 给出 **任意 hook h 与 twist t** 的 **校验矩阵** 显式构造式。  
  2. 推导 **必要且充分条件**：当 **h ≥ t** 时，满足 **自对偶**（即码本等于其对偶码） 的判据。  
  3. 基于该判据构造出 **Singleton 缺陷** 很小（即接近 MDS）的 **自对偶码**，其中 **部分码** 达到 **MDS** 或 **NMDS (Nearly MDS)** 水平。  

- **研究价值**：自对偶码在 **密码学**（如 **McEliece** 公钥体制）与 **纠错**（对称性简化译码）中有重要应用。该工作提供了 **系统化的构造方法**，为后续 **高效译码** 与 **安全编码** 打下理论基础。

---

### 7. **语义感知的协同深度强化学习**  
**论文**：*Semantic‑Aware Collaborative Deep Reinforcement Learning Over Wireless Cellular Networks*（[7]）  

- **问题设定**：多个 **异构 DRL 代理** 在 **无线蜂窝网络** 中共享经验，以完成 **实时、资源受限** 的任务。挑战包括：  
  - 任务/环境差异、  
  - 时间约束、  
  - 无线带宽受限。  

- **创新算法**：  
  - **Semantic‑aware CDRL**：先通过 **语义关联度**（如任务目标相似性、状态空间重叠）挑选 **最相关的代理子集**（**HFDRL**）。  
  - **联合优化**：在选定子集上同步 **训练损失** 与 **无线带宽分配**，使用 **块迭代凸近似 (BSCA)** 求解。  

- **实验**：在 **仿真的多任务强化学习场景**（如路径规划、资源调度）中，所提方法在 **收敛速度** 与 **最终奖励** 上均超过 **传统联邦 DRL**、**随机子集选择** 等基线。  

- **科普解释**：想象一群不同专业的机器人需要一起解决任务，每个人先根据“语言相似度”判断自己能帮助谁，再在有限的
