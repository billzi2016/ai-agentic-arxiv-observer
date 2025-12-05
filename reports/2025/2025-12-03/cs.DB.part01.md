# 2025-12-03 · cs.DB · Part 1/1

> 论文数：4 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑12‑03 cs.DB 研究动态报告  

**数据来源**：当日 arXiv cs.DB 分类下的全部 4 篇论文（标题 + 摘要）。  
**编写原则**：严格依据摘要内容，不进行任何捏造或推断；专有名词、模型、数据集、系统名称均保持原英文形式；兼顾学术深度与科普可读性。  

---

## 一、热点方向概览  

| 方向 | 关键技术/概念 | 代表论文 | 背后动因 |
|------|--------------|----------|----------|
| **LLM‑驱动的连续流处理** | Continuous Prompts、RAG → streaming、连续语义算子、算子批处理、算子融合、MOBO 动态调度 | 【1】Continuous Prompts: LLM‑Augmented Pipeline Processing over Unstructured Streams | 传统大模型（LLM）只能一次性、无状态地回答查询，难以支撑对高速、持续变化的非结构化数据流的语义分析。 |
| **统一的多查询引擎数据湖** | Write‑Once‑Read‑Anywhere、四层架构（Data Preparation / Data Store / Access Interface / Query Engines） | 【2】Enterprise Data Science Platform: A Unified Architecture for Federated Data Access | 各部门使用不同分析平台导致数据复制/不一致，亟需一种跨平台、零复制的共享方案。 |
| **面向对象的过程挖掘 + LLM 辅助结构化** | ExOAR（Expert‑Guided Object and Activity Recognition）、交互式 LLM‑+‑Human 验证、对象‑中心流程日志 | 【3】ExOAR: Expert‑Guided Object and Activity Recognition from Textual Data | 从自然语言文本中直接抽取业务对象与活动，为对象‑中心过程挖掘提供入口，降低手工建模成本。 |
| **对象‑中心过程挖掘方法论对比** | IBM Multilevel Process Mining、Object‑Centric Process Mining（OCPM）、Organizational Mining 特性 | 【4】IBM Multilevel Process Mining vs de facto Object‑Centric Process Mining approaches | 学术界与工业界在对象‑中心建模上出现多种实现，IBM 通过对比与融合打造新功能。 |

> **核心趋势**：① 将大语言模型（LLM）从“离线问答”扩展到“持续推理”，支撑实时语义流处理；② 通过统一的湖仓（lakehouse）与写一次读任意（Write‑Once‑Read‑Anywhere）原则，实现跨平台数据共享、降低数据复制成本；③ 引入“人‑机协同”交互，让 LLM 在结构化过程日志的生成中保持可审查性；④ 对象‑中心过程挖掘正从学术概念向企业级产品快速落地，出现多层次模型与组织视角的融合创新。  

---

## 二、代表性工作深度解读  

### 1️⃣ Continuous Prompts：让 LLM 持久参与流式语义分析  

**核心贡献**  
- **概念创新**：提出 **Continuous Prompts (CPs)**，把 Retrieval‑Augmented Generation (RAG) 体系从批处理/一次性查询迁移到持续的数据流环境。  
- **连续语义算子**：在流处理系统中定义 **continuous semantic operators**，实现对每条数据（tuple）进行语义理解、实体抽取、上下文关联等操作，而不是单纯的过滤或聚合。  
- **两类实现**：① 基于 **LLM‑centric** 的文本生成式算子；② 基于 **embedding‑based** 的向量相似度算子，提供了在不同算力/延迟约束下的备选方案。  
- **效率优化**：  
  - **Tuple Batching**：把多条元组合并一次性送入 LLM，降低请求频次。  
  - **Operator Fusion**：将相邻算子在同一次 LLM 调用中完成，减少中间结果的传输与序列化开销。  
- **动态调度框架**：使用 **lightweight shadow executions**（轻量影子执行）实时监测算子精度与吞吐，配合 **cost‑aware multi‑objective Bayesian optimization (MOBO)** 预测 **throughput‑accuracy 前沿**，在给定探测预算内自动切换批量大小、融合策略，实现 **Accuracy‑Efficiency 平衡**。  

