# 2026-02-05 · cs.SE · Part 1/1

> 论文数：22 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑05 cs.SE 研究动态报告  
**数据来源**：本日公开的 22 篇论文标题与摘要（第 1/1 部分）。  
**报告原则**：严格依据摘要内容，逐篇提炼核心贡献，避免任何无据推断；所有模型、数据集、方法名称均保留英文原文；面向非专业读者进行科普式解释，同时保持信息密度。

---

## 一、热点方向概览  

| 热点方向 | 涉及论文（编号） | 关键驱动因素 |
|----------|----------------|--------------|
| **① 安全与可靠性**（汽车感知、系统安全、漏洞复现、可靠性治理） | 1、4、5、8、10、11、13、14、15、20 | AI 在汽车、云原生、嵌入式等安全关键系统中的渗透导致传统安全框架失效，迫切需要跨域、可验证的安全方法。 |
| **② LLM 在软件工程中的应用与评估**（代码生成、补丁验证、测试、能耗、评测公平性） | 2、3、6、12、16、17、18、19、22 | 大模型已经可以直接参与代码编写、缺陷定位、自动化测试，但面对 **效率、可解释性、能耗、评价偏差** 等新问题。 |
| **③ 自动化测试与质量保障**（模糊测试、移动混沌、场景生成） | 4、8、10、20 | “持续测试” 已进入 CI/CD 流程，如何在不同语言、平台与安全场景下保持高覆盖率、低成本成为焦点。 |
| **④ 软件治理与数字主权**（自主可控架构、开源可持续性） | 7、21 | 监管、隐私与跨境数据流动的法律压力使 **“主权即架构属性”** 成为设计新范式。 |
| **⑤ 自动化机器学习与绿色 AI**（AutoML、能源评估） | 12、14 | 降低 AI 研发与部署门槛、同时控制能源消耗是 **“绿色软件工程”** 的核心诉求。 |
| **⑥ 量子安全**（后量子密码迁移） | 15 | 随着量子计算威胁的成熟，软件工程必须提前适配 **后量子密码**（PQC）。 |

> **整体趋势**：AI 大模型从“代码生成”向“全链路安全治理、资源调度、系统可信”逐步渗透；与此同时，**评测方法的可靠性与公平性**、**能耗与环保**、以及**数字主权**成为新兴的研究热点。

---

## 二、代表性工作深度剖析  

### 1. 安全与可靠性  
#### 1.1 《The Necessity of a Holistic Safety Evaluation Framework for AI-Based Automation Features》  
- **核心贡献**：指出在汽车自动驾驶系统中，仅把 **Quality Management (QM)** 组件视为非安全的传统做法已不适用。AI 感知算法即使属于 QM，也能产生 **Safety of Intended Functionality (SOTIF)** 相关风险。  
- **方法亮点**：通过案例展示 AI 感知失效导致的功能异常，呼吁 **FuSa + SOTIF + ISO/PAS 8800** 的全链路安全评估。  
- **实际意义**：为汽车供应链提供了新安全审查基准，帮助 OEM 在法规趋紧前提前改进。  

#### 1.2 《ROMAN: Reward‑Orchestrated Multi‑Head Attention Network for Autonomous Driving System Testing》  
- **核心贡献**：提出 **ROMAN**——一种结合 **多头注意力** 与 **LLM‑驱动风险加权** 的场景生成器，可自动构造违反交通法规的高危驾驶情景。  
- **实验**：在 CARLA 仿真平台上对 **Baidu Apollo** 进行测试，较 ABLE、LawBreaker 两大基线分别提升 **7.91%** 与 **55.96%** 的违规数量，且覆盖了所有输入法规条款。  
- **技术要点**：使用 **LLM‑based risk weighting module** 对每条交通法规的严重度与出现概率进行量化，加之多车交互的注意力建模，实现**场景多样性+高风险** 双目标。  

#### 1.3 《SEAL: Symbolic Execution with Separation Logic (Competition Contribution)》  
- **核心贡献**：把 **Separation Logic** 与通用 **SMT‑based** 求解器 **Astral** 结合，实现对 **无界链表** 的符号执行。  
- **创新点**：模块化设计，使得该分析框架能够方便扩展至其它理论（如整数、数组），并在 **SV‑Comp 2024 LinkedLists** 类别中取得竞争优势。  

