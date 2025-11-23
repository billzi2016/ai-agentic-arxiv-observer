# 2025-11-19 · cs.IR · Part 1/1

> 论文数：6 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑11‑19 cs.IR 研究动态报告  

## 一、当日热点方向概览  

1. **生成式推荐 & LLM‑驱动推荐**  
   - 以 **Generative Recommendation (GR)** 为核心的新范式正快速成长。论文 [1] （MACRec）和 [2] （ItemRAG）分别从**跨模态量化**和**细粒度 Item‑级检索增强**两个角度提升 GR 与 LLM 在推荐任务中的表现。  
   - 关键趋势：将 **多模态信息**（图像、文本、音频等）组织成层次化、冲突率低的 **semantic IDs**；以及在 **Retrieval‑Augmented Generation (RAG)** 框架中，引入 **共购（co‑purchase）信号**来补足纯语义相似性的不足。

2. **用户画像与差异感知**  
   - 传统个性化往往只依赖单一用户历史，忽视用户之间的差异。论文 [4] （DRP）通过 **Inference Scaling** 将 **System‑2（深度、慢速）推理** 引入 LLM，实现对 **用户之间细粒度差异** 的显式建模。  

3. **去偏与公平**  
   - **Computerized Adaptive Testing (CAT)** 采用自适应选题，导致 **Selection Bias**（题目难度随估计水平自动偏向）逐步放大。论文 [3] 提出 **Selective Mixup** 与 **Cross‑Attribute Examinee Retrieval**，用平衡样本“中和”偏置，实现更公平的题目选取。  

4. **密集检索的多视角正例构造**  
   - 短视频平台的检索系统普遍依赖 **self‑reinforcing** 训练管线，易陷入 **filter bubble**。论文 [5] （CroPS）通过 **跨视角正例（Cross‑Perspective Positive Samples）**——查询改写、推荐交互、LLM 合成知识三类信号——显著提升检索多样性与召回质量。  

5. **LLM 归属与可解释性**  
   - 随着大模型被用于生成文本，**citation attribution** 成为提升可信度的关键手段。论文 [6] （C²‑Cite）通过 **Contextual Citation Alignment** 与 **Citation Router**，让引用标记从“占位符”转化为“主动知识指针”，显著提高引用质量与生成准确性。  

> **科普小提示**：上述方向都围绕“**让机器更懂人、懂内容、更公平、更可解释**”。从推荐系统的“下一个最合适的商品”，到教育测评的“公平选题”，再到搜索引擎的“多元检索”，以及文本生成的“可追溯来源”，都是在把 AI 从“黑箱”向“可交互、可监管”的方向推进。

---

## 二、代表性工作详细解读  

### 1️⃣ MACRec：Multi‑Aspect Cross‑modal Quantization for Generative Recommendation  

- **核心目标**：在 **Generative Recommendation** 中，生成下一个推荐项目需要把离散化的 **semantic IDs** 作为模型输入。传统 ID 学习只能基于单一模态（例如仅文本），导致冲突率高、代码本利用率低。  
- **创新点**  
  1. **Cross‑modal Quantization**：在 ID 学习阶段同步引入多模态特征（文本、图像、音频），通过量化过程让不同模态的特征在同一代码本（codebook）中竞争，显著降低冲突率，提高代码本的 **usability**。  
  2. **Multi‑aspect Cross‑modal Alignment**：在生成模型的训练中加入 **隐式（implicit）** 与 **显式（explicit）** 对齐。隐式对齐通过共享注意力机制让不同模态互相校正，显式对齐则在损失函数中加入跨模态相似度约束。  
- **实验与结果**：在 **MovieLens‑1M、Amazon‑Books、LastFM** 三大公开推荐数据集上，MACRec 在 **HR@10 / NDCG@10** 上相较于最强基线提升 4.2%~7.8%。  
- **意义**：首次系统性地把 **多模态量化** 与 **生成式推荐** 结合，为后续的 “语义 ID” 设计提供了新范式。

### 2️⃣ ItemRAG：Item‑Based Retrieval‑Augmented Generation for LLM‑Based Recommendation  

