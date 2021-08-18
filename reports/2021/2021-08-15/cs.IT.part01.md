# 2021-08-15 · cs.IT · Part 1/1

> 论文数：5 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑08‑15 cs.IT 每日研究动态报告  

**数据来源**：本报告基于 arXiv 当天（2021‑08‑15）全部 cs.IT 类目下公开的 5 篇论文标题与摘要，严格遵循原文信息，未进行任何推测或捏造。  

---

## 1️⃣ 热点方向概览  

| 方向 | 关键技术/概念 | 代表论文 | 研究动机 |
|------|---------------|----------|----------|
| **可重构智能表面（Reconfigurable Intelligent Surface, RIS）在无线网络中的应用** | IRS、STAR‑RIS、全双工（Full‑Duplex）无线供能网络、非正交多址（NOMA） | ① Joint Dynamic Passive Beamforming and Resource Allocation for IRS‑Aided Full‑Duplex WPCN ③ STAR‑RIS Aided NOMA in Multi‑Cell Networks | 通过在信号传播路径上植入可编程的相控阵列，实现对无线信道的“软”调控，提升能效、覆盖与频谱利用率。 |
| **先进纠错编码的构造与理论分析** | 二进制/三进制准循环码（QC）、线性码、MDS（Maximum Distance Separable）性质、Construction X、概率方法 | ④ New Binary and Ternary Quasi‑Cyclic Codes with Good Properties ⑤ Approximate MDS Property of Linear Codes | 在信息论层面，寻找结构化且易实现的码，使其在距离、可逆性、LCD 等多重约束下仍能逼近理论极限。 |

> **趋势提示**：2021 年上半年，RIS 相关研究从“单纯提升信号增益”向“融合全双工、NOMA、能量分割”等更复杂的系统层面深入；而在编码理论方面，传统的代数构造正与概率论的“极限分析”并行发展，呈现出“理论+工具”双线驱动的格局。

---

## 2️⃣ 代表性工作细节  

### 2.1 IRS‑Aided Full‑Duplex Wireless‑Powered Communication Network (FD‑WPCN)  
**论文**：Joint Dynamic Passive Beamforming and Resource Allocation for IRS‑Aided Full‑Duplex WPCN  

**核心贡献**  
1. **三种 IRS 波束配置**  
   - **Fully Dynamic IRS Beamforming**：每个时隙对下行（DL）无线能量传输（WET）和上行（UL）信息传输（WIT）分别使用独立的相位移向量。  
   - **Partially Dynamic IRS Beamforming**：DL 与 UL 各使用一组相位向量（两组），降低信令开销。  
   - **Static IRS Beamforming**：DL 与 UL 共享同一相位向量，进一步简化实现。  

2. **联合资源优化**：在上述三种配置下，以最大化系统吞吐量为目标，同时优化 **时隙划分、HAP（Hybrid Access Point）发射功率** 与 **IRS 相位移**。  

3. **算法设计**  
   - 对 **完美自干扰消除（perfect SIC）** 与 **不完美 SIC** 两种情形分别提出求解框架。  
   - **交替优化（Alternating Optimization）** + **惩罚函数（Penalty‑Based）** 结合 **连续凸近似（Successive Convex Approximation, SCA）** 与 **差分凹凸（Difference‑of‑Convex, DC）** 技术，得到计算效率高且可收敛的近似解。  

4. **实验结论**  
   - 引入 IRS 能显著提升 FD‑WPCN 的系统吞吐。  
   - 当自干扰被有效抑制时，FD‑WPCN 超越对应的半双工（Half‑Duplex）网络数倍以上的性能。  

**适用场景**  
- 需要同时进行无线能量输送与信息通信的物联网（IoT）节点；  
- 对时延和频谱效率要求较高的工业无线网络。  

---

### 2.2 Windowed Decoding for Delayed Bit‑Interleaved Coded Modulation (DBICM)  
**论文**：Windowed Decoding for Delayed Bit‑Interleaved Coded Modulation  

**核心贡献**  
1. **DBICM 概念回顾**：在传统的 **Bit‑Interleaved Coded Modulation (BICM)** 基础上，引入 **延迟子块（delayed sub‑blocks）** 的交叉映射，使得同一信号可携带不同时延的码字子块。该设计让已经解码的 “延迟子块” 为 “未延迟子块” 提供 **外部信息（extrinsic information）**，提升整体可靠性。  

