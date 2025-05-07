# 2025-05-06 · cs.CR · Part 1/1

> 论文数：19 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑05‑06 cs.CR（计算与信息安全）每日研究动态报告**  
（共 19 篇论文，全部标题、摘要已全文呈现，以下内容严格基于摘要，未出现的信息不做推断。）

---

## Ⅰ. 当日热点方向概览

| 方向 | 主要议题 | 代表论文（编号） |
|------|----------|-------------------|
| **LLM（大语言模型）在安全领域的双刃剑** | - LLM 用于取证、威胁情报抽取、自动化安全决策、人与 AI 的协同<br>- 同时暴露出后门、语言触发式攻击等新型风险 | 1、3、4、5、7、11、13 |
| **对抗样本 / 后门防御** | - 生成对抗样本提升 IDS 检测能力<br>- 基于混沌理论或声学特征的后门检测<br>- 语言触发的跨语言后门 | 2、6、10、11、18 |
| **自动化漏洞发现与程序分析** | - 利用 LLM 生成目标程序输入的定向灰盒模糊测试<br>- 用路径覆盖逼近的路径优先技术提升符号执行效率 | 8、12 |
| **网络威胁情报（CTI）与信息操纵** | - 通过 LLM 抽取高层语义指标来追踪假新闻 / 虚假情报宣传<br>- 针对 CTI 报告的攻击技术识别 | 3、7 |
| **隐私保护与差分隐私** | - 对网络同配性（assortativity）系数的 DP 计算，实现度数信息的隐私化 | 14 |
| **云计算中的 AI 驱动安全** | - AI 预测分析、行为检测、AI‑推动的加密等在云安全的落地 | 16 |
| **可信执行环境（TEE）回滚防御** | - 通过磁盘一致性恢复实现对所有应用的自动回滚防御 | 17 |
| **后量子密码学** | - 代码基（McEliece）与格基（NTRU）两大候选方案的安全性分析 | 19 |
| **人机协同与可解释安全** | - 人类与 LLM 的交互对安全决策的提升及信任机制研究 | 5、13 |

> **总体趋势**：LLM 正从“辅助工具”快速转向安全防护的**核心组件**，但伴随出现 **语言层面的后门、提示注入** 等新型攻击；同一时间，**对抗样本生成、混沌特征检测**等传统防御思路也在向更细粒度、跨模态方向发展；**自动化漏洞挖掘**借助 LLM 进行代码生成和路径引导，实现了显著的效率提升；在 **隐私与合规** 方面，差分隐私首次被系统化用于网络结构属性的安全计量；**可信执行环境**的回滚防御实现了“一键式”安全保障。所有这些趋势指向一个共同目标——**在高度动态、跨域的网络空间中，实现“可解释、可审计、可自适应”的安全系统**。

---

## Ⅱ. 代表性工作深度拆解

