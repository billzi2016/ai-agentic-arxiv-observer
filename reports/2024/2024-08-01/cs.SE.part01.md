# 2024-08-01 · cs.SE · Part 1/1

> 论文数：8 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2024‑08‑01 cs.SE 研究动态报告  
**主题：** 自动化测试、AI/LLM 在软件工程中的落地、微服务事件管理、量子程序可靠性  

> 本报告严格基于各篇摘要所述内容撰写，未对未出现的信息进行推断。所有模型、工具、数据集等专有名词均保留原英文写法，方便读者进一步检索。

---

### 1. 热点方向概览  

| 方向 | 代表论文 | 关键技术/方法 | 主要应用场景 |
|------|----------|--------------|--------------|
| **自动化程序/系统测试** | ShellFuzzer、QOPS、Tipping、Segment‑Based Test Case Prioritization | 语法驱动的脚本生成、Pauli‑String 测试、Token‑Interdependency 解析、基于进化算法的多目标优化 | Unix shell、量子计算平台、日志分析与异常检测、UI 回归测试 |
| **AI/LLM 在软件工程中的实践与认知** | A Qualitative Study on Using ChatGPT for Software Security、Future of Artificial Intelligence in Agile Software Development、Initial Insights on MLOps | 大语言模型 (LLM) 辅助安全分析、AI‑Agent / GenAI 辅助敏捷流程、MLOps 规范与采纳调查 | 漏洞检测、敏捷项目管理、机器学习模型部署与运维 |
| **微服务异步事件管理** | An Empirical Study on Challenges of Event Management in Microservice Architectures | 大规模 Stack Overflow 问题挖掘、手工抽样分析 | 事件驱动微服务的设计、实现、监控和调试 |
| **量子软件可靠性** | Quantum Program Testing Through Commuting Pauli Strings on IBM's Quantum Computers | Pauli‑String 组合测试、与 IBM Estimator API 的闭环集成、错误缓解兼容 | 量子搜索/优化算法的工业级验证 |

> **总体趋势**：  
1. **多样化的自动化测试技术**正从传统编译器/系统层面延伸到量子程序、日志数据、UI 测试等新兴领域。  
2. **LLM 与生成式 AI**的潜在价值被广泛关注，但实际生产力仍受“泛化信息”与“安全合规”限制。  
3. 对**微服务异步通信**的痛点认识日益细化，凸显当前工具链的不足。  
4. **量子计算**的测试方法正从理论走向与真实硬件（IBM Q）兼容的工程化方案。

---

### 2. 代表性工作详解  

#### 2.1 自动化测试与漏洞发现  

1. **ShellFuzzer: Grammar‑based Fuzzing of Shell Interpreters**  
   - **贡献**：首次系统化地将 **grammar‑based generation** 与 **随机突变** 结合，用于大规模生成符合 POSIX 标准的 Unix shell 脚本。  
   - **方法特点**：  
     - 生成的脚本可预先控制为 **合法**、**非破坏性**（避免对系统产生副作用）。  
     - 通过对生成脚本的多样性进行统计，保证覆盖不同语言特性。  
   - **实验对象**：针对 **mksh**（一款 POSIX‑compatible shell）最新版本进行测试。  
   - **结果**：发现 8 条此前未公开的缺陷，7 条已被维护者确认并在源码中修复，证明方法的实际影响力。  

2. **Quantum Program Testing Through Commuting Pauli Strings (QOPS)**  
   - **贡献**：提出 **QOPS** 框架，以 **Pauli strings**（量子位的 Pauli 操作组合）作为测试用例的定义单元，摆脱对完整程序规格的依赖。  
   - **技术亮点**：  
     - 利用 **Pauli strings 的 commuting（可交换）特性**，在同一次运行中批量评估多个测试点，提高效率。  
     - 直接对接 **IBM Estimator API**，并支持 IBM 官方与开源的 **error mitigation** 方法，使测试能够在噪声真实量子计算机上进行。  
   - **实验规模**：在 **194,982** 条真实量子程序上评估，取得 **F1、Precision、Recall 均为 1.0** 的完美表现；并在 IBM 三台真实量子计算机上验证了工业可行性。  

3. **Token Interdependency Parsing (Tipping) – Fast and Accurate Log Parsing**  
   - **贡献**：设计 **Tipping**，一种 **基于 token‑interdependency 图** 的日志模板抽取器。  
   - **核心技术**：  
     - 通过 **rule‑based tokenizer** 将日志行切分为 token；随后构建 **interdependency token graph**，利用 **强连通分量 (SCC)** 识别模板结构。  
     - 完全 **并行化**，在普通笔记本（四核）上能在 **20 s** 内处理 **1100 万行**日志，接近线性加速。  
   - **评估**：在多数 **SOTA** 日志解析器（例如 Drain、LogPai、IPLom）之上，Tipping 在 **准确率** 与 **处理速度** 均取得领先。对于后续的 **异常检测** 任务亦表现更好。  

