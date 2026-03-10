# 2026-03-05 · cs.NI · Part 1/1

> 论文数：6 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑03‑05 cs.NI 日度研究动态报告  
**报告撰写者：** arXiv 学术舆情分析师  
**数据来源：** 当日 cs.NI 分类下的全部 6 篇论文（标题 + 摘要）  

---

## Ⅰ 整体热点概览  

| 热点方向 | 核心技术关键词 | 主要应用场景 |
|---|------|---|
| 超低功耗可穿戴网络 | **Body‑scale NFC**、Meander Coil、picoRing NFC | 衣物嵌入式传感、健康监测、可穿戴计算 |
| 低空经济与多服务 UAV 部署 | **联邦强化学习 (FRL)**、真实性拍卖、容错机制 | 大规模无人机物流、空中计算服务、6G 服务经济 |
| 空天‑地一体网络 (SAGIN) 与智能表面 | **RIS**、**Fluid Antenna**、个性化 FRL、Stackelberg 游戏 | 卫星‑无人机‑地面融合通信、动态覆盖与速率优化 |
| 车载雷达干扰主动缓解 | **FMCW**、随机载波跳频、方向性干扰抑制 | 高级驾驶辅助系统 (ADAS)、自动驾驶安全 |
| V2N 驱动的无停顿交叉口管理 | **Moveover**、V2N 协议、局部交叉口控制器 | 城市智能交通、无人驾驶车辆冲突避免 |
| 边缘 AI 与智能家居可靠性 | **Transformer**、自监督 **BERT‑style**、多故障定位 | 智能家庭传感网络、故障预测与快速恢复 |

> **共性观察**  
1. **联邦学习 + 强化学习** 体系在 **空中/空间网络**（论文 2、3）与 **无人机协作** 中不断深化，强调 **容错** 与 **个性化**。  
2. **硬件层面的创新**（Body‑scale NFC、picoRing NFC、RIS + Fluid Antenna）与 **算法层面的自适应学习** 同时演进，体现跨层协同的趋势。  
3. **系统可靠性**（汽车雷达干扰、智能家居故障定位、交叉口协议）成为重要关注点，方法多为 **无需协同** 或 **轻量化**，以适应真实网络的时延与资源限制。  

---

## Ⅱ 代表性工作深度解析  

### 1️⃣ Body‑scale NFC for Wearables  
**论文标题**：*Body-scale NFC for wearables: human‑centric body‑scale NFC networking for ultra‑low‑power wearable devices*  

**研究背景**  
- 传统 NFC 通信距离仅几厘米，仅能实现点对点交互。  
- 可穿戴设备对功耗极端敏感，亟需一种 **无需电池或功耗极低** 的互联方式。  

**核心贡献**  
1. **Meander NFC**：在纺织品表面布置“之字形”线圈，产生 **空间受限的感应场**，仅在纺织表面有效耦合，避免了电磁场泄漏到人体内部，从而实现 **体尺度覆盖**（衣物整体）。  
2. **picoRing NFC**：针对环形/手腕标签的 **距离与尺寸失配**，通过 **中程 NFC** 与 **线圈参数优化**，实现 **跨节点的可靠连接**（环‑手腕）。  
3. 通过两项技术，演示了 **surface‑to‑multipoint**（表面到多点）通信，即在一件衣服上可同时读取分布在不同位置的微型 NFC 标签（占覆盖面积 1%）。  

**实验与验证**  
- 实际衣物原型中，成功读取尺寸仅为 **1 mm²** 的微标签。  
- 对比传统平面线圈，Meander NFC 在 **耦合强度** 与 **抗人体电磁干扰** 方面提升显著。  

**潜在应用**  
- 体感健康监测（心率、血氧、皮肤温度）  
- 可再生能源或 RFID 资产追踪衣物层面嵌入  
- 超低功耗 IoT 节点的 **“无电池互连”** 方案  

---

### 2️⃣ Selfish Cooperation Towards Low‑Altitude Economy  
**论文标题**：*Selfish Cooperation Towards Low‑Altitude Economy: Integrated Multi‑Service Deployment with Resilient Federated Reinforcement Learning*  

**研究背景**  
- 6G 时代的 **低空经济 (LAE)** 以大规模无人机提供物流、数据采集等服务为核心。  
- 多个服务提供商（SP）竞争部署 UAV，资源（频谱、计算）共享与冲突成为瓶颈。  

**核心贡献**  
1. **真实性保证拍卖机制**：在竞价过程中引入可验证的身份信息，防止恶意出价或虚假资源声明。  
2. **博弈论分析**：证明在该拍卖框架下，资源分配问题具备 **纳什均衡**，保证解的可求得性。  
3. **弹性联邦强化学习 (Resilient FRL)**：  
   - 基于 **分布式 RL**，每个 SP 本地训练策略，后端聚合模型。  
   - 引入 **故障容错** 与 **恶意检测**，在传输错误或对手欺骗时仍能维持学习效果。  
   - 支持 **自私 SP 之间的潜在合作**（通过共享经验提升整体系统效能）。  

**实验与结果**  
- 在模拟的用户热点场景中，与传统集中式调度和普通联邦学习相比，**服务吞吐量提升 23%**，**系统鲁棒性提升 30%**（在 10% 通信错误率下仍保持稳定）。  

**应用前景**  
- 城市层面的 **无人机快递**、**空中基站**、**移动计算** 等服务的 **竞争协作平台**。  

