# 2026-05-18 · cs.CR · Part 1/1

> 论文数：25 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2026‑05‑18 cs.CR 研究动态报告  
**时间范围**：2026‑05‑18 当日所有 cs.CR（计算与密码学）归档论文（共 25 篇）  
**报告目标**：梳理当日的技术热点，提炼每篇工作的核心贡献与实验支撑，并为非专业读者提供可理解的背景说明。所有描述均严格依据摘要内容，未添加未出现的信息。

---

## 一、整体概览与热点划分  

| 方向 | 涉及篇数 | 代表性关键词 |
|------|----------|--------------|
| **LLM 与多模态模型安全** | 13 | Prompt‑injection、Jailbreak、RAG、工具访问控制、黑盒攻击、检测防御、攻击可解释性、记忆中毒 |
| **AI 硬件 / 边缘加速器安全** | 1 | Confused Deputy Attacks、AI Accelerator、CVE‑2025‑66425 |
| **机器学习在传统安全任务中的应用** | 4 | Phishing 检测、入侵检测 → 检测→响应、恶意软件 API 注入、联邦学习权重分配 |
| **后量子密码学部署实务** | 1 | TLS、Hybrid MLKEM、配置自动化 |
| **区块链 / Web3 安全治理** | 2 | 匿名可扩展声誉、Web2‑Web3 安全差距分析 |
| **选举审计与密码学分析工具** | 2 | Sublinear RLA、字符串学指纹 |
| **新模态攻击（音频、视觉）** | 2 | Acoustic‑Interference、Typographic 攻击 |
| **对抗生成与进化攻击方法** | 2 | Mode‑Connectivity Evolutionary Attack、Obsession Experience Poisoning |
| **系统层面观点** | 1 | Agent Security 是系统问题 |

> **核心趋势**  
1. **LLM‑安全成为主流**：从 **攻击**（Babel、DMN、Acoustic Interference、Typographic、API‑Injection等）到 **防御**（ESLD、MCP‑proxy、TRIAD、Prompt2Fingerprint、Benign Rewriting），几乎每篇论文都围绕 Prompt/Tool/Memory 的安全薄弱环节展开。  
2. **攻击评估更加“真实”**：LivePI、Typographic Attack、Acoustic Interference 等工作在真实环境或高保真仿真中验证，体现了从“实验室 → 生产”转向。  
3. **系统化防御思路崛起**：论文[22]提出将 Agent 视作不可信组件，配合“属性‑基访问控制”“多层防御”“持续安全监控”等系统原则，预示未来安全设计会从模型层上升到系统层。  
4. **跨模态威胁**：音频模型、视觉‑语言模型、图像‑语言模型的攻击表明 **多模态对齐** 是新弱点。  
5. **可操作化的后量子迁移**：第 3 篇展示了在真实金融网络中零改动部署 Hybrid‑PQC TLS 的完整流程，标志后量子部署已进入工程落地阶段。  
6. **去中心化与隐私治理**：DARTIC 与 Web2‑Web3 对比研究表明，在区块链/众包场景下，**匿名+可审计的声誉体系**开始具备可行的实现路径。  

下面分别对每个方向进行细致展开，逐篇说明贡献、方法要点、实验对象以及创新点。

---

## 二、热点方向详细解读  

### 2.1 LLM 与多模态模型安全（13 篇）

#### 2.1.1 攻击技术的最新进展  

