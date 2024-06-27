# 2024-06-26 · cs.CL · Part 1/1

> 论文数：76 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑06‑26 cs.CL 论文动态报告  
**共 76 篇**（第 1/1 部分）  

> 本报告仅依据各篇摘要撰写，未对未出现的信息进行猜测。专有名词、模型/数据集、方法名称全部保留英文原词。为帮助非专业读者理解，尽量使用通俗语言解释核心贡献、技术要点、实验设置与结果，并在每个主题下先给出共性概览，再逐篇指出差异与亮点。  

---

## Ⅰ. 热点方向概览

| 主题 | 关联篇数 | 关键技术关键词 |
|------|----------|----------------|
| **1. 医疗/高风险决策的神经符号推理** | 1, 5, 6, 7, 8, 16 | neuro‑symbolic, knowledge‑conditioned LLM, Retrieval‑Augmented Generation (RAG), LoRA fine‑tuning, clinical text extraction |
| **2. 生成式 AI 安全、对抗与审计** | 3, 20, 54, 56, 71 | disinformation detection, indirect jailbreak, safety moderation, red‑teaming, jailbreak taxonomy |
| **3. 多模态长上下文推理与加速** | 15, 25, 30, 27, 31, 73, 59, 41 | multimodal KV‑cache, speculative decoding, long‑context memory, Mixture‑of‑Experts (MoE), image‑text alignment |
| **4. 低资源/跨语言/多语言对齐** | 2, 14, 33, 37, 69, 65 | explicit diversity in QAG, multilingual KG completion, zero‑shot prompt classification, Romanian LLMs, Nigerian Pidgin IDRC, global‑local alignment |
| **5. 参数高效微调 / 记忆‑优化** | 4, 9, 39, 40, 41, 45, 46, 47, 48, 49, 52, 57, 58, 60, 61, 62, 63, 64, 66, 68, 70, 71, 72, 74, 75, 76 | limited teacher supervision, AdaZeta, hierarchical context pruning, data pruning, prompt‑based evaluation, symbolic learning, compositional concepts |
| **6. 评价、生成质量与知识一致性** | 10, 23, 55, 57, 67, 68, 70, 71, 72, 78… (本批次仅前 76 篇) | vRAG‑Eval, implicit retrieval robustness, error‑driven ICL, explanation moves, re‑ranking pre‑filter, logical syllogism |

以下章节将围绕上述主题展开，先给出共性洞察，再逐篇详述每篇论文的创新点、实验对象与结果。

---

## Ⅱ. 代表性工作与细分解读

### 1. 医疗/高风险决策的神经符号推理

