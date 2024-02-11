# 2024-02-07 · cs.IT · Part 1/1

> 论文数：9 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑02‑07 cs.IT 每日研究动态报告**  
（共 9 篇刊登在 arXiv 的最新论文）

---

## Ⅰ. 当日热点方向概览  

| 方向 | 涉及论文 | 核心议题 |
|------|----------|----------|
| **极化码与其解码/拼接** | 【1】、【8】 | 设计更优的外部极化码、提出面向极化码族的近似广义译码框架，以在误码率 / 未检测错误率之间取得更好权衡。 |
| **低复杂度多用户毫米波 / RIS‑NOMA** | 【2】 | 将可重构智能表面（RIS）与非正交多址（NOMA）结合，构建只使用全模拟（FA）射频链路的基站，重点优化 **总速率** 与 **能效**。 |
| **THz 通信的低分辨率 ADC 与空间过采样** | 【3】 | 在太赫兹（THz）SIMO 链路上探讨 1‑3 bit 量化器配合空间过采样的检测方案，分析何时低位宽 ADC 反而优于更高位宽。 |
| **分段插入/删除/编辑错误的纠错码** | 【4】 | 提出 **Marker+Codeword+Marker** 编码结构，使用 Varshamov‑Tenengolts（VT）码实现单段插入‑删除（insdel）或编辑（edit）错误的线性时间纠错。 |
| **大规模天线阵列的快速波束训练（IGAS）** | 【5】 | 通过 **Hashing Multi‑arm Beam (HMB)** 训练方案，把大规模平面阵列的指数级搜索压缩到对数级复杂度，实现 96% 以上的辨识精度。 |
| **标量格子实现向量广播信道容量** | 【6】 | 将 **dirty‑paper coding** 与 **ASK + probabilistic shaping** 结合，在每个标量子信道上使用大模数间隔，实现整个 **Gaussian Vector Broadcast Channel** 的容量点。 |
| **LDPC 解码的 XOR‑SAT 与 Margin Propagation** | 【7】 | 把 LDPC 解码视为 XOR‑SAT，利用 **log‑sum‑exp** 逼近形成软判决位翻转（Bit‑Flipping）规则，并用 **Margin Propagation** 降至无需乘法的低复杂度实现。 |
| **基于分组错误的物理层安全密钥生成** | 【9】 | 利用无线链路的自然分组错误（packet error）生成信息论安全密钥，结合 LTE 的 ARQ 机制，给出可在高层编程接口上获取错误信息的实现细节。 |

> **科普提示**：上述方向大都围绕“**硬件约束 → 编码/检测/优化**”展开，即在受限的硬件资源（低分辨率 ADC、单射频链路、有限天线阵）下通过算法创新提升系统的可靠性、吞吐或安全性。

---

## Ⅱ. 代表性工作与详细解读  

### 1. 极化码及其拼接/广义译码  
| 论文 | 创新点 | 方法概览 | 实验/结果 |
|------|--------|----------|-----------|
| **[1] Outer Code Designs for Augmented and Local‑Global Polar Code Architectures** | - 首次针对 **augmented polar** 与 **local‑global polar** 两类拼接结构提出外部极化码的系统化设计。<br>- 两种构造：**Stopping Set (SS) Construction** 与 **Non‑stationary Density Evolution (NDE) Construction**。 | - **SS** 通过分析极化过程的停止集合，保证外码在特定位置能够捕获错误传播的极限。<br>- **NDE** 在每一步的密度演化中加入非平稳（位置相关）因素，使外码的信道软信息更贴合实际信道分布。 | 仿真表明：在相同码长、相同迭代次数下，SS 与 NDE 构造均明显超越传统 **Density Evolution (DE)** 与 **LLR Evolution** 方法的误码性能（约 0.3‑0.5 dB 增益）。 |
| **[8] Near‑Optimal Generalized Decoding of Polar‑like Codes** | - 提出 **Codebook Probability** 近似，利用一个**辅助分布**模拟 SC‑调度的解码动态。<br>- 兼容 **SC、SCL、SC‑Flip** 任意基于 SC 的译码器。<br>- 在 **dynamic frozen bits** 与 **dynamic RM** 码上实现显著 BLER 与 UER 双提升。 | - 将每一步的路径概率替换为 **codebook probability**，即在整体码本上做概率估计，从而实现 **近似最优的广义译码**（Generalized Decoding）。<br>- 通过 **Forney’s generalized decoding rule** 的近似形式进行优化，提供可调的 **误检率（UER）/块误码率（BLER）** 权衡曲线。 | - 在 **SCL (L=8)** 条件下，对比业界最优近似（如 **ML‑probability**, **Path Metric Approximation**），在同等复杂度下 BLER 下降约 15 %。<br>- **Dynamic RM** 码在 BLER 与 UER 均优于 **CRC‑concatenated polar**（约 0.6‑1 dB）。 |

