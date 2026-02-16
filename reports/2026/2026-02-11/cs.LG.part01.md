# 2026-02-11 · cs.LG · Part 1/1

> 论文数：147 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑11 cs.LG 每日研究动态报告  

**概览**  
本日报告收录了 **arXiv cs.LG**（机器学习）类别 147 篇最新论文。为了帮助读者快速把握全局，报告按研究主题进行划分，每个主题先给出该方向的共性趋势与热点，再逐篇列出论文的核心贡献、技术要点、实验场景与评估结果。所有描述均严格依据摘要，未进行任何捏造或推断。  

---

## Ⅰ 热点方向概览  

| 主题 | 关键趋势 | 代表性工作 |
|------|----------|------------|
| **医疗健康与生物信息** | 深度模型正向渗透至公共卫生、临床时间序列、基因组与神经信号分析，侧重可解释性、隐私保护以及跨资源（低资源）迁移。 | “Deep learning outperforms traditional machine learning methods in predicting childhood malnutrition”、 “Capture Timing‑Attention of Events in Clinical Time Series”、 “dnaHNet: A Scalable and Hierarchical Foundation Model for Genomic Sequence Learning”。 |
| **图结构学习 / 图神经网络** | 将图结构显式编码到语言模型、通过自适应对齐或扩散桥接实现跨域迁移；新型聚类/链接函数（Chamfer‑linkage）提升层次聚类质量。 | “Colorful Talks with Graphs”、 “Learning Adaptive Distribution Alignment with Neural Characteristic Function for Graph Domain Adaptation”、 “Chamfer‑Linkage for Hierarchical Agglomerative Clustering”。 |
| **大语言模型（LLM）方法创新** | 关注 **可解释性、效率、鲁棒性、知识编辑**：如 Token‑Adaptive层执行、量化鲁棒、LUCID‑Attention、LoRA‑based化学反应预测、基于稀疏自动编码器的控制RL等。 | “QTALE: Quantization‑Robust Token‑Adaptive Layer Execution for LLMs”、 “LUCID: Attention with Preconditioned Representations”、 “MoEEdit: Efficient and Routing‑Stable Knowledge Editing for Mixture‑of‑Experts LLMs”。 |
| **Transformer 结构与注意力机制** | 对 **归一化、位置嵌入、注意力扩散** 进行系统化分析；提出 **TaperNorm、LUCID、RoPE‑理论界限、路由吸收** 等新机制以提升训练效率和长上下文表现。 | “Gated Normalization Removal and Scale Anchoring in Pre‑Norm Transformers”、 “Rotary Positional Embeddings as Phase Modulation: Theoretical Bounds on the RoPE Base for Long‑Context Transformers”。 |
| **强化学习 / 交互式学习** | **策略优化、离线 RL、奖励模型** 的稳健性提升；新型 **RL‑TT、VESPO、DAWN、FlexDOME** 等框架聚焦信用分配、价值学习、强约束安全。 | “Prioritize the Process, Not Just the Outcome: Rewarding Latent Thought Trajectories Improves Reasoning in Looped Language Models”、 “What Makes Value Learning Efficient in Residual Reinforcement Learning?”、 “Near‑Constant Strong Violation and Last‑Iterate Convergence for Online CMDPs via Decaying Safety Margins”。 |
| **生成模型、流匹配与扩散** | **二元流匹配、预测‑损失对齐、基于流的组合优化**；提出 **CycFlow、Binary Flow Matching、Deterministic Geometric Flows** 等方法提升离散/连续生成质量与效率。 | “Binary Flow Matching: Prediction‑Loss Space Alignment for Robust Learning”、 “Transport, Don't Generate: Deterministic Geometric Flows for Combinatorial Optimization”。 |
| **优化、理论分析与系统** | **随机投影对影响函数、层级贝叶斯、最优控制视角** 的新理论；**高维数据湖基准（LakeMLB）**、**MIPLIB‑NL**等实用基准推动大规模建模评估。 | “A Unified Theory of Random Projection for Influence Functions”、 “LakeMLB: Data Lake Machine Learning Benchmark”。 |
| **多模态与跨域学习** | **跨模态图表示、物理先验混合模型、基于视觉的搜索** 等，强化 **结构‑语义统一** 与 **可解释性**。 | “A Multimodal Conditional Mixture Model with Distribution‑Level Physics Priors”、 “ICA: Information‑Aware Credit Assignment for Visually Grounded Long‑Horizon Information‑Seeking Agents”。 |
| **隐私、联邦学习与安全** | **差分隐私、联邦预处理、对抗防御、模型水印** 等技术在真实业务场景（光学网络、脑电、药物发现）中落地。 | “Experimental Demonstration of Online Learning‑Based Concept Drift Adaptation for Failure Detection in Optical Networks”、 “Collaborative Threshold Watermarking”、 “Roughness‑Informed Federated Learning”。 |
| **科学机器学习（物理、材料、化学）** | **张量方法、证据深度学习、物理‑信息网络**，提升 **可解释性、数据稀疏适应** 与 **不确定性量化**。 | “Tensor Methods: A Unified and Interpretable Approach for Material Design”、 “Equivariant Evidential Deep Learning for Interatomic Potentials”。 |

