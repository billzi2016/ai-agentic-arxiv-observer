# 2025-02-19 · cs.CL · Part 1/1

> 论文数：103 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑02‑19 cs.CL 研究动态报告（共 103 篇论文）**  
*报告撰写者：arXiv 舆情分析师*  

---

## 1. 当日热点方向概览

| 序号 | 热点方向 | 代表论文（标题） | 主要动机 |
|------|----------|------------------|----------|
| 1 | **高效数据爬取与质量筛选** | *Craw4LLM*、*Is This Collection Worth My LLM’s Time?*、*GneissWeb*、*GneissWeb*、*GneissWeb* | 预训练语料质量直接决定 LLM 的下游表现；学界正探索“少爬多用”或“信息潜力评估”来降低爬取成本。 |
| 2 | **LLM 在认知、记忆与行为模拟中的应用** | *Event Segmentation Applications…*、*LLM should think and action as a human*、*ThinkGuard*、*RLTHF*、*LongPO*、*RLTHF* | 用 LLM 模拟人类感知、规划、记忆以及对人类偏好的对齐，推动 LLM 从“回答机器”向“认知体”转变。 |
| 3 | **精细文本编辑、可控生成与长度控制** | *FineEdit*、*MarkerGen*、*Task‑agnostic Prompt Compression*、*Multi‑aspect Controllable Generation*、*From Sub‑Ability Diagnosis…* | 传统生成侧重流畅度，缺乏结构化编辑或多属性约束；新方法通过专门数据集或分解子能力提升编辑精准度与多维约束能力。 |
| 4 | **检索增强生成 (RAG) 与事实一致性** | *RGAR*、*MCTS‑KBQA*、*OpenSearch‑SQL*、*STaR‑SQL*、*REFIND*、*UniKnow*、*DH‑RAG* | 在医学、知识库、SQL、跨模态等任务中加入检索环节，甚至让检索过程参与推理，以提升答案的事实可靠性。 |
| 5 | **Hallucination 检测、抑制与内部状态分析** | *Drowzee*、*PGMR*、*Detecting LLM Fact‑conflicting Hallucinations*、*SIFT*、*ThinkGuard*、*REFIND*、*What are Models Thinking about?*、*TRUST*（未列出但同类） | 通过后生成记忆检索、时间逻辑、内部前向状态切片、对抗模板等手段系统化定位并削弱幻觉。 |
| 6 | **多模态推理、验证与跨模态基准** | *MM‑Verify*、*StripCipher*、*GIMMICK*、*ProMedTS*、*MMTEB*、*LMEA*（未列出但同类） | 通过 Chain‑of‑Thought 验证、图结构合成、跨模态检索等，提高 LLM 在视觉‑语言、时间序列等综合任务上的表现。 |
| 7 | **安全对齐、守护与模板依赖** | *ThinkGuard*、*Prompting a Weighting Mechanism…*、*Efficient Safety Retrofitting…*、*Why Safeguarded Ships Run Aground?*、*Egida*、*D.Va* | 研究 LLM 在安全分类、重要性加权、DPO 细粒度对齐以及模板对安全行为的“锚定效应”。 |
| 8 | **长上下文推理、KV 缓存与高效推理** | *ActQKV*、*RocketKV*、*MuDAF*、*C2T*、*BeamLoRA*、*MaskPrune*、*EvoP*、*MoM*、*MoM*、*MoM* | 通过激活感知检索、稀疏 KV 压缩、稀疏注意力、混合记忆等方法，显著降低显存/算力需求，使 100k‑token 以上的推理成为常规。 |
| 9 | **新数据集与评测基准** | *TreeCut*、*SCALAR*、*MMTEB*、*PD‑QA*（未列出但同类）等 | 生成不可解数学题、学术引用推理、跨语言嵌入等，针对 LLM 的盲点构建专门评测，以驱动模型突破。 |
| 10| **低资源语言、跨语言扩展** | *BAREC*（阿拉伯可读性）、*Batayan*（菲律宾）、*DGDB*（荷兰偏见检测）、*DGDB*、*Instruction Tuning on Public Government…*（哈萨克斯坦） | 构建阿拉伯、菲律宾、哈萨克、荷兰等语言的标注资源，检验 LLM 在多语言、低资源场景的可迁移性。 |
| 11| **自监督自改进** | *Crescent*、*Self‑Improvement Paradox*、*LongPO*、*Drowzee*（亦属） | 完全无需外部标注，利用模型内部生成的合成数据提升推理或对齐能力，展示 LLM 自举的可行路径。 |

