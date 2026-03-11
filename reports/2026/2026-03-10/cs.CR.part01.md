# 2026-03-10 · cs.CR · Part 1/1

> 论文数：33 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑03‑10 cs.CR 每日研究动态报告  

**总览**：本日共计 33 篇论文，涉及 **恶意软件检测、移动端大模型安全、Multi‑Agent 与平台协议防护、差分隐私与安全数据库、Private Information Retrieval、视觉‑语言模型对齐攻击、硬件可信执行与熵供给、匿名网络行为测绘、图像隐写、威胁溯源、Web 安全、LLM 在情报分析中的局限、扩散模型水印、自动化程序修复、可搜索加密、多方博弈防御、智能电网被动侦察、隐私泄露、LLM 安全评估、后量子密码服务、区块链零知签名、以及检索增强生成（RAG）系统的中毒防御等**。  
整体来看，**“LLM‑驱动的攻击与防御”**、**“可证明安全的隐私与加密原语”**、以及 **“跨域系统（IoT、移动、云、区块链）中可信执行/熵供给”** 成为本日的三大热点方向。

下面按主题进行系统化梳理，每个子章节先概括共性，再逐篇阐述核心贡献、技术细节、实验环境与评估结果，以便非专业读者快速把握研究价值。

---  

## 1. 热点方向一：LLM‑驱动的攻击与防御体系  

### 1.1 共同特征  
- **攻击侧**：利用大语言模型（LLM）生成 **代码/恶意逻辑**（如 AI‑生成恶意软件、视觉‑语言模型的推理链攻击、激活空间对抗等），或通过 **提示工程/多任务干扰** 让模型突破安全防线。  
- **防御侧**：引入 **形式化路径优先**、**强化学习回馈**、**多代理协同审计**、**安全协议抽象** 等手段，在执行前或执行期间对 LLM 行为进行约束或检测。  
- **实验基准**：大多采用公开恶意样本库（EMBER、Malimg、SOREL‑20M）或自建 AI‑生成恶意集合；安全评估使用 **准确率、误报率、攻击成功率** 以及 **多轮对话降级曲线** 等指标。  

### 1.2 代表性工作  

