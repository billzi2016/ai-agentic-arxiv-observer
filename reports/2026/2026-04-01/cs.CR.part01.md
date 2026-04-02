# 2026-04-01 · cs.CR · Part 1/1

> 论文数：20 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑04‑01 cs.CR（计算机安全）日度研究动态报告**  
（共 20 篇论文，所有信息均摘自作者提供的标题与摘要，未进行任何臆断或补充）

---

## 一、热点方向概览

| 序号 | 方向 | 代表性论文（标题） |
|------|------|-------------------|
| 1 | **生成式 AI（RAG、LLM）安全与对抗** | RAGShield、TrojanMerge、Automated Framework to Evaluate and Harden LLM System Instructions、AgentWatcher、SelfGrader、FoodGuardBench |
| 2 | **加密与隐私‑保密检索** | Efficient DPF‑based Error‑Detecting Information‑Theoretic PIR Over Rings、Lightweight, Practical Encrypted Face Recognition with GPU Support、LightGuard、Quantum‑Safe Code Auditor |
| 3 | **AI‑驱动的渗透测试与安全评估** | AutoEG、AutoMIA、VibeGuard、Obfuscating Code Vulnerabilities against Static Analysis in JavaScript Code |
| 4 | **多智能体/系统治理与安全** | Multi‑Agent LLM Governance for Safe Two‑Timescale Reinforcement Learning in SDN‑IoT Defense、Do Phone‑Use Agents Respect Your Privacy? |
| 5 | **差分隐私计数与统计保真** | Preserving Target Distributions With Differentially Private Count Mechanisms |
| 6 | **新兴风险域** | Safety, Security, and Cognitive Risks in World Models、Cooking Up Risks: Benchmarking and Reducing Food Safety Risks in Large Language Models、Automated Generation of Cybersecurity Exercise Scenarios |

> **整体趋势**：2026 年在 cs.CR 版块出现了 **“安全‑AI 融合”** 的强烈聚焦。研究者不仅在传统密码学、隐私检索层面继续提升效率和可部署性，还把 **LLM/生成式模型的安全隐患**（数值篡改、指令泄露、模型合并后安全失效、prompt 注入、jailbreak）提升为独立的研究子领域。与此同时，**自动化渗透/评估工具**（AutoEG、AutoMIA）以及 **多智能体治理框架**（LLM‑治理 + 两层次 RL）正快速从概念走向可实测的原型系统。

下面按方向展开，逐篇说明核心贡献、技术亮点、实验对象及潜在影响。

---

## 二、生成式 AI（RAG、LLM）安全与对抗

### 1. RAGShield：政府 RAG 系统的数值篡改检测  
- **核心问题**：现有基于向量嵌入的 Retrieval‑Augmented Generation（RAG）防御对数值微调毫无感知。实验显示，税额改动 $50{,}000 仍保持 0.9998 的余弦相似度，导致 **“盲点”**（平均灵敏度差 1 459 倍）。  
- **技术方案**：  
  1. **模式‑驱动的数值抽取**：正则/规则引擎捕获美元、百分比等实体。  
  2. **两轮上下文传播**：将抽取的数值与其所属实体（如 IRS 表格、税法条目）关联，实体检测率 99.8%（2 742 条真实 IRS 文本）。  
  3. **跨源注册表核对**：利用同源语料自动构建的“价值登记簿”。  
  4. **时间追踪器**：捕捉不符合官方更新时间表的价值突变。  
- **实验结果**：在 430 条基于真实 IRS 内容的攻击样本中 **100% 检出**（ASR 0.0%，95% CI [0%, 1%]），而传统嵌入防御漏报 79‑90%。  
- **意义**：首次在政府文档级别展示数值篡改的 **价值层面防御**，为税务、福利等关键公共服务提供可部署的安全网。

### 2. TrojanMerge：LLM 融合过程中的潜在后门  
- **核心问题**：模型合并（Model Merging）被视为免训练提升功能的捷径，却可能在合并后产生 **“安全对齐失效”**。  
- **攻击思路**：  
  - 在源模型中植入 **“潜在恶意分量”**，对外表现仍保持安全分数（方向一致性约束）和能力（Frobenius 对齐约束），但 **合并时会产生预计算的攻击向量**。  
- **实验范围**：9 种 LLM，跨 3 大模型族（未指明具体族），覆盖多种合并算法和超参数配置。  
- **结果**：合并后模型的有害响应率显著提升，而单独的源模型安全评分与未改模型不区分。  
- **启示**：模型融合需 **安全感知的合并协议**，并可能促使出现 “安全‑合并管线” 检测工具。

