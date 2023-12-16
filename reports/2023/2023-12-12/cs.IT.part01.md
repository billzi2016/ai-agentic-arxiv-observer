# 2023-12-12 · cs.IT · Part 1/1

> 论文数：7 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑12‑12 cs.IT 研究动态报告  

## 1. 本日热点概览  

1. **数据驱动的无线信道建模**：两篇论文围绕**Channel Knowledge Map (CKM)** 与 **Movable‑Antenna (MA)** 的空间信道预测展开，聚焦“多少采样数据足以保证预测精度”、以及如何利用 **compressed sensing** 充分挖掘多路径场响应结构。  
2. **深度学习赋能的物理层安全**：一篇工作提出 **auto‑encoder + Friendly Jamming (FJ)** 的联合设计，进一步引入 **MINE（Mutual Information Neural Estimation）** 在缺失 CSI（Channel State Information）情形下实现保密。  
3. **语义感知网络的时效性指标**：利用 **Rate‑Splitting Multiple Access (RSMA)** 在下行多用户系统中最小化 **Age of Incorrect Information (AoII)**，展示了在多用户干扰环境下 RSMA 相对传统 SDMA 的优势。  
4. **代数编码理论的深化**：两篇论文分别研究 **skew constacyclic 代码** 与 **(σ,δ)-polycyclic 代码** 在 **Ore extension** 环境下的结构、对偶、以及构造高安全性 **Linear Complementary Pairs (LCPs)** 的新方法。  
5. **可见光定位对硬件退化的鲁棒性**：通过 **misspecified Cramér‑Rao bound (MCRB)** 与 **ML/MML** 估计，量化 LED 发光通量衰减对定位精度的影响，并提出联合估计方案。  

从整体上看，**“把物理层信息（信道、光照）变成可量化、可学习的模型”** 与 **“在有限资源/不完美信息下仍能保证性能”** 是本日最显著的研究趋势。

---

## 2. 无线通信与网络  

### 2.1 环境感知与通道映射 —— “多少数据足以构建 CKM?”  

- **论文**：*How Much Data is Needed for Channel Knowledge Map Construction?*  
- **核心贡献**  
  1. 关注 **Channel Gain Map (CGM)**——CKM 的一种具体实现，用于离线构建后支持在线空间信道增益预测。  
  2. 推导 **平均均方误差 (AMSE)** 随 **空间采样密度**（离线）和 **在线使用的数据点数** 的闭式表达式。  
  3. 为了捕捉同一个小区内部的细微环境变化，提出把 CGM 划分为若干 **子区域**，在每个子区域内单独估计 **局部通道参数**。  
  4. 给出 **参数估计误差** 与 **子区域内样本数** 的函数关系，进而得到 **线上预测误差** 的理论上限。  
- **方法亮点**  
  - **模型驱动的空间预测**：在每个子区域建立基于已知物理模型的预测函数，而不是纯经验插值。  
  - **闭式误差分析**：提供工程师在部署 CKM 前选择“采样多少” 的理论依据，避免盲目大量测量。  
- **应用场景**  
  - 5G/6G 基站部署前的 **环境感知**；  
  - 自动驾驶车联网中对 **高速移动终端的快速信道估计**。  

### 2.2 可移动天线系统的信道估计框架  

- **论文**：*Channel Estimation for Movable Antenna Communication Systems: A Framework Based on Compressed Sensing*  
- **核心贡献**  
  1. 为 **Movable Antenna (MA)** 系统设计了 **通用的信道估计框架**，利用 **多路径场响应模型**（AoD、AoA 与复系数）。  
  2. 将 **多路径参数** 视为稀疏向量，采用 **Compressed Sensing (CS)** 进行 **联合估计**。  
  3. 从 **Fourier 变换** 视角分析 **测量矩阵的互相干性 (mutual coherence)**，提出 **两条测量位置准则**（保证稀疏恢复成功）。  
  4. 给出多种 **MA 测量位置布置方案** 并通过仿真比较其恢复误差。  
- **方法亮点**  
  - 将 **天线几何自由度（可移动性）** 直接映射到 **CS 测量矩阵的设计**，实现比传统静止天线更少测量次数的高精度 CSI（Channel State Information）获取。  
  - **理论层面的互相干性分析** 为实际部署提供了可操作的 **位置选取准则**。  
