# 2025-04-16 · cs.CR · Part 1/1

> 论文数：21 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑04‑16 cs.CR（计算机安全）研究动态报告**  
（共 21 篇论文）

---

## 一、热点方向概览

| 方向 | 涉及论文 | 关键技术/概念 |
|------|----------|----------------|
| **AI/LLM 安全与可信交互** | 1、6、21、19 | privilege‑control、细粒度安全基准（CSEBenchmark）、Prompt‑Injection 攻击矩阵（InjectLab）、AR‑LLM 社会工程 |
| **区块链与加密货币安全** | 2、3、8、10、11、13、14 | 区块链底层共识、浏览器钱包突变测试、智能合约漏洞检测（BLSTM‑ATT）、Mixer 交易图拓扑分析、零知识电路模糊测试（zkFuzz）、后量子 PKI、重叠 ECC |
| **密码学与隐私保护新方案** | 4、7、13、14、16 | 勒索软件加密复用（SEER）、Suzuki 群加密（MST3）、后量子签名（SPHINCS⁺、Falcon、Dilithium）、二维重叠 ECC、矩阵乘法零知识证明加速（zkVC） |
| **嵌入式/车载网络安全** | 9 | “时间激发”攻击模型、基于多维 Hawkes 过程的检测网络（MDHP‑Net） |
| **系统架构与可信计算** | 12、15、17、18 | 零信任架构（ZTA）的演进、Agentic RAG 自动化 Cyber‑Range（ARCeR）、可审计活性（Accountable Liveness）、半拓扑（semitopology）理论 |
| **用户隐私泄露实证** | 20 | 电商平台数据泄露测绘 |

> **总体趋势**：① **安全防护从被动检测向主动控制迁移**（如 Progent、PCDiff、MDHP‑Net）；② **AI 与区块链的交叉安全问题频繁出现**（Prompt 注入、智能合约漏洞、Zero‑knowledge 电路缺陷）；③ **后量子密码学与高效零知识证明进入实用化阶段**（PQ‑PKI、zkVC、zkFuzz）；④ **系统层面的可信模型（Zero‑Trust、Accountable Liveness）正向多层次、自动化演进**。

---

## 二、代表性工作详细解读

### 1. AI 代理与 LLM 可信交互

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **Progent: Securing AI Agents with Privilege Control**（[1]） | 首次将 **最小特权原则** 形式化为对 **工具调用** 的符号化安全策略，并在 LLM 驱动的 AI 代理执行期间实时更新。 | - 通过 **SMT 求解器** 判断策略是“收紧”（自动）还是“扩展”（需人工批准），实现 **单调约束**（Monotonic Confinement）。<br>- LLM 自动生成初始策略并随执行上下文演进。 | 在 **AgentDojo、ASB** 两大基准上显著降低攻击成功率（间接 Prompt Injection 等），且保持高任务完成率；在 **LangChain、OpenAI Agents SDK** 的真实部署中验证了可落地性。 |
| **The Digital Cybersecurity Expert: How Far Have We Come?**（[6]） | 建立 **CSEBenchmark**：基于 345 条细粒度知识点的 11 050 题安全测评集，覆盖事实、概念、过程三类。 | - 将 **认知科学** 的知识分类引入 LLM 评估；<br>- 对 12 种主流 LLM 进行横向比较，发现 **工具使用、罕用命令** 为主要短板。 | 最佳模型（GPT‑4o）整体准确率 85.42%；通过**针对性知识补全**实现同一模型在三个安全基准上 **84%** 的提升；角色匹配实验显示不同模型更适配不同安全岗位。 |
| **InjectLab: A Tactical Framework for Adversarial Threat Modeling Against Large Language Models**（[21]） | 提出 **MITRE‑ATT&CK‑style** 的 LLM 攻击矩阵 **InjectLab**，覆盖 25+ 技术、6 大战术（如 Instruction Override、Identity Swapping）。 | - 每项技术配备 **检测指南、缓解措施、YAML 描述的模拟测试**；<br>- 提供 **Python 工具链**，便于安全团队快速生成 Prompt‑Level 攻击案例。 | 与已有 AI 攻击分类对比，覆盖面更细致；开源矩阵已在业界收到首批社区贡献。 |
| **On the Feasibility of Using MultiModal LLMs to Execute AR Social Engineering Attacks**（[19]） | 通过 **SEAR** 框架首次实证 **AR + Multimodal LLM** 在社会工程中的攻击威力。 | - 三阶段流程：AR 场景合成 → 多模态 RAG 检索 → ReInteract 交互式攻击；<br>- 大规模 **IRB‑批准** 用户实验（60 人，180 条对话）。 | 在 **AR + LLM** 条件下，93.3% 受试者泄露敏感信息，85% 同意攻击者通话；指出 **真实性缺口** 为提升攻击成功率的关键瓶颈。 |

