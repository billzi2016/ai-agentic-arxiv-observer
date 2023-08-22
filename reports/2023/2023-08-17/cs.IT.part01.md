# 2023-08-17 · cs.IT · Part 1/1

> 论文数：11 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑08‑17 cs.IT 每日研究动态报告**  
（共 11 篇论文，覆盖 mmWave HetNet、可移动天线阵、NOMA 安全、上行异构业务共存、模型驱动深度学习、信息论保密、相控阵列设计等前沿方向）

---

## 一、热点方向概览

| 热点方向 | 论文数量 | 研究焦点 |
|----------|----------|----------|
| **1. mmWave 异构网络（HetNet）接入‑回传联合优化** | 1 | 采用多智能体深度强化学习（MADRL）同步决定用户关联与回传资源分配，以克服接入链路与回传链路吞吐不平衡。 |
| **2. 可移动天线（Movable‑Antenna, MA）阵列波束形成** | 1 | 在天线位置（APV）与加权系数（AWV）上同优化，实现全阵增益与多方向零点（null steering）。 |
| **3. NOMA + 不可信用户 + 不完美 SIC 的安全性** | 5 | 从解码顺序、功率分配、用户配对、对偶的 outage / SOP 分析到全局最优解的闭式表达，系统性探讨安全公平性及可靠性。 |
| **4. 上行异构服务共存（URLLC 与 eMBB）** | 1 | 通过离散信号（Discrete Signaling）和 **Treating Interference as Noise (TIN)**，在不使用 SIC 的前提下兼顾超可靠低时延与宽带业务。 |
| **5. 模型驱动的深度学习在 MIMO JED 中的应用** | 1 | 将 **ADMM** 与 **Unfolded ADMM** 结合，构建轻量化神经网络，实现高精度通道估计和符号检测，显著降低 SNR 与计算复杂度。 |
| **6. 信息论层面的保密极限** | 1 | 通过证明 **Reduced Intrinsic Information** 与 **Intrinsic Information** 的等价性，质疑 “bound secrecy” 与 “reduced intrinsic = secret‑key rate” 两个猜想。 |
| **7. 相控阵列（Phased Array）功率谱匹配设计** | 1 | 引入基于 **Power Pattern Matching‑Driven Clustering** 的新型子阵合成方法，提升任意形状波束的实现精度。 |

> **总体趋势**：  
> 1️⃣ **无线资源调度与机器学习深度融合**（如 MADRL、Unfolded ADMM）。  
> 2️⃣ **硬件自由度的再利用**（可移动天线、子阵仅幅相控制）。  
> 3️⃣ **安全性分析向系统化、可实现的方向扩展**（从单一 SOP 到公平性、配对、功率最优）。  
> 4️⃣ **在实际系统限制（不完美 SIC、离散调制）下的方案创新**。

---

## 二、代表性工作详解

### 1. mmWave HetNet：接入‑回传协同设计  
**论文**：《Joint Design of Access and Backhaul in Densely Deployed MmWave Small Cells》  
- **场景**：宏基站下部署大量 mmWave 小基站（access）并通过无线回传（backhaul）形成 **IAB (Integrated Access and Backhaul)** 架构。  
- **核心问题**：access 链路与 backhaul 链路采用不同频段，二者吞吐量不匹配导致系统总吞吐受限。  
- **方法**：构建 **多智能体深度强化学习 (MADRL)** 框架，每个小基站为一个智能体，状态包括当前接入链路质量、回传资源占用等；动作为 **用户关联** 与 **回传资源分配**；奖励为长期系统总吞吐。利用 **策略梯度+价值函数** 处理非凸、组合性质的优化问题。  
- **实验**：仿真对比传统固定关联/均等回传分配方案，MADRL 能根据实时链路波动自适应，提升系统总吞吐约 **15%–30%**（具体数值随网络规模变化）。  
- **意义**：首次把 **多智能体强化学习** 引入 **IAB** 资源协同，展示了在高动态 mmWave 环境中实现 **端到端** 性能最大化的可行性。

