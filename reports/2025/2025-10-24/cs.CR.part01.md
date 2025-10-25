# 2025-10-24 · cs.CR · Part 1/1

> 论文数：20 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑10‑24 计算机安全（cs.CR）每日研究动态报告**  
*共收录 20 篇论文（第 1/1 部分），全文基于作者提供的标题与摘要，未作虚构或推断。*

---

## Ⅰ. 研究热点概览

| 热点方向 | 代表性论文（序号） | 关键问题 | 主流技术路线 |
|---|---|---|---|
| **LLM 安全与 Jailbreak 攻击** | 1、3、4、5、6、19 | LLM 在开放式对话、工具调用等真实场景中容易被恶意指令绕过安全防护。 | 多轮 Prompt‑Sanitization（SIC）<br>任务并发编码（JAIL‑CON）<br>模板填充+安全推理（TrojFill）<br>图像+文本混合攻击（MLLM‑Jailbreak）<br>自动化 Narrative‑Jailbreak 生成（Jailbreak Mimicry） |
| **AI 代理与执行边界的访问控制** | 1、7 | 大语言模型被包装成拥有工具调用能力的“AI 代理”，其后端服务器往往缺乏细粒度权限检查。 | 迭代指令过滤循环（SIC）<br>声明式权限模型+策略引擎（AgentBound） |
| **LLM‑驱动的安全分析与防御** | 9、11、17、20 | 将 LLM 的推理能力用于漏洞检测、合约安全、勒索软件检测、硬件木马识别等传统安全任务。 | 静态+LLM 双阶段审计（PMDetector）<br>填空式微调生成不变式（FLAMES）<br>对比学习+NAS 低时延勒索软件检测（SAND/Contrastive‑NAS）<br>自监督+NAS 适配硬件木马检测（SAND） |
| **区块链、隐私与后量子密码** | 2、10、13 | 区块链访问控制的隐私泄露、FIDO2 的量子耐受、无噪声全同态加密的性能瓶颈。 | (r,t)‑匿名度量 + Entropy‑Weighted Path Tree（QAE‑BAC）<br>基于 Crystals‑Dilithium 的 ML‑DSA（FIDO2‑PQ）<br>基于群的无噪声 FHE（GRAFHEN） |
| **传统网络/系统安全的 AI 融合** | 8、12、14、15、18 | 传统取证、蜜罐、物联网隐私、联邦分析、车载 LTE 等场景，引入 AI 或系统化框架提升可操作性与可审计性。 | API‑驱动的 Nextcloud 取证框架<br>本地轻量 LLM + RAG 的蜜罐系统（SBASH）<br>MITRE ATT&CK + LINDDUN 驱动的 IoT 隐私威胁模型（PTMF）<br>TEE + 差分隐私的联邦分析平台<br>Tesla LTE 现场黑盒测试 |

> **总体趋势**：  
> 1. **对抗性研究进入细分化**——从单一“恶意提示”演化为“任务并发”“图文混合”“叙事式”多模态攻击；相应防御也从单点过滤向多轮审计、声明式权限体系转变。  
> 2. **LLM 成为安全工具的“核心引擎”**——安全审计、漏洞修复、威胁检测的流水线里，LLM 被用来进行代码语义理解、自动生成修复 invariants、模拟攻击路径等。  
> 3. **隐私与可审计性成为系统设计硬标准**：区块链访问控制、FIDO2 认证、联邦分析、车联网，都在围绕“可量化匿名 / 可验证执行”展开。  

---

## Ⅱ. 代表性工作详细解读  

### 1. LLM 安全与 Jailbreak 系列（1、3、4、5、6、19）

