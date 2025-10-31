# 2025-10-30 · cs.CR · Part 1/1

> 论文数：18 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑10‑30  cs.CR（计算机安全）每日研究动态报告**  
（共 18 篇论文，覆盖 LLM 安全、AI 代码漏洞、隐私防护、密码学提升、图神经网络、自然语言处理等多条前沿脉络）

---

## 一、热点方向概览

| 方向 | 关键问题 | 代表性工作（论文编号） |
|------|----------|------------------------|
| **LLM 与自主 Agent 的安全防护** | 红队攻击、指令注入、可验证水印、跨阶段信任缺失、编码层过滤 | ① SIRAJ、⑥ AgentSentry、⑦ PVMark、⑧ Unvalidated Trust、⑮ CPT‑Filtering |
| **AI 生成代码的安全质量** | 大规模代码漏洞分布、语言差异、文档生成副作用 | ③ Security Vulnerabilities in AI‑Generated Code |
| **隐私与后期可审计性** | 本地差分隐私投毒、超 App 交易痕迹删除、任务‑中心访问控制、旁观者隐私缺失 | ② PEEL、⑤ Who Moved My Transaction?、⑥ AgentSentry、⑪ Interdependent Privacy |
| **密码学与后量子防护** | 同态加密在 CPS 中的保密增益、混合后量子 X.509 证书设计 | ④ Confidential FRIT via Homomorphic Encryption、⑱ Hybrid Post‑Quantum X.509 Schemes |
| **图神经网络在网络安全异常检测** | 异构图建模、时序演化、基准缺失 | ⑧ Survey of HGNN for Cybersecurity Anomaly Detection |
| **网络安全领域 NER 与数据集标准化** | 标注不统一导致模型噪声、跨数据集泛化差 | ⑩ CyberNER |
| **数据所有权与版权保护** | 静态后门水印易被检测、高清图像场景挑战 | ⑨ SSCL‑BW |
| **渗透测试与自动化威胁建模** | 手工模型耗时、调用图聚类的可扩展性 | ⑫ A Comprehensive Evaluation of System Penetration Testing、⑭ Automated Security Risk Detection via Call Graph |
| **语义通信的对抗安全** | 语义信息泄露、物理层+语义层多层干扰 | ⑬ DRL‑Empowered Multi‑Level Jamming |

> **总体趋势**：2025 年 4‑Q 研究正从“单一防御”（如传统防火墙、加密）向 **“多层、多模态、可验证、可审计”** 迁移；LLM 及其 Agent 成为安全红队与防御的双向焦点；隐私法规仍滞后，学术界通过 **理论框架 + 轻量化实现**（PEEL、CPT‑Filtering）填补空白；后量子与同态加密的 **系统级落地** 正在从概念验证走向对标工业安全等级（如 CPS、X.509 基础设施）。

---

## 二、代表性工作细读

### 1. LLM 与自主 Agent 的安全防护

