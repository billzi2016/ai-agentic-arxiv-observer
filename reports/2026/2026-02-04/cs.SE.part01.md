# 2026-02-04 · cs.SE · Part 1/1

> 论文数：23 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑04 cs.SE 当日研究动态报告  

**概览**  
本日 cs.SE（软件工程）板块共收录 23 篇论文，围绕 **大模型（LLM）在软件工程中的应用与安全**、**Agentic（自主）编码工作流**、**软件质量与风险评估**、**基准与数据集建设** 四大热点展开。以下按主题划分，先给出整体趋势概述，再对每篇工作进行核心贡献、技术要点及适用场景的细致解读，力求让非专业读者也能把握每项创新的意义。

---  

## 1. 大模型驱动的代码生成、评估与安全防护  

### 1.1 热点共性  
* **生成‑验证闭环**：多数工作通过在生成阶段加入额外的静态/动态信息（如覆盖率、静态追踪）或后置验证，以提升生成代码的可靠性。  
* **多模态/多阶段流水线**：从单一 Prompt 到 **pipeline**（如 PoC‑Gym）或 **Agent‑Based**（如 ProxyWar）逐步细化，体现“生成‑评测‑修复‑竞赛”全链路思考。  
* **安全逆向**：不仅关注大模型提升生产力，也关注 **后门、漏洞利用** 等新型安全威胁，提出防御或检测机制。

### 1.2 代表性工作  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 评测对象/实验规模 |
|------|----------|----------|----------|-------------------|
| **[1]** | **PoC‑Gym: Towards More Reliable LLM‑Assisted Proof‑of‑Concept Exploit Generation** | 首个系统化流水线，将 **静态追踪 + 动态覆盖反馈** 融入 LLM 生成 PoC 的迭代过程。 | - CVE‑定制 Prompt；<br>- 运行时完成度、成功信号、sink 到达三层验证；<br>- 通过覆盖率信息指导生成。 | 20 例 Java CVE，338 次生成实验；116 条运行时验证成功，65 条后验（ground‑truth）有效。 |
| **[3]** | **Semantic Consensus Decoding: Backdoor Defense for Verilog Code Generation** | 推出 **推理阶段被动防御**——利用功能需求抽取与 **共识解码** 抑制非功能触发的后门。 | - 将用户规格分为 **功能需求** 与 **非功能描述**；<br>- 依据两者产生的分布差异进行加权融合；<br>- 当分布不一致时自动削弱可疑输出。 | 对三类已知 Verilog 后门攻击进行评测，攻击成功率从 89% 降至 < 3%，生成质量几乎不受影响。 |
| **[5]** | **ProxyWar: Dynamic Assessment of LLM Code Generation in Game Arenas** | 开创 **竞争式评估框架**，将 LLM 生成的代码嵌入多智能体游戏中，考察 **功能正确性 + 运行时表现**。 | - 自动化测试 + 代码修复循环；<br>- 多轮 **多智能体锦标赛**（tournaments）衡量总体实力；<br>- 与传统静态基准对比揭示性能落差。 | 对多款主流代码生成模型在数十款游戏（如格子世界、策略对战）进行实验，发现基准分数与实际竞技成绩常出现显著偏差。 |
| **[17]** | **Reducing the Costs of Proof Synthesis on Rust Systems by Scaling Up a Seed Training Set** | 通过 **VeruSyn** 大规模自生成 **Verus** 形式化证明数据，训练专用 LLM（Qwen2.5‑Coder‑32B‑Instruct），实现 **成本‑效果** 双优。 | - 自我合成 + 教程驱动合成双管齐下；<br>- 引入 **长链思考（CoT）** 数据；<br>- 规模扩展至 690 万 Rust 程序 + 规范 + 形式化证明。 | 与 Claude Sonnet 4.5、o4‑mini 等商用模型对比，在成本相近情况下提供更高的 proof‑success/成本比。 |
| **[18]** | **ASA: Training‑Free Representation Engineering for Tool‑Calling Agents** | 提出 **Activation Steering Adapter**，在 **中层激活** 直接注入 steering 向量，实现 **无训练、即插即用** 的工具调用改进。 | - **单次中层干预**；<br>- 通过 **router‑conditioned mixture** 与 **probe‑guided gate** 放大真实工具使用意图；<br>- 仅 20 KB 参数，无权重更新。 | 在 MTU‑Bench 上使用 Qwen2.5‑1.5B，工具调用 F1 从 0.18 提升至 0.50，误报下降 2‑倍。 |

