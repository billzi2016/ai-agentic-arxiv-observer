# 2025-04-11 · cs.NI · Part 1/1

> 论文数：5 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑04‑11 cs.NI 研究动态报告  

## 一、当日热点方向概览  

| 方向 | 关键技术 / 关键词 | 代表性论文 |
|------|------------------|------------|
| **云‑车–5G 交互的时延建模** | 5G communication delay、Cloud‑based Intelligent Connected Vehicles (CICVs)、Planning‑and‑Control (PnC) | **CICV5G** |
| **分布式集合同步（区块链）** | Rateless、Set Reconciliation、Invertible Bloom Lookup Table (IBLT)、CertainSync、UniverseReduceSync | **CertainSync** |
| **Wi‑Fi 7 & 8 互感知通信 (ISAC)** | IEEE 802.11be/802.11bf、Multi‑Link Device (MLD)、Enhanced Multi‑Link Single‑Radio (EMLSR)、Kalman filter、CRLB‑based trilateration | **Target Tracking With ISAC Using EMLSR** |
| **协作无人机 (UAV) 在 IoT 环境中的数据高效采集** | UAV‑hub、Adaptive Power Control、Dynamic Resource Allocation、NP‑hard Integer Linear Program、Heuristic routing | **Optimizing Collaborative UAV Networks** |
| **LEO/MEO 混合星座定位可本地化性分析** | Stochastic Geometry、Cox point process、Binomial point process、K‑localizability、K‑availability | **Analyzing Localizability of LEO/MEO Hybrid Networks** |

> **共性**：五篇论文均聚焦于**“新一代网络平台上的时延/资源约束的精细建模与优化”**，从 5G、Wi‑Fi、卫星、UAV 到区块链，均尝试通过**真实数据、理论分析或系统层面创新**来提升系统的可靠性、效率或可感知性。

---

## 二、代表性工作详解  

### 1. CICV5G: A 5G Communication Delay Dataset for PnC in Cloud‑based Intelligent Connected Vehicles  
**核心贡献**  
- 首个公开的 **5G 通信时延数据集**（CICV5G），覆盖 **300 k+** 条记录。  
- 数据包含 **网络性能指标**（cell ID、RSRP、SNR 等）与 **PnC 相关信息**（车辆位置、速度、数据传输频率等），并在 **多种交通场景**、**不同车辆速度**、**网络负载状态**下采集，完整呈现时延随环境的非平稳变化。  
- 基于该数据集，对 **CICV** 与 **纯自主车辆（AV）** 的 PnC 表现进行对标，量化 5G 时延对规划与控制的具体影响。  

**方法与实验**  
- 采集平台：把车辆的感知/控制回路接入 5G 基站，实时记录网络 KPI 与车辆状态。  
- 数据分层：① 基础网络层（cell ID、RSRP、SNR）；② 车载层（位置、速度、传输频率）。  
- 对比实验：使用同一套 PnC 算法，分别在 **云端**（CICV）和 **本地**（AV）执行，评估 **轨迹误差、控制延迟、碰撞率** 等指标。  
- 结果显示：在 **时延 > 50 ms** 时，CICV 的规划误差显著升高，提示 5G 必须在 **毫秒级** 保持低抖动才能支撑安全的云‑车协同。  

**意义**  
- 为 **通信‑控制协同模型**、**时延容错控制策略**提供真实基准。  
- 数据与代码均已开源，利于学术界快速复现并在此基础上设计 **更加鲁棒的云‑车控制框架**（如基于预测控制、时延补偿的算法）。  

---

### 2. CertainSync: Rateless Set Reconciliation with Certainty  
**核心贡献**  
- 提出 **首个在无需任何参数估计的前提下就能保证成功集合同步** 的框架——**CertainSync**。  
- 采用 **rateless** 设计：发送端不断发送编码片段，接收端在累计通信量达到 **由集合对称差大小与全集大小推导的下界** 时即可完成同步，避免了传统方案中对差集大小的预估误差。  
- 基于 **Invertible Bloom Lookup Tables (IBLTs)** 的最新构造，实现 **元素可逆恢复**；只要 IBLT 中元素数量受限，即可确保 **列表化成功**。  

**理论分析**  
- 给出 **通信下界** 的严格推导，证明当实际通信量≥该下界时，冲突概率趋于 0，集合同步必然成功。  
- 对 **多种 IBLT 变体**（基本 IBLT、分层 IBLT 等）给出 **certainty proof**，覆盖不同宇宙规模的适用性。  

