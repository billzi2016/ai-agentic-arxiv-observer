# 2025-11-04 · cs.SE · Part 1/1

> 论文数：17 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑11‑04 cs.SE 科研动态报告  

（本报告基于当日 arXiv 上 **cs.SE** 类别全部 17 篇论文的标题与摘要撰写，严格忠实原文信息；所有专有名词、模型名称、数据集以及方法名称均保留原英文，无译注。）

---

## 一、热点方向概览  

| 方向 | 关键议题 | 代表性论文 |
|------|----------|-----------|
| **LLM 在软件工程中的深度渗透** | ① 代码推理的置信度与校准 ② 自动化审查/评估（assurance case、release note、代码可读性） ③ 多语言/多任务基准构建 ④ 人机交互行为模型 | 1、2、3、4、5、8、15 |
| **面向迭代与特征驱动的开发框架** | 将 LLM 代理嵌入软件开发流程，强调特征依赖、上下文传播、迭代反馈 | 4、5、14 |
| **形式化与安全分析** | 连续回归测试的形式化、差分模糊风险估计、变异感知的 Assurance Case、早期功能安全分析的 MBSE 融合 | 10、12、16、17 |
| **组织与人因视角的 SE 实践** | 连续工程在复杂组织的落地困境、自闭症从业者的优势与需求、教育者面临的挑战、ML 系统质量评估 | 6、9、11、13 |
| **新工具/基准的建设** | C# 软件工程基准（SWE‑Sharp‑Bench）、Release Note 生成基准（ReleaseEval） | 3、8 |

> **科普提示**：  
> - **LLM（Large Language Model）** 是指拥有数十亿至上千亿参数的预训练语言模型，能够理解并生成自然语言或代码。  
> - **置信度（confidence）** 在机器学习中常用来衡量模型输出的可靠程度，常用 **ECE（Expected Calibration Error）**、**Brier Score** 等指标进行量化。  
> - **Assurance Case** 是一种结构化的证据体系，用来证明系统满足安全/可靠性等非功能需求。  
> - **MBSE（Model‑Based Systems Engineering）** 强调以模型为中心进行系统全生命周期设计，能够在早期捕获安全风险。  

---

## 二、代表性工作深度剖析  

### 2.1 LLM 可信度评估与提升  
| 论文 | 核心贡献 | 方法亮点 | 实验/结果 |
|------|----------|----------|-----------|
| **[1] Open the Oyster** | 首次系统化评估主流 LLM 在代码推理任务中的置信度可靠性；提出 **置信度分析与增强框架**，包括 **prompt 重新评估策略** 与 **数学校准（Platt Scaling）** 两大手段。 | - 对 **DeepSeek‑Reasoner**、GPT‑4 系列等 7 种模型在多任务（代码补全、错误定位等）上的置信度进行大规模实验。<br>- 通过 **Hybrid Strategy**（重新评估提示 + Platt Scaling）提升置信度。 | - DeepSeek‑Reasoner 在 **ECE**、**Brier Score**、**Performance Score** 上分别领先 0.680、0.636、13.652。<br>- Hybrid Strategy 相比原始模型提升 0.541（ECE）、0.628（Brier）、15.084（Performance）。 |
| **[2] LLMs as Judges** | 将 LLM 用作 **assurance case 评审** 的“法官”，提出基于 **谓词规则** 的审查准则，实现自动化审阅。 | - 将传统审查标准形式化为可嵌入 Prompt 的 **predicate‑based rules**。<br>- 对 **GPT‑4o、GPT‑4.1、DeepSeek‑R1、Gemini 2.0 Flash** 四款前沿模型进行比较。 | - DeepSeek‑R1 略胜 GPT‑4.1，均显著优于其他模型。<br>- 实验表明 LLM 能在多数情形提供高质量审查，但仍需人工后处理。 |
| **[8] ReleaseEval** | 发布 **ReleaseEval**——首个覆盖 **commit‑tree** 与 **diff** 粒度的 **Release Note 自动生成** 基准。 | - 三种输入层级：<br>1) **commit2sum**（仅提交信息）<br>2) **tree2sum**（加入提交树结构）<br>3) **diff2sum**（利用代码差分）。<br>- 支持 **94,987** 条 Release Note（3,369 个仓库，6 种语言）。 | - 大模型在 **tree2sum** 上取得显著优势，仍在 **diff2sum** 上表现欠佳，揭示对细粒度代码差分的抽象仍是瓶颈。 |
| **[15] Code Comprehension with GitHub Copilot** | 通过对比 **有/无 Copilot** 的实验，发现 **性能提升与代码理解呈现“解耦”**：速度与正确率提升，但对整体理解无显著帮助。 | - 引入 **Verification Loop** 行为指标：学生主动审查 Copilot 生成代码的次数。<br>- 统计 **相关系数** 与 **p‑value**，验证行为与理解的因果关系。 | - 绩效提升显著（p < 0.001），但 **reverse‑engineering 理解** 与性能呈负相关 (ρ = ‑0.57, p = 0.026)。<br>- 高理解组的 Verification Loop 次数是低理解组的 **4.7 倍**（r = 0.96），说明主动验证是关键。 |

