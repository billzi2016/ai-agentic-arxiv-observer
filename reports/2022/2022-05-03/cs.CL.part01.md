# 2022-05-03 · cs.CL · Part 1/1

> 论文数：30 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑05‑03 cs.CL 每日研究动态报告  

**概览**  
本日共收录 30 篇 arXiv 预印本文献，涵盖 **对抗鲁棒性、少样本/提示学习、知识归因与模型能力评估、多语言迁移、结构化语义解析、生成多样性、评价方法与可解释性、社会化语言风险、以及新型训练策略** 等多个热点方向。以下报告按研究主题进行归类、概括共性，并对每篇论文的核心贡献、技术细节、实验场景以及可能的应用前景作出细致阐述，力求让非专业读者亦能把握每项工作的实质意义。

---

## 1. 语义鲁棒性与对抗攻击  
**核心议题**：在大规模预训练语言模型（PLM）仍主导 NLP 的背景下，如何评估并提升模型对细微文本扰动的抵抗力。

| 论文 | 核心贡献 | 方法亮点 | 实验与结论 |
|------|----------|----------|------------|
| **SemAttack: Natural Textual Attacks via Different Semantic Spaces** (1) | 提出 **SemAttack** 框架，利用多种语义空间（拼写‑typo、WordNet‑knowledge、BERT‑embedding clustering）生成自然且高成功率的对抗文本。 | ① 在 **generic semantic spaces** 上约束扰动，使生成文本与原句语义极其接近；② 支持 **多语言**（英、中文）统一攻击；③ 公开代码。 | 对 **DeBERTa‑v2**、**FreeLB** 等 SOTA 大模型和防御策略均实现 >90% 成功率；人类评测表明生成文本自然且不影响人类理解。 |
| **Don't sweat the small stuff, classify the rest: Sample Shielding** (23) | 设计 **Sample Shielding** 防御：对输入文本随机抽取子集、多次分类后再聚合决策，既不改分类器结构，也不依赖外部资源。 | - 攻击者难以利用“最小改动”策略，因为子样本的多样性削弱了单点扰动的影响；<br>- 兼容所有深度文本分类模型。 | 在 3 种数据集、4 种 SOTA 攻击器上，攻击成功率 ≤10%（多数 <5%），且原始准确率几乎无损。 |
| **Adaptable Adapters** (17) | 将 **adapter** 参数高效化，并通过 **可学习的激活函数 + 选择开关** 自动裁剪无用 adapter 层，实现更轻量且在低数据条件下更稳健的微调。 | - 通过学习不同层的激活函数适配不同数据特性；<br>- 只保留对当前任务有贡献的 adapter，参数量约 **50%**。 | 与标准 adapter 相当的性能，且在少样本实验中显著提升；可迁移至相似任务，兼容防御需求。 |

**共性**：三篇工作均关注 **在不改变原模型核心结构的前提下**，通过 **输入层面的巧妙处理或轻量参数模块** 来提升鲁棒性或降低攻击面。不同之处在于：SemAttack 属于 **主动进攻**（生成高质量对抗样本），而 Sample Shielding 与 Adaptable Adapters 属于 **防御/稳健微调**，后两者强调 **模型不可感知的内部调节**。

**值得关注的趋势**：攻击与防御正在向 **语义层面**（而非表层字符）展开，未来可能出现 **攻击‑防御对抗生成（adversarial generation‑defense) 同步训练** 的新范式。

---

## 2. 少样本学习与提示工程（Prompt‑Based Few‑Shot）  
**核心议题**：在标注稀缺的实际场景，如何在保持模型规模的同时提升学习效率；提示（prompt）被证实是降低数据需求的关键手段。

