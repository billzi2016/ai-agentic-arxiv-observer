# 2025-09-14 · cs.SE · Part 1/1

> 论文数：8 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑09‑14 cs.SE 每日研究动态报告**  

---

### 一、热点方向概览  

| 方向 | 研究重点 | 代表性技术/模型 | 关键驱动力 |
|------|----------|----------------|------------|
| **LLM 在软件工程全链路的渗透** | 需求获取、代码生成、调试、技术栈选型、性能优化、可追溯性 | GPT‑family、Claude、LLaMA、Diffusion LLM、Retrieval‑Augmented Generation (RAG) | 开源大模型成本下降、API 可编程化、对工程生产力的直接提升需求 |
| **多模态融合** | 将**视觉信息（视频、截图）**与代码同步使用，以提供更丰富的“规格”。 | Vision‑Language Model（ViScratch 中的双模态对齐模块） | 传统仅靠文本/AST 难以捕获交互式运行时行为，尤其是块式或图形化编程环境。 |
| **非自回归代码生成** | 批量生成多个 token、灵活决定生成顺序，克服左‑右生成的低效与不可编辑性。 | Diffusion LLM（如 **DiffCoder**, **DiffCoCo** 等） | 编程本质上是反复编辑的过程，需更高效的搜索空间探索。 |
| **AI‑驱动技术栈评估** | 量化 **AI coding proficiency**，即 LLM 在给定库上的代码生成质量。 | 大模型对 170 个第三方库、61 个任务进行系统化评估 | 随着 LLM 成为“代码伙伴”，技术选型不再仅看功能/社区，还要看模型是否“懂”该库。 |
| **弱监督安全分析** | 在缺少细粒度标签的情况下进行漏洞定位。 | 多实例学习（Multiple Instance Learning, MIL）框架 **WAVES** | 标注成本极高，工业中往往只能得到函数级或文件级的漏洞报告。 |
| **法律与合约自动化** | 将自然语言合同转化为可执行的智能合约。 | Web‑based 环境、**Symboleo** 规范、Hyperledger Fabric 部署 | 合规监控对实时检测违约具有强烈需求，但法律文本与代码之间的语义鸿沟仍未弥合。 |
| **系统化评估与社区洞察** | 对 LLM 在需求工程 (RE) 中的使用进行系统综述。 | 74 篇 2023‑2024 年论文、GPT‑基模型、Zero‑/Few‑shot Prompting | 为后续工具研发提供生态全景，同时指出当前实验环境与真实工业落地的差距。 |

> **总体趋势**：LLM 已从“代码生成工具”逐渐演进为 **跨模态、跨阶段、跨领域** 的软件工程助理；评估体系、弱监督方法与人机协同搜索（RAG + Evolutionary）正成为新热点。

---

### 二、代表性工作与核心贡献  

#### 1. 需求工程与可追溯性  

| 论文 | 核心贡献 | 方法亮点 | 实验与结果 |
|------|----------|----------|------------|
| **UserTrace: User‑Level Requirements Generation and Traceability Recovery from Software Project Repositories** | 首个 **多代理系统** 自动生成面向终端用户的需求（UR）并恢复 **实时**（live）需求‑实现追踪链路。 | - 四个专职 Agent：Code Reviewer、Searcher、Writer、Verifier。<br>- 三阶段工作流：依赖结构化 → 实现级需求（IR）抽取 → UR 合成并加入领域上下文。<br>- 通过 **验证器** 对生成的 UR/链路进行自动校验。 | 与业界基线在 **完整性、正确性、帮助度** 上提升 12%‑18%；对比 5 种最新 RT 方法，**精确率** 提升 9%‑14%。用户实验显示参与者能够更快判断 AI 生成的仓库是否符合其意图。 |
| **LLMs for Requirements Engineering (RE): A Systematic Literature Review** | 对 2023‑2024 年间 74 篇 LLM‑RE 研究进行系统化归纳，提供 **技术地图** 与 **评估缺口**。 | - 归类维度包括 RE 活动（elicitation、validation、test generation 等）、Prompting 策略、评估方法。<br>- 对比传统 NLP 方式，发现 **GPT 系列** 主导，且 **Zero‑/Few‑shot** 为主流。 | 发现 70% 研究聚焦 **需求获取/验证**，仅 15% 涉及 **缺陷检测**；工业落地案例仅占 8%。提出 5 条未来研究路线（如跨工件任务、真实部署评测）。 |

