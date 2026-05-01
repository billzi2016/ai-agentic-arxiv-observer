# 2026-04-30 · cs.CR · Part 1/1

> 论文数：29 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑04‑30 cs.CR 研究动态报告  
**数据来源**：当天 arXiv cs.CR 类下 29 篇论文的标题与摘要（全部全文已审阅，报告严格基于摘要内容撰写，未进行任何推测或捏造）。  

---  

## Ⅰ 热点方向概览  

| 方向 | 代表性子主题 | 关键趋势 |
|------|--------------|----------|
| **移动/嵌入式安全** | Android 代理恶意软件、系统调用/IPC 跟踪、恶意软件检测 | 静态图谱分析、eBPF 系统审计、LLM + 行为特征的混合检测正在取代单一特征方法。 |
| **大语言模型（LLM）安全** | 逆向工程基准、攻击（后门、注入、注意力重定向）、防御（水印、对抗检测、状态化防御） | 出现统一基准（REBench）与 **“从攻击到防御的全链路工具链”**，包括高效红队、可验证水印、激活层检测等。 |
| **隐私‑可验证数据共享** | 基因组合成、日志完整性、软件账单（SBOM）共享、流程合规检查 | 多方安全计算 + 差分隐私、Merkle‑Tree+自适应分块、零知识集合等技术实现 **“在不泄露原始数据的前提下共享可用信息”**。 |
| **密码学与算法基础** | 布尔网络设计空间、格约简新原理、混合专家路由安全 | 通过系统化的结构约束、变分/主导原理对传统密码体系进行 **“更细粒度的搜索与评估”**。 |
| **Web 与平台追踪** | 服务器端 Google Analytics 检测、AI Chatbot 追踪、视觉钓鱼规避 | 随着浏览器对客户端追踪的压制，攻击者转向 **服务器端、时序渲染、或内容泄露**，检测手段也随之多模态化。 |
| **智能交通与物联网** | 边缘入侵检测、轻量日志防篡改 | **联邦/可信聚合** 与 **低资源占用的完整性证明** 成为关键。 |
| **合规与支付自动化** | 稳定币合规支付、Agentic 安全系统契约 | 将合规检查嵌入链上执行，实现 **“合规即执行”** 的闭环。 |

---  

## Ⅱ 代表性工作与细分解读  

### 1. 移动/嵌入式安全  

