# 2026-01-28 · cs.IT · Part 1/1

> 论文数：11 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑01‑28 cs.IT 当日研究动态报告  

**数据来源**：本报告基于 arXiv 当日 cs.IT 类别下 11 篇论文的标题与摘要，严格遵循原文信息，未做任何推断或增补。所有专有名词、模型、数据集、算法名称均保持英文原形。

---

## 一、热点方向概览  

1. **能效‑硬件实现 & 绿色无线通信**  
   - 多篇工作围绕 **能源消耗**、**硬件简化** 与 **系统级能效** 进行理论建模与算法设计。  
   - 关键技术包括 **multiplier‑less 设计**（SOPOT）、**动态天线/功率自适应**（POLITE、CSI‑RS）、**子阵激活**、以及 **全双工（FD）中继协同**。

2. **编码理论、可靠性与安全**  
   - 从 **线性码的 LCD 嵌入**、**卷积码的最优列距离** 到 **辅助发送端的深度学习码**、**OTFS 与多普勒别名**，呈现出 “**理论构造 + 实现‑实验**” 的完整链路。  
   - 重点在 **短块长、低复杂度、信息泄漏抑制** 三大需求的同步满足。

3. **量子信息与即时可信估计**  
   - 引入 **anytime‑valid confidence sequences** 为 **量子态层析（QST）** 提供随测量进度实时的置信集合，解决传统 QST 只能在后期才给出误差界的问题。

4. **无线传播模型与智能表面**  
   - 通过 **随机空间抽样** 的统计分析，发现 **反射导致的功率峰值** 与 **Lerch transcendent** 形式的闭式解，对 **Intelligent Surface** 设计具有直接指导意义。

5. **机械智能（Mechanical Intelligence）**  
   - 将 **弹性体视作信息编码器**，用信息论量化 **负载→传感器** 的信息传递，首次提出可调节信息传播的几何/材料设计思路。

---

## 二、细分方向及代表性工作  

### 1. 能效‑硬件实现 & 绿色无线通信  

| 论文 | 研究问题 | 创新方法 | 实验/评估 |
|------|----------|----------|-----------|
| **[1]** *Efficient Polyphase Network Implementation Using Successive Vector Approximation* | 在 **FBMC**（Filter Bank MultiCarrier）系统中实现 **乘法器‑无（multiplierless）** 的 **Polyphase Network**，降低功耗。 | 采用 **匹配追踪（Matching Pursuits, MP）** 的贪婪算法，将浮点系数直接逼近为 **Signed Powers‑of‑Two (SOPOT)** 之和，实现硬件乘法器的完全消除。 | 与现有最先进的乘法器‑无设计对比，**计算复杂度相当**，但 **性能更佳**（误码率、频谱效率）。 |
| **[2]** *Energy Efficient Downlink mMIMO Using Dynamic Antenna and Power Adaptation* | 6G 场景下 **网络能耗（NES）** 与 **用户感知吞吐（UPT）** 的平衡。 | 结合 **CSI‑RS** 框架实现 **天线自适应**；引入 **POLITE**（Transmit Power‑Aware Link Adaptation）实现 **功率自适应**。两者联合形成 **动态用户调度 + 资源分配** 策略。 | 通过数值模拟，在 **低/轻负载** 条件下显著降低 **小区间干扰**，提升 **NES**；同时保持 **UPT** 基准不变。 |
| **[7]** *Repeater‑Assisted Massive MIMO Full‑Duplex Communications* | 在 **全双工（FD）** 大规模 MIMO 基站中加入 **单天线中继**，提升 **上行/下行** 频谱效率（SE）。 | 将每个中继的 **权值** 设为优化变量，使用 **Successive Convex Approximation (SCA)** 处理非凸的 **加权最小 SE 求和** 目标。 | 与 **无中继** 与 **半双工** 基准比较，FD + 中继方案实现 **上行/下行 SE 提升 4× / 2.5×**。 |
| **[10]** *Power consumption Reduction in ELAA‑Assisted ISAC Systems* | **ELAA**（Extremely Large Antenna Array）在 **集成感知与通信（ISAC）** 中的 **功耗瓶颈**。 | 提出 **子阵激活**（sub‑array activation）框架：在满足感知与通信 **QoS** 的前提下，以 **SCA** 求解子阵组合的 **最小功耗** 问题。 | 仿真显示在相同 QoS 下功耗可显著下降（具体数值未给出），且 **感知精度** 与 **通信速率** 基本保持。 |

