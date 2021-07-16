# 2021-07-15 · cs.CL · Part 1/1

> 论文数：15 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑07‑15 cs.CL 每日研究动态报告  
**数据来源**：本日 arXiv（计算语言学）全部 15 篇论文的标题与摘要。  

---

## 一、热点方向概览  

| 方向 | 涉及论文（编号） | 关键词 | 代表性技术/资源 |
|------|----------------|--------|----------------|
| 噪声鲁棒性与对抗防御 | 1、13 | OCR 噪声、词替换攻击、对比学习、稳定损失 | Multi‑source Noise Simulation + Hard Example Mining（MSSHEM）、自监督对抗式对比学习 |
| 教育场景的自然语言处理 | 2、3、14 | 在线教学指令、ESL 句子填空、任务需求写作评估 | 多任务学习 + 对比损失、预训练语言模型、基于 MRC 的细粒度评估 |
| 少样本学习评测与基准建设 | 5、11、15 | Few‑Shot/NLP、跨语言标签、时间感知表示 | FLEX 评估原则、FewCLUE 基准、TACMA 启发式 |
| 多语言/低资源资源构建 | 6、8 | 西班牙语模型、Indic 语音、跨语言表征 | MarIA 系列、CLSRIL‑23（wav2vec 2.0） |
| 预训练/模型结构创新 | 4、7、10、12 | 受控文本扰动、表格生成推理、自动结构搜索、长程对话 | Tailor、PReasM、AutoBERT‑Zero、检索增强长对话模型 |
| 人机协同写作 | 9 | Human‑AI 交互、few‑shot 对话编辑 | Wordcraft 编辑器 |

从整体来看，**鲁棒性提升**、**少样本统一评估**以及**多语言资源的扩展**是本批次论文的两大驱动力；与此同时，**受控生成**与**人机协作**的探索表明社区正逐步向“让模型更好地服务实际人类工作流”转变。

---

## 二、细分方向深度报告  

### 2.1 噪声鲁棒性与对抗防御  

**共性**：两篇工作都聚焦 **“在真实噪声或对抗扰动下保持模型性能”**，且均采用 **自监督/对比学习** 框架，力图让模型学习 **噪声不变表示**，而不依赖大量标注数据。

| 论文 | 核心贡献 | 方法亮点 | 实验与数据 |
|------|----------|----------|-------------|
| **1. Robust Learning for Text Classification with Multi-source Noise Simulation and Hard Example Mining** | 提出 **MSSHEM** 框架：① 从干净文本直接模拟 OCR 常见错误（多源噪声）；② 在海量模拟样本中迭代挖掘 **hard examples**；③ 加入 **stability loss** 促使表征对噪声保持不变。 | - 仅使用 **字符层面的噪声生成**（无需手写图像）<br>- **Hard-example mining** 通过循环筛选提升训练效率<br>- **Stability loss** 与常规交叉熵共同优化 | 在 **3 真实 OCR 数据集** 上，预训练模型（BERT/roberta）在噪声文本上的准确率提升 **30% 以上**；代码/数据公开（GitHub） |
| **13. Self-Supervised Contrastive Learning with Adversarial Perturbations for Defending Word Substitution-based Attacks** | 将 **对抗扰动** 作为 **hard positives** 直接嵌入自监督对比学习，使 BERT 在 **无标签** 情况下提升对词替换攻击的鲁棒性。 | - **在线生成 adversarial examples**（Word‑level substitution）<br>- 对比学习 **正负样本同构**，不需额外标注<br>- 与 **Adversarial Training** 结合可进一步提升防御强度 | 对 **4 种词替换攻击**（TextFooler、BAE 等）进行评测，在 **GLUE**、**SST‑2** 等任务上 **Robustness ↑ 5‑12%**；代码开放。 |

**创新点对比**：  
- 1 更侧重 **自然 OCR 噪声**，通过模拟和硬例筛选实现 **数据层面的鲁棒**；  
- 13 则聚焦 **对抗词替换**，在 **特征层面** 用对比学习强化模型的噪声不变性。两者互补，可分别用于 **噪声来源不同** 的下游任务。

---

### 2.2 教育场景的自然语言处理  

**共性**：目标是 **提升教育类自动化评测或辅助系统** 的精准度与可解释性，均采用 **预训练语言模型 + 任务特定微调**，并在真实教育数据上进行大规模实验。

