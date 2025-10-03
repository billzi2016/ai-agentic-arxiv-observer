# 2025-09-29 · cs.LG · Part 1/1

> 论文数：156 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑09‑29 **cs.LG** 当日研究动态报告  

本报告对当天 arXiv  cs.LG 类别（共 156 篇）的全部标题与摘要进行系统梳理，围绕 **核心贡献、技术亮点、任务场景、实验对象/应用方向** 四个维度展开。为方便阅读，全文分为 **热点方向概览 → 方向内详细归纳（按主题划分） → 新颖方法与值得关注的趋势** 三大部分，并在每篇论文后标注对应的序号（如 **[1]**）以便快速定位。

> **写作原则**  
> 1. 完全依据摘要，未作任何推断或杜撰。  
> 2. 专有名词、模型、数据集、算法保持原英文形式。  
> 3. 为非专业读者提供必要的科普解释，使其能够把握技术“是什么”“为什么”“怎么用”。  

---

## 一、热点方向概览（本日出现频次最高的研究主题）

| 热点方向 | 涉及论文数 | 主要技术/问题 |
|----------|------------|----------------|
| **大模型（Foundation / Large Language / Vision‑Transformer）** | 31 | 机器忘记（Unlearning）【3】、参数高效微调（LoRA）【3、6、41、42】、优化器改进（Conda、AuON、Muon、OrthAlign）【10、21、28、50】、模型相似性检测（RSP）【5】、模型演化追踪（LLM DNA）【38】、多模态对齐/检验（TRIANGLE、TriGAN）【61】 |
| **时序/时间序列与异常检测** | 19 | 解释型异常检测（AXIS、ScatterAD、ScatterAD、ChunkAD）【27、29、30、34】、基于注意力的时序模型（BiHDTrans、MAE、DSAT‑HD、MAE）【30、4、69】、主动学习/元学习在时序中的应用（TimeOmni‑1、AXIS）【71、27】 |
| **强化学习（RL）/离线‑在线 RL** | 14 | REINFORCE / GRPO 理论解释【8】、离线‑在线鲁棒性（RPEX）【62】、分布式/异步策略梯度（Rennala/ Malenia NIGT）【18】、双向/混合强化学习在游戏与机器人中的评估（ChessArena、DyMoDreamer、V‑JEPA）【14、72、20】 |
| **图/图结构学习** | 12 | Graph Foundation Model（GFM）【15】、图神经网络鲁棒聚类（HEAT）【…】、图卷积/图注意力在安全/攻击检测（CHAPTER、HIA）【64、126】、动态图神经网络攻击（HIA）【126】 |
| **科学机器学习 / 物理引导模型** | 10 | 土壤有机碳 UDE 预测【19】、PDE 动力学通用预测（iMOOE）【23】、混合物理‑数据学习（DRIFT‑Net、OAT‑FM）【76、83】、物理约束在气象/流体建模（Physics‑Pri, V‑JEPA）【40、44】 |
| **多模态生成 / 渲染** | 9 | 语义编辑（Coupled SDE）【11】、水印 Diffusion LLM【25】、多模态对齐（TRIANGLE、Joint‑Embedding）【61、131】、扩散‑流匹配改进（OAT‑FM、CCFM）【83、105】 |
| **数据/训练效率与可解释性** | 15 | 新型 Optimizer（Conda、AuON、Muon、OrthAlign）【10、21、28、50】、高效微调（Evolution Strategies, ES‑Fine‑Tuning）【26】、模型压缩/稀疏化（BALF、UniPruning、FlashOmni）【103、153、124】、正负样本采样与偏差控制（PU‑Benchmark、RSP）【13、5】 |
| **医学/健康 AI** | 9 | 重大抑郁障碍诊断（MDD‑Thinker）【9】、Freezing‑of‑Gait 可穿戴系统（FM‑FoG）【6】、EEG‑LLM 脑‑机接口（LEAF）【17】、脑血管手术辅助（World Model for MT）【139】 |
| **安全/对抗/去中心化学习** | 8 | 联邦学习鲁棒聚合（H+）【22】、分布式鲁棒学习（Outlier‑Resilient FL）【33】、别名模型检测（RSP）【5】、作弊模拟（ESP Cheater）【16】 |
| **新颖任务与基准** | 7 | 棋类推理基准（ChessArena）【14】、PUTNAM 竞赛基准分析【73】、时序推理基准（TSR‑Suite、TimeOmni‑1）【71】、大模型能耗‑碳排放评估（Physics‑Pri）【40】 |

