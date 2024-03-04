# 2024-03-03 · cs.CL · Part 1/1

> 论文数：22 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2024‑03‑03 cs.CL（计算语言学）每日研究动态报告  
**共计 22 篇论文**，覆盖 **跨语言检索、视觉‑语言多模态、知识图谱问答、长尾/低频知识、模型幻觉与稳健性、可解释性评估、领域特化以及对话记忆** 等多个热点方向。下面按主题对本日论文进行系统梳理，并给出每篇工作的核心贡献、技术要点、实验对象以及对未来研究的可能影响。

---

### Ⅰ. 跨语言 & 多模态检索 / 推理  
#### 1）**Improving Cross‑lingual Representation for Semantic Retrieval with Code‑switching**  
- **任务**：跨语言语义检索（Semantic Retrieval）以及语义相似度（STS）任务。  
- **创新**：首次在跨语言 SR 场景中引入 **code‑switching**（在同一输入中混合两种语言）并在此基础上进行 **code‑switched continual pre‑training**。相当于让模型在预训练阶段就感知到“检索”任务的语言交叉特征，而不是仅靠下游微调。  
- **实验**：在 3 个企业业务语料库 + 4 个公开数据集（覆盖 20+ 语言）上均显著超越 SOTA，说明代码切换预训练对跨语言检索的普适效益。  

#### 2）**Quantity Matters: Towards Assessing and Mitigating Number Hallucination in Large Vision‑Language Models**  
- **任务**：评估并削减 **数目幻觉**（模型错误计数物体数量）的现象。  
- **方法**：构建两类评测任务（计数‑准确度与计数‑一致性），系统量化公开开源大规模 V‑LLM 的数目幻觉严重程度。随后提出 **一致性提升的训练策略**（在训练中强制内部/外部计数一致），实现约 **8 %** 的性能提升。  
- **意义**：为 V‑LLM 在实际业务（如电商图像计数）中提供了可量化、可改进的基准。  

#### 3）**What Is Missing in Multilingual Visual Reasoning and How to Fix It**  
- **任务**：多语言多模态视觉推理（Visual Reasoning）零样本评测。  
- **发现**：开放模型在该任务上明显落后于 GPT‑4V；性能瓶颈归结为 **多语言、复杂推理、跨模态** 三大因素。  
- **干预措施**：  
  1. **Translate‑test**：先把非英文题目翻译成英文，再交给单语言模型。  
  2. **Visual programming**：将复杂推理拆解为一系列可视化子任务。  
  3. **Caption‑based fusion**：利用图像描述（image caption）弥补视觉信息缺失。  
- **效果**：在零样本设置下，LLaVA‑v1.5‑13B、LLaVA‑v1.6‑34B、Qwen‑VL 均分别提升 **13.4 %、20.3 %、16.7 %**，并对 GPT‑4V 也有轻微增益。  

#### 4）**Answerability in Retrieval‑Augmented Open‑Domain Question Answering**  
- **任务**：ODQA 中检索段落的 **可回答性判别**（识别完全不相关或信息不足的检索结果）。  
- **问题发现**：传统通过随机负例构建的训练方式无法应对“语义相似但不包含答案”的负例，导致准确率从 **98 %→1 %** 的巨大跌落。  
- **解决方案**：利用 **SQuAD 2.0** 中的不可回答对（unanswerable pairs）做负例训练，几乎实现 **≈100 %** 的判别准确率。  

#### 5）**Towards Comprehensive Vietnamese Retrieval‑Augmented Generation and Large Language Models**  
- **贡献**：公开 **Vietnamese RAG** 与 **Vietnamese LLM** 的数据集与模型，填补了越南语在检索增强生成方面的资源空白，为后续跨语言 RAG 研究提供了基准。  

> **趋势概括**：跨语言检索正从**单纯语言对齐**转向**任务感知的预训练**（如 code‑switching），而多模态检索则通过**翻译‑分解‑描述**三重手段缓解语言与模态的双重鸿沟；同时，**可回答性判别**与**数目幻觉**的细粒度评估正成为评估体系的必备组件。

---

