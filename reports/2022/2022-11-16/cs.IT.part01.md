# 2022-11-16 · cs.IT · Part 1/1

> 论文数：16 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑11‑16 cs.IT 每日研究动态报告**  
（共 16 篇论文，按研究主题归类并逐篇解读）

---

## 一、热点研究方向概览

| 方向 | 代表关键词 | 主要关注点 |
|------|------------|------------|
| **可重构智能表面（RIS / IRS / STAR‑RIS）** | RIS、IRS、STAR‑RIS、相位噪声、过时 CSI、保密传输、UR‑LLC、功率控制 | 通过在电磁波传播路径上嵌入可编程反射/透射单元，实现覆盖扩展、信号增强、功率节约以及安全/可靠性提升。 |
| **语义通信（Semantic Communications）** | DeepJSCC、Joint Source‑Channel Coding、语义‑比特混合、NOMA、OMA | 把“传输信息的意义”而非原始比特作为优化目标，结合深度学习实现低时延、低功耗的端到端编码。 |
| **低分辨率 ADC 与生成模型辅助的信道估计** | One‑bit ADC、Deep Generative Networks、BG‑GAMP、LOS/NLOS | 在毫米波/太赫兹大规模天线阵列下，利用深度生成模型提供先验，实现仅用 1‑bit 量化测量即可恢复信道。 |
| **确定性无线/超可靠低时延通信（URLLC）** | Deterministic Networks、UR‑LLC、定位误差、功率控制、时延抖动 | 探索物理层编码、MAC 层调度以及 RIS 辅助定位的联合设计，以满足工业、远程手术等苛刻的时延‑抖动需求。 |
| **高级编码、调制与多维信道利用** | Polar Codes、Multi‑Kernel Decoder、Witsenhausen Counterexample、Eigenwave Multiplexing、HOGMT、DPC、MIMO Capacity | 从信息论、控制论和信号处理多视角出发，提出能够在非平稳、非高斯或多用户场景下更高效利用信道的编码/调制方案。 |
| **其他新兴方向** | 金属被动反射器、室内定位、双盲去卷积（Radar‑Comm 共存） | 关注极低成本、低功耗的无线覆盖以及雷达‑通信融合的信号分离技术。 |

> **科普提示**  
> - **RIS/IRS/STAR‑RIS** 本质上是“可编程的金属墙”。它们通过调节每个小单元的相位，使入射波在空间中“重新聚焦”。  
> - **语义通信** 与传统的“先压缩后编码”不同，它直接让网络学习“哪些信息对任务重要”，从而在同样的比特预算下获得更好性能。  
> - **One‑bit ADC** 意味着每个天线只保留信号的正负符号（1 位），极大降低功耗，但也让信道估计变得极其困难。引入深度生成模型相当于在“极端噪声”中加入了有价值的先验知识。

---

## 二、代表性工作细分与逐篇解读  

### 1. 可重构智能表面（RIS/IRS/STAR‑RIS）系列

