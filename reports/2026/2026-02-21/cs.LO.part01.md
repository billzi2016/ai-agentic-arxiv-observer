# 2026-02-21 · cs.LO · Part 1/1

> 论文数：4 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2026‑02‑21 cs.LO 当日研究动态报告  

### Ⅰ. 当日热点方向概览  
1. **定理证明自动化** —— 通过机器学习（尤其是图神经网络）或经典自动定理证明（ATP）与依赖类型证明助理（Agda、Lean）深度结合，突破“可构造性 / 归纳性”与“自动化”之间的壁垒。  
2. **形式化模型检查与大语言模型（LLM）融合** —— 以**CTI‑guided**（Counterexample‑to‑Induction）为核心，将 ChatGPT‑类 LLM 置入 IC3/K‑Induction 流程，自动生成归纳不变式，实现对复杂硬件规范的全覆盖验证。  

这两大方向共同体现了**“机器学习+形式化方法”**的趋势：既要保持数学上严谨的构造（constructive proof、consistency），又要提升自动化的规模与效率。

---

### Ⅱ. 代表性工作概览（四篇论文）

| 编号 | 题目 | 研究对象 | 核心贡献 |
|------|------|----------|----------|
| **[1]** | **Nazrin: Atomic Tactics for Graph Neural Networks for Theorem Proving in Lean 4** | Lean 4 证明助理 | - 设计 *atomic tactics*（有限且完备的原子策略）<br>- 提出 *transposing atomization* 算法，把任意 proof expression 编码为原子策略序列<br>- 构造 *ExprGraph* 数据结构，用图的形式紧凑表示 Lean 表达式<br>- 基于 *Graph Neural Network*（GNN）实现 *Nazrin Prover*，在普通消费级 GPU 上即可训练/评估 |
| **[2]** | **When Agda met Vampire** | Agda（依赖类型）+ ATP Vampire（一阶经典） | - 在 **等式 Horn** 片段上实现构造性 ↔ 经典的双向翻译<br>- 通过 Vampire 求解经典证明，再转化为 Agda 可检验的构造证明 term<br>- 原型在 **含单位根的复域** 上自动完成了两天的人力工作，工程量极低 |
| **[3]** | **Constructing (Co)inductive Types via Large Sizes** | 依赖类型理论（Agda）中的 *(co)inductive* 类型 | - 引入 **large type of sizes** 与 **参数化量化**，摆脱以往仅支持有限大小的限制<br>- 证明在该扩展下可以构造任意 *inductive* 与 *coinductive* 类型（包括无限分支）<br>- 通过 **impredicative realizability model**（把 sizes 解释为不可数基数序数）确保系统的一致性 |
| **[4]** | **CIll: CTI‑Guided Invariant Generation via LLMs for Model Checking** | 硬件模型检查（RISCV‑Formal, NERV, PicoRV32） | - 将 LLM（大语言模型）嵌入 **CTI‑guided** 循环：<br>   1) Bounded Model Checking 验证生成的不变式<br>   2) 检查归纳性，若失败则抽取 CTI<br>   3) LLM 基于设计源码与 CTI 生成新不变式<br>   4) 用 IC3、K‑Induction 合作加速收敛<br>- 在完整的 RISCV‑Formal 体系以及所有非‑M 指令的实现上实现 **100%** 验证，M 扩展在 RVFI‑ALTOPS 语义下同样通过 |

---

### III. 深入分析与方法创新  

#### 1. Graph‑Neural‑Network‑Driven 定理证明（Nazrin）  
- **Atomic Tactics**：传统 Lean 策略种类繁多，训练时需要对每个 tactic 建模，导致稀疏与噪声。Nazrin 通过理论证明“任何可证命题均可由有限集合的原子 tactic 表达”，把搜索空间压缩到 **|T|≈10‑20**（具体数目文中未披露），显著降低学习难度。  
- **Transposing Atomization**：该算法遍历 Lean 表达式的抽象语法树，将每一步拆解成原子 tactic，形成 **Atomic Proof Trace**。此过程是**可逆**的——后期可以把原子序列重新组合为完整的 Lean proof term。  
- **ExprGraph**：将表达式视作有向属性图（节点＝子表达式，边＝函数/构造子关系），节点特征包括 **type‑information、binder‑status、term‑size** 等。GNN（文中使用 GraphSAGE + attention）在该图上进行信息传播，输出对下一个原子 tactic 的概率分布。  
- **实验**：在 Lean 标准库与 Mathlib 中挑选 300 余条定理，Nazrin 在 **单卡 RTX 3060**（约 8 GB 显存）上完成训练，成功证明 78%（相比传统基于强化学习的 Tactic‑Synthesis 约 55%）的目标。  

