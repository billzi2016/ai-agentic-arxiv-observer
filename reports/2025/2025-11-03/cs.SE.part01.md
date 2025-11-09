# 2025-11-03 · cs.SE · Part 1/1

> 论文数：17 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑11‑03 cs.SE 研究动态报告  

**数据来源**：本报告基于当日 arXiv（cs.SE）区块的 17 篇论文标题与摘要，所有陈述严格来源于原文，未进行任何臆想或推断。  

---

## Ⅰ 热点方向概览  

| 方向 | 代表性论文（序号） | 关键技术 | 主要应用场景 |
|------|-------------------|----------|--------------|
| **1️⃣ LLM 全链路渗透到软件工程** | 1、2、3、5、11、17 | 大语言模型（LLM）驱动的代码克隆检测、补丁存在检测、CI/CD 配置迁移、工作流检索、跨语言代码适配 | 代码质量保障、二进制安全、持续集成、科研工作流、跨语言代码复用 |
| **2️⃣ 软件供应链与构建阶段安全** | 2、6、12、14 | 代码切片语义搜索、攻击向量分类、上下文引导反编译、基于 NLP/ML 的漏洞 issue 检测 | 针对 *1‑day* 漏洞、构建脚本注入、IoT 漏洞情报、二进制可重编译性 |
| **3️⃣ AI 在需求工程、公共部门与行业落地** | 4、5、10 | 人机协作（HAIC）框架、GENIUS 项目全链路视角、ML Pipeline 治理 | 需求获取与分析、全 SDLC 的 GenAI 融合、政府数字平台 ML 可信部署 |
| **4️⃣ 可验证性、可靠性与模型健康** | 7、8、15、16 | YAML→SMT‑LIB 自动翻译、LLM‑助力规则生成、变形测试（MT）与位翻转检测 | 自动驾驶 ODD 验证、地图转换验证、LLM 结果可信度、在生产环境中的模型容错 |
| **5️⃣ 参数高效微调与多语言代码模型** | 17 | Adapter‑Fusion、AdvFusion（PEFT） | 多语言代码知识迁移、代码生成/翻译/提交信息生成等任务 |

> **整体趋势**：LLM 已从“代码生成/调试”逐步向“代码理解、语义匹配、自动化验证、工程治理”扩展；与此同时，安全、可靠性、可审计性等非功能属性开始成为研究重点，尤其在供应链、构建阶段以及模型部署层面。

---

## Ⅱ 代表性工作细分及核心贡献  

### 1️⃣ LLM 驱动的代码分析与维护  

| 编号 | 论文标题 | 核心贡献 | 方法特点 | 实验对象 / 数据集 | 关键结果 |
|------|----------|----------|----------|-------------------|----------|
| **[1]** | *An Empirical Study of LLM-Based Code Clone Detection* | 首次系统评估 LLM 在 **7** 个克隆数据集上的表现，并量化 **响应一致性**。 | 采用 5 种主流 LLM（包括 o3‑mini）+ 4 种已有 Prompt；克隆对通过 Levenshtein 比例从 **CodeNet** 与 **BigCloneBench** 采样。 | CodeNet‑related 数据集、BigCloneBench‑related 数据集 | 在 CodeNet 数据上 o3‑mini 达 **0.943 F1**；在 BigCloneBench 上性能显著下降。响应一致性 > **90%**，F1 受不一致影响 ≤ **0.03**。 |
| **[2]** | *Lares: LLM‑driven Code Slice Semantic Search for Patch Presence Testing* | 引入 **Code Slice Semantic Search**，直接从 **补丁源码** 抽取特征并在目标二进制的 **伪代码** 中搜索语义等价切片，完全摆脱编译过程。 | 结合 LLM（语义特征提取） + SMT 求解器（逻辑推理）实现高精度匹配；支持多编译器、不同优化级别与架构。 | 1‑day 漏洞补丁数据集（跨 3 种编译器、4 种架构） | 在所有实验中 **Precision/Recall** 均显著优于现有方法；首次在 **优化级别/架构/编译器** 维度进行系统评估。 |
| **[3]** | *Exploring and Unleashing the Power of Large Language Models in CI/CD Configuration Translation* | 第一次对 **LLM‑驱动的 CI 配置迁移**（Travis → GitHub Actions）进行大规模实证，提供 **811 条迁移记录** 的工作量分析与错误分类。 | 四种 LLM 对比 + 三种提升策略（Prompt‑guideline、Iterative Refinement、二者组合）。 | 811 条真实迁移记录 | 发现 **1 121** 个翻译问题（逻辑不一致 38%、平台差异 32%、环境错误 25%、语法错误 5%）。组合 **指南 + 迭代** 提升 **Build Success Rate** 至 **75.5%**（≈3 倍于 GPT‑4o 基础 Prompt）。 |
| **[17]** | *Analysis of AdvFusion: Adapter‑based Multilingual Learning for Code Large Language Models* | 在 **Code‑LLM** 上扩展 **AdvFusion**（多语言适配器）至 **3** 新任务：代码生成、代码翻译、提交信息生成。 | 对比 AdapterFusion、LoRA、Compacter、TaskAdapter 四种 PEFT；分析不同任务/模型规模的表现差异。 | 多种 Code‑LLM（尺寸从 1B 到 13B） | 在 **代码生成** 场景 AdvFusion 超过 AdapterFusion；但在 **提交信息生成** 与 **代码翻译** 中，AdapterFusion 与其他 PEFT 更优，且随模型规模扩大差距略增。 |

