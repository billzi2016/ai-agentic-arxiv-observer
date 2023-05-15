# 2023-05-11 · cs.IT · Part 1/1

> 论文数：30 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑05‑11 cs.IT 研究动态报告**  
（共计 30 篇论文，按研究主题归类并逐篇概述核心贡献、方法要点、适用场景与实验评估）

---

## 1. 编码理论、码长/距离界限与构造新进展  

本板块聚焦 **线性/循环码、BCH 码、Reed–Solomon 码、二进制删除通道、单错误纠正** 等经典编码模型的结构分析、距离上界与构造算法。  

### 1.1 共同趋势  

| 方向 | 主要问题 | 共同技术手段 |
|------|----------|--------------|
| **权重分布/非零权重上界** | 给出 constacyclic 码非零权重的紧致上界 | 通过自动化群（cyclic shift、标量乘）在码字集合上的轨道计数，得到 $N_{\langle\rho\rangle}$ 与 $N_{\langle\rho,M\rangle}$ 的显式公式。 |
| **LCD（线性互补对偶）BCH 码维数** | 在 $\frac{q^m+1}{\lambda}$ 长度下求 LCD BCH 码的维数与最小距离下界 | 分析余数类领头（coset leader）结构，给出设计距离 $\delta$ 区间的精确维数公式并证明其下界优于经典 BCH 估计。 |
| **反馈与单错误纠正** | 在 $q$‑元对称信道加入噪声自由反馈，如何以最少的反馈次数实现单错误纠正 | 递归构造编码方案；证明 **两次完整反馈** 已足以达到完整反馈的容量；提出一次性反馈方案，得到与 Hamming 码相同的参数（对非素数幂 $q$ 亦适用）。 |
| **删除通道容量上下界** | 细化二进制删除通道（BDC）在高删除概率 $d\ge 0.68$ 区间的容量界限 | 通过改进 **Blahut‑Arimoto**（BA）算法的空间复杂度，实现更细致的数值求解；得到新的上界 $0.3745\,(1-d)$ 与下界 $0.1221\,(1-d)$。 |
| **Reed‑Solomon 紧凑修复组** | 去中心化存储系统（如 Storj）中多失效恢复的“紧凑”修复组设计 | 将修复组视为有限域子集的覆盖问题；利用 **最小击中集** 与 **Burnside 引理**、**莫比乌斯反演**，给出单子空间、多个子空间情况下的渐近紧界。 |
| **线性码核（Hull）维度与最小距离** | 在固定核维度约束下，怎样保证码的最小距离仍可达到 Gilbert‑Varshamov 级别 | 采用概率法构造满足指定 Hull 维度的随机线性空间，并给出相应的 GV 型存在性充分条件。 |

### 1.2 单篇论文核心贡献  

| 编号 | 题目 | 贡献要点 |
|------|------|----------|
| **[1]** | *A tight upper bound on the number of non-zero weights of a constacyclic code* | 给出 $\langle\rho\rangle$ 与 $\langle\rho,M\rangle$ 两个子群作用下的轨道数公式，进而得到 **非零权重数的上界**；展示若干 **不可约/可约 λ‑constacyclic 码** 实例表明该上界**可达**；提供 $N_{\langle\rho\rangle}=N_{\langle\rho,M\rangle}$ 的充分条件。 |
| **[2]** | *Dimensions of some LCD BCH codes* | 对长度 $\frac{q^m+1}{\lambda}$、设计距离 $\delta$ 在两段区间分别给出 **精确维数**；证明这些 LCD BCH 码的 **最小距离下界**（通过 BCH 不等式）优于普通 BCH 码。 |
| **[15]** | *Correcting One Error in Non-Binary Channels with Feedback* | 构造 **两次完整反馈** 足以实现与无反馈同样的传输消息数；提出 **一次性反馈** 方案，对非素数幂 $q$ 仍可获得 **Hamming 码同等参数**；给出 **单次反馈** 条件下的 $q^{n-2}$ 大小码（类比 Reed‑Solomon）。 |
| **[30]** | *Improved Upper and Lower Bounds on the Capacity of the Binary Deletion Channel* | 改进 BA 算法的 **空间复杂度**，扩展上界分析至 $d\ge0.68$，得到 **新上界 0.3745·(1‑d)**；利用改进的 BA 产出更优 **run‑length 分布**，提升下界至 **0.1221·(1‑d)**。 |
| **[10]** | *Designing Compact Repair Groups for Reed‑Solomon Codes* | 将“紧凑修复组”抽象为 **最小击中集** 问题；在单子空间生成的修复组情形下给出 **渐近紧的上下界**；利用 **Burnside 引理** 与 **莫比乌斯反演** ，构造多子空间方案实现上界的 **可达性**。 |
| **[29]** | *Linear Codes with Prescribed Hull Dimension and Minimum Distance* | 用 **概率方法** 证明在给定 Hull 维度下仍可得到满足 **Gilbert‑Varshamov** 级别的最小距离；提供 **存在性的充分条件**（类似 GV 不等式）。 |

