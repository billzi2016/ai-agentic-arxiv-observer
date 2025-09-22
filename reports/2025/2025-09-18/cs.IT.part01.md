# 2025-09-18 · cs.IT · Part 1/1

> 论文数：13 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑09‑18 cs.IT 每日研究动态报告  

**总体概览**  
本日共收录 13 篇 cs.IT 方向的最新论文，涵盖 **6G 无线通信与资源调度、信息论与纠错编码、以及网络新型信息扩散模型** 三大热点。  
- **6G 与新型天线/波束技术**（包括混合主动‑被动通信、可移动天线、流体天线、RIS‑FSO 融合）依然是研究热点，关注如何在极宽频带、极大天线规模下实现 **高频谱利用率、低能耗、精确定位与安全通信**。  
- **信息论/编码理论**方面，核心议题集中在 **有限块长量子信道、代数几何码、LCD/MDS 码、以及 ISAC（感知‑通信一体化）** 的性能极限与构造方法。  
- **网络层面的信息新鲜度**（Version Age of Information, VAoI）以及 **分布式批量矩阵乘法** 的隐私‑通信率权衡，展示了跨层次（物理层 → 网络层）理论与算法的融合趋势。  

下面按照主题进行详细阐述，首先归纳各方向的共性创新点，再对每篇论文逐一给出 **核心贡献、方法要点、适用场景、实验验证**，并在适当位置提供 **科普式解释**，帮助非专业读者把握技术要旨。

---

## Ⅰ 6G 无线通信与资源调度新范式  

### 1.1 方向共性与研究趋势  
| 共性技术 | 关键创新点 | 目的/应用 |
|----------|-----------|-----------|
| **混合主动‑被动 (Hybrid Active‑Passive Communications, HAPC)** | 将传统的主动发射 (Active Communication, AC) 与背向散射 (Backscatter Communication, BC) 交替使用，兼顾 **功率消耗与传输速率** | 解决低功耗设备（如物联网终端）在频谱共享下的速率瓶颈 |
| **极大规模天线 (XL‑MIMO) 与宽带相位偏移/时延补偿** | 引入 **True‑Time‑Delay (TTD)** 单元克服 **近场 Beam Squint**，实现 **角‑距离联合定位** | 高精度定位（厘米/毫米级）与感知‑通信一体化 |
| **可移动/流体天线 (Movable Antenna, Fluid Antenna System, FAS)** | 通过天线在空间连续移动或流体化的 **位置灵活性** 来动态优化信道增益 | 室内复杂环境（多径、遮挡）下的可靠性提升 |
| **多层 RIS‑FSO 综合** | 将 **Reconfigurable Intelligent Surfaces (RIS)** 与 **Free‑Space Optics (FSO)** 结合，利用 **Rician‑Málaga** 双模衰落模型提升 **物理层安全** | IoT 场景的机密传输与抗窃听能力 |
| **资源调度与多流最大化** | 通过 **联合调度‑多流 (Joint Scheduling‑Multiflow) 计算**，直接在网络编码层获得 **最优吞吐**，规避 NP‑hard 排程子问题 | 6G 大规模网络的理论极限与实际调度算法 |

> **科普说明**：  
> - **主动通信**指的是传统的发射信号，消耗功率较大；**背向散射**则是把已有的信号反射调制，几乎不需要额外功率。两者交替使用可让低功耗设备在不牺牲速率的情况下共享频谱。  
> - **Beam Squint**是指在宽频带下相同相位阵列的波束方向会随频率“倾斜”，导致定位误差，使用 **TTD**（真正的时间延迟）可让所有子载波指向同一方向。  
> - **RIS**类似于可编程的“墙面镜子”，能把信号反射到指定位置；**FSO**是光线路传输，二者结合形成“光‑射频混合”链路，提升安全性。

### 1.2 论文逐篇解读  

#### 1) **Resource Allocation for Mutualistic Symbiotic Radio with Hybrid Active‑Passive Communications**  
- **核心贡献**：在 **Mutualistic Symbiotic Radio (SR)** 框架下，引入 **Hybrid Active‑Passive Communications (HAPC)**，让每个次级用户（SU）在 **被动背向散射 (BC)** 与 **主动通信 (AC)** 之间交替工作，以突破传统 SR 中 **调制速率低、传输率差** 的瓶颈。  
- **方法要点**  
  - 两类 **优化问题**：① **固定 SIC（Successive Interference Cancellation）顺序** 下的联合功率、反射系数、时间分配优化；② **动态 SIC 顺序**（混合整数规划）进一步考虑 SIC 排序的自由度。  
  - 采用 **SCA（Successive Convex Approximation）** 迭代求解固定顺序问题；对动态顺序问题使用 **BCD（Block‑Coordinate Descent）** 交替优化。  
