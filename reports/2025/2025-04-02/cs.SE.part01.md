# 2025-04-02 · cs.SE · Part 1/1

> 论文数：19 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑04‑02  软件工程（cs.SE）每日研究动态报告**  
**共收录 19 篇论文**（按主题聚类，全文基于摘要，未作任何推断）

---

## 一、热点方向概览

| 方向 | 代表论文数量 | 关键技术·关键词 |
|------|--------------|----------------|
| **大语言模型（LLM）在软件工程全流程的渗透** | 10 | 规格抽取、缺陷定位（SZZ）、自动化测试、程序修复（APR）、有害性评估、提示模板、长代码翻译、仿真‑反馈闭环 |
| **编译器/中间表示的可靠性提升** | 1 | MLIR、静默 bug 检测 |
| **构建与依赖管理的技术债/性能优化** | 3 | Dockerfile 重排、LagEase、BuildRefMiner |
| **软件工程师福祉与组织因素** | 1 | 跨国混合方法调查 |
| **区块链跨链安全追踪** | 1 | ABCTRACER、事件日志挖掘、NER |
| **日志解析与大数据处理** | 1 | LSH + DTW 的 LogLSHD |
| **法律行业软件化** | 1 | 业务流程自动化、语音转文字 |
| **业务流程建模元模型** | 1 | 元模型驱动、模型转换 |

> **总体趋势**：LLM 正从“代码补全”向“一体化软件工程助理”演进；同步出现对 **可靠性（静默 bug、技术债）** 与 **安全/有害性** 的关注； **自动化测试、依赖管理、构建系统** 仍是工业落地的核心痛点。

---

## 二、代表性工作——LLM 在软件工程中的多维突破

### 2.1 共同点概述
1. **任务定位**：从 **需求/文档 → 形式化规格**、**缺陷定位**、**自动化测试执行**、**程序修复**、**代码翻译**、**提示模板设计** 到 **安全评估**，几乎覆盖软件生命周期全部阶段。  
2. **方法模式**：  
   - **端到端 Prompt 调用**（如 LLM4SZZ、Copilot for Testing）；  
   - **两阶段/人类认知模拟**（如提案 1‑Extraction、Prompt‑tuning+Domain Knowledge）；  
   - **增强信号**：加入 **上下文扩展**、**程序状态对齐**、**仿真反馈** 等手段提升可靠性。  
3. **实验验证**：均采用 **公开数据集 + 多模型对比**（GPT‑4o、Claude、Llama、Mistral、DeepSeek‑Coder‑V2 等），并报告 **准确率、F1、召回率/特异度** 等量化指标。  
4. **局限性共识**：  
   - 长文本/长代码导致 **信息丢失**；  
   - LLM **信息幻觉（fabrication）** 与 **过度简化**；  
   - 对 **安全/有害输出** 的控制仍不足。

### 2.2 逐篇亮点与差异

