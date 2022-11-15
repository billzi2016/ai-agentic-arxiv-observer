# 2022-11-14 · cs.CL · Part 1/1

> 论文数：39 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑11‑14 计算语言学（cs.CL）每日研究动态报告**  
（共 39 篇 arXiv 论文，全文基于摘要信息撰写，未进行任何推断或捏造）

---

## Ⅰ. 本日热点方向概览  

| 方向 | 论文数量 | 代表性贡献 |
|------|----------|------------|
| **知识图谱 / 外部常识融合** | 2 | ① 用 **ALBERT+Knowledge Graph Encoder** 直接在模型内部注入 KG 信息；② 通过 **schema graph expansion** 提升 CommonsenseQA 表现。 |
| **可控/指导式文本生成** | 4 | 包括 **Citation‑sentence 可控生成**、**Style‑Transfer 中的 RLM**、**Attention‑regularized多样性生成** 与 **Minimum Bayes Risk 解码**，均在生成过程加入明确的约束或优化目标。 |
| **检索增强的生成 & 生成式 QA** | 2 | **R‑GQA** 通过检索相似 QA 对作为 prompt 进行事件论元抽取；**Curved Contrastive Learning (CCL)** 用相对距离学习提升多轮对话规划能力。 |
| **语义/事实探知 (Prompt / Probing)** | 2 | **SPE** 提出对称 Prompt 以同步推动 subject‑object 预测；**Skill‑Neuron** 发现 Transformer 中“任务技能”对应的神经元。 |
| **鲁棒性 / 对抗训练** | 2 | **Efficient Adversarial Training with Robust Early‑Bird Tickets** 通过早期子网加速对抗训练；**Numerical QA Robustness Diagnosis** 系统性评估数值推理模型的脆弱点。 |
| **自监督语音表示** | 1 | **MT4SSL** 将离线/在线两类目标统一为多任务学习框架，显著提升 LibriSpeech 表现。 |
| **大规模标注资源** | 2 | **MAVEN‑ERE** 构建覆盖共指、时间、因果、子事件四大关系的统一事件关系数据集；**UGIF‑DataSet** 提供多语言 UI‑grounded 指令数据。 |
| **跨模态 / 多图/多媒体** | 2 | **Multi‑VQG** 从图像序列生成富有情境的问题；**Visual‑enhanced Relation Extraction** 深度分析视觉信息在关系抽取中的实际贡献。 |
| **医学/健康文本处理** | 2 | **BHC Summarisation** 融合 SNOMED 本体进行出院小结自动化；**Semantic Decomposition for EHR (H‑BERT)** 通过代码层级图结构提升疾病预测。 |
| **多语言 / 代码混合** | 4 | 包括 **Multilingual‑Code‑mixed QA**, **CST5**（代码切换数据增强），**Language‑agnostic Code‑Mixing Augmentation**，以及 **MoralDirection 多语言道德偏差** 研究。 |
| **模型公平、偏见与可解释性** | 3 | **Gender Debiasing without Performance Drop**, **Moral bias in multilingual LMs**, **Calibration in Semantic Parsing**。 |
| **其它创新** | 8 | 包含 **Parsing as Tagging** 统一框架、**Authorship Attribution**, **Hope Speech Detection**, **Children’s Speech Recognition**, **Patent Taxonomy**, **Clinical Summarisation**, **Explainability vs Hardness**, **Aspect‑Based Sentiment Generation** 等。  

总体来看，**“在大型预训练模型上加入外部结构信息（知识图谱、医学本体、视觉图谱）”** 与 **“通过检索或对称/约束 Prompt 实现更可控的生成”** 是两条最活跃的技术线路；同时，**对模型鲁棒性、偏见与可解释性的系统评估** 正在形成新的研究热点。

---

## II. 代表性工作深度解读  

### 1. 知识图谱与常识问答  
- **论文 [1]**《ALBERT with Knowledge Graph Encoder…》  
  - **核心**：在轻量版的 **ALBERT** 上叠加 **Knowledge Graph Encoder**，并提出 **schema graph expansion**（对原始 KG 进行结构扩展）。  
  - **创新点**：首次在 **ALBERT** 中直接嵌入显式 KG 语义，相比 KagNet、MHGRN 等仅在后期融合的方式，改进了 CommonsenseQA 上的准确率。  
 ‑ **实验**：在 CommonsenseQA 数据集上对比 KagNet、MHGRN，取得显著提升。  

