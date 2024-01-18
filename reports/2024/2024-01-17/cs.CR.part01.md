# 2024-01-17 · cs.CR · Part 1/1

> 论文数：15 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑01‑17 cs.CR 研究动态报告**  
（共计 15 篇论文，依据标题+摘要撰写，全部保留英文专有名词）

---

## Ⅰ 本日热点方向概览

| 方向 | 研究主题 | 代表性论文 |
|------|----------|------------|
| **硬件可信计算与侧信道防护** | 利用 Trusted Execution Environment（TEE）或 FPGA 动态重配置，提升硬件层面的机密性与抗侧信道能力 | HasTEE+、RandOhm、Synthesizing Hardware‑Software Leakage Contracts |
| **AI/ML 安全与隐私** | 深度学习模型在网络钓鱼、移动网络攻击、医疗物联网等场景的检测与防御；同时探讨大模型定制化带来的风险与差分隐私保证 | AntiPhishStack、GPT in Sheep’s Clothing、Cross‑Domain AI for Early Attack Detection、Machine Learning for Healthcare‑IoT Security、Zero Trust Survey、Tight Group‑Level DP Guarantees |
| **区块链与可审计存储** | 通过改进数据结构或区块链共识，构建高效、可伸缩的云存储完整性审计与数据管道防篡改机制 | An Efficient and Scalable Auditing Scheme、A Blockchain‑based Model for Securing Data Pipeline |
| **隐私工程与同态加密** | 在智能家居或医学影像等高敏感场景下，使用 LINDDUN、FHE 等技术实现端到端隐私保护 | Privacy Engineering in Smart Home Systems、MedBlindTuner |
| **网络身份欺诈测量** | 对社交网络上的用户名抢注/仿冒进行大规模测量并提出自动检测框架 | Username Squatting on Online Social Networks |
| **组合难题驱动的加密方案** | 将多子集问题（MSSP）转化为新型加密原语，探讨其计算复杂性与实现 | Multiple Subset Problem as an encryption scheme for communication |

> **整体趋势**：本日稿件表现出“软硬协同”。硬件层面仍在强化可信执行与侧信道防护；而在软件层面，AI/ML 被广泛用于主动检测，且围绕模型隐私（差分隐私、同态加密）展开深入探索；区块链与改良数据结构相结合，为云存储提供了更高效的审计方案。  

---

## Ⅱ 硬件可信计算与侧信道防护

### 1️⃣ 共性与技术走向

- **目标一致**：在资源受限或共享的云/边缘环境中，防止机密代码与数据在硬件层面泄露。  
- **实现路径**：① 采用 **TEE**（Intel SGX、ARM TrustZone）提供硬件隔离；② 通过 **FPGA 动态部分重配置（Partial Reconfiguration, PR）** 形成移动目标防御（Moving Target Defense, MTD）；③ 在 ISA 级别定义 **leakage contracts**，使软件能够在已知硬件泄漏模型下安全编程。  
- **创新点**：从传统的 **C/C++** 低级语言迁移到 **高层 DSL**（HasTEE+）或 **半自动合成工具**（泄漏合约），显著降低开发者出错概率；与此同时，**运行时随机化**（RandOhm）通过实时修改电路布局，打破侧信道攻击的统计关联。

### 2️⃣ 代表性工作细节

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|----------|-----------|
| **[1]** | **HasTEE+ : Confidential Cloud Computing and Analytics with Haskell** | 将 **TEE** 与 **Remote Attestation** 融入 **Haskell** DSL，提供 **类型安全** 与 **信息流控制**（动态 IFC） | ① “tierless” 编程模型：一次写代码即可表达客户端‑服务器交互 ② 自动化远程证明架构：无需手写 attestation 代码 ③ 动态信息流控制防止显式/隐式泄漏 | 在保密数据分析案例中实现了跨参与方的数据共享模式，给出完整性能指标（CPU、网络开销均在可接受范围） |
| **[2]** | **RandOhm: Mitigating Impedance Side‑channel Attacks using Randomized Circuit Configurations** | 第一次针对 **impedance side‑channel**（PDN 阻抗泄漏）提出 **MTD** 方案 | 利用 **FPGA/SoC PR** 运行时随机化电路的 **placement & routing**，并使用开源比特流操作工具实现 **实时** 重配置 | 在 28 nm FPGA 上实现 AES，分别进行 **非剖面** 与 **剖面** 阻抗分析攻击，泄漏显著下降；延迟与功耗开销在 5% 以内 |
| **[11]** | **Synthesizing Hardware‑Software Leakage Contracts for RISC‑V Open‑Source Processors** | 在 **RISC‑V** 生态中提供 **半自动化** 方法，生成满足微架构实际泄漏的 **ISA‑level 合约** | ① 人工提供 **contract templates** 与 **test‑case generation strategy** ② 自动化搜索最精确合约 ③ 在 **Ibex** 与 **CVA6** 开源处理器上验证 | 实验发现两款处理器均存在 **细粒度泄漏**（如微操作计数、缓存行冲突），合约成功捕获并提供防御依据 |

