# 2021-07-05 · cs.CL · Part 1/1

> 论文数：15 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑07‑05 cs.CL（计算语言学）当日研究动态报告  

**数据来源**：本次统计涵盖 arXiv 2021‑07‑05 当日发布的 15 篇 cs.CL 论文（全部标题＋摘要）。报告全部基于摘要内容撰写，未进行任何猜测或创造。  

---

## 1. 热点方向概览  

| 方向 | 代表论文 | 关注的核心议题 |
|------|----------|----------------|
| **模型鲁棒性与偏见** | ① “Doing Good or Doing Right?”、⑩ “Experiments with adversarial attacks on text genres” | 语义相似性偏差、对抗攻击、对话/体裁分类的可靠性 |
| **低资源语言的语义任务** | ③ “Contradiction Detection in Persian Text”、④ “A Knowledge‑based Approach for Answering Complex Questions in Persian” | 规则‑+‑BERT 混合、知识图谱驱动的复杂问答、数据稀缺下的迁移学习 |
| **知识增强与大规模预训练** | ⑦ “ERNIE 3.0”、⑧ “FaVIQ”、⑭ “Injecting Knowledge Base Information into End‑to‑End Joint IE” | 将知识图谱/外部事实注入语言模型、构建更具行业适用性的验证数据集 |
| **可适应计算与效率提升** | ⑤ “Training Adaptive Computation for Open‑Domain QA with Computational Constraints”、⑪ “Instant One‑Shot Word‑Learning for Context‑Specific Neural Seq2Seq ASR” | 固定基模型进行计算路径学习、即时记忆扩展以解决 OOV 问题 |
| **信息抽取、多任务联合** | ⑬ “Weakly Supervised Named Entity Tagging with Learnable Logical Rules”、⑭ 同上、⑧ FaVIQ（事实验证） | 弱监督规则学习、KB 融合、跨任务（NER/RE/Co‑ref）联合建模 |
| **评估方法的可靠性** | ⑨ “Is Automated Topic Model Evaluation Broken?”、⑧ FaVIQ（评估基准）、⑫ “Sarcasm Detection: A Comparative Study” | 自动度量（coherence、BLEU）与人工标注的一致性危机 |
| **对话与语音理解** | ⑮ “What Helps Transformers Recognize Conversational Structure?”、⑪ 瞬时词汇学习的 ASR | 对话行为标签、标点与上下文的重要性、端到端 ASR 的词汇记忆机制 |
| **综述与基准** | ⑥ “A Survey on Deep Learning Event Extraction” | 对事件抽取的整体图景进行梳理，为后续工作提供参考框架 |

---

## 2. 代表性工作详解  

### 2.1 模型鲁棒性与偏见  
- **① Doing Good or Doing Right?**  
  - 揭示了当前 **COPA**（Choice of Plausible Alternatives）模型在语义相似性（semantic similarity）上的系统性偏差：模型往往把词汇相近的选项误判为因果关系。  
  - 通过构造 **BCOPA‑CE**（Balanced COPA – Counterfactual Effects）数据集，展示了在 token 分布均衡且因果线索更难捕捉的条件下，现有模型的显著性能下降。  
  - 提出一种 **正则化损失（regularization loss）**，仅需在训练时额外添加即可显著提升模型在 BCOPA‑CE 上的鲁棒性，同时提升对未见因果关系的泛化能力。  

- **⑩ Experiments with adversarial attacks on text genres**  
  - 关注 **genre classification** 场景下的对抗脆弱性。  
  - 发现基于 **tf‑idf** 的关键词替换攻击对 **XLM‑RoBERTa** 等强模型几乎不起作用；而使用 **TextFooler** 等基于词向量的嵌入替换算法能够在相当比例的样本上成功翻转预测。  
  - 通过实验说明 **训练语料的主题偏置** 会导致模型将特定主题词误认为体裁特征，从而放大对抗攻击的效果。  

**共性**：两篇工作均指出当前预训练模型在 “表面相似” 的线索上产生偏倚，并通过针对性数据集或攻击手段验证了这种偏差。  
**差异**：①侧重因果推理任务的评估与正则化改进；⑩则聚焦体裁识别的对抗鲁棒性，对攻击技术进行了系统评估。

