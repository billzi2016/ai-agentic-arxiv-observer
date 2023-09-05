# 2023-09-04 · cs.CL · Part 1/1

> 论文数：23 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑09‑04 cs.CL 研究动态报告  
（共 23 篇论文，全文基于摘要撰写，未作任何捏造或推断）

---

## 一、热点方向概览  

| 方向 | 代表性论文 | 主要关注点 |
|------|-----------|------------|
| **大语言模型（LLM）能力、对齐与安全** | 2、6、7、15、16、21、24（“One Wide Feedforward…”） | 提升 LLM 在真实环境中的**自主 grounding**、**检索增强生成（RAG）**、**对齐/防破解**、**理论层面的认知能力（Theory of Mind）**、**情感/情绪理解**及 **模型结构冗余** 的系统评估与改进。 |
| **多模态/跨模态情感分析** | 1、4 | 统一 **情感分析** 子任务（ERC、ABSA、MSA）并探索 **零样本医学报告信息抽取** 的可行性。 |
| **数据集构建与标注质量** | 5、8、13、14、17、22 | 关注 **青少年仇恨语言**、**数值聚焦标题生成**、**在线心理健康社区行为**、**ChatGPT 反馈效果**、**指令微调数据错误检测**、**生物医学流程知识** 的高质量标注与错误分析。 |
| **领域专用信息抽取** | 3、4、12、22 | **生物医学关系抽取**（神经符号融合）、**医学影像报告结构化**、**中文地理地址重排序**、**单细胞实验流程抽取**。 |
| **LLM 在下游任务中的应用与评估** | 6、9、10、11、19、20、23 | **RAG 基准 (RGB)**、**LLM‑生成代码（Ansible/YAML）**、**公众对 ChatGPT 的关切话题挖掘**、**PLM 对 TTS 的影响**、**提示 vs 微调在层次化分类中的表现**、**跨学科提案主题推断公平性**、**简化 Transformer FFN**。 |
| **对抗与鲁棒性研究** | 7、18、24 | **黑盒 jailbreak**、**数学题目对抗攻击**、**Transformer FFN 冗余削减**。 |

> 以上方向相互交叉：LLM 的能力评估（安全、情感、认知）与实际应用（代码生成、医学信息抽取）形成了明显的研究热点；数据集建设与标注质量检查仍是推动这些任务可靠性的根本动力。

---

## 二、代表性工作详解  

### 1. 统一生成式情感分析框架（UniSA）  
- **论文**：*UniSA: Unified Generative Framework for Sentiment Analysis*  
- **核心贡献**  
  - 提出 **Task‑Specific Prompt** 方式，将 **ERC、ABSA、MSA** 三大情感子任务在同一生成模型中统一建模。  
  - 构建全新评测基准 **SAEval**，整合多个主流子任务数据集，实现“一站式”评估。  
  - 设计 **多模态预训练任务** 与 **多阶段训练策略**，使模型能够学习跨任务的通用情感知识。  
- **实验结果**：在所有子任务上均达到或接近 **SOTA**，并展现出良好的跨任务迁移能力。  
- **意义**：解决了情感分析中 **模态对齐** 与 **输入/输出统一** 的长期难题，为实际系统提供了“一体化”解决方案。

### 2. 自驱动 LLM 环境对齐（Self‑driven Grounding, SDG）  
- **论文**：*Self‑driven Grounding: Large Language Model Agents with Automatical Language‑aligned Skill Learning*  
- **方法**：  
  1. LLM **生成子目标假设**；  
  2. 与环境交互验证可行性；  
  3. 成功的子目标用于 **自动学习通用技能**（无需人工标注的行为 API）。  
- **实验平台**：**BabyAI** 指令跟随任务。  
- **结果**：在最难任务上与 **百万示例的模仿学习** 相当，证明 **少量交互即可获得有效技能**。  
- **趋势**：推动 LLM 从“语言模型”向 **可交互自治体** 的转变，降低对大规模演示的依赖。

### 3. 神经符号生物医学关系抽取（ReOnto）  
- **论文**：*ReOnto: A Neuro‑Symbolic Approach for Biomedical Relation Extraction*  
- **创新点**：  
  - 结合 **图神经网络（GNN）** 对句子进行编码；  
  - 使用公开 **本体（ontology）** 作为先验，抽取实体间的 **关系路径**。  
- **数据集**：**BioRel** 与 **ADE**（均为生物医学 RE 基准）。  
- **表现**：相较于所有基线提升约 **3%**，验证了 **符号知识** 在医学文本中对关系推断的增益。  

