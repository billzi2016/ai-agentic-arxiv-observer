# 2023-04-20 · cs.SE · Part 1/1

> 论文数：8 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2023‑04‑20 cs.SE 研究动态报告  
（共 8 篇论文，重点围绕 **自动化测试/缺陷检测**、**AI 赋能的软件工程**、**需求工程可复现性**、**开发者行为研究**、**推荐系统公平性** 以及 **大语言模型编程** 等方向展开）

---

### 一、总体热点概览  

| 方向 | 代表论文 | 核心议题 |
|------|----------|----------|
| **模糊测试 & 环境驱动漏洞发现** | 【1】Finding Bug‑Inducing Program Environments、【2】SBFT Tool Competition 2023 – Fuzzing Track | 如何让 fuzzing 超越“输入”层面，覆盖程序对外部资源（文件、数据库、密钥等）的依赖；社区对 fuzzing 工具的客观评测 |
| **AI + 静态分析的缺陷修复** | 【6】Leveraging Static Analysis for Bug Repair | 将机器学习的生成能力与可信的静态分析结合，实现资源泄漏类 bug 的自动修复 |
| **需求工程的可复现性 & 利益相关者管理** | 【3】Replication in Requirements Engineering: the NLP for RE Case、【4】Salience‑based stakeholder selection … | 通过结构化文献 “ID‑Card” 促进 NLP‑RE 研究复现；利用利益相关者“显著性”进行聚类，降低 NRP（Next Release Problem）中的决策规模 |
| **开发者行为与学习资源使用** | 【5】Novice programmers strategies for online resource use … | 实验观察新手程序员在网页搜索/阅读过程中的策略及对代码质量的影响 |
| **软件工程推荐系统的公平性** | 【7】Dealing with Popularity Bias in Recommender Systems for Third‑party Libraries | 检视 TPL（Third‑Party Library）推荐系统的流行度偏见，提出缓解机制 |
| **大语言模型驱动的全自动编程** | 【8】Fully Autonomous Programming with Large Language Models | 在 LLM（OpenAI Codex）上实现 “Synthesize‑Execute‑Debug” 循环，显著提升单元测试通过率 |

> **趋势提示**：2023 年 1‑季，软件工程社区正从“更快地找 bug”转向“更智能、更可信的全链路修复”。同一时间，**可复现性**、**公平性** 与 **人机交互**（开发者行为）也在受关注，形成多元化的研究生态。

---

## 二、模糊测试与环境驱动漏洞发现  

### 1. 共同点  
- **目标**：提升现有 fuzzing 工具对 **隐藏 Bug**（仅在特定运行环境下触发）的发现率。  
- **方法论**：都基于 **覆盖率（coverage）** 作为核心驱动信号，采用**自动化实验平台**对大量开源项目进行系统评测。  
- **实验对象**：均选取了 **开源软件基准**（如 OpenSSL、多个数据库、媒体处理库等），并公开了实验数据与工具，以支持 **开放科学**。

### 2. 论文细节  

#### 【1】Finding Bug‑Inducing Program Environments  
- **创新点**：首次把 **系统调用截获** 与 **环境资源突变** 结合，形成 **coverage‑guided、mutation‑based 环境合成**。  
  - 第一次运行时捕获所有 *real* 资源（文件、数据库、密钥、配置等）形成 **初始环境**。  
  - 随后在复制的资源上进行微小变异（如改动文件内容、删改配置项），再执行同一输入，看是否提升代码覆盖率。  
- **实现**：原型工具 **AFLChaos**（基于 AFL），实现了 **系统调用拦截 + 资源复制/突变** 的完整流水线。  
- **实验结果**：在 7 个开源项目中，AFLChaos 成功触发 **5 项** 资源处理代码的 bug，分别涉及 **数据库、媒体文件、加密密钥、配置文件** 等。  
- **贡献**：提供了 **环境种子语料库**（bug‑inducing databases、multimedia files、cryptographic keys、config files），并全部开源，供后续研究直接使用。

#### 【2】SBFT Tool Competition 2023 – Fuzzing Track  
- **赛事结构**：三阶段评测  
  1. **私有本地集成**：参赛者将自研 fuzzers 接入 **FuzzBench**，在公开基准上自行调参。  
  2. **公开运行 + 修复**：主办方统一在公开基准上跑所有提交，参赛者对出现的缺陷进行修复。  
  3. **隐藏基准 + 基线对比**：加入三款业界常用基线 fuzzers（如 AFL, libFuzzer, honggfuzz），在隐藏与公开基准上同跑，得出最终排名。  
