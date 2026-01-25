# 2026-01-21 · cs.LG · Part 1/1

> 论文数：70 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑01‑21  cs.LG 论文动态报告**  
（共 70 篇，全文严格依据摘要，未自行添加信息。所有模型、数据集、方法名称均保留原英文，未翻译。）

---

## 1. 本日热点方向概览

| 方向 | 涉及篇数 | 代表性工作 | 关键技术/创新点 |
|------|----------|------------|----------------|
| **小模型/边缘推理的量化与存储协同** | 3 | QMC（论文 [1]） | Outlier‑aware 量化 + 异构 ReRAM/MRAM 记忆体协同 |
| **LLM 低位量化、量化感知训练 (QAT) 与推理加速** | 4 | QMC [1]、What Makes Low‑Bit QAT Work [25]、Vari‑Adaptive Muon [6]、Robustness of MoE [19] | 低位 QAT 工作流、噪声适应动量、专家路由噪声过滤 |
| **LLM 强化学习微调、RL‑驱动的推理提升** | 6 | Rethinking RL‑fine‑tuning [5]、CoScale‑RL [12]、PCL‑Reasoner‑V1.5 [14]、CLEANER [45]、Outcome‑Based RL [46]、MARS [62] | 多臂赌博视角、后训练 Scaling、离线 RL、轨迹净化、马尔可夫/马氏停机理论 |
| **LLM 解释性/反学习（Unlearning）** | 4 | Auditing LLM Unlearning [42]、QUAIL [66]、Mechanism Shift [17]、PRISM [67] | 信息分解审计、量化感知反学习、记忆机制转移、信号‑噪声解耦 |
| **图神经网络（GNN）与图学习** | 7 | Relational Graph Modeling [7]、FSX [15]、MGU [11]、BadImplant [59]、RAG‑GFM [43]、LoRAP [39]、FG‑Trac [31] | 异构图建模、消息流敏感解释、记忆驱动去学习、后门攻击、检索增强图模型、低秩提示、细粒度可追溯 |
| **多模态学习与跨模态推理** | 4 | Communication‑Efficient MMEI [27]、Multimodal Rumor Detection [28]、FedUMM [52]、RAG‑GFM [43] | 不确定感知的分布式学习、外部证据+伪造特征、联邦统一多模态、检索增强图基模型 |
| **安全与对抗** | 3 | Edge Control Attack [9]、BadImplant [59]、Puppeteer Attack [9] | 细粒度排名攻击、注入式多目标后门、攻击评估 |
| **极化/优化算法创新** | 5 | Adaptive Exponential Integration [23]、Dimensional Peeking [68]、PANther [58]、ZENITH [47], Variance‑Adaptive Muon [6] | 稳定 BBVI、低方差离散优化、RandNLA 库、梯度范数自适应学习率 |
| **大模型结构改进 / 新型注意力** | 3 | GOAT [51]、PRISM [67]、You Need Better Attention Priors [51] | 可学习先验的 OT‑Attention、信号‑噪声分离、频率约束 |
| **科学机器学习与大模型在专业领域的落地** | 7 | Counterfactual Modeling [4]、Strategic Doctrine LM [24], SAGE‑FM [64], MolecularIQ [49], AL‑type 医疗预测 [4]、Type‑1 Diabetes预测 [26], Field‑Space Autoencoder [41] | LLM 生成干预、跨文档策略、空间转录组、化学符号验证、个性化糖尿病预测、气候模型压缩 |
| **强化学习在优化/调度** | 4 | EV Routing [37]、Dynamic Environment Generation [29]、FluidGym [34]、MARS [62] | 课程学习、 regret‑approximation、全微分 CFD 仿真、margin‑aware 验证 |
| **可解释/解释性方法** | 5 | FSX [15]、CASL [56]、PRISM [67]、RAG‑GFM [43]、Auditing Unlearning [42] | 流敏感结构解释、概念对齐稀疏潜在、注意力的 OT 表征、检索增强解释 |
| **数据/任务新建** | 3 | MITRE ATT&CK 多标签层级分类 [2]、Place with Intention [3]、Automated Univariate Forecasting [69] | 传统机器学习层级标签、基于预约意向的 Transformer 预测、回归树自动时间序列 |
| **其他新颖理论/方法** | 7 | Statistical Learning Theory for Distributional Classification [21]、Factorizable Joint Shift [36]、Anytime Optimal Decision Tree [18]、EGRL‑SR [10]、Goal‑conditioned Symbolic Regression [10]、Martingale Foresight Sampling [61]、Dimensional Peeking [68] | 分布式数据的统计学习、联合偏移分解、随时可停的树学习、经验驱动符号回归、马氏过程解码、低方差采样 |

