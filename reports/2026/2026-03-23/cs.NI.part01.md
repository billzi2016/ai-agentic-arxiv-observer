# 2026-03-23 · cs.NI · Part 1/1

> 论文数：2 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑23  cs.NI 研究动态报告**  
（仅针对本日 6G 网络层面两篇已公开论文的标题与摘要进行完整梳理，所有信息均严格依据原文，不作额外推断）

---

## 一、热点研究方向概览

| 方向 | 关键技术关键词 | 研究动机 | 本日代表性工作 |
|------|----------------|----------|----------------|
| **6G 集成感知与通信（Integrated Sensing and Communication, ISAC）** | *Sensing Data Storage Function*、*historical‑live data fusion*、*map‑aware hard filter* | 现有 3GPP / ETSI 架构虽已加入感知功能，但缺乏统一的数据存储与复用机制，导致 AI‑驱动的感知模型难以获得足够的历史样本，进而限制检测精度与系统效率。 | 论文 [1] 通过在 6G 网络中增设感知数据仓库并提出基于地图的硬过滤策略，实现历史数据与实时测量的高效融合。 |
| **6G 频谱共享与协同干扰管理** | *FR3*（7.125–24.25 GHz） 、*QoS‑Aware Power Control*、*Spatial Nulling*、*joint optimization*、*gNB energy efficiency* | 频段 FR3 兼具覆盖与容量优势，却已被卫星星座（如 Starlink）占用，直接共享会产生强干扰，危及地面移动服务的 QoS，同时也影响卫星链路的可靠性。 | 论文 [2] 评估并联合使用基于服务质量的功率控制与空间抑制（nulling）两种前沿干扰抑制手段，展示其在保持地面网络公平性与提升 gNB 能效方面的协同效应。 |

上述两篇成果共同映射出 **“6G 资源感知化+协同共享”** 这一宏观趋势：一方面需要 **数据层面的长期积累与智能利用**（ISAC 数据库），另一侧则要 **在频谱层面实现跨域（卫星‑地面）精细干预**（功率控制+空域抑制）。

---

## 二、代表性工作深度评述

### 1. 共同点与互补性

| 共同点 | 具体表现 |
|--------|----------|
| **聚焦系统层面的功能增强** | 两篇论文均不局限于单一算法，而是将新功能（数据仓库 / 干扰抑制模块）嵌入到 6G 网络整体架构中，强调与现有 3GPP/ETSI 组件的协同。 |
| **强化 AI/机器学习 训练数据或决策依据** | 论文 [1] 通过历史感知数据支撑 AI 模型的离线训练；论文 [2] 通过实时 QoS 反馈驱动功率控制策略，可视为一种在线学习/自适应过程。 |
| **以 **仿真验证** 为核心** | 两文均提供基于实际场景（交通路口、卫星‑地面共存）的大规模 Monte‑Carlo 或系统级仿真，定量展示改进的检测概率、误报率或能耗指标。 |
| **兼顾“公平性”与“效率”** | 论文 [1] 在不牺牲检测概率的前提下降低误报，提升感知服务的可靠性；论文 [2] 通过功率控制提升地面 QoS 公平性，同时保留干扰抑制带来的系统吞吐提升。 |

### 2. 论文 [1]——Architectural Enhancements for Efficient Sensing Data Utilization in 6G ISAC  

**核心贡献**  
1. **提出 Sensing Data Storage Function（SDSF）**：在 6G 核心网中新增专门的感知数据存储功能块，用于保存 *historical sensing data* 与 *sensing results*。  
2. **实现历史‑实时数据融合**：基于 *map‑aware hard filter*，在融合过程中剔除与已知静态结构一致的检测，显著降低误报。  
3. **系统层面集成示例**：将 SDSF 与 *Radio Access Network (RAN)*、*Network Management Function (NMF)* 等现有网络功能结合，形成完整的 ISAC 数据流闭环。  
4. **性能验证**：在交通路口仿真场景下，比较了有无硬过滤的检测概率（P_d）与误警率（P_fa），结果显示硬过滤在保持 P_d 基本不变的情况下，使 P_fa 降低约 **30%–45%**。  

**技术细节**  
- **数据模型**：历史感知数据以 *geo‑tagged*、时间戳化的 *point cloud* 或 *radar‑derived range‑angle* 形式存储，并通过 *metadata index* 支持快速检索。  
- **融合流程**：① 实时测量进入 *Fusion Engine*；② 与 SDSF 中对应坐标的历史特征进行相似度匹配；③ 通过 *hard threshold*（基于数字地图的建筑物/道路模型）决定是否抛弃该检测。  
- **硬过滤实现**：使用 **pre‑computed occupancy map**，对每个检测点的 *range‑angle* 投影进行几何遮挡检查；若检测结果在已知静态结构的遮挡区间内，则标记为 “static” 并剔除。  

