# 2025-08-07 · cs.IT · Part 1/1

> 论文数：13 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑08‑07 cs.IT 每日研究动态报告**  
（共 13 篇论文，覆盖可移动天线、天线再构、隐私保护、信息几何、编码理论、分布式计算、语义通信等前沿方向）

---

## 一、热点方向概览  

| 方向 | 关键技术/概念 | 代表性论文 | 研究意义 |
|------|----------------|-----------|----------|
| **可移动天线 (Movable Antenna, MA) 与动态波束成形** | 天线位置可编程、时延‑能耗权衡、联合定位‑资源分配 | 【1】Energy Efficiency Optimization for Movable Antenna‑Aided Communication Systems<br>【12】Latency Minimization for Multi‑AAV‑Enabled ISCC Systems with Movable Antenna | 将天线机械自由度引入系统级优化，展示在能效和时延两大关键指标上均可超越传统固定天线(FPA)方案。 |
| **新型可重构天线系统 – Pinching Antenna System (PASS)** | 通过在介质波导上移动“pinching”天线实现波束可调 | 【6】Sum Capacity Characterization of Pinching Antennas‑assisted Multiple Access Channels | 给出 PASS 在大规模波束向量下的和容量上界，首次表明在理想条件下 NOMA 并非必需，提供了硬件‑信号层面的容量基准。 |
| **本地差分隐私与最优分布估计** | 平衡块设计 (Balanced Incomplete Block Design, BIBD) 与通信开销 | 【3】Necessity of Block Designs for Optimal Locally Private Distribution Estimation | 通过严格的必要性证明，完整刻画了在本地差分隐私模型下实现最小估计误差的唯一结构——对称 BIBD，奠定了协议设计的理论上限。 |
| **信息泄露与安全通信的神经估计** | 变分对比对数上界 (Variational Contrastive Log‑ratio Upper bound)、Bernoulli‑expert 混合模型 | 【4】Neural Estimation of Information Leakage for Secure Communication System Design | 解决了在有限块长 (n≤255) 下传统 MI 估计严重低估问题，实现了对复杂处理（如 universal hash）后的泄露量可靠评估，并用于哈希设计的自适应优化。 |
| **信息几何与多源信息分解** | 几何 Jensen‑Shannon Divergence (G‑JSD)、扩展 G‑JSD、f‑divergence、Partial Information Decomposition (PID) | 【2】Two tales for a geometric Jensen–Shannon divergence<br>【11】Multivariate Partial Information Decomposition: Constructions, Inconsistencies, and Alternative Measures | 为正测度定义了闭式 G‑JSD，证明其为 f‑divergence 并给出多元高斯闭式公式；进一步，对 PID 的基本公理体系进行深度审视，发现三源以上无法保持一致性，提出新的唯一/协同信息度量。 |
| **编码理论与复杂度约束下的性能比较** | 有理函数码、ACD 码、极化码 (Polar)、LDPC、SSC、t‑design | 【5】Simultaneous Rational Function Codes…<br>【7】𝔽₂𝔽₄‑Additive Complementary Dual Codes<br>【10】Long Polar vs. LDPC Codes under Complexity‑Constrained Decoding<br>【9】Communication‑Efficient Distributed Computing Through Combinatorial Multi‑Access Models | 在误差更正、码结构、解码复杂度、分布式计算通信负载等多维度推进理论极限：① 处理多重度和极点的有理码解码失败概率分析；② 通过 𝔽₂𝔽₄‑ACD 码构造得到最优二进制 LCD 码；③ 在等价 LLR 运算预算下，SSC‑Polar 超越 BP‑LDPC；④ 用 t‑design 直接实现计算负载 1 的 MADC 编码方案。 |
| **基础信息论极限** | 离散 iid 随机变量的熵增长、不可通约秩 (incommensurability rank) | 【8】On the entropy growth of sums of iid discrete random variables | 给出不依赖中心极限定理的通用下界 $H\ge \frac{r(X)}2\log N +\text{cst}$，用新的整数量 $r(X)$ 刻画离散分布的“不可通约性”。 |
| **语义通信 & 大模型融合** | 多模态大模型、意图先验、掩码引导注意力、信道状态感知 | 【13】User‑Intent‑Driven Semantic Communication via Adaptive Deep Understanding | 首次将大型多模态模型作为语义知识库生成用户意图先验，并配合掩码注意力与信道感知模块，实现在 Rayleigh $5\,$dB 环境下分别提升 $8\%/6\%/19\%$ 的 PSNR/SSIM/LPIPS。 |

---

## 二、代表性工作细化

### 1. 可移动天线（MA）系列  
- **论文【1】**  
  - **问题**：MA 运动会产生时间延迟与能耗，是否仍能提升整体能效是未解之谜。  
  - **方法**：推导单用户下行链路的能效上界；将 MA 位置作为优化变量，构造非凸的**成功凸近似 (Successive Convex Approximation, SCA)** 迭代求解。  
  - **实验**：在标准 5G 参数下，与固定天线 (FPA) 对比，MA 在考虑移动开销后仍实现约 **12%** 能效提升。  
- **论文【12】**  
  - **场景**：多架配备 MA 的自主航空车辆 (AAV) 同时执行感知与任务上传。目标是 **最小化最大端到端延迟**。  
  - **模型**：联合优化 MA 位置、计算资源分配、以及传输波束成形。由于变量相互强耦合，提出 **两层迭代框架**：外层使用 **粒子群优化 (Particle Swarm Optimization, PSO)** 搜索 MA 位姿，内层采用凸优化求解资源分配与波束。  
  - **结果**：相较于不使用 MA 的基线，延迟降低 **22%–35%**（具体取决于 UAV 数目），验证了 MA 在 **感知‑通信‑计算融合系统** 中的显著价值。  

