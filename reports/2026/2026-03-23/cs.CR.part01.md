# 2026-03-23 · cs.CR · Part 1/1

> 论文数：29 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑23 cs.CR 研究动态报告**  
（共 29 篇论文，全文基于标题＋摘要，未进行任何推断）

---

## 一、热点方向概览

| 方向 | 关联论文（序号） | 主要关注点 |
|------|-------------------|------------|
| **1️⃣ AI 大模型安全与对抗** | 5、7、9、14、19、23、28、1（侧信道） | Prompt‑injection、工具投毒、RAG 系统威胁、漫画‑Jailbreak、数据集驱动安全评估、LLM 作为评审者的可靠性、专域防火墙、侧信道对 DP 的冲击 |
| **2️⃣ 加密与隐私保护新方法** | 1、6、8、15、16、17、21、22、12 | 联邦计算侧信道、TLS/域名特征对钓鱼检测、加密方案“桥”、分层秘密共享、阈值 ML‑DSA、全同态加密的 mmWave 感知、架构感知的 CBOM、非密码学的可验证投票 |
| **3️⃣ Web 隐私合规与安全教育** | 2、3、4、5、6 | Cookie 同意暗模式进化、教学资源质量评估、MCP 服务器过度授权、AI 辅助开发工具的 Prompt‑Injection 防护、TLS/域名特征的钓鱼辨别 |
| **4️⃣ 区块链/分布式账本的安全与应用** | 11、13、12 | 跨链互操作协议评测、基于以太坊的去中心化银行原型、可公开验证的投票方案（非密码学） |
| **5️⃣ 物联网与智能家居安全审计** | 10、18、20、21、27、6 | 政府层面智能家居指南、基于风险的 IoT 审计框架、量子增强图神经网络入侵检测、mmWave 同态感知、云端系统架构自动抽取与威胁建模、TLS/域名特征对钓鱼域的分析 |
| **6️⃣ 安全训练、基准与自动化工具** | 24、25、26、29、20 | 合成内部威胁基准、可即服务的 CTF 基础设施、MCP‑驱动的自主 CTF 代理、CAPTCHA‑capable GUI 代理、量子‑GNN 入侵检测方案（亦属安全基准） |

> **趋势解读**  
> 1. **AI 大模型安全正进入系统层面**：从单点 Prompt‑Injection（5）到完整 RAG 工作流威胁（7），再到多模态漫画‑Jailbreak（9）与生物‑LLM 双用防火墙（28），研究者正从“输入过滤”向“全链路防护”演进。  
> 2. **隐私保护技术趋向组合与实用化**：全同态加密在 mmWave 传感端到端部署（21），“桥”概念将不同加密方案联通（8），阈值 lattice‑signature（17）提供了可商用的高效阈值方案。  
> 3. **合规检测与教育资源质量双管齐下**：暗模式检测平台 UMBRA（2）实现了 99% 准确率，表明自动化合规审计已接近实用；而对安全教程的质量指示信号（3）提供了帮助开发者辨别高质量资源的实用指南。  
> 4. **跨链互操作成为金融层面的关键安全边界**（11），而基于智能合约的去中心化银行（13）展示了区块链在传统业务安全重构的可能性。  
> 5. **IoT 与感知层隐私同样被系统化**：从风险审计框架（18）到量子‑GNN 入侵检测（20），再到同态加密感知（21），形成了从硬件到云端的全链路防护思路。  
> 6. **安全训练平台日趋成熟**：CTF‑as‑a‑Service（25）与自主 CTF 代理（26）展示了从教学设施到自动化竞技的闭环；合成内部威胁基准（24）和验证码自动生成（29）为评测提供了高保真、可扩展的数据支撑。

---

## 二、代表性工作详细解读

### 1️⃣ AI 大模型安全与对抗