#### 1.4 《SVRepair: Structured Visual Reasoning for Automated Program Repair》  
- **核心贡献**：首个将 **视觉结构化表示 (Structured Visual Representation, SVR)** 融入 **LLM‑驱动的自动程序修复**。通过生成 **语义场景图** 把 GUI 截图、控制流图等视觉信息转化为可供语言模型推理的结构化输入。  
- **效果**：在 **SWE‑Bench M、MMCode、CodeVision** 三套基准上分别达到 **36.47% / 38.02% / 95.12%** 的修复成功率，显著领先单模态方法。  

#### 1.5 《Emergence‑as‑Code (EmaC)》  
- **核心贡献**：把端到端的 **用户旅程可靠性** 抽象为 **“Journey‑SLO”**，声明式 **EmaC spec** 绑定到底层 **SLO‑as‑code** 与实时遥测。运行时通过 **追踪、流量配置** 自动推断旅程模型，进而生成 **燃烧率告警、滚动发布门控** 等可审计的控制平面 artefacts。  
- **意义**：解决了微服务系统中 **“旅程目标漂移”** 的根本原因，为 **Site‑Reliability‑Engineering (SRE)** 提供了 **可验证、可治理** 的编程模型。  

#### 1.6 《A Theoretical Analysis of Test‑Driven Code Generation》  
- **核心贡献**：构建 **概率框架** 对两类 **环境感知代码生成**（生成后选择 vs. 条件生成）进行理论比较。证明 **基于模糊功能相似性的选择器** 在信噪比上严格优于 **功能等价** 选择器；并把 **Back‑prompting** 形式化为 **Thompson Sampling** 的近似，给出 **未观测奖励** 情形下的 **后悔界**。  
- **实践价值**：为改进 **测试驱动的代码生成** 提供了明确的方向——加强任务描述的明确性、引入更细粒度的相似性度量。  

#### 1.7 《Toward Quantum‑Safe Software Engineering: A Vision for Post‑Quantum Cryptography Migration》  
- **核心贡献**：提出 **QSSE**（Quantum‑Safe Software Engineering）概念，阐明迁移到 **后量子密码 (PQC)** 时面临的 **概率行为、侧信道、性能折衷** 三大技术难题。  
- **框架 (AQuA)**：包括 **PQC‑aware 漏洞检测、语义重构、混合验证** 三大支柱，旨在为后量子迁移提供系统化工具链。  

#### 1.8 《Sovereign‑by‑Design A Reference Architecture for AI and Blockchain Enabled Systems》  
- **核心贡献**：把 **数字主权** 作为系统架构的第一类质量属性，提出包含 **Self‑Sovereign Identity、区块链审计、主权数据治理、受控 Generative AI** 四大模块的参考架构。  
- **创新点**：强调 **AI 本身既是风险源也能成为合规工具**，通过在架构层面限制模型部署范围、记录推理链路，实现 **“合规 + 可审计”** 的双赢。  

#### 1.9 《Scaling Mobile Chaos Testing with AI‑Driven Test Execution》  
- **核心贡献**：在 Uber 大规模移动业务中将 **LLM‑驱动的移动测试平台 DragonCrawl** 与 **服务层故障注入系统 uHavoc** 融合，实现 **自动化移动混沌测试**。从 2024 Q1 起完成 **180 k** 次测试，覆盖 47 条关键业务流，发现 **23** 项韧性风险（其中 12 例严重阻塞）。  
- **技术要点**：利用 **自适应 AI 规划** 在后端故障场景下动态生成用户操作序列，实现 **99%** 的测试可靠性与 **88%** 的根因定位精准度（precision@5）。  