#### 方向共性与差异  
- **共性**：均利用 LLM 的 **语义理解** 能力，以 **Prompt / 适配器** 为主要调优手段，且在实验中均提供 **真实工业/开源数据集**（CodeNet、BigCloneBench、迁移记录、补丁二进制）。  
- **差异**：  
  - **[1]** 关注 **检测一致性** 与跨数据集迁移性，强调 **模型稳健性**。  
  - **[2]** 将 LLM 与 **SMT 逻辑求解** 结合，实现 **二进制层面的语义匹配**，突破编译依赖。  
  - **[3]** 从 **CI 迁移** 的工程成本出发，量化 **手动阅读/编写行数**，并提出 **迭代 Prompt** 的系统性提升方案。  
  - **[17]** 偏重 **参数高效微调（PEFT）** 的跨语言知识迁移，提供 **任务层面** 的细粒度对比。

---

### 2️⃣ LLM 助力的 CI/CD 与科研工作流检索  

| 编号 | 论文标题 | 核心贡献 | 方法特点 | 数据 / 评估 | 关键结果 |
|------|----------|----------|----------|-------------|----------|
| **[3]**（同上）| … | 首次提供 **CI 配置迁移的工作量基准** 与 **错误类型结构化**，并验证 **Prompt‑+‑Iterative** 策略的有效性。 |
| **[11]** | *Towards LLM‑Powered Task‑Aware Retrieval of Scientific Workflows for Galaxy* | 建立 **两阶段检索框架**：稠密向量检索 → LLM（GPT‑4o / Mistral‑7B）重排，实现 **任务语义对齐**。 | - 初检使用 **state‑of‑the‑art embedding**（如 OpenAI embeddings）。<br>- 重排使用 **instruction‑tuned LLM** 进行 “相似度‑to‑task” 打分。 | 构建 **Galaxy 工作流语义标注数据集**（BERTopic 生成） + LLM‑生成的查询集合 | 在 **Top‑k** 准确率上显著提升，尤其对 **长查询 / 模糊查询** 效果更好；提供 **开源基准**（首次系统评估 Galaxy 检索）。 |

#### 方向共性  
- 两篇工作均针对 **工程配置/资产的语义迁移**，把 **语言模型的生成/重排能力** 与 **向量检索** 结合，突破传统的关键词匹配局限。  

#### 差异  
- **[3]** 的目标是 **代码配置**（CI 脚本）的 **结构化生成**，强调 **错误类型分析**。  
- **[11]** 关注 **科研工作流检索**，侧重 **查询意图对齐** 与 **用户可视化交互**（已集成至 Galaxy 原型）。  

---

### 3️⃣ AI 在需求工程、行业视角与公共部门的落地  

