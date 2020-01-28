# 2020-01-22 · cs.PL · Part 1/1

> 论文数：3 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑01‑22 cs.PL（Programming Languages）当日研究动态报告**  

---

## 一、热点方向概览

| 方向 | 关键技术/概念 | 代表性论文（本日） | 研究动机 |
|------|--------------|-------------------|----------|
| **可组合的程序抽象** | **Profunctor optics、Tambara 模块、Traversals** | 《Profunctor optics and traversals》 | 通过范畴论工具把“光学” (optics) 抽象统一为可组合的双向访问器，以期在函数式语言（尤其是 Haskell）中实现更简洁且可证明的代码转换。 |
| **程序教育与可视化** | **Prolog 搜索树绘制** | 《Drawing Prolog Search Trees: A Manual for Teachers and Students of Logic Programming》 | 解决传统 Prolog 学习中“黑箱”式求解过程难以直观理解的问题，提供系统化的绘图方法帮助学生和教师把求解过程具象化。 |
| **概率编程语言实现** | **JointDistributions、TensorFlow Probability** | 《Joint Distributions for TensorFlow Probability》 | 为深度学习框架 TensorFlow 引入“一次定义、全局可用”的概率模型表示，降低推断算法与模型之间的耦合度，提升可组合性与可重用性。 |

这三篇论文虽然在研究对象上相距甚远（函数式抽象、逻辑编程教学、深度学习概率建模），但都围绕 **“统一、可组合、可视化”** 三大编程语言研究主题展开：  

1. **统一表示**：通过范畴论或声明式 API 把多样化的语言特性抽象为同一形式。  
2. **可组合性**：强调模块之间的组合规则（如分布律、单子/余子类结构）。  
3. **可视化/可解释性**：提供直观的图形或代码形式，帮助人类理解抽象机制（搜索树、光学的范畴结构、模型图）。  

---

## 二、代表性工作详细解读  

### 1. 《Profunctor optics and traversals》
**核心贡献**  
- **范畴论层面的统一表述**：作者把所有常见的 optics（包括 lenses、prisms、isomorphisms 等）统一在 **profunctor + Tambara module** 的框架下，并用 **co‑ends** 与 **Yoneda 引理** 给出最一般的定义。  
- **遍历（traversals）的全新推导**：传统上 traversals 由于涉及遍历多个子结构而难以归入同一 abstract optics。本文提供了一个“ elementary ”的推导，说明 traversals 可以看作 **comonad 的 coalgebra**，且该 comonad 同时把结构拆分为 **shape 与 contents**，从而自然得到 **traversable functor** 的概念。  
- **混合 optics（mixed optics）与单子（monad）视角**：把 optics 的类别视为 **Eilenberg–Moore** 类别，对应 **Pastro‑Street** 给出的单子。基于此，论文给出两种 **组合不同 families optics** 的方法：  
  1. **分配律（distributive law）** 在单子层面实现组合；  
  2. **单子并（coproduct）** 的方式（在 Haskell 实际使用的方式）。  
- **实现与形式化**：提供了 Haskell 库原型，实现了上述理论；并在 Agda 中完成了部分形式化证明，验证了 **profunctor representation theorem** 的正确性。

**技术细节与方法**  
- **Profunctor**：一种双向映射的概念，能够把输入输出的变换统一为一个对象；在 Haskell 中对应 `Profunctor` 类型类。  
- **Tambara 模块**：对 profunctor 加入额外的代数结构，使其能在 **functorial action** 上保持一致；这是实现 **optic composition** 的关键。  
- **co‑end** 表示：利用范畴论中的极限/余极限构造，把所有可能的“中介类型”归约为一个统一的抽象，从而得到最一般的 optic 定义。  
- **Comonad coalgebra**：把 traversable functor 视作 comonad 的 coalgebra，说明遍历过程本质上是“解构‑重构”形状与内部元素的行为。

**潜在影响**  
- 为 **Haskell 社区** 提供了一个更为系统的 optics 理论基础，便于在库设计时统一接口并证明组合律。  
- 对 **其他函数式语言**（如 PureScript、Idris）同样适用，尤其是需要 formal verification 的编程环境。  
- 通过 **Agda 形式化**，为后续在依赖类型语言中实现安全的 optics 打下扎实基础。

---