### 2.2 低资源语言（波斯语）语义任务  
- **③ Contradiction Detection in Persian Text**  
  - 同时实现了 **规则基（rule‑based）** 与 **BERT‑base** 两套系统。  
  - 规则基使用 **Frequent Rule Mining** 从开发集抽取冲突/反义规则，针对 **否定** 类别可达到约 **90 %** 的 F‑measure，整体平均 **76 %**。  
  - 采用翻译后数据训练的 **BERT‑base** 深度模型取得 **73 %**（略低于规则基），二者融合后得到 **≈80 %** 的总体性能。  

- **④ A Knowledge‑based Approach for Answering Complex Questions in Persian**  
  - 构建 **PeCoQ**（Persian Complex Question）数据集，并利用 **Farsbase**（波斯语知识图谱）进行 **多约束 / 多跳** 推理。  
  - 首先通过 **Multilingual‑BERT** 对候选逻辑形式进行排序，再从知识图谱中抽取答案。  
  - 实验显示该方法在 **复杂问答（CQA）** 任务上显著优于同类基线，验证了知识图谱与深度模型结合的有效性。  

**共性**：两篇均针对波斯语资源稀缺的痛点，探索 **规则‑神经混合** 与 **知识图谱驱动** 两条提升路径。  
**差异**：③重点在 **语义矛盾检测**（二分类/多类），侧重规则抽取与小规模 BERT 微调；④则处理 **多跳推理** 与 **逻辑形式生成**，强调知识图谱在答案检索中的作用。

### 2.3 大规模知识增强预训练与事实验证  
- **⑦ ERNIE 3.0**  
  - 规模 **10 B** 参数，融合 **自回归（auto‑regressive）** 与 **自编码（auto‑encoding）** 两大网络结构，实现统一的预训练框架。  
  - 训练语料 **4 TB**，包含纯文本与大规模 **知识图谱**（结构化事实）。  
  - 在 **54 个中文任务** 上刷新领先记录，英文模型在 **SuperGLUE** 上取得 **90.6 %**（超越人类 0.8 %）。  

- **⑧ FaVIQ**  
  - 构建 **188 k** 条基于 **信息检索式疑问（information‑seeking questions）** 的事实验证 Claims，利用问题的歧义性自动生成 **真/假** 两类声明。  
  - 数据具备 **自然语言**、**低词汇偏差** 的特性，并且要求对证据进行完整理解。  
  - 结果显示现有 SOTA 验证模型仍远未解决该任务；在此数据上微调后能够显著提升在 **专业 fact‑checking** 场景中的表现（相对 **FEVER** 数据提升 **最高 17 %**）。  

- **⑭ Injecting Knowledge Base Information into End‑to‑End Joint IE**  
  - 在 **实体识别 / 关系抽取 / 指代消解** 三任务的联合模型中，引入 **KB 实体向量**（来源于 Wikipedia 超链接文本或 Wikidata 知识图谱）。  
  - 两种融合方式：① 基于 **先验概率的加权平均**，② **Attention** 机制对候选实体进行动态加权。  
  - 实验在两个数据集上提升 **最高 5 %** F1，且 **Attention** 方案在解释性上更具优势。  

**共性**：三篇均在 **知识的显式引入** 上作出创新，证明外部结构化信息能够显著提升语言模型在 **推理、验证** 等高层次任务上的表现。  
**差异**：ERNIE 3.0属于 **大模型预训练层面** 的全局知识融合；FaVIQ侧重 **数据层面的事实验证基准**；⑭则在 **下游信息抽取任务** 中通过 **实体链接** 实现细粒度的知识注入。

### 2.4 可适应计算与高效问答  
- **⑤ Training Adaptive Computation for Open‑Domain QA with Computational Constraints**  
  - 提出 **Adaptive Passage Encoder (APE)**：在保持底层 ODQA（Open‑Domain QA）模型参数不变的前提下，引入 **层级计算策略（layer‑by‑layer AC policy）**，学习在不同段落上动态决定计算深度。  
  - 在两套 ODQA 基准上实现 **准确率提升**（相较于同类 AC 方法）且可在 **单 GPU** 完成训练，显著降低了对算力的门槛。  

- **⑪ Instant One‑Shot Word‑Learning for Context‑Specific Neural Seq2Seq Speech Recognition**  
  - 为端到端 ASR 引入 **词/短语记忆库** 与 **检索机制**，实现 **部署后即时增删词汇**（无需再训练）。  
  - 实验显示对 **新词（如专有名词、数字）** 的识别率提升至 **85 % 以上**，相对强基线有明显优势。  

