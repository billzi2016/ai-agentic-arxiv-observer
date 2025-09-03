# 2025-09-02 · cs.CL · Part 1/1

> 论文数：48 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑09‑02 cs.CL 研究动态报告  

**数据来源**：本日 arXiv cs.CL 类别共 48 篇论文（标题+摘要）。报告严格依据摘要内容撰写，未加入任何推断。  

---

## 一、热点方向概览  

| 热点方向 | 涉及篇目 | 关键问题 | 共同技术/思路 |
|----------|----------|----------|---------------|
| **医学/健康文本的 LLM 应用** | 1、2、5、15、21 | 如何在缺少标注、数据噪声大的真实临床/口述记录中，高效、可信地抽取、解释、评估医学信息？ | ① 将抽取任务转化为 **text‑generation + reasoning**（1） ② **弱监督 + 自动标注**（2） ③ 基于 **长序列病例** 的模型评估（5） ④ 专门的 **医学事实检查基准 FActBench**（15） ⑤ 将 **LLM‑Pre‑processing 与传统 Transformer Ensemble** 结合（21） |
| **LLM 评价与对齐（行为、规范、偏见）** | 10、23、24、41、44、12 | 传统静态基准覆盖不足、模型可能违背公开行为规范、出现种族/宗教/阶层偏见。 | ① **知识驱动、动态评测**（10） ② **外部标签定义的利用度**（23） ③ **行为规范自动审计**（24） ④ **上下文混合安全性（RW‑Steering）**（41） ⑤ **行为指纹（Behavioral Fingerprinting）**（44） ⑥ **宪法‑导向解码层**（12） |
| **提示工程、自动 Prompt 优化** | 9、14、29、33、34、43 | 如何让 LLM 在生成时兼顾**质量、创意、多样性**，并通过自动化手段提升 Prompt 效能？ | ① **对比式检索 + 反思推理**（9） ② **Avoidance Decoding**：对相似度加惩罚实现多分支故事多样化（14） ③ **Top‑H 解码**：熵约束的采样方式，兼顾创意与连贯（29） ④ **DARLING**：同时优化质量与语义多样性（33） ⑤ **文化问答共享任务**（34）提供针对性 Prompt 调优基准 ⑥ **VaccineRAG**：在 RAG 场景下使用 CoT 进行样本分辨（43） |
| **多模态检索‑增强生成（RAG）** | 11、43、45 | 文档中既有文本也有图像/语音，单模态检索难以利用全部信息。 | ① **Co‑Modality‑based RAG (CMRAG)** 用统一编码空间融合文本、图像（11） ② **VaccineRAG** 在 RAG 中加入 CoT 检查检索样本（43） ③ **Transformer‑LLM 双阶段** 语音识别后用 LLM 后处理（45） |
| **对比/结构化学习与生成** | 4、7、8、19、31、35 | 如何在**表示空间**加入结构信息或内部推理，使模型在少量标签或长文本上表现更佳？ | ① **StructCoh**：图‑增强对比学习，节点/图层次对齐（4） ② **Genetic Prompt**：把属性视作基因，用 LLM 实现交叉、突变（7） ③ **长度控制机制的机制分析**（8） ④ **隐式推理范式综述**（19） ⑤ **PACS**：把 RLVR 转为监督学习，实现隐式 actor‑critic（31） ⑥ **DrDiff**：动态专家调度 + 随机扩散，提升长文本生成效率（35） |
| **低资源语言、方言、跨语言迁移** | 6、13、27、30、34、39、32 | 资源匮乏导致识别、识别、ASR、NER、问答等任务性能不稳。 | ① **NADI‑2025** 系列方言识别、辨识、加标（6） ② **Meta‑Pretraining + MAML** 为菲律宾低资源语言提供快速 zero‑shot NER（13） ③ **L3Cube‑IndicHeadline‑ID** 为 10 种印度低资源语言提供标题匹配基准（27） ④ **代码混合 NER** 对比专门代码混合模型与通用多语言模型（30） ⑤ **PalmX‑2025** 用阿拉伯/伊斯兰文化 MCQ 检测文化模型能力（34） ⑥ **A‑SEA3L‑QA** 自进化流程生成阿拉伯长文 QA（39） ⑦ **Flavors of Moonshine** 极小单语 ASR 模型，专注 6 种低资源语言（32） |
| **强化学习 / RL‑based 训练改进** | 18、31、33、35、42、43 | 对 LLM 进行高效策略学习，解决梯度稀疏、样本利用率低等问题。 | ① **DCPO**：动态 clipping + 平滑 advantage（18） ② **PACS**：把 RLVR 重新包装成监督学习（31） ③ **DARLING**：在 RL 中加入多样性奖励（33） ④ **DrDiff**：在扩散生成中引入动态专家调度（35） ⑤ **GRAPE**：对已有 RL 方法进行系统化梳理并提出通用扩展（42） ⑥ **Partial‑GRPO** 对 RAG 中 CoT 长序列进行细粒度奖励建模（43） |
| **偏见、伦理与安全** | 12、37、48 | 对模型输出中的 **社会偏见**、**情感安全**、**种族/性别刻板印象** 进行检测与缓解。 | ① **AMBEDKAR**：宪法‑感知解码层，降低 caste/宗教偏见（12） ② **Clustering Discourses**：揭示 LLM 生成的关于黑人/白人女性的隐蔽种族偏见（37） ③ **情感安全分类**：研究不同规模 LLM 在安全分类上的标度行为（48） |