### 1.3 趋势解读  
1. **从“生成‑后验验证”向“生成‑在线评测‑自适应修复”迁移**，ProxyWar 的竞技式评估与 PoC‑Gym 的迭代反馈是该趋势的两端。  
2. **防御从训练阶段转向推理阶段**（Semantic Consensus Decoding）表明，面对大模型的不可控训练数据，研究更倾向于在用户交互时即时抑制潜在威胁。  
3. **训练‑自由的表示工程**（ASA）展示了在快速迭代的工具生态中，**模型内部表示的微调** 可能比全模型微调更具实用性。  

---  

## 2. 大模型生成内容的检测与可信度评估  

| 编号 | 论文标题 | 核心贡献 | 方法要点 | 实验亮点 |
|------|----------|----------|----------|----------|
| **[2]** | **SOGPTSpotter: Detecting ChatGPT‑Generated Answers on Stack Overflow** | 首个专门针对 **Stack Overflow** 上 ChatGPT 回答的检测系统。 | - **Siamese 网络**（基于 **BigBird**）+ **Triplet loss**；<br>- 使用 **人类‑参考‑ChatGPT 三元组** 进行对比学习。 | 超越 GPTZero、DetectGPT、GLTR、BERT、RoBERTa、GPT‑2 等基线；通过文本长度、对抗攻击、跨模型泛化等实验验证鲁棒性；在实际社区中成功帮助版主剔除可疑答案。 |
| **[7]** | **Generative AI in Systems Engineering: A Framework for Risk Assessment of Large Language Models** | 提出 **LLM Risk Assessment Framework (LRF)**，以 **自主性** 与 **影响度** 双维度对 LLM 应用进行风险分层。 | - 将 LLM 应用定位于 **Support‑to‑Full‑Automation**；<br>- 结合 **系统层面影响**（如安全、可靠性）形成 **风险等级**；<br>- 为不同等级提供 **验证策略、人工监督要求、对策**。 | 通过多个真实 SE 场景（需求工程、代码生成、决策支持）演示框架的可操作性，为后续 AI 可靠性标准制定提供雏形。 |

### 2.1 趋势解读  
* **检测‑防御并行**：SOGPTSpotter 代表“检测”技术的快速落地，LRF 则提供对 LLM **使用全流程** 的风险治理框架，两者互补形成“识别‑评估‑管控”闭环。  
* **细粒度风险划分**：LRF 的 **自主性 × 影响度** 矩阵为企业在不同业务阶段选择合适的 **人机协作模式**（如审查、全自动）提供了量化依据。  

---  

## 3. Agentic（自主）编码与架构知识管理  

### 3.1 共性与挑战  
* **代码全流程自动化**：从需求到 PR（Pull Request）再到合并，研究探索 **全链路代理**（Agentic）如何在无或极少人工干预下完成。  
* **可解释性与审查难题**：Agent 生成的 PR 常因 **“不信任 AI 代码”**、缺乏审阅反馈等被拒，亟需 **拒稿模式分析** 与 **审查辅助**。  
* **多Agent协同**：通过 **分工明确的专职 Agent**（如 Architecture Extraction、Test Generation）实现复杂任务的模块化，降低单 Prompt 的上下文限制。

### 3.2 代表性工作  

| 编号 | 论文标题 | 关键创新 | 场景/实验 |
|------|----------|----------|-----------|
| **[4]** | **Why Agentic‑PRs Get Rejected: A Comparative Study of Coding Agents** | 对比 5 种编码 Agent 与人类 PR，划分 **7 种仅在 Agent PR 中出现的拒稿模式**（如 AI 代码不可信）。 | 分析 654 篇被拒 PR（AIDev 数据集），发现 67.9% 缺少明确审稿意见，提出 **heuristics** 用于推断潜在拒稿原因。 |
| **[6]** | **Model‑Driven Legacy System Modernization at Scale** | 基于 **模型驱动**（四阶段：分析‑丰富‑合成‑迁移）实现大型 .NET/ASP.NET MVC 系统的半自动迁移。 | 在工业案例中将核心 UI 与页面结构迁移至现代 Web 栈，验证功能保持与非功能质量（可维护性）提升。 |
| **[8]** | **AgenticAKM : Enroute to Agentic Architecture Knowledge Management** | 将架构知识管理拆解为 **Extraction、Retrieval、Generation、Validation** 四类专职 Agent，完成 **Architecture Decision Record（ADR）** 自动生成。 | 通过 29 个真实仓库的用户实验，证明生成的 ADR 质量优于单 Prompt 方法。 |
| **[11]** | **Towards Structured, State‑Aware, and Execution‑Grounded Reasoning for Software Engineering Agents** | 从 **“反应式”** 向 **“结构化、状态感知、执行引导”** 转变的概念性路线图，提出 **显式结构、持久状态、执行反馈** 三大要素。 | 通过案例阐释为何长时序任务（如需求迭代、调试）需要记忆与执行闭环。 |
| **[12]** | **Supporting software engineering tasks with agentic AI: Demonstration on document retrieval and test scenario generation** | 实现两大任务的 **星型协同**：监督 Agent 与若干工作 Agent（文档检索、测试生成）协同完成。 | 在真实项目中展示从需求描述到测试场景的全自动生成，以及跨文档搜索/问答/变更追踪的完整工作流。 |
| **[13]** | **Demonstrating ARG‑V's Generation of Realistic Java Benchmarks for SV‑COMP** | 使用 **ARG‑V** 自动生成 68 份 Java 验证基准，验证主流 Java 验证器在新基准上的精度/召回均下降。 | 说明自动生成的更 “真实” 基准能够揭示现有验证工具的局限，为验证工具研发提供新方向。 |
| **[5]**（已在 1.2 中出现）| **ProxyWar** | 将 LLM 生成的代码放入游戏竞技环境中，以 **多智能体对战** 评估代码质量。 | 通过游戏场景的动态交互，发现传统静态基准无法捕捉的性能、鲁棒性问题。 |