### 1. LLM 在数字取证、威胁情报与安全决策中的应用  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|----------|-----------|
| **1** | *Towards a standardized methodology and dataset for evaluating LLM‑based digital forensic timeline analysis* | 提出 **标准化评估框架** 与 **公开数据集**，专门用于衡量 LLM 在取证时间线生成任务中的表现。 | 采用 **BLEU / ROUGE** 作为量化指标；构建了 **ground‑truth 时间线** 与 **LLM 生成时间线** 的对应机制。 | 以 **ChatGPT** 为案例，验证了该框架能捕捉生成质量差异，并讨论了 LLM 在取证中的局限性。 |
| **3** | *Towards Effective Identification of Attack Techniques in Cyber Threat Intelligence Reports using Large Language Models* | 解决 **CTI 报告中 ATT&CK 技术抽取** 的类不平衡、过拟合等问题。 | 两步流水线：① **LLM 摘要** → 将长报告浓缩；② **SciBERT 再训练**（在 LLM 生成的增广数据上）进行技术标签分类。 | 在公开 CTI 数据集上 F1 提升显著，多个技术的 F1 超 0.90。 |
| **4** | *An LLM‑based Self‑Evolving Security Framework for 6G Space‑Air‑Ground Integrated Networks* | 为 **6G SAGIN** 提出端到端的 **自演化安全框架**。 | - **LLM‑6GNG**：基于 **Chain‑of‑Thought (CoT)** 推理与 **多代理** 解析多维威胁信息。<br>- **6G‑INST**：利用 **自演化机制** 动态更新 LLM 参数以适应未知威胁。 | 在 **ns‑3 + OpenAirInterface + SDR** 原型上，三项基准测试显示安全策略保持高准确率，对未知攻击仍具鲁棒性。 |
| **5** | *Bridging Expertise Gaps: The Role of LLMs in Human‑AI Collaboration for Cybersecurity* | 首次通过 **混合实验**（58 名受试者）评估 LLM 在 **钓鱼邮件检测** 与 **入侵检测** 两种任务中的协同增益。 | - 记录 **LLM 语言风格（确定性、解释方式、语气）** 对用户信任的影响。<br>- 观察 **学习效应**：实验后用户独立表现提升。 | 合作情况下误报/漏报显著下降；用户在高复杂度任务中更倾向于 **分析性提问** 并依赖 LLM 反馈。提供了 **可解释、适应性、可信** 的交互设计指引。 |
| **7** | *Elevating Cyber Threat Intelligence against Disinformation Campaigns with LLM‑based Concept Extraction and the FakeCTI Dataset* | 引入 **概念层级 CTI**（而非低层指标）来对付假新闻驱动的攻击宣传。 | - 使用 LLM 抽取 **语义实体‑关系结构**；<br>- 发布 **FakeCTI** 数据集（首个将假新闻 ↔ 威胁行动 ↔ 攻击者关联的资源）。 | 对比传统 NLP 与 **fine‑tuned LLM**，后者在概念抽取任务上表现显著提升，展示了 **语义层面 CTI** 的可扩展性。 |
| **11** | *BadLingual: A Novel Lingual‑Backdoor Attack against Large Language Models* | 揭示 **语言本身作为触发词** 的后门攻击，能够在任意下游任务中输出 **仇恨/歧视言论**。 | - 基线：通过翻译注入触发语言的 **数据中毒**。<br>- **BadLingual**：采用 **PPL‑constrained Greedy Coordinate Gradient (PGCG)** 进行对抗训练，提升跨任务通用性。 | 基线在指定任务上 ASR>90%；任务无关时 ASR 仅 37.61%；BadLingual 将 ASR 提升至 **约 74%**（相对提升 37.35%），证明了 **跨语言、跨任务后门** 的可行性。 |
| **13** | *LlamaFirewall: An open source guardrail system for building secure AI agents* | 提供 **LLM Agent** 的 **实时防护框架**，解决 **提示注入、目标错位、危险代码生成** 三类风险。 | - **PromptGuard 2**：通用 jailbreak 检测器，达到 SOTA 表现。<br>- **Agent Alignment Checks**：链式思考审计，捕获间接注入。<br>- **CodeShield**：在线静态分析引擎，阻止危险代码。<br>- 支持 **正则表达式或 LLM Prompt** 快速定制。 | 开源实现，已在多个开源 AI Agent 项目中集成，表现出在 **安全策略执行** 与 **性能开销** 之间的良好平衡。 |

> **共性**：这些工作均以 **LLM 为核心**，围绕 **信息抽取、决策生成、交互安全** 三大任务展开；方法上结合 **链式思考 (CoT)、多模态/多代理推理、微调/增广数据**，并通过 **公开数据集 + 原型实现** 验证有效性。  
> **差异**：① 取证方向侧重 **评估指标标准化**（论文 1）。② CTI 报告抽取聚焦 **技术标签**（论文 3）。③ 6G SAGIN 采用 **自演化更新机制**（论文 4）。④ 人机协同实验强调 **用户信任与学习效应**（论文 5）。⑤ 语义 CTI 关注 **概念层面**（论文 7）。⑥ 论文 11 与 13 则分别从 **攻击面** 与 **防御面** 讨论 LLM 的安全边界。

### 2. 对抗样本、后门检测与防御技术  