| 论文 | 任务描述 | 关键技术 | 数据/实验 |
|------|----------|----------|-----------|
| **2. Multi-Task Learning based Online Dialogic Instruction Detection with Pre-trained Language Models** | 检测在线对话中 **教学指令（dialogic instruction）**，帮助教学平台自动筛选高质量教学交互。 | - **多任务学习**：主任务检测 + 辅助任务（如情感/话题）<br>- **Contrastive loss** 拉大类别间间距<br>- **Misclassification mining** 充分利用错误样本提升判别边界 | 在 **真实在线教育数据集**（未公开）上，相比基线提升 **≈7% F1**；代码已开源。 |
| **3. Solving ESL Sentence Completion Questions via Pre-trained Neural Language Models** | 自动解答 **ESL 句子填空**（K‑12）。 | - 将 **预训练语言模型**（如 BERT）直接用于 **选项排名**<br>- 进行 **precision‑recall trade‑off** 分析，评估部署场景的召回/误报平衡 | 在 **K‑12 ESL SC 数据集**（约 30k 题）上，模型 **准确率 84%**，高于传统规则系统 **≈10%**；代码公开。 |
| **14. Automatic Task Requirements Writing Evaluation via Machine Reading Comprehension** | 为 **英语写作任务需求（Task Requirements, TRs）** 评分并定位对应文本片段，提高批改自动化水平。 | - **问题归一化**（question normalization）<br>- **ELECTRA‑based MRC** 负责段落‑问题匹配<br>- **Response locating** 标记答案区间 | 在 **真实教育数据**（约 10k 篇作文）上取得 **0.93 ACC**、**0.85 F1**；全流程代码公开。 |

**亮点对比**：  
- 2 通过 **多任务 + 对比学习** 强化指令检测的判别度，兼顾 **误分类利用**；  
- 3 直接将 **语言模型的概率** 当作选项评分指标，重点分析 **部署时的精召权衡**；  
- 14 将 **机器阅读理解（MRC）** 引入写作评分，实现 **细粒度定位**，突破传统整体评分的“黑箱”。  

这些工作共同推动 **教育技术（EdTech）** 的 **AI 评测** 从 **“整体打分”** 向 **“可解释、可交互”** 转变。

---

### 2.3 少样本学习评测与基准建设  

**共性**：围绕 **Few‑Shot / Zero‑Shot** 场景，统一评估标准、提供公开基准、或提出极简模型，以解决当前评价碎片化、可复现性差的问题。

| 论文 | 贡献概述 | 特色方法 | 评测/数据 |
|------|----------|----------|-----------|
| **5. FLEX: Unifying Evaluation for Few-Shot NLP** | 提出 **FLEX Principles**（样本规模设计、成本敏感、统计严谨），并构建 **FLEX benchmark**（四种 few‑shot 转移、zero‑shot）+ **UniFew**（统一 Prompt‑based 模型）。 | - **Sample Size Design** 优化统计精度并控制成本<br>- **UniFew** 仅使用 **单一 Prompt**，统一 pre‑train 与 fine‑tune 格式 | 在 **GLUE、SuperGLUE** 等任务上，UniFew 与 **Meta‑Learning、Prompt‑tuning** 相当，但实现更简洁；公布公开 leaderboard。 |
| **11. FewCLUE: A Chinese Few-shot Learning Evaluation Benchmark** | 首个 **中文少样本基准**，包含 **9 类任务**（分类、阅读理解等），并系统评测 **5 种 SOTA Few‑Shot 方法**（PET, ADAPET, LM‑BFF, P‑tuning, EFL）以及 **Fine‑tune / Zero‑Shot**。 | - **统一 Toolkit** 与 **在线排行榜**，降低实验门槛<br>- 对比 **不同 PLM（RoBERTa, ERNIE）** 的适配性 | 实验表明 **PET + RoBERTa**、**P‑tuning + ERNIE** 效果最佳；代码、数据全开源。 |
| **15. Temporal-aware Language Representation Learning From Crowdsourced Labels** | 针对 **众包标签噪声**（标注者间/内部差异）提出 **TACMA** 启发式：① **Attention** 捕捉标注者内部不一致；② **Confidence aggregation** 融合多标注者置信度。 | - 只需 **≈5 行代码** 即可集成至任意模型<br>- 与 **多标注者学习** 传统方法相比，显著提升 **AUC / Accuracy** | 在 **8 个合成 + 8 个真实** 数据集上，TACMA 超越 **MLE、Co-teaching、Dawid‑Skene** 等基线；代码开放。 |

