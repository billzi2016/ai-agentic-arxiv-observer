# 2025-09-01 · cs.CR · Part 1/1

> 论文数：20 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑09‑01 cs.CR（计算机安全）研究动态报告**  
（共 20 篇论文，基于标题与摘要的完整信息编撰）  

---

## Ⅰ 热点方向概览  

| 大类 | 关键议题 | 代表性技术/模型 | 主要实验/数据集 | 研究价值 |
|------|----------|----------------|----------------|----------|
| **网络流量与通信隐私防御** | 网站指纹防御、5G AKA 隐私、两方安全计算、同态加密推理、轻量化区块链、轻量密码层 | Adaptive Tamaraw、Relaxed Real‑Number Protocol、Safhire、LiFeChain、Hybrid‑Crypto层 | 实际网络抓包、5G AKA 标准流、公开真实流量数据集、Hyperledger Fabric 测试 | 在保证安全/隐私的同时显著降低带宽或计算开销，为大规模部署提供可行路径。 |
| **LLM 在安全中的新型应用** | Web Fraud 攻击、攻击链自动化、交互式蜜罐、钓鱼邮件生成、CVE 自动复现 | Web‑Fraud Attack, LLM‑empowered investigation framework, LLMHoney, E‑PhishGEN, CVE‑GENIE | 多种公开/自建基准（MAS 攻击框架、4.3 M 日志、138 条 SSH 命令、16 k 邮件、841 条 CVE） | 将大语言模型的语义理解、文本生成与安全分析深度融合，打开**“语言→攻击/防御”**的全新研究空间。 |
| **面向边缘/资源受限的异常检测** | 在线网络流异常检测、辐射监测系统 IDS、TinyML 优化 | River + One‑Class SVM、XGBoost‑TinyML、LightGBM‑TinyML | NF‑UNSW‑NB15 (及v2)、辐射数据集、真实辐射部署环境 | 通过无标注在线学习或模型压缩，实现毫秒级响应，满足 **实时** 与 **低功耗** 双重需求。 |
| **多视角/多模态威胁情报融合** | 内部威胁、多阶段攻击复现、跨视图特征对齐 | Insight‑LLM、CVE‑GENIE | 多模态用户行为日志、CVE 条目 | 通过统一语义知识库或多代理协作提升跨日志/跨系统的因果推断能力。 |
| **硬件/算法层面的安全加速** | 隐私保密存取、带宽优化 OMAP、量子安全密钥交换、轻量密码框架 | BOLT (HBM OMAP), AmphiKey (PQ/T AKEM), 多层轻量密码方案 | FPGA 原型、Raspberry Pi、AMD Ryzen 5对比 | 将最新硬件特性（HBM、FPGA、低功耗 MCU）与密码学算法深度耦合，显著降低时延与带宽泄漏。 |
| **人因与系统安全交叉** | GPS 欺骗对飞行员的认知影响 | Flight‑sim 实验平台 | 30 名学生飞行员、NASA‑TLX 负荷评估 | 首次从**操作员行为**视角评估 GPS spoofing，对航空人机接口设计提供实证依据。 |

> **总体趋势**：  
> 1. **自适应/按需安全**（如 Adaptive Tamaraw、Relaxed Real‑Number 协议）逐步取代“一刀切”方案，兼顾效率与安全。  
> 2. **大语言模型的安全化**成为热点：从自动化攻击（Web Fraud、CVE‑GENIE）到防御增强（LLMHoney、E‑PhishGEN），并在**多阶段、跨域**情报聚合中展现强大推理能力。  
> 3. **边缘计算与模型轻量化**（TinyML、在线 One‑Class SVM）正支撑关键基础设施（辐射监测、网络流）实现 **实时、低功耗** 检测。  
> 4. **硬件层面的安全加速**（HBM‑OMAP、FPGA 实现）突破了传统加密/隐私保护的性能瓶颈，为大规模云/边缘部署提供了可能。  
> 5. **政策与组织层面的准备**（量子安全企业调研）提醒业界在技术成熟前及时推进 **密码敏捷** 与 **人才培养**。  

---

## Ⅱ 代表性工作详述  

