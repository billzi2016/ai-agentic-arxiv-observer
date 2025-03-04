# 2025-03-03 · cs.CL · Part 1/1

> 论文数：87 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑03‑03 cs.CL 日度研究动态报告**  
（共 87 篇论文，全部依据标题与摘要撰写，未加入任何未出现的信息）

---

## 1. 当日热点方向概览

| 方向 | 代表性议题 | 关键技术/方法 | 主要数据/评测 |
|------|-----------|--------------|----------------|
| 参数高效微调 & 模型压缩 | PEFT、LoRA、Deconvolution、稀疏注意、KV‑Cache 合并、模型剪枝 | LoRA、LoRA‑aware Router、Deconvolution‑in‑Subspace、WeightedKV、Neuron Semantic Attribution、Boolean‑aware Attention、Rotary‑Offset Feature | Llama‑2、Gemma‑2、Mini‑LLM、GPT‑4o、Claude‑3.5‑Sonnet、Open‑Source LLMs |
| 知识编辑、局部化与可解释性 | 细粒度神经级知识编辑、编辑局部性、权重合并、神经语义归因 | FiNE、Population‑Based Evolution、WeightedKV、Neuron Semantic Attribution、Superscopes | 多模态 LLM、Gemma/Google‑Gemini、Llama‑2、GPT‑4o |
| 多模态 & 多语言 LLM | 多模态推理、少数民族语言、音频对话、跨语言对齐、视觉空间推理 | Gemini、Phi‑4‑Mini/Multimodal、ReaderLM‑v2、MiLiC‑Eval、SWiLTra‑Bench、ONERULER、AdaptVis | ScienceQA、Switchboard、Tibetan/ Uyghur/ Kazakh/ Mongolian、Swiss 法律数据 |
| 检索增强生成 (RAG) 与检索效用评估 | Structured RAG、学习‑检索‑生成接口、旧知识干扰、检索质量度量 | SRAG、RED、SePer、HoH、ToolRet、Q‑NL Verifier、ASK‑TO‑ACT | Wikipedia、医学病例、Tool‑Corpus、LC‑QuAD 2.0 |
| 推理效率 & 自我改进 | Chain‑of‑Thought 压缩、Token Complexity、Self‑Improving Reasoner、采样‑Scaling、提示稳健性 | Token‑Complexity 框架、ST‑BoN、CatAttack、LAP、PIC、HoT、RetroAct、Self‑Evolution (GenDiE) | ScienceQA、Countdown、Math‑Problem、Open‑Domain QA、ASQA、ConFiQA |
| 健康/临床专用 LLM | 疾病检测、病理报告、因果树抽取、抑郁解释、语音障碍检测 | Gemini/LLama‑2/GPT‑4、Path‑llama3.1‑8B、Path‑GPT‑4o‑mini‑FT、RED、Causal Tree Extraction (CTE)、EALA、Speech‑Disorder Classification | 社交媒体、临床笔记、病理报告、日本病例库、YouTube Comment |
| 社会伦理、对齐 & 偏见 | 价值对齐、模型过信、政治语用、说服力、群体信念、日语安全、人格计算 | PEO、Overconfidence 评估、Presupposition 分析、Persuade‑Me‑If‑You‑Can、Mind‑the‑Belief‑Gap、Japanese‑LLM Safety、Personality Computing、Red‑Teaming | ScienceQA、Twitter、Telegram、日语社交语料、YouTube Comment |
| 新基准与评测框架 | 多语言长上下文、数据选择、评估鲁棒性、变体评估、代码生成、法律翻译 | MiLiC‑Eval、SWiLTra‑Bench、ONERULER、DOVE、HoH、ToolRet、CrowdSelect、Large‑Scale Instruction Data Selection | 24 K‑实例（少数民族）、180 K‑法律对、5 M‑指令数据、200 k‑Tool 检索 |
| 其他创新方法 | 线性化 LLM、样本混合、布尔注意、语义约束解码、超尺度特征放大、Hebbian 语言模型 | Liger、SampleMix、Boolean‑aware Attention、SEM‑CTRL、Superscopes、Hebbian Learning、Rotary Offset | Llama‑1‑8B、GPT‑4、Open‑Source LLM、Transformer‑based LLM |

> **整体趋势**：在**模型规模与算力压抑**的背景下，**参数高效微调、模型压缩与稀疏化**成为最热的技术突破；与此同时，**检索增强生成**、**知识编辑**以及**推理效率**的系统性研究不断深化；**多语言/多模态**的覆盖面继续拓展至少数民族语言和跨模态交互；**伦理安全、对齐、偏见**的评估方法与实证研究大量涌现，显示学术界对 LLM 社会影响的关注在加剧。