| 论文 | 关键贡献 | 方法特点 | 实验/评估 |
|------|----------|----------|-----------|
| **[1] Multi‑step Inference over Unstructured Data** | 提出 **Cora**：融合细调 LLM 的知识抽取与强符号推理引擎，实现多步、逻辑一致的高风险任务（医学、法律、金融） | Neuro‑symbolic 平台：① LLM 负责文本抽取并对齐至形式化事实；② 符号引擎负责规划、约束求解；③ 交互式迭代使系统可在复杂推理路径上自我校正 | 与公开的 LLM 与 RAG 基线对比，Cora 在准确率、完整性与逻辑一致性上显著领先（具体数值在论文中未给出） |
| **[5] Automated Clinical Data Extraction with Knowledge‑Conditioned LLMs** | 首次在 **in‑context learning (ICL)** 框架中引入 **retriever‑grader 双向机制**，实现肺部影像报告中关键字段（size、margin、solidity）的抽取 | ① 检索内部/外部知识库；② 通过 grader 评估检索到的规则的真实性与帮助性；③ 迭代更新知识库 | 在专家标注的 Test 集上 F1 提升 **12.9%**，优于所有已有 ICL 方法 |
| **[6] LLMs for Doctors: Leveraging Medical LLMs to Assist Doctors, Not Replace Them** | 构建 **DoctorFLAN**（92k 中英医药 Q&A）并提供两套评估基准 **DoctorFLAN‑test**（550 单轮）和 **DotaBench**（74 多轮） | 通过两阶段调研捕捉医生真实需求，用数据驱动模型适配医师工作流 | 结果显示开放模型仍难直接胜任医疗助理任务，但在 DoctorFLAN 数据上可提升显著性能，证明数据驱动的“协助型”方向可行 |
| **[7] PharmaGPT** | 训练 **13B / 70B** 两个专注 **生物医药 & 化学** 领域的 LLM，语料专为药学、化学术语构建 | 相比通用模型，仅 1/10 参数量即可在 NAPLEX 等药学基准上实现 **显著超越** | 为药企与科研机构提供“轻量化、精准”语言模型的落地路径 |
| **[8] Improving Entity Recognition Using Ensembles of Deep Learning and Fine‑tuned LLMs** | 面向 **COVID‑19 疫苗不良事件 (AE)** 抽取的 **多模型集成**：RNN、BioBERT + 多个 LLM（GPT‑2/‑3.5/‑4、Llama‑2） | 实验使用 VAERS、Twitter、Reddit 三大来源；分别抽取 “vaccine / shot / ae” 三类实体 | 集成模型在严格 F1 上分别达到 **0.878 / 0.930 / 0.925**，整体 micro‑F1 **0.903**，显著优于单一模型 |
| **[16] Shimo Lab at “Discharge Me!”** | 基于 **ClinicalT5‑large** 的 LoRA 微调，实现 **出院摘要**（Brief Hospital Course + Discharge Instructions）自动生成 | 采用 **prompt‑driven concatenation** 将 EHR 各段落拼接，并加入解释性提示词提升模型对章节意图的感知 | 在官方测试集上 **ROUGE‑1 = 0.394**，与顶级系统持平 |

> **共性**：均围绕 **医学文本的结构化/抽取** 或 **高风险决策** 展开，核心思路是 **让 LLM 具备外部知识约束**（检索、知识库或符号推理）来抑制幻觉并提升专业准确性。  
> **差异**：① Cora 采用完整的符号推理系统，偏向 **推理规划**；② 5/6/7 更侧重 **数据/模型规模** 与 **行业专化**；③ 8 通过 **模型集成** 把深度学习与 LLM 优势融合；④ 16 使用 **LoRA** 进行轻量微调，兼顾部署成本。

---

### 2. 生成式 AI 安全、对抗与审计

| 论文 | 关键贡献 | 方法亮点 | 实验与结果 |
|------|----------|----------|------------|
| **[3] Catching Chameleons: Detecting Evolving Disinformation Generated using Large Language Models** | 首次系统化 **“演化的 LLM‑生成假信息”** 检测任务，指出单模型难以应对不断迭代的生成器 | **DELD**：① 结合 PLM 通用事实检查能力；② 并行学习各 LLM 的生成特征（特征向量拼接）；③ 引入 **soft‑prompt** 注入模型特定知识以缓解标签稀缺 | 在多代 LLM 生成的假信息序列上显著超越 SOTA，且可解析不同 LLM 的生成模式 |
| **[20] Poisoned LangChain** | 提出 **间接 jailbreak**：利用 **被投毒的检索库**（Poisoned KB）诱导 RAG‑增强的 LLM 输出违禁内容 | 基于 LangChain 框架实现，攻击面扩展至 **检索组件** 而非仅 Prompt | 在 6 种 LLM 与 3 类 jailbreak 场景下成功率分别为 **88.56% / 79.04% / 82.69%** |
| **[54] WildGuard** | 开源 **三合一安全审查工具**：① 提示恶意意图检测；② 回答安全风险识别；③ 模型拒绝率评估 | 训练 **WildGuardMix**（92k 标注样本）覆盖 13 类风险；对比 10+ 开源模型，**最高提升 26.4%**（拒绝检测） | 在 10+ 公共基准和内部测试上逼近 **GPT‑4**，成功把 jailbreak 成功率从 79.8% 降至 **2.4%** |
| **[56] WildTeaming** | 大规模 **红队框架**：从真实用户对话中挖掘 **5.7k** 独特 jailbreak 策略，构造 **WildJailbreak**（262k 样本） | 通过 **策略组合** 与 **对抗样本生成** 获得 **4.6×** 多样性和成功率提升 | 实验表明在训练时引入 WildJailbreak 可实现 **安全性提升 + 低拒绝率**，并保持模型通用能力 |
| **[71] JailbreakZoo** | 综述类 **全景调研**，系统归纳 **7 大 jailbreak 类型** 与对应防御手段，提供公开网站与基准 | 通过文献梳理、分类树与未来研究路线图 | 为社区提供统一的 **攻击/防御语义框架**，促进后续安全基准统一化 |

