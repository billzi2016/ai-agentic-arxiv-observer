# 2024-10-22 · cs.CR · Part 1/1

> 论文数：19 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑10‑22 cs.CR（计算与语言学）每日研究动态报告**  
*共 19 篇论文（第 1/1 部分）*  

---

## 一、热点方向概览

| 主流研究主题 | 代表论文（篇号） | 研究动机/核心问题 |
|------------|----------------|-------------------|
| **数据隐私、版权审计与安全评估** | 1、4、6、7、10、12、17、18 | 随着大模型与大数据的普及，训练数据的版权、机密性以及发布模型后的信息泄露风险日益突出，需要系统化、可衡量且在真实部署环境下可用的审计与防护手段。 |
| **大型语言模型（LLM）/自主代理安全** | 3、11、12、15 | LLM 及其衍生的 ReAct、Web‑Agent 等自主系统在对话、代码生成、任务编排中表现强大，但也暴露出 Prompt 注入、阶段性决策缺乏安全审查、时序信息泄露等新型攻击面。 |
| **硬件与系统层微架构安全** | 2、9 | 微处理器的微架构泄漏（Timing、Speculative Execution）以及跨计算连续体（Edge → Cloud）的安全、可靠性需求，推动了更高效的模糊测试及统一的 Malware/硬件攻击检测框架。 |
| **区块链、智能合约与分布式金融安全** | 5、8、13、14、19 | 关注多方安全计算、密码学数据验证、合约误报削减、电话诈骗（Robocall）以及 DeFi 中的 Maximal Extractable Value（MEV）等关键威胁，体现了从底层协议到业务层面的全链路安全思考。 |

> **总体趋势**：隐私与安全的研究正从单一技术（如仅关注模型后门）向**端到端、跨层次**的系统化评估演进；同时，**形式化保障（DP、SMPC）与实证攻击（模糊测试、Timing）互为补充**，形成了理论‑实践闭环。

---

## 二、方向详解与代表性工作

### 2.1 数据隐私、版权审计与安全评估

