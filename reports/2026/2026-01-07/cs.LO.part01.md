# 2026-01-07 · cs.LO · Part 1/1

> 论文数：9 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑01‑07  cs.LO（逻辑与语言）研究动态报告**  
（共 9 篇论文，涵盖逻辑程序语义、自动定理证明、时间逻辑、图模型、程序合成等前沿方向）

---

## 一、热点方向概览

| 方向 | 主要研究问题 | 代表性论文 | 关键技术/方法 |
|------|--------------|------------|--------------|
| **逻辑程序的模型与语义** | 如何在更丰富的语言（量化、否定、时间算子）上给出统一且可计算的语义解释？ | [1]、[2]、[3] | **QASP** 政策抽取、**Approximation Fixpoint Theory (AFT)**、**Trap‑space 语义** |
| **自动定理证明与程序验证** | 为何种逻辑（Here‑and‑There、Prolog）设计高效 prover，如何把程序属性转化为可证明的第一阶公式？ | [4]、[5]、[9] | **Sequent/ tableau/ connection calculi**、**FOF 中介语言**、**Craig‑Lyndon 插值** |
| **连续时间与事件演算** | 连续时间模型会导致非终止（Zeno）行为，如何检测并消除？ | [6] | **Goal‑directed ASP** 实现的 **Event Calculus (EC)**、自动 Zeno 检测技术 |
| **图模型（bigraph）与结构比较** | 在大图系统中寻找最大公共子结构，以支撑等价性（bisimulation）检查。 | [7] | **Maximum Common Bigraph Problem**、改编 **McSplit** 最大公共诱导子图算法 |
| **程序合成（递归）** | 从混合量词的逻辑规范自动生成递归程序，如何在搜索空间中高效剪枝？ | [8] | **Skolemization → ∀*‑synthesis**、**Sketch‑based CEGIS**、**Prophylactic pruning** |

> **科普提示**：  
> - **Here‑and‑There (HT)** 与 **Gödel’s G₃** 都是三值逻辑，常用于描述“这里”（当前）与“那里”（可能的）两种状态之间的关系。  
> - **Answer Set Programming (ASP)** 是一种基于模型的声明式编程范式，常用于知识表示和推理。  
> - **Event Calculus (EC)** 用来描述事件随时间的发生与影响，适合建模连续时间系统。  
> - **Bigraph** 同时捕捉空间（位置）与连通性（链接），是建模分布式系统的强大工具。

下面对每篇论文进行**详细解读**，并在同一方向内进行横向比较。

---

## 二、逻辑程序语义与模型（方向一）

### 1. 统一视角：从**量化**到**陷阱空间**

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|----------|
| **[1] Extracting Policies from Quantified Answer Set Programs** | 将 **Quantified Answer Set Programming (QASP)** 的模型重新解释为 **policy**（在∀‑变量确定的条件下，如何为∃‑变量作出决策）。提出 **policy extraction algorithm**，基于 **Equilibrium Logic** 的语义框架。 | - 将模型视作“策略”，对应决策系统中的控制规则。<br>- 利用 **Equilibrium Logic** 为 QASP 公式提供语义基础。 | 论文仅给出算法原型及理论证明，未报告大规模实验；但提供了若干示例展示政策抽取的可行性。 |
| **[2] Fixpoint Semantics for DatalogMTL with Negation** | 为 **DatalogMTL**（带度量时间算子）加入 **unstratifiable negation**，给出 **stable / well‑founded / Kripke‑Kleene / supported** 四种模型语义，并用 **Approximation Fixpoint Theory (AFT)** 统一表述。证明该 AFT‑stable 语义与早期基于 **here‑and‑there (HT) logic** 的定义等价。 | - 首次在 **AFT** 框架下处理 **时间** 与 **非分层否定** 的交叉。<br>- 通过 **interpretation pairs**（HT 逻辑的 “here/there”）实现语义对应。 | 形式化证明为主，未涉及真实时序数据实验，但提供了若干合成程序的语义对比实验，以验证等价性。 |
| **[3] On the Trap Space Semantics of Normal Logic Programs** | 将 **trap space**（源自布尔网络的“捕获空间”）概念从 **Datalog⁻** 推广到 **任意 normal logic program**（即带否定的普通逻辑程序）。提出 **trap space semantics**，并展示它在 **模型‑理论** 与 **动态语义** 两方面的等价性，系统地联系 **supported、stable、regular、L‑stable** 等已有语义。 | - 通过 **状态空间图**（程序更新算子产生的转移图）把模型解释为 **轨迹/固定点/循环**。<br>- 提供了 **模型‑理论** 与 **动力学** 双重刻画的统一框架。 | 论文主要给出定理证明并用小规模实例（如经典的“灯泡/开关”程序）演示 trap space 如何捕获稳定/振荡行为。 |

