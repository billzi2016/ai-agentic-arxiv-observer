# 2025-06-06 · cs.LG · Part 1/1

> 论文数：121 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑06‑06  cs.LG（机器学习）当日研究动态报告**  
（共 121 篇论文，全文基于摘要，未作任何杜撰或推断。为便于阅读，报告按研究主题进行归类，每一主题先给出整体概览，再逐篇罗列核心贡献、方法要点、实验设置及价值。）

---

## Ⅰ. 引言

本日 cs.LG 版块呈现出 **“大模型压缩与专用化”**、**“高效微调/适配技术”**、**“扩散模型的控制与生成”**、**“隐私保护与联邦学习”**、**“强化学习与策略改进”**、**“图神经网络的物理/拓扑感知”**、**“时序建模与时间序列预测”**、**“医疗健康与安全监测”**、**“可解释性/解释评估”**、**“对抗鲁棒与机器未学习”** 等十余条热点。  

- **模型体积仍是瓶颈**：从 Foundation Model 到 LLM、Diffusion、GNN，几乎所有工作都在探讨 **“在保持性能的前提下降低算力/存储/通信成本”**（如 Projectable Models、BAQ、Aquatic‑Diff、BestServe、RETENTION 等）。  
- **微调与适配不断细化**：LoRA、CoTo、CGT、Text‑to‑LoRA、FedBE 等围绕 **“少参数、少算力、快速适配”** 进行创新，尤其是 **渐进式、可解释、可合并** 的思路受到关注。  
- **扩散模型不再是“黑盒”**：RNE、ManGO、RNE 以及 Antithetic‑Noise 等在 **密度估计、控制、后处理** 方面提供统一的理论框架，显著提升了 **推理时可调度性与可靠性**。  
- **隐私与安全进入系统层面**：从 **联邦学习的多模态多任务**（M3T‑FedFMs）到 **概念漂移下的持续学习**（GILCD/CSFA），再到 **未学习（Unlearning）与对抗鲁棒**（C‑EDL、Membership‑Inference‑Poisoning、UNDO），显示出 AI 安全正从 **算法层向系统层** 迁移。  
- **跨学科融合加速**：在 **医学（HeartcareGPT、ECG）**、**金融（Option Pricing、Optimal Execution）**、**材料/药物（AANet、AQUATIC‑Diff）**、**交通/能源（COVID‑19 Hospitalization、NILMFormer）** 等多领域，机器学习模型被进一步 **定制化、可解释化并与物理/行业规则结合**。  

下面对每一热点方向展开，先概述共性，随后逐篇列出 **核心贡献、技术细节、实验场景**，并在每个方向结束时点出值得关注的创新趋势。

---

## Ⅱ. 热点方向与代表性工作

### 1️⃣ 大模型压缩与专用化  
（**目标**：在保持或提升下游性能的前提下，将模型参数、计算或显存需求降至可在消费端或边缘设备运行的水平。）