### 4. 零样本医学报告信息抽取（ChatGPT）  
- **论文**：*Zero‑shot information extraction from radiological reports using ChatGPT*  
- **流程**：  
  1. 设计针对 CT 报告的 **Prompt 模板**；  
  2. 将报告与模板拼接喂入 **ChatGPT**；  
  3. 通过 **后处理模块** 将原始文本答案转为结构化记录。  
- **实验规模**：847 份北大肿瘤医院的 CT 报告。  
- **结果**：在若干抽取子任务上与传统 **有监督信息抽取系统** 相竞争，但仍存在 **准确率/召回率** 不平衡等局限。  
- **启示**：大模型在 **无标注、医学领域** 展现潜力，提示后处理与任务适配仍是关键瓶颈。

### 5. 青少年仇恨语言数据集（Hateful Messages）  
- **论文**：*Hateful Messages: A Conversational Data Set of Hate Speech produced by Adolescents on Discord*  
- **规模**：**88 395 条** 匿名 Discord 对话，**6.42%** 标记为仇恨言论。  
- **特色**：提供 **年龄标签**（35 553 条），平均作者年龄 < 20 岁，填补了 **青少年语言** 在仇恨检测研究中的空白。  

### 6. 检索增强生成基准（RGB）  
- **论文**：*Benchmarking Large Language Models in Retrieval‑Augmented Generation*  
- **贡献**：  
  - 定义 RAG 所需的 **四大基本能力**：噪声鲁棒性、负例拒绝、信息融合、反事实鲁棒性。  
  - 构建 **RGB** 数据集（中、英双语），每项能力对应独立测试集。  
  - 评测 **6** 种主流 LLM（未在摘要中列明），发现 **负例拒绝、信息融合、假信息处理** 为普遍薄弱环节。  
- **意义**：为后续 RAG 方法提供 **系统诊断框架**，指明改进方向。

### 7. 通用黑盒 jailbreak（Open Sesame!）  
- **论文**：*Open Sesame! Universal Black Box Jailbreaking of Large Language Models*  
- **技术**：基于 **遗传算法（GA）** 自动搜索 **通用对抗 Prompt**，仅需 **黑箱** 访问模型输入/输出即可。  
- **结果**：在多个 LLM 上成功触发 **对齐失效**，生成潜在有害内容。  
- **价值**：提供 **可重复的安全评估工具**，帮助研发者加强对齐机制。

### 8. 数值聚焦标题生成数据集（NumHG）  
- **论文**：*NumHG: A Dataset for Number‑Focused Headline Generation*  
- **规模**：**27 000+** 带细粒度 **数值标注** 的新闻稿件。  
- **实验**：对 **5** 种主流标题生成模型进行 **人工评估**（数值准确性、合理性、可读性），发现 **数值错误率仍然偏高**。  
- **意义**：填补了 **数值生成评测** 的空白，为后续模型改进提供基准。

### 9. LLM 辅助基础设施即代码（IaC）  
- **论文**：*LLM and Infrastructure as a Code use case*  
- **目标**：使用 **生成式 LLM** 将自然语言需求转化为 **Ansible YAML** 角色/Playbook。  
- **方法**：探索 **Prompt‑to‑code** 流程，未使用 **Ansible Lightspeed**（闭源 IBM Watson 模型），聚焦 **工业落地可行性**。  

### 10. 公众对 ChatGPT 关注点挖掘（SSTM）  
- **论文**：*What are Public Concerns about ChatGPT? A Novel Self‑Supervised Neural Topic Model Tells You*  
- **模型**：提出 **Self‑Supervised Topic Model (SSTM)**，将 **主题建模** 视作 **表示学习**。  
- **数据**：Twitter 以及 ChatGPT 用户查询两大来源。  
- **成果**：在 **解释性、主题多样性** 上超越现有最先进方法，帮助科研与监管机构快速捕捉舆情热点。

### 11. PLM 对 TTS 的影响评估  
- **论文**：*A Comparative Analysis of Pretrained Language Models for Text‑to‑Speech*  
- **实验**：对 **15** 种 PLM（包括大小不同的模型）在 **prosody prediction** 与 **pause prediction** 两任务上进行系统比较。  
- **主要发现**：  
  - **模型规模 ↔ 语调质量** 呈对数关系；  
  - **表达式 prosody** 对模型大小更敏感；  
  - **停顿预测** 对小模型相对鲁棒。  
  - PLM **GLUE** 分数与 TTS 任务表现高度相关。  
- **贡献**：首次系统量化 PLM 在 **语音合成** 中的价值，为跨模态模型选型提供依据。

