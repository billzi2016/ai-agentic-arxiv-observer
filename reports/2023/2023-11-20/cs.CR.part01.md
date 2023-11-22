# 2023-11-20 · cs.CR · Part 1/1

> 论文数：14 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑11‑20 cs.CR（计算与数学‑密码学）当日研究动态报告**  
（共 14 篇论文，全文基于摘要信息撰写，未进行任何推断）

---

## 一、引言  

本报告聚焦 2023 年 11 月 20 日在 **cs.CR**（密码学与安全）板块出现的最新论文。通过对标题与摘要的系统梳理，发现本日的研究热点主要集中在以下四大主题：

| 主题 | 涉及论文（编号） | 关键关键词 |
|------|----------------|------------|
| 1️⃣ AI 大模型安全与对抗攻击 | 1、6、10、12 | Prompt‑injection、可转移攻击、对抗补丁、防御‑ODDR/DefensiveDR |
| 2️⃣ 信任评估与整体安全框架（电网、IoT、软件供应链） | 2、3、4、11 | Trust‑assessment、ICT‑Enabled Grid、Software Supply‑Chain、SDN‑IDS |
| 3️⃣ 区块链与后量子安全（VRF、不可复制密码学） | 5、8、13 | Post‑Quantum VRF、Ring‑LWE、Unclonable Cryptography、Safe‑House |
| 4️⃣ 轻量化 IoT/WoT 通信安全与深度学习检测 | 7、9、14 | 资源受限加密、NFC‑BMS、DL‑vs‑ML 网络流量分析 |

下面逐一展开，对每个主题的共性进行概括性阐述，再细致介绍每篇论文的独到贡献、技术手段、实验对象及潜在应用场景。报告兼顾 **科普**，力求让非专业读者也能把握核心要点。

---

## 二、主题 1：AI 大模型安全与对抗攻击  

### 2.1 研究共性与趋势  

- **对大语言模型（LLM）和视觉模型的攻击** 正在从 **输入层（Prompt、Patch）** 向 **跨模型、跨任务的可迁移性** 拓展。  
- 防御思路从 **特征层面检测（异常检测、维度约简）** 到 **整体系统层面的鲁棒性增强**。  
- **模型无关（model‑agnostic）** 成为防御方案的热点，强调在黑箱或白箱环境下均能工作。  

### 2.2 代表性论文  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验与评估 |
|------|------|----------|-----------|------------|
| **1** | *Assessing Prompt Injection Risks in 200+ Custom GPTs* | 首次大规模实证 200+ 用户自定义 GPT，揭示 **Prompt Injection** 能窃取系统提示（system prompt）和上传文件。 | 通过**对抗性 Prompt** 测试，评估现有“自定义”功能的安全薄弱点。 | 统计式安全评估并给出潜在缓解措施，呼吁构建更完善的安全框架。 |
| **6** | *Beyond Boundaries: A Comprehensive Survey of Transferable Attacks on AI Systems* | 提出 **六维转移 taxonomy**（跨实例、跨域、跨模态、跨模型、跨任务、跨硬件），系统梳理 **7 大类可转移攻击**（evasion、backdoor、data‑poisoning、model‑stealing、model‑inversion、membership inference、side‑channel）。 | 统一框架帮助研究者定位攻击的**转移路径**；概述提升 **transferability** 的数据增广与优化技巧。 | 通过文献计量分析，指出当前防御技术的短板与未来研究方向。 |
| **10** | *ODDR: Outlier Detection & Dimension Reduction Based Defense Against Adversarial Patches* | 提出 **ODDR** 三阶段防御流水线（Fragmentation → Segregation → Neutralization），利用统计异常检测与**维度约简**去除补丁噪声。 | **模型无关**；兼容 CNN 与 Transformer；对 **图像分类、目标检测、深度估计** 均有提升。 | 在 GoogleAp 攻击下，将准确率从 39.26% 提升至 **79.1%**，显著优于 LGS、Jujutsu、Jedi 等已有防御。 |
| **12** | *DefensiveDR: Defending against Adversarial Patches using Dimensionality Reduction* | 采用 **SVD** 与 **t‑SNE** 两种降维技术，将原始图像投射至低维子空间以抑制局部扰动。 | 强调 **超参数化的保留变异度**（保留信息量），实现 **黑箱/白箱** 双场景防御。 | 在 LaVAN 与 GoogleAp 攻击下，准确率从 38.8% 提升至 **66.2%**，超过 LGS（53.86%）和 Jujutsu（60%）。 |

### 2.3 小结  

