# 2022-12-09 · cs.SE · Part 1/1

> 论文数：9 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑12‑09 cs.SE 研究动态报告  

**数据来源**：本报告基于 arXiv 同一天（2022‑12‑09）发布的 9 篇软件工程（cs.SE）论文的标题与摘要，严格遵循原文信息，未作任何捏造或推断。  

---

## 一、整体热点概览  

| 方向 | 代表性论文 | 关键技术/概念 |
|------|------------|--------------|
| **AI + 软件测试** | 1 《Fill in the Blank…》、2 《Machine Learning‑based Test Selection…》、5 《Industrial­ly Applicable System Regression Test Prioritization…》 | Large Language Model (LLM) + Prompt engineering、机器学习驱动的测试用例筛选、基于历史运行数据的回归测试优先级 |
| **工业自动化软件度量与复用** | 4 《Measuring the Overall Complexity…》、7 《MICOSE4aPS…》、8 《A Model Driven Approach…》、9 《Boosting Extra‑functional Code Reusability…》 | IEC 61131‑3 标准（图形/文本语言）、复杂度/成熟度度量、模型驱动工程 (MDE)、面向可复用性的对象化扩展 |
| **机器人软件工程实践** | 3 《Industry Best Practices in Robotics Software Engineering》 | 大型机器人项目（NASA JPL、Bosch、Waymo、XITASO）经验总结 |
| **深度学习模型的工程化模块化** | 6 《Decomposing a Recurrent Neural Network into Modules…》 | RNN（Vanilla/LSTM/GRU）模块划分、模型重用与局部替换、无需全模型重新训练 |

可以看到 **“AI 赋能测试”和“工业控制软件的度量‑复用”** 成为当日最活跃的两个细分方向。两者都有共同点：**通过数据驱动或模型化手段，使软件质量保证更高效、可度量、可复用**，并且均对 **传统软件工程方法在新场景（移动端、自动驾驶、工业4.0）中的迁移** 进行探索。

---

## 二、代表性工作详细解读  

### 1. AI + 软件测试  

#### 1.1 《Fill in the Blank: Context‑aware Automated Text Input Generation for Mobile GUI Testing》  
- **核心问题**：移动 App 的 GUI 测试常因缺少语义正确的文本输入（如航班出发地、电影名称）而卡在页面切换，导致测试覆盖率低。  
- **创新方法**：利用 **Large Language Model (LLM)** 生成与当前 GUI 上下文相匹配的输入文本。作者设计了 **Prompt‑based data construction & tuning** 流程：自动抽取 GUI 控件属性、标签以及可能的输入提示，形成 LLM 的训练/微调数据，省去人工编写 Prompt 的成本。  
- **实验与成果**：在 106 个 Google Play 应用上对比 5 种基线方法，**通过率提升至 87%（比最佳基线高 93%）**；与商业 GUI 测试框架集成后，可额外覆盖 **42% 的 activity、52% 的页面**，并引发 **122% 更多的 bug**。  
- **实际价值**：为移动端自动化测试提供“一站式”文本输入方案，直接降低了手工编写测试脚本的门槛。

#### 1.2 《Machine Learning‑based Test Selection for Simulation‑based Testing of Self‑driving Cars Software》  
- **核心问题**：在车载仿真平台中，需要运行海量、时长不等的测试场景；大部分测试对发现缺陷帮助有限，造成资源浪费。  
- **创新方法**：提出 **SDC‑Scissor (SDC coSt‑eﬀective teSt SelectOR)**，使用机器学习模型（论文重点分析 **Logistic 回归**）预测每个仿真用例是否可能触发缺陷。只运行“有价值”的用例，跳过 “安全且信息量低” 的用例。  
- **实验结果**：在工业合作伙伴提供的真实仿真数据集上，Logistic 模型取得 **准确率 70%、精确率 65%、召回率 80%**，成功 **过滤掉约 50% 的冗余测试**，比两种传统基线（随机抽样、基于覆盖率的筛选）表现更好。  
- **工业意义**：直接对接汽车制造商的仿真平台，展示了机器学习在 **高价值仿真测试资源调度** 中的可行性。

