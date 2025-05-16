# 2025-05-15 · cs.CR · Part 1/1

> 论文数：22 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑05‑15 cs.CR 研究动态报告  
**主题：** 区块链取证、LLM 安全、联邦学习对抗、硬件时序攻击、车联网防护、物联网流量测评、金融算法安全、形式化协议验证、隐私推理以及产业化落地。  

> 本报告严格依据各篇摘要撰写，所有专有名词、模型与数据集均保留原英文。为帮助非专业读者理解，文中对核心技术原理进行通俗解释，并尽量在每个方向中先概括共性，再逐篇指出亮点与差异。

---

## Ⅰ 热点方向概览  

| 方向 | 论文数量 | 关键技术关键词 |
|------|----------|----------------|
| 区块链与去中心化安全 | 3（[1],[3],[10]） | 跨域特征学习、去中心化跨合约数据喂送、形式化验证 |
| 大语言模型（LLM）隐私与安全 | 7（[2],[5],[11],[16],[17],[19],[22]） | 隐私 jailbreak、伪恶意数据微调、自动化渗透、代码迁移、知识毒化、访问控制 LoRA |
| 联邦学习、分布式学习攻击 | 2（[6],[21]） | Sybil 虚拟数据投毒、学习式车载 IDS |
| 硬件层面时序攻击 | 1（[7]） | PRAC、RowHammer、Timing‑Safe 防御 |
| 车联网/自动驾驶安全 | 2（[8],[21]） | Transformer 误行为检测、学习式 IDS |
| 物联网流量安全测评 | 1（[4]） | 中国消费 IoT 流量生命周期数据集 |
| 金融算法安全（深度学习交易） | 1（[13]） | 瞬时扰动（Ephemeral Perturbation） |
| 协议形式化验证 | 1（[10]） | BLS 聚合签名模型、Tamarin、ProVerif |
| 私有化推理（PTI）综述 | 1（[9]） | 同态加密、MPC、评估框架 |
| 产业/管理视角 | 2（[14],[20]） | 软件供应链研讨、全球管理者调查 |
| 新型基础设施 | 2（[15],[22]） | Agent Name Service、AC‑LoRA 访问控制 |

下面按主题展开，先对共性进行概述，再逐篇说明每篇论文的创新点、实验对象与评估结果。  

---

## Ⅱ 区块链与去中心化安全  

### 1. 共性与趋势  
- **跨域知识迁移**：面对标注稀缺的混币追踪、跨合约数据交互等任务，研究者倾向于把已有的 **区块链异常检测** 或 **智能合约交互模式** 迁移到新场景。  
- **图结构建模**：大多数工作使用 **子图/子链** 来捕获局部交易模式，进而在图神经网络或图编码器中学习区块链行为特征。  
- **形式化安全与实链验证**：在协议层面，研究者开始利用 **Tamarin / ProVerif** 等形式化工具，对新型聚合签名等密码原语进行可证明安全性审计。  

### 2. 代表性论文  

| 编号 | 核心贡献 | 方法亮点 | 任务/场景 | 实验/评估 |
|------|----------|----------|-----------|-----------|
| **[1] Correlating Account on Ethereum Mixing Service via Domain‑Invariant feature learning** | 首个利用 **跨任务域不变特征学习** 进行混币账户关联的系统 **StealthLink**。 | ① **MixFusion** 模块：构建混币子图并编码局部交易模式。<br>② **对抗性特征对齐**：通过最小化跨域特征差异，实现在 **10‑shot**（仅 10 条标注）情形下的高效学习。 | 以 **Tornado Cash** 等以太坊混币服务为目标，解决混币追踪的标注稀缺与噪声标注问题。 | 在真实混币交易数据集上取得 **96.98% F1**，在数据不平衡情形仍优于传统监督方法。 |
| **[3] DeFeed: Secure Decentralized Cross‑Contract Data Feed in Web 3.0 for Connected Autonomous Vehicles** | 面向 **CAV**（Connected Autonomous Vehicles）场景的 **跨合约数据喂送协议** **DeFeed**，实现单击式信息获取并显著降低 **gas** 成本。 | ① **Pool + Cache** 功能实现 gas 优化；<br>② **Subscribe** 用于数据访问；<br>③ **Update** 支持协议迭代。 | 在 **Ethereum 测试网** 上的智能合约间信息共享，支撑 CAV 之间的去中心化协作。 | 实验表明交互复杂度与 gas 消耗显著下降，验证了协议的 **计算效率** 与 **安全性**（防止中间人篡改）。 |
| **[10] One For All: Formally Verifying Protocols which use Aggregate Signatures** | 首次为 **聚合签名**（尤其 BLS）构建 **形式化模型**，可直接在 **Tamarin** 与 **ProVerif** 中使用。 | ① 基于 **generic aggregate signature** 安全定义的抽象模型；<br>② 专门针对 **BLS** 的细化模型；<br>③ 在 **SANA** 设备认证协议上发现隐藏假设导致攻击。 | 目标是帮助协议设计者在实际部署前捕获细微安全漏洞。 | 通过形式化分析揭示 **SANA** 协议的未文档化假设，引出潜在攻击，验证模型的实用价值。 |

