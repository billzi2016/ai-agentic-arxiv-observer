# 2018-08-24 · cs.PL · Part 1/1

> 论文数：7 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2018‑08‑24 cs.PL（Programming Languages）研究动态报告  

## 一、整体概览  
当日共收录 **7 篇** 论文，涵盖四大研究主题：

| 序号 | 主题方向 | 代表论文 |
|------|----------|----------|
| 1 | **非确定性执行与重写系统** | “Making Bubbling Practical”、 “Towards a constraint solver for proving confluence …” |
| 2 | **语言工具与交互平台** | “Using SWISH to realise interactive web based tutorials …”、 “Functional Federated Learning in Erlang (ffl‑erl)”、 “Code Generation for Higher Inductive Types” |
| 3 | **面向对象与类型系统的扩展** | “Reference Type Logic Variables …”、 “When You Should Use Lists in Haskell (Mostly, You Should Not)” |
| 4 | **函数式语言在实际工作负载中的适配** | “Functional Federated Learning in Erlang (ffl‑erl)”（同上） |

下面分别对每个主题进行详细阐述，随后给出每篇论文的核心贡献、实现要点及实验/应用场景，并归纳值得关注的趋势。

---

## 二、热点方向与代表性工作  

### 1. 非确定性执行与重写系统  
非确定性（nondeterminism）是函数式逻辑语言（如 Curry、CHR）与并行/分布式计算的核心难题。该方向主要关注 **如何在保持语义正确性的前提下，用局部信息完成全局重写**。  

- **“Making Bubbling Practical”**（[1]）  
  - **核心问题**：传统 *bubbling*（将非确定性步骤提升到图结构的更高层）在执行时需要访问**整张计算图的上下文**，导致实际实现成本高，难以与局部化的 backtracking、pull‑tabbing 竞争。  
  - **创新方法**：为每个图节点额外保存 **dominator**（支配节点）属性，并在每一次 rewrite 或 bubbling 步骤中 **维护** 该属性。这样，当需要执行 bubbling 时，支配节点可以 **零成本** 取得，从而只依赖**局部邻域**的信息。  
  - **理论意义**：证明了在保持原有 **正确性**（graph transformation 的语义保真）前提下，bubbling 也能 **局部化**，从而在理论上达到与 backtracking、pull‑tabbing 同等的时间复杂度。  
  - **应用场景**：适用于实现 **函数逻辑语言的非确定性求值**（如 Curry）的运行时系统，尤其在需要高并发或分布式执行的环境中。

- **“Towards a constraint solver for proving confluence …”**（[3]）  
  - **核心问题**：**并发/非确定性程序的收敛性（confluence）** 是保证程序行为独立于调度策略的关键，但在 **Constraint Handling Rules (CHR)** 中，现有的可判定性方法多针对理想化、无约束的子集，难以直接用于实际 Prolog‑based 实现。  
  - **创新方法**：在 **元层约束语言** 中对 **invariants**（不变式）和 **equivalences**（等价关系）进行形式化描述，进而把 **confluence modulo equivalence**（在等价层面上的收敛性）转化为可在约束求解器中求解的 **判定问题**。该工作在前期理论成果的基础上，向 **可实现的工具链**迈进。  
  - **实验/实现**：虽在摘要中未给出具体实现细节，但已经明确提出“向实际实现拓展”，暗示正在构建可用于 **CHR 程序的自动化收敛性检测** 的原型系统。  
  - **意义**：为 **CHR 程序的可靠性** 提供了更实际的验证手段，尤其对需要严格并行化或分布式执行的业务规则系统（如金融风控、调度系统）有直接价值。

> **共同点**：两篇论文都聚焦于 **局部化信息的利用** 来降低非确定性求解的开销——[1] 把图结构的支配信息显式化；[3] 把全局的收敛性判定转化为局部约束求解。两者的技术路线虽不同（图变换 vs 约束求解），但都在为 **函数逻辑/重写语言的高效实现提供理论与工具支撑**。

### 2. 语言工具与交互平台  

#### 2.1 基于 Web 的 Prolog 教学与实验环境  
- **论文**：“Using SWISH to realise interactive web based tutorials for logic based languages” （[2]）  
- **系统概览**：  
  - **SWISH** = **S**WI‑Prolog **W**eb **I**nteractive **S**hared **H**ost。由 **SWI‑Prolog**（后端）和 **JavaScript**（前端）构成的完整 Web 堆栈。  
  - **特性**：多用户共享同一个代码/文档实例、支持即点即跑、输出可渲染为表格、图形等网页元素。  
  - **可扩展性**：可插件式加入 **Prolog 扩展**（如 **Probabilistic Logic Programming (PLP)**、**Logic Production System (LPS)**），实现针对特定子语言的交互式教程站点。  
