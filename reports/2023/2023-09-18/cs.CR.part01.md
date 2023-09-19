# 2023-09-18 · cs.CR · Part 1/1

> 论文数：18 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑09‑18 cs.CR（密码学与安全）研究动态报告  

**信息来源**：该日 cs.CR 类目下的 18 篇论文（标题 + 摘要）。  
**编写原则**：全部基于摘要原文，绝不自行推断；专有名词、模型、数据集、方法名全部保留英文原文；结构化、信息密度高、兼具科普性。

---

## 1. 引言  

本日的论文覆盖了 **生成式内容安全、隐私保护的多方计算、先进持续威胁（APT）审计、形式化安全属性、汽车/嵌入式系统安全、漏洞预测与代码生成安全、可自适应系统的安全/安全‑可靠性协同分析、网络匿名性攻击、移动即服务（MaaS）隐私以及 V2X 证书管理性能** 等多个热点。  

总体来看，**“安全性与可用性/隐私的协同审计”** 正在成为跨域研究的主流趋势，**机器学习/深度学习** 被大量用于攻击检测、攻击生成以及漏洞预测，而 **形式化模型、图模型、以及高效密码协议** 则在确保理论可证明性的同时，努力降低实际部署的开销。  

以下按 **研究方向** 对论文进行归类、共性概括，并逐篇说明核心贡献、技术要点、实验对象及潜在影响。

---

## 2. 热点方向及代表性工作  

### 2.1 生成式AI（AIGC）内容的安全与隐私  
| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **[1] Security and Privacy on Generative Data in AIGC: A Survey** | 首次从 **信息安全属性**（privacy、controllability、authenticity、compliance）系统梳理 AIGC 生成数据的安全威胁与对策。 | 综合已有防护技术，给出属性层面的对策划分；提供基准数据集与统计分析。 | 综述性工作，无新实验；提供 benchmark 列表供后续实验复现。 |
| **[5] Spoofing attack augmentation: can differently‑trained attack models improve generalisation?** | 发现 **深度伪造/欺骗攻击模型** 的攻击力同样受训练条件（初始化、超参数、数据划分）影响，进而影响检测系统的鲁棒性。 | 对比 **RawNet2**、**Graph Attention Networks (GAT)** 和 **self‑supervised** 攻击模型；提出 **攻击算法层面的数据增强**（attack augmentation）以提升检测模型的泛化。 | 实验表明 GAT 与自监督模型在面对微调后攻击时仍具鲁棒性；RawNet2 易被轻微改动的攻击失效。 |

**共性**：两篇均聚焦 **生成式内容的可信度**。调查类工作提供宏观视角，实验类工作则揭示**攻击模型本身的可变性**，提示防御方必须考虑 **攻击模型的多样化训练**，而不仅仅是攻击样本的多样性。

---

### 2.2 隐私保护的安全多方计算（MPC）与高效协议  

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **[2] Online Efficient Secure Logistic Regression based on Function Secret Sharing** | 在 **两非协作服务器 + 第三方 dealer** 的模型下，实现 **在线阶段**（即实际训练）的大幅通信压缩。 | 采用 **Function Secret Sharing (FSS)** 取代传统 secret‑sharing；设计 **MPC‑friendly sigmoid 近似**；将整个训练封装为 FSS gate。 | 理论通信复杂度分析 + 实验显示在线通信量相较传统方案显著下降，保持训练精度。 |

**趋势**：将 **MPC** 与 **特定机器学习函数** 紧密耦合，目标是 **在线效率**（低时延、低通信），为 **跨机构联邦学习** 提供可落地的密码学实现。

---

### 2.3 高级持续威胁（APT）审计与可视化  

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **[3] Combating Advanced Persistent Threats: Challenges and Solutions** | 提出完整的 **基于 provenance graph（溯源图）** 的 APT 防御框架。 | ① 网络层分布式审计模型（cost‑effective lateral attack reconstruction）<br>② 基于 **trust‑oriented** 的行为检测策略<br>③ **Hidden Markov Model**（HMM）驱动的对手子图防御。 | 原型实现并通过实验验证攻击链重构、行为检测、子图防御的有效性；给出后续研究方向。 |

**共性**：与 **[4] Security Properties through the Lens of Modal Logic** 不同，**[3]** 侧重 **动态攻击路径的可视化与检测**，而 **[4]** 则聚焦 **安全属性的形式化推理**。两者共同体现了 **从系统底层到属性层面的安全建模需求**。

