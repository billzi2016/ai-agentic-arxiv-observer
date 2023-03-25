# 2023-03-24 · cs.CL · Part 1/1

> 论文数：22 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑03‑24 cs.CL 研究动态报告  
**（共 22 篇论文）**

---

## 一、热点概览  

| 方向 | 代表性论文 | 关键技术 / 数据 | 主要贡献 |
|------|-----------|----------------|----------|
| **大语言模型（LLM）在机器翻译与评价中的新探索** | 3、6、7 | ChatGPT、温度调节、Task‑Specific / Domain‑Specific Prompt、Error‑Analysis Prompt、$k$NN Prompting | 系统性分析 Prompt、温度与上下文对翻译性能的影响；提出 **EAPrompt** 与 **$k$NN Prompting** 实现更可靠的段级评估与扩展式 Few‑shot 推理。 |
| **零样本 / 少样本学习与自监督** | 4、5、13、16、22 | GPT‑2、BERT、Meta‑learning、稀疏专家模型、Prompt‑tuning | 从任务导向对话（P‑ToD）到开放域槽填（SCot）再到低资源摘要（SPEC）以及无监督关系抽取（PromptORE），展示 **无需标签或仅极少标签** 也能逼近甚至超越全监督基线。 |
| **医疗健康 NLP** | 2、14、19、21 | PubmedBERT、LLaMA、情感/道德特征、LLM‑PTM | 用 NLP 自动抽取放疗毒性（esophagitis）、构建医学对话模型 **ChatDoctor**、融合情感/道德特征的抑郁检测、LLM‑驱动的患者‑试验匹配数据增强。 |
| **会议口语理解与生成基准** | 9、10 | AliMeeting4MUG Corpus、五大任务（分段、摘要、标题、关键词、行动项） | 发布规模最大的中文会议语料 **AliMeeting4MUG**，并统一评测 **MUG** 基准，推动 SLP（Spoken‑Language Processing）在长时会议场景的系统研发。 |
| **文档结构、跨页语义重建** | 8 | HRDoc 数据集、双向多模态编码器 + Structure‑aware GRU 解码器 | 首个面向 **多页文档层次结构** 的任务，提供 2500 份 2M 语义单元标注，为 CV+NLP 跨模态文档理解打开新视野。 |
| **语言模型行为科学化** | 11 | 心理实验框架 | 提出 **Machine Psychology**，把实验心理学方法移植到 LLM 行为分析，以解释模型的“认知”现象。 |
| **社会偏见与伦理** | 15 | 推文语料、跨国比较 | 用 NLP 定量测量 **贫困‑犯罪关联偏见** 在 8 国英语推文中的差异，提示政策层面的公平风险。 |
| **其他任务** | 1、12、17、18、20 | 逻辑形式、改写检测、通俗摘要、交叉语言标注、知识图谱+语音交互 | 涉及语义解析基准细节（ReCOGS）、机器生成改写检测、跨领域摘要评测、IGT 基线、老年人新闻检索等。 |

---

## 二、核心方向深度解读  

### 1. 大语言模型在机器翻译（MT）与评估中的新方法  

| 论文 | 研究焦点 | 方法要点 | 实验发现 |
|------|----------|----------|----------|
| **3. Towards Making the Most of ChatGPT for Machine Translation** | 挖掘 ChatGPT 在 MT 中的潜力 | - 研究 **温度 (temperature)** 对翻译质量的影响；<br>- 设计 **Task‑Specific Prompt (TSP)** 与 **Domain‑Specific Prompt (DSP)** 两类简洁 Prompt。 | 低温 (≈0.2) 最佳；任务信息提示提升低资源、远语言对的表现；领域信息显著提升专业领域翻译；但对非英语中心语言仍会出现 **幻觉**（hallucination），Prompt 只能部分缓解。 |
| **6. Error Analysis Prompting Enables Human‑Like Translation Evaluation in Large Language Models** | 用 LLM 做机器翻译质量评价 | 提出 **Error‑Analysis Prompt (EAPrompt)**：结合 **Chain‑of‑Thought (CoT)** 与 **Error‑Analysis**，模拟 MQM（多维质量度量）评审流程，输出错误类型与严重度。 | 在 WMT22 Metrics 任务上，EAPrompt 在系统层与段落层均显著超越普通 Prompt；错误分类准确率高，错误数量分布与人工 MQM 极为相似，实现 **可解释且可靠的段级评估**。 |
| **7. $k$NN Prompting: Beyond‑Context Learning with Calibration‑Free Nearest Neighbor Inference** | 解决 In‑Context Learning (ICL) 的上下文长度与校准问题 | - 先用 LLM 生成 **实例嵌入**；<br>- 对测试实例采用 **最近邻检索** 决定预测；<br>- 完全 **无校准**，直接利用训练数据规模。 | 在 2‑shot 到 1024‑shot 范围内，性能随训练实例呈 **指数提升**；对 0.8B‑30B 各规模 LLM 均优于基于校准的 Few‑shot 方法；实现 **数据规模 ↔ 模型规模的平滑桥接**。 |