### 2. LLM 在软件工程中的工具化  
| 论文 | 主要任务 | 方法创新 | 关键实验结果 |
|------|----------|----------|--------------|
| **2** 《EGSS: Entropy‑guided Stepwise Scaling for Reliable Software Engineering》 | 代码生成 / Bug 修复的 **Test‑Time Scaling (TTS)** | **Entropy‑guided** 动态搜索 + **Test‑suite augmentation**；在 **SWE‑Bench‑Verified** 上提升 **5‑10%** 性能，降低 **28%** 推理 token 使用。 | GLM‑4.6 在 EGSS 协助下突破开源 LLM SOTA。 |
| **3** 《PatchGuru: Patch Oracle Inference from Natural Language Artifacts with Large Language Models》 | 从 PR 的自然语言描述生成 **patch oracle**（可执行断言） | LLM‑驱动意图抽取 + 运行时比较前后版本；迭代自审提升精度；平均 **8.9 min / USD 0.07** 成本。 | 在 400 条 PR 上召回 24 条真实缺陷，精度 **0.62**（比 Testora 0.32 提升）。 |
| **6** 《Can We Classify Flaky Tests Using Only Test Code? An LLM‑Based Empirical Study》 | 仅凭 **测试代码** 判别 **flaky test** | 对比三种 LLM（两通用、一代码专用）+ 三种 prompting；发现 LLM 表现接近随机，手工标注也难以判断。 | 表明 **上下文（运行日志、依赖环境）** 必不可少。 |
| **12** 《Towards Green AI: Decoding the Energy of LLM Inference in Software Development》 | LLM 推理能耗细粒度分析 | 区分 **prefill** 与 **decoding** 两阶段；发现 **prefill** 成本放大 **解码** 能耗（1.3‑51.8%）并提出 **babbling suppression**。 | 在 10 种模型上实现 **44‑89%** 能耗削减且不牺牲精度。 |
| **16** 《Automated Customization of LLMs for Enterprise Code Repositories Using Semantic Scopes》 | 私有代码库的 **LLM 定制**（RAG & Fine‑tuning） | 基于 **语义作用域** 构造训练对；对比两家企业代码库显示 **中等规模定制模型** 超越 **更大未定制模型**。 | 在公开基准上亦有显著提升。 |
| **18** 《SVRepair: Structured Visual Reasoning for Automated Program Repair》 | 融合视觉信息的 **自动程序修复** | 视觉‑语言模型 **SVR** → **语义场景图** → 带有 **分割迭代** 的代码生成。 | 在三大基准上均取得 **SOTA**。 |
| **19** 《A Theoretical Analysis of Test‑Driven Code Generation》 | 给出 **理论上** 的 **环境感知代码生成** 解释 | 形式化选择器、Back‑prompting，提供 **Regret Bound**。 | 为后续改进提供数学依据。 |
| **22** 《AgentSpawn: Adaptive Multi‑Agent Collaboration Through Dynamic Spawning for Long‑Horizon Code Generation》 | 长序列代码生成的 **动态多代理协作** | **自动记忆转移** + **复杂度触发的生成式 spawning** + **一致性协议**；在 **SWE‑bench** 上提升 **34%** 完成率，内存占用下降 **42%**。 |

**共性洞察**  
- **LLM 仍需外部约束**（测试套件、能耗、语义范围）才能在工业环境中具备成本效益。  
- **自适应/动态** 机制（Entropy‑guided、AgentSpawn、ROMAN、SVRepair）是提升 **效率+鲁棒性** 的关键趋势。  
- **能耗与可解释性** 正在从“后期优化”转向“设计阶段即考虑”，尤其是 **prefill‑decoding 交互** 与 **LLM 干扰（babbling）** 的研究。  

### 3. 自动化测试、质量保障与评测  
| 论文 | 关注点 | 方法/数据 | 关键发现 |
|------|--------|-----------|----------|
| **4** 《Does Programming Language Matter? An Empirical Study of Fuzzing Bug Detection》 | **语言对模糊测试** 效率的影响 | 分析 61 444 条 fuzzing bug、999 248 次构建，覆盖 559 项 OSS‑Fuzz 项目 | C++/Rust 检出率最高；Rust/Python 漏洞比例低但严重度高；Go 产生不可复现 bug，Rust 极少；Python 检出慢但补丁覆盖高。 |
| **8** 《Capture the Flags: Family‑Based Evaluation of Agentic LLMs via Semantics‑Preserving Transformations》 | LLM 在 **网络安全 CTF** 场景的 **鲁棒性** | 使用 **Evolve‑CTF** 生成语义等价的 CTF 家族；评测 13 种模型 | 对 **重命名、代码插入** 鲁棒；对组合变换与深度混淆性能下降；显式推理对成功率影响不大。 |
| **10**（已在安全方向） | 场景生成用于 ADS 测试 | 多头注意力 + LLM 风险加权 | 高危违规场景覆盖率领先。 |
| **20**（已在安全方向） | 移动端 **混沌测试** | LLM 规划 + 服务故障注入 | 大规模实战验证，发现多类韧性风险。 |
| **14**
