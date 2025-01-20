# 2025-01-16 · cs.IT · Part 1/1

> 论文数：6 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑01‑16 cs.IT 每日研究动态报告  

**数据来源**：该日 cs.IT（信息技术）板块全部 6 篇论文的标题与摘要。  
**撰写原则**：全部基于摘要原文，绝不增添未出现的信息；保留所有英文专有名词、模型、数据集等原文不翻译；以面向非专业读者的科普语言解释核心贡献；结构化呈现，力求信息密度高、覆盖全面。

---

## 一、热点方向概览  

| 方向 | 代表论文 | 关键技术关键词 |
|------|----------|----------------|
| **Reconfigurable Intelligent Surface (RIS) 与移动平台融合** | 1. *RIS‑Aided Fluid Antenna Array‑Mounted UAV Networks*  <br>3. *Joint Antenna Selection and Beamforming Design for Active RIS‑aided ISAC Systems* | RIS、Active RIS、Fluid Antenna (FA)、UAV、Integrated Sensing‑and‑Communication (ISAC)、天线选择、双层波束成形 |
| **信息论基础理论深化** | 2. *A Revisit to Rate‑distortion Theory via Optimal Weak Transport* <br>4. *On the distribution of the statistical sum related to BSC* | Rate‑distortion、Optimal Weak Transport、Schrödinger Bridge、二元对称信道 (BSC)、非渐近误差界 |
| **学习驱动的分布式图像压缩** | 5. *RWZC: A Model‑Driven Approach for Learning‑based Robust Wyner‑Ziv Coding* | Wyner‑Ziv、模型驱动、可变比特率、掩码生成、仿射变换、感知质量提升 |
| **代数编码与子空间码结构** | 6. *On equidistant single‑orbit cyclic and quasi‑cyclic subspace codes* | 等距子空间码、单轨道循环/准循环、循环差分集、向日葵结构 (sunflower) |

> **总体趋势**：  
> 1. **硬件可重构与智能化**——RIS 与 UAV、FA、主动天线相结合，形成“软硬件协同”系统，以提升空间多样性和频谱利用率。  
> 2. **算法层面的多层优化**——交替优化、SCA、SROCR、进化搜索等方法被用于联合波束成形、部署与天线资源调度。  
> 3. **信息论与最优传输的交叉**——通过弱传输框架重新阐释经典率失真关系，打开了信息论与随机控制（Schrödinger bridge）之间的桥梁。  
> 4. **模型驱动+深度学习的混合**——在分布式源编码中先用几何模型捕获主要关联，再用可学习模块完成细粒度适配，实现对非平稳相关性的鲁棒性。  
> 5. **代数结构的极限探索**——对等距子空间码的存在性进行严谨的组合证明，明确了循环/准循环结构的局限。

下面分别对六篇论文进行深入解读，并在相近方向内部进行横向对比。

---

## 二、RIS 体系的最新进展  

### 1）论文 [1] **RIS‑Aided Fluid Antenna Array‑Mounted UAV Networks**  

**研究背景**  
- UAV（无人机）在 5G/6G 边缘接入中常用于提供灵活的下行覆盖。  
- 传统 UAV 天线是固定的，而 **流体天线（Fluid Antenna, FA）** 能在 UAV 机体上实时调节天线位置，实现多点空间分集。  
- **可重构智能表面（RIS）** 能把非视距（NLoS）路径转换为准视距（LoS）路径，提升覆盖。

**核心问题**  
在满足每个用户最低速率约束的前提下，**最大化整体下行传输速率**。需要同时决定：  
1. UAV 的三维部署位置；  
2. FA 在 UAV 上的具体位置（即天线物理坐标）；  
3. 主动波束（UAV 发射）与被动波束（RIS 相位）设置。

**方法创新**  
- **BRAUD（Beamforming for RIS/UAV and FA‑UAV Deployment）**：  
  - 将原始的高度耦合优化问题拆解为四个子问题（UAV 位姿、FA 位置、主动波束、被动波束）。  
  - **交替优化 (Alternating Optimization)**：循环更新每个子问题的解，直至收敛。  
  - **连续凸近似 (Successive Convex Approximation, SCA)**：对非凸功率约束做一阶泰勒展开，转化为凸子问题。  
  - **顺序秩一约束松弛 (Sequential Rank‑One Constraint Relaxation, SROCR)**：在波束设计的半正定规划中，逐步恢复秩一结构，确保得到实际可实现的波束向量。  

