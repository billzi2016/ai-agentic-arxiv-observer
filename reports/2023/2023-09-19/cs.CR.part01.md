# 2023-09-19 · cs.CR · Part 1/1

> 论文数：14 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑09‑19  cs.CR（密码学与安全）研究动态报告**  
（共 14 篇论文，全部基于摘要原文撰写，未加入任何推断或臆造信息）

---

## 一、整体热点概览  

| 主题 | 涉及论文 | 研究重点 |
|------|----------|----------|
| **LLM 平台安全与 AI 滥用** | [1]、[7] | 对 ChatGPT 插件生态的攻击模型、利用 ChatGPT 自动生成钓鱼套件的风险评估 |
| **隐私保护的通信/学习** | [2]、[9]、[12]、[14] | 信息瓶颈驱动的 JPEG‑JSCC 隐私加密、同态加密 + Split Learning、分布式图链接预测、元宇宙隐私技术综述 |
| **密码学基础与同位素问题** | [6]、[11] | 超奇异椭圆曲线 Endomorphism Ring 与 One Endomorphism 等价性、DeFi 合约组合安全（MEV 非干扰） |
| **认证与凭证安全** | [3]、[4] | Honeyword 在跨站密码泄露场景的局限、投票系统信任假设体系化比较 |
| **嵌入式/物联网安全** | [5]、[8] | 低端设备的运行时控制流完整性（CFI）实现、NeRF 隐写（backdoor）方案 |
| **联邦学习防中毒** | [10] | 利用注意力引导自蒸馏的自净化联邦学习框架 |
| **恶意软件动态分析** | [13] | 基于 Transformer 的多模态行为日志融合检测框架 |

> **总体趋势**：安全研究正从传统的密码学、协议分析向 **“AI 与系统交叉”**、**“端到端隐私保护”**、**“低成本硬件安全”** 方向快速延伸；与此同时，**攻击者利用生成式模型的能力**（如 ChatGPT）已被正式列入 threat model，导致防御技术必须考虑 **自然语言交互的模糊性** 与 **自动化攻击流水线**。

---

## 二、热点方向细分与代表性工作

### 1. LLM 平台安全与 AI 滥用  

| 论文 | 核心贡献 | 方法论亮点 | 实验/验证 | 对非专业读者的简要解释 |
|------|----------|------------|----------|----------------------|
| **[1] LLM Platform Security: Applying a Systematic Evaluation Framework to OpenAI's ChatGPT Plugins** | 建立 **攻击分类框架（attack taxonomy）**，系统化评估 ChatGPT 插件生态的安全、隐私与安全风险。 | - 将平台、插件、用户三方角色抽象为攻击者/受害者；<br>- 通过迭代式威胁探索定义 7 大攻击路径（如插件窃取用户信息、插件间信息泄漏等）。 | 在 OpenAI 官方 plugin 市场中挑选真实插件，演示了 **信息泄露、权限提升、命令注入** 等具体案例。 | 想象一个手机应用商店，任何人都可以上架 App，平台必须提前审查哪些“攻击手段”可能被利用。作者提供的框架像是一本检查手册，帮助平台在设计时预防这些手段。 |
| **[7] Exploring the Dark Side of AI: Advanced Phishing Attack Design and Deployment Using ChatGPT** | 首次展示 **ChatGPT 能自动生成完整钓鱼套件**（从克隆网站到自动部署、域名注册、反向代理）。 | - 用提示工程让 ChatGPT 输出 **网页克隆代码、凭据窃取脚本、代码混淆**；<br>- 自动化在云主机上部署并完成域名注册。 | 对生成的钓鱼页面进行视觉相似度与功能性测试，快速完成 **“几分钟内完整上线”** 的演示。 | 想象让 ChatGPT 当“黑客的助理”，只需要给出目标网站，它就能写出完整的钓鱼网站并部署。此演示提醒我们 AI 生成内容的 **双刃剑属性**：同样的技术可以帮助正义方更快检测和防御钓鱼攻击。 |

**共性**：两篇论文都把 **自然语言交互** 视为攻击面，强调 **平台设计必须在语言层面进行安全审计**。不同点在于 [1] 侧重 **系统化评估框架**（面向平台设计者），而 [7] 则展示 **攻击者利用生成式模型的具体手段**（面向防御方的警示）。

---

### 2. 隐私保护的通信与分布式学习  