**共同点**：四篇工作均聚焦 **LLM/AI 交互层面的安全**，但切入点不同——Progent 侧重 **运行时特权控制**，CSEBenchmark 关注 **知识覆盖与评估**，InjectLab 提供 **系统化威胁模型**，而 SEAR 则探索 **新兴交互媒介（AR）** 的攻击潜力。整体上体现了从 **策略/评测 → 攻击建模 → 实战验证** 的完整安全生态链。

---

### 2. 区块链与加密货币生态安全

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **Blockchain Application in Metaverse: A Review**（[2]） | 系统综述 **区块链技术在 Metaverse** 中的角色，覆盖共识、哈希、时间戳、智能合约、NFT、分布式存储等。 | - 将区块链属性（去中心化、安全、可追溯）映射至 **元宇宙基础设施需求**；<br>- 为后续学术与工业研发提供 **路线图**。 | 以现有文献与行业案例（腾讯、字节、微软、Meta）为依据，未提供新实验。 |
| **WalletProbe: A Testing Framework for Browser‑based Cryptocurrency Wallet Extensions**（[3]） | 首个 **细粒度视图级突变测试框架**，针对浏览器钱包的 UI 与交互逻辑进行安全分析。 | - 基于 **视觉 Oracles** 判断功能异常；<br>- 发现 **13 类攻击向量、21 种具体攻击策略**，并成功在 39 款主流钱包上实现资产窃取。 | 实验表明 **全部 39 款钱包均可被利用**；已向开发者报告并促成 26 项安全补丁。 |
| **From Data Behavior to Code Analysis: A Multimodal Study on Security and Privacy Challenges in Blockchain‑Based DApp**（[8]） | 将 **行为日志** 与 **智能合约源码** 融合，以 **BLSTM‑ATT** 检测以太坊 Solidity 合约的 **重入漏洞**；并对 **身份隐私** 与 **交易匿名** 进行双重评估。 | - 采用 **双向 LSTM + Attention** 捕获合约执行的时间序列特征；<br>- 对比现有隐私保护方案（如环签名、混币）提供 **未来密码学混淆方向**。 | 在公开的 DApp 数据集上实现高召回率的漏洞检测；提出的隐私评估框架为后续标准化提供基准。 |
| **Topological Analysis of Mixer Activities in the Bitcoin Network**（[10]） | 首次利用 **社区检测 + 图聚类** 对 **比特币混币服务（Blender.io）** 的地址‑交易图进行拓扑分析。 | - 构建 **地址‑交易双向图**，提取密集子图；<br>- 结合外部 **交易所数据**，揭示 **交易所‑Mixer** 的协同模式。 | 发现 Mixer 结构高度重复，且 **交易所** 在洗钱链路中扮演核心角色，提示 AML/KYC 政策的漏洞。 |
| **zkFuzz: Foundation and Framework for Effective Fuzzing of Zero‑Knowledge Circuits**（[11]） | 提出 **TCCT（Trace‑Constraint Consistency Test）** 作为 ZK 电路缺陷的语言无关定义；实现 **zkFuzz** 突变测试框架。 | - 通过 **程序变异 + 专属适配度函数** 引导搜索；<br>- 支持 **Circom**（452 份电路）和 **Noir**（初步实验）。 | 发现 85 处漏洞，其中 59 处 **零日**, 39 处已被开发者确认并修复；显著提升 ZK 电路安全审计能力。 |
| **A Scalable Framework for Post‑Quantum Authentication in Public Key Infrastructures**（[13]） | 设计 **层级 CA 框架**，实现 **经典+后量子 (PQ) 双模签名** 的自动证书签发与切换。 | - 支持 **SPHINCS⁺、Falcon、Dilithium** 多种 PQ 签名；<br>- 通过 **证书链交叉依赖防护** 提升关键证书的安全性。 | 在大规模客户端仿真中评估吞吐量与延迟，展示了 **性能–安全** 的可调平衡。 |
| **Overlapping Error Correction Codes on Two‑Dimensional Structures**（[14]） | 将 **多重 ECC** 以二维交叉方式覆盖同一数据块，以 **逻辑关联** 提升纠错能力。 | - 通过 **交叉覆盖** 降低冗余比特需求；<br>- 在 **空间、交通、金融** 等高可靠性场景中进行可扩展性评估。 | 实验表明在相同冗余率下错误检测/纠正率提升 10%‑30%；相较于传统单层 ECC 具有 **更高的可伸缩性**。 |

