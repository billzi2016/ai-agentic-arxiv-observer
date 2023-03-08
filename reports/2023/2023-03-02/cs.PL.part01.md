# 2023-03-02 · cs.PL · Part 1/1

> 论文数：6 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑03‑02 cs.PL（程序语言）研究动态报告**  
*基于当日 arXiv 所收录的 6 篇论文（全部标题与摘要），对核心贡献、方法特点、适用场景以及可能的技术走向进行梳理。报告全程中文，专有名词、模型、数据集、语言保持原文（英文）不翻译。*

---

## 一、热点方向概览  

| 方向 | 涉及论文 | 研究动机 | 关键技术关键词 |
|------|----------|----------|----------------|
| **函数式编排 / 分布式系统的统一建模** | [1] HasChor, [2] Intrinsically Typed Sessions With Callbacks | 将分布式系统的多节点行为写成“一段代码”，避免手动同步、错误率高的问题。 | *choreographic programming*, *monad*, *higher‑order choreography*, *location‑polymorphic choreography*, *session types*, *linear types*, *intrinsic typing*, *Agda* |
| **可编程推断与代数效应** | [3] Effect Handlers for Programmable Inference | 为概率编程中的推断算法提供模块化、可组合的实现框架。 | *algebraic effects*, *effect handlers*, *Metropolis‑Hastings*, *particle filtering*, *Haskell library*, *monad transformers* |
| **安全编译与可信 I/O** | [4] Securing Verified IO Programs Against Unverified Code in F* | 让已经在 F* 中形式化验证的 I/O 程序在与未验证代码链接时仍然保持安全性。 | *SCIO* , *higher‑order contracts*, *reference monitoring*, *global trace property*, *Robust Relational Hyperproperty Preservation* |
| **合约语言的实践化** | [5] Developing a Compiler for EROP | 将纸质法律合同抽象为机器可执行的规范，降低合同电子化的成本与出错率。 | *ERO​P* (Events, Rights, Obligations, Prohibitions), *compiler implementation* |
| **效应分离的理论构建** | [6] Separated and Shared Effects in Higher‑Order Languages | 在高阶函数式语言中区分“共享”与“分离”效应，以便进行更细粒度的组合式推理。 | *linear type system*, *probabilistic semantics*, *λ_INI*, *λ_INI²*, *categorical gluing* |

> **总体趋势**：函数式语言的抽象能力继续渗透到分布式编程、会话类型、概率推断以及安全编译等传统系统领域；**代数效应**正被当作替代 **monad transformer** 的新型组织手段；**形式化验证** 与 **安全编译** 的结合正从理论走向可工程化的库/框架；在**智能合约**层面，针对合同本体的专用 DSL 仍处于早期但快速迭代阶段。

下面分别对每篇论文进行详细解读，并对同方向的工作作横向比较。

---

## 二、分布式系统的统一建模：函数式编排与会话类型  

### 1. 代表性工作概述  

| 论文 | 主要贡献 | 方法亮点 | 实验/实现 |
|------|----------|----------|----------|
| **[1] HasChor: Functional Choreographic Programming for All** | 提出了 **monadic** 形式的 **functional choreography**，实现了 **higher‑order** 与 **location‑polymorphic** 编排特性，首次在 Haskell 生态中提供完整库。 | 1️⃣ 将 choreography 直接建模为 **Monad** 中的计算；2️⃣ 支持把 choreography 本身当作参数（higher‑order）；3️⃣ 通过类型抽象实现对 **节点（location）** 的多态化。<br>实现层面，“endpoint projection”——从全局行为生成每个节点的本地代码——被压缩到几行 Haskell 代码，说明概念与实现的高度契合。 | HasChor 作为 Haskell 库发布，可直接在日常 Haskell 项目中使用，未报告额外运行时开销。 |
| **[2] Intrinsically Typed Sessions With Callbacks** | 通过 **inversion‑of‑control** 思路，构造 *intrinsically* session‑typed 程序，使 **线性**（linearity）约束仅在极小的库内部处理，**使用者无法破坏线性**。 | 1️⃣ 线性保证从 **语言层面（Agda）** 嵌入到库中，而不是依赖编译器的特殊线性类型；2️⃣ 支持 **branching、recursion、multichannel、higher‑order session、context‑free sessions**；3️⃣ 多通道实现提供 **deadlock‑free by construction** 的保证。 | 完全基于 **Agda** 的可机器检验代码，所有证明均在 Agda 中完成，展示了形式化验证与可用库的紧密结合。 |

### 2. 方向共性与差异  

