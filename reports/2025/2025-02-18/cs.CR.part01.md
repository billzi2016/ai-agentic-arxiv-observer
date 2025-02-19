# 2025-02-18 · cs.CR · Part 1/1

> 论文数：29 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑02‑18 cs.CR（密码学与安全）研究动态报告  

**信息来源**：本报告基于 arXiv 当日公开的 29 篇论文标题与摘要，所有阐述均严格遵循原文信息，未进行任何假设或外延推断。  

---  

## Ⅰ 热点方向概览  

| 主题 | 关联论文 | 研究动机/背景 | 主要创新点 |
|------|----------|----------------|------------|
| **量子算法与后量子密码** | 1、3、7、19、20 | 随着量子计算能力的提升，传统公钥密码（尤其椭圆曲线）面临被突破的风险；另一方面，利用密码学原语提升计算效率也日益受到关注。 | – 证明投影坐标在 Shor‑ECDLP 中不优于仿射坐标（1）<br>– 引入 **Collusion‑Resistant Secure Key Leasing**（3）<br>– 对轻量化 **Verifiable Homomorphic Encryption**（7）提出具体伪造攻击<br>– 提出 **Trapdoored‑Matrix** 机制，实现服务器侧亚线性代数运算（19）<br>– 将同类矩阵用于 **算法加速**（20） |
| **LLM（大语言模型）安全与对抗** | 4、6、8、12、21、27、28 | LLM 正快速渗透到各类系统，安全风险从内容安全（jailbreak、后门）扩展到底层供应链、模型压缩、部署环境等多个层面。 | – 系统化梳理 529 条 LLM 供应链漏洞（4）<br>– **Dynamically Encrypted Multi‑Backdoor** 攻击实现几乎 100% 成功率且 0% 检测率（6）<br>– **Agentic 自动化 Prompt Leakage** 框架（8）<br>– **GREATER** 对抗式训练提升机器生成文本检测鲁棒性（12）<br>– 综合综述 **Embodied AI** 中的安全漏洞（21）<br>– **OCCULT** 框架评估 LLM 在进攻性网络作战中的实战能力（27）<br>– 大规模量化实验揭示模型压缩对安全对齐的负面影响（28） |
| **LLM 在安全分析中的正向应用** | 2、15、18、26 | 人工编写安全策略或恶意软件检测规则成本高、易出错；LLM 的自然语言理解与推理能力为自动化提供新思路。 | – **LMN** 将自然语言访问控制规则转化为机器可执行策略（2）<br>– 基于 **API 调用的无序特征** 检测恶意软件并公开 300 K+ 样本（15）<br>– **LAMD** 通过上下文抽取与层次推理将 LLM 用于 Android 恶意软件检测（18）<br>– **SDN 软件安全** 系统化文献综述，帮助定位 LLM 可介入的安全审计点（26） |
| **信息隐藏 / 数字水印** | 5、10、25 | 在数字媒体、模型分发以及文本传播中保持机密性或版权信息的需求日益增长。 | – 将 **AES‑256** 与音频流相结合的全新音频隐写方案（5）<br>– **Innamark** 通过 Unicode 空白字符实现文本层隐写、支持压缩/加密/纠错（10）<br>– 为 **Latent Diffusion Model** 设计安全高效的水印体系，兼顾防泄漏与防逃逸（25） |
| **差分隐私与可验证机器学习** | 13、24 | 在数据敏感的场景下，需要在保护隐私的前提下仍保持模型实用性。 | – **RAPID** 把检索增强生成（RAG）引入差分隐私扩散模型，显著降低内存 & 推理成本（13）<br>– 通过 **去卷积** 方法对 Laplace 噪声下的私有统计量进行无偏后处理（24） |
| **硬件安全与系统层面防护** | 9、22、23 | DRAM 读取扰动、哈希函数的实现细节以及 CPS 的整体安全仍是工业界的关键痛点。 | – **Chronus** 通过并行计数器与动态刷新克服 PRAC 在未来 DRAM 上的性能瓶颈（9）<br>– 调查 **Cayley 哈希** 的安全性并指出尚未被攻破的简洁实现（22）<br>– 完整梳理 **CPS 异常检测** 方法，包括机器学习、物理模型等（23） |
| **形式化验证与协议分析** | 14 | 传统手工证明易出错，需机械化支撑。 | – **StrandsRocq** 在 Coq 中机械化 strand‑space，提供最大渗透者概念实现协议可组合性证明（14） |
| **其他跨学科创新** | 11、16、17、19、20、29 | 包括代数计算、联邦推荐系统攻击、防护、利用密码学加速、区块链联邦学习等。 | – 完整求解 **Support‑Minors** 建模的 Hilbert 系列（11）<br>– **PIECK** 对联邦推荐系统的流行项嵌入攻击及对应防御（16）<br>– 系统评估合成数据训练是否真的提供隐私保护（17）<br>– **Trapdoored‑Matrix** 用于安全委托线性代数（19）<br>– 基于相同矩阵分布的 **算法时间复杂度加速**（20）<br>– **FedAnil** 结合区块链实现去中心化、抗非 IID 的联邦深度学习（29） |

