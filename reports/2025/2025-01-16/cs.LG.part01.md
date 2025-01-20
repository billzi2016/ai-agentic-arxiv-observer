# 2025-01-16 · cs.LG · Part 1/1

> 论文数：57 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑01‑16 cs.LG 每日研究动态报告**  
（共57篇论文，按主题聚合，力求覆盖每篇工作的核心贡献、方法特点、实验场景与主要发现。所有专有名词、模型、数据集均保持原文写法，未进行任何推断或补充。）

---

## 1. 本日热点概览  

| 热点方向 | 关联论文数量（≈） | 代表性技术/方法 |
|----------|-------------------|----------------|
| **轻量化/高效模型** | 12 | Adaptive Law‑Based Transformation (ALT)、Tessellated Linear Model (TLM)、Mono‑Forward、Free‑Knots KAN、FASP、MOGNET、BN‑Pool、ELM‑DeepONets、Overshoot Optimizer、Graph D3QN、Structured pruning、Coded Deep Learning (CDL) |
| **大语言模型（LLM）对齐、鲁棒性与系统化** | 10 | Clone‑Robust RLHF、Causal Reward Modeling、LLM Cascade Tuning,  LLM as Protein Optimizer、LLM for Wireless Comm., LLM‑router for MoE, LLM Survey for EDA, LLM‑guided Tutoring, LLM for Protein Design, LLM for Wireless Dataset |
| **多模态/医学/公共卫生** | 9 | Physics‑Informed NN for COVID‑19, Multimodal COVID‑19 review, CAD prognostic factors, Urban‑temperature prediction, IFRA fall‑risk scale, Depression detection (U‑Fair), EEG‑based subject ID, Task‑Vector Prompting (TVP‑loss) (shows in‑context learning), Adaptive trajectory embedding |
| **安全与联邦学习** | 5 | Cooperative Decentralized Backdoor Attacks on VFL, pFedWN (personalized FL over D2D), Vertical FL backdoor, ... |
| **理论学习/噪声模型** | 5 | Margin Halfspaces with Massart Noise (A Near‑optimal Algorithm), Learning Noisy Halfspaces (Perspectron), Identifying Information, ARMAX low‑rank graphical models, MatrixNet (learned group reps) |
| **强化学习/探索** | 4 | EVaDE (event‑based variational Thompson sampling), Overshoot optimizer, PixelBrax (GPU‑end‑to‑end RL), ... |
| **模型合并/持续学习** | 3 | Sequential Continual Model Merging, PAL (Prompting Analytic Learning for MMCIL), SCLIFD (class‑incremental fault diagnosis) |
| **物理/科学机器学习** | 4 | Physics‑Informed disease forecasting (PINN), Mesh‑topology‑robust neural simulators, Fokker‑Planck weight dynamics, Particle‑physics Lagrangian generation |
| **图/网络结构改进** | 4 | Adversarial‑Ensemble KAN for Wi‑Fi positioning, BN‑Pool, Graph Neural Networks for Travel‑Distance, Multi‑Head Self‑Attending Neural Tucker Factorization |

> **总体趋势**：本日的投稿显示 **“高效算力利用 + LLM 可信对齐”** 是两大驱动力；同时 **多模态医学诊断** 与 **安全/隐私‑联邦学习** 继续保持热度；在理论层面，**噪声下学习的样本复杂度** 与 **对称群学习** 也有显著进展。

---

## 2. 轻量化与高效模型  

### 2.1 端到端特征变换与轻量分类  