| 编号 | 论文 | 核心贡献 | 方法要点 | 实验/任务 |
|------|------|----------|----------|-----------|
| **[1]** | **Projectable Models** | 将大模型参数映射到 **小型专用 Transformer**，实现“一次性生成”专用模型。 | 通过任务感知的映射函数把宽泛的 FM 参数投影到小模型子空间，仅保留任务相关知识。 | 图像建模任务：生成的专用模型超越通用条件模型。 |
| **[3]** | **BAQ: Efficient Bit Allocation Quantization** | 首个 **凸优化** 形式化的 **位宽分配** 量化方案。 | 依据 **Hessian 代理** 推导层/组件的敏感度，求解等损失结构的闭式位宽分配。 | 125 M–30 B 参数 LLM，在相同位宽下比 GPTQ 低 56× perplexity。 |
| **[50]** | **AQUATIC‑Diff** | 将 **加性向量量化（Additive VQ）** 引入 **Diffusion** 权重量化，突破极低位数 (W2A8)。 | 使用 **codebook‑based VQ** 对权重进行分块压缩，配合专用推理 kernel。 | LDM‑4 on ImageNet（20 步），实现 sFID 超过全精度模型，显著 FLOPs 节省。 |
| **[35]** | **BestServe** | **推理策略排名** 框架，快速估计 LLM 在 **Collocation / Disaggregation** 架构下的 **goodput**。 | 基于改进的 Roofline 模型与 CPU‑GPU 调度模拟，只需单 CPU 20 s 预测误差 ≤ 20%。 | 公开 7 B‑70 B LLM，评估多种并行/分片策略。 |
| **[56]** | **RETENTION** | 利用 **内容可寻址存储（CAM）** 大幅压缩 **树模型**（Random Forest）推理资源。 | 通过 **迭代剪枝 + 数据布局** 两阶段降低 CAM 容量，保持 ≤ 3% 精度损失。 | 在公开树模型基准上实现最高 207× CAM 需求下降。 |
| **[66]** | **STOF** | **稀疏 Transformer** GPU 加速框架，支持灵活 mask 与算子融合。 | 行/块卷积核与分析模型决定最优存储/执行方式；两阶段搜索自动生成融合方案。 | 对比 SOTA，MHA 最高 1.6×、整体推理 1.4× 加速。 |
| **[67]** | **Text‑to‑LoRA (T2L)** | **自然语言描述 → LoRA** 的 **超网络**，实现“一键生成适配器”。 | 超网络在 9 种已有 LoRA 上预训练，仅一次前向即可生成新 LoRA。 | 在 GSM8K、ARC 等任务上匹配对应 LoRA 表现，支持零样本新任务。 |
| **[14]** | **CoTo** | **逐步激活的 LoRA 进化策略**，提升单/多任务适配与合并。 | 通过 **随机失活** 让适配器在训练期间逐步参与，理论证明层级 dropout 稳定性。 | 对 ResNet‑50/ViT‑B 等模型在多任务上提升 1–2% 及剪枝鲁棒性。 |
| **[57]** | **Machine learning for in‑situ composition mapping** | 在 **磁控溅射** 实验中使用 **高斯过程主动学习** 实时预测薄膜成分。 | 基于 **Quartz‑Crystal 微天平** 读取，构建几何流模型 + GP‑BALM 采集函数。 | 10 次实验学习单源沉积速率，整体误差 < 5%。 |
| **[45]** | **TabbyFlow** | 首个 **指数族变分流匹配（EF‑VFM）** 用于 **混合型表格数据** 生成。 | 将连续/离散特征统一建模为指数族，利用 **矩匹配** 目标进行学习。 | 在 Tabular Benchmark 上比 GAN/CTGAN 提升 5–10% FID。 |
| **[62]** | **Do‑PFN** | **因果效应估计** 通过 **PFN（Prior‑data‑fitted Networks）** 的 **in‑context learning**。 | 在大规模合成因果图上预训练 PFN，直接对观察数据做 **interventional 预测**。 | 合成数据集上实现 90%+ 准确率，无需因果图。 |

> **趋势**：  
> 1. **感知任务的位宽/压缩分配** 正在从经验式向 **凸优化/理论解析** 迁移（BAQ、STOF）。  
> 2. **超网络/生成式适配器**（T2L、CoTo）把 **微调成本降至几百次前向**，为边缘化模型部署提供可能。  
> 3. **系统层面的策略评估**（BestServe、RETENTION）将 **资源调度** 与 **模型压缩** 并列为同等重要的工程问题。  

---

### 2️⃣ 高效微调、适配与自适应模型  

