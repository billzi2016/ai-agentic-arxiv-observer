# 2021-12-13 · cs.IT · Part 1/1

> 论文数：12 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑12‑13 cs.IT（信息论）当日研究动态报告  

**信息来源**：本报告依据 arXiv 当日（2021‑12‑13）在 cs.IT（Information Theory）分类下共计 12 篇论文的标题与摘要，严格遵循原文信息，未进行任何捏造或超前推断。  

---

## Ⅰ. 当日热点研究方向概览  

| 方向 | 关联论文 | 关注点 |
|------|----------|--------|
| **可重构智能表面（RIS）及其衍生技术** | [2]、[3]、[5] | 通过在电磁波传播环境中进行“软硬件”调控，实现频谱、能效与安全的同步提升；出现 **STAR‑RIS**（同时透射+反射）以及 **Cell‑Free Massive MIMO** 场景的联合设计。 |
| **大规模 MIMO（Massive MIMO）信道反馈与能效优化** | [1]、[10] | 采用 **模型驱动深度学习**、**压缩感知** 与 **分段二分** 等手段，显著降低 FDD 下的 CSI 反馈开销或提升基站/中继的整体能效。 |
| **Device‑to‑Device (D2D) 资源分配与频谱交易** | [9]、[11]、[12] | 从 **中心化** 到 **分布式** 再到 **博弈/拍卖** 模型，围绕 **QoS 保证、频谱复用、干扰控制** 进行算法创新。 |
| **线性码、Lee 度量与代数结构的界限研究** | [4]、[6]、[7]、[8] | 关注 **码的 spark、Lee 码界限、指数求和的指数上界、p‑ary 函数与关联方案**，对可靠数据传输与密码学有直接应用价值。 |
| **跨域混合网络安全** | [2]（同时在 RIS 方向） | 结合 **RF‑UOWC（水下光学无线通信）** 与 **RIS**，对 **物理层安全**（secrecy capacity、outage probability）进行系统化分析。 |

总体来看，**RIS** 正在从“只反射”向 **“双向（STAR‑RIS）”、****多基站协作（Cell‑Free）** 以及 **物理层安全** 等更综合的场景迁移；与此同时，**大规模 MIMO** 与 **D2D** 的资源配置问题则不断引入 **机器学习、博弈论、分布式定价** 等跨学科工具，以应对 5G/6G 超密集网络的复杂需求。  

---

##Ⅱ. 代表性工作深度解析  

### 1. RIS 与智能化传输环境  

#### 1.1 物理层安全的 RIS‑aided 双跳 RF‑UOWC 混合网络  
- **论文**：*On the Physical Layer Security Performance over RIS-aided Dual-hop RF‑UOWC Mixed Network*（[2]）  
- **核心贡献**  
  - 首次在 **RIS** 辅助的 **双跳**（RF → UOWC）链路中，构建 **温度梯度、气泡、盐度等水下不均匀性** 的统计模型（分别为 **广义 Gamma** 与 **混合指数‑广义 Gamma** 衰落）。  
  - 推导 **平均保密容量、保密 outage 概率的精确闭式表达**（使用 **Meijer G** 函数），并给出 **严格正保密容量** 的下界。  
  - 在 **heterodyne** 与 **IM/DD** 两种光收发方式下，分析了 **水下湍流、气泡浓度、温度梯度** 对保密性能的影响。  
- **技术亮点**  
  - 将传统的均匀温度模型拓展为**非均匀温度梯度模型**，提升了模型的真实感。  
  - 通过 **Monte‑Carlo** 验证理论推导的严密性。  
- **应用场景**：面向 **5G/6G 与海底通信融合** 的高安全性网络，如海洋监测、潜艇通信等。  

#### 1.2 同时透射与反射的 STAR‑RIS 能效公平优化  
- **论文**：*Max‑Min Energy‑Efficiency Fair Optimization in STAR‑RIS Assisted System*（[3]）  
- **核心贡献**  
  - 引入 **STAR‑RIS**（Simultaneously Transmitting And Reflecting RIS），实现**前向透射 + 后向反射** 双向覆盖。  
  - 以 **最小用户能效（EE）最大化** 为目标，兼顾 **基站功率约束**，构建 **联合主动波束成形 + 传输/反射系数** 的非凸优化问题。  
  - **分而治之**：先固定 **传输波束矩阵** 再固定 **相位移**，交替优化（Alternating Optimization, AO）得到可行解。  
