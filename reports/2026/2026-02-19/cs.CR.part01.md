# 2026-02-19 · cs.CR · Part 1/1

> 论文数：17 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑02‑19 cs.CR 当日研究动态报告**  
（共 17 篇论文，全部基于摘要内容撰写，力求信息完整、层次分明，兼顾非专业读者的可读性）

---

## Ⅰ. 当日热点方向概览

| 方向 | 论文数量 | 主要研究问题 |
|------|----------|--------------|
| **可验证推理 / 零知识证明的跨模态融合** | 5 (1, 3, 6, 10, 12) | 如何在不显著增加计算成本的前提下，对大模型推理、密码协议或时序安全协议给出形式化、可验证的保证；探讨零知识证明在量子随机预言模型（QROM）及高误差 regime 下的安全性。 |
| **大语言模型（LLM）安全与防御新范式** | 5 (4, 5, 11, 14, 17) | 评估 LLM 在嵌入式系统、跨组织数据共享、渗透测试、比特翻转攻击、间接提示注入等场景的安全风险；提出针对性防御框架或攻击手法。 |
| **隐私审计与差分隐私实现** | 1 (7) | 开发可观测内部状态的灰盒审计方法，系统性发现开源 DP 库中的实现错误。 |
| **区块链与金融安全** | 3 (9, 13, 15) | 设计更高效的币选算法、揭示跨链桥流动性枯竭攻击、构建基于行为特征的稳定币 AML 检测模型。 |
| **网络威胁情报（CTI）生态系统分析** | 1 (8) | 使用 LLM 自动化管线对两千年开放 CTI 报告进行结构化，探索情报供应商的碎片化与重叠度。 |
| **基础理论与新密码结构** | 2 (2, 16) | 将 Grothendieck 拓扑与层论引入密码学安全的几何化描述；提出高容量 Sponge‑Based AEAD 密码 **Symfrog‑512**。 |

---

## Ⅱ. 方向一：可验证推理 & 零知识证明的跨模态融合

### 1. 共同点概述
- **目标一致**：在实际系统（大模型推理、协议执行、时序安全）中提供 **可验证** 的计算结果，以防止服务提供方的欺诈或实现缺陷。  
- **方法趋势**：利用 **零知识证明（ZKP）**、**lookup arguments**、**SMT‑based bounded model checking** 等形式化工具，兼顾 **计算效率** 与 **证明简洁性**。  
- **实验对象**：既有 **ONNX** 表示的机器学习模型（分类、嵌入、小语言模型），也有 **密码协议**（Fischlin Transform、Timed Security Protocols），以及 **抽象的 NP** 零知识协议。

### 2. 代表性工作细节

