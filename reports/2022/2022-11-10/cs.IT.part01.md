# 2022-11-10 · cs.IT · Part 1/1

> 论文数：11 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑11‑10 cs.IT 研究动态报告**  
（共 11 篇论文，按研究主题分组并逐篇解读，力求完整呈现每篇工作的核心贡献、方法要点、实验与应用场景，以及从整体上揭示本日的技术热点与发展趋势）

---

## 一、热点方向总览

| 方向 | 代表性论文 | 关键技术关键词 |
|------|------------|----------------|
| **6G / 5G+ 未来无线感知与通信** | ① Multistatic Sensing of Passive Targets Using 6G Cellular Infrastructure、③ On the Capacity of “Beam‑Pointing” Channels…、⑥ Distributed Precoding Design for Multi‑Group Multicasting in Cell‑Free Massive MIMO、⑧ Robust Security Energy Efficiency Optimization for RIS‑Aided Cell‑Free Networks、⑩ Optimizing the Age of Information in Mixed‑Critical Wireless Communication Networks、⑨ A Primer on Zadoff‑Chu Sequences | 6G 低功耗感知、mmWave 波束对准、Cell‑Free Massive MIMO、Reconfigurable Intelligent Surface (RIS)、Age‑of‑Information (AoI)、Zadoff‑Chu (ZC) 序列 |
| **信息论、随机过程与编码理论** | ② The entropy rate of Linear Additive Markov Processes、④ A rate‑compatible solution to the set reconciliation problem、⑤ Coding Schemes Based on Reed‑Muller Codes for $(d,\infty)$‑RLL Input‑Constrained Channels、⑪ Information‑Energy Regions in the Finite Block‑Length Regime with Finite Channel Inputs、③ 二进制 Beam‑Pointing 随机模型（信息容量） | LAMP 随机模型、可逆 Bloom 查找表 (IBLT)、Reed‑Muller 受限子码、有限块长信息‑能量权衡 |
| **新兴存储介质信息论** | ⑦ Information‑Theoretic Foundations of DNA Data Storage | DNA 存储通道模型、容量分析、无序短链噪声模型 |

> **总体趋势**：  
> 1. **6G / B5G 场景的多模态感知与安全‑能效协同** 逐渐走向系统层面的完整方案（从物理层感知、波束对齐到 RIS 辅助的安全传输、AoI 优化）。  
> 2. **信息论与编码理论在非传统信道（有记忆、受限、短链）中的基础研究** 继续深化，尤其是 **模型可解释性**（LAMP）与 **实际实现的复杂度**（IBLT、RM‑RLL）之间的平衡。  
> 3. **DNA 存储的理论极限** 正在被系统化建模，为后续高效编码/解码算法提供严格上、下界。  

下面分别对各方向进行细化，先概述共性，再对每篇论文展开解读。

---

## 二、6G / 5G+ 未来无线感知与通信

### 2.1 共性与技术脉络
- **高频、大带宽 & 大天线阵列**： mmWave/上mmWave 频段提供亚米级定位分辨率，成为 6G 感知的硬件基础。  
- **波束对准/多点感知**： 受限于角度（AoD）在多时隙内几乎不变，导致信道拥有 **块记忆 (block memory)**，需要结合 **反馈** 实现动态波束探测。  
- **分布式协同（Cell‑Free）**： 通过在众多基站/AP 上共享预编码/合并器，可显著降低对中心化后背骨干的依赖。  
- **智能表面 (RIS) 与人工噪声 (AN)**： 通过被动相控面（RIS）和主动 AN，实现 **能效安全耦合** 的无线传输。  
- **信息新鲜度 (AoI)** 与 **多业务混合关键性**： 为工业、交通、智慧电网等对时效敏感的场景，提出 **非正交多址** 与 **混合关键性调度**。  
- **基础波形支撑 (ZC 序列)**： Zadoff‑Chu 序列凭借恒模、理想自相关等特性，已成为 LTE/5G NR 中的 **同步、随机接入、导频** 等关键信号。

### 2.2 代表性工作逐篇解读

