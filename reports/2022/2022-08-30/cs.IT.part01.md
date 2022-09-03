# 2022-08-30 · cs.IT · Part 1/1

> 论文数：16 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑08‑30 cs.IT 每日研究动态报告**  
（共 16 篇论文，已全部阅读并基于摘要进行梳理）

---

## Ⅰ 热点方向概览

| 编号 | 研究主题 | 关联论文 |
|------|----------|----------|
| **A. 可重构智能表面（RIS）与全空间信号操控** | ① 将 RIS 同时用于透射与反射的 **STAR‑RIS**；② RIS 辅助的多用户 MIMO‑OFDM 系统 | [1]、[9] |
| **B. 无线供能 / 同时信息与能量传输（SWIPT）** | ① 无线供能的移动边缘计算（MEC）；② 向量扰动（VP）在 MU‑MISO SWIPT 中的应用 | [1]、[6] |
| **C. 实际硬件原型与系统校准** | 基于商用远程射频单元（COTS RRU）的 **Cell‑free Massive MIMO** 实验平台 | [3] |
| **D. 信息论与保密通信** | ① **Covert Communications** 中的概率星座成形；② 频选择性衰落下的最优源‑目的对选择的保密速率 | [2]、[12] |
| **E. 资源调度与时效性（AoI）** | 在受限更新次数的 IoT 场景下，探讨反馈的价值 | [5] |
| **F. 组检测（Group Testing）与约束编码** | 研究带有运行长度约束的超级叠加码及其构造 | [4] |
| **G. 分子纳米网络与宏观干扰建模** | 基于泊松簇过程的分子通信系统建模与性能分析 | [7] |
| **H. 多跳分布式假设检测** | 多决策中心下的错误指数区域及其率共享策略 | [8] |
| **I. 可见光通信‑定位一体化（VLPC）** | 通过定位信息推导 CSI，优化功率分配 | [10] |
| **J. 码理论（循环码、PIR 码、非线性码）** | ① 循环码指数下界与 BCH 码指数公式；② 最优 p 进制循环码；③ 非线性 3‑PIR 码与最小长度；④ 通过代数函数域构造的非线性码 | [11]、[13]、[15]、[16] |
| **K. 信息论视角下的“涌现”概念** | 探讨信息‑理论涌现模型的瞬时不稳定性（flickering emergence） | [14] |

---

## Ⅱ 代表性工作详细解读

### 1. RIS 与全空间覆盖技术  
| 论文 | 核心贡献 | 方法亮点 | 实验/仿真 |
|------|----------|----------|-----------|
| **[1] Joint Resource Allocation and Configuration Design for STAR‑RIS‑Enhanced Wireless‑Powered MEC** | 将 **STAR‑RIS**（同时透射+反射）引入无线供能 MEC，首次在全空间（半球 + 另一半）覆盖下优化计算速率。 | - 给出三种工作协议：**Energy Splitting (ES)**、**Mode Switching (MS)**、**Time Splitting (TS)**。<br>- 采用 **Penalty Method + Successive Convex Approximation (SCA) + Linear Search** 迭代求解非凸资源分配问题。<br>- 统一处理能量传输时长、发射功率、CPU 频率、RIS 相位配置四类变量。 | 仿真表明 STAR‑RIS 超越传统仅反射或仅透射 RIS；在三种协议中 **TS** 能实现最高总体计算率。 |
| **[9] RIS‑Aided Multiuser MIMO‑OFDM with Linear Precoding and Iterative Detection** | 在上行多用户 MIMO‑OFDM 中，利用 RIS 被动波束成形降低发射功率，且配合 **低复杂度迭代检测**。 | - 将信息论的容量约束转化为 **目标比特错误率 (BER)** 与 **最大迭代次数** 的约束，显著降低约束数目。<br>- 提出 **Groupwise SIC**（分组串行干扰消除）策略，配合 **交替优化**：<br> *precoding* 用 **Fractional Programming** 变凸；<br> *RIS 相位* 用 **Successive Convex Approximation** 处理单位模约束。 | 通过数值实验验证，所提方案在功率、计算复杂度上均优于传统全局 SIC 与直接信息论优化。 |

**共性**：两篇均围绕 **RIS 的被动波束成形** 与 **端到端资源优化**（功率/频谱/计算），不同之处在于 **[1]** 着眼于 **全空间能量供给 + MEC 计算**，并引入 **STAR‑RIS** 的新协议；**[9]** 则关注 **上行传输的用户功率最小化**，并结合 **迭代检测** 与 **分组 SIC** 降低实现难度。