> **总体趋势**：  
> - **基础模型（Foundation Models）** 从语言扩展到视觉、时序、图、声、EEG 等多模态，出现大量 **跨模态对齐、轻量化推理、可解释性/安全性（模型相似性检测、隐私、水印）** 的工作。  
> - **物理先验（Physics‑Guided）** 正在渗透机器学习主流，尤其在 **PDE、流体、土壤碳、能源系统** 中，用 **Universal Differential Equations、Flow Matching、OAT、UDE** 等框架提升样本效率与可解释性。  
> - **训练效率**（优化器、学习率/权重衰减规律、异步分布式）以及 **后训练微调**（ES、Evolutionary Experts、LoRA‑Bounded Unlearning）表现为显著热点。  
> - **安全/合规**（模型忘记、联邦学习鲁棒、隐私攻击检测）在工业化落地前得到更多关注。  

---

## 二、方向内详细归纳（按主题划分）

下面每个子章节先概述该方向的共性技术要点，再对每篇论文给出 **核心贡献、方法特点、实验对象/数据集、关键结果**。所有信息均摘自摘要。

### 1️⃣ 分类与信号分离新视角  
**共性**：将 **分类** 视为 **信号源分离**，使用 **局部化三角多项式核**（Localized Trigonometric Polynomial Kernels）实现最小标签查询数的完美分类。

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 数据集/实验 |
|------|----------|----------|----------|-------------|
| **[1]** | *A signal separation view of classification* | 提出 **MASC**（Multiscale Adaptive Signal‑separation Classification）算法，将各类别视为不同概率测度的支持集；层次化处理接触/重叠类别边界。 | 使用信号处理中的点源分离核，理论上可同时确定类别数并实现零误分类；局部核在层次结构中并行。 | 在 **Salinas、Indian Pines（高光谱）** 与文档数据集上验证，显示对高维、重叠类别的有效性。 |

> **科普解释**：传统分类把每个样本映射到标签；该工作把每个类别看成“声音”在空间中的分布，用专门的“耳朵”——局部核——去分辨这些声音，从而只用最少的标记就能把所有类别区分出来。

### 2️⃣ 气候／自然灾害预测（Cyclone、Wind‑Power、Dunkelflaute）  
| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 数据/结果 |
|------|----------|----------|----------|-----------|
| **[2]** | *Evaluation of Machine and Deep Learning Techniques for Cyclone Trajectory Regression and Status Classification* | 将 **回归 + 分类两阶段** 的机器学习管线用于热带气旋轨迹与强度预测。 | 使用 **Gradient‑Boosting 回归** + **随机森林（RF）** 分类；加入 **SMOTE** 处理类别不平衡；滑动窗口提供时序特征。 | 在美国国家飓风中心数据上，RF 分类 **93%** 准确率；回归 MAE 约 **2.2 mb**（气压）与 **2.4 kt**（风速）。 |
| **[40]** | *Physics Priors Offer Useful Accuracy‑Carbon Trade‑Offs in Spatio‑Temporal Forecasting* | 探索 **物理先验**（不同强度）在 **不可压缩剪切流（Navier‑Stokes）** 预测中的 **准确度‑能耗** 权衡。 | 对比 **强物理、弱物理、无物理** 三类模型；评估训练‑推理全生命周期碳排放。 | 在模拟剪切流任务上，强物理模型训练能耗显著降低；推理阶段需额外评估。 |
| **[67]** | *Assessing the risk of future Dunkelflaute events for Germany using generative deep learning* | 使用 **生成式深度学习** 为 **CMIP6** 气候模拟做 **下采样**，评估德国未来 **Dunkelflaute**（低风/低光）事件频率。 | 对比 **历史 ERA5** 与 **下采样 CMIP6**；两情景（SSP2‑4.5、SSP5‑8.5）下频率、时长变化不显著。 | 结论：在既定气候情景下，Dunkelflaute 风险在本世纪保持稳定。 |

> **科普**：气象预测常依赖数值模型，计算量大且误差大。这里展示了机器学习（回归/分类、生成式模型）在 **更快、更易集成** 的气象预警系统中的潜力。

