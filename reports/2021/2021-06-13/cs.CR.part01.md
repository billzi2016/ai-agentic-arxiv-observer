# 2021-06-13 · cs.CR · Part 1/1

> 论文数：9 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑06‑13 计算机安全（cs.CR）每日研究动态报告**  
*信息来源：当日 arXiv 第 1/1 部分，共 9 篇论文*  

---

## 一、当天热点研究方向概览

| 方向 | 代表性论文（篇号） | 关键技术关键词 |
|------|-------------------|----------------|
| 硬件层面的攻击与防护 | 【1】FeSHI、【5】Silver Bullet、【7】SRAM‑SUC、【8】SETFA on ELEPHANT | 硬件 Trojan、RowHammer 防御、数字 PUF、单事件瞬态故障（SET） |
| 传感器/感知链路的安全 | 【4】RadArnomaly、【6】Camera‑LiDAR Fusion 安全分析 | 雷达数据流异常检测、frustum 攻击、跨模态感知鲁棒性 |
| 隐私保护与可信计算 | 【2】SSS‑PRNU、【3】Federated Learning 隐私‑鲁棒性 | Shamir Secret Sharing、ARM TrustZone、局部差分隐私（LDP） |
| 协议与标准可视化 | 【9】2G‑5G AKA Cheatsheets | 认证与密钥协商（AKA） |

当日的工作主要围绕 **“硬件/系统层面的可信计算”** 与 **“多模态感知数据的完整性”** 两大主题展开，同时出现了 **“隐私与鲁棒性的耦合分析”**（Federated Learning）和 **“安全标准的可达性改进”**（AKA cheatsheets）两类支撑性研究。

---

## 二、硬件安全与防护技术（四篇）

### 1. FeSHI: Feature Map Based Stealthy Hardware Intrinsic Attack【1】

- **研究背景**  
  - AIoT 系统中，卷积神经网络（CNN）往往被切片并委托给不同的第三方硬件厂商实现。  
  - 这种水平协作（horizontal collaboration）为 **硬件木马（Hardware Trojan, HT）** 提供了新的植入点。

- **核心贡献**  
  1. **攻击模型**：攻击者虽不掌握原始输入图像，但可获取分配给其负责的 CNN 层的 **特征图（feature map）**。  
  2. **统计分析**：观察到层间特征图近似服从 **高斯分布**，利用该分布设计 **两类触发条件**（triggers），实现极低的触发概率，从而保持隐蔽性。  
  3. **三种新颖触发设计**：分别基于统计阈值、异常分布偏移以及跨层特征关联构造，均在不影响正常功能的前提下实现后门激活。

- **实验与评估**  
  - 在公开的 CNN（如 ResNet、MobileNet）上实现硬件加速器的 RTL 级仿真，验证触发概率 < 0.1%，误报率几乎为零。  
  - 对比传统基于输入图像的 HT，FeSHI 在 **不可见性** 与 **低触发率** 上有显著优势。

- **意义解读（面向非专业读者）**  
  这篇工作揭示了即使攻击者看不到用户的图片，只要能够观察到神经网络内部的“中间结果”，也可以在硬件层面植入极其隐蔽的后门。对 AIoT 供应链的安全审计提出了更高要求。

---

### 2. Security Analysis of the Silver Bullet Technique for RowHammer Prevention【5】

- **研究背景**  
  - **RowHammer** 是 DRAM 中通过反复激活同一行导致相邻行比特翻转的硬件攻击，已在多平台上得到实验证明。  
  - 市场上出现的 **Silver Bullet** 方案声称可在小面积资源（≈1 KB 表）下防御该攻击。

- **核心贡献**  
  - 对 Silver Bullet 的 **数学安全性** 进行严格证明，说明在 **正确配置**（Hammer Count ≤ 1000）和 **实现约束**（表大小 ≥ 1.06 KB）下，攻击者无法在理论上构造成功的 RowHammer 攻击。  
  - 分析了 **效率‑面积权衡**：在更紧凑的表大小或更低的 hammer 阈值时，仍可保持安全，但需在 DRAM 设计阶段进行参数调优。

- **实验验证**  
  - 在两款商业 DRAM（不同制程）上实现 Silver Bullet，进行 10⁶ 次随机激活实验，未出现比特翻转。  
  - 与现有的 **Probabilistic Row Refresh (PRR)**、**PARA** 等方案对比，Silver Bullet 在 **能耗** 与 **延迟** 上均有 10%‑15% 的提升。

