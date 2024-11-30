# 2024-11-30 · cs.AI · Part 1/1

> 论文数：20 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑11‑30 cs.AI 每日研究动态报告  

**数据来源**：本报告基于 arXiv 当日发布的 20 篇论文标题与摘要，全部内容均直接引用或概括自摘要，未进行任何推断或补充。  

---

## Ⅰ. 本日热点方向概览  

| 热点方向 | 关键技术/概念 | 代表论文（编号） |
|----------|--------------|-------------------|
| **LLM 与符号/规划系统的深度融合** | LLM‑PDDL 目标翻译、进化式约束生成、模块化 LoRA、实例级忘记、对齐评估 | 1、4、5、17 |
| **LLM 在可及性与多模态场景中的提升** | 视频字幕后处理、跨模态情感/语义网络、对齐度量 | 2、13、18 |
| **神经组合优化（NCO）与约束感知** | 双注意力结构、约束提示、跨问题学习 | 3 |
| **AI‑驱动的无线通信与 UAV 轨迹规划** | AIGC‑构建通道知识图、WGAN 数据增强 | 6 |
| **移动端 LLM 应用与数据集** | Android Intent 召唤、轻量化模型微调 | 7 |
| **联邦学习中的个性化与知识蒸馏** | logits 校准、渐进式自蒸馏、历史知识保留 | 8 |
| **推荐系统的 Scaling Law 与数据质量度量** | Performance Law、Approximate Entropy（ApEn） | 9 |
| **人机协作中的实时适配** | 监测‑适配层次框架、低延迟监控 | 10 |
| **知识图谱语义增强与节点重要性** | LLM‑驱动三元组抽样、适配提示 | 11 |
| **自动驾驶安全场景覆盖** | Black‑Box Coverage（BBC）问题、密度自适应 Beam Search | 12 |
| **全栈编程能力评估基准** | 多语言指令/单元测试、SandboxFusion 执行环境 | 14 |
| **自监督学习的泛化‑辨别权衡** | 演化博弈论（EGT）视角、强化学习驱动的优化 | 15 |
| **业务流程自动生成与优化** | 大工作模型（LWM）+ 工作知识图（WKG）、两相优化 | 16 |
| **大模型对齐评估方法** | 表征相似性分析（RSA）、多模态相似度 | 17 |
| **交叉属性偏差在临床多模态预测中的发现与缓解** | 子群特定偏差校正、临床语言模型 | 18 |
| **LLM‑驱动本体抽取与 KG 构建** | 交互式 CoT、Neo4j 存储、RAG 前置 | 19 |
| **神经符号推理综述** | 查询视角分类、LLM 融合趋势 | 20 |

> **整体趋势**：LLM 正在从“单一语言模型”向 **符号推理、约束感知、跨模态、隐私安全、可解释性** 多维度渗透；与此同时，**工具化评估基准**（FullStack Bench、MonTA benchmark、DroidCall 数据集）和 **模块化微调技术**（Modular LoRA、LLMEraser）成为推动技术落地的关键支撑。

---

## Ⅱ. 代表性工作按主题深度解读  