- **Prompt‑injection** 与 **patch‑based** 对抗攻击是当前 LLM 与视觉模型最紧迫的威胁。  
- 防御侧向 **异常检测 + 维度约简** 双管齐下表现出色，且不依赖特定模型结构，是**通用防御**的有力候选。  
- 《Beyond Boundaries》提供的统一 taxonomy 为后续 **跨模态/跨硬件** 防御策略的设计提供了理论指引。

---

## 三、主题 2：信任评估与整体安全框架（电网、IoT、软件供应链）  

### 3.1 研究共性与趋势  

- 随着 **数字化、自动化** 越来越深入关键基础设施（如电网），**信任（trust）** 成为评估系统整体健康的核心度量。  
- 研究聚焦 **多维度信任要素**（功能正确性、数据可用性、时效性、安全性、可靠性），并尝试将其 **量化** 用于具体服务（状态估计、GOOSE 消息等）。  
- 在 **软件供应链** 方向，引入 **Log Model** 对 FOSS 组件间的威胁传播进行系统化分析，突破单点漏洞评估的局限。  

### 3.2 代表性论文  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/案例 |
|------|------|----------|-----------|-----------|
| **2** | *Applying Trust for Operational States of ICT-Enabled Power Grid Services* | 将 **trust assessment** 跨层次（功能、数据、服务）引入 **CPES（Cyber‑Physical Energy Systems）**，并在 **状态估计** 与 **协同电压控制** 两大典型服务上展示。 | 建立 **trust facets**（功能正确性、数据可用性、时效性等）的解释框架；通过 **数据正确性估计** 提升网格服务可靠性。 | 使用两套示例服务进行案例分析，阐明不同 trust facet 的解读方式。 |
| **3** | *Trust‑based Approaches Towards Enhancing IoT Security: A Systematic Literature Review* | 系统梳理 23 篇 **trust‑based** IoT 安全文献，归纳 **三大类**（Observation‑Based、Knowledge‑Based、Cluster‑Based）防御技术。 | 通过 **系统性文献回顾** 明确现有方法的共性与局限，提出 **开放问题** 与未来方向。 | 统计型分析，指出研究偏向 **观察** 与 **知识** 方法，缺乏 **聚类** 的深度探索。 |
| **4** | *Assessing the Threat Level of Software Supply Chains with the Log Model* | 提出 **Log Model** 用于 **FOSS 供应链** 的威胁层级评估，能够捕获 **组件交互** 与 **威胁传播** 的完整路径。 | 融合 **信息捕获** 与 **威胁传播分析**，超越传统 **SCA（Software Composition Analysis）** 与 **攻击树** 的单点视角。 | 通过案例演示模型如何评估不同软件组件的威胁等级，强调交互效应。 |
| **11** | *SDN‑Based Dynamic Cybersecurity Framework of IEC‑61850 Communications in Smart Grid* | 在 **SDN（Software‑Defined Networking）** 环境下实现 **混合 IDS**，检测并阻断 **IEC‑61850 GOOSE** 消息的恶意注入。 | 利用 **OpenFlow** 控制平面动态监控；在检测到攻击后 **定位故障点并封禁端口**。 | 在硬件‑in‑the‑loop（HIL）测试床上验证，展示对数字化变电站的实时防护能力。 |

### 3.3 小结  

- **信任评估** 正从概念走向 **可量化、可操作** 的指标体系，已在电网状态估计与电压控制等关键服务中初步落地。  
- **IoT** 与 **软件供应链** 仍主要停留在 **文献综述** 与 **模型构建** 阶段，亟需真实环境的实证验证。  
- **SDN** 为电网通信提供了灵活的 **动态防御** 能力，展示了软硬件协同的安全新模式。

---

## 四、主题 3：区块链与后量子安全（VRF、不可复制密码学）  

### 4.1 研究共性与趋势  

- 随着 **量子计算** 潜在威胁的升温，越来越多工作将 **后量子密码（Post‑Quantum）** 与 **区块链** 结合，目标是 **在链上实现可验证的随机性** 同时保持 **隐私** 与 **低 gas 成本**。  
- **不可复制（unclonable）** 机制被提出用于 **量子货币、复制保护、加密** 等新型区块链功能，强调 **量子不可克隆性** 与 **安全多方计算** 的协同。  

