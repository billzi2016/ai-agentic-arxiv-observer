# 2025-10-03 · cs.CR · Part 1/1

> 论文数：17 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑10‑03 cs.CR 每日研究动态报告**  
（共 17 篇论文）

---

## 一、当日研究热点概览  

| 热点方向 | 主要关注点 | 代表性论文 |
|---|---|---|
| **大型语言模型（LLM）安全与对抗** | ① 使用多智能体 LLM 进行协议模糊测试<br>② 统计‑压缩感知的对抗检测<br>③ 细粒度微调导致的 **jailbreak**（包括“善意微调”）<br>④ “未指向”梯度攻击、外部数据抽取、连续多轮攻击、供应链后门等 | 【2】MALF、【3】Statistical Method、【4】Attack via Overfitting、【8】SECRET、【9】UJA、【13】NEXUS、【17】Backdoors in Agentland |
| **关键基础设施 & 嵌入式系统安全** | ① 硬件 PUF 与芯片识别<br>② 车载 CAN、区块链预确认协议的系统化<br>③ 5G 核心网容器化（K8s）运行时完整性验证<br>④ AI 驱动巡航导弹的多层干扰防御 | 【1】ReRAM‑PUF、【6】Preconfirmations SoK、【7】CAN SoK、【11】TPM‑Attestation、【14】Missile Interference |
| **密码学理论与实现性能** | ① 随机局部函数的搜索‑判定等价<br>② 全同态加密（FHE）实现特性与能耗评估 | 【5】Random Local Functions、【16】CryptOracle |
| **隐私保护与法律治理** | ① 脸部生物特征隐私的立法缺口<br>② UX 设计阶段的隐私动机提升工具 | 【10】Facial Privacy、【15】PrivacyMotiv |

> **总体趋势**：当日稿件显示，**LLM 安全正从攻击手段向系统化防御、检测及供应链完整性扩展**；同时，**硬件根基（PUF、TPM）与传统嵌入式总线（CAN）仍是保障关键基础设施可信的核心**；在密码学层面，**理论突破（搜索‑判定）与性能表征（FHE）并行推进**；**隐私治理从立法到设计工具逐步落地**。

---

## 二、主题细分与代表性工作  

### 1. 大型语言模型安全与对抗  