---

## 2. 参数高效微调、模型压缩与可解释性

### 2.1 共同点与研究动机  
- **目标**：在不显著增加算力的前提下，提升特定任务或跨任务的性能；  
- **方法**：在保持大模型主体不变的情况下，只调节少量参数（LoRA、Adapter、LoRA‑aware Router、Deconvolution、稀疏注意等），或对 KV‑Cache、网络结构进行压缩/合并；  
- **评估**：多数工作使用 **Llama‑2 / Gemma‑2 系列** 以及 **GPT‑4o、Claude‑3.5‑Sonnet** 作为基线，报告 **参数压缩率 8×~200×** 与 **精度/鲁棒性微升**。

### 2.2 代表性工作  

| 编号 | 论文标题 | 核心方法 | 关键实验/结果 |
|------|-----------|----------|----------------|
| **4** | *Beyond QA Pairs: Assessing Parameter‑Efficient Fine‑Tuning for Fact Embedding in LLMs* | 对 QA 对进行 **Factual / Conceptual** 分类后进行 **PEFT**（LoRA）微调；比较 **D‑RAG** 与 **D‑Naive** 合成数据生成方式 | 概念数据集微调优势显著；D‑Naive 超越 D‑RAG；在数据中心 1000‑样本任务上 Llama‑2‑7B‑PEFT 超越基线 |
| **28** | *Parameter‑Efficient Fine‑Tuning of Large Language Models via Deconvolution in Subspace* | **DCFT**：在子空间使用 **Deconvolution** 替代 LoRA 的 **rank‑1** 分解，可动态调整 **kernel size** | 参数量比 LoRA 低 8×，仍保持或提升性能（实验覆盖多任务） |
| **31** | *Rethinking Data: Towards Better Performing Domain‑Specific Small Language Models* | 改进 **数据结构化 → Chunk Retrieval → Chunk Re‑Ranker**；多模型 **参数 merging** | 小模型在多选 QA 上接近大模型表现，展示数据质量对小模型提升的关键性 |
| **36** | *SampleMix: A Sample‑wise Pre‑training Data Mixing Strategy* | **全局跨域质量‑多样性评估** → 样本层级混合，而非域层级权重 | 在多个下游任务上提升 1.4‑2.1× 收敛速度，表现优于传统域混合 |
| **62** | *Large‑Scale Data Selection for Instruction Tuning* | **RDS+**：基于 **weighted mean pooling** 的表示层选样，规模放大至 **5.8 M** 样本 | 在 7 项任务上始终优于随机抽样，且计算成本更低 |
| **66** | *CrowdSelect: Synthetic Instruction Data Selection with Multi‑LLM Wisdom* | **Multi‑LLM 评分 + 聚类** 生成 **CrowdSelect** 统一指标，保持 **多样性** | 在 Llama‑3.2‑3B‑Instruct 上提升 Arena‑Hard +4.81%，MT‑Bench +11.1% |
| **21** | *WeightedKV: Attention Scores Weighted Key‑Value Cache Merging for LLMs* | 只 **丢弃 keys**，通过 **attention‑score‑weighted** 将 values 合并至相邻 token | 在 4 大语言建模数据集上显著比仅裁剪 KV‑Cache 更好，内存占用降低 |
| **40** | *Revisiting Large Language Model Pruning using Neuron Semantic Attribution* | **Neuron Semantic Attribution** 学习每个 neuron 对应语义，放大对 **情感分类** 的影响 | 发现校准集对剪枝效果决定性；情感任务剪枝表现显著下降，提出解释性分析 |
| **57** | *Boolean‑aware Attention for Dense Retrieval* | **Boolean experts** + **gate** 基于查询中的 AND/OR/NOT 动态调节注意力 | 在布尔检索数据集上提升显著（对 BERT 的增强效果） |
| **65** | *Rotary Offset Features in Large Language Models* | 系统分析 **RoPE** 中的 **offset 特征**，给出 **频率‑角度** 边界 | 预测并验证在不同模型层次出现的大幅激活现象，为后续稀疏/合并提供理论依据 |
| **70** | *Analyzing the Safety of Japanese Large Language Models in Stereotype‑Triggering Prompts* | 大规模 **stereotype‑triggering** prompt 集（3 612 条）对日语 LLM 进行 **安全性评估** | Japanese‑native LLM **LLM‑jp** 拒答率最低，毒性生成最高，提示格式对输出影响显著 |
| **71** | *Adaptively profiling models with task elicitation* | **Task Elicitation**：自动生成数百自然语言任务以发现模型系统性失效 | 发现 Sonnet 3.
