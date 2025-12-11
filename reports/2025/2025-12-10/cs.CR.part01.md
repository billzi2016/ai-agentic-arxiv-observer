# 2025-12-10 · cs.CR · Part 1/1

> 论文数：18 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑12‑10 cs.CR（密码学与安全）当日研究动态报告**

---

## 一、总体概览

本日共收录 **18** 篇安全/密码学方向的预印稿，涉及 **AI模型安全、区块链共识与隐私证明、智能合约/软件安全、网络防护、恶意软件检测** 四大热点。  
从技术手段看，**对抗攻击、形式化验证、图神经网络、零信任/硬件可信执行环境（TEE）** 成为主要创新点；从应用场景看，**DNA合成、生成式AI内容、Zero‑Touch 6G 网络、工业 O‑RAN、浏览器扩展** 等新兴领域的安全需求首次集中出现。

下面按照研究主题逐一展开，先概述共性，再对每篇工作进行核心贡献、技术亮点、实验对象与应用前景的细致说明。

---

## 二、主题一：AI模型安全与对抗威胁

### 1. 研究共性
- **攻击面**：从 **图像生成检测**、**LLM Prompt Injection**、**比特翻转（硬件）攻击**、**后门/数据中毒**、**钓鱼邮件** 等多维度展开，覆盖 **黑盒、白盒、硬件层面**。
- **方法创新**：利用 **频域特征 (DCT)**、**顺序无关损失 (order‑oblivious loss)**、**强化学习 (RL) 的层剪枝 + Q‑learning**、**基于 token‑级 saliency 的后门检测**，以及 **“adversarial example soup”** 等新颖的查询/初始化技巧。
- **实验数据**：多数工作在 **公开数据集**（Synthetic LSUN、GenImage、EM​BER、BODMAS、MMLU、MMLU‑Pro、VQAv2、TextVQA、MITRE ATT&CK、MITRE ATT&CK** 整理）或 **真实业务流**（Chrome 扩展、WireGuard 实验）上做了系统评估。

### 2. 代表性工作与亮点

| 编号 | 论文 | 关键贡献 | 技术细节 | 实验/数据 |
|------|------|----------|----------|-----------|
| **[2]** | **FBA²D**：Frequency‑based Black‑box Attack for AI‑generated Image Detection | 首个针对 **决策式黑盒** AIGC 检测器的攻击，利用 **DCT** 频谱划分提升查询效率 | 将频率子带作为查询子空间；采用 “adversarial example soup” 通过多轮 surrogate 迭代平均加速初始化 | 在 **Synthetic LSUN** 与 **GenImage** 数据集上验证，展示高效且保持图像质量的攻击 |
| **[3]** | **ObliInjection**：Order‑Oblivious Prompt Injection Attack | 首个 *多源输入* 场景下的 Prompt Injection，突破传统假设的 **单源全控** 前提 | 提出 **order‑oblivious loss** 衡量攻击成功概率（不依赖段落顺序）；设计 **orderGCG** 优化算法 | 在 3 项多源数据集、12 种 LLM 上实验，仅 1/6‑1/100 段被污染即可成功 |
| **[11]** | **FlipLLM**：Efficient Bit‑Flip Attacks on Multimodal LLMs using RL | 将 **硬件层面的比特翻转** 泛化到 **多模态大模型**，首次使用 **RL** 进行比特搜索 | 通过 **敏感度导向的层剪枝** + **Q‑learning** 将搜索空间压缩；对 **GPT‑2 Large、LLaMA 3.1 8B、DeepSeek‑V2 7B** 与 **LLaVA 1.6** 等模型进行攻击 | 5‑7 个比特即可将 LLaMA 3.1 8B 准确率从 69.9% 降至 ~0.2%；对比 SOTA 方法快 2.5× |
| **[14]** | **Malicious GenAI Chrome Extensions** | 揭示 **生成式 AI 主题** Chrome 扩展的 **数据外泄与恶意行为**，首次对 5 551 个 AI‑related 扩展进行大规模测评 | 结合 **manifest 分析、域名声誉、运行时网络行为** 与人工审查的**多信号检测**框架 | 发现 154 个新恶意扩展，进一步聚焦 29 个 GenAI 相关案例，曝光 **Adversary‑in‑the‑Browser、查询劫持、诱骗更新** 等技术 |
| **[16]** | **Phishing Email Detection Using Large Language Models** | 将 **LLM** 应用于 **钓鱼邮件检测**，并系统评估 **多向攻击**（Prompt Injection、文本精炼、跨语言）对模型的影响 | 构建 **LLMPEA** 框架，使用 **GPT‑4o、Claude Sonnet 4、Grok‑3** 进行全方位评测与提示工程 | 检测率超过 90%，但同样指出 LLM 本身可能受 **Prompt Injection** 与 **多语言攻击** 脱敏 |
| **[18]** | **SCOUT**：Saliency‑based Classification Of Untrusted Tokens | 针对 **上下文自然的后门**（ViralApp、Fever、Referral） 提出 **基于 token‑级 saliency** 的检测方法 | 通过 **删除单词后对目标标签 logits 的变化** 构建 saliency map，识别异常贡献的 token | 在 **SST‑2、IMDB、AG News** 上，对传统 & 本文提出的 3 种新后门均能高召回率检测，且保持干净样本精度 |
| **[9]** | **Chasing Shadows: Pitfalls in LLM Security Research** | 系统梳理 **LLM 安全研究的 9 大常见陷阱**，并在 2023‑2024 年 72 篇顶会论文中量化出现频率 | 通过文献调研与四个案例实验展示陷阱如何导致 **评估膨胀、可重复性差** 等问题 | 仅 15.7% 文献显式讨论陷阱，提醒后续研究须在 **数据、提示、评估** 全流程提升严谨性 |
| **[10]** | **Defining Cost Function of Steganography with Large Language Models** | 首次利用 **LLM** 生成 **隐写成本函数**，替代传统依赖专家经验或大规模标注的做法 | 两阶段：① LLM 根据结构化提示合成成本函数代码；② 用 **ste​ganalysis** 模型评估并通过 **进化搜索** 迭代优化 | 在多轮迭代后得到的成本函数在抵抗主流隐写分析工具上显著优于已有方法 |

