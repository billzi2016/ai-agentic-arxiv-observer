# 2018-09-28 · cs.IT · Part 1/1

> 论文数：6 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2018‑09‑28  cs.IT 研究动态报告**  
（共 6 篇论文，全部基于作者提供的标题和摘要，未作任何捏造或推断）

---

## 一、整体概览  

当天的论文主要集中在 **两大热点方向**：

| 热点方向 | 涉及论文 | 关键技术关键词 |
|----------|----------|----------------|
| **1. 能量+信息协同的无线传输** | [1] | FDD、MU‑MISO、Wireless‑Powered Communication Network (WPCN)、Energy Beamforming、CSI 反馈、SDMA、吞吐量公平优化 |
| **2. 编码与调制的创新设计** | [2]、[3]、[4]、[5]、[6] | Cocktail BPSK、Cross Power Utilization、Ternary Message Passing (TMP)、Protograph LDPC、Strong Coordination、Polar Codes、Locally Repairable Codes (LRC)、Maximal Recoverability (MR)、Sum‑Rank Codes、Kasami codes、完全正则 (Completely Regular) |

从宏观上看，**无线能量传输**与**低复杂度、可动态配置的纠错/调制方案**是两条并行且相互促进的研究主线：前者关注如何在有限的频谱和硬件资源下实现能源与信息的同步供给；后者则在如何在噪声信道、存储系统或网络级协同场景中，以更低的计算/存储开销取得更接近理论极限的性能。

下面按热点方向展开详细分析。

---

## 二、热点方向 1 —— 能量+信息协同的无线传输  

### 1. 代表性工作：Throughput Optimization in FDD MU‑MISO Wireless Powered Communication Networks  

**论文概览**  
- 系统模型：单个 **Hybrid Data‑and‑Energy Access Point (HAP)** 配备多天线，采用 **Frequency‑Division Duplexing (FDD)** 与 **Multiple‑User Multiple‑Input‑Single‑Output (MU‑MISO)** 结构。下行（DL）仅用于 **Wireless Energy Transfer (WET)**，上行（UL）负责 **Channel State Information (CSI)** 反馈与 **Wireless Information Transmission (WIT)**。  
- 关键技术瓶颈：在 FDD 下，能量波束成形（**Energy Beamforming, EB**）必须依赖 CSI，而 CSI 只能通过 UL 反馈获得。  

**核心贡献**  
1. **帧结构创新**：将 UL 时隙细分为两阶段——  
   - **CSI 反馈阶段**：所有单天线无线设备（WD）向 HAP 反馈信道信息。  
   - **WIT 阶段**：HAP 采用 **Space‑Division‑Multiple‑Access (SDMA)** 同时向所有 WD 发送信息。  
2. **公平性导向的吞吐量优化**：目标是 **最大化最小 WIT 数据率**（即对所有 WD 实现速率公平），形成一个非凸优化问题。  
3. **凸化求解框架**：通过迭代方法将原问题松弛为 **两个子问题**，分别分析其 **凸性条件**，进而得到可求解的闭式或数值解。  
4. **天线规模分析**：给出当 HAP 天线数目趋于无穷时系统性能的渐进行为，验证了 **大天线阵列（Massive MIMO）** 在提升能量输送与信息吞吐方面的潜在优势。  
5. **仿真验证**：数值模拟表明，所推导的理论分析与实际系统表现高度吻合，且所提方案在不同天线数、功率预算下均能实现所述公平吞吐率提升。

**应用场景**  
- 物联网（IoT）节点的 **无线充电 + 数据回传** 场景，如传感器网络、智能计量系统。  
- 对 **功率受限**、但又要求 **实时信息交互** 的移动终端（如可穿戴设备）提供一种兼顾能量补给与通信速率的完整解决方案。

**值得关注的技术趋势**  
- **CSI 反馈开销与能量供应的协同设计**：如何在保持足够 CSI 精度的同时，最小化反馈功耗，是后续研究的关键。  
- **大规模天线阵列在 WPCN 中的实用化**：本工作对天线数量的极限分析为后续 5G/6G 中的 **能量波束成形** 提供了理论支撑。  