| 论文 | 主要技术 | 保护对象 | 关键实验结果 |
|------|----------|----------|--------------|
| **[2] Disentangled Information Bottleneck guided Privacy‑Protective JSCC for Image Transmission** | - **Disentangled Information Bottleneck (DIB)** 目标；<br>- **密码学密码（password‑based）隐私保护 (PP) 算法** 结合 **信息论压缩**；<br>- 可微分 DIB 估计（变分近似 + density‑ratio trick） | 图像的 **私有信息**（如人脸、车牌） vs 公共信息 | - 相比传统分离编码，**eavesdropping 准确率下降 15%**；<br>- 推理时间缩短 **10%**；<br>- 合法接收端仍能恢复高质量图像。 |
| **[9] Love or Hate? Share or Split? Privacy‑Preserving Training Using Split Learning and Homomorphic Encryption** | - **U‑shaped Split Learning** + **同态加密 (HE)** 对激活图进行加密后传输；<br>- 参数搜索确定 **CKKS/TFHE** 的加密位宽与批次大小，使误差最小。 | 客户端 **原始特征**（激活图）不被服务器窥视 | - 在公开数据集上，对比明文训练，**精度下降仅 2.65%**；<br>- 证明 **HE+SL** 能在可接受的计算开销下实现几乎等同的模型性能。 |
| **[12] Crypto'Graph: Leveraging Privacy‑Preserving Distributed Link Prediction for Robust Graph Learning** | - 基于 **同态加密 + 安全多方计算 (MPC)** 实现 **分布式图链接预测**；<br>- 只公开 **节点数**，不泄露 **边集合**；<br>- 支持 **多种相似度指标**（Jaccard、Adamic‑Adar 等）无额外代价。 | 各参与方的 **图结构隐私**（哪些节点相连） | - 在真实图神经网络节点分类任务上，**预测准确率与非隐私基准相差 <1%**；<br>- 成功识别并剔除 **poisoned edges**，提升模型鲁棒性。 |
| **[14] Privacy Preservation in Artificial Intelligence and Extended Reality (AI‑XR) Metaverses: A Survey** | - 综合 **差分隐私、同态加密、联邦学习** 在 **VR/XR** 场景中的应用；<br>- 分析 **用户行为、位置信息、交互数据** 的隐私泄漏路径。 | 元宇宙中 **细粒度用户数据**（姿态、眼动、语音、资产） | - 综述 50+ 关键技术与实现案例；<br>- 归纳三大挑战：**实时性 vs 隐私、跨平台安全治理、社会技术伦理**。 |

**共性**：四篇工作均将 **信息加密** 与 **机器学习/通信系统** 深度耦合，体现了 **“隐私保护即服务（Privacy‑as‑a‑Service）”** 的趋势。  
- **[2]** 通过信息瓶颈在 **信源层面** 区分公开/私密信息；  
- **[9]** 将 **计算层的同态加密** 延伸到 **协同学习**；  
- **[12]** 把 **图结构预测** 放入 **加密多方计算** 框架；  
- **[14]** 则从宏观视角概括了 AI‑XR 场景的全链路隐私需求。

---

### 3. 认证、凭证与投票系统安全  

| 论文 | 研究焦点 | 关键发现 | 对应的防御建议 |
|------|----------|----------|----------------|
| **[3] The Impact of Exposed Passwords on Honeyword Efficacy** | **Honeywords**（诱饵密码）在 **跨站密码泄露** 场景下的有效性 | - 对 **用户自行选择密码**，现有算法无法同时实现低 **false‑positive** 与低 **false‑negative**；<br>- 对 **密码管理器生成的密码**，只有使用 **相同生成器** 才能制造足够欺骗性的 honeyword；<br>- 当防御者对生成器的推断不如攻击者时，欺骗性再次下降。 | - 需要 **生成器感知** 的 honeyword 方案；<br>- 考虑在密码泄露后立即强制更换或使用多因素认证。 |
| **[4] Trust assumptions in voting systems** | 对 **八种投票系统** 的 **信任假设** 与 **安全目标**（完整性、保密性、可验证性等）进行结构化比较 | - 归纳 **12 类参与方**（选民、计票员、审计员、硬件供应商等）与 **7 项通用安全目标**；<br>- 通过 **关键性评估**（criticality assessment）量化每种信任关系的风险。 | - 为投票系统设计者提供 **信任矩阵**，帮助在系统选型时权衡 **技术实现** 与 **社会信任**。 |