**共性**：四篇论文均把 **系统层面的能耗** 视作约束或目标，采用 **凸/近凸优化**（SCA、贪婪算法）实现 **硬件或资源的最小化激活**。  
**差异**：  
- **[1]** 聚焦 **数字信号处理硬件**（乘法器消除），属于 **底层电路** 优化；  
- **[2]**、**[7]**、**[10]** 则在 **宏观资源调度**（天线、功率、子阵）层面操作，覆盖 **系统‑级** 到 **网络‑级** 不同尺度。  
- **[7]** 特别加入 **全双工与中继协同**，突显 **信号放大+自干扰抑制** 的组合效益。  

### 2. 编码理论、可靠性与安全  

| 论文 | 目标/场景 | 关键技术 | 主要贡献 |
|------|------------|----------|----------|
| **[3]** *Shortest LCD embeddings of binary, ternary and quaternary linear codes* | 将任意线性码嵌入 **LCD（Linear Complementary Dual）** 码，实现 **最短列扩展**。 | 通过 **生成矩阵列数** 的数学分析，给出 **最小添加列数** 与 **最短 LCD 嵌入的全部形式**。 | 发现并构造若干 **新 LCD 码**：如 **[23,4,14]**、**[23,5,12]**（三元）以及 **[21,10,8]**（四元），其 **最小距离** 超过已知记录 1。 |
| **[4]** *Helper‑Assisted Coding for Gaussian Wiretap Channels: Deep Learning Meets PhySec* | **Gaussian Wiretap** 场景下，当 **窃听者噪声更低** 时实现 **正保密速率**。 | 结合 **深度自编码器（auto‑encoder）**（基于 **Successive Interference Cancellation**）与 **通用哈希函数**（Universal Hash），形成 **可靠层 + 安全层** 的两层结构。另提 **独立解码器** 架构以 **加速训练**。 | 在 **短块长** 条件下实现 **信息泄漏显著下降**；同样适用于 **多接入 Wiretap** 场景。 |
| **[8]** *Construction and Decoding of Convolutional Codes with optimal Column Distances* | 在 **有限域** 上构造 **列距离最优** 的卷积码，降低 **Viterbi 解码** 的复杂度。 | 利用 **第一阶 Reed‑Muller 块码** 的结构，得到 **Optimal Column Distance (OCD)** 卷积码的唯一构造，并针对其特点提出 **简化 Viterbi** 方案。 | 证明所构造的卷积码在所给参数下 **唯一** 达到最优列距离；提供 **低复杂度解码**，适合资源受限终端。 |
| **[9]** *Low‑Complexity Pilot‑Aided Doppler Ambiguity Estimation for OTFS Parametric Channel Estimation* | **OTFS** 在 **LEO 卫星 NTN** 高速移动环境中出现 **多普勒别名**（Doppler ambiguity）。 | 通过 **相位差** 计算识别 **整数别名**（第一阶段），随后 **细化 MLE** 完成 **信道恢复**；评估两种 **pilot 布局**（EP‑GZ、DSP） 的 **干扰抑制 vs 光谱效率** 权衡。 | 仿真显示在保持 **标准 MLE 计算量** 的前提下，误码率（BER）与归一化均方误差（NMSE）几乎和 **穷举搜索** 基准持平，成功破解误差 floor。 |

**共性**：四篇论文在 **编码/解码** 的 **可靠性、效率、短块** 三个维度展开创新，且均提供 **具体构造或实现**（数学构造、深度学习、优化算法），并在 **仿真** 环节给出 **性能提升**。  
**差异**：  
- **[3]、[8]** 属于 **纯理论/代数构造**（线性码、卷积码），重点在 **最小距离 / 列距离** 的优化。  
- **[4]、[9]** 则是 **面向实际通信系统**（保密通信、OTFS），强调 **实现可行性**（深度学习、低复杂度 pilot 设计）。  
- **[4]** 结合 **物理层安全（PhySec）** 与 **深度学习**，开创 **显式、短块、可训练代码**；**[9]** 则针对 **高移动性** 的 **多普勒别名** 问题提供 **两阶段检测+估计** 流程。

### 3. 量子信息与即时可信估计  

