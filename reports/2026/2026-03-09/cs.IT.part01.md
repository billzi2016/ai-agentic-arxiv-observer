# 2026-03-09 · cs.IT · Part 1/1

> 论文数：18 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑03‑09 cs.IT 日度研究动态报告  

**报告撰写原则**  
- 全文基于论文摘要，未出现的信息不作捏造。  
- 专有名词、模型、数据集、算法名称均保留原英文（如 *CDA‑ND*、*GRAND*、*RHS*、*WMMSE*）。  
- 结构分为热点方向、代表性工作、创新方法、趋势与展望，力求信息密度高、易于科普。  

---

## 一、热点方向概览  

| 方向 | 关键技术 / 关键词 | 代表论文（编号） |
|------|-------------------|-------------------|
| **6G 高精度定位与 NLoS 判别** | 环境感知、组合数据增强、硬/软判决（Hard/Soft NLoS） | 1 |
| **可重构全息表面（RHS）宽带波束成形** | 互耦建模、磁偶极子、Jacob‑aided WMMSE、Meep 仿真 | 3 |
| **集成感知与通信（ISAC）** | 双基站（bistatic）/单站（monostatic）融合、OFDM 子载波分配、贝叶斯因子图 | 8、10 |
| **光通信噪声与非线性补偿** | 相对强度噪声（RIN）信道建模、Kerr 非线性、查找表（LUT）调制、GMI 评估 | 6、7 |
| **深度学习端到端物理层** | Auto‑encoder、Joint Tx/Rx 优化、跨任务（调制、纠错、信道估计） | 18 |
| **无线联邦学习（FL）与 OTA 聚合** | Pinching Antennas、PASS、Coherence‑aware 超车道、产品叠加、OFDM 超块 | 11、12 |
| **信息论、编码与容量** | R\'enyi 不等式、GRAND 解码、POST 渠道、零知识 ↔ CSS、差分私密乘法 | 2、4、5、13、14、15 |
| **网络可持续性与 EMF 暴露** | 随机几何 (PPP, β‑GPP)、REBT‑DL（每比特辐射能） | 9 |
| **大规模 MIMO 校准与 DSTBC** | 差分空间时码（DSTBC）、Cell‑Free Massive MIMO | 16 |
| **信息几何中的曲率量化** | Fisher 信息度量、Ricci 标量、Beta 函数消除 | 17 |

> **整体趋势**：2026 年的 cs.IT 研究呈现“跨层、跨域、跨物理”融合的显著特征——从硬件（RHS、PASS、激光放大器）到算法（GRAND、WMMSE、Auto‑encoder）再到系统层面的安全与可持续性（DP 乘法、EMF 评估），形成了一条从**硬件感知 → 信息建模 → 智能算法 → 系统优化**的完整链路。

---

## 二、代表性工作详细解读  

### 1. 6G 定位与 NLoS 检测  
**论文 1 – *Hard/Soft NLoS Detection via Combinatorial Data Augmentation for 6G Positioning***  

- **核心问题**：在高频（mmWave/THz）6G 环境中，定位精度严重受 LoS/NLoS 切换影响，而实时获取场景的 LoS 信息成本高、难以部署。  
- **创新方法**：提出 **CDA‑ND（Combinatorial Data Augmentation‑guided NLoS Detection）**。该方法仅使用一次距离测量快照，即可生成大量**预估位置（PEL）**：对不同子集的 gNodeB（gNB）组合进行多边测距（multilateration），得到若干 PEL。  
  - 当某 gNB 为 NLoS 时，包含该 gNB 测距的 PEL 会与去除该 gNB 的 PEL 形成**两簇**。两簇之间的位移向量定义为 **NLoS evidence vector（NEV）**。  
  - 用 NEV 计算**NLoS 可能性得分**，进而实现两种判决模式：  
    - **硬判决（Hard Decision, HD）**：阈值比较，直接标记 LoS/NLoS。  
    - **软判决（Soft Decision, SD）**：在 HD 基础上加入经验先验（历史 NLoS 分数、平均 NLoS 概率），输出概率置信度。  
