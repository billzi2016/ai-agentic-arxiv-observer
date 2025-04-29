# 2025-04-22 · cs.SE · Part 1/1

> 论文数：18 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑04‑22 **软件工程（cs.SE）** 研究动态报告  

**信息来源**：本日 arXiv（cs.SE）共计 18 篇论文的标题与摘要。  
**撰写原则**  
- 完全基于摘要内容，未添加任何未出现的信息。  
- 保留所有专有名词、模型/数据集/工具名称的英文原文。  
- 按研究方向分块，先概述共性，再逐篇阐释贡献、方法、实验对象与亮点。  
- 兼顾专业深度与科普可读性，使非专业读者也能把握核心意义。  

---

## 一、热点方向概览  

| 方向 | 涉及论文（序号） | 主要关注点 |
|------|-------------------|------------|
| **自动化测试、缺陷定位与优先级排序** | 1、2、6、7、10、11、12、14、15、18 | ① 数值不稳定检测（软断言）<br>② LLM‑驱动的 API/GUI 测试框架<br>③ 基于自然语言的缺陷优先级与命运预测<br>④ 代码片段自动生成与代码审查辅助<br>⑤ 过程执行基准与改进建议 |
| **软件安全与漏洞** | 4、5、9、16 | ① 表征层面数据增强提升漏洞检测<br>② “HACKODE”攻击让 LLM 生成带漏洞代码<br>③ 通过变异注入智能合约漏洞的基准<br>④ 合成安全审查数据提升 AI 代码审查 |
| **LLM 在代码相关任务中的数据集、方法与评估** | 3、7、8、13、17 | ① 大规模真实 Python 类数据集（OpenClassGen）<br>② 多模态 GUI 测试（VisiDroid）<br>③ 零样本多标签需求分类<br>④ Jupyter Notebook 的 SE 研究全景<br>⑤ 生成式模型与双向模型的情感分析对比 |
| **LLM 推理效率与成本** | 11、12 | ① “Nano Surge”策略在 CoT 代码修复中的 Token 省耗<br>② GPT‑4.0 与 DeepSeek‑V3 在代码异味检测上的精度/成本对比 |
| **软件过程挖掘与过程改进** | 14 | ① 基于对标事件日志的“处方式”过程改进建议 |

下面逐块展开，先说明该方向的整体进展，再对每篇论文进行详细解读。  

---

## 二、自动化测试、缺陷定位与优先级排序  

### 2.1 方向共性与创新点  

1. **从“发现”向“预测/预防”迁移**：传统的缺陷检测侧重于事后发现（如 fuzzing），而本批工作在 **预测**（Bug Destiny、优先级）和 **自动化预防**（软断言、自动生成测试用例）上取得突破。  
2. **LLM 与多模态信息的深度融合**：  
   - 将 LLM 直接包装成 **REST‑API 工具**（论文 2），并通过自然语言指令评估其可用性。  
   - 在 **移动 GUI 测试** 中加入屏幕图像，使 LLM 通过视觉线索判断任务是否完成（论文 7）。  
3. **利用自然语言特征（情感、话题）提升缺陷治理**：论文 10、6 将 **情感分析、BERTopic** 与深度分类模型结合，用于预测 bug 的解决时间与优先级。  
4. **资源高效的推理策略**：论文 11 提出 **Context Awareness / Responsibility Tuning / Cost Sensitive** 三大技巧，显著降低 Chain‑of‑Thought（CoT）推理的 Token 消耗。  

### 2.2 逐篇解读  