### 2. 可移动天线阵列的全阵增益与零点形成  
**论文**：《Movable-Antenna Array Enhanced Beamforming: Achieving Full Array Gain with Null Steering》  
- **创新点**：在传统固定位置天线 (FPA) 的基础上，加上 **天线位置向量 (APV)** 的自由度；与 **天线权重向量 (AWV)** 同时优化。  
- **理论贡献**：推导了 **闭式解**：在满足一定 **MA 数量** 与 **零点方向** 条件下，最优 AWV 只需 **相位调节、幅度固定**；APV 可通过矩阵求逆得到。  
- **数值验证**：对比 FPA 方案，MA 方案在期望方向实现 **全阵增益**（即 10 log₁₀(N) dB），并在所有干扰方向实现 **深度零点**（-30 dB 以上）。  
- **应用前景**：适用于 **卫星地面站、车载雷达、移动基站** 等对波束灵活性要求高的场景，尤其在 **频谱拥挤** 与 **干扰强烈** 的环境中提供新颖的硬件层面增益。

### 3. NOMA + 不可信用户 + 不完美 SIC 的安全性研究（五篇聚焦同一方向）

| 编号 | 主要贡献 | 方法亮点 | 关键结果 |
|------|----------|----------|----------|
| **[3]** | **安全公平性**：在所有可能的解码顺序中筛选出能够保证 **正的保密率** 的 **安全解码顺序**；在此基础上 **最大化最小保密率**。 | 通过 **KKT 条件** 推导 **闭式全局最优** 功率分配；先确定安全解码顺序，再求解功率。 | 与四种基准（ODEP、ODFP、FDEP、FDFP）相比，平均提升 **22.75%–98.16%**（取决于基准）。 |
| **[4]** | 提出 **残余干扰 (Residual Interference, RI)** 的 **新模型**，用于 **实际 SIC 误差** 的保密性能分析。 | 基于两用户 **untrusted NOMA**，推导 **SOP**（Secrecy Outage Probability）闭式表达；给出 **高 SNR** 渐进式近似。 | 数值验证模型准确性，展示 **RI 参数** 对 SOP 的显著影响，为实际系统设计提供量化依据。 |
| **[5]** | 进一步细化 **功率分配界限**，保证 **近用户** 与 **远用户** 均能获得正的保密率；给出 **SOP** 的闭式表达及近似。 | 在 **不完美 SIC** 条件下，分析 **功率分配的可行区间**；提供 **双用户** 场景的完整安全方案。 | 通过仿真说明 **功率上界/下界** 选取不当会导致 SOP 急剧上升，验证理论分析的实用性。 |
| **[6]** | 关注 **配对 outage 概率 (Pair Outage Probability, POP)**，衡量 **两用户组合** 的最小速率保证。 | 推导 **POP** 的闭式公式；利用 **拉格朗日乘子** 求解 **最优功率分配** 以最小化 POP。 | 对比 **等功率**、**固定功率** 分配，最优方案在 POP 上提升 **约 12%–25%**（视信道条件而定）。 |
| **[7]** | 将 **用户配对** 引入安全优化，提出 **QoS‑aware** 且 **secrecy rate 最大化** 的两阶段算法。 | 第一步：在 **两用户 NOMA** 中求 **最优功率**；第二步：在 **四用户** 系统中遍历配对，挑选提升 **强用户保密率** 的配对方案。 | 仿真显示恰当配对可将 **强用户保密率** 提高 **约 15%**，且满足 **弱用户 QoS** 要求。 |

**共性总结**  
- **系统模型**：下行两/四用户 NOMA，用户均被视为潜在不可信方，接收端采用 **SIC**，但 **SIC 受限（误差）**。  
- **主要挑战**：在 **残余干扰** 与 **功率分配** 之间寻找平衡，使每个用户的 **保密率** 为正且整体 **公平**。  
- **研究方法**：从 **解析模型**（SOP、POP）到 **优化框架**（KKT、闭式解、配对搜索），大多实现 **全局最优** 或 **近似最优** 的 **闭式表达**，极少依赖数值搜索。  
- **实验验证**：全部采用 **Monte‑Carlo** 仿真验证理论分析，细致探讨 **SIC 误差比例**、**功率分配比例**、**用户距离差异** 对保密性能的影响。

