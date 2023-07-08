# 2023-07-03 · cs.IT · Part 1/1

> 论文数：8 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑07‑03  cs.IT 领域研究动态报告**  
（共 8 篇论文，涵盖无线安全/网络、信号恢复、误码控制与调制、以及编码/检测算法）

---

## 一、整体热点概览  

1. **智能反射面（IRS）与方向调制的结合** – 关注在物理层通过 **active IRS** 提升机密通信速率。  
2. **大规模天线系统中的公平调度** – 在 **cell‑free Massive MIMO** 环境下，研究 **用户中心化调度** 与 **信息中断概率** 的建模。  
3. **新型低复杂度检测/解码技术** – 包括 **OTFS** 交叉域迭代检测、**Reed‑Solomon (RS) 码** 的 FFT‑加速插值解码、以及 **多天线多用户接入** 的 **COMMA** 编码方案。  
4. **相位恢复与调制优化** – 研究 **多窗口 Gabor 帧** 的相位检索可注入性以及 **Viterbi‑Viterbi (V&V)** 载波相位估计在高阶星座中的几何整形。  
5. **非正交多接入（NOMA）与授予自由（grant‑free）传输** – 通过预配置的 **SNR 层级** 来提升 **信息新鲜度（Age‑of‑Information, AoI）**。  

> **核心趋势**：  
> - **跨层设计**（从硬件层面的 IRS、到信号层面的调制/相位恢复，再到系统层面的调度）正成为提升光谱效率与安全性的主流思路。  
> - **算法复杂度的降低**（FFT、低秩近似、MMV‑AMP、交叉域迭代）在实际系统实现中受到高度关注。  
> - **公平性/时延指标**（如 AoI、用户时均吞吐）逐渐取代单纯的 **吞吐率**，成为系统性能评估的关键维度。

---

## 二、方向划分与代表性工作  

### 1. 智能反射面 × 方向调制（物理层安全）  
**代表论文**：  
- **[1] Joint Power Allocation and Beamforming for Active IRS‑aided Directional Modulation Network**  

**核心贡献**  
- 首次在 **Directional Modulation (DM)** 网络中引入 **主动式 IRS（active IRS）**，并提出 **发射端‑IRS 之间的功率分配策略**，旨在克服被动 IRS 的“双衰落”损失。  
- 将 **最大化保密速率（SR）** 的非凸优化问题分解为 **功率分配（PA）系数、发射波束、接收波束、以及 IRS 反射波束** 四个子问题，交替迭代求解。  

**关键方法**  
| 方法 | 作用 | 备注 |
|------|------|------|
| **Successive Convex Approximation (SCA)** + **Schur complement** | 处理发射波束与 IRS 相位矩阵的非凸约束 | 形成 **Max‑SR‑SS** 高性能方案 |
| **Derivative‑based PA optimization** | 对功率分配进行闭式求导求解 | 提升收敛速度 |
| **Generalized Rayleigh‑Ritz theorem** | 推导最优接收波束 | 适用于任意天线数 |
| **Equal‑Amplitude Reflecting (EAR) + Majorization‑Minimization (MM)** | 低复杂度求解 IRS 幅度与相位 | 形成 **Max‑SR‑EM** |
| **Fractional Programming (FP) + SCA**（单天线接收） | 针对单天线 UE 的专门方案 **Max‑SR‑AO** | 进一步简化计算 |

**实验验证**  
- 在相同 IRS 功率约束下，三套方案均比 **固定功率分配 + 被动 IRS** 获得更高 SR。  
- 仿真展示 **Max‑SR‑SS** 在 SR 提升上最显著，**Max‑SR‑EM** 在复杂度上最具优势。

**科普解读**  
> 主动 IRS 能自行放大信号（相当于在镜子上加了放大器），而传统的被动 IRS 只能反射。通过让基站和 IRS 合理分配发射功率、共同设计波束方向，能够让合法接收方收到强信号的同时，削弱潜在窃听者的接收质量，从而提升通信的“保密速率”。

---

### 2. 大规模天线系统中的公平调度  
**代表论文**：  
- **[3] Fairness Scheduling in User‑Centric Cell‑Free Massive MIMO Wireless Networks**  