| 编号 | 论文 | 核心贡献 | 方法要点 | 实验/任务 |
|------|------|----------|----------|-----------|
| **[5]** | **Contextually Guided Transformers (CGT)** | 将 **上下文信息直接写入权重**，摆脱显式 Prompt。 | 在每个位置维护 **上下文摘要**，基于该摘要 **动态更新层权重**（低秩适配）。 | 合成 in‑context 学习 & 语言模型基准；提升 1–2% PPL。 |
| **[4]** | **RNE: Radon‑Nikodym Estimator** | 统一 **密度估计 / 推理时控制 / 能量‑基学习** 的框架。 | 基于 **路径分布密度比**，将边缘密度与转移核关联。 | 在连续与离散扩散模型上实现 **推理时控制**（如模型合成）并提升训练正则化。 |
| **[19]** | **Efficient Online RFT with Plug‑and‑Play LLM Judges** | 用 **7 B LLM + 1 行 JSON + LoRA‑rank‑16** 替代传统 Reward Model，完成 **RLHF** 评估。 | 通过 **Few‑shot Prompt + LoRA** 调整，达到 96.2% RewardBench 准确率。 | 在线 PPO 在 GSM‑8K 上 92% Exact Match，超过 70 B 基线。 |
| **[24]** | **AANet** | **对齐 & 聚合** 框架，使 **VS** 在 **apo / AlphaFold2** 结构上保持高性能。 | **三模态对比学习** 对齐配体、已知 pocket、预测 cavity；**跨注意力聚合** 动态挑选候选 pocket。 | 在 apo 结构集上 EF1% 从 11.75 → 37.19，兼顾 holo 表现。 |
| **[42]** | **Over‑PINNs** | 在 **PINN** 中加入 **高阶导数约束**（overdetermined PDE），提升求解精度。 | 自动微分生成高阶 PDE，加入额外 loss 项。 | 多类 PDE 上误差下降 30–70% 余，计算开销几乎不增。 |
| **[52]** | **On Measuring Long‑Range Interactions in GNNs** | 给出 **长程交互度量**，系统评估 GNN 在长距离任务上的真实能力。 | 形式化 **range measure**，对 Long‑Range Graph Benchmark 进行批判性分析。 | 发现多数 GNN 实际未具备显著长程感受野。 |
| **[53]** | **FedBE** | **自适应块扩展**+**动态块分配** 的 **联邦微调** 框架，防止灾难性遗忘。 | **块扩展** 把新任务知识隔离；根据客户端数据/算力分配块。 | 在多任务 FedAvg 场景上提升 12–74% 记忆保持率。 |
| **[55]** | **DMPEL** | **动态混合渐进参数高效专家库**，面向 **终身机器人学习**。 | 逐步构建 **低秩专家库** + **轻量路由器**；使用 **专家系数回放** 防忘。 | 在 LIBERO 基准上成功连续适配 7 任务，参数消耗 < 1% 总模型。 |
| **[67]** | **Text‑to‑LoRA** (已列) | 超网络一次生成 LoRA。 |
| **[71]** | **ROLL** | **RL‑Optimized Large‑Scale Learning** 库，统一 **单控制器 + 并行工作者** 框架。 | 通过 **Rollout Scheduler** 精细管理样本生命周期，提高大规模 RL 训练的可维护性。 | 在 Atari、Mujoco 上显著提升资源利用率。 |
| **[78]** | **Reusing Trajectories – PG** | **多步重要性抽样** 将 **历史轨迹** 与当前梯度融合，提升 PG 收敛速率。 | 新的 **Power‑Mean‑Corrected MIS** 估计器；理论样本复杂度 $\widetilde O(\epsilon^{-1})$。 | 在 MuJoCo、Ant 等任务上实现 2–3× 收敛加速。 |
| **[84]** | **Deep RL for Wind‑Farm Flow Control** | 将 **图注意力 + 多头自注意** 结合的网络用于 **变风速下的风机阵列控制**。 | 新 reward + 训练策略，使学习 10× 更快。 | 仿真提升 14% 能产。 |
| **[107]** | **Hierarchical & Collaborative LLM‑Based UAV Control** | 两级 LLM 协同实现 **多UAV 运动/通信** 规划。 | HAPS 上 LLM 负责接入控制，机上 LLM 负责局部运动规划。 | 在 3‑D 航路仿真中降低碰撞率 30% 以上。 |
| **[112]** | **Survey on Multi‑LLM Routing & Hierarchical Inference** | 对 **LLM 路由 / 级联推理** 进行系统评估，提出 **“可预测成本‑性能折中”** 框架。 | 分析模型选择、层次分流、可信度阈值等。 | 为实际部署提供指标基准。 |

> **趋势**：  
> 1. **“模型内部化上下文”**（CGT、Context‑Guided Transformer）正逐步取代外部 Prompt，提升 **缓存/推理效率**。  
> 2. **“轻量化适配器的生成化”**（T2L、CoTo）让 **微调成本
