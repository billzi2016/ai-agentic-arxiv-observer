# 2024-09-02 · cs.CR · Part 1/1

> 论文数：14 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑09‑02 计算机安全（cs.CR）每日研究动态报告**  
（共 14 篇论文，全部基于标题与摘要信息撰写，未进行任何推测或捏造）

---

## 一、报告概览

本报告围绕当日发表的 14 篇安全与密码学方向论文，梳理出 **五大热点方向**，并在每个方向中挑选 **代表性工作**进行深度解读。随后逐篇列出核心贡献、技术要点、实验设置与关键结果。最后给出 **值得关注的趋势** 和 **后续研究建议**，帮助科研人员、工业从业者以及对安全感兴趣的非专业读者快速把握最新动态。

---

## 二、热点方向概括

| 序号 | 方向 | 涉及论文（标题） |
|------|------|-------------------|
| 1 | **自动化安全测试 & 模糊测试** | ProphetFuzz, No Peer, no Cry: Network Application Fuzzing via Fault Injection |
| 2 | **大模型（LLM）隐私泄露与分割学习** | Unveiling the Vulnerability of Private Fine‑Tuning in Split‑Based Frameworks, Membership Inference Attacks Against In‑Context Learning, Towards Split Learning‑based Privacy‑Preserving Record Linkage |
| 3 | **联邦学习安全与隐私聚合** | Enhancing Privacy in Federated Learning: Secure Aggregation for Real‑World Healthcare Applications |
| 4 | **后门检测、数据投毒与防御** | CLIBE: Detecting Dynamic Backdoors in Transformer‑based NLP Models, Phantom: Untargeted Poisoning Attacks on Semi‑Supervised Learning |
| 5 | **软件供应链、量子安全与系统层安全** | SBOM Generation Tools in the Python Ecosystem, SoK: Security of the Image Processing Pipeline for Camera‑based Sensing in Autonomous Vehicles, A Survey and Comparison of Post‑quantum and Quantum Blockchains, Watermarking of Quantum Circuits, Poster: Developing an O‑RAN Security Test Lab, Content, Nudges and Incentives: A Study on the Effectiveness and Perception of Embedded Phishing Training |

*上述方向并非相互独立，许多工作在交叉点上产生协同效应（如 LLM 既是安全测试的工具，又是隐私泄露的攻击目标）。*

---

## 三、代表性工作细分与核心贡献

### 1. 自动化安全测试 & 模糊测试

#### 1.1 ProphetFuzz  
- **问题**：选项组合（option combinations）的漏洞空间极大，传统突变或过滤方法把所有组合等价对待，导致大量无价值的测试。  
- **创新**：通过 **精心设计的 Prompt Engineering**，驱动大型语言模型（LLM）预测 **高风险选项组合**，随后自动化执行 **fuzzing**。  
- **实现**：构建 **ProphetFuzz** 工具链，仅使用文档（无代码）即可生成 1748 条高危组合，平均成本仅 **8.69 美元/程序**。  
- **实验**：在 52 项程序（总计 10.44 CPU‑years）上进行 72 小时 fuzz，发现 **364** 个独特漏洞，较最先进基线提升 **32.85%**。在后续持续 fuzz 中再捕获 **140** 个漏洞，其中 **93** 获得开发者确认，**21** 被授予 CVE。  
- **意义**：首次展示 LLM 通过自然语言提示即可实现 **从文档到漏洞发现的全自动闭环**，为大规模选项空间安全评估提供可复制的范式。

#### 1.2 No Peer, no Cry: Network Application Fuzzing via Fault Injection（Fuzztruction‑Net）  
- **问题**：网络应用（如 Nginx、Apache、OpenSSH）交互式、状态化的通信使传统基于报文变异的模糊测试失效，复现难、早期终止常见。  
- **创新**：转向 **故障注入** 而非报文篡改：将通信对端（服务器或客户端）强迫进入 **“异常状态”**（weird peer），使其输出与协议预期不匹配，却仍能完成加密/签名等完整流程。  
- **实现**：在 16 个目标上实现 **双向**（服务器/客户端）故障注入，保持协议层完整性，仅在低层引入微小数据损坏。  
- **实验**：相较于现有网络 fuzzers，Fuzztruction‑Net 在 **覆盖率** 与 **bug 发现数** 上均领先，累计发现 **23** 个新缺陷（包括 Nginx、Apache HTTPd、OpenSSH 客户端），其中多数为 **内存安全** 漏洞。  
- **意义**：首次提供 **面向客户端** 的网络模糊测试方法，打开了此前被忽视的攻击面。

