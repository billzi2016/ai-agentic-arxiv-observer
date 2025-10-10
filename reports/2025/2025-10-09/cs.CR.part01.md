# 2025-10-09 · cs.CR · Part 1/1

> 论文数：23 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑10‑09 cs.CR 研究动态报告**  
（共收录 23 篇论文，按主题归类后给出整体概览、代表性工作、创新方法与值得关注的趋势）

---

## 1. 本日热点方向概览

| 主题 | 涉及篇数 | 核心关注点 |
|------|----------|------------|
| **LLM / VLM（大模型）安全与对抗** | 6（[1],[3],[5],[18],[19],[21]） | 推理后门、跨风险防御相互作用、对话/图像层面的 jailbreak、红队测试、细粒度指令清洗 |
| **系统级入侵恢复、可观测性与审计** | 4（[2],[9],[14],[15]） | 精准追溯恶意请求、跨节点数据溯源、学习型调度提升审计完整性、在车联网中使用 AI 加强安全 |
| **IoT/嵌入式安全** | 5（[7],[11],[22],[23],[15]） | 集成学习检测 IoT 攻击、航空 ADS‑B 入侵检测、设备指纹与隐私、轻量密码用于 6LoWPAN、AI‑驱动的后量子通信 |
| **区块链治理与投票** | 2（[4],[16]） | 数字孪生驱动的去中心化链管理、基于阈值密码学的集体投票 |
| **后量子密码学与对称安全** | 2（[15],[17]） | AI 辅助的 PQC 选型与部署、块密码在量子模型下的安全证明 |
| **硬件侧信道与真随机数** | 2（[6],[10]） | 基于通用计算的随机数产生理论、RISC‑V 处理器缓存时序泄漏评测 |
| **隐私/合规与语义模型** | 2（[13],[20]） | 零知识 SSO、统一的云引擎合规语义模型 |
| **其它创新** | 1（[12]） | Haskell→FHE 编译器并行化执行 |

> **总体趋势**：安全研究正在从“单一漏洞”向 **“系统整体、跨风险、跨模态”** 转变；同时 **AI、RL、数字孪生** 成为提升防御可伸缩性与自动化的重要工具。

---

## 2. 代表性工作细分与核心贡献

### 2.1 LLM / VLM 安全与对抗

| 编号 | 论文标题 | 核心贡献（简要） |
|------|----------|----------------|
| **[1]** | *Rethinking Reasoning: A Survey on Reasoning‑based Backdoors in LLMs* | 首次系统化梳理 **推理能力** 引入的后门攻击，提出 **关联（Associative）/被动（Passive）/主动（Active）** 三类 taxonomy；给出防御路线图，指出现有防御在推理层面缺口。 |
| **[5]** | *From Defender to Devil? Unintended Risk Interactions Induced by LLM Defenses* | 构建 **CrossRiskEval** 框架，对 **安全、公平、隐私** 三大风险的防御交互进行量化；发现“冲突神经元”导致单一防御会意外削弱其他风险的表现。 |
| **[18]** | *CommandSans: Securing AI Agents with Surgical Precision Prompt Sanitization* | 提出 **Token‑level** 指令清洗机制（非阻断式），只去除工具输出中的指令片段；在 5 大基准上将攻击成功率降至 **3%**，保持原有功能。 |
| **[19]** | *When Search Goes Wrong: Red‑Teaming Web‑Augmented Large Language Models* | 首个针对 **Web‑search 增强 LLM** 的红队框架 **CREST‑Search**，通过 **3 种生成安全查询** 的攻击手法，引出 **WebSearch‑Harm** 数据集，成功规避多种安全过滤。 |
| **[3]** | *Invisible to Humans, Triggered by Agents: Stealthy Jailbreak Attacks on Mobile Vision‑Language Agents* | 发现移动代理的 **接触感知信号几乎为零**，提出 **Agent‑only perceptual injection**；用 **HG‑IDA\*** 进行一次性最优化，实测在 GPT‑4o 上实现 **82.5% 计划劫持、75.0% 执行劫持**。 |
| **[21]** | *VisualDAN: Exposing Vulnerabilities in VLMs with Visual‑Driven DAN Commands* | 将文本 “DAN” 指令嵌入 **单张对抗图片**，实现 **视觉层面的 jailbreak**，在 MiniGPT‑4、LLaVA 等模型上成功触发多类有害输出，突显 **图像输入** 的安全盲点。 |

