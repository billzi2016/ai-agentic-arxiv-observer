# 2023-09-07 · cs.SE · Part 1/1

> 论文数：11 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑09‑07 cs.SE 研究动态报告  
（共 11 篇论文）

---  

## 一、热点方向概览  

| 方向 | 代表性论文 | 关键问题 | 主要贡献 |
|------|------------|----------|----------|
| **视觉化编程（Visual Code）的缺陷定位与预测** | ① Identifying Defect‑Inducing Changes in Visual Code ② Predicting Defective Visual Code Changes in a Multi‑Language AAA Video Game Project | 传统基于文本的缺陷追踪（SZZ）无法直接用于图形化的编程环境；游戏等行业的视觉编程代码缺陷频发。 | ①提出 **SZZ‑VC**：把“行差异”替换为“图形元素差异”，实现对 Visual Code 的缺陷根因定位；②构建融合 **visual‑code metrics** 的 **JIT defect prediction** 模型，并在 AAA 商业游戏及 70+ 开源项目上验证模型在 AUC 与 MCC 上的提升。 |
| **软件迁移、微服务化与组织耦合** | ③ Interactive, Iterative, Tooled, Rule‑Based Migration of Microsoft Access to Web Technologies ⑤ Evaluating Microservice Organizational Coupling based on Cross‑service Contribution ⑨ Systematic Mapping of Monolithic Applications to Microservices Architecture | 传统迁移项目往往依赖少量专家，缺少可重复、可交互的迁移流程；微服务拆分后团队间的跨服务贡献导致组织耦合、技术债。 | ③提出 **交互式‑迭代‑工具化‑规则驱动** 的迁移方法，提供迁移过程 artefacts（迁移规则、映射库等）并在 Java/Pharo、Java/TypeScript、SpringBoot‑Angular 三组案例中验证；⑤基于 **ownership** 与 **cross‑service contribution** 自动量化组织耦合；⑨提供 **domain‑driven** 的系统化拆分方法，并在金融系统案例中展示对复杂单体的可行性。 |
| **跨语言/跨平台静态分析与验证** | ④ ReuNify: A Step Towards Whole Program Analysis for React Native Android Apps ⑧ NeuroCodeBench: a plain C neural network benchmark for software verification | React Native 的 JS ↔ 原生桥接导致现有分析工具覆盖率低；神经网络代码的安全属性缺乏可验证基准。 | ④实现 **REUNIFY**：将 JavaScript 与原生 Java/Kotlin/Objective‑C/Swift 融合成统一的 **intermediate language (Jimple)**，让 **Soot** 能对整个 React Native 应用做完整的控制流/数据流分析；实验显示 Jimple 行数 ↑70%，调用图节点 ↑84%，隐私泄漏检测额外捕获 2 条。⑧发布 **NeuroCodeBench**：32 个用纯 C 编写的神经网络、607 条安全属性，覆盖数学库、激活函数等六大类；初步评估表明现有 C 代码验证器因库支持不足和网络规模而判定错误率高。 |
| **生成式 AI 与大模型在软件工程中的测试、评估与使用** | ⑥ Software Testing of Generative AI Systems: Challenges and Opportunities ⑦ The Devil is in the Tails… ⑩ Automatically Testing Functional Properties of Code Translation Models ⑪ Prompted Software Engineering in the Era of AI Models | 生成式 AI（GenAI）和代码大模型（LLM）产生的输出高度多样，传统测试方法难以覆盖；数据分布的长尾特性显著影响模型性能；缺乏自动化、可度量的评估手段。 | ⑥系统性梳理 **GenAI 测试** 的挑战（如输出不可预测、语义多样、对抗性产生），并提出可能的研究路线（自动化属性生成、对抗测试、质量度量）。⑦通过 **长尾分布** 实证表明，LLM 在罕见标签上的表现下降 30%–254%，提醒研究者关注数据平衡与少数类学习。⑩首次提出 **属性驱动的功能测试** 框架，对代码翻译模型进行 **property‑based testing**，并创新 **property‑guided search**：在同一模型上迭代调参以获取满足指定属性的更好翻译。⑪引入 **Prompted Software Engineering (PSE)** 概念，系统阐述在需求、设计、实现、测试等全生命周期中如何构造“高质量 Prompt”，兼顾准确性与风险控制。 |

---

## 二、详细工作解读  

### 1. 视觉化编程缺陷定位与预测  