4. **Segment‑Based Test Case Prioritization: A Multi‑objective Approach**  
   - **贡献**：针对 UI 回归测试缺乏源码信息的局面，提出 **基于网页分割（web page segmentation）** 的 **多目标进化优化** 方法。  
   - **方法细节**：  
     - 采用 **AGE‑MOEA** 与 **NSGA‑II** 两种演化算法，目标函数包含四个页面元素覆盖指标。  
     - 通过进化搜索得到的执行顺序，使 **APFD** 达到 **87.8 %**、**APFDc** 达 **79.2 %**，显著优于传统 TCP 方法。  
   - **数据贡献**：公开了 **11 套 UI 测试集** 与对应的 **segmentation 标注**，为后续研究提供基准。  

**共性分析**  
- **自动化生成/抽取**是核心：ShellFuzzer 生成脚本、QOPS 生成 Pauli‑String 测试用例、Tipping 抽取日志模板、Segment‑Based 方法依据页面分割抽取特征。  
- **与实际系统深度耦合**：所有工作均在真实运行环境（POSIX shell、IBM 量子机器、生产日志、真实 UI 测试套件）中完成评估，强调 **工业可移植性**。  
- **评价指标**：均使用 **缺陷发现率**、**准确率/召回率**、**性能（吞吐/运行时间）** 以及 **对下游任务（异常检测、回归检测）** 的正向影响。  

**差异与亮点**  
| 项目 | 测试对象 | 主要创新点 | 实验规模/平台 |
|------|----------|------------|----------------|
| ShellFuzzer | Unix shell (mksh) | 语法驱动+随机突变的组合生成，控制“合法+安全” | 生成数千脚本，发现 8 条新缺陷 |
| QOPS | 量子程序 | 以 **commuting Pauli strings** 定义测试用例，兼容 error‑mitigation | 194,982 真实量子程序；在 IBM Q 3 台机器上跑 |
| Tipping | 系统日志 | Token‑interdependency 图 + SCC + 并行实现 | 1100 万行日志，20 s 完成解析 |
| Segment‑Based TCP | UI 测试套件 | 用 **网页分割** 作为覆盖目标，多目标进化搜索 | 11 套 UI 测试集，APFD/ APFDc 最佳 |

---

#### 2.2 AI/LLM 在软件工程中的认知与实践  

1. **A Qualitative Study on Using ChatGPT for Software Security: Perception vs. Practicality**  
   - **研究方法**：① **Twitter 语料** 分析，捕捉安全从业者对 ChatGPT 的主观感受；② **实验**：在 **40 种漏洞类型、12 种语言** 的最新漏洞数据集上，让 ChatGPT 扮演 **oracle**（回答安全检测提示），对答案进行定性评估。  
   - **主要发现**：  
     - 在感知层面，安全专业人士普遍认为 ChatGPT 对 **漏洞检测、信息检索、渗透测试** 有帮助。  
     - 实际输出多为 **通用安全知识**，缺乏针对具体漏洞的可操作建议，难以直接在工业环境中使用。  
   - **意义**：提醒社区在 **LLM 安全辅助** 方向上，需从 “概念验证” 向 “任务特化、结果可验证” 转变。  

2. **Future of Artificial Intelligence in Agile Software Development**  
   - **目标**：提出一种 **AI‑augmented 敏捷开发框架**，让 **LLM、GenAI、AI‑agents** 在需求拆解、风险预测、决策支持等环节提供帮助。  
   - **核心观点**：  
     - AI 可 **自动化例行任务**（如代码评审、缺陷归类），降低人为错误。  
     - 通过 **AI‑driven 风险分析** 与 **预测模型**，提升项目成功率。  
   - **实际落地层面**：文章侧重概念化设计、潜在业务价值阐述，未报告原型实现或实验结果。  

3. **Initial Insights on MLOps: Perception and Adoption by Practitioners**  
   - **调研对象**：覆盖多行业的 **实践者**（开发者、运维、产品经理），采用 **问卷调查** 方式收集对 **MLOps**（机器学习运维）规范的认识、采纳程度、遇到的挑战以及学习曲线。  
   - **关键发现**：  
     - **采纳率** 较低，部分组织甚至在不知 MLOps 具体指南的情况下自行实现类似流程。  
     - 主要阻碍包括 **缺乏培训**、**工具链碎片化**、**对可靠性/伦理合规的担忧**。  
   - **展望**：为后续 **MLOps 教育、标准化工具平台** 的研发提供需求依据。  

