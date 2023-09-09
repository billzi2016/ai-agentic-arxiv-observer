# 2023-09-08 · cs.CL · Part 1/1

> 论文数：21 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑09‑08 cs.CL 研究动态报告**  
（共 21 篇论文，全文基于作者提供的摘要，未作任何捏造或推断）

---

## 一、热点方向概览

| 方向 | 论文篇数 | 主要任务 | 代表性技术/数据集 |
|------|----------|----------|-------------------|
| **无监督/少监督的多文档摘要** | 2 | 多文档抽取式摘要、密度控制的摘要生成 | Subset Representative Index (SRI)、Chain of Density (CoD) |
| **大语言模型（LLM）在特定领域的适配、评估与安全** | 9 | 医疗问答、法律统计、金融政策检索、社交媒体健康分析、数据稀疏化、对抗毒性、反馈循环 | Knowledge‑tuning、Dual Logic Ability、ALEX、Deep Interaction Evaluation、Feedback‑Learning Loop、Toxicity Rabbit Hole、Data‑pruning (perplexity) |
| **中文文本任务的鲁棒性与解释性** | 3 | 短文本匹配、Prompt‑based 分类、金融政策检索 | GLS‑CSC、LLE‑INC、CSPRD |
| **结构化知识/检索与多模态推理** | 3 | 法律信息抽取、科学文献向量化、视觉‑语言推理 | NESTLE、Multi2SPE、CURE |
| **语言认知模型与神经科学交叉** | 1 | 预测编码视角下的语言学习 | Meta predictive learning (spike‑and‑slab) |
| **篇章层次 discourse 解析** | 1 | RST‑style discourse parsing | News Discourse Profiling |
| **情感识别与可解释模型** | 1 | 对话情感识别（ERC） | Fuzzy Fingerprint + RoBERTa |
| **提示学习（Prompt）与调参-free 方法** | 1 | Prompt‑based 分类无调参 | LLE‑INC（LLE‑INC） |
| **视觉‑语言链式推理** | 1 | VLM 推理一致性 | CURE、CoT‑based consistency measure |
| **模型数据质量管理** | 1 | 预训练数据裁剪 | Perplexity‑based pruning |

> **总体趋势**  
1. **从“大模型”到“专用模型”**：大量工作围绕如何让通用 LLM 在医疗、法律、金融等高风险领域产生可靠、可解释的输出（7、8、9、16、20、21）。  
2. **无监督/少监督技术持续突破**：在摘要、检索、分类等传统需要大量标注的任务上，出现了 **SRI**、**CoD**、**LLE‑INC** 等不依赖或极少依赖标注的数据驱动方法。  
3. **鲁棒性与安全性成为核心评价维度**：双向逻辑一致性、毒性递进审计、模型“自评”机制（20）以及对抗性数据稀疏化（17）被系统性地提出，以应对大模型的*幻觉*和偏见。  
4. **跨模态与多域交叉**：从 **Multi2SPE** 对多学科科学文献的向量聚合，到 **CURE** 对视觉‑语言链式推理的一体化评估，展示了跨模态、跨域统一表示的活跃探索。  
5. **认知/神经科学视角的模型构建**：第 2 篇论文把 **预测编码** 与 **spike‑and‑slab** 统计模型结合，为脑-机器语言处理的对话提供了全新解释框架。

下面按照上述方向，对每篇论文的核心贡献、技术细节、实验设置与亮点进行逐一展开。

---

## 二、代表性工作细分

### 2.1 无监督/少监督的多文档摘要

| 编号 | 核心贡献 | 方法关键点 | 数据/实验 | 主要结果 |
|------|----------|-----------|----------|----------|
| **[1] Unsupervised Multi‑document Summarization with Holistic Inference** | 提出 **Holistic Beam Search** + **Subset Representative Index (SRI)**，在**不依赖标注**的情况下平衡摘要的**重要性**与**多样性**。 | - SRI 通过子集句子代表性度量，兼顾信息覆盖与句子间差异。<br>- 采用自适应的无监督方式计算 SRI，无需人工阈值。 | 多文档摘要数据集（小规模 + 大规模），分别在**无监督**和**自适应**设置下评测。 | 在 **ROUGE** 与**多样性指标**上显著超越强基线，验证“多样性是提升多文档摘要性能的关键”。 |
| **[10] From Sparse to Dense: GPT‑4 Summarization with Chain of Density Prompting** | 通过 **Chain of Density (CoD)** 交互式提示，让 GPT‑4 在 **固定长度**内逐步加入缺失的实体，产生**更密集且信息完整**的摘要。 | - 首轮生成“稀疏”摘要，随后迭代“补实体”。<br>- 采用 **人类偏好实验**（100 篇 CNN/DailyMail）比较 CoD 与普通提示。 | 公开 500 条带注释的 CoD 摘要 + 5,000 条未注释摘要（已发布 HuggingFace）。 | CoD 摘要更具抽象性、融合度更高、对首句偏置（lead bias）更弱；人类偏好调查显示 **几乎等同于人工摘要**。 |