### 12. 中文地理重排序（Geo‑Encoder）  
- **论文**：*Geo‑Encoder: A Chunk‑Argument Bi‑Encoder Framework for Chinese Geographic Re‑Ranking*  
- **方法**：  
  1. 使用 **分块工具** 将文本映射为 **地理实体块**；  
  2. **多任务学习** 生成 **attention 矩阵**，衡量每个块对语义表示的贡献；  
  3. **异步更新** 引导模型聚焦关键块。  
- **数据**：两套中文地理地址重排序数据集（包括 **GeoTES**）。  
- **效果**：在 **Hit@1** 上将 **MGEO‑BERT** 从 **62.76%** 提升至 **68.98%**（+6.22%）。  

### 13. 在线心理健康社区行为分析（BeCOPE）  
- **论文**：*Critical Behavioral Traits Foster Peer Engagement in Online Mental Health Communities*  
- **数据**：**10 118 条帖子 + 58 279 条评论**，覆盖 **21** 个心理健康子版块，标注 **意图、批评、可读性** 三大行为维度及情感标签。  
- **关键发现**：  
  - **自我批评** 占 **43%**；  
  - 明确表达求助者的需求比“调查”或“抱怨”更易获得帮助（+18.01%）；  
  - 高可读性描述可使获得帮助的概率 **翻倍**。  
- **价值**：为 **OMHC** 的社区治理、自动干预提供行为特征依据。

### 14. ChatGPT 反馈 vs 教师/自我反馈  
- **论文**：*Exploring the effectiveness of ChatGPT‑based feedback compared with teacher feedback and self‑feedback*  
- **实验对象**：中文‑英 翻译专业硕士（MTI）学生的译文。  
- **评价指标**：**BLEU**（整体质量）与 **Coh‑Metrix**（词汇、句法、衔接三维度）。  
- **结果**：  
  - **教师** 与 **自我** 反馈在 **BLEU** 上优于 ChatGPT；  
  - ChatGPT 在 **词汇多样性** 与 **指涉衔接** 有显著优势；  
  - 在 **被动语态** 纠错方面仍不如人工反馈。  
- **结论**：ChatGPT 可作为 **辅助手段**，在词汇与衔接提升方面表现突出。

### 15. LLM 中的 Theory of Mind（ToM）  
- **论文**：*Unveiling Theory of Mind in Large Language Models: A Parallel to Single Neurons in the Human Brain*  
- **方法**：借鉴 **dmPFC** 神经元的实验范式，分析 LLM **隐藏层向量** 对 **真假信念** 试题的响应。  
- **发现**：  
  - 部分 **人工神经元** 对 **真/假信念** 产生显著激活，且激活强度随 **模型规模** 增大。  
  - 整体嵌入向量能够 **解码** 他人信念，表现出 **群体层面** 的 ToM 能力。  
- **意义**：首次在 LLM 中发现 **与人类大脑 ToM 神经元相似的响应模式**，为解释模型“理解他人意图”的机制提供了生物学类比。

### 16. 大模型情感计算（Fine‑grained Affective Processing）  
- **论文**：*Fine‑grained Affective Processing Capabilities Emerging from Large Language Models*  
- **实验**：对 **ChatGPT** 进行 **零样本** Prompt，评估以下三类任务：  
  1. **情感维度**（Valence、Arousal、Dominance）预测；  
  2. **情感类别**（基本情绪）划分；  
  3. 基于 **OCC 评估模型** 的情境情感诱发。  
- **结论**：LLM 能在 **情感维度** 与 **情绪类别** 上生成有意义的输出，且可实现 **基于认知评估的情感生成**，暗示仅凭语言预测即可获知细粒度情感信息。

### 17. 指令微调数据错误检测（DONKII）  
- **论文**：*Donkii: Can Annotation Error Detection Methods Find Errors in Instruction‑Tuning Datasets?*  
- **贡献**：构建 **DONKII** 基准，覆盖 **3** 个指令微调数据集，提供 **人工＋半自动标注的错误标签** 与 **错误类型 taxonomy**。  
- **实验**：实现 **4** 种生成式 AED（Annotation Error Detection）基线，发现 **模型规模与方法选择** 对检测效果至关重要。  

### 18. 数学题目对抗攻击（MathAttack）  
- **论文**：*MathAttack: Attacking Large Language Models Towards Math Solving Ability*  
- **技术**：  
  - **逻辑实体识别** 冻结关键数学逻辑成分；  
  - 对其余文字进行 **词级对抗扰动**，保持数学合理性。  
- **数据**：新建 **RobustMath** 数据集，此外还在 **GSM8K**、**MultiArith** 上验证。  
- **发现**：  
  - 对抗样本对 **大模型** 与 **小模型** 均有效；  
  - **步骤
