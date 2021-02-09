# 2021-02-05 · cs.IT · Part 1/1

> 论文数：16 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑02‑05 cs.IT 领域每日研究动态报告**  
（共计 16 篇论文，按技术主题归类并逐篇解析；文中专有名词、模型、数据集、算法名称均保留原英文，确保信息完整、无捏造）

---

## 一、热点方向概览

| 方向 | 代表性技术 | 关键问题 | 主要贡献 |
|------|-----------|----------|----------|
| **边缘智能 & 联邦学习** | Over‑the‑air Computation (AirComp)、Reconfigurable Intelligent Surface (RIS) | 无线聚合失真、学习效率、隐私保护 | 动态学习率、近最优波束设计、学习误差最小化 |
| **大规模多天线系统与资源调度** | Cell‑free MIMO、User‑centric clustering、Rate‑Splitting Multiple Access (RSMA)、UAV‑协同 | 频谱效率、能耗、用户公平、后端传输瓶颈 | 8‑10 倍光谱增益、全局最优波束、层次化能效/吞吐均衡 |
| **深度学习在物理层或网络层的应用** | Deep Reinforcement Learning (DRL)、Recurrent Neural Network (RNN)、Deep‑Learning‑aided 预测 | 动态环境下的快速决策、CSI 过期、复杂度 | DDPG‑实现 EE 最优、RNN‑实现鲁棒信道估计、DL 预测实现全分集 |
| **信息论/编码理论新进展** | Linearized Reed–Solomon (LRS) 码、Function‑Correcting Codes (FCC) | List‑decoding 极限、功能保护 | 指数级列表下界、Irregular‑distance 码等价性 |
| **时延感知与信息新度度量** | Age of Incorrect Information (AoII) | 传统 AoI 不能反映状态错误 | 基于 Whittle 指数的调度策略 |
| **安全/隐私与物理层防护** | UAV 机群空域干扰、RIS 辅助学习 | 未知窃听者、功率/轨迹协同 | 机群网格化实现密钥率上限、RIS‑优化学习误差 |

整体来看，**AI 与无线通信的深度融合**、**边缘计算资源的协同调度**以及**新型信息度量与安全机制**是本日最活跃的研究脉络。

---

## 二、主题深度拆解与代表性工作

### 1️⃣ 边缘智能 & 联邦学习

| 编号 | 论文标题 | 核心贡献 | 方法细节 | 实验及验证 |
|------|----------|----------|----------|------------|
| **[1]** | *Learning Rate Optimization for Federated Learning Exploiting Over‑the‑air Computation* | 提出 **动态学习率 (Dynamic Learning Rate, DLR)** 以抵消 AirComp 产生的聚合失真；在 **MISO** 场景里获得闭式解，在 **MIMO** 场景给出迭代求解方法。 | - 将学习率视作信道衰落的函数，联合优化 **接收波束成形**；<br>- 对 MIMO 采用迭代式梯度下降并证明收敛性。 | 在 **MNIST** 与 **CIFAR‑10** 上仿真，显示 DLR 能显著降低聚合误差并保持测试精度；同时给出接收波束的 **近最优闭式表达式**，验证其数值等价性。 |
| **[11]** | *Reconfigurable Intelligent Surface Assisted Edge Machine Learning* | 将 **RIS** 融入 MEC 场景，目标是 **最小化所有用户的最大学习误差**（与传统的吞吐最大化不同）。 | - **交替优化**：先对基站波束向量求闭式解，再用 **ADMM** 结合误差搜索求 RIS 相位矩阵的近似最优；<br>- 通过 **双层迭代** 实现非凸问题的收敛。 | 仿真对比无 RIS、随机相位、传统优化三种基准，展示 **学习误差下降 30% 以上** 的显著增益。 |

**共性与差异**  
- **共性**：均关注 **边缘计算资源与无线传播的耦合**，目标是提升 **机器学习性能** 而非单纯的通信吞吐。两篇均通过 **波束/相位联合优化** 实现信道条件的调节。  
- **差异**：[1] 侧重 **联邦学习的全局聚合失真**，利用 **学习率动态调节** 与 **接收波束** 共同抑制噪声；[11] 则聚焦 **单个 MEC 服务器的推理/训练误差**，引入 **RIS 的相位调控**，且优化目标是 **最坏用户误差**（max‑min），方法上更偏向 **交替 ADMM**。

