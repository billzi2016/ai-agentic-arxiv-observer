# 2025-08-26 · cs.LG · Part 1/1

> 论文数：82 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑08‑26 cs.LG 每日研究动态报告  

**数据规模**：本日共收录 **82 篇** 预印本（cs.LG），涵盖 **药物研发、语言模型强化学习、时间序列预测、联邦学习、隐私/可解释性、图神经网络、物理驱动建模、生成模型、量子机器学习、强化学习安全等** 十余个热点方向。  

> 为保证信息完整性，以下每篇论文均依据摘要原文整理，未对内容进行任何推断或增补。专有名词、模型/数据集名称、算法名称均保留原英文。

---

## 一、热点方向概览  

| 方向 | 涉及篇数 | 关键技术词 | 典型任务/应用 |
|------|----------|------------|----------------|
| **药物/生物医药预测** | 3 | LLM‑reasoning、变分自编码器、异构图神经网络 | 小分子批准预测、ICIs 免疫疗法耐药预测、药物‑药物相互作用（DDI） |
| **LLM 推理与强化学习** | 7 | GRPO、RhymeRL、History‑Augmented RL、Token‑Order Prediction、Tool‑Integrated Reasoning、HAEPO、ASPO | 提升 LLM 推理解释性、加速 RL 训练、改进语言建模、工具辅助推理 |
| **时间序列建模与预测** | 9 | 多尺度特征、未监督域适应、检索‑Guided 推理、混合输入、因果发现、缺失填补、解释框架、稀疏谱交易 | 城市交通、工业传感、金融波动、医疗预警、能源消耗 |
| **联邦学习 & 隐私** | 8 | FFT‑MoE、随机遮罩+量化、差分隐私 & 近似机器消除、Heterogeneous label sets、FedProtoKD、FL‑Unlearning、FFT‑MoE、FedQSN | 大模型微调、模型去隐私泄露、跨客户端标签不均衡、原型蒸馏 |
| **图神经网络（GNN）** | 8 | 约束‑式模型、三阶图、重写‑Triangulation、自动发现数值方案、记忆‑分析、稀疏 MoE、TRIGON、记忆‑分析 | 物理方程、分子/化学建模、图结构改造、隐私风险 |
| **物理信息 & 多模态** | 7 | Physics‑Informed Acoustic Model、Koopman、Hamiltonian NN、Energy‑Based Flow Matching、随机流、混合声学、对抗鲁棒 | 金融波动、混沌系统控制、分子结构生成、声学情感解码 |
| **可解释/可解释性增强** | 6 | 结构化图学习、RTL 质量估计、PIAM、ASL三维情感空间、PAX‑TS 解释、SWiFT 防毒 | 集成电路、金融风险、时间序列解释 |
| **生成模型 & 大模型压缩** | 7 | UltraMemV2、Mixture‑of‑Experts 稀疏度、Diffusion‑Constrained 对齐、Tensor‑Core‑Accelerated LLM、MoE‑Sparsity Scaling、FFT‑MoE、Distributed 带宽 | 长上下文学习、可控采样、硬件加速 |
| **强化学习安全/适应** | 5 | 概念漂移、奖励‑驱动主动学习、状态转移扩散、激励‑带约束 Bandit、MARL‑EM | 恶意软件、概念漂移、无人机巡检 |
| **量子机器学习** | 2 | QMLP、QCNN、Hybrid Quantum‑Classical Autoencoder | 恶意代码检测、SMILES 重建 |
| **理论分析** | 5 | 神经 ODE 泛化界、Bellman Residual 稳定性、Perturbation Robustness、Surjectivity、Mixture‑of‑Experts 计算尺度 | 训练收敛、鲁棒性度量、可解释性理论 |
| **其他** | 13 | 多模态声学、监控系统、元学习、模型记忆、自动机、光学流、极限学习 | 资源调度、过程合成、跨模态生成、科学计算 |

> **整体趋势**：  
> 1. **“解释+推理”** 逐渐成为 LLM 与药物/金融领域的核心需求（DrugReasoner、PIAM、Tool‑Integrated Reasoning）。  
> 2. **联邦学习** 正从 **参数共享** 向 **稀疏专家/原型蒸馏** 迁移，同时加入 **隐私审计**（Auditing Approximate Machine Unlearning）。  
> 3. **稀疏 MoE 与 Memory‑Layer** 的竞争日趋激烈，UltraMemV2 与 Optimal‑Sparsity 论文提供了激活 FLOPs 与数据‑Token‑Per‑Param (TPP) 的新视角。  
> 4. **多模态+物理信息**（如 PIAM、Energy‑Based Flow Matching）正被系统化用于金融、化学、医学等高风险领域。  
> 5. **时间序列** 从 **单模型** 向 **检索‑Guided、跨域不确定性估计、解释框架** 方向深化（STRATA‑TS、Uncertainty‑aware UDA、PAX‑TS）。  
> 6. **可解释性** 与 **安全性**（如 Surjectivity、Robustness、Memorization）被放在模型部署前置审计的关键位置。