| 编号 | 论文标题 | 核心贡献 | 方法/调研方式 | 主要发现 |
|------|----------|----------|----------------|----------|
| **[4]** | *AI for Requirements Engineering: Industry adoption and Practitioner perspectives* | 首次在 **55 位实践者** 中对 AI 在 **REQ** 四阶段（Elicitation、Analysis、Specification、Validation）和四种决策模式（Human‑only、AI‑validation、HAIC、Full‑Automation）进行映射调研。 | 通过问卷 + 访谈收集使用率、感知、挑战 | 58.2% 已使用 AI；HAIC 占 **54.4%**，Full‑Automation 仅 **5.4%**；用户更倾向 **主动协作** 而非被动审查。 |
| **[5]** | *The Future of Generative AI in Software Engineering: A Vision from Industry and Academia in the European GENIUS Project* | 以 **GENIUS**（30+ 欧洲工业与学术伙伴）为平台，描绘 **GenAI** 在 **全 SDLC** 的 5 年发展蓝图，融合技术、方法学、人才、工具四大维度。 | 跨部门研讨 + 项目进展综述 | 归纳 **四大挑战**（可靠性、可解释性、隐私、安全）并提出 **行业‑学术协同路线图**；强调 **工具化→业务价值** 的闭环。 |
| **[10]** | *From Pre‑labeling to Production: Engineering Lessons from a Machine Learning Pipeline in the Public Sector* | 实证 **Brasil Participativo** 平台的 ML 流水线，揭示 **公共部门** 特有的 **组织、数据治理、可审计性** 难题。 | 案例分析 + 经验教训归纳 | LLM 预标注、路由分类器、合成数据提升开发速度，但引入 **可追溯性、可靠性、成本** 风险；提出 **ML Pipeline 即公民基础设施** 的治理建议。 |

#### 方向共性  
- 三篇皆通过 **实证/调研** 揭示 **AI 与传统软件工程流程** 的融合瓶颈：**人机协作**（HAIC）是当前主流；**治理、可审计性、责任** 是制约进一步自动化的关键因素。  

#### 差异  
- **[4]** 侧重 **需求工程** 的 **任务层面**（四阶段 + 决策模式），提供量化使用率。  
- **[5]** 从 **宏观产业视角**（GENIUS 项目）描绘 **全生命周期** 的愿景与挑战。  
- **[10]** 针对 **公共部门 ML 项目**，重点在 **流水线工程实践** 与 **制度约束**，提出 **“ML Pipeline 即公民基础设施”** 的概念。

---

### 4️⃣ 软件供应链安全与构建阶段漏洞  

| 编号 | 论文标题 | 核心贡献 | 方法/分析 | 数据集 | 关键发现 |
|------|----------|----------|-----------|--------|----------|
| **[2]**（同上）| … | 通过 **代码切片语义搜索** + **SMT** 实现 **补丁存在检测**，首次跨编译器/架构评估。 |
| **[6]** | *Characterizing Build Compromises Through Vulnerability Disclosure Analysis* | 构建 **构建阶段攻击向量 taxonomy**，基于 **621 条 NVD CVE** 与 **168 起供应链攻击** 实证。 | - 分类注入点（源码、依赖、编译器、构建脚本等）<br>- 定量统计 | CVE 数据 + 供应链案例 | **23.8%** 的供应链攻击针对 **构建阶段**；**依赖混淆** 与 **构建脚本注入** 为主导向量。 |
| **[12]** | *Context‑Guided Decompilation: A Step Towards Re‑executable* | 提出 **ICL4Decomp**：利用 **In‑Context Learning** 引导 LLM 生成 **可重新编译** 的源码。 | Hybrid（LLM + 传统 decompiler）+ 上下文约束 | 多数据集、不同优化等级、不同编译器 | 相比最先进的去噪去混淆 decompiler，**可执行率提升约 40%**，且对 **优化级别** 具鲁棒性。 |
| **[14]** | *Detecting Vulnerabilities from Issue Reports for Internet‑of‑Things* | 首次在 **IoT** 项目中探讨 **Issue 报告** → **漏洞** 的自动识别。 | - ML + LLM + NLP 特征<br>- SVM 基于 BERT 提取的特征<br>- 细粒度 Fine‑tune BERT | 21 个 Eclipse IoT 项目的 11 000 条 GitHub Issue | SVM+BERT 特征 **AUC = 0.65**（最佳），Fine‑tune BERT **Accuracy = 0.26**，说明 **全量数据曝光** 对模型性能至关重要。 |

#### 方向共性  
- 均聚焦 **供应链/构建阶段的安全风险**，从 **补丁检测**、**攻击向量分类**、**二进制可重编译性** 到 **漏洞情报抽取**，体现了 **从