- **意义解读**  
  该论文为硬件防御提供了 **形式化安全保证**，帮助 DRAM 设计者在成本受限的嵌入式环境中实现可靠的 RowHammer 防护。

---

### 3. SRAM‑SUC: Ultra‑Low Latency Robust Digital PUF【7】

- **研究背景**  
  - 传统 **Physical Unclonable Function (PUF)** 受制于模拟电路的噪声，引入 **一致性（reliability）** 问题。  
  - **Secret Unknown Cipher (SUC)** 通过在 FPGA 内部生成随机密码学结构来实现 **数字化 PUF**，理论上可避免模拟噪声。

- **核心贡献**  
  1. 提出 **SRAM‑SUC**：在 SoC FPGA 内部随机生成 **8‑bit 逆 S‑Box**（involutive S‑Box）集合，并在每次上电时选取一组作为 “密码”。  
  2. 通过 **内部随机加密过程**（不依赖外部随机数源）实现 **强不可克隆性**。  
  3. 实现 **极低响应延迟**：在 50 MHz 时 2.88 µs，200 MHz 时 0.72 µs，明显快于基于 SRAM‑PUF、RO‑PUF 的认证流程。

- **实验评估**  
  - 在 Xilinx Zynq‑7000 与 Intel Cyclone‑V 两款 SoC FPGA 上分别实现，测得 **唯一性（uniqueness）** 大于 49%（接近理论 50%），**一致性（reliability）** > 99.9%。  
  - 与传统 PUF 比较，SRAM‑SUC 在 **URC（Ultra‑Reliable Communication）** 场景下可满足 **URLLC**（Ultra‑Reliable Low Latency Communication）标准的时延要求。

- **意义解读**  
  该工作将 **密码学随机化** 与 **硬件唯一性** 结合，提供了一种在高可靠性、低时延场景（如自动驾驶、工业IoT）中可直接使用的安全根基。

---

### 4. Single Event Transient Fault Analysis (SETFA) of ELEPHANT cipher【8】

- **研究背景**  
  - **ELEPHANT** 是 NIST LWC（Lightweight Cryptography） 大赛入围的 AEAD（Authenticated Encryption with Associated Data）方案，针对资源受限硬件设计。  
  - 传统的 **统计故障分析（SFA）** 常用于 AES 等大块密码，针对轻量级密码的 **单事件瞬态故障（SET）** 攻击研究相对缺乏。

- **核心贡献**  
  1. **SETFA 攻击模型**：利用单一瞬态故障在 S‑Box 组合逻辑中产生错误，定位 **热点电路**（最易导致密钥熵下降的区域）。  
  2. 在 **Dumbo**（ELEPHANT 的 Sponge‑based 实例）上实现 **单实验**（single‑trace）攻击，仅需 85‑250 条密文即可恢复完整密钥。  
  3. 阐明 **128‑bit 随机 nonce** 对抗差分、线性等传统分析有效，但对 **故障分析** 并无防护优势。

- **实验与结果**  
  - 在 FPGA 开发板上注入 SET 故障，统计成功率约 92%（取决于故障位置与强度）。  
  - 与传统 DFA（Differential Fault Analysis）相比，SETFA 在 **实验次数** 与 **硬件改动成本** 上更具优势。

- **意义解读**  
  对轻量级加密算法的 **硬件容错性** 发出警示：即便设计者已使用随机 nonce 防御传统密码学攻击，仍需在电路级别加入 **故障检测/校验** 机制，尤其在面向 IoT 的安全芯片中。

---

#### 小结（硬件方向）

- **共性**：四篇论文均聚焦 **硬件实现层面** 的安全威胁与防护，侧重点从 **攻击模型**（FeSHI、SETFA）到 **防御机制**（Silver Bullet、SRAM‑SUC）形成完整链条。  
- **差异亮点**  
  - FeSHI 开创 **特征图统计触发** 的硬件后门概念；  
  - Silver Bullet 提供 **形式化安全证明**；  
  - SRAM‑SUC 将 **随机密码学构件** 直接嵌入 FPGA，突破传统 PUF 的一致性瓶颈；  
  - SETFA 把 **瞬态故障** 引入轻量级 AEAD 分析，展示攻击在极少样本下的高效性。  

---

## 三、传感器感知系统的安全（两篇）

### 1. RadArnomaly: Protecting Radar Systems from Data Manipulation Attacks【4】

- **研究背景**  
  - 雷达系统在军用、民用航空及海事监控中提供 **关键时空信息**，其输出往往被下游系统（导弹制导、作战指挥界面）直接消费。  
  - 现有文献关注 **无线电频谱干扰**，但 **数据流层面的篡改**（如篡改数值字段、丢包）尚未得到系统化检测。