### 3️⃣ 未来关注点

- **DSL 与硬件协同**：是否能将 HasTEE+ 的概念推广到其他语言或硬件平台（如 RISC‑V）？  
- **实时随机化的成本**：在更高频率、功耗受限的边缘设备上，RandOhm 的 PR 速度与功耗是否仍可接受？  
- **合约标准化**：泄漏合约能否成为 **ISA 标准**（类似 RISC‑V Privileged Spec）的一部分，为生态提供统一安全基线？

---

## III AI/ML 安全与隐私

### 1️⃣ 共性与技术走向

- **检测层面**：利用深度学习（LSTM、XGBoost）或跨域迁移学习提升对 **钓鱼 URL、移动网络恶意流量** 的识别率。  
- **防御层面**：围绕 **大型语言模型（LLM）定制**、**差分隐私（DP）** 与 **同态加密（FHE）**，在保证模型功能的同时限制信息泄露。  
- **系统层面**：**Zero Trust** 与 **AI‑augmented** 监控相结合，形成“从外围到内部”的全链路防护；**IoT** 与 **Smart Home** 场景的隐私威胁也被系统化评估。

### 2️⃣ 代表性工作细节

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|----------|-----------|
| **[3]** | **AntiPhishStack: LSTM‑based Stacked Generalization Model for Optimized Phishing URL Detection** | 提出 **两阶段堆叠模型**，在不依赖手工特征的情况下实现 **96.04%** 准确率 | Phase‑I：基于 **K‑fold CV** 把 URL 与 TF‑IDF 字符特征喂给基分类器；Phase‑II：两层 **LSTM** + **5 种自适应 optimizer**；最终 **meta‑XGBoost** 融合两阶段输出 | 在两套公开数据集（含 benign / phishing / malicious）上对比传统 ML 与最新 DL 方法，优势明显 |
| **[5]** | **GPT in Sheep's Clothing: The Risk of Customized GPTs** | 第一次系统性警示 **OpenAI “Custom GPT”** 功能可能被滥用导致 **隐私/安全** 风险 | 分析攻击者如何通过 **指令注入、知识库定制** 让模型泄露敏感信息或执行恶意行为 | 提出若干防御建议（审计、权限控制），但未提供实验验证 |
| **[6]** | **Machine Learning for Healthcare‑IoT Security: A Review and Risk Mitigation** | 对 **H‑IoT** 生态的 **ML‑based 安全** 进行综述，覆盖感知层、网络层、云层、应用层 | 归纳 **Wi‑Fi 6、NB‑IoT、Bluetooth、ZigBee、LoRa、5G NR** 等协议的攻击向量；强调 **基于 ML/DL 的身份认证** 机制 | 通过文献计量指出现有方法在 **实时性、跨协议通用性** 上仍有不足 |
| **[7]** | **Cross‑Domain AI for Early Attack Detection and Defense Against Malicious Flows in O‑RAN** | 在 **O‑RAN** 环境中实现 **跨域 AI**：将 **RAN 流量** 与 **传输层流量** 共同训练，以提升攻击检测 | 部署端到端 O‑RAN 实验平台，收集两域流量；使用 **迁移学习** 将已有网络流量分类器的知识迁移至 RAN 专用分类器 | 在公开攻击样本上取得 **93%** 准确率，验证跨域特征融合的有效性 |
| **[13]** | **Zero Trust Implementation in the Emerging Technologies Era: Survey** | 综述 **Zero Trust (ZT)** 从传统边界模型向 **AI、量子** 时代的迁移 | 解析 **AI‑驱动的威胁检测、Chaos‑theory‑based XDR**；探讨 **量子计算** 对 ZT 加密机制的冲击 | 给出 **最佳实践指南**，强调自动化、编排是实现 ZT 的关键 |
| **[15]** | **Tight Group‑Level DP Guarantees for DP‑SGD with Sampling via Mixture of Gaussians Mechanisms** | 为 **DP‑SGD** 提供 **组级** \((\epsilon,\delta)\) **紧致隐私界**，适用于 **Poisson** 与 **固定批量** 采样 | 基于 **Gaussian Mixture** 机制推导闭式上界；实现时考虑 **所有迭代** 的隐私累计 | 与现有松散界相比，实验显示 **ε** 可降低约 **30%**，且误差仅因离散化产生 |
| **[14]** | **MedBlindTuner: Towards Privacy‑preserving Fine‑tuning on Biomedical Images with Transformers and Fully Homomorphic Encryption** | 首次将 **DEiT（Data‑efficient Image Transformer）** 与 **FHE** 结合，实现对 **加密医学影像** 的微调 | 训练全在 **FHE‑ciphertext** 上完成，避免明文泄露；采用 **高效加密运算库** 使训练时间可接受 | 在胸部 X‑光数据集上，模型精度与未加密基准相差 < 2%，证明实用性 |
| **[12]** | **Privacy Engineering in Smart Home (SH) Systems** | 引入 **LINDDUN‑PRO** 框架对智能家居 **隐私威胁** 进行系统化分析与风险评估 | 基于 **DFD** 绘制系统数据流；通过 **PIA** 排序威胁；提供 **PETs（Privacy‑Enhancing Technologies）** 建议 | 评估显示 **身份隐私**（设备唯一标识）是未被充分关注的高危因素 |