### 4.2 代表性论文  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/实现 |
|------|------|----------|-----------|-----------|
| **5** | *Private and Secure Post‑Quantum Verifiable Random Function with NIZK Proof and Ring‑LWE Encryption in Blockchain* | 首次在区块链上实现 **后量子 VRF**，使用 **Ring‑LWE 加密** 生成伪随机序列，兼顾 **隐私（NIZK）** 与 **可验证性**。 | **双层架构**：链上/链下交互降低 gas 消耗；采用 **Chaum‑Pedersen** 同等性证明 + **Fiat‑Shamir** 转化。 | 在 Solidity 中实现合约，使用 **NIST SP800‑22** 随机性测试取得 **98.86%** 通过率。 |
| **8** | *A Modular Approach to Unclonable Cryptography* | 引入 **Unclonable Puncturable Obfuscation (UPO)**，并基于其构造 **量子货币、复制保护、不可克隆加密等** 多种原语。 | 设定 **puncturable security** 与 **preimage‑sampleability** 条件，实现对任意满足安全性的功能的 **复制保护**；提供 **后量子安全** 的安全假设（sub‑exponential iO、LWE、Simultaneous Inner Product）。 | 给出 **候选构造** 与两种安全证明，展示在 **plain model**（非随机预言模型）下的可行性。 |
| **13** | *DeFi Security: Turning The Weakest Link Into The Strongest Attraction* | 提出 **Safe‑House** 机制——在智能合约层面通过 **一次性密码（One‑Time Password, OTP）** 思想实现 **资产转移的上限保护**。 | 结合 **区块链的原生密码学** 与 **一次性下次密码（One‑Time Next Time Password, OTNTP）**；进一步提供 **威胁评估模型** 与 **与外部收益协议的安全交互** 方案。 | 通过数学模型与实现指引，展示在 DeFi 协议中如何限制单次损失，提高整体系统韧性。 |

### 4.3 小结  

- **后量子 VRF** 已在实际链上实现，可为 **共识、抽奖、随机选举** 等场景提供量子安全的随机源。  
- **UPO** 为 **不可复制密码学** 打开了模块化、可组合的路径，预示着未来 **量子货币** 与 **软件复制保护** 的实用化可能。  
- **DeFi 安全** 通过 **Safe‑House** 将传统的 “一次性密码” 迁移到区块链，实现 **资产损失上限** 与 **跨协议安全**，对抗日益频繁的智能合约攻击。

---

## 五、主题 4：轻量化 IoT/WoT 通信安全与深度学习流量检测  

### 5.1 研究共性与趋势  

- **资源受限** 的无线终端（WoT、TinyIoT）在安全需求上与 **传统加密**（PKC、SKC）产生冲突，导致 **内存、带宽、计算** 资源紧张。  
- **NFC** 被探索用于 **电池管理系统（BMS）** 的无线监控，配合轻量安全层实现 **身份认证** 与 **数据保密**。  
- **深度学习（DL）** 已展现出在 **网络流量特征自动提取** 上相较于传统机器学习（ML）更高的效率与精度，推动 **IoT 入侵检测** 的模型升级。  

### 5.2 代表性论文  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/实现 |
|------|------|----------|-----------|-----------|
| **7** | *Secure Data Transmission over Insecure Radio Channel in Wireless of Things (WoT) Network* | 分析了 **PKC、SKC、KPS** 在上万节点 WoT 网络中的 **资源饥饿**（memory、带宽）问题，指出现有方案在 **密文膨胀** 与 **带宽占用** 上的缺陷。 | 强调 **新型轻量化安全机制** 的必要性，呼吁突破传统加密的“密文大于明文、带宽高于原始”局限。 | 摘要未给出具体方案，但提供了 **问题定位** 与 **后续研究方向** 的明确指引。 |
| **9** | *A Novel Secure NFC‑based Approach for BMS Monitoring and Diagnostic Readout* | 将 **NFC** 融入 **BMS**（Battery Management System）实现 **无线电池状态读取**；在 NFC 之上加装 **轻量安全层** 保障 **身份认证** 与 **机密性**。 | 通过 **原型实现** 验证方案可行性，解决 **有线接入困难** 与 **包装层阻隔** 问题。 | 原型实验展示了 NFC 读取的成功率与安全加密的性能，证明在仓储环境中的实际适用性。 |
| **14** | *Enhancing IoT Security via Automatic Network Traffic Analysis: The Transition from Machine Learning to Deep Learning* | 将 **PCAP** 流量转换为 **图像**，利用 **DL** 直接对图像进行分类，实现 **攻击检测** 与 **设备类型识别**。 | 对比 **ML 手工特征**（约 29 ms/包）与 **DL 自动特征**（约 2.9 ms/包），显著降低 **特征提取时间** 并提升检测精度。 | 在多份公开 IoT 数据集上实验，DL 在 **攻击检测** 上表现优于 ML，且在 **设备识别** 上保持相当水平。 |

### 5.3 小结  

- **WoT** 场景仍缺乏成熟的 **轻量化加密方案**，现有研究主要在 **问题定位** 与 **需求分析** 阶段。  
- **NFC+安全层** 为 **BMS** 的无线监控提供了实用
