# 2025-10-12 · cs.CR · Part 1/1

> 论文数：11 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑10‑12 cs.CR 研究动态报告  

**数据来源**：本报告基于 arXiv 当日 cs.CR（密码学与安全）分类下 11 篇论文的标题与摘要，严格遵循原文信息，未作任何捏造或超出摘要范围的推断。文中专有名词、模型、数据集、算法名称均保留原英文写法。

---

## 一、热点方向概览  

| 方向 | 涉及论文（编号） | 核心关注点 |
|------|------------------|------------|
| **LLM 与安全的交叉** | 1、3、4、10、11 | 使用大语言模型（LLM）提升安全测试、探测模型后门、辨别模型产出、评估对抗鲁棒性、实现自动 AML 标注 |
| **密码学与后量子安全** | 2、5、6 | PQC 标准化与实现、模格约简的实际性能、轻量化密钥交换协议（EDHOC）的 MITM 风险 |
| **区块链/Web3 安全治理** | 7、11 | 以太坊交易数据的内容审查、利用 LLM 自动标注链上洗钱行为 |
| **车联网/自动驾驶安全** | 8 | GPS 欺骗攻击的实时检测 |
| **漏洞检测与机器学习** | 9 | 基于图注意力 + LSTM 的恶意 URL 检测 |
| **安全测试方法的智能化** | 1、9 | 用 LLM 引导的模糊测试、融合图结构与序列建模的检测模型 |

> **趋势解读**：  
> 1. **LLM 正向与负向双向渗透**——从 “LLM‑guided fuzzing” 到 “LLM‑embedded malware”，研究者既在探索 LLM 提升安全测试的可能，也在警示其被用于隐藏攻击载荷的风险。  
> 2. **后量子密码学进入落地阶段**——标准化已完成（ML‑KEM、ML‑DSA、SLH‑DSA），研究重点转向实现性能、硬件加速、侧信道防护以及与传统协议的平滑迁移。  
> 3. **去中心化平台的治理需求上升**——以太坊上出现“毒性输入”，以及 Web3 洗钱行为的自动标注，反映出链上内容监管与合规分析的迫切需求。  
> 4. **实时安全感知在嵌入式/移动场景的落地**——自适应 DBSCAN 在车辆 GPS 欺骗检测中的高精度表现，展示了机器学习在资源受限、时延敏感系统中的可行性。  

下面依次对每个方向进行深度剖析，并对每篇论文的创新点、实验对象与应用场景作出完整阐述。

---

## 二、LLM 与安全的交叉研究  

### 1. 代表性工作  

| 编号 | 论文标题 | 关键贡献 |
|------|----------|----------|
| **1** | **PrediQL: Automated Testing of GraphQL APIs with LLMs** | 首个 **retrieval‑augmented、LLM‑guided** 的 GraphQL API 模糊测试器。将模糊测试策略抽象为 **multi‑armed bandit**，实现探索‑利用平衡；通过检索执行轨迹、模式片段、历史错误，实现自我纠正与渐进学习；内置 **LLM‑based 漏洞检测器**，可解析响应体、错误信息与状态码，定位注入、访问控制绕过、信息泄露等多类漏洞。实验在开源与基准 GraphQL 接口上显示出显著的覆盖率提升与漏洞发现率提升。 |
| **3** | **MEASER: Malware embedding attacks on open-source LLMs** | 首次系统化 **Malware Embedding Attack (MEA)** 在开源 LLM 中的实现。提出 **MEASER**：① 通过 **Magnitude‑Adaptive Relative Quantization Index Modulation (MAR‑QIM)** 结合 **LDPC** 与 **扩频调制** 在量化与参数高效微调（PEFT）后仍保持高鲁棒性；② 使用 **performance‑aware importance metric** 选取对模型表现影响最小的参数进行植入，实现 **0 BER** 且隐蔽率远超已有 DNN 攻击。在四个主流开源 LLM 上验证，其在量化模型上同样保持高隐蔽性。 |
| **4** | **The Hidden DNA of LLM‑Generated JavaScript** | 构建 **LLM‑NodeJS** 数据集（50k 份 Node.js 程序，覆盖 20 种 LLM），并提出 **CodeT5‑JSA**（基于 770M 参数 CodeT5，去除解码器、加分类头）实现对生成代码的 **作者归属**（即模型指纹）预测。实验显示在 5/10/20 类别任务上分别达到 95.8%、94.6%、88.5% 的准确率，且在代码压缩、注释剥离和大幅结构变换后仍保持高辨识度，说明 LLM 的 **结构化生成模式** 可被捕获。 |
| **10** | **Safeguarding Efficacy in Large Language Models** | 对 **Phi‑2、Llama‑2‑7B‑Chat、GPT‑3.5‑Turbo、GPT‑4** 四款主流 LLM 进行系统化对抗评估，使用 **SALAD‑Bench** 中 1,200 条跨 6 大危害类别的提示，覆盖 **human‑written、AutoDAN、GCG、TAP** 四类攻击。结果显示 Llama‑2 在整体安全性上最优（平均攻击成功率 3.4%），而 Phi‑2 最脆弱（7.0%）。此外，攻击 **跨模型迁移**（如 GCG、TAP 对 Llama‑2 无效，但对 GPT‑4 成功率达 17%）表现出显著差异，使用 Friedman 检验验证差异显著（p < 0.001）。 |
| **11** | **RiskTagger: An LLM‑based Agent for Automatic Annotation of Web3 Crypto Money Laundering Behaviors** | 构建 **LLM‑Agent**（多模块）完成 **Web3 洗钱行为标注**：① 关键线索抽取器；② 跨链交易路径抓取 + 行为推理器；③ 数据解释器。实验在 Bybit Hack 案例上显示：线索抽取 100% 准确、与专家判断一致率 84.1%、解释覆盖率 90%。实现了 **自动化、可审计** 的 AML 数据生成，显著提升标注效率与可解释性。 |

