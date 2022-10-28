# 2022-10-28 · cs.CL · Part 1/1

> 论文数：34 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑10‑28 cs.CL 研究动态报告  

## 一、当日热点方向概览  

| 方向 | 代表性论文 | 主要技术/方法 | 关注点 |
|------|------------|----------------|--------|
| **多标签情感 / 有害言论检测** | (1) Leveraging Label Correlations in a Multi‑label Setting；(6) “It's Not Just Hate” | 利用标签之间的相关性、掩码语言模型 (MLM) 正则化、细粒度多标签标注 | 跨语言（英、西、阿）情感建模、细化的仇恨/不文明标签 |
| **Prompt‑tuning 与生成式信息抽取** | (2) Bi‑Directional Iterative Prompt‑Tuning for Event Argument Extraction；(16) DORE：Document Ordered Relation Extraction | Cloze‑style 提示、双向迭代、符号化有序序列生成、负采样 | 用提示充分利用实体信息、改进文档级关系抽取的生成式框架 |
| **多语言 / 零样本机器翻译** | (3) Improving Zero‑Shot Multilingual Translation…；(4) You can’t pick your neighbors,… (kNN‑LM)；(5) Domain Adaptation… with Crowdworkers | 最优传输的 State Mover’s Distance、跨语言表示对齐、基于检索的 kNN‑LM、众包收集平行句 | 统一表征、跨语言对齐、检索质量调节、低资源领域适配 |
| **检索增强语言模型** | (4) kNN‑LM 质量调节 | 通过检索相似 n‑gram 与语义相似度为 LM 提供外部信息 | 检索质量对语言模型困惑度的直接影响 |
| **模型鲁棒性、去偏与安全** | (9) RoChBert；(11) BEBERT；(17) Debiasing Masks；(18) Stop Measuring Calibration…；(22) Probing for targeted syntactic knowledge | 融合音韵‑字形特征、二值化集成、权重掩码去偏、基于人类分歧的校准度量、语法错误检测探针 | 对抗攻击防御、压缩后保持性能、可切换的去偏行为、校准评价新范式 |
| **模型压缩与二值化** | (11) BEBERT；(9) RoChBert | 二值化 BERT + ensemble；中文音形特征融合的对抗训练 | 在保证 FLOPs / 参数大幅削减的同时，几乎无性能损失 |
| **多模态情感分析** | (8) On the Use of Modality‑Specific Large‑Scale Pre‑Trained Encoders | 使用 CLIP‑ViT、WavLM、BERT 分别抽取视觉、声学、语言特征；中间层特征更优 | 跨模态预训练特征优势、无需手工特征 |
| **低资源/标注成本降低** | (5) Domain Adaptation with Crowdworkers；(27) Radically Lower Data‑Labeling Costs…；(14) Assessing Phrase Break of ESL speech… | 众包快速收集领域平行句、选择性标注 + 主动学习、利用 PLM 进行语音断句评估 | 仅几天成本即可构建高质量平行语料、10× 标注成本下降 |
| **语言模型认知科学** | (19) Modeling structure‑building in the brain… | CCG 句法结构与 Transformer 可预测性对比 fMRI 信号 | 语言模型的结构化信息与大脑语义/句法加工的对应关系 |
| **专题模型与标签生成** | (20) Are Neural Topic Models Broken?；(32) Moving beyond word lists… | 稳定性、人工对齐评估、基于多文档摘要的抽象标签生成 | 对比经典 LDA，展示神经主题模型在实际任务中的局限 |
| **数学与推理** | (23) CoRe：Cooperative Reasoning for MWPs；(29) DREAM‑FLUTE for Figurative Language | 双系统（System 1 生成、System 2 验证）合作、情景模型 + 解释生成 | 将人类双系统认知模型嵌入 PLM，提升数学/隐喻推理 |
| **长文档处理与摘要** | (30) Toward Unifying Text Segmentation and Long Document Summarization | 同时学习分段与抽取式摘要、正则化促进句子多样性 | 分段信息显著提升跨体裁/跨语言摘要性能 |
| **半参数语言模型** | (31) Knowledge‑in‑Context (KiC) | 外部知识库（实体、词典、常识、事件、脚本、因果）+ 动态知识选择器 → MoE 视角 | 小模型即可实现大模型的零‑/少‑shot 能力 |
| **语音与声学嵌入** | (15) Analyzing Acoustic Word Embeddings…；(24) Efficient Speech Translation with Dynamic Latent Perceivers | HuBERT、X‑LSR‑53 对比均值池化；Perceiver + 动态潜在访问 (DLA) | 发现单语言模型在跨语言声学词嵌入上仍优于多语言模型；感知器高效降采样 |
| **其他语言资源** | (12) Uzbek lemmatizer；(13) UzbekStemmer | 基于有限状态机 (FSM) 的规则化词形/词干处理 | 为黏着语 Uzbek 提供开源形态学工具 |
| **应用层面** | (28) OLEA：Offensive Language Error Analysis；(33) Zero‑Shot Text Matching for Automated Auditing；(34) Deep Temporal Modelling of Clinical Depression | 错误分析工具箱、Sentence‑BERT 零样本匹配、时间序列抑郁特征提取 | 提供科研与工业的即用技术平台 |