**实验验证**  
- **仿真**：在合成集合差异的不同规模下，对比传统 **Bloom filter + 交互式纠错**、**基于差分编码的方案**，展示 CertainSync 在 **相同成功率** 下 **通信开销降低 15‑30%**。  
- **真实区块链场景**：使用 **Ethereum 交易哈希** 作为元素，构建 **UniverseReduceSync**（对全集进行子集抽取）以降低大宇宙（>10⁸）下的开销。实验表明，**通信量可降低约 40%**，且仍保持 **确定性成功**。  

**应用前景**  
- 区块链网络的 **交易池同步**、分布式文件系统的 **元数据对齐**、IoT 设备的 **状态集合共享** 均可直接受益。  
- 由于 **rateless** 特性，该框架对 **网络抖动、丢包** 等不确定环境表现出天然的鲁棒性。  

---

### 3. Target Tracking With ISAC Using EMLSR in Next‑Generation IEEE 802.11 WLANs: Non‑Cooperative and Cooperative Approaches  
**核心贡献**  
- 首次 **把 IEEE 802.11be/802.11bf 的 Multi‑Link Device (MLD) 与 Enhanced Multi‑Link Single‑Radio (EMLSR) 机制** 与 **Integrated Sensing and Communications (ISAC)** 相结合，用于 **目标跟踪**。  
- 提出 **两层决策框架**：  
  1. **ISAC 决策**：在 AP MLD 获得 TXOP（Transmit Opportunity）时，利用 **Kalman Filter** 估计目标状态，并通过 **时间‑基准策略** 决定本次 TXOP 用于 **感知** 还是 **通信**。  
  2. **STA MLD 选取**：基于 **Cramér‑Rao Lower Bound (CRLB)‑based trilateration** 性能指标，挑选最适合上行感知的 STA；下行通信则使用 **加权比例公平 (Weighted Proportional Fairness)‑aware 启发式** 进行调度。  

- **两种协作模式**：  
  - **非协作**：每个无线接口仅利用自身观测信息进行跟踪。  
  - **协作**：所有接口共享感知数据，进行 **跨链路信息融合**，提升定位精度。  

**实验与结果**  
- 基于 **IEEE 802.11be/802.11bf** 仿真平台，设置目标移动路径、噪声水平以及多链路带宽。  
- **非协作** 与 **协作** 两种方案的 **RMSE（均方根误差）**、**感知‑通信时延** 对比：协作方案在 **目标定位误差降低约 25%** 的同时，仅增加 **5%** 的通信时延。  
- 进一步展示，在 **高密度 STA 环境**（>100 台）下，**EMLSR** 能够在同一射频单元上实现 **多链路并行**，显著提升 **感知采样率**。  

**意义**  
- 为 **Wi‑Fi 7/8** 引入 **感知能力** 提供了完整的协议层设计与性能评估框架。  
- 通过细粒度的 **时域调度策略** 与 **多链路协作**，展示了未来 **无线网络即感知平台** 的可行路径，适用于智能工厂、室内机器人定位、无人机地面控制等场景。  

---

### 4. Optimizing Collaborative UAV Networks for Data Efficiency in IoT Ecosystems  
**核心贡献**  
- 提出 **协作 UAV 框架**，在大规模 **IoT** 场景下实现 **最小化通信开销** 的 **多源信息传输**。  
- 将 UAV 网络抽象为 **带权有向图**，每条边表示 **多跳传输路径**，且每条边的权重由 **功率消耗、带宽占用、时延** 共同决定。  
- 将整体路由与资源分配问题形式化为 **NP‑hard 整数线性规划 (Integer Linear Program, ILP)**，并基于此设计 **两阶段启发式算法**：  
  1. **UAV Hub 选取**（通过贪心 + 近似集合覆盖）实现 **枢纽节点** 的快速定位。  
  2. **动态路由/功率调度**（基于局部搜索 + 负载均衡）实现 **实时适配**。  

**实验**  
- 在 **仿真环境**（包括城市、郊区、山地三种地形）下生成 **10 k+** 条 IoT 采样任务。  
- 与 **传统单层 UAV 抓取**、**基于遗传算法的路由** 比较：  
  - **计算时间**：启发式方案 **比 ILP 最优解快 99%**（约 0.12 s vs 12 s）。  
  - **性能偏差**：相对最优解 **仅 14%** 的路由总功耗偏差，显著优于基线（≈30%）。  