| 论文 | 创新点 | 方法/协议 | 关键实验/评估 |
|------|-------|-----------|---------------|
| **[1] Privacy‑Preserving Mechanisms Enable Cheap Verifiable Inference of LLMs** | 首次指出 **隐私保护推理** 与 **可验证推理** 本质上可以共用同一底层机制；提出两种只需增加 **极少 token** 的协议，几乎不影响下游性能。 | 基于 **private LLM inference**（如加密推理、隐私‑MPK）实现 **verification**，与传统 ZKP 相比 10‑100 倍更快。 | 在数个公开 LLM（如 Llama‑2、Qwen）上对比 ZKP‑based 方案，证明运行时间显著下降，且验证成本仅为额外几 token。 |
| **[3] Security of the Fischlin Transform in Quantum Random Oracle Model** | 在 **QROM** 中首次证明 **Fischlin Transform** 的 **straight‑line extractability**，填补量子后安全的空白。 | 采用 **compressed oracle**、**tail bounds**、**quantum union bound** 等技术构造提取器。 | 与 Pass' Transform 对比，证明大小更小且在量子安全模型下仍保持可提取性；提供理论证明而非实验实现。 |
| **[6] Jolt Atlas: Verifiable Inference via Lookup Arguments in Zero Knowledge** | 将 **Jolt**（原用于通用 ZKP）迁移到 **ONNX** 张量操作，采用 **lookup‑centric sum‑check** 直接验证机器学习推理。 | **Lookup arguments** + **Neural Teleportation**（压缩查找表） + **BlindFold**（实现零知识） | 在 **分类、嵌入、自动推理、小语言模型** 四类任务上实现 **streaming**（内存受限）证明，证明时间在秒级，可在移动设备上运行。 |
| **[10] BMC4TimeSec: Verification Of Timed Security Protocols** | 首个基于 **SMT‑bounded model checking** 的 **Timed Interpreted Systems / Timed Interleaved Interpreted Systems** 框架，针对 **Timed Security Protocols (TSP)** 进行全自动验证。 | 将 **TIS/TIIS** 的时延、生命周期等行为映射为 **SMT 约束**，并用 **知识自动机** 追踪参与者（包括攻击者）的知识演化。 | 开源实现（GitHub）并提供视频演示；已在若干经典 TSP（如 Needham‑Schroeder‑Timed）上验证安全属性。 |
| **[12] Non‑Trivial Zero‑Knowledge Implies One‑Way Functions** | 在 **高误差 regime**（$\epsilon_{zk} + \sqrt{\epsilon_{s}} \ge 1$）下证明 **非平凡 ZK**（完整性+声誉+零知误差之和 < 1）蕴含 **单向函数**（OWF），扩展了此前仅在低误差下的结果。 | 通过 **错误累加技术** 与 **交互式/非交互式 ZK** 的 **放大** 与 **转换**，在 **NP \not\subseteq ioP/poly** 假设下建立等价。 | 给出 **NIZK → OWF** 与 **公共币 ZK → OWF** 两条新路径，为构造 OWF 提供新的理论入口。 |

### 3. 新颖方法亮点
- **隐私→可验证的双向桥接**（[1]）展示了 **“隐私即可验证”** 的新思路，使得在资源受限的场景下（如边缘设备）实现低成本鉴证成为可能。  
- **Lookup‑centric zkML**（[6]）摆脱了传统 zkVM 的指令级模拟，直接针对 **张量运算** 设计专用证明，极大压缩了证明大小与算力需求。  
- **量子随机预言模型下的提取器**（[3]）提供了 **post‑quantum** 零知识的可实现路线，强调在量子攻击时代仍可保持 **straight‑line extractability**。  
- **时序协议的 SMT‑BMC**（[10]）将 **时延模型** 与 **知识演进** 统一到可求解的约束系统，为安全协议的 **自动化、可重复** 验证奠定了平台。  
- **高误差 ZK 与 OWF 的等价**（[12]）从 **复杂性理论** 视角拓宽了构造单向函数的可能性，提示未来可在 **更宽容的错误容忍度** 下设计高效 ZK 方案。

### 4. 发展趋势
- **跨模态可验证推理** 正在从 “加密推理 → 验证推理” 逐步演化为 **统一框架**（如 Jolt Atlas、Privacy‑Preserving Inference） 的 **端到端** 解决方案。  
- **量子安全** 研究进入 **协议层面**（Fischlin Transform），预计会有更多 **QROM‑compatible** 的 NIZK、签名方案出现。  
- **时序安全模型** 将更多融入 **SMT / BMC** 工具链，推动 **安全协议的形式化与自动化审计** 成为常规实践。  
- **错误容忍度** 的理论突破（[12]）可能促成 **更高效、低通信开销** 的 ZK 方案，尤其在 **区块链聚合侧链** 中的应用前景广阔。

---

## Ⅲ. 方向二：LLM 安全与防御新范式

### 1. 共性概述
- **攻击面多元**：从 **嵌入式系统物理安全** → **模型参数位翻转** → **提示注入** → **对话式数据共享**，整个 LLM 生态链条均出现安全缺陷。  
- **防御思路分层**：一类是 **系统层面的风险建模**（如嵌入式 AI）、另一类是 **模型/接口层的细粒度访问控制**（如 DAVE）、还有 **攻击者能力评估**（如 Excalibur 的任务难度评估）以及 **硬件层面的针对性攻击**（TFL）。  

### 2. 代表性工作细节

