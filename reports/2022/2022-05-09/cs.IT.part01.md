# 2022-05-09 · cs.IT · Part 1/1

> 论文数：12 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑05‑09 cs.IT 当日研究动态报告**  
——共计 12 篇论文（第 1/1 部分），覆盖 Integrated Sensing‑and‑Communications、信息新度量、受限信道编码、光纤通信、RIS、纳米孔测序等多个前沿子方向。下面按照**热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势**的层次结构，逐篇展开核心贡献，并用通俗语言解释其意义。

---

## 一、热点方向概览  

| 方向 | 涉及论文 | 主要研究焦点 |
|------|----------|--------------|
| **1. 单站点 ISAC（感知‑通信融合）** | [1] | 在单站点感知‑通信系统中，如何在 LoS 与 NLoS 路径之间做权衡，以兼顾目标方位探测和通信速率。 |
| **2. 工业物联网的时效性（Age‑of‑Information）** | [2] | 通过联合采样与非时隙调度，最小化多传感器网络的最大平均 AoI，同时控制能耗与队列稳定性。 |
| **3. 受限输入信道的编码理论** | [3]、[5]、[6] | ① Reed‑Muller (RM) 码在 $(d,\infty)$‑RLL 约束下的最高可达率；② 部分对称 RM (PS‑RM) 码在自动同构集合（AE）解码下的优势；③ 受下行数据量感知的 Massive MIMO 会话化调度。 |
| **4. 新兴信道建模** | [4]、[8]、[11]、[12] | ① 纳米孔测序的半马尔可夫噪声模型；② 多级 RIS（Reconfigurable Intelligent Surface）级联网络的可靠性分析；③ 复合 IG/FTR 衰落‑阴影模型；④ 任意单用户信道下的均匀公共随机性容量。 |
| **5. 光纤非线性信道的星座设计** | [7] | 利用几何星座整形与信息率梯度分析，实现 8192‑点高维星座，贴近 AWGN 容量极限并兼顾光纤非线性。 |
| **6. 信息理论的高阶扩展** | [9]、[10] | ① 通过莫比乌斯反演解释高阶交互信息（MFIs）与其“外作用”；② 在最坏情况下的复合信息瓶颈（Compound IB）优化。 |

> **通俗解释**：上述方向大多围绕“在受限或非理想环境下，如何同时保证信息的可靠传输、低时延或高感知精度”。这反映了 5G/6G、工业控制、光通信、以及新兴数据存储（DNA）等实际应用对系统性能的更高要求。

---

## 二、代表性工作细致解读  

### 1. 单站点 ISAC 方向  
**[1] *The Degrees-of-Freedom in Monostatic ISAC Channels: NLoS Exploitation vs. Reduction***  
- **核心贡献**：首次从自由度（DoF）的角度系统分析单站点（monostatic）感知‑通信信道中 **NLoS（非视距）路径** 的双重角色：感知仅需 LoS 以提取目标方位，而通信则希望利用 NLoS 以提升多样性/复用。  
- **方法**：在给定感知质量约束的前提下，以 **每条信号路径的发射功率** 为变量，最大化通信速率。针对 **单 NLoS 链路** 给出闭式解；对 **多 NLoS 链路** 采用 **Successive Convex Approximation（SCA）** 迭代求解非凸优化。  
- **实验**：仿真展示了感知性能固定时，功率分配在 NLoS 上的“利用-压制”权衡如何决定整体速率，且 DoF 的最佳使用方式与纯通信系统显著不同。  

### 2. 工业物联网 AoI  
**[2] *Age-driven Joint Sampling and Non-slot Based Scheduling for Industrial Internet of Things***  
- **核心贡献**：提出 **联合采样 + 非时隙调度** 策略，以 **最小化所有传感器的最大时间平均 AoI（MAoI）**，并在 **平均能耗** 与 **队列稳定性** 之间保持约束。  
- **方法**：  
  1. 对单传感器情形，将 **约束马尔可夫决策过程（CMDP）** 通过 **拉格朗日乘子** 转化为无约束 **MDP**，得出稳态分布概率的解析式。  
  2. 在多传感器场景中，设计 **低复杂度子最优采样 + 半分布式调度** 方案，避免全局状态爆炸。  
