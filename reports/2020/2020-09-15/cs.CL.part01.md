# 2020-09-15 · cs.CL · Part 1/1

> 论文数：29 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑09‑15 cs.CL 研究动态报告**  
（共 29 篇论文，全部基于标题与摘要撰写，未进行任何臆造）

---

## 一、热点方向概览  

| 方向 | 关注的核心议题 | 代表性论文（编号） |
|------|----------------|-------------------|
| **1️⃣ 大规模语言模型的高效部署与检索增强** | 在移动/边缘设备上实时运行 Transformer；通过外部检索弥补模型容量不足。 | 3、5、12、21、20 |
| **2️⃣ 对话系统的无监督学习、反馈驱动与多参考训练** | 省去昂贵标注，利用人类反馈或合成多样回复提升对话质量。 | 4、8、11、18（对话/交互的事件抽取） |
| **3️⃣ 生成式摘要与搜索/蒸馏策略** | 改进 Beam Search、引入噪声蒸馏、全局注意力调控以提升摘要流畅性和信息完整性。 | 6、9、20、21、4（摘要子任务） |
| **4️⃣ 结构化信息抽取的高阶建模与跨模态融合** | 高阶交互、类型约束、视觉信息辅助；覆盖 SRL、NER、属性/值抽取、事件时间关系等。 | 7、10、14、15、22、23、25、26、27 |
| **5️⃣ 语言认知、评估与探针方法** | 语言习得统计、模型推理能力、信息论视角的 Probe 选择。 | 1、17、24、28 |
| **6️⃣ 专业领域文本自动化** | 材料科学文献信息抽取、关键词抽取、法律口头辩论的交互分析。 | 2、13、28 |

下面按方向展开，详细介绍每篇论文的 **核心贡献、技术特点、实验场景**，并在同类工作之间对比亮点。

---

## 二、方向 1️⃣：大规模语言模型的高效部署与检索增强  

### 1.1 代表性工作概述  

| 编号 | 题目 | 关键贡献 |
|------|------|----------|
| **3** | *Real-Time Execution of Large-scale Language Models on Mobile* | 提出 **compiler‑aware neural architecture optimization** 框架，根据移动设备的算力约束搜索最优 BERT 结构；在 CPU 上提升 5.2×、GPU 上提升 4.1×，仅牺牲 0.5‑2% 精度；整体比 TensorFlow‑Lite 快 7.8×。 |
| **5** | *Current Limitations of Language Models: What You Need is Retrieval* | 系统性评估五类提升 LM 性能的手段（masked LM、长序列注意力、递归、条件计算、检索），指出前四者在开放式生成、长上下文等方面的瓶颈；主张 **检索**（retrieval）能同时降低监督需求并实现全数据/全历史上下文扩展。 |
| **12** | *It's Not Just Size That Matters: Small Language Models Are Also Few-Shot Learners* | 通过 **cloze‑question 转换 + 梯度优化** 让数十万参数的模型在 few‑shot 任务上逼近 GPT‑3；进一步利用未标注数据进行自监督提升，展示“小模型也能学”。 |
| **21** | *Autoregressive Knowledge Distillation through Imitation Learning* | 将 **模仿学习** 引入自回归模型蒸馏，专门解决 exposure bias；在翻译与摘要两项任务上，学生模型比传统 sequence‑level KD 提升 1.4‑4.8 BLEU/ROUGE，且推理速度提升至 14 倍。 |
| **20** | *A Systematic Characterization of Sampling Algorithms for Open-ended Language Generation* | 通过 **质量‑多样性（Q‑D）** 视角系统化分析 top‑k、 nucleus、tempered 等采样；抽象出 **entropy reduction / order preservation / slope preservation** 三大属性，实验验证满足这些属性的采样与现有方法性能相当，违背属性则严重退化。 |

### 1.2 方法细节与创新点  

