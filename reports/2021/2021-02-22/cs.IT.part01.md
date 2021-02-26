# 2021-02-22 · cs.IT · Part 1/1

> 论文数：15 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑02‑22 cs.IT 研究动态报告**  
（共计 15 篇论文）

---

## 一、热点方向概览

| 方向 | 主要研究议题 | 代表性技术/模型 |
|------|--------------|----------------|
| **非相干通信与极化码** | 在 CSI 不可得或不可靠的环境下，实现接近相干系统的误码性能。 | Polar‑coded transmission (PCT)、Successive Cancellation (SC) list decoding |
| **联邦学习驱动的路由/缓存** | 结合用户移动性与内容偏好，在资源受限的小区网络中最小化服务成本。 | Federated Routing and Popularity Learning (FRPL)、One‑Stop‑Shop (OSS) 框架 |
| **宽带 mmWave/THz 信道估计与建模** | 解决大规模混合阵列、频选信道及分布式学习的估计难题。 | Hybrid cylindrical array beamformer、Distributed GAN、Deep‑learning‑based CS (DL‑CS) |
| **可重构智能表面 (RIS) 的多场景应用** | 在缺乏 CSIT、飞行平台、以及空间相关性等条件下提升系统性能。 | RIS‑assisted model aggregation、Anchor‑assisted channel estimation、GRU‑based hand‑off/beam prediction、Outage probability closed‑form |
| **大规模随机接入 (mMTC)** | 兼顾稀疏活跃用户检测与短包信道估计的时序相关性。 | Sequential Approximate Message Passing (S‑AMP) |
| **端到端 (E2E) 学习与生成对抗网络** | 在未知信道环境中实现近最优的通信块错误率。 | Residual‑aided GAN (RA‑GAN) |
| **物理层安全与能效** | 在可见光通信与 MIMO 隐蔽通信中实现机密信息传输与能耗最小化。 | Energy‑efficient precoding、Covert capacity under variational distance |
| **编码/译码动态调度** | 用更智能的调度降低 LDPC 译码时延与复杂度。 | Conditional Innovation (CI) metric、Variable‑node‑centric dynamic schedules |

> **总体趋势**：  
> 1. **AI + 通信** 正在从“辅助算法”(如信道估计、码本优化)向 **端到端学习** 迁移；生成模型与强化学习在信道建模与波束设计中显露优势。  
> 2. **RIS** 已从单纯的相位对齐转向 **系统级协同**（模型聚合、无人机 THz、空间相关性分析），并在 **无 CSI** 场景中展现可行方案。  
> 3. **非相干与少信息假设**（无 CSI、短包、稀疏活跃）仍是 5G/6G 关键挑战，极化码、压缩感知、序贯推断等技术提供了可观的性能提升。  

---

## 二、代表性工作详细解读

### 1. 非相干通信 —— 极化码联合估计与译码  
**论文**：*Polar‑Coded Non‑Coherent Communication*（[1]）  

- **核心贡献**：提出 **Polar‑coded Transmission (PCT)**，在完全未知 CSI 的非相干信道上实现 **Joint Channel Estimation + Decoding**。  
- **方法要点**  
  - 通过 **Successive Cancellation (SC)** 译码过程及 **冻结位 (frozen bits)** 的约束，间接估计信道相位。  
  - 引入 **SC‑list decoding** 并在外层加入纠错码，以解决 QPSK **Gray 标记** 的相位歧义。  
- **实验场景**：5G 极化码 + QPSK，涵盖 Rayleigh 块衰落、相干模型等多种非相干信道。  
- **性能**：在 FER = 10⁻⁴ 时相对 **Pilot‑assisted transmission** 提升约 **2 dB**；与拥有完美 CSI 的相干接收机相差仅 **几十分贝尔**；在 Rayleigh 块衰落下逼近随机编码上界并位于下界 **1 dB** 之内。  

> **意义**：首次在实际 5G 极化码框架下展示非相干传输几乎可以匹配相干系统，为低功耗、快速部署的物联网终端提供了新的可靠性保障。

---

### 2. 联邦学习驱动的移动感知路由与缓存  
**论文**：*Mobility‑Aware Routing and Caching: A Federated Learning Assisted Approach*（[2]）  