**共性分析**  
- **认知与实际落差**是共同主题：ChatGPT 在安全领域被“认知为有帮助”，但实测发现信息过于笼统；MLOps 的概念被广泛接受，却因缺乏系统化实践而采纳受阻。  
- **AI 赋能的目标聚焦**：提升 **效率**（自动化例行任务）、**风险可视化**（安全检测、项目风险）以及 **质量保证**（模型部署的可靠性）。  

**差异亮点**  
| 论文 | 关注层面 | 研究方法 | 实际贡献 |
|------|----------|----------|----------|
| ChatGPT for Security | LLM 在 **安全漏洞检测** 的可行性 | 社交媒体感知分析 + 实际漏洞数据集实验 | 揭示输出泛化问题，提示需要 **任务‑特化 LLM** |
| AI in Agile | AI 在 **敏捷流程** 中的潜在角色 | 概念框架设计 | 为 **AI‑agent** 在需求、风险、决策等环节提供方向性蓝图 |
| MLOps Perception | **MLOps** 方法论的企业采纳 | 大规模问卷调查 | 识别 **培训、工具整合** 为主要阻力，提供改进建议 |

---

#### 2.3 微服务事件管理的挑战  

- **论文**：*An Empirical Study on Challenges of Event Management in Microservice Architectures*  
- **研究手段**：  
  1. **数据来源**：对 **8,000+** 条 Stack Overflow 问题进行仓库挖掘。  
  2. **抽样分析**：随机抽取 **628** 条相关提问进行手工编码，归纳出事件管理全链路（设计、实现、测试、监控、故障排查）中的痛点。  
- **核心发现**：  
  - **大事件负载**（payload 过大）导致网络、序列化开销。  
  - **事件模式/Schema** 设计缺乏标准，导致 **审计** 与 **追踪** 困难。  
  - **事件顺序约束**（ordering constraints）在异步环境中难以保证，导致业务不一致。  
  - 现有 **state‑of‑the‑practice** 技术（如 Kafka、RabbitMQ）未能充分解决这些问题。  
- **研究价值**：首次提供 **大规模社区经验** 数据支撑的微服务事件管理问题画像，为工具厂商和研究者指明 **改进方向**（如 schema registry、事件溯源、顺序保证方案）。  

---

#### 2.4 量子程序可靠性测试  

（已在 2.1 中与 QOPS 详细说明，此处补充背景）  
- 传统量子软件测试依赖 **完整程序规格**，而工业级量子程序往往只有 **黑盒 API**，并且必须配合 **error mitigation**。  
- QOPS 利用 **commuting Pauli strings** 形成 **可组合的测试断言**，从而在不知全局逻辑的情况下仍能进行 **覆盖性评估**。  
- 在 **IBM Estimator API** 环境下直接调用，验证了方法对 **噪声量子硬件** 的适配能力，完成了从理论到工业的闭环。  

---

### 3. 新颖方法深度解析  

| 方法 | 创新点 | 为什么重要 |
|------|--------|------------|
| **Grammar‑based + Random Mutation (ShellFuzzer)** | 通过 **语法约束** 保证脚本合法性，同时 **随机突变** 增加多样性，避免仅检测语法错误 | 兼顾 **安全性**（避免破坏系统）与 **覆盖率**，实现对 shell 解释器深层次的模糊测试，这是过去缺失的环节 |
| **Commuting Pauli String Test Cases (QOPS)** | 将 **Pauli strings** 作为测试单元，利用其可交换性一次性评估多条断言 | 解决量子程序 **规格缺失** 与 **噪声纠错** 的矛盾，使测试可在真实硬件上高效进行 |
| **Token‑Interdependency Graph + SCC (Tipping)** | 把日志行的 token 视作 **有向图**，通过 **强连通分量** 解析出模板结构 | 传统基于频率或聚类的日志解析易受噪声影响，图结构方法在 **精准度** 与 **并行性** 上均有突破 |
| **Web Page Segmentation + Multi‑objective Evolutionary Search (Segment‑Based TCP)** | 将 UI 页面划分为 **语义块**，以四个覆盖指标为目标，用 **AGE‑MOEA / NSGA‑II** 优化测试顺序 | 在缺乏源码信息的 UI 场景下，仍能通过页面结构实现 **高效的回归测试优先级排序**，提升 Fault Detection Rate |

---

### 4. 值得关注的趋势与未来研究方向  

1. **跨领域自动化测试框架的统一思路
