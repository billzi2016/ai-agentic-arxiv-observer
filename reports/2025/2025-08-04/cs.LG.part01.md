# 2025-08-04 · cs.LG · Part 1/1

> 论文数：88 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑08‑04  cs.LG（机器学习）当日研究动态报告**  
（共 88 篇论文，约 4 千字）

---

## Ⅰ 热点研究方向概览  

| 方向 | 代表性议题 | 关键技术/模型 | 主要应用/场景 |
|------|-----------|---------------|----------------|
| **1️⃣ 参数高效、可持续的 LLM 微调与推理** | 适配器压缩、稀疏激活、KV‑Cache 剪枝、对齐保持、LoRA 超参数调度 | Kron‑LoRA、AlignGuard‑LoRA、P​LoRA、Amber Pruner、LeanK、LOST、MicroMix、PPF、FAIR‑Pruner、LOST、KAFNet (预对齐) | 大模型多任务适配、边缘部署、长上下文推理、对齐安全 |
| **2️⃣ 推理效率与信用分配** | 早期拒绝、过程奖励细粒度、生成式信用分配 | Early‑Rejection via Partial Reward Modeling、CAPO、RLVR、RL‑based Credit Assignment | 数学/逻辑/多步问答的算力削减、提升模型学习有效性 |
| **3️⃣ 可靠性、真实性与防御** | 真值提升、检索增强解码、知识投毒防御、对齐漂移检测 | Retrieval‑Augmented Decoding (RAD)、FilterRAG/ML‑FilterRAG、DriftCaps、AlignGuard‑LoRA、DLDA (shilling 攻击) | 生成式对话、搜索增强、推荐系统安全、模型对齐维护 |
| **4️⃣ 多模态医疗与生命科学** | EHR 多模态融合、医学不确定性标注、分子推理、疫情预测 | Knowledge‑Augmented Multimodal EHR Modeling、Rep‑GLS、MolReasoner、Epi²‑Net、AutoML‑Med、StructSynth | 30‑天再入、医院死亡率、药物生成、疫情时空预测 |
| **5️⃣ 非规则时间序列与时空预测** | 不规则采样、稀疏卷积、图‑时序协同、频域注意力、Koopman‑Transformer | KAFNet、SpikeSTAG、DeepKoopFormer、JustDense、Temporal Kernel Aggregation、Multi‑Scale Spike Aggregation | 工业监控、金融、气候、交通、医疗信号 |
| **6️⃣ 图神经网络、图嵌入、图撤销** | 图结构撤销、可适应曲率、分数傅里叶、图分形、图‑联邦学习 | Graph Unlearning via Embedding Reconstruction、Adaptive Riemannian GNN (ARGNN)、GEFRFE、Graph Fractional Fourier、Federated Graph Unlearning、Entity Representation for Pinterest Ads | 推荐系统、社交网络、金融风险、隐私合规 |
| **7️⃣ 强化学习安全与鲁棒** | 部分可观测 RL、对抗安全、分布式多目标 RL、稳健策略 | PIGDreamer、MPFT、TIC‑GRPO、CRINN (RL‑驱动 ANN 搜索) | 自动驾驶场景生成、机器人控制、RLHF、近端策略优化 |
| **8️⃣ 联邦学习与隐私防护** | 数据‑自由转移学习、线性代数防御、角度支持、模型回收 | Model Recycling Framework、FedLAD、ASMR、Pigeon‑SL、SplitMe、Model‑as‑a‑Service (MaaS) | 多机构协同训练、边缘 AI、O‑RAN、隐私合规 |
| **9️⃣ 合成数据 & 生成模型** | 合成航空、合成医疗、合成表格、差分隐私、合成时序 | Synthetic Aviation Data (TSTR)、Synthetic Medical Data Generation、StructSynth、CauKer、AuroBind (结构筛选) | 数据稀缺场景、行业合规、药物筛选 |
| **🔟 其他新兴议题** | 大模型几何分析、注意力 Sink、低秩稀疏预训练、激活稀疏、知识蒸馏、自动化算法改进 | Geometry of ML Models、What are you sinking?、LOST、Amber Pruner、RKD‑SC、CRINN、Boost (BO‑kernel/Acq selection) | 理论解释、模型压缩、自动调参、元学习 |