### 2. 大模型（LLM）隐私泄露与分割学习

| 论文 | 核心技术 | 攻击/防御目标 | 实验亮点 |
|------|----------|--------------|----------|
| **Unveiling the Vulnerability of Private Fine‑Tuning in Split‑Based Frameworks for LLMs** | **Bidirectional Semi‑white‑box Reconstruction (BiSR)**；利用 **Noise‑adaptive Mixture of Experts (NaMoE)** | 对 **Split Learning（SL）** 环境中的私有微调数据进行 **双向（前向+后向）重构** | 对多种主流 LLM（不同规模、不同 SPL 配置）均实现 **最先进的重构精度**；在三种防御（噪声、梯度遮蔽、模型蒸馏）下仍能恢复私有数据。 |
| **Membership Inference Attacks Against In‑Context Learning** | 四种基于 **生成文本** 的攻击策略 + **Hybrid Attack**（融合四策略） | 针对 **In‑Context Learning（ICL）** 场景，判定某示例是否在训练上下文中出现 | 在 LLaMA、GPT‑Neo 等 4 种 LLM 上实现 **95%+ 的优势准确率**，显著高于仅依赖概率信息的传统攻击；进一步评估 **数据 / 指令 / 输出层防御** 的组合效果。 |
| **Towards Split Learning‑based Privacy‑Preserving Record Linkage** | 引入 **Reference Sets**（公开数据集）用于 **Split Learning** 中的 **记录匹配** 训练 | 目标是 **跨机构** 进行 **Privacy‑Preserving Record Linkage (PPRL)**，不泄露实体属性 | 与传统集中式 SVM 方法相比，仅凭公开参考集合也能实现 **可接受的匹配性能**，首次将 Split Learning 与 PPRL 联系起来。 |

- **共性**：三篇工作均围绕 **“LLM+分割/微调”** 场景，指出 **“前向/后向传播泄露”** 与 **“上下文记忆”** 这两大根本隐私风险；采用 **半白盒** 或 **仅文本** 的低成本信息即可实现高效重构或成员推断。  
- **差别**：BiSR 侧重 **显式重构**（恢复原始训练样本），依赖 **预训练权重** 作为先验；ICL 攻击侧重 **成员推断**（判断是否出现），只需要 **生成内容**；Record Linkage 则从 **防御视角**出发，用公开参考集合缓解隐私泄露风险。

### 3. 联邦学习安全与隐私聚合

#### Enhancing Privacy in Federated Learning: Secure Aggregation for Real‑World Healthcare Applications  
- **背景**：在医疗场景下，**联邦学习 (FL)** 需要在保证患者数据隐私的前提下共享模型参数。现有开源框架缺乏 **Secure Aggregation (SA)** 的实用实现，主要受 **计算/通信开销** 限制。  
- **实现**：在 **Fed‑BioMed** 框架中集成两种 SA 协议：**Joye‑Libert (JL)** 与 **Low Overhead Masking (LOM)**。  
- **评测**：四个真实医疗数据集（基因表达、影像、电子健康记录等），在 **CPU** 环境下计算开销 < **1%**，在 **GPU**（大模型）下 < **50%**；聚合阶段耗时 < **10 秒**。  
- **效果**：加入 SA 对模型精度影响 ≤ **2%**，同时提供 **理论隐私保证**（无单客体参数泄露）。  
- **意义**：首次在 **实际医疗 FL 框架** 中验证 SA 的 **可行性与低开销**，为敏感行业部署提供可落地的隐私保护方案。

### 4. 后门检测、数据投毒与防御

