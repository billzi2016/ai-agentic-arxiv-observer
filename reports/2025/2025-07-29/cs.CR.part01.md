# 2025-07-29 · cs.CR · Part 1/1

> 论文数：20 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑07‑29 cs.CR 每日研究动态报告  

**文献总量：20 篇**（全部来自计算机安全与密码学（cs.CR）板块）  
**报告目标**：在保证完全基于摘要内容的前提下，系统梳理当日热点方向、代表性工作、创新方法以及值得关注的研究趋势；并用通俗语言让非专业读者也能把握每篇论文的核心贡献。

---

## 一、热点方向概览

| 方向 | 论文数量 | 关键技术/关键词 |
|------|----------|-------------------|
| 区块链与去中心化基础设施 | 2 | Ethereum、Ganache、DDNS、IPFS、PoW |
| 机器学习模型安全与鲁棒性 | 4 | Membership Inference、Neuron Cover Change Rate、Adversarial Example评估、硬件侧信道防护 |
| 大语言模型（LLM）对抗与防御 | 7 | LLM 生成钓鱼、LVLM jailbreak、Prompt 优化、SecTOW、Strategic Deflection、自动红队、漏洞检测基准 |
| 嵌入式/车载/网络系统安全 | 4 | CAN 异常检测、可编程交换机（P4）安全、Steganalysis of VoIP、Android 权限漂移检测 |
| 隐私保护与日志匿名化 | 1 | Salt‑based 哈希、时间噪声 |
| 硬件侧信道与 XAI | 1 | Power side‑channel 缓解、XAI‑guided 掩码 |
| 符号模型与密码学理论 | 2 | 有界二进制电路等式理论、混沌密码系统稳健性测试 |
| 其他（如安全解释、智能电网） | 1 | LLM‑驱动攻击解释（AGC） |

> **总体趋势**：  
> 1. **LLM 成为攻击与防御的双刃剑**——从自动化钓鱼、红队生成，到针对 LLM 本身的 jailbreak 与防御，出现了系统化的攻防框架与评估基准。  
> 2. **去中心化技术从身份管理延伸到 DNS**——基于 Ethereum/Ganache 的身份系统与基于自研 PoW+IPFS 的分布式 DNS，展示了区块链在基础设施层面的可行性。  
> 3. **隐私与可解释性并重**——日志匿名化、侧信道泄漏缓解、XAI 解释等方向体现了在高效安全防护之余，提升审计、合规与信任的需求。  
> 4. **嵌入式/车联网安全继续向图神经网络、可编程数据平面迁移**——利用 GNN、GCN+GRU、P4 进行高效实时检测，说明资源受限环境的安全研究趋向轻量化、结构化建模。  

下面分主题详细展开，并逐篇说明。

---

## 二、区块链与去中心化基础设施

### 1. 《Digital identity management system with blockchain: An implementation with Ethereum and Ganache》  
- **核心贡献**：构建了一个基于 **FastAPI、MongoDB、gRPC、Docker** 的微服务数字身份平台，并在 **Ganache**（本地以太坊模拟器）上实现了区块链层的身份写入与审计。  
- **技术亮点**  
  - **JWT** 用于 API 鉴权，确保身份请求的可追溯性。  
  - 将身份数据保存在 **MongoDB**，而身份创建的哈希（或事件）写入 **以太坊** 区块链，实现不可篡改的审计日志。  
  - 通过 **Docker** 完全容器化，演示了从单机到真实区块链网络的迁移路径。  
- **实验与结果**：系统在本地部署后能够提供完整的 Web 界面、审计日志及区块链模拟，验证了 **分布式系统 + 区块链** 在安全、可追溯、去中心化方面的可行性。  
- **应用场景**：企业或政府的数字身份登记、电子证书、供应链溯源等需要强审计与防篡改的场景。

### 2. 《Blockchain-Based Decentralized Domain Name System》  
- **核心贡献**：提出 **专用 PoW 区块链 + IPFS** 组合，用以实现 **Decentralized DNS（DDNS）**，并提供 **Never Trust, Always Verify** 的零信任验证模型。  
- **技术细节**  
  - 设计了针对 **DNS 记录（20 种）** 的轻量化 PoW，兼顾交易吞吐与存储成本。  
  - 采用 **IPFS** 进行域名记录的分布式存储，保证数据持久性并防止单点失效。  
  - 引入 **端到端签名** 与 **缓存加速**，实现 **15 s** 的记录传播、**子秒** 查询响应。  