---

## 二、代表性工作细分与重点亮点  

### 1. 药物研发与生物医学  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|----------|-----------|
| **[1]** | **DrugReasoner: Interpretable Drug Approval Prediction with a Reasoning‑augmented Language Model** | 首个融合 **结构相似推理** 的 LLM 用于小分子批准概率预测，输出 **步骤化推理文本** 与置信度。 | 基于 **LLaMA**，使用 **Group Relative Policy Optimization (GRPO)** 微调；在 **分子描述子 + 相似分子对比推理** 上进行训练。 | 验证集 AUC 0.732 / F1 0.729；测试集 AUC 0.725 / F1 0.718；外部数据集上超越 **ChemAP**（AUC 0.728 / F1 0.774）。 |
| **[6]** | **Biologically Disentangled Multi‑Omic Modeling Reveals Mechanistic Insights into Pan‑Cancer Immunotherapy Resistance** | 提出 **BDVAE**（Biologically Disentangled Variational Autoencoder），在 **转录组+基因组** 两模态上学习 **路径／模态专属编码器**，实现 **连续的耐药光谱** 解释。 | **模块化变分推断 + 生物通路约束**；可解释潜在特征关联免疫、代谢、神经信号。 | 在 366 例 ICI 病人上 AUC‑ROC 0.94，发现多种耐药机制，潜在特征与生存、临床分型高度相关。 |
| **[20]** | **Predicting Drug‑Drug Interactions Using Heterogeneous Graph Neural Networks: HGNN‑DDI** | 构建 **异构图神经网络** 融合 **药物‑靶标‑生物实体** 多源信息，实现 DDI 预测。 | **HGNN‑DDI** 通过跨类型边传播，捕获复杂药物关联。 | 在公开 DDI 基准上 **显著超越** 现有最先进模型（精度/召回均提升）。 |

> **共性**：都强调 **多模态/图结构** 与 **可解释性**（推理步骤、路径分解），并在真实药物/临床数据上实现 **超越传统 ML** 的精度。

### 2. 大语言模型（LLM）推理、强化学习与训练加速  

| 编号 | 论文标题 | 关键创新 | 任务/场景 | 实验/效果 |
|------|----------|----------|-----------|-----------|
| **[2]** | **History Rhymes: Accelerating LLM Reinforcement Learning with RhymeRL** | 通过 **HistoSpec**（历史卷积式推测解码）和 **HistoPipe**（双层调度）利用相邻 epoch 的 rollout 相似性，加速 RL。 | LLM‑RL（如 PPO/GRPO）训练阶段的 **rollout 生成** 与 **GPU 资源利用**。 | 在真实生产环境实现 **2.6×** 加速，GPU 利用率提升，精度不受影响。 |
| **[27]** | **HAEPO: History‑Aggregated Exploratory Policy Optimization** | **全轨迹累计对数似然** + **Plackett‑Luce 软最大** 进行探索权重分配；加入 **entropy 正则** 与 **软 KL** 稳定学习。 | 对比 **PPO、GRPO、DPO** 在长时序决策任务中的探索效率。 | 收敛更快、探索更广，整体性能 **≥ PPO**，在多任务基准中保持或超越。 |
| **[54]** | **Understanding Tool‑Integrated Reasoning** | 给出 **工具集成推理（TIR）** 的 **形式化证明**，并提出 **Advantage Shaping Policy Optimization (ASPO)** 调整 advantage 以引导工具使用。 | 在 **数学/代码基准**（Python 解释器）上测试 LLM + 工具的协同。 | **显著提升** `pass@k`，尤其在需要抽象洞见的任务中表现出 **跨域推理** 能力。 |
| **[55]** | **Predicting the Order of Upcoming Tokens Improves Language Modeling** | 将 **Token Order Prediction (TOP)** 作为辅助目标（学习对未来 token 的相对顺序），仅需额外 **unembedding 层**。 | 与 **MTP、DS‑MTP** 对比的 **语言模型预训练**（340 M‑7 B 参数） | 在 9 大 NLP 基准上 **整体优于** NTP、MTP；在图搜索任务上实现 **路径寻找** 成功，显示更强的结构推理。 |
| **[41]** | **Metric Matters: A Formal Evaluation of Similarity Measures in Active Learning for Cyber Threat Intelligence** | 对 **相似度度量** 在 **主动学习+异常检测** 中的影响进行系统评估，基于 **Attention‑Based Autoencoder**。 | 网络安全 APT 追踪中的 **少量标记** 样本选择。 | 证明 **距离度量选择** 决定收敛速度与检测精度，为安全领域主动学习提供指南。 |
| **[57]** | **Re:Frame – Retrieving Experience From Associative Memory** | 将 **外部专家经验库** 作为 **Associative Memory Buffer (AMB)**，在 **离线 RL** 中检索并融合稀疏专家轨迹。 | D4RL MuJoCo 环境，低质量数据 + 极少量专家轨迹（0.1%） | 在 3/4 环境下 **提升 5‑10.7** 正规化分数，展示 **专家经验的高效注入**。 |
| **[68]** | **Even Heads Fix Odd Errors: Mechanistic Discovery and Surgical Repair in Transformer Attention** | 通过 **注意力头功能映射** 发现 **偶数头负责数值比较**，并通过 **头部剪枝/替换** 完全修复 Llama‑3.1‑8B 在特定格式下的错误。 | 细粒度模型解释与 **可手术编辑**。 | 只需 25% 头部即可恢复完整功能，提供 **模型调试** 新范式。 |

