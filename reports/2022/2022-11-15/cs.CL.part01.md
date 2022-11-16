# 2022-11-15 · cs.CL · Part 1/1

> 论文数：51 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑11‑15 cs.CL（计算语言学）每日研究动态报告**  
（共 51 篇论文，全文基于摘要，未增添未出现信息，专有名词、模型、数据集均保留原文）

---

## 一、热点研究方向概览

| 方向 | 涉及篇数 | 关键技术/模型 | 主要任务/应用 |
|------|----------|--------------|--------------|
| 检索增强/半参数语言模型 | 1、3、36 | **kNN‑LM、RERIC、检索‑增强** | 领域适配、中文拼写纠错、长尾知识记忆 |
| Prompt / In‑Context Learning 与结构化推理 | 2、15、29、44 | **结构化 Prompt、Universal Discriminator、MEAL、Compositional Generalization** | 语言结构标注、零‑shot/少样本推理、解释性 |
| 多语言/跨语言迁移 | 4、13、14、17、22、46、45 | **多语言 BERT、M3L‑Contrast、GLUE‑X、DualNER、RobBERT‑2022、ALIGN‑MLM** | 语言距离、跨语言主题、OOD 健壮性、跨语种 NER、模型持续更新、词向量对齐 |
| 知识图谱 / 结构化语义结合 | 28、32、41、39、33、25、12、18 | **FolkScope、OREO‑LM、COMET、kogito、Contrastive LJP、情感检测、法律文本主动学习** | 常识图谱、跨模态推理、对话记忆检索、工具箱、长文 QA、情感、法务 |
| 高效/低资源 NLP（少量标注、压缩模型） | 5、10、11、27、34、30、31、47、49、50、51 | **ODQA 效率、Sanskrit OCR、FNet AutoEncoder、AutoTemplate、Saliency Agreement、Pragmatics、Radiology RRS、VRDU、DeepParliament、Cheater’s Bowl** | 开放域 QA、OCR、长序列生成、约束生成、解释性、对话、医学报告、文档抽取、法律议案、搜索行为 |
| 评价、可解释性与公平性 | 8、9、20、21、23、24、40、42、43、38、35、36、37 | **Breakpoint Transformer、VAE‑CTG、事件检测、KBQA、频率偏差、OpenIE、Bias 检测、Faithfulness、Reasoning Circuits、SexWEs、语音编码语义、长尾知识、FIB** | 信念追踪、可控生成、信息稀疏、问答映射、偏差度量、信息抽取、性别偏见、对话摘要、推理生成、性别歧视、语义增强、事实一致性 |

> **总体趋势**  
> 1. **检索‑增强与半参数模型**继续高速增长，重点从“单纯提升准确率”向“跨域适配”“错误鲁棒”以及“长尾知识捕获”扩展。  
> 2. **Prompt 与 In‑Context Learning**已从任务层面的少量示例迁移到结构化语言学知识、跨任务零‑shot 判别式框架，强调 **解释性、鲁棒性**。  
> 3. **多语言/跨模态统一表示**的研究重点转向 **词嵌入对齐、跨语言知识图谱构建、跨语言少资源学习**，体现对全球化语言技术的需求。  
> 4. **效率/资源受限**的优化（ODQA、长序列生成、约束生成）与 **评估基准**（GLUE‑X、FIB、OpenIE、Saliency Agreement）同步推进，表明社区正从单纯性能竞赛走向 **部署可行性** 与 **可信度**。  

---

## 二、主题深度剖析

### 1. 检索增强 / 半参数语言模型  
#### 代表性工作  
- **[1] Adaptation Approaches for Nearest Neighbor Language Models**  
  - 组合 **三种适配手段**：对底层 LM 使用 **Adapter** 微调；扩展检索至 **额外适配 datastore**；引入 **Rescorer** 对检索到的邻居分数进行学习式校正。  
  - 在 7 个适配领域的 **perplexity** 提升分别为 **17.1%（相较纯参数适配）** 与 **16%（相较 zero‑shot kNN‑LM）**。  
- **[3] Error‑Robust Retrieval for Chinese Spelling Check (RERIC)**  
  - 将 **声韵、形素、上下文** 融合为 **multimodal 表征**，在检索阶段提供对拼写错误的鲁棒度。  
  - 采用 **n‑gram 作为检索值** 进行 **二次排序**，在 **SIGHAN** 基准上显著超越既有方法。  
