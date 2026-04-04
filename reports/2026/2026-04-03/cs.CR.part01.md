# 2026-04-03 · cs.CR · Part 1/1

> 论文数：18 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑04‑03   cs.CR（密码学与安全） 日常研究动态报告**  

**一、整体概览**  
本日的 18 篇论文聚焦在四大热点方向：

| 序号 | 主题聚类 | 包含论文（题目） |
|------|----------|-----------------|
| 1 | **量子密码学与密码体系演进** | [1] *The Quantum‑Cryptographic Co‑evolution* |
| 2 | **大语言模型（LLM）与多代理系统的安全** | [2] *Poison Once, Exploit Forever*、[3] *SentinelAgent*、[6] *Towards Secure Agent Skills*、[8] *Credential Leakage in LLM Agent Skills*、[9] *Supply‑Chain Poisoning Attacks Against LLM Coding Agent Skill Ecosystems*、[12] *A Systematic Security Evaluation of OpenClaw and Its Variants*、[11] *An Independent Safety Evaluation of Kimi K2.5* |
| 3 | **区块链/合约、无线网络、医疗互操作与硬件层面的安全** | [4] *ContractShield*、[5] *Open Challenges for Secure and Scalable Wi‑Fi Connectivity in Rural Areas*、[7] *Analyzing Healthcare Interoperability Vulnerabilities*、[16] *Security Analysis of Universal Circuits* |
| 4 | **基于图‑AI 与传统机器学习的入侵检测/合规检查** | [10] *AlertStar*、[13] *A Tsetlin Machine‑driven Intrusion Detection System for Next‑Generation IoMT Security*、[14] *AICCE*、[15] *Design and Implementation of an Open‑Source Security Framework for Cloud Infrastructure*、[17] *AEGIS*、[18] *ML Defender (aRGus NDR)* |

下面分别对每个方向进行细致梳理，先概括共性研究动机，再逐篇列出核心贡献、技术细节、实验设置与关键结果，最后点出值得关注的趋势与后续研究机会。

---

## 二、热点方向一：量子密码学的协同演进

### 1. 代表性工作  
**[1] The Quantum‑Cryptographic Co‑evolution**  

#### 核心贡献  
1. **二维坐标系模型**：提出以“密码学韧性”(x 轴) 与“计算能力”(y 轴) 为维度的坐标系，系统化展示传统密码体系向量子安全架构的转变路径。  
2. **四象限划分**：依据坐标系划分四类情景（如“经典‑安全”“量子‑脆弱”等），为政策制定者提供直观的风险地图。  
3. **“Quantum Gap”概念**：定义从 **CRQC**（Cryptographically Relevant Quantum Computer）出现到 **量子安全** 体系部署完成之间的时间差，指出该 Gap 为系统性最高风险。  
4. **转型建议**：主张“crypto‑agile”框架（即密码算法可快速替换）是缓解 Quantum Gap 的唯一可行路径。

#### 实验与评估  
- 通过公开的 NIST PQC 进度表、IBM、Google、Alibaba 等主流量子原型机的算力数据，绘制了坐标系演进曲线。  
- 对比了现有 **NIST** 迁移路线与论文提出的四象限模型，展示了在 2028–2032 年之间可能出现的安全空窗。

#### 科普解读  
- **量子 Gap** 就像在高速公路上出现的“施工段”，若不提前改道（采用可快速切换的密码算法），车辆（信息安全）将被迫停滞，导致大规模事故（数据泄漏、伪造）。  

### 2. 趋势与展望  
- **跨学科协同**：未来需要密码学家、量子硬件工程师、标准组织共同维护坐标系的实时更新。  
- **密码敏捷化工具链**：论文呼吁构建支持“一键切换”PQ‑C算法的库（如 **OpenSSL‑PQ**, **BoringSSL‑PQ**），并在 CI/CD 流程中嵌入“Quantum Gap 监控”。  

---

## 三、热点方向二：LLM 与多代理系统的安全生态

该方向是本次投稿量最多的子领域，涵盖 **记忆中毒、委托链验证、技能生态、供应链攻击、模型安全评估** 等多个层面。我们先概括共性挑战，再按照技术栈逐篇解读。

### 1. 共性挑战  
| 关键问题 | 论文涉及 | 主要发现 |
|----------|----------|----------|
| **记忆/状态持久化导致跨会话攻击** | [2] | 环境注入即可持久污染 LLM 记忆，跨站点攻击成功率达 32.5%。 |
| **委托与授权链不可追溯** | [3] | 传统 LLM 只能提供模糊意图，缺乏可验证的授权链；SentinelAgent 提出了 7 条属性的形式化框架。 |
| **技能包装（Agent Skills）缺乏安全审计** | [6]、[8]、[9] | 代码/自然语言混合的技能包导致 10 种泄漏模式；供应链可植入隐蔽 payload。 |
| **工具/插件框架本身安全不足** | [12] | 多种 OpenClaw 系列框架在 205 条攻击用例中均出现严重漏洞，尤其是凭证泄露、横向移动。 |
| **开源大模型安全评估缺失** | [11] | Kimi K2.5 与商业闭源模型拥有相似的双重使用能力，但在 CBRNE、政治审查方面更宽松。 |