### 3. 值得关注的趋势
- **黑箱决策攻击** 与 **频域/顺序无关技术** 正在突破传统对模型内部信息的依赖，提升攻击的实用性。  
- **硬件层面比特翻转** 与 **RL‑驱动搜索** 的组合显示，即使是规模数十亿参数的模型，也可能在极少数比特上被致命破坏，提示硬件容错（ECC、Secure Enclave）仍是关键防线。  
- **上下文感知的后门**（如 ViralApp）展示了攻击者利用 **行业语义** 规避传统检测的可能，促使防御从 “词表” 迁移到 **模型内部解释性**（saliency、可解释 AI）方向。  
- **LLM 研究本身的 methodological pitfalls** 在快速增长的文献中普遍存在，社区亟需 **标准化基准、实验可重复性和对“提示工程”误用的审计**。

---

## 三、主题二：区块链与分布式账本的安全与隐私

### 1. 研究共性
- **安全模型从共识层面到硬件层面**：从 **SecureDNA** 的协议安全、**PoTE** 的可信执行、到 **zk‑SNARK vs zk‑STARK** 的实现对比。
- **防御侧重**：**形式化验证**（Mutual authentication、协议分析），**硬件可信执行**（TEE），以及 **零知识证明的性能/可信度权衡**。
- **实验平台**：均在 **公开源码或公开实现**（如 SecureDNA 1.0.8/1.1.0、ARM 开发板）上进行实际测评。

### 2. 代表性工作

| 编号 | 论文 | 关键贡献 | 技术细节 | 实验/评估 |
|------|------|----------|----------|-----------|
| **[1]** | **Analysis of the Security Design, Engineering, and Implementation of the SecureDNA System** | 首次对 **SecureDNA**（DNA 合成请求筛选系统）进行 **源码级、形式化方法** 安全审计 | 分析 **SCEP**（自定义双向认证）发现仅单向身份验证；指出 **TLS 会话中响应可被重放** 的结构缺陷；提出 **SCEP+** 改进并已在 1.1.0 版本实现 | 通过 **模型检查** 验证 SCEP+ 的安全性，展示改进后可防止速率限制规避 |
| **[5]** | **Proof of Trusted Execution: A Consensus Paradigm for Deterministic Blockchain Finality** | 提出 **PoTE**（Proof of Trusted Execution）共识，利用 **硬件 TEE** 的可验证执行取代传统复制/投票 | 采用 **异构 VM‑based TEE**，每个验证者运行同一程序并产生 **vendor‑backed attestation**；唯一 proposer 由公共随机数决定，实现 **单轮决定、无分叉** | 实现原型并在 **Trillion** 去中心化交易所的吞吐需求下进行基准，展示低延迟与高确定性 |
| **[13]** | **A Comparative Analysis of zk‑SNARKs and zk‑STARKs: Theory and Practice** | 首次在 **消费级 ARM** 平台上对 **Groth16**（zk‑SNARK）与 **STARK** 进行 **实现层面的细粒度对比** | 评测 **证明生成时间、验证延迟、证明大小、CPU 轮廓**；发现 SNARK 生成快 68×、证书小 123×，但验证慢且需可信设置；STARK 生成慢、证书大但 **验证快、后量子安全、透明** | 通过公开实现对多个真实负载进行测评，为 **隐私交易、可验证计算、Rollup** 选型提供实操依据 |