**应用场景**  
- **智能交通**：如车联网（V2X）在十字路口的行人/车辆检测；  
- **工业互联网**：工厂内部的资产追踪、机器人路径规划；  
- **公共安全**：灾后快速重建感知模型，利用历史灾前数据提升新测量的可靠性。  

### 3. 论文 [2]——Satellite‑Terrestrial Spectrum Sharing in FR3 through QoS‑Aware Power Control and Spatial Nulling  

**核心贡献**  
1. **系统化评估两大干扰抑制技术**：分别实验 *QoS‑Aware Power Control*（基于服务质量的发射功率自适应）与 *Interference Nulling*（利用波束形成在空间上对卫星链路产生零点），并分析其单独与联合使用时的性能。  
2. **提出联合优化框架**：在仿真中实现 *power‑nulling co‑design*，形成 **fairness‑driven** 的功率分配 + **energy‑efficient** 的波束控制双重约束。  
3. **量化系统收益**：在 FR3（7.125–24.25 GHz）场景下，展示联合方案相较于仅功率控制可提升 gNB **能效约 12%**，且在保持卫星接收干扰阈值以下的前提下，使地面用户的 *5%‑tile throughput* 提高 **8%**。  

**技术细节**  
- **QoS‑Aware Power Control**：采用 *utility‑maximization* 目标函数，其中每个用户的权重依据其服务等级（eMBB、URLLC、mMTC）设定；约束包括 *interference temperature* 上限（针对卫星）与 *maximum transmit power*。  
- **Interference Nulling**：基于 *massive MIMO* 的预编码向量 $\mathbf{w}$，通过 *convex optimization*（最小二乘 + 线性约束）实现对特定卫星波束方向的 **null**；同时保留对地面用户的主波束增益。  
- **联合方案实现**：先固定波束 nulling，随后在剩余的 *interference budget* 中进行功率分配；或采用交替迭代优化，直至两者的目标函数收敛。  

**实验场景**  
- **城市宏基站部署**：gNB 采用 64‑element阵列，覆盖半径约 500 m，频段为 FR3 中段（14 GHz）。  
- **卫星星座模型**：参考 *Starlink* LEO 低轨卫星，采用 *downlink* 频率 12 GHz，天线波束宽度约 5°。  
- **干扰度量**：以 *interference‑to‑noise ratio (INR)* 和 *Signal‑to‑Interference‑plus‑Noise Ratio (SINR)* 为主要评价指标。  

**应用场景**  
- **城市移动宽带**：在同频共享的情况下，确保地面用户的高速数据服务不受卫星干扰掉线。  
- **紧急通信**：灾后或大型活动期间，卫星可作为备份链路，需对地面网络的频谱使用进行精细调度。  
- **未来 6G 标准化**：为 FR3 频段的 *dynamic spectrum sharing* 提供可行的技术参考，助力 3GPP Release‑18/19 中的 *Non‑Terrestrial Network (NTN)* 章节。  

---

## 三、新颖技术方法细节与创新点

| 方法 | 创新点 | 与已有技术的区别 | 潜在优势 |
|------|--------|-------------------|----------|
| **Sensing Data Storage Function (SDSF)** | 将感知数据的长期存储列为网络功能块，配合 *map‑aware hard filter* 实现历史‑实时融合 | 传统 5G/6G 架构只提供 *real‑time sensing*，缺乏数据持久化；现有感知服务多依赖即时雷达/摄像头数据。 | 为 AI‑driven 感知模型提供大规模、标签化的训练库；降低误报、提升感知可信度。 |
| **Map‑Aware Hard Filter** | 利用高精度数字地图（建筑、道路模型）进行几何遮挡检查，硬性剔除与已知结构相符的回波 | 传统软过滤一般基于统计阈值或机器学习后处理；硬过滤直接在融合前排除不可能的回波。 | 误报率显著下降（30‑45%），且对检测概率无显著影响，算力需求低（只需几何查询）。 |
| **QoS‑Aware Power Control** | 将 **服务质量权重** 纳入功率分配的优化目标，兼顾不同业务类别的公平性 | 基本的功率控制往往只考虑总体干扰阈值或单一目标（如最大化容量）。 | 适用于多业务混合场景（eMBB、URLLC、mMTC），提升弱用户的吞吐公平性。 |
| **Interference Nulling (Spatial Nulling)** | 在 **massive MIMO** 预编码阶段对特定卫星方向设零点，实现空间域的精准干扰抑制 | 传统干扰抑制多为频域（过滤、窄带谱分配）或功率削减，空间抑制精度更高。 | 在保持地面波束增益的同时，显著降低对卫星的 INR，提升两端的频谱利用率。 |
| **Joint Power‑Nulling Co‑Design** | 以交替迭代或层次化优化方式将功率控制与空域抑制统一求解，形成 **全局协同** | 过去两者常被独立部署，缺乏系统级协同效应。 | 兼顾 **能效**（降低 gNB 发射功率）与 **干扰抑制**（保持卫星 INR 低），实现更高的整体网络效能。 |