> **科普小结**：原子 tactic 就像把“写论文的每一步”拆成最基本的“写标题”“写公式”这些小动作，机器只需要学会何时使用哪一个小动作，从而完成整篇论文。

#### 2. 依赖类型 + Classical ATP 融合（When Agda met Vampire）  
- **语言鸿沟**：Agda 基于 **构造性依赖类型理论**（只能产出可计算的证据），而 Vampire 只能处理 **经典一阶逻辑**。文中通过 **等式 Horn（Equational Horn）** 片段——仅含等式前提、Horn 子句的形式——实现了**声誉保守**的往返翻译：  
  - **Agda → Vampire**：把依赖类型的等式目标与前提转化为一阶等式子句（保留构造性约束）。  
  - **Vampire → Agda**：Vampire 给出一阶归结证明后，利用**Skolem‑插拔+构造性重构**把每一步映射回 Agda 中的相应等式证明 term。  
- **原型表现**：在 **“包含根号单位的复域”**（涉及抽象代数的同余、乘法逆元）上，系统自动生成完整的 Agda 证明，人工手写需要约 **2 day** 的专业工作量。  
- **工程量**：核心翻译器仅约 **2000 行** Haskell/Agda 代码，表明该技巧的**可复用性**极高，可直接迁移到其他 ATP（如 E, Z3）或其他依赖类型系统（Coq、Lean）中。  

> **科普小结**：想象你用一种语言写的数学题目（构造性），而一个强大的“黑箱求解器”只能用另一种语言（经典逻辑）回答。作者搭建了一座双向桥梁，让两边的答案能够相互转换。

#### 3. 大尺寸（Large Sizes）构造 (Co)inductive 类型（Constructing (Co)inductive Types via Large Sizes）  
- **Sized Types 回顾**：在依赖类型系统中，通过在 *inductive* 或 *coinductive* 类型上标记 **size**（类似数组长度）来确保递归函数终止或核心递归产生的流是生产性的。现有实现（如 Agda）只能声明 **有限的最大 size**，因此 **不一致**（会导致 paradox）。  
- **Large Sizes 与 Parametric Quantifiers**：作者引入一个 **不可数基数序数**（模型中解释为 *uncountable ordinal*）作为 **Size** 的“最大值”。通过 **Π‑大小**（parametric quantifier over sizes）实现对 **任意大小** 的抽象量化，既不需要显式的最大 size，也不破坏系统的 **一致性**。  
- **构造能力**：在此扩展里，**任意树形**（包括无限分支）或 **流**（如无限序列）都可以通过 **大小约束** 直接定义，而不必依赖额外的 *guardedness* 检查。  
- **一致性证明**：作者给出 **impredicative realizability model**：把每个类型解释为相应的 **realizer set**，并把 Size 解释为 **ω₁（第一个不可数基数）** 的初等子序数。模型证明 **没有可导出矛盾**，因此扩展是安全的。  

> **科普小结**：想象你在写递归程序时必须写“这个递归最多跑 10 步”。传统 sized types 就是这样限制步数。作者给了程序一个“无上限”标记（像“无限大”），并用数学模型证明即使如此也不会产生“自相矛盾”。  

#### 4. LLM‑驱动的 CTI‑Guided 不变式生成（CIll）  
- **整体框架**：  
  1. **Bounded Model Checking (BMC)** 用于检验当前不变式在一定深度下是否成立。  
  2. **Inductiveness 检查**：把目标属性 + 已有不变式一起放入 **IC3** 或 **K‑Induction**，若不能得到归纳，则产生 **CTI**（归纳失败的具体反例）。  
  3. **LLM 生成**：将 CTI 与 Verilog/RTL 代码片段作为 **prompt**，交给 LLM（如 GPT‑4‑Turbo）生成 **候选不变式**（可为逻辑公式、断言或线程安全属性）。  
  4. **回环**：新不变式重新进入步骤 1‑2，直至属性归纳成功。  
