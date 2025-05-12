# 2025-05-08 · cs.IT · Part 1/1

> 论文数：8 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑05‑08 cs.IT 研究动态报告**  
（基于当日 arXiv 收录的 8 篇论文标题与摘要）

---

## 一、热点方向概览

| 方向 | 关联论文 | 研究动机与核心技术 |
|------|-----------|-------------------|
| **① 物理层安全与近场/可见光通信** | ①、⑤、⑥ | 通过 **Reconfigurable Intelligent Surface (RIS)**、**Rate‑Split Multiple Access (RSMA)**、**Non‑Orthogonal Multiple Access (NOMA)**、**ELAA（极大规模天线阵列）**、**人工噪声 (AN)** 等手段提升 **Secrecy Rate (SR)**、**Secrecy Energy Efficiency (SEE)**、**Secrecy Capacity**，并探索 **近场 (Near‑Field)** 与 **语义层安全** 的新型防护机制。 |
| **② 流体天线 (Fluid Antenna) 与分布式基带处理** | ②、④ | 利用 **Fluid Antenna Systems (FAS)** 的高自由度空间多样性，解决 **高维 CSI 估计** 与 **天线位置优化** 的计算瓶颈；提出 **去中心化 (Decentralized Baseband Processing, DBP)** 架构以及基于 **扩散模型 (Diffusion Model, DM)** 的快速通道估计方法。 |
| **③ 大规模 MIMO‑OFDM 通道获取** | ③、②（侧面） | 采用 **时间‑频率相位位移导频 (TF‑PSP)** 与 **张量模型 (Tensor‑Based IGA)**，在 **大用户数** 场景下实现 **低导频开销** 与 **高估计精度**。 |
| **④ 扩散模型在无线系统中的跨域应用** | ②、⑥ | 将 **Diffusion Model / DDPM / DDRM** 引入 **信道估计** 与 **安全语义通信**，实现 **高精度**、**高速** 与 **端到端的安全保密**。 |
| **⑤ 码理论与离散度量的理论进展** | ⑦ | 对 **线性码** 的 **k‑hash 距离** 进行上界推导，为 **零错误容量** 与 **列表译码** 提供新视角。 |
| **⑥ 时间序列分类的最优传输度量** | ⑧ | 以 **Optimal Transport** 为基础，提出 **低计算复杂度** 的相似度度量，旨在替代 **Dynamic Time Warping (DTW)** 在 **时间变形** 场景下的分类任务。 |

上述方向表现出 **算法与模型创新**（基因算法、扩散模型、张量几何、去中心化块坐标上升）与 **系统层面的安全/效率提升**（近场安全、可见光安全、流体天线）之间的强耦合趋势。

---

## 二、代表性工作详细拆解

### 1. RIS‑助力可见光通信（VLC）安全：RSMA vs NOMA  
**论文**：Max‑Min Secrecy Rate and Secrecy Energy Efficiency Optimization for RIS‑Aided VLC Systems: RSMA Versus NOMA  

- **核心贡献**  
  - 搭建 **VLC AP 功率分配 + RIS 关联 + RIS 元件方向角** 的 **混合整数非线性规划 (MINLP)** 框架，以 **最大化最小保密率 (SR)** 与 **最小保密能效 (SEE)** 为目标。  
  - 同时考察 **功率域 NOMA** 与 **率分割多址 (RSMA)** 两种多址方案的安全性能。  
  - 使用 **遗传算法 (GA)** 进行近似求解，克服 MINLP “无已知可行解法” 的难点。  

- **实验与结论**  
  - 在随机设备姿态、用户最小速率约束下，RSMA 在 **SR** 与 **SEE** 两项指标上均显著优于 NOMA。  
  - 研究了 **最小用户速率需求、RIS 元件数量、VLC AP 最大发射功率** 对安全性能的影响，提供了可操作的系统设计指南。  

- **技术亮点**  
  - 首次在 **RIS‑Aided VLC** 场景下引入 **RSMA**，并用 **GA** 解决高维混合优化。  
  - 考虑 **随机设备方向**，提升现实部署的鲁棒性。

---

### 2. 流体天线系统的快速信道估计  
**论文**：Accurate and Fast Channel Estimation for Fluid Antenna Systems with Diffusion Models  

- **核心贡献**  
  - 引入 **扩散模型 (Diffusion Model, DM)** 与 **简化 U‑Net** 结构，捕捉 **二维流体天线 (FAS) 信道的空间相关性**。  
  - 采用 **后验采样 (Posterior Sampling)** 通过 **去噪扩散恢复模型 (DDRM)** 从 **部分观测** 重建完整 CSI。  
  - 提出 **跳过采样 (Skipped Sampling)** 策略，仅更新子集潜变量，实现 **>20×** 推理加速，精度几乎不受影响。  