> **科普说明**  
> - **LLM（大语言模型）**：具备海量文本预训练能力的神经网络，能够完成文本生成、理解、推理等任务。  
> - **RAG（检索增强生成）**：先从外部文献或知识库检索相关片段，再将检索结果和查询一起喂入 LLM，提升答案事实性。  
> - **RLVR（可验证奖励强化学习）**：为 LLM 设计可验证的奖励信号，让模型在生成时遵循“对错可验证”的目标。  

---

## 二、代表性工作深度解读  

### 1. 医疗信息抽取与评估  
- **[1] Extracting OPQRST in EHRs using LLMs with Reasoning**  
  - 将传统的序列标注任务 **转化为文本生成**，让模型在生成 OPQRST（Onset, Provocation, Quality, …）时输出 **推理步骤**，提升可解释性。  
  - 提出 **改进的 NER 评估指标**：在传统精确匹配之外加入 **BERT Score** 计量语义相似度，解决医学文本生成的评估难题。  

- **[2] Weakly Supervised Medical Entity Extraction and Linking for Chief Complaints**  
  - 采用 **split‑and‑match** 自动生成弱标注（实体 span + 类别）于 120 万条去标识化的 chief complaint 记录。  
  - 基于弱标注训练 **BERT‑based** 实体定位与本体链接模型，**无需人工标注** 即获得领先于已有方法的性能。  

- **[5] DeepSeek performs better than other Large Language Models in Dental Cases**  
  - 选取 34 例牙周病例（258 Q‑A 对），对 **GPT‑4o、Gemini‑Flash、Copilot、DeepSeek‑V3** 进行 **开放式临床任务** 的自动与专家评估。  
  - **DeepSeek‑V3** 在 **Faithfulness（0.528）** 与 **专家评级（4.5/5）** 上均领先，证明其在 **纵向病例叙事** 上的优势。  

- **[15] FActBench**  
  - 构建 **四大生成任务 + 六个 SOTA LLM**（医学领域） 的事实性基准，使用 **Chain‑of‑Thought** 与 **NLI** 两类 **Fact‑checking** 方法。  
  - 通过 **Unanimous Voting** 的综合得分实现与 **Domain Expert Evaluation** 最高相关性，为医学 LLM 评估提供统一框架。  

- **[21] An Ensemble Classification Approach in a Multi‑Layered LLM Framework for Disease Prediction**  
  - 将 **LLAMA‑3、GPT‑3.5** 与 **Transformer（CAMeLBERT、AraBERT、AsafayaBERT）** 结合，先对阿拉伯社交医疗文本进行 **摘要/精炼/NER** 预处理，再进行 **多数投票** 集成。  
  - 在阿拉伯语疾病分类任务上实现 **80.56%** 的最高准确率，首次把 **LLM‑based预处理** 与 **传统 Arabic Transformer** 融合。  

### 2. LLM 评价与对齐的创新框架  
- **[10] JudgeAgent**  
  - 基于 **LLM‑agent** 与 **上下文图** （Context Graph）实现 **知识‑驱动、动态的问答生成** 与 **难度自适应多轮访谈**。  
  - 通过 **系统化遍历知识结构** 生成问题，同时采用 **难度自适应** 机制避免数据污染，实现更 **全面、动态** 的评估。  

- **[23] Do LLMs Adhere to Label Definitions?**  
  - 设计四类 **标签定义**（专家、LLM 生成、扰动、交换），在 **解释型基准** 上对比 **模型内部** 与 **外部** 知识使用情况。  
  - 发现 **通用任务** 中模型倾向于使用内部知识，而 **领域特定任务** 更依赖外部定义，提示 **显式定义并非万能**。  