| 论文 | 主要贡献 | 方法/框架 | 实验/案例 |
|------|----------|-----------|-----------|
| **[4] What Breaks Embodied AI Security** | 首次系统性阐述 **embodiment‑induced系统级失配** 对安全的根本影响，提出四条关键洞见：① 语义正确 ≠ 物理安全；② 同一动作在不同状态下结果差异巨大；③ 误差在感知‑决策‑执行环路中放大；④ 安全不具备时间/层次可组合性。 | 通过 **survey** 方式归纳已有案例，定位 **系统层面风险**。 | 对 **自动驾驶、服务机器人、LLM‑驱动交互代理** 进行案例分析，指出仅靠模型防御不足。 |
| **[5] DAVE: A Policy‑Enforcing LLM Spokesperson** | 提出 **“LLM 发言人”** 架构，实现基于 **ODRL**（Open Digital Rights Language）使用策略的 **问答式数据共享**，并提出 **virtual redaction**（查询时隐蔽敏感信息）概念。 | 将 **LLM** 与 **Eclipse Dataspace Components** 结合，形成 **自然语言接口 + 机器可读策略**；形式化 **policy‑violating disclosure**。 | 构建原型、在多文档数据空间中展示 **查询路由** 方式；未进行完整评估，但提供了评估方案。 |
| **[11] What Makes a Good LLM Agent for Real‑world Penetration Testing?** | 系统分析 28 种 LLM 渗透测试系统，提出 **两类失败模式**：Type A（工具/提示缺失）可通过工程修复，Type B（缺乏任务难度估计）根深蒂固。 | **Excalibur**：① **Tool & Skill Layer**（强类型工具接口、检索增强知识）；② **Task Difficulty Assessment (TDA)**（四维度难度估计）+ **Evidence‑Guided Attack Tree Search (EGATS)**。 | 在 **CTF**、**GOAD Active Directory** 两大基准上实现 **91%** 任务完成率，显著优于基线（+39‑49%）。 |
| **[14] TFL: Targeted Bit‑Flip Attack on Large Language Model** | 首个 **针对性比特翻转攻击** 框架，使攻击者能 **指定输出 Token**，同时对无关查询几乎不产生副作用。 | 设计 **keyword‑focused attack loss** + **utility score** 权衡攻击成功率与整体性能。 | 在 **Qwen、DeepSeek、Llama** 上，<50 bit 翻转即可实现指定输出；与传统 BFA 相比，对无关任务的影响下降 60‑80%。 |
| **[17] Trojan Horses in Recruiting** | 对 **间接提示注入（IPI）** 在 **HR 招聘** 场景的安全性进行 **红队** 实验，对比 **标准指令模型** 与 **Reasoning（Chain‑of‑Thought）模型** 的表现差异。 | 使用 **Qwen‑3‑30B** 进行 **“Trojan Horse”简历** 注入实验，观察 **hallucination**, **strategic reframing**, **Meta‑Cognitive Leakage** 等现象。 | 标准模型倾向产生**“脆弱幻觉”**；Reasoning 模型在简单攻击上更具说服力，但在复杂指令下出现 **泄露**，使攻击更易被人工检测。 |

### 3. 创新点与差异化
- **系统层面的安全洞察**（[4]）超越传统 “模型漏洞” 或 “CPS 攻击”，强调 **物理‑语义失配**，为未来 **安全‑可靠嵌入式 AI** 提出全新研究路径。  
- **策略驱动的 LLM 接口**（[5]）通过 **virtual redaction** 将 **细粒度政策执行** 与 **自然语言交互** 融合，是对“模型即服务”安全的关键补足。  
- **难度感知的自动化渗透**（[11]）首次将 **任务难度评估** 量化并嵌入 **攻击树搜索**，从根本上解决 **上下文耗尽** 问题，展示了 “能力 × 规划” 双层提升的潜力。  
- **针对性硬件攻击**（[14]）突破了传统 BFA 的 **全局性能下降** 难题，实现 **精准操控**，对 LLM 部署的可信硬件需求提出新的防御挑战。  
- **
