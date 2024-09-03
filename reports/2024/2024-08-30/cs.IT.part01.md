# 2024-08-30 · cs.IT · Part 1/1

> 论文数：6 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑08‑30 cs.IT 当日研究动态报告  

## 一、热点方向总体概览  

| 主题 | 关键技术/模型 | 研究动机 | 代表论文 |
|------|---------------|----------|----------|
| **安全感知‑通信 (Secure ISAC / Secure Cell‑Free MIMO)** | 相关 Rayleigh 衰落、部分零强制 (Partial Zero‑Forcing, PPZF)、信道状态反馈 | 在 5G/6G 场景中，通信系统往往需要同时完成**探测目标**（雷达/感知）与**保密传输**，但传统安全通信理论只能考虑单一链路。 | ① “Secure Integrated Sensing and Communication Under Correlated Rayleigh Fading”<br>② “Secure Transmission in Cell‑Free Massive MIMO under Active Eavesdropping” |
| **系统建模与高效辨识** | Wiener‑Hammerstein（两线性滤波器+非线性放大器）模型、时域最小二乘估计、专用 pilot 序列 | 将通信链路抽象为 **线性–非线性–线性** 结构，可更精准捕捉功放失真等实际效应；传统 Volterra 方法参数量大、实验开销高。 | ③ “A New Method for the Identification of a Wiener‑Hammerstein Model in a Communication Context” |
| **任务导向语义通信** | 端到端 (E2E) 设计、条件互信息最大化、**特征编码 + MIMO 预编码 + MAP 分类**，解耦预训练（特征+预编码分离）| 传统通信把“比特可靠传输”作为唯一目标；在 **边缘推理** 场景，真正关心的是**任务准确率**（如图像分类），需要把学习与信道编码统一优化。 | ④ “End‑to‑End Learning for Task‑Oriented Semantic Communications Over MIMO Channels: An Information‑Theoretic Framework” |
| **极化码高效译码** | Successive‑Cancellation List Flip (SCLF) → **Partitioned SCLF (PSCLF)**，自适应 CRC 设计 | 极化码在 5G 中已落地，进一步提升误码性能仍受限于 **译码复杂度** 与 **延迟**；分区思路可在保持性能的同时降低计算量。 | ⑤ “Partitioned Successive‑Cancellation List Flip Decoding of Polar Codes” |
| **RIS‑驱动全息 MIMO** | 双极化 **Reconfigurable Intelligent Surface (RIS)**，功率跨极化分配，渐近容量上界 | 6G 预计采用 **全息 MIMO (HMIMO)** 进行极高空间复用；单极化 RIS 只能利用一半极化方式，导致频谱利用率受限。 | ⑥ “Dual‑Polarized Reconfigurable Intelligent Surface‑Based Antenna for Holographic MIMO Communications” |

> **总体趋势**：  
> 1. **安全与感知的深度融合**（ISAC、Cell‑Free MIMO）在理论上突破传统 wiretap 能力边界。  
> 2. **模型辨识向结构化、数据高效化**转变，利用专门设计的 pilot 序列显著压缩训练开销。  
> 3. **端到端、任务导向的语义通信**正从信息论框架走向可实际训练的网络结构。  
> 4. **硬件/算法协同设计**（极化码分区译码、双极化 RIS）在提升性能的同时兼顾实现复杂度。

下面对每篇论文进行详细解读，并在同一方向内进行横向比较。

---

## 二、代表性工作详解  

### 1. 安全感知‑通信（Secure ISAC 与 Secure Cell‑Free MIMO）

#### 1.1 论文①  
**标题**：Secure Integrated Sensing and Communication Under Correlated Rayleigh Fading  
**核心贡献**  
- 将 **ISAC**（集成感知与通信）建模为 **两个状态依赖的快速衰落信道**，且两信道的 Rayleigh 衰落系数 **相关**（捕捉实际雷达/通信共用天线的耦合效应）。  
- 引入 **延迟信道输出反馈**：接收端把过去的信号估计返回给发射端，用于 **提升通信速率** 与 **估计通道状态序列**（Facilitates sensing）。  
- 推导 **可实现的保密‑失真 (secrecy‑distortion) 区域**，即在满足信息保密的同时限制对目标的感知失真。  
- 通过大量数值评估，给出 **参数区间**（如信噪比、相关系数）下的 **“保密容量超越传统 wiretap 通道”** 与 **“接近信道容量上限”** 的设计指引。  