> **科普点**：在联邦学习中，多个手机把本地模型的梯度“空中”叠加发送给服务器，信道衰落会把这些梯度弄得“歪歪斜斜”。[1] 用一种“自适应的学习速率”来让模型在收到“歪梯度”时仍能稳步前进；[11] 则在基站和用户之间放一面“智能镜子”(RIS)，把信号准确定向，让学习过程更“清晰”。  

---

### 2️⃣ 大规模多天线系统与资源调度

| 编号 | 论文标题 | 场景与任务 | 关键技术 | 主要成果 |
|------|----------|-----------|----------|----------|
| **[2]** | *Resource Allocation and Scheduling in Non‑coherent User‑centric Cell‑free MIMO* | **用户中心化** 多接入点 (AP) 组成的 **Cell‑free MIMO**，非相干传输 | - 目标 **加权和率最大化**（实现比例公平） <br>- 采用 **块坐标下降 (BCD)**、**分数规划**、**压缩感知** 交叉求解 **用户调度 + 波束成形** | 实验显示 **8–10 倍** 的长期光谱效率提升；对 **CSI 不完备** 与 **导频复用因子** 进行量化分析。 |
| **[3]** | *Optimizing RRH Placement Under a Noise‑Limited Point‑to‑Point Wireless Backhaul* | **分布式协同网络** 中 **远程射频头 (RRH)** 部署，后端使用 **点对点无线回程** | - 采用 **零强制波束成形 (ZF‑BF)** 作为接入层技术 <br>- 约束 **回程噪声限** 与 **回程中断概率**，优化 RRH 位置 | 结论：即使回程噪声受限，也需 **大带宽** 分配给回程才能自由分布 RRH；**天线分散**（多 RRH 小阵）优于 **天线集中**（少 RRH 大阵）。 |
| **[5]** | *Globally Optimal Beamforming for Rate Splitting Multiple Access* | **RSMA** 在 **MISO** 下行链路的 **加权和速率** 与 **能效** 最大化 | - 将 RSMA 问题映射为 **联合多播/单播波束** 优化的 **二次约束二次规划 (QCQP)** <br>- 通过 **分支定界 + 交替优化** 求得 **全局最优** 解 | 与最新文献比较，**数值稳定性更好**，收敛速度约 **2 倍**。 |
| **[6]** | *Deep Reinforcement Learning for Energy‑Efficient Beamforming Design in Cell‑Free Networks* | **Cell‑free 网络** 中 **上行波束** 设计，目标是 **长期能效 (EE)** 最大化 | - 采用 **DDPG (Deep Deterministic Policy Gradient)**，处理 **连续状态/动作** <br>- 结合 **MMSE 信道估计 + SIC** 推导 **SINR** 表达式 | 仿真显示 DDPG 能 **收敛至 EE 最优**；对 **折扣因子、隐藏层大小** 的敏感性分析给出调参指南。 |
| **[9]** | *Hierarchical Resource Allocation: Balancing Throughput and Energy Efficiency in Wireless Systems* | 在 **5G+** 多小区场景下平衡 **吞吐** 与 **能耗** 的冲突目标 | - 引入 **层次化(resource allocation) 框架**：先 **最小化发射功率**，再在 **近最大吞吐** 区间保持速率 <br>- 用 **分阶段优化** 替代传统 **多目标** 方法 | 在典型仿真中实现 **发射功率下降 65%**，仅牺牲 **5%** 吞吐；在 **全能效** 无增益时仍能保持低功耗。 |
| **[14]** | *Throughput Maximization of Network‑Coded and Multi‑Level Cache‑Enabled Heterogeneous Network* | **多层缓存** (SBS、UAV、D2D) 与 **网络编码 (NC)** 结合的 **异构网络** 吞吐最大化 | - 将用户调度抽象为 **两层 Rate‑Aware IDNC 图**，求解 **网络编码用户组** <br>- 采用 **迭代函数评估 (IFE)** 完成 **功率分配** | 与传统 **单层调度** 和 **不使用 NC** 的基准相比，整体吞吐提升 **约 30%**。 |
| **[16]** | *Gridded UAV Swarm for Secrecy Rate Maximization with Unknown Eavesdropper* | **UAV 编队** 对未知窃听者进行 **空域干扰**，提升 **保密率** | - 设计 **网格化轨迹** 与 **每架 UAV 发射功率** 的联合优化 <br>- 通过 **空域投射到合法信道的零空间** 实现干扰最大化 | 结果显示当 UAV 数量达到 **饱和阈值** 后保密率不再提升；同时给出 **窃听者可能区域的最优半径** 估计。 |