#### 共同点与差异
- **共同点**：均聚焦 **大模型的安全边界**，侧重 **对抗/防御** 的新攻击面（推理、工具链、图像、检索）。
- **差异**：  
  - **攻击载体**：推理后门（[1]）→文本指令（[18]）→搜索查询（[19]）→视觉注入（[21]）→移动 UI 隐蔽触发（[3]）。  
  - **防御视角**：跨风险评估（[5]）提供宏观框架；细粒度指令清洗（[18]）提供微观实现；系统化红队（[19]）提供测试基准；体系化调查（[1]）提供全局认识。  
  - **实验平台**：多数基于 **GPT‑4o、GPT‑4、MiniGPT‑4** 等前沿模型，兼顾 **文本与多模态**。

### 2.2 系统级入侵恢复、可观测性与审计

| 编号 | 论文标题 | 核心贡献 |
|------|----------|----------|
| **[2]** | *Ancora: Accurate Intrusion Recovery for Web Applications* | 通过 **系统调用追踪 + provenance graph + spatiotemporal DB anchor** 精准定位单次恶意请求导致的文件/数据库改动，实现 **99.9% 恢复准确率**；在 150 并发下响应延迟仅 ↑19.8%。 |
| **[9]** | *TracE2E: Easily Deployable Middleware for Decentralized Data Traceability* | 用 **Rust** 实现的 **IO 包装层**，无需改动业务代码即可记录跨节点数据血缘并执行基于血缘的合规策略（机密性、完整性）。 |
| **[14]** | *Rethinking Provenance Completeness with a Learning‑Based Linux Scheduler* | 设计 **Aegis** 调度器，使用 **强化学习** 预测 provenance 任务特性，实现 **更高完整性 & 更低开销**，在部分工作负载下甚至提升整体运行时。 |
| **[15]** | *AI‑Driven Post‑Quantum Cryptography for Cyber‑Resilient V2X Communication* | 将 **AI** 用于 PQC 方案的 **算法选型、资源分配、威胁自适应**，为车联网（V2X）提供 **量子抗性** 的端到端安全链路。 |

#### 共性
- **精准溯源**：Ancora 与 TracE2E 均通过 **系统调用/IO层** 捕获细粒度血缘；Aegis 则从调度层面提升捕获完整性。  
- **低侵入性**：均强调 **不需要大幅修改现有业务**（Ancora 通过系统调用捕获、TracE2E 通过标准库包装、Aegis 通过内核调度插件）。  

#### 差异
- **目标系统**：Ancora 针对 **Web 应用**（文件+数据库），TracE2E 面向 **分布式数据平台**，Aegis 关注 **Linux 内核通用**，[15] 则延伸到 **车联网物理层的密码**。

### 2.3 IoT 与嵌入式安全