#### 1.3 《Industrially Applicable System Regression Test Prioritization in Production Automation》  
- **核心问题**：在自动化生产系统（aPS）中，系统改动后需要快速定位回归缺陷；现场测试时间紧张，且测试顺序往往依赖经验。  
- **创新方法**：基于 **历史运行日志** 进行 **变更识别 + 影响分析**：先识别哪些代码/配置被修改，再评估过去哪些测试用例曾触及这些被修改的部件，从而对测试用例进行 **概率排序**，优先执行最可能发现回归的用例。  
- **实验与评估**：在与工业合作伙伴共同完成的实际生产线案例中，专家评审认为该方法显著提升了回归缺陷的早期发现率，节约了现场调试时间（具体节约量在摘要中未量化）。  
- **价值定位**：提供了 **面向现场生产环境的实时测试优先级决策**，弥补了传统回归测试缺乏数据支撑的空白。

> **共性**：三篇工作均围绕 **“利用数据/模型提升测试效率”**，分别在 **文本输入生成、仿真测试筛选、现场回归测试排序** 三个层面展开。方法上，一篇侧重 **Prompt‑engineered LLM**，一篇采用 **传统机器学习分类器**，另一篇则是 **基于历史运行数据的规则/统计分析**。这体现了**AI 与软件测试的多样化融合趋势**。

---

### 2. 工业自动化软件的度量、建模与复用  

#### 2.1 《Measuring the Overall Complexity of Graphical and Textual IEC 61131‑3 Control Software》  
- **挑战**：工厂自动化控制软件（基于 IEC 61131‑3）既有 **图形（Ladder、Function Block）** 又有 **文本（Structured Text）** 两种表现形式，传统复杂度指标大多针对纯文本代码，难以统一评估。  
- **贡献**：  
  1. **综合比较** 了文献中已有的复杂度定义，结合 **专家访谈**（定性问卷）确认实际工业专家对“复杂度”的感知。  
  2. 提出 **一套统一度量指标**，涵盖 **规模、数据结构、控制流、信息流、词法结构** 五类，兼容 **图形和文本** 两种语言。  
  3. 给出 **度量结果解释框架**，帮助工程师快速定位最复杂的控制单元，为后续 **重构或模块化** 提供依据。  
- **验证**：在两家德国大型工厂的真实控制项目中进行评估，证实指标能够有效区分“易维护”与“难维护”单元。  

#### 2.2 《MICOSE4aPS: Industrially Applicable Maturity Metric to Improve Systematic Reuse of Control Software》  
- **背景**：aPS（automated Production Systems）往往需要 **长寿命、可靠性**，而 **IEC 61131‑based** 软件的 **复用成熟度** 缺乏客观评估手段。  
- **核心方案**：提出 **MICOSE4aPS**——一种基于 **IEC 61131‑3** 的 **成熟度度量模型**，通过 **20+ 项指标**（如模块耦合度、接口一致性、文档完整度等）量化软件的 **可复用性成熟度**。  
- **工业落地**：在一家食品包装机械领域的顶尖供应商进行深度评估，结合 **开发流程** 自动计算度量，帮助项目经理快速发现阻碍复用的薄弱环节。专家评审确认该度量对 **提升复用管理效率** 有显著帮助。  

#### 2.3 《A Model Driven Approach on Object Oriented PLC Programming for Manufacturing Systems with regard to Usability》  
- **目标**：在 **PLC** 编程中引入 **面向对象** 与 **模型驱动工程 (MDE)**，提升 **可用性**（ISO 9241‑11 定义的有效性、效率、用户接受度）和 **模块化程度**。  
- **方法**：提出 **modAT4rMS**（modular Automation for reuse in manufacturing Systems）方法论：  
  - 采用 **UML** 与 **SysML** 中挑选的符号，形成 **结构图 + 行为图** 的统一表示。  
  - 通过 **层次化抽象** 降低结构模型的抽象层次，使工程师更易于理解和维护。  
  - 开发 **modAT4rMS 编辑器原型**，支持图形化建模与代码生成。  
