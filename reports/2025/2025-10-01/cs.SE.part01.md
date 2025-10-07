# 2025-10-01 · cs.SE · Part 1/1

> 论文数：23 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑10‑01 cs.SE 研究动态报告（共 23 篇论文）**  

---

## 一、热点方向概览  

| 方向 | 涉及论文 | 关键议题 |
|------|----------|----------|
| **1. 软件测试、质量保障与自动化** | 1、5、7、14、17、21、23、15、8、16 | 测试技术从 **学习式测试 (Learning‑Based Testing)**、**灰盒模糊**、**依赖瘦身**、**端到端 (E2E) 测试生成**、**多模型协同**、**错误驱动的偏好优化**、**漏洞自动修复**、**异常形状检测**、**仓库记忆增强定位** 等多维度展开。 |
| **2. 大语言模型 (LLM) 在代码领域的解释、生成与优化** | 2、3、12、21、23、15、11、18、6 | 关注 **概念分析、跨语言迁移、组合模型、偏好学习、伦理推理、代码来源追溯、软件自我进化** 等研究。 |
| **3. AI 对软件工程工作流的支撑与人机协同** | 6、10、13、20 | 探讨 **AI 何时何地帮助开发者、在教学中的影响、在多用户 XR 系统的缺陷与可用性**。 |
| **4. 软件供应链安全、构建可重复性与许可证合规** | 7、9、18、19、22 | 从 **依赖膨胀削减、Maven 锁文件、生成代码的版权追踪、开发者对许可证的认知与实践、GitHub “wontfix”标签原因** 四个层面提升供应链透明度与治理。 |
| **5. AI 与嵌入式/实时系统的融合** | 4、20 | 研究 **AI‑驱动的 CPS 架构与验证需求**、**多用户 XR 系统缺陷特征**，体现 AI 正在渗透高实时性、分布式软件域。 |

---

## 二、代表性工作深度解读  

### 1. 学习式测试与灰盒模糊（方向 1）  
- **《Beyond Pass/Fail: The Story of Learning‑Based Testing》**  
  - **贡献**：首次系统性梳理 Learning‑Based Testing（LBT）理论与实现，展示 LBT 通过 **主动学习** 只需极少初始测试即可逐步推断 SUT（System Under Test）模型，实现对 **过程式程序** 与 **响应式程序** 的行为完整覆盖。  
  - **亮点**：提供多个 LBT 工具链、工业案例，指出 LBT 在商业软测场景的潜在效益。  
- **《LSPFuzz: Hunting Bugs in Language Servers》**  
  - **贡献**：针对 **Language Server Protocol (LSP)** 服务器缺乏专用测试手段的痛点，设计 **两阶段变异管线**（语法感知的源码变异 + 上下文感知的编辑操作调度），实现灰盒混合模糊。  
  - **实验**：在 4 大流行 LSP 服务器上发现 51 条新缺陷，42 条已被确认，26 条已修复，2 条被授予 CVE，显示该方向的实际危害度与修复价值。  

**共同点**：两者均围绕 **最小化人工投入、提升缺陷发现率**，并通过 **主动/智能生成测试输入**（LBT 的主动学习、LSPFuzz 的上下文感知变异）实现规模化自动化。  
**差异**：LBT 侧重 **模型推断** 与 **行为覆盖度**，适用于任意 SUT；LSPFuzz 则专注 **LSP 协议约束** 与 **编辑操作交叉触发** 的 bug 场景，侧重 **灰盒** 而非纯学习。  

### 2. 代码生成与跨语言迁移（方向 2）  
- **《CodeChemist: Functional Knowledge Transfer for Low‑Resource Code Generation via Test‑Time Scaling》**  
  - **核心思路**：在高资源语言中生成 **功能测试用例**，使用 **多温度对冲采样** 在低资源语言生成代码，再通过 **测试通过率** 选出最佳候选。实现 **无需再训练** 的跨语言功能迁移。实验表明相较于现有 test‑time scaling 方法，显著提升低资源语言的代码生成质量。  
