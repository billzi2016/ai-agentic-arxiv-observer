# 2025-08-21 · cs.IR · Part 1/1

> 论文数：15 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑08‑21 cs.IR 当日研究动态报告  

> **报告撰写原则**  
> - 所有内容均严格来源于论文摘要，未出现的推测或补充已被排除。  
> - 专有名词、模型、数据集、方法名称保持英文原文（如 *LLM、CoT、ANNS、MoE* 等）。  
> - 兼顾科研专业度与科普可读性，力求让非专业读者也能把握每项工作的核心贡献与意义。  

--------------------------------------------------------------------

## Ⅰ 热点方向概览

| 方向 | 关键技术/概念 | 代表论文（编号） |
|------|--------------|-------------------|
| **LLM‑驱动的推荐系统** | 大语言模型用于动机抽取、链式思考（CoT）、自我反思、图细化 | 1、5、6、9、13 |
| **多模态语义表示 & Tokenization** | 融合文本‑图像信息生成统一 **Semantic ID**；混合量化 tokenizer；跨模态专家网络 | 3、5、12、15 |
| **可解释/安全 & 隐私** | 对抗攻击、基于提示的黑盒攻击、近似去学习、鲁棒性评估 | 2、4、12 |
| **CTR（点击率）预测的规模化与生成式思路** | Diffusion‑驱动多兴趣建模、模型尺度‑数据规模的 **Scaling Laws**、稀疏自注意力 | 7、8 |
| **高效向量/近邻检索** | GPU 上的图重排、内存布局优化 | 10 |
| **检索增强生成（RAG）与动态反馈** | 测试时语料反馈、检索‑生成交互式迭代 | 11 |
| **公平性与偏差分析** | 书籍推荐中的主题偏差、用户群体差异 | 14 |
| **超长序列建模在检索阶段的落地** | 超长用户行为序列、候选检索层的上下文感知 | 13 |
| **新型语义记忆模型** | 波函数式记忆、相位信息保留、共振检索 | 15 |

> **总体趋势**：  
> 1. **LLM 正在从“语言生成”向“推理 + 推荐/检索”双向渗透**；多个工作通过 **CoT、动机抽取、图细化、自我反思** 等机制，将 LLM 的知识推理能力转化为更精准、可解释的推荐或检索输出。  
> 2. **多模态统一表示**（Semantic ID）成为突破冷启动、长尾稀疏的关键；通过 **混合量化、专家网络、LLM‑驱动描述**，实现跨媒体的语义对齐。  
> 3. **可解释性、鲁棒性、隐私** 仍是实际部署的痛点：对抗性文档生成、近似去学习、视觉扰动鲁棒性评测等工作展示了对应的防御/评估思路。  
> 4. **CTR 预测进入规模化阶段**：从“更深的模型”转向 “模型规模‑数据规模的 scaling law”，并辅以 **Diffusion** 生成式兴趣扩展，提高线上业务指标。  
> 5. **底层系统层面的优化**（GPU 图重排、稀疏自注意力）证明了 **算法创新 + 硬件/实现细节** 双管齐下才能真正提升服务吞吐。  

--------------------------------------------------------------------

## Ⅱ 代表性工作详述（按方向拆解）

