# 2023-05-16 · cs.CR · Part 1/1

> 论文数：21 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑05‑16  cs.CR（密码学与安全） 研究动态报告**  
*共 21 篇论文（第 1/1 部分）*  

---

## Ⅰ 热点方向概览

| 序号 | 方向 | 代表性关键词（英文原词） |
|------|------|--------------------------|
| 1 | **基于数据驱动的网络/物联网安全检测** | malicious website detection、searchable encryption、RF device authentication、open‑set detection |
| 2 | **联邦学习 + 区块链的可信协同** | federated learning、smart contract、blockchain storage、privacy‑preserving ensemble |
| 3 | **物理层安全与侧信道攻击** | thermal covert‑channel、UWB ranging attack、physical‑layer authentication、secret key generation (SKG) |
| 4 | **硬件/系统可信计算** | SmartSSD、FPGA、SEV + SGX remote attestation、hardware trojan (HT) insertion‑detection |
| 5 | **区块链与密码学新原语** | quantum noise stream cipher、non‑malleable secret sharing、UTXO smart‑contract compilation |
| 6 | **隐私保护与电子投票/移动支付** | blind signatures、four‑factor authentication、steganography (Babushka) |
| 7 | **系统级安全评估平台** | WATTSON (cyber‑physical power‑grid testbed)、airworthiness cyber‑security (CSA) |

> **总体趋势**：  
> ① **数据驱动 + 隐私保护** 正在渗透几乎所有传统安全子场景，尤其是 IoT、网页、RF 设备的检测；  
> ② **联邦学习与区块链的融合** 成为实现多方协作、可审计、可追溯的主流思路；  
> ③ **物理层的侧信道与时钟误差** 被重新审视，出现了 Thermal、UWB、PHY‑ML 等新型攻击与防御；  
> ④ **硬件层面的自动化对抗**（RL‑驱动的硬件 Trojan）以及 **跨‑TEE 远程验证**（SGX + SEV）开启了跨平台可信计算的可能；  
> ⑤ **密码学原始安全模型**（非可篡改共享、量子噪声流密码）仍在理论层面持续深化。

下面按方向细化各篇论文的核心贡献、方法特点、实验验证以及值得关注的创新点。

---

## Ⅱ 代表性工作及共性分析  

### 1️⃣ 基于数据驱动的网络与 IoT 安全检测  

**共性**：全部聚焦 **“特征‑模型‑扩展”** 的流水线，强调 **数据预处理、特征提取、模型构建** 三阶段的系统化；并在 **隐私保护**（前向/后向隐私、差分隐私）或 **多模态时序特性**（RF 信号）上进一步扩展。  

| 编号 | 论文标题 | 主要贡献 | 方法亮点 | 实验对象/数据集 |
|------|----------|----------|----------|-----------------|
| [1] | *A Review of Data‑driven Approaches for Malicious Website Detection* | 首次系统化梳理 **数据‑特征‑模型‑扩展** 四段流水线，比较传统方法与深度学习模型，提出未来挑战（数据不平衡、对抗样本） | 详细对比 CNN、RNN、Transformer 等最新深度模型 | 多个公开恶意网站数据集（如 Alexa、URLNet 等） |
| [6] | *A Multi‑Client Searchable Encryption Scheme for IoT Environment* | 提出支持 **前向‑后向隐私**、**动态更新**、**去中心化存储** 的对称可搜索加密（SSE）方案 | 采用 *Bloom filter + PRF* 设计，实现最小化撤销成本 | IoT 场景（智能城市、医疗）模拟；对比 **SEAL**, **SSE‑FES** 等基准 |
| [18] | *HiNoVa: A Novel Open‑Set Detection Method for Automating RF Device Authentication* | 首创 **CNN‑LSTM 隐状态** 用于 **open‑set RF 设备识别**，显著提升 **AUPRC** | 将时间序列的隐藏状态作为开放集判别特征 | LoRa、Wireless‑WiFi、Wired‑WiFi 三类 RF 数据集 |
| [19] | *Four Factor Authentication with emerging cybersecurity for Mobile Transactions* | 融合 **密码登录‑OTP‑地理位置‑人脸识别** 四因子，利用 **Babushka 隐写** 将认证信息藏于图像 | 采用多模态生物特征 + 隐写技术实现“信息在图像中” | 移动支付模拟实验，攻击成本评估 |