- **实验评估**：在三地（圣何塞、洛杉矶、橙县）部署节点，最高理论 TPS 为 **1,111.1**（最小事务）和 **266.7**（常规事务），展示了可在真实互联网环境中运作的潜力。  
- **意义**：为 DNS 的去中心化提供了完整的实现蓝图，直接对应当前 DNS 中的 **污染、审查、单点故障** 等痛点。

> **共性与差异**  
> - 两篇工作均把区块链视作 **不可篡改的审计层**，但 **[1]** 聚焦于 **身份属性**（写入一次、查询多次），而 **[19]** 侧重 **高频查询的域名解析**，在共识算法、吞吐量需求上呈现出不同的设计取舍。  
> - **实现层面**：前者使用 **Ethereum 测试链（Ganache）**，后者自研 PoW 以适配 DNS 业务的特殊性。  

---

## 三、机器学习模型安全与鲁棒性（非 LLM）

### 1. 《Cascading and Proxy Membership Inference Attacks》  
- **研究问题**：**Membership Inference Attack（MIA）**——判断某实例是否曾出现在模型训练集。  
- **创新点**  
  - 将 MIA 区分为 **adaptive** 与 **non‑adaptive** 两类。  
  - **Cascading Membership Inference Attack (CMIA)**：在 adaptive 场景下，引入 **conditional shadow training**，利用实例之间的 **membership 依赖** 递进提升推断成功率。  
  - **Proxy Membership Inference Attack (PMIA)**：在 non‑adaptive 场景下，通过 **proxy selection** 找到行为相似的样本，用它们在影子模型中的表现进行 **posterior odds** 检验。  
- **理论与实验**：提供了两类攻击的 **误差界**，实验显示在 **低误报率** 区间（安全评估最关键的指标）显著超越现有 MIA。  

### 2. 《NCCR: to Evaluate the Robustness of Neural Networks and Adversarial Examples》  
- **核心贡献**：提出 **Neuron Cover Change Rate (NCCR)** 度量，用于量化 **网络对扰动的稳定性**。  
- **工作原理**：选取若干关键神经元，记录输入扰动前后这些神经元的输出变化幅度；变化越小，网络越 **鲁棒**。  
- **实验**：在 **图像识别** 与 **说话人识别** 两大任务上验证，NCCR 能同时作为 **鲁棒性评估指标** 与 **对抗样本检测器**（对抗样本的 NCCR 更低）。  

### 3. 《POLARIS: Explainable Artificial Intelligence for Mitigating Power Side‑Channel Leakage》  
- **场景**：硬件 **功率侧信道**（Power Side‑Channel）攻击泄露密钥信息。  
- **方法**：构建 **XAI‑guided 掩码模型**：  
  - **无监督** 自动生成训练数据（包括真实功率轨迹与扰动后样本）。  
  - 使用 **可解释 AI**（如 SHAP / LIME）定位最泄露的电路块，针对性生成 **masking** 逻辑。  
- **结果**：在大型设计上相较于 **VALIANT** 等现有方案，**泄露降低**、**执行时间与硬件开销** 均有明显优势。  

### 4. 《Testing Stability and Robustness in Three Cryptographic Chaotic Systems》  
- **研究对象**：**加密混沌系统**（drive‑response 同步体系）。  
- **目标**：在 **噪声** 环境下验证同步是否始终保持，进而评估其 **安全可靠性**。  
- **结论**：通过实验对比三种经典混沌模型，揭示了不同参数对同步稳定性的敏感程度，为后续基于混沌的密码原语提供了实证依据。  

> **共性**：上述四篇均聚焦 **模型/系统对扰动的抗性评估**（从影子模型、神经元变化、硬件功率到混沌同步），体现了 **“安全即鲁棒性”** 的研究思路。  
> **差异**：前两篇侧重 **软件层面**（机器学习隐私/对抗），后两篇则是 **硬件/系统层面**（侧信道、混沌），方法上分别是 **统计度量 / 可解释 AI / 实验验证**。

---

## 四、LLM 对抗、红队与防御体系

> **本主题共包含 7 篇论文**，构成了当日最为活跃的 **大语言模型安全** 小生态。从 **攻击生成（自演化钓鱼、Prompt 优化、红队）** 到 **防御机制（Jailbreak、Deflection、Iterative RL 防御）**，形成了“**攻击-防御-评估-迭代**”的完整闭环。

### 1. 攻击生成与演化