> **共性**：两篇工作均强调 **信息密度与多样性** 的平衡，且 **不依赖大量标注**（第 1 篇通过无监督度量，第 10 篇通过提示工程），体现了摘要领域从“堆砌句子”向“信息压缩、语义完整”的演进。

### 2.2 LLM 在特定领域的适配、评估与安全

| 编号 | 任务场景 | 关键技术/数据集 | 实验要点 | 亮点 |
|------|----------|----------------|----------|------|
| **[7] Knowledge‑tuning Large Language Models with Structured Medical Knowledge Bases** | 医疗问答（中文） | - **结构化医学知识库**（KB）<br>- **cMedKnowQA**（中文医疗 QA 数据集） | 将 KB 通过 **知识调优** 融入 LLM，比较 **vanilla instruction‑tuning**。 | 在医学事实准确率上显著提升，提供可靠的 **领域适配新范式**。 |
| **[8] Don't Ignore Dual Logic Ability of LLMs while Privatizing** | 医疗专属 LLM 私有化 | - **Dual Logic Ability**（正负陈述一致性）<br>- **通用领域双逻辑数据**混入 | 私有化前后评估模型在“正/负同一事实”对的回答一致性。 | 私有化会削弱双逻辑能力；加入通用双逻辑数据可 **恢复** 甚至 **提升** 准确度。 |
| **[9] UQ at #SMM4H 2023: ALEX for Public Health Analysis with Social Media** | 社交媒体公共健康信息挖掘 | - **ALEX 框架**：LLM + 解释机制（prompt‑based）<br>- 数据增强 + 平衡训练 | 在 **SMM4H 2023** 多任务（Task 1‑4）中取得 **全部提交最高分**。 | 通过 **解释式 prompting** 减轻了数据不平衡、训练成本高的问题。 |
| **[13] Beyond Static Datasets: A Deep Interaction Approach to LLM Evaluation** | LLM 实际交互评估 | - **深度交互（Deep Interaction）** 任务框架<br>- 与其他 LLM 的 **协同交互** | 四类实际任务（机器翻译、代码生成等）进行交互式评估。 | 打破 **静态数据集** 限制，提供 **可扩展、真实场景** 的评估范式。 |
| **[16] Retrieving Evidence from EHRs with LLMs: Possibilities and Challenges** | 医疗记录（EHR）检索与摘要 | - **零样本 LLM 检索**+摘要<br>- **模型自评置信度**用于过滤幻觉 | 让 LLM 判断患者是否患病并总结证据；专家评价优于传统 IR；利用模型置信度筛除幻觉。 | 展示 **LLM 作为 EHR 前端** 的可行性，同时提供 **置信度‑过滤** 实用策略。 |
| **[17] When Less is More: Investigating Data Pruning for Pretraining LLMs at Scale** | 预训练数据质量裁剪 | - 质量度量：**Perplexity**、**Error L2‑Norm**、**Memorization**<br>- 只保留 **30%** 数据进行预训练 | 大规模实验比较不同质量评分对 LLM 性能的影响。 | **Perplexity**（最简单）胜出，证实 **大幅裁剪**（至 30%）仍可保持或提升性能。 |
| **[20] Towards Reliable and Fluent Large Language Models: Incorporating Feedback Learning Loops in QA Systems** | QA 系统中的 **引用、正确性、流畅性** 多维度反馈 | - **Critic Model** 评估三项指标<br>- **自动反馈循环** 对 LLM 进行迭代改进 | 在 **ChatGPT** 上实现 **引用精度 +4%**、流畅性（MAUVE）+8%。 | 通过 **实时批评‑反馈** 机制，显著提升 LLM 的 **可信度**。 |
| **[21] Down the Toxicity Rabbit Hole: A Novel Framework to Bias Audit Large Language Models** | LLM 毒性与偏见审计 | - **Toxicity Rabbit Hole**：迭代诱导模型生成毒性内容<br>- 覆盖 **1,266** 身份群体 | 对 **PaLM 2** Guardrails 进行系统审计，随后扩展至其他模型。 | 首次提供 **系统化、可复现** 的毒性递进测试框架，为模型审计提供 **标准化工具**。 |

