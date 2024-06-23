# 2024-06-19 · cs.IT · Part 1/1

> 论文数：11 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑06‑19 cs.IT 研究动态报告**  
（共 11 篇论文，涵盖信息论/编码、人工智能驱动的无线网络、社会网络动力学三个大方向）

---

## 一、热点方向概览

| 方向 | 代表性子主题 | 关键技术/模型 | 为何成为热点 |
|------|--------------|--------------|--------------|
| **信息论与编码理论的极限与构造** | ① 一次性（one‑shot）编码容量 ② 子空间/子域线性码 ③ 语义/保密通信 ④ 图结构码 | 假设检验相对熵、折叠 Hamming 距离、Quasi‑MDS、图码的 Reed‑Solomon/concatenation、Covert‑Semantic 编码 | 随着量子通信、物联网安全以及机器学习生成内容的崛起，传统大块长码已不能满足“低延迟、低功耗、保密”需求，学界正聚焦于 **一次性分析、子结构约束和新型度量**。 |
| **AI/ML 驱动的下一代无线/网络系统** | ① 空天地一体化网络（OSAGIN） ② 波形自适应与能量收集 ③ 自监督定位（Channel Charting） ④ 基于 RL 的功耗/时延调度 ⑤ 高速移动下的波形混合 | 非线性 SWIPT、功率分割+时隙切换、深度强化学习（DRL）/强化学习（RL）策略、双边化 (bilateration) 与 LoS bounding‑box 损失、OTFS/OFDM 动态切换 | 5G/6G 正在向 **超高频、非地面平台、低功耗、低时延** 方向演进，网络拓扑更加异构，传统的静态配置已难以兼顾频谱利用率和能源效率。AI/ML 为 **实时感知‑决策闭环** 提供了可行路径。 |
| **社会网络动力学** | 二步通信、群体压力、自信心的影响 | 矩阵分析、图论的共识理论 | 随着社交平台的结构化演进，研究 **更真实的传播路径（朋友的朋友）** 对理解舆情蔓延具有重要意义。 |

> **科普小贴士**：  
> - **一次性（one‑shot）分析**指在只有一次或极少次数信道使用的情况下，直接给出可达的可靠传输速率，而不是在无限长码块里取极限。  
> - **SWIPT**（Simultaneous Wireless Information and Power Transfer）指同一无线信号既携带信息又能为接收端充电。  
> - **OTFS**（Orthogonal Time‑Frequency Space）是一种在时‑频二维平面上调制的波形，天然抗多普勒扩展，适合高速移动场景。

---

## 二、代表性工作详解

### 1. 信息论与编码理论