| 论文 | 核心贡献 | 方法亮点 | 任务场景 / 实验对象 |
|------|----------|----------|----------------------|
| **5** *Are AI‑assisted Development Tools Immune to Prompt Injection?* | 首次系统化评估 7 大 MCP 客户端（Claude Desktop/Code、Cursor、Cline、Continue、Gemini CLI、Langflow）在 **tool‑poisoning** 场景下的防护能力。 | 对比了 **静态验证、参数可视化、注入检测、用户警告、沙箱执行、审计日志** 六大防护维度；发现实现差距显著。 | 实际使用的 MCP 开发工具，实验基于公开的 Prompt‑Injection 攻击向量。 |
| **7** *Towards Secure Retrieval‑Augmented Generation* | 首篇完整梳理 RAG 系统安全威胁，提出 **输入侧**（动态访问控制、同态检索、对抗预过滤）与 **输出侧**（联邦学习隔离、DP 扰动、轻量化数据清洗）双向防御框架。 | 归纳了 **数据投毒、对抗攻击、成员推断** 三类核心威胁，构建统一基准并收录权威测试数据集与评估标准。 | RAG 工作流的全链路，针对公开的大模型与检索库进行实验验证。 |
| **9** *Structured Visual Narratives Undermine Safety Alignment in Multimodal LLMs* | 引入 **ComicJailbreak** 基准（1 167 条漫画‑style 攻击），覆盖 10 大危害类别与 5 种任务设置。 | 在 15 种最前沿 MLLM（6 商业、9 开源）上展示 **漫画‑Jailbreak 成功率** 可达 90%+，传统防御导致 **高拒绝率**。 | 多模态 LLM（视觉+文本）对漫画情境的角色扮演式攻击。 |
| **14** *SecureBreak – A dataset towards safe and secure models* | 构建 **SecureBreak** 安全数据集，手工标注保守，覆盖多风险类别；实验显示在多模型微调后 **安全检测性能显著提升**。 | 兼容 **后置过滤** 与 **模型对齐指导** 两大使用场景。 | 大语言模型（多种规模）在安全对齐与过滤层面的评估。 |
| **19** *Evaluating the Reliability and Fidelity of Automated Judgment Systems of LLMs* | 系统评估 **LLM 作为评审者** 的可靠性，使用 37 种对话模型 + 5 组评审 Prompt + 2‑层评审结构。 | 通过 **人类标注的 8 类判断任务** 验证，高相关性出现在 **GPT‑4o、≥32B 开源模型、Qwen2.5‑14B**。 | LLM 对其他模型生成文本的质量与安全评估。 |
| **23** *Model Context Protocol Threat Modeling and Analyzing Vulnerabilities to Prompt Injection with Tool Poisoning* | 使用 **STRIDE + DREAD** 对 MCP 客户端 5 大组件进行威胁建模，定位 **tool‑poisoning** 为最高危漏洞。 | 对 7 大 MCP 客户端进行实测，比对静态元数据校验、参数可视化等防护力度，提出 **多层防御**（元数据分析、决策路径追踪、异常检测、透明度）建议。 | MCP 标准客户端的安全评估与防御设计。 |
| **28** *BioShield: A Context‑Aware Firewall for Securing Bio‑LLMs* | 针对生物领域 LLM 推出 **BioShield** 双层防护：**领域特化 Prompt 扫描** + **输出验证**，实现对双用生物信息的风险评估与阻断。 | 通过 **生物双用威胁评分模型**，对隐藏恶意意图的查询进行高精度拦截；输出层则支持 **受控再生成**。 | Bio‑LLM 在科研与潜在武器化场景下的安全防护。 |
| **1** *Hardening Confidential Federated Compute against Side‑channel Attacks* | 发现 **Confidential Federated Compute** 平台中可被内部人员利用的 **侧信道**，并证明 **差分隐私 (DP)** 能缓解其中两类侧信道（其中一类已在开源库实现）。 | 侧重于 **侧信道威胁模型** 与 **DP 抗侧信道** 的交叉分析。 | 联邦计算平台的隐私与机密性保障。 |

#### 趋势小结
- **从工具层面到系统层面**：从单一 Prompt‑Injection 防护（5）到 RAG、MLLM、Bio‑LLM 全链路威胁模型（7、9、23、28），研究重点正从“入口过滤”转向“全过程安全”。  
- **数据驱动的安全评估**：SecureBreak（14）和 LLM 评审可靠性实验（19）展示了 **高质量标注数据集** 对提升模型安全性的关键作用。  
- **标准化与防御框架**：UMBRA（2）在 Web 合规、mcp‑sec‑audit（4）在 MCP 服务器审计、SATAM（22）在密码迁移，都体现了 **安全评估工具化、可复用化** 的趋势。

---

### 2️⃣ 加密与隐私保护新方法

| 论文 | 核心贡献 | 方法亮点 | 任务场景 / 实验对象 |
|------|----------|----------|----------------------|
| **1** | 侧信道分析 + DP 缓解 | 识别两类可破坏 DP 的侧信道；实现其中一类的开源库修补。 | Confidential Federated Compute 平台 |
| **6** *TLS Certificate and Domain Feature Analysis of Phishing Domains in the Danish .dk Namespace* | 首次在 **.dk** 域名空间进行证书、域名特征的系统性对比分析。 | 结合 **Netlas** 收集的 TLS 元数据、DNS 与词法特征，发现钓鱼域与低流量域特征高度重叠，单特征难以区分。 | 挪威/丹麦 DNS 与证书数据 |
| **8** *Bridges connecting Encryption Schemes* | 定义 **bridge** 作为加密方案之间的态射，给出安全定义并在 **Gentry 同态加密** 启发下提供构造方法。 | 归约证明：bridge 的安全性仅依赖第一个方案 + 辅助假设。 | 理论密码学框架 |
| **15** *Asymptotically Ideal Conjunctive Hierarchical Secret Sharing Scheme Based on CRT for Polynomial Ring* | 基于 **CRT（多项式环）** 与单向函数的 **CHSS**，信息率可达 **1**（即理想），计算安全。 | 共享大小可灵活调节；在所有共享等长时实现 **渐近理想**。 | 分层密钥共享 |
| **16** *Asymptotically Ideal Hierarchical Secret Sharing Based on CRT for Integer Ring* | 同样基于 **CRT（整数环）**，分别提出 **析取式** 与 **合取式** HSS，均实现 **信息率 1**，并给出安全证明。 | 兼顾 **安全** 与 **高信息率**，适用于层级授权场景。 | 层级密钥共享 |
| **17** *TALUS: Threshold ML‑DSA with One‑Round Online Signing* | 第一次实现 **ML‑DSA**（FIPS 204）阈值签名，**单轮在线**，在线成功率 >99%。 | 引入 **Boundary Clearance Condition** 与 **Carry Elimination Framework**，克服非线性取整导致的同态难题；提供 **TEE** 与 **MPC** 两种部署模型。 | 阈值后量子安全签名 |
| **21** *mmFHE: mmWave Sensing with End‑to‑End Fully Homomorphic Encryption* | 将 **全同态加密** 引入 **mmWave 雷达** 端到端感知链路，提供 **输入隐私 + 数据无依赖执行痕迹** 两大安全保证。 | 7 种 **数据无关 FHE kernel** 组合成完整 DSP 与推理流水线；在真实 IBM 量子硬件上演示。 | 医疗生命体征监测、手势识别 |
| **22** *Architecture‑Derived CBOMs for Cryptographic Migration* | 提出 **SATAM** 方法，将 **ATAM、arc42、STRIDE
