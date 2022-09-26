# 2022-09-23 · cs.IT · Part 1/1

> 论文数：14 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑09‑23 cs.IT 研究动态报告**  
（基于当日 14 篇论文的标题与摘要，严格忠实原文，兼顾非专业读者的可读性）

---

## Ⅰ 整体概览

本日的论文集中围绕 **无线通信可靠性**（ outage、diversity、goodput）展开，重点涉及 **NOMA、MIMO、RIS、HARQ** 四类核心技术的组合与理论分析；同时出现了 **量子纠错**（QLTC）和 **跨境数据审计**（FIAT）两大跨学科热点。总体趋势可归纳为：

1. **从单一技术向多技术融合**：如 Virtual MIMO + NOMA、MIMO + HARQ、RIS + HARQ、MIMO + Cooperative Jamming 等，旨在在频谱、能耗与可靠性之间取得更优的平衡。  
2. **理论分析走向闭式表达**：大量工作给出 **闭式 outage 概率、渐近高 SNR 表达式、功率/速率最优解**，为系统设计提供可直接使用的公式。  
3. **实用性与鲁棒性并重**：考虑 **统计 CSI、硬件失配、相位噪声、时相关衰落、空间相关** 等实际因素，力求在实验或仿真层面验证理论的可行性。  
4. **跨领域创新**：量子局部可检测码（QLTC）实现常数声学性；FIAT 将 **零知识证明 + 智能合约** 用于跨境数据流的可信审计。  

以下章节分别从热点方向、代表性工作、新颖方法、值得关注的趋势以及逐篇概览四个层面展开。

---

## Ⅱ 热点方向 & 代表性工作