---

## Ⅱ 主题详细报告  

### 1️⃣ 医疗健康与生物信息  

| 编号 | 论文标题 | 核心贡献 & 方法 | 任务/实验对象 | 关键实验结论 |
|------|----------|----------------|----------------|--------------|
| 1 | **Deep learning outperforms traditional machine learning methods in predicting childhood malnutrition** | 系统比较 16 种机器学习和深度学习模型（包括 **TabNet**）在尼泊尔 MICS 2019 调查数据上预测 5 岁以下儿童营养不良。 | 预测复合营养不良指标（结合发育迟缓、消瘦、体重不足） | TabNet 在 F1 与召回率上显著优于 SVM、AdaBoost；特征重要性揭示母亲教育、家庭财富、儿童年龄是主要预测因子。 |
| 2 | **Capture Timing‑Attention of Events in Clinical Time Series** | 提出 **LITT (Individual‑Level Time Transformation)**：通过对事件进行可计算的“相对时间”映射，使注意力聚焦于时间顺序一致的关键事件。 | 乳腺癌患者 EHR 长期随访数据 → 预测心脏毒性‑引发心脏疾病出现时间 | 在 3,276 名患者上超越基准与最新生存分析方法；实现事件‑时间聚焦的可解释轨迹对齐。 |
| 6 | **Experimental Demonstration of Online Learning‑Based Concept Drift Adaptation for Failure Detection in Optical Networks** | 在线学习框架针对概念漂移进行自适应，提升光网络故障检测性能。 | 光纤通信网络故障检测（实时） | 与静态模型相比提升 **70 %** 检测性能，且保持低延迟。 |
| 31 | **A Swap‑Adversarial Framework for Improving Domain Generalization in Electroencephalography‑Based Parkinson's Disease Prediction** | 建立首个 ECoG（与 EEG）帕金森病预测公开基准；提出 **Swap‑Adversarial Framework (SAF)**，包括跨受试者 Balanced Channel Swap 与域对抗训练。 | 大鼠 6‑OHDA 模型的长时程 ECoG 数据 + 公共 EEG 基准 | 在跨受试者、跨会话、跨数据集三种设置上均显著超越所有基线，展示强鲁棒性。 |
| 33 | **Bridging the Compression‑Precision Paradox: A Hybrid Architecture for Clinical EEG Report Generation with Guaranteed Measurement Accuracy** | 将 **信号处理提取精确测量** 与 **LLM 文本生成** 分离；使用跨模态桥接确保报告中数值精准（误差 < 0.5 Hz）。 | TUH、CHB‑MIT EEG 数据 → 自动报告生成 | 假阳性率降低 60 %，检测速度提升 50 %，在真实临床部署中保持高精度。 |
| 47 | **Pupillometry and Brain Dynamics for Cognitive Load in Working Memory** | 对比 **瞳孔测量** 与 **EEG** 在认知负荷分类上的效能；使用 Catch‑22 特征 + 传统机器学习。 | OpenNeuro “Digit Span Task” 数据集 | 瞳孔特征单独即可媲美 EEG，且模型解释性更好（通过 SHAP）。 |
| 48 | **Mitigating Reward Hacking in RLHF via Bayesian Non‑negative Reward Modeling** | 引入 **BNRM**：在 Bradley‑Terry 偏好模型上加入稀疏非负因子层，实现奖励的解耦与去噪。 | 人类偏好收集的奖励模型（LLM 对齐） | 在 RewardBench 上显著降低奖励过度优化，提升跨分布稳健性，且提供更可解释的奖励分解。 |
| 49 | **Generative clinical time series models trained on moderate amounts of patient data are privacy preserving** | 使用多种隐私攻击（membership inference、re‑identification）审计基于 MIMIC‑IV、eICU 的生成时间序列模型。 | 医疗时间序列生成模型 | 当训练数据规模足够时，已知攻击几乎失效；DP 机制对效用影响大于隐私收益，提示需慎重使用。 |
| 51 | **Evaluation metrics for temporal preservation in synthetic longitudinal patient data** | 定义四类 **时间保持** 评估指标（边际、协方差、个体层次、测量结构），揭示仅边际相似不足以保证时间动态真实性。 | 合成纵向患者数据（多模态） | 实验表明数据质量、测量频率、预处理方式显著影响时间保持；建议多维度评估。 |
| 71 | **Time Series Foundation Models for Energy Load Forecasting on Consumer Hardware: A Multi‑Dimensional Zero‑Shot Benchmark** | 对 **Chronos‑Bolt、Chronos‑2、Moirai‑2、TinyTimeMixer** 四款时间序列基础模型进行零-shot 电力负荷预测，跑在消费级 CPU 上。 | ERCOT 2020‑2024 小时负荷数据 | 在 2048 h 上 MASE≈0.31，较 Seasonal Naive 减少 47 %；Chronos‑2 能提供良好置信区间（95 %覆盖率 90 %）。 |
| 70 | **Enhancing Multivariate Time Series Forecasting with Global Temporal Retrieval** | 提出 **Global Temporal Retriever (GTR)**：全局周期性嵌入+检索模块，可在不改动主模型的情况下扩展历史视野。 | 多个公开 MTSF 数据集（包括电力、交通） | 与基线模型对比均显著提升，且参数/计算开销极小。 |
| 92 | **Learning Page Order in Shuffled WOO Releases** | 使用指针网络、Seq2Seq、成对排序模型对多页文档进行顺序恢复；发现 **Transformer 在长文档上泛化失效**。 | 5,461 份荷兰政府公开文件（2‑25 页） | 最佳模型在 2‑5 页上 Kendall‑τ=0.95，在 15 页上仅 0.72；表明长序列结构学习仍是挑战。 |
| 119 | **AI‑Driven Clinical Decision Support System for Enhanced Diabetes Diagnosis and Management** | 基于 **混合专家系统**（专家规则 + 机器学习），使用 BMI、空腹血糖、HbA1c 等特征，构建糖尿病诊断 CDSS。 | 1,298 名患者（训练 650，测试 648）+ 105 人的临床前测 | 预测准确率 ≥ 98.8 %，与内分泌专家一致率 98.5 %，显著高于非专科医生（85 %）。 |