- **评测指标**：**代码覆盖率**（branches/edges）和 **bug 挖掘数量**（CVE、实验室报告）。  
- **结果概览**：八支参赛 fuzzers 中，**两支**在覆盖率上超过基线，**三支**发现了新 bug。报告详细列出了每支工具的 **参数配置**、**CPU/内存占用**，为后续 **fuzzing 生态的基准化** 提供了重要参考。  

### 3. 新颖趋势  
- **环境感知 fuzzing** 正从概念走向可复用的工具链（AFLChaos）。  
- **社区化评测平台**（FuzzBench + SBFT 竞赛）正在形成统一的 **benchmark‑→‑ranking** 流程，推动 fuzzing 技术的 **可比性** 与 **透明度**。

---

## 三、静态分析 + 机器学习的缺陷修复  

### 【6】Leveraging Static Analysis for Bug Repair  
- **核心思想**：把 **机器学习的生成能力**（seq2seq 模型）与 **静态分析的可信判定**（Facebook Infer）组合，实现 **资源泄漏 bug** 的**双层修复**。  
- **工作流**  
  1. **IR（中间表示）层面** 检测资源泄漏（如未关闭的文件描述符）。  
  2. **Seq2seq 模型**（基于 Transformer）在 **源码空间** 生成可能的修复补丁。  
  3. **多种解码策略**（beam search、top‑k sampling）产生若干候选补丁。  
  4. **Infer 过滤**：所有候选通过 Infer 再次检查，只有 **无警告** 的补丁才被接受。  
- **实验数据**：使用 **CodeNet** 中带有潜在资源泄漏的函数作为测试集。  
- **结果**：在 **97 %** 的补丁**精度**（即通过 Infer 检查且语义正确）下，**66 %** 的召回率（能够修复的漏检比例），显著高于仅使用模型或仅使用 Infer 的单一方案。  
- **贡献**：证明了 **“生成 + 过滤”** 的协同模式在缺陷修复中是可行且高效的，为构建 **可信的自动修复系统** 提供了范式。

---

## 四、需求工程、可复现性与利益相关者管理  

### 1. 共性  
- 两篇论文都聚焦 **需求工程（RE）** 中的**方法学改进**，但着眼点不同：一篇关注 **研究复现**（论文层面），另一篇关注 **实际项目中的利益相关者决策**（实践层面）。  
- 都提供 **结构化的工件**（ID‑Card、聚类模型），旨在 **降低复杂度**、**提升决策或复现的可操作性**。

### 2. 论文细节  

#### 【3】Replication in Requirements Engineering: the NLP for RE Case  
- **背景**：NLP 已被广泛用于 RE（如需求分类、歧义检测），但 **复制实验难度大**，原因包括：  
  - 数据标注细粒度、工具链重建成本高。  
  - 论文报告结构各异，缺乏统一信息入口。  
- **提出**：**ID‑Card**——一种 **结构化摘要**，专门列出 **实验数据来源、标注细节、工具版本、超参数** 等复现关键要素。  
- **构建过程**：采用 **设计科学（Design Science）** 方法，迭代式收集、组织信息，并通过 **焦点小组**（focus groups）验证其对 **数据标注** 与 **工具重建** 两大痛点的缓解效果。  
- **价值**：除了帮助研究者复现 NLP‑RE 工作外，ID‑Card 还能用于 **教学**（让学生快速了解实验细节）和 **元分析**（系统化比较不同工作）。

#### 【4】Salience‑based stakeholder selection to maintain stakeholder coverage in solving the next release problem  
- **问题**：在 **Next Release Problem (NRP)** 中，需要在有限资源下选择需求；但 **利益相关者数量庞大**，为每位分配权重导致决策模型膨胀。  
- **方法**：基于 **Salience Theory**（**Power、Legitimacy、Urgency** 三属性）计算每位 stakeholder 的 **显著性分数**，随后使用 **聚类算法**（k‑means、k‑medoids、层次聚类）将相似的 stakeholder 合并为若干 **重要组**。  
- **实验**：在真实工业项目数据上，聚类后 **删除 66.32%‑87.75%** 的 stakeholder，仍能保持 **需求选择覆盖率**（Coverage）不下降。  
- **结论**：聚类后的 **组数（3–4）** 与理论上所建议的 “Salient stakeholder groups” 相吻合，证明了 **以显著性为导向的分组** 能显著降低 NRP 的规模而不牺牲决策质量。

