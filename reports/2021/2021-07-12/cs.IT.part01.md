# 2021-07-12 · cs.IT · Part 1/1

> 论文数：8 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑07‑12 cs.IT 研究动态报告  

## 一、整体概览  

当日收录的 8 篇论文聚焦在 **信息论与编码、无线通信的前沿技术、以及利用代数/几何工具进行信号恢复** 四大热点方向。  

| 方向 | 代表论文 | 关键技术/模型 |
|------|----------|--------------|
| **原始（primitive）rateless 编码与 m‑序列的 Hamming 权重分析** | [1] On the Hamming Weight Distribution of Subsequences of Pseudorandom Sequences；[8] Primitive Rateless Codes | m‑序列、原始多项式、截断二项分布、Gilbert‑Varshamov 界 |
| **可重构智能表面（RIS）在 6G/ MISO 系统中的理论与实现** | [4] Reconfigurable Intelligent Surfaces: Potentials, Applications, and Challenges for 6G Wireless Networks；[5] Reconfigurable Intelligent Surface‑Aided MISO Systems with Statistical CSI | RIS、统计 CSI、Rician / Rayleigh 衰落、MRC、LMMSE |
| **率分割多接入（RSMA）在认知无线电中的通信‑干扰协同** | [2] Rate‑Splitting Multiple Access for Communications and Jamming in Multi‑Antenna Multi‑Carrier Cognitive Radio Systems | RSMA、SIC、AO‑ADMM、CPU‑CSI、统计 CSI |
| **非阿贝尔群（dihedral）下的多参照对齐（MRA）** | [3] Dihedral multi‑reference alignment | Dihedral 群、二阶矩、Invariant Theory、EM / 同步 / Method‑of‑Moments |
| **分布式假设检验的率‑指数特征** | [6] Rate‑Exponent Region for a Class of Distributed Hypothesis Testing Against Conditional Independence Problems | Quantize‑Bin‑Test、de Bruijn 恒等式、Fisher 信息 |
| **Reed‑Solomon 码在插入‑删除错误下的极限性能** | [7] Reed Solomon Codes Against Adversarial Insertions and Deletions | RS 码、半‑Singleton 界、字段大小下界/上界 |

下面分别阐述每一方向的共性、代表性工作，并对每篇论文的核心贡献、技术细节、实验或数值验证进行详细解读，力求让非专业读者也能把握其科学价值。

---

## 二、热点方向详解  

### 1. 原始 (Primitive) Rateless 编码与 m‑序列的 Hamming 权重分析  
#### 1.1 研究动机与共性  
传统纠错码（如 BCH、LDPC）在码长固定的前提下设计，而 **rateless**（无固定码率）技术能够“随需而变”，在物联网、卫星广播等场景极具吸引力。两篇论文均围绕 **最大长度序列（m‑sequence）** 和**原始多项式（primitive polynomial）** 的代数结构展开，探索如何从 **有限域 GF(2)** 中生成具备良好距离特性的无界码字序列。

#### 1.2 代表性工作  

| 论文 | 关键贡献 | 方法亮点 | 实验/数值 |
|------|----------|----------|-----------|
| **[1]** “On the Hamming Weight Distribution of Subsequences of Pseudorandom Sequences” | ① 给出所有维度为 \(k\) 的 m‑序列子序列的 **平均 Hamming 权重分布**。② 推导 **平均对偶码** 的权重分布并利用 **MacWilliams 恒等式** 计算子序列的分布。③ 给出子序列最小 Hamming 权重的下界，并证明 **存在原始多项式** 能够达到该下界。④ 通过仿真表明，恰当选取原始多项式后，子序列可用作 **rateless 码**，其误码性能接近 **正态近似基准**。 | - 使用 **MacWilliams 恒等式** 把对偶码的统计信息映射到原码子序列。<br>- 通过 **概率论**（平均分布）而非最坏情况分析，得到更紧的下界。 | - 仿真比较不同原始多项式下的子序列码字误码率（BER），展示与理论下界的吻合。 |
| **[8]** “Primitive Rateless Codes” | ① 提出 **PR (Primitive Rateless) 码**：由消息长度和 **GF(2)** 上的原始多项式唯一确定，可无限生成编码符号。<br>② 证明 **截断任意长度的码字** 实际上是 m‑序列的子序列，继承其伪随机结构。<br>③ 解析 PR 码与其对偶码的 **Hamming 权重分布**，并证实在合适的原始多项式下，权重分布近似 **截断二项分布**。<br>④ 给出 **最小 Hamming 权重的下界**，并展示对任意码长都能构造满足该下界的 PR 码。<br>⑤ 给出 40 以内的原始多项式列表，展示其 **接近 Gilbert‑Varshamov 界** 的性能。<br>⑥ 仿真表明在不同 SNR 与码率下，PR 码的块错误率与对应的 BCH 码相当，但具 **率兼容（rate‑compatible）** 与 **真正的 rateless** 特性。 | - 将 **原始多项式** 与 **m‑序列子序列** 联系起来，形成一种 **结构化的无限长码**。<br>- 通过 **统计逼近**（截断二项）解释权重分布，可直接用于性能分析。<br>- 提供实际可查表（原始多项式）用于工程实现。 | - 与同码率 BCH 码的误码性能对比图，显示在中高 SNR 区间几乎持平。<br>- 通过改变截断长度验证 “随需生成” 的 rateless 特性。 |