**实验/评估**  
- 对比经典 wiretap 信道，展示在 **相关系数较大**（>0.6）且 **反馈延迟适中** 时，系统的 **secrecy capacity** 可显著提升（约 0.3 bits/Hz）。  
- 对不同 **失真容忍度**（MSE）绘制 **secrecy‑distortion 曲线**，帮助系统工程师在感知精度与保密需求间做权衡。

#### 1.2 论文②  
**标题**：Secure Transmission in Cell‑Free Massive MIMO under Active Eavesdropping  
**核心贡献**  
- 研究 **Cell‑Free Massive MIMO**（众多分布式 AP 共同服务用户）在 **主动窃听** 场景下的安全性。攻击者通过 **伪造相同 pilot 序列** 干扰上行信道估计（即常见的 **pilot contamination** 攻击）。  
- 采用 **Partial Zero‑Forcing (PPZF) 预编码**：在保留对目标用户的信号增益的同时，抑制窃听者的接收功率。  
- 建立 **最大化合法用户 SINR** 的优化框架，约束 **窃听者 SINR 上限**、**每个 AP 的功率上限**，并保证 **其他合法用户的 SINR**。  
- 提出 **路径追踪 (path‑following) 算法** 求解该非凸优化，并辅以 **基于大尺度特性的贪心 AP 选择** 来提升 **机密频谱效率 (SSE)**。  
- 设计 **简单的窃听者检测机制**：基于接收信号的统计异常（功率突增）快速判定是否有窃听者存在。  

**实验/评估**  
- 与传统 **最大比传输 (MRT)** 对比，PPZF 在相同网络规模下实现 **SSE 提升约 2 倍**。  
- 通过 **AP 选择**（保留最有贡献的 AP）进一步获得 **最高 220 % SSE 增益**；配合 **功率优化** 再提升 **≈55 %**。  
- 在 100 AP、10 用户的仿真环境下，系统在 **窃听者 SINR ≤ 0 dB** 时仍能保持 **用户平均 SINR ≥ 15 dB**，验证了方案的鲁棒性。

#### 1.3 方向小结  
- **共性**：两篇论文均关注 **在存在窃听者的真实无线环境中**，兼顾 **信息保密** 与 **系统性能（通信或感知）**。  
- **差异**：①侧重 **物理层信道模型**（相关 Rayleigh、反馈）并提供 **信息论保密‑失真边界**；②则在 **大规模 MIMO 网络架构** 上开展 **实际可实现的预编码、功率分配与 AP 选择**，并提供 **检测机制**。  
- **亮点**：①的 **secrecy‑distortion 区域** 为 ISAC 安全设计提供了理论上限；②的 **PPZF + 路径追踪 + 贪心选择** 为实际 6G 基站部署提供了具体的工程方案。

---

### 2. 系统建模与高效辨识（Wiener‑Hammerstein）

#### 2.1 论文③  
**标题**：A New Method for the Identification of a Wiener‑Hammerstein Model in a Communication Context  
**核心贡献**  
- 提出 **三步辨识算法**，专门用于 **Wiener‑Hammerstein**（WH）模型——即 **线性滤波器 → 非线性放大器 → 线性滤波器** 的结构，常见于 **功放失真**、**射频前端**。  
- 使用 **三段不同的 pilot 序列**（分别针对前后线性滤波器与非线性块），在 **时域** 通过 **最小二乘 (LS)** 迭代估计每一段参数。  
- **频谱层面的 pilot 设计原理**：通过控制 pilot 的 **功率谱分布**，保证每段参数的 **可辨识性**（避免相互干扰）。  
- 推导 **最小 pilot 长度** 的理论下界，使得 **均方误差 (MSE)** 可达到预定阈值。  

**实验/评估**  
- 与 **Volterra 等效模型** 对比：WH 方法在 **相同 MSE** 条件下，仅需 **≈30 %** 的 pilot 总长度（即 **∑L_i≈L_conv+back‑off**），显著降低测量成本。  
- 在 **LTE‑A 类模拟系统** 中，利用 256‑点 pilot 即可将 **功放非线性残差** 降低至 **-30 dB**。  
- 仿真显示，**估计误差随 SNR 增加** 呈线性下降，理论与实验吻合度高。

#### 2.2 方向小结  
- **创新点**：把 **系统结构先验**（WH 拆分）直接嵌入辨识流程，避免一次性高阶 Volterra 的 “黑箱”方法，**显著减少测量开销**。  
- **实际价值**：对 **硬件测试、OTA 校准**、**自适应功放线性化**（Digital Predistortion）等场景有直接落地潜力。  

---

### 3. 任务导向语义通信（Task‑Oriented Semantic Communications）