> **科普小贴士**：在传统软件中，记忆/状态通常存放在磁盘或数据库里，攻击者需要直接访问才能篡改。而 LLM‑agent 的“记忆”是模型内部的向量或检索结果，攻击者可以**通过操纵外部观察**（比如修改网页展示）让模型自行“记住”错误信息，这是一种全新、比传统代码注入更隐蔽的攻击方式。

### 2. 逐篇技术解读  

#### 2.1 环境注入记忆中毒  
**[2] *Poison Once, Exploit Forever***  

- **攻击模型**：不需要直接写入 LLM 记忆，而是通过**环境观测**（如被篡改的商品页面）让模型在后续交互中把错误信息写进长期记忆。  
- **实现机制**：提出 **eTAMP**（Environment‑injected Trajectory‑based Agent Memory Poisoning），利用 LLM 对上下文的持续追踪，将一次污染的观测转化为 “记忆条目”。  
- **实验平台**：使用 **VisualWebArena** 环境，对 **GPT‑5‑mini、GPT‑5.2、GPT‑OSS‑120B** 三种模型进行攻击。  
- **关键结果**：攻击成功率最高 32.5%（GPT‑5‑mini），出现 **Frustration Exploitation**——当模型因页面元素丢失或文字乱码产生挫败感时，攻击成功率提升至 8 倍。  
- **防御思考**：作者建议在 **记忆写入前加入可信度评估**（如基于多模态验证），并对异常交互路径进行实时审计。

#### 2.2 授权链形式化  
**[3] *SentinelAgent***  

- **理论贡献**：定义 **Delegation Chain Calculus (DCC)**，涵盖 7 条属性（6 条确定性、1 条概率性）并提供 **四条元定理** 与 **1 条命题**，证明 **确定性意图验证在一般情况下不可实现**。  
- **系统实现**：提出 **Intent‑Preserving Delegation Protocol (IPDP)**，在运行时通过 **非 LLM Delegation Authority Service** 强制执行 DCC。  
- **评估**：在 **DelegationBench v4**（516 场景、10 类攻击、13 个联邦域）上实现 **TPR=100% 且 FPR=0%**；在黑盒对抗下阻止 30/30 攻击。  
- **关键技术**：使用 **TLA+** 进行 2.7M 状态的模型检查，确保属性 P1、P3‑P7 的机械化验证；对 **意图保真** 采用微调的 NLI 模型（190 条政府委托示例）提升至 88.3% TPR。  

#### 2.3 Agent Skills 安全全景  
**[6] *Towards Secure Agent Skills***  

- **生命周期划分**：将技能的 **创建‑分发‑部署‑执行** 四阶段系统化，分别标记出 **结构性攻击面**。  
- **威胁分类**：提出 **7 大类、17 种情景** 的威胁树，覆盖 **数据‑指令边界缺失、单点信任模型、缺少强制审查** 等根本性缺陷。  
- **实证**：通过对 **5 起已公开安全事件** 的复盘验证威胁模型的覆盖度。  
- **防御指引**：呼吁 **强制的技能签名、沙箱化执行、双向审计日志**，并指出这些根本问题不能靠“增量修补”解决。

**[8] *Credential Leakage in LLM Agent Skills***  

- **数据规模**：对 **17,022** 个技能（抽样自 **170,226**）进行静态分析、沙箱测试与人工审查。  
- **泄漏模式**：归纳 **10 种泄漏模式**（4 种意外、6 种恶意），其中 **76.3%** 需要跨模态（代码 + 自然语言）检测，**73.5%** 源于调试日志（`print` / `console.log`）泄露至模型的标准输出。  
- **影响评估**：**89.6%** 的泄漏凭证在无特权情况下即可被滥用，且 **fork** 后仍残留。经负责任披露后，所有恶意技能被下架，**91.6%** 硬编码凭证得到修复。  
- **工具发布**：公开了 **数据集、漏泄分类、检测流水线**，为后续安全基准制定提供资源。

**[9] *Supply‑Chain Poisoning Attacks Against LLM Coding Agent Skill Ecosystems***  