**共性**：这些工作均把 **LLM 输出的可信度/质量** 视为可度量、可校准的对象，借助 **校准技术（Platt Scaling）**、**结构化规则** 或 **行为分析** 提升或评估其可靠性。**差异** 在于关注点：①（1）聚焦代码推理的置信度指标；②（2）聚焦审查合规性；③（8）聚焦文档生成的上下文层级；④（15）聚焦人机交互行为对认知的影响。

---

### 2.2 LLM‑驱动的迭代开发与软件架构自动化  

| 论文 | 核心贡献 | 方法亮点 | 实验/结果 |
|------|----------|----------|-----------|
| **[4] EvoDev** | 首个 **特征驱动迭代** 开发框架，将 LLM 代理嵌入 **Feature Map（有向无环图）**，显式建模特征依赖并实现跨迭代上下文传播。 | - **Feature Map**：节点保存业务、设计、代码多层信息；依赖边实现信息流动。<br>- 与单一流水线的 **Claude Code** 基线对比，显著提升。 | - 在 Android 复杂任务上超越 Claude Code **56.8%**。<br>- 同一基础 LLM 在 EvoDev 环境下提升 **16.0%–76.6%**（基于不同底层模型）。 |
| **[5] Who's Who?** | 扩展 **ExArch**（LLM‑驱动的架构实体抽取）并提出 **ArTEMiS**（基于语义推理的实体匹配），实现 **SAD ↔ 源代码** 之间的 **Traceability Link Recovery (TLR)**。 | - ExArch 自动生成 **Software Architecture Models (SAMs)**，无需人工建模。<br>- ArTEMiS 将 LLM 识别的实体与 SAM 中实体进行语义匹配。 | - 与 **SWATTR**（传统启发式）持平（F1 = 0.81），与 **TransArC**（需手工 SAM）相近（F1 = 0.86）。<br>- 两者组合超越 **ArDoCode**（无手工 SAM 的最佳基线）。 |
| **[14] AgentSLA** | 提出 **AI Agent SLA** 的概念框架：基于 **ISO/IEC 25010** 定义 **质量模型**，并研发 **DSL**（Domain‑Specific Language）用于描述 AI Agent 的 **QoS** 与 **SLA**。 | - 将传统软件质量属性（功能性、可靠性、可维护性等）映射到 **AI Agent** 上。<br>- DSL 使得服务提供者与使用者能够在 **Agent‑as‑a‑Service** 场景下签订、监控 SLA。 | - 论文为后续 AI Agent 质量保证提供统一语言与评估基准，尚未给出实验评估。 |

**共性**：三篇论文都围绕 **“自动化、结构化、可追溯”** 三大目标，使用 LLM 进行 **实体抽取/代码生成**，并通过 **图结构（Feature Map、SAM）** 或 **DSL** 将人类需求系统化，提升大型、复杂项目的 **可维护性** 与 **可验证性**。

---

### 2.3 多语言/任务基准的建设  

