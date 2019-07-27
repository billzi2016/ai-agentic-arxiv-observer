# 2019-07-22 · cs.LO · Part 1/1

> 论文数：12 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2019‑07‑22  cs.LO  当日研究动态报告**  

---  

## 一、热点研究方向概览  

| 方向 | 涉及论文（编号） | 研究核心 | 何种新颖性 |
|------|------------------|----------|------------|
| **1. 多主体认知、证据与信念的形式化** | 1、3、5、7 | ① 证据解释的*不确定性*（《Uncertainty About Evidence》）<br>② 省察公理在多代理情境中的作用（《When Do Introspection Axioms Matter…》）<br>③ 在公共公告逻辑中区分*真值*与*意义*（《How to Agree without Understanding Each Other》）<br>④ 结合**Founded** 与 **Epistemic Splitting** 的新语义（《Founded (Auto)Epistemic Equilibrium Logic…》） | *双模态*、*交叉模态*、*意义层*、*分裂性质*的系统化研究，显著提升了对“我知道什么、我怎样解释证据、我与他人的知识交互”等复杂认知情形的表达能力。 |
| **2. 非单调推理的代数统一框架** | 4、6 | ① 用 **LogAG** 代数分级逻辑统一默认逻辑、自动认知逻辑、否定失败等非单调体系（《A Unified Algebraic Framework for Non‑Monotonicity》）<br>② 将**默认推理**与**去伦理动作逻辑**结合，并通过**布尔代数**实现代数完备性（《An Algebraic Approach for Action Based Default Reasoning》） | 通过**代数结构**把散落的非单调形式主义纳入同一语义宇宙，实现了可比较、可迁移的理论平台。 |
| **3. Answer Set Programming（ASP）语义与求解技术的提升** | 8、9 | ① 抽象求解器（abstract solvers）与**骨干（backbone）**技术交叉，用于**谨慎推理**（《Abstract Solvers for Computing Cautious Consequences…》）<br>② 针对**不一致（paracoherent）**程序的**split semi‑equilibrium**语义提供更高效的计算方法（《Better Paracoherent Answer Sets with Less Resources》） | 将 **SAT** 中的技巧搬到 **ASP**，并在 **paracoherent** 语义上实现资源占用的大幅下降。 |
| **4. 过程等价性与博弈化表征的范畴化研究** | 10、12 | ① 用**纤维化（fibrations）**与**余密度（codensity）**构造统一的**bisimilarity**游戏框架（《Codensity Games for Bisimilarity》）<br>② 在 **LTL 合成** 中引入**语义标记（semantic labelling）**，配合**Q‑learning**提升**Parity 游戏**求解（《Semantic Labelling and Learning for Parity Game Solving…》） | 将 **范畴论** 与 **博弈论** 结合，实现了对**量化系统**、**概率系统**等更一般化的等价性判定；并首次把**学习**引入 **Parity 游戏** 的策略改进。 |
| **5. 社会选择理论在知识库聚合中的跨界** | 11 | 将**社会选择**的聚合机制迁移到**关系数据库**模型，研究在完整性约束下的**一致聚合**以及查询可交换性（《Social Choice Methods for Database Aggregation》） | 为 **多源数据融合** 提供了理论保证，开启了逻辑/数据库与社会科学交叉的路径。 |

> **总体趋势**：  
> - **模态/证据逻辑** 正在从单一知识/信念扩展到**证据解释不确定性**、**意义层面**以及**多主体交互**；  
> - **代数方法** 成为统一不同非单调推理体系的核心工具；  
> - **ASP** 研究正向“**求解效率**+“**不一致容错**”双向突破；  
> - **范畴化与学习** 为传统的**系统等价性游戏**注入了更强的可扩展性与自动化；  
> - **社会选择** 开始渗透到**知识表示**的聚合层面，说明逻辑学与经济学的跨学科融合正在加速。  

---  

## 二、代表性工作详评（逐篇）

### 1. *Uncertainty About Evidence*  (编号 1)  

- **核心贡献**：提出一种**双模态逻辑**，分别刻画**“知识”(K)** 与**“证据蕴涵”(E)**。与传统模型把证据固定为一个确定的世界子集不同，本文允许**同一证据在不同可能世界中对应不同子集**，从而把“证据解释的不确定性”本身引入模型。  
- **技术要点**：  
  - 将证据模型视为**拓扑空间的广义化**，在每个世界都有一个对应的“证据集合”。  
  - 区分**实际蕴涵**（证据客观上支撑的结论）与**主体已知的蕴涵**（代理人能够确认的结论），后者通常更弱。  
  - 完备的**双模态系统**（K + E）及其**公理化**；进一步扩展加入**信念模态**（B）与**可知性模态**（内部算子），形成更丰富的**三模态框架**。  
- **适用场景**：法律推理、情报分析、科学实验报告等需要**把证据解释的多义性**正式化的领域。  

### 2. *Credible Information, Allowable Information and Belief Revision – Extended Abstract*  (编号 2)  

- **核心贡献**：在经典 **AGM** 信念修正框架上加入两层新概念：  
  1. **可信信息（credible）**：如果信息不可信，则 **AGM 成功公理**（新信息必然被接受）可以被放弃。  
  2. **可容信息（allowable）**：信息虽不被完整接受，却可以被**“认真对待”**（在后续推理中仍有影响）。  
