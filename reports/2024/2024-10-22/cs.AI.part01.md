# 2024-10-22 · cs.AI · Part 1/1

> 论文数：39 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2024‑10‑22 cs.AI 当日研究动态报告  
**（共 39 篇论文）**  

### 一、整体热点概览  

| 序号 | 研究主题 | 关键关键词（保留英文原词） |
|------|----------|-----------------------------|
| 1、4、30、16、20、33、34、37 | **LLM 公平‑隐私‑安全/偏见评估与缓解** | Direct Preference Optimization (DPO)、SPIN、Representation Engineering、Bias‑Mitigation、Multimodal Safety, FairLoRA |
| 2、5、25、30、17、18、11 | **因果推理、行为引导与多模态安全** | Causal inference, CausalEval, Predictive‑Decoding, Position‑Invariant Accuracy (PIA), Explainable Conditional Diffusion |
| 8、29、28、25 | **LLM 在 AutoML、规划、偏好学习中的代理化** | Gradient Trajectory Pursuit (GTP)、Tree‑Search Enhanced LLM Agents (SELA)、In‑Context Preference Learning (ICPL) |
| 12、13、14、19、31 | **LLM 与图结构/知识图谱/遥感的跨模态融合** | CATS、LensGNN、SaVe‑TAG、GEMCODE、HyperspectralViTs |
| 6、7、15、35、24、22 | **小模型/特定领域 LLM 应用：基因、医学、睡眠、蛋白质、合成数据** | AskBeacon、Genomator、SleepCoT、DeLLiriuM、RL‑DIF |
| 9、10、31、19 | **资源‑高效推理、行业趋势、生成式药物/遥感** | Quantile‑Constrained Inference (QIC)、Industry 5.0、GEMCODE |
| 21、22、23、26、27 | **算法‑层面的新方法与宏观思考** | Deep Heuristic Search (DHS)、Permutation picture, Trustworthy XAI, Creativity in AI, Responsibility in multi‑value settings |
| 38、39 | **数据标注与决策分析新工具** | TESSA、TOPSIS |

从整体上看，**“LLM 的安全、伦理与公平性”**仍是最大关注点，围绕偏好学习、误行为检测、偏见度量与缓解展开大量工作；与此同时，**因果推理、行为引导与多模态顺序敏感性**的研究正快速深化，以期提升模型可解释性和稳健性。  
在应用层面，**小模型/特定领域 LLM**（基因组、医疗、睡眠）与**生成式合成数据**（Genomator）展示了在数据稀缺、隐私受限环境下的可行路径；**跨模态图‑LLM 融合**（LensGNN、SaVe‑TAG、CATS）凸显了将结构化图信息与大语言模型的语义能力结合的趋势。  
**资源‑高效推理**（QIC、动态门控网络）与**行业宏观趋势**（Industry 5.0、共晶药物设计）展示了 AI 向实际部署、工业落地的加速。

下面对每个方向进行深入评述，并逐篇给出核心贡献概览。

---

### 二、代表性工作深度评述  

#### 1. LLM 对齐、偏好学习与数据效率  
**[1] Optimizing LLMs with Direct Preferences: A Data Efficiency Perspective**  
- **核心贡献**：系统性比较了 Direct Preference Optimization (DPO) 在不同规模偏好数据上的表现。实验显示：① 随数据量提升模型性能提升且更稳定；② 多样化数据集（对话式 vs. QA）显著提升效果；③ 对话式提示微调的模型优于仅使用 QA 提示的模型。  
- **意义**：首次给出“在数据受限环境下使用 DPO”的性能曲线，为实际部署提供了“最小可用数据量”参考。  

**[8] Influential Language Data Selection via Gradient Trajectory Pursuit**  
- **核心贡献**：提出 **Gradient Trajectory Pursuit (GTP)**，在 **L0‑norm** 正则化框架下联合选择数据点，实现去重、压缩（0.5% 数据即可达到全量性能）。相比传统 top‑k 选择更高效且易并行。  
- **意义**：为大模型训练数据筛选提供了可扩展的数学工具，直接降低了训练成本。  