### 3. 趋势解读  
- **需求工程正在向“结构化、可复现”** 迁移，ID‑Card 为社区提供了 **元信息标准**。  
- **利益相关者管理** 通过 **属性驱动的聚类** 打通了 **理论（Salience）↔︎ 实践（聚类）** 的空白，为大规模项目的需求优先级划分提供了 **可扩展的数学工具**。

---

## 五、开发者行为与在线资源使用  

### 【5】Novice programmers strategies for online resource use and their impact on source code  
- **研究设计**：视频记录 **10 位本科生** 在完成 **不同难度** 编程任务时的 **浏览网页、搜索、复制粘贴** 行为，随后进行 **半结构化访谈**，再对产出代码进行 **质量评估（需求满足度、错误率）**。  
- **主要发现**  
  - **策略多样**：包括 **目标导向搜索**（先明确需求再搜索）、**碎片化浏览**（随手打开多个页面）和 **代码片段直接复制**。  
  - **时间成本**：使用网页资源的组平均 **编码时间增加约 30%**。  
  - **正确率提升**：使用网页资源的组 **出现正确实现的概率提升 15%**，但同样出现 **语法错误或不可执行代码** 的比例也上升。  
- **教育意义**：该研究提示教学者应在 **信息检索技能** 与 **代码整合能力** 之间寻找平衡，鼓励学生在 **评估与改写** 代码片段时保持批判性思维。  

---

## 六、软件工程推荐系统的公平性——流行度偏见  

### 【7】Dealing with Popularity Bias in Recommender Systems for Third‑party Libraries: How far Are We?  
- **背景**：第三方库（TPL）的推荐系统帮助开发者快速找到合适的依赖，但 **流行度偏见**（favoring已有大量用户的库）可能导致 **新颖/小众库** 被忽视。  
- **研究流程**  
  1. **文献审查**：系统梳理了 RSSE（Recommender Systems for Software Engineering）领域的 近 10 年论文，发现仅 **1 篇** 正式提及流行度偏见。  
  2. **基准测评**：选取 **4 种现有 TPL RSSE**（基于协同过滤、内容相似度、混合模型等），在公开数据集上分别计算 **Popularity Ratio**（推荐列表中热门库占比）与 **推荐准确率**。  
  3. **缓解机制**：提出 **“Popularity Re‑weighting”**：对每个候选库的预测分数乘以其逆流行度因子（如使用 **log‑inverse popularity**），随后对列表进行重排序。  
- **实验结果**：  
  - 现有 RSSE **推荐列表中热门库比例 > 70%**，而实际使用需求的多样性远低于此。  
  - 加入 **Re‑weighting** 后，**热门库比例下降至约 45%**，**Top‑k 准确率**（k=5）下降小于 **3%**，表明 **公平性提升** 与 **性能损失** 之间取得了较好平衡。  
- **结论**：流行度偏见在 TPL 推荐系统中仍是 **被忽视的系统性问题**，需要更多研究关注 **多样性/新颖性** 与 **准确性** 的权衡。

### 趋势提示  
- **公平性与多样性指标** 正在从 **信息检索** 领域被迁移到 **软件工程推荐**，未来可能出现 **专门针对代码/库推荐的去偏见框架**。

---

## 七、全自动编程——大语言模型的 SED 循环  

### 【8】Fully Autonomous Programming with Large Language Models  
- **核心挑战**：LLM 生成的代码在 **文本相似度** 上看似正确，但在 **单元测试**（unit tests）上常出现 “near‑miss”——细节错误导致 0% 通过率。  
- **提出的框架**：**Synthesize‑Execute‑Debug (SED)**  
  1. **Synthesize**：使用 **OpenAI Codex** 依据 **Problem Description**（来自 *Program Synthesis Benchmark 2*）生成初稿。  
  2. **Execute**：运行产生的代码，对所有 **unit tests** 进行评估。  
  3. **Debug**：根据失败的测试，选择 **三种调试策略**：  
     - **Replace‑focused**：直接抛弃当前代码，重新生成（“全新”）。  
     - **Repair‑focused**：在原代码上使用 **prompt‑based 修复**（给模型提供“修复提示”）。  
     - **Hybrid**：先尝试小幅修复，若多次失败则重新生成。  
  4. **Prompt 生成**：比较 **模板式（template‑based）
