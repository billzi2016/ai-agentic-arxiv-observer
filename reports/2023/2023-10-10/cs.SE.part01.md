# 2023-10-10 · cs.SE · Part 1/1

> 论文数：19 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2023‑10‑10 cs.SE 研究动态报告  

**数据来源**：当日 arXiv cs.SE 类别下 19 篇论文的标题与摘要。  
**撰写原则**：全部基于原文摘要；不加入未出现的信息；专有名词、模型、数据集、方法名称保持英文原貌；力求信息密度高、结构清晰、兼顾非专业读者的可读性。

---

### Ⅰ. 当日热点研究方向概览  

| 方向 | 涉及论文（编号） | 主要关注点 |
|------|-------------------|------------|
| **1️⃣ 人本化机器学习（Human‑centric ML）与全生命周期测试** | 1、15、17 | 运行时监控公平性/隐私/可解释性等多重人本需求；需求工程在 ML 项目中的实践现状；系统层面的测试‑评估最佳实践。 |
| **2️⃣ 大语言模型（LLM）在软件工程中的多元应用** | 2、6、7、11、13、14、19 | 代码生成、跨语言支持、代码检索、去编译后代码可编译、因果解释、相似崩溃报告检索、bug‑triaging 等。 |
| **3️⃣ 自动化缺陷检测与测试新范式** | 3、4、8、10、16、18 | 使用异常症状、交互式单元测试、逆向（Retromorphic）测试、测试用例画像、静态配置‑逻辑识别、深度学习库模糊测试等。 |
| **4️⃣ 软件工程教育与组织实践** | 4、12、15 | 在线单元测试自动批改、敏捷规模化方法效能比较、ML 项目需求工程的国际调研。 |
| **5️⃣ 规则挖掘与模型纠正** | 9 | 通过频繁项集与剪枝生成“纠正规则”，帮助定位并修正分类模型的错误子群体。 |

> **核心共性**：几乎所有工作都围绕**“提升软件系统的可理解、可维护、可验证”**这一目标展开；在**人本需求**、**自动化检测**和**LLM 赋能**三个维度形成交叉迭代的研究格局。

---

### Ⅱ. 代表性工作深度解读  

#### 1️⃣ 人本化机器学习与全生命周期测试  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 适用场景 | 实验/评估 |
|------|----------|----------|----------|----------|-----------|
| **1** | *Runtime Monitoring of Human-centric Requirements in Machine Learning Components: A Model-driven Engineering Approach* | 首次提出基于 **Model‑Driven Engineering (MDE)** 的**运行时监控框架**，能够同步监控 **公平性、隐私、可解释性、福祉、透明度、人类价值**等多个人本需求。 | 通过 **模型抽象 + 自动代码生成** 将监控逻辑与业务模型耦合，降低部署门槛；支持需求动态演化。 | 任何将 ML 组件嵌入业务系统并需长期维持人本合规的场景（金融、医疗、公共服务等）。 | 论文为 **博士研讨会** 形式，展示概念模型、原型实现与已完成的实验进展（具体数据尚未公开）。 |
| **15** | *Status Quo and Problems of Requirements Engineering for Machine Learning: Results from an International Survey* | 通过 **188 份完整问卷（25 国）** 的大规模调研，描绘了 **ML 项目需求工程的现状** 与主要痛点。 | 采用 **Bootstrap 置信区间** 与 **开放‑轴向编码** 双重分析，确保定量与定性结论的可靠性。 | 为企业、学术界提供 **需求工程最佳实践** 与 **改进方向**（如加强业务理解、提升客户参与度）。 | 统计显著差异：①需求活动多由项目负责人/数据科学家主导；②文档常用 **交互式 Notebook**；③非功能需求聚焦 **数据质量、模型可靠性、可解释性**；④挑战集中在 **客户期望管理、需求‑数据对齐**。 |
| **17** | *Test & Evaluation Best Practices for Machine Learning‑Enabled Systems* | 梳理 **ML 系统全生命周期（组件、集成/部署、后部署）** 的 **测试与评估（T&E）** 关键活动，指出目前大多数研究仅覆盖 **组件层**。 | 明确 **三阶段测试目标** 与 **维护资产**（模型、数据、监控指标等），呼吁 **系统化 T&E 方法**（如新型充分性度量、持续监控）。 | 为 **ML 产品研发团队**、**监管机构**、**学术研究者**提供参考框架。 | 通过文献综述与行业实践案例，归纳出 **缺口**（集成/后部署缺乏系统方法）并提出未来研究方向。 |