> **总体趋势**  
> 1. **边缘 AI 与异构存储**：从 QMC 开始，出现了针对 SLM 的硬件‑算法协同设计，凸显了在资源受限的终端上部署生成式 AI 的迫切需求。  
> 2. **低比特量化成为主流**：多篇工作系统性分析 low‑bit QAT 对推理 LLM（尤其是 reasoning LLM）的影响，提出了从 PTQ 初始化到知识蒸馏的完整工作流（[25]），并在 optimizer 层面加入方差自适应动量（[6]），显示出量化已进入成熟的工程化阶段。  
> 3. **RL‑驱动的模型微调不断深化**：从传统的 PPO/HRL 迁移到多臂赌博视角（[5]），再到离线 RL（[14]）和马尔可夫停机理论（[46]），方法论日趋理论化、系统化。  
> 4. **可解释性与安全防御同步升级**：图学习解释（FSX、MGU）与 LLM 反学习审计（[42]）并行发展，且出现了针对量化后的反学习失效的 QUAIL（[66]），表明安全、隐私与可解释之间的相互影响正被深度挖掘。  
> 5. **多模态+检索、联邦学习与通信效率**：从 MMEI（[27]）到 FedUMM（[52]），从 RAG‑GFM（[43]）到 RefProtoFL（[16]），在“多模态+高效通信”这一组合需求上形成了多个技术路线。  
> 6. **新型优化工具链**：Panther（RandNLA库）与 ZENITH（梯度范数自适应）提供了更轻量化、自动化的训练/推理加速手段，预示着底层数值框架将在未来的模型研发中扮演更重要的角色。

---

## 2. 关键方向详解与代表性工作

### 2.1 小模型（SLM）边缘推理 & 记忆协同设计
| 论文 | 贡献 | 方法细节 | 实验/成果 |
|------|------|----------|------------|
| **QMC: Efficient SLM Edge Inference via Outlier‑Aware Quantization and Emergent Memories Co‑Design** [1] | 首次提出在 **Outlier‑aware 量化 + 异构记忆体** 联合的无重训量化方案。 | - 将权重分为 **inlier**（存入多层级 ReRAM）与 **outlier**（存入高精度 MRAM）<br>- 通过记忆体噪声建模降低量化误差 | 在最新边缘 AI 平台上实现 **6.3‑7.3×** 内存压缩，**7.6×** 数据传输减少，**11.7×** 能耗下降，**12.5×** 延迟缩短（相对 FP16） |

### 2.2 LLM 低位量化与 QAT 工作流
| 论文 | 贡献 | 方法细节 | 实验/成果 |
|------|------|----------|------------|
| **What Makes Low‑Bit Quantization‑Aware Training Work for Reasoning LLMs?** [25] | 系统化揭示 **KN**, **PTQ 初始化**, **RL 训练** 在 2‑bit 量化中的相互作用。 | - 先做 **PTQ** 作为 QAT 初始化<br>- 采用 **knowledge distillation** 作为鲁棒目标<br>- 对 **校准域** 与 **QAT 训练域** 对齐 | 在 **Qwen3‑0.6B** 上 MATH‑500 提升 **44.53%**，2‑bit 场景显著恢复性能 |
| **Variance‑Adaptive Muon** [6] | 将 **Adam** 视作方差适应 sign‑update，提出 **Muon‑NSR** 与 **Muon‑VS** 两种方差正则化动量。 | - 依据 **NSR**（噪声‑信号比）对动量做归一化<br>- **VS** 直接方差尺度化，无额外超参 | 在 **LLaMA‑1.2B** 预训练上迭代次数 **1.36×** 缩短，验证损失更低 |
| **Robustness of Mixtures of Experts to Feature Noise** [19] | 理论‑实验结合说明 **MoE 稀疏激活** 对特征噪声的过滤效应。 | - 在等参数下构造 **噪声特征** 环境<br>- 对比 **稠密网络** 与 **MoE** | MoE 在 **泛化误差、鲁棒性、收敛速度** 均优于稠密网络 |
| **QMC** [1]（同上）| 同时兼顾 **量化压缩** 与 **异构记忆**，实现多维度提升。|