### 2. 同时信息与能量传输（SWIPT）  
| 论文 | 核心贡献 | 方法 |
|------|----------|------|
| **[6] Vector Perturbation Channel Inversion for SWIPT MU‑MISO Systems** | 将 **Vector Perturbation (VP)** 预编码用于 **MU‑MISO** 下的 **信息+能量** 同时传输，首次展示 VP 能提升 **收能功率**。 | - 在传统 VP 基础上设计 **VP‑EH**：通过 **整数最小二乘** 寻找最接近的格点，目标是 **Rayleigh 商** 最大化能量。<br>- 提出 **VP 与 VP‑EH 线性组合**，实现信息率与能量收集之间的可调权衡。 | 理论推导与 Monte‑Carlo 仿真均表明 VP 能在保持信息容量的同时显著提升接收端的能量收集。 |

### 3. 硬件原型与系统校准  
| 论文 | 核心贡献 | 方法与实验 |
|------|----------|------------|
| **[3] Experimental Performance Evaluation of Cell‑free Massive MIMO Systems Using COTS RRU with OTA Reciprocity Calibration and Phase Synchronization** | 首个 **商用（COTS）RRU** 对 **Cell‑free Massive MIMO** 进行端到端实验，重点解决 **上行/下行链路的硬件不匹配**。 | - 设计 **频域参考信号**，可在 5G NR 框架内透明发送，兼容 COTS RRU 与 UE。<br>- 提出 **基因算法** 进行 **RRU 交叉分组**，以及 **均值 Argos** 校准算法。<br>- 实验展示校准误差统计特性、延迟对不同协作传输方案的影响。 | 实验结果验证 OTA 互惠校准显著降低 CSI 失真，使得 **Cell‑free** 的协同波束形成效果接近理论上限。 |

### 4. 信息论保密与隐蔽通信  
| 论文 | 核心贡献 | 方法 |
|------|----------|------|
| **[2] Optimal Probabilistic Constellation Shaping for Covert Communications** | 首次对 **离散星座**（QAM、PSK 等）在 **隐蔽通信** 中进行 **概率星座成形** 优化，突破等概率调制的限制。 | - 推导离散星座的 **隐蔽速率** 表达式。<br>- 将 **星座分布 + 功率分配** 的联合优化视为非凸问题，使用 **近似梯度下降** 求解。<br>- 为降低复杂度，构造 **Frank‑Wolfe** 方法求解 **下界** 最大化问题。 | 数值对比显示，在同等功率约束下，最优概率星座可提升隐蔽速率数倍，优于现有均匀星座方案。 |
| **[12] Ergodic Secrecy Rate of Optimal Source‑Destination Pair Selection in Frequency‑Selective Fading** | 给出 **单载波循环前缀** 调制下，**最优源‑目的对选择** 的 **Ergodic Secrecy Rate (ESR)** 解析式，涵盖任意多径数。 | - 采用 **闭式公式** 计算 ESR，随后进行 **高 SNR** 与 **渐近** 分析。<br>- 对比 **子最优** 选择方案，证明最优方案在频选择衰落下的优势。 | 结果可直接推广至其他 **多路径、Nakagami‑m** 渐进模型，提供选取发射节点的实用准则。 |

### 5. 资源调度与 Age of Information（AoI）  
| 论文 | 核心贡献 | 关键发现 |
|------|----------|----------|
| **[5] The Role of Feedback in AoI Optimization Under Limited Transmission Opportunities** | 在 **有限更新次数**（典型 IoT）情形下，系统性分析 **反馈**（接收端 ACK/NACK）对 **AoI** 最优调度的影响。 | - 建立 **有限时域** 的动态规划模型，考虑 **反馈成本** 与 **信道可靠性** 两个维度。<br>- 给出 **阈值区域**：当反馈成本低且信道可靠性高时，使用反馈有利；否则放弃反馈以保留更新机会。 | 该结论为设计 **能耗受限** 的 IoT 设备提供了明确的 **是否启用反馈** 的决策依据。 |

### 6. 受约束的组检测与编码  
| 论文 | 核心贡献 | 方法 |
|------|----------|------|
| **[4] Achievable Rates and Algorithms for Group Testing with Runlength Constraints** | 对 **(k,n,d)**‑超叠加码的 **长度下界** 进行细化，提出更紧的系数估计，并给出 **随机 Las Vegas** 构造算法。 | - 采用 **Lovász Local Lemma** 改进构造，得到更小的常数因子。<br>- 推导 **O(n^k)** 的两阶段随机算法，用于实际码表生成。 | 结果直接提升 **非自适应组检测** 在 **运行长度约束**（如生物实验中防止连续阳性）下的效率。 |