---

## 2. 分布式计算、编码计算与隐私保护  

该方向围绕 **分布式矩阵乘、私有信息检索、可编程缓存、以及深度强化学习在分布式系统中的应用** 进行创新。   

### 2.1 共同趋势  

| 关键问题 | 解决思路 |
|----------|----------|
| **不可信/受攻击工作节点检测** | 将受攻击节点的识别建模为 **概率组检测（probabilistic group testing）**，利用稀疏校验码降低检测测试次数至 $O\!\big(\frac{L\log n}{\alpha}\big)$。 |
| **热插拔（hotplug）模型下的需求隐私** | 通过 **MDS 编码** 与 **私钥缓存** 设计两套方案，实现 **低子分段（sub‑packetization）** 与 **小存储** 的需求隐私，且在小缓存（small‑memory）下拥有更低的 **通信负载**。 |
| **自适应隐私保护编码计算** | 引入 **层次化任务划分** 与 **任务取消**，将整体 MINLP 问题转化为 **最大值下降（Maximum‑Value Descent, MVD）** 近似求解；在 **编码率**（计算负载比）上实现 **最优**，并在仿真中降低任务完成时延 20‑47%。 |
| **单服务器可柔性 PIR（PPIR‑SI）** | 在 **侧信息（Side Information）** 未知的情况下，证明 **侧信息反而降低下载率**，即 **PPIR‑USI** 的容量低于不含侧信息的标准 PPIR。 |
| **深度强化学习在 UAV 干扰管理** | 将 **干扰** 看作 **无需 CSI（信道状态信息）** 的强化学习环境，使用 **多智能体 DRL** 与线性/次线性扩展技巧，实现 **去中心化** 干扰抑制，适配 3‑D UAV 网络。 |

### 2.2 单篇论文核心贡献  

| 编号 | 题目 | 贡献要点 |
|------|------|----------|
| **[3]** | *Demand Privacy in Hotplug Caching Systems* | 在 **热插拔** 场景（部分用户离线）下，引入 **私钥缓存** 并基于 **MDS** 码设计两套 **需求隐私** 方案；在 **小缓存** 区域相比基线降低 **子分段** 与 **通信负载**。 |
| **[4]** | *Probabilistic Group Testing in Distributed Computing with Attacked Workers* | 将 **受攻击工作节点检测** 转化为 **噪声组检测**，提出 **稀疏 parity‑check 码** 进行 **编码/解码** 与 **可靠节点识别**；测试次数 $O(\frac{L\log n}{\alpha})$ 明显优于传统冗余计算。 |
| **[13]** | *Adaptive Privacy‑Preserving Coded Computing With Hierarchical Task Partitioning* | 提出 **APCC** 框架，兼顾 **完整/近似结果** 需求；证明 **信息理论最优** 编码率；通过 **层次任务划分 + 任务取消** 构造 MINLP，使用 **MVD** 算法求解，实验表明 **时延降低 20‑47%**。 |
| **[19]** | *Single‑Server Pliable Private Information Retrieval With Side Information* | 定义 **PPIR‑SI** 与 **PPIR‑USI**（未识别侧信息）模型；证明在 **未识别侧信息** 条件下 **容量下降**，即侧信息对下载率无利；给出 **线性** 编码方案并证明其 **容量上界**。 |
| **[25]** | *Deep Reinforcement Learning for Interference Management in UAV‑based 3D Networks* | 提出 **无需 CSI** 的 **深度强化学习** 干扰管理框架；讨论 **线性/次线性** 可扩展性与 **多智能体** 去中心化实现；通过仿真展现对 **UAV 3‑D 网络** 干扰的显著抑制。 |

---

## 3. 缓存、索引编码与资源分配的语义/位置感知  