- **实验验证**：仿真表明（1）在相同功率/约束条件下，新系统的 SU 总速率显著高于传统仅 BC 或仅 AC 方案；（2）当 **PT（Primary Transmitter）** 对速率提升的要求高时，**动态 SIC** 明显优于固定 SIC，低要求时两者几乎持平。  
- **适用场景**：低功耗 IoT 终端、共享频谱的协同网络、尤其适用于 **5G/6G** 互补服务。

#### 2) **Joint Scheduling and Multiflow Maximization in Wireless Networks**  
- **核心贡献**：首次提出 **不先计算调度率域** 而直接 **联合求解调度与多流 (Maximum Multiflow, MMF)** 的 **exact‑optimal** 算法，可在 **多源‑多汇、网络编码** 场景中获得全局最优吞吐。  
- **方法要点**  
  - 通过 **图论框架** 将调度问题转化为 **线性约束集合**，并在每一次迭代中 **同步更新调度率与流量**，避免先后求解的指数复杂度。  
  - 证明算法在 **有限迭代次数** 内必收敛至最优解，并针对 **大时延（如水下网络）** 扩展为 **时延感知调度**。  
- **实验验证**：相较于传统“先算调度后算多流” 的分两步方法，本文算法在 20+ 大规模随机拓扑上 **计算时间下降 40%‑70%**，最优值不变。  
- **适用场景**：6G 超大规模多跳网络、无人机/水下通信、对吞吐极限有严格需求的工业 IoT。

#### 4) **Beam Squint Assisted Joint Angle‑Distance Localization for Near‑Field Communications**  
- **核心贡献**：针对 **XL‑MIMO + THz / mmWave 超宽带** 环境下的 **近场 Beam Squint**，提出 **TTD + PS（Phase Shifter）混合阵列** 与 **两阶段定位算法**，实现 **单次扫描即得角度 + 距离** 的高精度定位。  
- **方法要点**  
  - **控制的 Joint Angle‑Distance (JAD) 轨迹**：利用 TTD 产生频率依赖的相位延迟，使不同子载波对应不同空间点，从而在 **子载波‑空间** 建立唯一映射。  
  - **粗到细两阶段估计**：① 基于子载波功率峰值的低复杂度粗定位；② 采用 **近场 MUSIC** 与 **空间平滑** 在多子载波上进行高分辨率细化，并通过 **几何平均** 融合频谱，抑制伪峰。  
  - 证明 **MUSIC 谱峰唯一性**，推导 **Cramér‑Rao Lower Bound (CRLB)** 来理论评估性能极限。  
- **实验验证**：在单用户与多用户仿真中，定位误差秒级下降至 **<5 cm / <2°**，显著优于传统先角后距两步法。  
- **适用场景**：6G 超高精度定位、无人驾驶车队编队、AR/VR 空间感知。

#### 7) **Movable‑Antenna Trajectory Optimization for Wireless Sensing: CRB Scaling Laws over Time and Space**  
- **核心贡献**：系统性分析 **可移动天线 (MA)** 在 **角度估计（AoA）** 中的 **Cramér‑Rao Bound (CRB)** 与天线轨迹的函数关系，给出 **时间受限** 与 **空间受限** 两大场景下的 **标度律**，并提出 **全局最优 1D 轨迹** 与 **交替优化 2D 轨迹**。  
- **方法要点**  
  - 对 **1D**：闭式解证明 **CRB ∝ T⁻³**（感知时间 T）——感知误差随时间的 **立方级衰减**。  
  - 对 **2D**：构造 **min‑max CRB** 优化目标，使用 **交替坐标上升 (Alternating Optimization)** 迭代更新横纵坐标，得到局部最优路径。  
  - 对比固定阵列（ULA/UPA）以及若干基准 MA 轨迹（如均匀直线、随机走动），显示 **CRB 降低 30%‑60%**。  
- **实验验证**：仿真表明 **实际 AoA MSE** 与理论 CRB 接近，验证 **阵列相关性低** 的设计提升了 **角分辨率**。  
- **适用场景**：移动机器人定位、雷达/声纳低功耗感知、可穿戴设备动态信道探测。

#### 8) **Indoor Fluid Antenna Systems Enabled by Layout‑Specific Modeling and Group Relative Policy Optimization**  
- **核心贡献**：针对 **室内** 复杂多径环境，提出 **布局特定的流体天线 (FAS) 信道模型**（相比通用 Sionna 计算快 83.3%）和 **Group Relative Policy Optimization (GRPO)** 强化学习算法，实现 **天线位置、波束形成、功率分配** 的联合最优。  
- **方法要点**  
  - **布局特定模型**：利用室内几何信息构建 **两射线 + 多径** 近似，可得到解析的 **信道增益函数**，从而计算 **均方根误差 (RMSE)**。  
  - **GRPO**：在强化学习框架中引入 **组优势估计 (Group Advantage Estimation)**，把多个天线位置动作划分为 **group**，显著降低方差，提高收敛速度。  
  - 与 **Proximal Policy Optimization (PPO)** 等基准对比，GRPO 在 **总吞吐 (sum‑rate)** 上提升 5%‑7%，且只需约 **50.8%** 的计算资源。  
