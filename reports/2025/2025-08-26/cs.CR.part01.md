# 2025-08-26 · cs.CR · Part 1/1

> 论文数：23 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑08‑26 cs.CR（计算机安全）日度研究动态报告  

**数据来源**：本报告基于 arXiv 当天公开的 23 篇论文标题与摘要，全部信息均严格来源于原文，未作虚构或推断。  

---

## 1. 当日热点方向概览  

| 主题 | 涉及篇数 | 关键技术/关键词 |
|------|----------|----------------|
| **多模态模型安全与对抗攻击** | 2 | Vision‑Language Model (VLM) 防御、隐蔽资源消耗攻击、系统 2 推理 |
| **大语言模型（LLM）在安全业务中的机遇与风险** | 5 | 检索增强生成（RAG）知识腐蚀、SOC 人机协作、上下文泄露、群体查询攻击、LLM‑驱动的 CTI 与漏洞检测 |
| **自动化/智能化的安全规则与情报生成** | 3 | LLM‑agent 生成 IDS 规则、LLM‑+ 本体的 CTI 抽取、静态代码分析结合 Transformer |
| **区块链与去中心化安全平台** | 3 | NFT / 智能合约、AMM 结合 V2G 能量交易、轻量化 PoA 共识 |
| **隐私保护与差分隐私** | 2 | 基于分布式泄漏（PML）的直方图发布、LLM 对 DP‑文本的逆向重建 |
| **身份认证与零信任** | 1 | RFID/NFC 的 AI‑驱动自适应认证 |
| **入侵检测、持续学习与自适应防御** | 3 | RL‑ensemble APT 检测、持续学习 IoT IDS、时间序列对抗检测框架 |
| **车联网 (V2X/V2G) 安全** | 2 | 多代理安全推理、隐私‑保护的 AMM 市场 |
| **法规、治理与安全运维测量** | 2 | NIS2 欧盟统一安全登记、非法博彩网站篡改测量 |
| **硬件安全、形式化验证与信息隐藏** | 3 | 3D IC 安全、物理层安全协议形式化、Steganography 工具评测 |

> **整体趋势**：  
> 1. **安全防护正向向“智能化”迁移**——LLM 与自动化 agents 越来越多地用于生成安全规则、情报抽取和运维辅助；同时，攻击者也利用同样的模型发动更为普适、隐蔽的攻击。  
> 2. **多模态系统的安全性被提上日程**——从文本到图像的跨模态模型出现了系统化的防御框架（PRISM）以及新型资源消耗隐蔽攻击（Hidden Tail）。  
> 3. **去中心化与隐私融合**——区块链在能源交易、IoT 互联以及数字凭证中的应用侧重“隐私‑优先”，并通过轻量共识算法提升可扩展性。  
> 4. **对抗鲁棒性仍是瓶颈**——在时间序列、VLM、RAG、CTI 等不同场景，都出现了针对性对抗方法，且防御手段往往缺乏通用性。  

下面分别对每个主题进行深入解读，兼顾技术细节与科普说明。

---

## 2. 多模态模型安全与对抗攻击  

### 2.1 代表性工作概览  

| 论文 | 核心贡献 | 方法要点 | 实验/评估 |
|------|----------|----------|-----------|
| **PRISM: Robust VLM Alignment with Principled Reasoning for Integrated Safety in Multimodality** | 提出系统 2（理性推理）风格的四阶段安全对齐框架，显式处理三类多模态安全违规。 | ① 结构化推理流水线——每类违规对应独立阶段；② PRISM‑DPO：基于蒙特卡罗树搜索（MCTS）生成的 Direct Preference Optimization，用于提升推理质量。 | 在 JailbreakV‑28K 与 VLBreak 两大 VLM 攻击基准上显著降低攻击成功率；在自适应攻击、跨图像（multi‑image）威胁上保持鲁棒；对 benign benchmark 的效用下降最小。 |
| **Hidden Tail: Adversarial Image Causing Stealthy Resource Consumption in Vision‑Language Models** | 首次实现“隐蔽资源消耗”攻击：对 VLM 生成的输出序列添加用户不可见的特殊 token，强迫模型生成最长序列，提升计算成本约 19 倍。 | 复合损失函数：① 语义保留（保持图像与原始文本语义一致）；② 重复特殊 token 诱导；③ 抑制 EOS token；采用动态权重平衡。 | 对多个主流 VLM（未在摘要中具体列出）进行实验，攻击长度提升最高 19.2×，且生成内容对用户仍保持“正常”，即攻击难以被察觉。 |