> **共性**：集中在 **LLM 生成内容的可信度与安全性**，从 **检测**（3）到 **攻击**（20、56）再到 **防御系统**（54、71），形成完整的攻防闭环。  
> **创新点**：① 将 **检索组件**（RAG）纳入攻击面，突破传统 Prompt‑only jailbreak 的局限；② 引入 **软提示（soft prompt）** 与 **大规模红队数据**，实现对 **标签稀缺** 的突破性解决方案；③ 调研成果为后续 **安全基准规范** 奠定基础。

---

### 3. 多模态长上下文推理与加速

| 论文 | 任务/场景 | 关键技术 |
|------|-----------|----------|
| **[15] LLM‑Driven Multimodal Opinion Expression Identification** | 将 **文本 + 语音** 作为输入，识别情感化的 **Opinion Expression**（OEI） | 构建 **CI‑MOEI**（通过 TTS 扩增 MPQA）并提出 **STOEI**：LLM + 双模态特征的生成式框架 | 在 CMU‑MOSEI 与 IEMOCAP 上提升 **9.20%**，刷新 SOTA |
| **[25] LOOK‑M** | 解决 **多模态 LLM** 在 **长上下文 KV‑cache** 中的显存/时延瓶颈 | 观察到 **文本注意力占优**，提出 **text‑prior 压缩** + **KV‑pair 合并**，实现 **80%** 缓存削减、**1.5×** 解码加速 | 在多任务长上下文基准上保持或提升性能 |
| **[30] SEED** | 推理树（思考路径）构建的 **推测式解码**（speculative decoding） | **Scheduled speculative execution**：在草稿模型与正式模型之间循环调度，兼顾 GPU 内存与吞吐 | 在 3 大推理数据集上实现 **显著加速**（细节见论文） |
| **[27] UIO‑LLMs** | 将 **长文本** 视作 **记忆‑增强 Transformer**，实现 **100K token** 上下文（仅 2% 参数增量） | 将模型视作 **全连接 RNN**，使用 **TBPTT** 与 **增量优化** 消除梯度偏差 | 在 Llama2‑7B‑chat 上验证上下文窗口扩展效果 |
| **[31] A Closer Look into Mixture‑of‑Experts in Large Language Models** | 深度剖析 **MoE** 结构内部行为 | 1）神经元表现细粒度专家化；2）router 更倾向激活输出范数大的专家；3）层级上专家多样性随深度增长 | 提出 **router 设计、专家分配** 的实用建议 |
| **[73] MATE** | 连接 **图像 ↔ 长文本**（文档级） | 用 LLM‑基 **文本编码器** 替换 VLM 文本头，加入 **投影层** 进行多阶段对齐 | 在新建的 **长文本检索基准** 上显著提升跨模态对齐 |
| **[59] CharXiv** | 评估 **多模态 LLM** 对 **复杂图表** 的理解能力 | 2,323 真实学术图表 + 手工问题集；区分 **描述** 与 **推理** 两类问答 | GPT‑4o 最高 **47.1%** 正确率，最强开源模型 **29.2%**；人类 **80.5%**，凸显显著差距 |
| **[41] S3** | 简单高效的 **多模态对话** 基线 | 基于 **强 LLM + 预训练图像/音频编码器 + 投影层**；利用 **小规模多模态混合数据** 训练 |