### 2. 可控引用句生成  
- **论文 [2]**《Controllable Citation Sentence Generation with Language Models》  
  - **核心**：将 **手稿上下文 + 被引用文献上下文 + 控制属性** 编码进统一模板，随后在语言模型上进行 **next‑token 预测** 微调。  
  - **控制属性**：① 引用意图（背景、对比等），② 必须出现的关键词。  
  - **优化**：使用 **Proximal Policy Optimization (PPO)** 对可控性度量直接进行强化学习，提升属性满足度。  

### 3. 检索增强的生成式 QA（事件论元抽取）  
- **论文 [3]**《Retrieval‑Augmented Generative Question Answering for Event Argument Extraction》  
  - **核心**：把 **最相似的 QA 对** 通过检索作为 **Prompt** 注入生成式 QA 模型，直接把论元视作答案进行解码。  
  - **亮点**：通过 **JointEnc** 的聚类采样提升 few‑shot 情境下的表现；在全监督、域转移、few‑shot 三种设置上均显著优于既往抽取或生成基线。  

### 4. 对称 Prompt 提升事实探知  
- **论文 [4]**《SPE: Symmetrical Prompt Enhancement for Fact Probing》  
  - **核心**：针对 **subject → object** 与 **object → subject** 两种事实查询，构造 **对称连续 Prompt**，让模型在两方向上共享语义信息。  
  - **结果**：在 LAMA 数据集上相较于传统离散/连续 Prompt 方法提升显著，证明对称性在事实记忆任务中的价值。  

### 5. 交互式机器翻译的约束解码  
- **论文 [5]**《Easy Guided Decoding in Providing Suggestions for Interactive Machine Translation》  
  - **核心**：提出 **Prefix‑Suffix Guided Decoding (PSGD)**，在不额外训练的前提下利用 NMT 的参数化目标函数实现 **词汇约束解码**。  
  - **性能**：在 WeTS 与 WMT‑2022 Translation Suggestion 两套基准上分别提升 **10.87 / 8.62 BLEU**，并将解码时间降低约 **63 %**。  

### 6. 医疗文本的概括与本体引导  
- **论文 [6]**《Discharge Summary Hospital Course Summarisation…》  
  - **任务**：从多文档电子健康记录中生成 **Brief Hospital Course (BHC)** 摘要。  
  - **方法**：对比 **抽取式**、**生成式**、以及 **融合 SNOMED 本体的 Ensembled 模型**。后者在两个真实临床数据集上表现最佳，说明医学本体可显著提升摘要生成的临床准确性。  

### 7. 对话摘要中的遗漏检测  
- **论文 [7]**《Towards Understanding Omission in Dialogue Summarization》  
  - **贡献**：发布 **OLDS** 数据集，提供对话中被摘要遗漏的 **精细标签**。实验表明，使用真实遗漏标签可大幅提升对话摘要质量。  
  - **后续**：提出 **omission detection** 任务，鼓励社区开发专门的遗漏检测模型。  

### 8. 注意力稀疏化促进文本多样性  
- **论文 [8]**《Evade the Trap of Mediocrity…》  
  - **核心**：通过 **Attention Regularization Loss** 强化注意力分布的 **尖锐度**（稀疏化），从而减轻“平庸陷阱”。  
  - **理论**：将稀疏化解释为 **贝叶斯近似** 的后验注意力学习，实验覆盖 **条件 / 无条件生成** 多任务，均显著提升 **多样性/新颖性** 而不牺牲流畅度。  

### 9. 早期鲁棒子网加速对抗训练  
- **论文 [9]**《Efficient Adversarial Training with Robust Early‑Bird Tickets》  
  - **发现**：对抗训练的 **鲁棒连通模式** 在 **0.15‑0.3 epoch** 即出现。  
  - **方法**：在此阶段搜索 **结构化稀疏子网（early‑bird tickets）**，随后仅对子网进行对抗微调。  
  - **效果**：相较于最先进的对抗训练实现 **7‑13 倍** 训练加速，鲁棒性保持或略有提升。  

