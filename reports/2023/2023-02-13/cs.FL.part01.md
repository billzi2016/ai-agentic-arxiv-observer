# 2023-02-13 · cs.FL · Part 1/1

> 论文数：7 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑02‑13  Formal Languages（cs.FL）研究动态报告**  
（共 7 篇论文，全部来自 arXiv）

---

## 一、当日热点方向概览

| 方向 | 关注点 | 关键技术/概念 | 代表论文 |
|------|--------|--------------|----------|
| **形态学与可识别性** | 上三角二元 morphism 的代数结构、S‑adic 系列的可识别性 | 矩阵上三角形式、elementary morphisms、有限字母秩 | [1]、[3] |
| **语言决策问题与复杂度** | 在受限语言（正则、线性 CFL、单字母 DFA/NFA）中搜索特定模式、判等/包含的时间/状态上界 | copy / marked‑copy / shuffle 操作、unary automata 复杂度、quasi‑polynomial 状态构造 | [2]、[5] |
| **形式化验证** | 用交互式证明助理（Lean）形式化 type‑0（通用）文法的闭包性质 | Lean 3 formalisation、Grammar‑based Kleene‑star 构造 | [4] |
| **广义自动机理论** | 将 Myhill‑Nerode 定理推广至带字符串标签的自动机，探索压缩与模式匹配的高效实现 | generalized automata、集合 𝓦(A)、Wheeler generalized automata | [6] |
| **无限词上的可计算函数** | 定义并刻画无需 look‑ahead 的确定性两向转置器所能实现的函数族 | deterministic two‑way transducers、Muller streaming string transducers、guarded MSO‑transductions | [7] |

整体来看，**形式语言理论正逐步向两条主线延伸**：一是**深化传统模型的代数与可识别性研究**（如 morphism、S‑adic），二是**把经典理论搬到更宽广或更受限的场景**（如单字母自动机、广义自动机、形式化验证），并兼顾**算法复杂度、可实现性与工具化**。

---

## 二、代表性工作细分与核心贡献

### 1. 形态学与可识别性  
| 论文 | 研究对象 | 主要贡献 |
|------|----------|----------|
| **[1] *Commuting upper triangular binary morphisms*** | 二元字母表上的 **upper‑triangular binary morphism**（即其矩阵为上三角） | - 给出 **完整的可交换（commuting）条件**：对任意两上三角二元 morphism \(g_1,g_2\)，通过矩阵乘法的代数约束，提供必要且充分的等价判据。<br>- 该结果把 **语言变换的代数结构** 与 **矩阵理论** 直接关联，为后续在更高维或更复杂字母表上研究可交换性提供了模型模板。 |
| **[3] *Recognizability in S‑adic shifts*** | **S‑adic shifts**（由一列 morphism 依次作用产生的子移位空间） | - 在最一般的 **带可删除字母（erasable letters）** 的 morphism 类中，证明 **有限字母秩的 morphism 序列对非周期点最终可识别**（eventually recognizable）。<br>- 该定理 **加强并简化** 了 Berthé et al. (2019) 的相同结论，并给出 **单一 morphism 可识别性** 的全新简洁证明，核心工具是 **elementary morphisms**（一种特殊的、易于分析的 morphism）。<br>- 对 **自相似结构、数论序列** 的生成机理提供了更可靠的理论支撑。 |

**共性与差异**  
- 两篇均围绕 **morphism 的代数性质**展开，分别从 **单个 morphism 的可交换性** 与 **序列 morphism 的可识别性** 两个层面进行。  
- [1] 侧重 **矩阵代数**，提供**判定算法**的理论依据；[3] 则关注 **可识别性（recognizability）**，强调 **有限字母秩** 与 **elementary morphism** 的技术手段。

### 2. 语言决策问题与复杂度  