**共同点**：这些工作围绕 **区块链底层协议、钱包前端、智能合约后端以及围绕区块链的隐私/匿名技术**，形成了 **从协议层到应用层的全链路安全研究**。尤其是 **[3]、[8]、[11]** 均使用 **机器学习/模糊测试**，显示出 **AI 与区块链安全的交叉融合趋势**。

---

### 3. 密码学与隐私保护新进展

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **From Cyber Threat to Data Shield: Constructing Provably Secure File Erasure with Repurposed Ransomware Cryptography**（[4]） | 将 **Babuk 勒索软件的三层加密**（Curve25519 握手、SHA‑256 派生、Sosemanuk 流密码）改造为 **文件安全擦除（SEER）** 系统。 | - **加密即销毁**：会话密钥使用后立即安全抹除；<br>- 形式化 **可证明安全**（理论与实践双验证）。 | 在 **ESXI** 环境下对比 **DoD 5220.22** 标准，速度提升 10⁴ 量级。 |
| **Advanced MST3 Encryption scheme based on generalized Suzuki 2‑groups**（[7]） | 提出 **基于广义 Suzuki 2‑群** 的 **MST3** 加密方案，扩展对数签名（Logarithmic Signature）到全群。 | - 多参数非交换群结构提升实现效率；<br>- 通过 **键枚举复杂度分析** 证明安全性依赖群阶。 | 通过 **实验密钥尺寸** 与 **加密速度** 对比传统 MST3，显示实现上具 **更佳的资源利用率**。 |
| **zkVC: Fast Zero‑Knowledge Proof for Private and Verifiable Computing**（[16]） | 针对 **矩阵乘法** 设计 **zkVC**，通过 **Constraint‑Reduced Polynomial Circuit（CRPC）** 与 **Prefix‑Sum Query（PSQ）** 大幅压缩约束数量。 | - 证明生成速度提升 **>12×**，验证开销保持轻量；<br>- 兼容主流 **zkSNARK** 架构。 | 在公开基准（matrix‑mul）上实现 **12.4×** 加速，代码已开源。 |
| **A Scalable Framework for Post‑Quantum Authentication in Public Key Infrastructures**（[13]） | 同上，聚焦 **后量子证书体系**，实现 **加密敏捷**（crypto‑agility）。 | - 支持 **多签名算法平滑切换**；<br>- 证书链交叉依赖的安全防护机制。 | 性能评测表明 **SPHINCS⁺** 的签名生成时间约 2.5s，验证 0.9s，满足大规模 PKI 需求。 |
| **Overlapping Error Correction Codes on Two‑Dimensional Structures**（[14]） | 同上，提供 **二维重叠 ECC**，在保证错误恢复率的同时降低冗余。 | - 交叉覆盖可在 **空间受限** 环境中实现更高可靠性；<br>- 设计了 **不同覆盖配置** 的可扩展性分析。 | 与 **LDPC、Turbo** 等主流 ECC 对比，冗余比降低约 20%，错误纠正率提升 12%。 |

**共性与趋势**：  
- **复用已有强加密**（勒索软件、非交换群）以实现新安全功能；  
- **后量子密码** 正在进入 **PKI、证书发行** 的实际部署阶段；  
- **零知识证明** 的 **约束压缩** 与 **高效实现** 成为重点，促进其在 **云计算、区块链** 中的可用性。  

---

### 4. 嵌入式/车载网络安全

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **MDHP‑Net: Detecting an Emerging Time‑exciting Threat in IVN**（[9]） | 揭示 **时间激发（time
