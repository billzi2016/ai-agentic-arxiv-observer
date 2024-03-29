# 2024-03-25 · cs.IT · Part 1/1

> 论文数：18 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑03‑25 cs.IT 研究动态报告**  
（共 18 篇论文，依据标题与摘要逐篇梳理，按研究主题划分，兼顾技术细节与科普解释）

---

## 1. 热点方向概览

| 方向 | 研究动机 | 关键技术/概念 | 代表论文 |
|------|----------|----------------|----------|
| 百分位（percentile）优化与边缘用户吞吐提升 | 传统的 **sum‑rate**、**max‑min** 等目标侧重整体或最差用户，难以专门提升 **cell‑edge**（低分位）用户的实际体验 | **SLqP**（sum‑least‑qth‑percentile）率、**SGqP‑WMSE**、**QFT / LFT** 变换、块凸化循环最大化 | 【1】、【2】 |
| 能源高效 **Hybrid Beamforming** 与 **ISCAP**（Integrated Sensing‑Communication‑Powering） | 同时满足信息传输、目标探测、无线充电三个功能，且功耗受限 | **HAD**（Hybrid analog‑digital）架构、RF‑chain/相位阵列 **on‑off** 控制、非线性 **PA** 效率模型、**CRB** 限制 | 【3】 |
| **主动 RIS**（Reconfigurable Intelligent Surface）稀疏波束设计 | 通过放大幅度实现更强的反射增益，但硬件功耗与成本需受控 | **ℓ₀‑norm**功耗模型 → **ℓ₁‑reweight** 近似、**fractional programming**、**SDP+ DCA** 组合求解 | 【6】 |
| 可移动 / 流体天线 (MA / FA / 6DMA) 空间优化 | 天线位置/姿态可调为提升信道条件提供了额外自由度，尤其在 **MIMO**、**massive connectivity** 场景 | **离散采样点→最短路** 转换、**Monte‑Carlo / CSM** 离线/在线算法、离散转动约束 | 【15】、【16】、【18】 |
| 单载波延迟‑多普勒域均衡 (SC‑DDE) | 解决 OTFS 高 **PAPR**（峰均功率比）问题，同时保持对双选通道的抗扰能力 | **Discrete Zak Transform (DZT)**、嵌入式导频、在 **DD** 域进行均衡 | 【4】 |
| 6G 前沿收发技术综述 | 5G 已满足的需求已接近极限，需要 **near‑field**、**intelligent surfaces**、**holographic MIMO** 等新硬件及 **semantic‑aware** 设计 | **Near‑field channel model**、**RIS / flexible antenna / holographic MIMO**、**semantic metrics** | 【5】 |
| NOMA 与物理层安全 | NOMA 提高光谱效率、低时延与大链接数，但多用户叠加导致信息泄露风险 | **多用户干扰** 作为安全资源、系统层 **physical‑layer security** 设计 | 【7】 |
| BackCom‑辅助 Hybrid NOMA 在 IoT 中的上行传输 | 低功耗 IoT 设备需兼顾 **上行传输** 与 **能量收集**，传统 NOMA 只能利用功率域 | **Backscatter Communication (BackCom)**、**branch‑bound** 与 **SCA** 两种资源分配算法 | 【8】 |
| 信息论协同信息度量（union information / synergy） | 在 **PID**（Partial Information Decomposition）框架下，缺少统一、可解释的 **synergy** 衡量指标 | 基于 **通信信道视角** 的 **union information** 新度量，与已有度量对比分析 | 【9】 |
| 共振光束通信（Resonant Beam Communications, RBCom） | 通过两个 **retro‑reflector** 形成闭环激光，提供光学无线链路；需解决 **回声干扰** 与 **移动衰减** | **同步调制**、**Markov‑channel** 建模、**SPCA** 速率/吞吐优化 | 【10】、【11】、【12】 |
| SCMA 码本优化 | **Sparse Code Multiple Access** 对码本质量极度敏感，直接决定 SER/性能上限 | 基于 **PEP** 推导 **SER** 目标、**序列二次规划**、**逐资源元 (RE) 重构** | 【13】 |
| 双倾斜循环码 (double skew cyclic codes) | 在 **环 $\mathbb{F}_q+v\mathbb{F}_q$** 上构造新型线性码，以提高码长/距离 | 生成多项式、最小生成集合、构造新 **generator matrix**，提供更佳参数块码 | 【14】 |
| 缓存增强 mmWave 流体天线 HetNet | 结合 **边缘缓存** 与 **FAS**（Fluid Antenna System），提升 mmWave 小区的内容分发效率 | **HPPP** 基本随机几何模型、**Gauss‑Laguerre** 求积、**SCDP/CDD** 性能指标 | 【18】 |

