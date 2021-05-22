# 2021-05-18 · cs.IT · Part 1/1

> 论文数：10 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑05‑18  cs.IT 当日研究动态报告  

**说明**：本报告严格依据各篇摘要撰写，所有模型、数据集、算法等专有名词均保留原英文形式。为帮助非专业读者理解，正文中加入了通俗解释和背景介绍。  
---  

## 一、当日热点方向概览  

| 方向 | 涉及论文 | 关键技术/概念 |
|------|----------|----------------|
| **新型代数编码与密码函数** | ① New LCD MDS codes of non‑Reed‑Solomon type、③ Analysis of LDPC Codes over Finite Integer Rings for the Lee Channel、⑤ Two new infinite classes of APN functions、⑩ An Analysis of Probabilistic Forwarding of Coded Packets on Random Geometric Graphs | LCD + MDS、Lee 度量、非二进制 LDPC、APN（Almost‑Perfect‑Nonlinear）函数、网络编码 + 随机转发 |
| **智能化无线网络（AI + 大规模天线/反射面）** | ② Learning‑Based Robust Resource allocation for D2D Underlaying Cellular Network、④ AI Based Landscape Sensing Using Radio Signals、⑥ Utility‑Based Precoding Optimization Framework for Large Intelligent Surfaces、⑦ IRS‑Aided Wireless Relaying: Optimal Deployment and Capacity Scaling | 机器学习驱动的鲁棒资源分配、基站侧环境感知、Large Intelligent Surface（LIS）、Intelligent Reflecting Surface（IRS）部署与容量分析 |
| **信息论估计与时效隐私** | ⑧ A note on the unbiased estimation of mutual information、⑨ Timely Private Information Retrieval | Kozachenko‑Leonenko 最近邻估计、偏差显式计算、Age of Information（AoI）在 PIR 中的应用 |
| **交叉趋势** | ②、④ 中的 **AI + 鲁棒优化**；⑥、⑦ 中的 **大规模天线/反射面**；⑩ 中的 **编码 + 概率转发** | 体现了“AI 与信息论/编码、天线硬件与算法”高度融合的趋势。 |

下面分别对每一大方向进行深入阐述，并逐篇列出核心贡献、方法特点与实验/应用场景。

---

## 二、编码理论与信息安全新进展  

### 2.1 代表性工作概述  

本方向聚焦 **代数结构**（如 LCD、MDS、APN）与 **非传统信道模型**（Lee 度量、几何图）上的 **编码/函数构造**。这些工作往往服务于 **可靠通信**、**存储安全** 以及 **密码学**，同时在理论上推动了有限域/环上的极限分析。

