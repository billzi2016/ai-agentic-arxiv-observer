# 2025-09-17 · cs.LG · Part 1/1

> 论文数：66 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑09‑17 cs.LG 研究动态报告  
**文献总数：66 篇**（第 1 / 1 部分）  

---

## 1. 当日热点方向概览  

| 热点方向 | 涉及论文数量 | 关键技术/关键词 | 研究重点 |
|----------|-------------|----------------|----------|
| **安全与对齐（Safety & Alignment）** | 2 | GPT‑4o mini、Multimodal hate‑speech detection、Safety filters | 探索大型多模态模型（LMM）安全过滤器对下游任务的“单模态瓶颈”。 |
| **隐私保护 & 联邦学习** | 9 | Differential Privacy、Zero‑Knowledge Proof、Mask‑OT、Parallel protection、Dynamic client selection | 从 DP‑FL、Zero‑Knowledge Federated Learning、OT‑based聚合、客户端选择等多维度提升隐私、安全及资源效率。 |
| **多模态与视觉‑语言生成** | 4 | LLM‑I、LLM‑Interleaved、LLM‑I、VLHSA、ST‑LINK、DSFT | 通过工具调用、图像‑文本交叉生成、空间‑时间注意力、Diffusion‑SFT 等突破单一模型的“工具瓶颈”。 |
| **图神经网络（GNN）与图学习** | 6 | DirEgo2Token、DirGraphSSM、FedIA、FedAVOT、State Space Models over Directed Graphs、Graph‑Regularized GMM | 处理有向图、跨域通道建模、联邦图学习、分布对齐等新颖图结构模型。 |
| **公平性与可解释性** | 3 | CPT、APFEx、Controllable Pareto Trade‑off、Fairness‑accuracy trade‑off | 多目标优化、交叉属性（intersectional）公平、梯度筛选实现可控的公平‑准确平衡。 |
| **生成模型、扩散与能量最小化** | 3 | Masked Diffusion as Energy Minimization、Defending Diffusion against Membership Inference、Diffusion‑SFT | 解释性理论框架、隐私防御、针对数学/逻辑的 Diffusion‑SFT。 |
| **物理‑驱动与科学机器学习** | 7 | PINNs+Conformal Prediction、Floating‑Body Hydrodynamic NN、General Physics Transformer、Physics‑guided PDE solvers、Residual‑based adaptivity、Neural ODE‑style hydrodynamics、Hybrid Quantum‑Classical NN | 将物理先验嵌入神经网络、统一物理基础模型、量化不确定性、量子‑经典混合。 |
| **优化理论与训练技巧** | 6 | Banach‑Bregman、Variational residual adaptivity、Tensor‑rank LSCM、Low‑rank Tensor Angular Modeling、Q‑ROPE‑ROAR、LLM‑parameter pruning (NIRVANA) | 非欧几里得几何、张量低秩、稀疏化、长上下文量化、结构化剪枝的理论与实证。 |
| **时序建模与预测** | 4 | ST‑LINK、TimeAlign、TFMAdapter、MobiGPT | 融合空间‑时间注意力、对齐历史‑未来表示、Covariate‑adapted适配器、统一移动网络基础模型。 |
| **异常检测与监测系统** | 4 | ALS EPICS logs、Solar H‑Alpha Anomalyzer、JaGuard (GNSS jamming)、H‑Alpha Anomalyzer | 通过语言模型嵌入、图时序网络、轻量化决策树实现高可靠异常检测。 |
| **推荐/交互系统** | 2 | GenPAS (data augmentation for generative recommendation)、Ensemble of pre‑trained models for long‑tailed trajectory prediction | 数据增广的概率抽样框架、模型集成提升长尾轨迹预测。 |
| **其他创新** | 6 | Token‑level routing (PiERN)、Hybrid UAV‑FL (Digital‑Twin+ZKPs)、Adaptive client selection (Whittle Index), … | 计算即教师、低资源持续学习、数字孪生、量子‑经典混合等多元创新。 |

> **总体判断**：  
> - **安全与隐私**仍是 LLM/LMM 研发的主要瓶颈，学界同步在 **对齐策略** 与 **联邦学习防护** 上展开系统化探讨。  
> - **多模态生成** 正在从“单一模型”向 **工具库调度**（LLM‑I）以及 **空间‑时间感知**（ST‑LINK）转型。  
> - **图神经网络** 的研究焦点从 **无向图** 扩展到 **有向图**、**跨域通道建模** 以及 **联邦图学习**，体现了对 **因果结构** 与 **分布差异** 的深度关注。  
> - **公平性** 与 **可解释性** 进入 **多目标、多属性** 优化的细粒度阶段，出现 **可控 Pareto** 与 **交叉属性公平** 的新方法。  
> - **物理基础模型**（Physics Foundation Model）与 **科学机器学习** 正在尝试 **一次训练、全领域推理** 的范式，标志着 “Foundation Model” 思路向严肃科学领域的迁移。  