---

## 2. 代表性工作详述

### 2.1 百分位优化（Percentile Optimization）——聚焦 Cell‑Edge 吞吐

- **核心贡献**  
  - **Part I【2】**：提出 **SLqP**（sum‑least‑qth‑percentile）率的功率控制框架。证明该问题在多用户干扰网络下 **非凸、非平滑、NP‑hard**，并给出 **循环最大化（cyclic maximization）** 算法，将原问题等价转化为 **块凹函数**，实现 **stationary‑point** 收敛。实验表明在计算速度上比 **SCA**、**SQP** 快数十倍且吞吐率更高。  
  - **Part II【1】**：将 **SLqP** 目标扩展到 **MU‑MIMO** 的 **波束成形（beamforming）**。在 **QFT** 基础上发展 **复数多维波束权重** 的优化算法；进一步提出 **SGqP‑WMSE**（sum‑greatest‑qth‑percentile weighted MSE）最小化，对标 **WMMSE** 与 **max‑WMSE**，并证明其等价于 **SLqP** 率最大化，从而得到 **stationary‑point** 的波束解。文中还给出 **ergodic SLqP** 的长期平均扩展以及面向特定用户子集的混合效用函数。

- **技术要点**  
  - **QFT / LFT**：分别对分式形式的 **rate / MSE** 函数实施 **quadratic / logarithmic fractional transform**，实现凸化。  
  - **块凹化（block‑concave）**：把原始的非凸子问题拆解成若干块，每块在固定其他变量时呈凹性，便于循环更新。  
  - **等价性证明**：通过 **Lagrange multiplier** 与 **KKT 条件**，把 **SLqP‑rate** 与 **SGqP‑WMSE** 互相映射，简化求解流程。

- **新颖性**  
  - 首次系统性地提出 **percentile programming** 作为直接面向 **低分位用户** 的优化工具。  
  - 将 **beamforming** 与 **percentile MSE** 结合，突破传统 **sum‑rate / max‑min** 的局限。

---

### 2.2 能源高效混合波束与 ISCAP 系统【3】

- **系统设想**：基站采用 **Hybrid Analog‑Digital (HAD)** 架构，以 **开关网络** 实现 **RF 链路** 与 **相位移 (PS)** 的 **动态开/关**，从而在 **信息通信**、**目标探测（CRB）**、**无线充电（ER）** 三个子任务之间共享同一射频波形。  
- **功耗模型**：  
  - **PA 效率**：随输出功率非线性变化（真实功率放大器特性）。  
  - **RF 链路 / PS 开/关功耗**：仅在激活状态下消耗基准功率。  
- **优化目标**：**最小化总功耗**，约束：用户 **传输速率**、目标 **CRB**、能量接收 **功率**，以及 **每天线功率上限** 与 **相位恒模**。  
- **求解难点**：`Hybrid beamforming + on‑off 选择` 交叉产生 **高维非凸** 整数连续混合问题。文中未给出完整求解方法，提示读者参考全文细节（暗示使用 **交替优化**、**分支定界** 或 **MM** 等技巧）。

- **意义**：为 **多功能无线平台**（如车联网、工业数字孪生）提供一种 **统一波形** 与 **低功耗硬件** 设计思路，突破传统“通信‑感知”分离的束缚。

---

### 2.3 主动 RIS 稀疏波束成形【6】

- **研究场景**：**K 对用户** 共享同一时频资源，借助 **主动 RIS**（每个 RE 能放大幅度）抑制交叉干扰。  
- **功耗模型**：仅 **激活的 RE** 消耗 **bias + 放大** 电力，形成 **ℓ₀‑norm** 功耗函数。  
- **两类优化**：  
  1. **Sum‑rate 最大化** → 用 **迭代重加权 ℓ₁** 近似稀疏化，随后 **fractional programming** 处理比率目标。  
  2. **Active‑RIS 总功耗最小化** → 采用 **半正定规划 (SDP)** + **差分凸 (DCA)** 求解。  