- **实验结果**  
  - 与最先进的 **压缩感知** 方法相比，估计误差显著降低，且计算时间提升超过 **20 倍**，证明在 **高维 FAS** 场景下的实用性。  

- **技术亮点**  
  - 首次将 **扩散模型** 用作 **隐式先验** 进行无线信道恢复，突破传统稀疏恢复的性能瓶颈。  
  - **离线无监督训练** 与 **在线快速采样** 的两阶段设计，使得模型易于迁移到不同频段或天线布局。

---

### 3. 大规模 MIMO‑OFDM 的时频相位位移导频 (TF‑PSP)  
**论文**：Massive MIMO‑OFDM Channel Acquisition with Time‑Frequency Phase‑Shifted Pilots  

- **核心贡献**  
  - 提出 **三束 (Triple‑Beam, TB)** 张量模型，将 **空间‑频率‑时间 (SFT)** 域信道分解为 **束矩阵 × TB‑域张量**。  
  - 设计 **TF‑PSP**：在同一时隙内在 **频域** 与 **时域** 同步发送不同相位的导频，实现 **多用户导频复用**。  
  - 开发 **基于信息几何 (Information Geometry, IGA)** 的张量估计方法，并给出 **低复杂度实现**。  

- **实验验证**  
  - 在 **大量用户 (UT)** 场景下，归一化均方误差 (NMSE) 相比现有方案 **降低 >8 dB**，且 **导频开销** 与 **计算复杂度** 均保持在可接受范围。  

- **技术亮点**  
  - **时频相位位移** 的创新导频设计，使得 **多用户干扰** 被自然抑制。  
  - 通过 **张量几何** 捕获信道在 **SFT** 三维结构，提升估计鲁棒性。

---

### 4. 流体天线辅助的多用户 MIMO 与去中心化基带处理  
**论文**：Fluid Antenna‑Assisted MU‑MIMO Systems with Decentralized Baseband Processing  

- **核心贡献**  
  - 在 **DBP (Decentralized Baseband Processing)** 架构下，将 **FA (Fluid Antenna) 阵列** 划分为若干 **簇**，实现 **并行处理**。  
  - 构建 **加权和速率 (Weighted Sum Rate, WSR)** 最大化问题，联合 **波束成形** 与 **FA 位置** 设计。  
  - 采用 **分块坐标上升 (Block Coordinate Ascent, BCA)**，结合 **矩阵分式规划 (Fractional Programming, FP)** 与 **主次极小化 (Majorization‑Minimization, MM)**，提出 **去中心化求解算法**。  

- **实验结果**  
  - 与传统 **集中式** 方案相比，计算时间 **降低 >70%**，且 **WSR** 损失可忽略不计。  

- **技术亮点**  
  - 首次将 **流体天线** 与 **去中心化基带** 结合，解决 **大规模 FA 位姿优化** 的计算阻塞。  
  - **BCA+FP+MM** 的复合求解框架在保持全局性能的前提下实现 **低通信/存储开销**。

---

### 5. 近场安全通信的动态预编码实现  
**论文**：Dynamic Precoding for Near‑Field Secure Communications: Implementation and Performance Analysis  

- **核心贡献**  
  - 针对 **ELAA (Extremely Large‑scale Antenna Array)** 在 **Near‑Field (NF)** 状态下的 **球面波特性**，提出 **动态混合波束成形 + 人工噪声 (AN)** 架构。  
  - 该方案不需要 **窃听者 CSI**，仍能在 **角度 + 距离** 两个维度上构造 **安全区 (Secrecy Zone)**。  
  - 对 **平均 SINR、可达率、Secrecy Capacity、Secrecy Outage Probability、Secrecy Zone Size** 等关键安全指标进行系统性分析。  

- **实验表现**  
  - 与 **Zero‑Forcing (ZF)**、**Weighted MMSE** 预编码相比，**速率容量提升约 20%**。  
  - 兼容任意调制方式与阵列配置，具有广泛的实际适配性。  

- **技术亮点**  
  - 首次利用 **近场球面波的额外自由度**，实现 **双维度安全控制**（角度+距离），突破传统 **远场** 安全方案只在角度上进行干扰的局限。  

---

### 6. 基于扩散模型的安全语义通信  
**论文**：Diffusion‑enabled Secure Semantic Communication Against Eavesdropping  

