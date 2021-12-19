# 2021-12-15 · cs.IT · Part 1/1

> 论文数：7 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑12‑15 cs.IT 每日研究动态报告  

**文献来源**：本日共计 7 篇论文（标题+摘要），全部来自 arXiv cs.IT 分类。  

**总体概览**  
本日的论文聚焦于三个相互交叉的技术前沿：

1. **可重构智能表面（Reconfigurable Intelligent Surface, RIS）在 6G 通信中的新用法**——包括全双工 MIMO 干扰消除与极化调制两条主线。  
2. **信息论与编码理论的深化**——涵盖面向神经系统的非对称二进制码、张量码及其不变量、以及针对 Wiretap 信道的确定性源序列编码。  
3. **鲁棒信道估计与分布式滤波**——提出基于最大相关性准则（MCC）的混合‑LMS 算法，以及在带宽受限网络中的信息加权共识滤波（ICF）。

下面按照“热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势”四层结构，对每个方向进行详尽解读，并在每篇论文后给出关键贡献、技术要点以及可能的应用场景。

---

## 一、热点方向一：RIS 在 6G 通信系统中的创新驱动  

### 1.1 代表性工作概览  

| 编号 | 论文标题 | 关键技术 | 主要贡献 |
|------|----------|----------|----------|
| **[1]** | *Reconfigurable Intelligent Surface‑Empowered Self‑Interference Cancellation for 6G Full‑Duplex MIMO Communication Systems* | RIS 辅助全双工 MIMO、相位阵列优化 | 提出 **RFIC（RIS‑empowered Full‑Duplex Interference Cancellation）** 方案；理论推导闭式相位移解；仿真显示比现有基准提升 **>50%** 的系统 sum‑rate。 |
| **[7]** | *Binary Polarization Shift Keying with Reconfigurable Intelligent Surfaces* | RIS 极化控制、二进制极化移频键控（B‑PSK） | 首次将 **RIS 极化调制** 用于 LOS 环境；提供两种实现路径（RIS 直接调制或预编码补偿），实现 **非相干解调** 或 **极化失配校正**。 |

### 1.2 新颖方法细节  

#### 1.2.1 RIS‑empowered Full‑Duplex Interference Cancellation (RFIC)  – 论文[1]  
- **系统模型**：在 RIS‑FD MIMO 系统中，发送端、接收端同时工作，导致严重的自干扰（Self‑Interference, SI）。  
- **优化目标**：在保证全局 QoS（质量‑服务）的前提下，最小化 RIS‑FD 系统整体干扰。  
- **技术实现**：通过 **相位移矩阵** 的闭式解，直接配置 RIS 元件的反射相位；分析了 RIS 元素数目与接收天线数对干扰抑制的影响。  
- **实验结果**：数值仿真显示，在相同的系统资源下，RFIC 相比传统干扰消除方案可提升 **50% 以上的 sum‑rate**，表明 RIS 对全双工系统的干扰抑制潜力巨大。  

#### 1.2.2 Binary Polarization Shift Keying (B‑PSK) with RIS – 论文[7]  
- **核心思想**：利用 RIS 的 **极化控制能力**（不仅仅是相位），将信息比特映射到反射波或复合通道的 **极化状态**（如水平/垂直或左/右旋圆极化）。  
- **两种实现路径**  
  1. **RIS 直接调制**：RIS 本身编码信息，接收端需进行 **极化失配校正**（polarization mismatch correction）。  
  2. **RIS 预编码**：RIS 对反射波进行预先相位与极化的组合编码，使得接收端能够 **非相干解调**（无需精确相位同步）。  
- **优势**：在 LOS（视距）环境中，极化维度相较于传统幅度/相位调制提供了 **额外的比特率提升**，且实现相对低复杂度。  

### 1.3 趋势与前景  

- **RIS 从增益提升向功能化转变**：从最初的“被动反射增强”逐步拓展到 **主动干扰消除、极化调制**，显示 RIS 正在向“智能信道重新塑形”平台演进。  
- **全双工与极化调制的协同潜力**：若将 RFIC 的相位优化与 B‑PSK 的极化控制联合设计，可能实现 **相位+极化双维度的空间复用**，进一步提升 6G 频谱效率。  
- **实现挑战**：两篇工作均基于 **理想化的相位/极化可调模型**，真实硬件（如有限分辨率的 RIS 单元、极化切换时延）仍需实验验证。  

---

## 二、热点方向二：信息论与编码理论的前沿探索  

### 2.1 代表性工作概览  