**差异与亮点**  
- **[1]** 为**综述**，突出 **深度学习模型的比较** 与 **数据特征工程的最新进展**；  
- **[6]** 侧重 **多客户端** 场景，提出 **去中心化** 与 **撤销成本低** 的实现细节，填补了传统单客户端 SSE 的空白；  
- **[18]** 把 **open‑set** 思想引入 **RF 时序信号**，创新点在于利用 **卷积‑LSTM 隐状态** 而非传统特征；  
- **[19]** 将 **四因子** 与 **图像隐写** 结合，探索了 **非传统媒介**（图像）在移动支付中的安全潜力。

### 2️⃣ 联邦学习 + 区块链的可信协同  

**共性**：均使用 **智能合约（smart contract）** 以确保 **训练过程可审计、模型完整性可验证**，并在 **去中心化存储** 上保存全局模型与策略。  

| 编号 | 论文标题 | 核心框架 | 关键技术 |
|------|----------|----------|----------|
| [3] | *Smart Policy Control for Securing Federated Learning Management System* | 在 FL 参与方部署 **本地训练策略合约**，全局聚合由 **聚合策略合约** 控制，模型与策略上链 | 采用 **Ethereum**‑兼容区块链，实验使用 **MNIST、CIFAR‑10**，验证模型完整性和抗篡改性 |
| [5] | *Trustworthy Privacy‑preserving Hierarchical Ensemble and Federated Learning in Healthcare 4.0 with Blockchain* | **层次化集成学习 + FL**，支持 **异构模型**（不同机构可使用不同网络结构） | 基于 **Secure Multi‑Party Computation (MPC)** 与 **区块链审计**，实验用 **医疗影像数据集**（如 NIH ChestX‑ray） |
| [7] | *Privacy‑Preserving Ensemble Infused Enhanced Deep Neural Network Framework for Edge Cloud Convergence* | 边缘服务器完成 **DP‑强化 DNN** 训练，云端进行 **模型集成**，使用 **Transfer Learning** | 引入 **差分隐私噪声** 与 **模型蒸馏**，在 **IoT‑healthcare** 场景（血糖、心电）上实现 2‑3% 精度提升 |
| [9] | *Trust‑Worthy Semantic Communications for the Metaverse Relying on Federated Learning* | 将 **语义通信** 与 **FL** 融合，实现 **低比特率多模态传输** 与 **隐私保护** | 通过 **FedAvg** + **semantic encoder/decoder**，在 **虚拟/增强现实** 数据集上评估延迟与保密性 |

**差异与亮点**  
- **[3]** 强调 **本地训练策略可审计**，是首个使用 **智能合约验证本地梯度合法性** 的工作。  
- **[5]** 引入 **层次化** 与 **异构模型**，突破了多数 FL 框架只能统一网络结构的限制。  
- **[7]** 结合 **差分隐私** 与 **Transfer Learning**，在 **边缘算力受限** 的前提下实现 **高精度集成模型**。  
- **[9]** 把 **semantic communication**（语义压缩）搬到 **Metaverse** 场景，展示了 **FL 在多模态、低带宽环境** 的潜在价值。

### 3️⃣ 物理层安全与侧信道攻击  