### 1. 网络流量与通信隐私防御  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 任务场景 | 实验要点 |
|------|----------|----------|----------|----------|----------|
| **[1]** | **Lightening the Load: A Cluster‑Based Framework for A Lower‑Overhead, Provable Website Fingerprinting Defense** | 提出 *Adaptive Tamaraw*——在 **Tamaraw** 基础上实现**按簇分配填充参数**，保持原有信息论安全保证的同时将开销削减至 1 %（比原版低 99 %）。 | ① 先对流量行为进行聚类，构造 *(k,l)*‑多样性匿名集；② 采用 **ECDIRE** 改进的时序分类器，动态切换全局与簇专属的正则化参数。 | 加密流量网站指纹攻击防御，适用于运营商或匿名网络入口。 | 在公开真实流量数据集上实验，隐私模式下攻击准确率 < 30 %；效率模式下总填充开销下降 99 %。 |
| **[2]** | **Efficient and High‑Accuracy Secure Two‑Party Protocols for a Class of Functions with Real‑number Inputs** | 放宽两方秘密共享中实数计算的输入约束，从原来的 $|x| < L/3$ 变为任意 $|x| < B\le L/2$（即自然整数范围），并给出 **整数除法、三角函数、指数函数** 的高效协议。 | 基于 **USENIX'25** 的整数协议扩展，构建 **Generalized Secure Function Framework**；针对 $e^{-x}$ 的协议实现 **通信成本仅 31 %** 的 SirNN/Bolt，运行时速提升至 **5.53×**（相对 SirNN）。 | 两方安全计算场景（隐私机器学习、金融模型），需要高精度实数运算。 | 在标准基准上实现 **最大 ULP误差 1.435**，显著优于 SirNN (2.64) 与 Bolt (8.681)。 |
| **[4]** | **Practical and Private Hybrid ML Inference with Fully Homomorphic Encryption** | 设计 **Safhire**：线性层在服务器端全同态加密执行，非线性激活交由客户端明文计算，**避免 bootstrapping**，实现 **精准激活**。 | ① 随机洗牌机制隐藏中间激活，防止模型逆向；② 采用 **快速密文打包** 与 **部分解密提取** 优化；③ 支持多模型、多数据集。 | 云端机器学习推理（模型保密、数据隐私双重需求）。 | 与 **Orion** 相比，推理时延降低 **1.5‑10.5 倍**，通信开销适中，准确率保持不变。 |
| **[9]** | **Privacy‑preserving authentication for military 5G networks** | 对 **5G AKA** 标准流程进行漏洞复盘，识别 **重放同步** 与 **可链接追踪** 两类隐私风险；提出 **5 条轻量化缓解措施**，其中 **UE‑生成随机数** 方案最优。 | 通过原型实现验证，新增随机数几乎不增加计算/信令开销，却能 **显著削弱链路追踪**。 | 军事/防务 5G 网络身份认证。 | 实验显示链路可链接性几乎消除，算力/时延额外负担可忽略。 |
| **[7]** | **LiFeChain: Lightweight Blockchain for Secure and Efficient Federated Lifelong Learning in IoT** | 首个面向 **Federated Lifelong Learning (FLL)** 的轻量区块链系统，提供 **模型相关性共识 (PoMC)** 与 **分段零知识仲裁 (Seg‑ZA)** 双层防护。 | PoMC 通过模型相似度决定共识权重，抑制负迁移；Seg‑ZA 在客户端执行零知识验证，保护隐私。 | 大规模 IoT 环境下的持续学习与模型更新。 | 在 Hyperledger Fabric 上实现，针对 6 种攻击显著降低延迟与存储开销（相较于现有区块链方案）。 |
| **[15]** | **Designing a Layered Framework to Secure Data via Improved Multi Stage Lightweight Cryptography in IoT Cloud Systems** | 提出 **三层混合安全框架**：① **H.E.EZ 层**（改进 Hyperledger Fabric、Enc‑Block、ECDSA‑ZSS 混合加密）；② **凭证管理层**（独立完整性验证）；③ **时间审计层**（降低流量开销）。 | 将区块链、IoT、云计算的优势聚合，提升 **加密速率、可扩展性、计算成本**。 | 跨域 IoT‑Cloud 数据交换。 | 实验表明执行时间、通信效率及系统响应均显著提升。 |

**共性分析**  
- **安全‑效率折中**：所有工作均围绕“在不牺牲安全/隐私前提下降低资源消耗”展开；通过**自适应参数、分层结构或硬件特性**实现。  
- **实验基准倾向真实部署**：如公开网络流量、5G 标准实现、IoT 真实设备（Raspberry Pi）等，强化了可迁移性。  

