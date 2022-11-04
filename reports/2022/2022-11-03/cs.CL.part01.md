# 2022-11-03 · cs.CL · Part 1/1

> 论文数：28 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑11‑03 cs.CL 研究动态报告  
（共 28 篇论文，全文基于摘要原文撰写，未添加未出现的信息）

---

## 一、热点方向概览

| 方向 | 代表论文（编号） | 关键技术/概念 |
|------|----------------|--------------|
| **1. 预训练模型的高效适配与持续学习** | 1、3、9、15、16 | 低遗忘风险区域、Epistemic Neural Network、动态子网络选择、跨语言多任务微调、查询式实例判别 |
| **2. Prompt + Rationale / 控制信号的显式化** | 2、4、18、27、15 | 通过 Prompt 生成自由文本推理链、开放词汇角色填充、Latent Prompt 对比学习、时间感知 Prompt、机器翻译/跨语言 Prompt 微调 |
| **3. 中文语言处理的专用突破** | 6、7、8、26 | 零-shot 拼写纠错 + POS 辅助语法纠错、面向纠错的 PT‑M2 评估、联合分词‑句法树、字形（Glyph）多模态嵌入 |
| **4. 评价指标与可靠性** | 7、13、24、23 | PT‑M2、混合语义‑错误率 H_eval、轻量化评估基准 LMentry、逆向尺度 & U‑形曲线分析 |
| **5. 知识抽取与对话/法律等应用** | 5、11、14、21、20、28 | 大模型知识诱导对话、少样本法律信息抽取、形态学多语言共享、笑声强度检测、跨注意力融合外部知识、FDA 医疗器械语义匹配 |
| **6. 多模态与低资源学习** | 10、21、22、19、20、31 | 深度网络检测垃圾评论、情绪笑声检测、ASR 表征探究、改进的循环语言模型、跨目标姿态检测 |
| **7. 语言模型行为与技能注入** | 23、25、24、19 | 逆向尺度与 U‑形趋势、算数技能注入、基本语言任务单元测试、循环模型重新崛起 |

> **科普提示**  
> - **持续学习**：让模型在学习新任务时不“忘记”旧任务。  
> - **Prompt**：在模型输入前面加上一段自然语言提示，引导模型产生期望的输出。  
> - **Epistemic Neural Network (ENN)**：在原模型上并联一个小网络，用来估计“不确定性”，从而挑选最需要学习的样本。  
> - **低遗忘风险区域**：参数更新后仍能保持旧任务性能的安全“地带”。  

---

## 二、细分工作与核心贡献

### 1. 持续学习 / 参数高效微调
| 编号 | 题目 | 任务场景 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **1** | Continual Learning of Neural Machine Translation within Low Forgetting Risk Regions | 机器翻译领域的域适应、语言适应（无旧数据访问） | 两阶段训练：先定位 **低遗忘风险区域**（基于 loss 曲率或参数对输出的影响），再在该区域内仅用新数据继续训练 | 在多语言/多域 NMT 实验中显著超越主流正则化基线 |
| **3** | Fine‑Tuning Language Models via Epistemic Neural Networks | BERT 系列在 GLUE 任务上的微调 | 引入 **epinet** 形成 ENN，利用不确定性估计对样本进行 **优先级排序**，实现同等性能下 **数据使用量减半** | 在 GLUE 与合成生成模型上均优于传统主动学习 |
| **9** | Fine‑Tuning Pre‑Trained Language Models Effectively by Optimizing Subnetworks Adaptively | 大规模 PLM 在低资源/跨域微调时的过拟合 | **Dynamic Parameter Selection (DPS)**：依据梯度信息实时挑选子网络进行阶段性更新，保持通用特征、减轻表示崩塌 | GLUE、跨域迁移、低资源实验均创下更稳健的提升 |
| **15** | Crosslingual Generalization through Multitask Finetuning | 多语言模型（BLOOM、mT5）在零样本跨语言任务上的泛化 | **Multitask Prompted Finetuning (MTF)**：在英文任务上使用英文 Prompt，迁移至非英文；亦尝试机器翻译 Prompt；提出 **xP3**（46 语言监督数据） | 在多数语言上实现 SOTA 零样本表现；发现模型可对未出现语言实现零样本学习 |
| **16** | Query‑based Instance Discrimination Network for Relational Triple Extraction | 实体‑关系三元组抽取（信息抽取） | **Query‑based实例表示** + 对比学习，一步完成所有关系抽取，摆脱传统的关系专属标签或分类器，消除错误传播 | 在 5 大公开基准上取得 SOTA |