**核心贡献**  
- 将 **用户数量 $K_{\text{tot}}$ 远大于天线总数 $ML$** 的场景视作 **“负载饱和”**，强调 **动态用户调度** 而非一次性激活全部 UE。  
- 将公平调度目标形式化为 **网络效用函数（concave, componentwise non‑decreasing）** 的最大化，并以 **信息 outage 概率** 代替传统的 **ergodic rate** 来评价每个时隙的服务速率。  

**关键技术**  
| 步骤 | 方法 | 说明 |
|------|------|------|
| **冲突图建模** | 将具有强 **pilot 污染** 的用户在冲突图中相连，防止同一时隙调度 | 近似独立 CDF 假设的实现手段 |
| **自适应瞬时服务速率调度** | 根据每个 UE 即时的 **mutual information CDF** 估计其 outage 概率，动态决定是否调度 | 兼顾系统总体 SE 与用户公平 |
| **解耦假设** | 假设每 UE 的 instantaneous MI CDF 与其他 UE 解耦 | 将原本难解的多维概率问题简化为单用户问题 |

**实验结果**  
- 在 **$K_{\text{tot}} \gg ML$** 条件下，所提调度使 **系统接近最大谱效率**，同时实现 **用户时均吞吐率的公平分配**。  
- 方案对 **系统模型误差**（如路径损失、阴影衰落）具有鲁棒性，易于实际部署。

**科普解读**  
> 想象有 1000 台手机在一块区域，基站只有 200 根天线。如果一次性让全部手机同时发射，信号会相互干扰，整体吞吐率反而下降。该工作通过“谁该上场、谁该休息”的调度规则，让系统在每个时间片只让一部分手机活跃，并使用概率模型保证每个人长期的平均速率差不多，从而既提升总速率，又保证公平。

---

### 3. 低复杂度检测 / 解码算法  

| 论文 | 研究对象 | 创新点 | 复杂度/性能 |
|------|----------|--------|--------------|
| **[4] Efficient Interpolation‑Based Decoding of Reed‑Solomon Codes** | (n,k) RS 码 | 将 **FFT + 循环矩阵** 与 **消元理论** 融合，实现 **$O(t\log^2 t)$**（纠错数 $t$）与 **$O(n\log^2 n \log\log n)$**（任意有限域） | 与现有最优解持平，是已知参数下的 **最优渐进复杂度** |
| **[5] Reduced‑Complexity Cross‑Domain Iterative Detection for OTFS Modulation via Delay‑Doppler Decoupling** | OTFS 调制的接收端 | 发现 **时域有效信道** 中的 **延迟导致相邻时隙间干扰、Doppler 只产生相位**，提出 **分块 LMMSE 滤波 + 交叉域迭代** | 近似最优检测性能，复杂度显著低于直接矩阵求逆 |
| **[7] Coded Orthogonal Modulation for the Multi‑Antenna Multiple‑Access Channel** | 单发多收（$M$）天线的 MAC（包括 unsourced random access） | 采用 **外层 $q$‑元码 + 正交波形**，在接收端使用 **MMV‑AMP** 产生每用户的若干候选符号，再经单用户解码完成判决 | 相比线性 MUD + 高斯调制 **显著提升谱效率**，且可基于 **FFT**（使用 chirp 作为基函数）实现低时延、抗频偏/时偏 |
| **[8] Optimized Geometric Constellation Shaping for Wiener Phase Noise Channels with Viterbi‑Viterbi Carrier Phase Estimation** | 高阶 QAM 在 **Wiener 相位噪声** 环境下的接收 | 通过 **几何星座整形** 把原始星座点重新布置，以兼容 **V&V** 相位估计的假设，使其在 **更高阶调制**（超 16‑QAM）仍保持稳健 | 实验细节未在摘要中给出，但提供了可扩展的 V&V 方案 |

#### （1）RS 码的 FFT‑加速插值解码  
- **核心思路**：误差插值多项式在 **循环矩阵** 结构下可通过 **FFT** 快速乘法求解；利用 **消元理论**（Resultant）消除冗余变量，从而得到错误位置与幅值。  
- **意义**：在需要高速、低功耗的 **数据中心、卫星通信** 场景中，传统的 $O(t^2)$ 或 $O(n\log n)$ 解码已经成为瓶颈，本文提供了理论上最优的渐进复杂度。