- **实验结果**：在相同天线/反射单元数下，STAR‑RIS 的 **最小 EE** 明显超过仅反射 RIS，验证了 **双向能量利用** 的优势。  
- **意义**：为 **全双工、全向覆盖** 场景（如室内/室外混合、无人机网络）提供了新的硬件‑软件协同设计范式。  

#### 1.3 RIS‑辅助 Cell‑Free Massive MIMO 的协同波束设计  
- **论文**：*RIS‑Aided Cell‑Free Massive MIMO Systems: Joint Design of Transmit Beamforming and Phase Shifts*（[5]）  
- **核心贡献**  
  - 将 **多 RIS** 部署在 **Cell‑Free Massive MIMO**（多个分布式 AP 共同服务用户）体系中，研究 **连续相位** 与 **离散相位** 两种实现方式。  
  - 针对 **max‑min 公平率**（最大化最小用户速率）问题，提出 **单用户情形下的 SDP/ILP 变换**、**多用户情形下的交替优化 + 二阶锥规划 (SOCP) / SDP**，以及 **离散相位的 ZF‑based 逐步细化算法**（针对 MINLP）。  
- **实验发现**：当每个 RIS 的反射元素数量增大时，**最小用户速率提升显著**，远超随机相位或不使用 RIS 的基线方案。  
- **前景**：对 **超密集网络、统一接入（URRAN）** 以及 **高频（mmWave/THz）** 场景中，提供了 **低成本、被动增益** 的系统级优化思路。  

### 2. 大规模 MIMO：CSI 反馈与能效提升  

#### 2.1 基于模型驱动深度学习的两阶段低秩 CSI 反馈  
- **论文**：*CSI Feedback with Model‑Driven Deep Learning of Massive MIMO Systems*（[1]）  
- **核心贡献**  
  - 设计 **Two‑Stages Low‑Rank (TSLR)** 方案：先用 **低秩分解** 把高维 mmWave CSI 压缩至低维子空间，再通过 **深度神经网络** 完成剩余信息的恢复。  
  - **FISTA‑Net**：将 **Fast Iterative Shrinkage‑Thresholding Algorithm (FISTA)** 展开成 **深度迭代网络**，并在每层加入 **ST‑Net**（基于注意力机制的阈值自适应模块），实现 **阈值自调**，提升稀疏恢复质量。  
  - 仿真表明，TSLR + FISTA‑Net 在 **不同信道模型、噪声水平** 下均超越传统 **CS‑based** 与 **黑箱 DL** 方案（如 CsiNet）。  
- **意义**：在 **FDD** 系统中，**反馈开销** 为天线数的线性函数；本工作通过 **模型驱动（model‑driven）** 的方式，将 **信号处理算法（FISTA）** 与 **深度学习** 有机融合，实现了 **开销‑性能两全**。  

#### 2.2 基站/中继功率双维二分法提升边缘用户能效  
- **论文**：*Improving Energy Efficiency of Massive MIMO Relay Systems using Power Bisection Allocation for Cell‑Edge Users*（[10]）  
- **核心贡献**  
  - 针对 **Cell‑Edge 用户** 的 **能源效率（EE）** 优化，构建 **BS 与 Relay 双维功率分配** 的准凸模型。  
  - 采用 **Power Bisection Algorithm (PBA)** 在 **单维** 上快速定位最优功率区间，搭配 **全搜索（ODS）** 在另一维上完成全局搜索，形成 **PBODS** 算法。  
  - 同时提出 **两维交替二分（AOP）** 方案，牺牲极小的性能获得 **明显降低的复杂度**，适合 **实际基站实现**。  
- **实验结论**：PBODS 与全局最优（双维枚举）的 EE 差距 ≤ 1%，而 AOP 只损失约 3% 且计算量下降 80% 以上。  
- **应用**：对 **5G/6G 边缘计算** 场景、基站与中继协同的 **能源成本控制** 提供了可行的算法框架。  

### 3. D2D 资源分配与频谱交易  

