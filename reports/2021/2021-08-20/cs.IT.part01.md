# 2021-08-20 · cs.IT · Part 1/1

> 论文数：9 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑08‑20 cs.IT 研究动态报告**  
（共 9 篇论文，涵盖信息论‑编码、无线通信、隐私计算、机器学习在生物信息学中的跨界应用等热点）

---

## 一、当天热点方向概览  

| 方向 | 代表性论文 | 关键技术关键词 | 研究意义 |
|------|------------|----------------|----------|
| **信息论‑编码理论新突破** | (1) Interference Channels with Gradual Data Arrival；(2) Complete Traceability Multimedia Fingerprinting Codes；(4) New Binary Self‑Dual Codes；(5) Additive Polycyclic Codes over 𝔽₄；(9) Generalization of the ASR Search to 2‑Generator QT Codes | 互干扰信道、渐入数据、指纹码、完全可追踪、二元自对偶码、λ‑循环矩阵、加性多项循环码、QT 码、ASR 搜索 | 新的构造与上界理论不断推动码长、码率、距离等参数的极限；同时在内容防伪、量子纠错等实际场景中提供更强的安全与容错保障。 |
| **无线通信‑RIS 与 CSI 估计** | (8) Distributed RIS‑Assisted Wireless Communication | Reconfigurable Intelligent Surfaces、I‑CSI、S‑CSI、低开销直接估计（DE）协议、吞吐率、能耗 | RIS 作为“软天线”正从理论走向实际部署；本文通过统计 CSI 设计相位，实现在获取完整 CSI 代价巨大的情况下仍保持高净吞吐。 |
| **隐私计算‑多服务器 PIR/PLC** | (7) Multi‑Server Private Linear Computation | 私有线性计算、Joint/Individual 隐私、容量 (capacity) 解析、侧信息、Sun–Jafar 方案 | 将 PIR 思想延伸至线性组合计算，给出明确的下载率上限，为云计算、分布式机器学习中的数据隐私提供理论指导。 |
| **控制‑采样与远程估计** | (6) Sampling & Remote Estimation of Gauss‑Markov Processes | Ornstein‑Uhlenbeck 过程、阈值采样策略、随机时延、均方误差 (MSE) 上界 | 在信息更新系统（如工业物联网）中，明确何时采样能最小化估计误差，尤其对不稳定过程提供了可操作的阈值规则。 |
| **机器学习‑深度展开在生物信息学的跨界** | (3) Deep Unfolding for NMF – Mutational Signature Analysis | 非负矩阵分解 (NMF)、深度展开 (deep unfolding)、监督/无监督框架、突变特征重构 | 将迭代算法映射为网络层，实现端到端可训练的 NMF，显著提升突变签名解析的准确性，为癌症基因组学提供新工具。 |

> **总体趋势**：在传统信息论/编码理论的严谨数学突破之外，**跨学科融合**（机器学习 ↔ 生物、无线 ↔ 系统层面）与**系统实现成本**（低开销 CSI、阈值采样）成为当天最显著的两大研究热点。

---

## 二、代表性工作深度解读  

### 1. 信息论‑干扰信道新模型  
**论文**：*On Interference Channels with Gradual Data Arrival*（[1]）  
**核心贡献**  
- **问题设定**：在传统的记忆无关（memoryless）干扰信道上，引入 **渐入数据**（信息比特按照独立、非同步的 Bernoulli 过程到达）。每个发送端在产生 **n** 位后停止，且发送节点**不知晓**彼此的时钟偏移（Tx‑Tx asynchrony）。  
- **性能度量**：定义 **ε‑可实现的 outage level**：在大 n 极限下，若 (i) 每个发送端的平均速率等于到达率 λ；(ii) 接收端的比特错误率不收敛到 0 的概率 ≤ ε，则 ε 为可实现的 outage。  
- **主要结果**：给出 **ε(λ) 的上界**（即可实现性证明），并提供一种 **块传输方案**：当发送端缓存中累积足够比特时，直接发送随机点到点码字。  
- **技术亮点**：兼顾 **把干扰视作噪声** 与 **先解码干扰** 两种接收策略，展示在不同干扰处理方式下的 outage 上界差异。

**为何重要**：该模型更贴合实际无线网络中 **突发数据流**（如传感器上报、车联网）与 **异步时钟** 的情形，为制定鲁棒的资源分配与调度策略提供信息论基准。

---