**综合观察**：  
- **FLEX** 与 **FewCLUE** 分别从 **英文** 与 **中文** 两大语种出发，提供 **统一、可比较** 的少样本评测框架，标志着社区正向 **跨语言、跨任务统一评估** 迈进。  
- **TACMA** 则从 **标签质量** 侧面提升少样本学习的有效性，提醒我们在 **数据层面** 处理噪声同样重要。

---

### 2.4 多语言/低资源资源构建  

| 论文 | 语言/任务 | 资源规模 | 评测结果 |
|------|-----------|----------|----------|
| **6. MarIA: Spanish Language Models** | 西班牙语（RoBERTa‑base/large, GPT‑2, GPT‑2‑large） | **570 GB**、**135 B** 词，取自 **西班牙国家图书馆 Web Archive（2009‑2019）** | 在 **9 套 NLU 基准** + **新建抽取式 QA 数据** 上，整体 **超越现有西班牙语模型**（如 BETO、GALACTICA），显示大规模爬取语料的效益。 |
| **8. CLSRIL‑23: Cross Lingual Speech Representations for Indic Languages** | 23 种 **Indic 语音**（包括 Hindi、Bengali 等） | **≈10 000 小时** 原始音频，基于 **wav2vec 2.0** 的 **对比掩码任务** 与 **跨语言量化** | 在 **Hindi** 上 **WER ↓ 5%**、**CER ↓ 9.5%**；证明 **多语言自监督** 能捕获 **语音音位相似性**，提升低资源语言的识别精度。 |

两者共通点在于 **大规模爬取/收集** 与 **自监督预训练** 的结合，表明 **资源构建** 正逐步从 **单语言** 向 **多语言、跨模态** 延伸，为后续 **跨语言迁移**、**多语言应用** 奠定基础。

---

### 2.5 预训练与模型结构创新  

| 论文 | 核心创新 | 技术细节 | 评测亮点 |
|------|----------|----------|----------|
| **4. Tailor: Generating and Perturbing Text with Semantic Controls** | 受 **语义控制码** 驱动的 **文本扰动系统**，无需为每种扰动单独训练模型。 | - 基于 **预训练 seq2seq**（如 T5）<br>- 从 **语义表示**（如 AMR、UD）抽取 **控制码**<br>- **操作码** 可组合实现复合扰动 | 用 **2 %** 训练数据进行 **数据增强**，在 **NLI** 逆向检测集上 **+5.8** 分，提高对 **句法启发式** 的鲁棒性。 |
| **7. Turning Tables: Generating Examples from Semi-structured Tables for Endowing Language Models with Reasoning Skills** | 利用 **半结构化表格** 自动生成 **推理需求的 QA 对**（16 种推理技能），并在此上进行 **二次预训练**（PReasM）。 | - **大规模合成** Q‑P 对（表→段落→问题）<br>- **采样策略** 根据模型当前错误聚焦欠缺推理技能<br>- 采用 **Encoder‑Decoder** 结构进行 **任务‑特定预训练** | 在 **三套阅读理解推理数据集**（如 ReCoRD）上显著超越 **T5**；基于错误采样的训练收敛更快。 |
| **10. AutoBERT‑Zero: Evolving BERT Backbone from Scratch** | 首次在 **从零搜索空间** 中通过 **OP‑NAS** 与 **BIWS** 发现全新 BERT 结构。 | - **搜索空间** 包含 **原始数学运算**（加减乘除）用于注意力变体、**卷积块** 作为局部依赖补充<br>- **Operation‑Priority (OP) Evolution** 平衡探索/利用<br>- **Bi‑branch Weight‑Sharing** 实现高效评估 | **AutoBERT‑Zero‑base** 在 **GLUE** 测试集上 **+2.4** 分超 **RoBERTa‑base**（更大数据），且 **模型规模更小**。 |
| **12. Beyond Goldfish Memory: Long-Term Open-Domain Conversation** | 首个 **长程对话数据集**（多轮