#### 1.3 价值与趋势  
- **理论层面**：首次给出 **平均** 权重分布的闭式表达，为后续 **随机码** 性能分析提供工具。  
- **工程层面**：PR 码通过 **单一原始多项式** 即可在硬件上实现 **无限生成**，适合 **低功耗、低存储** 的终端。  
- **趋势**：预期会出现 **基于硬件 LFSR（线性反馈移位寄存器）** 的 PR 码芯片，实现真正的 **物理层 rateless** 传输。  

---

### 2. 可重构智能表面（RIS）在 6G 与 MISO 系统中的研究  
#### 2.1 研究动机与共性  
RIS 利用 **大量低成本被动反射单元** 对入射电磁波施加可控相位，实现 **智能化的无线环境**。两篇论文分别从 **宏观系统视角（6G）** 与 **微观信道估计/性能分析** 两个层面展开，重点围绕 **统计 CSI**、**Rician / Rayleigh 衰落**、以及 **硬件实现的复杂度**。  

#### 2.2 代表性工作  

| 论文 | 关键贡献 | 方法亮点 | 实验/数值 |
|------|----------|----------|-----------|
| **[4]** “Reconfigurable Intelligent Surfaces: Potentials, Applications, and Challenges for 6G Wireless Networks” | ① 系统性 **RIS 教程**，阐释 RIS 与 **NOMA、MIMO、THz、空天一体** 等新技术的耦合增益。<br>② 详细讨论 **RIS 重配置、部署规模、尺寸优化、信道估计** 四大实现难点。<br>③ 在 **不完整 CSI** 条件下，分析 RIS 与 **NOMA** 结合的性能上限。<br>④ 通过数值仿真展示 **信道估计误差** 对系统吞吐量的影响，并给出 **RIS 大小** 与 **反射单元数** 的设计准则。 | - 将 **物理层 RIS** 与 **MAC 层 NOMA** 的协同设计视为 **跨层优化**。<br>- 用 **Monte‑Carlo** 演示不同 **CSI 失真** 对系统容量的敏感性。 | - 通过图 3‑5（文中）展示在不同 CSI 误差下，RIS‑NOMA 的速率提升可达 **30‑50%**。 |
| **[5]** “Reconfigurable Intelligent Surface‑Aided MISO Systems with Statistical CSI: Channel Estimation, Analysis and Optimization” | ① 在 **统计 CSI** 条件下，提出 **低复杂度 LMMSE** 估计整体 RIS‑MISO 信道矩阵的方法。<br>② 采用 **MRC**（最大比合并）在基站侧实现低功耗接收。<br>③ 推导 **闭式 ergodic rate** 表达式，说明在 **Rician** RIS‑链路下，功率可随 **\(1/M\) 或 \(1/N^2\)** 线性降低而保持非零速率；而全 **Rayleigh** 情况下只能 **\(1/\sqrt{M}\) 或 \(1/N\)** 缩放。<br>④ 数值验证显示，在同等天线/反射单元数量下，Rician 环境的速率显著高于 Rayleigh。 | - 把 **统计 CSI** 与 **LMMSE** 估计相结合，避免实时获取每个子链路的精确相位信息。<br>- 用 **大系统极限**（\(M,N \to \infty\)）得到简洁的功率缩放律。 | - 通过图 6‑8（文中）展示 **\(M=64, N=256\)** 的系统在不同 Rician K‑factor 下的速率随发射功率的变化曲线。 |

#### 2.3 价值与趋势  
- **关键挑战**：**RIS 重配置与信道估计** 是实现 6G 大规模部署的瓶颈，尤其在 **高速移动** 与 **频谱稀缺** 场景。  
- **理论突破**：[5] 给出 **统计 CSI** 下的 **功率缩放律**，为系统功耗设计提供明确依据。  
- **未来方向**：结合 **机器学习** 进行 **相位快速自适应**（online phase optimization），以及探索 **光学/太赫兹 RIS** 在 **极端频段** 的适配性。  