**实验结果**  
- 与“不使用 FA/UAV/RIS”以及“仅使用传统零逼近波束 (Zero‑Forcing)”的基准方案相比，**BRAUD 能提升 30% 以上的系统总速率**。  
- 在同等部署条件下，**加入 FA 的 UAV (RIS‑FA‑UAV)** 相比仅 RIS‑UAV，整体速率提升约 **12%**，验证了 FA 动态位置对空间多样性的贡献。  

**应用场景**  
- 快速部署的灾后通信、临时大型活动现场的高吞吐率覆盖、以及需要高可靠性的无人机数据回传（如实时视频监控）。

---

### 2）论文 [3] **Joint Antenna Selection and Beamforming Design for Active RIS‑aided ISAC Systems**  

**研究背景**  
- **Active RIS（A‑RIS）**：在传统被动 RIS 基础上每个元素配备低功率放大器，可实现增益而非仅相位调制。  
- **Integrated Sensing‑and‑Communication (ISAC)**：同一硬件平台兼顾雷达探测与信息通信，提升光谱利用率。  
- 大规模 A‑RIS 需要大量 RF 链路（RF chain），导致能耗和硬件成本剧增。

**核心问题**  
在满足 **雷达探测功率** 与 **整体功率预算**（包括 A‑RIS 与基站发射功率）约束的前提下，**最大化系统加权和速率 (Weighted Sum‑Rate, WSR)**，同时**选择少量高增益天线** 以削减 RF 链路数。

**方法创新**  
- **天线选择（Antenna Selection, AS）**：采用 **Cuckoo Search** 进化算法，从所有 A‑RIS 元素中挑选出 **信道增益最大的子集**。  
  - Cuckoo Search 通过模拟寄生鸟巢的“盗巢”行为，实现全局搜索且收敛快速。  
- **波束优化**：在固定天线子集后，采用 **加权最小均方误差 (Weighted Minimum Mean Square Error, WMMSE)** 与 **分式规划 (Fractional Programming, FP)** 的交替迭代框架，求解非凸的 WSR 最大化问题。  
- **约束处理**：将雷达探测功率限制、A‑RIS 总功率以及发射功率约束统一映射到优化变量的二次形式，利用拉格朗日乘子法进行松弛。

**实验结果**  
- 对比 **全 RF 链路**（即不进行天线选择）以及 **随机天线子集**，提出的 Cuckoo‑based AS + WMMSE/FP 方法能在 **RF 链路数量下降 40%** 的情况下，仅有 **<3%** 的 WSR 损失。  
- 与纯零逼近波束、以及传统的 **Drop‑Rank** 低秩近似算法相比，**WSR 提升约 7%–12%**，验证了天线选择与波束协同优化的有效性。

**应用场景**  
- 车联网（V2X）中需要同时进行车载雷达探测和高带宽车路协同通信。  
- 低功耗卫星/高空平台的 ISAC 系统，要求在严格功率预算下实现多目标探测与数据回传。

---

### 3）横向对比与共同点  

| 维度 | 论文 [1] | 论文 [3] |
|------|----------|----------|
| **RIS 类型** | 被动 RIS + 动态 FA | **Active RIS**（放大） |
| **平台** | UAV（移动空中平台） | 静态基站/平台（ISAC 目标） |
| **关键资源可调** | UAV 位置、FA 位置、主动波束、被动相位 | 天线子集（AS）、主动波束、放大系数 |
| **优化方法** | 交替优化 + SCA + SROCR | Cuckoo Search + WMMSE + FP |
| **性能提升** | 与传统架构对比提升 30% 以上 | 在削减 40% RF 链路的情况下，仅有 <3% 性能损失；WSR 提升 7%–12% |
| **实验验证** | 仿真（不同部署、RIS/FA 组合） | 仿真（不同天线子集、功率预算） |