| 编号 | 论文标题 | 研究任务 | 方法核心 | 实验对象 & 关键结果 | 亮点 / 价值 |
|------|----------|----------|----------|-------------------|-------------|
| **1** | **Automatically Detecting Numerical Instability in Machine Learning Applications via Soft Assertions** | 检测 ML 应用中的数值不稳定（NaN/INF/错误输出） | **Soft Assertion（SA）**：在单元测试期间收集不稳定函数的输入/输出，训练一个轻量模型预测 “该如何修改输入才能触发不稳定”。利用 SA 输出作为 **输入变异信号**，驱动模糊测试。 | 评估基准：GRIST（79 程序）+ 15 个真实 GitHub ML 项目。相较 5 种 SOTA fuzzers：捕获 **全部 GRIST 漏洞**，在真实项目中发现 **13 处数值 bug**（其中 1 已被开发者确认），能够定位 **错误输出** 而非单纯 NaN/INF。 | 首次把 **机器学习模型本身** 用作数值安全断言，实现了 “软” 的自动化安全检查，突破传统 fuzzing 只能捕获异常值的局限。 |
| **2** | **A Framework for Testing and Adapting REST APIs as LLM Tools** | 评估企业 REST API 被包装成 LLM 可调用工具的可用性 | **自动化测试框架**：生成 **数据感知的测试用例 → 自然语言指令 → 执行并校验响应**；构建 **错误类型 taxonomy**（输入误解、输出失败、模式不匹配）。 | 规模：> 2400 条跨域测试用例（金融、邮件、云存储等）。通过 taxonomy 分类错误，帮助调试与工具改进。 | 为 **LLM‑Agent** 生态提供了系统化、可复现的 API 可靠性评估手段，填补了 benchmark 只关注语言模型本身而忽视外部工具的空白。 |
| **6** | **Automated Bug Report Prioritization in Large Open‑Source Projects** | 自动化预测 bug 报告的 **优先级**（高/中/低） | **TopicMiner‑MTM**（改进 LDA）提取主题 + **BERT‑large** 文本分类。 | 数据：Eclipse Platform 85 156 条 bug 报告。相较现有方法，在 **Accuracy/Precision/Recall/F1** 全面提升。 | 把 **深度语言模型** 与 **主题模型** 融合，显著提升大规模开源项目中 bug 排队效率，降低人力 triage 成本。 |
| **7** | **Towards Test Generation from Task Description for Mobile Testing with Multi‑modal Reasoning** | 从自然语言任务描述自动生成 Android GUI 测试脚本 | **VisiDroid**：多模态 LLM 框架，循环 **（1）LLM 预测下一个动作 → （2）视觉模型判断任务是否完成**；引入 **多代理** 机制提升鲁棒性。 | 在公开移动 app 数据集上，任务完成精度 **87.3%**，比最佳基线高 **23.5%**。 | 通过 **图像 + 文本** 双重感知解决了纯文本 LLM 在 GUI 任务中“误判结束”的常见错误，为自动化移动测试打开新路径。 |
| **10** | **Bug Destiny Prediction in Large Open‑Source Software Repositories through Sentiment Analysis and BERT Topic Modeling** | 预测 bug 的 **解决时间、修复时间与最终状态**（是否被修复） | 特征：**情感情绪分数 + 正负情感分类**、**priority**、**BERTopic** 主题；模型：**CNN / MLP**。 | 在 Eclipse Bugzilla 数据上，情感特征显著提升 **是否修复** 的二分类准确率；对 **时间预测** 效果一般。 | 首次系统化量化 **开发者情感** 对 bug 生命周期的影响，为缺陷管理提供情感层面的决策依据。 |
| **11** | **Optimizing Token Consumption in LLMs: A Nano Surge Approach for Code Reasoning Efficiency** | 降低 CoT 代码修复推理的 **Token 消耗**，保持修复质量 | 三大策略：<br>① **Context Awareness** – 只聚焦关键信息；<br>② **Responsibility Tuning** – 明确每一步的角色/职责；<br>③ **Cost Sensitive** – 在推理阶段对 token 费用进行惩罚。 | 多种代码修复基准（Bug2Fix、QuixBugs 等），实验显示 **Token 消耗下降 30‑45%**，修复正确率基本持平。 | 为 **大模型推理成本** 提供了实用的“轻量化”方案，尤其适用于资源受限的 CI 环境。 |
| **12** | **Benchmarking LLM for Code Smells Detection: OpenAI GPT‑4.0 vs DeepSeek‑V3** | 比较两大 LLM 在 **代码异味** 检测上的表现与成本 | 采用四语言（Java、Python、JavaScript、C++）的标注数据集，分别统计 **Precision/Recall/F1**；同时对 **GPT‑4.0** 的 token 费用与 **DeepSeek‑V3** 的模式匹配成本做对比。 | GPT‑4.0 在多数指标上略胜一筹，但 **DeepSeek‑V3** 通过轻量模式匹配在 **成本** 上更具优势，且在某些异味类别上表现相当。 | 为企业在 **精度 vs 成本** 之间的取舍提供了实证依据，推动 LLM 在实际代码质量审查中的落地。 |
| **14** | **Identifying Process Improvement Opportunities through Process Execution Benchmarking** | 给出 **过程执行基准** 的 **改进建议**（非仅给出对比指标） | 通过 **事件日志对标**：将本组织日志与选定的 benchmark 流程对齐，基于 **行为相似性** 推荐潜在的 **活动替换**；评估每项改动的 **可行性** 与 **预估性能提升**。 | 在真实企业案例中生成了 **可操作的改进清单**，帮助决策者快速定位瓶颈并评估改动 ROI。 | 将过程挖掘从“被动分析”升级为 **处方式**（prescriptive）工具，填补了商业过程 mining 工具缺乏具体改进措施的空缺。 |
| **15** | **GENCNIPPET: Automated Generation of Code Snippets for Supporting Programming Questions** | 为 Stack Overflow 提交页面自动生成 **缺失的代码片段** | 数据：SO 2024 年 4 月全量 dump（Python 1.94 M、Java 1.43 M 条含代码的问答）。使用 **SOTA 代码需求检测模型** 过滤出“需要代码但未提供”的问题，挑选高分问答作为训练数据。模型：基于 **Llama‑3‑8B** 系列进行微调。部署：作为浏览器插件实时调用。 | 计划通过 **自动化评估、用户调研、真实场景实验** 验证生成代码的 **正确性、可用性**。 | 把 LLM 生成代码直接嵌入 **开发者问答平台**，有望显著提升提问者获得快速、精准答案的概率，降低重复提问成本。 |
| **18** | **Automated Extraction and Analysis of Developer's Rationale in Open Source Software** | 自动抽取 **开发者决策理由** 并检测 **冲突** 与 **设计侵蚀** | 基于 **Kantara** 框架，使用预训练模型与 LLM 抽取 **决策/理由句子**；结构化分析检测 **冲突**（如同一功能的不同实现途径）。 | 实验对象：Linux Kernel OOM‑Killer 模块 + 5 其他活跃 OSS 项目。结果显示可以**合理准确**定位潜在冲突，提供决策支持。 | 为开源项目提供 **“理性层”** 的自动化洞察，帮助维护者在大量历史提交中快速定位可能的设计矛盾，提升项目长期健康度。 |