---

## 2. 代表性工作细分  

### 2.1 安全与对齐：从过滤器到多模态推理  
| 编号 | 核心贡献 | 方法特点 | 数据集 / 实验 | 亮点 |
|------|----------|----------|----------------|------|
| **[1]** | 首次系统性分析 **GPT‑4o mini** 在 **多模态仇恨言论检测**（Hateful Memes Challenge）上的失效模式。 | 通过 500 条样本的多阶段实验，定位 **“单模态瓶颈”**：安全过滤器在视觉/文本输入上分别以 50 % 的比例触发，导致高误报率。 | Hateful Memes Challenge 500 样本、144 次内容政策拒绝统计。 | 揭示高级多模态推理被**上下文盲安全过滤**提前终止的根本张力，为后续 **上下文感知对齐** 提出方向。 |

### 2.2 隐私保护与联邦学习（Privacy‑Preserving & FL）  
| 编号 | 核心贡献 | 方法亮点 | 场景/数据 |
|------|----------|----------|----------|
| **[3]** | **DP‑in‑context‑learning** 框架，实现 **差分隐私** 级别的 **LLM 推理**，无需微调，支持 per‑token 分布聚合并在私有/公共推理之间进行 ** blending**。 | 通过 DP‑noise 在 **每个 token** 上实现理论上最坏情况泄露上界，兼顾长文本连贯性。 | 在多个 ICL 基准上超越 SOTA。 |
| **[5]** | **Secure UAV‑assisted FL**：数字孪生 (Digital Twin) + **Zero‑Knowledge Proof (zkFed)**，实现 **能效‑安全‑可扩展** 的 UAV‑FL。 | 动态 UAV 路径、功率、处理率分配 + **block coordinate descent** 优化，能耗降低 29.6 %。 | 仿真对比传统 FL。 |
| **[14]** | **ParaAegis**：将 **DP** 与 **HE** 通过 **模型分区** 并行保护，实现 **隐私‑效用‑效率三者可调**。 | 轻量 DP 作用于低范数子网，HE 保护高范数子网，配合 **分布式投票** 选取分区。 | 实验证明可在同一隐私预算下提升准确率或加速训练。 |
| **[15]** | **ST‑LINK**：为 LLM 加入 **空间增强注意力 (SE‑Attention)** 与 **记忆检索前馈 (MRFFN)**，解决 LLM 对时空依赖的不足。 | 将 **旋转位置嵌入** 扩展为空间变换，并通过 **历史模式检索** 提升长时预测稳定性。 | 在交通预测基准上超过传统深度模型与 LLM 基线。 |
| **[23]** | **FedSSG**：引入 **历史漂移记忆** 与 **参与率门控**，在非 IID 环境下对 **客户端漂移** 进行自适应校正。 | 记忆 O(d) 大小、门控基于**期望参与率**，可在 4.5× 收敛加速。 | CIFAR‑10/100 大规模联邦实验。 |
| **[27]** | **WILF‑Q**：将 **Whittle Index** 与 **Q‑learning** 结合，用于 **无线 FL** 中的客户端选择。 | 无需显式状态转移模型，在线学习近似指数指数指数指数 (restless bandit) 指数。 | 在多种网络配置下显著提升学习效率。 |
| **[30]** | **DP‑FL for infectious‑disease control**：在德国县级 COVID‑19 预测任务上，使用 **客户端‑级 DP** 进行滑动窗口 MLP 训练。 | 在 **ε‑DP** 约束下实现 R²≈0.94、MAPE≈26 %（2020‑11），展示 **隐私预算随流行期变化** 的实用性。 | 实证基于真实公共卫生数据。 |
| **[53]** | **FedAVOT**：基于 **Masked Optimal Transport** 对 **可用性分布 q 与目标分布 p** 对齐，克服 FedAvg 在低可用性下的偏差。 | Sinkhorn 迭代求解 transport 权重，收敛率 O(1/√T) 与参与数无关。 | 强化异构、低参与率联邦场景。 |