- **实验**：仿真表明该方案在保持能耗合理的前提下，MAoI 可比基准下降 **约 30%**，同时实现采样率与服务率的均衡。  

### 3. 受限输入编码  

| 论文 | 主要对象 | 关键发现 / 方法 |
|------|----------|-----------------|
| **[3]** *Linear Runlength‑Limited Subcodes of Reed‑Muller Codes…* | $(d,\infty)$‑RLL 受限的 Reed‑Muller 子码 | 证明任意线性 RLL 子码的极限码率 ≤ $R/(d+1)$（$R$ 为 RM 主码率），并在 **非字典序** 排列下给出相同上界。针对 RLL‑受限二元对称记忆无关（BMS）通道，提出 **基于 RM 余码的编码方案**，在低噪声 regime 超越所有线性子码的速率。 |
| **[5]** *On the Distribution of Partially Symmetric Codes for Automorphism Ensemble Decoding* | **PS‑RM**（部分对称 Reed‑Muller）极短极化码 | 证明 $N\le256$ 时几乎所有维度均存在 PS‑RM；分析其在 **SC（Successive Cancellation）** 解码下的 **吸收群**，确保 **AE（Automorphism Ensemble）** 解码始终可找到有价值的置换。实验显示在短码（$N\le256$）上，PS‑RM **误码率** 优于当前最优极化码构造，且 **解码延迟** 更低。 |
| **[6]** *Data Size‑Aware Downlink Massive MIMO: A Session‑Based Approach* | Massive MIMO 下行 **会话化** 资源分配 | 将时间划分为 **Sessions**，每个 Session 只让 **一个用户** 完成全部下行传输，随后退出，从而逐步降低干扰。提出 **用户分配 + 发射功率优化** 算法，使总体 **完成时间**（Transmission Completion Time）最小化。数值结果表明与传统非会话方案相比，完成时间可缩短 **约 20–35%**。 |

### 4. 新兴信道模型  

| 论文 | 模型 | 主要技术 |
|------|------|----------|
| **[4]** *Finite‑State Semi‑Markov Channels for Nanopore Sequencing* | **噪声纳米孔通道** = i.i.d. **Duplication Channel** + **Finite‑State Semi‑Markov Channel** | 捕获 **复制、符号间干扰、测量噪声**；推导 **MAP 检测** 算法；给出 **可达信息率**（via GMGF）。作者 conjecture 可用 **广义 Blahut‑Arimoto** 变体求最优速率。 |
| **[8]** *Performance Analysis of Cascaded Reconfigurable Intelligent Surface Networks* | 多 RIS 级联网络（相位估计误差） | 通过 **闭式公式** 计算 **Outage Probability、Ergodic Capacity、Average Symbol Error Probability**；结果表明只要合理选取参与 RIS 的数量，**级联 RIS** 能在覆盖范围和容量上超越单 RIS 系统。 |
| **[11]** *Composite IG/FTR Channel Performance in Wireless Communication Systems* | **IG/FTR 复合衰落‑阴影模型**（Fluctuating Two‑Ray + Inverse Gamma） | 重新表述 FTR 为 **Rician‑Shadowed** 的连续参数化形式，得到 **GMGF** 的闭式表达式，进而得到 **PDF、CDF** 以及 **精确/渐近** 的 **Outage Probability**。Monte‑Carlo 验证吻合。 |
| **[12]** *A General Formula for Uniform Common Randomness Capacity* | 任意单用户信道下的 **Uniform Common Randomness** 生成 | 将 **Ahlswede‑Csiszár** 两源模型推广至 **任意单向信道**；利用 **Verdú‑Han** 传输容量公式，给出统一的 **容量表达式**。理论上为受限信道上公共随机数协商提供上界/下界。 |

### 5. 光纤非线性星座设计  

