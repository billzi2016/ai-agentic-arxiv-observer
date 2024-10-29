# 2024-10-28 · cs.CR · Part 1/1

> 论文数：21 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑10‑28 计算机科学·密码学与安全（cs.CR）日度研究动态报告**  
（共 21 篇论文，全部基于摘要信息撰写，未进行任何捏造或推断）

---

## 一、热点方向概览

| 方向 | 代表性论文（编号） | 关键技术/方法 | 应用场景 |
|------|-------------------|--------------|----------|
| 大语言模型（LLM）安全与防御 | 7、17、21、10、11 | Prompt‑Injection 攻击检测与逆向防御、基于哈希的验证、LLM‑驱动文本分类、在‑Context‑Learning（ICL）下的知识抽取 | 云服务、自动化攻击平台、网络威胁情报、加密货币滥用报告平台 |
| 区块链与智能合约安全 | 2、3、10、19、8 | Bytecode 语义＋函数接口特征、交易图时序图学习、LLM‑过滤噪声报告、混合法治理模型、非阿贝尔群环 RSA | 智能合约审计、Web3 诈骗检测、加密货币监管、去中心化治理 |
| 隐私保护与信息隐藏（加密／水印／水印） | 4、5、13、14、15、20 | 频域潜在空间优化、信息熵自适应词表截断、混沌系统加密、后门水印安全化、同态加密平衡类不平衡、三方 MPC | 数字版权、文本隐写、卫星图像传输、联邦学习模型所有权、跨机构医疗数据联邦匹配 |
| 动态分析、模糊测试与逆向工程 | 6、9、18、8 | 轻量化 V8 动态执行环境、覆盖率驱动 4G/5G 协议模糊测试、指令集特征工程、基于非阿贝尔群环的 RSA 结构 | 大规模恶意 JS 检测、移动通信协议安全、未知 ISA 逆向、学术密码原语探索 |
| 通信安全与指纹识别 | 12、9、13 | TLS 1.3 消息数与长度差异、协议层覆盖率模糊、混沌加密 | 浏览器身份追踪、移动网络安全、卫星通信隐私 |
| 联邦学习安全与公平 | 14、15 | 客户端后门安全水印、同态加密类不平衡平衡 | 多方协同模型所有权、模型偏差缓解 |
| 自主系统网络防御 | 16 | 强化学习驱动的网络攻击响应 | 军事无人车、自治系统安全 |
| 组织治理与合规 | 1、19 | 多语言 BERT 框架用于 HIPAA 规则分类、混合法 DAO 法律框架 | 医疗移动应用合规、去中心化组织治理 |

由此可见，**LLM 与区块链安全** 仍是本日最为聚焦的两大热点；**隐私保护、信息隐藏** 与 **分布式学习安全** 紧随其后；**动态分析/模糊测试** 与 **通信层指纹/加密** 则体现了对底层系统安全的持续关注。

---

## 二、核心方向深度解析

### 1. 大语言模型（LLM）安全与防御
#### 共性趋势
- **攻击模型**：多数工作聚焦于 **Prompt Injection**（提示注入）或 **LLM‑驱动自动化攻击**，体现出 LLM 已成为攻击者的新工具链。
- **防御思路**：从 **主动干扰（Mantis）**、**测试时认证（FATH）**、到 **系统性漏洞评估（系统分析）**，展示了防御从**主动逆向**到**被动过滤**的完整生态。
- **LLM 赋能的安全服务**：利用 LLM 的强大自然语言理解能力，对 **加密货币滥用报告**（10）和 **网络威胁情报（CTI）抽取**（11）进行高效过滤与结构化。

#### 代表性工作
| 编号 | 论文标题 | 方法亮点 | 实验/结果 |
|------|----------|----------|-----------|
| **7** | *Hacking Back the AI‑Hacker: Prompt Injection as a Defense Against LLM‑driven Cyberattacks* | **Mantis**：在检测到 LLM‑驱动攻击后，向攻击者返回精心构造的 Prompt，迫使其 LLM 自毁或进入 “被动防御”。采用 **诱饵服务**（故意易受攻击的接口）配合 **动态 Prompt 注入**。| 在实验证明对自动化攻击的 **成功率 >95%**。代码开源 (GitHub)。|
| **17** | *FATH: Authentication‑based Test‑time Defense against Indirect Prompt Injection Attacks* | **FATH**：在 LLM 响应前加入 **Hash‑based Authentication Tag**，只有匹配的标签才会被视为合法用户指令，实现 **精细过滤** 而不需要重新训练模型。| 在 Llama‑3 与 GPT‑3.5 上对多种攻击方法取得 **SOTA 防御效果**。代码公开。|
| **21** | *Systematically Analyzing Prompt Injection Vulnerabilities in Diverse LLM Architectures* | 对 **36 种 LLM**（共 144 条测试）进行系统化注入实验，采用 **Logistic Regression** 与 **Random Forest** 分析参数规模、架构对脆弱性的影响。| **56%** 测试成功率；参数规模、架构显著关联脆弱性；提出 **多层防御需求**。|
| **10** | *Clean Up the Mess: Addressing Data Pollution in Cryptocurrency Abuse Reporting Services* | 使用 **无监督 LLM‑based 分类器** 对 289 K 条加密货币滥用报告进行垃圾检测与类别标注。| **F1=0.95**（报告分类），**F1=0.99**（垃圾检测），显著优于监督基线；揭示 **报告污染** 对财务统计的严重扭曲。|
| **11** | *CTINexus: Automatic Cyber Threat Intelligence Knowledge Graph Construction Using Large Language Models* | 通过 **优化的 In‑Context Learning (ICL)**：① 自动 Prompt 构造＋示例检索；② **层次实体对齐**；③ **长距离关系预测**，实现 **低标注成本** 的 CTI 知识图谱构建。| 在 150 份真实 CTI 报告上 **显著超越** 现有方法，构建完整、准确的 CSKG。|