| 论文 | 研究对象 | 关键问题 | 核心结果 |
|------|----------|----------|----------|
| **[2] *Decision Problems on Copying and Shuffling*** | 正则语言、线性上下文无关语言（linear CFL） | 给定语言 \(L\)，**是否存在特定形式的单词**（形式由 **copy、marked‑copy、shuffle** 及其组合定义） | - 构造统一的 **decision framework**：把这些特殊形式统一为 **语言操作的闭包**，并在正则或线性 CFL 上进行 **可判定性分析**。<br>- 证明了若固定形式为 **copy** 或 **shuffle**，则问题在正则语言上可在 **PSPACE** 内解决；在线性 CFL 中仍保持 **可判定**（尽管复杂度更高）。|
| **[5] *Languages given by Finite Automata over the Unary Alphabet*** | 单字母（unary）NFA / UFA（unambiguous FA） | **包含/等价检测、并、补、连接** 的时间或状态复杂度 | - 改进了 **包含/等价** 判定的上界：从原来的 \(2^{O((n\log n)^{1/2})}\) 降至 \(2^{O((n\log n)^{1/3})}\)。<br>- 对 **UFA**，给出 **并** 与 **补** 的构造，其输出状态数 **准指数**（quasi‑polynomial），即 \(\text{poly}(n)^{\log n}\)。<br>- 对 **连接**（concatenation）展示了 **最坏情况的指数下界**：\(2^{\Theta((n\log^2 n)^{1/3})}\) 状态是不可避免的。<br>- 进一步探讨了从 **UFA/NFA** 到 **ω‑regular** 判定的难度（文中未给出完整结论，但指出了该方向的复杂性）。|

**共性与差异**  
- 两篇都聚焦 **受限语言模型的决策复杂度**，但 **对象层次不同**：[2] 关注 **语言内部的结构（copy/shuffle）** 对可判定性的影响；[5] 关注 **外部操作（并、补、连接）** 在 **单字母** 环境下的 **状态/时间上界**。  
- 两者都表现出 **细粒度分析** 的趋势——不满足“一般上是 PSPACE”，而是给出 **指数、次指数或准多项式** 的精细界限。

### 3. 形式化验证  

| 论文 | 研究对象 | 主要工作 |
|------|----------|----------|
| **[4] *Closure Properties of General Grammars -- Formally Verified*** | **type‑0 (通用) 文法**，以及它们在 **union、reversal、concatenation、Kleene‑star** 下的闭包性 | - 使用 **Lean 3** 完整形式化 **type‑0 grammar** 的语义（rewrite rules、导出词）。<br>- 给出 **四种闭包操作的 grammar‑based 构造**，其中 **Kleene‑star** 的实现突破了传统基于图灵机的论证，完全基于 **文法转化**。<br>- 该工作不仅提供了 **机器可检查的正确性证明**，也是形式语言理论首次在交互式证明助手中实现 **完整闭包验证**。|

### 4. 广义自动机理论  

| 论文 | 研究对象 | 创新点 |
|------|----------|--------|
| **[6] *A Myhill‑Nerode Theorem for Generalized Automata, with Applications to Pattern Matching and Compression*** | **Generalized automata**（边标签可以是字符串） | - 引入 **集合 \(\mathcal{W(A)}\)**，用以捕捉 **非唯一最小化** 的根本原因，从而得到 **完整的 Myhill‑Nerode 定理**，该定理在传统 DFA 情形下退化为教材版。<br>- 基于 \(\mathcal{W(A)}\)，构造 **Wheeler generalized automata**，证明其 **存储空间** 为 \(\mathfrak{e}\log\sigma (1+o(1)) + O(e)\) 位（\(\mathfrak{e}\) 为所有边标签总长度，\(e\) 为边数）。<br>- 在 **模式匹配** 中实现 **\(O(m\log\log\sigma)\)** 查询时间（\(m\) 为模式长度），展示了 **压缩指数级别** 的高效查询能力。|

### 5. 无限词上的可计算函数  