**综合评价**  
- **温度调节**、**任务/领域 Prompt**是直接提升生成质量的低成本手段；  
- **EAPrompt** 将评估从黑盒分数转向 **人类可解释的错误分析**，对 MT 社区的评估标准产生潜在冲击；  
- **$k$NN Prompting** 打破了上下文长度天花板，为 **大规模少样本学习** 提供了新范式。  

> **趋势**：从“让 LLM 更好地翻译”向“让 LLM 像人类一样评估翻译质量”转变，同时通过检索/邻近方法突破 ICL 的固有局限。

---

### 2. 零样本 / 少样本学习与自监督创新  

| 论文 | 任务 | 关键技术 | 结果亮点 |
|------|------|----------|----------|
| **4. Personalizing Task‑oriented Dialog Systems via Zero‑shot Generalizable Reward Function** (P‑ToD) | 任务导向对话个性化 | - GPT‑2 作为 backbone；<br>- **零样本可迁移奖励函数** 通过无监督 PPO 进行策略梯度优化；<br>- 少量标注可用于最后微调。 | 在 **personalized bAbI** 5 任务、180 种用户画像上，零标注情况下已超越所有已监督个性化模型；少量标注后接近 fully‑supervised GPT‑2 基线。 |
| **5. Toward Open‑domain Slot Filling via Self‑supervised Co‑training** (SCot) | 开放域槽填（Slot Filling） | 三阶段自监督共训练：① 产生互补伪标签；② 用 BERT 微调；③ **双向软标签互助** 迭代提升。 | 在 **SGD** 与 **MultiWoZ** 上分别提升 **45.57% / 37.56%**，已接近最强监督模型的表现。 |
| **13. SPEC: Summary Preference Decomposition for Low‑Resource Abstractive Summarization** | 低资源抽象摘要 | - **Meta‑learning** 将少样本学习过程从源语料迁移至目标；<br>- **内容‑偏好分解**：通过参数调制把内容信息与偏好信息分离；<br>- **自动偏好估计解码**。 | 在 6 大语料、10‑100 条训练样本条件下，ROUGE‑1/2/L 提升 **≈30%**（10 条）和 **≈26%**（100 条），显著突破传统迁移学习瓶颈。 |
| **16. Scaling Expert Language Models with Unsupervised Domain Discovery** | 稀疏专家语言模型 | - **文档聚类** 自动发现子域；<br>- 为每个子域训练独立 **expert LM**；<br>- 推理时 **稀疏集合** 组合。 | 与同等参数的 dense LM 相比，在多数据集与 few‑shot 任务上均获 **显著提升**；专家数量和训练数据规模均呈正相关，表明 **稀疏并行训练** 可显著降低通信开销。 |
| **22. PromptORE – Fully Unsupervised Relation Extraction** | 无监督关系抽取 | - **Prompt‑tuning** 用于产生关系句向量；<br>- **聚类** 自动发现关系类型；<br>- 自动估计聚类数目，免调参。 | 在 3 套通用/专业数据上，B³、V‑measure、ARI 均提升 **>40%**；聚类结果语义一致，逼近真实关系。 |

**共性**  
- **零标注/少标注** 通过 **伪标签、奖励函数或元学习** 进行自监督或自适应学习；  
- **模型结构** 多采用 **预训练语言模型（GPT‑2 / BERT）** 的微调或稀疏专家化；  
- **评估** 表明在 **开放域 / 多领域** 场景中，性能已接近或超过传统全监督基准。

**差异亮点**  
- **P‑ToD** 聚焦 **用户个性化**，创新在 **可迁移奖励函数**；  
- **SCot** 用 **双模型共训练** 实现 **互相纠错**，在槽填任务上突破 30%‑40% 的性能差距；  
- **SPEC** 通过 **偏好分解** 解决低资源摘要中的 “偏好偏倚” 问题；  
- **16** 通过 **自动文档聚类** 实现大规模稀疏专家训练，突破传统密集训练的通信瓶颈；  
- **PromptORE** 完全 **去超参数**，对 **开放域 RE** 提供了即插即用的解决方案。