> **趋势**：  
> - **历史/相似性复用**（RhymeRL、HistoSpec） 与 **全轨迹聚合**（HAEPO）成为提升 LLM‑RL 训练效率的主流思路。  
> - **工具/外部推理**（TIR、ASPO）通过形式化证明和新型奖励 shaping，显著突破纯文本模型的能力上限。  
> - **序列顺序预测**（TOP）在不增加大量参数的前提下改善语言模型的结构化推理能力。  

### 3. 时间序列预测、缺失填补与解释  

| 编号 | 论文标题 | 方法要点 | 场景/数据 | 关键实验 |
|------|----------|-----------|-----------|----------|
| **[4]** | **Uncertainty Awareness on Unsupervised Domain Adaptation for Time Series Data** | 多尺度混合输入 + **Dirichlet 先验** 进行 **不确定性感知** 域适应 | 时间序列跨域（如传感器 drift） | 在多套基准上 **SOTA**；ECE 大幅降低。 |
| **[5]** | **STRATA‑TS: Selective Knowledge Transfer for Urban Time Series Forecasting with Retrieval‑Guided Reasoning** | **Patch‑based temporal encoder** 检索目标‑相关源子序列；随后 LLM **结构化推理**，并 **蒸馏** 为紧凑模型。 | 城市停车位预测（新加坡、Nottingham、Glasgow） | 超越所有强基线，且提供 **可解释的知识转移路径**。 |
| **[38]** | **STDiff: A State Transition Diffusion Framework for Time Series Imputation in Industrial Systems** | **Diffusion** 的 **状态转移模型** + **上下文编码** 处理不规则缺口；强调 **外部控制/外生信号** 依赖。 | 污水处理站传感器（NH₄、PO₄） | 在真实/合成缺口上 **领先 SAITS、BRITS、CSDI**；也提升 downstream 预测。 |
| **[36]** | **PAX‑TS: Model‑agnostic multi‑granular explanations for time series forecasting via localized perturbations** | 基于 **局部输入扰动** 的 **多粒度解释**（时间步、特征跨通道） | 7 预测模型 × 10 多元时间序列数据集 | 解释区分 **高低表现模型**，并归纳 **6 类跨通道模式** 为性能指示符。 |
| **[32]** | **HierCVAE: Hierarchical Attention‑Driven Conditional Variational Autoencoders for Multi‑Scale Temporal Modeling** | **层次注意（局部‑全局‑跨时）** + **条件 VAE**，提供 **显式不确定性**。 | 能耗预测 | 预测误差 **提升 15‑40%**，不确定性校准优于 SOTA。 |
| **[28]** | **pyFAST: A Modular PyTorch Framework for Time Series Modeling with Multi‑source and Sparse Data** | **解耦数据引擎**（多源加载、稀疏掩码、动‑归一化）+ **LLM‑style 融合** | 统一基准库，支持 **imputation、forecasting** | 开源 MIT，提供 **完整模型集合**，促进快速实验。 |
| **[29]** | **Distance‑informed Neural Processes** | 引入 **全局+局部潜在变量** + **双 Lipschitz 正则**，改进 **不确定性校准** 与 **OOD 识别**。 | 回归/分类任务 | 在多数据集上 **不确定度更可靠**，兼顾预测性能。 |
| **[30]** | **Enhancing Model Privacy in Federated Learning with Random Masking and Quantization** | **随机遮罩 + 量化**，服务器仅下发 **masked proxy**；保护模型 Intellectual Property（IP）。 | 各类 FL 场景 | 在多模型/任务上保持 **性能**，且 **参数泄漏** 更低。 |
| **[65]** | **DETNO: A Diffusion‑Enhanced Transformer Neural Operator for Long‑Term Traffic Forecasting** | **Transformer‑NN‑Operator** + **Diffusion‑based 高频细节恢复**，解决传统神经算子平滑化问题。 | 高频交通流（冲击波、拥堵边界） | 在 **长滚动** 预测中保持高频特征，显著优于普通神经算子。 |

> **共性**：  
> - **检索‑Guided