| 编号 | 题目 | 研究任务 | 方法亮点 | 关键实验/理论结果 |
|------|------|----------|----------|-------------------|
| **[1]** | *Abelian Group Codes for Classical and Classical‑Quantum Channels: One‑shot and Asymptotic Rate Bounds* | 在一次性和渐近（无限块）情形下，评价 **受群码结构约束** 的编码在经典及经典‑量子信道中的可达速率。 | - 提出 **融合编码同态与信道分布的输入概率分布**。<br>- 通过随机编码结合 **假设检验相对熵** 进行可达性分析。<br>- 逆向（converse）使用 **假设检验上界**。<br>- 将一次性解析延伸至 **单字母**（single‑letter）形式的渐进群码容量上下界。 | - 给出一次性下界可直接计算的 **closed‑form表达式**。<br>- 在记忆无关的平稳信道下，证明 **上、下界吻合**，得到 **精确的群码容量**。 |
| **[3]** | *Linear codes in the folded Hamming distance and the quasi MDS property* | 探索 **折叠 Hamming 距离**（即在子域上线性）下的线性码，定义并构造 **Quasi‑MDS（QMDS）** 与 **双重 QMDS** 码。 | - 将经典 MDS（最大距离可分）概念放宽至 **更宽松的单例界（Singleton bound）**。<br>- 给出 **限制、缩短、权重分布、几何描述** 等系统性理论。<br>- 通过 **二元构造** 实现相对场大小的 **最优长度**，超过任何传统 MDS。 | - 证明在给定域大小下， QMDS 码的长度 **可以比 MDS 更长**，并提供具体构造示例。 |
| **[5]** | *Unveiling Covert Semantics: Joint Source‑Channel Coding Under a Covertness Constraint* | 在 **隐蔽通信**（warden 监视）前提下，求 **语义通信**（joint source‑channel coding）的信息论极限。 | - 给出 **可达性（achievability）** 与 **匹配逆向（converse）** 两套定理，证明 **源‑信道分离仍然成立**（即可以先压缩再编码）。<br>- 实验上使用 **深度神经网络** 训练端到端系统，实现对 **分类任务** 的隐蔽传输。 | - 理论表明 **可靠传输的源符号数只能随信道使用数的平方根增长**（square‑root law），与经典隐蔽通道结果一致。<br>- 仿真显示 NN 方案在 **误码率与隐蔽性** 上接近理论边界。 |
| **[6]** | *Wiretapped Commitment over Binary Channels* | 研究 **在有线窃听者的二元噪声信道** 上实现 **两方承诺（commitment）协议** 的最大吞吐量——**wiretapped commitment capacity**。 | - 将 **两方承诺** 与 **信息论安全**（wiretap channel）结合，提出 **1‑private（无共谋）** 与 **2‑private（可能共谋）** 两种隐私模型。<br>- 通过信息论分析给出 **容量表达式** 与 **上/下界**。 | - 在 1‑private 情形下得到 **闭式容量公式**；在 2‑private 情形下提供 **可实现的速率下界**。 |
| **[10]** | *Error‑Correcting Graph Codes* | 将 **Hamming 距离的纠错码思想** 推广到 **图结构**（即顶点集合相同、邻接关系不同的图）中。 | - 给出 **非构造性（existence）** 的最优速率‑距离权衡。<br>- 构造 **图版 Reed‑Solomon**、**代码串接**、**dual‑BCH** 类比，得到 **任意速率‑任意距离** 的正距离码。<br>- 通过 **Ramsey 图** 实现 **高距离（δ≈1）** 的显式构造。 | - 证明在 **任意常数速率** 下可得到 **线性距离**；在 **距离趋近 1** 时仍有 **指数级规模的码**。 |

#### 共性归纳

1. **一次性/非平稳分析**——[1] 与 [5] 均在 **有限信道使用** 场景下给出信息论极限，突显 **低时延/低功耗** 场景的需求。  
2. **结构约束的码构造**——[3] 与 [10] 把 **代数/图论结构**（子域线性、图的邻接）纳入码的设计框架，提供 **比传统 MDS 更宽松的实现空间**。  
3. **安全/隐蔽需求**——[5]、[6] 关注 **外部观测者**（warden/eavesdropper）的信息泄露，展示 **信息论安全与编码的交叉**。  
4. **理论与实验并重**——[5] 用深度学习验证了理论模型的可实现性；[1] 与 [10] 则通过 **随机编码/构造性证明** 给出严谨的可达/不可达界。

### 2. AI/ML 驱动的无线/网络系统