#### 2. 公平‑隐私‑安全冲突及缓解  

**[4] The Tug of War Within: Mitigating the Fairness‑Privacy Conflicts in Large Language Models**  
- **核心贡献**：发现 **Supervised Fine‑Tuning (SFT)** 提升隐私意识会导致公平性大幅下降；提出 **SPIN**（Suppress the Privacy and fairness coupled I neurons），一种 **training‑free** 方法，通过削弱公平‑隐私耦合神经元的互信息来同步提升两者（在 Qwen‑2‑7B‑Instruct 上分别提升 12.2% 与 14.0%）。  
- **意义**：首次从信息论视角解释公平‑隐私冲突，并提供了不依赖大量标注的通用缓解手段。  

**[16] Revealing Hidden Bias in AI: Lessons from Large Language Models**  
- **核心贡献**：对招聘面试报告生成的四大 LLM（Claude 3.5、GPT‑4o、Gemini 1.5、Llama 3.1 405B）进行性别、种族、年龄偏差分析；展示 **LLM‑based 匿名化** 能显著降低性别偏差，但不同模型表现差异大，Llama 3.1 405B 整体偏差最低。  
- **意义**：提供了评估 LLM 偏见的可复制实验框架，指出模型选择对公平性的决定性影响。  

**[20] Insights on Disagreement Patterns in Multimodal Safety Perception across Diverse Rater Groups**  
- **核心贡献**：在 630 名跨 30 个交叉人口组的 1000 条文本‑图像生成安全标注上发现显著的跨群体感知差异；这些差异在不同安全违规类型上表现不一，并与专家标注形成显著偏离。  
- **意义**：首次系统化展示 **多模态安全评价的族群差异**，呼吁在安全评测中引入更广泛的社会多样性。  

**[34] FairLoRA: Unpacking Bias Mitigation in Vision Models with Fairness‑Driven Low‑Rank Adaptation**  
- **核心贡献**：将 **LoRA** 与公平正则化结合，最小化各子类 loss 方差；实验表明 “更高 LoRA rank 并非必需”，取决于模型、数据与任务。对 ViT、DiNO、CLIP 在分布迁移情境下均有提升。  
- **意义**：为视觉模型提供了轻量级、可解释的公平微调方案，兼顾性能与计算成本。  

**[37] Revisiting Technical Bias Mitigation Strategies**  
- **核心贡献**：从 **健康医疗** 场景出发，对现有技术性偏见缓解方法在 “定义偏见主体、策略选取、时机、受众、上下文” 五维度的局限性进行结构化评估；提出 **价值敏感 AI** 作为补足方案。  
- **意义**：将技术偏见研究提升到 **价值层面**，对后续跨学科合作提供了思路。  

#### 3. 因果推理与行为引导  

**[5] CausalEval: Towards Better Causal Reasoning in Language Models**  
- **核心贡献**：系统化梳理 LM 在因果推理中的两大角色（**reasoning engine** vs **knowledge helper**），并在多任务上实证评估现有模型与增强方法的表现，给出 **7.2% 平均 MRR** 提升的潜在方向。  
- **意义**：为因果推理研究提供了统一的评价基准和方法论框架。  

**[2] LLMScan: Causal Scan for LLM Misbehavior Detection**  
- **核心贡献**：利用 **因果推断** 检测 LLM “内部状态” 在产生不当输出时的分布变化。通过分析 **输入 token → transformer 层** 的因果贡献，训练出轻量级检测器，可在多任务上实现高精度误行为检测。  
- **意义**：首创将因果分析用于 **实时误行为监控**，为安全防护提供了新思路。  

**[25] Non‑myopic Generation of Language Models for Reasoning and Planning**  
- **核心贡献**：从 **Optimal‑Control** 视角提出 **Predictive‑Decoding**，在解码阶段引入 **Model Predictive Control** 对未来轨迹进行重加权，显著降低 LLM 的“短视”错误；在数学、代码、Agent 任务上均超过搜索基线且计算更高效。  
- **意义**：提供了一种 **不增加计算负担的非短视规划** 方法，拓宽了 LLM 在复杂决策场景的适用性。  