| 热点方向 | 关键技术 | 代表性论文（题目） | 核心贡献概述 |
|----------|----------|-------------------|-------------|
| **1. NOMA 与 MIMO 的协同增益** | Virtual MIMO、Zero‑Forcing、统计 CSI、Kronecker 相关模型 | 1 《Zero‑Forcing Based Downlink Virtual MIMO‑NOMA Communications in IoT Networks》 | 通过让每个 IoT 聚类内部的单天线设备协同形成虚拟 MIMO，利用 NOMA 超叠流并用 ZF 检测，实现仅依赖统计 CSI 的下行传输；给出 outage 与 goodput 的闭式/渐近分析，并基于 KKT 条件得到功率‑速率的交替迭代最优解。 |
| | | 2 《Achievable Diversity Order of HARQ‑Aided Downlink NOMA Systems》 | 研究三类 HARQ（Type I、HARQ‑CC、HARQ‑IR）在 NOMA 下的 **diversity order**，给出其随传输速率变化的阶梯式衰减规律，证明在低速率时可实现全时域分集；通过积分域划分技巧得到 outage 上下界并验证。 |
| | | 3 《Outage Performance and Optimal Design of MIMO‑NOMA Enhanced Small Cell Networks With Imperfect CSI》 | 将 MIMO‑NOMA 引入小区网络，使用 Kronecker 误差模型和 PPP 描述基站随机分布，分别推导 **随机分组** 与 **距离分组** 的 outage 闭式表达；在干扰受限 regime 下发现 BS 密度对平均 outage 影响不大；进一步通过预编码、接收滤波与速率选取实现 goodput 最大化。 |
| **2. HARQ 在不同场景下的可靠性分析** | Type‑I / HARQ‑CC / HARQ‑IR、时相关雷利、Rician、Keyhole、Beckmann、Full‑correlated MIMO | 8 《Outage Performance Analysis of HARQ‑Aided Multi‑RIS Systems》 | 在多 RIS 系统中加入 Type‑I 与 HARQ‑CC，针对 Rician 渠道推导精确 & 渐近 outage；证实最大分集阶等于 HARQ 轮数，并给出相位偏置的 **闭式最优设置**（反映路径方向与直射 LoS 对齐）。 |
| | | 9 《Performance Analysis of MIMO‑HARQ Assisted V2V Communications With Keyhole Effect》 | 针对城市 V2V 环境的 **Keyhole** 衰落，推导三类 HARQ（Type I、HARQ‑CC、HARQ‑IR）的闭式 outage；说明即使有 Keyhole 失去空间分集，仍可获得全时域分集；分析表明在大规模天线阵列下 HARQ‑IR 的优势趋于消失。 |
| | | 10 《Outage Analysis on Type I HARQ over Time‑Correlated Rayleigh Fading Channels》 | 通过无限级数表示把多次衰落的联合 CDF 转化为独立 Gamma 变量的加权和；提出 **截断误差指数衰减** 的数值计算方法，并给出高 SNR 渐近式，显示时间相关性对 outage 有负面影响但不破坏全分集。 |
| | | 11 《Outage Performance of Cross‑Packet HARQ》 | 引入 **交叉分组 HARQ (XP‑HARQ)**，在重传时同时发送新信息；给出两次传输的精确 outage 表达，及多于两次的紧界；在高 SNR 下证明 XP‑HARQ 仍可实现全时域分集。 |
| | | 12 《A General Analytical Approach for Outage Analysis of HARQ‑IR over Correlated Fading Channels》 | 使用 **条件 Mellin 变换** 将相关 Rayleigh 渠道的 outage 表示为 **负多项式权重** 与独立 Nakagami 子系统的混合；从而得到闭式和渐近结果，便于功率/速率的最优分配。 |
| | | 13 《On the Performance of Variable‑Rate HARQ‑IR over Beckmann Fading Channels》 | 在更一般的 **Beckmann** 衰落（含 LOS、时相关、I/Q 不同统计）下分析可变速率 HARQ‑IR，给出 outage 与 LTAT 的闭式表达；利用凸性/单调性特点设计 **交替迭代 + 分式规划** 的亚最优速率配置算法。 |
| | | 14 《Outage Performance Analysis of Full‑Correlated Rayleigh MIMO Channels》 | 完全考虑发射/接收端 **Kronecker 相关** 的 MIMO，得到基于 **Fox‑H** 函数的闭式 outage；利用 **主序列（majorization）** 论证相关性必然提升 outage；同样给出高 SNR 渐近式，阐明速率对 outage 的单调凸性。 |
| **3. RIS 与硬件/信道不完美的鲁棒波束设计** | RIS、硬件失配、相位噪声、MM、AO、RGA | 5 《RIS‑Aided MIMO Systems with Hardware Impairments: Robust Beamforming Design and Analysis》 | 在收发硬件失配、RIS 相位噪声、统计 CSI 三大实际缺陷下，最小化 **总平均 MSE**；采用 **交替优化 (AO)** + **MM** 求解每个子问题的闭式解，并用 **改进的黎曼梯度上升 (RGA)** 处理离散相位约束；仿真表明在高 SNR 下会出现 **不可逾越的 MSE floor**，且 RIS 元素数目并非越多越好。 |
| **4. 量子纠错的结构性进展** | QLTC、check product、hypergraph product、常数声学性 | 4 《Quantum Locally Testable Code with Constant Soundness》 | 提出两种构造：① **check product** 产生 **常数声学性 + 常数率 + 随局部性的距离**；② **量子码 ⊗ 经典重复码的超图积**，在特例下保留声学性；为实现 **NLTS 定理** 提供了更高声学性与距离的可能路径。 |
| **5. 跨境数据流的可信审计** | FIAT、零知识证明、智能合约、信息泄漏度量 | 6 《FIAT: Fine‑grained Information Audit for Trustless Transborder Data Flow》 | 将 **机器学习模型** 用作信息泄漏度量工具，结合 **零知识证明** 与 **区块链智能合约** 实现 **无信任、隐私保护** 的跨境数据审计；实验显示即使是不显式包含的敏感特征也能被简易模型高准确率预测，从而证明审计必要性；系统经性能基准验证具 **可扩展性**。 |
| **6. 编码增强的协同干扰抑制** | 交叉编码干扰（EJ）、矩阵 simultaneous diagonalization、强保密性 | 7 《Coding‑Enhanced Cooperative Jamming for Secret Communication: The MIMO Case》 | 在经典 **高斯噪声 (GN) 干扰** 基础上，引入 **编码干扰 (EJ)**：协作干扰者发送可被合法接收者（Bob）解码并消除的码字，而窃听者（Eve）仍受干扰；在 SIMO 与 MIMO 场景下分别给出 **功率控制** 的闭式最优解（SIMO）与 **矩阵 simultaneous diagonalization** 的低复杂度求解方案；仿真表明该混合 GN/EJ 策略显著提升 **保密速率** 与计算效率。 |

---

## Ⅲ 新颖方法细节剖析