#### 共性分析

1. **资源/波束的全局优化**：几乎所有工作均把 **波束成形**、**功率分配** 与 **调度** 融为一体，采用 **交替优化**、**分支定界**、**深度强化学习** 等手段求解非凸或组合问题。
2. **用户公平 / 负载均衡**：在 [2]、[9] 中通过 **加权和率** 或 **层次化目标** 明确 **比例公平** 与 **能耗约束** 的平衡点。
3. **系统层面的新型硬件**：**RIS**、**UAV 编队**、**多层缓存**、**Cell‑free 大规模 AP** 为提升频谱利用率提供了新的物理层支撑。

#### 差异亮点

| 工作 | 亮点 | 关键技术创新 |
|------|------|--------------|
| **[2]** | 首次把 **非相干传输** 与 **用户中心化聚类** 结合，用 **压缩感知** 解决稀疏波束稀疏化问题。 |
| **[3]** | 将 **无线回程噪声约束** 融入 **RRH 位置信息** 优化，首次量化 **回程带宽需求** 对 RRH 分布的影响。 |
| **[5]** | 提供 **全局最优** 的 **RSMA** 波束解，克服以往 **局部最优** 梯度下降的不足。 |
| **[6]** | 使用 **DDPG** 处理 **连续波束空间**，实现 **长期 EE** 的“自学习”调度，突破传统 **静态 EE 优化**。 |
| **[9]** | 创新 **层次化** 目标排序，提供 **操作意义清晰** 的能效/吞吐折中方案。 |
| **[14]** | 设计 **两层 Rate‑Aware IDNC 图**，实现 **网络编码 + 多层缓存** 的协同调度。 |
| **[16]** | 用 **网格化 UAV 编队** 进行 **空域干扰**，并给出 **未知窃听者位置的上界**，为安全通信提供可执行的几何解。 |

> **科普小结**：这些论文共同在回答“**在天线数量、频谱有限的情形下，怎样让每个用户都得到足够的速率，同时又不浪费能源**”。答案是：**把天线、功率、时隙、缓存位置、甚至无人机编队当作一个“大拼图”，用数学最优或机器学习的方式把拼图拼得既紧凑又高效**。

---

### 2️⃣ 深度学习在无线网络层面的创新

| 编号 | 论文标题 | 目标 | DL 方法 | 关键点 | 实验结论 |
|------|----------|------|----------|--------|----------|
| **[6]** | *Deep Reinforcement Learning for Energy‑Efficient Beamforming Design in Cell‑Free Networks* | 长期 **能效** 最大化 | **DDPG**（连续动作） | - 双网络 (actor‑critic) <br>- 将 **SINR** 解析式嵌入奖励函数 | 收敛至 EE 最优；折扣因子、隐藏层宽度对收敛速率有显著影响 |
| **[10]** | *Wiener Filter versus Recurrent Neural Network‑based 2D‑Channel Estimation for V2X Communications* | 比较 **RNN** 与 **LMMSE（Wiener）** 在 **V2X** 高速衰落下的估计能力 | **双向 LSTM**（时间/频率）+ **数据增强**（载入 payload） | - 使用 **IEEE 802.11p** piloting；<br>- 加入 **payload 数据** 作为额外特征提升鲁棒性 | 在 **高速、LoS→NLoS** 场景下，RNN 比 LMMSE **增益 2–4 dB**，且对 **SNR / 多普勒 误差** 更耐受 |
| **[13]** | *Predictive Relay Selection: A Cooperative Diversity Scheme Using Deep Learning* | 通过 **DL 预测 CSI** 降低 **错误中继选择** 的概率 | **深度学习 (DL)** 预测模型（结构未细化） | - 保持 **单中继 opportunistic** 简单结构<br>-