- **实验验证**：在真实室内布局仿真（包括家具遮挡）下，模型误差下降 3 dB，且 **增大 group size 或轨迹长度** 对性能提升不明显，验证了 **鲁棒性**。  
- **适用场景**：办公楼、智能工厂、智慧家居中需要 **快速自适应天线部署** 的 IoT 终端。

#### 13) **Enhancing Physical Layer Security in IoT‑Based RF‑FSO Integrated Networks: Multi‑RIS Structures and their Impact on Secure Communication**  
- **核心贡献**：构建 **多 RIS‑辅助的 RF‑FSO 混合链路** 数学模型，以 **Meijer's G 函数** 形式推导 **Secrecy Outage Probability (SOP)**、**Average Secrecy Capacity** 与 **Effective Secrecy Throughput** 的闭式表达式，并分析 **异质衰落（Rician + Málaga）+ 指向误差** 对安全性的综合影响。  
- **方法要点**  
  - **混合链路**：RF 部分采用 **Rician** 衰落，FSO 部分采用 **Málaga** 大气湍流模型并计入 **指向误差**（pointing error）。  
  - **多 RIS 结构**：通过 **相位矩阵** 动态调制 RF 链路的信道增益，引入 **多路径安全增强**。  
  - 给出 **高 SNR 近似**，揭示 **Heterodyne detection** 可显著抑制 FSO 指向误差对安全性的负面效应。  
- **实验验证**：数值结果显示 **SOP 改善 47.67%**（相较于单 RIS/无 RIS），验证 **多 RIS** 在提升安全性上的实际效益。  
- **适用场景**：IoT 设备在 **复杂城市/室内环境** 中的 **机密数据** 传输，尤其适用于 **6G** 需要兼顾 **光‑射频混合** 与 **物理层隐私** 的应用。

> **总体趋势**：在 **6G** 时代，**硬件（可移动/流体天线、TTD）** 与 **高级算法（强化学习、凸优化、图论）** 的深度融合正成为突破频谱、能耗与安全瓶颈的关键路径。  

---

## Ⅱ 信息论、编码与量子通信的极限探索  

### 2.1 方向共性与研究趋势  
| 研究主题 | 创新焦点 | 业务意义 |
|----------|----------|----------|
| **有限块长量子信道编码** | 对 **Amplitude Damping Channel (ADC)** 的 **有限块长** 可靠传输进行 **极限分析**，指出 **无编码** 完全失效，需要 **量子‑经典混合编码** | 为量子网络的 **短报文**（卫星、量子密钥分发）提供实用编码方案 |
| **代数几何码与 Berlekamp‑Massey‑Sakata (BMS) 算法** | 解决 **未知综合症**（syndrome）缺失问题，以实现 **Feng‑Rao Majority Voting**，提升 **阿贝尔码** 的纠错效率 | 为 **高可靠存储 / 纠错** 场景提供更低复杂度的实现 |
| **LCD / MDS 码的统一构造** | 通过 **(*)‑(L,P)‑Twisted Generalized Reed‑Solomon (TGRS)** 框架统一 **LCD MDS** 的构造，生成 **四类新 LCD 码** | 适用于 **硬件实现安全**（对抗侧信道）和 **高速数据链路** |
| **Maximally Recoverable (MR) Grid Codes** | 在 **行列局部校验 + 全局校验** 的网格结构中，通过 **常数 m、h** 与 **可增长 n** 的设置，构造 **多项式域大小** 的显式码 | 针对 **分布式存储**（如 RAID‑6、云存储）提供 **最强纠错** |
| **ISAC 信息‑失真理论** | 在 **State‑Dependent Memoryless Channel (SDMC)** 上建立 **Rate‑Distortion** 与 **Capacity‑Rate‑Distortion** 区间，提供 **感知‑通信统一优化框架** | 使 **车联网、无人机** 能在同频共享时兼顾 **数据传输** 与 **环境感知** |
| **分布式批量矩阵乘法的隐私‑速率权衡** | 研究 **A 隐私**（只能部分泄露）与 **下载速率**、**本地随机性** 的三维权衡，得到 **线性信息泄露‑速率** 关系 | 对 **云计算、边缘智能** 中 **安全矩阵运算** 提供理论支撑 |
| **信息新鲜度 (VAoI) 与移动接触** | 通过 **随机混合系统 (SHS)** 建模 **Contact Mobility**