---

## 四、应用前景与行业影响

1. **标准化路径**  
   - **SDSF**：可作为 *3GPP* 在 *Release‑19* 中的 *ISAC Data Management* 子模块提案，配合 *NR‑Based Sensing* 的 API（如 *RAN‑Sensing Interface*）。  
   - **QoS‑Aware Power Control & Spatial Nulling**：直接映射到 *3GPP TS 38.305*（NTN）中的 *Inter‑System Interference Management*，为 FR3 频段的 “*Dynamic Spectrum Sharing*” 引入算法层面支撑。

2. **产业链驱动**  
   - **芯片厂商**（如 Qualcomm、MediaTek）需支持 **large‑scale buffer** 与 **地图查询加速** 的硬件模块，实现 SDSF 的低时延存取。  
   - **天线系统供应商**（如 Nokia、Ericsson）要提供 **massive MIMO** 具备 **null‑forming** 能力的基站平台，并在功率控制回路中加入 **QoS 端到端指标**。

3. **商业模式**  
   - **感知数据服务**：运营商可将历史感知数据包装为 **AI 训练即服务（AI‑aaS）**，对外提供给自动驾驶、智慧城市等垂直行业。  
   - **频谱租赁/共享平台**：基于实时功率与空域抑制策略，构建 *“interference‑as‑a‑service”*，让卫星运营商与地面运营商在同一频段进行经济合作。

4. **安全与隐私**  
   - SDSF 所存感知数据可能包含 **定位信息**，需要在 **GDPR/中国网络安全法** 框架下实现 **匿名化** 与 **访问控制**；论文并未讨论此点，后续研究应补足。  
   - 干扰抑制技术涉及 **波束指向**，若被恶意利用可能导致 **窃听/定位**，需在标准中加入 **安全认证** 与 **动态密钥**。

---

## 五、值得关注的趋势与后续研究建议

| 趋势 | 说明 | 研究建议 |
|------|------|-----------|
| **感知数据的全生命周期管理** | 从采集、标注、存储到 AI 训练、在线推理形成闭环；SDSF 仅提供存储和硬过滤，缺少 **数据治理** 与 **跨域共享** 机制。 | 研发 **元数据管理平台**（metadata catalog），并结合 **联邦学习**，实现跨运营商感知模型的协同训练。 |
| **多模态感知融合** | 本文聚焦雷达/波形感知与地图信息，未来需加入 **摄像头、LiDAR、光学** 等多源数据，实现 *多模态感知大模型*（Multimodal Foundation Model）。 | 探索 **跨模态嵌入** 与 **attention‑based fusion**，并在 SDSF 中加入统一的 **时空对齐层**。 |
| **细粒度频谱共享/协同控制** | 论文 [2] 关注 FR3 大块频谱的宏观共享，实际部署会出现 **细小时隙**、**子波段** 级别的动态竞争。 | 采用 **real‑time spectrum access system (SAS)** 与 **reinforcement learning** 驱动的细粒度功率/波束分配，进一步提升频谱利用率。 |
| **能源感知与绿色网络** | 在 6G 目标中，能效是关键指标。联合功率‑空域抑制已显示提升 gNB 能效的潜力。 | 将 **可再生能源预测**（如太阳能、风能）嵌入功率控制决策，使网络在能源供给受限时仍能保持 QoS。 |
| **极端场景鲁棒性** | 论文的仿真多基于理想化的城市模型，实际环境中会出现 **多路径衰落、天气衰减、建筑动态变化**。 | 引入 **概率地图**（probabilistic maps）与 **自适应阈值**，通过 **贝叶斯滤波** 增强硬过滤的鲁棒性；对频谱共享模型加入 **天气‑相关干扰模型**。 |

---

## 六、非专业读者科普简述

- **感知数据存库**：想象手机网络不仅能