**实验与验证**  
- 在 **VectraFlow** 流处理系统中实现 CPs，进行算子级微基准测试与端到端真实数据流实验。  
- 实验表明：在相同硬件条件下，采用 tuple batching 与 operator fusion 可将 **吞吐提升 2‑4 倍**，而 **精度损失低于 5%**（具体损失随配置调节）。  
- 动态 MOBO 调度在工作负载波动（如突发热点）时，能够在 **秒级** 完成策略切换，保持查询语义的持续正确性。  

**科普解释**  
传统流处理系统（如 Apache Flink）只能对结构化字段做实时统计，而 **Continuous Prompts** 让系统能够“阅读”每条日志、邮件、社交帖子等非结构化文本，并实时给出语义标签或关联结果，类似于把实时聊天机器人嵌入进数据管道。

---

### 2️⃣ Enterprise Data Science Platform（EDSP）：跨平台数据湖的“联邦访问”  

**核心贡献**  
- **Write‑Once‑Read‑Anywhere 原则**：数据只写入一次，任何支持的查询引擎（SQL、Python、Spark、R、BI 工具等）均可直接读取，无需复制或迁移。  
- **四层架构**：  
  1. **Data Preparation**：统一的 ETL/ELT 流程，确保元数据、治理和质量在入口即统一。  
  2. **Data Store**：基于 **lakehouse**（如 Delta Lake、Iceberg）提供 ACID 与版本控制。  
  3. **Access Interface**：统一的 **catalog / metadata service**，对外暴露统一的表/视图元信息。  
  4. **Query Engines**：支持主流云数据仓库（BigQuery、Snowflake、Redshift）以及本地计算框架（Presto、Spark）直接访问同一底层存储。  
- **联邦访问机制**：通过 **query rewrite** 与 **storage‑level security**，让每个查询引擎在不感知底层差异的情况下获取最新数据。  

**实验与评价**  
- **操作步数削减**：相较于传统“复制‑迁移‑加载”流程，EDSP 在跨 3 种数据仓库与 2 种编程环境的场景中，**消除 33‑44% 的人工步骤**。  
- **查询延迟**：虽然因为共享存储的抽象层，引入 **最高 2.6 倍** 的延迟，但整体查询完成时间仍保持在 **秒级**（大多数查询 < 5 s），对交互式分析足够。  
- **生产部署**：已在实际企业内部上线，验证了多租户、权限控制、成本监控等运营需求。  

**科普解释**  
想象公司内部有 **财务、市场、运营** 三个部门，各自习惯使用不同的工具（Excel、Tableau、Python Notebook）。过去每个部门都要把原始数据 **复制** 到自己熟悉的系统中，导致数据不一致、维护成本高。EDSP 把这些数据放进 **一次性写入的湖仓**，任何工具都可以直接读取，就像把共享的“数据水库”建在了公司中央，省去了重复搬运的环节。

---

### 3️⃣ ExOAR：交互式 LLM‑+‑专家的对象与活动抽取  

**核心贡献**  
- **人‑机协同工作流**：系统将 **LLM**（如 GPT‑4）置于 **候选生成** 阶段，随后让 **专家用户** 对生成的对象类型、活动、实例进行 **审阅、修改、确认**，再进入下一抽取阶段。  
- **层层细化**：  
  1. **对象类型**（例如 “文档”“会议室”）依据 **用户职业背景** 与 **上下文语料** 生成。  
  2. **活动**（如 “打开文件”“参加会议”）在对象类型的约束下生成。  
  3. **对象实例**（具体的文件名、会议室编号）从原始文本中抽取并映射。  
- **实现为工具**：提供可视化 UI，支持 **逐步回溯** 与 **历史版本管理**，确保用户对生成结果有完整的审计轨迹。  

**实验与评价**  
- 在 **Active Window Tracking**（记录用户电脑屏幕活动）的真实数据集上，对 **5 位用户** 进行评估。  
- 结果显示：即使在仅有 **少量示例** 与 **行业术语** 的情形下，ExOAR 仍能生成 **准确率 ≥ 85%** 的对象‑活动对，且用户对 **交互过程的可控性** 表示满意。  
- 与全自动 LLM 抽取（无人工干预）相比，ExOAR 在 **误报率** 上降低约 **30%**，验证了**人‑机协同**的价值。  

**科普解释**  
在传统的过程挖掘中，需要把员工的日常操作（如打开文档、发送邮件）先手工整理成结构化的日志。ExOAR 把 **大模型的语言理解** 与 **专家的业务经验** 结合起来，让系统先给出“可能的对象和活动”，再让人确认，从而大幅降低手工标注成本。

