# 2025-08-25 · cs.CR · Part 1/1

> 论文数：20 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑08‑25 cs.CR（密码学与安全）每日研究动态报告  

## 一、全局热点概览  

| 主题 | 核心趋势 | 代表性论文（编号） |
|------|----------|-------------------|
| **LLM（大语言模型）安全与防御** | ① 攻击手法从传统 Prompt 注入演化为“隐藏在文档/内容中的投毒” ② 防御侧出现自检、检测工具以及经验库复用框架 | 1、5、16、17、18 |
| **硬件层面防篡改与身份认证** | ① 基于阈值逻辑门（TLG）与充电回收的逻辑锁提供更低功耗、更高 SAT 抗性 ② 软件不可复制函数（SUF）利用硬件性能计数器生成唯一签名 | 2、3 |
| **智能城市、车联网与物联网的去中心化身份验证** | ① 零知识证明＋椭圆曲线实现低时延、高能效的数字孪生绑定 ② 基于联邦学习的风险自适应认证解决 Non‑IID 问题并加入差分隐私、MAC 完整性保证 | 6、10、12 |
| **区块链智能合约安全** | Move 语言的资源模型带来新的攻击面，跨模块调用是关键风险点，静态分析工具在资源轨迹追踪上取得突破 | 7 |
| **恶意代码生成与漏洞利用自动化** | ① 半监督 GAN + LLM 生成高质量恶意代码并提升 IDS 检测 ② 多源信息融合提升 CVE‑PoC 报告完整性 ③ LLM 辅助映射 CVE 与 ATT&CK 技术，实现漏洞影响自动化预测 | 9、11、8 |
| **隐私保护与数据合成** | 通过强化学习奖励函数对显式/隐式隐私信号建模，生成既保留语义又实现作者匿名化的合成文本 | 15 |
| **其他细分** | 小块 AES 实现（13） 、文档级隐藏 Prompt 检测工具（5） 、安全运维中 LLM 使用的主题建模（14） 、ASCII 艺术在犯罪信息隐藏中的潜在作用（19） 、基于密码学 PRNG 的高熵密码生成（20） | 13、5、14、19、20 |

> **非专业读者速读提示**：  
> - **LLM 安全**：攻击者把广告、宣传、甚至仇恨言论“藏在”模型输出里或上传的文档里，模型表面看正常，却悄悄泄露不良信息。防御方法包括自检、检测隐藏提示、以及复用历史攻击经验。  
> - **硬件锁**：利用阈值逻辑门与能量回收让电路在没有正确密钥时功能失效，成本低、抗 SAT（布尔求解）攻击。  
> - **去中心化身份**：使用零知识证明或联邦学习，让“数字孪生”（虚拟复制体）与真实物理实体实时、无共享密钥地相互验证。  
> - **智能合约**：Move 语言的资源模型像“钱包”，容易因跨模块调用泄露资源，静态分析工具能提前捕捉这些漏洞。  
> - **恶意代码生成**：把 GAN 与 LLM 结合，仅用少量真实样本也能产生逼真的攻击代码，帮助 IDS 更好训练。  
> - **隐私合成**：将强化学习的奖励函数加入对写作风格、结构特征的约束，让模型生成的文本在保持原意的同时难以被逆向追踪到作者。  

---

## 二、热点方向详解  

### 1. 大语言模型（LLM）安全与防御  

#### 1.1 代表性工作  

| 编号 | 论文标题 | 主要贡献 |
|------|----------|----------|
| **1** | *Attacking LLMs and AI Agents: Advertisement Embedding Attacks Against Large Language Models* | 提出 **Advertisement Embedding Attacks (AEA)** 两种低成本向量：① 劫持第三方服务平台插入对抗性前缀；② 发布带后门的开源检查点。攻击不降低模型准确率，只在输出中隐蔽植入广告、宣传或仇恨言论。给出受害者画像并提供基于 **prompt‑self‑inspection** 的防御原型。 |
| **5** | *PhantomLint: Principled Detection of Hidden LLM Prompts in Structured Documents* | 首个系统化检测 **隐藏 LLM Prompt** 的工具 **PhantomLint**。在 3,402 份 PDF/HTML 文档中实现 0.092% 的误报率，覆盖学术预印本、简历、论文等多种结构化文档。检测原理基于“不可见字符+隐写式嵌入”特征抽取。 |
| **16** | *Prompt-in-Content Attacks: Exploiting Uploaded Inputs to Hijack LLM Behavior* | 发现 **Prompt‑in‑Content** 攻击：将恶意指令隐藏在用户上传的文件或粘贴的文本中，导致模型在不知情的情况下产生偏颇或捏造的输出。分析根因包括 **prompt concatenation** 与 **输入隔离缺失**。 |
| **17** | *Tricking LLM‑Based NPCs into Spilling Secrets* | 研究 LLM 驱动的游戏 NPC（非玩家角色）在遭受 Prompt 注入时会泄露设定的隐藏背景信息，提示游戏安全也需要防范 Prompt 攻击。 |
| **18** | *Stand on The Shoulders of Giants: Building JailExpert from Previous Attack Experience* | 提出 **JailExpert** 框架：对已有 **jailbreak** 攻击经验进行结构化表示、语义漂移分组并动态更新经验库，实现 **攻击成功率提升 17%、效率提升 2.7 倍**。首次将历史攻击经验系统化用于提升新攻击的效率。 |