### 2. 《Drawing Prolog Search Trees: A Manual for Teachers and Students of Logic Programming》
**核心贡献**  
- **系统化的搜索树绘制方法**：从最基本的 Prolog 数据库与查询出发，逐步细化到处理**变量、合取 (conjunction)、析取 (disjunction)、否定 (negation)** 四类常见构造的绘图规则。  
- **教学案例**：提供完整的搜索树实例，直接对应《Learn Prolog Now!》中的示例，帮助教师在课堂上快速演示求解路径。  
- **可操作指南**：针对每一种语法结构给出“画什么、怎么画、什么时候回溯”等具体步骤，使得非专业的教学人员也能上手。

**方法与实践**  
- **搜索树节点** 代表 Prolog 的 **sub‑goal**（子目标），每条边对应一次 **unification**（统一）或 **choice point**（选择点）。  
- 对 **变量** 的处理采用 **变量绑定表**（environment）展示，使学生直观看到解绑定的演进。  
- **合取** 被绘制为 **线性深度展开**，而 **析取** 则产生 **分叉**，每个分支对应一个子规则的尝试。  
- **否定** (`\+`) 通过 **“失败即成功”** 的原则绘制：如果子树全部失败，则该节点成功，否则画出导致失败的分支。  
- 手工绘图的技巧包括 **对齐、使用颜色/标记区分成功/失败路径、在每层标注深度**，提升可读性。

**教育意义**  
- 通过“视觉化”让学生从**抽象的搜索过程**转向**可观察的决策树**，大幅降低对 **回溯机制** 的认知门槛。  
- 对**教学实验**（例如课堂即兴修改规则观察搜索树变化）提供直接支撑，可用于编程入门、人工智能课程乃至形式化方法的教学。  

---

### 3. 《Joint Distributions for TensorFlow Probability》
**核心贡献**  
- **JointDistributions API**：在 TensorFlow Probability（TFP）中引入一组 **声明式** 的模型构造工具，用于一次性描述 **有向图模型（directed graphical models）** 的完整联合分布。  
- **统一模型/推断接口**：模型只需在 `JointDistribution` 中声明一次，即可被 TFP 的多种推断算法（如 **Variational Inference、MCMC、Edward2**）直接使用，避免模型与推断代码的重复编写。  
- **层次化构造**：支持 **嵌套的 `JointDistributionSequential`、`JointDistributionNamed`**，可以用 Python 的普通函数/类表达复杂的 **层次贝叶斯模型**。  
- **配合 TensorFlow 自身的自动微分**：在声明式模型上直接调用 `tf.GradientTape`，实现对 **ELBO**（Evidence Lower Bound）等目标函数的高效梯度计算。

**技术要点**  
- **JointDistribution** 基于 **概率张量（probability tensors）**，每个子组件都是一个 **tfp.distributions.Distribution** 对象；整体视为这些分布的 **笛卡尔积** 与 **条件依赖**。  
- **`JointDistributionSequential`** 用序列方式定义有向依赖顺序；**`JointDistributionNamed`** 用字典方式提供更可读的命名依赖。  
- **抽象层**：通过 **`tfp.experimental.mcmc.TransformedTransitionKernel`** 等抽象，把 **采样算法** 与 **模型结构** 解耦。  
- **示例**：论文中展示了从 **线性回归**、**混合高斯模型** 到 **深层生成模型（VAE）** 的完整建模流程，全部使用同一套 API。

**潜在影响**  
- 为 **深度学习社区** 带来了更“声明式”的概率建模方式，降低了 **模型-推断不匹配** 的错误率。  
- 促进 **可组合概率模块** 的生态建设，使得研究者可以像拼接神经网络层一样拼接概率分布。  
- 为 **自动化机器学习（AutoML）**、**贝叶斯深度学习** 提供了底层实现基础，预计在未来的 **TFP 2.x** 中进一步扩展。

---

## 三、新颖方法与技术细节对比