| 编号 | 论文标题 | 关键技术 | 研究对象 | 核心实验 | 主要结论 |
|------|----------|----------|----------|----------|----------|
| **[1]** | Synergistic Directed Execution and LLM‑Driven Analysis for Zero‑Day AI‑Generated Malware Detection | 结合 **concolic execution**、LLM‑引导路径优先、Transformer‑based 路径约束分类器 | AI 生成的恶意代码（2.5k LLM‑合成样本） | 在 EMBER、Malimg、SOREL‑20M 与自建基准上实现 98.7%（传统）/97.5%（AI‑生成）准确率；路径探索下降 73.2% | 证明 LLM 可在符号执行层面提供高效、可证明的恶意路径定位 |
| **[3]** | AgenticCyOps: Securing Multi‑Agentic AI Integration in Enterprise Cyber Operations | 构建 **攻击面分层模型**（组件、协调、协议层）并提出 **5 条防御原则**；在 SOC 工作流中落地 **Model Context Protocol (MCP)** | 多 LLM‑驱动的安全运营代理 | 对 4 条已知攻击链在前两步拦截率 72% 以上 | 为企业级多代理系统提供系统化安全基线 |
| **[6]** | Reasoning‑Oriented Programming: Chaining Semantic Gadgets to Jailbreak Large Vision Language Models | 将 **R‑OP**（Reasoning‑Oriented Programming）类比 **ROP**，通过 **semantic orthogonality** 与 **spatial isolation** 生成视觉“gadgets” | 7 种最新 LVLM（GPT‑4o、Claude 3.7 Sonnet 等） | 在 SafeBench、MM‑SafetyBench 上绕过安全对齐，提升 4.67%（开源）/9.50%（商用）攻击成功率 | 揭示 LVLM 在高层推理阶段的系统性安全漏洞 |
| **[13]** | CyberThreat‑Eval: Can Large Language Models Automate Real‑World Threat Research? | 采集真实 **CTI**（Cyber Threat Intelligence）工作流的三阶段任务，构建 **分析师中心指标**（事实准确度、内容质量、运营成本） | 各类 LLM（包括 GPT‑4、Claude、专用安全模型） | 发现 LLM 在细粒度情报抽取上 **准确率 <30%**，并频繁产生误判或遗漏 | 为 LLM 在 CTI 领域的实际落地敲响警钟 |
| **[20]** | ADVERSA: Measuring Multi‑Turn Guardrail Degradation and Judge Reliability in Large Language Models | **多轮对话红队框架**，使用 **QLoRA‑微调的 70B 攻击模型**；引入 5‑点合规评分量表；同时评估 **裁判一致性** | 前沿 LLM（Claude Opus 4.6、Gemini 3.1 Pro、GPT‑5.2） | 26.7% 的对话在 ≤ 第 2 轮即被突破；提供裁判可靠性基准 | 强调持续交互中的安全退化而非单轮“越狱” |
| **[23]** | Amnesia: Adversarial Semantic Layer Specific Activation Steering in Large Language Models | **激活空间对抗**：在 Transformer 层直接修改隐藏状态，以规避安全微调 | 开源权重 LLM（LLaMA‑2‑Chat、Mistral‑Instruct 等） | 在安全基准上实现 **>90%** 的有害内容生成，且无需额外微调 | 证明仅靠对齐微调难以抵御内部激活层攻击 |
| **[24]** | Multi‑Stream Perturbation Attack: Breaking Safety Alignment of Thinking LLMs Through Concurrent Task Interference | 在 “思考模式”下交叉 **多任务流**（插入‑颠倒‑形状变换）破坏链式推理 | 主流 LLM（Qwen3 系列、DeepSeek、Gemini 2.5 Flash） | 在 JailbreakBench、AdvBench 上攻击成功率 **>80%**，思考崩溃率最高 17%，重复率 60% | 揭示思考链路是安全对齐的新弱点 |
| **[25]** | Execution Is the New Attack Surface: Survivability‑Aware Agentic Crypto Trading with OpenClaw‑Style Local Executors | 在 **OpenClaw** 代理堆栈中加入 **Survivability‑Aware Execution (SAE)** 中间层，定义 **ExecutionRequest/Context/Decision** 合约 | 加密交易机器人（基于 Binance 永续合约） | 通过离线回放降低最大回撤(MDD) 从 0.4643→0.0319，CVaR 降 97% | 将安全焦点从 “回答错误” 移向 **真实执行后果** |
| **[27]** | Compatibility at a Cost: Systematic Discovery and Exploitation of MCP Clause‑Compliance Vulnerabilities | 通过 **IR 生成 + LLM‑引导语义分析** 检测 MCP SDK 中**兼容性滥用**（silent prompt injection、DoS 等） | 多语言 MCP SDK（Python、Go、Java） | 构造 3 类攻击模态，成功发现多处不符合规范的实现缺陷 | 为新兴 **Model Context Protocol** 提供首次系统化安全审计方法 |
| **[33]** | Semantic Chameleon: Corpus‑Dependent Poisoning Attacks and Defenses in RAG Systems | **梯度引导的语料库中毒**，使用 **Greedy Coordinate Gradient (GCG)** 生成 **sleep‑trigger** 文档；防御采用 **Hybrid Retrieval**（BM25 + 向量） | RAG 检索库（Security Stack Exchange、FEVER） | 向量检索下共检出率 38%，混合检索降至 0%；但在特制双模攻击下仍有 20‑44% 成功率 | 证明 RAG 系统在检索层面的安全仍需兼顾稀疏/密集特征 |

#### 1.3 趋势洞察  
- **LLM 作为攻击生成器** 已进入 **“自动化恶意软件、视觉逻辑、代码注入”** 的全链路。  
- 防御不再仅凭 **后置过滤**（关键词、提示审计）而是 **在执行/推理路径层面加入形式化约束或动态回馈**（如 concolic‑LLM 路径优先、SAE 合约、AgenticCyOps 的信任边界）。  
- **多轮交互安全评估**（ADVERSA）与 **激活空间对抗**（Amnesia）显示，安全退化是 **累积效应**，需要持续监控而非一次性判定。  
- 新的 **协议层面**（MCP）和 **RAG 检索层** 成为攻击新热点，系统化的 **静态+LLM‑辅助分析** 与 **混合检索防御** 已被提出，预示未来安全审计将更多依赖 **语言模型辅助的形式化工具链**。

---  

## 2. 热点方向二：可证明安全的隐私与加密原语  

### 2.1 共同特征  
- **形式化保证**：多数工作采用 **差分隐私、RDP、零知识证明、可验证的隐私机制**，并提供 **理论安全证明**（soundness、forward/backward privacy、unforgeability）。  
- **系统实现**：将理论方案落地到 **实际系统（PIR、SSE、区块链、后量子服务）**，并给出 **实验宏观指标**（吞吐量、延迟、存储开销）。  

### 2.2 代表性工作  