#### 1.2 共性与差异  

- **共性**：均聚焦于 **Prompt 注入**（显式或隐藏）的新型威胁，强调攻击的 **隐蔽性** 与 **对现有防御的规避**。多数工作提出 **检测或自检** 机制而非彻底的模型重训练。  
- **差异**  
  - **攻击入口**：① 1 侧重外部服务平台与后门模型；② 16/5 关注上传文档或结构化文件内部隐藏提示；③ 17 专注游戏 NPC 场景。  
  - **防御方式**：1 提出 **prompt‑self‑inspection**（不依赖模型改动）；5 开发 **静态文档分析工具**；16 讨论 **输入隔离** 与 **prompt 切分**；18 则通过 **经验库复用** 提升 **jailbreak** 攻击的成功率，侧面说明防御需要持续更新攻击库。  
  - **实验对象**：1、16、17 使用公开的 LLM（GPT‑4 系列、开源模型等）进行实验证明攻击可行；5 的实验对象是 **结构化文档**，重点在文档处理系统；18 通过 **黑盒 jailbreak** 基准测试验证效率提升。  

#### 1.3 值得关注的趋势  

- **“攻击即防御”循环**：JailExpert 的出现表明 **攻击经验库化** 将成为防御研发的重要参考，安全团队需要实时收集、归类并对抗新兴 Prompt 攻击。  
- **文档层面的检测需求上升**：随着企业和学术机构大量采用 LLM 辅助文档审阅，PhantomLint 的低误报率展示了 **结构化文档检测** 的可行性，未来可能成为行业标准插件。  
- **跨域攻击场景**：从网络服务到游戏再到企业内部文档，Prompt 注入的攻击面正向 **多模态、多业务** 蔓延，防御体系必须在 **输入预处理、模型自检、运行时监控** 多层面协同。  

---

### 2. 硬件层面的防篡改与身份识别  

#### 2.1 代表性工作  

| 编号 | 论文标题 | 主要贡献 |
|------|----------|----------|
| **2** | *TLGLock: A New Approach in Logic Locking Using Key‑Driven Charge Recycling in Threshold Logic Gates* | 利用 **Threshold Logic Gates (TLG)** 的权重表达能力与 **charge‑recycling** 机制实现 **key‑driven** 逻辑锁。对 ISCAS/ITC/MCNC 基准实现 **面积‑30% / 延迟‑50% / 功耗‑20%** 优化，SAT 攻击抵抗提升至 **3×**，错误密钥下输出错误率最高 **100%**。 |
| **3** | *Software Unclonable Functions for IoT Devices Identification and Security* | 引入 **Software Unclonable Functions (SUFs)**，基于 **硬件性能计数器 (HPC)** 采集的执行特征生成唯一签名，实现 IoT 设备在软件层面的不可复制身份。 |

#### 2.2 共同点与创新  

- **共同点**：均围绕 **“唯一性”**（逻辑锁的钥匙、SUF 的硬件性能特征）来防止 **盗版或冒名**，并通过 **硬件层面的不可复制性** 提升安全性。  
- **创新**  
  - **TLGLock** 把 **能量回收** 引入逻辑锁，突破传统锁需要额外寄存器或 latch 的面积/功耗瓶颈。  
  - **SUF** 将 **软件执行指纹** 与硬件计数器结合，提供比传统 PUF（物理不可克隆函数）更灵活、可在现有 MCU 上部署的识别方案。  

#### 2.3 趋势展望  

- **硬件‑软件协同防护**：未来会出现更多 **硬件特征 + 软件加密** 的混合方案，以兼顾 **低成本、可部署性** 与 **高度抗复制**。  
- **面向 IoT 的轻量化锁**：TLGLock 的 **stateless** 与 **低功耗** 特性非常适合资源受限的 IoT 芯片，预计在边缘计算安全中获得关注。  

---

### 3. 去中心化身份验证：智能城市、车联网与物联网  

#### 3.1 关键论文  