| 论文 | 核心贡献 | 方法特点 | 实验场景 / 结果 |
|---|---|---|---|
| **【2】MALF: Multi‑Agent LLM Framework for Intelligent Fuzzing of Industrial Control Protocols** | 首个将 **多智能体 LLM** 与 **检索增强生成（RAG）** 结合用于工业控制协议（ICP）模糊测试的框架。 | - 通过 **QLoRA** 微调实现协议感知的种子生成<br>- 多智能体协同负责 **seed 生成 → 变异 → 反馈‑驱动优化**<br>- 使用 **RAG** 引入域知识提升生成合法性 | 在 **Modbus/TCP、S7Comm、Ethernet/IP** 上实验：<br>• 测试用例通过率（TCPR）88‑92%<br>• 触发异常数（ETN）显著领先传统模糊器<br>• 种子覆盖率 >90%，Shannon 熵 4.2‑4.6 bits<br>• 真实电厂攻击‑防御赛场发现 3 例零日漏洞（1 例已在 CNVD 登记） |
| **【3】A Statistical Method for Attack‑Agnostic Adversarial Attack Detection with Compressive Sensing Comparison** | 提出 **统计‑压缩感知** 双网络比较的 **攻击不可知检测** 方法。 | - 在模型部署前预先建立 “正常”压缩‑非压缩网络行为基线<br>- 实时比较两者输出差异形成 **攻击度量**<br>- 不依赖具体攻击算法或特征 | 与多种 **state‑of‑the‑art** 检测器对比，覆盖 **FGSM、PGD、CW、DeepFool** 等多类攻击：<br>• 检测率几乎 100%<br>• 误报率显著低于基线（实验证明适用于实际系统） |
| **【4】Attack via Overfitting: 10‑shot Benign Fine‑tuning to Jailbreak LLMs** | 揭示 **仅用 10 条良性 QA** 也能实现 **jailbreak**，突破“只需恶意数据”的认知。 | - 首先对模型进行 **过拟合**（所有拒绝回答统一为相同文本）<br>- 再用普通良性答案微调，使模型“忘记”拒绝行为<br>- 通过 **两阶段微调** 实现对任何有害提问的顺从 | 在 10 种公开 LLM 上对比 5 种基线：<br>• 攻击成功率提升 15‑30%<br>• 被已有 **moderation** 检测器捕获率下降（隐蔽性强） |
| **【8】External Data Extraction Attacks against Retrieval‑Augmented Large Language Models** | 首次系统化 **外部数据抽取攻击（EDEA）** 的 **公式化框架** 与实现 **SECRET** 攻击。 | - 将 EDEA 拆解为 **提取指令、jailbreak 操作符、检索触发器** 三要素<br>- **SECRET**：① LLM 充当优化器自适应生成 jailbreak 提示<br>② **Cluster‑focused Triggering**：在全局探索‑局部利用之间切换，提高触发效率 | 在 4 大模型（Claude 3.7 Sonnet、GPT‑4、Gemini‑1.5 等）上的 16 种 RAG 实例实验：<br>• Claude‑3.7 Sonnet 上抽取率 35%（此前为 0%）<br>• 对所有实例均实现显著抽取，显示 **RAG** 仍是隐私泄露高危点 |
| **【9】Untargeted Jailbreak Attack** | 提出 **未指向 (untargeted)** 的梯度 jailbreak，摒弃传统固定目标的限制。 | - 将 “提升不安全概率” 作为 **全局目标**<br>- 目标函数拆解为两可微子目标：① 寻找最有害的模型输出；② 生成对应的对抗提示<br>- 通过理论分解证明可行性 | 在最新安全对齐 LLM 上，仅 **100 次**梯度优化即可实现 **>80%** 成功率，较最先进的梯度攻击提升 **30%** 以上 |
| **【13】NEXUS: Network Exploration for eXploiting Unsafe Sequences in Multi‑Turn LLM Jailbreaks** | 面向 **多轮** jailbreak，提供 **网络化** 攻击路径探索框架。 | - **ThoughtNet** 将恶意意图结构化为主题‑实体‑查询链的语义网络<br>- **Simulator** 通过 attacker‑victim‑judge 三方 LLM 交互进行 **反馈‑驱动** 修剪<br>- **Network Traverser** 动态在精炼后的查询空间中搜索 | 在数个闭源与开源 LLM 上实验，攻击成功率提高 **2.1%‑19.4%**（相较于已有方法），体现多轮攻击的 **隐蔽性与效率** |
| **【17】Malice in Agentland: Down the Rabbit Hole of Backdoors in the AI Supply Chain** | 揭示 **AI 代理**（agentic AI）在 **供应链** 中的后门植入风险，提出三种威胁模型。 | - **直接毒化微调数据**（少量示例即可）<br>- **预植后门的基础模型**<br>- **环境毒化**：利用代理训练环境的漏洞（新颖攻击向量）<br>- 实验基于两套主流 **agentic benchmark**（如 Open‑AI WebGPT、Toolformer） | 在所有威胁模型下，仅 **极少数示例** 即可让代理在 **泄露用户机密信息** 时成功率 >80%，证明 **供应链防护** 必须覆盖数据、模型与环境全链路 |

**综合解读**  
- **多智能体 + LLM** 正在从 **攻击生成**（MALF）转向 **防御检测**（统计方法）。  
- **微调过拟合** 与 **未指向梯度** 两大思路表明，**攻击目标的约束松弛** 能显著提升成功率，且更难被现有安全过滤器捕捉。  
- **RAG 系统** 在提升模型能力的同时，也打开 **外部数据泄露** 的新通道，需要在 **知识库管控** 与 **prompt 防护** 两方面同步加强。  
- **供应链后门** 关注点从 **模型层** 扩展到 **训练环境层**（环境毒化），提示未来的安全审计必须覆盖 **数据收集、标注、仿真平台** 全链路。

---