- **《Multi‑LLM Orchestration for High‑Quality Code Generation: Exploiting Complementary Model Strengths》 (PerfOrch)**  
  - **创新**：将代码生成任务拆分为 **分类 → 生成 → 调试 → 重构** 四阶段，每阶段依据 **Memory 排名矩阵**（基于离线 Profiling）动态挑选最适模型，实现 **多模型协同**。在 HumanEval‑X 与 EffiBench‑X 上分别达到 **97.19% / 95.83% pass@1**，超过单模型 1.2‑14.6 个百分点。  
- **《AP2O‑Coder: Adaptively Progressive Preference Optimization for Reducing Compilation and Runtime Errors in LLM‑Generated Code》**  
  - **方法**：构建 **错误笔记本**（error notebook）记录失败代码的错误类型，采用 **适配性递进的偏好优化**（AP2O）逐类强化模型学习，并在训练过程中 **自适应回放** 已纠正的错误类型，实现 **编译与运行时错误率下降 3%** (pass@k)。  

**共性**：三篇均通过 **额外的“测试/错误反馈”** 将生成模型的 **功能正确性** 纳入优化环路，而不是单纯靠 **语言模型的自回归概率**。  
**区别**：  
- CodeChemist 侧重 **跨语言功能迁移**，以 **测试用例** 为桥梁；  
- PerfOrch 强调 **模型互补** 与 **阶段路由**；  
- AP2O‑Coder 关注 **错误类型的细粒度偏好学习**，并通过 **递进式训练** 逐步削减错误。  

### 3. 代码模型可解释性与伦理推理（方向 2）  
- **《Analyzing Latent Concepts in Code Language Models》（CoCoA）**  
  - **框架**：对代码语言模型的 **上下文 token 表征** 进行 **聚类 → 人类可解释概念** 的后置解释（post‑hoc），结合 **静态分析对齐** 与 **Prompt‑engineered LLM** 的混合标注管线，实现 **多层次概念抽取**。实验显示概念聚类在 **语义保持扰动** 下保持稳健（CSI = 0.288），并在 **人类用户研究** 中将解释性提升 **37%**。  
- **《Advancing Automated Ethical Profiling in SE: a Zero‑Shot Evaluation of LLM Reasoning》**  
  - **任务**：在 **零样本** 条件下让 16 种 LLM 对 30 条真实伦理场景进行 **伦理理论匹配**、**道德可接受性判断**、**解释生成**，使用 **Theory Consistency Rate (TCR)** 与 **Binary Agreement Rate (BAR)** 进行量化。整体 TCR = 73.3%，BAR = 86.7%。  
- **《CodeGenLink: A Tool to Find the Likely Origin and License of Automatically Generated Code》**  
  - **作用**：为 **LLM 生成代码** 提供 **来源链接** 与 **潜在许可证**，通过 **LLM+Web 搜索** 检索、**相似度分析** 过滤，实现对生成代码的 **可追溯性** 与 **合规性** 初步保障。  

**共性**：三篇均聚焦 **LLM 输出的可解释性 / 可追溯性**，分别从 **内部概念**, **伦理决策** 与 **外部版权** 三个维度提供**人类可读的解释**，为 **负责任的 AI 辅助编程** 打下基础。  

### 4. AI 对开发者工作流的支撑与教育（方向 3）  
- **《AI Where It Matters: Where, Why, and How Developers Want AI Support in Daily Work》**  
  - **方法**：对 860 名开发者进行大规模混合方法（问卷 + 访谈）研究，采用 **认知评估理论** 将任务映射为 **AI 采纳模式** 与 **负责任 AI（RAI） 需求**。发现开发者对 **核心编码/测试** 有强烈需求，对 **文档、运维** 类“减负”工作也有高期待；在 **身份/关系**（如指导、辅导）场景仍倾向 **拒绝 AI**。RAI 关注点随任务而变：**可靠性/安全** 对系统任务最重要，**透明性/可控** 对代码生成最关键，**公平/包容** 对人机交互任务最突出。  