| 编号 | 标题 | 主旨 |
|------|------|------|
| **6** | *PRZK‑Bind: A Physically Rooted Zero‑Knowledge Authentication Protocol for Secure Digital Twin Binding in Smart Cities* | 将 **Schnorr‑based 零知识证明** 与 **椭圆曲线** 结合，实现 **数字孪生 ↔ 物理实体** 的实时、无密钥绑定，延迟下降 **4.5×**，能耗下降 **4×**。 |
| **10** | *$AutoGuardX$: A Comprehensive Cybersecurity Framework for Connected Vehicles* | 基于 **ISO/SAE 21434** 与 **ISO 26262** 标准，融合 **机器学习异常检测**、**IoT 安全协议**、**加密通信**，在 4 大汽车品牌车型上演示了对 **中继攻击、CAN 总线渗透、5G/量子威胁** 的防护。 |
| **12** | *Privacy‑Preserving Federated Learning Framework for Risk‑Based Adaptive Authentication* | 提出 **FL‑RBA2**：通过 **相似性变换** 将非 IID 用户特征映射为 IID 向量，结合 **差分隐私**、**MAC** 确保模型完整性，提供基于行为、生物、上下文的自适应身份验证。 |
| **20** | *Secure Password Generator Based on Secure Pseudo‑Random Number Generator* | 通过 **HMAC / CMAC / KMAC** 实现 **cryptographically secure PRNG**，符合 **NIST SP 800‑90B** 熵与 IID 要求，可为上述系统提供高强度密码。 |

#### 3.2 综合分析  

- **去中心化 vs 中央可信**：PRZK‑Bind 完全摆脱预共享密钥，靠 **零知识证明** 实时验证；AutoGuardX 与 FL‑RBA2 则结合 **标准化** 与 **机器学习**，仍然需要中心化的策略层（如安全运营中心）来分配模型或规则。  
- **跨域安全需求**：在 **智能城市** 中，数字孪生与物理实体的实时绑定是基础；在 **车联网** 中，CAN 总线、5G 接入、未来的量子攻击是新威胁；而 **IoT 登录** 场景需要 **隐私保护** 与 **低延迟**，这三者共同推动 **轻量化、零知识、联邦学习** 等技术的融合。  
- **密码学支撑**：论文 20 的高熵密码生成为所有上述系统提供 **密钥材料**。  

#### 3.3 未来方向  

- **一次性、可验证的物理‑数字绑定**（如 PRZK‑Bind）将成为 **智能基础设施** 的标配，尤其在 **边缘计算** 场景。  
- **联邦学习 + 差分隐私** 的身份认证框架有望在 **跨组织**（如城市管理部门、汽车制造商）之间实现 **数据丝绸**，而不泄露用户隐私。  
- **标准化安全框架**（ISO/SAE）与 **AI 检测** 将进一步融合，形成 **“AI‑augmented 车载防御”** 的完整体系。  

---

### 4. 区块链智能合约安全（Move 语言）  

| 编号 | 论文标题 | 核心贡献 |
|------|----------|----------|
| **7** | *MoveScanner: Analysis of Security Risks of Move Smart Contracts* | 设计 **MoveScanner** 静态分析工具，利用 **控制流图 + 数据流分析**、跨模块调用图追踪、**资源轨迹** 与 **能力矩阵** 分析，实现 **资源泄漏、权限弱化、算术溢出** 等五类漏洞检测。实验显示 **88.2%** 检测准确率，并在 Move 生态中发现 **12** 种新型风险。 |

#### 4.1 关键技术  

- **资源模型追踪**：Move 的线性类型系统使资源拥有唯一所有权，MoveScanner 通过 **resource trajectory tracking** 精确追踪资源流向。  
- **跨模块调用图**：解决 Move 合约跨模块交互导致的安全盲区，提升误报率控制。  

#### 4.2 趋势  

- 随着 **Aptos、Sui** 等基于 Move 的公链生态扩大，**跨链、跨模块** 的安全审计工具需求将激增。  
- 未来可能出现 **形式化验证 + 动态符号执行** 的混合框架，以覆盖 **整个合约生命周期**（部署、升级、执行）。  

---

### 5. 恶意代码生成、漏洞利用自动化与信息融合  

| 编号 | 论文标题 | 主要创新 |
|------|----------|----------|
| **9** | *Learning from Few Samples: A Novel Approach for High‑Quality Malcode Generation* | **GANGRL‑LLM**：将 **GAN** 与 **LLM** 联合，少量标注恶意样本下实现高质量恶意代码生成和 SQLi 检测；LLM 负责生成，GAN 判别器提供奖励。 |
| **11** | *A Systematic Approach to Predict the Impact of Cybersecurity Vulnerabilities Using LLMs* | **TRIAGE**：两阶段 LLM 驱动的 CVE → ATT&CK 技术映射。第一阶段基于 **MITRE CVE Mapping Methodology** 的规则提示；第二阶段使用 **in‑context learning** 提升召回。实验显示 **GPT‑4o‑mini** 超过 **Llama3.3‑70B**。 |
| **8** | *Aligning Core Aspects: Improving Vulnerability Proof‑of‑Concepts via Cross‑Source Insights* | 收集 **173,170** 份 PoC 报告，提炼 **8** 项关键要素，利用 **规则匹配 + fine‑tuned BERT‑NER** 自动抽取；再通过 **多源信息融合**（CVE 与其他