| 论文 | 研究对象 | 主要结论 |
|------|----------|----------|
| **[7] *Deterministic regular functions of infinite words*** | **无限词的正则函数**（由确定性两向转置器实现，**无 look‑ahead**） | - 定义了 **deterministic regular functions**（DRF），证明它们 **可计算**（相较于一般正则函数在无限输入上可能不可计算）。<br>- 展示 **闭合性**：DRF 在 **函数合成** 下封闭。<br>- 给出 **等价表述**：<br>  1) **guarded fragment of MSO‑transductions**；<br>  2) **deterministic Büchi streaming string transducers**；<br>  3) **deterministic two‑way transducers with finite look‑ahead**；<br>  4) **有限次序列的 sequential functions 与基本函数 map‑copy‑reverse 的组合**。<br>- 该体系为 **流式处理、模型检查以及交互式验证** 提供了理论基础。|

---

## 三、突出的新颖方法与技术亮点

1. **矩阵视角的形态学分析**  
   - 论文 [1] 将二元 morphism 的上三角性质转化为矩阵的 **上三角结构**，从而把可交换性判断归结为 **矩阵乘法的可交换条件**，为以后研究更高维字母表的 morphism 可交换性提供了清晰的代数框架。

2. **统一的复制/洗牌决策框架**  
   - 论文 [2] 把 **copy、marked‑copy、shuffle** 这三类基本操作抽象为 **语言操作闭包**，并在正则与线性 CFL 两大语言族上系统化 **可判定性** 与 **复杂度** 的分析，是对传统 “单词是否在语言中” 问题的有力扩展。

3. **Lean‑3 基础上的 type‑0 文法闭包验证**  
   - 论文 [4] 首次在交互式证明助理中实现 **通用文法的闭包**（尤其是 **Kleene‑star**）的形式化证明。作者自行设计 **grammar‑based Kleene‑star 构造**，突破了以往只能通过图灵机模拟的局限，使形式语言理论的可靠性可直接由机器检查。

4. **集合 \(\mathcal{W(A)}\) 与 Wheeler 自动机的结合**  
   - 论文 [6] 引入 **\(\mathcal{W(A)}\)** 解释 **generalized deterministic automata** 的 **非唯一最小化**，并基于此发展出 **Wheeler generalized automata**，兼顾 **压缩存储** 与 **高速模式匹配**，实现了理论与实际实现的桥接。

5. **elementary morphisms 在 S‑adic 可识别性中的作用**  
   - 论文 [3] 通过 **elementary morphisms**（每个字母只映射到长度 ≤ 2 的单词）作为核心工具，简化了对 **S‑adic shift** 可识别性的证明，降低了对复杂 combinatorial 结构的依赖。

6. **多等价表述的确定性无限词函数**  
   - 论文 [7] 将 **deterministic regular functions** 与 **guarded MSO‑transductions、Büchi SST、有限 look‑ahead 两向转置器** 等四种模型等价，形成了一个 **闭环的等价族**，为后续在 **流式 FPGA、硬件实现** 上选型提供了理论依据。

---

## 四、值得关注的研究趋势

1. **形式化验证在语言理论中的渗透**  
   - 随着 [4] 在 Lean 中完成的 **type‑0 文法闭包验证**，我们可以预期 **更多经典语言结果（如 Pumping Lemma、Chomsky‑Schützenberger 定理）将被形式化**，推动理论的可机器检查化，提升科研 reproducibility。

2. **极端约束模型的精细复杂度分析**  
   - 对 **单字母 automata** 的时间/状态上界（[5]）以及 **copy/shuffle** 形式的决策复杂度（[2]）显示，研究者开始关注 **次指数、准多项式** 甚至 **细粒度的对数因子**，这有助于在实际编译/模型检测工具中做出更紧凑的实现选择。

3. **经典定理的模型扩展**  
   - Myhill‑Nerode 与可识别性从 **传统 DFA**/**单一 morphism** 拓展到 **generalized automata、S‑adic shift**，表明 **语言学的代数工具** 正在逐步适配 **更丰富的标签结构**（如字符串标签、可删除字母），为 **压缩、索