| 编号 | 核心贡献 | 方法特点 | 场景/实验 | 亮点与区别 |
|------|----------|----------|----------|------------|
| **[3] RIS‑THz Wireless Communication with Random Phase Noise and Misaligned Transceiver** | 首次对 **THz 频段 RIS** 在 **相位噪声 + 失准指向误差** 双重影响下进行严格统计分析。 | - 采用 **双 α‑μ 衰落** 与 **THz Pointing Error (TPE)** 叠加模型<br>- 用 **单变量 Fox’s function** 与 **多变量 Fox’s H‑function** 推导 **SNR** 的 PDF/CDF<br>- 给出 **outage probability** 与 **BER** 的精确及渐进式表达式 | 理论推导并通过数值仿真验证，多参数（α, μ, β）对 **diversity order** 的影响被系统化解释。 | 与以往仅考虑理想相位补偿的工作不同，展示了相位噪声对 **diversity order** 并不产生影响，系统性能主要受 **α‑μ** 衰落和 **β (TPE)** 控制。 |
| **[6] IRS‑Assistance with Outdated CSI: Element Subset Selection for secrecy performance enhancement** | 研究 **CSI 过期** 对 **IRS‑assisted 下行保密传输** 的影响，并提出 **子集选择 (ESS)** 方案提升 **Secrecy Outage Probability (SOP)**。 | - 假设 **BS‑IRS** 链路完美，**IRS‑User** 链路仅有过时 CSI<br>- 通过 **闭式表达式** 推导 SOP 随选取元素数目的变化<br>- 提出 **最优子集规模** 的计算公式 | 数值仿真显示，在 CSI 失真情况下，仅激活部分反射单元即可实现 **SOP** 最小化，且计算复杂度大幅降低。 | 与传统“全体激活”策略相比，**ESS** 能在 CSI 失效的现实环境中仍保持高保密性，且提供 **闭式最优子集大小**，便于实际部署。 |
| **[11] Secure SWIPT in the Multiuser STAR‑RIS Aided MISO Rate Splitting Downlink** | 将 **STAR‑RIS**（同时透射+反射） 与 **Rate‑Splitting Multiple Access (RSMA)** 结合，实现 **安全信息+能量传输** 的双重目标。 | - **STAR‑RIS** 支持 360° 覆盖，分别控制 **transmission** 与 **reflection** 系数<br>- **RSMA** 将每用户信息拆为 **common** 与 **private** 流<br>- 采用 **Sequential Parametric Convex Approximation (SPCA)** 求解 **最坏情况** **sum‑secrecy rate** 最大化问题 | 与 **OMA**、**NOMA** 对比，仿真表明在 **CSI 不完美**（对 UER）情况下，**RSMA+STAR‑RIS** 能显著提升保密速率和总体频谱效率。 | 首次在 **STAR‑RIS** 环境下引入 **RSMA** 与 **SWIPT**，展示了 **多维度 DoF**（空间、功率、信息/能量）的协同增益。 |
| **[12] Efficient URLLC with a Reconfigurable Intelligent Surface and Imperfect Device Tracking** | 研究 RIS 配置依赖 **定位误差** 时对 **UR‑LLC** 可靠性的影响，并给出 **保守的功率控制** 方法。 | - 基于定位误差推导 **outage probability 上界**<br>- 将该上界用于 **最小功率** 计算，确保所有位置不确定情况下均满足 **UR‑LLC** 延迟/可靠性约束<br>- 上界紧致，最优性差距仅 1.5‑4.5 dB | 实际数值验证了在 **定位不确定** 场景（如移动设备）下，所提 **功率控制** 能在 **毫秒级** 延迟限制内保持 **10⁻⁵** 级失包率。 | 与传统需要完整信道估计的 UR‑LLC 方案相比，直接利用 **位置** 信息并给出 **闭式功率下界**，显著降低了信道估计开销。 |

**共性与趋势**  
- **统计建模趋向严谨**：从 **Snell 定律**（[1]）到 **Fox‑function**（[3]）再到 **闭式 SOP**（[6]），研究者不断深化对 **非理想因素**（相位噪声、指向误差、CSI 过期）的数学描述。  
- **系统层面协同**：单纯的相位配置已不足够，**安全（[6]、[11]）**、**能量（[11]）**、**可靠性（[12]）** 等需求被统一进 **IRS/STAR‑RIS** 框架；**Rate‑splitting**、**子集选择** 等高级多授权方案成为关键实现手段。  
- **复杂度与可实现性**：多数工作提供 **闭式或准闭式** 解析式（[6]、[12]），为 **实时部署**（尤其是 UR‑LLC）奠定理论基础。

---

### 2. 语义通信（Semantic Communications）

| 编号 | 核心贡献 | 方法特点 | 场景/实验 | 亮点与区别 |
|------|----------|----------|----------|------------|
| **[4] Deep Joint Source‑Channel Coding for Semantic Communications** | 系统性综述 **DeepJSCC** 在 **语义通信** 中的最新进展，提出 **自适应结构** 并指出未来挑战。 | - 将 **编码器‑解码器** 设计为端到端的 **深度神经网络**，直接实现 **joint source‑channel coding**<br>- 支持 **可变信道条件**（SNR 自适应）<br>- 对比传统 **分离式**（压缩+信道编码）在 **低延迟、低功耗** 场景下的优势 | 通过仿真展示在 **AWGN、Rayleigh** 信道下，**DeepJSCC** 在 **PSNR**、**BLEU**（自然语言）等指标上均优于分离方案。 | 首次将 **语义通信** 与 **JSCC** 的深度学习实现进行系统化梳理，为后续研究提供统一框架。 |
| **[10] Semantic Communications in Multi‑user Wireless Networks** | 探索 **语义通信** 在 **多用户** 环境（OMA 与 NOMA）中的 **交互效应**，提出 **半 NOMA** 与 **机会式语义‑比特** 方案。 | - **半 NOMA**：在同一资源块中混合 **传统比特流** 与 **语义流**，兼容 OMA 与 NOMA<br>- **semantic‑versus‑bit rate region**：定义并求解 **语义率** 与 **比特率** 的联合可达边界<br>- **机会式**：依据用户信道质量动态切换语义/比特发送，缓解 **NOMA** 的 **early‑late** 速率差异 | 通过数值实验展示，**semi‑NOMA** 相比纯 NOMA 在 **语义误差**（如句子相似度）上提升 20%+，且系统吞吐保持不变。 | 首次从 **资源分配层面** 把 **语义** 与 **比特** 融合进 **NOMA** 框架，提供 **语义‑增强 NOMA** 的新思路。 |