### 1️⃣ LLM + 符号规划、对齐与忘记  
| 论文 | 核心贡献 | 方法亮点 | 实验场景/结果 |
|------|----------|----------|----------------|
| **1. Aligning LLM+PDDL Symbolic Plans …** | 首次将 **进化算法** 与 LLM‑PDDL 结合，用进化产生多样的 PDDL 目标约束，并利用 **LSTM 验证模型** 评估计划是否满足自然语言要求。 | - LLM 完成初始目标翻译（往往不精确）<br>- 进化产生轻微扰动的约束集合<br>- LSTM‑based 计划验证器作批量筛选 | 在 **海军灾难恢复** 任务中，进化约束显著提升计划对自然语言目标的遵循度，优于仅 LLM 翻译的基线。 |
| **4. Safety Alignment Backfires …** | 揭示 **文本‑图像扩散模型微调** 中的安全回退现象：微调会恢复被安全对齐（如去除裸体）时抑制的有害概念。 | - “Modular LoRA” 方案：将 **Safety LoRA** 与 **Fine‑Tuning LoRA** 分离训练，推理时合并。 | 在多种微调数据集上，Modular LoRA 既保留新任务性能，又避免有害概念的重新学习，胜过传统整体 LoRA。 |
| **5. Unified Parameter‑Efficient Unlearning for LLMs** | 提出 **LLMEraser** 框架，使用 **影响函数** 与实例级 **参数调节** 完成对特定数据的 **快速消除**，兼容 LoRA 等 PEFT 技术。 | - 将忘记任务划分为若干子类（删除、遮蔽、约束等）<br>- 通过影响函数定位关键参数，局部更新而无需全模型重训 | 在公开隐私泄露和有害信息数据集上，LLMEraser 达到 **>90%** 的忘记成功率，且模型整体性能下降 < 2%。 |
| **17. A Flexible Method for Behaviorally Measuring Alignment …** | 将 **Representational Similarity Analysis (RSA)** 引入 LLM/VLM 对齐评估，使用配对相似度评分比较模型与人类在 **文字、句子、图像** 三类任务上的语义结构。 | - 同时测量 **群体层面** 与 **个体层面** 对齐<br>- 挖掘模型超参数、Prompt 对齐度的影响 | 在多模型比较中，**GPT‑4o** 在文本任务上与人类最匹配；但所有模型均未捕捉到人类的 **个体差异**，提示对齐仍有显著提升空间。 |

> **科普解释**：  
> - **LLM+PDDL**：把自然语言描述的目标（比如“救援所有船员”）交给语言模型翻译成机器可执行的规划语言；但翻译往往不够精准。进化算法像是让这些翻译“变种”，挑选出最符合原始意图的版本。  
> - **Modular LoRA**：把安全防护和新任务学习分别封装为两个小模块，合起来使用时两者互不干扰，防止微调时“把禁用的东西重新打开”。  
> - **LLMEraser**：当模型泄漏了私人信息时，无需重新训练整个模型，只要定位并调小几条关键参数，就能让模型“忘记”这部分信息。  

### 2️⃣ LLM 在可及性与多模态中的提升  
| 论文 | 贡献摘要 |
|------|----------|
| **2. Empowering the Deaf and Hard of Hearing Community…** | 构建 **LLM‑增强的字幕流水线**：ASR 首步生成初稿，再由 **GPT‑3.5 / Llama2‑13B** 进行上下文感知纠错。实验显示 **WER** 从 23.07% 降至 9.75%（≈57% 改进），显著提升 DHH 群体的观看体验。 |
| **13. Forma mentis networks predict creativity…** | 将 **文本形式心智网络 (TFMN)** 与 **XAI (XGBoost + SHAP)** 结合，比较 **人类** 与 **GPT‑3.5** 对同一创意短文的评分差异。发现 GPT‑3.5 更依赖情感特征而非网络结构，对自己生成的文本评价偏高，提示大模型在创意评估上仍不等同于人类。 |
| **18. Fairness at Every Intersection…** | 在 **MIMIC‑Eye1** 与 **MIMIC‑IV ED** 多模态临床数据上，系统性挖掘 **交叉属性子群**（如种族×性别）的偏差。使用 **MedBERT / Clinical BERT / Clinical BioBERT** 进行统一文本表征，并提出子群特定的偏差缓解策略，实验表明在不同数据集与子群上均能显著提升公平性指标。 |

### 3️⃣ 神经组合优化（NCO）与约束感知  
| 论文 | 核心创新 |
|------|----------|
| **3. CaDA: Cross‑Problem Routing Solver with Constraint‑Aware Dual‑Attention** | 引入 **约束提示 (constraint prompt)** 与 **双注意力机制**：全局分支捕获图的整体连通性，稀疏分支聚焦关键节点。模型在 **16 种 VRP 变体** 上均实现 **SOTA**，证明约束感知的注意力设计能显著提升跨问题迁移能力。 |