#### （2）OTFS 交叉域迭代检测  
- **时域–延迟‑Doppler 分离**：延迟产生 **带限（band‑limited）** 干扰矩阵，仅影响相邻时隙；Doppler 只贡献 **相位因子**。  
- **实现步骤**：① 对时域矩阵进行 **小尺寸 LMMSE** 预过滤，抑制延迟引起的 ISI；② 在 **delay‑Doppler** 双域交替迭代，利用 **Fourier 对偶性** 逐步抵消 Doppler 相位误差。  
- **优势**：在保持 **误码率（BER）** 与 **最优 MAP 检测** 相当的前提下，计算复杂度从 $O(N^3)$ 降至 **线性或次线性**。

#### （3）COMMA：编码正交调制多址  
- **外层 $q$‑元码** 负责 **多用户干扰感知（inter‑user interference aware）**，将用户信息映射到 **$q$ 条正交基函数**（如离散余弦、chirp）。  
- **MMV‑AMP**：在多接收天线提供的 **多个测量向量** 中，利用近似消息传递估计每个用户的 **候选符号集合**（最多 $q$ 个），随后通过 **单用户外层译码** 消除残余不确定性。  
- **可扩展性**：使用 **chirp 序列** 作为正交基，使得接收端可通过 **FFT** 实现 **快速解调**，并对 **频偏/时偏** 有天然鲁棒性，特别适合 **unsourced random access**（如 IoT 大规模接入）。

#### （4）V&V 高阶星座整形  
- 传统 **Viterbi‑Viterbi** 相位估计在 **QPSK / 16‑QAM** 上假设相位噪声为 **Wiener 过程**，且 **星座点对称**。  
- 通过 **几何星座 shaping**（如非均匀距离、非等幅度排列），使得高阶调制（如 64‑QAM）在 **相位噪声** 环境下仍能满足 V&V 的相位恢复假设，从而提升 **误码性能**。  

---

### 4. 相位恢复与多窗口 Gabor 框架  

**代表论文**：  
- **[2] Injectivity of Multi‑window Gabor Phase Retrieval**  

**核心贡献**  
- 研究 **有限维信号** 在 **多窗口 Gabor 框架** 下的 **无相位测量（phaseless measurements）** 能否唯一确定原始信号（即 **injectivity**）。  
- 给出 **显式构造** 的 **无限族可相位恢复的多窗口 Gabor 框架**，并证明该框架所需的 **测量数仅随信号维度 $d$ 线性增长**，而非与 **环境维度** 成正比。  

**技术要点**  
- **多窗口 Gabor**：使用多个时间‑频率平移窗口，提高测量的 **冗余度** 与 **结构化特性**，适用于 **衍射成像、ptychography、音频处理**。  
- **注入性证明**：通过 **代数几何** 与 **线性代数** 分析，展示在该特定构造下，任意两不同信号的测量向量集合必不相同。  

**实验或数值验证**（摘要未给出细节，只说明理论贡献）  

**科普解读**  
> 想象我们只能看到光的强度（无相位信息），但要重建完整的图像。使用 **多窗口 Gabor** 方式进行采样，相当于在不同时间‑频率窗口里“拍多张照片”。作者证明，只要拍的照片数量足够（但不需要过多），就能唯一确定原始的光场或音频信号，从而大幅降低实验成本。

---

### 5. NOMA + Grant‑Free 传输的 SNR 预配置  

**代表论文**：  
- **[6] NOMA‑Assisted Grant‑Free Transmission: How to Design Pre‑Configured SNR Levels?**  

**核心贡献**  
- 在 **非正交多址（NOMA）** 与 **授予自由（grant‑free）** 结合的场景中，提出 **预先配置若干接收 SNR 层级**（相当于在频谱上划分若干 “功率区间”），让不同的用户各自占据一个层级进行 **并行传输**。  
- 系统性能评估指标为 **Age‑of‑Information (AoI)**，关注每条信息从产生到成功接收的时延。  

**设计方案与对比**  
- **不同 SNR 设计** 包括均匀分配、基于用户距离/功率预算的非均匀分配等。  
- 通过 **解析模型** 与 **Monte‑Carlo 仿真** 对比 NOMA 与传统 **正交多址（OMA）** 在 AoI 上的优势，证明 **NOMA 能显著降低平均 AoI**。  

**科普解读**  
> 在传统的无线接入中，每个用户需要先向基站申请（grant），导致排队等待。**Grant‑free** 让设备直接发送，但若同频同时发射会互相