| 编号 | 论文标题 | 研究对象 | 核心贡献 |
|------|----------|----------|----------|
| **[2]** | *Optimal Combinatorial Neural Codes with Matched Metric δ<sub>r</sub>* | 非对称二进制 **Combinatorial Neural (CN) Codes** 与度量 δ<sub>r</sub> | 证明 **最优 CN 码** 必然来源于传统 Hamming 最优码（完美码、MDS、Plotkin‑边界码）；提供 **Bent‑function** 构造方法，得到灵活的参数 (n, K, δ<sub>r</sub>)。 |
| **[4]** | *Encoding Individual Source Sequences for the Wiretap Channel* | **Wiretap 信道** 中的确定性源序列（individual sequence） | 给出 **可靠且安全传输的必要条件**（带宽扩展因子、密钥容量、有限状态机规模等）；展示 **Lempel‑Ziv 压缩 + 好的信道编码** 可实现该下界；进一步给出 **随机比特需求的下界**。 |
| **[5]** | *Tensor Codes and their Invariants* | **张量码**（Tensor codes）及其 **anticode**、**generalized tensor binomial moments** | 系统化描述张量码的四类 **anticode**；定义 **i‑tensor BMD** 极端码并给出 **MacWilliams identities**；建立 **张量二项矩与权重分布** 的双射关系。 |

### 2.2 新颖方法与技术要点  

#### 2.2.1 最优组合神经码 (CN Code) 与匹配度量 δ<sub>r</sub> – 论文[2]  
- **背景**：在理论神经科学中，**非对称二进制码** 用于描述神经元的激活模式；传统的 Hamming 距离不适用于 **asymmetric discrepancy** δ<sub>r</sub>。  
- **主要发现**：当 **r → 1**（度量趋向对称）时，若一个二进制码在 δ<sub>r</sub> 下达到 Hamming、Singleton 或 Plotkin 界，则它在 Hamming 距离下也同样达到相应界。这一等价性表明 **所有 δ<sub>r</sub> 最优 CN 码** 可以通过 **已有的 Hamming 最优码**（如完美码、MDS、Plotkin‑边界码）直接获得。  
- **构造技巧**：利用 **Bent 函数**（具备最大非线性的布尔函数）生产出 **参数灵活** 的 CN 码，使得 (n, K, δ<sub>r</sub>(C)) 可以在不同需求之间自由取舍。  

#### 2.2.2 Wiretap 信道下的确定性序列编码 – 论文[4]  
- **系统设定**：源序列为 **确定性（individual）**，而编码器、解码器受限于 **有限状态机（FSM）** 的结构；信道为 **退化的 Wiretap 信道**，即合法接收方比窃听方拥有更好信道质量。  
- **必要条件（下界）**：给出了 **最小带宽扩展因子**（source bits → channel uses）的 **converse bound**，该下界由 **源序列、FSM 状态数、系统的 secrecy capacity** 等共同决定。  
- **实现方案**：采用 **Lempel‑Ziv 压缩**（无损压缩的经典算法）随后接上 **优秀的线性信道码**（如 LDPC、Polar），即可在理论上 **逼近该下界**，实现既可靠又保密的通信。  
- **随机位需求**：在满足安全约束的前提下，计算出 **本地随机比特的最小必需速率**，并证明该速率同样可以通过上述压缩‑编码方案达成。  
- **扩展**：进一步考虑 **合法接收端拥有侧信息序列**（可能与源序列相关）以及该侧信息的噪声泄露给窃听者的情形，得到相应的 **通用化边界**。  

#### 2.2.3 张量码与不变量 – 论文[5]  
- **概念扩展**：Roth（1991）将 **rank‑metric 码** 推广到 **r‑tensor**（多维数组）上，形成 **tensor codes**，距离函数为 **tensor rank**。  
- **Anticode 体系**：定义四类 **tensor anticodes**（完美空间的子类），每类对应一种 **结构约束**（如张量秩为 1 的生成空间）。通过研究这些 anticodes，可抽取 **码的结构信息**。  
- **新不变量**：提出 **generalized tensor binomial moments** 与 **generalized tensor weight distribution**，并证明两者之间存在 **bijection（一一对应）**。  
- **极端码概念**：基于上述不变量，定义 **i‑tensor BMD (Bound‑Meeting‑Design) 码**——在某个不等式（由 binomial moments 推导）上达到极限的码。  
- **MacWilliams 恒等式**：给出 **generalized tensor binomial moments** 在码与其对偶码之间的 **MacWilliams relation**，为从对偶视角分析张量码提供工具。  