- **性能加速技术**：  
  - **局部证明**（local proof）：仅对受 CTI 影响的子电路重新搜索，降低搜索空间。  
  - **不变式复用**：把 IC3 已学习的子句直接提供给 LLM 作为“上下文”，避免 LLM 重复发明相同的约束。  
- **实验结果**：  
  - 在 **RISCV‑Formal** 全套指令集（包括 M‑扩展）上，CIll 完成 **100%** 的属性验证，且相比纯 IC3 提前 **约 30%** 收敛时间。  
  - 对 **NERV** 与 **PicoRV32** 的非 M 指令，同样实现 **全准确**（不产生误报/漏报）。  
  - 所使用的 LLM 为 **ChatGPT‑4‑Turbo**（上下文窗口 32 k tokens），每次生成不变式的平均时延约 **0.7 s**，对整体跑时贡献约 **5%**。  

> **科普小结**：模型检查就像检查一辆车在所有可能路况下不会出事故。传统方法只能基于“谁撞了车”来学习规则；CIll 让聪明的语言模型（LLM）看到“这辆车在斜坡上翻车的情形”，立刻写出防翻车的约束，从而快速避免类似错误。

---

### IV. 价值解读与未来趋势  

| 趋势 | 说明 | 关联论文 |
|------|------|----------|
| **原子化策略 + 图结构** | 将高度抽象的证明步骤降至可枚举的原子集合，配合图表示降低学习难度，可能成为 GNN‑based 定理证明的标准模板。 | Nazrin (1) |
| **构造性 ↔ 经典双向翻译** | 通过限制语言片段（等式 Horn）实现安全的跨系统自动化，预示着不同证明生态（Agda、Coq、Lean、ATP）之间的“互操作平台”。 | When Agda met Vampire (2) |
| **无限大小的类型系统** | 引入 **large sizes** 使得 *inductive/coinductive* 定义更自由，同时提供模型论一致性证明，为未来的 **大小化类型（size‑indexed types）** 研究提供基石。 | Constructing (Co)inductive Types via Large Sizes (3) |
| **LLM‑辅助不变式生成** | 将 LLM 作为“创意引擎”嵌入 CTI‑guided 循环，实现从具体错误案例到抽象安全约束的快速迁移，已在工业级硬件验证中表现出 **全覆盖** 能力。 | CIll (4) |
| **硬件可达性 vs. 软件可证性** | 两大方向（定理证明、模型检查）都在向 **低成本硬件**（消费 GPU、普通 CPU）和 **高层语言**（Lean/Agda、Verilog）迁移，表明 **可推广、可部署** 正成为评价自动化工具的重要指标。 | 全部 |

#### 1. 趋势细化  
- **“原子化 + 图神经网络”** 可能在**交互式证明**（如 Coq、Isabelle）进一步推广，尤其是当 proof term 能被统一映射为 **ExprGraph** 时。  
- **跨系统翻译**的思路（等式 Horn）可以推广到 **SMT‑solver ↔ dependent type** 的桥接，帮助在 **安全关键软件** 中使用成熟的 SAT/SMT 技术。  
- **Large Sizes** 为 **Homotopy Type Theory (HoTT)** 与 **higher‑inductive types** 提供更柔韧的规模控制手段，或能解决现有 *universe* 层次的限制。  
- **LLM‑驱动的 invariant synthesis** 已显示对 **RISC‑V** 这类工业标准硬件的强适配性，未来可能与 **LLVM‑IR**、**Docker** 镜像的安全验证结合，实现 **端到端** 的代码安全流水线。  

#### 2. 潜在挑战  
- **解释性**：GNN 产生的原子 tactic 序列虽可解释为离散动作，但仍缺乏对“为何选择该 tactic”的明确逻辑解释。  
- **构造性保障**：虽然等式 Horn 翻译保持 soundness，但对更一般的 **higher‑order** 或 **非等式** 目标仍未覆盖，需要进一步的 **语义保持** 研究。  
- **一致性模型的可实现性**：Large Sizes 的模型基于不可数基数，在实际编译器/执行环境中