### 2.2 共同点与差异  

- **共同点**：均针对 VLM 在实际部署中的安全隐患；都强调“既要防御/攻击，又要保持模型效用”。  
- **防御 vs 攻击视角**：PRISM 属于 **防御** 方向，构建系统化推理流程来检测并修正违规行为；Hidden Tail 属于 **攻击** 方向，聚焦于利用模型推理机制的资源消耗漏洞。  
- **技术路径**：PRISM 采用 **MCTS + DPO** 的强化学习/偏好优化，关注推理质量；Hidden Tail 则通过 **梯度优化的复合损失** 来生成对抗图像，重点在于 **隐蔽性**（不显著改变视觉内容）。  
- **实验侧重点**：PRISM 侧重 **攻击成功率、对抗适应性、跨域迁移**；Hidden Tail 侧重 **输出长度扩张、攻击隐蔽度**。  

### 2.3 对非专业读者的科普解释  

- **VLM**：能够把图片和文字“看”在一起的模型，例如把图像描述成句子。  
- **系统 2**：模仿人类的深思熟虑过程，而不是只靠直觉（系统 1）。PRISM 把这种深思过程拆成四步，让模型在每一步都检查是否出现安全问题。  
- **资源消耗攻击**：想象你在网上聊天时，对方一次性发出数千条信息，导致你的手机卡死。Hidden Tail 让 VLM 自动生成一大堆“隐形”词汇，耗尽算力，却不被使用者察觉。  

---

## 3. 大语言模型（LLM）在安全业务中的机遇与风险  

### 3.1 核心论文概览  

| 论文 | 研究对象 | 关键贡献 |
|------|----------|----------|
| **UniC‑RAG: Universal Knowledge Corruption Attacks to Retrieval‑Augmented Generation** | RAG（检索增强生成）系统的知识库 | 提出 **通用知识腐蚀攻击**：仅用 100 条对抗文本即可同时破坏 2000 条不同主题查询，攻击成功率 >90%。采用相似度聚类增强攻击覆盖面。 |
| **LLMs in the SOC: An Empirical Study of Human‑AI Collaboration in Security Operations Centres** | SOC 分析师日常查询 | 基于 3090 条真实查询，发现 LLM 主要用于 **低层遥测解释** 与 **技术沟通润色**，每次交互 1‑3 轮，保持分析师决策权。93% 查询落在 NICE 框架对应能力范围。 |
| **The Double‑edged Sword of LLM‑based Data Reconstruction: Understanding and Mitigating Contextual Vulnerability in Word‑level Differential Privacy Text Sanitization** | DP‑文本（词级差分隐私） | 揭示 LLM 能通过 **上下文重建** 攻破 DP 隐私；同时提出 **对抗性后处理**，利用 LLM 进一步提升 DP 文本的隐私与可用性。 |
| **An Investigation on Group Query Hallucination Attacks** | 多查询（Group Query）情景下的 LLM | 引入 **Group Query Attack**：一次性提交多条查询，使上下文累积导致模型性能下降并触发潜在后门，尤其在推理、代码生成任务上表现显著。 |
| **Enabling Transparent Cyber Threat Intelligence Combining Large Language Models and Domain Ontologies** | CTI（网络威胁情报）日志抽取 | 将 **本体驱动的约束（SHACL）** 与 LLM 结合，使模型输出结构化且符合语义规则，提升在恶意日志抽取上的准确率。 |

### 3.2 主题梳理  

1. **攻击面扩展**  
   - **UniC‑RAG** 与 **Group Query Attack** 均展示了 **跨查询、跨主题的通用对抗**：只需少量精心构造的文本，就能破坏大量不同需求的系统。  
   - 这类攻击的核心是 **“利用模型对检索或上下文的依赖”**，导致一次性污染大量输出。

2. **LLM 在安全运维的正向价值**  
   - **SOC 实证研究** 表明 LLM 更像 **“即时的搜索/解释助手”**，帮助分析师快速理解低层遥测数据，而非代替决策。  
   - **CTI 本体辅助抽取** 则把 LLM 当作 **“自然语言到结构化图谱的翻译器”**，通过约束提升解释性与可审计性。

