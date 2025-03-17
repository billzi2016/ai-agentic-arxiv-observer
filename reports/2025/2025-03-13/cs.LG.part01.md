# 2025-03-13 · cs.LG · Part 1/1

> 论文数：90 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑03‑13  cs.LG（机器学习）日度研究动态报告**  
（共 90 篇论文，按研究主题划分，兼顾核心贡献、方法要点、实验场景与值得关注的趋势，面向科研人员与非专业读者）

---

## 1. 整体概览与本日热点

| 热点方向 | 论文数量（约） | 主要技术/概念 | 为什么成为热点 |
|----------|----------------|----------------|----------------|
| **大模型对齐、隐私与鲁棒性** | 12 |  PluralLLM、FedAvg、Robustness Tokens、ASIDE、Radar、DP‑GPL、DP‑GDP、DropPEFT、Moss、dFLMoE、Byzantine‑Resilient FL、Robustness Tokens  | 随着 LLM 规模突破千亿，**隐私保护**（联邦学习、差分隐私）与**安全对齐**（RLHF、偏好学习）成为最迫切需求。 |
| **联邦/去中心化学习** | 8 |  PluralLLM、DropPEFT、Moss、dFLMoE、FedPCA、Byzantine‑Resilient FL、DP‑GPL、DP‑GDP | 将模型训练迁移至边缘设备已成常态，研究集中在 **通信效率、异构模型融合、容错与公平性**。 |
| **可解释性、可信赖 AI 与公平审计** | 9 |  eXpLogic、G‑AUDIT、Water‑Quality Trustworthiness，Robustness Tokens，Subgroup Performance，Policy‑Poisoning，SwitchDist，Label‑Unbalance，Robustness Tokens | DNN 解释、数据偏差审计、模型鲁棒性在 **医疗、金融、公共安全** 等高风险领域的落地需求驱动。 |
| **物理驱动学习、PDE 与科学机器学习** | 11 |  DGNN、HyPER、PIMRL、AMR‑Transformer、DGNN、ProbFlow‑ODE、FlowTime、Poly‑MgNet、NeuralODE‑PAC，Probability‑Flow ODE | 将 **微分方程、连续控制、流体模拟** 融入深度学习，形成“**科学 AI**”的新兴跨学科流。 |
| **强化学习新范式** | 8 |  Continuous‑Time Policy Sampling、Safe‑RL‑Contrastive、RLHF Poisoning、Policy‑Teaching、Exploration‑Contrastive、Safe‑Exploration、RL‑Based LLMs、Policy‑Teaching via Data Poisoning | 从 **连续时间控制** 到 **安全探索** 再到 **大模型与 RL 的融合**，RL 正在向更高效、更安全的方向跃进。 |
| **图神经网络 / 图对齐** | 7 |  SOLA‑GCL、PyGDA、DP‑GPL、Graph Domain Adaptation、Kalman‑Arnold Attention、KArAt、CoCMT | 图数据的 **结构化增强、跨域迁移、可解释注意力** 成为提升 GNN 表示力的关键。 |
| **模型规模规律、归纳偏置** | 6 |  Compute‑Optimal Scaling, Simplicity‑Bias, Spectral‑Bias, Architecture‑Aware Minimization, Transformers‑without‑Norm, Kolmogorov‑Arnold Attention | 研究者开始系统化 **规模律、激活函数、架构平坦性** 对模型表现的影响，以指导更高效的模型设计。 |
| **行业与安全应用** | 13 |  Water‑Quality, Fire‑Safety, AML, High‑Freq Trading, Buckypaper‑Composite, Route‑Planning, Motorcyclist Crash, Pollutant Identification, Stock‑Movement, BDD Treatment, PPG Peak, Basketball Tactics, Mental‑Health Chat | 大模型与机器学习在 **环境、金融、医疗、交通** 的落地案例增多，强调 **可解释性、数据稀缺、隐私** 的现实挑战。 |

