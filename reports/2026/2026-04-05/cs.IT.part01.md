# 2026-04-05 · cs.IT · Part 1/1

> 论文数：11 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2026‑04‑05 cs.IT 每日研究动态报告  
**栏目：信息技术（Information Technology）**  
**共计 11 篇论文**（第 1/1 部分）

---

### 一、热点方向概览  

| 方向 | 关键技术/概念 | 代表性论文（编号） | 研究动机 |
|------|--------------|-------------------|----------|
| **大规模多用户无线接入与信号处理** | 多接入 Gaussian MAC、Cell‑free MIMO、Out‑of‑Cluster 干扰、AirComp/Out‑of‑Air Computation | 1、10、11 | 随着 6G 与车联网的快速发展，系统中活跃用户数量呈线性增长，传统的单用户或小规模多用户假设已难以满足容量与可靠性需求。 |
| **近场/大阵列信道估计与集成感知通信（ISAC）** | 超大规模天线阵（ELAA）、Channel Knowledge Map (CKM)、Virtual Object Map (VOM) | 4 | 需要在高频、近场条件下利用环境信息提升信道估计精度，支撑高频段（FR3）与 ISAC 统一的定位/通信需求。 |
| **面向车联网 (V2X) 的可靠性与自适应编码** | CRC、QC‑LDPC、Contextual Bandit、学习驱动的物理层适配 | 9 | V2X 对误码检测极为敏感，特别在短报文与高速移动环境中，传统固定配置难以兼顾检测率与吞吐。 |
| **语义通信与多用户协同生成** | Diffusion model、TDMA 协作、噪声‑扩散耦合 | 5 | 语义通信强调“意义”而非比特，如何在多用户共享无线信道中把信道噪声转为生成模型的噪声成为新突破口。 |
| **编码理论与硬件实现新算法** | Quasi‑Belief Propagation (Quasi‑BP)、BCH、EXIT 图、Polycyclic 码 | 6、2 | 在高可靠性、低功耗需求的场景下，提升传统代数码（BCH、Polycyclic）的解码性能与实现效率。 |
| **离散调制与干扰处理的容量逼近** | i.i.d. 离散输入、Treat‑Interference‑as‑Noise (TIN) | 7 | 探讨非高斯离散星座在广播信道中的潜在优势，挑战传统“高斯最优”观念。 |
| **隐私保护与能源共享的通信协同** | 差分隐私、OTA MIMO 聚合、协同优化 | 8 | 随着 DER（分布式能源资源）和 prosumer（产消一体）模式兴起，如何在无线聚合中兼顾数据隐私与协调效率成为关键。 |
| **新频段（FR3）在高层城市车联网中的传播特性** | 上中频（7.125‑24.25 GHz）Ray‑tracing、阵列增益、SNR / SINR 对比 | 3 | 6G 前沿频段 FR3 兼具宽带与较好穿透，需在高楼密集的城市环境下验证其相对 mmWave 的优势。 |

> **总体趋势**：  
> 1. **从“码率‑容量”向“信道认知‑环境感知”转变**——CKM、VOM、AirCPU 等方法把环境信息直接嵌入信号处理流程。  
> 2. **把噪声当作资源**——CTD‑Diff 将信道噪声视作 diffusion 噪声，AirCPU 把无线叠加视作结构化源‑信道编码的投影。  
> 3. **跨层协同学习**——在 V2X、能源共享、AirComp 场景中，引入轻量级在线学习（Contextual Bandit、TDMA 协作）以适配高速、时变的无线环境。  
> 4. **离散星座与干扰管理的再评估**——在 GBC 中使用 PAM 与 TIN 达到常数逼近，提示离散调制在某些场景下仍有优势。  

---

### 二、代表性工作详解  

#### 1️⃣ 多接入 Gaussian 多用户信道的子集恢复  
**论文**：*Hemispherical Concentration Subset Recovery in Many‑Access Gaussian Multiple‑Access Channels*（编号 1）  

- **核心贡献**  
  - 证明当活跃用户数随码块长度线性增长（\(K_a(n)=\beta n\)，\(0<\beta<2\)）时，所有被激活的码字几乎必然落在同一半球面内（hemispherical concentration）。  
  - 给出 **两阶段解码**：  
    1. **预过滤**：依据观测方向 \(\hat{\mathbf{u}}= \mathbf{Y}/\|\mathbf{Y}\|\) 构造一系列球帽 \(\{\hat{\mathcal{H}}_n\}\) 并把搜索空间压缩至半球。  
    2. **最大似然（ML）**：在压缩后的候选集合上做 ML 解码。  
  - 证明 **预过滤误差率随 \(n\to\infty\) 消失**；在第二阶段，错误概率呈指数衰减，指数为 \(P/4\)。  