| 编号 | 论文标题 | 关键创新 | 方法要点 | 实验结论 |
|------|----------|----------|----------|----------|
| **2** | *Adversarial Sample Generation for Anomaly Detection in Industrial Control Systems* | 首次在 **ICS** 场景使用 **Jacobian Saliency Map Attack (JSMA)** 生成对抗样本，验证其对实际 IDS 的提升。 | - 生成对抗样本后 **再训练** IDS → 在 **SWaT** 测试平台上对未知真实攻击的检测率达 **95%**。 | 证明对抗样本可提升 IDS 泛化，且方法具 **可扩展性**。 |
| **6** | *A Chaos Driven Metric for Backdoor Attack Detection* | 融合 **混沌理论** 与 **流形学习**，提出 **Precision Matrix Dependency Score (PDS)** 用于区分 **中毒 vs. 正常** 样本。 | - 基于 **Neurochaos** 特征的 **条件方差** 计算 PDS；在多数据集上验证区分能力。 | PDS 能显著分辨后门数据，提供 **无监督** 的后门检测思路。 |
| **10** | *Mitigating Backdoor Triggered and Targeted Data Poisoning Attacks in Voice Authentication Systems* | 统一防御 **声音背门 (BTA)** 与 **目标数据投毒 (TDPA)**，无需模型重训练。 | - **PBSM**：频率聚焦检测，捕获 **音调升高、声音遮蔽** 等微弱触发；<br>- 后接 **CNN** 检测 TDPA。 | 在多基准数据集上，攻击成功率降至 **5‑15%**，TDPA 召回率高达 **95%**。 |
| **11**（同上） | *BadLingual* | 语言触发的 **跨语言后门**。 | - **PGCG** 对抗训练扩大触发决策边界。 | 在 6 项下游任务中，ASR 提升至 **约 74%**，展示了 **后门跨任务、跨语言** 的潜在危害。 |
| **18** | *MergeGuard: Efficient Thwarting of Trojan Attacks in Machine Learning Models* | **后训练** 合并层线性化技术，提升模型鲁棒性同时保持性能。 | - 对 **全连接层** 进行 **线性化 + 合并**，在 **Transformer** 上验证。 | 与常规 **微调** 方法相比，保持准确率的同时 **显著降低** Trojan 成功率。 |

> **趋势解读**：对抗样本生成已从 **网络流量** 向 **工业控制系统**、**声音信号** 延伸；**混沌特征**、**频率聚焦**、**层线性化** 等跨学科方法正成为后门检测的热点；**语言层面的后门**（BadLingual）提示我们未来需关注 **多语言、多模态** 的隐蔽触发机制。

### 3. 自动化漏洞发现与程序分析  

| 编号 | 论文标题 | 创新点 | 方法概述 | 实验结果 |
|------|----------|--------|----------|----------|
| **8** | *Directed Greybox Fuzzing via Large Language Model* | 用 **LLM** 将路径约束转化为 **代码生成** 任务，实现 **定向灰盒模糊测试**。 | - **HGFuzzer**：LLM 自动生成 **target harness** 与 **可达输入**；自定义 **target‑aware mutator** 降低随机性。 | 在 20 个真实漏洞上捕获 17 条，其中 11 条在 **1 分钟** 内触发，速度提升 **≥ 24.8×**；另外发现 9 条新漏洞（已获 CVE）。 |
| **12** | *Empc: Effective Path Prioritization for Symbolic Execution with Path Cover* | 引入 **最小路径覆盖 (MPC)** 作为路径优先依据，显著抑制 **路径爆炸**。 | - 计算 **多组 MPC**，仅在这些路径上进行符号执行；实现于 **KLEE** 上。 | 基准测试显示：基本块覆盖提升 **19.6%**，代码行覆盖提升 **24.4%**，相比 SOTA **cgs**；发现 **24** 条安全违规；内存占用降低 **最高 93.5%**。 |
| **15** | *Data‑Driven Falsification of Cyber‑Physical Systems* | 将 **CPS** 的 **对抗测试** 与 **DNN/Decision‑Tree** 结合，利用 **解释型树** 加速 **安全性反例** 搜索。 | - 搭建 **FlexiFal**：先训练 **DNN 或 Decision Tree** 代理模型；后利用 **DNN falsification tools** 与 **Tree‑guided** 算法搜索反例。 | 在 **ARCH‑COMP 2024** 基准中，Decision‑Tree 指导的 falsification 能快速发现多条难以捕获的违例。 |

> **共性**：这三篇均通过 **模型‑驱动**（LLM、DNN、Decision Tree） 把 **搜索空间压缩** 到 **高价值子集**，实现 **效率** 与 **发现率** 的双提升。  

### 4. 隐私、云安全与可信计算  

| 编号 | 论文标题 | 主要贡献 | 方法要点 | 关键结论 |
|------|----------|----------|----------|----------|
| **14** | *Differential Privacy for Network Assortativity* | 首次为 **网络同配性系数** 设计 **DP 计算**，实现敏感度（度）信息的隐私保护。 | - 提出三种 DP 算法：**Local _ru**（基于 LDP）、**Shuffle _ru**（Shuffle DP）、**Decentral _ru**（DDP）。<br>- 给出 **无偏估计** 证明。 | 实验表明 **Shuffle _ru** MSE 最低，随后 **Decentral _ru**，**Local _ru** 最差；三者适用于不同的 *信任/可见性* 场景。 |
| **16** | *AI‑Driven Security in Cloud Computing: Enhancing Threat Detection, Automated Response, and Cyber Resilience*