> **趋势结论**：2025 年 3 月，机器学习正从“模型规模”转向“**模型安全、可解释、跨模态与物理一致性**”。联邦学习、差分隐私、鲁棒对齐成为高价值研究点；同时，将科学计算（PDE、流体、最优传输）嵌入深度模型的工作激增，为 AI 在自然科学中的渗透奠定基础。

---

## 2. 主题细分与代表性工作

下面按照主题逐篇概述（每篇均标注 **核心贡献**、**方法要点**、**实验场景/数据**、**亮点/局限**），并在每个主题后给出 **趋势解读**。

### 2.1 大模型对齐、隐私与鲁棒性
| # | 论文 | 核心贡献 | 方法要点 | 实验/数据 | 亮点 |
|---|------|----------|----------|-----------|------|
| 4 | **PluralLLM** | 首个基于 **Federated Averaging** 的 LLM 对齐框架，实现多方偏好学习而不泄露原始数据。 | 将用户组的 **preference predictor**（Transformer）在本地训练，FedAvg 聚合。 | Q/A 偏好对齐任务；收敛速度提升 46%，对齐分数提升 4%。 | 证明 **联邦对齐** 可行，兼顾 **公平性** 与 **隐私**。 |
| 25 | **DropPEFT** | 在联邦微调中通过 **层级 dropout** 大幅降低计算与显存需求。 | 随机关闭一定比例的 Transformer 层；使用 **探索‑利用** 动态比例分配。 | 多语言模型微调实验，收敛速度加速 1.3–6.3 倍，显存节省 40–67%。 | 为 **大模型** 在边缘设备上微调提供实用方案。 |
| 26 | **Moss** | 提出 **Full‑Weight Aggregation**，在模型异构环境下仍能聚合所有权重。 | 采用 **代理模型** 估计不同结构层的权重映射，实现完整聚合。 | 多任务/多平台实验，训练时间、能耗、带宽均显著降低。 | 直接挑战了 “只能部分聚合” 的传统假设。 |
| 46 | **dFLMoE** | **去中心化** 联邦学习框架，利用 **Mixture‑of‑Experts** 在客户端间直接交换轻量头模型。 | 每个客户端本地专家集合 + MoE 组合决策；不依赖中心服务器。 | 多项医疗任务（影像、表格），在同质/异质模型下均优于 SOTA。 | 解决 **中心服务器单点失效** 与 **知识损失** 两大痛点。 |
| 28 | **Policy Teaching via Data Poisoning** | 系统化分析 **RLHF / DPO** 在偏好学习中的 **数据投毒** 鲁棒性。 | 给出 **下界/上界** 样本复杂度；区分 “增强已有数据” 与 “全新合成”。 | 理论证明 + 小规模实验验证。 | 为 **RLHF 安全审计** 提供量化指标。 |
| 23 | **Robustness Tokens** | 在 Transformer 中通过 **少量私有 token** 微调，实现高效对抗鲁棒性。 | 只优化新增 token 参数，保持主模型固定；提升白盒攻击防御。 | Vision Transformer 在 ImageNet 对抗测试，准确率几乎不受影响。 | **低成本防御** 的新思路，适用于大规模部署。 |
| 62 | **ASIDE** | 通过 **正交旋转** 在嵌入层区分 **指令** 与 **数据**，显著提升 **Prompt‑Injection** 抗性。 | 对数据 token 进行固定旋转，指令 token 保持不变；无需额外参数。 | 多模型实验显示指令‑数据分离度提升，攻击成功率下降。 | 在 **安全对齐** 方向提供一种轻量、易部署的防护。 |
| 64 | **Radar** | **训练‑Free** 长上下文加速：动态搜索最重要的历史 token，削减自注意力的二次复杂度。 | 使用概率模型估计 token 重要性；在推理时 **只保留关键 token**。 | 各类 Transformer（BERT、GPT‑style）在长文档、代码生成上均实现 SOTA 加速。 | 为 **长文本 LLM** 的实际部署提供通用方案。 |
| 65 | **Evaluating Mathematical Reasoning** | 对 8 款主流 LLM（含 DeepSeek 系列）进行细粒度 **数学推理** 基准评估。 | 使用 3 公开数学数据集，测算 **准确率、延迟、算力需求**。 | DeepSeek‑R1 在 Formal Logic 上超越 o1；小模型 DeepSeek‑1.5B 性能急剧下降。 | 揭示 **规模‑性能** 与 **算力‑延迟** 的三角关系，为后续 **算力‑高效模型** 指路。 |
| 52 | **Label Unbalance in High‑frequency Trading** | 端到端深度学习框架结合 **标签不平衡** 技术，提升中国期货高频回报预测。 | 采用 **重采样、加权损失、对抗学习**，开源代码。 | 10 年、482 基流域水质数据（参考 5） 中的 **标签不平衡** 对比实验。 | 为 **金融高频** 场景提供可复制的 **不平衡处理方案**。 |
| 68 | **Transformers without Normalization** | 用 **Dynamic Tanh (DyT)** 替代 LayerNorm，保持或提升性能。 | 将每层激活乘以可学习的 α，再通过 tanh 归一化。 | 视觉、语言、生成任务均实现或超越基线。 | 挑战 **归一化是必需** 的传统认知，为轻量化模型打开新思路。 |