- **问题背景**：小区基站 (SBS) **背骨带宽有限**、**缓存容量受限**，且用户移动轨迹与内容偏好未知，导致服务成本最小化问题 **NP‑hard**。  
- **创新框架**  
  - 将地理区域划分为 **One‑Stop‑Shop (OSS)** 小区，每个小区对应 **一个 SBS + 多个移动用户 (MUs)**。  
  - 提出 **Federated Routing and Popularity Learning (FRPL)**：SBS 之间协同学习 **路由信息** 与 **内容偏好**，一次性完成多个学习任务，显著降低全局聚合的平均处理时间。  
  - 基于 FRPL 输出的路由/偏好估计以及 **SBS 服务边缘**（可服务用户集合）进行 **贪心缓存放置**，近似求解原本难以直接求解的服务成本优化。  
- **理论与数值验证**：给出收敛性与近似误差界；仿真表明在多用户移动与多内容请求场景下，服务成本下降约 **15‑20%**。  

> **意义**：将 **联邦学习** 与 **移动感知缓存** 融合，首次在 **服务成本** 角度提供可行的分布式优化方案，为 5G/6G 边缘计算网络的智能化缓存决策奠定基础。

---

### 3. 宽带 mmWave 圆柱阵列的联合角度‑延迟估计  
**论文**：*Joint Estimation of Multipath Angles and Delays for Millimeter‑Wave Cylindrical Arrays with Hybrid Front‑ends*（[3]）  

- **挑战**：宽带 mmWave **混合前端** 受限于 **RF 链路数量 << 天线数**，且存在 **波束斜 (beam squint)**。  
- **主要技术**  
  1. **Hybrid Beamformer** 设计：利用 **Bessel 函数收敛性** 在水平面压缩维度；在垂直方向通过 **预选** 减少激活波束。  
  2. **线性插值** 重构：恢复被压缩的接收信号，实现跨频段相干合成，从而抑制波束斜。  
  3. 基于 **子空间方法**（如 MUSIC/ESPRIT）估计 **角度‑延迟**，并通过 **扰动运算** 完成路径匹配。  
- **性能**：仿真显示估计误差逼近 **Cramér‑Rao Lower Bound (CRLB)**，且计算复杂度显著低于已有基于全阵列的方案。  

> **意义**：为 **大规模 Hybrid mmWave 圆柱阵列** 提供了高精度、低复杂度的 **多路径参数估计** 方法，直接支撑了后续波束成形与定位应用。

---

### 4. RIS‑辅助的无 CSIT 模型聚合（联邦边缘学习）  
**论文**：*CSIT‑Free Model Aggregation for Federated Edge Learning via Reconfigurable Intelligent Surface*（[4]）  

- **场景**：联邦边缘学习 (FEEL) 中 **无线模型聚合** 需对齐多用户的信道相位，传统做法依赖 **CSIT**（发射端信道信息）。  
- **方案概述**  
  - 通过 **Reconfigurable Intelligent Surface (RIS)** 调整 **级联通道系数**，实现 **相位对齐**，无需 CSIT。  
  - 设计 **联合 RIS‑接收端优化**，目标是 **最小化聚合误差**，约束为 **通道对齐**。  
  - 针对非凸目标，提出 **Difference‑of‑Convex (DC) algorithm** 进行迭代求解。  
- **实验**：在 **图像分类**（CIFAR‑10）任务上，与最新 **CSIT‑基准** 相比，学习精度相差无显著差距，证明在 **缺乏 CSIT** 情况下仍可实现高效聚合。  

> **意义**：首次展示 **RIS** 在 **联邦学习模型聚合** 中的 **CSIT‑free** 作用，拓宽了 RIS 在 **机器学习通信** 场景的潜在价值。

---

### 5. 规模化随机接入的时序压缩感知 —— S‑AMP  
**论文**：*Massive Random Access with Sporadic Short Packets: Joint Active User Detection and Channel Estimation via Sequential Message Passing*（[5]）  

- **系统模型**：上行 **massive Machine‑Type Communication (mMTC)**，用户呈 **稀疏活跃**、**短包** 特性。  
- **关键概念**  
  - 引入 **Active Detection Time (ADT)** 与 **Active Detection Period (ADP)**，在同一次 **相干时间** 内多次进行活跃用户检测。  
  - 将 **活跃用户检测 + 信道估计** 建模为 **动态压缩感知**（Temporal‑correlated sparse signals）。  
- **算法**：基于 **Factor Graph** 构建 **Sequential Approximate Message Passing (S‑AMP)**，在每个 ADT 上顺序推断，利用前一时刻的后验提升后续估计精度。  
- **性能**：相比传统 **AMP**、**OMP** 等算法，S‑AMP 在 **活动检测率** 与 **信道估计误差** 上均有 **显著提升**（约 3‑5 dB），尤其在高时变环境下优势更为突出。  