### 1. LLM‑驱动的推荐系统
| 编号 | 论文标题 | 核心贡献 | 方法特点 | 任务场景 & 实验 |
|------|----------|----------|----------|----------------|
| **1** | **M‑LLM³REC: A Motivation‑Aware User‑Item Interaction Framework for Enhancing Recommendation Accuracy with LLMs** | 首次在推荐框架中引入 **动机（motivation）信号**，通过大语言模型从极少交互中抽取用户的深层动机，显著缓解 cold‑start 与数据稀疏问题。 | - **MOPE**（Motivation‑Oriented Profile Extractor）负责从原始日志中抽取动机关键词。<br>- **MOTE**（Motivation‑Oriented Trait Encoder）将动机嵌入到用户特征空间。<br>- **MAR**（Motivational Alignment Recommender）利用动机对齐进行匹配，整体形成三模块协同。 | 与多种 SOTA 推荐基线（包括传统协同过滤、深度学习方法）在多个公开数据集上对比；在 cold‑start 场景下提升 **≈10%** 以上的命中率。 |
| **5** | **MLLMRec: A Preference Reasoning Paradigm with Graph Refinement for Multimodal Recommendation** | 将 **多模态大语言模型（MLLM）** 用于生成商品的高质量语义描述，再通过 **行为描述列表** 让 LLM 推理用户潜在偏好；并针对 **item‑item 图** 进行噪声削减与拓扑增强。 | - **文本化图像**：先由 MLLM 把商品图片转成自然语言描述，解决视觉‑语言鸿沟。<br>- **行为描述列表 + MLLM 推理**：将用户的历史行为转化为文字序列，交给 MLLM 输出“ purified ”的偏好画像。<br>- **阈值控制去噪 + 拓扑感知增强**：对 KNN‑item 图进行稀疏化与结构优化。 | 在三大公开多模态推荐数据集上实现 **21.48%** 的整体提升，超过所有已报道的基准。 |
| **6** | **REG4Rec: Reasoning‑Enhanced Generative Model for Large‑Scale Recommendation Systems** | 在生成式推荐中加入 **多路径推理 + 自我反思**；通过 **MoE‑based Parallel Quantization (MPQ)** 为每件商品生成 **多个无序语义 token**，形成更丰富的推理空间。 | - **MPQ**：MoE 结构的并行量化码本，输出多元语义 token。<br>- **PARS**（Preference Alignment for Reasoning）：基于推荐专属奖励函数优化推理过程。<br>- **MSRA**（Multi‑Step Reward Augmentation）：引入多步奖励，提升跨步推广能力。<br>- **CORP**（Consistency‑Oriented Self‑Reflection for Pruning）：推理阶段剔除不一致路径，防止错误累计。 | 大规模工业日志实验显示提升显著； offline 实验在多个公开数据集上超越 SOTA 生成式推荐 5‑10%。 |
| **9** | **TrackRec: Iterative Alternating Feedback with Chain‑of‑Thought via Preference Alignment for Recommendation** | 将 **Chain‑of‑Thought (CoT)** 思考过程与推荐相结合，构建 **RecCoT**（推荐链式思考）并通过 **生成器‑验证器（G‑V）交替反馈** 进行持续自我校准。 | - **RecCoT Generator (G)**：在少量示例的提示下生成用户偏好推理链。<br>- **RecCoT Validator (V)**：对生成的 CoT 进行偏好对齐评分并提供梯度反馈。<br>- **交替反馈学习**：G 依据 V 的偏好梯度更新，V 同时用 G 的推理结果微调。 | 在大型广告平台上部署，覆盖数亿用户，在线实验显示点击率与转化率均有 **显著提升**（具体数值未在摘要中披露）。 |
| **13** | **LongRetriever: Towards Ultra‑Long Sequence based Candidate Retrieval for Recommendation** | 首次把 **超长用户行为序列**（上万条）引入 **候选检索** 阶段，而非仅在排序阶段使用；提出 **in‑context training** 与 **multi‑context retrieval** 两大技术。 | - **in‑context training**：在检索模型训练时直接使用用户完整序列与候选项目的上下文匹配，保证训练‑推理一致性。<br>- **multi‑context retrieval**：对同一候选产生多个上下文视角的匹配向量，提高检索鲁棒性。 | 在一家大型电商平台的线上 A/B 测试中实现 **显著提升**（摘要未给出具体数值），已全量上线，影响十亿级用户。 |

> **共同点**：以上工作均把 **LLM 的语言理解与推理能力** 与推荐业务的 **用户动机、行为序列、跨模态特征** 进行深度融合，逐步摆脱仅靠稀疏 ID 或单一向量的局限。  
> **差异化亮点**：  
> - 1号侧重 **动机抽取**（动机层面的语义）；  
> - 5号与 13号强调 **多模态文本化+图结构细化**；  
> - 6号引入 **多路径量化 + 自我反思**，提升生成式推荐的多样性与可靠性；  
> - 9号通过 **生成‑验证交替** 强化 **CoT 的可信度**。  

---