### 7. 分子纳米网络  
| 论文 | 核心贡献 | 方法 |
|------|----------|------|
| **[7] Fundamentals of Clustered Molecular Nanonetworks** | 首次将 **泊松簇过程** 用作 **分子通信** 中的空间模型，系统性分析 **簇间/簇内干扰** 与误码。 | - 推导 **三维距离分布**（包括 Thomas 簇过程特例）。<br>- 给出干扰的 **期望值** 与 **Laplace 变换**，用于误码率分析。<br>- 采用 **简易检测器**（计数型）并提供 **上界/近似** 误码公式。 | 参数化实验显示，簇大小、簇半径等对误码有显著影响，为未来 **生物传感网络** 设计提供理论依据。 |

### 8. 多跳分布式假设检测  
| 论文 | 核心贡献 | 方法 |
|------|----------|------|
| **[8] Multi‑Hop Network with Multiple Decision Centers under Expected‑Rate Constraints** | 在 **多跳、多个决策中心** 的分布式假设检测框架下，给出 **type‑II 错误指数** 的 **可达区域**（exponents region），并证明相较于 **最大率** 约束有提升。 | - 引入 **expected‑rate**（平均率）约束，导致指数区域更大。<br>- 当所有 DC 的 **type‑I 错误阈值相同** 时，指数区域为 **矩形**（可独立优化）。<br>- 对 **不同阈值** 的情形，提出 **多路复用 + 率共享** 策略；使用 **并行 change‑of‑measure** 与 **asymptotic Markov chain** 完成逆向证明。 | 为 **传感网**、**物联网** 中的 **多层决策** 场景提供了新的 **信息理论极限**。 |

### 9. 可见光定位‑通信一体化  
| 论文 | 核心贡献 | 方法 |
|------|----------|------|
| **[10] Optimal Power Allocation for Integrated Visible Light Positioning and Communication System with a Single LED‑Lamp** | 在单灯 **VLPC** 系统中，利用 **位置决定的通道模型** 替代传统的导频估计，实现 **CSI** 的隐式获取。 | - 推导 **CRLB**（定位误差下界）和 **基于 OOK 调制的速率下界**。<br>- 在 **CVaR** 最坏分布与 **块坐标下降 (BCD)** 框架下，联合优化 **功率分配** 以最小化定位误差并满足 **速率失效概率** 约束。 | 数值结果表明，适当的功率倾斜能显著降低定位误差，同时保持可靠的通信吞吐。 |

### 10. 循环码与非线性码创新  
| 论文 | 关键成果 | 适用场景 |
|------|----------|----------|
| **[11] On the exponent of cyclic codes** | 给出 **算法** 用于下界估计任意有限域上 **循环码** 的 **指数**，并提供 **BCH 码指数公式**。 | 为循环码的 **结构分析** 与 **码族选择** 提供理论工具。 |
| **[13] Several classes of optimal p‑ary cyclic codes with minimal distance four** | 构造四类 **p‑ary**（p≥5）循环码，参数为 **[pⁿ−1, pⁿ−2n−2, 4]**，并给出 **quinary**（p=5）两类特例。 | 适用于 **存储系统** 与 **低误码容错** 的场景。 |
| **[15] Optimal possibly nonlinear 3‑PIR codes of small size** | ① 给出 **PIR 码** 的 **最小距离界** 推广；② 基于 **packing design** 构造 **5‑PIR** 线性码；③ 证明 **binary 3‑PIR** 最短长度为 **11**（必非线性），并提出未解的存在性问题。 | 对 **私有信息检索**（Private Information Retrieval）在 **小规模** 系统中的实现有直接指导。 |
| **[16] A new construction of nonlinear codes via algebraic function fields** | 通过 **代数函数域** 在 **(q+1)‑ary**（q 为素数幂）上显式构造 **非线性码**，允许在 **极点** 处评估有理函数，得到比传统 **AG 码** 更优的参数。 | 为 **大字母表**（q+1）**非线性信道**（如量子、光通信）提供新编码方案。 |

### 11. 信息论视角的“涌现”概念  
| 论文 | 主要论点 | 启示 |
|------|----------|------|
| **[14] Flickering emergences: The question of locality in information‑theoretic approaches to