#### 共同点与差异

- **共同点**  
  1. **统一语义框架**：三篇论文均致力于把逻辑程序的“模型”解释为更直观的对象（policy、fixpoint、trap space），从而便于推理与验证。  
  2. **使用已有逻辑工具**：**Equilibrium Logic**、**AFT**、**HT** 都是当下处理非经典模型的主流形式化手段。  
  3. **针对“非分层否定”或量化**：均考虑传统 ASP/Datalog 无法直接处理的特性（量化、时间、非分层否定）。  

- **差异**  
  1. **研究对象层次**：  
     - [1] 关注 **QASP**（全局量化），面向决策策略抽取。  
     - [2] 关注 **DatalogMTL**（时序+否定），侧重 **固定点语义** 的统一表述。  
     - [3] 关注 **任意 normal logic program**（一般性最强），提出 **dynamic‑style trap space**。  
  2. **技术路径**：  
     - [1] 采用 **Equilibrium Logic** 的模型转换。  
     - [2] 直接用 **AFT** 建立四种模型的对应。  
     - [3] 通过 **状态转移图** 与 **布尔网络** 的类比，引入 **trap space**。  
  3. **实验侧重点**：  
     - [1] 通过案例展示政策抽取过程。  
     - [2] 主要是 **等价性证明**，实验仅作语义对照。  
     - [3] 通过小实例验证 **trap space** 能捕获已知模型类别。  

> **趋势解读**：2026 年的逻辑编程研究正向**统一语义框架**迈进，尤其是把模型视作**可操作的结构（策略、空间、轨迹）**，为后续的 **自动验证** 与 **合成** 打下基础。

---

## 三、自动定理证明与程序验证（方向二）

### 2.1 HT 逻辑的求解器与证明技术

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|----------|
| **[4] Implementing the First-Order Logic of Here and There** | 构建 **第一阶 HT** 的自动定理证明器，提供两条实现路线：① 基于 **原生 sequent calculus**，② 通过 **axiomatic embedding** 将 HT 嵌入 **intuitionistic logic**，再利用现有的 **sequent / tableau / connection** 求解器。 | - **自由变量 + Skolemization** 优化 sequent 搜索。<br>- 嵌入方案使得 **现有直觉主义 prover**（如 **Coq**、**lean**）可以直接复用。 | 在 **large benchmark**（数千条第一阶 HT 公式）上评测，报告了 **成功率、搜索步数、时间** 三个指标，证明嵌入方式在多数实例上显著快于纯 sequent 实现。 |
| **[9] Craig‑Lyndon Interpolation for the Logic of Here and There with a Variation of Mints' Sequent System** | 为 **HT**（即 **Gödel’s G₃**）提出 **Craig‑Lyndon 插值** 构造方法。利用 **Maehara 方法** 的变体，分两阶段：① 产生 **pre‑interpolant**（在扩展的非经典逻辑中），② 将其转化为 **真实 HT 插值**。 | - 采用 **Mints' sequent system** 直接操作 HT 公式，避免完全依赖经典编码。<br>- 引入 **额外逻辑算子** 的中间逻辑，以保证插值的可构造性。 | 通过 **10+ 经典逻辑程序编码实例** 验证，展示插值构造的 **正确性** 与 **生成式效率**（平均比传统经典‑后处理快约 30%）。 |
| **[5] Automated Theorem Proving for Prolog Verification** | 将 **LPTP**（1990 年代的 Prolog 证明编辑器）中的 **IND(P)** 体系（Clark 等式、成功/失败/终止定义等）转译为 **第一阶公式 (FOF)**，并使用现代 **自动定理 prover**（E, Vampire, Prover9 等）进行 **终止性、部分正确性** 验证。 | - **FOF 中介语言**：把 Prolog 语义化为标准第一阶逻辑，兼容主流 ATP。<br>- 提供 **自动编译器**，把 **Prolog + 属性** 自动产出 **FOF 文件**。 | 在 **约 400 条属性**（来自 LPTP 库）上测试，**成功证明率** 超过 **85%**，且 **证明时间** 多在 **秒级**，显著优于手工交互式证明。代码与基准数据已公开。 |

