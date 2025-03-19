# 2025-03-18 · cs.CR · Part 1/1

> 论文数：15 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑03‑18 计算机科学安全（cs.CR）每日研究动态报告**  
（共计 15 篇论文，涵盖 AI‑安全、联邦学习、隐私保护、硬件防护、医疗可穿戴、容器安全、区块链合规等多条前沿方向）

---

## 一、整体热点概览  

| 热点方向 | 代表性论文（编号） | 关键技术/概念 |
|----------|-------------------|----------------|
| **大模型安全与对抗攻击** | 4、12、13、14、15 | Cross‑Origin Context Poisoning、Batch‑Prompting Attack、Social‑Engineering Simulation、Secure Code Generation、Temporal Context Awareness |
| **隐私‑联邦学习 / 零知识证明** | 5、8、11、10 | Graph‑based GNIDS、Federated GAN、Zero‑Knowledge FL、Zero‑Knowledge Mixer |
| **差分隐私与安全评估基准** | 9、6 | DPImageBench、VEX consistency benchmark |
| **硬件/系统层防护** | 1、3、7、2 | 语义感知图像扰动、Anti‑Tamper Radio + RIS、Attested DNS、Automated Insulin Delivery (AID) 系统安全 |
| **安全评估方法学** | 14、12、6 | 多维度代码安全评估、批量提示攻击基准、VEX 工具一致性分析 |

从整体上看，**“AI 安全”**（尤其是针对大语言模型的多轮、跨域攻击）依然是最活跃的研究热点；与此同时，**“隐私‑可验证的分布式学习”**（联邦学习 + 零知识）以及**“安全基准化”**（差分隐私图像合成、容器 VEX）正快速形成体系。硬件层面的主动防护（ATR + RIS、Attested DNS）以及关键基础设施的 **医疗/区块链** 安全也收到显著关注。

---

## 二、代表性工作深度解读  

### 1. 大模型安全系列  

| 编号 | 工作名称 | 创新点 | 实验/评估 |
|------|----------|--------|-----------|
| **4** | **XOXO: Stealthy Cross‑Origin Context Poisoning Attacks against AI Coding Assistants** | – 首次系统化 **跨源上下文投毒**（Cross‑Origin Context Poisoning），利用 **语义等价的代码扰动** 绕过常规代码分析；<br>– 提出 **黑盒攻击算法 GCGS**，基于 **Cayley Graph** 在转换空间中搜索最优扰动；<br>– 攻击成功率 **75.72 %**（覆盖 5 种任务、11 种 LLM，包括 GPT‑4.1、Claude‑3.5‑Sonnet v2）。 | 在公开的代码生成基准（HumanEval、MBPP 等）上对 11 种主流模型进行批量实验；对比 **对抗微调**、**输入过滤** 等防御，均表现出防御失效，表明现有安全措施不足。 |
| **12** | **Efficient but Vulnerable: Benchmarking and Defending LLM Batch Prompting Attack** | – 发现 **批量提示（Batch Prompting）** 在降低推理成本的同时引入 **跨查询攻击面**；<br>– 构建 **BATCHSAFEBENCH**（150 条攻击指令、8k 批次实例），系统评估开放/闭源 LLM 的脆弱性；<br>– 提出 **探针式检测**（probing‑based）可将检测准确率提升至 **≈95 %**，并定位负责攻击的 **注意力头**。 | 对 GPT‑4、Claude、LLaMA‑2、开源模型进行全方位测试；对比 **提示工程防御** 与 **探针检测**，后者在小模型上效果更佳。 |
| **13** | **Personalized Attacks of Social Engineering in Multi‑turn Conversations: LLM Agents for Simulation and Detection** | – 用 **LLM‑agentic 框架 SE‑VSim** 生成 **多轮社交工程（Social Engineering）对话**，并在受害者角色中嵌入 **人格特质模型（Big‑Five）**；<br>– 基于 1000+ 模拟对话，分析不同人格对攻击成功率的影响；<br>– 提出 **SE‑OmniGuard**：利用受害者人格信息、攻击策略库与实时对话监控，实现 **个性化防护**。 | 对比传统关键词过滤，SE‑OmniGuard 在检测率上提升 23 %（F1）并显著降低误报。 |
| **14** | **Rethinking the Evaluation of Secure Code Generation** | – 首次将 **安全性** 与 **功能正确性** **统一在同一生成代码** 上评测；<br>– 使用 **3 种静态分析工具（CodeQL、Semgrep、SonarQube）** 与 **2 种 LLM（GPT‑4、Claude‑2）** 综合测评；<br>– 揭示多数“安全生成”技术 **以删除易受攻击代码或生成垃圾代码** 方式牺牲功能，整体性能下降 **>50 %**。 | 在 **SecEval** 与 **HumanEval** 两套数据集上进行对比实验，验证安全增强与功能退化的权衡。 |
| **15** | **Temporal Context Awareness: A Defense Framework Against Multi‑turn Manipulation Attacks on Large Language Models** | – 提出 **Temporal Context Awareness (TCA)** 框架：<br> 1) **动态语义漂移检测**；<br> 2) **跨轮意图一致性校验**；<br> 3) **逐轮风险评分**；<br>– 初步实验表明对 **多轮隐蔽操纵** 攻击（如 “prompt injection via story”）的检出率显著高于单轮检测。 | 在自构造的 **Multi‑Turn Manipulation Suite**（包括 6 种攻击模式）上评估，整体召回率提升 34 %。 |