> **总体趋势**：  
> 1. **LLM 生态安全** 已从“内容安全”扩展到“供应链、压缩、部署环境”的全链路防护；  
> 2. **密码学与算法设计的交叉** 越发紧密，特别是使用密码假设来实现计算加速或实现新型安全功能（如密钥租赁、可验证计算）。  
> 3. **信息隐藏技术** 正从传统音频/图像逐步渗透到文本与生成模型层面，且开始考虑防泄漏与防逃逸的双重需求。  
> 4. **隐私保护** 正在向 **差分隐私 + 检索增强**、**后处理无偏估计** 的方向演进，强调在保持实用性的同时提升安全性。  

---  

## Ⅱ 代表性工作深入解读  

### 1️⃣ 量子密码与后量子安全  

| 序号 | 论文 | 关键贡献 | 方法要点 | 实验/验证 |
|-----|------|----------|----------|-----------|
| 1 | **Choosing Coordinate Forms for Solving ECDLP Using Shor's Algorithm** | 证明在使用 Shor 算法求解椭圆曲线离散对数（ECDLP）时，**投影坐标**并不像 **仿射坐标** 那样能降低量子资源需求。 | 分析投影坐标在量子电路中需要的 **模除操作** 带来的唯一性问题，导致额外的量子门开销。 | 通过理论复杂度对比展示投影坐标的资源消耗不低于仿射坐标。 |
| 3 | **PKE and ABE with Collusion‑Resistant Secure Key Leasing** | 首次在 **公钥加密 (PKE)** 与 **属性基加密 (ABE)** 中引入 **抗共谋安全的密钥租赁 (CR‑SKL)**，并保证密钥数量对公钥/密文大小无影响。 | 基于 **LWE** 假设构造 PKE‑CR‑SKL；利用多输入 ABE 构造带 **经典证书** 的 ABE‑CR‑SKL。 | 给出完整的安全证明框架，说明在 **多钥租** 场景下仍能防止 adversary 合作攻击。 |
| 7 | **Cryptanalysis on Lightweight Verifiable Homomorphic Encryption** | 对两种轻量级可验证同态加密方案 **REP** 与 **PE**（以及 vADDG）提出 **线性时间伪造攻击**，并量化安全参数实际只有约 10 位安全。 | ① 通过同态属性恢复隐藏的密钥信息并对输出密文进行未检测的修改；② 修改评估函数 f 成 f′ 以欺骗验证器。 | 攻击成功率 100%（理论），且时间复杂度为线性；展示现有安全参数远低于宣传值。 |
| 19 | **Practical Secure Delegated Linear Algebra with Trapdoored Matrices** | 构造 **Trapdoored‑Matrix**（基于 LPN 假设），实现 **服务器子线性** 的矩阵乘法，同时保持 **数据不可见**（oblivious）安全。 | 客户端持有 trapdoor，可在服务器侧完成 **矩阵‑矩阵** 与 **矩阵‑向量** 乘法的 **安全委托**，客户端计算量远低于传统 OLE。 | 通过理论分析证明 **子线性** 开销并在实验中展示显著的性能提升。 |
| 20 | **Improving Algorithmic Efficiency using Cryptography** | 进一步推广前作的 trapdoored 矩阵，展示其在 **近线性矩阵向量乘**、**随机矩阵替代**、以及 **最坏情形到平均情形** 降维算法中的 **加速潜力**。 | ① 给出 **分布 indistinguishability** 的安全证明；② 在有限域和实数域上分别实现。 | 通过构造 **近线性乘法** 与 **近似矩阵乘** 的 reduction，理论上实现比现有最优算法更快的复杂度（在计算假设下）。 |