**[30] Towards Reliable Evaluation of Behavior Steering Intervention in LLMs**  
- **核心贡献**：批判现有 Representation Engineering 评估缺失的四大属性，提出 **量化‑可视化** 管线并对 **truthfulness** 与 **corrigibility** 两类行为引导方法进行客观对比，发现部分公开声称有效的干预实际效果有限。  
- **意义**：为 **行为引导技术** 建立了更严格的评估标准，推动社区向可重复、可比较的实验方法转变。  

#### 4. 多模态大模型的顺序敏感性与可解释性  

**[17] Order Matters: Exploring Order Sensitivity in Multimodal Large Language Models**  
- **核心贡献**：系统实验揭示 MLLM 在 **输入顺序** 上高度敏感（性能波动 14–18%），尤其偏好 **首尾位置**。基于此提出 **位置‑invariant 评估指标 (PIA)**，并利用关键帧/文本置于首尾提升模型表现。  
- **意义**：提醒研究者在 **Prompt‑Engineering** 时必须考虑多模态顺序，PIA 为今后公平评测提供基准。  

**[11] Scene‑Aware Explainable Multimodal Trajectory Prediction**  
- **核心贡献**：提出 **Explainable Conditional Diffusion‑based Multimodal Trajectory Prediction (DMTP)**，结合 **Shapley Value** 评估全局与局部特征重要性，实现对自动驾驶车辆轨迹预测原因的可解释化；在 Waymo Open Motion Dataset 上显著提升准确率。  
- **意义**：将 **可解释性** 与 **多模态扩散模型** 融合，为安全关键行业提供了“可追溯”预测方案。  

**[18] An Eye for an AI: Evaluating GPT‑4o's Visual & Geometric Reasoning via Computer Graphics Questions**  
- **核心贡献**：构建两套 **Computer Graphics** 题库（视觉感知与几何推理），评测 GPT‑4o 在纯视觉/语言混合任务上的表现。结果显示虽然 GPT‑4o 能在部分视觉任务上自行完成，但仍在准确性、生成质量上受限。  
- **意义**：为 **多模态 LLM** 在教育与教学辅导场景的可行性提供了实证基准。  

#### 5. LLM 与图/知识图谱的跨模态融合  

**[12] Context‑aware Inductive Knowledge Graph Completion with Latent Type Constraints and Subgraph Reasoning (CATS)**  
- **核心贡献**：利用 **LLM** 通过 **type‑aware reasoning** 与 **subgraph reasoning** 两阶段评估查询三元组的真实性；在 18 项设置中 16 项实现 **平均 MRR 提升 7.2%**。  
- **意义**：展示 LLM 能够在 **归纳 KG 完成** 中补足传统路径搜索的局限，实现 “语言+结构” 双向推理。  

**[13] Can Large Language Models Act as Ensembler for Multi‑GNNs? (LensGNN)**  
- **核心贡献**：提出 **LensGNN**：先对多路 GNN 输出进行 **对齐映射**，再用 **LoRA** 将 GNN 表征注入 LLM，实现 **图结构 + 文本语义** 的统一表示；实验表明在多数据集上超越单一 GNN 与纯 LLM。  
- **意义**：为 **图‑语言混合任务**（如社交网络分析、知识图谱问答）提供了新范式。  

**[14] SaVe‑TAG: LLM‑based Interpolation for Long‑Tailed Text‑Attributed Graphs**  
- **核心贡献**：把 **Vicinal Risk Minimization** 的 “数值内插” 改为 **LLM 文本层级插值**，生成 **语义上在流形上的少数类样本**；通过 **confidence‑based edge assignment** 保证结构一致性，显著提升长尾节点分类性能。  
- **意义**：首次在 **长尾图学习** 中直接利用 LLM 进行 **语义生成**，为不平衡图数据提供了可解释的增补方式。  

**[19] Hybrid Generative AI for De Novo Design of Co‑Crystals with Enhanced Tabletability (GEMCODE)**