- **核心贡献**  
  - 首次在 **语义通信系统** 中引入 **人工噪声 (AN)**，并通过 **DDPM (Denoising Diffusion Probabilistic Model)** 完成 **加密模块** 与 **解密模块** 的可插拔设计。  
  - 两种场景：  
    1. **未知窃听者** – 使用 **人工高斯噪声 (AGN)**，通过 **深度确定性策略梯度 (DDPG)** 求解 **功率分配** 以最小化 **合法链路重建误差 + 非法链路互信息 + 输入失真** 的加权和。  
    2. **已知窃听者** – 采用 **对抗残差网络 (Adversarial Residual Network, ARN)** 生成 AN，目标改为 **降低窃听者的置信度**。  
  - 通过 **DDPM** 在解密端去除 **AN + 信道噪声**，恢复高质量语义信息。  

- **实验效果**  
  - 证明 **扩散‑enabled 加密模块** 能有效阻止 **语义层窃听**，而 **DDPM‑based 解密** 能在不显著牺牲合法链路质量的前提下恢复内容。  

- **技术亮点**  
  - 将 **生成式扩散模型** 迁移到 **语义层安全**，实现 **加密‑解密的端到端可训练**，并通过 **强化学习** 与 **对抗学习** 双管齐下优化功率/噪声策略。

---

### 7. 线性码的 $k$‑hash 距离上界  
**论文**：Bounds on $k$‑hash distances and rates of linear codes  

- **核心贡献**  
  - 对 **$\mathbb{F}_q^n$** 中满足 **任意 $k\le q$ 个码字在至少 $d_k$ 坐标上全异** 的线性码，给出 **速率上界**。  
  - 当 **$q=k=3$** 时，提供了 **更简洁的证明**，覆现了 **$d_3=1$** 的最先进结果，并对 **$d_3>1$** 给出新的界。  
  - 进一步讨论了 **离散记忆信道的零错误容量** 与 **列表译码** 的关联，指出若干开放问题。  

- **技术亮点**  
  - 通过 **组合编码理论** 与 **信息论** 的交叉手段，提供了 **更紧的界**，为后续 **码构造** 与 **容量分析** 奠定理论基础。

---

### 8. 基于最优传输的时间序列相似度度量  
**论文**：An Efficient Transport‑Based Dissimilarity Measure for Time Series Classification under Warping Distortions  

- **核心贡献**  
  - 从 **变形模型** 出发，形式化 **时间序列分类** 在 **理想条件** 下的解答：连续版 **1‑NN‑DTW** 能在 **仅有单一样本** 时完美分类。  
  - 提出 **基于 Optimal Transport (OT) 的新型不相似度量**，在理论上同样可解决上述问题，但 **计算复杂度显著低于 DTW**。  
  - 在 **模拟数据** 与 **真实数据** 上进行实验验证，显示在保持分类精度的同时 **运行时间大幅降低**。  

- **技术亮点**  
  - 将 **最优传输** 引入 **时间序列的扭曲对齐**，提供一种 **可解释且高效** 的替代方案，为资源受限场景（嵌入式、实时监控）提供实用工具。

---

## 三、新颖方法深度剖析

| 方法 | 创新点 | 适用场景 | 关键优势 |
|------|--------|----------|----------|
| **遗传算法 (GA) 求解 RIS‑VLC 安全 MINLP** | 将 **功率分配、RIS 关联、元件方向** 合并到单一混合整数非线性模型中，利用 GA 的 **探索‑利用** 能力获得高质量近似解 | RIS‑辅助手可见光系统，需兼顾 **SR/SEE** 与 **用户最小速率** | 可处理大规模决策变量，克服传统梯度法对离散变量的局限 |
| **扩散模型 + DDRM 的后验采样** | 将 **DM** 训练为 **隐式先验**，在 **部分观测** 条件下使用 **DDRM** 重建高维 CSI；**跳过采样** 进一步加速 | 高维 **Fluid Antenna**（端口数 >> RF 链路数）场景 | 估计误差显著降低，推理时间提升 20 倍，适合实时系统 |
| **TF‑PSP + TB‑张量 IGA** | **时频相位位移** 实现导频复用；**TB 张量模型** 将 SFT 信道结构化，配合 **信息几何** 迭代 | 大规模 **Massive MIMO‑OFDM**，用户数高、导频资源紧张 | NMSE 降 >8 dB，导频开销低，算法实现可并行化 |
| **去中心化 BCA + FP + MM** | 将 **FA 位置** 与 **波束成形** 问题分块，利用 **矩阵分式规划** 处理比例目标，**