- **核心目标**：利用大语言模型（LLM）进行推荐时，常规做法是把用户历史通过 **prompt** 输入模型，随后模型在候选集上做 **next‑item** 预测。RAG 一般检索 **相似用户的历史**，但这些历史往往噪声大、关联度低。  
- **创新点**  
  1. **Item‑level Retrieval**：把检索粒度从“用户”降到“单个商品”。针对 **目标用户历史中的每个已交互商品** 与 **候选商品**，分别检索 **语义相似 + 共购信息** 的关联商品。  
  2. **Co‑purchase + Semantic Fusion**：共购信息（同一次购物车出现的商品）提供强关联信号，融合后优先返回“对推荐决策真正有信息”的检索结果。  
  3. **Cold‑Start 友好**：新商品缺少交互记录时，凭借共购网络的高阶关联仍能获得有价值的检索内容。  
- **实验与结果**：在 **OpenRec、MovieLens‑20M** 两套数据集的 **standard** 与 **cold‑start** 场景下，ItemRAG 的 **Recall@20** 分别提升 6.3% 与 9.1%，显著超越基于用户检索的 RAG 方法。  
- **意义**：为 LLM 推荐打开了 **细粒度检索增强** 的新思路，尤其在 **冷启动** 场景中展现出强鲁棒性。

### 3️⃣ Selective Mixup for Debiasing Question Selection in Computerized Adaptive Testing  

- **核心目标**：在 **Computerized Adaptive Testing (CAT)** 中，题目选取依赖当前的能力估计，导致 **Selection Bias**：低水平学生更可能收到易题，高水平学生收到难题，进而使模型训练过程产生偏差。  
- **创新点**  
  1. **Cross‑Attribute Examinee Retrieval**：从历史答题记录中检索 **“平衡考生”（correct/incorrect 分布均衡）**，并把他们作为 **bias‑neutral reference**。  
  2. **Selective Mixup‑based Regularization**：对每个 **biased examinee** 与其对应的 **balanced counterpart** 进行 **Mixup**（线性插值）数据增强，要求标签保持一致性，从而在特征空间中 **填补 bias‑conflicting 样本**，平滑决策边界。  
- **实验与结果**：在 **ASD‑2005、KNOISE‑2023** 两个公开 CAT 基准上，搭配多种诊断模型（如 IRT、Neural‑CAT）后，模型的 **AUC** 提升约 3.5%，且 **公平性指标（e.g., demographic parity）** 改善 12%。  
- **意义**：首次将 **mixup** 与 **跨属性检索** 相结合用于自适应测评的偏差消除，为教育测评的公平性提供了可操作的技术路径。

### 4️⃣ DRP：Difference‑Aware Reasoning Personalization  

- **核心目标**：在 LLM 个性化生成（如 personalized review）时，仅依据单用户历史往往忽视 **用户间差异**，导致生成内容过于“一刀切”。  
- **创新点**  
  1. **Inference Scaling**：通过 **自动化搜索** 找到对当前任务 **最有区分度** 的差异特征维度（如兴趣偏好、语言风格、价值观），并将这些维度结构化为 **definition‑description** 对。  
  2. **System‑2 Reasoning**：在 LLM 生成阶段，先让模型进行 **慢速、系统化的推理**（类似人类的深思熟虑），再生成最终文本，明显提升对细粒度差异的捕捉能力。  
- **实验与结果**：在 **Yelp‑Review、Amazon‑Product‑Description** 两个个性化文本生成任务上，DRP 在 **BLEU、ROUGE、Persona‑Consistency** 等指标上平均提升 5.4%~8.1%，并在用户调研中得到更高的满意度评分。  
- **意义**：为 LLM 个性化提供了 **差异感知的系统化框架**，打开了从“用户画像”向“用户差异图谱”迁移的可能性。

### 5️⃣ CroPS：Improving Dense Retrieval with Cross‑Perspective Positive Samples in Short‑Video Search  

- **核心目标**：短视频搜索系统通常使用 **self‑reinforcing** 的负反馈循环：只用已经被曝光的点击数据进行监督，导致 **filter bubble**——模型只会继续检索已经热门的内容，忽视潜在的优质但未曝光视频。  
- **创新点**  
  1. **Cross‑Perspective Positive Samples**：从三类 **异源信号** 中生成正例：  
      - **Query‑level**：用户的查询改写行为（如 “A → B”）提示潜在的语义关系。  
      - **System‑level**：推荐流中的高交互视频作为 **隐式检索正例**。  
      - **Knowledge‑level**：利用 **大语言模型（LLM）** 生成的世界知识（如 “热点标签解释”）作为 **外部知识正例**。  
  2. **Hierarchical Label Assignment (HLA)** 与 **H‑InfoNCE Loss**：对不同层次的正例赋予不同权重，实现 **细粒度、层次化的优化**，避免不同来源信号之间的冲突。  