- **[24] SpecEval**  
  - 自动解析 **行为规范（behavioral statements）** → **生成针对性 Prompt** → **模型自身评审** 的三向一致性评估。  
  - 在 **16 款模型**（6 家提供商）上检测到 **最高 20%** 的行为不一致，首次提供 **系统化审计** 结果。  

- **[41] Context Engineering for Trustworthiness: Rescorla Wagner Steering**  
  - 通过 **Poisoned Context Testbed** 揭示 LLM 对 **少量不当信息** 的敏感放大效应。  
  - 基于 **Rescorla‑Wagner（RW）模型** 设计算法 **RW‑Steering**，在两阶段微调后，使模型对不良上下文的采纳率下降 **39.8%**。  

- **[44] Behavioral Fingerprinting of LLMs**  
  - 采用 **Diagnostic Prompt Suite** 与 **LLM‑as‑judge** 生成 **行为指纹**，发现 **思维风格（如 ISTJ/ESTJ）** 与 **开发者对齐策略** 密切相关，而非模型规模。  

- **[12] AMBEDKAR**  
  - 在 **推理阶段** 插入 **Constitution‑Aware Decoding Layer**，利用 **Speculative Decoding** 让小模型产生候选，**大模型（宪法引导）** 负责验证，形成 **“公平‑通过‑投机”** 双层结构。  
  - 实验显示 **偏见降低 26.41%**（种姓/宗教），且 **无需模型参数更新**，提升部署灵活性。  

### 3. 自动 Prompt 优化与生成多样性  
- **[9] Contrastive Reasoning Prompt Optimization (CRPO)**  
  - 检索 **HelpSteer2** 中 **高 / 中 / 低质量** Prompt‑Response 对，利用 **层级对比推理** 与 **多维度对比**，让 LLM “思考为何好”。  
  - 在 **HelpSteer2** 基准上显著超越直接微调与常规 Prompt 优化方法。  

- **[14] Avoidance Decoding**  
  - 在解码阶段对 **已生成的多条候选** 计算 **概念层面** 与 **叙事层面** 相似度并施加惩罚，促进 **多分支故事** 的多样化。  
  - 相比基线提升 **2.6×** 多样性、重复率下降 **30%**，且激活 **更多神经元**，展示模型内部“创造力”被有效调动。  

- **[29] Top‑H Decoding**  
  - 将 **熵约束最小散度** 与 **质量最大化** 等价转化为 **NP‑hard** 的 **ECMM**，提出 **贪婪求解** 的 **Top‑H** 算法。  
  - 在 **创意写作基准** 提升 **25.63%**，在 **GPQA/GSM8K/MT‑Bench** 仍保持 **高可靠性**。  

- **[33] DARLING**  
  - 在 **RL** 中加入 **多样性奖励**（基于学习的分区函数），与质量奖励共同优化。  
  - 在 **指令遵循**、**创意写作**、**数学竞赛** 三类任务上均实现 **质量+多样性双提升**。  

- **[34] PalmX 2025**（共享任务）  
  - 首次提供 **阿拉伯/伊斯兰文化 MCQ** 基准，显示 **任务特定微调** 能显著提升 LLM 对低资源文化知识的掌握（最高准确率 84.22%）。  

### 4. 多模态 RAG 与协同检索  
- **[11] CMRAG**  
  - **Unified Encoding Model (UEM)** 将 **查询、文本、图像** 投射到同一向量空间； **Unified Co‑Modality‑informed Retrieval (UCMR)** 用 **统计归一化** 融合跨模态相似度。  
  - 在 **VDQA** 基准实现跨模态检索与生成的显著提升。  

- **[43] VaccineRAG**  
  - 构建 **CoT‑驱动的 RAG** 数据集，要求模型先对每个检索样本给出 **思考链** 再给出答案。  
  - 通过 **Partial‑GRPO** 对 **长序列 CoT** 进行细粒度奖励，显著提升模型在 **噪声/误检样本** 环境下的鲁棒性。  

- **[45] Dual‑Stage Transformer‑LLM for Silent Speech**  
  - 先用 **Transformer** 捕获完整语音上下文，再用 **LLM** 做后处理，纠正 **语义不一致**，实现 **WER** 降低 **16% 相对 / 6% 绝对**。  

### 5. 结构化/对比学习与隐式推理  
- **[4] StructCoh**  
  - 双图编码器（**依存句法图 + 主题模型图**）+ **Graph Isomorphism Networks**，配合 **层次对比学习**（节点‑层、图‑层），在 **法律文本匹配** 与 **抄袭检测** 上实现 **+6.2%** F1。  

- **[7] Genetic Prompt**  
  - 把 **文本属性** 视作