| 方法/技术 | 所属论文 | 关键创新点 | 与已有方法的差异 |
|----------|----------|-----------|-----------------|
| **Profunctor‑based optics 表示** | Profunctor optics and traversals | 以 **Tambara 模块** + **co‑ends** 给出最一般的 optics 定义；首次把 **traversals** 归入同一框架并通过 **comonad coalgebra** 解释其可遍历性。 | 传统 optics 采用 **Van Laarhoven** 或 **Kmett** 的 `Traversal` 定义，缺乏统一范畴论解释；本工作提供了更强的代数结构视角。 |
| **分配律 vs. 单子并的组合策略** | 同上 | 两种不同的 **optics 组合** 机制：① 通过 **单子之间的分配律**（理论上更一般）；② 通过 **单子并**（实际 Haskell 实现的隐式方式）。 | 以前的实现多数只依赖单子并，缺少对分配律的系统化阐述，导致组合时难以保证律的完整性。 |
| **手工绘制 Prolog 搜索树的系统规则** | Drawing Prolog Search Trees | 提供 **针对变量、合取、析取、否定** 四大构造的具体绘图步骤和可视化要点，使教学过程可复制、可扩展。 | 过去的教材多以文字解释或代码调试为主，缺乏统一的**图形化教学**框架。 |
| **JointDistributions 声明式 API** | Joint Distributions for TensorFlow Probability | 引入 **一次声明、全局可用** 的模型描述方式；支持 **顺序/命名** 两种组合方式，并直接兼容 TFP 的所有推断后端。 | 传统 TFP 需要手动组装多个 `tfp.distributions` 对象并自行管理依赖；本 API 把这些细节封装进统一的声明结构中。 |

---

## 四、值得关注的趋势与未来展望

1. **从“分散实现”到“统一代数”。**  
   - Profunctor optics 展示了 **范畴论代数结构** 能够把看似不同的抽象（lenses、prisms、traversals）统一起来，预示着**函数式语言的库设计**将越来越倾向于使用 **单子、余子类、Tambara 模块** 等高层结构，实现可验证的组合律。  
   - 在 **概率编程** 方向，JointDistributions 采用 **声明式、层次化** 的方式，使模型本身成为一种代数对象，能够直接在 **推断层** 进行“函数式组合”。两者都在尝试把 **代码与数学对象同构**，降低实现错误。

2. **可视化/可解释性进入教学与工具链。**  
   - Prolog 搜索树手册表明，对 **传统逻辑编程** 的可视化仍是教育痛点。若把 **搜索树绘制** 融入 IDE（如 VSCode 插件）或可交互 Web 页面，可进一步帮助新手理解**回溯与统一**机制。  
   - 同理，**optics** 与 **JointDistributions** 的抽象层次均可通过 **图形化的类型/依赖图** 来辅助开发者理解组合结构，未来可能出现 **可视化编辑器**（如 Haskell 的光学图编辑器、TFP 的模型图生成器）。

3. **跨语言/跨框架的抽象迁移**。  
   - Profunctor optics 的理论已经在 **Haskell、Agda** 中实现，基于同样的范畴论框架，**Idris、PureScript** 等依赖类型语言可以直接移植。  
   - JointDistributions 的声明式 API 与 **PyTorch Probability**、**Stan**、**Edward** 等其他概率编程系统有潜在的**跨平台互操作**空间，尤其是 **统一的 JointDistribution 描述** 可以成为模型交换格式（类似 ONNX 在深度学习中的角色）。

4. **形式化验证的逐步渗透**。  
   - 论文中对 optics 的 **Agda 形式化** 提示，未来在 **安全关键系统**（如金融、航空软件）中，使用 **依赖类型语言** 对光学组合进行 **机器可检查的证明** 可能成为标准流程。  
   - 对 JointDistributions，虽然当前主要是实验实现，但在 **概率模型的安全性**（如隐私、鲁棒性）方面，形式化的 **概率论证明** 与 **自动微分** 的结合将是重要方向。

---

## 五、结论与建议

- **研究者**：若关注 **函数式抽象**，建议深入学习 **Tambara 模块** 与 **co‑end** 相关的范畴论；若从事 **机器学习**，可尝试使用 **JointDistributions** 快速搭建层次贝叶斯模型，并将其与现有的 **MCMC/VI** 后端无缝衔接。  
- **教学工作者**：可以把 **Prolog 搜索树绘制手册** 纳入课堂实验，让学生在纸面或交互式工具上实时观察回溯过程，提升对 **逻辑求解过程** 的直观感受。  
- **工具开发者**：考虑在 **IDE** 中加入 **optics 组合可视化**（展示 Tambara 模块的作用）以及 **JointDistributions 自动图生成**（展示变量依赖），有助于降低学习曲线并提升代码可维护性。  

总体来看，2020‑01‑22 在 cs.PL 领域呈现出 **“抽象统一 + 可视化教学 + 声明式概率建模”** 三条并行的创新脉络。这些工作相互呼应，指向编程语言研究的一个核心目标：**让复杂的语言特性和模型结构既能保持高度抽象，又能在实际开发和教学中以直观、可组合的方式被使用**。未来的工作可在这些方向上继续深耕，尤其是把 **范畴论抽象** 与 **实际工具链** 更紧密地结合起来。