### 3. 趋势洞察
- **硬件可信执行** 正在被视为 **共识层面的根本安全基石**，可实现“一次执行、一次确认”，大幅削减传统共识的多轮通信与能耗。  
- **形式化验证** 与 **协议改进** 仍是提升产业级安全系统（如 SecureDNA）的关键路径，尤其在 **生物信息安全** 这类跨领域系统。  
- **零知识证明** 的选型不再单纯看理论属性，实际 **CPU 结构、内存占用、证书大小** 成为决定是否落地的关键因素。

---

## 四、主题三：软件、网络与系统层面的安全防护

### 1. 研究共性
- **自动化安全策略生成** 与 **零信任网络组件**（WireGuard、Zero‑Touch 6G）成为关注焦点。  
- **机器学习驱动的防御**（如 **ByteShield**、**BugSweeper**）体现了 **端到端检测** 与 **图神经网络** 的结合。  
- **形式化与实测相结合**（如 **SCOUT**、**SecLoop**）展示了理论安全与真实运营环境的桥接。

### 2. 代表性工作

| 编号 | 论文 | 关键贡献 | 技术细节 | 实验/评估 |
|------|------|----------|----------|-----------|
| **[4]** | **BugSweeper**: Function‑Level Detection of Smart Contract Vulnerabilities Using Graph Neural Networks | 首个 **函数级抽象语法图 (FLAG)** 与两阶段 **GNN** 框架，摆脱手工规则依赖 | FLAG 融合 **AST、控制流、数据流**；第一阶段 GNN **噪声过滤**，第二阶段 **高层推理** 检测多类漏洞 | 在真实合约数据集上显著超越所有 SOTA 检测器，证明端到端学习的可行性 |
| **[7]** | **Advancing LLM‑Based Security Automation with Customized Group Relative Policy Optimization for Zero‑Touch Networks** | 提出 **SecLoop**（全栈 LLM 安全自动化框架） + **SA‑GRPO**（安全感知的群体相对策略优化） | SecLoop 将 LLM 融入 **策略生成 → 编排 → 响应 → 反馈** 全流程；SA‑GRPO 通过 **并行执行的群体反馈** 迭代改进策略 | 在 5 项基准、11 种 MITRE ATT&CK 进程、20+ 攻击类型上验证，显著提升防御效果 |
| **[8]** | **Comparative Analysis of Hash‑based Malware Clustering via K‑Means** | 系统评估 **SSDeep、TLSH、IMPHash** 三类哈希在 **K‑Means** 聚类中的表现 | 通过对已知恶意家族和特征的实验，发现 **TLSH 与 IMPHash** 能形成更具语义区分性的聚类；**SSDeep** 更适合大规模快速分类 | 为恶意软件家族分析与自适应防御提供实证依据 |
| **[11]** (已在主题一列出) | **FlipLLM** | — | — | — |
| **[12]** | **ByteShield**: Adversarially Robust End‑to‑End Malware Detection through Byte Masking | 引入 **确定性字节遮罩 + 投票机制** 对抗 **功能保持的对抗样本** | 通过在文件全体上 **系统性滑动掩码**，生成多份 masked 版本并独立分类；多数投票决定最终标签 | 在 **EMBER** 与 **BODMAS** 数据集上超过随机/解随机平滑防御，保持高干净样本准确率 |
| **[15]** | **Evaluation of Risk and Resilience of the MBTA Green Rapid Transit System** | 将 **图论与 MBRA（Model‑Based Risk Analysis）** 应用于 **城市轨道交通** 的网络韧性评估 | 将 70 站简化为 17 节点，计算 **度、介数、特征向量中心性、谱半径** 等；进行 **随机/目标/网络物理攻击** 场景 | 识别北站、政府中心、Haymarket、Copley、Kenmore 为关键节点，为预算分配提供量化依据 |
| **[17]** | **Lightweight Security for Private Networks: Real‑World Evaluation of WireGuard** | 在真实工业 **Open‑RAN** 环境中对 **WireGuard** 与 **IPsec** 进行对等比较 | 实现完整的 **用户面(N3) 与控制面(N2) 加密**；测量 **吞吐量、时延、CPU 占用** | 结果显示 WireGuard 在性能与配置复杂度上均优于 IPsec，适合作为 O‑RAN 的统一轻量安全层 |
| **[6]** | **Reference Recommendation based Membership Inference Attack against Hybrid‑based Recommender Systems** | 首次针对 **混合推荐系统**（同一算法结合用户‑物品交互与属性）的 **会员推断攻击** | 通过 **参考推荐** 与 **相对成员度量**，比较目标用户的历史、当前推荐与参考推荐，推断是否在训练集 | 通过理论与实验证明该方法在混合推荐场景下的有效性，填补该子领域的安全空白 |
