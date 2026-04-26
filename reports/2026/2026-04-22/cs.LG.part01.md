# 2026-04-22 · cs.LG · Part 1/1

> 论文数：108 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑04‑22  cs.LG 每日研究动态报告  

**总览**  
本日共收录 **108 篇** 机器学习（cs.LG）论文，涉及 **强化学习 / 逆强化学习、核方法、图学习、生成式模型、可解释性/可靠性、模型压缩与高效推理、物理感知、联邦学习与隐私、时序预测、多任务/迁移学习、以及新兴的理论分析** 等多个热点方向。下面按主题对这些工作进行系统梳理，先概括每个大方向的共性与最新趋势，再逐篇给出核心贡献、方法要点、实验设置与主要结论，最后给出本日研究趋势的综合解读，力求让非专业读者也能把握前沿动向。

---

## 1️⃣ 热点方向概览  

| 方向 | 代表性关键词 | 近期热点 |
|------|--------------|-----------|
| **逆强化学习 & 半监督学习** | MaxEnt‑IRL, MESSI, pairwise penalty | 将未标注轨迹引入 IRL，提升模仿学习的样本利用率 |
| **大规模核学习 & Nystrom 采样** | Ridge Leverage Scores, INK‑ESTIMATE, streaming sketch | 只用一次遍历即可逼近核矩阵；理论保证在任意中间步骤都成立 |
| **图学习 & 拉普朗日稀疏化** | GSQUEAK, effective resistance, distributed streaming | 单通道、单遍处理新边，保持强谱近似，适用于大规模动态图 |
| **生成式大模型的高效部署** | Diffusion‑LLM, PTQ (GPTQ/HAWQ), Fairylambda, Stream‑CQSA, RateQuant, FASQ, FairyFuse | 量化鲁棒性、混合精度、显存调度、乘法‑free 推理，已从学术走向工业部署 |
| **可解释、可靠与校准** | Concept Graph Convolution, Energy‑Based Open‑Set AL, Differentiable Conformal Prediction, Calibration‑Sharpness coupling, Conditional Risk Calibration | 通过概念空间消息传递、能量模型、可微分正规化等手段提升模型透明度与可信度 |
| **结构化稀疏与正则化** | Pairing regularizer (GAN), Fourier Weak‑SINDy, Temporal‑extended MoE, Ridge Spectral Sparsification | 直接在潜空间或频域上约束模型，兼顾表达力与计算效率 |
| **多任务/迁移学习的谱方法** | SMART, MGDA‑Decoupled, COMPASS, META‑Additive Model | 通过谱相似性或自适应权重实现跨任务、跨语言的高效迁移 |
| **强化学习自我训练 & 策略优化** | Self‑Guided Self‑Play, Near‑Future Policy Optimization, Occupancy Reward Shaping, GRPO‑VPS | 通过引入“导向器”或“占用奖励”等机制解决自我对抗训练的崩塌/信用分配问题 |
| **物理信息融合与科学机器学习** | PI‑LSTM, Structure‑aware Variational Learning, Physics‑Enhanced OF‑DFT, Droplet‑LNO, Digital‑Twin GFlowNet | 把守恒律、变分原理直接写进网络或损失，显著提升在电池、流体、材料等领域的准确性 |
| **联邦学习、隐私与噪声标签** | DP‑CFL (PINA), FedSIR, Differentially Private Model Merging | 在异构、噪声、隐私约束环境下仍能保持收敛与泛化 |
| **时序 / 预测任务新方法** | Adaptive Conformal Anomaly Detection, Occupancy Reward Shaping, Event‑aware DeFi Forecasting, Conditional Diffusion Life‑cycle Forecaster, Temporal Early‑Detection of Microstructure Regimes | 结合时序模型、预测分布、风险度量，针对金融、工业、健康等多场景提供更可靠的前瞻预测 |
| **理论分析与训练动力学** | Edge of Stability, Stochastic Sharpness Gap, Intrinsic Dimension critique, Grokking detection (ILDR) | 对 GD/SGD 的曲率、梯度噪声、表征维度等进行细致数学刻画，为优化器设计提供新视角 |
| **高效推理系统与工具链** | BentoML scaling analysis, MCAP layer profiling, Tokenised Flow Matching (SBI), LKV cache eviction, HARBOR harness optimization | 从服务端系统评估到底层缓存调度、自动化配置搜索，覆盖全栈部署需求 |
| **其他创新** | Fourier Weak‑SINDy, Sheaf NN on SPD manifolds, GFlowNet for Digital Twins, ParetoSlider for multi‑objective diffusion control, Positive‑Negative Decoding for VLMs, etc. | 体现了跨学科、跨模态的创造性思路。 |

---

