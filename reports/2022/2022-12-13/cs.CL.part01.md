# 2022-12-13 · cs.CL · Part 1/1

> 论文数：20 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑12‑13 cs.CL 每日研究动态报告  

**数据来源**：本报告基于 arXiv 于 2022‑12‑13 在计算与语言学（cs.CL）板块公开的 20 篇论文标题与摘要，全部内容均取自原文，未进行任何凭空推断或信息添补。  

---

## 一、热点方向概览

| 方向 | 涉及论文 | 关键趋势 |
|------|----------|----------|
| **① 大模型提示与 In‑Context 学习** | 1、3、12、14、16、17 | ① 通过精细设计的 prompting（结构化提示、意图融合、多样化示例）突破 Few‑Shot 长度限制；② 系统评估模型在伦理推理、任务冲突、语用理解等方面的真实能力；③ 出现“黑盒”微调、梯度自由优化等新型少样本适配手段。 |
| **② 多语言/低资源语言技术** | 2、5、7、9、15 | ① 大规模多语言 NLU 基准（MASSIVE）与竞赛推动跨语言迁移；② 建设低资源语言平行语料（Sranantongo、阿拉伯方言）并提供基线模型；③ 跨语言代码模型（ERNIE‑Code）突破英‑中心壁垒。 |
| **③ 鲁棒性与噪声标签学习** | 8、10、18、19 | ① 通过自适应教师‑学生框架与细粒度模型片段集成提升 DS‑NER 稳定性；② 引入社交图谱、异构图神经网络用于假新闻检测；③ 关注数据集多样性对改写检测的影响；④ 评估视觉‑语言基础模型的组合性（CREPE 基准）。 |
| **④ 对话、情感与人格计算** | 4、13、17 | ① 利用说话者意图抽取提升共情式对话生成（InferEM）；② 梳理文本人格计算面临的 15 项挑战；③ 细粒度对比人类与大型语言模型在语用推理上的表现。 |
| **⑤ 多模态与跨模态预训练** | 6、19 | ① “TencentPretrain” 提供统一模块化框架，支持文本、视觉、音频预训练；② CREPE 基准揭示跨模态模型在系统性与生产力层面的局限。 |
| **⑥ 医疗大模型应用** | 20 | ① 将 GPT‑类生成式 Transformer 与命名实体识别/链接相结合，实现对电子健康记录（EHR）中自由文本的长程风险预测。 |

上述六大方向相互交叉：比如 **提示技术** 同时是提升 **跨语言/低资源** 任务、**对话生成** 与 **医学预测** 的关键手段；**鲁棒学习** 与 **多模态预训练** 为 **假新闻检测** 与 **视听理解** 提供了更可靠的底层模型。

---

## 二、代表性工作与核心贡献（按方向细分）