- **实验**：对 **168 名参与者**（包括工业从业者与机电专业学生）进行对比实验，结果显示相较于传统 **IEC 61131‑3 程序式** 编程和 **plcML**（UML‑profile）方法，modAT4rMS 在 **编程速度、错误率、用户满意度** 三项指标上均有显著提升。  

#### 2.4 《Boosting Extra‑functional Code Reusability in Cyber‑physical Production Systems: The Error Handling Case Study》  
- **问题**：在 CPPS（Cyber‑Physical Production Systems）中，除功能代码外的 **额外功能**（如诊断、错误处理）经常与 **HMI** 紧耦合，导致 **可复用性差、维护成本高**。  
- **提出**：两套实现方案：  
  1. **过程式**（procedural）实现：基于 IEC 61131‑3 的传统结构化编程。  
  2. **面向对象**（object‑oriented）实现：利用 **IEC 61131‑3 的 OOP 扩展**（如类、继承、接口）对错误处理进行模块化。  
- **研究结论**：通过 **族模型（family model）** 对比两种实现的 **依赖关系、变体管理**，发现 **面向对象方案** 更利于 **计划好的复用**，能显著降低因功能变更导致的错误处理代码改动范围。  

> **共性**：四篇论文围绕 **IEC 61131‑3**（PLC 编程标准）展开，分别从 **复杂度度量、成熟度评估、模型驱动可用性提升、额外功能复用** 四个维度系统化地探讨工业控制软件的 **可度量、可视化、可复用**。技术趋势表现为 **把传统软件工程的度量、模块化、MDE 思想迁移到图形化/面向对象的工业自动化编程中**。

---

### 3. 机器人软件工程最佳实践  

#### 3.1 《Industry Best Practices in Robotics Software Engineering》  
- **形式**：第 3 届 **International Workshop on Robotics Software Engineering** 的小组讨论报告。  
- **核心内容**：从 **NASA/Caltech JPL**（航天机器人体系结构）、**Bosch**（模型驱动开发）、**Waymo**（自动驾驶系统的开发与测试）以及 **XITASO**（机器人软件测试）四个业内标杆，提炼出 **架构设计、模型驱动、持续集成、场景化测试** 等关键最佳实践。  
- **价值**：为学术研究者与工业从业者提供 **跨组织、跨领域的经验沉淀**，帮助新进入机器人工程的团队快速定位需要重点关注的工程实践。  

---

### 4. 深度学习模型的模块化工程  

#### 4.1 《Decomposing a Recurrent Neural Network into Modules for Enabling Reusability and Replacement》  
- **研究动机**：在传统软件工程中，模块化、可替换是提升维护性与复用性的核心手段；而 **RNN**（包括 **Vanilla、LSTM、GRU**）由于 **循环结构、不同激活函数以及时序输入输出** 的特性，尚未有系统的模块化方法。  
- **技术突破**：  
  1. 定义 **RNN 模块边界**（输入门、记忆单元、输出门等），并通过 **层级切分** 将完整网络拆分为若干 **独立子模型**。  
  2. 针对每种 RNN 结构给出 **分解/重组规则**，确保拆解后子模块仍保持原有 **时序依赖**。  
  3. 通过 **模块级微调**（不重新训练全网）实现 **功能迁移**（如将英文到中文的翻译模型中的“语言特定”模块替换为德语）以及 **故障修复**（仅替换产生错误的子模块）。  
- **实验评估**：在 **Math QA、Brown Corpus、Wiki‑toxicity、Clinc OOS、Tatoeba** 五类任务共计 5×4=20 组实验中，模块化带来的 **准确率下降仅 0.6%**，而 **BLEU** 轻微提升 **+0.10%**，证明 **模块化的代价很小**，且能够实现 **即时复用/替换**。  
- **意义**：首次把 **软件工程的模块化思想迁移到循环神经网络**，为后续 **深度模型的可维护、可演化** 打下方法学基础。  

---

## 三、新颖方法一览（技术亮点）  

| 方法 | 所属论文 | 关键创新点 |
|------|----------|-----------|
| **Prompt