| 方法 | 创新点（摘要中提到的） | 实验或效果 |
|------|-------------------|------------|
| **Compiler‑aware NAS（3）** | 将目标硬件的 **资源与实时约束** 直接嵌入网络结构搜索的目标函数，使得搜索过程“aware”编译器的优化能力。 | 在若干 NLP 基准上保持与 BERT‑base 相近精度的同时，实现 5–7× 速度提升。 |
| **检索‑增强框架（5）** | 对比五类方法的 **局限性**（如 masked LM 只能在有限 fine‑tune 数据上表现好、长序列注意力对首 1k token 无提升），提出 **jointly trained retriever**（如 MARGE）可在 **无监督因果建模** 下实现全局上下文扩展。 | 主要为概念性论证，未给出具体实验数值，但提供了修改 MARGE 的方向。 |
| **小模型 few‑shot 方案（12）** | 将任务描述嵌入 **cloze‑question** 中，使模型通过**梯度更新**利用未标注数据；强调 **“green”** 计算优势。 | 在若干少样本基准上接近 GPT‑3 表现，证明规模并非唯一决定因素。 |
| **模仿学习蒸馏（21）** | 将 **student** 的生成视为 **agent** 学习 teacher 的动作分布，利用 **imitation learning** 直接对抗 exposure bias，而非仅在句子层面做 KL 约束。 | 在机器翻译、摘要任务上学生模型比从零训练或传统 KD 提升 1.4‑4.8 BLEU/ROUGE，推理速度提升 14 倍。 |
| **采样属性分析（20）** | 将采样过程抽象为 **三大信息理论属性**，并构造满足/违背这些属性的对照算法，验证属性的重要性。 | 违背属性的采样导致 Q‑D 明显恶化，满足属性的采样与现有 top‑k、nucleus 表现持平。 |

### 1.3 方向总结与趋势  

- **硬件感知模型搜索** 正在从“后处理加速”（量化、剪枝）向 **编译器协同的结构搜索** 移动，直接把资源约束写入目标函数。  
- **检索增强** 被视为突破 **上下文长度与监督需求** 的关键，预计未来会出现更多 **retriever‑teacher 联合训练** 的方案。  
- **小模型少样本学习** 通过任务描述的语言化和自监督数据的利用，展示了 **绿色 AI** 的可行路径。  
- **蒸馏+模仿学习** 与 **采样属性理论化** 为 **推理速度与生成质量** 的双向平衡提供了新的研究坐标。

---

## 三、方向 2️⃣：对话系统的无监督学习、反馈驱动与多参考训练  

### 2.1 代表性工作概览  

| 编号 | 题目 | 核心贡献 |
|------|------|----------|
| **4** | *Unsupervised Abstractive Dialogue Summarization for Tete-a-Tetes* | 首个 **无监督** 的 **双说话人** 对话摘要模型 **SuTaT**；采用 **VAE** 双编码器‑双解码器结构捕获两方潜在空间的依赖，配合 **sentence‑level self‑attention** 的两套无监督摘要模块，实现不使用标注的摘要、对话分类与单轮生成。 |
| **8** | *Dialogue Response Ranking Training with Large-Scale Human Feedback Data* | 构建 **133M** 对应 Reddit 反馈（回复数、点赞）的 **对话对比数据**，训练 **DialogRPT**（基于 GPT‑2）进行 **响应排序**；在 Reddit 真实反馈预测上显著优于 perplexity 基线；结合人类评分进一步提升。 |
| **11** | *Multi-Referenced Training for Dialogue Response Generation* | 从 **KL 散度视角** 说明单一参考导致的 **distribution gap**；提出 **两路** 改进：① 用强大的预训练模型生成 **多样伪参考**；② 采用 **线性高斯模型（LGM）** 作为更 expressive 的先验；实验显示自动评测和人工评测均显著提升。 |
| **18** | *Event Presence Prediction Helps Trigger Detection Across Languages* | 虽然核心任务是 **事件抽取**，但方法可直接用于对话中的 **事件触发**：在 BERT 基础上加入 **句子层 + token 层** 双目标训练，提升 ACE 2005（英/中）以及 ERE 西班牙语的 F1。 |

### 2.2 方法技术细节  