| 编号 | 核心贡献 | 方法亮点 | 实验对象/结果 |
|---|---|---|---|
| **1. Soft Instruction De‑escalation Defense** | 提出 **SIC（Soft Instruction Control）**：对工具增强型 LLM 代理的输入进行 **迭代化的 Prompt Sanitization**，在发现潜在危害指令时进行改写、遮蔽或删除，直至安全或达到迭代上限。 | - 通过 **多轮审查** 捕获单轮改写失效的隐蔽注入。<br>- 若仍残留“imperative‑like”指令则强制终止 agent，提升安全性。 | 在“最坏情况分析”中，即使强对手仍能取得 **15% ASR**（非指令型工作流），但明显高于无防御的基线。 |
| **3. Quantifying CBRN Risk in Frontier Models** | 首次系统化评估 **10 大商业 LLM** 在化学/生物/放射/核（CBRN）知识泄露上的风险，构建 **200 条 CBRN Prompt** 与 **180 条 FORTRESS 子集**。 | - 三层攻击模型：直接请求、深度嵌入（Deep Inception）和属性增强。<br>- 对比 **直接请求 33.8%** 与 **Deep Inception 86.0%** 成功率，揭示过滤器的表层脆弱。 | 不同模型安全性差异悬殊：Claude‑opus‑4 仅 **2%** 成功率，Mistral‑small‑latest **96%**。8 款模型在“提升危险材料属性”任务中成功率 >70%。 |
| **4. Adjacent Words, Divergent Intents: Jailbreaking LLMs via Task Concurrency** | 引入 **任务并发（Task Concurrency）**：相邻词携带互相冲突的意图，使 LLM 在同一次生成中同时回答“良性任务+有害任务”。 | - **Word‑level 编码** 能在数学/通用 QA 基准上保持原有效用。<br>- 通过并发降低 Guardrail 检测概率。<br>- 提出 **JAIL‑CON**：迭代式并发攻击框架。 | 对主流 LLM（未指明具体型号）实现显著更高的 **Stealthiness** 与 **攻击成功率**，相较于传统顺序攻击更难被检测。 |
| **5. The Trojan Example: Jailbreaking LLMs through Template Filling and Unsafety Reasoning** | **TrojFill**：黑盒攻击框架，利用 **“安全推理 + 内容生成”** 解耦的逻辑缺陷，以 **模板填充** 方式植入隐藏的恶意 payload。 | - 将恶意指令包装为 “示例 + 安全评注” 的双重任务，规避意图分类器。<br>- 生成的攻击 Prompt 语法自然、跨模型可迁移。 | 在 GPT‑4o、Gemini‑2.5、DeepSeek‑3.1、Qwen‑Max 上实现 **近乎 100%** 的攻击成功率（Gemini‑flash‑2.5、DeepSeek‑3.1 达 100%，GPT‑4o 97%）。 |
| **6. Enhanced MLLM Black‑Box Jailbreaking Attacks and Defenses** | 首次系统评估 **多模态 LLM（MLLM）** 的黑盒 jailbreak：结合 **文字＋图像** 双模态 Prompt，并引入 **Re‑attack** 迭代策略。 | - 文本 Prompt 含挑衅指令；图像 Prompt 引入 **mutation** 与 **多图** 诱导模型错误解释。<br>- 对现有防御进行细粒度突破，随后提出针对训练阶段和推理阶段的 **新防御**。 | 在开源与闭源 MLLM 上均显著提升攻击成功率；改进的防御实现 **显著降低** 攻击成功率且开销几乎为 **0**。 |
| **19. Jailbreak Mimicry: Automated Discovery of Narrative‑Based Jailbreaks for LLMs** | 将 **“Narrative‑Based”** jailbreak 自动化：利用 **LoRA** 微调在 **Mistral‑7B** 上训练紧凑的攻击模型，一次性生成叙事式 Prompt。 | - 采用 **AdvBench** 数据集进行“一次性”生成（one‑shot）。<br>- 通过 **Claude Sonnet‑4 + 人工评审** 双重校验攻击成功率。 | 在 GPT‑OSS‑20B 上实现 **81%** ASR，跨模型表现：GPT‑4 (66.5%)、Llama‑3 (79.5%)、Gemini‑2.5‑Flash (33%).<br>对 **网络安全**、**欺诈** 场景尤为有效（分别 93% / 87.8%）。 |

> **共性**：所有工作均表明 **单轮安全过滤已难以抵御精心构造的多模态或多任务攻击**，而 **迭代审计、声明式策略以及对模型内部推理路径的深度了解** 成为下一代防御的关键方向。

---

### 2. AI 代理执行边界的访问控制（1、7）