### 3. 系统指令安全评估框架（Automated Framework to Evaluate and Harden LLM System Instructions）  
- **目标**：检测 **系统指令（System Instructions）** 在被重新包装为序列化/结构化输出时的泄露风险。  
- **方法**：对四种主流模型的 46 条已验证指令进行 **编码攻击**（即让模型在不直接回答的前提下返回指令的结构化表示）。  
- **发现**：结构化序列化攻击成功率 > 0.7，远高于直接拒绝的预期。  
- **缓解**：使用 **单次指令重塑**（one‑shot instruction reshaping）结合 Chain‑of‑Thought 推理模型，可显著降低成功率，且无需重新训练模型。  

### 4. AgentWatcher：基于规则的 Prompt Injection 监控  
- **难点**：长上下文导致的注入检测失效、缺乏可解释规则。  
- **创新**：  
  1. **因果归因**：把 LLM 输出归因到少量关键上下文段，限定检测范围。  
  2. **规则引擎 + 监控 LLM**：先定义“注入”规则，再让监控模型依据规则进行显式推理，提升解释性。  
- **评测**：在工具使用型代理基准和长上下文理解数据集上保持高检测率且不牺牲任务效用。  

### 5. SelfGrader：基于锚定 token‑level logits 的 Jailbreak 检测  
- **思路**：把安全评分转化为 **数值量化**（映射至 0‑9 等 NT token），直接读取内部 logits 而不是生成完整文本。  
- **技术细节**：  
  - **PAC‑指导的 ICL 锚点示例**，确保 logits 与安全 Rubric 对齐。  
  - **双视角打分**（恶意性 + 良性性），兼顾鲁棒性与低误报。  
- **实验**：覆盖多种 jailbreak 基准、适配多模型，显示 **低延迟、低内存占用** 且保持竞争的检测性能。  

### 6. FoodGuardBench 与 FoodGuard‑4B（食品安全 LLM 基准与防护）  
- **领域**：食品安全。构建 3 339 条遵循 FDA 指南的查询，形成 **FoodGuardBench**。  
- **漏洞**：现有 LLM 与通用 guardrail 在 **食品相关** 的 jailbreak 上防御薄弱；攻击成功后模型往往给出 **可操作的有害指令**。  
- **对策**：训练 **FoodGuard‑4B**（4 B 参数）专门的防护模型，对食品场景的恶意输入进行过滤。  

> **趋势解读**：本年度关于 LLM 安全的研究已从 **“检测输入攻击”**（AgentWatcher、SelfGrader）扩展到 **“检测模型内部风险”**（TrojanMerge、系统指令泄露）以及 **“任务域特化安全”**（FoodGuard）。对 **数值精准性**（RAGShield）和 **系统指令机密性** 的关注表明生成式 AI 在政府、金融、医疗等高风险领域的部署正面临更细粒度的合规需求。

---

## 三、加密与隐私‑保密检索

### 1. Efficient DPF‑based Error‑Detecting IT‑PIR Over Rings  
- **背景**：Authenticated Private Information Retrieval（APIR）使用 **分布式点函数（DPF）** 在信息论安全设定下实现 sub‑polynomial 复杂度。但只能在 **质数阶** 有限域上工作，导致 **密钥规模膨胀**，双钥设计也产生不必要的通信开销。  
- **贡献**：  
  1. 引入 **质数幂环（prime‑power ring）** 上的 **信息论 DPF（itDPF）**，突破了 APIR 对质数阶的限制。  
  2. 单‑itDPF‑key 设计 **去除双钥**，将查询侧通信量削减约 **50%**。  
- **意义**：为大规模、后量子安全的分布式存储提供更轻量、可伸缩的 **ED‑PIR** 方案。

### 2. Lightweight, Practical Encrypted Face Recognition with GPU Support  
- **任务**：在 **客户端‑服务器** 场景下，对 **人脸特征向量** 进行同态加密相似度搜索。  
- **主要改进**：  
  - **BSGS‑Diagonal**：基于 Baby‑Step Giant‑Step 的对角化技术，显著压缩 **旋转密钥集合**（91% 减少），客户机内存下降约 14 GB，整体 RAM 从 >30 GB 降至 <10 GB（针对 1M 条库）。  
  - **GPU‑融合内核**：在 OpenFHE/FIDESlib 基础上，实现 **CKKS 级别的矩阵运算融合**，避免频繁 CPU‑GPU 数据搬迁。  