### 4. 上行异构业务共存：离散信号 + TIN  
**论文**：《Coexistence of Heterogeneous Services in the Uplink with Discrete Signaling and Treating Interference as Noise》  
- **背景**：在 **URLLC**（超可靠低时延）与 **eMBB**（增强移动宽带）共存的上行场景中，URLLC 必须最先解码，且 **无法使用 SIC**（时延约束），导致其速率容易被 eMBB 干扰压制。  
- **提出方案**：  
  1. **离散调制**（如 M‑PAM、QAM 的离散星座）配合 **功率分层**；  
  2. **Treating Interference as Noise (TIN)**：所有接收端直接把干扰视为噪声，放弃复杂的并行干扰消除。  
- **理论工具**：使用 **确定性模型（Deterministic Model）** 为离散信号构造提供指导，证明在特定 **信噪比/块长** 条件下，离散信号+TIN 能够逼近 **理想 Gaussian + 完美 SIC** 的容量上限。  
- **实验**：在实际 **5G NR** 参数下（如 7 ms URLLC TTI、128‑QAM eMBB），离散‑TIN 方案的 URLLC 错误率仅比理想方案高 **0.2–0.5 dB**，显著提升系统整体吞吐。  
- **意义**：提供了 **无需 SIC**、兼顾 **低时延** 与 **高频谱效率** 的实现路径，对 **工业控制**、**车联网** 等对突发 URLLC 需求强的应用尤为重要。

### 5. MIMO 联合信道估计与符号检测的模型驱动深度学习  
**论文**：《Unfolding for Joint Channel Estimation and Symbol Detection in MIMO Communication Systems》  
- **任务**：在 **MIMO** 系统中同时估计信道矩阵 **H** 与检测 QAM 符号 **x**，即 **Joint Channel Estimation and Detection (JED)**。  
- **传统方法**：**Alternating Minimization (JED‑AM)** 通过交替优化 H 与 x，收敛慢且需大量迭代。  
- **提出两种新算法**：  
  1. **JED‑ADMM**：将 JED 表述为 **约束最小化** 问题，引入 **交替方向乘子法 (ADMM)**，显式利用 QAM 的 **非光滑约束**（符号必须落在离散星座点）。  
  2. **JED‑U‑ADMM**：对 ADMM 迭代过程 **展开（Unfold）** 成固定层数的神经网络，每层对应 ADMM 的一次迭代，引入少量可学习参数（如步长、阈值），并只需 **极小的训练集**。  
- **性能**：在 8×8、16×16 天线配置下，针对 **BER = 10⁻²**，JED‑ADMM 与 JED‑U‑ADMM 较 JED‑AM 在 **SNR** 上提升 **3.5–4 dB**；计算复杂度下降 **约 60%–75%**（迭代次数从 50 下降至 10–12）。  
- **适用性**：对 **相关/非相关信道** 均有效，表明 **模型驱动+轻量学习** 的思路在高维 MIMO 中具有强大潜力。

### 6. 信息理论层面的保密极限  
**论文**：《New Properties of Intrinsic Information and Their Relation to Bound Secrecy》  
- **核心概念**：  
  - **Intrinsic Information (I\_int)**：衡量 Alice、Bob 与 Eve 三方共同分布中，Bob 对 Alice 信息的不可消除部分。  
  - **Reduced Intrinsic Information (I\_red)**：对 I\_int 的进一步下界，已被认为与 **secret‑key rate** 同上界。  
- **主要发现**：证明 **I\_red = 0 ⇔ I\_int = 0**，即两者的零点完全一致。由此推出：若 **bound secrecy**（即存在正的 secret‑key rate 但 I\_int 为零的分布）成立，则必然导致 **I\_red ≠ secret‑key rate**，从而至少 **一个** 先前的猜想（“bound secrecy 存在” 或 “I\_red 等于 secret‑key rate”）必须错误。  
- **技术手段**：构造 **信息擦除二值化**（information‑erasing binarization）示例，展示在特定通道下 **I\_int** 与 **I\_red** 同时为零但仍可能出现 **非零 secret‑key rate** 的情形。随后提出 **通道空间缩减、线性变换 Bob 映射、微扰 Eve 通道** 等三类可能的证明路径。  
- **意义**：为 **信息论安全** 的基础理论提供了新证据，提醒研究者在使用 **intrinsic/reduced intrinsic** 作为安全性度量时需慎重。

### 7. 子阵相控阵列功率模式匹配设计  
**论文**：《Design of Clustered Phased Arrays by Means of an Innovative Power Pattern Matching‑Driven Method -- The Linear Array Case》  
- **问题**：在只能对 **子阵** 进行