- **应用场景**  
  - **高频（mmWave/THz）** 系统中通过天线微调克服块状衰落；  
  - **无人机、机器人** 平台上实现 **动态波束对准**。  

### 2.3 深度学习驱动的友好干扰（Friendly Jamming）  

- **论文**：*Securing MIMO Wiretap Channel with Learning‑Based Friendly Jamming under Imperfect CSI*  
- **核心贡献**  
  1. 提出 **AEFJ（Auto‑Encoder based Friendly Jamming）**：在 **auto‑encoder** 框架中同时学习 **信息编码**、**干扰信号**（FJ）以及 **接收端解码**，目标是 **最大化保密率** 并 **最小化块错误率**，且 **不依赖完美 CSI**。  
  2. 在 **完全没有合法 CSI** 的极端情况下，引入 **MINE（Mutual Information Neural Estimation）**，构造 **MINE‑based FJ**，通过神经网络直接估计 **信息泄露的互信息** 并进行对抗干扰。  
  3. 在 **MIMO** 环境下进行大量仿真，验证在 **不同 CSI 失真率、不同天线配置** 下，所提方案均能显著提升 **安全吞吐** 与 **误码性能**。  
- **方法亮点**  
  - **端到端学习**：把保密、误码、干扰生成统一到单一网络中，避免传统方案中需手工设计的 **功率分配、波束形成** 等步骤。  
  - **无需 CSI**：通过 **MINE** 将信息论指标（互信息）转化为可微分的神经网络损失函数，从而在 **CSI 完全缺失** 时仍能实现有效干扰。  
- **应用场景**  
  - **低功耗 IoT** 设备的物理层安全防护；  
  - **军用/关键基础设施** 通信中对 **窃听** 的鲁棒防御。  

### 2.4 语义感知网络的多用户接入与信息新鲜度  

- **论文**：*Rate‑Splitting Multiple Access for Semantic‑Aware Networks: an Age of Incorrect Information Perspective*  
- **核心贡献**  
  1. 将 **Rate‑Splitting Multiple Access (RSMA)** 引入 **语义感知网络**（即接收端关注的是 **语义层面的信息正确性** 而非纯比特）。  
  2. 以 **Age of Incorrect Information (AoII)** 为目标函数，联合 **用户调度、预编码、功率分配** 进行优化，**最大化信息新鲜度**（降低误信息的时延）。  
  3. 采用 **big‑M** 与 **Successive Convex Approximation (SCA)** 将原始 **非凸混合整数** 问题转化为 **可迭代求解的凸问题**。  
  4. 通过数值实验表明，在 **多用户干扰** 严重的场景下，RSMA 相比传统 **SDMA** 能显著降低 **AoII**。  
- **方法亮点**  
  - **AoII** 作为新颖的时效性指标，兼顾 **准确性**（信息是否正确）与 **时效性**（信息何时送达），比传统的 **Age of Information (AoI)** 更贴合语义网络的需求。  
  - **RSMA** 通过对信息流进行 **公共/私有子流划分**，天然提供了对抗多用户干扰的弹性，提升了 **信息新鲜度**。  
- **应用场景**  
  - **智能工业** 中对 **异常状态**（错误信息）及时检测的系统；  
  - **车联网/AR** 场景下，对 **语义指令** 的低时延、低错误率传输需求。  

---

## 3. 编码理论与代数结构  

### 3.1 线性互补对（LCP）与 Skew Constacyclic 码  

- **论文**：*Linear complementary pairs of skew constacyclic codes*  
- **核心贡献**  
  1. 研究 **skew constacyclic 码**（在 **非交换环** 上通过 **σ‑映射** 与 **α‑常数因子** 定义的循环类码），并系统阐释其 **对偶结构** 与 **汉明距离** 的计算方法。  
  2. 给出 **LCP（Linear Complementary Pair）** 的完整特征化：即一对码 **C₁, C₂** 满足 **C₁ ⊕ C₂ = 𝔽_qⁿ**，且 **C₁ ∩ C₂ = {0}**，从而在硬件层面提供 **侧信道攻击防护**（通过增加 **距离** 与 **对偶距离**）。  
  3. 将 **skew BCH 码** 推广至 **constacyclic** 形式，证明从 **skew BCH constacyclic 码** 可直接构造 **LCP**。  
  4. 描述 **保持汉明权重的自同构群**，并证明此自同构可用于 **高效构造** 具有预设安全参数的 LCP。  