- **定位算法**：对 HD，直接剔除被标记为 NLoS 的 gNB；对 SD，则对剩余 gNB 进行加权再定位。  
- **实验结果**：在 **室内工厂** 场景（频段 1），当 NLoS gNB 占比约 18% 与 56% 时，NLoS 检测准确率分别为 **96.6%** 与 **91.1%**。定位误差（MAE）在 LoS 主导环境下降 **20.04%**，在 NLoS 主导环境下降 **65.99%**。  
- **价值解读**：该技术实现了**一次测量即可多视角推断环境信息**，为 6G 超高精度定位提供了低成本、实时可行的方案。  

---

### 2. 广义信息论与不等式  

| 论文 | 主要贡献 | 关键概念 |
|------|----------|----------|
| **2** – *Entropies, cross‑entropies and Rényi divergence: sharp three‑term inequalities for probability density functions* | 建立 **Rényi 熵/散度/交叉熵** 的严格三项不等式，等号成立于“escort 密度”。进一步通过互逆变换框架推出一系列涉及 **绝对矩**、**Fisher 信息** 的锐不等式。 | Rényi entropy、Rényi divergence、escort density、交叉熵、Fisher 信息 |

- **科研意义**：在信息论、机器学习（如变分推断）中，Rényi 系列函数常用于衡量分布相似度。该工作提供了最紧的界限，有助于 **算法收敛性分析** 与 **隐私泄漏上界** 的精细评估。  

---

### 3. 可重构全息表面（RHS）宽带波束成形  

**论文 3 – *Coupling‑Aware RHS Beamforming for Wideband Multi‑User Sum Rate Maximization***  

- **系统模型**：RHS 由**亚波长磁偶极子**阵列组成，元素间存在 **自由空间近场耦合** 与 **导波耦合**。传统模型忽略耦合，导致波束设计失真。  
- **数学建模**：提出 **耦合分解模型**，把耦合矩阵写成 **自由空间+表面波** 两部分，可分离求导。  
- **算法框架**：在 **加权最小均方误差（WMMSE）** 的块坐标迭代框架下：  
  - **数字预编码** 采用闭式更新（最小化 WMMSE）。  
  - **全息图（RHS 激励）更新** 引入 **Jacobian‑aided coupling‑consistent** 近似：利用一阶导数保持耦合灵敏度，保持子问题凸并通过投影一阶法快速求解。  
- **实验验证**：使用 **Meep** 开源电磁仿真平台验证耦合模型的准确性；在 **28 GHz、1 GHz 带宽** 场景中，所提算法相较于忽略耦合的基线，显著提升 **多用户总速率**。  
- **行业影响**：为未来 **THz/6G** 毫米波全息天线阵列的 **宽带波束设计** 提供了可执行的耦合感知方案。  

---

### 4. 多用户 ISAC（集成感知与通信）  

#### 4.1 双基站 OFDM 波形优化  

**论文 8 – *OFDM Waveform Optimization for Bistatic Integrated Sensing and Communications***  

- **任务划分**：在 **单一 OFDM 波形** 中同时完成 **通信子载波** 与 **感知子载波** 的分配与功率配置。  
- **关键发现**：  
  - **通信数据率（CDR）** 只受 **通信子载波数量** 决定。  
  - **延迟感知精度** 取决于 **感知子载波的索引分布**（即它们提供的 Fisher 信息）。  
- **优化问题**：在感知精度和功率预算约束下最大化 CDR。采用 **quadratic transform** + **Lagrangian dual decomposition**，得到 **闭式迭代更新**（子载波分配与功率分配交替）。  
- **结构性结论**：  
  - 若感知子载波的 **Fisher 信息增益** 大于对应的 **通信速率损失**，则该子载波应分配给感知。  
  - 对通信子载波的功率呈 **有界水填充** 形态。  
- **性能**：仿真显示在延迟估计误差和 CDR 两方面均显著优于现有基线。  

#### 4.2 单/双基站融合的贝叶斯环境映射  

**论文 10 – *Fusion of Monostatic and Bistatic Sensing for ISAC‑Enabled Low‑Altitude Environment Mapping***  