**总体趋势**  
- **LLM 正向渗透到测试、缺陷管理、过程改进等传统 SE 环节**，不再局限于代码生成。  
- **多模态感知**（文本+图像）与 **情感/话题特征** 成为提升预测准确性的关键。  
- **成本意识**（Token 省耗、费用对比）正在成为评估 LLM 方案可行性的必备维度。  

---

## 三、软件安全与漏洞研究  

### 3.1 方向共性  

1. **数据层面的巧妙增强**：论文 4 在 **嵌入层面**（representation）进行 Mixup‑式增广，使模型在不改变漏洞位置的前提下学习更鲁棒的特征。  
2. **攻击面扩展到 LLM**：论文 5 通过 **“HACKODE”** 展示攻击者如何利用 LLM 对外部信息的引用，诱导生成 **带有安全缺陷的代码**，突显 LLM 代码助手的 **供应链风险**。  
3. **基于变异的漏洞基准生成**：论文 9 提出 **MuSe**，通过 **模式化 mutation** 在真实智能合约代码中植入六类漏洞，检验静态分析工具（如 Slither）的检测能力。  
4. **合成安全审查数据**：论文 16 用 LLM 自动生成 **安全审查评论**，补足现有代码审查数据集中 **漏洞审查比例** 低的短板。  

### 3.2 逐篇解读  

| 编号 | 论文标题 | 研究任务 | 方法核心 | 数据/实验 | 关键发现 |
|------|----------|----------|----------|----------|----------|
| **4** | **A Study on Mixup‑Inspired Augmentation Methods for Software Vulnerability Detection** | 在 **漏洞检测** 数据稀缺、类别不平衡的情况下提升模型性能 | 实施 **5 种基于代码向量的 Mixup/SMOTE‑类增广**；新增 **conditioned 版**，保证 **vulnerable 区域向量不被改变**。 | 使用已有的漏洞数据集（规模小、严重不平衡）。增广后 **F1 提升最高 9.67%**；但仍不如 **随机过采样（Random Oversampling）** 的 **10.82%** 增幅。 | 证明 **表示层增广** 能提升检测能力，且 **条件限制** 对保持漏洞位置信息至关重要。 |
| **5** | **Inducing Vulnerable Code Generation in LLM Coding Assistants** | 揭示攻击者利用 LLM 生成 **带漏洞代码** 的新威胁（HACKODE） | 设计 **攻击原型**：自动抓取网络参考代码、插入 **攻击序列**（如缓冲区溢出、缺失校验），并通过不同 **提示模板** 诱导 LLM 输出。 | 目标模型：两种通用 LLM（如 GPT‑3.5） + 两种专门代码 LLM（如 CodeBERT）。成功率 **84.29%**；在真实项目中 **ASR 75.92%**（攻击成功率）。 | 首次系统性展示 **LLM 代码助手的供应链攻击面**，警示安全审计需要关注模型输入的外部引用。 |
| **9** | **Automated Vulnerability Injection in Solidity Smart Contracts: A Mutation‑Based Approach for Benchmark Development** | 自动化向 Solidity 合约注入 **六类典型漏洞**，构建更全面的评测基准 | **MuSe**：基于 **模式匹配的 mutation operator**（如未检查返回值、重入漏洞等）对真实合约源码进行改造；随后使用 **Slither** 检测注