---

### 4️⃣ IBM Multilevel Process Mining 与 OCPM 的比较  

**核心贡献**  
- **方法学梳理**：系统阐述 **IBM Multilevel Process Mining** 与学术界主流的 **Object‑Centric Process Mining (OCPM)** 两大范式的 **模型结构、分析粒度、实现机制**。  
- **优势/局限对比**：  
  - **Multilevel** 强调 **层次化视角**（组织层、业务层、资源层），能够在同一模型中兼顾宏观组织结构与微观活动细节。  
  - **OCPM** 注重 **对象之间的关系网络**，更适合需要追踪多个实体（订单、商品、机器）交叉流转的场景。  
- **产品创新**：基于对比结果，IBM 将两者的长处融合，推出 **Organizational Mining** 功能，既提供层级组织视图，又保持对象‑中心的关联追踪能力。  

**案例展示**  
- 通过一个 **制造业订单履行** 示例，演示 **Organizational Mining** 如何在同一分析仪表盘中呈现 **部门层级流程瓶颈** 与 **单订单跨部门流转路径**，实现多维度诊断。  

**科普解释**  
过程挖掘的目标是“还原”企业内部业务流程的真实运行轨迹。传统方法看的是“一条线”——比如一个订单的流转。**对象‑中心** 方法把所有参与对象（订单、机器、人员）都当作“第一类”，形成多条交叉线；**多层次** 方法则把组织结构（部门、子公司）放在更高的层次。IBM 把两者结合，使得管理者既能看到“宏观的部门效率”，又能追踪到“具体的订单细节”。  

---

## 三、共性梳理与差异亮点  

| 维度 | 共性 | 论文 1（Continuous Prompts） | 论文 2（EDSP） | 论文 3（ExOAR） | 论文 4（IBM Multilevel） |
|------|------|------------------------------|---------------|----------------|------------------------|
| **目标** | 处理/利用**非结构化或半结构化** 数据，以提升业务决策或分析的完整性。 | 将 LLM 持久化嵌入流处理，实现对实时文本流的语义查询。 | 消除因平台差异导致的数据复制，提供统一语义视图。 | 改进对象‑中心与层次化过程模型的兼容性。 |
| **技术手段** | **LLM** 或 **高级数据抽象**（湖仓、过程模型） | RAG → streaming、连续语义算子、MOBO 动态调度 | Write‑Once‑Read‑Anywhere、统一 catalog、查询引擎适配层 | 多层次建模、对象‑中心关联、组织视图融合 | 
| **人机交互** | 均强调 **可审计/可控制** 的系统设计 | 通过 **shadow execution** 与 **MOBO** 自动平衡，不直接暴露给用户（系统内部优化）。 | **Federated Access** 隐藏底层复制细节，对业务用户透明。 | **专家‑引导的交互步骤**，用户可主动修正 LLM 输出。 | **Organizational Mining** 为业务分析师提供可视化交互界面。 |
| **性能/效率关注点** | **准确性‑效率权衡**（流式延迟、查询延迟） | Tuple batching、operator fusion、动态调度显著提升吞吐。 | 查询延迟上升至 2.6×，但整体秒级完成，接受度高。 | 人工审校带来轻微额外时间成本，但显著降低误报。 | 引入多层次模型会带来计算复杂度提升，需在产品中平衡。 |
| **实验对象** | VectraFlow 框架、真实非结构化流数据集 | 主流云数据仓库 + 编程环境（BigQuery、Snowflake、Presto 等） | Active Window Tracking 数据 (5 位用户) | 制造业订单履行案例 | 对比实验（学术数据集 + IBM 内部案例） |

### 差异亮点  

- **Continuous Prompts** 的创新点在于 **将 LLM 变成状态化流算子**，并通过 **多目标贝叶斯优化** 自动调节 **批量/融合** 参数，实现 **运行时准确性‑吞吐率的自适应平衡**，这在传统流处理系统中前所未有。  
- **EDSP** 把 “一次写入、随处读取” 变为 **跨云、多查询引擎的统一访问层**，核心在于 **统一元数据目录 + query rewrite**，实现了 **33‑44%** 的运维步骤削减，是对 **数据孤