### 2. 多媒体指纹码的安全极限  
**论文**：*Complete Traceability Multimedia Fingerprinting Codes Resistant to Averaging Attack and Adversarial Noise with Optimal Rate*（[2]）  
**核心贡献**  
- 在 **averaging attack**（多用户平均合成）和 **常数幅度对抗噪声** 的双重威胁下，构造 **完全可追踪**（complete traceability）指纹码。  
- 继 2020 年 Egorova 等人提出的指数级码字数的构造后，**提升了码率的下界**，即在相同噪声容忍度下能得到更高的比特率。  

**为何重要**：在数字媒体防伪、版权追踪中，**平均攻击** 是最常见的篡改方式。提升码率意味着在固定的码长下可以容纳更多用户，显著增强系统的可扩展性与实用性。

---

### 3. 深度展开‑非负矩阵分解在突变签名分析中的创新  
**论文**：*deep unfolding for non‑negative matrix factorization with application to mutational signature analysis*（[3]）  
**核心贡献**  
- 将传统 **NMF 迭代算法**（如乘法更新、坐标下降）“展开”为 **深度网络层**，形成 **可训练的 unfolded 网络**。  
- 同时推出 **若干正则化变体**（监督/无监督），并在 **突变数据集**（真实癌症基因组突变计数）上验证，**重建突变签名及其曝光程度** 的准确度显著优于标准 NMF。  
- 通过端到端的 **梯度下降**，网络能够自动学习迭代步长、正则化系数等超参，克服手工调参的瓶颈。  

**为何重要**：突变签名是癌症致病机理研究的核心，传统 NMF 常陷入局部最优。深度展开提供 **可解释的网络结构**（每层对应一次迭代），兼具 **解释性** 与 **高效学习**，为生物信息学提供了新范式。

---

### 4. 自对偶二元码的边界拓展  
**论文**：*New binary self‑dual codes of lengths 56, 62, 78, 92 and 94 from a bordered construction*（[4]）  
**核心贡献**  
- 提出 **bordered construction**，核心是使用 **λ‑circulant 矩阵** 在特征为 2 的有限交换 Frobenius 环上构造自对偶码。  
- 给出 **自对偶性必要条件**，并结合 **building‑up** 与 **neighbour** 方法，成功生成多个**新**二元自对偶码，长度分别为 56、62、78、92、94，且其 **权重分布** 参数以前未在文献中出现。  

**为何重要**：自对偶码在 **误码率下界**、**密码学**（如构造安全的哈希函数）以及 **量子纠错** 中拥有特殊价值。新的构造为搜索更优码提供了新的工具箱。

---

### 5. 加性多项循环码与量子码的联系  
**论文**：*Additive Polycyclic Codes over 𝔽₄ Induced by Binary Vectors and Some Optimal Codes*（[5]）  
**核心贡献**  
- 研究 **右/左加性多项循环码**（additive polycyclic codes）在 𝔽₄ 上的结构，给出 **生成多项式** 与 **码字数** 的显式表达式。  
- 证明：若 $C$ 为由二进制向量 $a$ 诱导的右多项循环码，则其 **Hermitian 对偶** 仍是由同一 $a$ 诱导的 **sequential code**。  
- 给出 **实际构造实例**：一些加性右多项循环码的码字数 **超过** 同等参数的最佳线性码；并利用这些码衍生 **最优二元线性码、最优量子码**。  

**为何重要**：在量子纠错中，**加性码**（尤其是基于 𝔽₄ 的）是实现 **CSS 结构**的关键。该工作提供了 *从二进制向量直接设计* 量子码的新思路。

---

### 6. 采样策略的阈值最优解（含噪声与随机时延）  
**论文**：*Performance Bounds for Sampling and Remote Estimation of Gauss‑Markov Processes over a Noisy Channel with Random Delay*（[6]）  
**核心贡献**  
- 将 **Ornstein‑Uhlenbeck (OU) 过程**（稳定或不稳定）在 **噪声信道 + 随机时延** 环境下的 **远程估计** 问题抽象化。  
- 推导 **阈值采样策略** 为最优：当当前观测的 **估计误差** 超过预设阈值时采样；阈值随 **过程稳定性**（λ>0/λ≤0）以及 **噪声强度** 改变，三种情形（稳定 OU、非稳定 OU、Wiener）对应不同阈值公式。  
- 在 **采样前已知噪声** 的情形，给出 **均方误差 (MSE) 上界**，并通过数值仿真展示噪声导致的性能下降。  