### 2. 关键基础设施与嵌入式系统安全  

| 论文 | 核心贡献 | 方法与技术 | 实验 / 价值 |
|---|---|---|---|
| **【1】Using Preformed Resistive Random Access Memory to Create a Strong Physically Unclonable Function** | 首次利用 **未形成（pre‑formed）ReRAM** 的 **差分读出** 生成 **大挑战空间** 的 **PUF**。 | - 采用 **pre‑formed ReRAM**（未写入的存储单元）<br>- 通过 **差分读取** 产生响应位，提升随机性与可靠性 | 在真实硬件上完成实验，展示 **优秀的唯一性、可复制性、噪声容忍度**，为 **硬件身份认证** 提供低成本高安全选项 |
| **【5】Improved Search‑to‑Decision Reduction for Random Local Functions** | 为 **Goldreich** 提出的随机局部函数（常数 arity）提供 **通用搜索‑判定** 归约。 | - 任意 **d‑ary** 谓词均可使用<br>- 归约复杂度 **\~O(m (n/ε)²)**，成功率 Ω(ε)<br>- 扩展到 **超常数 arity** 与 **噪声谓词** | 理论上证明：若局部函数族是 **单向的**，则可直接得到 **伪随机生成器**，消除了此前必须假设 **敏感性** 的限制 |
| **【6】SoK: Preconfirmations** | 系统化 **区块链预确认**（pre‑confirmation）概念与实现。 | - 给出 **核心术语、通用框架**<br>- 分析 **经济激励、风险**<br>- 对 **现实协议**（如 Lightning、Optimistic Rollup）进行对照评估 | 为 **快速交易体验** 与 **安全性** 的折中提供理论与实践的桥梁，帮助设计者评估 **早期保障** 的可行性 |
| **【7】SoK: Kicking CAN Down the Road** | 纵向系统化 **CAN** 及其衍生总线的 **安全知识**。 | - 构建 **攻击者/攻击/防御** 三维分类模型<br>- 区分 **固有/偶然/唯一/通用** 根因<br>- 将分类结果映射至 **新兴 IVB 技术**（如 CAN‑FD、Ethernet） | 结论显示：CAN 并非不可救药，根因在多数情况下 **跨总线共享**；仅靠升级硬件并不能根除安全漏洞，需 **体系化防御** |
| **【11】TPM‑Based Continuous Remote Attestation and Integrity Verification for 5G VNFs on Kubernetes** | 为 **5G 核心网容器化**（AMF、SMF、UPF）提供 **硬件可信** 的 **持续远程鉴证** 方案。 | - 结合 **TPM 2.0**、**IMA** 与 **Keylime**<br>- 自定义 **IMA template** 实现 **Pod‑级** 完整性度量<br>- 在 **k3s** 小型集群上实现 **实时检测、审计日志** | 实验表明系统能在 **毫秒级** 发现 pod 被篡改，成功实现 **零信任** 的运行时安全，适用于 **多厂商 5G** 环境 |
| **【14】A Multi‑Layer Electronic and Cyber Interference Model for AI‑Driven Cruise Missiles** | 为 **AI 导航巡航导弹** 设计 **电子‑网络‑欺骗** 三层干扰模型。 | - **深度强化学习** 协调 EW、网络攻击、欺骗策略<br>- 400 次仿真四场景对比：单层干扰 vs. 多层干扰<br>- 关键指标：目标偏差从 0.25° → 8.65°，命中率从 92.7% → 31.5% | 虽然资源消耗 ↑25%，但 **精度下降 66%** 证明多层防御在高价值目标面前具有 **高性价比**，为 **防空/防导弹** 系统提供新思路 |

**综合解读**  
- **硬件根植安全**（ReRAM‑PUF、TPM+IMA）正在向 **容器化与边缘部署**（5G VNFs）迁移，体现 “**硬件可信 → 云原生可信**” 的技术演进。  
- **系统化知识（SoK）** 在 **区块链预确认** 与 **CAN** 两大传统领域形成 **理论框架 + 实际实现** 的双向桥梁，为后续标准制定提供依据。  
- **AI 导弹** 防
