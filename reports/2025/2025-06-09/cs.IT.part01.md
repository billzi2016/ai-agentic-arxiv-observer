# 2025-06-09 · cs.IT · Part 1/1

> 论文数：11 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑09 cs.IT 领域当日研究动态报告  
（共 11 篇论文，依据标题与摘要全文梳理，严格不增添未出现信息）

---

## 一、当日热点方向概览  

| 序号 | 研究主题 | 关联论文 |
|------|----------|----------|
| 1 | **柔性/可重构天线与 MIMO 系统** | [1] FA‑RSM、[4] Flexible MIMO、[10] Hybrid Beamforming for ISAC、[11] Learning‑based Scheduling |
| 2 | **人工智能驱动的无线/感知协同** | [3] Distributed Image Semantic Communication、[8] Learned Off‑Grid Imager、[10] AI‑enabled Beamforming、[11] ML‑based Scheduling |
| 3 | **纠错码理论的二维与突发错误模型** | [2] NMDS‑ECC、[5] Criss‑Cross Deletion Codes、[6] Partition‑Burst‑Deletion Codes、[9] Fixed‑Length‑Burst Levenshtein Ball |
| 4 | **分布式存储与私密检索的自适应容错** | [7] Adaptive PIR with Stragglers |
| 5 | **跨域方法论：从理论界限到实现** | 各方向均出现“理论界限/容量、冗余下界、优化框架”等共通手段 |

整体来看，**“硬件可柔性 + AI‑优化 + 信息论极限”。** 其中，MIMO/ISAC 场景通过可变天线、混合波束成形、机器学习调度实现了在有限 RF 链路、能耗、成本约束下的性能提升；而纠错码方向则聚焦 **二维/突发错误的最优冗余分析**，给出接近理论下界的构造与 O(n²) 解码复杂度；分布式语义通信和低空监测则展示 **深度模型（Swin‑Transformer、物理嵌入学习）** 与 **压缩感知** 的融合趋势。

---

## 二、详细论文分类与核心贡献  

### 1. 柔性天线、MIMO 与 ISAC（[1]、[4]、[10]、[11]）

| 论文 | 任务场景 | 核心技术 | 主要贡献 | 实验/评估 |
|------|----------|----------|----------|-----------|
| **[1] Fluid Antenna‑Empowered Receive Spatial Modulation** | 单用户无线链路，使用 **fluid antenna (FA)** 进行 **receive spatial modulation (RSM)** | - 多端口同时激活的 FA 设计<br>- 三类 **低复杂度端口选择算法**（最优容量视角 + 两种近似）<br>- 两种 **低复杂度检测器**（近最优） | 1）端口激活数 ↑，系统容量提升；2）提供冗余度-性能权衡的 **饱和效应** 分析；3）所提低复杂度算法几乎不损失性能，适合实际硬件实现。 | 仿真对比传统 RSM，显示 **显著的 BER/容量提升**；端口数增大后增益趋于饱和，验证空间相关性影响。 |
| **[4] Flexible MIMO for Future Wireless Communications: Which Flexibilities are Possible?** | 未来 5G/6G 网络，面向 **高铁、车联网、Cell‑Free** 等动态场景 | - **分类学框架**（三大类：部署特性、几何特性、实时可改）<br>- 12 种代表技术细化（如可移动天线、可伸缩阵列）<br>- **关键使能技术**：高效 CSI 获取、低复杂度波束成形、可解释 AI 优化 | 提供 **系统化的技术地图**，帮助研究者快速定位自己工作的灵活维度；指出 **CSI 采集与 AI 解释性** 为突破口。 | 通过两案例（高铁不规则阵列、Cell‑Free 可移动天线）展示 **性能提升**（方向性增益、覆盖均衡）。 |
| **[10] Hybrid Beamforming Optimization for MIMO ISAC based on Prior Distribution Information** | 同时 **通信 + 探测**（ISAC），基站配备 **混合模拟‑数字阵列**，目标位置有先验分布 | - 推导 **Posterior Cramér‑Rao Bound (PCRB)** 与波束形成的闭式关系<br>- **两阶段优化**：① 纯感知系统的模拟波束闭式解；② 结合通信速率约束的 **交替优化 (AO)**，融合 **WMMSE** 与 **SCA** | 在 **RF 链路受限** 条件下，提出 **收发混合波束的结构化设计**，并证明 **接收 RF 链路数量** 对感知精度影响更大。 | 仿真对比传统全数字波束，展示 **PCRB 显著降低**，且在给定通信率下 **资源分配**（发/收 RF 链路数）实现最优 trade‑off。 |
| **[11] Learning‑Based Multiuser Scheduling in MIMO‑OFDM Systems with Hybrid Beamforming** | mmWave 下 **多用户 MIMO‑OFDM**，基站采用 **Hybrid Beamforming**，需在 RF 链路受限的场景下进行 **用户调度** 与 **数字预编码** | - **两时尺度协议**：长时尺度分配 **模拟波束**，短时尺度执行 **用户调度 + 数字预编码**<br>- **组合算法**：贪心、排序 + **机器学习（ML）**（分类/回归）进行调度决策 | 给出 **兼顾 PF（比例公平）** 与 **复杂度** 的统一框架；实验表明 **ML 方法** 在高用户数下能接近最优贪心但计算量更低。 | 在典型 mmWave 参数下，PF 增益提升 **≈12 %**（相对传统随机调度），且 **运算时延** 降至基线的 **1/4**。 |