### 2. 方法共性与差异  

| 维度 | 共性 | 差异点 |
|------|------|--------|
| **对象** | 均围绕 **大语言模型**（开源或商业）进行安全相关研究。 | 1) PrediQL 关注 **API 测试**（GraphQL），2) MEASER 关注 **模型内部参数植入**，3) CodeT5‑JSA 聚焦 **代码生成指纹**，4) 对抗评估针对 **LLM 对提示的鲁棒性**，5) RiskTagger 将 LLM 用于 **链上 AML 标注**。 |
| **技术手段** | 大多数工作使用 **LLM 的推理/生成能力** 辅助或直接实现安全功能。 | PrediQL 引入 **检索增强** 与 **多臂赌博**，MEASER 采用 **量化感知调制 + LDPC**，CodeT5‑JSA 采用 **Transformer 微调 + 分类头**，对抗评估使用 **四类攻击向量**，RiskTagger 设计 **多模块代理**（线索抽取、跨链抓取、解释生成）。 |
| **评估方式** | 均提供 **实测实验**，且多数在公开数据集或真实案例上验证。 | PrediQL 对 **开源 GraphQL API** 与 **基准API** 进行覆盖率 & 漏洞率比较；MEASER 在四个开源 LLM 上测隐蔽率 & BER；CodeT5‑JSA 在 **LLM‑NodeJS** 多变体上做 **多类归属**；对抗评估使用 **SALAD‑Bench** 并进行 **统计检验**；RiskTagger 采用 **真实黑客案例**（Bybit Hack）进行端到端对比。 |

### 3. 值得关注的趋势  

1. **检索增强 + 强化学习**：PrediQL 把 **历史执行痕迹** 纳入生成策略，并通过 **bandit** 框架实现自适应，这预示着安全测试将向“知识驱动的模糊测试”迁移。  
2. **模型后门的量化抵抗**：MEASER 通过 **MAR‑QIM** 让恶意负载在 **量化** 与 **PEFT** 场景下仍能可靠触发，警示量化部署不再是防御手段。  
3. **模型指纹化**：CodeT5‑JSA 展示 LLM 生成代码的 **结构化“DNA”** 能被捕获，为未来的 **AI 生成内容溯源**、版权追踪及安全审计提供技术路基。  
4. **跨模型攻击迁移**：对抗评估中发现的 **攻击转移效应**（某攻击对特定模型无效，却对其他模型有效）提示防御体系需要考虑 **模型族层面的鲁棒性** 而非单模型。  
5. **LLM+Agent 自动化合规**：RiskTagger 的多模块设计将 LLM 与 **链上数据抓取、图推理** 融合，为 **去中心化金融合规自动化** 打开新思路。

---

## 三、密码学与后量子安全  

### 1. 代表性工作  