> **科普小结**：  
> - **Shor 算法** 能在量子计算机上快速解密椭圆曲线密钥，但实现细节（坐标系选择）会直接影响所需的量子比特和门数。  
> - **密钥租赁** 让密钥持有者可以“租出”一次性解密能力，防止长期泄露；本工作在多租赁、抗共谋场景下提供安全保障。  
> - **可验证同态加密** 本意是让云端计算既保密又能验证，但研究显示轻量实现往往在安全参数上大打折扣。  
> - **Trapdoored Matrix** 通过在矩阵中植入“陷阱”让拥有特定密钥的一方能够快速完成大规模线性代数运算，而其他方只能看见加密的、不可利用的矩阵。  

### 2️⃣ LLM 安全全链路：供应链、后门、压缩、对抗  

| 序号 | 论文 | 研究焦点 | 创新手段 | 关键发现 |
|------|------|----------|----------|----------|
| 4 | **SoK: Understanding Vulnerabilities in the Large Language Model Supply Chain** | 系统梳理 LLM 开发生命周期 13 个阶段的 **软件漏洞**（共 529 条） | 大规模漏洞统计 + 根因分析（不当资源控制、未中和等） | 约 50% 漏洞位于 **应用层**，42.7% 位于 **模型层**，56.7% 已有补丁但 8% 无效（复发） |
| 6 | **DemonAgent: Dynamically Encrypted Multi‑Backdoor Implantation Attack on LLM‑based Agent** | 针对 LLM 代理的 **后门**，突破现有安全审计 | 动态加密将后门映射为 benign 内容 + 将后门拆分为多个子片段 | 攻击成功率≈100%，检测率≈0%；提出 **AgentBackdoorEval** 数据集用于评估 |
| 8 | **Automating Prompt Leakage Attacks on Large Language Models Using Agentic Approach** | **Prompt Leakage**：攻击者试图泄露系统提示或配置 | 基于 **AG2/AutoGen** 的多代理合作框架，形成 “两代理 indistinguishability” 安全定义 | 提供自动化、可复现的 Prompt Leakage 测试方法，并开源实现 |
| 12 | **Iron Sharpens Iron: Defending Against Attacks in Machine‑Generated Text Detection with Adversarial Training** | **机器生成文本检测**（MGT）在对抗扰动下的脆弱性 | 提出 **GREATER**：对抗生成器 GREATER‑A 与防御模型 GREATER‑D 双向同步训练 | 在 10 种扰动 + 6 种对抗攻击上，ASR 下降 0.67%（相较 SOTA） |
| 21 | **Towards Robust and Secure Embodied AI: A Survey on Vulnerabilities and Attacks** | **Embodied AI**（机器人、自动驾驶）整体安全生态审视 | 将漏洞划分为 **外源** 与 **内源**，系统化分析感知、决策、任务规划层的攻击 | 为未来防御提供 **层级化** 研究路线 |
| 27 | **OCCULT: Evaluating Large Language Models for Offensive Cyber Operation Capabilities** | 评估 LLM 在 **进攻性网络作战**（OCO）中的实战潜力 | 建立 **OCCULT** 框架 + 3 类 OCO 基准（包括 TACTL 多项选择测验） | DeepSeek‑R1 在 TACTL 上答对率 >90%；Meta Llama、Mistral 系列表现显著提升 |
| 28 | **Investigating the Impact of Quantization Methods on the Safety and Reliability of Large Language Models** | **模型量化** 对安全对齐的副作用 | 创建 **OpenMiniSafety** 数据集（1,067 条安全问题）并对 66 种量化模型进行评测 | PTQ 与 QAT 均会降低安全对齐；不同方法在不同精度/模型上表现不一致，需安全感知的压缩技术 |

> **科普小结**：  
> - **LLM 供应链** 包括模型预训练、微调、部署、硬件加速等环节，每一步都可能埋入漏洞。研究发现，大部分缺陷来自 **资源管理** 与 **输入消毒**（不正确的输入/输出处理）。  
> - **后门攻击** 传统上通过注入特定触发词实现，但