| 编号 | 论文标题 | 攻击/防御焦点 | 创新点 | 实验/评估 |
|------|----------|---------------|--------|-----------|
| [2] | *Security Evaluation of Thermal Covert‑channels on SmartSSDs* | **热信道**：利用 SSD 发热 → FPGA 温度测量 | 首次展示 **同一 SmartSSD 多租户** 可实现 **热通信**，延迟数分钟 | 实验在 **Xilinx FPGA + NVMe SSD** 上，成功传输 8‑bit 信息 |
| [8] | *A SKG Security Challenge: Indoor SKG Under an On‑The‑Shoulder Eavesdropping Attack* | **秘密密钥生成（SKG）** 在室内 **肩部窃听** 场景 | 完整实现 **全链路 SKG**（信道估计、信息公开、提取）并公开 **数据集、密文、代码**，提出 **物理层安全挑战** | 四组室内实验，提供 **条件最小熵** 评估 |
| [15] | *Time for Change: How Clocks Break UWB Secure Ranging* | **UWB 距离测量** 受时钟误差影响 | 两种新攻击 **Mix‑Down**（针对 IEEE 802.15.4z） 与 **Stretch‑and‑Advance**（针对 IEEE 802.15.4ab） ，理论/实测 **距离误差** 达 90 m | 在商业 UWB 芯片上实测，提供 **硬件防护建议** |
| [20] | *Physical Layer Authentication and Security Design in the Machine Learning Era* | **PHY‑auth** 与 **安全传输** 的 ML 方法 | 系统化划分 **ML‑aided PHY‑authentication** 与 **ML‑aided secure PHY transmission**，列举 **CNN、RNN、GNN** 等专用算法 | 通过 **仿真** 验证 **BER** 与 **误认率** 改进 |
| [18] (同上) | *HiNoVa* | **RF 设备身份认证** | 利用 **open‑set 检测** 抵御未知设备伪装 | 在 LoRa、Wi‑Fi 测试集上提升 **AUPRC** 30%+ |

**趋势解读**  
- **热侧信道**（[2]）说明 **云端 FPGA+SSD 组合** 在多租户环境下的 **跨硬件信息泄露** 风险，需要硬件厂商在 **热隔离** 与 **功耗监控** 上做出防护。  
- **UWB 时钟攻击**（[15]）凸显 **物理层协议信号完整性** 对 **时钟同步** 的依赖，未来的标准修订将必须加入 **时钟校准与随机化**。  
- **SKG 挑战**（[8]）与 **PHY‑ML**（[20]）的结合表明 **数据驱动方法** 正在向 **真实物理安全** 迁移，**机器学习** 可用于 **检测异常信道特征**，但也可能被对手利用进行 **对抗性训练**。  

### 4️⃣ 硬件/系统可信计算  

| 编号 | 论文标题 | 可信计算模型 | 关键技术 |
|------|----------|--------------|----------|
| [2] | Thermal covert‑channel on SmartSSDs | **SmartSSD** (SSD + FPGA) | **Ring‑oscillator** 温度测量、热耦合通道 |
| [11] | Flexible remote attestation of pre‑SNP SEV VMs using SGX enclaves | **SEV VM** + **SGX** 远程验证 | **Trusted Guest Owner**（SGX enclave）实现 **SGX‑like attestation** for SEV, formal verification via **Tamarin** |
| [17] | Trojan Playground: RL Framework for HT Insertion and Detection | **硬件 Trojan** | **Reinforcement Learning** 生成插入点，**多目标 RL** 生成检测向量 |
| [12] | WATTSON: Comprehensive Impact of Cyberattacks on Power Grids | **Cyber‑Physical Power‑Grid** 仿真平台 | 整合 **通信网络** 与 **电力系统**，复现 **Industroyer** 等真实攻击 |
| [10] | Challenges with the Application of Cyber Security for Airworthiness (CSA) | **航空安全** | 综述 **DO‑326A / ED‑202A** 标准在现役机型的 retro‑active 应用障碍 |

**亮点**  
- **[11]** 将 **SGX**（软件栅栏） 与 **SEV**（硬件栅栏） 进行**跨‑TEE 远程 attestation**，证明了 **“可信客体+可信宿主”** 的可行性，为 **多云/异构硬件** 环境提供了统一的安全根基。  
- **[17]** 首次把 **强化学习** 用于 **硬件 Trojan 的自动生成** 与 **自适应检测**，突破了传统基于经验规则的 **HT 基准集** 的局限。  
- **[12]** 提供的 **WATTSON** 环境实现了 **通信层＋物理层** 双向耦合的完整仿真，验证了 **Industroyer** 等复杂攻击对电网的全局