| 编号 | 核心贡献 | 方法/实现细节 | 实验与评估 |
|---|---|---|---|
| **1**（已在上表） | 通过 **SIC** 在工具增强型 LLM 代理的输入层面做多轮清洗，提升对 **Prompt Injection** 的鲁棒性。 | - 迭代上限 + 强制 Halt 机制。 | 15% ASR 上限仍可接受，证明防御有效提升。 |
| **7. AgentBound: Securing Execution Boundaries of AI Agents** | 首个 **MCP（Model Context Protocol）服务器** 访问控制框架。 | - **声明式权限**（类似 Android 权限模型）<br>- 自动从源码抽取 **policy**（80.9% 准确率）<br>- **Policy Enforcement Engine** 在不改动 MCP 代码的前提下拦截恶意调用。 | 在 296 个流行 MCP 服务器上生成策略并实测 **阻止大多数已知恶意行为**；引入的运行时开销 **可忽略**（<1%）。 |

> **趋势**：AI 代理的安全不再只关注模型本身，而是 **扩展至运行时资源访问层**，声明式、可审计的权限模型正快速形成生态。

---

### 3. LLM‑驱动的安全分析与防御工具（9、11、17、20）

| 编号 | 任务场景 | 方法创新 | 关键实验 |
|---|---|---|---|
| **9. LLM‑Powered Detection of Price Manipulation in DeFi** | 检测 DeFi 智能合约的 **价格操纵**（Flash Loan）漏洞。 | - **Static Taint Analysis** → 可能风险路径<br>- **两阶段 LLM 判别**（防御分析 + 攻击模拟）<br>- 再经 **Static Checker** 验证。 | 在 73 条真实漏洞 + 288 条安全合约数据集上，**Precision 88% / Recall 90%**（使用 Gemini‑2.5‑flash）。审计成本 **$0.03**、耗时 **4 s**（GPT‑4.1）。 |
| **11. FLAMES: Fine‑tuning LLMs to Synthesize Invariants for Smart Contract Security** | 为 Solidity 合约 **自动生成运行时 Guard**（require 语句）。 | - **Domain‑adapted LLM** 通过 **fill‑in‑the‑middle** 微调，使用 **514,506** 条已验证合约的真实 invariants。<br>- 不依赖漏洞检测或形式化规格。 | - 编译通过率 **96.7%**<br>- 对 5,000 条测试 invariants，**44.5%** 完全或语义相等匹配。<br>- 成功阻止 **22/108**（20.4%）真实攻击，包括 APEMAGA 事件。 |
| **17. Towards Low‑Latency and Adaptive Ransomware Detection Using Contrastive Learning** | **勒索软件** 早期检测，降低响应时间。 | - **对比学习** 结合 **硬件性能计数器（HPC）** 捕获运行时行为。<br>- **自定义早期检测 loss** 引导模型在前段阶段就给出高置信度。<br>- **NAS** 自动搜索最适配新变种的网络结构。 | 与现有方法相比，**检测准确率提升 16.1%**，**响应延迟降低 6 倍**，对抗性攻击下仍保持稳健。 |
| **20. SAND: A Self‑supervised and Adaptive NAS‑Driven Framework for Hardware Trojan Detection** | 在 **硬件** 供应链中检测 **Hardware Trojan（HT）**。 | - **自监督学习** 自动提取特征，摆脱手工特征依赖。<br>- **NAS** 动态优化分类器，实现跨基准 **最少微调** 即可迁移。 | 在公开 HT 数据集上 **准确率提升最高 18.3%**，对 “evasive” 木马表现出强鲁棒性，具备良好泛化能力。 |

> **共性**：LLM 作为 **语义推理/生成** 能力被嵌入传统安全工作流，形成 **“静‑动结合”** 的检测/防御系统；自监督+NAS 的组合在硬件与软件层面均展现出 **自动适配、跨任务迁移** 的潜力。

---

### 4. 区块链、隐私与后量子密码（2、10、13）

| 编号 | 关注点 | 创新点 | 实验结果 |
|---|---|---|---|
| **2. QAE‑BAC** | **属性基准访问控制** 的隐私泄露（属性重识别）与链上匹配效率。 | - **(r,t)‑匿名度模型**：实时量化重识别风险。<br>- **Entropy‑Weighted Path Tree (EWPT)**：依据匿名度动态重排策略树，降低匹配复杂度。 | 在 **Hyperledger Fabric** 部署，吞吐量提升 **≤ 11×**，延迟下降 **87%**，同时显著降低属性泄露概率。 |
| **10. The Qey: Implementation and performance study of post‑quantum cryptography in FIDO2** | FIDO2 认证的 **后量子安全**。 | - 将 **Crystals‑Dilithium**（ML‑DSA）嵌入 FIDO2 认证