- **技术特点**  
  - 采用几何概率工具（Hausdorff 距离收敛）解释高维球面上随机向量的集中现象。  
  - 将 **用户子集识别**（稀疏恢复）与 **极化几何** 结合，实现 **复杂度从指数到多项式** 的跃迁。  

- **实验/数值验证**  
  - 通过 Monte‑Carlo 仿真，验证当 \(\beta<1/4\) 时两阶段解码几乎无错误；超过该阈值解码失效，吻合理论上可靠区间。  

- **适用场景**  
  - 大规模物联网（IoT）接入、卫星上行、6G 大容量随机接入（massive random access）等。  

---

#### 2️⃣ 多环码（Polycyclic Codes）在复合环 \(\mathbb{F}_{p^m}[u]/\langle u^t\rangle\) 上的结构与计数  
**论文**：*On Polycyclic Codes over \(\frac{\mathbb{F}_{p^m}[u]}{\langle u^t \rangle}\) and their Cardinalities*（编号 2）  

- **核心贡献**  
  - 给出环同态 \(\phi: A \to B\)（\(ker(\phi)=\langle\pi\rangle\)）时，任意理想 \(I\subset A\) 的生成集结构：  
    \(I = \langle a_1,\dots,a_n\rangle + \pi (I:\pi)\)。  
  - 基于此构造 **\(\frac{\mathbb{F}_{p^m}[u]}{\langle u^t \rangle}[x]/\langle\omega(x)\rangle\)** 上的所有理想（即码）生成元。  
  - 对特例 \(\omega(x)=f(x)^{p^s}\)（\(f\) 为不可约多项式）给出**扭转理想**（torsion ideals）与 **扭转度**（torsional degree）的显式计算，尤其在 \(t=4\) 时提供完整公式。  
  - 通过扭转度求得 **码的基数（cardinality）**，即每个 polycyclic 码的码字数目。  

- **技术亮点**  
  - 将 **环论的分层结构** 与 **编码理论的生成矩阵** 对接，为构造和计数提供统一框架。  
  - 对 \(t=4\) 的细化处理展示了在高阶冗余（\(u^4=0\)）情况下的码结构丰富性。  

- **潜在应用**  
  - 适用于 **存储系统的纠错**（因为 \(\mathbb{F}_{p^m}[u]/\langle u^t\rangle\) 可视作“链式”冗余），以及 **网络编码** 中的多环码设计。  

---

#### 3️⃣ FR3 频段在高层城市 C‑V2B 链路的特性评估  
**论文**：*Characterization of FR3 Cellular Vehicle‑to‑Base Station Links in High‑Rise Urban Scenarios*（编号 3）  

- **核心贡献**  
  - 采用 **射线追踪（Ray‑Tracing）** 仿真平台，对 **上中频（FR3，7.125‑24.25 GHz）**、**sub‑6 GHz** 与 **mmWave** 三种频段的下行传播进行系统对比。  
  - 设计**等孔径天线阵列**（保持不同频段的天线总有效孔径相同），以公平比较阵列增益。  
  - 在 **无干扰** 与 **全干扰** 两大情境下评估 **SNR** 与 **SINR**：  
    - 无干扰时，FR3 在相同孔径下的 SNR **显著优于 mmWave**（路径损耗的指数衰减在 FR3 频段被抑制）。  
    - 全干扰情形下，FR3 对 **cell‑edge UE** 的 SINR 更高，说明 **阵列增益不足以弥补 mmWave 的极端路径损耗**。  

- **实验设置**  
  - 城市模型：高层建筑密集、道路宽度、玻璃幕墙材料等均使用真实城市数据库。  
  - 车辆速度：固定在 50 km/h，主要考察慢速移动对多径的影响。  

- **意义**  
  - 为 6G **上中频（FR3）** 在 **C‑V2B** 场景的频谱规划提供了量化依据，支持 **高容量+覆盖** 的双重需求。  

---

#### 4️⃣ 环境感知的近场信道估计（CKM + ISAC）  
**论文**：*Environment‑Aware Near‑Field Channel Estimation Leveraging CKM and ISAC*（编号 4）  

- **核心贡献**  
  - **提出** **Virtual Object Map (VOM)**：在 **Channel Knowledge Map (CKM)** 基础上，将环境中 **静态物体的虚拟映射**（位置、形状）存储为离散点集合，用以刻画 **主导多径分量（MPC）**。  
  - **设计** **感知‑辅助的信道训练协议**：  
    1. 基站在下行发送导频的同时，以 **单体回波（monostatic echo）** 捕获动目标（如行人、车辆）的实时位置信息。  
    2. UE 将收到的导频信号量化后回传，形成双向感知闭环。  
  - **联合估计**：基于 VOM 先验与动态目标的感知信息，对 **静态 MPC 系数** 与 **动态 MPC 系数** 同时进行最大后验（MAP）估计，得到 **近场信道**（即波前曲率不可忽略的情形）。  