- **案例**：文章展示了 **PLP** 与 **LPS** 的两套教学页面，说明 SWISH 能把 **科研代码** 与 **教学演示** 无缝合并。  
- **影响**：为 **逻辑编程教育** 提供了 **即开即用** 的云端实验平台，降低了传统本地 IDE 的部署成本，并且为未来的 **可交互学术出版**（可执行论文）奠定基础。

#### 2.2 Erlang 在联邦学习（Federated Learning）中的实践  
- **论文**：“Functional Federated Learning in Erlang (ffl‑erl)”（[4]）  
- **背景**：联邦学习是一种 **分布式机器学习** 方案，模型更新在客户端本地完成，服务器仅聚合权重。传统实现多采用 Python / TensorFlow。  
- **贡献**：  
  - 设计并实现 **ffl‑erl**，一个 **全 Erlang**（或者 Erlang + C）实现的联邦学习框架。  
  - 两种实现路径：① **全 Erlang**，所有节点（服务器、客户端）均用 Erlang 编写；② **混合模式**，Erlang 负责调度与通信，数值计算委托给 **C**（通过 NIF 或 Port）。  
  - 提供 **并发实现**（单机多进程）和 **分布式实现**（跨节点网络），展示了 Erlang 在 **高并发、容错** 方面的优势。  
- **实验**：在两个场景下对比 **执行时间** 与 **开发效率**。结果表明 Erlang 虽有 **性能惩罚**（比 C 慢），但在 **语言简洁性、快速原型** 与 **分布式可靠性** 上具有显著优势，适合对 **吞吐量要求不极端** 的实际联邦学习任务。  
- **意义**：打开了 **函数式/并发语言** 在机器学习基础设施中的新视角，提示 **Erlang** 也能在 **ML 系统** 中承担 **调度与通信** 的角色。

#### 2.3 Agda 中高阶归纳类型（Higher Inductive Types）的代码生成  
- **论文**：“Code Generation for Higher Inductive Types” （[7]）  
- **技术背景**：**Higher Inductive Types (HITs)** 是 Homotopy Type Theory (HoTT) 中的核心概念，允许在类型层面直接声明 **路径（identifications）**，但在现有成熟的依赖类型语言（如 Agda、Coq）中只能通过繁琐的 **手工编码** 来近似实现。  
- **创新**：利用 **Agda 的元编程（metaprogramming）**，实现了一个 **库**，能够把 **HIT 的声明** 自动展开为等价的 **普通 inductive type + 辅助等式**。用户只需要写极少的 DSL 语法，库便负责生成所有必需的 **构造子、消除子、路径等价** 代码。  
- **实际价值**：大幅降低了 **HIT** 在 **Agda** 项目中的 **出错率** 与 **开发成本**，促进了 HoTT 研究者在现有工具链上进行实验。  

> **统一趋势**：三篇工具类论文均**降低使用门槛**：SWISH 把 Prolog 推向 Web 教学、ffl‑erl 把 Erlang 引入 ML 场景、Agda HIT 代码生成把高阶类型搬进成熟实现。它们共同展示了 **“语言+元编程+平台化”** 正在成为 **程序语言研究** 的重要方向。

### 3. 面向对象与类型系统的扩展  

#### 3.1 引入引用类型的逻辑变量  
- **论文**：“Reference Type Logic Variables in Constraint‑logic Object‑oriented Programming”（[5]）  
- **动机**：在 **Muli** 等约束逻辑面向对象语言中，逻辑变量只能是 **基本类型**（int、bool 等），导致 **对象层次** 只能在确定状态下使用，限制了对 **复杂业务模型**（如层次化实体、图结构）的表达。  
- **贡献**：提出 **reference‑type logic variable** 的概念，使 **任意类层次** 的对象实例可被视为 **逻辑未知**，并在 **约束求解** 时保留其 **运行时类型信息**。  
- **关键技术**：  
  - 为每个 **逻辑对象** 维护 **潜在类型集合** 与 **可调用成员列表**。  
  - 在 **方法调用**、**属性访问**、**类型判等**（instanceof）等操作时，定义 **延迟求值** 与 **约束传播** 规则，使程序能够在求解过程中逐步 **细化** 对象的具体类型。  
  - 讨论 **相等性**（equality）在引用逻辑变量上的语义，确保 **约束求解器** 能将“相同对象”与“不同对象”的约束正确映射。  
- **实现视角**：提供了 **执行环境层面的处理方案**（如改造运行时的对象表），但未给出完整的实现或基准。  