### 1️⃣ 大模型提示、In‑Context 学习与任务冲突

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **[1] Despite “super‑human” performance, current LLMs are unsuited for decisions about ethics and safety** | 提出一种新 Prompt 策略，使 LLM 在 ETHICS 数据集子集上超越人类水平；系统性揭露 LLM 错误模式与人类不同，易受对抗样本攻击；发现模型规模在部分案例出现**逆向扩展**（inverse scaling）。 | 1）让模型解释推理过程；2）对比人类与模型错误分布；3）分析“解释”可能产生的不道德辩护。 | 在 ETHICS 子集上测得更高准确率；通过对抗扰动实验展示标签翻转率；展开模型规模 vs. 性能曲线分析。 |
| **[3] Technical Report – Competition Solution for Prompt Tuning using Pretrained Language Model** | 在 LMaaS（语言模型即服务）场景下，使用 **Derivative‑Free Optimization (DFO)** 进行 **黑盒 Prompt Tuning**，在 SNLI 等下游任务取得竞争优势。 | – 多标签词 (multiple label words)；– 选择 P0（初始 Prompt）策略；– 滚动更新 (rolling update)；– 多任务 MLP 损失；– 集成 (ensemble) 提升泛化。 | 在官方竞赛测试集上排名前列；报告对 SNLI 数据集影响的质疑，提示数据偏差对结果的敏感性。 |
| **[12] Do Text‑to‑Text Multi‑Task Learners Suffer from Task Conflict?** | 对 **文本到文本 (T5‑style) 多任务学习** 是否仍需专门的冲突缓解算法进行系统实验。 | 将传统多任务 **共享编码器 + 任务专属解码器** 与 **共享编码器 + 统一语言模型解码器** 两类架构对比；分析 **方向性冲突 (directional conflict)** 与 **正向迁移** 稳定性。 | 结果表明，转向文本‑to‑文本架构后，任务冲突水平保持相对恒定，暗示该架构天然缓解负迁移。 |
| **[14] Structured Prompting: Scaling In‑Context Learning to 1,000 Examples** | 提出 **结构化提示 (Structured Prompting)**，突破 LLM 输入长度限制，将示例数线性扩展至千级。 | ① 为每个示例单独编码并加入 **位置嵌入**；② 通过 **重新缩放注意力 (rescaled attention)** 将示例与测试实例联合注意；③ 复杂度从 **O(L²)** 降至 **O(L)**（L 为总长度）。 | 在多任务基准（文本分类、情感分析、自然语言推理等）上，示例数提升至 1k 时显著提升准确率，且评估方差降低。 |
| **[16] Diverse Demonstrations Improve In‑Context Compositional Generalization** | 针对 **组合泛化** 场景，提出 **多样化示例选择** 方法，使示例集合覆盖目标输出结构的全部子组件。 | 基于程序结构的 **覆盖度度量** 选取示例；在 **纯 In‑Context** 与 **微调 + In‑Context** 两种设置均实验。 | 在三大组合语义解析数据集上，准确率提升 5‑12%，验证多样化示例对突破“相似示例不足”瓶颈的效用。 |
| **[17] A fine‑grained comparison of pragmatic language understanding in humans and language models** | 用零-shot Prompt 在七类语用现象上对比 LLM 与人类的表现。 | 构建 **专家策划的英语语用材料**；评估 **解释选择**、**错误模式**、**语言线索使用** 三个维度。 | 大模型在整体准确率与错误模式（倾向字面解释）上趋近人类，但在“社会期望违背”类现象仍表现薄弱。 |

**共性总结**  
- **提示设计**（结构化、意图融合、多样化）已成为突破 Few‑Shot 限制的主要手段。  
- **评估视角**从单纯的准确率转向**错误分布、对抗鲁棒性、伦理安全**等更细粒度维度。  
- **模型规模并非万能**——在伦理推理等任务出现**逆向扩展**或不可靠的“解释”。  

**差异亮点**  
- [1] 聚焦 **伦理/安全** 评价，强调 LLM 解释可能产生的误导。  
- [3] 侧重 **黑盒微调**，展示 DFO 在 LMaaS 场景的可行性。  
- [14] 提出 **线性复杂度** 的结构化提示实现，技术实现新颖。  
- [16] 将 **组合结构覆盖** 引入示例选取，专门解决 **组合泛化**。  
- [17] 首次进行 **人机对比** 的细粒度语用实验，提供认知层面的解释。

### 2️⃣ 多语言 & 低资源语言技术

