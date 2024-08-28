# 2024-08-22 · cs.SE · Part 1/1

> 论文数：10 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑08‑22 cs.SE 当日研究动态报告  

## Ⅰ 热点概览  

本日提交的 10 篇论文主要围绕**大型语言模型（LLM）在软件工程中的应用**、**软件测试与质量保障**以及**开发过程中的人因因素**三大主题展开。  

| 主题 | 论文编号（标题） | 关键关键词 |
|------|------------------|------------|
| **LLM + 代码** | 1 *Enhancing Automated Program Repair with Solution Design*  <br>2 *Better Debugging: Combining Static Analysis and LLMs for Explainable Crashing Fault Localization* <br>4 *AutoTest: Evolutionary Code Solution Selection with Test Cases* <br>5 *Search‑Based LLMs for Code Optimization* <br>6 *Unlearning Trojans in Large Language Models: A Comparison Between Natural Language and Source Code* | 人机协同、提示工程、进化搜索、可解释性、防御/安全 |
| **测试与软件质量** | 3 *Which Combination of Test Metrics Can Predict Success of a Software Project?* <br>8 *Data Quality Antipatterns for Software Analytics* <br>10 *Impact of Usability Mechanisms: A Family of Experiments on Efficiency, Effectiveness and User Satisfaction* | 测试覆盖、混合模型、数据质量、可用性度量 |
| **过程与人因** | 7 *Effect of Requirements Analyst Experience on Elicitation Effectiveness* <br>9 *Remote Communication Trends Among Developers and Testers in Post‑Pandemic Work Environments* | 经验效应、远程协作、沟通模式 |

上述划分帮助我们在后续章节中先把同类工作进行共性归纳，再逐篇对比亮点。

---

## Ⅱ 代表性工作与核心贡献  

### 1. LLM + 代码方向  

#### 1.1 人机协同的**自动程序修复**（Paper [1]）  
- **核心思路**：在 Prompt 中注入“设计 rationales (DR)”——即开发人员在 Jira 等 Issue 系统里留下的设计解释与前置原因。  
- **实现机制**：将 DR 与待修复的代码一起喂给 **GPT‑4‑Turbo**，并在生成补丁后采用**反馈式自省**（self‑reflective）框架：模型再次查看自己的输出、参考已生成的补丁与推荐的标识符，进行二次提升。  
- **实验**：自建 **938 对 issue‑patch** 数据集（两大开源仓库），全匹配率（full‑match）提升 **4.7 倍**，CodeBLEU 亦显著上升。  
- **跨模型迁移**：仅把 DR 纳入 Prompt，即可在 **CodeLlama、GPT‑3.5、GPT‑4** 上取得全匹配率的可观提升，证明 DR 的通用价值。  
- **意义**：首次系统化利用 Issue‑level 设计说明进行 **human‑in‑the‑loop** 程序修复，为 APR 研究打开了“设计文档即知识库”的新思路。  

#### 1.2 **可解释的崩溃定位**（Paper [2]）  
- **问题**：仅靠调用图或历史修复记录定位框架层异常的局限（覆盖不足、缺少解释）。  
- **创新**：  
  - **Exception‑Thrown Summary (ETS)**：通过**静态分析**抽取异常抛出语句的关键元素（异常类型、触发条件、涉及的框架 API）。  
  - **Candidate Information Summary (CIS)**：为每个候选方法构造的解释上下文（调用链、异常相关变量、代码片段等），同样由静态分析生成。  
  - **LLM 辅助解释**：使用 LLM（未指明模型）基于 CIS 生成自然语言解释，提升用户对定位结果的信任度。  
- **工具**：实现 **CrashTracker**，在 Android 框架崩溃场景中达成 **MRR=0.91**，解释满意度提升 **67 %**。  
- **价值**：把**语义层面的异常描述**与**LLM 生成的自然语言解释**结合，提供了“定位+解释”一体化的调试新范式。  

#### 1.3 **演化式代码解答选择**（Paper [4]）  
- **背景**：大模型一次性生成多个候选代码，如何挑选最优解成为瓶颈。  
- **方法**：  
  - 采用 **codegen‑16B、code‑davinci‑002、incoder‑6B** 生成候选实现与对应测试用例。  
  - 对每个候选执行测试，形成 **共识集**（通过率最高的测试子集）。  
  - 基于 **遗传算法**（选择、变异、交叉）进行 **进化搜索**，使用超参数 α、β 调节适应度函数。  
- **实验**：在 **HumanEval**（164 题）上 **pass@1** 提升约 **10 %**，显示进化搜索能够显著提升“一次选对”的概率。  
- **意义**：首次把 **进化计算** 与 **LLM 代码生成** 串联，证明“代码生成+自动评估+进化筛选”是一条可行的提升路径。  