2. **窗口式解码算法（Windowed Decoding）**  
   - 采用滑动窗口，同时利用 **已解码的延迟子块** 与 **已解码的未延迟子块** 的外部信息，对 **全部子块** 进行迭代检测。  
   - 这种“双向”信息交换相比原始的单向递归（仅使用已解码的延迟子块）大幅提升检测质量。  

3. **实验结果**  
   - 仿真表明，窗口式解码在误码率（BER）和帧错误率（FER）上均显著优于原始 DBICM 解码器，尤其在中低 SNR 区间表现突出。  

**适用场景**  
- 高速移动通信（如 V2X）或时延敏感的卫星链路，需在有限资源下兼顾可靠性与时延。  

---

### 2.3 STAR‑RIS‑Aided Downlink NOMA in Multi‑Cell Networks  
**论文**：STAR‑RIS Aided NOMA in Multi‑Cell Networks: A General Analytical Framework with Gamma Distributed Channel Modeling  

**核心贡献**  
1. **STAR‑RIS 机制**：与传统 RIS 只“反射”不同，**Simultaneously Transmitting and Reflecting RIS (STAR‑RIS)** 能够把入射信号的能量 **分为两部分**：一部分继续向前传输（Transmitting），另一部分向后反射（Reflecting），实现 **全空间（full‑space）覆盖**。  

2. **信道建模**  
   - 将复合小尺度衰落功率的分布通过 **Gamma 分布** 进行逼近，获得 **解析可处理** 的概率密度函数（PDF），简化后续分析。  

3. **统一分析框架**  
   - 基于 **随机几何学（stochastic geometry）**，对 **STAR‑RIS、基站（BS）和用户设备（UE）** 的随机空间分布进行建模。  
   - 推导 **覆盖概率（coverage probability）** 与 **Ergodic rate** 的解析表达式，特别给出 **干扰受限（interference‑limited）** 场景下的封闭形式。  

4. **关键发现**  
   - 存在 **最优能量分割系数**（energy‑splitting coefficient），能够在同一网络中同步最大化覆盖率与速率。  
   - 在适当的能量分割下，STAR‑RIS 的性能 **显著优于传统 RIS**，尤其对位于 STAR‑RIS 两侧的用户提供差异化服务。  

**实验/数值验证**  
- 通过 Monte‑Carlo 仿真验证理论模型的准确性，证实 **能量分割** 的调优对系统整体性能的决定性作用。  

**适用场景**  
- 多小区的大规模 MIMO/NOMA 网络，尤其在 **室内外混合**、**高层建筑**、**地下基站难以覆盖** 的场景。  

---

### 2.4 新型二进制/三进制准循环码（QC）  
**论文**：New Binary and Ternary Quasi‑Cyclic Codes with Good Properties  

**核心贡献**  
1. **大规模搜索与发现**  
   - 采用 **快速循环划分算法（fast cyclic partitioning algorithm）** 与 **ASR（Adopted Search Routine）算法**，在二进制域中发现 **113 条全新 QC 码**，这些码在参数表上与已知的 **最佳线性码** 等价。  

2. **附加结构特性**  
   - 多数新码同时具备 **可逆（reversible）**、**LCD（Linear Complementary Dual）**、**自正交（self‑orthogonal）** 或 **包含对偶（dual‑containing）** 等实用属性，便于在 **物理层安全**、**硬件实现** 以及 **多用户检测** 等场景直接使用。  

3. **Construction X 生成新码**  
   - 提出一种 **基于 Construction X** 的码生成器，可从已有 QC 码出发构造 **35 条破纪录的线性码**，这些码在码长、最小距离等指标上刷新了公开记录。  

**实验/验证**  
- 通过软件实现验证了新码的距离谱，确保其满足理论参数；对比现有码表，证实其在相同码长/维数条件下拥有 **相同或更优的最小距离**。  

**适用场景**  
- 需要 **低功耗硬件实现**（如嵌入式设备）的误码控制；  
- 对 **对称加密、密钥协商** 有严格对偶码要求的安全通信。  

---

### 2.5 线性码的近似 MDS 性质  
**论文**：Approximate MDS Property of Linear Codes  

**核心贡献**  
1. **研究对象**：**线性码**，其底层有限域的大小 **随码长呈超线性增长（super‑linear field size）**。  

2. **方法**：利用 **概率方法**（probabilistic method）对 **权重谱（weight spectrum）** 进行分析，证明 **几乎所有** 这类线性码的权重分布 **与 MDS 码**（即在给定码长、维数下最优的最小距离码）**极其接近**。  