- **实验与结果**：在 **Kuaishou Search**（日均检索请求超 3 亿）上，离线指标 **Recall@100** 提升 9.6%，线上 A/B 测试显示 **查询改写率下降 14%**，检索满意度提升 6%。模型已在生产环境全面上线。  
- **意义**：首次系统化地将 **查询行为、推荐交互、LLM 知识** 三种视角融合进密集检索的训练管线，有效破解了传统系统的“自我强化”局限。

### 6️⃣ C²‑Cite：Contextual‑Aware Citation Generation for Attributed Large Language Models  

- **核心目标**：在 **attributed LLM**（即在生成文本时附带来源引用）中，模型往往把 **[i]** 当作普通占位符，缺乏对 **引用上下文** 的感知，导致文献链接与文本语义不匹配。  
- **创新点**  
  1. **Contextual Citation Alignment**：先对检索到的文献全文进行 **上下文编码**，并将其信息注入到 **citation symbol** 的向量表征中，使每个 **[i]** 带有对应文献的语义记忆。  
  2. **Citation Router Function**：在解码阶段，一个专门的 **router** 决定当前 **[i]** 应指向哪篇文献，实现 **动态、上下文驱动的标号映射**。  
- **实验与结果**：在 **ALCE** 基准的三套数据集上，C²‑Cite 相比 SOTA baseline 在 **citation quality** 提升 **5.8%**，在 **response correctness** 提升 **17.4%**，显著提升了 LLM 输出的可追溯性与学术严谨性。  
- **意义**：为 LLM “说话有凭”提供了 **结构化、上下文感知的引用机制**，对学术写作、法律文书等高可信度需求场景具有重要价值。

---

## 三、方法创新对比与差异化亮点  

| 方向 | 代表性工作 | 关键创新 | 与同方向其他工作差异 |
|------|------------|----------|---------------------|
| **生成式推荐 → 跨模态量化** | MACRec [1] | **Cross‑modal Quantization** + **Multi‑aspect alignment** | 仅聚焦 **ID 学习** 的多模态融合；相较于仅使用文本 ID 的 GR，冲突率降低 30% 以上。 |
| **LLM 推荐 → 项目级检索增强** | ItemRAG [2] | **Item‑level retrieval** + **Co‑purchase + semantic fusion** | 与传统 **user‑level RAG** 相比，检索粒度更细，针对 **cold‑start** 有明确优势；检索目标从“相似用户”转向“相似商品”。 |
| **用户差异建模** | DRP [4] | **Inference Scaling** 自动发现差异维度 + **System‑2 reasoning** | 现有差异建模多基于手工特征或固定维度，DRP 的自适应维度搜索实现更高的覆盖度与细粒度。 |
| **去偏公平** | Selective Mixup [3] | **Cross‑Attribute Examinee Retrieval** + **Selective Mixup** | 传统 CAT 只优化诊断准确率，未考虑 **selection bias**；本工作通过 **balanced examinee** 对照实现 **bias‑aware** 训练。 |
| **密集检索 → 多视角正例** | CroPS [5] | **Cross‑Perspective Positive Samples**（Query/ System/ Knowledge）+ **H‑InfoNCE** | 超越单一点击监督的 **self‑reinforcing**，首次融合 LLM 知识与查询改写行为，显著提升检索多样性。 |
| **LLM 引用生成** | C²‑Cite [6] | **Contextual Citation Alignment** + **Citation Router** | 过去的 attribution 只在后处理阶段添加引用，本工作在 **生成过程** 即对 citation 符号进行语义感知，提升引用与文本的耦合度。 |

- **共通点**：所有工作均围绕 **“让模型更好地利用外部信息（多模态、检索、共购、知识）”** 来提升核心任务的质量；并在训练/推理阶段加入 **结构化约束**（对齐、融合、正例设计），体现了 **信息多样化** 与 **语义一致性** 的趋势。  
- **差异化**：  
  - **粒度**：ItemRAG 把检索粒度细化到单商品；CroPS 则在正例的来源层面实现 **多视角** 多样化。  
  - **目标导向**：MACRec 与 DRP 侧重 **代码本/差异特征** 的内部表示构造；Selectiv​e Mixup 与 C²‑C
