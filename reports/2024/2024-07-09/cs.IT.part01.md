# 2024-07-09 · cs.IT · Part 1/1

> 论文数：7 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑07‑09 cs.IT 每日研究动态报告**  
（共 7 篇论文，全部来源于 arXiv）

---

## 一、热点方向概览

1. **集成感知与通信（ISAC）+ 安全防护**  
   - *目标*：在同一无线资源上同时完成雷达/目标探测与信息传输，并通过波形设计、人工噪声等手段抑制非法监听。  
   - *核心技术*：波束成形（beamforming）、协作式人工噪声、重构式智能表面（RIS）以及 **Rate‑Splitting Multiple Access (RSMA)**。  

2. **可重构智能表面（RIS）及其衍生结构（STAR‑RIS）**  
   - *目标*：利用 RIS 对信号的相位、幅度进行灵活调控，实现“传输‑反射共存”、资源公平分配以及低功耗激活。  
   - *核心技术*：深度强化学习（DRL）自适应子面划分、收发自适应空间调制（ASM）、星形分区（sub‑surface）等。  

3. **波形与信号设计在 ISAC 中的底层理论**  
   - *目标*：从信息论/信号处理的角度评估不同调制方案（如 **CP‑OFDM**）在测距/定位中的旁瓣表现，或在波束设计中兼顾感知精度与窃听率。  
   - *核心方法*：半正定松弛（SDR）、序列秩约束放宽、自动关联函数（ACF）分析等。  

4. **通信约束下的机器学习（“目标导向通信”）**  
   - *目标*：在信息被压缩后传输的情形下，研究 **多项式回归** 的率–泛化误差（rate‑loss）权衡，并给出可实现的编码/解码 scheme。  

5. **MIMO 代码本（Codebook）结构优化**  
   - *目标*：剖析 3GPP 标准中使用的 **Kronecker‑product** 码本，发现并消除冗余的高空间频率分量，以提升天线阵列系统的有效波束利用率。  

---

## 二、代表性工作细化（按论文顺序）

### 1️⃣ 《Two Birds With One Stone: Beamforming Design for Target Sensing and Proactive Eavesdropping》
- **任务场景**：基站（BS）既要监测非法发射源的位置（Target Sensing, TS），又要主动窃听（Proactive Eavesdropping, PE）。  
- **核心贡献**  
  1. **单目标波束优化**：分别针对 “最大化窃听率” 与 “最小化 Cramér‑Rao Bound（CRB）” 设计发射波束图。  
  2. **联合优化模型**：提出三类加权问题——PE‑centric、TS‑centric 与归一化加权，以兼顾感知精度与窃听成功率。  
  3. **求解技术**：利用 **半正定松弛（SDR）** 与 **序列秩‑一约束放宽** 两步法，突破原始非凸问题的计算瓶颈。  
  4. **特殊情形**：分析当窃听信道比非法通信信道更强时的波形配置策略。  
- **实验验证**：数值仿真显示，在同一波形下即可实现高质量目标定位（CRB 降低）和可靠窃听（eavesdropping rate 增大），证明所提方案在资源受限系统中的实用性。  

> **科普解释**：想象基站像一个“多功能灯塔”，既发射光束照亮目标，又用同一束光制造“雾”。这雾（人工噪声）让非法接收者听不清，但合法接收者仍能解码，从而“一举两得”。  

---

### 2️⃣ 《Rate‑Loss Regions for Polynomial Regression with Side Information》
- **任务场景**：在 **Goal‑Oriented Communications** 框架下，源端压缩数据后通过无噪声信道发送，接收端利用 **side information**（如先验特征）进行 **Polynomial Regression**。  
- **核心贡献**  
  1. 给出 **asymptotic** （大块数据）和 **non‑asymptotic**（有限块）两种情形下的 **rate‑generalization‑error** 区域表达式。  
  2. 推导 **通信约束下的最优率‑失真（rate‑distortion）** 曲线，并证明其达到 **minimum generalization error**。  
  3. 分析 **回归误差 vs. 数据重构误差** 的权衡，展示在同一通信预算下，两者不可兼得的本质。  
- **实验**：基于合成数据与真实 UCI 回归数据集，验证所提 scheme 能够在给定比特率下实现最小化的预测误差，且表现优于直接先重构后回归的两阶段方案。  

> **科普解释**：把压缩后的信息送到远方的实验室，实验室利用已知的背景信息（比如天气、时间）来直接估计函数，而不是先还原完整数据再算模型。这样“少传多算”，可省掉不少通信费用。  