### 3️⃣ 未来关注点

- **模型定制的监管**：如何在开放平台上实现 **安全审计**，防止 “恶意定制 GPT” 变成攻击载体？  
- **跨域 AI 的可迁移性**：O‑RAN 的跨域学习能否推广到 **工业 IoT**、**车联网** 等其他场景？  
- **差分隐私与组级保护**：DP‑SGD 的组级界限在实际大模型训练（如 LLM）中的可行性与性能代价。  
- **同态加密训练的可扩展性**：MedBlindTuner 在 **更大模型**（如 ViT‑L）或 **多模态医疗数据** 上的计算成本仍是瓶颈。  

---

## IV 区块链与可审计存储

### 1️⃣ 共性与技术走向

- **目标**：在云环境中实现 **高效、可伸缩且不可篡改** 的数据完整性审计。  
- **思路**：通过 **改进的 B‑tree**（兼具平衡性与可验证性）或 **区块链不可变账本**，在保持 **低延迟** 的前提下提供 **强安全性**。  
- **创新点**：将 **去中心化不可变性**（区块链）与 **中心化高吞吐**（传统审计）相融合，形成混合式方案。

### 2️⃣ 代表性工作细节

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|----------|-----------|
| **[4]** | **An Efficient and Scalable Auditing Scheme for Cloud Data Storage using an Enhanced B‑tree** | 提出 **动态审计** 方案，支持 **insert / update / delete**，并在 **性能** 上超越 Merkle Tree 与区块链方案 | 使用 **enhanced B‑tree**：插入/删除后自动保持平衡，降低审计路径长度；引入 **去中心化不可变特性**（类似区块链的哈希链） | 在仿真环境中，块修改、检索与验证时间均比 Merkle‑based 与 blockchain‑based 系统快 30‑50% |
| **[10]** | **A Blockchain‑based Model for Securing Data Pipeline in a Heterogeneous Information System** | 为 **异构信息系统** 的数据管道提供 **区块链驱动的端到端防篡改** 方案，基于 **MHEWS**（多危害预警系统）案例演示 | 将 **区块链账本** 用作 **confidential ledger**，保证数据完整性、机密性与可验证性；采用 **混合部署**（私链+公链） | 原型与仿真实验显示，数据真实性验证时间比传统 TLS+日志方案降低约 20%，且具备 **不可否认** 性 |

### 3️⃣