---

### 2.4 安全属性的形式化与逻辑推理  

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **[4] Security Properties through the Lens of Modal Logic** | 构建一套 **modal logic** 框架，能够统一表述 **confidentiality、integrity、robust declassification、transparent endorsement** 等多种安全属性的 **progress‑/termination‑sensitive** 变体。 | 框架抽象于实现细节；直接证明等价于标准定义；揭示隐藏假设与潜在缺陷。 | 通过形式化证明展示框架的表达能力；未提供实际系统实验。 |

**趋势**：提供 **语言层面的安全语义**，为后续 **自动化验证** 与 **安全属性组合** 打下理论基础。

---

### 2.5 汽车与嵌入式系统安全（从测试到物理攻击）  

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **[6] Applying Security Testing Techniques to Automotive Engineering** | 系统化 **安全回归测试（security regression testing）** 的分类；提出评估标准（抽象层级、技术、工具、成熟度等）。 | 基于严谨文献检索构建分类体系；指出研究空白与未来方向。 | 综述性工作，提供分类表与研究空白图示。 |
| **[7] Simulation of Sensor Spoofing Attacks on Unmanned Aerial Vehicles Using the Gazebo Simulator** | 在 **Gazebo** 中实现 **LiDAR / GPS** 传感器的 **spoofing 与 jamming** 攻击仿真。 | 利用 **ROS** 与 **MAVLink** 协议的漏洞注入恶意进程，实现消息篡改；验证了攻击导致 UAV 崩溃的可行性。 | 多场景实验展示攻击成功率。 |
| **[11] Modulation to the Rescue: Identifying Sub‑Circuitry in the Transistor Morass for Targeted Analysis** | 对 **激光逻辑状态成像（LLSI）** 与 **锁相热成像（LIT）** 两种局部物理攻击技术进行对比，证明可在 **Intel H610 PCH** 上将搜索空间削减 90‑98%。 | 通过光学/热学原理快速定位目标子电路；显著降低物理攻击的空间复杂度。 | 实验验证定位效率提升。 |
| **[16] GCNIDS: Graph Convolutional Network‑Based Intrusion Detection System for CAN Bus** | 首次将 **Graph Convolutional Network (GCN)** 应用于 **CAN 总线** 入侵检测。 | 自动学习图结构特征，降低手工特征工程；实现对 **混合攻击** 的检测。 | 实验对比显示在准确率、精确率、召回率上均优于已有 IDS。 |
| **[18] Performance Analysis of Security Certificate Management System in Vehicle‑to‑Everything (V2X)** | 实现符合 **IEEE 1609.2 / 1609.2.1** 的 **SCMS** 与终端；对每一步证书申请、签发、撤销的 **计算与传输时延** 进行测量。 | 细粒度标记系统瓶颈；提供针对 **ECC** 为主的密码运算的性能建议。 | 实验给出最耗时操作列表，并提出改进方向。 |

**共性**：这五篇共同聚焦 **汽车/航空/嵌入式平台** 的 **安全测试、攻击仿真、物理层定位和证书管理**。  
- **测试层面**：**[6]** 为安全回归提供分类框架，**[7]** 与 **[11]** 则展示 **仿真** 与 **物理攻击定位** 的可行性。  
- **检测层面**：**[16]** 用 **GCN** 替代传统特征工程，实现实时入侵检测。  
- **管理层面**：**[18]** 对 **V2X** 证书体系的性能进行量化，为大规模部署提供依据。

---

### 2.6 漏洞分析、预测与代码生成安全  

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **[8] VULNERLIZER: Cross‑analysis Between Vulnerabilities and Software Libraries** | 引入 **VULNERLIZER** 框架，用 **CVE** 与库信息进行聚类，生成 **漏洞‑库关联**；通过重新加权训练提升预测准确率 ≥ 75%。 | 结合 **clustering** 与 **weight‑update** 机制，实现对未来易受漏洞影响的库的预测。 | 在测试集 CVE 上验证预测精度。 |
| **[13] Efficient Avoidance of Vulnerabilities in Auto‑completed Smart Contract Code Using Vulnerability‑constrained Decoding** | 提出 **vulnerability‑constrained decoding**：在代码生成时屏蔽模型输出标记的“易受漏洞”分支。 | 1️⃣ 使用小规模标记数据微调 **GPT‑J (6B)** 以输出漏洞标签；2️⃣ 解码阶段拒绝生成带标签的代码。实验在 **Ethereum SC** 上完成。 | 通过两轮微调（≈1 周 + 1 小时）实现对 **62%** 代码的漏洞检测并阻止 **67%** 的漏洞生成。 |
| **[14] Model‑Based Generation of Attack‑Fault Trees** | 半自动化生成 **Attack‑Fault Trees (AFT)**，通过 **图转化规则** 将部分 **Fault/Attack Trees** 与系统模型合并为完整 AFT。 | 支持 **多层抽象**（应用架构、数据流、库依赖等），并可从 **漏洞数据库** 挖掘关联子树。 | 原型实现，展示模型合并流程。 |