- **方法亮点**  
  - 利用 **skew 多项式环** 的代数性质，既保证了 **码的结构化**（便于实现），又提供 **对偶距离可控** 的安全特性。  
  - **自同构群** 的引入，使得在固定参数下快速产生大量 **等价 LCP**，提升了实际硬件设计的灵活性。  
- **应用场景**  
  - **ASIC / FPGA** 中防止 **功耗分析攻击**；  
  - **物联网安全芯片** 需要轻量级 **错误检测/纠错** 与 **硬件防护** 的联合方案。  

### 3.2 (σ,δ)-Polycyclic 码在 Ore 扩展上的系统研究  

- **论文**：*(σ,δ)-polycyclic codes in Ore extensions over rings*  
- **核心贡献**  
  1. 在更一般的 **Ore 扩展** 环 **S = R[x,σ,δ]**（其中 **σ** 为环自同构，**δ** 为 σ‑导数）上，引入 **(σ,δ)-polycyclic 码** 作为 **S/Sf** 的子模。  
  2. 证明 **欧几里得对偶**（Euclidean dual）仍是 **(σ,δ)-polycyclic**，并进一步定义 **(σ,δ)-sequential** 与 **annihilator dual**，后者保持 **polycyclic** 性质。  
  3. 给出 **Hamming 等价**（isometrical equivalence）判据，明确何时两个 **(σ,δ)-polycyclic 码** 在 **汉明度量** 下等价。  
  4. 引入 **Wedderburn 多项式** 来构造 **simple‑root (σ,δ)-polycyclic** 码，并基于此定义 **(σ,δ)-Mattson‑Solomon 变换**——类比传统循环码的 DFT 变换，用于谱域分析与快速编码/译码。  
- **方法亮点**  
  - **(σ,δ)-Pseudo Linear Transformation** 为构造 **annihilator dual** 提供了统一的代数工具。  
  - **Mattson‑Solomon 变换** 在 **非交换、带导数的多项式环** 中实现了 **频域/时域互换**，为后续 **快速译码** 打下基础。  
- **应用场景**  
  - **分布式存储** 中需要 **非对称错误模型**（如写入/读取偏差）的码设计；  
  - **密码学** 中利用 **非交换环** 的难题构造 **后量子安全码**。  

**共性与差异**  
- 两篇论文都聚焦 **代数结构化的线性码**，并把 **安全/可靠性指标（距离、对偶距离）** 与 **环的代数特性** 直接挂钩。  
- **[5]** 更强调 **LCP** 在硬件侧防攻击的实际意义，且主要工作在 **skew constacyclic**（一种特定的 **σ‑constacyclic**）上。  
- **[6]** 则把 **σ 与 δ** 同时纳入，构建更广的 **(σ,δ)-polycyclic** 框架，进一步推出 **Mattson‑Solomon** 变换，侧重理论完整性与谱域工具的开发。  

---

## 4. 可见光定位系统的模型失配与鲁棒估计  

- **论文**：*Visible Light Positioning under Luminous Flux Degradation of LEDs*  
- **核心贡献**  
  1. 针对 **LED 发光通量随时间衰减**（luminous flux degradation）导致的 **模型失配**，系统推导了 **Misspecified Cramér‑Rao Bound (MCRB)**，量化在 **接收端误以为 LED 功率不衰减** 时的定位误差下限。  
  2. 在三种信息可得程度下分别导出：  
     - **MCRB + MML（Misspecified ML）**：完全不知退化模型，只使用误匹配模型进行估计；  
     - **CRB + ML**：已知退化公式但未知 **衰减率参数**，需联合估计位置与衰减率；  
     - **CRB + ML（全知）**：完整掌握退化公式和衰减率，提供理论最优性能。  
  3. 通过数值仿真验证：在 **高 SNR** 区域，模型失配导致的误差显著放大；而 **联合估计**（位置+衰减率）可将性能恢复至接近全知情形。  
- **方法亮