---

### 3️⃣ 《CP‑OFDM Achieves the Lowest Average Ranging Sidelobe Under QAM/PSK Constellations》
- **任务场景**：在 **Integrated Sensing and Communications (ISAC)** 中，用通信波形进行 **ranging（测距）** 时，旁瓣（sidelobe）水平直接影响目标检测的分辨率与误警率。  
- **核心贡献**  
  1. 建立 **通用框架**：把任意基于正交基（orthonormal signaling bases）且符号随机的通信波形映射到 **Periodic/ Aperiodic Auto‑Correlation Functions (P‑ACF / A‑ACF)** 上。  
  2. **理论证**：在含循环前缀（CP）的波形族中，**CP‑OFDM** 是唯一在 **QAM / PSK** 星座下能够全局最小化 **期望综合旁瓣水平（EISL）** 的波形；在不含 CP 的波形中，CP‑OFDM 仍是局部最优。  
  3. **数值仿真**：对比多种常见波形（如单载波、DFT‑spreading OFDM），结果显示 CP‑OFDM 在任何时延滞后上均保持最低旁瓣。  
- **意义**：为“通信优先的 ISAC” 场景提供了明确的波形选型指引，帮助系统设计者在不牺牲数据速率的前提下，获得最优的雷达测距性能。  

> **科普解释**：如果把测距比作“用声波探洞”，旁瓣相当于回声的杂音。研究表明，用传统的 **CP‑OFDM**（我们熟悉的 4G/5G 传输方式）发射的声波，产生的杂音最少，洞里看得更清楚。  

---

### 4️⃣ 《Enhancing Robustness and Security in ISAC Network Design: Leveraging Transmissive Reconfigurable Intelligent Surface with RSMA》
- **任务场景**：在 **ISAC 网络** 中，通过 **Transmissive RIS**（光透射型 RIS）实现时分双工的感知‑通信共享；采用 **Rate‑Splitting Multiple Access (RSMA)** 抵御信道不确定性和非法窃听。  
- **核心贡献**  
  1. **系统模型**：引入 **Transmissive RIS** 与 **RSMA** 的耦合设计，细化非法用户信道的误差上界并引入 **人工噪声** 作为公共流的一部分。  
  2. **优化目标**：最大化 **secrecy sum‑rate**（保密总速率）并约束 **secrecy outage probability**，同时兼顾 **Cramér‑Rao Bound**（感知精度）与 **energy efficiency**。  
  3. **算法创新**：采用 **Block‑Coordinate Descent (BCD)** + **Second‑Order Cone Programming (SOCP)**，并结合 **S‑procedure、Bernstein 不等式、Successive Convex Approximation (SCA)** 处理无限误差集导致的非凸约束。  
  4. **数值结果**：在多用户、信道不完美的仿真环境下，所提方案比传统单流/单波束方案提升了约 **30%** 的保密能效，且 CRB 下降显著。  
- **实验场景**：模拟城市微基站环境，考虑移动终端与多路径衍射，展示 RIS‑RSMA 联动在复杂环境下的鲁棒性。  

> **科普解释**：把 RIS 想成“可调的镜子”，既可以让光线直接透过去，也能把光线反射到别处。配合一种叫 **RSMA** 的“分层发射”技术，系统把重要信息藏进公共信号里，同时混入噪声来“迷惑”窃听者。  

---

### 5️⃣ 《Revealing the evanescent components in Kronecker‑product based codebooks: insights and implications》
- **任务场景**：3GPP 5G/6G 标准中，**Uniform Planar Array (UPA)** 使用 **Kronecker‑product** 生成的 **DFT** 码本（Type I/II）来索引波束。  
- **核心贡献**  
  1. **理论分析**：证明 Kronecker‑product 码本中必然出现 **高空间频率（evanescent）分量**，这些分量对应的波束指向 “前半球外” 或是极端倾斜角度，实际在无线传播中几乎不可达。  
  2. **仿真验证**：在标准化的 3D MIMO 环境下，这类冗余波束的使用会导致 **beamforming gain** 下降约 **2–5 dB**，且增加 CSI 反馈开销。  
  3. **建议**：提出 **codebook pruning**（剔除高频分量）与 **PMI 重映射** 的实现方案，确保只保留“有效”波束，从而提升系统吞吐和能效。  
- **影响**：为下一代 **3GPP** 码本标准提供了实证依据，提示未来可在规范中直接删除无用波束，减轻 UE 端反馈负担。  