> **共性与差异**  
- **共性**：均关注 **LLM 在高风险领域的可靠性**，通过 **知识引入、数据增强、模型自评或外部审计** 来降低幻觉、偏见或不一致。  
- **差异**：① **知识调优**（7）侧重 **结构化知识融合**；② **双逻辑能力**（8）聚焦 **一致性**；③ **ALEX**（9）利用 **解释式 prompting**；④ **深度交互评估**（13）提供 **交互式benchmark**；⑤ **EHR 检索**（16）结合 **零样本检索+置信度过滤**；⑥ **数据裁剪**（17）从 **预训练层面** 提高质量；⑦ **反馈循环**（20）实现 **在线自我纠错**；⑧ **毒性 rabbit‑hole**（21）则是 **安全审计** 的新范式。

### 2.3 中文短文本匹配、Prompt 分类与金融政策检索

| 编号 | 任务 | 方法亮点 | 数据集/实验 | 结果摘要 |
|------|------|----------|--------------|----------|
| **[5] GLS‑CSC** | 中文短文本匹配（STM） | - 发现模型对 **编辑距离** 过度依赖<br>- **Gradually Learn Samples Containing Superficial Clue (GLS‑CSC)**：逐步增加含表层线索的样本进行重采样训练 | 在 **In‑Domain、Robustness、Out‑of‑Domain** 三类测试集上评估 | GLS‑CSC **显著提升** 鲁棒性与泛化，克服编辑距离的表层依赖。 |
| **[6] Manifold‑based Verbalizer Space Re‑embedding for Tuning‑free Prompt‑based Classification** | Prompt‑based 分类（无调参） | - **LLE‑INC**：局部线性嵌入 + 类内邻域约束，保留非线性流形结构<br>- 完全 **tuning‑free**，仅重嵌入 verbalizer | 在多模型（包括 **LLaMA‑7B/13B**）上对比自动 verbalizer 与手调方案 | 在 **不调参** 情况下已匹配自动 verbalizer，进一步调参可提升 **+3.2%**。 |
| **[14] CSPRD** | 金融政策检索（中文股票市场） | - 构建 **Chinese Stock Policy Retrieval Dataset**（700+ 经过专家标注的招股说明书段落 ↔ 10k+ 政策文档）<br>- 基准模型：词汇检索、句向量检索、Bi‑Encoder 微调 | 实验报告 **MRR@10=56.1%**、**NDCG@10=28.5%** 等指标，仍有提升空间 | 为金融领域 **密集检索** 提供了首批大规模、专业标注数据。 |

> **共性**：三篇均聚焦 **中文** 场景，侧重 **降低对表层特征的依赖**（编辑距离、词向量）或 **提升检索的结构化语义匹配**（CSPRD）。方法上分别从 **数据重采样**、**流形重嵌入**、**高质量标注数据集** 入手，展示了 **从数据、表示到评价全链路的改进**。

### 2.4 结构化知识、检索与多域科学文献

| 编号 | 任务 | 创新点 | 数据/实验 | 主要结论 |
|------|------|--------|------------|----------|
| **[4] NESTLE** | 法律语料的 **无代码统计分析** | - 用 **LLM + 内部端到端 IE 系统**，实现 **任意未预定义信息抽取**<br>- 只需 **4 条人工标注 + 192 条 LLM 标注** 即可训练 IE 模块 | 在 **15 项韩文判例 IE 任务** 与 **3 项 LexGLUE 法律文本分类** 上验证 | 达到 **GPT‑4 相当** 的性能，展示 **极低标注成本** 下的法律数据分析可行性。 |
| **[12] Encoding Multi‑Domain Scientific Papers by Ensembling Multiple CLS Tokens** | 科学文献向量化（主题分类、引用预测） | - **Multi2SPE**：让 **多个 CLS** 学习多样化聚合方式，再相加形成单一向量<br>- 只增加 **一次 BERT 前向** 计算 | 新建 **Multi‑SciDocs** 多域基准；在 **多域引用预测** 中误差下降 **最高 25%** | 证明 **多 CLS** 能在 **跨学科** 场景下显著提升表征能力，计算成本几乎不增。 |

> **趋势**：**结构化信息抽取+多向量聚合** 成为提升跨域检索与分析的关键手段，尤其在 **法律** 与 **科学文献** 两大高专业度领域。

### 2.5 语言认知模型与神经科学交叉

| 编号 | 研究目标 | 关键假设/模型 | 实验