---

## 二、代表性工作深度剖析  

### 1. 多标签情感与有害言论检测  
- **[1] Leveraging Label Correlations in a Multi‑label Setting**  
  - **任务**：多标签情感识别（SemEval‑2018 Task 1‑E‑c），涵盖西班牙语、英语、阿拉伯语。  
  - **创新**：① 在输入中显式加入情感标签词，以捕获词‑情感共现；② 通过 Masked Language Modeling (MLM) 让模型学习情感词的内部关联；③ 引入 **pairwise constraints**（局部基于金标、全局固定）作为正则项，约束情感表征之间的相似度。  
  - **效果**：在所有三语言上取得 SOTA，且模型对噪声数据更鲁棒。代码公开。  
- **[6] “It's Not Just Hate”: A Multi‑Dimensional Perspective on Detecting Harmful Speech Online**  
  - **任务**：对 40 k 条英美移民话题推特进行细粒度（6 类）有害言论标注。  
  - **创新**：采用 **多标签** 而非二元标签，区分 “incivility”、“intolerance” 等维度；同时提供跨语言迁移实验，展示多标签模型在通用基准上亦可匹配或超越。  
  - **意义**：呼吁数据标注从“一刀切”转向多维度，提升模型对细微言论的辨识能力。  

> **共性**：两篇均强调 **标签间关联**（情感/有害言论），通过结构化正则或多标签设定提升细粒度识别；**差异**在于任务侧重点（情感 vs 有害）以及语言覆盖（多语言 vs 单语言）。

### 2. Prompt‑tuning 与生成式信息抽取  
- **[2] Bi‑Directional Iterative Prompt‑Tuning for Event Argument Extraction**  
  - 将 EAE 视为 cloze‑style 填空，**双向迭代**：先利用实体信息填入提示，再通过上下文实体的角色标签强化提示；提出 **语义 verbalizer**（利用角色标签语义）与三类模板。  
  - 在 ACE 2005 英文数据上（全资源 & 低资源）显著超越 SOTA。  
- **[16] DORE: Document Ordered Relation Extraction based on Generative Framework**  
  - 生成式 DocRE 过去受限于长序列学习困难。DORE **将关系矩阵映射为确定性有序符号序列**，并利用 **并行行生成** 解决目标序列过长问题。  
  - 通过负采样策略平衡正负信号，在四个 DocRE 数据集上提升显著。  

> **共性**：均利用 **生成式模型** 直接从文本生成结构化输出，摆脱传统分类/序列标注的繁复标签空间；**差异**在于 **输入提示设计**（EAE） vs **输出序列规划**（DocRE）。

### 3. 多语言 / 零样本机器翻译  
- **[3] Improving Zero‑Shot Multilingual Translation with Universal Representations and Cross‑Mappings**  
  - 引入 **State Mover’s Distance**（最优传输理论）度量不同语言 token 表征差异，最小化该距离实现 **跨语言统一表征**。  
  - **Agreement‑based training**：相同语义句子在不同语言上的翻译保持一致，以学习 **跨语言映射**。  
  - 在多语言数据集上持续提升零样本翻译质量。  