| 论文 | 核心贡献 | 方法亮点 | 实验与结论 |
|------|----------|----------|------------|
| **Embedding Hallucination for Few‑Shot Language Fine‑tuning** (2) | 引入 **EmbedHalluc**：通过对抗生成器合成 **虚拟 embedding‑label 对**，扩充少量标注样本的表示空间，缓解过拟合。 | - 生成器与判别器对抗训练，使合成 embedding 与真实嵌入难以区分；<br>- 无需文本层面增强，只在 **embedding** 维度操作。 | 在多个少样本任务（文本分类、情感分析等）中均超越常规微调、数据增强、半监督伪标签等基线。 |
| **Contrastive Learning for Prompt‑Based Few‑Shot Language Learners** (3) | 将 **Supervised Contrastive Learning** 与 **Prompt‑MLM** 结合，使同类样本在不同提示视图下聚集，提升类间可分离度。 | - 通过 **多样化 prompts + contextual demonstrations** 生成不同 “视图”；<br>- 同时优化 **Contrastive Loss** 与 **MLM Loss**。 | 在 15 项语言任务上均取得 SOTA 提升，框架对任务或基模型几乎 **零假设**，易迁移。 |
| **Learning to Transfer Prompts for Text Generation** (16) | 首次提出 **PTG**（Prompt Transfer for Generation），在源任务上学习 **source prompts**，并通过 **自适应注意力** 为每个目标实例生成 **target prompt**。 | - 结合 **任务层** 与 **实例层** 信息；<br>- 只需少量目标任务数据即可获得接近或超越全微调的表现。 | 在多项文本生成任务（摘要、对话、翻译）上与全微调持平或更好；公开了 **source prompt 库** 供后续复用。 |
| **Improving In‑Context Few‑Shot Learning via Self‑Supervised Training** (22) | 在 **预训练 → 中间自监督 → 下游少样本** 三段式流程中插入 **自监督目标**（例如遮盖恢复、顺序预测），专门提升模型在 **in‑context** 使用时的任务适应能力。 | - 设计了四种自监督目标；<br>- 通过 **数据量** 与 **目标多样性** 的消融实验确认提升来源。 | 两大基准（SuperGLUE‑style、FewGLUE）上超过强基线；人类标注的跨任务监督与自监督互补。 |
| **Meta Learning for Natural Language Processing: A Survey** (12) | 综述 **Meta‑Learning** 在 NLP 中的多种实现（模型‑agnostic meta‑learning、学习率调节、任务嵌入等），并系统化 **任务构造** 与 **应用领域**。 | - 提供 **任务划分、方法对照表**；<br>- 为少样本、跨任务学习指明前沿方向。 | 立足大量近期工作（包括上述四篇），为后续 **prompt+meta** 组合提供理论支撑。 |

**共性**：这五篇论文聚焦 **在极少标注条件下提取/重用已有知识**，手段包括 **embedding 生成、对比学习、提示迁移、自监督中间任务、以及元学习框架**。它们均体现出 **“数据层面扩充”** 与 **“模型层面适配”** 的双轨思路。

**差异化亮点**  
- **EmbedHalluc** 只在 **隐向量空间** 进行合成，省去文本生成成本。  
- **LM‑SupCon** 将 **对比学习** 与 **提示多视图** 融合，强调 **类内聚合**。  
- **PTG** 关注 **跨任务 Prompt 迁移**，提出 **实例级自适应注意力**。  
- **自监督中间层** 直接在 **模型内部** 加强 **in‑context** 能力，创新性在于 **任务无关的桥接**。  

**趋势展望**：少样本技术正从 **“模型微调”** 向 **“提示+自监督+元学习”** 的复合方案迁移，未来可能形成 **统一的 Prompt‑Meta‑Self‑Supervised 框架**，让单一 PLM 能在多语言、多任务环境下即插即用。

---

## 3. 知识归因、语言模型能力与认知解释  
**核心议题**：揭示大型 Transformer 如何内部编码事实、语法、以及与人类认知的对应关系。