> **总体趋势**：2025 年二月的 cs.CL 版块聚焦在 *“让大模型更聪明、更可靠、更高效、而且更具社会价值”* 四大核心问题。数据层面强调 *质量优先* 与 *信息价值评估*；模型层面则在 **编辑/可控生成**、**检索‑增强**、**安全‑对齐** 与 **长上下文高效推理** 四条技术主线展开。与此同时，**跨语言** 与 **多模态** 方向的基准快速增多，为未来统一评测提供了统一标尺。

---

## 2. 代表性工作详细解读（按方向归类）

### 2.1 高效数据采集与信息价值评估  

| 编号 | 论文 | 核心贡献 | 方法特色 | 实验/数据 |
|------|------|----------|----------|-----------|
| 1 | **Craw4LLM: Efficient Web Crawling for LLM Pretraining** | 提出基于 **网页对 LLM 预训练影响度** 的优先级调度，实现仅爬取 21% URL 即可达到原始全量爬取的下游性能。 | 用 **LLM 影响分数** 替代传统的图连通性优先级；在 9 亿网页的商业搜索引擎索引上做大规模实验。 | 在同等计算预算下，Craw4LLM 预训练的模型在 GLUE、SuperGLUE 等下游基准上与全爬取模型持平。 |
| 50 | **Is This Collection Worth My LLM's Time?** | 开发 **信息潜力测评流水线**：先自动生成 MCQ，再用 LLM 分别在“使用”和“未使用”两种设置下答题，差值即信息增益。 | 不需要重新训练，只需 **少量 probe** 即可对任何文本集合进行价值估计。 | 在 5 套真实语料（PhD 手稿、威尼斯历史记录、Wikipedia 主题集合）上验证，成功筛选出高价值集合。 |
| 93 | **GneissWeb: Preparing High Quality Data for LLMs at Scale** | 构建 **10 T token** 大规模爬取语料，融合 **子串精确去重 + 多过滤器 ensemble**，在质量‑规模上领先开源数据集。 | 采用 **分片去重 + 质量过滤（语言模型困惑度、重复度、可读性）**，并提供 **开放代码 & 评估基准**。 | 在 11 项下游基准（包括 SQuAD、MMLU）上实现相较 FineWeb‑V1.1.0 **+2.73%** 的平均得分提升。 |

> **意义**：从“更多数据”转向 “更有价值的数据”，显著降低爬取、存储、清洗成本，且对模型性能提升贡献更可解释。

### 2.2 认知、记忆与人类行为模拟  

| 编号 | 论文 | 核心贡献 | 方法概览 | 关键实验 |
|------|------|----------|----------|----------|
| 2 | **Event Segmentation Applications in LLM‑enabled Automated Recall Assessments** | 将 **LLM 的聊天完成 + 文本嵌入** 用于自动 **事件边界检测** 与 **记忆回忆评估**，验证 LLM 能模仿人类分段一致性。 | 1）ChatGPT‑类模型进行事件分割；2）使用 sentence‑embedding 检测召回文本与分段的语义相似度。 | 与多人标注的真实分段对比，LLM‑分段一致性高于人际一致性；在记忆回顾任务上取得显著相关系数提升。 |
| 19 | **LLM should think and action as a human** | 为多轮对话设计 **“思考‑计划‑行动”** 循环：在每轮用户输入后，LLM 先生成 **思考链**（依据历史、记忆、知识），再输出工具调用或文本。 | 两阶段微调：① 收集思考‑行动示例（Bait‑Prompt）；② 用 **一致性奖励模型** 进行 RL‑HF 微调。 | 在多轮对话基准 Multi‑WoZ、ALFWorld 中错误率下降 30% 以上，计划完成率提升 22%。 |
| 10 | **RLTHF: Targeted Human Feedback for LLM Alignment** | 通过 **奖励分布检测硬样本**，只对 **6‑7%** 的样本请真人标注，实现几乎全有人类标注质量的对齐。 | 1）Reward‑Model 估计分布；2）挑选“难标注”样本进行人工校正；3）其余样本保留 LLM 自动标注。 | 在 HH‑RLHF、TL;DR 两套评测上，与全人工标注模型差距 < 1%；下游任务（摘要、情感分析）表现更佳。 |
| 68 | **LongPO: Short‑to‑Long Preference Optimization** | 让 **短上下文对齐** 的 LLM 通过 **自生成的长‑短对比偏好数据** 自动学习 **长上下文** 能力，并在 **KL 限制** 下保持短上下文性能。 | 生成长‑短对话对，使用 **KL‑约束** 防止短上下文遗忘；在 Mistral‑7B‑Instruct 上从 128K→512K 递增 Context。 | 在 LongBench、Multi‑Doc QA 中超越 GPT‑4‑128K，同时短上下文（Zero‑Shot）性能保持不降。 |
| 55 | **SCALAR: Scientific Citation‑based Live Assessment of Long‑context Academic Reasoning** | 创建 **学术引用驱动** 的长文推理基准，自动生成问题与引用填空，覆盖多难度层级。 | 利用论文引用网络生成 **多跳引用推理**，并提供 **动态更新** 防止数据污染。 | 在 LLaMA‑3、Gemini‑1 等模型上，最高执行准确率 55%（人类 > 90%），显示长文推理仍是瓶颈。 |