3. **理论意义**  
   - 给出一种 **“高概率”** 的视角，说明在大域大小条件下，无需精细构造也能自然得到 **近 MDS** 的代码集合。  
   - 为后续 **随机构造** 或 **代数构造的优化** 提供了理论上界。  

**适用场景**  
- 在 **大规模分布式存储**（需要接近 MDS 的纠删码）时，可利用该结论进行 **随机码选取**，简化设计流程。  

---

## 3️⃣ 新颖方法对比与技术亮点  

| 方向 | 论文 | 创新方法 | 主要技术难点 & 解决思路 |
|------|------|----------|----------------------|
| **RIS‑FD‑WPCN** | ① | - 完全/部分/静态三种动态相位配置<br>- 交替优化 + 惩罚机制 + SCA + DC | 兼顾 **自干扰抑制** 与 **信令开销**；通过 **差分凹凸** 将非凸约束转化为可迭代的凸子问题。 |
| **窗口式 DBICM** | ② | - 窗口滑动解码，融合 **延迟/未延迟** 子块的外部信息 | 在 **多子块交叉依赖** 环境下保持低复杂度，同时显著提升 **软信息** 的利用率。 |
| **STAR‑RIS‑NOMA** | ③ | - **Gamma 分布拟合** 小尺度衰落<br>- **随机几何学** 统一覆蓋/速率分析<br>- 能量分割优化 | 处理 **复合信道**（传输+反射）导致的非标准分布；通过 **Gamma** 近似实现解析闭式；在 **多小区干扰** 环境下寻找 **全局最优能量分割**。 |
| **QC 码构造** | ④ | - **快速循环划分 + ASR** 大规模搜索<br>- **Construction X** 递进生成 | 在 **指数级搜索空间** 中保持可接受的计算成本；确保新码同时满足 **可逆、LCD、对偶包含** 多重约束。 |
| **近 MDS 统计** | ⑤ | - **概率法** 对 **权重谱** 作高概率分析 | 通过 **随机化视角** 证明几乎所有大域线性码接近 MDS，克服传统代数构造的“难以证明最优”瓶颈。 |

---

## 4️⃣ 值得关注的趋势与潜在影响  

1. **RIS 从“被动反射”向“全功能智能面”跃迁**  
   - **STAR‑RIS** 让同一硬件同时实现 **传输+反射**，打破了传统 RIS 只能覆盖半空间的局限。  
   - 与 **全双工（Full‑Duplex）**、**NOMA** 结合，形成 **多维度资源协同**（时、频、空间、功率）优化的新范式。  

2. **动态波束配置的成本-效益权衡**  
   - 论文①展示了 **全动态、部分动态、静态** 三种实现层次，提供了 **系统设计师** 在 **信令开销、实现复杂度** 与 **性能提升** 之间的量化参考。  

3. **概率论在编码理论中的新角色**  
   - 传统编码研究强调 **构造**（代数、几何），而 ⑤ 说明 **随机性** 本身在大域规模下即可自然逼近理论极限，为 **大数据存储**、**分布式计算** 中的码选型提供了更简单的思路。  

4. **软信息共享的解码新思路**  
   - DBICM 的 **窗口式解码** 把“已解码子块的外部信息”双向循环利用，暗示在 **多流、多层次调制** 场景下，**信息互助**（information cooperation）仍是提升可靠性的关键。  

5. **分析工具的统一化**  
   - 通过 **Gamma 拟合 + 随机几何学**，论文③为 **多天线/多表面、大规模网络** 的性能评估提供了可复用的分析框架，未来可延伸至 **MIMO‑RIS、RIS‑OFDM、RIS‑MIMO‑NOMA** 等更复杂系统。  

---

## 5️⃣ 对非专业读者的科普解释  

- **智能反射面（IRS / RIS）**：想象在城市里装上一层“可调镜子”，它不产生信号，只是把已有的无线电波按照预先设定的角度反射或透射，使信号更容易到达需要的地方。  

- **全双工（Full‑Duplex）**：传统无线设备在同一时间只能发或收。全双工允许 **同时发送和接收**，但会产生自干扰（自己的发射信号干扰自己接收），所以需要 **自干扰消除（SIC）** 技术。  

- **非正交多址（NOMA）**：在同一频段、同一时间，多个用户通过 **功率层次差异** 同时发送，接收端使用 ** Successive Interference Cancellation (SIC)** 逐层解码。  

- **准