| 编号 | 贡献要点（简述） | 方法亮点 | 任务场景/实验 |
|------|----------------|----------|----------------|
| **[1] Static Attribution of Android Residential Proxy Malware Using Graph Kernels** | 构建了一个 **静态分析流水线**，把 Android 代理应用的 **控制流图 / 函数调用图** 转成图结构特征，再结合二进制能力向量，用 **Weisfeiler‑Lehman 图核** 进行家族归属。SGD 分类器在 5‑fold DEX‑grouped CV 中达到 **macro‑F1 0.985**，并能自动生成解释性 **Yara 规则**（单家族最高 88.45% 精度）。调查显示 **51.4%** 的 APP 仍在 APKPure 上发布，且 23 个开发者涉及多款代理软件。 | - 图核特征与二进制向量融合<br>- 通过 Yara 规则实现可解释归属 | 3,365 份已标注的代理 APP（4 大商业网络） |
| **[15] WOOTdroid: Whole-system Online On-device Tracing for Android** | 提出 **WOOTdroid**——在 **不改系统**、**不改应用** 的前提下，实现 **系统调用 + Binder IPC** 双层审计。核心组件 **WDSys**（eBPF‑版 eAudit）在 Android 16 上的开销仅 3.6%（Geekbench），捕获 **33%** 更多 syscalls；**WDBind** 通过内核捕获 Binder parcel 并在用户态使用反射获取签名表进行解码。案例在 Pixel 9 上成功重建 10 条安全相关的 Binder 交互。 | - eBPF‑在内核实现的无侵入审计<br>- 基于 Java 反射的协议签名库解码 | 实际 Android 设备（Pixel 9，Android 16） |
| **[29] Trident: Improving Malware Detection with LLMs and Behavioral Features** | 将 **LLM** 应用于沙箱行为报告的自动规则生成，并与传统 **决策树** 静态特征融合，形成 **多数投票** 检测框架。实验表明：行为规则的概念漂移鲁棒性显著优于仅使用静态特征；整体系统在抵御概念漂移方面表现可比 **主动学习**，且无需再训练。 | - LLM 生成行为规则 + 决策树静态特征<br>- 多模态投票机制 | PE 恶意软件数据集（含沙箱报告） |
| **[22] zkSBOM: Privacy‑Preserving SBOM Sharing with Zero‑Knowledge Sets** | 使用 **零知识集合（ZK‑Set）** 对软件组件集合进行加密提交，消费者可查询 **已知漏洞** 并获得 **包含/不包含证明**，而不泄露 SBOM 其他内容。安全分析量化了泄露风险，真实案例验证了 **查询效率与链上存证** 的可行性。 | - ZK‑Set 兼顾完整性与隐私<br>- 支持漏洞查询的“零知识证明” | 实际开源软件发布与企业内部 SBOM 共享场景 |
| **[6] Secure Cross‑Silo Synthetic Genomic Data Generation** | 在多机构 **MPC + DP** 框架下联合训练生成式模型，输出 **合成 RNA‑seq** 数据。实验证明在跨机构（如罕见病）数据协作中，合成数据在统计质量上几乎不逊于单机构训练，同时满足 **输入隐私**（MPC）与 **输出隐私**（DP）双重保证。 | - Secure MPC 保证原始数据不泄露<br>- 差分隐私控制合成数据泄漏 | 多家医院的 RNA‑seq 合作数据集 |
| **[19] Lightweight Tamper‑Evident Log Integrity Verification for IoT Edge Environments** | 设计 **Merkle‑Tree + 自适应分块** 的三阶段管线，实现 **仅 22 ms** 的单日志验证、**1 KB** 证明大小，且内存占用 < 5 MB。通过修正原实现的双计数与全树重建缺陷，实验在 100 k 条合成日志上达到 130 k 条/秒的吞吐。 | - 适配资源受限的 IoT 边缘<br>- 只用本地根哈希，无区块链共识开销 | 合成 IoT 日志（1%‑50% 篡改比例） |
| **[27] A Comparative Analysis of Machine Learning Models for Intrusion Detection in Intelligent Transport Systems** | 在边缘节点部署 **随机森林、决策树、线性 SVM** 的 **联邦混合入侵检测**，服务器侧进行 **可信聚合**（trust‑aware）。该框架兼顾 **低延迟** 与 **模型多样性**，适用于 V2X、5G+ITS 场景。 | - Edge‑FL 跨站点协同学习<br>- Trust‑aware 聚合提升鲁棒性 | 智慧交通仿真实验（含 V2X 流量） |

> **科普解读**：这些工作共同展示了当前移动与嵌入式安全的两大趋势——**（1）利用图结构或 eBPF 等系统层面信息进行深度、可解释的恶意软件归属与行为审计；（2）将大型语言模型（LLM）迁入传统的静态/动态分析流程，实现更高的鲁棒性与自动化。**  

---

### 2. 大语言模型（LLM）安全：攻击‑防御全链路  