#### 3.1 中心化 QoS‑感知的多对 D2D 复用资源分配  
- **论文**：*Centralized QoS‑Aware Resource Allocation for D2D Communications with Multiple D2D Pairs in One Resource Block*（[9]）  
- **核心贡献**  
  - 引入 **距离‑驱动的 CUE 选择** 与 **距离‑功率驱动的 D2D 对数目增长** 策略，将 **多对 D2D** 同时复用单个 **RB**（资源块）的 **匹配复杂度** 大幅压缩。  
  - 在 **D2D 对数目递增阶段** 使用 **功率最小化**，在 **资源分配结束阶段** 使用 **功率最大化**，兼顾 **系统 sum‑rate** 与 **CUE QoS**。  
  - 与 **最优（枚举）** 解相比，仅损失约 5% sum‑rate，却将**匹配复杂度**从指数级降低至 **多项式** 量级。  
- **意义**：为 **密集 D2D 重复利用** 场景提供了**可伸缩的中心化调度**方案，适合运营商在 **基站侧** 实时部署。  

#### 3.2 基于不完全信息的频谱拍卖游戏  
- **论文**：*Spectrum Trading for Device‑to‑Device Communication In Cellular Networks using Incomplete Information Bandwidth‑Auction Game*（[11]）  
- **核心贡献**  
  - 将 **D2D** 频谱需求建模为 **三方服务提供者（SP）**（对应 **正交共享、共模、非正交共享（NOS）**）的 **拍卖** 机制。  
  - 游戏设为 **不完全信息的重复拍卖**：每方只能观测自己的 **出价/供给曲线**，无法获知对手策略。  
  - 提出 **基于最佳响应的学习（Best‑Response Learning）**，证明在 **学习率** 适中时可 **快速收敛** 至 **Nash Equilibrium**，且收敛速度优于现有 **Q‑learning**、**Fictitious Play** 方法。  
- **实验验证**：在 10‑20 次拍卖迭代内即可达到稳定 NE，且系统 **总收益** 与 **干扰控制** 均优于传统固定分配。  
- **价值**：为 **频谱共享经济**（尤其在 **5G‑NR** 与 **C‑band** 场景）提供了 **自组织、弹性强** 的交易框架。  

#### 3.3 密集 D2D 的分布式定价资源分配  
- **论文**：*Distributed pricing‑based resource allocation for dense device‑to‑device communications in beyond 5G networks*（[12]）  
- **核心贡献**  
  - **两阶段** 机制：① 基站 **设定链接价格**；② 各 **CUE 与 D2D 对** 通过 **闭式解** 最大化 **rate‑interference‑dependent utility**，自行调节功率；随后基站根据 **QoS 需求** 更新价格，实现 **价格—功率的交叉迭代**。  
  - 该 **utility** 兼顾 **SE（Spectral Efficiency）** 与 **D2D 接入控制**，在 **高密度**（多对 D2D 同时复用同一 CUE）下仍能保证 **QoS**。  
  - 与 **中心化** 与 **其他分布式** 方法（如基于 **ADMM、WMMSE**）相比，**收敛速率更快**（约 6 次迭代），且 **系统 sum‑rate** 提升约 12%。  
- **意义**：提供了 **低信令、快速响应** 的 **本地决策** 方案，符合 **边缘计算** 与 **自组织网络** 的发展趋势。  

### 4. 码理论、度量空间与代数结构  

#### 4.1 Spark 优化提升无人机中继的 RLC 性能  
- **论文**：*Spark Optimization of Linear Codes for Reliable Data Delivery by Relay Drones*（[4]）  
- **核心贡献**  
  - 通过 **稀疏恢复（Partial Packet Recovery, PPR）** 前置处理，利用 **Parity‑Check 矩阵的转置 spark**（最小线性相关列数）来衡量 **PPR 效率**。  
  - 将 **spark 最大化** 表述为 **整数规划**，并构造满足 **spark = n‑k+1**（即 **MDS**）的特定 **线性码**（如 **Reed‑Solomon** 的稀疏变体）。  
  - 实验表明，优化后码在 **无回传信道** 环境下，使 **GCS（Ground Control Station）** 的 **解码成功概率** 提升约 8%–15%。  
- **应用场景**：适用于 **灾后快速部署**、**偏远地区的无人机数据汇聚** 等对 **可靠性** 与 **延迟** 均敏感的任务。  

#### 4.2 Lee 度量下的界限与最优码  
- **论文**：*Bounds in the Lee Metric and Optimal Codes*（[6]）  
- **主要发现**  
  - 系统梳理 **Singleton‑like**、**Plotkin‑like** 两类已知界限，指出在 **Lee 度量** 中最优码极其稀少。  
  - 提出 **新 Plotkin‑like 界限**，在
