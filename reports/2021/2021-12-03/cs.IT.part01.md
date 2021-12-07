# 2021-12-03 · cs.IT · Part 1/1

> 论文数：7 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2021‑12‑03 cs.IT 当日研究动态报告  

**数据来源**：当日 arXiv cs.IT 类全部 7 篇论文的标题与摘要。  
**撰写原则**：全部依据摘要内容，严格保留模型、数据集、方法等英文专有名词，不进行无依据的推测；面向非专业读者，适当科普核心概念；结构层次分明、信息密度高。  

---

### 1. 当日热点研究方向概览  

| 序号 | 热点方向 | 关键技术/概念 | 代表论文（编号） |
|------|----------|----------------|-------------------|
| 🔹 1 | **机器学习深度融合的无线资源管理** |  SCA、Graph Neural Network（GNN）、Multi‑Agent Deep Reinforcement Learning（MADRL）、Meta‑learning、Mirror‑descent | ①、②、⑤ |
| 🔹 2 | **RF‑THz 混合传输及高频中继** |  α‑μ、α‑κ‑μ Shadowed 渐衰模型、固定增益 AF、Fox’s H 函数、混合 DF/AF 方案 | ④ |
| 🔹 3 | **低分辨率硬件在大规模 MIMO 中的能效优化** |  2–3 bit ADC/DAC、Bussgang 分解、功耗约束模型、全数字 vs. 混合架构 | ⑥、⑦ |
| 🔹 4 | **超可靠广播与差分 QoS 的风险度量** |  Conditional Value‑at‑Risk（CVaR）率、Layered Division Multiplexing（LDM）、数据集驱动的层分配、样本复杂度分析 | ⑤ |
| 🔹 5 | **信息论新视角：逻辑熵与量子熵的统一** |  Distinction‑based “logical entropy”、dit‑bit 变换、量子逻辑熵、von Neumann 熵 | ③ |

> **非专业读者快速科普**  
> - **用户调度 + 波束成形**：在基站向多个用户下发信号时，先挑选哪些用户（调度），再决定每根天线发多大的功率和相位（波束成形），两者共同决定系统吞吐量。  
> - **随机接入（RACH）**：用户在未预约的情况下向基站请求接入的信道。传统 RACH 假设网络拓扑固定，卫星网络的快速变化导致其失效。  
> - **CVaR**：金融领域的“在最坏 5% 情况下的平均损失”。这里把“损失”换成“速率”，用来保证最差用户的服务质量。  
> - **低分辨率 ADC/DAC**：把模拟信号转为数字时只用几位（2–3 bit）而不是 10‑12 bit，可显著降低功耗，但会引入量化噪声。  

---

### 2. 代表性工作详细解读  

#### 2.1  **Joint User Scheduling and Beamforming Design for Multi‑user MISO Downlink Systems**【①】  

- **研究问题**：传统文献把“用户调度（User Scheduling）”和“波束成形（Beamforming）”分开优化；本稿统一考虑，目标是 **最大化被调度用户数**（即集合基数最大化），属于非凸、离散+连续混合优化。  
- **技术路线**  
  1. **SCA‑USBF**：利用 **Successive Convex Approximation** 将原始非凸目标在每一次迭代中线性化为可解的凸子问题；通过交替优化离散调度变量和连续波束向量，获得局部最优解。  
  2. **J‑USBF**（Graph Neural Network‑based）：将 **用户调度网络 + 功率分配网络** 与 **波束成形闭式解** 结合，使用 **图神经网络** 学习调度 + 功率映射；训练后只需一次前向传播即可得到近似最优解。  
- **实验与结论**  
  - 在多种信道模型（Rayleigh、Rician）下，J‑USBF 与 SCA‑USBF 的性能相差无几，却 **计算速度提升数十倍**。  
  - J‑USBF 在 **动态网络（用户/基站位置变化）** 中仍保持良好 **泛化能力**。  

#### 2.2  **Learning Emergent Random Access Protocol for LEO Satellite Networks**【②】  

- **背景**：低轨道（LEO）卫星星座拥有 **几万颗卫星**、**时变拓扑**，导致传统基于固定地面网络的 **RACH** 不适用。  
- **核心创新**  
  - **eRACH**（Emergent Random Access Channel）是一种 **无中心、无额外信令的 grant‑free** 随机接入方案。  
  - 采用 **Multi‑Agent Deep Reinforcement Learning (MADRL)**：每个用户视作独立智能体，在不合作的情况下通过与环境交互学习何时、如何发送访问请求。  
  - 利用 **已知的卫星轨道模式**（规律性）加速学习，避免了对全局网络状态的实时收集。  
- **性能提升**（仿真）  
  - **平均吞吐量提升 54.6%**，  
  - **平均接入延迟降低约 2 倍**，  
  - **Jain 公平指数 0.989**，表明几乎所有用户的资源分配均衡。  

#### 2.3  **Introduction to Logical Entropy and its Relationship to Shannon Entropy**【③】  