- **[36] Large Language Models Struggle to Learn Long‑Tail Knowledge**  
  - 系统性分析 **预训练文档覆盖度** 与 **事实问答精度** 的因果关系，发现 **文档数量** 与 **准确率** 成正相关。  
  - 提出 **检索增强** 能显著降低对长尾知识的依赖，提示未来模型应更紧密结合 **外部检索**。  

#### 方法亮点  
- **Adapter 微调** 在保持原模型参数不变的前提下实现快速领域迁移；  
- **Rescorer** 通过学习调整检索分数，解决“邻居噪声”问题；  
- **多模态检索特征**（声韵+形素+上下文）为中文拼写检查提供了错误鲁棒性。  

#### 未来趋势  
- **检索‑增强与自监督语义对齐** 的结合（如用 **语言模型指导检索权重**）将进一步提升跨域适配；  
- **长尾知识捕获** 将通过 **稀疏检索、外部知识图谱** 与 **跨语言检索** 共同实现。

---

### 2. Prompt / In‑Context Learning 与结构化推理  
#### 代表性工作  
- **[2] Prompting Language Models for Linguistic Structure**  
  - 通过 **结构化 Prompt**（如模板化的标签序列）实现 **POS、NER、Chunking** 的 **零/少样本** 标注。  
  - 发现 PLM 本身已学习 **任务标签的先验**，但 **结构化 Prompt** 能让模型抽取 **任意标签的语言结构**，说明模型的 **语言理解** 超越记忆。  
- **[15] A Universal Discriminator for Zero‑Shot Generalization**  
  - 训练 **单一判别器** 判断文本是否来自真实分布（类似 GAN 判别器），将 **选项拼接** 后直接做 **真假判断**。  
  - 在 **T0** 基准上实现 **16%‑11.5%** 的显著提升，并且仅使用 **1/4 参数** 相比生成式方法。  
- **[29] MEAL: Stable and Active Learning for Few‑Shot Prompting**  
  - 引入 **多 Prompt Ensemble** 与 **主动学习（Active Learning）** 策略，缓解少样本学习的 **高方差** 与 **不稳定** 问题。  
  - 在 5 项任务上提升 **2.3 分**，并公开代码与数据划分。  
- **[44] On the Compositional Generalization Gap of In‑Context Learning**  
  - 探讨 **语义解析** 中 **ID vs OOD** 表现差距，实验显示 **模型规模扩大** 能显著 **缩小** 该差距。  

#### 方法亮点  
- **结构化 Prompt** 将传统的 **序列标注** 任务转化为 **语言模型内部的自回归输出**；  
- **判别式零样本框架** 把任务转化为 **真假判断**，大幅减少 **Prompt 设计成本**；  
- **Ensembling + Active Learning** 在少样本情境下提供 **更可靠的性能波动控制**。  

#### 未来趋势  
- **判别式 vs 生成式** 的竞争将继续，尤其在 **资源受限** 与 **实时系统** 中更倾向 **判别式**；  
- **结构化、层级化 Prompt** 与 **多模态上下文** 的结合将提升模型在 **复杂语言结构**（如依存树、语义角色）的推理能力。  

---

### 3. 多语言 / 跨语言迁移  
#### 代表性工作  
- **[4] Relationship of the language distance to English ability of a country**  
  - 使用 **multilingual BERT** 词向量空间的 **语义语言距离（SLD）** 来解释 **TOEFL iBT** 成绩差异，发现 **距离越大** 对 **口语/写作** 影响更显著。  
- **[13] Multilingual and Multimodal Topic Modelling with Pretrained Embeddings (M3L‑Contrast)**  
  - 同时对 **文本 + 图像** 用 **预训练文档/图像嵌入** 投射到 **共享主题空间**，实现 **跨语言、跨模态的主题对齐**。  
- **[14] GLUE‑X**  
  - 首个 **OOD 统一基准**，覆盖 **13 个数据集、21 种 PLM**（含 GPT‑3/3.5），揭示 **所有模型在 OOD 条件下均显著下降**。  
- **[17] DualNER**  
  - 将 **序列标注** 与 **跨度预测** 两种 NER 视角联合，利用 **双向伪标签** 与 **实体感知正则化** 完成 **零样本跨语言 NER**。  
- **[22] RobBERT‑2022**  
  - 通过 **Tokenizer 更新**（加入新词）与 **继续预训练**（最新 Dutch OSCAR）实现 **概念漂移适应**，在若干任务上性能显著提升。  
