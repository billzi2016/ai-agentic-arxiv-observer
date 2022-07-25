# 2022-07-21 · cs.IT · Part 1/1

> 论文数：9 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑07‑21 cs.IT 每日研究动态报告**  

---

## Ⅰ 热点方向概览

| 热点方向 | 涉及论文 | 研究核心 |
|----------|----------|----------|
| **集成感知与通信 (ISAC) 与智能表面** | 1·Frequency Permutation Subsets for Joint Radar and Communication、9·STARS Enabled Integrated Sensing and Communications | ① 通过精心挑选的频率置换子集提升雷达‑通信协同性能；② 引入 **STARS（Simultaneously Transmitting and Reflecting Intelligent Surface）** 使感知与通信共享同一硬件平台，并在波形、相位、幅度层面实现协同优化。 |
| **信息论与信道容量新进展** | 6·Feedback capacity of Gaussian channels with memory、7·FDD Massive MIMO Channel Training Optimal Rate‑Distortion Bounds and the Efficiency of one‑shot Schemes | ① 给出含记忆的 **MIMO Gaussian** 通道的反馈容量闭式表达（凸优化形式），并阐明时延对容量的强烈削弱；② 在 **FDD Massive MIMO** 中把 **远程率失真理论** 与实际“一次性”CSI 反馈方案相结合，得到大 SNR 下的最优均方误差标度。 |
| **编码与组合结构的理论突破** | 2·Optimal locally recoverable codes with hierarchy from nested F‑adic expansions、5·More constructions of n‑cycle permutations | ① 层次化 **局部可恢复码 (LRC)** 的新构造，利用 **F‑adic** 展开与代数数论相结合，实现更宽的字段大小与层级规模；② 在 **n‑cycle permutation**（循环置换）上给出三类通用判据并提供多组显式构造，兼顾 **Bent 函数** 与 **码** 的设计需求。 |
| **3D 全域网络融合** | 3·Integrating Terrestrial and Non‑terrestrial Networks: 3D Opportunities and Challenges | 从技术、标准化、业务三维出发，阐明地面、空中、空间三层网络的融合路径，提出两种多运营商协作模型，指明空中业务对现有地面网络的改造与互补方向。 |
| **量子图论与非交换图参数** | 4·Noncommutative extensions of parameters in the asymptotic spectrum of graphs | 研究经典 **零误差容量** 对应的图参数在 **非交换图 (non‑commutative graphs)** 上的可扩展性，给出 **Lovász 数**、**projective rank**、**fractional Haemers bound** 等的最多指数区间；揭示 **fractional clique cover** 完全没有合法扩展。 |
| **分子通信新模型** | 8·Decision‑Feedback Detection for Bidirectional Molecular Relaying with Direct Links | 将 **分子扩散通信** 中的 **双向中继** 与 **直接扩散链路** 结合，利用 **最大似然检测 + 决策反馈** 抑制严重的 **符号间干扰 (ISI)**，显著提升误码性能。 |

> **科普说明**：上述热点基本对应了 2022 年信息技术前沿的三大主题——（1）**感知‑通信融合**，在毫米波、THz、光学频段上用同一硬件同时“看”与“说”；（2）**信息论极限**的重新审视，尤其是加入 **记忆**、**大规模天线** 与 **反馈** 的现实约束；（3）**网络空间的立体化**，即把卫星、无人机、地面基站打成一张立体的通信网。

---

## Ⅱ 代表性工作详细分析  

### 1️⃣ Frequency Permutation Subsets for Joint Radar and Communication  

**核心贡献**  
- 对 **random stepped frequency permutation waveform**（随机阶梯频率置换波形）提出 **子集选择** 策略，使得 **通信块错误率 (BLER)** 与 **雷达目标检测精度** 同时提升。  
- 设计两类接收机：  
  1. **整数规划 (integer programming)** 求解的最优接收机，可处理任意置换子集；  
  2. 基于 **Hungarian algorithm** 的次优接收机，计算复杂度显著降低。  
- 给出在 **AWGN** 与 **相关 Rician 衰落** 两种噪声模型下的 **最大似然 (ML)** 检测误差分析。  
- 在雷达侧，引入 **Costas 数组** 的性质构造子集，以 **降低最大旁瓣高度**，提升目标定位的全局与局部精度。  