| 编号 | 论文标题 | 关键贡献 |
|------|----------|----------|
| **2** | **Post‑Quantum Cryptography and Quantum‑Safe Security: A Comprehensive Survey** | 综述覆盖 **六大 PQC 家族**（lattice、code、hash、multivariate、isogeny、MPC‑in‑the‑Head），从安全假设、密码分析到 NIST 标准化进度；提供 **实现层面** 的性能、通信开销、硬件加速（AVX2、FPGA/ASIC）和 **侧信道防护** 对比；进一步讨论 **TLS、DNSSEC** 等协议集成、PKI 迁移、IoT/云/金融/区块链等场景的落地方案；并提出 **crypto‑agility、混合迁移** 的实务指南与未解问题（参数灵活性、泄漏抗实现等）。 |
| **5** | **Predicting Module‑Lattice Reduction** | 对 **模块格约简**（module‑BKZ）进行 **平均案例** 分析，找出 **判别式 Δ_K** 对约简斜率的决定性作用。给出 **具体的块大小 (β) 增益/损失** 公式：在 cyclotomic 场度 d 中，若 Δ_K = d^d，则需额外 d‑1 的块大小；若 Δ_K < d^d，则可获得 **sublinear Θ(β/ log β)** 的块大小节省，从而产生 **sub‑exponential** 加速。并提供首个 **开源实现**（针对若干环形场）。 |
| **6** | **Man‑in‑the‑Middle Proof‑of‑Concept via Krontiris' Ephemeral Diffie‑Hellman Over COSE (EDHOC) in C** | 详细阐述 **EDHOC**（轻量级 DH）在 **C 语言实现** 下的 **MITM** 攻击路径，重点解析攻击场景对 **合法拦截** 与 **大规模监视** 的潜在威胁；虽未展开对 **元表面**（metasurfaces）在 B5G 中的安全影响，但为后续正式安全分析提供技术细节。 |

### 2. 方法比较  

| 维度 | **Survey (2)** | **Module‑BKZ (5)** | **EDHOC PoC (6)** |
|------|----------------|--------------------|-------------------|
| **研究目标** | 综合 **理论→实现→部署** 的全链路审视 PQC。 | 解决 **模块格约简效率** 与 **块大小估计** 的实用问题。 | 演示 **轻量协议** 在 **MITM** 场景下的漏洞利用。 |
| **技术深度** | 侧重**分类、性能基准、硬件加速、协议集成**，并提供 **实践指南**。 | 通过 **实验验证的启发式**，给出 **具体增益公式**，并实现 **开源代码**。 | 主要是 **攻击实现细节** 与 **风险说明**。 |
| **实验对象** | 多家 **实现库**（AVX2、FPGA/ASIC）、不同 **协议栈**（TLS、DNSSEC）。 | **Cyclotomic** 环形场的 **模块 BKZ**，对比 **unstructured BKZ**。 | **EDHOC** 的 **C 实现**，针对 **MITM** 场景。 |
| **应用场景** | **IoT、云、金融、区块链** 等对 **量子安全** 有需求的系统。 | 为 **Kyber、模块格方案** 的 **参数选取** 与 **实现加速** 提供理论依据。 | 为 **轻量 IoT 安全**（如 6LoWPAN、CoAP）提供 **威胁模型**。 |

### 3. 趋势洞察  

- **从标准到落地**：随着 NIST 完成对 **ML‑KEM、ML‑DSA、SLH‑DSA** 的标准化，社区重点转向 **实现性能（AVX2、FPGA/ASIC）**、**侧道防护**（防止时序泄漏）以及 **协议级集成**（TLS、DNSSEC）。  
- **模块格约简的实用评估**：传统格约简关注最坏情况渐进复杂度，本文提供 **平均案例** 的细致分析，帮助实现者在 **特定数域**（如 cyclotomic）上调优 **BKZ 块大小**，实现 **sub‑exponential 加速**。  
- **轻量协议的暴露风险**：EDHOC 作为 IoT 场景的关键密钥交换方案，其 **MITM** 漏洞的公开演示提醒业界在 **标准实现** 中必须加入 **抗篡改、身份验证** 的硬化措施。  

---

## 四、区块链/Web3 安全治理  

### 1. 代表性工作  

| 编号 | 论文标题 | 关键贡献 |
|------|----------|----------|
| **7** | **Toxic Ink on Immutable Paper: Content Moderation for Ethereum Input Data Messages (IDMs)** | 提出两套 **以太坊 IDMs 内容审查框架**：① **BUILDERMOD** —— 在区块构建阶段由矿工/验证者执行语义检查；② **USERMOD** —— 用户先向外部分类器请求 **审查证明**（Proof），再将证明随交易一起上链。实验显示 **BUILDERMOD** 造成显著的区块时间开销， **USERMOD** 在 **延迟** 与 **规模** 上更具可行性，为去中心化系统的 **协议层内容治理** 提供可操作的路径。 |
| **11** | **RiskTagger: An LLM‑based Agent for Automatic Annotation of Web3 Crypto Money Laundering Behaviors** | 采用 **LLM 多模块代理** 自动化提取、推理与解释 Web3 洗钱行为。实现 **关键线索抽取**（100%