### 3. 小结  
该方向正从 **经验性图分析** 向 **跨任务迁移学习** 与 **形式化可验证** 双轨并进。未来的研究可能进一步结合 **零标注学习** 与 **自动化合约审计**，实现对更复杂跨链、跨链桥等 DeFi 场景的安全监测。

---

## III 大语言模型（LLM）的隐私与安全风险  

### 1. 研究共性  
- **隐私泄露与安全对齐**：从 **jailbreak**、**伪恶意数据微调** 到 **访问控制**，几乎所有工作都围绕 **LLM 在真实业务中的潜在危害** 展开。  
- **攻击技术多样化**：包括 **梯度驱动的迭代上下文优化**（PIG）、**知识毒化**（One‑Shot Dominance）、**自动化渗透**（AutoPentest）等。  
- **防御思路**：从 **安全对齐（安全指令重写）**、**多‑LoRA 访问控制**、到 **安全审计代理**，尝试在不牺牲模型效能的前提下提升鲁棒性。  

### 2. 代表性工作（按攻击/防御划分）  

| 编号 | 类别 | 主要贡献 & 方法 | 评估对象 | 关键结果 |
|------|------|----------------|----------|----------|
| **[2] PIG: Privacy Jailbreak Attack on LLMs via Gradient‑based Iterative In‑Context Optimization** | **攻击** | ① 首次将 **jailbreak** 与 **隐私泄露** 结合；② **梯度驱动的迭代上下文优化**（三种梯度策略）用以引导 LLM 输出目标 **PII**。| 四个 **white‑box**（如 GPT‑4）+ 两个 **black‑box** LLM；两套 **隐私数据集**。| 在所有基线方法上取得 **State‑of‑the‑Art** 表现，显示 LLM 对 PII 的泄露风险更为严重。|
| **[5] Analysing Safety Risks in LLMs Fine‑Tuned with Pseudo‑Malicious Cyber Security Data** | **攻击 + 防御** | ① 使用 **garak** 红队框架 + **OWASP Top 10** 评估四个开源 LLM（Mistral 7B、Llama 3 8B、Gemma 2 9B、DeepSeek R1 8B）在 **伪恶意数据** 微调后的安全性下降。<br>② 提出 **安全对齐** 方法：对指令‑响应对进行重新措辞并加入安全约束。| 同上四个 LLM，比较 **微调前后** 的安全指标。| 微调后 **Prompt Injection** 失败率从 **9.1%** 上升至 **68.7%**；对齐后在保持实用性的同时显著提升安全性。|
| **[11] AutoPentest: Enhancing Vulnerability Management With Autonomous LLM Agents** | **攻击/自动化** | 构建基于 **GPT‑4o** 与 **LangChain** 的 **LLM 代理**，能够在 **黑盒渗透测试** 中完成多步骤任务并调用外部工具/知识库。| 在 **Hack The Box** 的 3 台 CTF 机器上与手动 ChatGPT‑4o 对比。| 完成子任务比例 **15‑25%**，略优于手动交互；总成本 **\$96.20**（相当于约 5 个月的 ChatGPT Plus 费用），展示了成本‑效益的潜在可行性。|
| **[16] SafeTrans: LLM‑assisted Transpilation from C to Rust** | **防御/安全审计** | 使用 LLM 进行 **C→Rust** 自动代码迁移；核心是 **few‑shot 引导修复** 技术，针对编译/运行错误提供上下文示例以引导模型纠错。| 2 653 个 C 程序 + 两个真实项目，评估 6 种主流 LLM（包括 gpt‑4o）。| 通过迭代修复将 **成功翻译率** 从 **54%** 提升至 **80%**（gpt‑4o），并分析了 **漏洞类迁移后是否残留**。|
| **[17] Automating Security Audit Using Large Language Model based Agent** | **防御/审计** | 基于 **GPT‑4 + LangChain** 的 **自动化审计代理**，聚焦 **Windows 密码策略合规性** 检查。| 对比手动审计，任务成功率和效率均有提升。| 代理能够精准标记违规项，展示了 LLM 在 **现场合规审计** 的可行性，虽仍受限于复杂动态环境。|
| **[19] One Shot Dominance: Knowledge Poisoning Attack on Retrieval‑Augmented Generation Systems** | **攻击** | 设计 **AuthChain** 攻击，仅通过 **单文档** 污染即可在 **多跳查询** 中成功误导 **RAG** 系统。<br>解决三大难题：文档检索可信度、跨大模型竞争、与模型固有知识的冲突。| 六大主流 LLM（包括 GPT‑4、Claude 等）在公开知识库上进行实验。| 攻击成功率显著高于现有基线，且保持 **高隐蔽性**（仅一文档被污染）。|
| **[22] AC‑LoRA: (Almost) Training‑Free Access Control‑Aware Multi‑Modal LLMs** | **防御/访问控制** | 把 **LoRA 适配层** 按权限组织：每套 LoRA 只针对 **特定数据集**（如机密文档），查询时通过 **相似度分数** 自动路由并合并答案，无需额外训练。| 两个企业内部数据集（文本 & 多模态），与现有 **LoRA‑mixing** 技术对比。| 在 **性能** 与 **安全隔离** 上均不逊色，且实现 **几乎免训练** 的访问控制。|