**共性分析**  
- **需求与测试的闭环**：1 号工作从**需求层面**出发，提供运行时监控；17 号则在**测试层面**补齐需求的实现验证；15 号的调研则揭示实践中的**组织与沟通缺口**。  
- **可操作化的工具或框架**：1 号的 **MDE‑based 监控框架**、17 号建议的 **T&E 生命周期模型**、以及 15 号调研中提出的 **需求文档模板**，均致力于降低“人本/测试”落地的技术和组织门槛。  
- **趋势**：从**单点（公平/安全）**向**多维人本需求**、从**组件级**向**系统全生命周期**的测试评估转变，显示业界对**可持续可信赖的 ML 系统**需求日益迫切。

---

#### 2️⃣ LLM 在软件工程全链路的渗透  

| 编号 | 论文标题 | 目标任务 | 关键技术 | 数据/基准 | 主要结果 |
|------|----------|----------|----------|-----------|-----------|
| **2** | *CodeFuse-13B: A Pretrained Multi-lingual Code Large Language Model* | 多语言代码生成、翻译、注释、单元测试生成 | 13 B 参数规模、**双语（中英）提示**+ 40+ 语言支持；使用 **程序分析器过滤** 的高质量预训练数据 | HumanEval‑x（行业基准）<br>CodeFuseEval（中文专属）<br>真实 AntGroup 开发场景反馈 | **HumanEval pass@1 = 37.10 %**，在同等规模模型中领先；在中文提示下多数任务优于对手。 |
| **6** | *Automatic Generation of Test Cases based on Bug Reports: a Feasibility Study with Large Language Models* | 从 **Bug Report** 自动生成可执行的 **测试用例**（单元/集成） | 使用 **ChatGPT**（在线）与 **CodeGPT**（微调）两种 LLM；把缺陷描述视作自然语言“规格” | Defects4J 基准（约 400 个真实缺陷） | 对 **≈50 %** 的缺陷，LLM 能生成可编译、可运行的测试；生成的测试在 **fault localization** 与 **patch validation** 中直接可用。 |
| **7** | *Contrastive Prompt Learning-based Code Search based on Interaction Matrix* | 改进 **自然语言 → 代码** 检索 | **CPLCS**：①PL‑NL 对比学习 ②**Prompt Learning** 加强双编码器语义；③**跨模态交互矩阵** 增强细粒度映射 | 六种编程语言的真实代码搜索数据集 | 显著提升检索 **语义匹配质量**，在所有语言上超出基线。 |
| **11** | *Refining Decompiled C Code with Large Language Models* | 将 **反编译** 产生的 C 代码提升至 **可重新编译** 的水平 | 两步 **Hybrid** 流程：①LLM 增强类型/变量信息；②LLM 修复语法/语义错误 | IDA‑Pro 商业反编译器输出 + 常见 C 测试用例 | **>75 %** 的代码成功重编译；原始 IDA‑Pro 输出几乎为 0% 可编译。 |
| **13** | *Benchmarking and Explaining Large Language Model-based Code Generation: A Causality‑Centric Approach* | 构建 **因果图** 来解释 **Prompt → 代码** 的因果关系 | 将 Prompt 和生成代码映射到 **细粒度概念节点**，构建 **因果图**；评估 3 种 LLM 与 12 种 Prompt 调整策略 | 多种公开 LLM（如 Codex、CodeLlama 等） | 揭示 **Prompt 设计** 对代码质量的因果影响，提供 **可操作的 Prompt 改进建议**。 |
| **14** | *DeepLSH: Deep Locality‑Sensitive Hash Learning for Fast and Efficient Near‑Duplicate Crash Report Detection* | 快速寻找 **相似崩溃报告**（近重复） | **Siamese DNN** + **自定义 LSH 损失**，实现对 **Jaccard / Cosine** 等度量的 **局部敏感性近似** | 自建崩溃报告数据集（已公开） | 在大规模流式报告中实现 **次线性** 检索，显著提升召回率。 |
| **19** | *A Comparative Study of Transformer‑based Neural Text Representation Techniques on Bug Triaging* | 使用 **Transformer** 进行 **Bug Triaging**（分配给开发者 / 组件） | 对比 **BERT、RoBERTa、DeBERTa、CodeBERT** 等模型，细化 **开发者 vs 组件** 两类任务 | 四个开源项目的 Bug 数据（跨 53 年、150+ 开发者） | **DeBERTa** 在两类任务上表现最佳，且差异具统计显著性；定性分析显示每种模型在特定 Bug 类型上各有优势。 |