### 2.3 多模态与视觉‑语言生成  
| 编号 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **[7]** | **LLM‑I**：把 **交错图像‑文本生成** 视作 **工具使用**（tool‑use）问题，LLM 动态调度 **图像检索、Diffusion、代码执行、图像编辑** 四类工具。 | RL‑训练、混合奖励（规则 + LLM/MMLM 评估），四种骨干模型均实现 **跨四大基准的显著超越**。 | 代码开源（ByteDance‑BandAI）。 |
| **[64]** | **VLHSA**：为 **拼图** 任务引入 **Vision‑Language Hierarchical Semantic Alignment**，通过多层语义匹配从局部 token 到全局上下文提升拼图拼接。 | 双视觉编码器 + 语言特征 → 跨模态推理；在多数据集上 **片段准确率提升 14.2%**。 |
| **[58]** | **DSFT**： 为 **Diffusion 大语言模型** 设计 **掩码‑SFT** 策略，专注于 **数学与逻辑模式** 学习。 | 调整 mask 策略 + 损失，引导模型捕捉数值/逻辑结构；在 LLaDA、Dream 系列上 **数学任务提升 5‑10%**。 |
| **[71]** (未列出) – 仅作示例，实际文献中未包含。 |

> **比较**：  
> - **LLM‑I** 侧重 **工具库调度** 解决“一工具”瓶颈，强调 **强化学习** 与 **混合奖励**；  
> - **VLHSA** 关注 **跨模态语义对齐**，在 **视觉细粒度拼图** 场景验证；  
> - **DSFT** 则在 **生成式 Diffusion LLM** 侧重 **数学/逻辑模式的显式学习**，提供了 **训练策略层面的改进**。  

### 2.4 有向图与跨域图学习  
| 编号 | 关键创新 | 方法细节 | 实验结果 |
|------|----------|----------|----------|
| **[13]** | **DirEgo2Token**：将有向图序列化为 **k‑hop ego 图**，首次系统化**有向图状态空间模型**。 | 在此基础上构建 **DirGraphSSM**（Message‑Passing SSM），实现 **1.5‑2×** 训练加速，三大有向图任务上 **SOTA**。 |
| **[10]** | **RF‑LSCM**：将 **Neural Radiance Fields (NeRF)** 融入 **Localized Statistical Channel Modeling**，实现 **多频率、多小区** 的无线信道预测。 | 引入 **Frequency‑Dependent Attenuation Model** 与 **Hierarchical Tensor Angular Modeling**，MAE 覆盖率提高 30 %，多频率融合提升 22 %。 |
| **[21]** | **Graph‑Regularized GMM**：在 **分布式** 环境中利用 **相似性图** 引导 **Gaussian Mixture Model** 参数共享，提升异构、少样本场景下的聚类精度。 |
| **[61]** | **FedIA**：针对 **Federated Graph Learning** 中出现的 **Structural Orthogonality**（不同域梯度近乎正交）提出 **Global Importance Masking** 与 **Confidence‑Aware Momentum** 双阶段聚合。 | 在跨域图数据集上显著缓解 **Consensus Collapse**，保持全局模型性能。 |
| **[53]** | **FedAVOT**（已列于隐私章节）亦涉及 **分布对齐**，但其 **Masked Optimal Transport** 可视作 **图结构上权重对齐** 的通用工具。 |
| **[55]** | **Decentralized Optimization with Topology‑Independent Communication**：利用 **partial separability** 只通信单个正则化子项，实现 **预期 2 条消息/迭代**，在大规模图优化场景下显著降低通信负担。 |

> **共性**：所有工作都围绕 **“跨域/跨结构对齐”**（跨频、跨时间、跨节点）展开，使用 **图/张量结构** 或 **OT** 来实现 **信息共享** 而不牺牲 **局部特征**。

### 2.5 公平性、可解释性与多目标优化  
| 编号 | 贡献概述 | 方法要点 | 评估任务 |
|------|----------|----------|----------|
| **[9]** | **CPT**（Controllable Pareto Trade‑off）：在 NLP 中基于 **多目标优化 (MOO)** 实现 **用户可指定的公平‑准确权衡向量**。 | 采用 **梯度移动平均** 稳定公平更新、**梯度剪枝** 只保留关键参数梯度。 | Hate‑speech detection、Occupation classification。 |
| **[25]** | **APFEx**：首次把 **交叉属性公平（Intersectional Fairness）** 建模为 **Cartesian product** 的 **Pareto 组合优化**。 | 动态切换 **Pareto cone projection / gradient weighting / exploration**，并提供 **可微分公平指标** 以实现梯度优化。 | 四个真实世界数据集，显著降低子群不公平度。 |
| **[36]** | **公共政策‑机器学习案例**：利用机器学习预测 **再入狱风险**，并在真实监狱系统中进行 **目标试验**，验证模型在 **高风险人群** 的干预效果。 | 结合 **特征工程**、**随机森林/梯度提升** 与 **因果推断**（潜在结果框架）。 | 最高风险组 50%+ 再入狱率，干预后显著下降。 |

> **差异**：  
> - **CPT** 着重 **可控的单目标向量**（用户明确指定的公平‑准确比重），实现 **梯度层面的精细控制**；  
> - **APFEx** 则从 **交叉子群** 的 **整体Pareto前沿** 出发，提供 **自适应多目标搜索