### 2.2 论文细分  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/实验场景 |
|------|------|----------|----------|----------------|
| **①** | *New LCD MDS codes of non‑Reed‑Solomon type* | 首次给出 **非 Reed‑Solomon 类型** 的 **Euclidean 与 Hermitian LCD MDS** 码构造，且证明这些码 **不等价于** 现有通过 Carlet 等方法得到的 LCD 码。 | 基于 **Beelen et al. (2017)** 与 **Roth & Lempel (1989)** 的代数构造技巧，利用 **单项式等价（monomially equivalent）** 判别新旧码的关系。 | 适用于 **通信系统、分布式存储、量子纠错** 等需要 **高最小距离 + 互补对偶** 的场景。 |
| **③** | *Analysis of Low‑Density Parity‑Check Codes over Finite Integer Rings for the Lee Channel* | 研究 **非二进制 LDPC** 在 **Lee 度量** 下的两类信道：① 匹配 Lee 度量的 DMC，② 常数 Lee 权重误差向量模型，证明大块长极限下两信道条件分布相同。 | 通过 **随机编码并联界（random coding union bound）** 给出块错误率上界；采用 **密度演化（density evolution）** 与 **仿真（belief propagation + 低复杂度符号消息传递）** 验证误码性能。 | 目标为 **Lee 度量下的容错存储/通信**，尤其在 **相位调制、格码**等场景有潜在应用。 |
| **⑤** | *Two new infinite classes of APN functions* | 提出 **两族新的无限 APN 函数**：① 基于 **双变量形式** 的扩展，② 形如 \(L(z)^{2^{m}+1}+v z^{2^{m}+1}\) 的广义构造，且在 \(\mathbb{F}_{2^{8}}\)、\(\mathbb{F}_{2^{9}}\) 上经 **CCZ‑invariant \(\Gamma\)-rank** 计算证实 **与已知所有无限族不等价**（CCZ‑inequivalent）。 | 通过 **在 \(\mathbb{F}_{2^{m}}^2\) 上加入特殊项** 与 **线性化多项式** 的组合，实现对已有 Gologlu、Bracken 等家族的推广；利用 **代码同构** 解释与 Edel‑Pott switch 方法的关联。 | APN 函数是 **抗差分密码学攻击** 的核心，研究有助于 **设计更安全的 S‑box**。 |
| **⑩** | *An Analysis of Probabilistic Forwarding of Coded Packets on Random Geometric Graphs* | 在 **随机几何图（RGG）** 中引入 **网络编码 + 概率转发** 的协同机制，给出 **最小转发概率** 能保证“大多数节点能够解码”(near‑broadcast)。在 **正确选择编码冗余 \(n\)** 的条件下，可显著降低 **总传输次数**。 | 建立 **编码后 k‑of‑n 可解码条件** 与 **节点的独立转发概率 \(p\)** 的关系；通过 **期望传输次数** 作为能耗指标，比较 **有编码 vs 无编码** 的两种转发策略。 | 适用于 **密集 ad‑hoc 网络、物联网广播**，强调 **能耗-可靠性折中**。 |

### 2.3 趋势解读  

1. **从 Reed‑Solomon 向更一般代数结构迁移**（①）——传统 MDS 码在实际系统中受限于实现复杂度，非 RS 型 LCD MDS 为硬件实现提供了更灵活的选项。  
2. **非二进制、环上码的理论深化**（③）——Lee 度量对应相位/相对位移误差，研究为 **相位调制、格基码** 提供性能上限。  
3. **APN 函数族的系统化构造**（⑤）——密码学社区正从“单例”转向“族级”构造，以支撑下一代轻量化密码标准。  
4. **网络编码与概率转发的协同**（⑩）展示了 **信息论编码与网络层协议** 的交叉融合，预示未来 *coding‑aware MAC* 设计的可能性。  

---

## 三、智能无线网络与资源管理  

### 3.1 共同技术脉络  

- **AI／机器学习** 用于 **不确定信道建模**（②）和 **环境特征提取**（④）。  
- **大规模、分布式天线/反射面**（LIS、IRS）提供 **超高光谱效率** 与 **灵活的波束控制**（⑥、⑦）。  
- **鲁棒优化** 与 **效用函数（utility）** 驱动 **功率/预编码** 的定量决策。  