| 论文 | 创新点 | 关键实验 |
|------|--------|----------|
| **Can We End the Cat-and-Mouse Game? Simulating Self‑Evolving Phishing Attacks with LLMs and Genetic Algorithms** | 将 **LLM（Llama 3.1）** 与 **遗传算法** 结合，模拟 **多轮进化的钓鱼文案**；受害者模型根据“先验知识”反馈影响进化路径。 | 实验显示进化后钓鱼策略在心理操纵层面更复杂、成功率提升；受害者知识水平显著影响攻击进化方向。 |
| **Prompt Optimization and Evaluation for LLM Automated Red Teaming** | 基于 **Attack Success Rate (ASR)** 对单个攻击进行**可重复性评估**（多次随机种子），从而发现 **prompt 中的可利用模式** 并进行针对性优化。 | 通过多次实验对比优化前后 ASR，展示了针对性 prompt 调整可显著提升红队攻击的发现率。 |
| **PRISM: Programmatic Reasoning with Image Sequence Manipulation for LVLM Jailbreaking** | 借鉴 **Return‑Oriented Programming (ROP)**，将有害指令拆解为一系列 **视觉 gadget**，通过多步推理让 LVLM “拼接”出危害内容。 | 在 **SafeBench、MM‑SafetyBench** 上对主流 LVLM（如 LLaVA、MiniGPT‑4）实现 **>0.9** 的攻击成功率，ASR 提升最高 **0.39**。 |
| **Secure Tug‑of‑War (SecTOW)** | 采用 **强化学习（GRPO）** 的 **迭代防御‑攻击** 框架：攻击者持续发现防御漏洞并生成新 jailbreak 样本，防御者基于这些样本进行训练；设计 **奖励函数** 简化标签需求，加入 **质量监控** 防止防御模型过度拒绝。 | 在安全专用基准和通用基准上均显著提升 **ASR 降低** 与 **通用性能保持**，证明了循环训练的有效性。 |
| **Strategic Deflection: Defending LLMs from Logit Manipulation** | 针对 **logit‑level 攻击**（直接干预 token 采样分布），提出 **“Strategic Deflection”**：模型输出与用户请求“语义相邻”但 **去除有害意图**，而非单纯拒绝。 | 实验显示在多种 logit 攻击下 **ASR** 大幅下降，且对正常查询的 **性能损失几乎为零**。 |
| **Out of Distribution, Out of Luck: How Well Can LLMs Trained on Vulnerability Datasets Detect Top 25 CWE Weaknesses?** | 构建 **BenchVul**（手工标注、覆盖 MITRE Top 25 CWE） 与 **TitanVul**（38 k 高质量函数），并提出 **Realistic Vulnerability Generation (RVG)** 用 LLM 合成缺失 CWE 的样本。 | 在 OOD（BenchVul）上，TitanVul 训练模型的准确率 **0.932**（比前沿模型提升 5.8%），显示 **数据质量与合成技术对 LLM 漏洞检测的决定性作用**。 |
| **Large Language Model‑Based Framework for Explainable Cyberattack Detection in Automatic Generation Control Systems**（虽侧重检测但涉及 LLM 解释） | 将 **LightGBM** 检测器与 **GPT‑3.5/4 系列** 结合，实时生成 **自然语言解释**（目标、规模、起始时间）。 | 在 100 例 AGC 攻击中，GPT‑4o mini 的解释准确率 **93%**，误差极低，展示了 “**检测 + 可解释**” 的实用化路径。 |

### 2. 防御技术的共性与区别

| 方法 | 防御思路 | 关键技术 | 适用模型 |
|------|----------|----------|----------|
| **PRISM** | 利用 **组合推理漏洞**（多步视觉信息累积）进行 **jailbreak**，展示防御缺口。 | ROP‑式分解、视觉 gadget、序列化提示 | 大型 **LVLM**（多模态） |
| **SecTOW** | **迭代对抗学习**：攻击者（RL）发现新漏洞，防御者（RL）持续更新。 | GRPO 强化学习、奖励简化、质量监控 | 通用 **LLM**（文本） |
| **Strategic Deflection** | **语义偏移** 而非拒绝，针对 **logit‑level** 隐蔽攻击。 | 生成“相邻”答案、保留合法信息 | 单模态 **LLM**（文本） |
| **Prompt‑Optimized Red Teaming** | **攻方**（Prompt）优化提升 **ASR**，间接为防御提供更强的评估基准。 | 多次随机重跑、成功率统计 | 所有可接受 Prompt 的 LLM |
| **RVG + TitanVul** | **数据层面** 提升检测模型的 **OOD 泛化**，间接减轻模型被利用的风险。 | 多源合并、去重、LLM 自动标注、