| 编号 | 论文标题 | 主要贡献 | 方法亮点 | 实验与结果 |
|------|----------|----------|----------|------------|
| **[1]** | **SIRAJ: Diverse and Efficient Red‑Teaming for LLM Agents via Distilled Structured Reasoning** | 首个针对 **黑盒 LLM Agent** 的通用红队框架。两阶段：① 自动生成覆盖多风险结果、工具调用轨迹的种子测试；② 基于前一次执行轨迹迭代构造对抗攻击。 | 1. **结构化推理蒸馏**：将大模型（Deepseek‑R1，671B）推理过程编码为结构化形式，用以训练 **8B** 小模型；2. **动态风险覆盖** —— 通过种子多样性提升 2‑2.5× 的风险结果覆盖率。 | 在多种公开 Agent（工具调用、规划能力）上，蒸馏模型的攻击成功率提升 **100%**，超越原始 671B 模型；种子生成显著提升风险覆盖。 |
| **[6]** | **Who Grants the Agent Power? Defending Against Instruction Injection via Task‑Centric Access Control** | 针对 **指令注入**（攻击者在正常邮件等内容中植入恶意指令）提出运行时 **任务‑中心** 权限控制框架 AgentSentry。 | 1. 动态生成 **最小化、临时** 权限策略，仅在特定任务期间生效；2. 自动撤销策略防止权限残留。 | 在针对邮件转发私密信息的攻击实验中，AgentSentry 完全阻断攻击且不影响合法任务完成。 |
| **[7]** | **PVMark: Enabling Public Verifiability for LLM Watermarking Schemes** | 解决 **水印检测不可公开** 的信任危机。利用 **Zero‑Knowledge Proof (ZKP)** 将检测过程公开可验证。 | 1. 将 watermark 检测的关键步骤（映射、随机数生成、比较、求和）抽象为 ZKP 约束；2. 多语言实现（Python、Rust、Circom）覆盖 3 种 watermark、3 种 hash、4 种 ZKP 协议。 | 实验显示在不牺牲检测准确率的前提下，PVMark 实现 **公开验证**，开辟可审计水印的实用路径。 |
| **[15]** | **Broken‑Token: Filtering Obfuscated Prompts by Counting Characters‑Per‑Token** | 提出 **CPT‑Filtering**，利用 BPE 分词器对 **异常高字符‑每‑Token** 的特征识别编码/密文化的恶意提示。 | 1. **模型无关**、**零成本**（仅计算 CPT）；2. 在 100k+ 编码样本上，对多种加密/编码方案、不同 tokenizer 均保持 **近乎完美** 的检测率。 | 对比现有基于 LLM 检测或 perplexity 的方法，CPT‑Filtering 减少数十倍的计算开销，且在短文本上仍保持高召回。 |
| **[17]** | **Unvalidated Trust: Cross‑Stage Vulnerabilities in Large Language Model Architectures** | 对 **多阶段 LLM 流水线**（如检索‑增强、工具调用）进行风险体系化分析，提出 **41 条风险模式**（实现层、输入非中性解释、隐式状态改写等）。 | 1. **机制中心化** 的分类法；2. 通过实例展示单纯字符串过滤无法阻止的跨阶段攻击；3. 提出 **Zero‑Trust** 设计原则（来源完整性、上下文封印、计划重新验证）。 | 引入概念性防御原型 **Countermind**，提供实现蓝图供后续系统化防护。 |

**共性与对比**  
- **共性**：均聚焦 **LLM/Agent 的安全风险**，强调 **可验证、可审计** 的防御机制，且在实验中均使用 **真实大型模型**（ChatGPT、DeepSeek‑R1 等）进行评估。  
- **差异**：SIRAJ 着眼 **红队生成** 与 **模型蒸馏** 的效率；AgentSentry 在 **运行时权限控制** 视角切入；PVMark 与 CPT‑Filtering 分别提供 **后续检测可公开** 与 **输入层轻量过滤**；Unvalidated Trust 则从 **系统架构层面** 给出风险分类和零信任原则。  
- **亮点**：蒸馏 8B 红队模型的 **攻击成功率翻倍**（①）；任务‑中心临时权限的 **最小特权原则**（⑥）；ZKP 与 watermark 结合实现 **公开可验证**（⑦）；CPT‑Filtering 以 **字符/Token 比** 实现 **几乎零资源消耗** 的防御（⑮）。

### 2. AI 生成代码的安全质量

| 编号 | 论文标题 | 主要贡献 | 方法与数据 | 关键发现 |
|------|----------|----------|------------|----------|
| **[3]** | **Security Vulnerabilities in AI‑Generated Code: A Large‑Scale Analysis of Public GitHub Repositories** | 首次在 **GitHub 公共仓库** 上进行 **7,703** 份 AI 生成代码的大规模安全漏洞统计。 | 使用 **CodeQL** 进行静态分析；覆盖四大 AI 编码工具（ChatGPT、GitHub Copilot、Amazon CodeWhisperer、Tabnine）。 | 1. **87.9%** 代码无 CWE 标记漏洞；2. **Python** 漏洞率最高 **16‑18%**，而 **TypeScript** 仅 **2.5‑7%**；3. Copilot 在 Python 与 TypeScript 上的 **安全密度**（LOC/CWE）最佳，ChatGPT 在 JavaScript 上表现更佳；4. **39%** 文件为 AI 生成的文档，提示维护成本潜在上升。 |

> **科普解读**：即使大多数 AI 生成代码看起来“安全”，但不同语言的漏洞分布差异显著，开发者在使用 AI 辅助编程时仍需结合 **语言特性** 与 **工具对比**，进行手动安全审计。

### 3. 隐私、后期审计与任务‑中心权限