#### 1.1 论文① – *SZZ‑VC*  
- **背景**：SZZ（Sliwerski、Zimmermann、Zeller）是业界标准的缺陷根因追踪方法，依赖行级差异来回溯缺陷引入提交。视觉化编程（如 UE Blueprint、Unreal Visual Scripting）使用图形节点而非文本行，导致 SZZ 失效。  
- **方法**：将 **diff** 从 “行” 替换成 **图形元素的增删改**（节点、连线、属性）。算法步骤：① 解析两版本的图形表示；② 计算图结构差异；③ 关联到对应的 **defect‑fix commit**；④ 追溯到导致缺陷的 **visual‑change commit**。  
- **实验**：在一家 AAA 级游戏的内部项目以及 12 个开源项目（共 20 起 visual programming 缺陷）中验证。结果显示能够成功定位缺陷引入点，且对 **3 种不同的 Visual Programming Language**（未披露具体名称）均有效。  
- **意义**：为以图形方式编写代码的团队提供了首个自动化根因追踪工具，填补了视觉化编程缺陷分析的空白。  

#### 1.2 论文② – 多语言 AAA 项目中的视觉代码缺陷预测  
- **观察**：在同一 AAA 项目中，包含 visual code 的提交比仅 textual code 更容易引入缺陷。传统基于文本的 **Just‑in‑Time (JIT) defect prediction** 系统（EA 采用的模型）忽略了这一点。  
- **模型**：构建 **多语言特征集合**：① 传统文本特征（如代码复杂度、变更规模），② **visual‑code metrics**（节点数、连线密度、图深度等），③ **language‑agnostic** 特征（提交者活跃度、历史缺陷率）。使用 **随机森林** 与 **XGBoost** 进行二分类预测。  
- **评价对象**：① AAA 商业游戏内部代码库，② 70 个开源项目（同时包含 textual 与 visual code）。  
- **结果**：引入 visual‑code 特征后，模型的 **AUC** 与 **MCC** 均有显著提升（具体提升数值在论文图表中），尤其在 **visual‑code 主导的项目** 中提升最为明显。  
- **贡献**：首次系统化证明视觉编程特征对缺陷预测有价值，建议工业界在缺陷预测平台中加入 visual‑code 特征模块。  

#### 1.3 综合点评  
- **共性**：两篇论文均聚焦 **视觉化编程** 的缺陷问题，分别从 **根因定位** 与 **缺陷预测** 两个层面提供解决方案。  
- **差异**：①侧重 **静态历史追踪**（SZZ‑VC），提供对已经发生的缺陷的溯源；②侧重 **预测**，为未来的提交提供风险评估。    
- **趋势**：随着游戏、低代码平台对 visual programming 的依赖加深，**针对图形化代码的质量保障工具**将成为新的研发热点，未来可能出现 **visual‑code 静态分析、自动修复** 等进一步扩展。  

---  

### 2. 软件迁移、微服务化与组织耦合  

#### 2.1 论文③ – 交互式、迭代、工具化、规则驱动的迁移框架  
- **场景**：将传统 **Microsoft Access** 单体应用迁移到 **Web 前端 + 微服务后端**（Java、SpringBoot、Angular、Typescript、Pharo 等）。  
- **核心思想**：**开发者驱动**，提供 **Rule‑Based** 的迁移规则库，配合 **交互式迭代** 的可视化工具，让开发者在每一次迁移步骤后即时验证与调整。  
- **关键 artefacts**：① 迁移语言映射表（Access SQL → Java/JPA），② GUI 组件映射（Access 表单 → Angular 组件），③ 架构迁移指南（单体 → 微服务）。  
- **验证**：三类迁移案例 → **库/范式迁移**（Access → Java/Pharo），**表/查询迁移**（Access → Java/Typescript），**表单迁移**（Access → SpringBoot + Angular）。每种案例均展示了迁移前后功能等价性与性能指标。  
- **创新点**：首次把 **规则驱动** 与 **交互式迭代** 结合，形成闭环的迁移方法论，降低了对迁移专家的依赖。  

#### 2.2 论文⑤ – 组织耦合度量  
- **背景**：微服务强调 **高内聚、低耦合**，但跨服务调用导致 **技术债**；更进一步，团队在 **跨服务贡献**（即多个团队共同修改同一微服务）上也会产生耦合。  
- **方法**：定义 **Organizational Coupling** 概念，基于 **ownership 信息**（哪位开发者负责哪些微服务）与 **cross‑service contribution**（开发者对非所属微服务的提交）计算耦合度量。  
- **实现**：自动化抽取 Git commit、代码归属、服务调用图，生成 **耦合热力图** 并提供 **阈值报警**。  
- **价值**：帮助管理层提前发现组织层面的高耦合风险，指引团队进行 **模块重新划分** 或 **职责边界调整**。  

#### 2.3 论文⑨ – 单体到微服务的系统映射  
- **动机**：传统单体系统因代码规模、部署难度等问题日益难以维护，企业倾向 **微服务化**。  
- **技术路线**：采用 **Domain‑Driven Design (DDD)** 的 **Bounded Context** 分析，结合 **静态依赖图** 与 **业务用例**，自动识别 **潜在微服务候选**。  
- **案例**：对一个金融核心业务系统进行拆分，使用 **业务实体聚类 + 数据库拆分** 生成 **微服务划分方案**。实验表明，拆分后开发效率提升、部署时延下降；但对 **复杂度低** 的系统效果不显著。  
- **结论**：该方法对 **大型、业务复杂的单体** 有明显价值，可作为迁移前的 **可行性评估** 工具。  