---

## 三、热点方向 2 —— 编码与调制的创新设计  

本方向涵盖 **调制层面的功率利用、低精度消息传递、网络层面的强协调、存储系统的可动态局部修复以及经典密码码的结构新解**，可进一步细分为 5 个子方向。

### 2.1 Cocktail BPSK：跨功率利用的高数据率调制  
**核心思想**  
- 将 **两个独立的 BPSK 符号** 以 **不同权重** 叠加（形如 “鸡尾酒”），形成复合信号。  
- 接收端利用 **Cross Power Utilization** 技术，使得两路 BPSK 能在 **不相互干扰** 的条件下被 **独立解调**。  

**理论分析 & 实验**  
- 在 **加性白噪声 (AWGN)** 信道上推导了 **可达数据率表达式**。  
- 数值仿真表明：在 **低 SNR** 区域（信噪比小），该方案的 **可达速率** 超过 **高斯输入** 所对应的 **信道容量**（即传统 Shannon 上限的凸极限），展示了 **功率利用效率的显著提升**。  

**科普解释**  
传统的二进制相移键控（BPSK）每次只能携带 1 bit 信息，而 Cocktail BPSK 通过**层叠两条信息流**并巧妙地利用它们的功率交叉，使得 **在相同功率预算下** 能够实现 **接近 2 bits/Hz** 的传输速率，尤其在噪声占优的环境中优势更为突出。

### 2.2 Protograph‑Based LDPC Code Design for Ternary Message Passing Decoding  

**技术创新**  
- **Ternary Message Passing (TMP)**：变量节点（VN）和校验节点（CN）之间只交换 **三元（{-1, 0, +1})** 信息；VNs 仍然使用从信道得到的 **软信息**（如 LLR）。  
- **密度演化 (Density Evolution)**：针对 **无结构（unstructured）** 与 **Protograph** 两类 LDPC 队列，分别构建了 **TMP 的收敛分析**。  
- 推导了 **稳定性条件**（阈值）以及 **对比二元消息传递 (binary MP)** 的 **渐近增益**（最高可达 **0.6 dB**）。  

**实验验证**  
- 在 **有限长度**（实际码长）仿真中，使用 TMP 优化的 Protograph LDPC 码相较于为 **未量化belief propagation** 设计的码获得 **约 0.5 dB** 的增益。  

**意义**  
- 将 **消息量化** 从二元提升到三元，显著 **降低解码复杂度**（只需三种状态更新），同时保持与全精度 BP 相当的误码性能，是面向 **低功耗硬件实现** 的重要一步。

### 2.3 Strong Coordination over Noisy Channels with Strictly Causal Encoding  

**研究背景**  
- 在 **两节点网络** 中，发送端（Encoder）必须 **严格因果**（strictly causal）地生成信号；接收端（Decoder）则可使用 **非因果**（non‑causal）信息进行重构。目标是使 **输入/输出序列与源/重构序列** 在 **强统计相似**（strong coordination）意义下保持一致。  

**主要成果**  
1. 给出了 **强协调区域** 的 **内外界限（inner / outer bounds）**，从信息论角度刻画了可实现的率‑失真对。  
2. 证明 **极化码 (Polar Codes)** 可实现 **内界限**，即通过 **极化变换** 可在实际系统中构造满足强协调需求的编码方案。  

**价值**  
- 为 **分布式控制、协同感知** 以及 **安全隐私对齐** 等场景提供了 **可实现的编码框架**，并首次将 **极化码** 与 **强协调** 任务相结合。

### 2.4 Universal and Dynamic Locally Repairable Codes with Maximal Recoverability via Sum‑Rank Codes  

**问题定位**  
- **局部可修复码 (LRC)** 旨在在 **存储系统** 中通过少量 **局部节点** 快速修复单点失效；**最大可恢复性 (MR)** 则要求在 **任何符合局部约束的全局擦除模式** 下都能恢复。  