| 论文编号 | 核心贡献 | 方法要点 | 实验/评估对象 | 应用场景 |
|--------|----------|----------|----------------|----------|
| **[1] SoK: Dataset Copyright Auditing in Machine Learning Systems** | 首次系统化整理 **侵入式** 与 **非侵入式** 两大类审计技术，提供详细表格、漏洞地图与未解决问题列表。 | - 侵入式：基于 **watermark injection**（像素、特征、模型权重等）<br>- 非侵入式：基于 **fingerprint**（统计特征、模型行为） | 综述 30+ 现有工具，结合真实机器学习流水线的部署视角进行有效性分析。 | 为企业、平台在发布模型前后提供版权合规审计基准。 |
| **[4] Publishing Neural Networks in Drug Discovery Might Compromise Training Data Privacy** | 首次在 **药物发现** 场景下，用 **membership inference attacks** 评估公开模型的隐私泄露。 | - 黑盒攻击，针对 **graph‑based** 表示与 **Message‑Passing Neural Networks (MPNN)**；<br>- 组合多种攻击提升成功率。 | 多个公开药物数据集（包括少数类高价值化合物）与多种网络结构（GCN、GAT、MLP）。 | 对制药公司、AI 药研平台的模型共享政策提供风险量化依据。 |
| **[6] On the Vulnerability of Text Sanitization** | 将 **理论最优重构攻击** 引入文本差分隐私 sanitization，提供 **ASR 上限** 作为基准。 | - 基于 Palamidessi 等人信息论框架，推导最优攻击的 **上界**；<br>- 实现两种实用攻击，显著提升 **ASR**（+46.4%）。 | SST‑2 语料库，ε = 4.0 隐私预算。 | 为文本数据发布（如社交媒体分析）提供更严格的隐私评估基准。 |
| **[7] Inferentially-Private Private Information** | 在 **Bayesian 对手** 模型下，提出 **inferential privacy** 概念并构造 **Blackwell‑optimal** 信息发布机制。 | - 利用 **几何特征化** 证明二元私有信息的最优发布结构；<br>- 编程求解一般二进制以上情形的最优机制。 | 合成实验验证信息增益与隐私泄露的权衡。 | 为统计报告、公共数据发布提供 **可解释的最优隐私-效用权衡**。 |
| **[10] PAPILLON: Privacy Preservation from Internet-based and Local Language Model Ensembles** | 提出 **Privacy‑Conscious Delegation** 任务：在保持本地模型质量的前提下，最大化对云端 LLM 的 **PII 隐蔽**。 | - 多阶段管线：**Prompt 优化 → 本地校验 → 仅在必要时调用 API**；<br>- 构建 **PUPA** 基准（含真实 PII）。 | 在 85.5% 查询保持高质量响应的同时，PII 泄露率降至 7.5%。 | 为企业内部助理、客服机器人提供 **本地‑云混合** 隐私保护方案。 |
| **[12] Remote Timing Attacks on Efficient Language Model Inference** | 揭示 **高效推理加速技术**（如 speculative sampling、parallel decoding）在网络层面的 **时序侧信道**。 | - 被动监听加密流量的 **响应时延差异**；<br>- 在开源模型上实现 **话题分类 90%+** 精度；对 OpenAI ChatGPT、Anthropic Claude 实验性区分具体消息/语言。<br>- 提出 **boosting 攻击** 实现 PII 恢复。 | 开源 LLM（Llama‑2/3）与商用云模型。 | 为 LLM 部署方提供 **时序防御** 指南；提醒用户对网络层加密的盲点。 |
| **[17] Formal Privacy Guarantees with Invariant Statistics** | 引入 **Semi‑DP** 框架，解决 **“输出 + 不可公开统计量”** 同时发布的隐私难题。 | - 重新定义 **相邻数据集** 为满足 **invariant** 的集合；<br>- 设计 **Gaussian** 与 **K‑norm** 机制适配 **秩亏感**（rank‑deficient）敏感度。 | 对 2020 US Census 的 **contingency table**（边际统计）进行案例分析，指出实际隐私强度弱于官方宣称。 | 为政府统计局、企业数据发布提供 **可验证的差分隐私** 方案。 |
| **[18] Privacy‑Computation trade‑offs in Private Repetition and Metaselection** | 给出 **私有重复** 与 **元选择**（metaselection）任务的 **下界**：在保持常数因子隐私开销时，失败概率只能 **多项式** 随计算开销下降。 | - 通过 **信息论下界** 与 **复杂度下界** 证明；<br>- 结合已有 **元选择** 算法，给出几乎匹配下界的 **上界**（计算‑隐私权衡）。 | 理论分析，配合实验对比已知算法（如 PATE‑Repeater）。 | 为 **DP 超参数调优**、**私有学习的高可靠性** 提供根本性极限指引。 |

**共性与差异**  
- **共性**：几乎所有工作均围绕 **隐私泄露的量化**（Attack‑Oriented）与 **防护机制的形式化或系统化**（Defense‑Oriented）展开，强调 **真实部署场景**（药物研制、云 LLM 调用、政府统计）以及 **跨模态（文本、图、模型行为）** 的攻击面。  
- **差异**：  
  - 1️⃣ 关注 **版权**（水印/指纹） vs. 4️⃣/6️⃣/7️⃣ 关注 **隐私泄露** 本身；  
  - 12️⃣ 侧重 **时序侧信道**（网络层），而 10️⃣ 则从 **系统架构**（本地‑云委托）出发；  
  - 17️⃣ 与 18️⃣ 提供 **形式化框架**（Semi‑DP、下界），在理论层面与 4️⃣/6️⃣ 的实验验证形成互补。

### 2.2 大型语言模型（LLM）与自主代理的安全攻击