> **总体趋势**：大模型的 **“高效、可持续、可信」三大需求** 成为驱动创新的核心；**跨模态、跨任务、跨域** 的统一框架（如图‑语言‑时序统一建模）不断涌现；**合成数据** 与 **隐私‑安全防御** 进入日常研发工具链。

---

## Ⅱ 代表性工作详解（按方向归类）

### 1️⃣ 参数高效、可持续的 LLM 微调与推理  

| 论文 | 核心贡献 | 方法亮点 | 适用任务 |
|------|----------|----------|----------|
| **Kron‑LoRA** | 首次将 **Kronecker 分解** 与 **LoRA 低秩压缩** 融合，实现 4× 参数削减且保持表达力。 | 采用分块 Kronecker 结构降低矩阵自由度；在 DistilBERT、Mistral‑7B、LLaMA‑2/3 系列上验证，推理仅 5‑8 % 速度损耗。 | 多任务微调、跨任务迁移、资源受限部署。 |
| **AlignGuard‑LoRA (AGL)** | 针对 LoRA 引入 **Fisher 信息矩阵约束** 与 **Riemannian‑Geodesic 碰撞正则**，显著抑制安全对齐漂移（↓50%）。 | 通过 “DriftCaps” 基准测度对齐漂移；提供 **对齐‑安全‑效能三元平衡** 的可解释正则化。 | 对齐安全关键任务（内容审查、法律合规）。 |
| **P​LoRA** | 自动调度 **并发 LoRA** 微调作业，利用 **硬件感知调度器** 与 **高效 LoRA kernel**，把超参搜索的整体时长降至 1/7，吞吐提升至 12.8×。 | 结合硬件约束的 **作业调度** 与 **自适应 kernel**，对 LLaMA‑2‑7B、Qwen‑1.5‑7B 等模型均有效。 | 大模型服务平台、快速实验迭代。 |
| **Amber Pruner** | 第一次实现 **N:M 激活稀疏**（无训练）用于 LLM **prefill** 阶段的线性投影加速，稀疏比例 2:4、4:8、8:16 均可实现 >55% 计算削减。 | **训练‑免费**、基于统计激活分布的阈值剪枝；配合 **Outstanding‑sparse** 统一量化 (W8A8) 达到生成任务几乎无损。 | 在线生成、对话系统。 |
| **LeanK** | 通过 **静态通道稀疏** 学习对 KV‑Cache **Key** 通道进行裁剪，GPU 显存削减 70%（Key）+ 16‑18%（Value），推理加速 1.3×。 | 两阶段训练产生 **可硬件对齐的稀疏 mask**，并提供 **注意力通道重要性分布洞察**。 | 长上下文 LLM（文档检索、代码补全）。 |
| **LOST** | 首创 **低秩+稀疏** 双重结构的从‑零预训练方案，使用 **奇异值分解 + 通道稀疏** 把 7B 参数训练成本降低 30% 以上，性能可比全秩模型。 | 通过 **显式 SVD** 与 **稀疏残差** 交叉学习，提供 **可解释的压缩层次**。 | 大模型自研、资源受限的模型预训练。 |
| **FAIR‑Pruner** | **搜索‑自由** 的层级非均匀结构剪枝框架，核心是 **Tolerance‑of‑Difference (ToD)** 用统一阈值度量 “删除前缀‑保护后缀” 的重叠度，实现层间稀疏深度自适应。 | 结合 **U‑Score (Wasserstein)** 与 **R‑Score (Taylor)** 两种信号；可直接套用到 **MoE**、**Qwen‑MoE** 等模型。 | 视觉模型压缩、跨层结构搜索。 |
| **MicroMix** | 伴随 **NVIDIA Blackwell** FP4/FP6/FP8 硬件的 **混合精度量化**，在保持 FP16 精度的前提下，实现 2.29‑3.38× 推理加速。 | **Microscaling 格式** 与 **动态阈值选择** 控制激活精度，支持任意 MXFP4/6/8 组合；与 **TensorRT‑FP16** 对比显著提升。 | 高性能推理服务器、边缘GPU部署。 |
| **PPF (Predictive Pruning Framework)** | 通过 **二级性能预测器**（秒级评估）驱动 **非均匀结构剪枝**，实现 **动态 pruning ratio**（实时）与 **静态最佳剪枝** 两种模式；在 Llama2‑7B、Llama3‑8B 上削减 perplexity 最高 84.78%。 | 预测器误差 <0.0011，评估时间从 1 min 降至 1.5 s，极大加速搜索。 | 大模型压缩平台、模型即服务 (MaaS)。 |