### 10. 多目标自监督语音学习  
- **论文 [10]**《MT4SSL: Boosting Self‑Supervised Speech Representation Learning…》  
  - **框架**：把 **离线目标提取器 (Off‑TE)**（K‑means）与 **在线目标提取器 (On‑TE)**（教师网络）统一进 **多任务学习**。  
  - **成果**：在 **LibriSpeech** 基准上显著超越已有 SSL 方法，且使用双目标时收敛更快，展示了 **多目标 SSL** 的潜力。  

### 11. 统一大型事件关系数据集  
- **论文 [11]**《MAVEN‑ERE: A Unified Large‑scale Dataset…》  
  - **规模**：包括 **103 k** 共指链、**1.2 M** 时间关系、**58 k** 因果关系与 **16 k** 子事件关系，数据量是现有公开 ERE 数据集的 **10 倍以上**。  
  - **意义**：提供统一标注，使模型能够 **联合学习** 四类关系，实验显示 **关系交互** 能提升整体抽取性能。  

### 12. 替换式语言模型用于风格迁移  
- **论文 [12]**《Replacing Language Model for Style Transfer》  
  - **机制**：对源句子每个 token **autoregressively 替换** 为意义相同但风格不同的 span；新 span 通过 **非自回归 masked LM** 生成，以保留局部语义。  
  - **优势**：兼具 **自回归的灵活性** 与 **非自回归的局部准确性**，在多个实际风格迁移数据集上优于现有基线。  

### 13. 把句法解析视作标注任务  
- **论文 [13]**《On Parsing as Tagging》  
  - **贡献**：统一 **线性化‑学习‑解码** 三步，将 **tetratagging** 与 **shift‑reduce** 解析等方案映射到统一框架。  
  - **实验**：在英语言料及 8 种语言的实验表明，**线性化方式** 对最终解析准确率影响最大。  

### 14. “Skill Neurons”——任务技能的网络单元  
- **论文 [14]**《Finding Skill Neurons in Pre‑trained Transformer‑based Language Models》  
  - **发现**：在 **Prompt‑tuning** 后，一些神经元的激活可高度预测任务标签，这些被称为 **Skill Neurons**。  
  - **实验**：扰动这些神经元会显著下降任务性能；不同任务的 Skill Neuron 分布相似度反映任务相似性。  
  - **应用**：可用于 **网络剪枝**、**任务迁移可行性评估** 等。  

### 15. 性别偏见去除不损性能的理论解释  
- **论文 [15]**《Does Debiasing Inevitably Degrade the Model Performance》  
  - **理论**：构建 **因果图模型** 阐释三类性别偏见产生机制，并说明多数去偏方法导致性能下降的根本原因。  
  - **新方法**：基于 **因果检测微调**（Causality‑Detection Fine‑tuning），在缓解性别偏见的同时 **保持甚至提升** 原有任务成绩。  

### 16. 多图视觉问答（VQG）  
- **论文 [16]**《Multi‑VQG: Generating Engaging Questions for Multiple Images》  
  - **数据**：新建 **MVQG** 数据集，包含多图序列与对应的“引发兴趣”的问题。  
  - **模型**：提供 **端到端** 与 **双阶段** 基线，结果显示 **跨图情境建模**（即“构造故事”）是生成有趣问题的关键。  

### 17. 语义解析的置信度校准  
- **论文 [17]**《Calibrated Interpretation: Confidence Estimation in Semantic Parsing》  
  - **任务**：对 **可执行语义解析**（将自然语言翻译成程序）模型的 **概率校准** 进行系统评估。  
  - **发现**：不同模型/数据集的 **校准误差** 差异明显，作者提供 **校准度量库** 与 **基于置信度的挑战集**，为后续安全评估提供基准。  

### 18. 数值问答的鲁棒性诊断  
- **论文 [18]**《Towards Robust Numerical Question Answering…》  
  - **方法**：设计一系列 **数值能力扰动**（如额外数字、语言变化等）对现有模型进行压力测试。  
  - **结果**：如 **Graph2Tree** 在 “Extra” 扰动下准确率下降 **53.83%**；**BART** 在 “Language” 扰动上下降 **13.80%**。  
  - **启示**：当前数值 QA 仍缺乏稳健的数值推理能力，数据增强是潜在的改进方向。  

### 19. Covid‑19 机器翻译任务报告  
- **论文 [19]**《Findings of the Covid‑19 ML