### 2. Prompt / Rationale 驱动的显式推理
| 编号 | 题目 | 核心思路 | 关键创新 | 成果 |
|------|------|----------|----------|------|
| **2** | PINTO: Faithful Language Reasoning Using Prompt‑Generated Rationales | 用 **冻结的推理 LM** 通过 Prompt 生成自由文本 **rationale**，再让另一个 LM 在该 rationale 上微调并进行 **反事实正则化** | 1）无需人工 rationale 注释；2）通过扰动 rationale 让模型在不可信 rationales 上输出低置信度 | 四个数据集上显著提升 **内外分布** 的任务成绩，且生成的 rationale 更加忠实 |
| **4** | Open‑Vocabulary Argument Role Prediction for Event Extraction | 事件抽取中 *角色* 需从开放词汇空间推断，而非预定义标签 | 将角色预测视为 **in‑filling** 任务，使用 Prompt 调用预训练 LM 生成候选角色，再做聚类合并 | 在自行构建的 WikiPpedia 事件数据集（142 种自定义角色）上显著优于已有方法 |
| **18** | Latent Prompt Tuning for Text Summarization (Lotus) | 同时支持 **受控** 与 **非受控** 摘要生成 | 采用对比学习让模型从 **带控制信号的显式 Prompt** 中学习潜在（latent）Prompt 表示；推理时可不提供控制信号 | 在 4 大摘要数据集上，无控制模式均超越强基线，且可通过用户自定义 token 实现长度/关键词控制 |
| **27** | Time‑aware Prompting for Text Generation | 让生成模型感知时间信息（文档创建日期） | 两类 Prompt：① **文本 Prompt** 把时间写成自然语言；② **线性 Prompt** 把时间映射为连续向量；并构建 **TempWikiBio** 大规模时间标注的数据集 | 在数据到文本、内容迁移、XSum 摘要等任务上证明 **线性 Prompt** 对时间鲁棒性更好，文本 Prompt 能增强时间事实准确度 |
| **15**（同上） | Crosslingual Generalization through Multitask Finetuning | 在多语言环境中使用 **英文 Prompt** 达到跨语言迁移 | 突破传统仅在目标语言上提供 Prompt 的做法，展示 **语言‑任务无关** 的通用能力 | 生成的 **BLOOMZ / mT0** 系列模型在 46 语言的 0‑shot 任务上实现 SOTA |

### 3. 中文语言处理的专项突破
| 编号 | 题目 | 任务 | 特色方法 | 结果 |
|------|------|------|----------|------|
| **6** | From Spelling to Grammar: A New Framework for Chinese Grammatical Error Correction | 拼写错误 + 语法错误两阶段纠正 | 零-shot 拼写纠错（高精度避免误累积）+ POS/语义类特征 + 辅助 POS 序列预测任务 | 在 CGEC 数据集上 **F0.5=42.11**，领先前沿 1.30 分，且可解释的 POS 表征 |
| **7** | Revisiting Grammatical Error Correction Evaluation and Beyond | GEC 评价指标 | 分析现有 PT‑based 指标对 *未改动部分* 过度关注的问题，提出 **PT‑M2**：仅在 **已修改片段** 使用预训练模型评分 | 在 CoNLL14 上 Pearson=0.949，刷新 SOTA；对竞争系统表现鲁棒 |
| **8** | Joint Chinese Word Segmentation and Span‑based Constituency Parsing | 同时进行分词与成分句法分析 | 在字符层级的解析树上添加 **额外标签**，实现 **分词‑句法联动**，避免两阶段误差累积 | 在 CTB 5.1 上超越最新联合模型 |
| **26** | Logographic Information Aids Learning Better Representations for Natural Language Inference | NLI（自然语言推理）| 融入 **字形（Glyph）信息** 与上下文多模态嵌入，对中文、越南等使用表意文字的语言进行实验 | 在 6 种语言上显著提升，尤其对低频词效果明显 |