**共性**：三篇均聚焦 **漏洞信息的结构化利用**：  
- **[8]** 侧重 **库‑漏洞关联预测**（宏观层面），  
- **[13]** 关注 **生成式代码的即时安全约束**（微观层面），  
- **[14]** 通过 **模型驱动** 的方式把漏洞信息嵌入 **安全‑可靠性分析**（系统层面）。

---

### 2.7 自适应系统的安全‑安全性协同分析  

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **[9] Towards Model Co‑evolution Across Self‑Adaptation Steps for Combined Safety and Security Analysis** | 提出 **模型共演** 方法，在系统适配的每一步同步演化 **安全**（Attack‑Fault Tree）与 **可靠性**（Fault Tree）模型。 | 多层抽象模型 → 通过 **模型转换** 与 **Attack‑Fault Tree** 融合；捕捉适配期间的临时脆弱性。 | 论文层面展示概念模型与转换规则，未提供大规模实验。 |

**趋势**：将 **安全‑可靠性** 视为 **同一适配过程的不同视角**，强调 **动态演化** 而非静态一次性分析。

---

### 2.8 网络流量匿名性与攻击（Website Fingerprinting）  

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **[15] Realistic Website Fingerprinting By Augmenting Network Trace** | 提出 **NetAugment**（基于 **semi‑supervised** 与 **self‑supervised** 学习的网络追踪增强）以弥补训练数据在网络条件上的缺口，显著提升 **Tor** 环境下的 **Website Fingerprinting (WF)** 攻击效果。 | 通过 **NetCLR**（自监督）在 **5‑shot** 条件下达到 **80%** 准确率，显著超越 **Triplet Fingerprinting**（64.4%）。 | 开放世界与封闭世界实验验证增强效果。 |

**趋势**：针对 **现实网络多样性**，通过 **数据增强** 与 **自监督学习** 提高攻击模型的鲁棒性，提示防御方也需要同等程度的多条件训练。

---

### 2.9 移动即服务（MaaS）数据隐私  

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **[17] Data privacy for Mobility as a Service** | 综合调研 **MaaS** 场景下的 **数据隐私** 挑战、现有解决方案与未来方向。 | 从 **跨供应商、用户行为、监管** 三个维度系统分析隐私风险；提出技术、政策、标准化的潜在路线。 | 综述性工作，提供文献表和研究空白图。 |

---

### 2.10 Android 恶意软件检测的概念漂移处理  

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **[12] Efficient Concept Drift Handling for Batch Android Malware Detection Models** | 研究 **概念漂移** 对 **Android** 静态恶意软件检测器（如 **Drebin、DroidDet、MaMaDroid**）的影响，提出 **概念漂移检测触发** 与 **主动学习采样** 两种高效再训练策略。 | ① 触发式再训练 vs. 周期性再训练；② **固定窗口** 与 **主动学习** 采样降低再训练数据量。 | 实验表明概念漂移检测+采样能以更少数据维持或提升检测性能。 |

---

## 3. 新颖方法深度剖析  

### 3.1 Function Secret Sharing (FSS) 在隐私保护机器学习中的首次应用  
- **论文**：\[2\]  
- **技术要点**：FSS 将函数本身（如 sigmoid）拆分为两份，服务器各持一份且不泄露整体函数形态。在线阶段仅需一次轻量交互，显著压缩通信。  
- **意义**：突破传统 **Secret Sharing** 在每轮乘法/加法都需交互的瓶颈，为 **跨机构联邦学习** 提供更实用的隐私保护方案。

### 3.2 通过图卷积网络（GCN）实现 CAN 总线入侵检测  
- **论文**：\[16\]  
- **技术要点**：将 CAN 报文视为图结构（节点= ECU，边=通信），利用 **GCN** 自动学习节点间的关联特征，避免手工特
