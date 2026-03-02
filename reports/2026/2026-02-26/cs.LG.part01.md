# 2026-02-26 · cs.LG · Part 1/1

> 论文数：98 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑02‑26 cs.LG 研究动态报告**  
（共 98 篇论文，全部基于标题+摘要撰写，未进行任何虚构推断）

---

## 一、热点方向概览

| 热点主题 | 涉及篇数 | 核心趋势 |
|----------|----------|----------|
| 大模型训练‑推理效率 | 15 | 通过 **RL‑aware蒸馏、平坦方向加速、低比特量化、稀疏注意力、KV‑Cache 量化、分布式 Prompt 缓存** 等手段显著降低 LLM 训练/推理成本。 |
| 对齐与安全 | 9 | **多语言安全对齐、指令遵循合并、资源受限公平阈值、连续学习公平性** 等方法在保证模型效能的同时提升安全、合规与公平。 |
| 生成模型与扩散理论 | 4 | 对 **离散/掩码扩散模型** 的采样误差进行 **TV 误差** 分析并给出收敛下界；提出 **First‑Hitting Sampler** 的紧致误差界。 |
| 图表示学习与通用预训练 | 6 | 通过 **元路径感知、跨域语义对齐、节点角色感知** 的统一框架，实现 **异构图、跨域图** 的通用特征编码。 |
| 因果结构发现 & 时序预测 | 5 | **全动态因果结构学习（DyCausal）**、**残差反馈时间序列（TEFL）**、**层级优势估计的长程 RL** 等提升了因果推断与长序列预测的鲁棒性。 |
| 领域应用（建筑、体育、医学等） | 12 | 包括 **住宅平面图生成、网球发球方向预测、抗菌药物抗性趋势预测、心脏血流图学习、DNA 甲基化解释、CRRT 膜污染预测** 等，展示了机器学习在实际业务中的落地潜力。 |
| 可解释性与机制分析 | 7 | 从 **算法核心子空间、激活瓶颈、Koopman 谱、回路发现** 等多个视角，剖析 Transformer、Mamba、Large Reasoning Model 等的大模型内部结构。 |
| 隐私与差分隐私 | 5 | **稀疏权重编辑、条件敏感梯度裁剪、层级风险感知 DP‑SGD、隐私异构联邦学习** 等方案在保证隐私预算的前提下提升模型效能。 |
| 多模态与视觉‑语言推理 | 4 | **几何感知基准（GeoPerceive）+ Translator‑Guided RL（GeoDPO）**、**翻译感知的 RL（RAIN‑Merging）**等，使 VLM 对几何、指令格式的处理更可靠。 |
| 理论分析与通用方法论 | 5 | **通用概括界、平坦方向 ODE 框架、数据效率几何先验（STP）** 等提供了新的数学视角，帮助解释模型缩放与泛化行为。 |

---

## 二、详细论文归纳

> 为便于阅读，按照 **技术主题** 组织，每篇论文均列出 **核心贡献、关键方法、实验任务/数据集、主要结果**（或实验发现）。

### 1. 大模型训练‑推理效率