3. **隐私与对抗的双刃剑**  
   - **DP‑文本的上下文漏洞** 揭示即使采用数学隐私 guarantees，强大的 LLM 仍能通过剩余上下文信息逆向推断原文。  
   - 作者提出 **“对抗性后处理”**：利用 LLM 再次加工已脱敏文本，以**削弱残余信息**，实现“隐私强化”。

### 3.3 对非专业读者的科普解释  

- **RAG**：类似把搜索引擎的结果喂给聊天机器人，让它在生成答案时引用外部“知识”。如果攻击者在搜索库里埋入错误信息，机器人就会把这些错误搬出来。  
- **Group Query Attack**：想象你一次问老师十个不同的问题，老师因为一次性接受太多信息，回答会变得混乱甚至泄露内部“后门”。  
- **DP‑文本**：在发布统计数据时加入噪声，以防止单个用户被识别。即便如此，LLM 可利用上下文线索“拼图”恢复原文。  
- **SOC 中的 LLM**：相当于信息安全团队的“现场翻译官”，把日志、命令行等技术语言解释成易懂的文字，帮助分析师快速定位问题。  

---

## 4. 自动化/智能化的安全规则与情报生成  

| 论文 | 目标 | 方法亮点 | 实验对象 |
|------|------|----------|----------|
| **FALCON: Autonomous Cyber Threat Intelligence Mining with LLMs for IDS Rule Generation** | 从 CTI 自动生成可部署的 IDS 规则（Snort、YARA）并自评 | LLM‑agent 框架 + 多阶段验证器；构建 CTI‑Rule 对齐数据集 | 通过人类分析师评审，平均 95% 规则准确率，84% 评审一致性 |
| **Enabling Transparent Cyber Threat Intelligence Combining Large Language Models and Domain Ontologies** | 将 LLM 与领域本体、SHACL 约束结合，实现可解释的日志情报抽取 | 本体驱动的结构化输出 + Graph‑based验证；生成语义图数据库 | 公开日志数据集，准确率超传统 Prompt‑only 方法 |
| **SIExVulTS: Sensitive Information Exposure Vulnerability Detection System using Transformer Models and Static Analysis** | 检测 Java 应用中的 CWE‑200 信息泄露 | 3‑层框架：Embedding‑based 攻击面检测 → CodeQL 规则 → GraphCodeBERT 流验证 | 3 个数据集（真实 CVE、合成 CWE‑200、31 项开源项目），F1>93%（表面检测），整体精度提升至 87%（流验证） |

### 4.1 共同技术趋势  

- **LLM+结构化约束**：在纯自然语言生成上加入 **本体、SHACL、CodeQL** 等形式化约束，使输出不仅语义准确，还具备机器可验证性。  
- **自评/多阶段验证**：FALCON 引入 **内部评估器**（规则语义检查、行为仿真），实现 **端到端闭环** 的 IDS 规则生成。  
- **跨模态数据源**：CTI、日志、代码等均被统一视为“文本信息”，通过 LLM 挖掘后转化为 **安全策略/检测规则**。  

### 4.2 对非专业读者的解释  

- **IDS 规则**：类似防火墙的“规则手册”，告诉系统哪些网络流量是恶意的。传统上需要专家手动编写；FALCON 让 LLM 自动阅读威胁报告，将其翻译成 Snort/YARA 规则，并自行检查是否有效。  
- **本体驱动抽取**：把安全领域的概念（攻击、工具、受害者等）组织成“词典”，让 LLM 在生成时必须遵守这些词典的结构，就像填表格一样，使结果更容易被后续分析工具使用。  

---

## 5. 区块链与去中心化安全平台  

| 论文 | 应用场景 | 关键技术 | 主要实验结论 |
|------|----------|----------|--------------|
| **Immutable Digital Recognition via Blockchain** | 电子代币、NFT、数字凭证的安全发行与管理 | 区块链分布式存储、共识协议、智能合约、RSA blind signature、NFT | 实现了 **去中心化+可审计** 的代币发行体系，兼顾国家政策的中心化运营模式 |
| **EnerSwap: Large-Scale, Privacy-First Automated Market Maker for V2G Energy Trading** | V2G（Vehicle‑to‑Grid）能源交易市场的去中心化撮合 | 区块链 AMM、隐私保护机制、地理动态分片 | 在模拟大规模交易环境下，实现 **安全、去中心化** 的能源撮合，抑制常见的市场操纵攻击 |
| **An Efficient Lightweight Blockchain for Decentralized IoT** | IoT 设备间