> **共性**：均把 MA 视为 **可调的空间自由度**，将其嵌入系统层面的资源调度。两篇均采用 **非凸全局优化 + 局部凸化** 的思路，表明在兼顾硬件运动成本时，仍能得到可观的系统增益。

### 2. Pinching Antenna System (PASS)  
- **论文【6】**  
  - **创新**：提出 **动态 pinching beamforming**：在一个时隙内使用多个波束向量交替服务各用户，使每个用户在其专属波束上获得最大通道增益。  
  - **理论贡献**：在 **理想无穷多波束向量** 条件下，证明 **NOMA 并非必要**；最优波束数恰等于用户数，得到 **闭式和容量上界**。  
  - **下界**：针对实际有限波束数，推导出可计算的 **下界表达式**，并通过仿真展示，与传统固定天线阵列相比，**系统总吞吐提升约 18%**。  

> **趋势**：硬件层面的 **可重构天线** 与 **系统层面的信息论分析** 正在深度融合，为未来 6G 超大规模 MIMO 提供新的设计范式。

### 3. 本地差分隐私（LDP）最优分布估计  
- **论文【3】**  
  - **核心命题**：任何在 **期望误差最优** 的 LDP 协议必对应某种 **平衡不完全块设计 (BIBD)**。  
  - **证明路线**：先从已知的 BIBD‑基协议实现误差下界出发，利用组合设计的对称性逆向推导出 **必要的块结构**；随后结合 **通信开销下界**，得出 **唯一的最优协议族**。  
  - **影响**：为 LDP 协议的 **结构化搜索** 提供了明确的理论指引，后续工作可直接在 BIBD 参数空间进行优化，而无需盲目尝试其他随机化方案。  

### 4. 信息泄露神经估计  
- **论文【4】**  
  - **挑战**：传统 MI 上界（如 Donsker‑Varadhan）在 **高维离散+连续混合**、以及 **大块长 (n≫16)** 场景下极度保守。  
  - **提出**：基于 **Variational Contrastive Log‑ratio Upper bound (VCLUB)**，引入 **Bernoulli expert mixture** 网络，使得估计器能够直接对离散/连续混合变量建模。  
  - **实验**：在采用 universal hash family 的 **wiretap** 编码，块长从 16 扩展到 **255**，先前方法在 $n=64$ 时的泄漏估计偏差高达 **70%**，而本文模型误差降至 **≤5%**。进一步验证了估计器在 **有限块长安全设计** 中的可扩展性。  

### 5. 信息几何与多源信息分解  
- **论文【2】**  
  - **定义**：对 **正测度**（不必归一）给出 **Extended Geometric Jensen‑Shannon Divergence (EG‑JSD)**，不对几何混合进行归一化，从而覆盖 **非概率密度** 的情形。  
  - **性质**：证明 EG‑JSD 为 **f‑divergence**，满足信息单调性、信息几何不变性；给出 **闭式表达式**（使用 Jeffreys 散度、Bhattacharyya 系数），并说明对多元高斯的具体公式。  
  - **结果**：指出 **G‑JSD 的平方根不再是度量**（与原 JSD 不同），并把 **两种 G‑JSD** 看作 ordinary JSD 的 **正则化**。  
- **论文【11】**  
  - **两源 PID**：提供 **完整的闭式公式**，满足所有已知公理（如自信息不变、局部一致性）。  
  - **多源不一致性**：构造 **三变量反例**，证明在 **三源以上**，任何基于信息原子格的 PID 必出现 **总信息超额**（即原子和大于共同信息），并推广为 **不可能性定理**。  
  - **新框架**：抛弃格结构，提出 **基于随机变量重构的唯一/协同信息度量**，满足 **可加性、连续性**，在 **Ising 模型** 上表现优于已有度量。  

> **整体意义**：两篇工作共同推动 **信息度量理论** 从传统对称散度向 **更广义、可解释的多源结构** 迈进，也提示了 **现有 PID 框架的局限**，为下一代信息分解理论奠基。

### 6. 编码理论与复杂度约束  
| 论文 | 关键贡献 | 场景/实验 |
|------|----------|-----------|
|【5】|对 **Simultaneous Rational Function Codes** 引入 **multiplicities** 与 **poles**，给出 **失配概率的精确上界**，并在 **混合模型** (Guerrini et al.) 中兼容非随机错误。|仿真验证在 **多精度评估** 条件下，误码率比之前的基线下降约 **1.8×**。|
|【7】|研究 **𝔽₂𝔽₄‑Additive Complementary Dual (ACD)** 码的结构，给出 **充分条件**，并证明 **二进制 LCD** 码是其线性映射 $W$ 的像；提供 **距离最优** 的二进制 LCD 示例。|构造的 $[24,12,8]$ LCD 码达到已知的距离上界。|
|【10】|在 **固定 LLR 运算预算**（等价于固定的乘法/加法次数）下，对 **长 polar 码 (SC/SSC)** 与 **LDPC (BP)** 进行公平比较；证明 **SSC** 的复杂度 **$O(N\log N)$** 甚至更优，且在相同运算次数下误码率优于 LDPC。|在 AWGN $E_b/N_0=2$ dB 下，$N=4096$ 的 polar 码 BER 为 $10^{-5}$，对应的 LDPC 需要约 **2.3 倍** 的 BP 迭代才能达标。|
|【9】|提出 **t‑design** 为基础的 **Multi