> **意义**：为 **grant‑free** 随机接入提供了 **时序关联** 的稀疏推断框架，兼顾检测准确性与计算效率，适用于 5G/6G 的 **超大连接** 场景。

---

### 6. 端到端通信系统的残差‑GAN 训练  
**论文**：*Residual‑Aided End‑to‑End Learning of Communication System without Known Channel*（[6]）  

- **问题**：E2E 通信的 **生成对抗网络 (GAN)** 生成器在 **梯度消失** 与 **过拟合** 时导致块错误率 (BLER) 大幅退化。  
- **技术创新**  
  - 引入 **Residual Generator**：在生成器结构中加入残差块，使梯度在 **反向传播** 时更为稳健。  
  - 在 **损失函数** 中加入 **正则化项**，限制生成器的表达能力，抑制过拟合。  
- **实验验证**：在 **理论信道模型** 与 **基于 ray‑tracing 的真实信道数据** 上，RA‑GAN 训练得到的系统在 **BLER** 上接近 **最优**（相差 < 0.5 dB），且 **计算开销** 增幅 negligible。  

> **意义**：为 **未知信道** 条件下的 **端到端深度学习通信** 提供了更稳健的训练手段，推动 GAN‑based 信道模拟的实用化。

---

### 7. 可见光通信的能效安全预编码  
**论文**：*Energy‑Efficient Precoding for Multi‑User Visible Light Communication with Confidential Messages*（[7]）  

- **目标**：在 **VLC** 多用户系统中实现 **物理层安全**（相互保密）且 **能耗最小**。  
- **数学建模**：将问题表述为 **非凸分数规划**，采用 **Dinkelbach 算法** 处理分数形式，结合 **Convex‑Concave Procedure (CCCP)** 与 **一阶 Taylor 近似** 完成局部凸化。  
- **数值结果**：展示了在不同 **发光二极管功率约束**、**用户数量** 与 **安全阈值** 条件下的收敛行为与能效提升（相较于传统 ZF/水填充方案提升 10‑15%）。  

> **意义**：首次将 **能效最优化** 与 **机密信息传输** 统一到同一预编码框架，为未来 **室内 LiFi** 系统的安全与绿色设计提供了理论支撑。

---

### 8. 分布式 GAN 用于 UAV mmWave 信道建模  
**论文**：*Distributed Generative Adversarial Networks for mmWave Channel Modeling in Wireless UAV Networks*（[8]）  

- **系统设定**：UAV 为 **air‑to‑ground** 链路提供 **mmWave** 频段服务。  
- **两阶段方案**  
  1. **本地信道估计** → 每架 UAV 用 **GAN** 学习本地的 **mmWave 渠道分布**。  
  2. **分布式 GAN**：在 **隐私保护** 前提下，各 UAV 通过 **协同生成** 与 **共享生成样本**，实现全网的 **全局信道模型** 学习。  
- **理论贡献**：推导 **学习速率的最优网络结构**（即节点连边数），揭示 **共享样本数量** 与 **UAV 数量** 的互相影响：样本增多提升学习速率，UAV 数目增多则降低速率（因通信开销）。  
- **实验**：相较于 **单机 GAN**，分布式方案的 **学习精度** 提高约 **5‑7%**，并在 **下行速率** 上提升 **>10%**。  

> **意义**：提供了 **隐私‑保留的分布式信道学习** 框架，适用于 **多 UAV** 协同的 **mmWave** 网络部署。

---

### 9. 深度学习驱动的宽带 mmWave MIMO 信道估计  
**论文**：*Deep Learning Based Frequency‑Selective Channel Estimation for Hybrid mmWave MIMO Systems*（[9]）  

- **背景**：传统 **Hybrid** 架构只能实现 **窄带** 信道估计，难以覆盖 **频选**（frequency‑selective）特性。  
- **提出两种 DL‑CS 算法**  
  1. **端到端 DL‑CS**：使用深度网络一次性 **预测频域支撑**（support）并完成 **信道重构**。  
  2. **多分辨率细化**：在支撑预测后，引入 **低复杂度多分辨率微调**，进一步提升估计精度。  
- **性能对比**：在 **低 SNR** 区域，所提方案的 **归一化均方误差 (NMSE)** 相比 **OMP** 缩小 **4‑10 dB**（接近 CRLB），且 **复杂度** 降低 **10²** 倍。  
- **实现细节**：网络输入为 **