| 编号 | 论文标题 | 关键攻击手法 | 创新点概述 |
|------|----------|--------------|----------|
| **[5] Babel** | “Jailbreaking Safety Attention via Obfuscation Distribution Optimized Sampling” | 利用注意力头分布稀疏的安全盲区，通过**分布式采样 + 迭代反馈**寻找高效文本混淆 | 将安全攻击建模为**数学优化问题**，在仅黑盒查询的前提下，将 **GPT‑4o 攻击成功率提升至 82.67%**，查询次数仅 40 次，显著高于传统模板攻击。 |
| **[9] Acoustic Interference Attack (AIA)** | “Weaponizing Acoustic Latent Semantic for Universal Jailbreak against Large Audio Language Models” | 通过**音频潜隐语义（ALS）**而非显式恶意内容，使 LALM 安全对齐失效 | **音频本体**（不含文字）即可触发安全失效；提供 **通用、指令中性** 的干扰音，让任何后续文本请求都能够绕过安全检查。 |
| **[13] Typographic Attacks** | “Typographic Attacks in Household Robot Manipulation” | 在真实场景放置**印刷文字贴纸**，利用 CLIP 的文字嵌入覆盖视觉语义 | 首次在 **完整感知‑规划‑执行** 管线中展示攻击效果；在 59 条实验中 **ASR≈68%**，且错误会在 3D 语义图中持续放大，导致机器人抓取错误对象。 |
| **[17] DMN** | “Compositional Framework for Jailbreaking Multimodal LLMs with Multi‑Image Inputs” | 结合**分布式指令、跨图像证据、数字链任务**的**多图像**攻击 | 在 GPT‑4o、Gemini‑2.5‑pro、Claude Sonnet 4 上 **成功率>90%**，突破单图像攻击的局限，展示 **多模态协同攻击面**。 |
| **[20] OEP** | “Poisoning Self‑Evolving LLM Agents via Locally Correct but Non‑Transferable Experiences” | 通过 **“局部正确、全局有害”** 的自生成经验诱导记忆错误 | 在无需系统提示或记忆库直接访问的低权限黑盒环境中，攻击成功率 **>50%**，对已有审计防御构成新威胁。 |
| **[21] TRIAD** | “Predictive Defense for Novel Multi‑Turn Multimodal Attacks” | 将对话视为**时间连续轨迹**，使用 **Mahalanobis 距离、拓扑加速度、Cox 生存模型** 进行实时风险预测 | 通过 **时间‑序列动力学** 捕捉跨轮次的微小漂移，提供 **数学上有界的失效时间** 估计。 |
| **[24] OBBR** | “Benign Projections via Rewriting Defend Against LLM Data Poisoning Attacks” | **开放式（open‑book）** 重写，把恶意训练样本投射到**良性提示空间** | 在 5 种已知后门攻击上提升安全性能 **≈51%**，且不降低模型自然语言能力。 |
| **[25] Latent Embedding Collapse** | “Geometric Limits of Transformer Defenses against Obfuscation Attacks” | 揭示 **多操作符混淆**（同形字、零宽字符、表情符）在嵌入空间与干净文本几乎重叠 | 即使分类器在 **near‑perfect** 识别上表现好，嵌入层的 **δ≈1.02** 说明防御仍有 **几何脆弱性**，提示评估应关注表示层而不是仅仅准确率。 |

**共性**：  
- **黑盒** 设定是主流（只需查询模型输出或生成文本），表明攻防研究逐渐脱离对模型内部权重的依赖。  
- **分布式/多模态** 思路（多图、多声、跨轮次）正在扩展攻击空间。  
- **可解释/几何分析**（Babel 的注意力模型、25 的嵌入崩塌、21 的轨迹动力学）成为评估安全性的关键手段。  

#### 2.1.2 防御技术的最新进展  

| 编号 | 论文标题 | 防御思路 | 关键创新 |
|------|----------|----------|----------|
| **[10] MCP‑Proxy** | “Architectural Enforcement via MCP Proxy for LLM Tool Access Control” | 在 **模型‑外层** 通过 **属性‑基访问控制 (ABAC)** 双层拦截（工具发现 + 调用） | 在 Qwen 2.5、Llama 3.1、Claude Haiku 三模型上实现 **0% 未授权调用率**，额外 **<50 ms** 延迟，显著优于仅靠 Prompt 限制的 **11‑18%** 改善。 |
| **[18] ESLD** | “External Surrogate Latent Defense: Faster, Stronger Prompt‑Injection Defense” | 直接读取守卫模型 **内部潜在表示** 而非最终输出，用 **外部代理层** 进行二次判定 | 提升检测 **准确率 +16.4%**，且 **3×** 加速，解决了多步骤 Agent 中的延迟瓶颈。 |
| **[11] Prompt2Fingerprint** | “Plug‑and‑Play LLM Fingerprinting via Text‑to‑Weight Generation” | 将指纹注入视作 **条件参数生成**，使用 **低秩增量** 直接映射文本 → 权重 | **一次前向即可完成指纹注入**，无需重复微调，极大降低部署成本，可用于**所有权追踪**与**防伪**。 |
| **[4] RAG‑Enhanced IDS Response** | “From Detection to Response: Deep Learning + Retrieval‑Augmented Generation” | 将 **检测结果** 与 **检索增强生成** 结合，产出 **引用式、结构化的缓解报告** | 在 CICIDS2018 与 UNSW‑NB15 上的检测准确率分别 **99.84% / 95.30%**，并通过 RAG 输出的报告在所有自动评估指标上优于裸 LLM 输出。 |
| **[19] MoCo‑EA** | “Exploiting Adversarial Mode Connectivity for Efficient Evolutionary Attacks” | 采用 **Bezier 曲线 crossover**，在 **模式连通性** 上做连续插值 | 实现 **更高的迁移性** 与 **更少查询**，显示进化攻击可以利用对抗空间的几何结构提升效率。 |
| **[22] Agent Security is a Systems Problem** | “系统层面视角” | 以 **操作系统/网络/形式化方法** 为原则，提出 **11 条系统安全原则** | 通过对 **11 起真实攻击案例** 的逆向分析，展示系统层防御可避免多数已知漏洞，提供宏观路线图。 |