> **科普解释**：想象阵列天线像是发射多支激光的灯塔，原本的码本把每支激光都列进去，但有几支事实上指向了 “空中” 甚至 “墙后”，根本没用。论文建议把这些“空射”激光删除，让灯塔只发有用光束。  

---

### 6️⃣ 《DRL‑AdaPart: DRL‑Driven Adaptive STAR‑RIS Partitioning for Fair and Frugal Resource Utilization》
- **任务场景**：在 **Simultaneously Transmitting and Reflecting RIS (STAR‑RIS)** 中，如何分配每个用户应使用的“传输‑反射”子面（subsurface）以实现 **公平高吞吐** 与 **能源节约**。  
- **核心贡献**  
  1. **变量设计**：引入 **subsurface assignment variable**，决定每位用户占用的 STAR‑RIS 元件数目。  
  2. **DRL 框架**：采用 **Deep Reinforcement Learning**（基于 **actor‑critic** 或 **DDPG**）联合优化 **相位移** 与 **子面分配**，并在奖励函数中加入 **penalty term** 用于惩罚不必要的激活元件。  
  3. **对比算法**：与 **Dinkelbach** 分数优化法以及 **混合 DRL‑heuristic** 方法进行对照，展示在收敛速度与最终吞吐率上的优势。  
  4. **实验结果**：在 **静态**（用户位置不变）和 **移动**（用户随时间变动）两类场景下，所提 DRL‑AdaPart 能在不降低速率的前提下分别关闭 **27 %** 与 **21 %** 的 RIS 元件，显著降低功耗。  
- **意义**：首次把 “资源懒惰激活” 机制引入 STAR‑RIS 的资源管理中，为绿色 6G 基站提供了可行的 AI‑driven 方案。  

> **科普解释**：把 STAR‑RIS 想成一张可变形的“光学网格”，每块小格子可以选择发光（transmit）或反光（reflect）。AI 学会只打开对用户真正有帮助的格子，其余关掉省电，类似于智能路灯系统只点亮需要照明的路段。  

---

### 7️⃣ 《RIS‑Assisted Received Adaptive Spatial Modulation for Wireless Communications》
- **任务场景**：在接收端利用 **RIS** 辅助的 **Adaptive Spatial Modulation (ASM)**，通过 **接收天线组合索引** 额外传输比特，实现 **更高的谱效率**。  
- **核心贡献**  
  1. **方案创新**：将 **RIS** 的可编程相位用于提升特定接收天线的 **Signal‑to‑Noise Ratio (SNR)**，并把 **天线组合索引** 作为 **额外信息位**（称为 **RASM**）。  
  2. **误码率（BER）分析**：推导闭式的 **BER** 表达式，验证在不同 **M‑ary QAM/PSK** 调制下，RASM 相比传统 ASM 能提升约 **1.5‑2 bits/s/Hz** 的谱效率，且误码性能仍在可接受范围。  
  3. **仿真验证**：对比基准的 **ASM** 与 **传统 SM**，在多路径 Rayleigh 环境中，RASM 在 **30 %** 的 SNR 区间内实现 **更低的 BER**；在 RIS 相位优化不完美的情况下仍保持优势。  
- **应用前景**：适用于 **物联网（IoT）** 端设备功耗受限、需要 **高效上行** 的场景，亦可在 mmWave/THz 频段的细粒度波束对齐中发挥作用。  

> **科普解释**：普通的空间调制像是“让灯泡亮或不亮”来表示 0/1；而 RASM 让 **多个灯泡一起亮/暗的组合** 也能携带信息，并利用 RIS 把光集中到这些灯泡上，使得接收端更容易分辨出这些组合。  

---

## 三、共性与差异分析

| 方向 | 共有技术/概念 | 代表性篇章 | 关键差异 |
|------|----------------|-----------|----------|
| **ISAC 与安全** | - 波束成形 (beamforming) <br> - 人工噪声 (AN) <br> - Cramér‑Rao Bound (CRB) <br> - 资源共享 (time‑division) | ① (PE + TS) <br> ④ (RIS + RSMA) | ①侧重 **单基站** 的波形共享；④引入 **Transmissive RIS** 与 **RSMA**，并在优化中显式考虑 **CSI 不确定性** 与 **能效**。 |
| **RIS / STAR‑RIS 资源管理** | - 相位调制 <br> - 子面划分 <br> - DRL 训练 <br> - 频谱/能效指标 | ⑥ (DRL‑AdaPart) <br> ⑦ (RASM) | ⑥重点在 **全局资源激