**技术亮点**  
- **子集编码方案**：将信息符号映射到已选置换子集，实现 **映射/解码同步**，兼顾雷达波形的相位连续性与通信的符号容量。  
- **频率音调重映射**：通过重新分配频率音调到符号集的方式，进一步压低雷达旁瓣并提升通信误码性能。  

**实验/仿真**  
- 在不同 **Rician K‑因子** 与 **噪声水平** 下，对比完整置换集与子集选取的 BLER 与雷达 **ambiguity function**，显示子集方案在两者之间取得折中优势。  

---

### 2️⃣ Optimal locally recoverable codes with hierarchy from nested F‑adic expansions  

**核心贡献**  
- 提出 **层次化 LRC** 的新构造框架，基于 **嵌套 F‑adic 展开**（类似于进制展开但在数域上进行），把 **代数数论** 与 **已有 LRC 方法**（如 Ballentine、Sasidharan 等）结合。  
- 该框架能够 **细调中间码的最小距离**，从而在保证 **局部恢复集大小** 的前提下，**提升最终码的维度**。  
- **摆脱了对基字段大小 q 的严格算术限制**，实现了对 **q** 与 **层级深度** 的更宽泛参数覆盖。  

**技术亮点**  
- **层次结构**：每一层都有自己的局部恢复集，递进式地降低恢复代价。  
- **最优性证明**：通过 **Singleton‑type bound** 对比，证明在给定 **局部性 (r, δ)** 参数下构造达到理论上界。  

**实验/仿真**  
- 列举多组 **(q, n, k, d)** 参数实例，展示相同局部性下本构造比传统 **Pyramid码**、**Hierarchical Reed‑Solomon** 拥有更高码率。  

---

### 3️⃣ Integrating Terrestrial and Non‑terrestrial Networks: 3D Opportunities and Challenges  

**核心贡献**  
- 系统性梳理 **地面‑空中‑空间** 三层网络的 **商业价值** 与 **技术挑战**，并描绘 **3D 无线网络架构** 的概念图。  
- 通过 **两种多运营商范式**（① 地面网络改造以支撑空中业务；② 非地面基础设施（卫星、HAPS）对地面网络进行**机会性补偿**），展示 **资源共享** 与 **业务协同** 的实现路径。  
- 综述了 **3GPP、ITU** 等标准化组织针对 **Non‑Terrestrial Networks (NTN)** 的最新工作进展。  

**技术亮点**  
- **空地协同调度**：提出使用 **统一的频谱管理与波形适配层**，实现兼容 **OFDM**、**FBMC** 与 **L‑band** 的多层网络。  
- **可靠性与时延**：分析 **大气层、移动平台** 对 **链路可靠性** 与 **端到端时延** 的影响，给出 **冗余路由** 与 **多连通** 的设计建议。  

**研究趋势**  
- **空地融合的安全**（防止跨层攻击）与 **能源效率**（低轨卫星供电、无人机能源回收）将成为下一阶段的重点。  

---

### 4️⃣ Noncommutative extensions of parameters in the asymptotic spectrum of graphs  

**核心贡献**  
- 对 **零误差容量** 这一本质上由 **confusability 图** 决定的参数进行 **非交换图**（quantum channel 的图表示）上的可扩展性分析。  
- 证明：若某图参数满足 **可加（disjoint union）**、**可乘（strong product）**、**单调（图补同态）**、**归一化** 四条基本性质，则**要么**它在非交换图上拥有 **无穷多**（不可数）个延拓，要么根本没有合法延拓。  
- 对 **Lovász 数 λ(G)**、**projective rank**、**fractional Haemers bound** 给出 **指数集合** 为 **[1, ∞)** 的最大子区间；而 **fractional clique cover** 完全没有延拓。  

**技术亮点**  
- 引入 **指数 (exponent)** 作为非交换图上函数值的标度因子，统一描述其在 **identity quantum channel** 上的行为。  
- 通过 **构造性反例**（如特定的非交换图）证明 **fractional clique cover** 的不可扩展性。  

**意义**  
- 为 **量子信息论** 中 **零误差通信** 的上界与下界提供了新的工具，也影响 **量子隐形传态** 与 **量子网络可靠性** 的理论研究。  

---

### 5️⃣ More constructions of n‑cycle permutations  