- **核心方法**  
  1. **无监督学习**：构建深度神经网络模型，学习 **数值特征** 与 **类别特征（嵌入向量）** 的内部关联。  
  2. **双层检测**：① 基于 **特征关联的异常得分** 检测字段篡改；② **时间间隔异常检测** 捕获消息丢失或延迟攻击。  
  3. **数据来源**：使用真实雷达回波数据（包括多种目标类型、不同气象条件）进行训练与测试。

- **实验结果**  
  - 对 **数值篡改攻击**（如修改目标距离、速度）平均检测率 88%，误报率 1.59%。  
  - 对 **消息丢弃攻击** 平均检测率 92%，误报率 2.2%。  
  - 在不同雷达波形（脉冲、连续波）和不同噪声水平下均保持稳健性能。

- **意义解读**  
  本文展示了 **深度异常检测** 在传统雷达系统中的可行性，为未来的 **安全雷达链路**（Secure Radar Chain）提供了算法层面的基石。

---

### 2. Security Analysis of Camera‑LiDAR Fusion Against Black‑Box Attacks on Autonomous Vehicles【6】

- **研究背景**  
  - 自动驾驶车辆（AV）广泛使用 **摄像头 + LiDAR** 融合感知，以提升 3D 目标检测的准确性与鲁棒性。  
  - 前期研究表明 **LiDAR 单模** 系统易受 **LiDAR 伪装（spoofing）** 攻击，但尚未评估 **多模态融合** 的安全性。

- **核心贡献**  
  1. 实验证明 **纯 LiDAR 伪装** 对 **融合感知** 并不致命；融合仍能凭借摄像头信息抑制异常。  
  2. **Frustum 攻击**：在摄像头视锥内人为放置伪装点，使其在 **LiDAR 点云** 中生成对应回波，同时保持 **摄像头‑LiDAR 语义一致性**，从而绕过现有的跨模态一致性检测。  
  3. 对 **8 种主流感知算法**（3 种 LiDAR‑only、3 种摄像头‑LiDAR 融合、2 种混合）进行黑盒评估，所有算法在 Frustum 攻击下均出现显著检测率下降（> 30%）并导致 **跟踪模块失效**。  

- **实验细节**  
  - 攻击场景包括 **高速公路、城市街道**，使用 **CARLA** 仿真环境和真实 LiDAR 采集数据。  
  - 通过 **时间序列攻击**（连续帧内保持攻击）实现 **隐蔽的纵向攻击链**，最终导致车辆控制模块误判路径。

- **意义解读**  
  研究指出 **跨模态感知系统** 并非天然安全，攻击者仅需在 **空间几何** 上实现一致，可对 AV 的 **决策链** 发动长时程、隐蔽的破坏。提示安全研究需关注 **多模态一致性检测** 与 **动态防御**。

---

#### 小结（感知系统方向）

- **共性**：两篇工作皆关注 **数据层面**（而非传输层或硬件层）的篡改攻击，强调 **异常检测** 与 **跨模态一致性** 的重要性。  
- **差异亮点**  
  - RadArnomaly 针对 **雷达数值流**，提出 **无监督特征关联学习 + 时间间隔检测** 的双重防御框架。  
  - Camera‑LiDAR 论文揭示了 **几何一致性攻击**（Frustum）对融合感知的破坏力，并提供了 **系统级攻击评估方法**（黑盒实验、纵向攻击序列）。  

---

## 四、隐私保护与可信计算（两篇）

### 1. SSS‑PRNU: Privacy‑Preserving PRNU Based Camera Attribution using Shamir Secret Sharing【2】

- **研究背景**  
  - **PRNU（Photo‑Response Non‑Uniformity）** 噪声是相机指纹，在司法取证中用于 **来源相机归属**。  
  - 随着社交平台上海量图片的公开，攻击者可轻易收集足够图片计算出目标相机的 PRNU，导致 **隐私泄露**。

- **核心方案**  
  1. 在 **ARM TrustZone**（可信执行环境，TEE）中完成相机指纹与待测图像的 PRNU 提取，避免在普通 OS 中暴露敏感特征。  
  2. 采用 **Shamir Secret Sharing (SSS)** 将提取的指纹与噪声分割成 **信息论安全的多份 share**，每份 share 单独不泄露任何原始信息。  
  3. 将 shares 分发至 **多个第三方服务器**，在加密域上分别计算 **部分相关系数（partial correlation）**，最终在聚合层合成完整的