### Ⅱ. 知识图谱问答（KGQA）与常识推理  
#### 1）**Right for Right Reasons: Large Language Models for Verifiable Commonsense Knowledge Graph Question Answering**  
- **任务**：在 **KGQA** 中加入 **commonsense** 推理，并要求每一步都可追溯至 KG 三元组。  
- **方法**：提出 **R3（Right for Right Reasons）** 框架：先从 LLM 中抽取隐式常识公理（intrinsic commonsense），再将每一步事实推理 **显式 grounding** 到 KG triples。  
- **实验**：在 **question answering、claim verification、preference matching** 三大任务上均显著压制幻觉，提升准确率并提供可验证的推理路径。  

#### 2）**CR‑LT‑KGQA: A Knowledge Graph Question Answering Dataset Requiring Commonsense Reasoning and Long‑Tail Knowledge**  
- **贡献**：构建首个 **Commonsense + Long‑Tail** 双重挑战的 KGQA 数据集（CR‑LT‑KGQA），基于 **StrategyQA** 与 **CREAK** 扩展至 Wikidata。提供 **question answering** 与 **claim verification** 两个子任务。  
- **发现**：现有 KGQA 方法（缺乏常识推理）在该数据集上几乎失效，LLM 在长尾实体上出现高比例幻觉，突显该数据集的 **挑战性** 与 **研究价值**。  

#### 3）**Fine Tuning vs. Retrieval Augmented Generation for Less Popular Knowledge**  
- **任务**：比较 **Fine‑Tuning（FT）** 与 **RAG** 在提升模型对 **低频/长尾实体** 的掌握能力。  
- **实验**：12 种不同规模/类型的 LM，在多种 FT、数据增强、检索模型组合下评测。结论：  
  - **FT** 对整体实体都有提升，但 **RAG** 在最不常见的事实上优势更大。  
  - 检索质量和数据增强是两者成功的关键因素。  
- **新方法**：提出 **Stimulus RAG**，通过改进检索与刺激生成（stimulus）直接抵消 FT 所需的大规模标注与训练成本。  

> **趋势概括**：KGQA 正从“单纯事实抽取”向 **常识+长尾** 的复合推理迈进；**可验证推理**（R3）与 **专门的长尾数据集**（CR‑LT‑KGQA）为行业提供了标准化评测平台；在提升低频知识掌握方面，**检索增强**的效率已超过传统微调，未来可能成为主流方案。  

---

### Ⅲ. 长尾/低频知识的获取与评估  
#### 1）**Automatic Question‑Answer Generation for Long‑Tail Knowledge**  
- **任务**：自动生成针对 **长尾实体**（tail entities）的 QA 数据集，以弥补真实标注的稀缺。  
- **方法**：利用 LLM 自动生成问答对，并在生成过程中引入 **Wikipedia** 与 **Wikidata** 等外部资源作对齐。随后对生成数据进行质量评估，发现外部知识的加入显著提升 LLM 对长尾实体的回答准确度。  

#### 2）**KorMedMCQA: Multi‑Choice Question Answering Benchmark for Korean Healthcare Professional Licensing Examinations**  
- **贡献**：发布首个 **韩语医学多选题** 基准，覆盖 7,469 题，来自 2012‑2024 年国家执业考试。  
- **评测**：59 种 LLM（包括多语言模型、韩语专用模型、临床微调模型）在 **CoT**（Chain‑of‑Thought）提示下最高提升 **4.5 %**。  
- **重要发现**：在 **MedQA（美式）** 与 **KorMedMCQA** 之间的相关性极低，说明不同语言/地区的医学知识场景差异显著，急需本土化评测资源。  

#### 3）**Fine Tuning vs. Retrieval Augmented Generation…**（已在上一节详述）  

> **趋势概括**：长尾实体的学习正从 **手工标注** 向 **大语言模型自动生成** 转变，同时 **检索增强** 成为提升低频知识表现的关键手段；语言/地区差异（如韩语医学）进一步推动 **本土化基准** 的构建。  

---

### Ⅳ. 模型幻觉、稳健性与内部表征  
#### 1）**In‑Context Sharpness as Alerts: An Inner Representation Perspective for Hallucination Mitigation**  
- **核心观察**：正确生成的 **in‑context hidden states**（上下文标记的隐藏层激活）更“锐利”（entropy 更低），而幻觉对应的激活更“平滑”。  
- **技术**：提出基于 **entropy‑based sharpness** 的度量，并在解码阶段加入 **sharpness‑constrained decoding**。在 TruthfulQA 等基准上提升最高 **8.6 点**。  