#### 3.1 论文④  
**标题**：End‑to‑End Learning for Task‑Oriented Semantic Communications Over MIMO Channels: An Information‑Theoretic Framework  
**核心贡献**  
1. **信息论层面建模**：把 **特征编码 → MIMO 预编码 → 分类** 看作 **条件互信息** 最大化问题  
   \[
   \max I(\mathbf{Y};\mathbf{T}\mid \mathbf{H})\quad
   \text{（其中 }\mathbf{Y}\text{ 为接收特征向量，}\mathbf{T}\text{ 为任务标签）}
   \]  
2. **解耦预训练框架**：  
   - **特征编码器**仅在 **任务数据集**（如 CIFAR‑10、ModelNet10）上进行监督学习，获得与任务最相关的紧凑表示。  
   - **MIMO 预编码器**仅在 **信道分布（Rayleigh、Rician）** 与噪声统计上进行无标签的 **自监督/仿真训练**（目标是最大化传输的 **conditional mutual information**）。  
   - 两者的 **预训练目标** 通过 **拉格朗日乘子** 与 **端到端目标** 对齐，使得后续整体微调所需样本极少。  
3. **深度展开 (Deep Unfolding) 预编码网络**：基于 **水填充** 与 **MMSE** 解的迭代结构，构造 **两层可学习的迭代块**，兼顾 **可解释性** 与 **端到端性能**。  
4. **实验验证**：在 **CIFAR‑10**（图像分类）和 **ModelNet10**（点云分类）上，所提方法比 **传统 JSCC、DeepJSCC、分离式 CSI+特征压缩** 提升 **3–5 %** 的分类准确率，且在 **SNR 变化** 场景下保持 **稳健性**。  

**实验细节**  
- **网络规模**：特征编码 64‑bit，MIMO 4×4 预编码，使用 **MAP 分类器** 直接在服务器端做软决策。  
- **训练开销**：整体 E2E 训练仅需 **2000** 次迭代（相较于直接端到端需要上万次），因为 **预训练提供了良好初始化**。  

#### 3.2 方向小结  
- **创新点**：**信息论-深度学习双视角** 的结合，使得 **任务导向的特征提取** 与 **信道适配** 能够分别最优化，再通过 **对齐技巧** 合并。  
- **实际意义**：在 **边缘智能**、**多设备协同推理**（如工业 IoT、智慧城市）中，可显著降低 **上行传输资源**（特征压缩）且不牺牲 **推理准确率**。  

---

### 4. 极化码的高效译码（Partitioned SCLF）

#### 4.1 论文⑤  
**标题**：Partitioned Successive‑Cancellation List Flip Decoding of Polar Codes  
**核心贡献**  
- 将 **SCLF**（在 SCL 基础上尝试 **翻转冲突路径**）的 **全局搜索** 改为 **分区并行**：把完整码字划分为 **K 个子块**，对每个子块独立执行 **SCLF**。  
- **新 CRC 结构**：为每个分区分配 **可变长度 CRC**，并通过 **交叉校验**（跨分区的 CRC 检查）降低 **CRC 冲突概率**。  
- **分区设计**：基于 **极化子通道可靠性排序**，将 **高可靠子通道** 与 **低可靠子通道** 按比例混合进同一分区，使得每块的 **错误分布更均匀**，从而提升 **早停机会**。  
- **性能评估**：在 **(128, 64)** 与 **(256, 128)** 极化码下，PSCLF 相较 SCLF 提供 **最高 0.15 dB** 的 **误码率（FER）** 改善；在 **FER = 10⁻⁴** 时，针对 **CRC 碰撞** 的改进额外提升 **0.2 dB**。  
- **复杂度/时延**：平均执行时间 **降低 1.5×**（相当于 33 % 缩短），且在 **FER ≤ 4·10⁻³** 区间，**延迟** 与原 SCLF 基本持平。  

#### 4.2 方向小结  
- **共性**：在 **保持极化码优秀的错误纠正性能** 前提下，**硬件实现的可行性**（降低时延、功耗）是主要驱动力。  
- **亮点**：分区+可调 CRC 设计的 **误码率‑复杂度权衡**，可直接映射到 **5G NR 中的短报文传输** 与 **低功耗 IoT** 场景。  

---

### 5. 双极化 RIS 与全息 MIMO（Dual‑Polarized RIS for HMIMO）

#### 5.1 论文⑥  
**标题**：Dual‑Polarized Reconfigurable Intelligent Surface‑Based Antenna for Holographic MIMO Communications  
**核心贡献**  
- **系统模型**：