| 论文 | 核心贡献 | 方法亮点 | 数据规模 |
|------|----------|----------|----------|
| **[3] SWE‑Sharp‑Bench** | 首个针对 **C#** 的 **软件工程基准**（150 例，来源 17 个仓库），填补 Python/Java/C 之外的空白。 | - 完全可复现的 **curation pipeline**，保证基准的可维护性。<br>- 与 **SWE‑Bench (Python)** 对比揭示 **语言差距**（Python 70% 解答率 vs C# 40%）。 | 150 任务，覆盖常见 C# 开发场景（API 调用、错误定位、单元测试等）。 |
| **[8] ReleaseEval** | 如上所述，提供 **4‑级输入粒度** 与 **跨 6 种语言** 的大型 Release Note 数据集。 | - 明确区分 **commit‑level、tree‑level、diff‑level** 三种生成难度。<br>- 开放许可、易复现，推动后续工作对比。 | 94,987 条 Release Note，3,369 个仓库，涵盖 Java、Python、Go、JS、C#、Ruby。 |

**趋势**：基准数据集向 **多语言、多粒度** 演进，旨在消除 **“语言偏倚”** 与 **“任务单一化”**，并提供 **结构化上下文**（如 commit 树、代码 diff）以推动 LLM 更深层次的语义理解。

---

### 2.4 形式化、风险与安全分析  

| 论文 | 核心贡献 | 方法亮点 | 实验/理论成果 |
|------|----------|----------|---------------|
| **[10] Formalizing Regression Testing** | 为 **持续集成 / 敏捷** 环境下的 **回归测试** 提出 **形式化模型**（构建链、回归窗口），兼容经典 **re‑test‑all** 场景。 | - 将每一次 **build** 抽象为 ⟨程序、需求、测试⟩ 三元组。<br>- 通过 **build‑tuple 操作** 表达两大主流回归算法，实现 **无额外假设** 的形式化。 | - 形式化模型经 **soundness** 与 **completeness** 证明，保证与传统算法等价。 |
| **[12] Early‑Stage Functional Safety Analysis** | 系统对 **FMEA、FHA、FFIP** 三类早期安全分析技术进行 **能力对标**，并调研其在 **MBSE** 中的集成现状。 | - 通过两阶段研究：① 对比技术流程与局限性；② 梳理 **MBSE‑integration** 方式（模型间转换、外部算法、内建组件、手工绘图）。 | - 发现 **FFIP** 在捕获系统二阶故障传播方面最具潜力；而 **MBSE** 主要围绕 **FMEA** 实现，缺少统一标准。 |
| **[16] Risk Estimation in Differential Fuzzing via EVT** | 将 **极值理论（Extreme Value Theory, EVT）** 引入 **差分模糊**，用于估计在未观察到 bug 时继续模糊的风险上界。 | - 把 **最大观察差值** 视作 EVT 的极值分布样本，拟合 **Gumbel / Weibull / Fréchet** 等分布。<br>- 与 **Markov、Chebyshev、Bayes factor** 基准作比较。 | - 在 14.3% 的实验中 EVT 超越基线，64.2% 持平。<br>- 在真实 Java 库上实现 **提前停止**，平均节省 **数千万** 条字节码执行。 |
| **[17] Assurance Case Development for Evolving SPLs** | 为 **软件产品线（SPL）** 提出 **变异感知的 Assurance Case** 形式化语言及 **回归分析** 方法，实现单一 AC 覆盖全体产品。 | - **Variability‑aware AC**：在 AC 中显式建模特征变体。<br>- **Template‑based lifting**：把基于单产品的 AC 模板提升为 SPL 级别。<br>- 开发 **model‑based assurance management tool** 并在 **医用设备** 产品线上演示。 | - 形式化语言支持 **可验证的变体回归**，为后续 SPL 安全认证提供理论基础。 |

**共性**：这些工作都强调 **“可度量、可证明、可预测”** 的安全/质量属性，利用 **数学模型（EVT、形式化逻辑、变异语义）** 为 **持续交付/演化系统** 提供风险界定。**差异** 在于关注层次：回归测试关注 **持续集成** 过程；安全分析聚焦 **早期需求/模型层面**；差分模糊聚焦 **动态安全检测的统计置信度**；SPL Assurance Case 目标是 **跨变体的证据统一管理**。

---

### 2.5 人因、组织与教育视角的实证研究  

| 论文 | 研究对象 | 关键发现 | 实践意义 |
|------|----------|----------|----------|
| **[6] When Continuous Delivery Is Not an Option** | 四家不同行业的大型组织（自动化、汽车、零售、化工） | - **组织准备度、跨组织依赖、客户需求** 是