- **实验结论**：稀疏激活（仅选定少量 RE）在保证 **系统吞吐** 的同时显著降低 **硬件 & 能耗**，优于全激活方案。

- **创新点**：首次将 **稀疏结构** 直接映射到 **功耗模型**，并通过 **ℓ₁ 重加权** + **DCA** 双层算法实现 **功率-性能权衡**。

---

### 2.4 可移动/流体天线的离散位置与旋转优化【15】【16】【18】

#### 2.4.1 Movable Antenna (MA) 位置优化（图论视角）【15】

- **问题**：在 **MISO** 系统中，需要挑选若干离散采样点，使 **接收功率** 最大。连续搜索成本极高。  
- **方法**：将点集抽象为 **图的节点**，相邻采样点之间的 **跳数** 视为 **固定跳距**，于是原来的组合优化等价于 **固定跳数最短路** 问题。提出 **定制的最短路算法**（多项式时间）获取全局最优；再给出 **线性时间** 的 **顺序更新子最优** 算法以降低复杂度。  
- **结果**：相对于传统 **固定天线** 与 **天线选择**，显著提升 **接收功率**。

#### 2.4.2 6D Movable Antenna (6DMA) 位置+旋转优化【16】

- **概念**：每个 **6DMA** 表面拥有 **3D 位置** 与 **3D 旋转** 两套自由度。实际驱动器只能实现 **离散** 步进，故提出 **离散化约束**。  
- **算法**：  
  - **离线**（已知用户统计）采用 **Monte‑Carlo** 采样 + **枚举搜索** 寻找最优 **位置/旋转组合**。  
  - **在线**（实时 CSI 不可得）利用 **Conditional Sample Mean (CSM)** 对当前用户分布进行估计，再快速更新。  
- **性能**：与 **固定天线**、**受限 6DMA**（只能移动或只能旋转）相比，可提升 **网络平均容量** 约 **20%‑30%**，即便受 **离散步进** 限制。

#### 2.4.3 Fluid Antenna System + mmWave 缓存【18】

- **系统**：HetNet 中 **小基站 (SBS)** 部署 **mmWave** 单天线，用户侧配备 **Fluid Antenna System (FAS)**（天线可在一段空间内连续移动）。  
- **缓存模型**：SBS 按 **热门度** 缓存内容，用户请求若在本地缓存命中则无需回源。  
- **性能指标**：**成功内容交付概率 (SCDP)** 与 **内容交付延迟 (CDD)**。利用 **Gauss‑Laguerre** 求积得到紧凑的闭式表达式。  
- **结论**：使用 **FAS** 的用户比固定天线在 **SCDP** 和 **CDD** 上都有显著提升，表明 **天线可动性** 能在 **高频（mmWave）** 场景下抵消路径块化带来的不确定性。

---

### 2.5 单载波延迟‑多普勒域均衡（SC‑DDE）【4】

- **背景**：**OTFS**（正交时频空间）通过在 **Delay‑Doppler (DD)** 域进行预编码，能兼顾时延与多普勒扩展，但导致 **高 PAPR**（峰均功率比）。  
- **方案**：采用 **单载波 (SC)** 发送，在接收端先用 **离散 Zak 变换 (DZT)** 将时域信号映射到 **DD** 域，再进行 **DD 域均衡 (DDE)**。  
- **关键点**：  
  - **嵌入式导频**：在 SC 信号中嵌入导频，不增加峰值功率。  
  - **等效信道**：通过 DZT，接收端可直接获取 **DD 响应**。  
- **实验**：相较 **SC‑FDE**（频域均衡）在 **BER** 上有约 **1‑2 dB** 的提升；相较 **OTFS**，PAPR 降低约 **5‑7 dB**，而 **误码性能** 接近。  

---

### 2.6 6G 前沿收发技术综述（NGAT）【5】

- **三大视角**  
  1. **新场（New‑field）**：从 **