- 进一步展示 **在多源突发流量** 场景中，框架能够 **自适应调节功率**，保持 **链路可靠性 ≥ 95%**。  

**意义**  
- 为 **边缘感知** 与 **云端数据聚合** 的 **UAV‑IoT 联合体系** 提供了可扩展的 **路由/功率协同优化** 思路。  
- 启发式算法的高效性使得 **实时任务调度** 成为可能，为未来 **灾害监测、智慧农业、大规模环境监测** 等应用奠定基础。  

---

### 5. Analyzing Localizability of LEO/MEO Hybrid Networks: A Stochastic Geometry Approach  
**核心贡献**  
- 首次把 **随机几何 (Stochastic Geometry, SG)** 引入 **卫星辅助定位** 的 **可本地化性 (K‑localizability)** 与 **可用性 (K‑availability)** 分析。  
- 对 **MEO 星座** 建立 **双重随机二项点过程 (Doubly Stochastic Binomial Point Process, DS‑BPP)**：  
  - **Cox point process** 用于捕捉 **轨道倾斜、分布不均** 的特性。  
  - **Binomial point process** 则模拟 **固定数目的卫星** 在轨道上的均匀分布。  
- 推导 **闭式解析表达式**：在 **双向波束对准传输** 前提下，给出 **K‑availability** 与 **K‑localizability** 的概率公式。  

**分析与结果**  
- **单层 LEO**、**单层 MEO** 与 **混合 LEO/MEO** 三种星座进行对比：  
  - **K‑localizability** 随 **卫星密度**、**波束宽度**、**用户天线增益** 的变化呈 **非线性** 增长。  
  - 引入 **LEO 辅助** 时，MEO 系统的 **K‑localizability** 在 **K=4** 时提升约 **18%**（在典型的 30° 天线宽度下）。  
- 进一步评估 **星座配置**（例如 Walker 星座参数、相邻轨道间距）对 **定位精度** 的影响，指出 **合理的 LEO‑MEO 配置** 能显著降低 **GDOP（几何稀释精度）**。  

**意义**  
- 为 **下一代全球定位服务 (GNSS)**、**高精度定位（PPP、RTK）** 提供 **理论上可量化的设计指南**。  
- 通过 **低复杂度的 SG 分析**，实现了对 **大规模卫星星座** 性能的快速预估，适用于 **星座规划、天线设计** 以及 **上行/下行波束资源分配**。  

---

## 三、方向共性与差异化对比  

| 维度 | 共同点 | 差异化亮点 |
|------|--------|------------|
| **研究对象** | 均为 **高动态、分布式网络**（车联网、区块链、Wi‑Fi、UAV、卫星）。 | ① **CICV5G** 聚焦 **地面‑车‑云**；② **CertainSync** 关注 **集合同步**；③ **ISAC‑EMLSR** 强调 **无线感知**；④ **UAV** 瞄准 **空中‑地面** 数据搬运；⑤ **LEO/MEO** 处理 **空间‑星座定位**。 |
| **技术手段** | 均采用 **数据驱动 + 理论分析**：数据集、仿真、概率模型或优化理论。 | ① **CICV5G** 侧重 **实测时延数据**；② **CertainSync** 引入 **rateless IBLT** 与 **certainty proof**；③ **ISAC‑EMLSR** 融合 **Kalman Filter、CRLB、MLD 调度**；④ **UAV** 将 **ILP + 启发式** 结合；⑤ **LEO/MEO** 使用 **随机几何（Cox + BPP）**。 |
| **目标任务** | 优化 **时延、通信开销或定位精度**，提升系统 **可靠性/效率**。 | 各有侧重点：① **PnC 可靠性**；② **集合同步确定性**；③ **目标跟踪精度/感知‑通信平衡**；④ **多源数据传输效率**；⑤ **定位可本地化概率**。 |
| **实验/验证方式** | 都提供 **大规模仿真**，并对 **关键指标**（RMSE、通信量、功耗、K‑localizability）进行量化。 | ① **CICV5G** 对比 **CICV vs AV**；② **CertainSync** 用 **Ethereum 交易哈希** 实测；③ **ISAC‑EMLSR** 对比 **非协