**共性与趋势**  
- **端到端深度学习** 正成为语义通信的主流实现手段（[4]），而 **多用户资源调度**（[10]）则把它推向实际网络层面。  
- **自适应与混合**：对不同信道条件或用户需求，系统能够在 **语义** 与 **比特** 之间弹性切换，体现“信息必要性”而非“信息完整性”。  
- **评估指标多元化**：除了传统的 **误码率**、**吞吐**，语义准确度（BLEU、句子相似度）已成为核心评价标准。

---

### 3. 一位/低分辨率 ADC 与生成模型辅助的信道估计

| 编号 | 核心贡献 | 方法特点 | 场景/实验 | 亮点与区别 |
|------|----------|----------|----------|------------|
| **[2] One‑bit mmWave MIMO Channel Estimation using Deep Generative Networks** | 将 **深度生成模型（GAN/VAEs）** 作为 **先验**，在 **一位 ADC** 环境下恢复 **毫米波 MIMO** 信道。 | - 把信道估计表述为 **逆问题**：优化生成模型输入，使 **一位量化的导频测量** 与生成信道的相关性最大化（**相关损失**）<br>- **条件输入** 区分 **LOS/NLOS** 场景，实现单一模型兼容两类信道<br>- 与 **BG‑GAMP**（基于稀疏先验的近似消息传递）对比，显著降低 **归一化误差** | 在 **64×64** 天线阵列、不同 SNR 下的仿真表明，**Deep Generative Prior** 在 **LOS** 场景下误差降低约 30%，在 **NLOS** 场景保持相当水平。 | 首次将 **生成模型** 直接嵌入 **一位量化** 信道估计，突破了传统稀疏先验的局限，展示了 **模型驱动 + 数据驱动** 的混合潜力。 |

**趋势**  
- **先验模型升级**：从 **稀疏/高斯** 转向 **学习得到的生成分布**，为 **极度量化**（1‑bit）提供更丰富的结构信息。  
- **条件生成**（LOS/NLOS）证明同一网络可适配多种物理环境，降低部署成本。  

---

### 4. 确定性无线/超可靠低时延通信（Deterministic UR‑LLC）

| 编号 | 核心贡献 | 方法特点 | 场景/实验 | 亮点 |
|------|----------|----------|----------|------|
| **[9] How Far Are Wireless Networks from Being Truly Deterministic?** | 系统性回顾 **有线确定性网络**（如 TSN、DetNet），并对 **无线确定性** 的挑战与可能技术路线进行前瞻性分析。 | - 分层视角：**物理层编码/调制**、**MAC 层排程/资源分配**、**网络层时钟同步**<br>- 提出 **波形层**（如 **Pulse‑shaping**）和 **多天线波束追踪** 作为降低抖动的关键 | 以 **工业控制**、**远程手术** 为典型需求，指出 **时延抖动 < 10 µs** 仍是无线系统的“遥不可及”目标，需从硬件到协议全链路协同。 | 为后续 RIS‑辅助 UR‑LLC（[12]）提供理论背景，强调 **跨层联合设计** 是实现“真正确定性”不可或缺的路径。 |
| **[12] Efficient URLLC with a Reconfigurable Intelligent Surface and Imperfect Device Tracking** | 在 **UR‑LLC** 场景下，利用 **RIS** 与 **设备定位** 信息（而非完整信道估计）实现 **低功率可靠传输**。 | - 推导 **定位误差** 对 **SNR** 的上界影响，形成 **Outage Probability Upper Bound**<br>- 基于该上界的 **凸优化**，得到满足 **超可靠（10⁻⁵）** 与 **超低时延（≤ 1 ms）** 的 **最小发射功率**<br>- 上界紧致，实际仿真误差不超过 4.5 dB | 蒙特卡罗仿真验证，在定位误差不超过 0.5 m 时，系统功率仅比理想 CSI 情形高约 2 dB，仍满足 UR‑LLC 可靠性要求