#### 2）**Quantity Matters…**（已在跨语言多模态章节说明）  

#### 3）**Revisiting Dynamic Evaluation: Online Adaptation for Large Language Models**  
- **任务**：在测试时 **在线微调**（dynamic evaluation），让模型参数随输入序列实时更新，等价于把权重本身当作一种 **记忆**。  
- **关键发现**：  
  - 适应速度（样本效率）与 **分布漂移幅度** 成正相关；  
  - 与 **in‑context learning** 的边界模糊化：两者都是把过去信息写入模型内部，只是实现方式不同（梯度更新 vs. attention）。  
- **实用价值**：为需要 **时序领域适配**（如对话、新闻流）提供了新的轻量化方案。  

#### 4）**Controlling Cloze‑test Question Item Difficulty…**  
- **方法**：使用 PLM 训练 **surrogate 模型** 来模拟 IRT（Item Response Theory）中的 **p(θ)** 曲线，随后通过 **gap/distractor 排序规则** 控制出题难度。实验表明可在无人工标记的情况下生成 **难度可控** 的多项选择填空题。  

> **趋势概括**：对 **幻觉根因** 的内部表征分析（sharpness）与 **在线适应**（dynamic evaluation）正将模型从“黑盒”向“可解释、可调节”方向迈进；同时 **难度可控生成** 为教育测评提供了自动化工具。  

---

### Ⅴ. 知识注入、蒸馏与跨模态学习  
#### 1）**Align‑to‑Distill: Trainable Attention Alignment for Knowledge Distillation in Neural Machine Translation**  
- **问题**：传统 KD 中 **教师‑学生层映射** 依赖经验规则，导致注意力信息对齐不佳。  
- **解决方案**：提出 **Attention Alignment Module (A2D)**，在训练时学习 **head‑by‑head** 对齐策略，自动寻找最佳映射。  
- **效果**：在 WMT‑2022 德语→低地撒克逊语（De→Dsb）上提升 **+3.61 BLEU**，在 WMT‑2014 英-德（En→De）上提升 **+0.63 BLEU**。  

#### 2）**Infusing Knowledge into Large Language Models with Contextual Prompts**  
- **思路**：不依赖显式的 KG，直接从 **输入文本上下文** 生成 **knowledge prompts**，实现对 LLM 的知识注入。  
- **实验**：在多项基准上（包括事实性 probing）验证了此方式在 **无需额外结构化知识** 的前提下，同样可以显著提升模型的领域知识表现。  

#### 3）**Small Models are LLM Knowledge Triggers on Medical Tabular Prediction**  
- **任务**：让 LLM 处理 **结构化表格数据**（如血常规）时的预测能力。  
- **框架** **SERSAL**：  
  1. LLM 先生成软标注（noisy predictions）作为 **teacher**；  
  2. 小模型在无监督下学习这些软标注，形成 **student**；  
  3. 经过交替教学，逐步 **蒸馏** 出更精准的表格预测能力。  
- **结果**：在多个医学表格数据集上，GPT‑4 通过 SERSAL 获得的提升显著高于传统语言提示（Prompting）。  

#### 4）**Leveraging Biomolecule and Natural Language through Multi‑Modal Learning: A Survey**  
- **范围**：综述 **生物分子（序列、2D 图、3D 结构）** 与 **自然语言** 的跨模态学习，涵盖表示方式、融合目标、已实现应用以及公共资源。  
- **价值**：为跨学科的 **化学‑生物‑NLP** 研究提供了系统化的知识图谱与未来发展指引。  

> **趋势概括**：知识注入正从 **结构化 KG** 向 **上下文驱动 Prompt** 迁移；**注意力对齐蒸馏** 与 **小模型‑LLM 互教** 方案显示出在 **资源受限或结构化任务**（NMT、表格预测）中的强大潜力；跨模态 **生物‑语言** 研究正快速聚集，形成新兴交叉学科。  

---

### Ⅵ. 可解释性、层次语义与模型评估  
#### 1）**Fantastic Semantics and Where to Find Them: Investigating Which Layers of Generative LLMs Reflect Lexical Semantics**  
- **研究对象**：Llama‑2（生成式 LLM）每层隐藏状态的 **词义表征**。  
- **发现**：**低层** 对 **词义** 编码更好，而 **高层** 更偏向于 **下一个 token 的预测**；这与 BERT‑类 **