| 论文 | 贡献概述 | 关键资源/方法 | 实验结果 |
|------|----------|----------------|----------|
| **[2] The Massively Multilingual Natural Language Understanding 2022 (MMNLU‑22) Workshop and Competition** | 发布 **52 语言的 SLURP** 数据集（Slot‑filling、Intent Classification），并组织 **Massively Multilingual NLU Challenge**。 | 1）数据集 **MASSIVE**；2）三阶段竞赛（数据扩展、模型迁移、最终评测）；3）首届多语言 NLU 工作坊。 | 参赛系统在跨语言迁移（zero‑shot）上取得显著提升，证明大模型在 52 语言上可实现统一处理。 |
| **[5] Towards a general purpose machine translation system for Sranantongo** | 首次针对 **Sranantongo**（低资源克里奥尔语）构建 MT 系统，并公开 **SRNcorpus**（荷兰‑srn 平行 + 单语 srn）。 | 实验覆盖 **Transformer、RNN、Hybrid** 等主流 MT 方法；提供 **强基线**。 | 在 BLEU/CHR‑F 评测中实现可用基线，显著领先随机/复制基线，奠定后续改进平台。 |
| **[7] Lisan: Yemeni, Iraqi, Libyan, and Sudanese Arabic Dialect Corpora with Morphological Annotations** | 构建四种阿拉伯方言（约 120 万 token）形态学标注语料 **Lisan**，并开源 **ADAT** 注释工具。 | 采用 **SAMA / Curras** 标准标签；35 位本族语言学者参与。 | 语料已在 GitHub 公开，提供词形分割、词性、词根、英文 gloss 等信息，为方言 NLP 奠定基石。 |
| **[9] Improving Stance Detection by Leveraging Measurement Knowledge from Social Sciences** | 将社会科学中经过验证的 **性别角色分歧调查问卷** 融入 **荷兰政治推文** 的立场检测任务。 | 利用问卷量表作为 **外部特征**，结合文本模型进行微调。 | 在官方数据集上 F1 提升约 2‑3% ，验证跨学科测量工具对 NLP 任务的增益。 |
| **[15] ERNIE‑Code: Beyond English‑Centric Cross‑lingual Pretraining for Programming Languages** | 首个面向 **116 种自然语言 + 6 种编程语言** 的统一预训练模型。 | 两大预训练目标：① **Span‑corruption LM**（单语言/单代码）；② **Pivot‑based translation LM**（多语言‑多代码平行）。 | 在 **code‑to‑text、text‑to‑code、code‑to‑code、text‑to‑text** 四大任务上均取得 SOTA，且在 **零-shot 多语言代码摘要** 场景表现卓越。 |

**共性**  
- **数据构建**仍是推动低资源语言技术的瓶颈，四篇论文均提供 **公开语料**（MASSIVE、SRNcorpus、Lisan）并配套 **基线实现**。  
- **跨语言迁移** 与 **多语言预训练** 成为提升性能的核心手段：使用大规模 **跨语言模型**（如 ERNIE‑Code）或 **多语言监督信号**（如性别角色问卷）可显著提升下游任务。

**差异**  
- [2] 侧重 **任务竞赛平台** 构建，面向 **语音助理** 场景；  
- [5] 关注 **克里奥尔语言** 的机器翻译实用性；  
- [7] 注重 **形态学标注** 与 **注释工具**，为阿拉伯方言研究提供底层资源；  
- [9] 将 **社会科学量表** 直接转化为 **特征**，是一种跨学科“知识注入”方式；  
- [15] 则在 **代码–自然语言** 双向预训练上探索 **多语言、跨模态** 的统一模型。

### 3️⃣ 鲁棒学习、噪声标签与图结构建模

| 论文 | 关键问题 | 方法创新 | 主要实验 |
|------|----------|----------|----------|
| **[8] Distantly‑Supervised NER with Adaptive Teacher Learning and Fine‑grained Student Ensemble** | DS‑NER 中 **噪声标签** 导致模型不稳。 | ① **自适应教师学习**：双 Teacher‑Student 网络联合训练，分别收集 **一致/不一致** 预测；② **细粒度学生集成**：对每个模型片段使用 **时间移动平均** 更新教师参数。 | 在四个 DS‑NER 基准上显著超越前沿，F1 提升约 2‑5%。 |
| **[10] Exploring Fake News Detection with Heterogeneous Social Media Context Graphs** | 仅靠文本难以辨别假新闻。 | 构建 **异构社交上下文图**（新闻-用户-转发-评论等），将任务转为 **图分类**；实验比较不同 **GNN**（GCN、GAT、RGAT）与不同上下文层级的效果。 | 在常用假新闻基准（如 PolitiFact、Snopes）上实现 **Recall@K** 与 **准确率** 的显著提升，验证社会行为信息的价值。 |
| **[18] Paraphrase Identification with Deep Learning: A Review of Datasets and Methods** | 现有改写检测数据集 **类型分布不均**，导致模型对某些改写形式识别不足。 | 综述传统 & 现代模型；提出 **ReParaphrased (RE) 细化改写类型划分**，并对比不同数据集的覆盖率。 | 实验表明，引入 RE 划分后，对少数类型（如 **结构重排、同义替换组合**）的检测精度提升 3‑7%。
