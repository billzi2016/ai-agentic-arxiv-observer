# 2026-03-27 · cs.CR · Part 1/1

> 论文数：20 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑03‑27 cs.CR（密码学与安全）研究动态报告  

**报告编写原则**  
- 仅依据各摘要中的信息进行阐述，严禁增添未出现的内容。  
- 所有专有名词、模型、数据集、协议名称保持原英文形式（如 *Llama‑3.1 8B Instruct*、*Pruned Landmark Labeling*、*FHE* 等）。  
- 结构分层：热点方向 → 代表性工作（按子方向） → 关键创新细节 → 趋势与展望。  
- 兼顾技术深度与科普性，使非专业读者也能把握核心贡献。

---

## 1. 当日热点研究方向概览  

| 方向 | 关键技术 | 代表性议题 |
|------|----------|------------|
| **大语言模型（LLM）隐私与安全** | 细粒度差分隐私、动态实体匿名化、代理系统治理 | Prompt‑level DP、RAG 中实体风险量化、Agent‑centric 安全框架 |
| **加密数据结构与查询** | 2‑hop cover 索引、Pruned Landmark Labeling、张量化表示 | 对加密图的最短距离查询、私有化匹配与排名 |
| **同态加密 / 私密计算** | ABE / PRE / SE、混合同态（HHE）、全同态（FHE） | 数据共享协议、联邦学习密钥保护、隐私虹膜识别、差分私有 K‑means |
| **去中心化金融（DeFi）与智能合约安全** | 知识图谱驱动审计、执行语义 AML、信任最小化的 Bitcoin 协议 | 合约漏洞检测、跨合约洗钱规避、原生 Bitcoin DeFi、重入攻击检测 |
| **零知识证明（ZKP）在实时系统中的落地** | zk‑SNARK、ZK‑ACE、TEE‑based 仲裁 | 车联网信息可信证明、跨链支付匿名路由 |
| **异常检测与系统弹性** | 风险感知的 Outlier‑Exposure、eBPF 内核安全、私有化匹配 | 医疗模型防逃逸、Kubernetes 预测自动扩容、私有化评分系统 |

> **整体趋势**：隐私保护正从“加密‑传输”向“计算过程细粒度保护”迁移；LLM 与区块链的交叉场景带来了“执行语义”与“代理行为治理”的新安全挑战；同态加密与零知识技术已从理论走向 GPU/TEE 实时实现，成为跨域可信交互的关键支撑。

---

## 2. 代表性工作（按子方向细分）

### 2.1 大语言模型与提示隐私  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验场景/数据 |
|------|-----------|----------|----------|----------------|
| **[1]** | *Protecting User Prompts Via Character‑Level Differential Privacy* | 首次在字符层面对用户 Prompt 实施随机响应式 DP，实现 **无需事先标注敏感词** 的自动脱敏。 | - 对每个字符独立扰动；<br>- 通过 LLM 的 **Prompt Restoration** 能在上下文暗示下恢复常见词；<br>- 敏感稀有词的恢复概率逼近完全随机水平。 | 采用 *i2b2/UTHealth*（医疗）和 *Enron*（企业邮件），评测模型为 **Llama‑3.1 8B Instruct** 与 **GPT‑4o mini**，对比了 **词级 DP** 与基于规则的 PII 剔除。 |
| **[2]** | *Not All Entities are Created Equal: A Dynamic Anonymization Framework for Privacy‑Preserving RAG* | 提出 **TRIP‑RAG** 框架，对 RAG 系统中的实体进行 **上下文感知的隐私风险量化**，实现 **可变强度** 的匿名化，显著保留检索/生成质量。 | - 评估维度包括 **边际隐私风险、知识偏差、主题相关性**；<br>- 动态选择只对高风险实体进行全匿名化，其余保留原文。 | 在公开的检索‑生成基准上实验，Recall@k 下降 < 35%，生成质量提升最高 **56%**（相较于全匿名化基线）。 |
| **[5]** | *Clawed and Dangerous: Can We Trust Open Agentic Systems?* | 通过软件工程视角系统化 **开放式智能体（Open Agentic Systems）** 的安全挑战，提出 **六维分析框架** 与 **安全构建（secure‑by‑construction）评分卡**。 | - 归纳 **攻击、基准、防御、审计、工程基础、治理** 六类文献（≈50 篇）；<br>- 划分成熟度：攻击特征与基准已较成熟，**部署控制、持续治理、持久记忆完整性、能力撤销** 仍显薄弱。 | 该综述本身不提供新实验，但为后续 **Agent‑Level 安全治理** 指明了技术空白。 |