**共性**：两篇均从 **系统层面的信任模型** 出发，强调 **“谁可信”** 是安全评估的核心。不同点在于 **[3]** 关注 **密码数据库泄露** 场景的微观技术（诱饵生成），而 **[4]** 则提供 **宏观政策/制度** 的分析框架。

---

### 4. 嵌入式/物联网低成本安全实现  

| 论文 | 方案概述 | 关键技术 | 实验结果 |
|------|----------|----------|----------|
| **[5] Poster: Control‑Flow Integrity in Low‑end Embedded Devices** | 在 **CASU（低成本主动根可信）** 之上加入 **shadow stack** 与 **CFI monitor**，实现 **运行时控制流完整性**（防止 ROP） | - CASU 提供 **代码不可变性**（ROM‑like）硬件根基；<br>- Shadow stack 存放返回地址的安全副本；<br>- CFI monitor 动态检查跳转合法性。 | - 在典型 **ARM Cortex‑M0+** 级别芯片上，硬件开销 < **1 kB**、功耗提升 < **0.5 mW**，仍能阻止已知 **ROP** 攻击。 |
| **[8] Steganography for Neural Radiance Fields by Backdooring** | 将 **NeRF**（神经辐射场）视角渲染功能作为 **隐写载体**，利用 **视点密钥** 隐藏信息 | - 训练时在特定视点下植入 **backdoor**，对应隐藏的二进制信息；<br>- 用 **over‑fitting** 训练的 **message extractor** 完成 1‑to‑1 映射。 | - 在公开实验中 **100%** 提取准确率；<br>- 视点空间极大（连续 3D 坐标），攻击者难以暴力搜索。 |

**共性**：两篇均聚焦 **资源受限硬件**（微控制器、渲染模型）上 **高安全性** 的实现手段。**[5]** 通过 **硬件‑软件协同** 实现运行时完整性；**[8]** 则在 **AI 模型层** 引入隐写，展示了 **模型即载体** 的新安全隐患。

---

### 5. 同位素密码学与 DeFi 合约安全  

| 论文 | 主要成果 | 方法/证明要点 | 对密码学社区的意义 |
|------|----------|---------------|--------------------|
| **[6] The supersingular Endomorphism Ring and One Endomorphism problems are equivalent** | 证明 **Supersingular Endomorphism Ring** 与 **One Endomorphism** 在 **概率多项式时间** 归约下等价 | - 构建 **augmented Deuring correspondence** 与 **Jacquet‑Langlands correspondence**；<br>- 推出 **快速混合（rapid mixing）定理**，适用于带额外信息的同源图。 | - 为 **isogeny‑based** 方案（如 SIKE）提供理论支撑；<br>- 直接说明 **Charles‑Goren‑Lauter 哈希** 与 **SQIsign** 的安全性依赖同一硬核问题。 |
| **[11] DeFi composability as MEV non‑interference** | 提出 **安全组合性**（secure composability）概念，保证**攻击者不能通过依赖合约干扰复合合约的经济收益** | - 将 **MEV（最大化抽取价值）** 视为对 **依赖图** 的干扰；<br>- 形式化 **non‑interference** 条件，使得每个子合约的行为独立于外部攻击。 | - 为 **DeFi** 生态提供 **合约组合安全** 的理论框架，帮助审计机构评估 **跨合约攻击风险**。 |

**共性**：都是 **理论层面的安全模型**，但 **[6]** 侧重 **数学硬度等价**，而 **[11]** 关注 **经济层面的交叉合约风险**，两者共同体现了密码学正向 **系统层面** 与 **经济层面** 融合的趋势。

---

### 6. 联邦学习防中毒  

| 论文 | 方法核心 | “自净化”机制 | 实验表现 |
|------|----------|--------------|----------|
| **[10] SPFL: A Self‑purified Federated Learning Method Against Poisoning Attacks** | - **Attention‑guided self‑knowledge distillation**：本地教师模型（历史可信特征）指导学生模型学习；<br>- 同时优化 **task loss、distillation loss、attention loss**。 | - 客户端利用 **本地历史模型**（已被“净化”）对聚合模型进行监督，过滤潜在毒化梯度。 | - 在 **FedAvg** 基线上，攻击成功率仅 **3%**（接近干净模型）；<br>- 正常精度提升 **≈2%**；<br>- 与任何 **安全聚合协议** 兼容。 |

**亮点**：无需改动服务器端协议，也不依赖可信硬件，直接在 **客户端本地** 完成 **自我纠错**，体现了 **