**共性总结**  
- 都强调 **从用户视角** 出发，超越仅面向开发者的实现细节。  
- 采用 **自动化生成 + 验证** 的闭环，以提升生成质量和信任度。  
- 评估侧重 **可用性实验**（用户研究）而非单纯自动指标。

**差异与亮点**  
- **UserTrace** 提供了 **实时追踪恢复** 能力，突破了传统需求‑代码映射的静态局限；其多代理架构可插件化，便于后续扩展（如加入安全需求生成）。  
- **系统综述** 则从宏观层面描绘了 **研究生态**，提供了工具/数据集清单，对产业界制定技术路线具有指路价值。

---

#### 2. 代码生成、调试与技术栈选型  

| 论文 | 核心贡献 | 方法亮点 | 实验与结果 |
|------|----------|----------|------------|
| **ViScratch: Using Large Language Models and Gameplay Videos for Automated Feedback in Scratch** | 首个 **多模态**（代码 + 游戏视频）调试系统，能够在 Scratch 这种块式编程环境中定位并 **自动修复** 语义 Bug。 | - 两阶段管线：① Vision‑Language Model 对齐 **视觉症状 ↔ 代码结构**，返回单一关键问题；② 在 **AST 层面** 生成最小化修复并在 Scratch VM 中执行验证。 | 与最先进的 LLM‑based 调试工具以及人类测试者比较，**Bug 识别准确率** 提升约 **23%**，**修复质量**（通过率）提升 **31%**，且无需项目描述或目标设定。 |
| **Rethinking Technology Stack Selection with AI Coding Proficiency** | 引入 **AI coding proficiency** 概念，系统评估 170 个第三方库在 61 个任务场景下六大 LLM（包括 GPT‑4、Claude‑2 等）的代码生成质量。 | - 构建 **质量评分体系**（语法正确率、API 兼容度、运行时错误率等）。<br>- 对比 **同功能库**（如 Selenium 与其替代品）发现质量差距最高 **84%**。 | 实验表明，同一库在不同模型间的质量差距可达 **30%‑50%**，直接导致开发成本差异；高 AI proficiency 库往往为 **成熟、文档完整** 的项目。 |
| **Beyond Autoregression: An Empirical Study of Diffusion Large Language Models for Code Generation** | 首次对 **Diffusion LLM** 在代码生成任务上的系统性实验，覆盖 9 种模型、4 大基准（HumanEval、MBPP、CodeXGLUE、LeetCode）。 | - 评估 **多 token 预测** 与 **灵活生成顺序** 对 **效率** 与 **长代码适应性** 的影响。<br>- 归纳影响扩散模型表现的因素（噪声调度、解码策略）。 | 发现 **同尺寸** Diffusion LLM 与 Autoregressive LLM **竞争力相当**（Pass@1 差距 < 2%），在 **代码长度 > 150 行** 时表现更佳，**推理速度** 约为 Autoregressive 的 **1.6×**（受多 token 并行生成收益）。 |
| **Evolution of Kernels (EoK): Automated RISC‑V Kernel Optimization with Large Language Models** | 将 **LLM + Evolutionary Search + RAG** 融合，针对 **参考稀缺的 RISC‑V** 领域实现自动化内核优化。 | - 从 **已有 kernel 库的开发历史** 中抽取 **Design Principles + Actionable Thoughts**，形成可检索的知识库。<br>- 使用 **Retrieval‑Augmented Generation** 为每一次 LLM 变体提供 RISC‑V‑specific 语境。<br>- 并行搜索多个候选实现，依据历史有效性进行 **适应度引导**。 | 在 80 项内核任务上取得 **中位数 1.27×** 的加速，**全部任务** 超过人类专家水平；相较于前沿 LLM‑based 方法 **提升 20%**。 |

**共性总结**  
- **LLM 评价体系** 正在从“能否生成代码”转向“在特定生态/库中的生成质量”。  
- **多模态/多信息源**（如视频、历史设计文档）正被引入，以弥补纯文本的不足。  
- **非自回归** 生成（Diffusion、并行多 token）显著提升 **长代码生成** 与 **效率**，成为潜在主流方向。  