| 方法 | 技术亮点 | 应用场景 & 实验 |
|------|----------|----------------|
| **SuTaT（4）** | 1）双编码器‑双解码器 **VAE** 捕获两位说话者的潜在语义；2）两套 **无监督摘要模块** 均使用 **sentence‑level self‑attention**，无需任何对话‑摘要对齐标注。 | 在对话摘要、对话分类、单轮生成三项任务上均实现 **SOTA**（相对未标注基线的提升），证明模型能在 **tete‑a‑tete**（客服‑用户）场景中自动生成每位说话者的摘要。 |
| **DialogRPT（8）** | 将社交媒体的 **回复数 / upvote** 视作 **engagingness** 信号，转化为 **pairwise ranking**（避免绝对分数的偏差），训练 **GPT‑2** 系列模型共 133M 对。 | 在 Reddit 反馈预测上显著超越基准；与 **human‑like scoring model** 组合后，对机器生成回复的排序更贴合真实用户偏好（经众包验证）。 |
| **多参考 + LGM（11）** | ① 通过 **强大预训练模型**（如 GPT‑2）生成 **多样伪参考**，扩展真实分布的覆盖；② 引入 **线性高斯模型** 作为 **更 expressive 的先验**，提升生成多样性。 | 在 **自动评测指标**（BLEU、Distinct‑n）和 **人类评审**（自然度、信息量）上均显著优于单参考基线；代码、数据已开源。 |
| **双层目标事件抽取（18）** | 对 **句子级别** 目标（是否包含事件）和 **token 级别** 目标（事件触发词）共同优化，强化模型对事件出现的全局感知。 | 在 **ACE 2005** 英、中文上取得 **新 SOTA**（显著提升），在 **ERE Spanish** 上提升约 **2%** F1。 |

### 2.3 方向小结  

- **无监督/自监督** 正在突破对话摘要、对话质量评估的标注瓶颈，**VAE** 与 **自注意力** 组合展现了多说话人结构建模的潜力。  
- **大规模人类反馈**（如 Reddit）提供了可直接用于 **ranking** 的监督信号，证明 **pairwise** 训练可以更好地捕捉“吸引力”。  
- **多参考训练** 通过生成伪标签弥补真实分布的稀疏，结合 **概率先验**（LGM）提升了生成模型的 **一对多** 学习能力。  
- 未来趋势可能集中在 **跨语言、跨模态对话评估** 与 **对话层级事件抽取** 的统一框架。

---

## 四、方向 3️⃣：生成式摘要与搜索/蒸馏策略  

### 3.1 代表性工作  

| 编号 | 题目 | 贡献概览 |
|------|------|-----------|
| **6** | *Global-aware Beam Search for Neural Abstractive Summarization* | 引入 **全局注意力分布** 预测机制，在 **Beam Search** 中加入 **global scoring**，实现接近全局最优的摘要生成；在 9 个数据集上显著提升 SOTA。 |
| **9** | *Noisy Self-Knowledge Distillation for Text Summarization* | 将 **自知识蒸馏** 与 **噪声注入**（教师/学生均加入多源噪声）相结合，生成 **平滑标签** 来规避单一参考的 MLE 过拟合；在三大摘要基准实现 SOTA。 |
| **20** | *A Systematic Characterization of Sampling Algorithms for Open-ended Language Generation* | 虽然主要面向自由生成，但对 **摘要** 等开放式任务的采样策略提供理论依据——**entropy reduction / order preservation / slope preservation** 为采样质量的核心。 |
| **21** | *Autoregressive Knowledge Distillation through Imitation Learning* | 在摘要任务中，通过 **模仿学习蒸馏** 达到更高的 ROUGE，同时显著加速推理。 |
| **4**（对话摘要） | *Unsupervised Abstractive Dialogue Summarization for Tete-a-Tetes* | 采用 **VAE + self‑attention** 的无监督方式，展示了在 **少标注** 场景下仍可生成高质量摘要。 |

### 3.2 关键技术点  

| 方法 | 亮点 | 实验表现 |
|------|------|----------|
| **Global‑aware Beam Search（6）** | - **全局协议**：基于预测的注意力分布定义 “全局最优” 应怎样关注源句；<br>- **全局打分**：在每一步 Beam 选择时加入该全局得分，实现 **step‑wise 调整**；<br>- **鲁棒性**：即便注意力分布被扰乱仍能生成连贯文本。 | 在 9 个摘要数据集上均提升 **ROUGE‑1/2/L**（相对增幅 1‑3%），并在 **噪声注意力** 条件