### 3. 小结  
- **攻击技术趋向低成本、高隐蔽**（如 PIG、AuthChain），说明攻击者可利用少量噪声或单文档即实现信息泄露。  
- **防御方向逐步走向“对齐+结构化访问控制”**：安全对齐（[5]）与 AC‑LoRA（[22]）证明，仅靠后处理或微调不足以根除风险，需要在 **模型指令层** 与 **数据访问层** 双重把关。  
- **自动化渗透与审计** 正在从 **研究原型** 向 **企业级工具** 迈进（AutoPentest、审计代理），但仍受限于 **成本、模型算力** 与 **任务复杂度**。  

---

## IV 联邦学习与分布式系统的对抗  

| 编号 | 研究主题 | 方法概述 | 实验设置 | 关键发现 |
|------|----------|----------|----------|----------|
| **[6] Sybil‑based Virtual Data Poisoning Attacks in Federated Learning** | 利用 **Sybil** 节点放大 **数据投毒** 效果 | ① 通过 **梯度匹配** 生成 **虚拟数据**；<br>② 三种目标模型获取方案（online‑local、online‑global、offline）。 | 在非 i.i.d. 环境下的标准 FL 任务中与已有投毒算法比较。 | 在 **非独立同分布** 数据场景下实现更高攻击成功率，显示 Sybil 放大策略的实际危害。 |
| **[21] A Survey of Learning‑Based Intrusion Detection Systems for In‑Vehicle Network** | 系统综述，聚焦 **机器学习 / 深度学习 / 联邦学习** 在车载 CAN 总线 IDS 中的应用 | 综述 50+ 文献，分类为已知攻击、未知攻击、组合攻击；评估指标包括检测率、误报率、实时性等。 | 提出对 **FL‑IDS** 的局限性（通信开销、模型漂移）进行分析。 | 为后续 **安全联邦学习** 在车联网场景提供研究路线图。 |

### 小结  
- **Sybil‑based 虚拟投毒** 为 FL 场景提供了 **低成本高效** 的新型威胁模型。  
- **车联网 IDS** 正在从单点模型向 **分布式/联邦** 方案迁移，但仍需解决 **通信安全** 与 **模型一致性** 问题。  

---

## V 硬件层面时序攻击与防御  

| 编号 | 论文题目 | 核心贡献 | 技术细节 | 实验结果 |
|------|----------|----------|----------|----------|
| **[7] When Mitigations Backfire: Timing Channel Attacks and Defense for PRAC‑Based RowHammer Mitigations** | 揭露 **PRAC**（Per Row Activation Counting）在 **Alert Back‑Off** 与 **Refresh Management** 中产生的 **时序侧信道**（PRACLeak）。 | - 通过监测 **内存访问延迟** 突破 RowHammer 的防御，恢复 AES 密钥。<br>- 提出 **Timing‑Safe PRAC (TPRAC)**：基于 **Timing‑Based Refresh Management**，独立于内存活动，实现 **无时序泄漏**。 | - 只需在每个 DRAM bank 中保留单条 **mitigation queue** 条目，兼容现有 DRAM 标准。 | TPRAC 在 **RH 阈值 1024** 下仅导致 **3.