### 3.2 论文细分  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/实验场景 |
|------|------|----------|----------|----------------|
| **②** | *Learning‑Based Robust Resource allocation for D2D Underlaying Cellular Network* | 在 **D2D 共存** 场景下，针对 **CSI 不确定性** 引入 **机会约束（chance constraint）**，实现 **最大化小区用户吞吐量** 并保证 **D2D 可靠性**。 | 1) 将 CSI 不确定集合用 **对称几何（多面体、椭圆、盒）** 表示；2) 进一步使用 **支持向量聚类（SVC）** 构造 **紧凑凸集合**，显著降低保守性；3) 推导对应 **凸鲁棒对偶** 并用 **二分搜索** 求解功率分配。 | 通过 **仿真** 对比 **鲁棒 vs 非鲁棒**（非鲁棒即忽略不确定性），验证在不同不确定集合下的性能提升。 |
| **④** | *AI Based Landscape Sensing Using Radio Signals* | 提出一种 **基站（BS）侧** 利用 **常规无线信道特征** 推断 **用户设备（UE）所处的环境（森林、建筑内等）** 的 AI 框架，避免 UE 端装配雷达。 | 1) 从 **信道状态信息（CSI）** 中提取 **特征向量**（如多径时延、功率谱等）；2) 采用 **监督学习模型**（具体模型未提及）完成 **环境分类**；3) 在 **伦敦真实场景** 实验中实现 **>95%** 的精度。 | 适用于 **需感知用户位置/环境但受功耗/成本限制的 5G/6G 物联网**。 |
| **⑥** | *Utility‑Based Precoding Optimization Framework for Large Intelligent Surfaces* | 在 **Large Intelligent Surface (LIS)** 上系统分析 **波束宽度、旁瓣**，并在 **不同效用函数**（如总功率、能效、用户公平性）下 **优化预编码** 与 **发射功率**。 | 1) 将 **传统 MIMO** 的波束特性延伸至 **二维密集天线阵列**；2) 对比 **零迫近（ZF）**、**最小均方误差（MMSE）**、**分层波束** 等预编码方案；3) 引入 **效用函数** 成为 **多目标优化** 的核心。 | 通过 **数值仿真** 展示在 **大规模天线面**（上千天线）下的 **光谱效率提升潜力**。 |
| **⑦** | *IRS‑Aided Wireless Relaying: Optimal Deployment and Capacity Scaling* | 研究 **IRS 辅助的 decode‑and‑forward 中继系统**，分析 **单 IRS** 与 **多 IRS** 三点部署（靠近 S、R、D）在 **大 M（反射单元数）** 时的 **容量标度**。 | 1) 在 **LOS（视距）信道模型** 下，通过 **相位对齐** 推导 **容量随 M 的增长率**；2) 证明 **将 IRS 部署在中继 R 附近** 获得最高容量；3) 为 **多 IRS** 提出 **协同被动波束成形** 方案，理论上容量标度超过单 IRS。 | 给出 **数值实例** 验证理论，提供 **部署决策** 的参考（如在 5G/6G 网络中放置大量低功耗反射面）。 |

### 3.3 趋势解读  

| 趋势 | 现象 | 可能的未来研究方向 |
|------|------|-------------------|
| **AI‑驱动的信道/环境感知** | ②、④ 把 **机器学习** 与 **不确定信道建模** 相结合，直接在基站侧完成感知或资源分配。 | - 更高效的 **深度特征学习**（如自监督学习）<br>- 跨设备 **联邦学习** 保护隐私 |
| **大规模被动/主动表面** | LIS（⑥）提供 **连续面天线**，IRS（⑦）提供 **低成本被动波束**，二者在 **容量/能效** 上均表现出 **线性或次线性提升**。 | - **混合 LIS/IRS** 系统设计<br>- **硬件容错** 与 **低分辨率相位控制** 的鲁棒性研究 |
| **鲁棒优化与几何不确定集** | ② 中使用 **对称几何集合** 与 **SVC** 两种方式建模 CSI 不确定性，展示了 **保守性-性能** 的权衡。 | - 结合 **分布式学习** 动态更新不确定集<br>- **分布式鲁棒调度** 在大规模 D2D/IoT 中的实现 |
| **效用函数多目标化** | ⑥ 将 **功率、能效、用户公平** 等视为效用函数进行统一优化，体现了 **系统层面的多目标权衡**。 | - 引入 **经济学模型**（如拍卖、价格机制）<br>- **实时自适应效用** 随网络状态变化而动态切换 |

---

## 四、信息论估计与时效隐私  

### 4.1 代表性工作概述  

这两篇论文把 **信息度量**（互信息、Age of Information）与 **实际系统需求**（无偏估计、时效性）结合，提供了更 **可解释** 与 **可度量** 的评估手段。

### 4.2 论文细分  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/实验场景 |
|------|------|----------|----------|----------------|
| **⑧** | *A note on the unbiased estimation of mutual information* | 说明 **Kozachenko‑Leonenko (KL) 最近邻估计器** 在 **度量空间** 上的 **偏差** 可以 **显式计算**，为求解 **无偏互信息估计** 提供理论依据。 |