---

### 3. 率分割多接入（RSMA）在认知无线电系统中的通信‑干扰协同  

| 论文 | 关键贡献 | 方法亮点 | 实验/数值 |
|------|----------|----------|-----------|
| **[2]** “Rate‑Splitting Multiple Access for Communications and Jamming in Multi‑Antenna Multi‑Carrier Cognitive Radio Systems” | ① 将 **RSMA** 引入 **认知无线电（CR）** 环境，实现对 **二级用户（SUs）** 的高吞吐率通信，同时对 **对抗用户（AUs）** 进行 **干扰（jamming）**。<br>② 在 **多载波（MC）** 波形和 **多天线** 发送端上，提出 **AO‑ADMM**（交替优化‑交替方向乘子）算法求解 **非凸预编码** 问题，使得 **互信息** 最大化并满足 **干扰/干扰阈值**。<br>③ 基于 **KKT 条件** 推导 **最优干扰与干扰功率阈值**，并给出实际可计算的阈值求解流程。<br>④ 仿真表明，在 **不完美 CSIT**（对 SUs、PUs）与 **统计 CSIT**（对 AUs）条件下，RSMA 的 **sum‑rate** 明显优于传统 **SDMA**。 | - 同时兼顾 **通信** 与 **电磁干扰**（jamming）两大目标，首次在 RSMA 框架中加入 **干扰功率约束**。<br>- **AO‑ADMM** 解决了 **多目标、非凸** 的预编码设计，展示算法收敛性与计算复杂度的平衡。 | - 在 4‑天线、8‑子载波仿真场景中，RSMA 相比 SDMA 提升 **约 12%** 的 sum‑rate，同时保持对 AUs 的 jamming 效果。<br>- 展示了对 **CSI 误差** 的鲁棒性曲线。 |

#### 价值与趋势  
- **军事/安全通信**：RSMA 能在同一频段兼顾 **可靠传输** 与 **对抗干扰**，适用于 **战场认知网络**。  
- **技术延伸**：未来可结合 **机器学习** 预测 AUs 的行为，进一步提升 **动态 jamming** 的效能。  

---

### 4. 非阿贝尔群（Dihedral）下的多参照对齐（MRA）  

| 论文 | 关键贡献 | 方法亮点 | 实验/数值 |
|------|----------|----------|-----------|
| **[3]** “Dihedral multi‑reference alignment” | ① 分析 **Dihedral 群**（平面旋转 + 翻转）作用下的 **MRA**，证明在 **噪声方差的平方** 量级下即可实现 **最优估计率**（即 **Cramér‑Rao** 上界的两倍）。<br>② 证明 **二阶矩**（观察的协方差）足以唯一确定 **generic signal 的轨道（orbit）**，前提是 **group 元素分布为 generic**（非均匀且满足一定遍历性）。<br>③ 采用 **不变式理论** 与 **代数几何** 给出 **唯一恢复条件** 的解析表达式，且推广到 **任意有限群**。<br>④ 实现三种数值框架：**Group Synchronization**（同步）、**Expectation‑Maximization (EM)**、**Method‑of‑Moments (MoM)**，并在仿真中比较收敛速度与稳健性。 | - 首次在 **非阿贝尔（non‑abelian）** 群且 **非均匀** 分布情形下给出 **唯一性** 与 **统计效率** 的理论保障。<br>- 将 **代数几何** 与 **统计矩** 结合，提供更一般化的 MRA 分析框架。 | - 在噪声方差 \(\sigma^2 = 0.1\) 的条件下，三种算法均能在 10k 次观测后恢复信号，EM 收敛最快但计算量大，MoM 稳健且实现简洁。 |

#### 价值与趋势  
- **结构化信号恢复**：在 **显微镜成像、天文成像** 等需要对称性消除的领域，Dihedral MRA 为 **姿态不确定** 的图像提供了理论依据。  
- **算法融合**：未来可能将 **深度学习** 的 **不变特征提取** 与 **MoM** 的统计效率相结合，提升大规模数据下的恢复速度。  

---

### 5. 分布式假设检验的率‑指数特征  

| 论文 | 关键贡献 | 方法亮点 | 实验/数值 |
|------|----------|----------|-----------|
| **[6]** “Rate‑Exponent Region for a Class of Distributed Hypothesis Testing Against Conditional Independence Problems” | ① 在 **K‑encoder** 结构下，给出 **离散记忆无关（DM）** 与 **向量高斯** 两类源模型的 **率‑指数（rate‑exponent）区域** 完全表征。<br>② 对 DM 情形提供 **对偶（converse）证明**，并展示 **Quantize‑Bin‑Test**（QBT）方案（Rahman & Wagner）可达到上界。<