> **趋势**：在 **数据稀缺** 场景下，**自监督共训练、元学习、稀疏专家** 成为主流手段；同时，**可迁移奖励、伪标签互助** 等技术正逐步取代对大规模手工标注的依赖。

---

### 3. 医疗健康领域的 NLP 应用  

| 论文 | 应用场景 | 方法与数据 | 关键成果 |
|------|----------|------------|----------|
| **2. Natural language processing to automatically extract the presence and severity of esophagitis in notes of patients undergoing radiotherapy** | 放疗患者的食管炎毒性抽取 | - Fine‑tune **PubmedBERT** 与统计模型；<br>- 三类任务（存在 / 重度 / 细粒度分级）；<br>- 使用 **银标注**（silver‑labeled）数据提升。 | 宏F1 **0.92 / 0.82 / 0.74**（内部胸部 RT 病例）；在食管癌外部数据上无需再调参即保持 **0.73 / 0.74 / 0.65**，证明 **跨域迁移** 有效。 |
| **14. ChatDoctor: A Medical Chat Model Fine‑Tuned on a Large Language Model Meta‑AI (LLaMA) Using Medical Domain Knowledge** | 医疗对话（患者‑医生） | - 在 **100k** 对话（匿名化）上继续预训练 LLaMA；<br>- 加入 **自检索机制**（检索 Wikipedia 与离线医学库）实现实时信息补全。 | 与原始 LLaMA/ChatGPT 相比，**医学问答准确率提升 ~20%**，并在真实患者对话中展现出更高的**诊疗可靠性**与**隐私安全**。 |
| **19. Depression detection in social media posts using affective and social norm features** | 社交媒体抑郁检测 | - 基础 **BERT** 编码；<br>- 融合 **情感特征**（情绪分类器输出）+**亵渎/道德特征**（使用 profanity、morality lexicon）；<br>- **注意力双向 GRU** 融合。 | 在 Reddit Pirina 与 RSDD 数据集上分别提升 **2.65%** 与 **6.73%** 的 F1，证明 **道德/亵渎特征** 对抑郁诊断有重要提示价值。 |
| **21. Large Language Models for Healthcare Data Augmentation: An Example on Patient‑Trial Matching** | 患者‑临床试验匹配 | - **LLM‑PTM**：隐私感知的数据增强框架，使用 LLM 生成匿名化、语义丰富的患者记录；<br>- 对齐 EHR 与 trial 标准。 | 匹配性能提升 **7.32%**，对新数据集的 **泛化提升 12.12%**；展示 LLM 在**数据增广**与 **跨系统语义对齐** 中的潜力。 |

**共性**  
- **大模型微调**（PubmedBERT、LLaMA）是提升专业医学语言理解的核心手段；  
- **跨域迁移**（银标注、无监督数据增广）使模型能够在 **缺少标注** 的真实临床环境中保持性能。  
- **特征融合**（情感、道德、检索）帮助捕捉医学文本中隐含的非语言信息。  

**不同之处**  
- **2** 侧重 **结构化毒性抽取**（CTCAE 级别），突出 **clinical note** 的实际应用；  
- **14** 通过 **实时检索** 打通 LLM 与外部医学知识库的闭环；  
- **19** 将 **社会心理特征** 引入医学 NLP，拓宽传统情感分析的边界；  
- **21** 探索 **隐私安全** 的生成式数据增广，提供了法律合规的技术路径。

> **趋势**：**医学专用大模型 + 检索/增广** 将成为实现 **高精度、可解释、合规** 医疗 NLP 的主流路线。

---

### 4. 会议口语理解及生成基准（MUG）

| 论文 | 内容概述 | 数据/任务 | 重要意义 |
|------|----------|-----------|----------|
| **9. Overview of the ICASSP 2023 General Meeting Understanding and Generation Challenge (MUG)** | 介绍 **MUG Challenge**，提出五大任务（话题分段、抽取式摘要、标题生成、关键短语抽取、行动项检测）。 | 基于 **AliMeeting4MUG Corpus**（大规模会议录音） | 为会议口语处理提供统一评测平台，推动 **SLP** 在真实会议场景的系统研发。 |
| **10. MUG: A General Meeting Understanding and Generation Benchmark** | 详细描述 **MUG** 基准及其 **654** 份中文会议（约 30 h）手工标注的全流程；提供 baseline 系统与评测指标。 | 同上 | 是截至 2023 年 **规模最大、标注最全** 的中文会议语料，对 **长文档/长对话** 的 SLP 研究提供了第一