### 2.3 趋势与前景  

- **交叉学科的编码思路**：从 **神经科学** → **信息论** → **多维代数**，三个方向都在探索 **非传统距离度量**（δ<sub>r</sub>、tensor rank）对码的性质影响，预示着 **“度量导向编码”** 将成为后续研究热点。  
- **理论极限的可构造性**：论文[2] 通过 **Bent 函数**、论文[4] 通过 **Lempel‑Ziv + 好码**、论文[5] 通过 **anticode 分类**，都在把 **抽象上界** 具体化为 **可实现的构造**，说明 **理论—实现闭环** 正在加速。  
- **安全编码的细粒度资源评估**：[4] 明确了 **本地随机比特率** 的下界，为 **资源受限（IoT、嵌入式）** 环境下的 **安全通信协议设计** 提供了量化依据。  

---

## 三、热点方向三：鲁棒信道估计与分布式协同滤波  

### 3.1 代表性工作概览  

| 编号 | 论文标题 | 关键技术 | 主要贡献 |
|------|----------|----------|----------|
| **[3]** | *Channel Parameter Estimation in the Presence of Phase Noise Based on Maximum Correntropy Criterion* | **Maximum Correntropy Criterion (MCC)**、混合 **MSE‑MCC LMS** | 用信息论学习（ITL）方法处理相位噪声；提出 **MCC‑LMS** 与 **MSE‑MCC 混合‑LMS**，提升收敛速度并强化稳态鲁棒性。 |
| **[6]** | *Information‑Weighted Consensus Filter with Partial Information Exchange* | **信息加权共识滤波 (ICF)**、**部分信息交换**、与 **集中 Kalman Filter (CKF)** 的等价性 | 通过 **条目选择矩阵** 只传输重要信息，实现带宽压缩；理论证明误差动力学稳定并收敛至 CKF；仿真验证了带宽‑效率与估计精度的平衡。 |

### 3.2 新颖方法与技术细节  

#### 3.2.1 基于 MCC 的相位噪声信道估计 – 论文[3]  
- **问题定位**：在 **AWGN 信道** 中，发送信号受到 **振荡器相位噪声**（导致功率谱在 Dirac δ 周围扩散），传统的 **LMS** 或 **MSE** 估计因噪声的非高斯特性而失效。  
- **信息论学习（ITL）视角**：采用 **Maximum Correntropy Criterion (MCC)**，其核心是 **核函数**（如高斯核）对误差进行加权，从而对 **重噪声、非高斯分布** 更具鲁棒性。  
- **算法创新**：  
  1. **MCC‑LMS**：直接将 MCC 作为代价函数对 LMS 更新式作核化处理，显著提升 **稳态误差** 抗噪能力。  
  2. **混合‑LMS**：在代价函数中线性组合 **MSE** 与 **MCC**（系数可调），在保持 **快速收敛**（MSE 的优势）的同时，获得 **MCC 的鲁棒性**。  
- **实验验证**：虽然摘要未列出数值，但通过对比 “传统 LMS 与 MSE‑LMS” 可推断 **收敛速度提升** 与 **稳态误差降低**。  

#### 3.2.2 部分信息交换的 Information‑Weighted Consensus Filter – 论文[6]  
- **系统模型**：多传感器网络，每个节点拥有局部测量，需在 **带宽受限** 环境下实现 **全局状态估计**。  
- **核心思想**：  
  - 引入 **条目选择矩阵（entry selection matrix）**，在每次共识迭代中只发送 **信息加权后** 的子向量（而非完整的状态向量）。  
  - 在每个节点内部，将 **本地信息** 与 **邻居的部分信息** 进行 **加权平均**，形成 **信息加权共识**（Information‑Weighted Consensus）。  
- **理论贡献**：  
  - 证明 **估计误差动态** 是 **指数稳定** 的；  
  - 通过 **平均共识** 的性质，严谨展示该分布式滤波器的 **极限行为** 与 **集中 Kalman Filter (CKF)** 完全等价。  
- **实验**：仿真验证在 **信号带宽削减**（仅传输选中条目）情况下，仍能保持与 CKF 相当的 **均方根误差 (RMSE)**。  

### 3.3 趋势与前景  

- **核化学习在通信中的落地**：MCC 已在 **图像、语音** 等领域用于鲁棒学习，本文[3] 将其首次引入 **相位噪声信道估计**，展示了 **信息论学习** 与 **传统自适应滤波** 的自然融合。后续可进一步探索 **核宽度自适应**、**多