| 编号 | 研究核心 | 攻击手法 / 防御机制 | 实验/评估关键数值 |
|------|----------|---------------------|-------------------|
| **[2] REBENCH** | 建立了 **REBench**——覆盖多架构、多优化级别的二进制逆向工程基准，统一数据、预处理、评估指标。 | 提供统一平台评估 LLM 在 **函数/变量命名恢复、类型推断** 等任务的能力。 | 数据规模：数百 GB 源码、数百万行二进制；展示现有 LLM 在复杂任务上仍表现困难。 |
| **[4] Secret Stealing Attacks on Local LLM Fine‑Tuning through Supply‑Chain Model Code Backdoors** | 发现 **模型代码后门**（而非权重）可在本地细调阶段窃取 API‑key、个人信息等高熵 secret。通过 **tensor‑rule 匹配 + value‑gradient 解耦** 实现 deterministic memorization，黑盒查询验证泄露。 | ASR > 98% **Strict ASR**，且可规避 DP‑SGD、语义审计、代码审计等防御。 |
| **[11] VOW: Verifiable and Oblivious Watermark Detection for Large Language Models** | 将 watermark 检测抽象为 **安全两方计算**，核心使用 **Verifiable Oblivious PRF (VOPRF)**，实现 **用户文本不泄露**、**提供检测结果可验证**。 | 实验证明对短文本有效，且在现代 **paraphrase 攻击** 下仍保持鲁棒。 |
| **[14] MASCing** | 对 **Mixture‑of‑Experts (MoE)** LLM 的路由机制进行 **激活掩码（steering mask）** 调节，实现 **安全情境下的行为重定向**（如 jailbreak 防御、成人内容放行），无需重新训练。 | 在 7 个开源 MoE 模型上，jailbreak 成功率提升 **52.5% → 83.9%**，成人内容生成成功率提升 **52.6% → 82.0%**。 |
| **[16] TwinGate** | 采用 **双编码器 + Asymmetric Contrastive Learning**，在无用户元数据的 **匿名流量** 中聚类“语义碎片”。每条请求一次前向即可判定，极低延迟。 | 召回率高、误报率极低（具体数值未在摘要中给出），在 3.62 M 条指令、8.6k 目标意图的基准上表现优于已有状态/无状态防御。 |
| **[17] Latent Adversarial Detection** | 发现在 **多轮对话** 中攻击路径会在 **残差流** 里留下明显的 **激活路径长度** 增大（“adversarial restlessness”），构造 5 维标量特征实现对话级检测，从 76.2% 提升到 93.8% 检出率。 | 多模型（24B‑70B）均验证；在真实 LMSYS 对话上检测率 47‑71%（若训练集覆盖对应分布则 89.4%）。 |
| **[18] FlashRT** | 首个专为 **长上下文 LLM**（如 Gemini‑3.1‑Pro、Qwen‑3.5）设计的 **高效红队框架**，在 **优化式 Prompt Injection / Knowledge Corruption** 攻击上实现 **2‑7×** 加速、**2‑4×** GPU 内存降低。 | 与 nanoGCG 对比，最高将 32K token 场景的 GPU 占用从 264 GB 降至 65.7 GB。 |
| **[26] Attention Is Where You Attack** | 提出 **Attention Redistribution Attack (ARA)**：通过 **Gumbel‑softmax** 优化在目标注意力头上注入非语义令牌，使模型注意力偏离安全关键位置，从而实现 **仅 5 条 token、500 步** 的 jailbreak。对 LLaMA‑3、Mistral‑7B 成功率分别为 **30% / 36%**（在 200 条 HarmBench 测试中），而 Gemma‑2 只 1%。 | 揭示安全并非只在 “可剔除的头”，而是 **注意力路由本身** 的属性。 |
| **[24] I can't recognize (yet): Delayed Rendering to Defeat Visual Phishing Detectors** | 通过 **延迟渲染关键页面元素**（如 logo）让视觉相似度检测在快照前抓不到真实页面，导致检测率从 100% 降至 0%。实验显示 **curtain effect**（遮帘）即可完成。用户实验表明普通用户难以辨识这种时序扰动。 | 对现有 **视觉钓鱼检测** 完全失效，提供了新的攻击面。 |
| **[25] Selfie‑Capture Dynamics as an Auxiliary Signal Against Deepfakes and Injection Attacks** | 收集 **CanSelfie** 数据集（30 人、375 条多传感器 50 Hz 记录），利用 **加速度计等运动轨迹** 进行 **伪造检测** 与 **同设备身份验证**。在伪造检测中，使用 **ROCKAD**（加速计）实现 0% FRR、43.8% FAR；整体最佳 **QUANT+3‑NN** 达到 **32% FAR / 2.37% FRR**；身份验证 EER 1.07%。 | 证明 **短时运动信号** 可提供可靠的辅助防御，不依赖视觉模型。 |
| **[23] Alignment Contracts for Agentic Security Systems** | 为 **LLM+工具** 的安全代理系统定义 **形式化合约**（Scope、Allowed/Forbidden Effects、Budget、Disclosure），使用 **有限轨迹语义** 与 **可判定的满足性检查**，并在 **Lean 4** 中实现验证器。 | 合约为 **“可观察效应的第一类约束”**，为安全代理提供形式化的可执行边界。 |
| **[20] Compliance‑Aware Agentic Payments on Stablecoin Rails** | 结合 **x402‑style 签名授权** 与 **链上策略 Guard**，实现 **支付前即合规检查**