> **共性**：几乎所有工作都围绕 **“少参数 + 低算力”** 进行设计，采用 **结构化分解（Kronecker、SVD）**、**稀疏化（激活、权重）**、**高效 KV‑Cache 处理** 以及 **硬件感知的量化/裁剪**，并在 **多模型（DistilBERT→LLaMA‑3）** 上做了广泛验证。  
> **差异**：Kron‑LoRA 偏向 **适配器层** 的矩阵逼近；AlignGuard‑LoRA 强调 **对齐安全**；P​LoRA 面向 **超参数搜索的调度**；Amber Pruner、LeanK 则聚焦 **推理阶段的内存/算力削减**；LOST 与 MicroMix 属于 **训练阶段** 的系统级压缩；FAIR‑Pruner 与 PPF 引入 **自动层级决策**，实现 **“一键剪枝”**。

### 2️⃣ 推理效率与信用分配  

| 论文 | 核心贡献 | 方法亮点 | 评估场景 |
|------|----------|----------|----------|
| **Accelerating LLM Reasoning via Early Rejection with Partial Reward Modeling** | 提出 **Partial Reward Model（PRM）** 能在生成中途提供 **早期拒绝信号**，理论证明风险随生成长度指数衰减。 | 通过 **token‑level 评分** 决定是否中止当前候选；在数学推理基准上实现 **1.4×‑9× FLOPs** 缩减且性能无损。 | 大模型算力受限的数学/逻辑 QA。 |
| **CAPO (Credit Assignment Policy Optimization)** | 将 **LLM‑as‑GenPRM** 直接生成 **逐步 Critique**，通过 **投票机制** 获得 deterministic token‑level credit，避免 PPO 中的高方差估计。 | **一次前向** 完成所有步骤评估；加入 **vote‑based 稳健**；对 Llama、Qwen 在四个数学基准和三跨域基准均显著超越。 | RLHF、复杂推理任务的细粒度奖励。 |
| **RLVR (Reinforcement Learning with Verifiable Rewards)** | 通过 **rule‑based 过程奖励** 与 **RL** 结合，分析 **信用分配** 的局限性并提出改进方向（与 CAPO 对比）。 | 认识到 **统一奖励** 的粗糙性，激发了 **信用细分** 的研究。 | 与 CAPO 同属细粒度奖励的前沿探索。 |

> **趋势**：从 **整体奖励 → 细粒度、局部、可验证** 的奖励机制转变；**早期拒绝** 与 **信用分配** 两条路线并行，为 **算力节省** 与 **学习信号精细化** 提供互补解决方案。

### 3️⃣ 真实度提升、检索增强解码与安全防御  

| 论文 | 关键贡献 | 技术要点 | 关键实验 |
|------|----------|----------|----------|
| **Retrieval‑Augmented Decoding (RAD)** | 只需 **10 条标注样本** 构建 “语义‑logit” 参考空间，解码时检索相似上下文并 **聚合 logits**，显著提升事实性。 | **Embedding‑based retrieval + logit‑shaping**；跨任务（4 任务）与跨模型（4 LLM）均优于基线。 | 事实性评估提升 3‑5%（绝对）。 |
| **FilterRAG / ML‑FilterRAG** | 针对 **PoisonedRAG** 知识投毒攻击，提出 **基于文本属性的过滤** 与 **机器学习分类器** 两层防御，恢复接近干净 RAG 的性能。 | 通过 **属性判别**（如重复度、异常词）实现 **数据层过滤**，后续使用 **ML‑Filter** 精细化。 | 在公开 RAG 基准上削减攻击成功率 >80%。 |
| **DLDA (Dispersive Latent Diffusion Attack)** | 建立 **潜在扩散** 框架生成 **伪用户**，在 **协同嵌入空间** 中实现 **精准目标提升 + 隐蔽性**（分散正则）。 | **条件潜在扩散 + 分散正则**，一次生成完整用户特征；