- **实验结果**  
  - 与仅使用传统导频训练的基准相比，**信道估计误差下降 30%+**，**可实现率提升约 15%**。  
  - 在 **动态目标密集**（如拥堵路口）情况下仍保持稳健性，说明动态感知信息的加入显著提升了时变信道的适应性。  

- **适用场景**  
  - **ELAA（极大阵列）** 基站、**mmWave/FR3** 高频链路、**ISAC**（感知+通信）统一平台、**高精度定位** 与 **AR/VR** 低延迟服务。  

---

#### 5️⃣ 多用户协同扩散式语义通信（CTD‑Diff）  
**论文**：*CTD‑Diff: Cooperative Time‑Division Diffusion for Multi‑User Semantic Communication Systems*（编号 5）  

- **核心创新**  
  - 将 **信道噪声** 直接嵌入 **扩散模型（Diffusion Model）** 的 **前向噪声过程**，把噪声视作 **扩散噪声** 而非仅仅是误码源。  
  - 基于 **时分多址（TDMA）** 的 **多用户协作机制**：在一个时隙内，只有一名发射用户发送语义向量；其余 **空闲用户** 被动接收该信号并 **复制**（overhear），随后在后续时隙内作为 **语义协作者** 将相同的噪声化向量再次发送，实现 **冗余合作**。  
  - 接收端执行 **直接信号聚合**（Direct Signal Aggregation），把主动收到的信号与协作者的副本相加形成 **更高信噪比的噪声化语义表示**，再喂入 **逆扩散过程** 重建原始数据。  

- **性能表现**  
  - 在 **低 SNR（-10 dB）** 条件下，CTD‑Diff 相比传统点对点扩散模型的 **PSNR 提升约 4 dB**，且 **感知质量（LPIPS）** 下降约 25%。  
  - 多用户协作带来的 **信道噪声转化** 效应，使得 **信道误码率** 对最终语义质量的影响显著减弱。  

- **潜在应用**  
  - **低功耗 IoT** 场景、**极端噪声环境**（工业、地下），以及 **协作式多媒体传输**（AR 视频流、卫星遥感）等。  

---

#### 6️⃣ BCH 码的准置信传播（Quasi‑BP）及其优化  
**论文**：*Quasi‑BP for BCH Codes and its Optimization*（编号 6）  

- **核心贡献**  
  - **Quasi‑Belief Propagation (Quasi‑BP)**：在传统 BP 框架上 **显式引入**：  
    1. **噪声方差信息**（信道质量）  
    2. **循环（cyclic）结构**（BCH 循环码特性）  
    3 **冗余校验矩阵的冗余**（高密度 parity‑check）  
  - 使用 **散点 EXIT 图（Scattered EXIT）** 描述 **变量结点** 与 **校验结点** 之间的 **互信息增长**，并通过 **输入膨胀（input dilation）** 与 **合并（merging）** 操作促使 MI 快速逼近极限。  
  - **参数优化**：基于 **信息论极限**（mutual information trajectory）进行 **迭代次数、膨胀系数** 的搜索，得到在 **相同码率/块长** 条件下 **误码率（BER）接近 LDPC** 的效果。  

- **实验验证**  
  - 对 **(127, 64)**、**(255, 131)** 等不同码率、块长的 BCH 码进行 **Monte‑Carlo** 仿真，展示在 **Eb/N0=4 dB** 附近的 **BER** 与对应 **LDPC** 码相当，且收敛迭代次数仅为传统硬判决的 **1/3**。  

- **意义**  
  - 为 **高密度校验码**（如 BCH）在 **5G/6G** 的 **低时延、低功耗** 场景提供 **BP‑like** 的高效实现路径，打破传统 BP 只适用于稀疏 LDPC 的认知。  

---

#### 7️⃣ 高斯广播信道中离散输入 + TIN 的容量逼近  
**论文**：*On the Rate Region of I.I.D. Discrete Signaling and Treating Interference as Noise for the Gaussian Broadcast Channel*（编号 7）  

- **核心发现**  
  - 采用 **i.i.d. 离散星座（例如 PAM）** 进行 **超位置（superposition）编码**，在接收端直接 **Treat‑Interference‑as‑Noise (TIN)** 解码。  
  - 证明该 **离散‑TIN** 可实现的 **可达率区域** 与 **GBC 理论容量区域** 只相差一个 **常数（不随信道参数变化）**，即