| 论文编号 | 核心贡献 | 方法要点 | 实验对象 | 主要发现 |
|--------|----------|----------|----------|----------|
| **[3] Breaking ReAct Agents: Foot‑in‑the‑Door Attack Will Get You In** | 揭露 **ReAct** 代理的 **“Foot‑in‑the‑Door”**（一步步注入恶意指令）漏洞。 | - 通过 **无害计算**（如普通算术）诱导代理产生特定工具调用的 *thought*；<br>- 攻击后不再重新评估安全性。 | 基于 **OpenAI GPT‑4** 与公开 ReAct 代理实现的对话实验。 | 只要触发一次工具想法，随后 **恶意指令成功率显著提升**；提出 **Reflection 机制** 进行动态安全审查。 |
| **[11] Towards Automated Penetration Testing: Introducing LLM Benchmark, Analysis, and Improvements** | 构建 **LLM‑驱动渗透测试** 的公开基准 **PentestGPT**，系统评估 **GPT‑4o** 与 **Llama 3.1‑405B**。 | - 完整渗透测试流水线：**信息收集 → 漏洞枚举 → 利用 → 权限提升**；<br>- 通过 **自动评测脚本** 与 **人类审阅** 双重验证。 | 真实企业网络、CTF 环境共 10+ 场景。 | Llama 3.1 在 **枚举** 阶段略优于 GPT‑4o；但两者均 **未能实现全自动端到端渗透**，仍需显著人机协作。 |
| **[12] Remote Timing Attacks on Efficient Language Model Inference**（已在 2.1 中详述） | 侧信道攻击跨越 LLM 推理加速层，实现 **话题推断** 与 **PII 抽取**。 | 同上 | 同上 | 同上 |
| **[15] AdvAgent: Controllable Blackbox Red‑teaming on Web Agents** | 提出 **RL‑驱动的对抗 Prompt 生成器**，在 **黑盒** 环境下针对 **Web‑Agent**（基于 GPT‑4）实施红队攻击。 | - 使用 **强化学习**（PPO）训练 **Adversarial Prompter**，以 **成功率、隐蔽性** 为奖励；<br>- 通过 **feedback loop** 自动调优 Prompt。 | 5 类常见 Web 任务（信息抓取、表单填写、购物） | 在多数任务上 **攻击成功率 > 80%**，而现有 **Prompt 防御**（如系统提示过滤）仅降低 10% 左右的成功率。 |

**共性**：均表明 **LLM/Agent 的“思考链”**（Chain‑of‑Thought、Tool‑use）缺乏 **即时安全审计**，容易被**低成本的诱导**或**时序信息**攻击。  

**创新点对比**：

- **[3]** 与 **[15]** 都是 **Prompt Injection**，但 **[3]** 着重在 **思维层面**（tool 思想形成），**[15]** 在 **任务层面**（Web 交互）并使用 **RL** 自动生成攻击；
- **[11]** 把 **渗透测试** 全流程系统化，提供 **benchmark**，为后续的 **LLM‑安全基准** 打下基础；
- **[12]** 把 **时序攻击** 与 **LLM 加速技术** 关联，提示 **系统层**（网络/硬件）也是 LLM 隐私的薄弱环节。

### 2.3 硬件与系统层安全

| 论文编号 | 核心贡献 | 方法要点 | 实验平台 | 关键结果 |
|--------|----------|----------|----------|----------|
| **[2] BETA: Automated Black‑box Exploration for Timing Attacks in Processors** | 首个 **模糊测试 + 指令分类反馈** 的黑盒时序漏洞发现框架。 | - **Mutation‑directed fuzzer**：约束变异方向（opcode、operand、地址、执行级别）。<br>- **Coverage feedback** 基于 **指令分类**，剔除冗余测试用例，提升指令空间覆盖率。 | 四款 Intel/AMD x86 处理器（不同微架构） | 检测全部已知漏洞且 **额外发现 8 条新 timing 漏洞**；检测速度 **≥ 3×** 提升。 |
| **[9] Security and RAS in the Computing Continuum** | 综述 **Vitamin‑V** EU 项目在 **Malware + Hardware‑attack 检测** 以及 **RAS**（Reliability‑Availability‑Serviceability）方面的整体解决方案。 | - 多层次检测：边缘、雾、云的统一 Agent；<br>- RAS 设计：软硬件容错、可在线服务化。 | 项目原型在 **Edge‑AI 芯片** 与 **云端 HPC** 环境中部署 | 为 **跨连续体安全** 提供了 **统一框架** 与 **实用实现路线**，强调 **硬件可信**