**共同趋势**  
- **多层资源耦合**：无论是 UAV/FA 的空间部署还是天线子集的选取，都把硬件位置、射频资源与波束形状放在同一优化框架内。  
- **离散/连续交替求解**：两篇工作均把原始混合整数/非凸问题拆解为连续子问题（波束）和离散子问题（位置或天线选择），通过交替迭代实现全局搜索。  
- **强调实际可实现性**：使用 **SROCR** 保障波束矩阵的秩一性；使用 **Cuckoo Search** 确保天线子集的可实现硬件配置，均体现出对硬件实现的关注。

---

## 三、信息论基础理论新突破  

### 1）论文 [2] **A Revisit to Rate‑distortion Theory via Optimal Weak Transport**  

**研究动机**  
- 经典 **率失真（Rate‑Distortion）** 理论在离散字母集合上已经完备，但对 **抽象/连续字母空间** 的最优性条件缺乏统一的处理框架。  
- 最近 **Gozlan 等人** 提出的 **Optimal Weak Transport**（弱传输）为处理非欧几里得、抽象空间的运输问题提供了新工具。

**主要贡献**  
1. **弱传输视角的参数化表达**：在弱传输问题的对偶形式下，作者推导出 **率失真函数 R(D)** 的 **参数化表示**，即  
   \[
   R(D)=\inf_{\lambda\ge 0}\big\{ \lambda D + \mathcal{W}_\lambda(\mu,\nu) \big\},
   \]  
   其中 \(\mathcal{W}_\lambda\) 为弱传输成本，\(\mu\) 为源分布，\(\nu\) 为重构分布。  
2. **与 Schrödinger Bridge 的关联**：证明该弱传输成本恰等价于 **Schrödinger Bridge**（随机控制下的最优概率流）问题的最优值，从而把信息论的最优压缩映射与随机过程的桥接问题统一。  
3. **最优性必要条件**：在抽象可测空间上，给出 **KKT（Karush‑Kuhn‑Tucker）** 形式的必要条件，阐明最优重构分布必须满足的偏微分（或偏差）方程。  
4. **简洁复现 Rose 的 Shannon Lower Bound**：不借助变分微积分，而是直接通过弱传输的对偶关系，快速得到 **Shannon 下界**（SLB）在连续情形下的可达性结论。

**意义**  
- 为 **连续/函数空间** 的源编码提供了理论工具箱，可指导 **神经网络压缩**、**深度生成模型** 中的码率控制。  
- 通过 Schrödinger Bridge 的联系，打开了信息论与 **随机控制、概率路径规划** 的交叉新研究方向。

---

### 2）论文 [4] **On the distribution of the statistical sum related to BSC**  

**研究背景**  
- **二元对称信道（Binary Symmetric Channel, BSC）** 是信息论中最基础的离散记忆信道。  
- 在 **随机编码** 的错误分析中， **后验概率的统计和**（即对每个码字的对数似然比的和）决定了误码概率的上、下界。

**核心贡献**  
- 对 **特殊形式的 i.i.d. 随机变量之和**（该形式正对应 BSC 随机编码的后验概率）**进行非渐近分布分析**。  
- 推导出 **紧密的上下界**（闭式或半闭式），在 **有限块长 n** 的情况下，能够精确估计该统计量的累计分布函数 (CDF)。  
- 这些界限比传统的 **中心极限定理近似**（只给出渐近正态）更为精确，尤其在 **短码长** 场景下误码概率的计算更可靠。

**潜在影响**  
- 为 **实际通信系统**（如物联网、短报文通信）在 **有限块长** 下的性能评估提供严格工具。  
- 为 **信道编码理论** 中的 **随机编码误差指数**（error exponent）提供更紧的有限块分析基础。

---

### 3）横向对比  

| 维度 | 论文 [2]（弱传输） | 论文 [4]（BSC Sum） |
|------|-------------------|----------------------|
| **研究对象** | 抽象/连续源的率失真函数（信息压缩） | BSC 随机编码后验概率的统计和（误码分析） |
| **理论工具** | Optimal Weak Transport、Schrödinger Bridge、对偶优化 | 非渐近概率论、闭式上下界推导 |
| **贡献形式** | 参数化表达、最优性必要条件、与物理随机过程的等价 | 精确分布上下界、适用于有限块长 |
| **应用前景** | 连续源压缩、神经网络比特率控制、随机控制 | 短报文错误率评估、码长受限的实际系统设计 |

两篇工作均展示了 **信息论**