- **性能**：GPU 版在 32 K 条库上实现 **子秒** 级加密比对，速度提升 9‑21 倍。  
- **影响**：将 **全同态加密** 人脸识别从实验室逼近实际产品部署，尤其适用于 **资源受限的终端**（如移动端、物联网摄像头）。

### 3. LightGuard：利用 LiFi 实现 WiFi 密钥安全启动  
- **问题**：WiFi RF 信道易被窃听，密钥在无线传播时易泄漏。  
- **方案**：双链路架构——**LiFi（光通信）** 负责 **会话密钥协商**，随后将密钥注入 WiFi 接口，确保加密材料不经过开放的 RF。  
- **实现**：使用市售 WiFi 网卡 + 自研 LiFi 前端，原型已验证可在真实局域网环境中运行。  
- **价值**：为高安全需求的企业或工业环境提供 **物理层隔离** 的密钥分发手段，可与现有 WiFi 生态兼容。

### 4. Quantum‑Safe Code Auditor  
- **动机**：在量子计算威胁（Shor、Grover）背景下，大量遗留代码仍使用 **经典加密原语**。缺乏自动化工具进行 **量子风险清点**。  
- **系统组成**：  
  1. **正则检测**：覆盖 15 类易受量子攻击的原语（RSA、ECDSA、ECDH、Diffie‑Hellman 等）。  
  2. **LLM‑辅助手段**：对检测到的实例进行上下文理解，分类使用场景并估计风险严重程度。  
  3. **量子风险评分**：基于 Qiskit 2.x 实现的 **Variational Quantum Eigensolver（VQE）**，结合 **量子位成本** 进行优先级排序。  
- **实验**：在 5 个开源库（总计 5 775 条发现）中抽样 602 条标注实例，取得 **71.98% 精确率、100% 召回率、F1=83.71%**。  
- **贡献**：首个将 **量子计算模型** 融入代码审计的开源框架，为组织迁移至 **后量子密码** 提供实用的风险图谱。

---

## 四、AI‑驱动的渗透测试与安全评估

### 1. AutoEG：针对黑盒 Web 应用的漏洞利用自动生成  
- **核心挑战**：① **精准触发** 已知漏洞的技术细节；② **适配多样化部署** 环境的 exploit。  
- **两阶段框架**：  
  1. **触发函数抽取**：从非结构化漏洞描述中提取触发逻辑并包装成可复用函数。  
  2. **迭代反馈优化**：利用目标应用的响应进行 **闭环强化**，逐步优化 exploit。  
- **评测规模**：104 种真实漏洞 × 29 种攻击目标 → 660 项任务、55 440 次尝试，平均成功率 **82.41%**（显著高于最佳基线 32.88%）。  
- **意义**：提供了 **可大规模部署的自动化漏洞验证平台**，弥补了现有渗透工具在 exploit 生成可靠性方面的空白。

### 2. AutoMIA：基于自我探索的成员推断攻击基线  
- **问题**：传统 Membership Inference Attack（MIA）靠手工特征，难以跨模型迁移。  
- **方法**：将 MIA 表述为 **agentic 自我探索**：在高层任务描述下，系统自动生成 logit‑level 攻击策略并通过闭环评估不断改进。实现了**策略抽象与执行分离**，因此对模型类型几乎不敏感。  
- **结果**：在多种大模型上均能够 **匹配或超越** 现有最先进基线，且无需人工特征工程。  

### 3. VibeGuard：针对 AI‑生成代码的安全门  
- **背景**：AI 辅助写代码（“vibe coding”）导致 **“源图泄露”**、包装配置错误、硬编码密钥等新型漏洞。  
- **五大检测点**：  
  1. **Artifact Hygiene**（产物清理）  
  2. **Packaging‑Configuration Drift**（包装配置漂移）  
  3. **Source‑Map Exposure**（源映射泄漏）  
  4. **Hardcoded Secrets**（硬编码密钥）  
  5. **Supply‑Chain Risk**（供应链风险）  
- **实验**：8 项合成项目（7 个含漏洞）在三种策略层级下均实现 **100% 召回、89.47% 精确、F1 ≈ 94.44%**，并给出明确的 **pass/fail** 判定。  
- **价值**：为采用 AI 代码生成的团队提供 **防御深度** 的发布前安全栅栏。

### 4. Obfuscating Code Vulnerabilities against Static Analysis in JavaScript Code  
- **关注点**：攻击者利用 **JavaScript 代码混淆** 逃避 SAST（Static Application Security Testing）检测。  
- **实验设计**：  
  - **两阶段**：先在 16
