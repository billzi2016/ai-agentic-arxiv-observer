# 2023-05-15 · cs.CL · Part 1/1

> 论文数：58 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑05‑15 cs.CL 每日研究动态报告  
（共 58 篇论文，按主题聚类后全文概述）

---

## 一、热点概览  

| 主题 | 涉及论文（编号） | 核心信息 |
|------|-------------------|----------|
| **1. 语言模型公平性与偏见** | 1、13、15 | ① **From Pretraining Data to Language Models…**（1）提出测量政治偏见的两套方法，发现预训练语料中的左/右倾向会在仇恨言论与假新闻检测任务中放大不公平；② **The Impact of Incumbent/Opposition Status…**（13）通过英国选举宣言语料发现执政党更倾向使用正面情感，反对党使用负面情感；③ **What's the Meaning of Superhuman Performance…**（15）批判现有 SuperGLUE / SQuAD 基准对“超人”声明的误导，指出评测本身的偏向性和局限。 |
| **2. 参数高效微调 & 模型复用** | 2、37、51 | ① **Parameter‑Efficient Fine‑Tuning with Layer Pruning…**（2）将 LoRA 与结构化层剪枝结合，在医学报告摘要任务上只调 0.6% 参数、剪掉 30% 层即可实现 GPU 内存减半、训练速度翻倍且保持 92% 以上生成质量；② **Recyclable Tuning for Continual Pre‑training**（37）提出“可回收微调”框架，通过模式连通性和功能相似性复用旧任务的适配权重，提升新模型收敛速度；③ **Small Models are Valuable Plug‑ins for Large Language Models**（51）构建 **SuperICL**，让黑盒 LLM 与本地小模型协同，显著提升少样本任务的鲁棒性与性能。 |
| **3. 大模型在提示学习 / In‑Context Learning 中的新策略** | 3、11、14、42、55、56、57、58 | ① **Symbol tuning…**（3）在 Flan‑PaLM 上用符号标签（foo/bar）微调，显著提升模型对未指明提示、算法推理与“翻转标签”任务的适应能力；② **Text Classification via Large Language Models**（11）提出 **CARP**，先让 LLM 抽取“表层线索”，再进行诊断推理，并结合 k‑NN 例子缓解上下文长度限制，四个文本分类基准均创 SOTA；③ **Uncovering the Potential of ChatGPT for Discourse Analysis**（14）系统评估 ChatGPT 在话题分段与层次化话语解析上的表现，发现其在通用对话上能捕捉话题结构，但在专业领域和复杂修辞上仍远不如人工标注；④ **Sensitivity and Robustness of LLMs to Prompt Template in Japanese**（42）实验表明 GPT‑4 在日语提示模板微调下准确率可跌至 25%，凸显跨语言提示鲁棒性仍是亟待解决的问题；⑤ **Memorization for Good: Encryption with Autoregressive LMs**（55）把大模型的记忆能力用于对称加密，展示了 LLM “记忆”在非传统任务中的潜在价值；⑥ **Emotion Recognition…**（56）利用 Component Process Model 把情绪拆解为行为、感受、思考、领地四个维度，实现了对法语叙事情绪的细粒度预测；⑦ **The Effectiveness of a Dynamic Loss Function…**（57）为自动化作文评分设计了能够鼓励模型预测分布而非均值的动态损失，提高了 Quadratic Weighted Kappa；⑧ **Semantic Composition in Visually Grounded LMs**（58）通过一系列技术（WinogroundVQA、Causal Tracing 等）深入剖析视觉‑语言模型的组合能力缺失，提供评估与改进路径。 |
| **4. 多模态 / 跨模态学习** | 10、18、36、39、40、58 | ① **Hierarchical Aligned Multimodal Learning for NER on Tweet Posts**（10）在推文的文字‑图片双模态上实现动态对齐与层次交叉注意，显著提升多模态实体识别；② **Shared and Private Information Learning…**（18）提出深度协方差矩阵共享模块 + 自监督标签生成器，实现在多模态情感分析中分别捕获共享和私有信息；③ **Continual Multimodal Knowledge Graph Construction**（36）设立连续学习基准并提出 **MSPT** 框架，兼顾知识保留（stability）与新实体吸收（plasticity）；④ **Understanding and Bridging the Modality Gap for Speech Translation**（39）通过 **CRESS**（交叉模态正则 + 计划采样）及 token‑level 自适应权重，显著缩小语音‑文本翻译中的模态差距；⑤ **Back Translation for Speech‑to‑text Translation Without Transcripts**（40）利用离散自监督单元实现 **BT4ST**，在低资源场景下提升 2.3 BLEU；⑥ **Semantic Composition…**（58）进一步指出视觉‑语言模型在句法组合层面的不足，并提出多项改进手段。 |
| **5. 知识图谱、常识与推理** | 7、22、46、36、38 | ① **KEPR**（7）在 **Generate‑Then‑Rank** 框架中对问题进行 Wiktionary 常识扩展、密集检索与 PLM 生成，并用 ELECTRA 做答案可行度排序，ProtoQA 上 Inc@3 达 60.91%；② **Similarity‑weighted Construction of Contextualized Commonsense KG**（22）基于语义相似度对大 KG 进行加权抽取，生成可解释的 CCKG 并在论证质量评估中超过 GPT‑3 基线；③ **Exploring In‑Context Learning Capabilities…**（46）提出直接用 LLM 的提示+示例生成结构化 KG，省去微调成本；④ **Continual Multimodal KG Construction**（36）同上，针对动态实体/关系持续学习；⑤ **Schema‑adaptable KG Construction**（38）提出 **AdaKGC**，通过 schema‑enriched 前缀和动态解码实现对不断变化的抽取 schema 的零‑再训练适配。 |
| **6. 多语言、低资源语言与跨语言评测** | 19、20、25、29、45、49、52、55 | ① **A Cross‑lingual Investigation of Conceptualization in 1335 Languages**（19）通过 **Conceptualizer** 对 1 335 语言的概念映射进行对齐，发现具体性可预测概念的跨语言稳定性；② **Taxi1500**（20）利用圣经平行译本构建 1 500 语言的文本分类数据，首批基准显示多数现有多语言模型在极端低资源语言上仍表现不佳；③ **Beqi**（25）在塞内加尔 Wolof 通过合成噪声数据训练 Seq2Seq 拼写纠错模型，展示了 synthetic data 对极端低资源语言的有效性；④ **DarkBERT**（29）专门在暗网语料上预训练的 LM，在暗网文本分类、情报检索等任务上显著超越通用模型；⑤ **IGap**（45）提出跨语言可转移性度量，系统比较了不同多语言 Transformer、微调策略和转移方向；⑥ **PMIndiaSum**（49）提供 14 种印度语言、196 对语言对的新闻标题摘要数据，支撑跨语言、跨语系摘要研究；⑦ **CQE**（52）推出完整的量化实体抽取框架，可检测数值‑单位、趋势与概念关联，对金融、医学等领域有直接落地价值；⑧ **Memorization for Good**（55）从加密角度展示 LLM 在跨语言向量空间中保持信息的潜能。 |
| **7. 任务基准、数据集与评测方法** | 5、8、9、23、24、30、31、33、34、48、50、53、54、57等 | ① **C‑Eval**（5）首个覆盖 52 学科、四个难度层次的中文大模型评测平台；② **Coreference‑aware Double‑channel Attention Network**（8）在 **MDRC**（多方对话阅读理解）数据集 Molweni / FriendsQA 上提升 2.5% F1；③ **SuperDialseg**（9）大规模监督对话分段数据集（9 478 对话）并提供 18 种基线；④ **MeeQA**（23）针对会议转录的问答数据集，提出 **Flat Hierarchical Loss** 处理无答案问题；⑤ **A Hierarchical Encoding‑Decoding Scheme for Abstractive Multi‑document Summarization**（24）在 10 个多文档摘要基准上实现最大 3 Rouge‑L 提升；⑥ **Adam‑Smith at SemEval‑2023 Task 4**（30）使用 Transformer 集成与阈值调优定位人类价值；⑦ **Text2Gender**（31）基于 BERT 的博客作者年龄‑性别预测（84%/86% 准确率）；⑧ **Unsupervised Semantic Variation Prediction**（33）使用同义词嵌入全体分布（Sibling Embeddings）提升语义漂移检测；⑨ **SLT‑FAI**（34）通过频率感知对抗训练与不完整句子过滤改善无监督句向量质量；⑩ **Sentence Level Curriculum Learning**（48）提出从短句→中句→长句的分段训练策略，使对话生成模型验证损失下降更快；⑪ **RL4F**（50）多智能体强化学习框架，让固定的 GPT‑3 在 **Action Planning / Summarization / Alphabetization** 三任务上通过生成自然语言批评实现性能提升（最高 10%）；⑫ **It Takes Two to Tango**（53）构建任务/测量争议的两层 taxonomy，提供 benchmark 设计新框架；⑬ **SGP‑TOD**（54）基于 schema‑guided 提示的 **Task‑Oriented Dialog** 零样本方案，达到 SOTA；⑭ **Dynamic Loss for Automated Essay Scoring**（57）提出能够学习分布的损失函数，在 ASAP‑AES 数据集上取得 0.752 QWK。 |
| **8. 应用导向的系统与方法** | 4、16、26、41、43、44、47、55、58 等 | ① **“Nothing Abnormal”**（4）针对患者阅读医学报告的歧义，提出对比式知识注入 + 扰动式改写，显著降低医学术语、矛盾与语法错误带来的混淆；② **Legal Extractive Summarization**（16）用强化学习 **MemSum** 在 43 万美国法院意见上实现抽取式摘要，甚至优于 Transformer；③ **Measuring Consistency in Text‑based Financial Forecasting Models**（26）推出 **FinTrust** 检测财报预测模型对同义改写的鲁棒性，发现现有模型一致性差；④ **sustain.AI**（41）面向可持续报告的 BERT‑multi‑label 检索系统，显著提升法规匹配准确率；⑤ **Knowledge Rumination**（43）仅通过在输入前加 “As far as I know” 提示，即可激活 PLM 隐式知识，提升 Commonsense 推理与 GLUE 表现；⑥ **Comparing Variation in Tokenizer Outputs**（44）系统评估 8 种常用 biomedical tokenizer 在 24 条挑刺句子上的差异，指出关键医学实体易受分词差异影响；⑦ **Interpretability at Scale: Identifying Causal Mechanisms in Alpaca**（47）提出 **Boundless DAS**，在 7B Alpaca 中发现两层布尔变量即可解释其数值推理；⑧ **Memorization for Good**（55）把 LLM 记忆转化为对称加密方案；⑨ **Semantic Composition…**（58）通过多项方法（WinogroundVQA、Syntactic MeanPool 等）提升视觉‑语言模型的组合推理能力。 |