### 4️⃣ AI‑驱动的无线通信与 UAV 轨迹  
| 论文 | 关键点 |
|------|--------|
| **6. Strategic Application of AIGC for UAV Trajectory Design…** | 使用 **WGAN** 生成环境特征，构建 **通道知识图 (CKM)**，随后把 CKM 融入 UAV 轨迹规划，实验表明在 **信道增益不确定性** 上有明显下降，提升了无线通信效率。 |

### 5️⃣ 移动端 LLM 与 Android Intent  
| 论文 | 亮点 |
|------|------|
| **7. DroidCall: A Dataset for LLM‑powered Android Intent Invocation** | 首个 **Android Intent** 召唤数据集 **DroidCall**（10k 条），并展示 **Qwen2.5‑3B、Gemma2‑2B** 在微调后可达 **GPT‑4o** 同等或更好水平。提供完整 **Android 应用** 与 **开源代码**，促进在端侧 AI 代理的落地。 |

### 6️⃣ 联邦学习个性化与知识蒸馏  
| 论文 | 创新点 |
|------|--------|
| **8. Federated Progressive Self‑Distillation with Logits Calibration…** | 通过 **logits 校准** 抑制本地训练时的 **全局知识遗忘**，并采用 **渐进式自蒸馏**（前一轮模型作“虚老师”）保留历史知识；同理构建 **融合标签** 以召回 **个性化知识**。在多种 IIoT 边缘数据异构场景下显著提升个性化模型性能。 |

### 7️⃣ 推荐系统的 Scaling Law 与数据质量  
| 论文 | 特色 |
|------|------|
| **9. Optimizing Sequential Recommendation Models with Scaling Laws and Approximate Entropy** | 对 **Transformer‑based SR** 建立 **Performance Law**，将 **HR / NDCG** 与模型规模、数据质量联系起来。提出 **Approximate Entropy (ApEn)** 作为数据质量度量，实验显示在不同数据规模下 ApEn 能精准预测模型的性能上限，为资源配置提供量化依据。 |

### 8️⃣ 人机协作的实时适配框架  
| 论文 | 方法概述 |
|------|----------|
| **10. Towards Real-time Adaptation of Embodied Agent in Human‑Robot Collaboration** | 设计 **MonTA (Monitor‑then‑Adapt)**：高频 **Monitor (7 Hz)** 检测协作需要；低频 **Adapter‑Subtask** 与 **Adapter‑Path** 提供目标指令与路径规划。通过 **Overcooked‑AI** 基准，新框架在团队协作流畅度和任务完成率上明显超越现有基线。 |

### 9️⃣ 知识图谱节点重要性增强  
| 论文 | 核心方法 |
|------|----------|
| **11. Node Importance Estimation Leveraging LLMs for Semantic Augmentation in Knowledge Graphs** | **LENIE**：① 基于 KG 进行 **聚类式三元组抽样**；② 使用 **节点专属自适应 Prompt** 把抽样结果与原始描述一起喂入 LLM，生成更丰富的 **增强描述**；③ 用增强描述初始化节点嵌入，提升下游 **NIE** 表现，实验达到 SOTA。 |

### 10️⃣ 自动驾驶安全场景覆盖  
| 论文 | 关键技术 |
|------|----------|
| **12. LAMBDA: Covering the Multimodal Critical Scenarios for ADS…** | 将 **Black‑Box Coverage (BBC)** 定义为在逻辑场景空间中覆盖尽可能多的危险子空间。提出 **LAMBDA**：利用 **Latent‑Action Monte‑Carlo Beam Search** 并引入 **采样密度自适应**，相比 **Random Search** 在 2‑维/5‑维合成函数上快 **33× / 6000×** 达到 95% 覆盖。 |

### 11️⃣ 全栈编程能力评估基准  
| 论文 | 贡献 |
|------|------|
| **14. FullStack Bench: Evaluating LLMs as Full Stack Coders** | 构建 **FullStack Bench**：覆盖 **基础编程、数据分析、软件工程、数学、机器学习** 五大领域，提供 **16 种编程语言** 的真实指令与单元测试。同步发布 **SandboxFusion** 执行工具，支持跨语言自动评估。实验展示当前 LLM 在多语言全栈