**共性**：两篇均关注 **计算/资源受限场景** 下的模型适配性——①通过 **自适应层计算** 减少推理成本，②通过 **外部记忆** 解决 OOV 问题而不需重新训练。  
**差异**：⑤ 侧重 **阅读理解 / QA** 的 **计算路径学习**，强调 **训练效率**；⑪ 关注 **语音识别** 的 **词表扩展**，强调 **部署后可即时更新**。

### 2.5 信息抽取的弱监督与规则学习  
- **⑬ Weakly Supervised Named Entity Tagging with Learnable Logical Rules (TALLOR)**  
  - 只从 **20 条手工规则** 起步，自动**复合规则（compound rules）** 生成，提升实体边界检测的精度。  
  - 引入 **动态标签选择（dynamic label selection）**，在训练期间对伪标签进行质量控制，防止神经标注器过拟合。  
  - 在三套公开数据集上超越其他弱监督方案，甚至接近使用 **2000+ 词典** 的远程监督模型的效果。  

- **⑭（同上）** 在信息抽取的 **多任务** 联合框架中注入 **KB** 信息，展示了 **规则/知识** 与 **深度模型** 的互补性。  

### 2.6 评估方法的可靠性危机  
- **⑨ Is Automated Topic Model Evaluation Broken?**  
  - 对比 **自动话题一致性（coherence）** 与两大人类评估任务（**topic rating** 与 **word intrusion**）。  
  - 在经典 LDA 与两种 **神经话题模型** 上的实验显示，自动一致性指标往往 **与人为评估出现冲突**，导致“赢者”不一定是人类真正感知最好的模型。  
  - 同时进行元分析，指出 **基准标准化缺失**（benchmark standardization gap）在当前研究中普遍存在。  

- **⑧ FaVIQ** 通过构建更自然、少偏差的 **事实验证数据**，间接提醒社区：**数据的真实性与偏差控制** 对评估任务至关重要。  

### 2.7 对话与语音理解的细粒度分析  
- **⑮ What Helps Transformers Recognize Conversational Structure?**  
  - 使用 **XLNet** 与 **Longformer** 对 **Dialog Act Recognition**（包括分段）进行实验，取得 **DSER 8.4 %（Switchboard）** 与 **14.2 %（Meeting Recorder）** 的优秀成绩。  
  - 通过消融实验发现：  
    1. **更广的上下文** 能显著降低低频对话行为的误判；  
    2. **标点符号** 对模型性能影响极大，缺失标点会导致特定分段模式错误；  
    3. **标签集的细粒度**（如是否细化为 42 类 vs 16 类）对整体分段错误率影响不大。  
  - 结果对 **实时对话系统** 的转写与理解提供了明确的工程指引。  

- **⑪**（同上）在 ASR 中加入 **词汇记忆**，实现对 **新词即时学习**，对口语转写系统的词表更新提供了新思路。  

### 2.8 综述与趋势指引  
- **⑥ A Survey on Deep Learning Event Extraction**  
  - 提供了 **任务划分、模型范式、评测基准** 的系统化梳理，指出当前 **事件抽取** 正从 **序列标注** 向 **图结构预测** 转变，且 **跨语言、跨领域迁移** 仍是瓶颈。  

- **⑫ Sarcasm Detection: A Comparative Study**  
  - 对 **讽刺检测** 的三大范式（模式抽取、标签散列、上下文融合）进行全面回顾，指出 **数据稀缺与讽刺语义多样性** 是主要挑战，为后续 **多模态 / 跨语言讽刺检测** 奠定基础。  

---

## 3. 新颖方法深度解读  

| 方法 | 创新点 | 适用场景 | 关键实验结果 |
|------|--------|----------|--------------|
| **正则化损失（COPA）** | 在训练目标中加入语义相似性抑制项，仅需轻量修改即可缓解因果推理偏差 | 因果推理（COPA/BCOPA‑CE） | 在 BCOPA‑CE 上提升 **≈10 %** F1，通用化提升明显 |
| **Adaptive Passage Encoder (APE)** | 固定底层 ODQA 参数，仅学习 **层级计算策略**，单 GPU 可训练 | 大规模开放域问答、算力受限场景 | 在两个 ODQA 基准上 **准确率提升 2‑3 %**，计算