**核心贡献**  
- 给出 **三类通用判据**，分别针对形如  
  1. \(x\,h(\lambda(x))\)  
  2. \(h(\psi(x))\varphi(x) + g(\psi(x))\)  
  3. \(g\big(x^{q^{i}}-x+\delta\big)+b x\)  
  的多项式，判定其是否为 **n‑cycle permutation**（即每个元素在置换中恰好形成长度为 n 的循环）。  
- 基于 **AGW 判据**（Akbary‑Ghioca‑Wang），进一步构造 **triple‑cycle** 与 **explicit triple‑cycle** 的具体实例。  
- 还给出 **\(x^{t}+c\operatorname{Tr}_{q^{m}/q}(x^{s})\)** 形式的 **三循环** 示例，丰富了 **Bent 函数** 与 **编码** 设计的构造库。  

**技术亮点**  
- **显式构造**：提供了若干具体参数（如 \(n=3,5,7\)）下的 **多项式系数**，便于直接在硬件实现或软件仿真中使用。  
- **逆函数高效实现**：由于 **n‑cycle** 的逆仍是 **n‑cycle**，在 **加密解密** 或 **纠错译码** 中具备 **低复杂度** 的实现优势。  

**可能应用**  
- 在 **对称加密**、**伪随机生成**、**误差控制码** 中利用其高阶循环结构提升 **代数结构的安全性** 与 **运算效率**。  

---

### 6️⃣ Feedback capacity of Gaussian channels with memory  

**核心贡献**  
- 对 **MIMO** 高斯通道建模为 **线性状态空间模型**（输入驱动、噪声为高斯过程），覆盖 **彩色噪声**、**任意前向/后向依赖** 的全部已知模型。  
- 推导出 **可计算的反馈容量表达式**：是一个 **凸优化**（min‑max）问题，约束为 **detectability 条件**（系统能通过观测恢复状态）。  
- 在 **自回归 (AR) 高斯噪声** 通道上进行数值示例，发现 **单时延反馈** 在 **平稳** 区间会显著削弱容量，而在 **非平稳**（大回归系数）区间，延迟反馈几乎可以逼近无延迟的容量上限。  

**技术亮点**  
- **detectability 条件**的验证：对 **标量模型** 给出严格证明，推测对 **MIMO** 亦成立（基于数值实验）。  
- 通过 **动态规划** 与 **Lagrangian dual** 转化，使得原本不可解析的容量求解变为 **标准凸程序**，可直接用 CVX 等工具求解。  

**意义**  
- 为 **具有记忆的信道**（如 **光纤色散**、**雷达回波**、**无线反馈回路**) 提供 **容量上限**，对 **功率分配** 与 **编码设计** 有直接指导价值。  

---

### 7️⃣ FDD Massive MIMO Channel Training Optimal Rate‑Distortion Bounds and the Efficiency of one‑shot Schemes  

**核心贡献**  
- 将 **远程率失真理论 (remote rate‑distortion)** 引入 **FDD 大规模 MIMO** 的 **CSI 反馈** 场景，推导 **SNR→∞** 时的 **均方误差 (MSE)** 渐进行为：  
  - 若 **下行导频长度 β_tr < r**（\(r\) 为协方差矩阵秩），则 MSE 为 **Θ(1)**（不随 SNR 改善）；  
  - 若 **β_tr ≥ r**，则 MSE 为 **Θ(SNR^{‑α})**，其中 \(\alpha = \min(β_{fb}/r, 1)\)。  
- 说明 **最优率失真策略** 需要对 **长时序 CSI** 进行编码，导致 **CSI 失效**（时延太大），从而在实际系统中不可行。  
- 提出并分析三种 **“一次性”**（one‑shot）CSI 反馈方案：  
  1. **数字反馈 + entropy‑coded scalar quantization (ECSQ)**；  
  2. **模拟反馈 (AF)**；  
  3. **本地估计 + 数字反馈**（无需统计信息，接近 3GPP 标准提案）。  
- 对每种方案给出 **大 SNR** 下的 **MSE 斜率**，并通过数值实验验证理论预测。  

**技术亮点**  
- **率失真下界**的评估为 **CSI 反馈系统设计** 提供了 **性能天花板**；  
- **本地估计方案**对 **统计信息缺失** 的鲁棒性，使其