该方向涵盖 **语义感知资源分配、位置感知缓存、偏好可塑索引编码** 等新兴网络层面技术。  

### 3.1 共同趋势  

| 研究主题 | 关键创新 |
|----------|----------|
| **语义通信的资源调度** | 引入 **语义熵**（semantic entropy）定义，用 **QoE（Quality‑of‑Experience）模型** 链接语义压缩、功率、信道分配；利用 **DQN** 求解功率/信道子问题，匹配算法解决子载波分配；兼容传统 Shannon 通信。 |
| **位置感知多天线缓存** | 通过 **LAPDA（Location‑Aware Placement Delivery Array）** 进行非均匀缓存分配；结合 **加权最大最小（weighted max‑min）** 预编码，在信道弱区降低传输量；保持 **编码增益 + 空间复用增益**。 |
| **偏好可塑索引编码（PPICOD）** | 在 PICOD 基础上加入 **用户对未知消息的偏好排名**，定义 **满意度度量**，探讨 **码长‑满意度** 的 **Pareto 前沿**；改进 **Greedy Cover** 算法以在每轮兼顾覆盖与满意度提升。 |

### 3.2 单篇论文核心贡献  

| 编号 | 题目 | 贡献要点 |
|------|------|----------|
| **[6]** | *QoE‑based Semantic‑Aware Resource Allocation for Multi‑Task Networks* | 定义 **semantic entropy**，分析其与 **Shannon entropy** 的关系；构建 **QoE** 优化模型覆盖 **语义压缩、功率、信道分配**；使用 **DQN** + **低复杂度匹配** 求解，实验证实对比传统方案显著提升。 |
| **[20]** | *Low‑Complexity Multi‑Antenna Coded Caching Using Location‑Aware Placement Delivery Arrays* | 设计 **LAPDA** 结构，实现 **非均匀缓存** 与 **线性波束成形**；加权 **max‑min** 预编码在弱连通区域降低所需数据量；在大规模网络中仍保持 **码字增益 + 多路复用增益**，显著降低平均与 95% 分位延迟。 |
| **[9]** | *Preferential Pliable Index Coding* | 引入 **偏好排名** 并定义 **满意度**；理论上刻画 **码长‑满意度** 的 **Pareto** 关系；基于 **Greedy Cover** 的改进算法在每轮兼顾 **覆盖数** 与 **平均满意度**；数值实验表明靠近 **暴力搜索** 得到的 Pareto 边界。 |
| **[5]** | *Reliable Throughput of Generalized Collision Channel without Synchronization* | 将 **Massey‑Mathys** 碰撞信道模型推广至 **多收发器、任意时延** 场景；在 **同步/非同步** 情形下证明 **可靠吞吐率区域** 相同；给出 **协议序列**（protocol sequences）实现 **吞吐率最优**，并标记可逼近外部边界的序列。 |
| **[7]** | *An Asynchronous Massive Access Scheme with Dynamic Range Considerations* | 处理 **近远距离差** 与 **任意模拟时延** 的 **全异步** 大规模接入模型；给出 **码长随设备数、时延上界、动态范围** 的渐近标度定理；指出 **分组（grouping）** 同功率设备可实现 **时间共享** 优势；仿真验证分组与不分组两种情形。 |
| **[22]** | *On the Advantages of Asynchrony in the Unsourced MAC* | 在 **2‑用户二元加法信道**（2‑UBAC）无同步的框架下，证明 **任意微小帧移** 使 **线性码** 可实现 **容量 0.75 bit/用户**（相较同步下的 0.5）；基于 **密度演化** 设计 **不规则 LDPC**，优化度分布后在仿真中达到 **0.73 bit/用户**。 |

---

## 4. 信息论基础与新方法论  

聚焦 **有限状态维度、信息瓶颈、PID、信息光谱法、分布式假设检测、协同承诺等** 的理论突破。  

### 4.1 共同趋势  

| 主题 | 关键创新 |
|------|----------|
| **相对维度与子序列正则性** | 引入 **相对有限状态维度** $dim_{FS}^Y(X)$，等价于 **相对块熵率**；提出 **算术进程子序列** 的维度不等式，得到 **Wall 定理的加强版** 与 **相对正则性** 的新表征。 |
| **信息瓶颈（IB）紧界** | 对 **Hamming 通道** 证明 **表示字母表必须严格大于原变量**，即 **Witsenhausen‑Wyner