> **科普解释**：这些工作共同说明，**大语言模型的安全漏洞不再是单一次输入的简单问题**，而是 **跨文件、跨轮次、跨来源** 的复杂攻击面。攻击者可以在看似无害的代码或对话中埋入微小变形，导致模型输出被误导；防御则需要 **全局上下文感知** 与 **可验证的行为审计**。

### 2. 隐私‑联邦学习与零知识证明  

| 编号 | 工作名称 | 创新技术 | 实验/评估 |
|------|----------|----------|-----------|
| **5** | **Entente: Cross‑silo Intrusion Detection on Network Log Graphs with Federated Learning** | – 针对 **图结构数据的异构性** 提出 **参考图合成**、**图草图 (graph sketching)** 与 **自适应贡献缩放**；<br>– 通过 **FL** 保持各组织日志隐私；<br>– 兼顾 **抗 FL 投毒攻击**（限制成功率）。 | 在 **LANL、OpTC、Pivoting** 三大网络日志数据集上，与 SOTA FL 方法（FedAvg、FedProx）比较，整体检测率提升 6–9 %。 |
| **8** | **Anomaly‑Flow: A Multi‑domain Federated Generative Adversarial Network for Distributed Denial‑of‑Service Detection** | – 将 **GAN** 的 **生成器** 用于 **合成流量样本**，实现 **跨域 DDoS 检测** 同时保护原始流量隐私；<br>– 联邦学习框架下的 **判别器** 共享攻击特征。 | 三个公开 DDoS 数据集（CIC‑IDS‑2017、UNSW‑NB‑15、MAWILab）实验，平均 **F1 = 0.747**，比传统集中式检测提升约 5 %。 |
| **11** | **Zero‑Knowledge Federated Learning: A New Trustworthy and Privacy‑Preserving Distributed Learning Paradigm** | – 系统化 **ZKP 在 FL 各阶段的角色**（模型提交、梯度聚合、客户端选择）；<br>– 提出 **Verifiable Client Selection FL (Veri‑CS‑FL)**，客户端提交 **本地模型性能的零知识证明**，服务器仅依据证明挑选高质量客户端。 | 在 **EMNIST** 与 **CIFAR‑10** 两个联邦实验上，证明 **验证开销** 低于 2 % 总训练时间，且可抵御 **伪造性能报告** 攻击。 |
| **10** | **zkMixer: A Configurable Zero‑Knowledge Mixer with Anti‑Money Laundering Consensus Protocols** | – 设计 **可配置的零知识混币池**，支持 **治理条件、存款延迟、群体投票退币/没收**；<br>– 引入 **AML 共识协议**：参与者共同审查并决定是否冻结存款。 | 在 **Ethereum 测试网** 上实现原型，交易延迟 < 5 s，混币匿名性保持 **≈ 30 位数**，且能够在恶意存款情形下成功触发 **冻结/没收**。 |

> **科普解释**：  
> - **联邦学习**是让多个组织在不共享原始数据的前提下共同训练模型；但图数据的 **结构差异**、**规模不均** 常导致传统 FL 效率下降。Entente 与 Anomaly‑Flow 通过 **图特定的压缩/合成** 技术，使 FL 在网络安全场景下真正可用。  
> - **零知识证明（ZKP）**是一类密码学协议，能让一方证明自己知道某个秘密或满足某条件，而不泄露任何具体信息。Veri‑CS‑FL 用 ZKP 把 **模型质量** 证明交给服务器，从而防止恶意客户端“假报告”。zkMixer 则把 ZKP 与 **反洗钱治理** 结合，实现 **可审计的匿名交易**。

### 3. 隐私保护与安全评估基准  

| 编号 | 工作名称 | 关键发现 / 贡献 |
|------|----------|--------------------|
| **9** | **DPImageBench: A Unified Benchmark for Differentially Private Image Synthesis** | – 为 **DP 图像生成** 统一 **方法、评估、平台** 三层基准；<br>– 评测 **11 种方法**（DP‑GAN、DP‑VAE、Noise‑Injection 等）在 **9 套数据集** 上的 **7 项指标**；<br>– 纠正了 **“挑选最高精度分类器”** 的违规做法；<br>– 发现 **预训练数据分布相似度** 对合成质量影响大，且 **低维特征加噪** 对隐私预算更友好。 |
| **6** | **Vexed by VEX tools: Consistency evaluation of container vulnerability scanners** | – 对 **7 种 VEX 生成工具**（Trivy、Grype、DepScan、Scout、Snyk、OSV、Vexy）进行 **Jaccard / Tversky** 相似度对比；<br>– 结果显示 **工具间一致性低**（平均 Jaccard < 0.3），主要受 **底层漏洞数据库** 差异驱动；<br>– 提醒业界在 **SBOM + VEX** 流程中需统一数据库或提供 **跨工具映射**。 |

> **科普解释**：  
> - **差分隐私 (DP)** 是在数据统计或生成时加入受控噪声，使得单条记录无法被逆推出。DPImageBench 暴露了过去研究在 **评估方法** 上的随意性，提供了 **统一、可复现** 的实验平台。  
> - **VEX（Vulnerability Exploitability Exchange）** 用来标记 SBOM 中哪些漏洞已经被验证“不受影响”。工具之间的 **低一致性** 说明行业仍缺乏统一的 **漏洞情报源**，这会导致安全团队在容器供应链管理上产生误判。

### 4. 硬件/系统层防护与关键基础设施安全  

| 编号 | 工作名称 | 防护机制 | 实验亮点 |
|------|----------|----------|----------|
| **1** | **TarPro: Targeted Protection against Malicious Image Editing** | – **语义感知约束**：仅在检测到 **NSFW** 或其他恶意编辑意图时加入扰动；<br