#### ① Multistatic Sensing of Passive Targets Using 6G Cellular Infrastructure  
- **任务**：在无需目标配合的情况下，用现有 6G 基站的通信波束实现对 **被动目标（如人体）** 的检测与定位。  
- **方法**：提出 **CsiSenseNet**——基于 **CSI (Channel State Information) **的深度学习架构，输入多基站的 **多静态 (multistatic) CSI**，输出目标检测与坐标估计。  
- **模型假设**：采用 **聚类几何信道模型 (clustered geometric channel model)** 以更真实地刻画上 mmWave 频段的传播特性。  
- **实验**：在 **室内实景** 中模拟真实部署，证明对 **人形目标** 的定位误差可达到 **亚米级**（<1 m），分辨率与覆盖范围均满足实际需求。  
- **意义**：将 **通信 → 感知** 的功能彻底融合进 6G 基站，开启 **无感知硬件** 的大规模部署可能。

#### ③ On the Capacity of “Beam‑Pointing” Channels with Block Memory and Feedback: The Binary Case  
- **任务**：理论上求解 **带块记忆 (in‑block memory, iBM)** 且拥有 **因果反馈** 的二进制 **状态依赖信道 (Binary State‑Dependent, BSD)** 的容量。  
- **创新**：构造 **迭代闭式表达式**，在 **峰值功率约束** 下给出 **容量上限**；提出的 **容量实现方案** 同时携带信息并 **随机探测波束**，利用 **一时延反馈** 来更新探测策略。  
- **贡献**：为 **mmWave 波束对齐** 中的 **信道信息获取** 与 **数据传输** 之间的权衡提供了 **信息论基准**，对后续 **实际波束追踪算法** 的性能评估具有指导意义。

#### ⑥ Distributed Precoding Design for Multi‑Group Multicasting in Cell‑Free Massive MIMO  
- **任务**：在 **Cell‑Free Massive MIMO** 环境中，同时向多个用户组进行 **多组多播**，优化 **端到端误差 (MSE)**。  
- **关键技术**：  
  1. 将 **最大 MSE** 的和近似为 **总 MSE**，便于理论分析与算法实现。  
  2. 采用 **双向协同训练 (bi‑directional training)**：上行/下行均用 **预编码导频**，实现 **分布式** 的 **预编码器 / 合并器** 协同设计。  
  3. **引入组特定上行导频**，彻底 **免除后端 CSI 交互**，显著降低背骨干负担。  
- **对比**：与仅使用本地 CSI 的传统 Cell‑Free 方案相比，**数倍**的 **SE (spectral efficiency)** 提升以及 **MSE** 明显下降。  
- **实用价值**：为 **大规模分布式无线网络** 中的 **多播业务**（如视频推送、内容分发）提供了低开销、可扩展的预编码框架。

#### ⑧ Robust Security Energy Efficiency Optimization for RIS‑Aided Cell‑Free Networks with Multiple Eavesdroppers  
- **任务**：在 **RIS‑辅助** 的 **Cell‑Free** 网络中，实现 **最小化最大安全能效 (max‑min Secure EE)**，同时考虑 **多个合法用户** 与 **多个窃听者 (Eves)** 的存在。  
- **模型**：  
  - **主动波束 + 人工噪声 (AN)** 在基站侧共同设计，提升合法链路 SNR 并压制窃听链路。  
  - **被动波束** 通过 RIS 相位矩阵调节，实现 **空间波束聚焦**。  
- **算法**：分 **两层子问题** 交替求解，核心工具包括 **分数规划 (fractional programming)**、**约束凸‑凸过程 (CCCP)**、**半正定规划 (SDP)**。  
- **鲁棒性**：在 **Eve 链路 CSI 不确定** 时，引入 **Bernstein 型不等式** 与 **球面边界** 转换，将 **概率约束** 变为 **确定性约束**，再用 **S‑procedure**、**连续凸逼近** 完成求解。  
- **结果**：仿真显示在 **信道不完美** 情形下仍能保持 **安全能效** 的显著提升，验证了 **鲁棒设计** 的必要性。

#### ⑩ Optimizing the Age of Information in Mixed‑Critical Wireless Communication Networks  
- **任务**：在 **密集 IoT** 场景中，以 **AoI (Age of Information)** 为核心指标，针对 **不同业务的关键性 (mixed‑criticality)** 进行 **资源分配** 与 **传输时延** 优化。  
- **模型**：  
  - 采用 **线性** 与 **指数** 两种 **老化函数**，分别对应对时效敏感度不同的业务。  
  - 对 **物理传输时间** 与 **分组失包概率** 设定 **非凸约束**。  