#### 1.4 **搜索式 LLM 代码优化**（Paper [5]）  
- **问题**：一次性让 LLM 直接生成最优代码往往受限于模型对复杂、组合式优化的表达能力。  
- **框架 SBLLM**：  
  1. **执行‑based Representative Sample Selection**：执行已有的优化候选，挑选表现最好的作为 **seed**。  
  2. **Adaptive Optimization Pattern Retrieval**：从先验的 **优化模式库**（如 Loop‑Unrolling、Memoization 等）检索与当前代码最匹配的模式，注入提示。  
  3. **Chain‑of‑Thought Prompting with Genetic‑Operator Inspiration**：使用类似 **交叉、变异** 的思路，引导 LLM 组合多种优化思路，形成 **迭代式改进**。  
- **实验未给出具体数据**（摘要未透露），但强调 SBLLM 在 **迭代式精炼** 上优于“一步生成”。  
- **创新点**：将 **进化搜索**、**模式检索** 与 **LLM** 融合，形成**搜索‑驱动的代码重构**流程，突破单一步骤的生成瓶颈。  

#### 1.5 **LLM 中的安全防御——解除模型后门**（Paper [6]）  
- **任务**：对 **Text‑LLMs (BERT)** 与 **Code‑LLMs (CodeBERT)** 中植入的 **Trojan** 进行 **机器消除 (Machine Unlearning, MU)**。  
- **方法 LYA**：  
  - **梯度上升**（gradient ascent）逆向“忘记”触发后门的特定样本。  
  - **弹性权重合并 (Elastic Weight Consolidation, EWC)**——基于 **Fisher 信息矩阵 (FIM)** 对重要参数施加约束，防止整体性能退化。  
- **比较**：与 **Fine‑tuning、Retraining、Vanilla Gradient Ascent** 对比，LYA 在 **去除后门影响** 与 **保持原有功能** 两方面均表现最佳。  
- **意义**：首次在 **自然语言** 与 **源代码** 两大模型上统一评估 **MU** 效果，为 LLM 安全治理提供了可复用的技术路线。  

> **小结（LLM + 代码）**  
> - **人机协同**（DR、可解释性）是提升 APR 与调试质量的关键；  
> - **进化/搜索驱动**的后处理（AutoTest、SBLLM）能够在生成后进一步提升代码质量；  
> - **安全消除**（LYA）展示了模型治理的必要性，且同样适用于代码模型。  
> 这些工作共同指向 **“生成‑评估‑迭代”** 的闭环思路：先让 LLM 提供候选，再利用静态分析、执行评估、搜索或人类知识不断细化。  

---

### 2 测试、质量与可用性  

#### 2.1 **多维测试度量对项目成功的预测**（Paper [3]）  
- **数据来源**：一年制软件工程课程的 5 个 Scrum Sprint（约 30 名学生团队）。  
- **方法**：  
  - 收集 **自动化单元测试、接受测试（Acceptance Testing）**、以及 **手动测试** 的覆盖率指标。  
  - 使用 **线性混合效应模型 (Linear Mixed‑Effects Modelling)** 分析这些指标与 **功能适配度 (functional suitability)**（即用户需求满足程度）以及 **后期修复工作量** 的关联。  
- **关键发现**：  
  - **高代码覆盖率**（单元 + 接受 + 手动）显著提升功能适配度。  
  - 前端单元测试和手动测试单独也有正向预测作用，但幅度较小。  
  - **后端测试不足** 与 **用户故事延期** 之间呈现接近显著的负向关联。  
- **实用价值**：为项目管理者提供 **“测试组合指标”** 的决策依据，提示在资源受限时应优先保障全链路的自动化覆盖。  

#### 2.2 **数据质量反模式对机器学习分析的影响**（Paper [8]）  
- **背景**：软件缺陷预测 (SDP) 等 ML 任务高度依赖数据质量，但针对 **ML‑specific data quality antipattern** 的系统研究尚少。  
- **贡献**：  
  - 建立 **8 类 14 子类** 的数据质量反模式 taxonomy（如 **Tailed Distributions、Class Overlap** 等）。  
  - 在真实的 SDP 数据集上进行四项实验：  
    1. 统计反模式出现频率（发现 9 种），> 90 % 在行/列层面重叠。  
    2. **清洗顺序** 对模型表现的影响——神经网络对顺序较鲁棒，Logistic Regression 等线性模型则高度敏感。  
    3. 移除特定反模式（如 **Tailed Distributions、Class Overlap**）后，模型 **性能指标** 显著提升。  
    4. **解释一致性**：不同清洗策略下模型解释（特征重要性）呈 **中等一致性**，说明数据质量也会影响结果可解释性。  