| 编号 | 方法 | 关键创新 | 任务 & 数据 | 结果概览 |
|------|------|----------|--------------|----------|
| **[1]** | **Adaptive Law‑Based Transformation (ALT)** | 在 LLT 基础上加入 **可变长移位窗口**，捕捉不同尺度的时间序列模式；仅需少量超参数。 | 时间序列分类（金融、健康、环境监测） | 在多个公开 TSC 基准上实现 **state‑of‑the‑art** 准确率，且推理速度快、解释性好。 |
| **[2]** | **Tessellated Linear Model (TLM)** | **凸区域划分 + 层次贪婪分割** 的 Piecewise‑Linear 方案，把复杂非线性映射拆成多个线性子模型。 | 声音年龄估计（TIMIT 数据集） | 在 **TIMIT** 上超越最先进的深度学习基线，且在小数据集上仍表现稳健。 |
| **[3]** | **Mono‑Forward (MF)** | 把 **Forward‑Forward (FF)** 的对比 “好/坏” 目标换成 **每层局部交叉熵**，保留局部学习的记忆优势。 | MLP、CNN、MLP‑Mixer on PathMNIST | 相比原始 FF，MF 在多网络上 **显著提升** 准确率；在 MLP‑Mixer 上超过传统 BP 并仅使用 **31%** 的显存。 |
| **[16]** | **FASP (Fast and Accurate Structured Pruning)** | **层间联动剪枝**：在一层删列的同时对应前层删行，保持张量兼容；采用 **Wanda‑style** 剪枝度量 + 权重恢复。 | OPT 与 LLaMA 系列（125M‑30B） | 以 **17 s** 完成 OPT‑125M、**15 min** 完成 LLaMA‑30B 剪枝，保持或提升下游 perplexity。 |
| **[27]** | **Overshoot** | 在动量 SGD/Adam 中，梯度在 **“被动 momentum 位移后”** 的位置计算，从而更贴近未来更新方向。 | 多任务基准（视觉、语言、强化学习） | 收敛步数平均 **省 15%**，在多数基准上超越标准动量与 Nesterov。 |
| **[28]** | **MatrixNet** | **学习变换矩阵** 来表示群元素，而非手工预定义的正规表示；可处理有限群及 **Artin braid group**。 | 对称群上回归/分类任务 | 在样本效率、对更长 word‑length 的泛化上优于基线 equivariant 网络。 |
| **[29]** | **两类新型 Inter‑Dataset 相似度度量** | 基于 **信息论** 与 **分布匹配** 的新度量，提供更快、更稳健的相似度评估。 | 合成数据评价、特征选择评估 | 在两大实验中展示 **较低计算量 + 更一致的判别**。 |
| **[34]** | **ARMAX 低秩图形模型辨识** | 将 **噪声测量** 视为 **稀疏＋低秩** 分解，在 **最大熵协方差延拓 + ARMAX** 框架下用 MLE 求解。 | 大规模系统的低秩过程辨识（仿真） | 实验验证在噪声环境下仍能准确恢复低秩结构。 |
| **[45]** | **MSNTucF (Multi‑head Self‑Attending Neural Tucker Factorization)** | 在 Tucker 分解上加入 **神经网络 + 多头自注意**，捕获复杂时空交互。 | QoS 动态缺失值预测（两真实数据集） | 超越所有传统张量分解与深度基线，误差显著降低。 |
| **[48]** | **BN‑Pool** | **贝叶斯非参** 聚类池化，自动决定超节点数；采用监督+无监督联合损失控制图结构保真。 | 多种图分类基准 | 与软聚类池化同等性能，且 **显著降低** 计算冗余。 |
| **[50]** | **Coded Deep Learning (CDL) / Relaxed‑CDL** | 将 **信息论编码** 融入前向/反向传播，用 **可微分概率量化** 同时压缩权重与激活；训练期间保持 **熵约束**。 | 多任务图像/语言基准 | 在压缩率/精度平衡上优于现有 SOTA（如 HAWQ、QAT），并降低并行通信成本。 |
| **[55]** | **Lossless Vector‑ID Compression** | 利用 **ANs / Wavelet Tree** 对倒排表/图链接的 ID 进行 **无损压缩**（≈7×）。 | 大规模 ANN 索引（10⁹ 规模） | 索引大小下降 **30%**，搜索速度基本不受影响。 |
| **[57]** | **Optimization Strategies for Transformers & LLMs** | 综合 **4‑bit 量化、知识蒸馏、结构化剪枝**；提出 **通用优化方程** 用于评价能效‑精度权衡。 | 多种 LLM 基准 | 量化+剪枝组合可在 **≤0.5%** 精度损失下实现 **80%** 参数/算力削减。 |