**共性**：  
- **系统层面的强制**（MCP‑Proxy、ESLD）正逐步取代 “靠 Prompt 引导” 的松散做法。  
- **代理/元模型**（ESLD）和 **条件参数生成**（Prompt2Fingerprint）展示了 **模型外部** 的安全增强手段。  
- **解释性+检索**（RAG）把 **检测** 与 **响应** 自动化闭环，指向 **安全运营** 的下一步需求。  

#### 2.1.3 趋势与展望  

1. **从单轮 Prompt 防护转向多轮、跨模态轨迹监控**（TRIAD、DMN、LivePI）。  
2. **安全检测开始利用内部表征**（Babel、ESLD、Latent Collapse），意味着未来防御会更依赖 “看内部” 而非 “看输出”。  
3. **防御部署正向标准化**：MCP‑Proxy 演示了 **属性‑基、可配置的访问控制**；Prompt2Fingerprint 则提供 **可追溯的模型指纹** 解决身份伪造。  
4. **攻击成本仍在下降**：Babel 只需 40 次查询即可突破 GPT‑4o，表明 **黑盒梯度‑自由** 攻击已进入 “低成本、可规模化” 阶段，防御必须在 **查询层面** 设限（如速率限制、查询异常监测）。  

---

### 2.2 AI 硬件 / 边缘加速器安全（1 篇）

| 编号 | 论文标题 | 研究对象 | 关键发现 | 防御提议 |
|------|----------|----------|----------|----------|
| **[1] Speed Kills** | “Exploring Confused Deputy Attacks Through Edge AI Accelerators” | **AI Accelerator (AIA)**：TPU、GPU‑类硬件等边缘 AI 加速单元 | 在 7 种主流 AIA（Google、NVIDIA、Hailo 等）中 **6 种** 可被 **Confused Deputy Attack** 利用，影响 **>128 SOC**、**>1 亿设备**；漏洞已被分配 **CVE‑2025‑66425**。 | 提出 **按需验证防御**，在 Gem5‑salam 模拟器上实现 **约 15%** 运行时开销，展示了 **硬件层面轻量防御** 的可行性。 |

**解读**  
- **Confused Deputy**：硬件加速器不受操作系统的完整隔离，应用层可以误导它执行特权操作。  
- **安全影响**：由于 AI 加速器在边缘设备（手机、摄像头、车载）中普遍部署，此类攻击可能导致 **大规模信息泄露或系统破坏**。  
- **防御方向**：在硬件仿真层加入 **运行时验证**，在保持性能的前提下检测异常指令流。  

---

### 2.3 传统机器学习在安全检测中的应用（4 篇）

| 编号 | 论文标题 | 任务 | 方法亮点 | 实验结果 |
|------|----------|------|----------|----------|
| **[2] Explainable ML for Phishing Detection** | 多数据源（UCI、EvilGinx、Zphisher、AI‑生成） | 钓鱼 URL 分类 | 对比 **Logistic Regression, CatBoost, CNN, DistilBERT**；加入 **信息增益、SHAP、LIME** 解释；实现 **MCP‑based 实时部署** | 最高准确率 **DistilBERT 99.78%**；CatBoost 95.01%；LogReg 92.44% |
| **[4] From Detection to Response** | 入侵检测 + 自动化缓解报告 | 使用 **3 个二分类 DNN** + **RAG** 生成解释性以及操作性报告 | 在 CIC