- **目的**：为信息概念提供一种 **基于区分（distinctions）** 的度量——**Logical Entropy**，并展示它与经典 **Shannon Entropy** 的深层联系。  
- **主要概念**  
  - **Partition**（划分）把集合划分为若干 **块（block）**，**distinction (dit)** 指两元素落在不同块中。Logical entropy = **在两次独立抽样中得到 dit 的概率**。  
  - **Dit‑bit 变换**：通过非线性映射把 **logical entropy** 与 **Shannon entropy** 对应起来；因此所有传统信息量概念（joint、conditional、mutual）都有对应的 **logical** 版本。  
  - **量子推广**：定义 **Quantum Logical Entropy** 为对同一可观测量进行两次投影测量得到不同本征值的概率，进而自然导出 **von Neumann entropy**。  
- **意义**：为信息论提供了一套 **对称且可线性化** 的度量体系，可能在 **信息安全、机器学习的特征分布度量** 等新兴领域产生交叉应用。  

#### 2.4  **Fixed‑Gain AF Relaying for RF‑THz Wireless System over α‑κ‑μ Shadowed and α‑μ Channels**【④】  

- **系统模型**：上行 **RF**（传统低频）↔**THz**（极高频）混合链路，RF 端使用 **α‑κ‑μ Shadowed (α‑KMS)** 衰落模型，THz 端使用 **α‑μ** 衰落且考虑 **非零指向误差**（非理想天线对准）。  
- **分析贡献**  
  - 推导 **端到端 SNR** 的 **PDF / CDF**，结果以 **双变量 Fox’s H 函数** 表示，能够覆盖上述两类复杂衰落模型的联合统计特性。  
  - 基于该分布给出 **Outage Probability、Average BER、Ergodic Capacity** 的 **精确闭式表达式**，并在高 SNR 区域提供 **渐近分析**（指数衰减率、误码阶数）。  
- **对比实验**：与最近提出的 **Decode‑and‑Forward (DF)** 方案相比，**半盲增益的 AF** 在 **转发增益选择上更为简单**，且在相同硬件条件下 **实现更低的误码率**。  

#### 2.5  **Learning to Broadcast for Ultra‑Reliable Communication with Differential Quality of Service via the Conditional Value at Risk**【⑤】  

- **问题定位**：传统的 **outage‑rate** 只关注平均性能，忽视 **最差用户** 的体验；在 **超可靠（Ultra‑Reliable）** 场景（如工业控制、远程手术）中，这部分用户的可靠性至关重要。  
- **核心方法**  
  1. 引入 **CVaR Rate**：对 **最差 α%（如 5%）用户** 的 **期望速率** 进行优化，等价于在“风险”视角下最大化最差用户的服务。  
  2. 采用 **Layered Division Multiplexing (LDM)**：在同一频带上发送 **多层信号**，不同层对应不同 **QoS**（如高层面向大多数用户，低层专为极差用户保底）。  
  3. **数据驱动的层分配**：在部署阶段收集 **信道样本**，使用 **镜像下降（Mirror‑Descent）** 进行层功率优化；给出 **泛化误差上界**，说明随 **样本量** 增加最优解逼近“已知分布”情况下的性能。  
  4. **Meta‑learning**：通过在多个部署环境上预训练模型，显著 **降低单次部署所需样本量**（即 **样本复杂度**）。  
- **实验结果**  
  - 当样本量足够大时，CVaR 率接近理想 **已知分布** 情形，且 **LDM** 能在 **小数据集** 下仍提升光谱效率。  
  - Meta‑learning 将所需样本数量 **削减约 40%**，对实际系统部署成本意义重大。  

#### 2.6  **Low‑Resolution Massive MIMO Under Hardware Power Consumption Constraints**【⑥】  

- **研究设定**：在 **硬件功耗约束**（ADC/DAC + RF 链路）下，探讨 **天线数、量化位宽、信号带宽** 三者的权衡关系。  
- **理论工具**  
  - 采用 **Bussgang 分解** 把低分辨率 ADC/DAC 的非线性量化噪声建模为 **线性增益 + 高斯等效噪声**，从而得到 **上行/下行可达的 Ergodic Sum‑Rate** 表达式。  
- **关键结论**  
  - 在相同功耗预算下，**“多天线 + 极低分辨率（2–3 bit）”** 的配置能够 **显著提升总体吞吐**，优于少天线高分辨率方案。  
  - 通过 **数值仿真** 表明，随着天线数目从 64 增至 256，系统整体速率提升约 **1.8‑2.1 倍**，而每根天线的功耗仅增长微乎其微。  

#### 2.7  **MIMO Networks with One‑Bit ADCs: Receiver Design and Communication Strategies**【⑦】  

- **背景**：在 **毫米波 / 大规模 MIMO** 中，使用 **高分辨率 ADC** 会导致巨大的功耗与热设计难题，**一比特 ADC** 成为极具吸引力的低功耗选项。  
- **创新接收机结构**  
  1. **Hybrid Receiver + Delay Elements**：在模拟域加入 **线性组合器** 与 **可变时延单元**，形成 **时空混合**；随后仅使用 **一比特 ADC** 进行数字化。  
  2. 提出 **两类新接收机**（基于 **延迟-组合** 与 **仅组合**）并给出 **硬件实现示意**。  
- **信息论分析**  
  - 通过 **高 SNR 渐近** 证明，在 **相同数量的一比特 ADC** 前提下，这两类接收机 **能够达到所有可能方案的最大速率**（即 **rate‑optimal**）。  
  - 对 **单用户、上行多用户、下行多用户** 三类 MIMO 场景