- **[46] ALIGN‑MLM**  
  - 引入 **词向量对齐辅助 loss**，显著提升 **跨脚本、跨语序语言对** 的 **POS‑Tagging** 与 **XNLI** 迁移。  

#### 方法亮点  
- **语义语言距离** 让语言相似性量化可用于 **教育政策与语言学习研究**。  
- **多模态主题对齐** 通过共享空间解决 **语言+视觉** 的跨领域检索。  
- **双任务 NER（DualNER）** 通过 **伪标签互助** 把 **源语言标注** 与 **目标语言无标签** 有效结合。  
- **词向量对齐** 为 **跨语言迁移** 提供了 **明确的训练目标**，尤其在 **脚本差异大** 的语言间表现突出。  

#### 未来趋势  
- **实时概念漂移更新**（如 RobBERT‑2022）将成为 **语言模型维护的常规流程**；  
- **跨语言、跨模态统一表示**（M3L‑Contrast、ALIGN‑MLM）将推动 **多语言检索、跨语言问答** 的进步。  

---

### 4. 知识图谱与结构化语义融合  
#### 代表性工作  
- **[28] FolkScope**  
  - 利用 **LLM 生成** + **人类标注** 构建 **电商意图知识图谱**，包括 18 类 **ConceptNet** 类别的意图断言；随后通过 **模式挖掘 & 概念化** 结构化。  
- **[32] OREO‑LM**  
  - 在 **Transformer** 中插入 **Knowledge Interaction Layer**，与 **可微分 KG 推理模块** 协同，提升 **Closed‑Book QA** 表现并提供 **推理路径解释**。  
- **[41] Navigating Connected Memories with a Task‑oriented Dialog System**  
  - 收集 **COMET**（11.5k 对话）并提供 **多轮记忆检索** 的 **任务导向对话** 基准，结合 **多模态记忆图** 生成对话。  
- **[25] Exploiting Contrastive Learning and Numerical Evidence for Confusing Legal Judgment Prediction**  
  - 使用 **MoCo‑based supervised contrastive learning** 与 **预训练数值模型** 对 **法律判决** 中的细微差别进行区分，显著提升 **混淆案例** 识别。  
- **[12] Persian Emotion Detection using ParsBERT ...**  
  - 通过 **数据增广、重抽样、类别权重** 与 **特征选择** 解决 **波斯语情感数据不平衡**，取得 **Macro‑F1 0.81/0.76** 的新 SOTA。  
- **[18] An Efficient Active Learning Pipeline for Legal Text Classification**  
  - 三阶段：**继续预训练 → 知识蒸馏 → 初始样本高效挑选**，在 **Contract‑NLI / LEDGAR** 上接近全监督效果且标注成本大幅下降。  

#### 方法亮点  
- **LLM + 人工标注** 的半自动 **知识图谱构建**（FolkScope）展示了 **大模型生成能力** 与 **人类校正** 的高效协同。  
- **Knowledge Interaction Layer** 让 **LM** 与 **KG** 双向交互，既 **提升推理能力** 又 **提供可解释路径**。  
- **对比学习 + 数值特征** 在 **法律判决** 场景中解决 **细粒度区分** 的难题。  
- **主动学习 + 知识蒸馏** 在 **法律文本** 上实现 **小样本高效** 训练，展示了 **跨域少标注** 的可行路线。  

#### 未来趋势  
- **多模态记忆检索** 与 **知识图谱推理** 的深度融合，将驱动 **对话系统、法律 AI、电子商务** 等场景的智能化升级。  
- **对比学习 + 结构化数值信息** 可能成为 **高风险领域（法律、金融）** 判别任务的标准范式。

---

### 5. 高效/低资源 NLP 与模型压缩  
#### 代表性工作  
- **[5] A Survey for Efficient Open Domain Question Answering**  
  - 综述 **ODQA** 近年在 **记忆、时延、精度** 三者之间的 **权衡技术**（如 **检索‑压缩、分层检索、模型蒸馏**），并提供 **定量比较**。  
- **[11] A Benchmark and Dataset for Post‑OCR text correction in Sanskrit**  
  - 公开 **218k 句子** 的 **Sanskrit OCR** 数据集，基准模型 **Byt5 + SLP1** 提升 **23%** 的字符/词错误率。  
- **[27] An FNet based Auto Encoder for Long Sequence News Story Generation**  
  - 使用 **FNet**（基于 **Fourier Transform** 的高效 Transformer）构建自动