- **结论**：在构建软件 analytics 模型时，**先定位并有序清理关键反模式**（尤其是分布偏斜与类重叠）是提升模型性能与解释可靠性的关键步骤。  

#### 2.3 **可用性机制对用户绩效的实证评估**（Paper [10]）  
- **实验设计**：基于 **Abort Operation、Progress Feedback、Preferences** 三种可用性机制，进行 **三轮实验**（原实验 + 两次复制），共 **367** 名受试者。  
- **统计方法**：采用 **元分析 (meta‑analysis)** 对三轮结果进行聚合，以提升结论的外部有效性。  
- **发现**：  
  - **Abort Operation**（中止操作）和 **Preferences**（偏好设置）在 **效率、有效性、满意度** 三个维度上均表现出 **显著提升**（p < 0.05）。  
  - **Progress Feedback** 的提升幅度虽有正向趋势，但统计显著性略低。  
- **实际意义**：对 UI/UX 设计者提供了 **优先级排序**：在资源受限的系统开发中，先实现中止功能和用户偏好管理，可最大化用户绩效收益。  

> **小结（测试与质量）**  
> - **测试覆盖**仍是功能适配度的核心预测因子，尤其是 **全链路覆盖**（单元+接受+手动）。  
> - **数据质量反模式**对 ML‑based 软件分析的影响不可忽视，清洗顺序与关键反模式的识别是提升模型可信度的前置工作。  
> - **可用性机制**的实验化评估为 **“以用户为中心的度量”** 提供了实证依据，强调从**交互细节**切入可以显著提升整体系统效能。  

---

### 3 过程与人因  

#### 3.1 **需求分析师经验对需求获取效果的影响**（Paper [7]）  
- **研究对象**：学生与在职专业人士，采用 **开放式访谈** 方式进行需求获取，随后进行需求整合。  
- **变量划分**：  
  - **访谈经验**（Conducting Interviews）  
  - **需求经验**（Domain Knowledge of Requirements）  
  - **专业经验**（Overall Professional Background）  
  - **开发经验**（Software Development Background）  
- **主要结论**：  
  - 在 **熟悉领域**，**访谈经验**对需求获取效果有 **强正向** 影响；**专业经验**则出现 **中度负向** 效应（可能导致固定思维）。  
  - **需求经验**呈 **中度正向** 趋势，但因样本统计功效不足，结论不够确定。  
  - 在 **不熟悉领域**，上述四类经验均 **无显著影响**。  
- **启示**：经验并非“一刀切”的提升因素，**任务域的熟悉度**是决定经验价值的关键调节变量，组织在分配需求分析任务时应考虑经验与领域匹配度。  

#### 3.2 **后疫情时代的远程沟通趋势**（Paper [9]）  
- **研究动机**：COVID‑19 促使软件团队快速转向 **远程/混合工作**，但对 **开发者‑测试者** 的沟通协同影响尚未系统化。  
- **方法**：基于访谈与问卷收集 300+ 名开发者与测试者的实务经验，聚焦 **沟通机制、任务协同方式、技术支撑** 等维度。  
- **发现**：  
  - **沟通模式**从原有的面对面/即时消息转向 **视频会议 + 异步信息平台**（如 Slack、Teams）为主。  
  - **任务分配与缺陷跟踪**的透明度提升，但 **信息过载** 和 **时区差异** 成为新的瓶颈。  
  - 受访者普遍认为 **远程工作** 对 **代码质量** 与 **交付可预测性** 产生 **双向影响**：灵活性提升了效率，但缺乏即时反馈可能延长缺陷定位时间。  
  - **技术投入**（如共享编辑器、自动化测试流水线）被视为缓解协同难题的关键。  
- **实践建议**：组织应 **制度化** 远程沟通流程（例：每日同步、明确的需求文档），并在 **工具链** 中加入 **持续集成/持续交付 (CI/CD)** 与 **远程调试** 支持，以降低沟通成本。  

> **小结（过程与人因）**  
> - **经验效应**受到任务领域熟悉度的调节，单纯的“多年经验”并不必然提升需求获取质量。  
> - **远程协作**已成常态，沟通工具与流程的规范化成为保证项目质量的关键。  

---

## Ⅲ 关键方法创新与技术细节  

| 方法 | 创新点 | 关键技术/工具 |
|------|--------|----------------|
| **DRCodePilot** (Paper [1]) | 将 Issue 中的 **设计 rationales** 直接纳入 LLM Prompt；**反馈式自省**机制让模型迭代修正。 | GPT‑4‑Turbo、Jira Issue Logs、全匹配率评估 |
| **CrashTracker** (Paper [2]) |