- **《ChatGPT in Introductory Programming: Counterbalanced Evaluation of Code Quality, Conceptual Learning, and Student Perceptions》**  
  - **实验**：在 CS1 课程中采用 **交叉实验设计**（有/无 ChatGPT）对比学生代码质量、概念学习与时间效率。结果显示 **有 ChatGPT** 时代码质量显著提升、完成时间缩短，但概念掌握提升不均，且学生对工具的 **准确性担忧** 与 **长期技能风险** 持续存在。  
- **《When Shared Worlds Break: Demystifying Defects in Multi‑User Extended Reality Software Systems》**  
  - **贡献**：从 2,649 条 XR Bug 报告抽象出 **三维缺陷模型**（症状、根因、后果），发现 **同步不一致** 与 **化身异常** 为最常见症状，根因集中在 **网络/同步逻辑** 与 **会话管理**；约 **34%** 的缺陷导致 **共享体验彻底破坏**。提供了针对 **分布式实时 3D** 系统的 **专属测试/调试** 建议。  

**共同点**：三篇均以 **真实用户/开发者** 为中心，揭示 **AI 工具的使用情境**、**接受度边界** 与 **潜在风险**，为 **教学设计**、**工具集成** 与 **新型交互系统** 的安全可靠性提供依据。  

### 5. 软件供应链安全、依赖管理与许可证合规（方向 4）  
- **《PyTrim: A Practical Tool for Reducing Python Dependency Bloat》**  
  - **系统**：端到端自动化 **依赖瘦身**，从 **源码**、**requirements.txt**、**setup.py** 等多类文件删除未使用的 import 与包声明。加入 **动态分析** 提升召回率，满足 **98.3%** 的人工改动复现率，在 971 个开源项目中成功瘦身 39 项，已有 6 项 PR 被合并。  
- **《Maven‑Lockfile: High Integrity Rebuild of Past Java Releases》**  
  - **创新**：为 **Maven** 引入 **锁文件（lockfile）**，记录 **全部直接与传递依赖的 checksum**，支持 **历史版本重建** 与 **篡改检测**，提升 Java 项目的 **构建可重复性** 与 **供应链完整性**。  
- **《Developers' Perspectives on Software Licensing: Current Practices, Challenges, and Tools》**  
  - **调研**：对 58 名开发者 + 7 次深度访谈，抽炼出 **13 条关键发现**，包括 **许可证认知差异、兼容性检查困难、工具使用障碍** 等，为后续 **许可证合规工具** 与 **教育材料** 指出方向。  
- **《CodeGenLink: …》**（见上文）同样提供 **生成代码的版权溯源**，补足 LLM 代码使用的 **许可证风险**。  
- **《Deciphering WONTFIX: …》**  
  - **洞察**：约 **30%** 的项目使用 **wontfix** 标记，主要在用户提交的 Bug/Feature 中出现，背后原因涉及 **资源限制、维护者策略** 等八大主题，提醒项目管理者在 **资源分配** 与 **社区沟通** 中需更透明。  

**共性**：四篇围绕 **依赖/构建的可追溯性** 与 **许可证合规**，通过 **自动化工具**（PyTrim、Maven‑Lockfile、CodeGenLink）和 **人因调研**（Licensing Survey、Wontfix Study）共同提升 **供应链安全** 与 **开源社区治理**。  

### 6. AI 与嵌入式/实时系统（方向 5）  
- **《Architectural Transformations and Emerging Verification Demands in AI‑Enabled Cyber‑Physical Systems》**  
  - **焦点**：对比 **AI‑驱动** 与 **传统** 控制模型在 **Simulink** 中的架构差异，分析对 **系统验证**（如时序、鲁棒性）提出的新需求。强调 AI 引入的 **适应性提升** 同时带来 **验证复杂度** 增大。  
- **《When Shared Worlds Break》**（见上文）在 **多用户 XR**（高度实时的 CPS）中揭示 **同步与会话管理** 的缺陷，为 **实时分布式系统** 的 **缺陷定位** 与 **验证** 提供经验。  

**共性**：两篇均指出 **AI 引入的实时系统** 必须在 **架构层面重新评估验证需求**，