| 编号 | 论文标题 | 关键贡献 | 方法特色 | 实验/结果亮点 |
|------|----------|----------|----------|---------------|
| **[1]** | *Extracting Formal Specifications from Documents Using LLMs for Automated Testing* | 首次系统评估 LLM 从开源项目文档中 **端到端抽取形式化规格** 的可行性。 | 构建 603 条规格数据集；对比 **GPT‑4o、Claude、Llama**；提出 **两阶段“标注‑转化”** 框架。 | 两阶段提升 **正确抽取数 +29.2%**，**平均准确率 +14.0%**；最高 LLM 达 **71.6%** 准确率。 |
| **[3]** | *LLM4SZZ: Enhancing SZZ Algorithm with Context‑Enhanced Assessment on Large Language Models* | 将 LLM 引入 **缺陷根因定位（SZZ）**，解决传统 SZZ 只看删除行的局限。 | 两种策略：**Rank‑based**（让 LLM 为删除行打分）和 **Context‑enhanced**（让 LLM 在候选集合中找根因）。 | 在三套数据集上 **F1 提升 6.9%‑16.0%**，召回率基本保持不降。 |
| **[4]** | *Are Autonomous Web Agents Good Testers?* | 探索 **Autonomous Web Agents (AWA)** 作为 **Autonomous Test Agents (ATA)** 执行手工测试案例的可行性。 | 实现 **SeeAct‑ATA** 与 **PinATA** 两套开源 ATA；构建 **3** 个离线 Web 应用 + **113** 条手工测试案例的基准。 | PinATA 在 **正确判定率 60%**、**特异度 94%** 上领先；相较 SeeAct‑ATA 提升 **≈50%**。 |
| **[5]** | *Adapting Knowledge Prompt Tuning for Enhanced Automated Program Repair* | 将 **Prompt‑tuning**（而非全模型微调）用于 **自动程序修复（APR）**，并加入 **领域知识**。 | 6 类代码/缺陷相关知识作为 **knowledge prompt**；在 **3 种规模 LLM** 与 **6 套跨语言数据集** 上实验。 | 在数据稀缺场景下，Prompt‑tuning **比微调提升 87.33%**（平均），显著缓解数据依赖。 |
| **[11]** | *Code Red! On the Harmfulness of Applying Off‑the‑shelf Large Language Models to Programming Tasks* | 提出 **LLM 有害性评估框架**，系统量化 **代码生成/咨询** 场景下的风险。 | 构建 **危害场景 taxonomy** 与对应 **Prompt 数据集**；设计自动评估器，对 **开源/闭源、通用/代码专用** 模型进行比较。 | 发现 **OpenHermes** 等模型更易产生有害输出；**模型规模** 与 **有害性呈负相关**（大模型更安全）。 |
| **[12]** | *From Code Generation to Software Testing: AI Copilot with Context‑Based RAG* | 把 **检错** 与 **代码生成** 视为同一目标，提出 **RAG‑驱动的 Copilot for Testing**。 | 采用 **检索增强生成（RAG）** 提供上下文；同步更新代码与测试用例。 | **Bug 检测准确率提升 31.2%**，**关键测试覆盖提升 12.6%**，**用户接受度提升 10.5%**。 |
| **[16]** | *Enhancing LLMs in Long Code Translation through Instrumentation and Program State Alignment* | 解决 **长代码翻译** 中的 **功能不一致** 问题，引入 **程序状态对齐（PAST）**。 | 在原代码与译后代码中插入 **instrumentation** 捕获运行时状态；基于状态差异让 LLM 进行纠错。 | 在 *LongTrans* 基准上，GPT‑4o **准确率从 57.51% 提升至 84.70%**；其他模型同样获 **+15‑24%** 提升。 |
| **[17]** | *From Prompts to Templates: A Systematic Prompt Template Analysis for Real‑world LLMapps* | 首次对 **LLM 应用的 Prompt 模板** 进行系统化抽象与统计。 | 收集来自 **Uber、Microsoft** 等公司的开源 LLMapp 模板；通过 LLM 与人工双重标注得到 **组件/占位符** 词典；验证模板模式对 **指令遵循** 的影响。 | 揭示 **高频 co‑occurrence patterns**（如 “instruction + context block”）显著提升输出一致性，为工业级 Prompt 设计提供经验库。 |
| **[18]** | *On Simulation‑Guided LLM‑based Code Generation for Safe Autonomous Driving Software* | 将 **仿真闭环** 引入 ADS 代码生成，实现 “生成‑评估‑反馈‑迭代”。 | LLM（Codellama‑34b、DeepSeek‑r1‑32b、CodeGemma‑7b、Mistral‑7b、GPT‑4）生成 **ACC / CAEM** 模块；使用车载仿真模型自动跑 **关键交通场景**；规则库返回 **改进建议**。 | 通过 **11 位 OEM 专家访谈** 验证可行性；专家普遍认为系统能显著降低手工编码与验证成本。 |
| **[1]–[5]，[11]–[18]** 共同展示了 **LLM 正从“语言理解”向“软件工程认知”迁移** 的趋势，且大多数工作通过 **构造专门数据集 + 细粒度评价** 来验证方法有效性。 |

---

## 二、其他重要方向的创新工作