### 2.3 强化学习驱动的 LLM 微调 & 推理加速
| 论文 | 贡献 | 方法细节 | 实验/成果 |
|------|------|----------|------------|
| **Rethinking Reinforcement fine‑tuning of LLMs: A Multi‑armed Bandit Learning Perspective** [5] | 用 **多臂老虎机** 框架解释 RL‑FT 中的各项设计（奖励、优势函数等），提供自底向上的实验管线。 | - 极简配置：单条训练数据 + 单次 rollout + 直接使用 reward<br>- 逐层扩展验证每个设计的影响 | 在 3 种 LLM 与 2 个推理任务上发现若干**瓶颈设计**（如 advantage function 价值有限） |
| **CoScale‑RL: Efficient Post‑Training by Co‑Scaling Data and Computation** [12] | 通过 **多解集合** (collecting multiple solutions per problem) 与 **rollout 扩容**，提升 LRM 推理边界。 | - 数据层面 **收集多解** 而非扩大数据集<br>- 计算层面 **扩容 rollout** + **Re‑distillation** 复用模型 | 在 4 大基准上 **3.76×** 准确率提升，且无需大规模 SFT 数据 |
| **PCL‑Reasoner‑V1.5** [14] | 首次在 **离线 RL** 框架下针对数学推理进行 **Qwen2.5‑32B** 的大规模微调。 | - **Offline RL** (基于离线数据的 policy gradient) 替代标准 **online GRPO**<br>- 在华为 Ascend 910C NPU 上训练 | 在 AIME 2024/2025 中分别达到 **90.9%**, **85.6%**，成为同平台 SOTA |
| **CLEANER** [45] | 引入 **Similarity‑Aware Adaptive Rollback (SAAR)**，在自修正轨迹上进行 **错误回滚和清洗**，显著降低噪声轨迹对 policy 的负面影响。 | - 基于 **语义相似度** 动态决定回滚粒度（从浅层修复到深层推理替换）<br>- 仅利用 **模型自我纠错** 无外部过滤 | 在 AIME24/25、GPQA、LiveCodeBench 上分别提升 **6%/3%/5%**，且训练步数仅为基线的 **1/3** |
| **Outcome‑Based RL Provably Leads Transformers to Reason…** [46] | 通过 **policy gradient** 在合成图遍历任务上证明 **最终奖励** 能诱导模型学习 **Chain‑of‑Thought** 算法，且 **简单样本比例** 决定学习可行性。 | - 分析单层 Transformer 的梯度动力学<br>- 给出 **“simple example”** 分布条件 | 理论验证后在合成任务与真实数学推理中得到实验支撑，强调 **数据分布设计** 对 RL‑驱动推理的重要性 |
| **MARS** [62] | 对 **Speculative Decoding** 的 **verification** 机制进行 **margin‑aware** 改进，依据目标模型 logits 的**决策边缘** 动态放宽拒绝。 | - 只在 **低‑margin** 区域放宽 **token‑level rejection**<br>- 与任何 **drafter‑target** 组合兼容 | 在 8B‑235B LLM 上实现 **显著加速**（相对 SOTA）且保持质量 |

### 2.4 LLM 解释性、反学习与安全
| 论文 | 贡献 | 方法细节 | 实验/成果 |
|------|------|----------|------------|
| **Auditing Language Model Unlearning via Information Decomposition** [42] | 首次用 **Partial Information Decomposition (PID)** 量化“忘记”后仍残留的线性可解信息。 | - 对比 **未忘** 与 **已忘** 表示的 Mutual Information<br>- 定义 **残余信息** 与 **风险评分** | 表明多数现有 unlearning 方法 **残留可解信息**，并提出基于风险评分的 **推理时拒绝** 机制 |
| **QUAIL: Quantization Aware Unlearning for Mitigating Misinformation in LLMs** [66] | 揭示 **低位量化** 会 **恢复已忘记的知识**，并提出 **logit‑space hinge loss** 使忘记在 4‑bit 量化后仍保持差距。 | - 分析 **权重变动统计** 与 **量化桶重叠**<br>- 在 **forget 示例** 上强制 **logit** 差距 ≥ **½ 量化步长** | 在语言与分类任务（含 Twitter misinformation）上，QUAIL 在 4‑bit 量化后保持 **≈100%** 的忘记效果，而基线几乎全部恢复 |
| **Edge Control Attack (ECA)** [9] | 在 **Federated Rank Learning (FRL)** 中设计首个 **细粒度控制攻击**，能够让攻击者精准把竞争者的准确率降至目标水平，且不影响整体收敛外观。 | - 操作 **Ascending / Descending Edges** 对齐全局模型<br>- **扩大选择边界差距** 稳定目标精度 | 在 7 个基准数据集 + 9 种 Byzantine‑robust聚合规则上误差仅 **0.224