> **趋势点评**  
> - **可解释性** 与 **因果/时间对齐** 成为临床序列建模的核心，而 **TabNet、LITT、SAF** 等模型通过注意力或特征交互实现透明预测。  
> - **隐私评估** 正在从“加噪”转向“攻击审计”，显示生成式模型在大规模医疗数据上已有一定的安全基线。  
> - **低资源适配**（如尼泊尔营养筛查）显示 **注意力‑基模型**（TabNet）在缺乏大规模标签时仍能保持竞争力。  

---

### 2️⃣ 图结构学习与图神经网络  

| 编号 | 论文标题 | 核心贡献 & 方法 | 任务/数据 | 关键实验 |
|------|----------|----------------|----------|----------|
| 3 | **Colorful Talks with Graphs: Human‑Interpretable Graph Encodings for Large Language Models** | 将 **WL‑相似类 → 颜色 token** 方式注入 LLM Prompt，实现图结构的自然语言化；提升 LLM 在图算法与预测任务上的表现。 | 多种合成与真实图任务 | 显著提升 LLM 在全局结构推理上的准确率。 |
| 25 | **Learning Adaptive Distribution Alignment with Neural Characteristic Function for Graph Domain Adaptation** | 提出 **ADAlign** 与 **Neural Spectral Discrepancy (NSD)**，自动发现并对齐跨域图的属性‑结构差异，无需手工特征。 | 10 数据集、16 转移任务 | 超越所有现有 GDA 基线，且显著降低显存/训练时间。 |
| 28 | **DiffGDA: Diffusion‑based Graph Domain Adaptation** | 把 **SDE‑驱动的连续时间扩散** 用于源‑目标图的逐步演化；域感知网络引导生成过程向目标分布收敛。 | 多领域图转移基准（14 任务） | 一致优于 ADAlign、GDA‑GAN 等最新方法。 |
| 19 | **Chamfer‑Linkage for Hierarchical Agglomerative Clustering** | 将 **Chamfer 距离** 引入 HAC 作为新链接函数，在 $O(n^2)$ 复杂度内