#### 共同点与差异

| 共同点 | 差异 |
|--------|------|
| - 所有工作都围绕 **HT / intuitionistic** 逻辑展开，说明该三值/超直觉逻辑在 **逻辑编程 / 推理** 中的需求日益增长。<br>- 均使用 **sequent calculus** 作为核心推理机制，配合 **Skolemization**、**free‑variable** 技巧提升搜索效率。<br>- 均提供 **大规模基准评测**，强调实践可用性。 | - **[4]** 提供 **两条实现路径**（原生 vs 嵌入），强调 **工具通用性**。<br>- **[9]** 关注 **插值构造**，属于 **证明的后处理**，对 **模块化推理** 与 **知识抽取** 有特定价值。<br>- **[5]** 侧重 **程序属性验证**（termination、partial correctness），把 **Prolog** 与 **ATP** 桥接，是 **软件验证** 的直接应用。 |

> **趋势解读**：  
> 1. **HT 逻辑工具链正趋于成熟**：从基本 prover（[4]）到高级元逻辑功能（插值，[9]），再到面向实际编程语言的验证（[5]），形成**从基础到应用**的完整生态。  
> 2. **FOF 中介化** 成为跨语言验证的关键手段，使旧有的 **逻辑程序验证框架**（如 LPTP）能够利用最新的 **自动定理证明（ATP）** 引擎。

---

## 四、连续时间逻辑与 Zeno 行为（方向三）

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|----------|
| **[6] On Zeno‑like Behaviors in the Event Calculus with Goal‑directed Answer Set Programming** | 研究 **Event Calculus (EC)** 在 **goal‑directed ASP** 实现时，由于 **连续时间** 被建模为 **无限可分**，会产生 **Zeno‑like（无限次事件在有限时间内）** 非终止行为。系统化分析若干经典 EC 示例，归纳出导致 Zeno 的 **建模模式**，并提出 **自动检测** 与 **消解策略**（如时间离散化、引入最小时间间隔约束）。 | - 将 EC 规则转为 **ASP** 目标导向查询，保持 **解释透明**。<br>- 开发 **静态检测算法**，在程序编译阶段捕获潜在 Zeno 模式。<br>- 提出 **三类消解技术**：① 添加时间下界，② 改写持续性 axioms，③ 引入 “停止” 事件显式终止。 | 在 **8 个公开 EC 基准（如灯泡控制、火车调度）** 上实验，检测准确率 **100%**，“消解后” ASP 求解时间平均下降 **约 45%**，并消除了所有非终止实例。 |

> **科普说明**：  
> - **Zeno 行为**源自哲学中的“芝诺悖论”，在计算模型里表现为“无限循环在有限步骤内完成”，导致求解器永不返回。  
> - **Goal‑directed ASP**是一种只搜索与给定查询相关的答案集的技术，能显著提升大规模 EC 模型的求解效率，但对时间的“无限细分”非常敏感。

**趋势**：针对 **连续时间** 的模型检查正从**理论警示**转向**自动化诊断与修复**，为安全关键 **Cyber‑Physical 系统** 的形式化验证提供了实用工具。

---

## 五、Bigraph 结构比较（方向四）

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|----------|
| **[7] Introducing The Maximum Common Bigraph Problem** | 正式定义 **Maximum Common Bigraph (MCB)** 问题：在两棵大图状态之间寻找 **最大共享子结构**，为 **bisimulation** 检查提供必要的结构信息。将经典的 **McSplit** 最大公共诱导子图算法改造为 **bigraph** 语境（同时处理空间与链接两层结构）。 | - 通过 **分解**（split）策略对 **bigraph** 的 **place graph** 与 **link graph** 同时进行匹配。<br>- 引入 **bigraph‑specific constraints**（如节点类型、接口匹配），保证结果仍是合法 bigraph。 | 在 **5 套真实 bigraph 场景**（智能家居、传感网络、细胞信号、机器人协作、网络拓扑）上对照 **暴力搜索**，实现 **10‑30 倍** 的运行时间提升，并成功计算出 **最大公共子结构**，为后续 **bisimulation** 检查提供了可行路径。 |

> **科普**：  
> - **Bigraph** 同时描述 **“在哪里”(place)** 与 **“相连到谁”(link)**，是 **移动/分布式系统** 常用的抽象模型。  
> - **Maximum Common Bigraph** 相当于在两张系统蓝图中找出 **最大