> **科普解释**：LLM 需要先看到用户的提问才能给出答案，而提问里可能包含姓名、病历等敏感信息。论文 [1] 通过在每个字符上 “随机摇晃” 来隐藏这些信息，模型还能借助上下文把常见词“拼回来”。论文 [2] 则聚焦于检索阶段的文档，给每个实体打分，只对最危险的词做脱敏，保留更多有用信息。论文 [5] 把整个“能自己执行任务的智能体”视作新型软体，提出了一个六维安全检查表，帮助开发者在设计时就把安全纳进去。

---

### 2.2 加密图数据库与距离查询  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验规模 |
|------|-----------|----------|----------|----------|
| **[4]** | *EPDQ: Efficient and Privacy‑Preserving Exact Distance Query on Encrypted Graphs* | 首个 **张量化 + 2‑hop 覆盖索引** 方案，实现在 **全加密图** 上的 **精确最短距离** 查询，同时显著提升扩展性。 | - 将传统 **Pruned Landmark Labeling (PLL)** 与 **Encrypted 2‑hop Cover** 结合；<br>- 引入 **张量化表示** 把图结构统一映射为低维张量，降低加密运算的复杂度。 | 在多个大规模公开图数据集上对比现有加密查询方案，展示 **计算成本下降** 与 **更好扩展性**，同时满足严格的 **隐私安全模型**。 |

> **科普解释**：想象一张社交网络图全被“锁”住（加密），我们仍想快速算出两个人之间的最短路径。传统方法要遍历很多加密数据，算力吃不消。该工作把图先压成张量（类似图片的像素矩阵），再用一种叫 **PLL** 的标签技术做索引，使得查询只需要在很小的 “标签表” 里查，就能得到精确距离，且不泄露原图结构。

---

### 2.3 同态加密与隐私计算  

| 编号 | 论文标题 | 研究主题 | 关键技术 | 实验/评估 |
|------|-----------|----------|----------|-----------|
| **[6]** | *Privacy‑Enhancing Encryption in Data Sharing: A Survey on Security, Performance and Functionality* | 综述 **属性基加密（ABE）**、**代理重加密（PRE）**、**可搜索加密（SE）** 在跨行业数据共享中的最新进展。 | - 系统性统计 2020‑2025 文献，归纳 **20 种攻击** 与 **12 种增强技术** 对安全、性能、功能的多维影响。 | 为后续研究提供 **技术路线图** 与 **应用场景** 指引。 |
| **[14]** | *Towards Privacy‑Preserving Federated Learning using Hybrid Homomorphic Encryption* | 为 **联邦学习（FL）** 引入 **混合同态加密（HHE）** 的 **多密钥保护** 机制，抵御恶意客户端窃取模型更新。 | - **Masking**：客户端密钥在加密前被随机盲化，服务器端同态解盲；<br>- **RSA Encapsulation**：再用服务器 RSA 公钥封装同态密钥。 | 在 **Flower** 框架上使用 **PASTA/BFV** 实现，MNIST 数据集 12 客户端实验显示 **模型精度保持**，**运行时/通信开销** 仅略高于基线。 |
| **[13]** | *Cryptanalysis of a PIR Scheme based on Linear Codes over Rings* | 公开对一种基于 **环上线性码** 的 **私密信息检索（PIR）** 协议的攻击，证明服务器可在 **多项式时间** 恢复查询索引。 | - 利用环上随机码“几乎必然自由” 的性质；<br>- 观察查询矩阵行删除后维度下降的规律。 | 攻击成功率高，提示该 PIR 设计在 **安全假设** 上存在根本缺陷。 |
| **[18]** | *Privacy‑Preserving Iris Recognition: Performance Challenges and Outlook* | 将 **全同态加密（FHE）** 应用于 **虹膜识别**，实现 **加密域特征提取 + 加密匹配**。 | - 基于 **OpenIris** 完整流水线：分割 → 归一化 → Gabor 滤波 → 二值化掩码 → **Hamming 距离**（在密文上）。 | 在 **CASIA‑Iris‑Thousand** 上，精度几乎与明文相同，但每次 **模板匹配** 的计算成本约 **120 000 倍**，需两层方案（1‑N 比对）才能实用。 |
| **[19]** | *On the Optimal Number of Grids for Differentially Private Non‑Interactive K‑Means Clustering* | 研究 **非交互式 DP K‑means** 中 **网格划分** 的理论最优取值，给出 **依赖簇数、数据规模、隐私预算** 的闭式上界。 | - 推导 **期望目标函数偏差上界**，据此优化网格数；<br>- 与传统经验式网格相比，可在 **紧隐私预算** 下保持更高聚类精度。 | 大量数值实验证实在多种数据集上均优于现有 **DP K‑means** 方案。 |