**共性**：所有工作均聚焦 **“少参数/少算力、保持或提升性能”**，多通过 **结构化稀疏、可解释的特征变换或自适应度量** 来实现。  

**亮点对比**  

- **ALT vs. LLT**：ALT 加入 **可变长窗口**，显著提升对多尺度模式的捕捉能力。  
- **Mono‑Forward vs. FF**：MF 通过 **跨层交叉熵** 消除对比“好/坏”目标的局限，实验表明对 **局部学习** 仍能保持竞争力。  
- **Free‑Knots KAN vs. 原始 KAN**：在保证 **C² 连续** 的同时，将可训练参数数量压至 **MLP 水平**，并在 8 项跨域基准上显示 **更稳的训练**。  
- **MOGNET**：通过 **在线 Cellular Automaton 生成权重** 与 **多路复用位移**，在 **<2 MB** 预算下仍领先 1% 以上的精度。  
- **ELM‑DeepONets**：将 **Extreme Learning Machine** 直接用于 DeepONet 的 **最小二乘** 求解，省去反向传播，使训练时间从数小时降至 **分钟级**，且在 ODE/PDE 基准上 **精度提升**。  

---

## 3. 大语言模型（LLM）对齐、鲁棒与系统化  

| 编号 | 方向 | 方法核心 | 实验设置 & 主要发现 |
|------|------|----------|----------------------|
| **[5]** | **RLHF 稳健性（Clone‑Robust）** | 引入 **近重复 (approximate clones) 稳健性**；提出 **Weighted MLE** 对相似备选项加权。 | 在标准 RLHF 基准上，Weighted MLE 在 **奖励函数** 对克隆扰动的敏感度显著下降，仍保持原有的收敛速率。 |
| **[12]** | **LLM Cascade 调优** | **Markov‑Copula** 概率模型描述层级 LLM 错误依赖，利用 **连续优化** 调整置信阈值。 | 与 Bayesian Optimization 相比，在 **k≥3** 连续模型中提升 **4.3%** AUC‑error‑cost，样本数 ≤30 时提升 **10.2%**。 |
| **[35]** | **因果奖励 (Causal Reward) 对齐** | 在 RLHF 中加入 **反事实不变性** 约束，使奖励对无关变量保持不变。 | 在合成与真实数据集上抑制长度偏好、恭维行为等 spurious correlations，提升 **公平性与可靠性**。 |
| **[6]** | **LLM 作为蛋白质序列优化器** | 将 **LLM** 置入 **导向进化框架**，通过 **Pareto + 预算约束** 搜索序列。 | 在 **合成** 与 **实验** 两类适应度景观上均实现显著的序列改进，证明 LLM 具备 **隐式生物学知识**。 |
| **[37]** | **LLM‑无线通信数据集 & 微调** | 构建 **多跳问答** 数据集（true/false、选择题），提出 **Pointwise‑V‑Information (PVI)** 微调目标。 | 对 GPT‑4、Llama‑3 等模型进行微调后，ROUGE‑L 在 **技术文献摘要** 上提升 **20.9%**，并展示 **NOMA** 题目求解能力。 |
| **[38]** | **LLMoE：LLM‑路由的 MoE** | 把 **LLM** 作为 **router** 为传统 **MoE** 提供上下文感知的专家选择（使用历史价格+新闻）。 | 在真实多模态股市数据上，LLMoE 超越传统 MoE 与纯神经网络基线，且解释性更强。 |
| **[39]** | **LLM 在电子设计自动化（EDA）综述** | 系统梳理 **模型架构、规模、定制化技术** 在 **EDA** 中的落地现状与挑战。 | 为业界提供 **技术路线图**，指出 **大型语言模型** 在 **电路布局、约束解决** 等任务的潜在突破口。 |
| **[53]** | **LLM‑辅助社交技能辅导系统** | 让教师 **与 LLM 共创** 实时情