- **技术要点**：  
  - 把 **经济学中的选择结构（choice structures）** 与 **AGM 修正函数** 建立**广义对应**（Generalized Choice Structures, GCS）。  
  - 给出 **过滤信念修正（filtered belief revision）** 的**句法分析**，证明其与 GCS 的双向对应关系。  
- **适用场景**：信息来源可靠度不一的情报系统、舆情分析平台、自动化的**可信数据融合**。  

### 3. *When Do Introspection Axioms Matter for Multi‑Agent Epistemic Reasoning?*  (编号 3)  

- **核心贡献**：系统性回答**单体省察公理（4 与 5）**在**多代理**情境下是否“重要”。  
- **关键概念**：**Agent‑alternating 公式**（如 `□ₐ □ᵦ □ₐ p`），即 **交替出现不同主体的模态运算**；排除 **同一主体自递归**（`□ₐ □ₐ p`）。  
- **主要结果**：  
  - 对**信念逻辑**（KD）而言，加入 **4/5** 或 **B**（对称性）不产生**新**的 agent‑alternating 公式——**省察公理是保守的**。  
  - 对**知识逻辑**（KT）情况则不同，省察公理会影响可推导的公式，但在更狭窄的 **agent‑nonrepeating** 公式上仍保持保守。  
- **意义**：在设计**多主体系统**（如分布式协议、博弈模型）时，可依据任务需要**省去不必要的公理**，从而简化模型检查的复杂度。  

### 4. *A Unified Algebraic Framework for Non‑Monotonicity*  (编号 4)  

- **核心贡献**：构造**LogAG**——一种**代数分级逻辑**，能够**同一框架**内部化**默认逻辑、自动认知逻辑、否定失败、环绕（circumscription）**等主流非单调形式。  
- **技术路径**：  
  - 基于 **Lin & Shoham** 的 **argument systems**（论证系统），把每个论证视为 **LogAG** 中的**理论**。  
  - 证明 **LogAG** 捕获 **argument systems 的 belief spaces**，进而覆盖 **default logic、autoepistemic logic** 等。  
  - 展示 **LogAG** 包含 **possibilistic logic**，并满足 **Makinson** 的**理性公理**（postulates）。  
- **适用场景**：需要在同一平台上处理**默认规则**、**异常推理**和**不确定性度量**的**知识库**、**专家系统**。  

### 5. *How to Agree without Understanding Each Other: Public Announcement Logic with Boolean Definitions*  (编号 5)  

- **核心贡献**：在 **Public Announcement Logic (PAL)** 基础上加入 **Boolean Definitions**，实现**意义层 (meaning)** 与**真值层 (truth‑value)** 的双维度表征。  
- **创新点**：  
  - **“理解”**被形式化为**对命题意义的认知**；**“知道”**则仍对应**命题真值**。  
  - 形式化**“理解而不知真假”**、**“知道真假而不理解意义”**的情形，并提供**完整的公理系统**。  
- **案例展示**：展示多个代理在**公开公告**后能够**达成一致（agree）**，但**对同一命题的意义解释仍有分歧**。  
- **潜在应用**：分布式协商、跨语言或跨文化的**语义对齐**、**信息安全**（防止对方理解隐蔽语义）。  

### 6. *An Algebraic Approach for Action Based Default Reasoning*  (编号 6)  

- **核心贡献**：把 **默认推理** 与 **去伦理动作逻辑（deontic action logic）** 结合，形成**默认‑去伦理动作逻辑**。  
- **技术亮点**：  
  - 基于 **Segerberg** 的 **去伦理动作逻辑**，利用 **布尔代数**（Boolean Algebra）工具，推广 **代数完备性** 到 **Default Logics**。  
  - 模型能够表达 “**没有明确禁止** → 默认允许” 与 “**没有明确允许** → 默认禁止” 两类常见假设。  
- **适用领域**：**自主系统**（机器人、无人机）在**规范不完整**时的行动决策；**法规合规性检查**中对**缺失规则的默认解释**。  

### 7. *Founded (Auto)Epistemic Equilibrium Logic Satisfies Epistemic Splitting*  (编号 7)  

- **核心贡献**：证明 **FAEEL**（Founded Autoepistemic Equilibrium Logic） 同时满足 **Foundedness** 与 **Epistemic Splitting** 两大语义属性。  
- **关键方法**：  
  - 给出 **FAEEL** 的另一种描述：**G91**（Gelfond 的原始语义） 与 **FEEL**（Founded Epistemic Equilibrium Logic） 的组合。  
  - 把 **FEEL** 视作 **S5** 的**稳定模型语义**的外推。  
- **意义**：在 **epistemic ASP**（含**自我参考**的程序）中既避免 **自支撑（unfounded）** 推理，又能通过 **分裂** 把程序拆解为**模块**求解，提升可解释性与计算效率。  

### 8. *Abstract Solvers for Computing Cautious Consequences of ASP programs*  (编号 8)  

- **核心贡献**：设计并实现**抽象求解器**，用以**谨慎推理**（cautious reasoning）——即求出所有 **答案集** 中共同成立的原子。  
- **创新策略**：  
  - 引入 **SAT 背景（backbone）** 技术，以 **“必然真”** 的概念帮助剪枝。  
  - 通过 **抽象解释模型**（abstract interpretation）形式化求解流程，并实现 **WASP** 插件。  
- **实验结果**：在 **ASP 竞赛** 基准上表现与