| 论文 | 核心贡献 | 方法亮点 | 实验与结论 |
|------|----------|----------|------------|
| **Finding patterns in Knowledge Attribution for Transformers** (4) | 基于 **Knowledge Neurons** 框架，对多语言 BERT 的 **事实、关系、语法** 知识进行层级归因分析。 | - 发现 **中高层（6‑12）** 负责事实与关系；<br>- **语法知识** 更为分散；<br>- 跨语言同一事实的 Prompt 表现相似，验证多语言预训练有效性。 | 通过 **层级可视化** 与 **定量检验**，提供了对 **知识分布** 的系统性认知。 |
| **ElitePLM: An Empirical Study on General Language Ability Evaluation of Pretrained Language Models** (14) | 构建 **四维评估体系**（记忆、理解、推理、组合），系统测评 10 种主流 PLM 的通用语言能力。 | - 大规模实验覆盖 **不同预训练目标**（masked LM、next‑sentence prediction 等）；<br>- 发布 **全部预测结果** 供二次分析。 | 结果显示：不同训练策略在不同维度表现差异显著；**微调对数据规模敏感**，但模型间在相似任务上 **迁移性强**。 |
| **Neural Language Taskonomy: Which NLP Tasks are the most Predictive of fMRI Brain Activity?** (8) | 将 **10 种 NLP 任务** 的 Transformer 表征用于 **脑功能映射**（阅读 vs 听力），探索任务与大脑区域的对应。 | - 使用 **任务特征编码模型**；<br>- 对比 **阅读（Pereira）** 与 **听力（Narratives）** 两套 fMRI 数据。 | **核心指代、NER、浅层句法** 最能解释阅读时左半球活动；**改写、摘要、自然语言推理** 对听力更具解释力。提供 **认知神经科学** 与 **语言模型** 的交叉洞察。 |
| **Exact Paired‑Permutation Testing for Structured Test Statistics** (9) | 提供 **精确的配对置换检验** 算法，解决传统 Monte‑Carlo 近似在 **结构化统计量**（如 BLEU、F1）上不可靠的问题。 | - 复杂度 **O(G·N·logGN·logN)**（G 为统计量取值范围）；<br>- 实验表明比 20k 次 Monte‑Carlo 快 10 倍且精度更高。 | 为 NLP **系统性评估** 提供了更可靠的显著性检验工具，尤其适用于 **小数据集** 与 **细粒度比较**。 |
| **Deep Taylor Decomposition for Reliability Assessment in the Wild** (30) | 在真实新闻编辑工作流中，将 **Deep Taylor Decomposition** 用于 **token‑level 解释**，帮助记者快速判断稿件可信度。 | - 与 **RoBERTa‑Large+Gossip** 结合；<br>- 通过 **人机交互实验** 评估解释对决策速度与质量的影响。 | 使用解释后，记者判断速度提升、准确性提高，对新闻来源的批判性增强，验证了解释方法在 **真实业务** 中的价值。 |

**共性**：这些工作从 **模型内部结构**、**跨语言知识分布**、**任务对脑活动的映射**、以及 **评估/解释方法的严谨性** 四个维度，系统化探讨 **语言模型的“认知能力”** 与 **可解释性**。  
**创新点**：  
- **Knowledge Neurons** 与 **ElitePLM** 侧重 **模型内部知识结构**；  
- **Neural Taskonomy** 将 **任务特征** 与 **神经影像** 对齐，为 **认知语言学** 提供量化依据；  
- **Exact Paired‑Permutation** 与 **Deep Taylor** 则从 **统计可靠性** 与 **解释实用性** 两个方向提升 **科研结果的可信度**。  

**趋势**：未来会出现 **多模态、跨脑区的任务映射框架**，以及 **更高效、可解释的显著性检测**，帮助研究者在 **大模型** 与 **真实决策** 之间架起桥梁。

---

## 4. 多语言、跨语言迁移与资源建设  
**核心议题**：在语言模型日益全球化的今天，如何突破数据稀缺、跨语言知识转移的壁垒。

| 论文 | 贡献 | 方法亮点 | 实验与结论 |
|------|------|----------|------------|
| **SemAttack** (1)（已在 §1 讨论） | 同时支持 **英、中文** 对抗文本生成，证明语义空间跨语言可通用。 |
| **Kompetencer: Fine‑grained Skill Classification in Danish Job Postings** (7) | 首个 **丹麦** 招聘技能数据集 **Kompetencer**（包含层级标注），并利用 **ESCO** 远程监督提升细粒度标签。 | - 对比 **zero‑shot、few‑shot** 设置；<br>- 使用 **RemBERT** 与英文模型微调对比。 | **RemBERT** 在两种设置下均显著领先，验证 **跨语言预训练** 与 **领域词典** 的协同效应。 |
| **Unifying the Convergences in Multilingual Neural Machine Translation** (21) | 提出 **LSSD（Language‑Specific Self‑Distillation）**，在多语言 NMT 中为每个语言对挑选 **最佳 checkpoint** 进行自蒸馏，缓解收敛不一致。 | - 动态 **语言‑特定蒸馏**；<br>- 系统探索三类 **样本级知识转移**（复制、混合、重加权）。 | 在三套多语言数据集上实现 **全语言对 SOTA**，显著