### 4. 评价指标、可靠性与模型行为分析
| 编号 | 题目 | 关注点 | 方法/指标 | 关键发现 |
|------|------|--------|-----------|----------|
| **7** | 同上（PT‑M2） | GEC 自动评价 | 只在更改片段使用 PT‑based 打分 | 大幅提升与人工评估的相关性 |
| **13** | H_eval: A new hybrid evaluation metric for ASR | ASR 评估的语义与错误率双重需求 | **Hybrid** 结合 **semantic distance / BERTScore** 与 **WER**，并使用 **蒸馏轻量模型** 加速 | 计算成本比 BERTScore 低 49 倍，且在语义/错误率均表现更好 |
| **24** | LMentry: A Language Model Benchmark of Elementary Language Tasks | 大模型微观能力测评 | 设计 **小而易解** 的 10 余人类“单元测试”任务（词长、词类、句子生成等） | 发现包括 **TextDavinci002** 在内的最前沿模型仍在许多显而易见的任务上失误 |
| **23** | Inverse scaling can become U‑shaped | 规模效应异常（inverse scaling） | 扩大模型规模至 540B、计算 5×，重新评估 11 逆向任务 | 仅 4 任务仍呈逆向；其余出现 **U‑形**（先降后升）趋势，说明更大模型可克服部分误导学习 |

### 5. 知识抽取、对话、法律与行业应用
| 编号 | 题目 | 场景 | 方法要点 | 结果/价值 |
|------|------|------|----------|----------|
| **5** | Eliciting Knowledge from Large Pre‑Trained Models for Unsupervised Knowledge‑Grounded Conversation | 无监督对话生成 | 评估多种 **knowledge elicitation** 手段，提出 **posterior‑based reweighing** 与 **noisy training** 处理生成知识的噪声 | 在两大对话基准上超越 SOTA，证明大模型可作为 **常识/事实摘要器** |
| **11** | Data‑efficient End‑to‑end Information Extraction for Statistical Legal Analysis | 法律文档信息抽取 | 将 IE 表述为 **生成任务**，使用少量（50–200）标注样例即可；对韩文判例进行四项抽取实验 | 在 50 样例时仅比规则系统低 2.3 分，200 样例时优势达 5.4 分，且抽取结构能支撑 35k 判例的统计分析 |
| **14** | Transformers on Multilingual Clause‑Level Morphology | 多语言形态学（屈折/再屈折/分析） | 两路：① 从零训练 + 数据增强；② **Prefix‑tuning** 在预训练 **mGPT** 上做低资源适配 | 在 MRL 2022 共享任务三项均夺冠，证明 **Prefix‑tuning** 对低资源多语言分析尤为有效 |
| **20** | Contextual information integration for stance detection via cross‑attention | 立场检测（跨目标） | 将结构化知识库、Prompt 生成的文本化上下文通过 **cross‑attention** 融入 PLM | 在大规模跨目标基准上超过竞争模型，对噪声上下文更稳健，且可与任意 PLM 组合 |
| **21** | When to Laugh and How Hard? A Multimodal Approach to Detecting Humor and its Intensity | 视频/多模态幽默检测（《Friends》） | 采用 **音频笑声 + 视频文字** 双模态特征，利用笑声时长标记 **强度** | 未见过剧集上幽默检测准确率 78%，强度预测 MAE 600 ms |
| **28** | Using Large Pre‑Trained Language Model to Assist FDA in Premarket Medical Device | 医疗器械监管文档匹配 | 比较 **FastText**、**Sentence‑Transformer (T5/MPNet)**、**GPT‑3** 的语义检索能力，用于把厂商描述映射到 **21 CFR** 类别 | Top‑15 检索精准率高，能显著降低人工匹配工作量；但对“近似错误标签”仍难辨别 |

### 6. 多模态、噪声与低资源学习
| 编号 | 题目 | 关键技术 | 实验重点 |
|------|------|----------|----------|
| **10** | Spam Review Detection Using Deep Learning | 结合 **MLP / CNN / LSTM** 与传统 **NB / KNN / SVM** | 对比深度模型与传统模型在有标签与无标签数据上的表现，显示深度模型在噪声评论检测上优势 |
| **19** | Circling Back to Recurrent Models of Language | 改进 **RNN**（更好 cell、目标函数、优化） | 在小数据集与 **Enwik8** 动态评估上刷新语言模型 SOTA，证明循环网络仍具潜力 |
| **22** | Probing Statistical Representations For End‑To‑End ASR | 使用 **SVCCA** 分析 Transformer ASR 各层表征的跨语言依赖 | 发现特定层的表征高度相关，解释其对识别性能的影响，为改进 ASR 结构提供依据 |
| **20**（已在 5 中出现） | 同上（cross‑attention） | 通过文本化知识库上下文实现多源信息融合 | 对跨目标立场检测的鲁棒性提升显著 |
| **31**（未列出但对应 17） | Human in the loop approaches in multi‑modal conversational task guidance system development | 采用 **Wizard‑of‑Oz** 收集人机交互数据，探讨多模态对话