> **科普解释**：同态加密让我们在**加密状态**下直接做数学运算——比如在不解密的情况下训练模型或比对虹膜。论文 [14] 解决了联邦学习里“所有人用同一把钥匙”的安全漏洞；[18] 展示了在完全加密的情况下，虹膜系统仍能准确识别，只是计算代价大幅提升；[19] 则从数学角度告诉我们，在使用差分隐私做聚类时，**怎么划分网格**才能兼顾隐私与聚类质量。  

---

### 2.4 去中心化金融（DeFi）与智能合约安全  

| 编号 | 论文标题 | 核心贡献 | 方法/系统 | 关键实验 |
|------|-----------|----------|----------|----------|
| **[7]** | *Knowdit: Agentic Smart Contract Vulnerability Detection with Auditing Knowledge Summarization* | 首个 **知识图谱驱动的智能合约审计系统**，把历史审计报告抽象为 **DeFi 语义（DeFi semantics）** 与漏洞模式的关联图。 | - 构建 **Auditing Knowledge Graph**；<br>- 多智能体循环：规格生成 → 合约合成 → 模糊执行 → 结果反思。 | 在 **12 个 Code4rena** 项目（75 条真实漏洞）上检测率：高危 100%，中危 77%（仅 2 误报），并在 6 项真实项目中发现 **22 条未公开漏洞**。 |
| **[8]** | *PEB Separation and State Migration: Unmasking the New Frontiers of DeFi AML Evasion* | 揭示当前 AML（反洗钱）系统在 **可组合智能合约** 环境中的根本盲点，提出 **PEB（Principal‑Execution‑Beneficiary）分离** 与 **状态驱动价值迁移** 两种逃避机制。 | - Formalize **PEB separation** 与 **state‑mediated value migration**；<br>- 通过真实案例（限价单）与跨池套利模型展示其对 **转账层图** 追踪的破坏。 | 证明单纯扩展转账层追踪无法恢复经济因果关系，提出 **基于执行语义** 的 AML 方向。 |
| **[9]** | *Bitcoin Smart Accounts: Trust‑Minimized Native Bitcoin DeFi Infrastructure* | 为 **原生 Bitcoin** 提供 **DeFi** 接入层 **BSA（Bitcoin Smart Accounts）**，实现 **自托管**、**信任最小化** 的抵押与清算。 | - 利用 **PSBT** + **Taproot** 脚本模拟 covenant；<br>- **TEE‑based 仲裁** 保障争议解决；<br>- **Lombard Security Consortium** 提供流动性，信任模型从 **m‑of‑n** 降至 **1‑of‑k**。 | 完整协议设计与安全性分析，展示可在 **借贷**、**衍生品** 等 DeFi 场景中直接使用比特币作为抵押。 |
| **[15]** | *Reentrancy Detection in the Age of LLMs* | 对 **Solidity 0.8+** 合约的 **重入漏洞** 检测进行系统评估，