- **背景**：低空经济（无人机、物流）需要 **高精度定位+环境感知**。现有 ISAC 多为 **双站非视距 (bistatic NLoS)**，且假设 **全镜面** 反射。  
- **创新点**：首次在同一框架下 **融合**  
  - **单站（monostatic）** 回波（发射-接收同一天线）  
  - **双站（bistatic）** 回波（发射与接收分离）  
  - **非理想面** 的 **漫散射**（diffuse scattering）模型。  
- **几何模型**：为单/双两种测量建立共用的 **反射面参数**（位置、法向），实现 **数据层级的关联**。  
- **贝叶斯推断**：构建 **因子图** 表示测量与环境变量的关系，提供两套 **可配置的 Bayesian 框架**（适配不同场景需求）。  
- **实验**：基于合成 RF 数据，融合后相较于单链路基线，**映射误差更小、收敛更快、鲁棒性更好**。  
- **意义**：为未来 **城市低空感知网络** 提供了 **多模态、鲁棒的环境建图方法**。  

---

### 5. 光通信噪声与非线性补偿  

| 论文 | 研究对象 | 关键模型 / 方法 | 核心实验 |
|------|----------|-----------------|----------|
| **6** – *Optical Communications with Relative Intensity Noise* | 强度调制直接探测 (IM/DD) 系统，激光 **RIN** | 连续时间 → 离散时间 **信号依赖噪声+记忆** 模型；噪声方差随符号呈 **多项式** 关系 | GMI 计算；发现忽视记忆时 GMI 随星座大小饱和，密集星座无收益 |
| **7** – *Nonlinearity Compensation for Coherent Optical Satellite Communications* | 卫星上行光链路，**高功率光放大器（HPOA）** | 建立 **Kerr 非线性** 物理模型；提出 **查找表 (LUT) 逐星座整形** 与 **非线性相位旋转**（发射/接收端） | 仿真显示链路损失容忍提升 **6 dB**，复杂度几乎不增加；非线性可等效为“零色散无噪声光纤”单参数模型 |

- **技术意义**：两篇论文共同揭示了 **光通信系统中信号依赖噪声与非线性** 对系统容量的关键影响，并提供 **低复杂度的数字信号处理（DSP）** 方案，为 **卫星‑地面、城域光纤** 等新兴场景的设计提供了可行路径。  

---

### 6. 深度学习端到端 PHY（Tutorial）  

**论文 18 – *End‑to‑End Deep Learning in Wireless Communication Systems: A Tutorial Review***  

- **传统架构局限**：PHY 各模块（调制、信道估计、译码）采用单独的模型优化，难以捕获硬件非线性、时变信道等真实效应。  
- **端到端思路**：将完整的发射‑接收链路抽象为 **自动编码器 (AE)**，网络直接学习 **信道映射 + 编码/解码**，实现**联合优化**。  
- **最新进展**：综述了  
  - **卷积/循环/Transformer** 等前沿 DL 结构在 **调制**、**纠错**、**信道估计** 中的应用。  
  - **多用户、干扰、频分复用** 场景的 **AE‑based 联合设计**。  
  - **真实硬件实验**（如 SDR、FPGAs）验证的可行性。  
- **展望**：指出 **可解释性、训练样本生成、跨层标准化** 是实现工业落地的关键障碍。  

此综述为本年度 **AI‑驱动无线系统** 研究提供了系统化路线图，推动了 **模型驱动 → 数据驱动** 的范式转变。  

---

### 7. 无线联邦学习（FL）与 OTA 聚合  

| 论文 | 核心技术 | 目标/场景 | 主要结果 |
|------|----------|-----------|----------|
| **11** – *Pinching Antennas‑Assisted Low‑Latency Federated Learning* | **Pinching‑antenna systems (PASS)**，可在介质波导上移动辐射点，实现 **可控 LoS** | 解决 FL 中上行链路的阻塞、衰落问题；降低训练总时延 | FedPASS 通过混合整数非线性规划 + 两层迭代算法，使 MNIST/CIFAR‑10 的模型精