- **[4] You can’t pick your neighbors, or can you? When and how to rely on retrieval in the kNN‑LM**  
  - 对 **kNN‑LM** 检索质量进行细致分析：大 n‑gram 重叠 + 语义相似度是关键。提出 **基于检索质量的自适应插值系数**，在 Wikitext‑103 与 PG‑19 上分别提升约 4% 与 2% 困惑度。  
- **[5] Domain Adaptation of Machine Translation with Crowdworkers**  
  - 通过众包快速抓取 **目标域平行句**（仅数天、成本可控），随后微调已有 MT 系统。  
  - 五个新域实验显示 **BLEU 提升 7.8 pts（平均）**，最高可达 **+19.7**。  

> **趋势**：在 **跨语言/跨域** 场景下，**统一语义空间** 与 **检索质量** 成为提升零样本/低资源翻译的关键手段；众包数据收集则提供了高效的 **语料扩展** 途径。

### 4. 语言模型鲁棒性、去偏与安全  
| 论文 | 关键技术 | 主要发现 |
|------|----------|----------|
| **[9] RoChBert** | 融合 **音素 + 形体特征** 形成 **对抗图**，结合 **课程学习** 的对抗样本扩增 | 在无限/有限攻击下成功率分别降低 59.43% / 39.33%，同时准确率保持在 93.30% |
| **[11] BEBERT** | **二值化 BERT** + **模型集成**（无需知识蒸馏） | 与全精度 BERT 差距仅 0.3%，FLOPs 与参数分别下降 15× / 13×，训练速度提升 2× |
| **[17] Debiasing Masks** | 在已微调模型上 **搜索掩码**，剔除产生偏差的权重 | 掩码存储高效，可在推理时随时切换 “去偏” 与 “原始” 行为；早期层和注意力头被剪枝最多，暗示偏差集中位置 |
| **[18] Stop Measuring Calibration When Humans Disagree** | 分析 **人类多样性** 对校准度量的影响，提出 **实例级** 校准指标（类频率、排序、熵） | 证明基于多数人标签的校准在固有分歧任务上理论不成立；提供更可靠的校准评估方式 |
| **[22] Probing for targeted syntactic knowledge through grammatical error detection** | 将 **主谓一致错误检测** 作为探针任务，评估 BERT、XLNet、GPT‑2、RoBERTa、ELECTRA 的层级表示 | 掩码模型在层线上线性编码 SVA 错误信息，自动回归模型表现与基线相当；但不同训练集/句法结构导致表现差异，说明知识不够鲁棒 |

> **整体观察**：  
- **对抗鲁棒** 方向从 **特征层面**（音形特征） → **模型压缩**（二值化、 ensemble） → **结构层面**（权重掩码）形成完整防御体系。  
- **去偏** 不再需要完整重新训练，而是 **后处理掩码**，实现 **可插拔** 的去偏。  
- **校准** 与 **语法探针** 的研究提醒我们：评价指标必须考虑 **人类分歧** 与 **任务多样性**。

### 5. 高效与低成本模型部署  
- **[11] BEBERT**（二值化 + ensemble）展示了 **极致压缩** 与 **保持性能** 的可能。  
- **[9] RoChBert** 通过 **对抗训练** 提升安全性，却不需要额外的预训练过程。  
- **[12]、[13]** 为 **乌兹别克语** 提供 **有限状态机** 的词形/词干工具，填补低资源语言的形态学空白。  

### 6. 多模态情感分析  
- **[8] On the Use of Modality‑Specific Large‑Scale Pre‑Trained Encoders for Multimodal Sentiment Analysis**  
  - 分别使用 **CLIP‑ViT**（视觉）、**WavLM**（声学）与 **BERT**（语言）抽取特征。  
  - 实验表明 **中间层特征**（而非输出层）更具判别力，且在单模态与多模