> **科普解读**：  
> - **Fluid Antenna** 能像液体一样改变天线端口的位置与激活方式，使得接收端可以在同一次传输中“选”不同的天线组合，从而提升数据传输速率。  
> - **Hybrid Beamforming** 将天线阵列的“模拟”相位控制（硬件层）和“数字”信号处理（软件层）分开，既省硬件成本，又保留灵活性。  
> - **ISAC** 把雷达探测功能和通信功能共用同一波形，省频谱并实现“感知即通信”。  

---

### 2. 纠错码与突发错误模型（[2]、[5]、[6]、[9]）

| 论文 | 研究对象 | 关键理论/界限 | 构造/算法 | 主要结论 |
|------|----------|---------------|-----------|----------|
| **[2] The error‑correcting pair for several classes of NMDS linear codes** | **Near‑Maximum Distance Separable (NMDS) 线性码**，关注 **误差纠正对 (ECP)** 的存在性 | - 基于 **Product Singleton Bound** 推导 **必要条件**<br>- 对 **最小距离 2ℓ+1 / 2ℓ+2** 的 NMDS 码分别给出 **A 参数可能的 6/10 种**情况 | - 给出 **四类** (1st、2nd、4th、5th) 参数满足的 **必要条件**<br>- 通过 **twisted generalized Reed‑Solomon (TGRS) 码** 构造具体实例 | 证明了 **部分参数集合** 必须满足特定代数结构，提供了 **实现 ECP 的可行路径**，对后续 **安全共享** 与 **高效解码** 有指导意义。 |
| **[5] Criss‑Cross Deletion Correcting Codes** | **二维数组** 上的 **(tᵣ, t𝒸)‑criss‑cross 删除**（同步删除若干行与列） | - **Sphere‑packing** 与 **Gilbert‑Varshamov** 类型的冗余下界/上界 | - 对 **(1,1)** 删除给出两套 **构造**（非二进制 & 任意字母表）实现 **2n·log q + 2·log n + O(1)** 冗余<br>- 对 **连续单向删除** 的一般 **(tᵣ, t𝒸)** 提供 **递推构造** | 该冗余逼近理论下界，仅差常数项；**解码复杂度 O(n²)**（最优），实现了 **二维突发错误** 的实际可用编码方案。 |
| **[6] Correcting Errors Through Partitioning and Burst‑Deletion Correction** | 将 **t‑deletion + s‑substitution** 错误视为 **交叉的 t‑burst‑deletion** 球的交叠 | - **分区技术** 把整体错误球分解为子球，使 **burst‑deletion 纠错** 方法可直接套用 | - 基于已知 **≤t‑burst‑deletion** 纠错构造，得到 **t‑deletion s‑substitution** 码<br>- 对 **t=1,2**（二进制）以及 **t=1**（非二进制）给出 **新构造**，部分匹配、部分优于现有文献 | 通过 **统一视角** 解释了以往多种突发错误码的本质，提供了 **更紧凑的冗余**（在某些参数下优于已有上界）。 |
| **[9] On the Fixed‑Length‑Burst Levenshtein Ball with Unit Radius** | **固定长度 Levenshtein 球**（等长删除‑插入序列），聚焦 **突发（连续）** 场景 | - 给出 **明确的基数公式**，并推导 **最小/最大尺寸**、**期望值** 与 **集中度** 的界 | - 通过组合计数技术，完成 **t>1** 时的 **完整解析**（此前仅有 t=1 的结果） | 为 **多次突发编辑**（如 DNA 序列比对、自然语言纠错）提供 **精确的球体大小估计**，是后续 **码率极限** 计算的基础。 |