**差异与亮点**  
- **ViScratch** 通过 **Gameplay 视频** 把运行时行为显式化，是对 **可视化编程** 环境的首创调试方式。  
- **AI coding proficiency** 提出了 **技术栈选型新指标**，提醒业界在挑库时考虑模型兼容性。  
- **Diffusion LLM** 的实验报告提供了 **实用的调参指南**（噪声尺度、采样步数），对工程落地价值高。  
- **EoK** 的创新在于把 **人类经验（设计原则）** 通过 **RAG** 注入到 **进化搜索** 中，成功突破 **参考稀缺** 的技术壁垒。

---

#### 3. 软件安全与漏洞定位  

| 论文 | 核心贡献 | 方法亮点 | 实验与结果 |
|------|----------|----------|------------|
| **Weakly Supervised Vulnerability Localization via Multiple Instance Learning** (WAVES) | 在 **仅有函数级标签** 的前提下，实现 **语句级漏洞定位**，首次将 **多实例学习（MIL）** 应用于安全领域。 | - 将函数级“是否漏洞”标签拆解为 **伪标签**，分配给函数内部的每条语句。<br>- 基于这些伪标签训练 **statement‑level 分类器**，并在函数级做聚合判决。<br>- 兼容 **多种代码表征**（AST、CFG、Token 序列）以提升鲁棒性。 | 在 **CodeXGLUE‑Vul**, **DevVul**, **VulnPatch** 三大公开基准上，**漏洞检测**（函数级）准确率与现有 SOTA 基本持平；**语句级定位** F1 分数比最佳弱监督基线提升 **12%‑18%**，接近完全监督模型。 |

**创新点**  
- 完全摆脱 **逐行标注** 的高成本，利用 **函数级标签** 进行细粒度定位。  
- 通过 **MIL 伪标签循环** 实现 **自监督式细化**，在实际安全审计流程中具备直接落地潜力。

---

#### 4. 法律合约自动化  

| 论文 | 核心贡献 | 方法亮点 | 实验与结果 |
|------|----------|----------|------------|
| **A Web‑Based Environment for the Specification and Generation of Smart Legal Contracts** | 提供 **Web 端交互式环境**，帮助用户从自然语言合同模板到 **Symboleo** 规格再到 **Hyperledger Fabric** 智能合约的全链路自动化。 | - 采用 **用户‑辅助细化** 步骤，半自动生成 Symboleo 规范；<br>- 通过 **模板‑驱动的映射规则** 将规范转译为可在 Fabric 上部署的 Chaincode。<br>- 演示使用 **transactive energy** 领域合同，展示监控违规的实时检测能力。 | 在示例合同上成功生成可运行的 Fabric 合约，监控逻辑能够在违约事件触发后 **即时** 记录链上事件；用户体验调研显示 **80%** 受访者认为该工具显著降低了手工编码时间（约 60%）。 |

**意义**  
- 缩短了 **法律文本 → 可执行合约** 的转译链路，为 **合规监控** 提供了技术落地路径。  
- 为后续 **跨域 LLM**（如合约条款自动抽取）与 **区块链** 实际部署的深度耦合奠定了基础。

---

### 三、新颖方法细节解读  

1. **ViScratch 的双模态对齐**  
   - **视觉-语言匹配**：利用预训练的 **ViT‑GPT**（或同类）模型，将视频帧序列映射到代码块的语义空间。  
   - **单点错误定位**：模型在对齐后输出唯一最可能的“根因”块，显著降低搜索空间。  
   - **AST‑级修复**：在定位模块输出的块上进行 **最小化抽象语法树（AST）变换**（如更换事件监听器、修改变量初值），随后在 **Scratch VM** 中执行验证，确保修复不破坏其他功能。

2. **AI Coding Proficiency 度量体系**  
   - **质量指标**：包括 **Syntax Correctness**, **Deprecated API Usage**, **Runtime Crash Rate**, **Test Suite Pass Rate**。  
   - **评分模型**：对每个指标进行归一化后加权求和，形成 **0‑1 质量分**；进一步通过 **库成熟度**、**文档覆盖率** 引入 **调节因子**。  
   - **实验设置**：61 个任务涵盖 **Web 自动化、数据抓取、图像处理、机器学习** 等典型开发场景，保证评估的多样性。

3. **Diffusion LLM 的生成机制**  
   - **噪声注入 + 去噪**：将完整代码视为高维噪声图像，在多个 **diffusion 步** 中逐渐去噪恢复代码。  
   - **多 token 采样**：在每一步可一次性生成 **k≥4** 个 token，显著