| 编号 | 论文标题 | 研究焦点 | 方法创新 | 实验/评估 |
|------|----------|----------|----------|-----------|
| **[2]** | **PEEL: A Poisoning‑Exposing Encoding Theoretical Framework for Local Differential Privacy** | LDP 在 **IoT** 场景下的 **投毒攻击** 检测 | 将 LDP 扰动后的数据 **稀疏化 → 归一化 → 低秩投影**，在 **重编码空间** 暴露结构不一致，从而捕获 **输出 & 规则投毒**。 | 通过理论证明保持 **无偏性、统计精度**；实验显示 **暴露准确率** 超越四种最先进防御，且 **客户端计算成本** 大幅下降。 |
| **[5]** | **Who Moved My Transaction? Uncovering Post‑Transaction Auditability Vulnerabilities in Modern Super Apps** | 超级 App **事务后审计** 的可删除性风险 | 实地访谈 6 位志愿者、在 6 款主流超级 App 进行 **删除交易记录** 操作的交叉评估。 | 5/6 App（≈83%）允许 **无强认证** 删除交易记录，仅 1 款需生物识别。揭示 **审计链脆弱**，呼吁在支付系统中加入 **不可篡改的审计日志**。 |
| **[6]** | **Who Grants the Agent Power? Defending Against Instruction Injection via Task‑Centric Access Control** | 任务‑中心的 **动态最小权限** 控制 | 在移动端 Agent 中嵌入 **AgentSentry**，基于任务粒度即时生成、撤销权限。 | 成功阻止指令注入攻击（邮件转发私密信息），不影响合法任务执行。 |
| **[11]** | **Interdependent Privacy in Smart Homes: Hunting for Bystanders in Privacy Policies** | 智能家居 **旁观者隐私**（访客、邻居）政策缺失 | 对 20 款视频门铃/摄像头产品的 **隐私政策** 进行文本分析，归纳 **免责声明式** 处理方式；结合真实案例展示潜在泄露。 | 绝大多数仅把责任转嫁给用户，未提供技术或法律层面的 **旁观者保护**，并给出 **政策与系统设计** 的改进建议。 |

**共性**：四篇均关注 **传统安全防护之外的“后期”或“间接”风险**（投毒、审计、权限、旁观者）。  
**区别**：PEEL 从 **理论框架 + 轻量后处理** 入手，侧重 **IoT 边端**；Super App 与 Smart Camera 侧重 **用户可操作性** 与 **法规空白**；AgentSentry 则提供 **运行时系统级控制**。

### 4. 密码学与后量子防护

| 编号 | 论文标题 | 贡献要点 | 使用的密码技术 | 实验评估 |
|------|----------|----------|----------------|----------|
| **[4]** | **Confidential FRIT via Homomorphic Encryption** | 将 **数据驱动的增益调节（FRIT）** 迁移至 **边缘服务器**，全程使用 **同态加密**（ElGamal、CKKS）保持机密性。 | 将矩阵求逆转换为 **向量求和** 形式，以适配同态运算；提供 **128‑bit 安全** 参数选型指南。 | 数值实验显示在加密计算开销可接受的前提下，精度与传统明文方法相当。 |
| **[18]** | **A Comparative Study of Hybrid Post‑Quantum Cryptographic X.509 Certificate Schemes** | 系统化比较 **三种混合 PQ X.509 方案**（Composite、Catalyst、Chameleon），从 **证书大小、计算效率、迁移可行性** 多维度评估。 | 依据 NIST 2024 PQC 标准（如 Kyber、Dilithium）构建 **混合结构**（传统+PQ） | 报告提供 **选型指南**，指出不同应用场景（IoT、企业 VPN、云服务）对应的最佳方案。 |

> **科普提示**：同态加密可以在 **不解密** 的情况下完成线性代数运算，适用于 **边缘计算** 的控制调参；混合后量子证书则在 **传统 PKI** 与 **量子安全** 之间提供平滑过渡路径。

### 5. 异构图神经网络（HGNN）在网络安全异常检测的综述

| 编号 | 论文标题 | 综述价值 | 关键分类 | 主要发现 |
|------|----------|----------|----------|----------|
| **[8]** | **A Survey of Heterogeneous Graph Neural Networks for Cybersecurity Anomaly Detection** | 首次系统化梳理 **HGNN** 在 **网络安全异常检测** 中的研究碎片。 | 1. 按 **异常类型**（内部威胁、访问违规、协同攻击）划分；2.