**为何重要**：对于 **工业 IoT、遥感网络** 等需要实时状态监测的系统，此结果提供了 **低功耗、低时延** 的采样调度准则，兼顾了 **估计精度** 与 **通信资源** 的平衡。

---

### 7. 多服务器私有线性计算的容量解析  
**论文**：*Multi‑Server Private Linear Computation with Joint and Individual Privacy Guarantees*（[7]）  
**核心贡献**  
- 给出 **Joint Privacy**（所有 D 条消息身份整体保密）与 **Individual Privacy**（每条消息单独保密）的 **容量（download rate）上限**：  
  - Joint 隐私容量 = $\bigl(1+1/N+\dots+1/N^{K-D}\bigr)^{-1}$  
  - Individual 隐私容量 = $\bigl(1+1/N+\dots+1/N^{\lceil K/D\rceil-1}\bigr)^{-1}$（前提 $D|K$ 或 $K \bmod D|D$）  
- 证明基于 **两类多服务器 PIR 带侧信息的归约**，并提出 **基于单服务器 Private Linear Transformation** 与 **Sun–Jafar 多服务器私有计算方案** 的实现构造。  
- 进一步给出 **多线性组合（L>1）** 的上下界分析。  

**为何重要**：这是一条 **从信息检索（PIR）向通用计算（PLC）** 的理论延伸，对 **云端机器学习模型推理**、**分布式数据分析** 中的 **隐私需求** 提供了可量化的性能基准。

---

### 8. RIS‑辅助多用户 MISO 系统的 CSI 设计  
**论文**：*Distributed Reconfigurable Intelligent Surfaces Assisted Wireless Communication: Asymptotic Analysis under Imperfect CSI*（[8]）  
**核心贡献**  
- 研究 **分布式 RIS**（多块智能反射面）在 **MISO**（多天线基站 → 单天线用户）下的 **净吞吐率**，区分 **即时 CSI（I‑CSI）** 与 **统计 CSI（S‑CSI）** 两种获取方式。  
- 两种 **信道估计（CE）协议**：  
  1. **Full CE**：分别估计直达链路与每块 RIS 的单独信道（训练子阶段多）。  
  2. **Direct Estimation (DE)**：仅在单一子阶段估计端到端复合信道。  
- 通过 **随机矩阵理论** 推导 **SINR 与 ergodic sum‑rate 的确定性等价（deterministic equivalents）**，并在 **Rayleigh 与 Rician 衰落** 环境下给出闭式表达式。  
- 数值结果表明：**DE‑S‑CSI 方案**（低开销 DE + 统计 S‑CSI 设计 RIS）在实际系统中 **净吞吐率更高**，而采用完整 I‑CSI 进行 RIS 相位设计虽然可提升瞬时 SINR，却因 **培训开销** 降低了整体速率。  

**为何重要**：RIS 作为新型 **“软件化” 天线**，其部署成本与信道获取难题是当前瓶颈。该工作提供了 **低复杂度、低功耗** 的实现路径，指明在 **资源受限** 场景下的设计首选。

---

### 9. 2‑Generator quasi‑twisted 码的算法推广  
**论文**：*A Generalization of the ASR Search Algorithm to 2‑Generator Quasi‑Twisted Codes*（[9]）  
**核心贡献**  
- **ASR（Algebraic Search and Reduction）算法** 原本针对 **1‑generator QT 码**，本文将其 **推广至 2‑generator QT 码**，并结合 **等价检测（cyclic ↔ constacyclic）** 的最新方法，使搜索更高效。  
- 实验实现后发现 **103 条全新 2‑generator QT 码**（在 QT 码族中未出现），其中多数 **参数与最佳已知线性码等价**，且 **具备 LCD、dual‑containing** 等附加属性。  
- 进一步发现 **一条二进制 2‑generator QT 码** 在所有二元线性码中突破记录，其 **扩展码**（加一位）同样刷新纪录。  

**为何重要**：QT 码因其 **结构化、实现简单** 常用于 **存储系统、网络编码** 等实际场景。2‑generator 的探索显著拓宽了 **参数空间**，为寻找 **更高距离、更低复杂度** 的线性码提供了新方向。

---

## 二、共性与差异分析  

### 1. 编码理论系列的共性  
- **目标**：在固定资源（码长、符号集）下提升 **最小距离、码率或安全属性**。  
- **方法**：利用 **结构化矩阵**（λ‑circul