| 编号 | 题目 | 场景与任务 | 方法亮点 | 实验/仿真验证 |
|------|------|------------|----------|----------------|
| **[2]** | *Overlay Space‑Air‑Ground Integrated Networks with SWIPT‑Empowered Aerial Communications* | **OSAGIN**：LEO 卫星 → 地面用户（GU），辅以 **能量受限的空‑空（A2A）网络**；研究 **能量收集+信息传输** 的可靠性（outage）表现。 | - 使用 **非线性能量收集模型**，结合 **功率分割 (PS) + 时隙切换 (TS)** 的 **混合 SWIPT**。<br>- 通过 **随机几何**（PPP）建模卫星、地面、空中节点的随机位置。<br>- 对 **Shadowed‑Rician**、**Nakagami‑m**、**Rician** 三种衰落分别推导 **闭式 outage 概率**。<br>- 分析 **完美/不完美连续干扰消除 (SIC)** 场景。 | - 采用 **Monte Carlo 仿真** 验证理论公式的精度。<br>- 对关键参数（功率分配比例、EH 效率、节点密度）进行数值敏感性分析，给出 **系统设计指南**。 |
| **[7]** | *AI‑Assisted Dynamic Port and Waveform Switching for Enhancing UL Coverage in 5G NR* | 在 5G 上行（UL）中，用户可在 **CP‑OFDM** 与 **DFT‑S‑OFDM** 之间切换，以兼顾 **峰均功率比 (PAPR)** 与 **块误码率 (BLER)**，重点提升 **Cell‑edge** 用户的覆盖。 | - **深度强化学习 (DRL)** 代理将 **SNR**、**Timing Advance (TA)** 作为状态，学习 **波形切换政策**。<br>- 优化目标是 **加权的吞吐率百分位**，兼顾 **边缘用户** 与 **整体平均**。<br>- 使用 **真实网络测量**（非仿真）作为训练/测试数据。 | - 与传统固定波形、阈值切换策略相比，DRL 方案 **提升关键吞吐率百分位** 超过 **30%**，且 **BLER** 降低。 |
| **[8]** | *Channel Charting in Real‑World Coordinates with Distributed MIMO* | **自监督定位**：将 **信道状态信息 (CSI)** 映射到 **低维“通道图”(channel chart)**，希望恢复 UE 的 **真实空间坐标**（而非仅保持局部几何）。 | - **双边化 (bilateration) 损失**：利用不同 AP 接收到的功率比较决定 UE 相对两 AP 的远近关系。<br>- **LoS bounding‑box 损失**：把 UE 限制在每个 AP 估计的 **视线 (LoS) 区域** 内。<br>- 采用 **神经网络** 端到端训练，保持 **完全自监督**（不依赖标注的真实位置）。 | - 在 **射线追踪** 与 **实测** 数据集上均优于基准（如仅使用欧氏距离或全局自编码器）。<br>- 误差在 **10–30 m** 量级，足以支撑 **室内/室外粗定位**。 |
| **[9]** | *Optimizing Wireless Discontinuous Reception via MAC Signaling Learning* | 通过 **Base Station (BTS)** 控制 **Discontinuous Reception (DRX)** 策略，以降低 **UE 电池消耗** 与 **发热**，特别针对 **Extended Reality (XR)** 流量的高时延/高带宽需求。 | - **强化学习 (RL)** 直接学习 **何时发送 MAC Control Elements (CEs)** 来触发 UE 的接收窗口，而不调节传统 **DRX 定时器**。<br>- 同时模拟 **5G NR 标准 CE** 与 **“超 5G”** 的 **自定义 CE**。 | - 在 XR 流量仿真中，RL 策略 **将单 UE 活跃时间降低 ≈ 50%**，在 9 UE 并发时仍保持 **≈20%** 的整体节能提升。<br>- 延迟保持在 XR 可接受范围（< 30 ms）。 |
| **[11]** | *An hybrid framework OTFS OFDM based on mobile speed estimation* | 高速移动场景下， **OFDM** 难以抵抗 **多普勒扩展**，而 **OTFS** 虽然鲁棒但处理复杂。提出 **根据用户速度动态切换** 两种波形的混合框架。 | - **速度估计** 依赖 **Integrated Sensing and Communication (ISAC) 雷达** 提供的 **多普勒信息**。<br>- 在速度阈值两侧分别使用 **OTFS** 或 **OFDM**，并通过 **轻量级调度算法** 控制切换开销。<br>- **复杂度优化**：对 OTFS 的子块大小、逆变换等进行简化，使总体复杂度接近 OFDM。 | - 仿真显示在 **