**趋势解读**  
- **联邦与去中心化** 成为主流：从 **PluralLLM**（偏好学习）到 **dFLMoE**（去中心化 MoE）再到 **Moss**（全权重聚合），研究重点在 **通信压缩、异构模型融合、容错**。  
- **鲁棒性与安全** 同步提升：通过 **Robustness Tokens**、**ASIDE**、**Radar** 等手段，**对抗攻击防护** 与 **长上下文推理** 已进入实用层。  
- **对齐与偏好** 讨论从 **RLHF** 向 **安全审计**（Policy‑Poisoning）转变，暗示 **对齐数据的可信度** 成为下一步关键。

---

### 2.2 可解释性、可信赖 AI 与公平审计
| # | 论文 | 核心贡献 | 方法要点 | 实验/数据 | 亮点 |
|---|------|----------|----------|-----------|------|
| 1 | **eXpLogic** | 针对 **DiffLogic** 网络提供 **逻辑层级的 saliency map**，可精准定位决定性输入。 | 借鉴电路分析，输出 **SwitchDist** 指标衡量输入变动对类别切换的影响。 | 与 Vanilla Gradients/Integrated Gradient 对比，网络大小、推理时间分别削减 87% / 8%。 | 证明 **特定 DNN 结构** 本身即具可解释性，适用于 **医疗、国防、法律**。 |
| 5 | **Trustworthiness of Water‑Quality DL** | 对 3 种最前沿 DL（LSTM、DeepONet、Informer）在全美 482 条流域 **20 项水质指标** 进行 **多维可信度基准**。 | 评估 **性能差距、鲁棒性、预测不确定性、可解释性、跨域泛化**。 | 37 年历史数据 → 发现 **复杂过程、数据稀缺** 导致显著性能下降。 | 提供 **行业级基准**，呼吁在环境管理中采用 **可解释、可信** 模型。 |
| 8 | **G‑AUDIT** | **通用、模态无关** 数据集偏差审计框架，自动生成 **bias hypothesis** 并量化 **shortcut risk**。 | 依据 **标签‑属性**（年龄、性别、采集条件）关联性，使用 **统计检验 + 可解释度量**。 | 在皮肤病图像、EHR 语言、ICU 表格 3 种医学任务中均成功揭示隐蔽偏差。 | 为 **AI‑in‑Healthcare** 的 **数据治理** 提供可操作工具。 |
| 42 | **Subgroup Performance in Hidden Stratifications** | 用 **特征空间子群发现** 替代传统元数据划分，评估胸片/皮肤病模型的隐蔽性能差异。 | 通过 **无标签子群发现**（基于特征聚类）+ **新评估策略**，不依赖事先定义的属性。 | 在公开医学影