> **整体印象**：本日 cs.CL 版面呈现“**从模型内部公平性到跨语言稀疏资源再到大模型可解释性**”的全链路研究。尤其是：① 对政治/社会偏见的量化测评进入成熟阶段；② 参数高效微调、模型回收与小模型插件化成为降低大模型进入门槛的热点；③ 多模态、跨语言、知识图谱的 **持续学习/ schema‑adaptable** 需求日益迫切；④ 大量新数据集（C‑Eval、SuperDialseg、Taxi1500、PMIndiaSum、MeeQA 等）为评估提供了更细粒度的真实场景。  

---

## 二、代表性工作深度解读  

### 1. **从预训练数据到下游任务的政治偏见追踪**（Paper 1）  
- **任务**：量化语言模型（LM）在 **hate speech** 与 **misinformation detection** 两高风险任务中的政治偏见与公平性。  
- **方法**：  
  1. **偏见度量**：在社会（左‑右）与经济（亲‑反）两轴上构造词汇‑句子对，利用 LM 生成概率差异评估倾向；  
  2. **公平性评估**：将上述偏见特征加入下游模型的特征空间，比较模型在不同政治倾向子集上的表现差异。  
- **实验**：使用多源预训练语料（新闻、论坛、书籍、维基），在公开的仇恨言论与假新闻数据集上验证。  
- **结论**：预训练 LM 的政治倾向显著放大到下游任务，导致预测误差在不同政治立场间不均衡。作者呼吁在数据采集、预训练阶段加入 **bias‑mitigation** 技术（如对抗学习、混合抽样）。  

### 2. **LoRA + 层剪枝