**[7] *High‑Cardinality Geometrical Constellation Shaping for the Nonlinear Fibre Channel***  
- **核心贡献**：提出 **信息率梯度**（MI、GMI 对星座形状的导数）解析公式，使得 **几何星座整形** 可以通过 **梯度上升** 在 **数分钟** 内完成，而非传统 **数天** 的搜索。  
- **实验**：针对 **2‑维与 4‑维** 场景，构造 **最高 8192 点** 星座；在 AWGN（线性）与 **非线性光纤** 两种信道下，计算得到的 **GMI** 与理论容量仅差 **0.06 bit/2D‑symbol**，展示了接近极限的性能。  

### 6. 信息理论的高阶扩展  

| 论文 | 主题 | 关键发现 |
|------|------|----------|
| **[9]** *Higher‑Order Interactions and Their Duals Reveal Synergy and Logical Dependence beyond Shannon‑Information* | **MFIs（Model‑Free Interactions）** 与 **外作用（Outeractions）** | 证明 MFIs 是 **Surprisal** 在布尔代数上的 **莫比乌斯反演**，赋予其信息论解释；对偶的 **外作用** 能唯一区分 **6 种二元逻辑门**、二元/三元分布以及同 Shannon 信息等价的因果动力学。 |
| **[10]** *The Compound Information Bottleneck Outlook* | **最坏情形下的信息瓶颈** | 定义 **Compound IB**：在固定 $P_X, P_Y$ 条件下，在 **$Z|Y$ 的类** 中挑选最优映射，使 **$I(X;Z)$** 在 **$P_{XY}$ 的最坏选择** 下最大化。针对 **二元对称、标量/向量高斯、模加** 四类提供 **闭式解、界**；并给出 **Blahut‑Arimoto** 类交替迭代算法用于一般情形。 |

---

## 三、新颖方法概览  

1. **SCA（Successive Convex Approximation）在 ISAC 功率分配** – 将原本高度非凸的 NLoS 功率优化转化为一系列凸子问题，得到可实现的迭代解。  
2. **CMDP→MDP 的拉格朗日松弛** – 通过引入拉格朗日乘子，将 **约束马尔可夫决策过程** 变为无约束 MDP，进而利用 **Bellman 方程** 推导单传感器的稳态分布，实现解析式求解。  
3. **RLL 子码率上界与 RM 余码构造** – 利用 **线性代数与组合** 手段，证明 $R/(d+1)$ 的极限上界；随后设计 **基于 RM 余码的非线性编码**，在低噪声 BMS 信道上实现更高有效率。  
4. **半马尔可夫噪声模型 + MAP 检测** – 把 **复制噪声** 与 **时变记忆噪声** 串联，构成 **Finite‑State Semi‑Markov Channel**；随后推导 **后验概率最大化（MAP）** 检测器，保持实现可行性。  
5. **会话化 Massive MIMO 调度** – 将时间切分为会话，每会话只服务一个用户，实现 **干扰递减**；利用 **凸优化** 求解用户‑功率匹配，得到全局完成时间的最小化。  
6. **几何星座梯度解析** – 通过 **MI、GMI** 对星座点坐标的解析导数，实现 **梯度下降** 优化；显著降低了高阶星座搜索的计算复杂度（天→分钟）。  
7. **级联 RIS 性能闭式解析** – 在 **相位估计误差** 存在的前提下，推导 **Outage、Ergodic Capacity、SER** 的精确表达式，为实际部署提供设计准则。  
8. **MFIs 的莫比乌斯解释与对偶外作用** – 将 **高阶交互信息** 与 **布尔代数** 结合，赋予其更直观的 **“交互增益/抑制”** 解释；对偶概念揭示了 **逻辑门** 的唯一辨识能力。  
9. **Compound IB 的交替迭代（Blahut‑Arimoto）** – 对 **最坏分布** 与 **最优映射** 交替优化，保证算法在多类信源/信道设置下收敛。  
10. **Uniform Common Randomness 的一般化** – 采用 **Verdú‑Han** 传输容量框架，把 **一侧通信** 的噪声信道纳入 **公共随机数** 生成理论，提升了模型的适