#### 2.4 综合点评  
- **共性**：三篇论文皆关注 **从单体或传统平台向微服务/现代架构转型**，但视角不同：技术迁移（③）、组织耦合（⑤）与 **系统层面划分方法**（⑨）。  
- **差异**：③强调 **迁移过程的可交互、可迭代**，适用于 **业务人员可参与** 的低代码场景；⑤侧重 **组织层面的度量**，提供管理决策依据；⑨提供 **自动化划分** 的方法论，适用于 **大规模遗留系统**。  
- **趋势**：未来可能出现 **迁移、组织耦合评估、自动划分** 的完整工具链，实现 **从代码、业务到组织的全链路微服务化**。  

---  

### 3. 跨语言/跨平台静态分析与验证  

#### 3.1 论文④ – REUNIFY：React Native 的整体程序分析  
- **挑战**：React Native 应用由 **JavaScript** 与 **原生代码（Java/Kotlin / Objective‑C/Swift）** 通过 **bridge** 交互。传统静态分析工具（如 **Soot**）只能看到单一语言侧，导致 **调用图不完整**，隐私泄漏等安全问题被遗漏。  
- **解决方案**：REUNIFY 将两侧代码 **翻译成统一的中间语言 Jimple**，并在 **Soot** 中统一分析。主要步骤：① 解析 JavaScript (AST) → Jimple；② 解析原生代码 → Jimple；③ 在桥接层生成 **跨语言调用映射**；④ 合并两侧 Jimple，生成 **完整的调用图**。  
- **实验**：对 1 007 款最流行的 React Native Android 应用进行评估：Jimple 行数增加 70%，调用图新节点 ↑84%，使用 **taint analysis** 额外发现 **2 条隐私泄漏**（平均每个应用）。  
- **意义**：为 **跨平台移动应用安全评估** 提供了可行的 **全局视角**，为后续的漏洞检测、性能分析奠定基础。  

#### 3.2 论文⑧ – NeuroCodeBench：C 语言神经网络验证基准  
- **需求**：神经网络在安全关键场景（自动驾驶、医疗）中被嵌入 C 代码实现。现有 **软件验证器**（如 CBMC、KLEE）主要针对传统算法，对 **神经网络的数值误差、激活函数实现** 缺乏专门属性。  
- **基准构造**：提供 **32 个网络**（包括 MLP、CNN、RNN）以及 **607 条安全属性**（如 “激活函数输出范围不超出 [-1,1]”、 “误差累计不超过阈值”），属性分为 6 类：数学库、激活函数、纠错网络、传递函数近似、概率密度估计、强化学习。  
- **评估**：使用多款 **state‑of‑the‑art C 代码验证工具**（工具 A、B、C）对基准进行验证，发现因 **标准数学库支持不足** 与 **网络规模**（层数、参数量）导致的大量 **误判**（未能证明属性或误报）。  
- **启示**：需要在验证工具中加强对 **C 标准库的模型化**，以及针对 **深度网络特性的抽象**（如张量运算抽象），才能满足神经网络软件的安全需求。  

#### 3.3 综合点评  
- **共性**：两篇工作都聚焦 **跨语言或跨层次的整体分析**：React Native 跨语言的运行时桥接、C 代码中深度学习模型的数值行为。均通过 **抽象统一的中间表示**（Jimple）或 **属性基准**，弥补已有工具的盲区。  
- **差异**：④侧重 **动态行为（调用图、污点）** 的完整建模；⑧侧重 **形式化属性验证** 的基准建设，关注 **安全属性** 的可验证性。  
- **趋势**：随着 **跨平台框架** 与 **嵌入式 AI** 越来越普遍，**统一中间语言 + 领域属性库** 将成为提升静态分析与形式验证覆盖率的关键路径。  

---  

### 4. 生成式 AI 与大语言模型（LLM）在软件工程中的测试、评估与使用  

#### 4.1 论文⑥ – 生成式 AI 系统的测试挑战  
- **核心论点**：GenAI（如 ChatGPT、Copilot）能够生成 **创意内容**（代码、文档、设计稿），但其 **输出的随机性、上下文依赖、潜在偏见** 让传统的 **单元测试、系统测试** 难以直接适用。  
- **挑战归纳**：① **输入空间无限**，难以覆盖；② **输出语义多样**，难以定义“正确”；③ **对抗性生成** 能够轻易绕过现有安全检测；④ **生态系统缺少标准基准**。  
- **研究机会**：提出 **自动化