| 论文 | 攻击/检测目标 | 关键方法 | 实验结论 |
|------|--------------|----------|----------|
| **CLIBE: Detecting Dynamic Backdoors in Transformer‑based NLP Models** | 动态（latent）后门检测 | 在 **Attention 层** 注入 **Few‑Shot Perturbation**（权重微调），观察少量参考样本是否被误分类，以此推断原模型是否隐藏动态触发器 | 在三类动态后门、两大 Transformer 框架、四个真实任务上均能高效检测；成功定位 49 个 HuggingFace 模型中 **1** 个高概率后门模型；还能在 **文本生成** 场景检测毒性后门，且无需已知触发样本。 |
| **Phantom: Untargeted Poisoning Attacks on Semi‑Supervised Learning (Full Version)** | **无目标** 中毒（削弱模型性能） | 在未标记数据中注入 **少量（≤5%）** 经过 **特定图案叠加** 的图片，迫使 SSL 只关注攻击图案而忽略真实像素 | 在 6 种数据集、3 大社交平台（Facebook、Instagram、Pinterest）均显著降低模型准确率（5% 中毒导致 accuracy ↓10%），证明 **用户生成内容平台** 对 SSL 构成严重风险。 |

- **新颖点**：CLIBE 首次利用 **few‑shot weight perturbation** 检测 **动态后门**，突破了传统依赖固定触发词的局限；Phantom 则是 **首个针对 SSL 的无目标投毒**，展示了仅通过公开平台发布“被篡改”的图像即可破坏学习过程。

### 5. 软件供应链、量子安全与系统层安全

| 论文 | 关注子域 | 主要发现/贡献 |
|------|----------|----------------|
| **SBOM Generation Tools in the Python Ecosystem** | Python 软件供应链 | 对 4 种主流 SBOM 工具（CycloneDX）进行 **完整性/正确性** 对比，发现 **版本依赖、元数据缺失、远程/可选依赖** 等导致 SBOM 不完备；指出 **PyPI 缺乏统一元数据标准** 是根本瓶颈。 |
| **SoK: Security of the Image Processing Pipeline for Camera‑based Sensing in Autonomous Vehicles** | 自动驾驶摄像头感知 | 系统性梳理 **92 篇文献**，基于 **ISO 21434** 对攻击风险进行分层评级；提供 **在线工具 TARA‑CAM**（交互式威胁分析）与 **开源测试床 PICT**（可调节多层参数的仿真平台），实现 **安全与鲁棒性研究的协同**。 |
| **A Survey and Comparison of Post‑quantum and Quantum Blockchains** | 区块链量子安全 | 对 **后量子区块链**（使用抗量子经典密码）与 **量子区块链**（利用量子计算/网络重构共识）进行全景对比，讨论结构、隐私、可扩展性差异并列出 **未解挑战**（如量子共识效率、后量子签名标准化）。 |
| **Watermarking of Quantum Circuits** | 量子电路知识产权保护 | 提出两种 **轻量级水印**：① 在 ancilla 上加入旋转门 + 输出门；② 在电路中段插入随机门及其逆（Barrier 分隔）。在基准电路上实验表明 **深度降低 ≤ 27.7%**、**成功试验概率提升最高 22.69%**，且 **Proof of Authorship (PPA)** 远优于已有方法。 |
| **Poster: Developing an O‑RAN Security Test Lab** | 5G 开放无线接入网安全 | 阐述 **最小化、面向未来的 O‑RAN 5G 实验平台** 设计，可用于 **多组件（RAN‑CU、DU、RU）** 的安全评估；填补了 O‑RAN **实测安全实验** 的空白。 |
| **Content, Nudges and Incentives: A Study on the Effectiveness and Perception of Embedded Phishing Training** | 社会工程防御 | 通过大规模混合研究发现 **嵌入式钓鱼训练** 的有效性主要来源于 **提醒（nudging）** 而非内容学习；推迟培训时间与 **奖励** 对行为改变无显著增益；验证 **钓鱼是注意力问题** 而非知识缺口。 |

---

## 四、方法创新细节（精选）

| 方法 | 创新点 | 适用场景 | 实验指标 |
|------|--------|----------|----------|
| **Prompt‑driven LLM 预测（ProphetFuzz）** | 使用自然语言提示让 LLM 从文档中抽取“高危选项”，并自动生成 fuzz 输入 | 软件选项组合安全评估 | 预测 1748 组合，成本 $8.69/程序，漏洞发现提升 32.85% |
| **Fault‑Injection “weird‑peer”（Fuzztruction‑Net）**