**差异亮点**  
- **[1]** 采用 **行为聚类 + 早期分类器** 的组合，首次在网站指纹防御中实现 **动态正则化**。  
- **[2]** 从 **整数约束** 的理论瓶颈出发，系统化 **实数函数** 的安全计算，突出 **误差控制**。  
- **[4]** 创新 **混合同态推理**，通过 **随机洗牌** 解决模型泄露，而非只加密数据。  
- **[7]** 在 **区块链** 中加入 **学习关联共识**，直接服务 FLL 场景，区别于传统仅防篡改的链。  
- **[15]** 将 **多技术融合**（区块链、混合签名、审计）形成 **层级化**，实现跨层安全增强。  

---

### 2. 大语言模型（LLM）在安全领域的创新应用  

| 编号 | 论文标题 | 主要贡献 | LLM 角色 | 场景/任务 | 关键实验 |
|------|----------|----------|----------|-----------|----------|
| **[3]** | **Web Fraud Attacks Against LLM‑Driven Multi‑Agent Systems** | 定义 **Web Fraud Attack**，提供 12 种利用 URL 结构（同形字、子目录嵌套、参数混淆等）的攻击手法，针对 **LLM‑驱动的 MAS**。 | 攻击者利用 LLM 生成或解释链接，将恶意 URL 诱入系统。 | 多代理交互系统的 URL 信任决策。 | 实验证明攻击能在多种 MAS 架构上 **低门槛** 实现，且具 **高规避性**（无需复杂输入）。 |
| **[5]** | **An Automated Attack Investigation Approach Leveraging Threat‑Knowledge‑Augmented Large Language Models** | 构建 **Kill‑Chain 对齐的威胁知识库**（阶段感知语义单元），LLM 通过迭代检索与因果推理，自动生成 **攻击链报告**。 | LLM 负责 **语义检索 → 因果推理 → 报告生成**。 | 大规模异构日志（4.3 M 事件、7.2 GB）下的 APT 攻击调查。 | 对比 SOTA **ATLAS**，TPR = 97.1 %（↑18 %），FPR = 0.2 %（↓≈99 %）。 |
| **[8]** | **LLMHoney: A Real‑Time SSH Honeypot with Large Language Model‑Driven Dynamic Response Generation** | 将 **LLM** 融入 SSH 蜜罐，实现 **实时、动态的命令输出**。采用字典文件系统处理常规命令，罕见输入交给 LLM。 | LLM 负责自然语言生成的“命令响应”。 | 交互式攻击者诱导、情报收集。 | 13 种 LLM（0.36 B–3.8 B 参数）评估；Gemini‑2.0、Qwen2.5‑1.5B、Phi3‑3.8B 在 **≈3 s** 延迟下提供最高相似度评分。 |
| **[18]** | **E‑PhishGen: Unlocking Novel Research in Phishing Email Detection** | 揭示现有钓鱼邮件数据集的 **时代偏差**（单语言、过时），并提出 **LLM‑生成的 E‑PhishGEN** 框架，生成 **多语言（3 种）**、更具挑战性的钓鱼样本 **E‑PhishLLM**（16 616 条）。 | LLM 用于 **合成钓鱼邮件**，并可生成对应标签。 | 钓鱼邮件检测模型评估、基准构建。 | 在 E‑PhishLLM 上，多种检测方法的准确率显著下降，说明现有模型在真实场景中仍欠佳；用户调研 (n=30) 验证生成邮件的真实感。 |
| **[19]** | **From CVE Entries to Verifiable Exploits: An Automated Multi‑Agent Framework for Reproducing CVEs** | 开发 **CVE‑GENIE**：LLM‑驱动的多代理流水线，自动 **收集 CVE 资源 → 重建环境 → 生成可验证 exploit**。 | LLM 负责信息抽取、代码生成、环境配置提示。 | 构建大规模 **CVE‑Exploit 对应数据集**（安全研究、模糊测试、补丁评估）。 | 在 2024‑2025 年 841 条 CVE 中，成功复现 428 条（≈51 %），平均成本 **$2.77/CVE**。 |

**共性**  
- **LLM 作为“语义引擎”**：不再仅是文本生成，而是 **信息抽取、因果推理、交互响应** 的核心模块。  
- **自动化与规模化**：从 **攻击生成**（Web Fraud、CVE‑GENIE）到 **防御评估**（LLMHoney、