| 维度 | **HasChor** | **Intrinsically Typed Sessions** |
|------|-------------|-----------------------------------|
| **目标系统** | 分布式 *编排*（全局行为 → 各节点代码） | 分布式 *通信*（会话通道的线性使用） |
| **核心抽象** | **Monad**（表达 choreography） | **Session types** + **callbacks**（实现逆向控制） |
| **模块化机制** | higher‑order choreography, location‑polymorphism | 通过库封装的 **intrinsic typing**，用户侧看不到线性细节 |
| **实现语言** | Haskell（库） | Agda（可检查代码） |
| **安全/正确性保障** | 通过 Haskell 类型系统与库实现的投影正确性（论文未给出形式化证明） | 完全形式化的 **线性** 与 **deadlock‑free** 证明 |
| **适用场景** | 需要快速原型化的分布式业务逻辑、微服务编排 | 对通信安全性要求极高的协议实现（如金融、嵌入式） |

**趋势解读**：两篇工作都把**“全局视角”**移动到**“函数式抽象”**层面，区别在于 **HasChor** 更关注 **行为编排**（what each node should do），而 **Intrinsically Typed Sessions** 则聚焦 **通信的线性约束**（how messages must flow）。二者的实现风格互补：HasChor 让 Haskell 程序员可直接使用，Intrinsically Typed Sessions 则展示了 **形式化语言（Agda）** 与可工程化库的结合，提示未来可能出现 **“形式化 + 主流语言”** 的混合生态。

---

## 三、可编程推断的代数效应方法  

### 3. 论文核心  

| 论文 | 主要贡献 | 方法特点 | 实验/实现 |
|------|----------|----------|----------|
| **[3] Effect Handlers for Programmable Inference** | 引入 **代数效应（algebraic effects）** 与 **effect handlers** 作为结构化的 **可编程推断** 框架，分别实现 **Metropolis‑Hastings** 与 **particle filtering** 两大推断模式的抽象算法。 | 1️⃣ 通过 **effect signatures** 抽象出推断核心操作（如采样、权重更新等）。<br>2️⃣ **Handlers** 为每种具体实现提供解释（如不同的采样策略）。<br>3️⃣ 与传统 **monad transformer** 对比，强调代数效应在 **代码可读性、模块化组合** 上的优势。 | 在 **Haskell** 中实现的库，展示了两类算法的可组合性（如把 Metropolis‑Hastings 的采样器与 particle filter 的重采样器混搭），但未给出大规模基准。 |

### 4. 科普解释  

- **代数效应**类似于“插件式的指令集合”。程序只声明“我要采样”“我要记录权重”，而具体怎么实现交给 **handler**。这样可以在不改动核心算法代码的前提下，快速切换不同的采样器或重采样策略，正如在厨房里把“炒菜”这一步换成不同的调味料，却不影响整体菜谱结构。  
- 与 **monad transformer**（层层包装的方式）相比，代数效应的“声明+解释”形式让 **控制流** 更直观，也更容易 **拆分、复用**。

**技术走向**：代数效应在概率编程中的实验表明，它能够在 **保持函数式纯粹性的同时**，提供更细粒度的副作用控制。随着 **Haskell、OCaml、Eff 等语言** 对代数效应支持的成熟，预计会有 **更大规模的 probabilistic programming 系统** 采用此路径。

---

## 四、形式化验证的安全编译框架（SCIO*）  

### 5. 论文概览  

| 论文 | 主要贡献 | 方法创新 | 安全属性 |
|------|----------|----------|----------|
| **[4] Securing Verified IO Programs Against Unverified Code in F\*** | 提出 **SCIO\***，一个 **形式化安全编译** 框架，使 **已在 F\*** 中验证的 **部分 IO 程序** 能够安全地与 **未验证的上下文** 链接。 | 1️⃣ 采用 **higher‑order contracts** 将源语言的 **refinement types、前置/后置条件** 转化为 **运行时检查**；<br>2️⃣ 引入 **reference monitoring**（基于状态的 IO 访问控制），强制所有 IO 通过 **secure IO library**。 | 在 **F\*** 中形式化证明：<br>• **global trace property**（全局执行轨迹满足安全约束）；<br>• **Robust Relational Hyperproperty Preservation**（一种极强的安全编译标准），确保即使在对手上下文中也不泄露或违背原始规范。 |
| **实践** | 用一个 **简易 web 服务器** 演示了 SCIO\* 的完整工作流。 |

### 6. 科普解读  