- **求解**：通过 **随机重构 (stochastic reformulation)**、**连续凸近似 (SCA)** 与 **分数规划**，得到 **迭代算法**，在每次迭代中获得 **闭式更新**。  
- **结论**：所提 **非正交多址 (NOMA)** 方案在 **AoI**、**混合关键性**、**规模可扩展性** 上均优于传统 **正交多址 (OMA)**，证明在 **B5G‑IoT** 中 **低时延** 与 **高频谱利用率** 可以兼得。

#### ⑨ A Primer on Zadoff‑Chu Sequences  
- **类型**：综述/入门指南（非研究论文，但对本领域技术选型极具参考价值）。  
- **核心内容**：  
  - 解释 **ZC 序列** 的数学定义（复数、恒幅、特殊相位递增），以及 **完美自相关、零交叉相关** 等属性。  
  - 对比 **PN、Walsh** 码，阐述 ZC 在 **LTE、5G NR** 中的 **同步序列、随机接入前导、上行控制信息、导频** 的广泛应用。  
  - 说明 **改进版 ZC**（如根序列、循环移位）在实际系统中的使用细节。  
- **价值**：帮助科研与工程人员快速掌握 **ZC 序列** 在 **波形设计、资源同步** 中的关键角色，为后续 **6G 低功耗感知**、**波束对齐** 等研究奠定基础。

### 2.3 方向趋势洞察
1. **感知即服务 (Sensing‑as‑a‑Service)**：CsiSenseNet 体现了 **通信基础设施直接提供环境感知** 的思路，预示着 6G 将把 **雷达、定位** 与 **通信** 融为一体。  
2. **协同波束探测 + 反馈闭环**：论文③ 通过 **信息论容量** 证明“探测‑传输”二合一的可行性，为 **机器学习驱动的波束追踪** 奠定理论基准。  
3. **分布式无后端 CSI**：⑥ 与⑧ 强调 **本地训练、组特定导频**，使得 **大规模 Cell‑Free** 系统在 **低时延、低开销** 场景下更具实用性。  
4. **安全‑能效耦合**：在 RIS 与多人窃听者共存的系统中，**主动+被动波束** 双向设计已成为 **物理层安全** 与 **绿色通信** 的新范式。  
5. **信息新鲜度驱动的资源调度**：从 AoI 视角出发的 **混合关键性优化** 正在成为 **工业互联网** 与 **智慧城市** 的核心需求。  
6. **基础波形支撑的持续重要性**：ZC 序列的广泛应用提醒我们，**波形层面的数学特性**（如自相关、恒幅）仍是 **高效信道估计、接入** 的根本。

---

## 三、信息论、随机过程与编码理论

### 3.1 共性与技术脉络
- **模型的可解释性 vs 参数复杂度**：LAMP 用 **概率分布 + 1‑阶 Markov 转移矩阵** 取代 **高阶 Markov** 的多项式参数，兼顾 **表达能力** 与 **可分析性**。  
- **集合差异的低开销同步**：IBLT 通过 **可逆 Bloom 结构** 实现 **集合对齐**，但传统实现需提前估计差异大小。**MET‑IBLT** 通过 **多边缘类型 (multi‑edge‑type)** 消除此需求，提升 **通信效率**。  
- **受限信道的码率极限**：在 **$(d,\infty)$‑RLL** 约束下，利用 **Reed‑Muller (RM) 码** 的结构性子码实现 **接近上限的子码率**，并通过 **两阶段编码** 超越线性子码极限。  
- **信息‑能量联合传输**：在 **有限块长**、**离散输入** 场景，研究 **信息率、能量率、解码错误概率、能量泄漏概率** 四元组的 **可实现/不可实现边界**，为 **无线供能** 与 **信息传输** 的协同设计提供理论依据。  
- **容量分析的极限**：论文③ 对 **块记忆 + 反馈** 信道的 **二进制模型** 给出精确 **容量公式**，为后续 **带记忆的实际波束信道** 提供上限参考。

### 3.2 代表性工作逐篇解读

#### ② The entropy rate of Linear Additive Markov Processes  
- **模型**：**Linear Additive Markov Process (LAMP)** 先从 **历史序列** 中抽取一个 **转移状态**（抽样分布不受限制），再依据 **底层一阶 Markov 链** 的转移矩阵产生下一个状态。  
- **理论贡献**：证明 **LAMP 的熵率** 与 **底层一阶 Markov 链的熵率** 相同，尽管