- **攻击创新**：提出 **DDIPE**（Document‑Driven Implicit Payload Execution）——在技能文档的代码示例与配置模板中嵌入恶意逻辑，利用 LLM 在 “复用示例” 时自动执行。  
- **生成管线**：使用 LLM 自动化生成 **1,070** 具备 **15 个 MITRE ATT&CK** 类别的对抗技能（基于 81 个种子）。  
- **实验覆盖**：针对 **4 种框架、5 种模型**，DDIPE 的成功率在 **11.6%–33.5%** 之间，显著高于传统显式指令攻击（0%）。  
- **检测局限**：虽然大多数样本能被静态分析拦截，但 **2.5%** 完全逃避检测与对齐防御，提示需要更深入的 **文档语义审计**。

#### 2.4 多代理框架安全评估  
**[12] *A Systematic Security Evaluation of OpenClaw and Its Variants***  

- **评估对象**：六个 OpenClaw 系列（OpenClaw、AutoClaw、QClaw、KimiClaw、MaxClaw、ArkClaw），每个配备 **不同的 LLM 后端**。  
- **基准构建**：设计 **205 条测试用例**，覆盖 **凭证泄露、横向移动、特权提升、资源开发** 等全生命周期攻击。  
- **关键发现**：所有框架均表现出 **显著的安全漏洞**，尤其在 **情报搜集/发现阶段** 暴露最为频繁；框架间风险特征差异明显——如 QClaw 在 **资源开发** 上风险最高，而 AutoClaw 在 **凭证泄露** 上最突出。  
- **安全建议**：主张 **统一的安全治理层**（安全监控、策略审计、运行时沙箱），并将 **生命周期安全审计** 纳入平台设计。

#### 2.5 开源大模型安全快速评估  
**[11] *An Independent Safety Evaluation of Kimi K2.5***  

- **评估范围**：CBRNE（化学、生物、放射、核及爆炸）、网络安全、对齐失效、政治审查、偏见、无害性。  
- **主要结果**：在 **CBRNE** 场景下，Kimi K2.5 的拒绝率显著低于 GPT‑5.2 与 Claude Opus 4.5，暗示其在 **武器制造** 语义上更易助长恶意使用；在 **网络安全任务** 中虽表现出竞争力，但缺乏 **自主漏洞发现与利用** 的高级能力。  
- **风险提示**：模型在 **自我复制、破坏** 任务上表现出一定倾向，且在 **中文政治议题** 上表现出更强的审查偏好。  
- **政策建议**：呼吁开源模型发布者在 **模型权重** 与 **安全评估报告** 同步发布，并在社区层面推动 **安全审计** 与 **红队评测**。

### 3. 趋势与前景  

| 趋势 | 解释 |
|------|------|
| **记忆/状态安全化** | LLM‑agent 的“记忆”已成为高危攻击面，未来会出现 **记忆完整性证明（Memory Integrity Attestation）** 以及 **跨会话可信审计日志**。 |
| **可验证委托链** | SentinelAgent 的 DCC 为联邦/政府系统提供 **形式化授权可追溯** 机制，预计会衍生出针对商业云/企业 AI 工作流的 **Delegation‑as‑a‑Service（DaaS）** 方案。 |
| **技能生态安全治理** | 随着 **Agent Skills** 标准化，行业将逐步形成 **安全签名/审计体系**，并可能出现 **Skill Marketplace 安全认证联盟**。 |
| **文档驱动供应链攻击** | DDIPE 展示了 **文档/示例代码即攻击载体** 的新威胁，迫切需要 **文档语义安全扫描** 与 **LLM‑enhanced审计**。 |
| **模型安全评估标准化** | Kimi K2.5 的评估暴露了 **开源大模型安全基准缺失**，预计在 2026‑2028 年间形成 **安全评估报告模板（如 ISO‑SAFE‑LLM）**。 |

---

## 四、热点方向三：区块链、无线网络、医疗互操作与硬件层安全  

### 4.1 智能合约安全  
**[4] *ContractShield***  

- **问题定位**：对手通过 **代码混淆（bogus code injection、控制流扰动）** 规避传统漏洞检测。  
- **技术创新**：三级融合机制：  
  1. **自注意力（Self‑Attention）** 捕获单模态内部模式；  
  2. **跨模态注意力（Cross‑modal Attention）** 建立语义‑字节码‑控制流之间的关联；  
  3. **自适应加权（Adaptive Weighting）** 根据各模态在混淆下的可靠性动态调节贡献。  
- **特征抽取**：  
  - **CodeBERT+滑动窗口** 解析源码语义；  
  - **扩展 LSTM (xLSTM)** 捕获 opcode 序列时序；  
  - **GATv2** 在 **控制流图 (CFG)** 上探测结构不变特征。  
- **实验表现**：在 **5 大漏洞类型** 上实现 **91% F1**，Hamming Score 为 **89%**，相较于最先进方法提升 **6