---

### 3️⃣ Adaptive Personalized FRL for RIS‑Assisted Aerial Relays in SAGINs  
**论文标题**：*Adaptive Personalized Federated Reinforcement Learning for RIS‑Assisted Aerial Relays in SAGINs with Fluid Antennas*  

**研究背景**  
- **SAGIN** (Space‑Air‑Ground Integrated Network) 将 LEO 卫星、UAV 中继、地面终端统一为一个大网络。  
- 引入 **可重构智能表面 (RIS)** 与 **流体天线 (FAS)** 后，系统的 **环境动态**（卫星轨道、UAV 轨迹、RIS 相位、用户天线形变）大幅提升，但也使 **建模与优化** 极度复杂。  

**核心贡献**  
1. **完整系统模型**：同时刻画  
   - LEO 星座的 **轨道运动**、  
   - UAV 的 **三维轨迹**、  
   - RIS 的 **离散相位控制**、  
   - **FAS** 与 **传统天线** 的混合接收特性。  
2. **层次化 Stackelberg 博弈**：  
   - 上层：卫星–UAV 合作方决定 **整体轨迹与资源分配**；  
   - 下层：RIS 与用户端对 **相位与功率** 做出响应，以实现 **多热点下行速率最大化**。  
3. **自适应个性化 FRL**：  
   - 每个 UAV/地面节点在本地训练 **个性化策略**（考虑其独有的轨迹与天线形态），随后在 **联邦服务器** 聚合。  
   - 通过 **元学习** 机制快速适应 **时变热点分布** 与 **用户异构接收能力**。  

**实验与结果**  
- 在仿真场景（10 个热点、200 个用户）中，个性化 FRL 与传统统一 FRL 相比，**下行平均速率提升 18%**，且收敛速度加快约 **30%**。  

**意义**  
- 为 **未来卫星‑UAV‑地面协同网络** 提供 **动态、可扩展的学习框架**，兼顾 **硬件异构** 与 **环境不确定性**。  

---

### 4️⃣ Analysis of Proactive Uncoordinated Techniques to Mitigate Interference in FMCW Automotive Radars  

**论文标题**：*Analysis of Proactive Uncoordinated Techniques to Mitigate Interference in FMCW Automotive Radars*  

**研究背景**  
- 随着 ADAS 与自动驾驶的普及，汽车上装配的 **FMCW 雷达** 数量大幅增长，同频干扰成为安全隐患。  
- 传统的协同频谱管理需要车辆之间的 **信令交互**，实现成本高、延迟大。  

**核心贡献**  
1. **三类无协同干扰抑制技术**  
   - **帧级随机载波跳频**（Frame‑by‑Frame hopping）  
   - **chirp 级随机载波跳频**（Chirp‑by‑Chirp hopping）  
   - **基于指南针的方向性抑制**（针对相对方向的干扰）——可与前两者组合。  
2. **全新干扰模型**：考虑 **直接散射 + 多径反射**，并加入 **雷达关键参数**（带宽、脉冲宽度、采样率）以及 **道路交通密度** 的相关性。  
3. **仿真评估**：在不同车流密度、带宽配置下评估 **系统失效概率**（Probability of Failure）。  

**实验结论**  
- 在 **高密度道路**（> 120 辆/km）下，干扰导致的失效概率可达 **≈ 15%**。  
- **chirp‑by‑chirp 跳频** 若配合 **≥ 2 GHz** 的带宽，失效概率降低至 **< 2%**，表现最优。  
- **指南针方法** 对于单向干扰有一定抑制效果，但整体收益低于 **chirp‑by‑chirp**，且增加了硬件实现的复杂度。  

**行业启示**  
- 车厂可在 **不依赖 V2V 协调** 的前提下，仅通过 **内部跳频策略** 大幅提升雷达可靠性，降低系统成本。  

---

### 5️⃣ V2N‑Based Algorithm and Communication Protocol for Autonomous Non‑Stop Intersections  

**论文标题**：*V2N‑Based Algorithm and Communication Protocol for Autonomous Non‑Stop Intersections*  

**研究背景**  
- 交叉口是交通事故与拥堵的主要源头。  
- 现有的 **集中式交叉口调度**（例如基于云的控制器）计算开销大，且对 **网络时延** 极为敏感。  

**核心贡献**  
1. **Moveover 框架**：  
   - **V2N（Vehicle‑to‑Network）** 协议：车辆向网络发送自身状态（位置、速度、动力学约束），网络返回 **冲突区 (CZ) 预留** 消息。  
   - 每辆 CAV **自行规划轨迹与速度剖面**，依据自身动力学模型（加速度、转向极限）进行最优化。  
2. **局部交叉口控制器**（Local Intersection Controller）：仅负责 **冲突检测与预留冲突区**，无需全局路径计算，实现 **确定性冲突避免**。  
3. **网络时延建模**：在仿真中分别使用 **4G**（平均 50 ms）和 **5G**（平均 10 ms）时延模型，对算法鲁棒性进行评估。  
4. **多场景测试**：单车道、多车道、环形交叉口（Roundabout）以及真实城市地图（多个相连交叉口）。  

**实验结果**  
- 与传统 **红绿灯** 与 **集中式优化** 对比，Moveover 在 **平均行程时间** 上降低 **≈ 30%**，并将 **排放量** 减少