### 3.3 趋势解读  
1. **从“一键生成”向“多Agent协同”演进**：AgenticAKM、AgenticAI Demo、ProxyWar 均展示了 **任务拆分 + 专职 Agent** 的设计哲学，以规避大模型上下文限制。  
2. **审查与透明度** 成为阻碍：Why Agentic‑PRs Get Rejected 披露的 **信任缺失** 与 **审稿缺失** 现象，提示未来需要 **可解释审查层**（如自动生成审稿报告、可追溯决策链）。  
3. **模型驱动的迁移与验证**（Model‑Driven Legacy Modernization 与 ARG‑V）表明，**模型化抽象** 能在 **legacy 系统** 与 **验证基准** 两端提升可维护性和评测有效性。  

---  

## 4. 软件质量、风险与过程管理  

| 编号 | 论文标题 | 贡献要点 | 关键方法/模型 |
|------|----------|----------|----------------|
| **[10]** | **A Framework of Critical Success Factors for Agile Software Development** | 通过系统化文献综述提出 **21 项 CSF**，归类为组织、人员、技术、过程、项目五大主题，构建 **理论框架**。 | 53 篇主要研究的主题分析，突出 **团队效能** 与 **项目管理** 为最高频 CSF。 |
| **[14]** | **Beyond the Control Equations: An Artifact Study of Implementation Quality in Robot Control Software** | 首次对 **184 份开源机器人控制实现** 进行实证，揭示离散化处理、实时约束、错误处理等实现细节与理论保障不匹配。 | 代码特征抽取 + 手动测评，发现 **测试深度不足、缺乏系统化验证** 是主要风险。 |
| **[15]** | **Do Developers Read Type Information? An Eye‑Tracking Study on TypeScript** | 采用 **眼动仪** 研究 26 名学生在代码理解与缺陷定位任务中对 **类型注解** 的注意力分布。 | 发现 **类型信息并非被频繁直接阅读**，对 IDE/工具提示的设计提出改进建议。 |
| **[16]** | **When Code Becomes Abundant: Redefining Software Engineering Around Orchestration and Verification** | 提出 **SE 重构议题**：在代码丰沛、硬件成本上升的背景下，将核心关注点转向 **意图表达‑架构控制‑系统化验证**。 | 通过对 AI 自动化、硬件能耗趋势的宏观分析，呼吁研究、教育、产业重新定位。 |
| **[20]** | **Applying a Requirements‑Focused Agile Management Approach for Machine Learning‑Enabled Systems** | 真实案例验证 **RefineML**（需求‑驱动的敏捷方法）在 ML 系统研发中的有效性。 | 通过问卷与访谈评估感知有用性、接受度，强调 **双轨治理**（ML 与传统软件）与 **需求可视化**。 |
| **[21]** | **Quality Model for Machine Learning Components** | 引入基于 **ISO 25059** 的 **ML 组件质量模型**，提供 **需求抽取‑测试对齐** 的通用词汇体系。 | 通过问卷验证模型的实用性，并嵌入开源测试评估工具。 |
| **[22]** | **TestMigrationsInPy: A Dataset of Test Migrations from Unittest to Pytest** | 发布 **923 例真实迁移** 数据集，标注迁移类型（断言、fixture 等），为迁移自动化提供 **金标准**。 | 数据集公开，支持后续迁移工具评测与迁