## 2️⃣ 代表性工作及核心贡献（按主题细分）

### 2.1 逆强化学习 & 半监督学习  
| 论文 | 核心贡献 | 方法特色 | 实验任务/数据 |
|------|----------|-----------|----------------|
| **[1] Maximum Entropy Semi‑Supervised Inverse Reinforcement Learning** | 首次将 **未标注轨迹** 融入 **MaxEnt‑IRL** 框架，形成 **MESS**I (Maximum Entropy Semi‑Supervised IRL)。 | 通过 **pairwise 轨迹惩罚** 将无监督轨迹的相似性约束加入最大熵目标，使模型在无标签数据上获得额外约束。 | 高速公路驾驶仿真与网格世界；在有无监督轨迹的条件下，成功提升了策略回报。 |
| **[10] On the Stability and Generalization of First‑order Bilevel Minimax Optimization** | 对 **双层极小极大** 优化的 **一般化误差** 进行首个系统化分析。 | 利用 **算法稳定性**（algorithmic stability）工具，对 **single‑timescale** 与 **two‑timescale** SGD‑ascent 给出 **细粒度上界**。 | 合成的双层极小极大任务以及超参数调优、RL 任务的实际实验，验证理论预估的学习‑泛化权衡。 |

### 2.2 大规模核学习与 Nystrom 采样  
| 论文 | 核心贡献 | 方法亮点 | 数据/实验 |
|------|----------|-----------|-----------|
| **[2] Analysis of Nystrom method with sequential ridge leverage scores** | 提出 **INK‑ESTIMATE**：在 **流式** 环境中仅一次遍历即增量估计 **Ridge Leverage Scores (RLS)**。 | 维护 **固定、与有效维度同阶的 sketch**，不依赖历史列；在每一步提供 **核矩阵近似误差** 与 **KRR 统计风险** 的保证。 | 在回归基准上与传统 Nystrom、随机采样比较，显示在相同内存预算下更低的预测风险。 |

### 2.3 图学习、拉普拉斯稀疏化与图结构学习  
| 论文 | 核心贡献 | 方法要点 | 实验 |
|------|----------|-----------|------|
| **[3] Improved large‑scale graph learning through ridge spectral sparsification** | **GSQUEAK**：在 **分布式流式** 场景下实时 **稀疏化图拉普拉斯**，仅保留 **有效阻抗**（effective resistances）。 | 单遍 **边流** 处理、分布式节点本地维护小规模 **sketch**，保证 **谱近似**（$(1\pm\epsilon)$ 拉普拉斯）并显著降低通信。 | 高速路网、社交网络流数据；稀疏化后 10‑30× 减少边数，保留原图的聚类、标签传播性能。 |
| **[25] Machine Learning for Two‑Stage Graph Sparsification for the Travelling Salesman Problem** | **两阶段**：先取 **α‑Nearest + POPMUSIC** 的并集保证召回，然后 **ML‑模型** 在保持高召回的前提下进一步压缩候选图。 | 只在 **候选图** 上训练，避免对完整 $|V|^2$ 完全图进行学习；使用 **跨距离类型、空间分布** 的通用特征。 | TSPLIB 多种距离度量（欧氏、曼哈顿、非欧）以及 50‑500 城市实例；相较单一启发式，密度下降 30‑40% 且保持 99% 以上的最优路径覆盖率。 |
| **[62] F²LP‑AP: Fast & Flexible Label Propagation with Adaptive Propagation Kernel** | **训练‑免费** 的 **标签传播**，通过 **几何中位数** 构造类原型并依据 **局部聚类系数 (LCC)** 动态调节传播核。 | 兼容 **同质/异质图**，无需梯度训练，且在 **大规模**（数百万节点）上比 GNN 快 10‑30×。 | Cora、Pubmed、ogbn‑arxiv、Reddit 等基准，准确率与同等层数 GNN 相当。 |

### 2.4 生成式大模型的高效推理与量化  
| 论文 | 核心贡献 | 方法细节 | 实验/指标 |
|------|----------|-----------|----------|
| **[4] On the Quantization Robustness of Diffusion Language Models in Coding Benchmarks** | 首次系统评估 **扩散 LLM** (CoDA) 在 **后训练量化 (PTQ)** 下的 **鲁棒性**，与同等规模 Auto‑Regressive LLM (Qwen3‑1.7B) 对比。 | 使用 **GPTQ** 与 **改进版 HAWQ** 两种 PTQ；在 **HumanEval**、**MBPP** 上测量 **低比特宽 (2‑4bit)** 的精度下降。 | CoDA 在 2‑4bit 量化下保持 **≤5%** 的准确率下降，而 Qwen3‑1.7B 下降约 **15‑20%**