**共性与差异**  
- 两篇均聚焦极化码的 **外层结构** 或 **译码准则**，旨在突破传统 SC/SCL 的性能瓶颈。  
- **[1]** 偏向 **码构造**（外码设计），通过 **密度演化** 和 **停止集合** 来提升拼接码的整体距离。<br>**[8]** 则聚焦 **译码规则**，在已有极化码上提供 **更灵活的误差权衡**，并可直接用于 **RM/动态冻结位** 等变体。  

### 2. RIS‑NOMA‑FA 低复杂度毫米波系统  
| 论文 | 创新点 | 方法概览 | 实验/结果 |
|------|--------|----------|-----------|
| **[2] RIS‑NOMA integrated low‑complexity transceiver architecture** | - 将 **Reconfigurable Intelligent Surface (RIS)** 与 **Non‑Orthogonal Multiple Access (NOMA)** 融合，使用 **Fully‑Analog (FA)** 基站射频链路，仅 1 条 RF‑chain。<br>- 在 **不完美 CSI** 条件下 jointly 优化 **发送波束、RIS 相位、功率分配**，目标为 **Sum Rate (SR)** 与 **Energy Efficiency (EE)**。 | - 采用 **Quadratic Transform** 将原始分式目标（SR、EE）化为等价的二次形式。<br>- **Successive Convex Approximation (SCA)** 处理最小速率约束。<br>- **Semi‑Definite Relaxation (SDR)** 用于RIS相位的单位幅度约束。<br>- **交替优化 (AO)** 在三个子问题之间迭代求解。 | - 在 **低 SNR**（≤ 0 dB）下，FA‑RIS‑NOMA 系统的 SR 超过全数字（FD）基站约 **1.2‑1.5 bit/s/Hz**。<br>- EE 在 **宽 SNR** 范围内均高出约 **30‑45 %**，且硬件成本仅为 FD 的 **1/6**。 |

**科普解释**：传统毫米波基站通常需要大量射频收发链路（RF‑chain）来实现多用户波束成形，成本高且功耗大。该工作通过在天线前端放置一个几乎不耗能的 **RIS**，并在基站仅保留一条模拟链路，借助 **NOMA** 的功率域复用，实现多用户的并行传输。通过数学技巧把“分式最大化”转化为易解的二次优化问题，使得整个系统即使在 **CSI（信道状态信息）不完美** 的情况下也能获得稳健的性能提升。

### 3. THz‑Band 检测与低分辨率 ADC  
| 论文 | 创新点 | 方法概览 | 实验/结果 |
|------|--------|----------|-----------|
| **[3] Detection Schemes with Low‑Resolution ADCs and Spatial Oversampling for Transmission with Higher‑Order Constellations in the THz Band** | - 系统评估 **1‑3 bit** ADC 与 **空间过采样**（SIMO）组合对 **16‑QAM/64‑QAM** 的影响。<br>- 给出 **最优检测** 与若干 **次优检测**（基于统计量的闭式解）算法。 | - 解析 **检测变量统计**，在 **任意量化分辨率** 下推导 **最大似然（ML）** 判决规则。<br>- 提出 **子最优** 检测：如 **线性检测 + 量化补偿**、**软阈值** 等。<br>- 通过 **Monte Carlo** 验证，并对 **LoS** 与 **实际室内 THz** 信道模型分别进行仿真。 | - 当 **SNR ≤ -5 dB** 时，1‑bit 量化的 **SER** 竟然优于 2‑bit、3‑bit（约 20‑30 % 下降），原因在于极化噪声被硬判决抑制。<br>- 对 **64‑QAM**，若使用 **3‑bit** 且 **空间过采样率 ≥ 4**，可实现比 **2‑bit且无过采样** 更低的 SER。<br>- 优化星座位置（非均匀 QAM）可将 **最小 SER** 降低约 **40 %**。 |