> **科普解读**：  
> - **NMDS 码** 接近理想的 **MDS 码**（最少冗余），但在实际实现中更易构造。本文通过 **误差纠正对**（一对辅助码）来实现 **快速解码**。  
> - **Criss‑Cross 删除** 类似于在一本表格里把若干行列整块删掉，想象成一次大面积的“数据丢失”。研究给出**几乎最少的额外信息**（冗余）来恢复原始表格。  
> - **Levenshtein 球** 是把“删‑插”错误看成一种“球”，球的大小直接决定在这种错误模型下可以容纳多少信息。本文把球的大小算得非常精准。  

---

### 3. 分布式语义通信与低空成像（[3]、[8]）

| 论文 | 场景 | 方法核心 | 关键创新 | 实验表现 |
|------|------|----------|----------|----------|
| **[3] Distributed Image Semantic Communication via Nonlinear Transform Coding** | 多视角/摄像头 **分布式图像** 通过 **独立信道** 发送至中心站，要求 **联合重建** | - **Nonlinear Transform Coding (NTC)** 用于显式建模 **源间相关性**（概率 + 几何）<br>- **Joint entropy model** 引导 **自适应码率分配**<br>- **Swin‑Transformer** 负责特征抽取与对齐 | - 首次将 **NTC** 与 **分布式 SSCC/JSCC** 统一框架化<br>- 提出 **D‑NTSC**（SSCC） 与 **D‑NTSCC**（JSCC）两套实现<br>- 使用 **变分推断** 推导 **端到端可训练损失** | 在公开 **Multi‑View** 数据集上，**PSNR/SSIM** 超过基线 **5 dB / 0.08**；在感知指标（LPIPS）上也显著领先。 |
| **[8] Learned Off‑Grid Imager for Low‑Altitude Economy with Cooperative ISAC Network** | 利用 **已有移动通信基站** 对 **低空 UAV** 进行 **成像监测**（CS‑基） | - 将 **压缩感知 (CS)** 成像视作 **稀疏重建**，加入 **物理嵌入层** 来抵消 **off‑grid**（网格外）误差<br>- **在线 hard‑example mining** 使网络在训练时聚焦**稀有 UAV** 样本 | - 首次将 **物理模型（点扩散函数）** 与 **深度学习** 融合，实现 **off‑grid** 误差校正<br>- 在 **稀有目标检测** 场景加入 **hard‑example mining**，显著提升检测召回率 | 在仿真环境下 **检测率 97.55 %**，远高于传统 CS 方法（约 80 % 左右），并公开代码仓库供社区复现。 |

> **科普解读**：  
> - **分布式语义通信** 就是把“图像的意义”而不是像素本身进行压缩并发送，接收端再把不同摄像头的语义信息拼起来，效果类似把多张照片合成一张更高质量的全景图。  
> - **低空经济监测** 用的是手机塔的信号来“拍摄”无人机的影像，传统方法因为 UAV 不在预设的格点（off‑grid）而出现模糊；本工作通过 **学习** 把真实的物理散射过程嵌入网络，让模型自行校正这种误差。  

---

### 4. 自适应容错私密检索（[7]）

| 论文 | 问题设定 | 核心概念 | 方案要点 | 性能特征 |
|------|----------|----------|----------|----------|
| **[7] A General Coding Framework for Adaptive Private Information Retrieval** | **T‑colluding PIR**：用户从 **N** 台服务器检索 **M** 个文件，**X‑secure K‑coded** 存储；服务器可能出现 **stragglers**（响应慢或不响应） | - **Feasible PIR coding framework**：在 **有限域 𝔽_q** 上构造满足 **安全性、容错性** 的线性编码<br>- **自适应**：同一编码在 **任意 0≤S≤N‑(K+X+T)** 个 straggler 情况下保持 **相同检索率** | - 只要满足 **q ≥ N + max{K, N‑(K+X+T‑1)}**，即可在