| 编号 | 论文标题 | 关键技术 | 目标任务 | 实验/评估 | 结果亮点 |
|------|----------|----------|----------|-----------|----------|
| **[4]** | Optimal partition selection with Rényi differential privacy | 将 **RDP (α, ε)** 与 **δ‑approximation** 用于 **多分区选择**；提出 **L²‑约束加权选择** | 替代 **Gaussian机制** 在不需要频率发布的场景 | 在 **PolicyGaussian**、**MAD2R** 上提升精度；证明非加性噪声在保频率时必有劣势 | 为大规模聚合分析提供更紧凑的隐私预算利用 |
| **[5]** | ZipPIR: High‑throughput Single‑server PIR without Client‑side Storage | 将 **RLWE** 加密的 LWE 密文压缩成 **Paillier** 密文；离线阶段几乎无通信 | 单服务器 1 GB 数据库 | 吞吐量 **>2 GB/s**，离线几乎“沉默”，客户端存储 < 200 KB | 首个在 **Paillier** 上实现接近 RLWE 性能的 PIR |
| **[16]** | Enabling Multi‑Client Authorization in Dynamic SSE | 在 **OXT** 基础上加入 **属性‑基访问控制**（ABAC），实现 **动态更新、撤销** | 实际 100 关键词 × 150 文档数据库 | 生成 10‑100 条查询 < 2 s，检索 50 条文档 < 14 s；安全性证明前向/后向隐私、令牌不可伪造 | 打通可扩展的 **多租户安全搜索** 场景 |
| **[31]** | ACE Runtime - A ZKP‑Native Blockchain Runtime with Sub‑Second Cryptographic Finality | 用 **HMAC** 替代 per‑tx 签名；在区块层使用 **聚合 ZK‑SNARK** 生成一次性最终性证书 | 高性能区块链共识 | CPU 开销仅 **%** 级；模型分析预测 **常数级** 验证成本；提供 “软‑硬” 双层最终性 | 为 **次秒级** 区块链提供后量子友好路径 |
| **[32]** | Post‑Quantum Entropy as a Service for Embedded Systems | 将 **QRNG**（Quantis）经 **ML‑KEM‑512 / ML‑DSA‑44** 进行 **后量子 TLS 1.3** 传输；在 ESP32 上集成 **BLAKE2s** 熵池 | 嵌入式 IoT 节点 | ML‑KEM‑512 握手 313 ms（比 ECDHE‑P256 快 35%），全链路 63% 加速 | 证明后量子密钥交换在资源受限设备上 **不逊于经典** |
| **[22]** | TASER: Task‑Aware Spectral Energy Refine for Backdoor Suppression in UAV Swarms Decentralized Federated Learning | **频谱能量** 过滤保留任务相关低频，抑制后门梯度的高频集中 | UAV‑DFL 环境 | 攻击成功率 < 20%，模型精度损失 < 5% | 给出 **非异常检测** 的轻量化后门防御思路 |
| **[18]** | Benchmarking Dataset for Presence‑Only Passive Reconnaissance in Wireless Smart‑Grid Communications | 生成 **物理一致的 CSI → SNR/Delay** 时间序列，用于 **被动侦察** 的联邦学习基准 | 智慧电网（HAN/NAN/WAN） | 提供分层、时间因果特征；基线联邦检测展现 **技术依赖性** | 为 **被动攻击检测** 打造首个公开基准 |
| **[26]** | Detecting Privilege Escalation with Temporal Braid Groups | 在 **云权限图** 的时间演化 SCC 中引入 **Burau Lyapunov 指数 (LE)** 作为非阿贝尔统计量 | 云权限提升风险分类 | 证明 LE 能区分 “分散” 与 “聚焦” 两种风险态势 | 为 **权限流分析** 提供新代数工具 |
| **[21]** | Why LLMs Fail: A Failure Analysis and Partial Success Measurement for Automated Security Patch Generation | 对 **Vul4J** 中 64 个 Java 漏洞的 LLM 自动修复进行三维评估（编译、功能、PoV） | LLM 驱动的 APR | 仅 24.8% 补丁完整；语义误解是主要失效因素 | 引入 **Security Repair Score (SRS)** 为评估提供统一量化框架 |

#### 2.3 趋势洞察  
- **跨层次的可证明安全** 正在从 **单点隐私**（DP、PIR）向 **系统级安全**（SSE、区块链、后量子通信）迁移。  
- **压缩/聚合技术**（如 LWE→Paillier、HMAC+ZK）在保持安全性前提下显著提升 **吞吐/延迟**，表明 **密码学与系统工程的协同** 已成为主流趋势。  
- **新代数工具**（Burau 指数）与 **光谱分析**（TASER）开始用于 **权限提升** 与 **模型后门** 的细粒度检测，说明 **数学深度** 正在渗透传统安全检测。  

---  

## 3. 热点方向三：可信执行、熵供给与硬件安全  

### 3.1 共同特征  
- **可信硬件（TrustZone、TEE、RISC‑V）** 被用于保护 **模型权重、密钥、随机数**；  
- **熵供给** 通过 **外部服务** 或 **后量子渠道** 解决 IoT/嵌入式设备的