| 编号 | 题目 | 核心贡献 & 方法 | 任务/数据 | 关键实验结果 |
|------|------|----------------|------------|--------------|
| **[1]** | **Reinforcement‑aware Knowledge Distillation for LLM Reasoning** | 提出 **RL‑aware Distillation (RLAD)**，利用 **Trust Region Ratio Distillation (TRRD)** 取代 KL 正则，实现在学生 rollout 上的优势感知、信任域约束的选择性模仿。 | 各类逻辑推理 & 数学基准（CoT） | RLAD 在所有基准上均显著超越离线蒸馏、标准 GRPO 与 KL‑KD，提升 2‑5% 绝对精度。 |
| **[30]** | **Accelerating LLM Pre‑Training through Flat‑Direction Dynamics Enhancement** | 将 **Mu​on / SOAP** 视为 **Riemannian ODE**，提出 **LITE**：在平坦方向上使用更大 Hessian 阻尼与学习率，以加速收敛。 | 多尺度 LLM（130M‑1.3B）在 C4、Pile 数据上 | LITE 在相同 compute 下收敛速度提升 30‑50%，在多种学习率调度下均保持更快的验证损失下降。 |
| **[18]** | **pQuant: Towards Effective Low‑Bit Language Models via Decoupled Linear Quantization‑Aware Training** | 将线性层拆分为 **1‑bit 主分支 + 高精度子分支**，并通过 **特征缩放** 强制敏感参数进入高精度分支；支持稀疏激活专家扩展。 | 各类 LLM（2‑bit→1‑bit）训练 | 在 sub‑2‑bit 设定下实现 **SOTA** 性能，保持 0.3% 以内的精度下降。 |
| **[26]** | **Compress the Easy, Explore the Hard: Difficulty‑Aware Entropy Regularization for Efficient LLM Reasoning** | 通过 **难度感知熵正则** 动态调整压缩强度：对易题目强压缩、对难题目保持探索空间；引入 **历史最短正确长度惩罚**。 | 6 大推理基准（CoT） | 在保持原模型准确率（误差 <0.5%）的前提下，平均 token 数下降 30‑40%；Pass@k 超过仅长度约束的基线 5‑12%。 |
| **[13]** | **Stable Adaptive Thinking via Advantage Shaping and Length‑Aware Gradient Regulation** | 两阶段：**Hybrid Fine‑Tuning** 建立思考/非思考混合初始化；随后 **Correctness‑Preserving Advantage Shaping (CPAS)** + **Length‑Aware Gradient Regulation (LAGR)** 解决思考长度异质性导致的优化不稳定。 | Qwen2.5‑1.5B/7B 推理基准 | 在大多数任务上提升 3‑4% 绝对精度，同时生成 token 长度减少约 40%。 |
| **[15]** | **S2O: Early Stopping for Sparse Attention via Online Permutation** | 通过 **在线置换 + 重要度驱动块加载**，实现 **高细粒度稀疏注意力**；加入 **块级早停规则** 在重要度阈值以下即停止计算。 | Llama‑3.1‑8B，128K 上下文 | 稀疏度相同情况下 MSE 提升 3.8×，Prefill 计算密度下降 3.3×，整体加速 7.5×（注意力）/3.8×（端到端）。 |
| **[68]** | **InnerQ: Hardware‑Aware Tuning‑Free Quantization of KV Cache for Large Language Models** | **组内量化** 对 KV‑Cache 进行硬件友好压缩，配合 **混合对称/非对称量化、关键窗口保留、预计算通道归一化**。 | Llama / Mistral 系列模型 | 与前沿 KV‑Cache 量化相比，平均 **1.3×** 速度提升，内存占用下降 55%，在 few‑shot 评估上略有提升。 |
| **[38]** | **Accelerating Local LLMs on Resource‑Constrained Edge Devices via Distributed Prompt Caching** | 跨设备 **Prompt 缓存** 与 **Bloom‑filter catalog** 过滤无效请求，实现 **TTFT 降 93%**、**TTLT 降 50%**（Gemma‑3‑270M 在 Raspberry Pi Zero 2W）。 | MMLU 评估集 | 仅 0.5% 性能下降，证明分布式缓存在边缘推理的可行性。 |
| **[56]** | **PRAC: Principal‑Random Subspace for LLM Activation Compression and Memory‑Efficient Training** | 将激活分解为 **主子空间（SVD）+ 随机子空间**，并给出 **无偏、方差最小** 的梯度估计公式。 | 多种 LLM 预训练/微调任务 | 在不影响精度的前提下，整体显存降低至 **36%**，训练收敛速度基本不变。 |
| **[57]** | **Learning Physical Operators using Neural Operators** | 将 PDE 拆分为 **operator‑splitting**，对非线性算子使用 **神经专家**，对线性算子使用固定卷积；再通过 **Neural ODE** 实现连续时间推理。 | Navier‑Stokes（不可压/可压） | 在新物理 regime 上的外推误差降低 30% 以上，参数量仅 0.8× 基线。 |
| **[24]** | **ContextRL: Enhancing MLLM's Knowledge Discovery Efficiency with Context‑Augmented RL** | 为 **RLVR** 引入 **全局参考解上下文**（提升 Identifiability）和 **多轮错误报告**（提升 Reachability）。 | 11 个感知 & 推理基准 | Qwen3‑VL‑8B 的表现匹配 32B 规模模型，RL 效率提升 2‑3 倍，显著抑制 reward hacking。 |
| **[46]** | **CeRA: Overcoming the Linear Ceiling of Low‑Rank Adaptation via Capacity Expansion** | 在 LoRA 之上并行 **SiLU‑gate + Dropout**，形成 **非线性容量扩展**；在 MATH 数据集上以 **rank‑64** 超越 **rank‑512 LoRA**。 | GSM8K、MATH 推理 | Pass@1 达 16.36%（比 LoRA‑512 的 15.72% 高），参数仅 1/8。 |
| **[51]** | **Exploratory Memory‑Augmented LLM Agent via Hybrid On‑ and Off‑Policy Optimization (EMPO²)** | 结合 **记忆‑增强探索** 与 **混合 on‑policy/off‑policy 更新**，在 **ScienceWorld** 与 **WebShop** 上显著提升探索能力。 | 交互式 agent 任务 | 对比 GRPO，ScienceWorld 成绩提升 128.6%，WebShop 提升 11.3%。 |
| **[58]** | **Regularized Online RLHF with Generalized Bilinear Preferences** | 将 **Generalized Bilinear Preference Model (GBPM)** 引入 **online RLHF**，提供 **两种 regret‑optimal 算法**（Greedy Sampling、Explore‑Then‑Commit）并给出 **poly‑free regret** 证明。 | 任意强化学习任务的偏好学习 | 在高维低秩偏好下实现 **log‑T** 级别 regret，首次提供理论可行的在线 RLHF 方案。 |
| **[33]** | **Interpreting and Steering State‑Space Models via Activation Subspace Bottlenecks** | 在 **Mamba 系列 SSM** 中定位 **激活子空间瓶颈**，通过 **标量乘法** 在推理时进行 **test‑time steering**。 | 7 种 SSM + 6 项基准 | 平均提升 8.27% 性能，无需任务