**科普解释**：THz 频段的高速通信受限于 ADC 的功耗与速度。本文证明：在极低的 SNR 环境下，**更粗的量化（1‑bit）** 反而可以把噪声“硬阈值化”，降低误判概率；而在更高 SNR 时，**空间过采样**（在同一时间捕获多个天线的信号）可以弥补量化带来的信息损失。作者还通过 **星座优化**（把信号点重新排布），进一步提升高阶调制的可靠性。

### 4. 分段 Insdel / Edit 错误的纠错码  
| 论文 | 创新点 | 方法概览 | 实验/结果 |
|------|--------|----------|-----------|
| **[4] Marker+Codeword+Marker: A Coding Structure for Segmented Single‑Insdel/-Edit Channels** | - 首个 **线性时间** 编码/译码方案，冗余仅 **log₂(n‑6)+7**（Insdel）或 **log₂(n‑9)+10**（Edit）比特。<br>- 采用 **Marker+Codeword+Marker** 结构，标记帮助定位段边界，正文使用 **VT 码** 纠正单次插入/删除。 | - **两个 Marker**（短固定序列）分别放置在段首段尾，精心挑选使得即使段内部出现单一次 Insdel，仍能通过 Marker 的 **同步失配** 定位错误位置。<br>- **VT 码**（Varshamov‑Tenengolts）提供对 **单次插入/删除** 的纠错能力。<br>- 对 **Edit** 错误（包含替换）进一步强化 Marker 与 VT 码的约束。 | - 在随机生成的分段信道上，与之前的 **segment‑based** 方案相比，错误纠正成功率提升 **≈ 18 %**，且 **编码/译码复杂度** 为 **O(n)**（线性），远优于多项式时间的传统方法。 |

**科普解释**：在实际存储或通信系统中，数据常被切分成固定长度的块（segment），但块的边界往往未知，一旦出现 **插入或删除** 错误，后续所有位都会错位。该工作通过在每段两端放置 **特殊标记**（如 “1010”），即使块内部出现一次错误，也能通过标记的错位快速定位错误段，然后使用已有的 **VT 码** 修正。因为冗余仅与段长的对数相关，几乎不增加传输负担。

### 5. IGAS（地‑空‑天）网络的哈希波束训练  
| 论文 | 创新点 | 方法概览 | 实验/结果 |
|------|--------|----------|-----------|
| **[5] Hashing Beam Training for Integrated Ground‑Air‑Space Wireless Networks** | - 引入 **Hashing Multi‑arm Beam (HMB)** 训练框架，将 **指数级** 的波束搜索压缩至 **对数级** 复杂度。<br>- 利用 **软决策 + 投票** 在多 AP（接入点）共同收发的叠加信号中提取最优波束。 | - 为 **Uniform Planar Array (UPA)** 设计 **单波束** 码本。<br>- 通过 **独立 hash 函数** 将单波束映射到 **多臂（multi‑arm）** 组合码本，每个 AP 同时发射对应的组合波束。<br>- 在用户端记录 **接收功率**，使用 **软阈值** 判决并进行 **多数投票**，最终得到最匹配的波束方向。 | - 与传统 ** exhaustive** 训练相比，仅使用 **≈ log₂(N)**（N 为波束总数）的训练时隙即可实现 **96.4 %** 的辨识准确率。<br>- 计算复杂度下降约 **90 %**，适用于 **大规模** UPA 与 **多平台（地/空/天）** 场景。 |

**科普解释**：在拥有上千根天线的大型阵列里，如果逐一扫全部方向（exhaustive），训练时间会非常长。作者使用 **哈希函数** 把大量方向“压缩”到少数的 **多臂组合波束** 中，同时让多个基站（AP）同步发射。用户只需比较收到的功率大小，就能在 **对数级** 的时间内找出最优波束，大幅降低了训练