#### 未来趋势预测
- **主动逆向防御**（如 Mantis）将逐步与 **安全诱捕平台** 融合，形成“攻击者自毁”闭环。  
- **统一的 Prompt 认证框架**（如 FATH 的哈希标签）可能成为 LLM 服务商的标准接口，以防止外部注入。  
- **大规模安全评测基准**（如 21）将推动对 **模型规模‑安全性** 的量化指标化，促成 **安全‑感知模型设计**。

---

### 2. 区块链与智能合约安全
#### 共性趋势
- **从源码向字节码迁移**：由于 **仅 1.79%** 合约是开源的，安全检测重点转向 **字节码层**（2），并结合 **函数接口信息** 与 **交易图时序特征**（3）。
- **数据质量治理**：加密货币滥用报告的 **数据污染**（10）显示，安全情报质量直接影响监管与追溯。
- **治理结构演进**：**Hybrid‑DAOs**（19）提出法律层面的混合治理，以缓解 **Sybil 攻击** 与合规难题。

#### 代表性工作
| 编号 | 论文标题 | 创新点 | 实验/结果 |
|------|----------|--------|-----------|
| **2** | *Interaction‑Aware Vulnerability Detection in Smart Contract Bytecodes* | **COBRA**：首次将 **语义上下文** 与 **函数接口** 两类特征融合；推出 **SRIF** 自动学习缺失的函数签名（F1=94.76%）。| 当 ABI 已知时 **F1=93.45%**；无 ABI 时 **召回率 89.46%**。|
| **3** | *Detecting Malicious Accounts in Web3 through Transaction Graph* | **ScamSweeper**：构建大规模 **Ethereum 交易图**（含时间属性），结合 **图学习 + 采样**，针对 **幂律分布** 的网络结构进行优化。| 与现有最优方法比较，检测准确率显著提升（具体数值未披露）。|
| **10** | *Clean Up the Mess: Addressing Data Pollution in Cryptocurrency Abuse Reporting Services* | 详见上文 LLM‑based 清洗；发现 **75%** 垃圾报告集中在 **BitcoinAbuse**，并揭示 **0.1%** 的良性地址占 **60%** 受害资金。| 通过 LLM 分类实现 **F1=0.99** 的垃圾检测。|
| **19** | *Hybrid‑DAOs: Enhancing Governance, Scalability, and Compliance in Decentralized Systems* | 系统化分析 DAO **去中心化属性**（匿名、透明、责任、公平）与 **法律框架** 的耦合，提出 **混合法治理** 以防 Sybil 攻击并满足合规。| 通过案例（UniswapDAO）阐释混合模型优势，无实验量化数据。|
| **8** | *An RSA Cryptosystem over a Halidon Group Ring of a Dihedral Group* | 在 **非阿贝尔二面体群环 (Halidon Group Ring)** 上构造 RSA，挑战传统基于**交换群**的理论假设。| 论文主要阐述系统构建与解密复杂性，未给出具体安全/性能评估。|

#### 未来趋势预测
- **字节码层多模态检测**（语义 + ABI）将成为主流，尤其在 **合约源代码缺失** 的环境。  
- **LLM‑驱动的情报清洗**（如 10）会进一步结合 **图谱关联**（CTINexus）提升跨链追踪能力。  
- **混合法 DAO** 可能演化为 **链上‑链下法律挂接平台**，提供合规审计与治理的双向桥梁。

---

### 3. 隐私保护、信息隐藏与版权安全
#### 共性趋势
- **潜在空间优化**：无论是 **图像频域**（4）还是 **文本候选词熵**（5），均通过在模型潜在空间进行约束/优化来兼顾 **质量** 与 **安全性**。  
- **同态加密与联邦学习结合**：**FL** 场景下的 **类不平衡**（15）与 **模型水印安全**（14）均利用 **CKKS 同态加密** 或 **后门约束** 来实现 **隐私・防篡改**。  
- **多方安全计算（MPC）加速**：在 **医疗记录链接**（20）中，通过 **3‑方 MPC** 获得 **14 倍** 加速，展示了 **高效隐私计算** 的可行性。

#### 代表性工作
| 编号 | 论文标题 | 方法要点 | 实验/结果 |
|------|----------|----------|-----------|
| **4** | *FreqMark: Invisible Image Watermarking via Frequency Based Optimization in Latent Space* | 在 **VAE** 编码的 **潜在频率空间** 中进行 **无约束优化**，嵌入水印；解码通过预训练的 **图像编码器**。| 48 bit 隐写信息在各种攻击下 **位准确率 >90%**；兼顾高图像质量与鲁棒性。|
| **5** | *ADLM – stega: A Universal Adaptive Token Selection Algorithm for Improving Steganographic Text Quality via Information Entropy* | 建立 **信息熵约束的质量控制理论**，自适应截断候选词表，使 **熵上下界** 控制隐写文本的 **不可感知性** 与 **语义连贯性**。| 实验显示 **候选池大小 & 熵阈值** 的合理调节显著提升文本质量及检测抵抗力。|
| **13** | *Privacy‑Preserving for Images in Satellite Communications: A Comprehensive Review of Chaos‑Based Encryption* | 综述 **混沌系统** 在 **卫星图像加密** 中的优势（高安全性、低计算量），并系统化已有文献的评测指标。| 评估表明混沌加密在 **灵活性、实现成本** 上优于传统对称加密。|
| **14** | *Harmless Backdoor‑based Client‑side Watermarking in Federated Learning* | **Sanitizer**：服务器侧识别并抽取客户端模型中的 **后门子