| 论文 | 研究目标 | 方法概览 | 结果要点 |
|------|----------|----------|----------|
| **[6]** *Anytime‑Valid Quantum State Tomography via Confidence Sequences* | 在 **测量序列进行中**，实时给出 **量子态估计** 的 **置信集合**，保证预设的覆盖概率。 | 将 **anytime‑valid confidence sequences**（统计学最新成果）嵌入现有 **QST** 方法；每获取新测量数据，即更新 **点估计** 与对应的 **置信集合**。 | 数值实验验证了 **理论覆盖概率**（如 95%）在整个测量过程中的保持，证明了方法的 **即时有效性**。 |

### 4. 无线传播模型与智能表面  

| 论文 | 关键发现 | 技术手段 | 应用启示 |
|------|----------|----------|----------|
| **[5]** *Reflected wireless signals under random spatial sampling* | 当 **发射机随机分布** 且 **信号强度随距离呈振荡/非单调** 时，功率直方图出现 **无界峰值**（概率密度的奇点），这些峰对应 **传播模型的转折点**。 | 通过 **简洁的数学推导** 阐明奇点产生机制；以 **两平行被动墙** 为例，导出 **Lerch transcendent** 的闭式接收功率表达式（当发射机位于墙间中心时）。 | 对 **智能表面（Intelligent Surface）**、**室内反射** 估计、**衰落建模** 等场景提供 **新型统计特性**，提醒在功率估计与资源规划时需考虑 **反射导致的异常峰值**。 |

### 5. 机械智能与信息传播  

| 论文 | 研究问题 | 方法 | 关键结论 |
|------|----------|------|----------|
| **[11]** *Information Propagation and Encoding in Solids: A Quantitative Approach Towards Mechanical Intelligence* | 机械结构能否像电子系统一样 **编码、传递信息**？ | 将 **弹性体** 当作 **信息编码器**，使用 **信息论工具**（互信息、信道容量等）衡量 **负载→传感器** 的信息传递；关联 **Saint‑Venant 效应** 与 **主应力线**。 | 证明 **几何/材料设计** 可以 **调节信息传输**（增强或阻断），为 **机械智能**（Mechanical Intelligence）提供 **可量化的设计指标** 与 **基准任务**。 |

---

## 三、新颖方法与技术细节  

1. **SOPOT + Matching Pursuits（[1]）**  
   - 将每个滤波系数从浮点表示映射为 **±2ⁿ**（二进制取幂）之和，消除乘法器。  
   - 通过 **贪婪 MP** 逐步逼近，保证 **误差** 在可接受范围内且 **硬件门数** 与 **乘法数量** 显著下降。

2. **动态天线/功率 + POLITE（[2]）**  
   - **天线适配**：基于 **CSI‑RS**（Multiple Channel State Information Resource Signal）实时获取用户的信道信息，决定激活的天线子集。  
   - **功率适配**：**POLITE**（Power‑Aware Link Adaptation）根据即刻流量需求与信道质量调节发射功率，兼顾 **NES** 与 **UPT**。

3. **SCA 在多目标非凸优化中的应用**  
   - **[7]** 对每个中继的增益向量进行 **Successive Convex Approximation**，将原始非凸的 **加权最小 SE** 目标转化为可迭代求解的凸子问题。  
   - **[10]** 类似地，将 **子阵激活组合** 的功耗最小化问题通过 SCA 求解，实现 **全局收敛**（局部最优）并满足双功能 QoS。

4. **深度自编码器 + SIC + Universal Hash（[4]）**  
   - **可靠层**：使用 **Successive Interference Cancellation (SIC)** 的自编码器，在接收端按顺序解码两发射机的消息。  
   - **安全层**：在可靠层输出上应用 **通用哈希函数**，提供信息论意义上的 **密钥压缩**，降低信息泄漏。  
   - 另行提出的 **独立解码器** 结构，摆脱训练时的 **串行干扰消除**，显著加速网络收敛。

5. **OTFS 多普勒别名两阶段检测（[9]）**  
   - **阶段一**：利用 **相邻导频相位差** 直接求得整数多普勒别名（相位漂移对应别名大小）。  
   - **阶段二**：在已消除别名的前提下进行 **细化 Maximum Likelihood Estimation**，恢复完整的时频‑延迟‑多普勒信道参数