**共性**  
- **LLM 作为“通用编程语言”**：所有工作均把 LLM 视为能够理解/生成 **代码** 与 **自然语言** 双向的桥梁。  
- **数据驱动 & 多语言**：尤其 2 号（CodeFuse‑13B）与 6 号强调 **中英双语/多语言**，证明了 **国际化需求** 已进入主流。  
- **可执行性验证**：6、11 两篇重点验证 **生成代码能否直接编译/运行**，从“语言模型生成”跨向“真实工程可用”。  
- **解释性与可控性**：13 号引入 **因果图**，尝试破解 LLM 的黑箱性；7 号通过 **Prompt Learning** 与 **交互矩阵** 细化检索语义。  

**创新点**  
- **模型规模 vs 多语言能力**（CodeFuse‑13B）实现了 **“中文提示下的高效代码生成”**，填补了多数 Code LLM 只懂英文的空白。  
- **从 Bug 报告到 Test Case** 的链路（6 号）首次展示 **“自然语言缺陷描述 → 可执行测试”** 的完整流水线。  
- **DeepLSH** 将 **深度学习** 与 **传统 LSH** 结合，解决了 **高维向量相似搜索** 在崩溃报告场景的局限。  
- **因果分析框架**（13 号）提供了一套 **概念层面的解释工具**，有助于 **Prompt 调优** 与 **模型公平性审计**。  

---

#### 3️⃣ 自动化缺陷检测、测试与配置分析  

| 编号 | 论文标题 | 任务/问题 | 创新方法 | 关键实验 | 亮点 |
|------|----------|-----------|----------|----------|------|
| **3** | *Just-in-Time Flaky Test Detection via Abstracted Failure Symptom Matching* | 在 CI 中 **即时识别 flaky test**（不稳定测试） | 将 **错误信息/堆栈** 抽象化后与历史 flaky 症状匹配；无需重复执行 | SAP HANA CI 数据 6 个月；Precision ≥ 96 %；节约约 **58 %** 机器时间 | 用“症状”而非“结果”捕获 flaky，可直接部署到现有 CI。 |
| **4** | *Unit Testing Challenges with Automated Marking* | 通过 **自动批改** 增强编程课程中的 **单元测试练习** | 在线平台 EdStem + 自动批改机制；对 92 名学生的问卷调查 | 学习动机、参与度、错误定位均显著提升 | 为软件工程教育提供可复制的 **自动化教学方案**。 |
| **8** | *Retromorphic Testing: A New Approach to the Test Oracle Problem* | 解决 **Oracle 缺失**（难以判断输出对错） | 引入 **前向/后向程序双向结构**，利用 **逆函数** 将输出逆转为输入，再比较 | 通过 sine/asin 示例、算法、AI 应用三种模式展示 | 把 **数学逆函数** 思路搬到黑盒测试，提供全新 **oracle 构造方式**。 |
| **10** | *Energy Systems Test Case Discovery Enabled by Test Case Profile and Repository* | 大规模 **多域能源系统** 测试用例发现 | **Test Case Profile**（结构化索引）+ **Repository** 统一管理 | 四个实际用例展示了检索/创建效率提升 | 将 **全局测试描述** 结构化，利于跨团队、跨项目复用。 |
| **16** | *slash: A Technique for Static Configuration‑Logic Identification* | 自动定位 **初始化 ↔ 主计算** 边界（配置逻辑） | 静态分析捕捉 **96 % 程序的共性边界特征**；实现自动工具 **slash** | 24 个 C/C++ 项目（87.5 % 成功）＋独立 21 项 GitHub 项目（85.7 % 成功） | 极大降低 **debloating / 配置错误检测** 前置工作的人力成本。 |
| **18** | *Benchmarking Deep Learning Fuzzers* | 系统评估 **DL 库模糊测试** 能力 | 手工构造 **627 条真实 DL bug**（TensorFlow、PyTorch） → 评测 FreeFuzz / DeepRel / DocTer | 257 条可测 bug 中 **235** 未被任一工具捕获；提出 **corner‑case generator** 使检测提升 12‑14 条 | 首次提供 **DL BUG Benchmark**，为后续 fuzzing 研究设立基准。 |

**共性**  
- **异常信息/结构化索引** 成为检测/定位的关键（3、10、16）。