### 3️⃣ 大模型安全与隐私：机器忘记、模型相似性、水印、模型演化  
| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|----------|-----------|
| **[3]** | *Stable Forgetting: Bounded Parameter‑Efficient Unlearning in Foundation Models* | 解析 **梯度上升 (GD+Sine)** 在 Transformer MLP 层导致的 **权重/梯度无界增长**；提出 **Bounded Parameter‑Efficient Unlearning**（基于 LoRA 的有界函数）实现 **稳定且高质量的忘记**。 | 对 **Vision Transformer** 类别删除 (CIFAR‑100) 与 **语言模型**（TOFU、TDEC、MUSE）进行实验；唯一在所有基准中兼顾 **忘记质量** 与 **保留效用**。 | 在 **ViT‑B/16、ViT‑L/14、DeiT‑S** 上删去特定类别；在 **22M‑8B 参数** 语言模型上也表现出更好忘记与实用性。 |
| **[5]** | *Model Correlation Detection via Random Selection Probing* | 提出 **Random Selection Probing (RSP)**，把模型关联检测框架化为 **统计假设检验** 并给出 **p‑值** 量化。 | 通过 **随机前缀任务** 在参考模型上训练，再迁移到目标模型评估；加入 **无关基线模型** 抑制假阳性。 | 在 **LLM、VLM**（不同访问权限）上验证，相关模型 p‑值低、无关模型 p‑值高。 |
| **[25]** | *Watermarking Diffusion Language Models* | 为 **Diffusion Language Models (DLM)** 设计首个 **水印**，克服 DLM 生成顺序不确定的难题。 | 在 **期望层面** 将水印作用于未生成的上下文；强化 **水印强度** 的 token 互相促进；检测模型不受质量影响。 | 实验显示 **99%** 真阳率，保持生成质量；对比传统 ARLM 水印方案更稳健。 |
| **[38]** | *LLM DNA: Tracing Model Evolution via Functional Representations* | 定义 **LLM DNA**（低维双射函数映射），证明其具备 **遗传继承** 与 **决定性** 属性；提供 **无监督、可扩展** 的提取流水线。 | 在 **305** 个 LLM 上验证；用 **系统发育算法** 构建进化树，捕捉 **Encoder‑Decoder → Decoder‑Only** 演化、不同家族的演化速率。 | 发现 DNA 与已有任务评估高度吻合，可用于模型管理与审计。 |
| **[50]** | *OrthAlign: Orthogonal Subspace Decomposition for Non‑Interfering Multi‑Objective Alignment* | 引入 **正交子空间分解**，在多目标（Helpfulness、Harmlessness、Truthfulness）对齐中避免梯度冲突。 | 通过 **正交投影 + 谱范数约束** 保证更新 **线性 Lipschitz**；提供理论收敛保证。 | 在 **LLM 对齐** 实验中单目标提升 **34‑51%**，总体奖励提升 **13.96%**。 |

> **科普**：  
> - **机器忘记**主要针对 GDPR “删除权”，保证模型在删除数据后不留下痕迹。  
> - **模型相似性检测**类似 DNA 检测，帮助判断模型是否为某模型的微调版。  
> - **水印**为生成式模型提供防伪标签，防止模型输出被盗用。  

### 4️⃣ 多尺度 / 几何保持的自编码器与表示学习  
| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验 |
|------|----------|----------|----------|------|
| **[4]** | *Multi‑Scale Geometric Autoencoder* | 设计 **MAE（Multi‑Scale Geometric Autoencoder）**，在 **编码器** 使用 **全局距离约束**，在 **解码器** 使用 **局部几何约束**，同步保持两种尺度的几何结构。 | 通过 **不对称网络结构** 与理论证明两段职责天然匹配；兼顾 **全局拓扑保真** 与 **局部细节**。 | 在 **合成流形** 与 **真实数据集**（未列明）上，MAE 在多项几何指标上均优于已有方法。 |
| **[30]** | *BiHDTrans: binary hyperdimensional transformer for efficient multivariate time series classification* | 把 **二进制超高维（Binary HD）** 表示与 **Transformer 自注意力** 融合，实现 **资源受限边缘** 上的高效时序分类。 | 采用 **稀疏分配** 与 **二进制 HD 运算**，在 FPGA 上实现 **39.4×** 延迟降低；保持 **14.47%** 多维度多样性提升。 | 在 **IoT 多变量时序** 上比最先进 HD 与二进制 Transformer 均显著领先。 |
| **[34]** | *Interpretable Kernel Representation Learning at Scale: A Unified Framework Utilizing Nyström Approximation* | 提出 **KREPES**，使用 **Nyström 近似** 对 **核方法** 进行大规模 **表征学习**，兼容多种自监督/无监督损失。 | 同时提供 **可解释性**（核权重可追溯）与 **