> **核心趋势**：LLM 正在向 **“具备思考/计划/记忆”** 的认知系统迈进；同时，**高效对齐**（RLTHF、LongPO）与 **评估框架**（SCALAR）同步发展，为实际应用提供更可靠的技术支撑。

### 2.3 精细编辑、可控与长度生成  

| 编号 | 论文 | 贡献概述 | 关键技术 | 评测结果 |
|------|------|----------|----------|----------|
| 3 | **FineEdit** | 建立 **InstrEditBench**（30k+ 结构化编辑任务）并针对 **代码、LaTeX、SQL、DB** 等领域训练专用编辑模型。 | 通过 **上下文感知指令微调**，实现单轮编辑准确率提升 10%‑40%（相对 Gemini、LLaMA‑3.2、Mistral‑7B）。 | 在真实多轮编辑场景（GitHub PR、维基编辑）中保持 85%+ 成功率。 |
| 6 | **Task‑agnostic Prompt Compression** | **无需问题或模板**，利用 **任务描述生成器 + RL** 自动压缩长提示。 | 通过 **句子‑级别相关性奖励** 训练 “任务描述器”，随后以 **相关度阈值** 删除冗余句子。 | 在 **LongBench** 与 **ZeroSCROLLS** 上大型模型（Huge）超越最先进压缩方法 3–5% 绝对分。 |
| 18 | **Towards Lightweight, Adaptive and Attribute‑Aware Multi‑Aspect Controllable Text Generation** | 通过 **动态参数调节**（不同属性对应不同 LoRA/Adapter）实现 **多属性同步控制**，克服单属性 LoRA 的信息冲突。 | **自适应网络** 根据属性标签激活子模块；采用 **多任务一致性训练**。 | 在 Multi‑Aspect 控制基准（属性包括情感、风格、长度等）上取得 **SOTA**，并在低资源数据下仅 0.2 B 参数即可超过全微调模型。 |
| 28 | **From Sub‑Ability Diagnosis to Human‑Aligned Generation: MARKERGEN** | 将 **长度可控生成** 拆解为 **子能力诊断 → 外部工具 + 动态标记** 三阶段框架。 | 1）使用外部程序生成 **长度指示标记**；2）三阶段（定位‑规划‑生成）提升对齐度。 | 在多模型、多长度需求实验中，BLEU、ROUGE 与 **长度误差** 均显著优于基线（如 Length‑Control‑LLM、ChatGPT）。 |
| 53 | **Adapting Large Language Models for Time Series Modeling via a Novel Parameter‑efficient Adaptation Method** | 将 **时间序列** 以 **线性 token 化** 映射到 LLM，使用 **动态 LoRA (D‑LoRA)** 按层挑选适配模块。 | **动态低秩** 每层自适应选择；与 **跨模态对齐**（时间‑文本）共同训练。 | 在 15 个公开时间序列基准（Electricity、Traffic）上超越 SOTA TSFormer、Informer，参数增长 < 3%。 |

> **共性**：所有工作都在 **“更少参数/更少标注”** 的约束下，实现 **结构化、属性化、长度化** 的生成控制；方法上多采用 **任务描述/标记**、**微调/LoRA** 以及 **强化学习** 的组合。

### 2.4 检索增强生成（R