| 方法 | 创新点 | 适用场景 | 关键技术实现 |
|------|--------|----------|--------------|
| **Zero‑Forcing + 统计 CSI**（论文 [1]） | 仅利用统计 CSI，避免频繁估计；结合虚拟 MIMO 与 NOMA，实现多流上行/下行的高光谱效率。 | 大规模 IoT 下行；聚类内部协同。 | Kronecker 相关模型、KKT 条件的闭式功率‑速率交替迭代。 |
| **分段积分域划分技巧**（论文 [2]） | 为 HARQ‑CC / HARQ‑IR 的 outage 边界提供紧致上下界，克服多层积分难点。 | Downlink NOMA + HARQ 系统的分集分析。 | 通过分段积分将多变量概率转化为可求解的单变量表达。 |
| **随机 vs 距离分组的闭式 outage**（论文 [3]） | 在采用 PPP 描述小区 BS 位置的场景下，分别给出两种用户分组策略的精确 outage；揭示 **BS 强度对干扰受限 regime 影响微弱**。 | 小区网络 (SCNs) 中的 MIMO‑NOMA 部署。 | Kronecker 误差模型、随机几何分析、功率‑速率 joint 优化（交替迭代）。 |
| **多 RIS + HARQ 的相位最优设计算法**（论文 [8]） | 将 RIS 相位仅依赖 LoS 分量，求得 **闭式相位对齐** 方案，使反射链路方向与直射 LoS 完全一致，达成 **full diversity**。 | 多 RIS 环境下的可靠传输（例如室内/工业 IoT）。 | Rician 渠道模型、对称相位约束的最优化（解析解）。 |
| **矩阵 Simultaneous Diagonalization (SD)**（论文 [7]） | 在 MIMO 机密通信中，将 **编码干扰** 的功率/预编码优化转化为 **矩阵对角化**，算力仅为 O(N³) 级别。 | MIMO Wiretap + Cooperative Jamming 场景。 | 通过相同特征向量基底实现干扰子空间分离，兼顾 GN 与 EJ 两种模式。 |
| **交替优化 (AO) + Majorization‑Minimization (MM) + Riemannian Gradient Ascent (RGA)**（论文 [5]） | 针对 **硬件失配 + RIS 相位噪声 + 不完整 CSI** 的非凸总 MSE 最小化，提出三层分解：① AO 将变量划分；② MM 处理每子问题的二次形式；③ RGA 解决单位模相位约束的离散化。 | 实际 RIS‑aided MIMO 系统的波束设计。 | 证明每步收敛到局部最优，且在 LOS 条件下可验证全局最优性。 |
| **Zero‑Knowledge Proof + Smart Contract**（论文 [6]） | 将信息泄漏量化转化为 **可验证的零知识证明**，通过区块链智能合约实现 **trustless** 审计，不泄露任何原始数据。 | 跨境数据流合规审计（GDPR、数据主权等）。 | 学习模型估计泄漏量 → ZKP 生成 → 合约自动判定与记录。 |
| **Check Product & Hypergraph Product**（论文 [4]） | **Check product** 保持局部检查子空间结构，生成 **常数声学性 + 常数率** 的 QLTC；**超图积** 在特殊情况下保持声学性，得到 **可伸缩率 & 距离**。 | 量子错误校正、NLTS 定理的构造材料。 | 通过矩阵乘积与张量积的代数操作保持局部检测性质。 |
| **条件 Mellin 变换 + 负多项式权重**（论文 [12]） | 把 **相关 Rayleigh** 的 HARQ‑IR outage 表示为 **独立 Nakagami** 子系统的混合，使解析与数值均可高效实现。 | 任何需要考虑时/频相关性的 HARQ‑IR 系统。 | 采用 Mellin 变换对乘积分布进行分解，得负多项式分布作为混合权重。 |

---

## Ⅳ 值得关注的趋势与潜在影响

1. **多技术合成成为可靠性提升的主流**  
   - NOMA 与 MIMO、HARQ 与 RIS、MIMO 与协同编码干扰的组合，使系统能够在 **频谱、空间、时间三维度** 同时获得分集或增益。  
   - 这些组合均伴随 **闭式 outage 与 goodput 分析**，意味着理论与实现的距离正在快速缩短。

2. **从理想模型到“硬件‑信道‑算法”共同优化**  
   -