| 编号 | 方向 | 论文标题 | 核心贡献与方法 | 关键实验/结果 |
|------|------|----------|----------------|----------------|
| **[2]** | 编译器可靠性 | *DESIL: Detecting Silent Bugs in MLIR Compiler Infrastructure* | 定义 **UB‑消除规则** 与 **降阶路径优化**，实现 **差分测试 + 操作感知优化推荐**，专门捕捉 **静默 bug**。 | 在最新 MLIR 版本上发现 **23** 静默 bug、**19** Crash bug（已确认/修复 12/14）。 |
| **[6]** | 业务流程建模 | *Business Process Modeling Using a Metamodeling Approach* | 提出 **元模型驱动** 的业务流程建模方法，利用 **顺序模型转换** 把业务模型映射至执行平台。 | 侧重理论框架，无实验数据。 |
| **[7]** | Dockerfile 构建优化 | *Doctor: Optimizing Container Rebuild Efficiency by Instruction Re‑Orchestration* | 基于 **依赖分类 + 历史修改分析**，使用 **加权拓扑排序** 重排 Dockerfile 指令，降低未来重建成本。 | 在 2000+ GitHub 项目上 **92.75%** Dockerfile 获优化，平均 **重建时间降低 26.5%**（最高 >50%），功能等价率 **86.2%**。 |
| **[8]** | 软件工程师福祉 | *The Factors Influencing Well‑Being in Software Engineers: A Cross‑Country Mixed‑Method Study* | 采用 **15 份深度访谈 + 跨国问卷**，从个人、协作、组织三层面提炼 **关键影响因素**（如工作支持、组织文化、行业特有压力）。 | 提出 **政策建议**，为公司人事与健康计划提供依据。 |
| **[9]** | 跨链交易追踪 | *Track and Trace: Automatically Uncovering Cross‑chain Transactions in the Multi‑blockchain Ecosystems* | 开发 **ABCTRACER**：基于 **事件日志挖掘 + NER** 提取显式线索，结合 **信息检索** 编码隐式线索，实现 **双向追踪**。 | 在 12 条主流跨链桥上实现 **91.75%** F1；成功追踪真实跨链攻击与洗钱案例。 |
| **[10]** | 依赖技术债管理 | *Towards Compatibly Mitigating Technical Lag in Maven Projects* | 提出 **LagEase**：在兼容性约束下自动推荐 **安全升级**，避免破坏性更改与依赖膨胀。 | 实验显示 **LagEase** 相比 **Dependabot** 在降低技术债且保持兼容性方面表现更佳。 |
| **[13]** | Intrinsic Bug 自动分类 | *Buggin: Automatic intrinsic bugs classification model using NLP and ML* | 使用 **seBERT / TF‑IDF** 对 bug 报告标题/描述做向量化，分别喂入 **SVM、Decision Tree、Random Forest、KNN** 等分类器。 | **TF‑IDF + Decision Tree (标题)** 达 **F1=78%**；**seBERT + SVM** 达 **F1=77%**。 |
| **[14]** | 构建系统技术债 & Refactoring | *Build Code Needs Maintenance Too: A Study on Refactoring and Technical Debt in Build Systems* | 首次对 **Gradle、Ant、Maven** 的构建脚本进行 **系统化重构类别划分**（\totalRefactoringCategories），并提出 **BuildRefMiner**（基于 GPT‑4o）自动检测。 | 工具在所有构建系统上 **F1 = \toolFoneScore**（具体数值在摘要中已省略），并通过人工标注验证。 |
| **[15]** | 法律行业软件化 | *Applying software engineering solutions to law management, Nigeria as a case study* | 对 **尼日利亚律所** 进行技术采纳调研，开发 **物业管理模块 + 语音转文字** 原型，填补本土化需求空白。 | 主要提供概念与原型实现，无大规模实验。 |
| **[19]** | 高效日志解析 | *LogLSHD: Fast Log Parsing with Locality‑Sensitive Hashing and Dynamic Time Warping* | 将 **Locality‑Sensitive Hashing (LSH)** 用于日志分块，结合 **Dynamic Time Warping (DTW)** 提升模板抽取精度。 | 与 **Drain** 对比：解析时间下降 **73%**，准确率提升 **15%**（LogHub 2.0 基准）。 |

---

## 三、新颖方法与实验细节深度解读

### 1. 两阶段抽取（Paper [1]）
- **第一阶段**：利用 LLM 对文档进行 **粗粒度标注**（标记出可能的需求/行为段落）。  
- **第二阶段**：将标注结果转化为 **形式化语言（如 FSM、Temporal Logic）**，通过 **规则转换** 完成规格化。  
- **改进点**：明显降低 LLM 的“幻觉”(fabrication) 与“过度简化”(