**创新构造**  
- 采用 **两层架构**：外层为 **Sum‑Rank 码**，内层为 **局部线性码**（可为 MDS 也可非 MDS），实现 **“disjoint local groups”**。  
- **可动态调整**：局部码的 **局部性、局部距离、局部域大小** 均可在 **不重新编码全局码** 的前提下 **增删改**，从而适配 **冷热数据** 或 **存储节点变更**。  
- **字段规模**：所需全局字段大小约为 **\(g^{r}\)**（\(g\) 为局部组数，\(r\) 为最大局部性），在 **相同局部性** 条件下相较于既往 MR‑LRC 方案实现 **显著的字段规模下降**（特别是 \(r\le h\) 时）。  
- **复杂度对比**：在局部性受限、局部组数大时，**全局擦除纠错复杂度** 与 **Tamo‑Barg 码** 或 **Reed‑Solomon + 本地复制** 相当；局部修复效率与 **局部码笛卡尔积** 相当。  

**进一步拓展**  
- 当 **\(r=1\)**、**\(h=0\)** 时，结构退化为 **Reed‑Solomon + 本地复制**；当 **\(r\) 较大** 时，可直接得到 **层次化 MR‑LRC**。  
- 引入 **subextension subcodes** 与 **sum‑rank alternant codes**，在牺牲信息率的前提下进一步 **指数级降低字段规模**。  

**实用意义**  
- 该构造对 **云存储、分布式文件系统**（如 Azure、Google Cloud）中 **冷热数据的灵活调度**、**节点扩容/收缩** 具有直接的工程价值。

### 2.5 A new approach to the Kasami codes of type 2  

**结构性突破**  
- 通过 **将长度为 \(q+1\) 的循环 MDS 码（基于域 \(F_q\)）与长度为 \(q-1\) 的 Simplex 码拼接**，得到 **Kasami 码**（长度 \(q^{2}-1\)）的 **对偶码**。  
- 此拼接提供了 **权重分布** 的全新推导方式，进而得到 **coset graph**（陪集图）的新描述，并重新证明了 **Kasami 码的完全正则性 (completely regular)**。  

**附加成果**  
- 确定了 **Kasami 码** 与其对应 **\(q\)‑元 MDS 码** 的 **自同构群 (automorphism groups)**。  
- 基于上述结构，构造了 **一族新的循环完全正则码**（推广到 **generalized Kasami codes**），这些码的 **coset graph** 与原 Kasami 码同构。  
- 进一步通过 **组合 Kasami（或广义 Kasami）码的陪集**，得到 **更大的完全正则码族**，其中既包括 **加性码** 也包括 **非受限码**。  

**学术价值**  
- 为 **有限域上循环码**、**完全正则码** 的结构理论提供了 **统一的代数视角**，且为后续 **码的自同构** 与 **图谱分析** 奠定基础。

---

## 四、新颖方法汇总  

| 方法 | 所属论文 | 关键创新点 | 可能的延伸方向 |
|------|----------|------------|----------------|
| **跨功率利用 (Cross Power Utilization)** | [2] Cocktail BPSK | 两路 BPSK 以不同权重叠加、非干扰解调 | 适用于多用户上行、MIMO 复用的功率分配 |
| **帧结构的 CSI‑Feedback + SDMA 双阶段** | [1] | UL 分为 CSI 反馈与 WIT 两阶段，实现能量/信息分离 | 进一步探索 **反馈压缩**、**多频段协同** |
| **Ternary Message Passing (TMP)** | [3] | 消息集合从二元扩展至三元，结合软信息，提高解码效率 | 可推广至 **更高阶量化** 或 **硬件低功耗实现** |
| **极化码实现强协调** | [4] | 通过极化变换在 **严格因果编码** 条件下达成强统计匹配 | 与 **分布式学习、隐私保密** 中的协同任务结合 |
| **Sum‑