#### 3.2 Haskell 列表的使用警示  
- **论文**：“When You Should Use Lists in Haskell (Mostly, You Should Not)”（[6]）  
- **核心观点**：作者回顾 **Haskell** 语言和其标准库的演化，指出 **列表（[a]）** 由于其 **线性链表** 的实现特性，在多数 **大规模数据处理** 场景下性能不佳，却仍被过度使用。  
- **建议**：  
  - 在需要 **随机访问**、**高效拼接** 或 **大规模并行计算** 时，推荐使用 **Vector、ByteString、Sequence** 等更适配的容器。  
  - 通过 **历史回顾**（如早期 `Data.List` 的设计）和 **当前库的发展**（如 `containers`、`vector`），帮助开发者建立 **容器选择的经验模型**。  
- **学术价值**：虽然本身不提出新算法，但提供了 **实践性原则**，对 **函数式编程教育** 与 **代码审计** 具有指导意义。

> **共性**：两篇论文都在 **语言层面的抽象** 与 **实际使用** 之间搭建桥梁——[5] 将对象引用提升为逻辑变量以增强表达力；[6] 则提醒开发者在 **抽象选择** 时考虑底层实现成本。

### 4. 函数式语言在实际工作负载中的适配  
此主题主要由 **[4]** 的 Erlang 联邦学习实验支撑，体现 **函数式/并发语言** 向 **机器学习系统** 延伸的可能性。它与 **[1]、[3]** 中对 **非确定性执行** 的底层技术形成呼应，暗示 **函数式语言的抽象优势**（如**不可变状态、消息传递**）正在被探索用于 **分布式学习**、**并行推理** 等新场景。

---

## 三、每篇论文的核心贡献与细节（按序号）

| # | 论文标题 | 关键贡献 | 方法/实现要点 | 任务/实验场景 | 潜在影响 |
|---|----------|----------|---------------|--------------|----------|
| **1** | **Making Bubbling Practical** | 将 **bubbling** 变为只访问 **局部信息** 的运行时技术。 | 为每个图节点添加 **dominator** 属性；在 rewrite/bubbling 时维护该属性，使 bubble 时支配节点即时可得。 | 在函数逻辑语言（如 Curry）的 **非确定性求值** 中实现 **局部化** 的图变换。 | 为 **函数逻辑语言的运行时** 提供与 backtracking、pull‑tabbing 竞争的实现路径。 |
| **2** | **Using SWISH to realise interactive web based tutorials for logic based languages** | 开发 **SWISH**：基于 **SWI‑Prolog** 与 **JavaScript** 的 **Web 交互式 Prolog 环境**，并支持 **PLP** 与 **LPS** 扩展的教学站点。 | Web 服务器提供多用户会话；前端渲染文本、表格、图形；插件式加载语言扩展。 | 教育场景：交互式教程、在线实验；也可用于 **可执行论文**。 | 降低 Prolog 教学门槛，推动 **云端逻辑编程** 与 **可复现研究**。 |
| **3** | **Towards a constraint solver for proving confluence with invariant and equivalence of realistic CHR programs** | 提出 **元层约束语言** 用于表达 **invariants** 与 **equivalences**，并将 **confluence modulo equivalence** 转化为可求解的约束问题。 | 设计约束语言、定义语义映射、扩展之前的理论框架；指向实际工具实现。 | 对 **CHR** 程序（规则系统）进行 **收敛性验证**，尤其是 **终止且具不变式** 的程序。 | 为 **CHR** 的安全并行化、业务规则验证提供自动化手段。 |
| **4** | **Functional Federated Learning in Erlang (ffl‑erl)** | 实现 **ffl‑erl** 框架，展示 **Erlang** 在 **联邦学习** 中的可行性，提供全 Erlang 与 Erlang+ C 两种模式的并发/分布式实现。 | 使用 Erlang 的 **actor‑model** 进行节点通信；在 C 模式下通过 NIF/Port 调用高性能数值库；对比性能与开发成本。 | 两种实验场景：全部 Erlang VS Erlang 协调 C 计算；评估 **吞吐量、延迟、开发效率**。 | 为 **函数式/并发语言** 在 **机器学习基础设施** 中的应用提供案例，促使更多语言探索跨域集成。 |
| **5** | **Reference Type Logic Variables in Constraint‑logic Object‑oriented Programming** | 引入 **引用类型逻辑变量**，允许任意类层次的对象作为逻辑未知，并给出 **约束求解** 与 **运行时交互** 的处理方案。 | 为对象保留 **潜在类型集合**，定义 **方法调用、字段访问、类型判断** 的延迟求值规则；讨论 **