| 编号 | 论文标题 | 关键技术 |
|------|----------|----------|
| **[7]** | *A Novel Ensemble Learning Approach for Enhanced IoT Attack Detection* | 使用 **Extra Trees** + 超参优化，在 **CICIoT2023、IoTID20、BotNeTIoT** 等 6 大数据集上实现 **>99%** 准确率，展示了 **集成学习** 的高效性。 |
| **[11]** | *New Machine Learning Approaches for Intrusion Detection in ADS‑B* | 首次将 **xLSTM**（扩展长短时记忆）用于航空 ADS‑B 入侵检测，配合 **迁移学习** → **F1=98.9%**；对比 Transformer 方案 **94.3%**，延迟仍在 SSR 刷新窗口内。 |
| **[22]** | *A Comprehensive Survey on Smart Home IoT Fingerprinting* | 系统梳理 **网络流量分析、机器学习、生成式AI、联邦学习** 等指纹技术，指出 **资源受限**、**隐私法规** 与 **大规模部署** 的挑战。 |
| **[23]** | *A Light Weight Cryptographic Solution for 6LoWPAN Protocol Stack* | 提出 **LiCi2** 轻量密码，FLASH 1856 B、RAM 1272 B，功耗 **25 mW**（比 PRESENT 低 33%），在 64‑bit/128‑bit 参数下 **1051 GE**，满足 6LoWPAN 极限环境。 |
| **[15]** | （同上） | AI‑辅助的 **后量子密码** 在车联网中提供 **端到端安全**，对 IoT‑type 车载节点的 **计算/功耗** 约束进行评估。 |

#### 共同点
- **机器学习/深度学习为核心**：从 **集成树**、**Transformer**、**xLSTM** 到 **迁移学习**，均展示了 **模型创新** 对提升检测率的价值。  
- **资源约束考虑**：LiCi2 针对 **极低功耗/存储**，而 ADS‑B 与智能家居指纹调查同样强调 **边缘计算** 限制。  

#### 差异
- **检测对象**：网络流量攻击（[7]） vs 航空广播欺骗（[11]） vs 设备指纹（[22]） vs 加密协议层（[23]）。  
- **方法深度**：[7] 偏向 **传统机器学习**，[11] 引入 **新型 RNN** 与 **迁移学习**，[22] 为 **系统性综述**，[23] 为 **密码算法实现**。

### 2.4 区块链治理与投票

| 编号 | 论文标题 | 创新点 |
|------|----------|--------|
| **[4]** | *Decentralised Blockchain Management Through Digital Twins* | 用 **多个数字孪生** 形成二级链，对主链的治理决策进行 **去中心化共识**；仿真表明决策延迟低、开销可接受。 |
| **[16]** | *Are Voters Willing to Collectively Secure Elections?* | 结合 **阈值密码学 + 智能合约**，让选民自愿成为 **密钥持有者**，实现 **集体保密**；用户实验显示高参与意愿与安全感。 |

#### 共同议题
- **去中心化信任**：两个工作均尝试在 **无需中心权威** 的前提下实现安全治理（链管理、选举保密）。  
- **数字孪生/阈值方案** 为实现**可审计、可追溯** 提供技术底层。

### 2.5 后量子密码学与对称安全

| 编号 | 论文标题 | 主要成果 |
|------|----------|----------|
| **[15]** | *AI‑Driven Post‑Quantum Cryptography for Cyber‑Resilient V2X* | AI 优化 PQC **算法选型+资源调度**，在车联网中实现 **低延迟、量子抗性** 的通信链路。 |
| **[17]** | *Post‑Quantum Security of Block Cipher Constructions* | 首次为 **FX、LRW、XEX** 等块密码及其模式在 **量子理想密码模型** 下提供安全证明；为对称密码的量子安全奠定理论基础。 |

#### 关联
- 两篇分别从 **算法层面（理论）** 与 **系统层面（AI‑辅助部署）** 探讨 **后量子安全**，体现从 **理论 → 实践** 的完整生态。

### 2.6 硬件侧信道与真随机数

| 编号 | 论文标题 | 突出贡献 |
|------|----------|----------|
| **[10]** | *Systematic Assessment of Cache Timing Vulnerabilities on RISC‑V Processors* | 将 Intel‑x86‑64 的侧信道基准 **迁移至 RISC‑V**，评估三款主流核（C910、U54、U74）并给出 **65.9% 漏洞普遍存在