### 2. 多模态语义表示与 Tokenization
| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验与应用 |
|------|----------|----------|----------|------------|
| **3** | **MMQ: Multimodal Mixture‑of‑Quantization Tokenization for Semantic ID Generation and User Behavioral Adaptation** | 提出 **MMQ** 两阶段框架：① **共享‑特定 tokenizer**（多专家结构+正交正则化）捕获跨模态与模态独有信息；② **行为感知微调** 将语义 ID 与实际点击/购买行为对齐，并通过 **多模态重构损失** 保留视觉‑语言信息。 | - **Mixture‑of‑Quantization**：对文本、图像分别量化后混合，形成统一的 **Semantic ID**。<br>- **Orthogonal regularization** 防止共享与特定专家之间的信息冲突。 | 离线实验与线上 A/B 测试均表明在 **生成式检索** 与 **判别式排序** 两大任务上显著提升，尤其在长尾商品的推荐上效果突出。 |
| **5**（已在上表出现） | **MLLMRec** | 通过 **MLLM 把图片转为文字描述**，消除视觉‑语言鸿沟；随后使用 LLM 推理用户偏好，实现 **行为‑驱动的语义适配**。 | 同上，重点在 **图像‑文字描述的桥接** 与 **行为描述列表**。 | 同上，21.48% 整体提升。 |
| **12** | **On the Effectiveness of Graph Reordering for Accelerating Approximate Nearest Neighbor Search on GPU** | 首次系统性评估 **图重排（graph reordering）** 对 GPU 上 **ANNS** 的加速效果；提供统一的 **graph adapter** 与 **GPU‑optimized traversal engine**，量化结构‑布局的关系。 | - 评估多种 **reordering 策略**（如度‑中心、社区结构等）在不同 **graph index**（HNSW、NSG 等）上的影响。<br>- 引入 **QPS 改进率** 与 **结构‑布局匹配度** 两大指标。 | 在多数据集上实现 **最高 15%** 查询吞吐提升，且搜索精度保持不变；代码将在公开后促进社区复现。 |
| **15** | **Wave‑Based Semantic Memory with Resonance‑Based Retrieval: A Phase‑Aware Alternative to Vector Embedding Stores** | 把知识表示为 **复数波函数 ψ(x)=A(x)e^{iφ(x)}**，并通过 **共振干涉** 完成检索，保留 **相位信息** 以捕获细粒度语义差异（如否定、组合）。 | - **ResonanceDB**：基于相位‑幅度双向索引，实现毫秒级延迟且可扩展到 **百万级** 记忆体。<br>- 对比传统向量存储在 **相位敏感** 场景（如“不是红色”）的失效，展示更高判别力。 | 实验覆盖合成查询、文本检索及推理任务，均表现出 **更强的区分能力**；提出一种可能的 **AGI‑级语义记忆架构**。 |

> **共性与趋势**：  
> - **语义 ID** 与 **多模态 tokenizer** 正在取代传统离散 ItemID，解决 **冷启动** 与 **长尾** 问题。  
> - **混合量化 + 多专家结构** 成为实现 **跨模态协同** 与 **模态独特性** 的有效手段。  
> - **相位信息**（如第 15 篇）开启了“向量之外”的检索范式，为未来的 **神经记忆** 与 **推理** 打下探索基础。  

---

### 3. 可解释/安全 & 隐私
| 编号 | 论文标题 | 核心贡献 | 方法要点 | 关键实验 |
|------|----------|----------|----------|----------|
| **2** | **Curriculum Approximate Unlearning for Session‑based Recommendation** | 解决 **近似去学习（approximate unlearning）** 在会话推荐中的双重难题：① 性能保持，② 多请求顺序影响。提出 **CAU**，把去学习视为 **多目标优化** 并采用 **课程学习**（从易到难）安排去学习样本。 | - **GA term**（梯度上升）用来“抹除”指定样本的影响。<br>- **Pareto‑Optimal** 解法确保保留性能。<br>- 引入 **gradient / embedding unlearning difficulty** 两种难度度量；基于此提供 **hard‑sampling / soft‑sampling** 采样策略。 | 在公开的会话推荐数据集上，CAU 在去除指定样本的同时仅牺牲 **<1%** 推荐性能，优于直接 GA 或单一目标优化的基线。 |
| **4** | **Adversarial Attacks against Neural Ranking Models via In‑Context Learning** | 首创 **Few‑Shot Adversarial Prompting (FSAP)**：利用 LLM 的 **in‑context learning**，在 **黑盒** 条件下生成高质量对抗文档，无需梯度或模型内部信息。 | - **FSAP‑IntraQ**：在同一查询下提供有害示例，提升主题匹配度。<br>- **FSAP‑InterQ**：跨查询迁移对抗模式，提高通用性。<br>- 通过少量示例提示让 LLM 自动创造“误导性