- **形式化验证**就像为代码写一份“法律合同”，保证在所有可能的运行环境下都符合约定。  
- **SCIO\***的核心难点是：**已验证的程序**往往依赖 **强类型的调用约定**（比如“调用前必须已经打开文件”），而 **未验证的对手代码**没有这些保证。SCIO\*通过 **运行时合约** 把这些静态假设转化为 **实际检查**，并结合 **IO 监控器**（在每一次真正的读写前检查权限），确保即便对手代码企图突破，也只能在 **受限的安全库** 范围内操作。  

**可能的影响**：该框架展示了 **“形式化+运行时防护”** 的双层安全思路，未来可望在 **可信执行环境（TEE）**、**安全微服务**、**区块链智能合约**等场景中提供 **“零信任”** 编译链路。

---

## 五、面向合同的专用语言与编译经验（ERO​P）  

### 7. 论文要点  

| 论文 | 贡献 | 语言特性 | 实践评估 |
|------|------|----------|----------|
| **[5] Developing a Compiler for EROP – A Language for the Specification of Smart Contracts, An Experience Report** | 报告了 **ERO​P**（Events, Rights, Obligations, Prohibitions）语言的 **编译器实现经验**，旨在把法律合同的条款抽象为 **机器可执行** 的规范。 | *四大概念*：<br>• **Events**（触发条件）<br>• **Rights**（权利）<br>• **Obligations**（义务）<br>• **Prohibitions**（禁令）<br>这些概念以 **简洁的短语和定义** 表达，可直接映射到执行模型。 | 文章属于 **经验报告**，主要描述了 **语言设计、抽象层次、实现挑战**（如如何把自然语言的歧义转换为确定的语义），并未给出大规模案例或性能基准。 |

### 8. 科普说明  

- 传统纸质合同往往是 **模糊、繁复** 的文字，手工检查违约或权利执行非常困难。ERO​P 把合同结构化为四类**“事件‑权‑义‑禁”**，类似于 **“如果 A 发生，则 B 必须执行”** 的规则。  
- 通过 **编译器**，这些规则可以直接转化为 **自动化执行模块**（如在区块链或企业工作流系统中），从而降低人工审计成本并提升合约执行的可靠性。

**趋势**：随着 **LegalTech** 与 **区块链** 交叉，专用 DSL（领域特定语言）正成为 **“纸合同 → 代码合同”** 的关键桥梁。ERO​P 的经验提示 **语言的概念划分**（四元组）与 **可直接编译** 的实现路径对行业接受度至关重要。

---

## 六、效应分离的高阶语言理论  

### 9. 论文核心  

| 论文 | 贡献 | 方法概览 | 形式化成果 |
|------|------|----------|------------|
| **[6] Separated and Shared Effects in Higher-Order Languages** | 提出两种 **高阶语言**（λ_INI 与 λ_INI²），用于在 **函数式语言** 中区分 **“分离效应”** 与 **“共享效应”**，从而实现更细粒度的 **组合式推理**。 | • λ_INI：线性类型系统 + 概率语义，两个乘积类型分别描述 **独立** 与 **可能依赖** 的配对。<br>• λ_INI²：受 **Benton 的线性‑非线性 (LNL) 演算** 启发的两层语言，提供 **层级** 的效应管理。<br>• 除概率模型外，还给出 **一般范畴（categorical）语义** 与 **多种具体模型**（超越概率编程）。 | 对所有语言证明了 **语义安全（soundness）**；对 λ_INI² 的范畴模型利用 **categorical gluing** 构造，展示了理论的通用性。 |

### 10. 科普解读  

- **效应（effects）**是指程序在执行过程中产生的副作用，例如读写状态、随机数、日志等。传统的 **“分离”** 只考虑资源（比如内存）是否被共享；本工作进一步把 **效应本身** 区分为 **“必须分离”（不相互影响）** 与 **“可共享”** 两类。  
- **λ_INI** 用 **线性类型** 强制某些效应只能使用一次，从而自然实现 “分离”。  
- **λ_INI²** 则在 **线性层** 与 **非线性层** 之间划分，使得 **共享效应** 可在非线性层自由复制，而 **分离效应** 必须停留在线性层。  
- 通过 **范畴论** 的抽象，作者证明了这种层次划分不仅适用于概率编程，也能迁移到 **异常、I/O、状态** 等其他效应模型。

**潜在影响**：如果将此理论嵌入实际函数式语言（如 Haskell、OCaml），开发者可以在 **语言层面** 明确标记哪些副作用是 **可共享**，哪些必须 **保持独立**，从而在 **并行/分布式** 场景下获得更强的 **安全性与可组合性
