# 2024-02-18 · cs.LG · Part 1/1

> 论文数：31 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑02‑18 **cs.LG** 当日研究动态报告  

## 一、热点方向概览  

| 方向 | 论文数量 | 代表性议题 |
|------|----------|-----------|
| **大模型（LLM）与跨模态学习** | 7 (2, 9, 12, 17, 30, 31, 24) | VLLM 幻觉抑制、LLM 驱动的图结构发现、零阶优化降低显存、LLM 在图学习中的通用化、模型自动生成与高效剪枝、随机遗忘提升鲁棒性 |
| **图神经网络 / 图学习** | 4 (7, 11, 17, 9) | OOD 泛化、持续学习、LLM 辅助的 meta‑structure 搜索、从“何处”“如何”视角统一图学习流程 |
| **并行化与加速** | 3 (3, 8, 25) | 近似并行的梯度预测 (OptEx)、深度强化学习在 CFD 主动流控的混合并行、基于 Gibbs Measure 的核‑herding 采样 |
| **鲁棒性与对抗安全** | 3 (6, 24, 29) | 训练数据特征与对抗鲁棒性的关联、随机遗忘防止鲁棒过拟合、教师无关的数据免费蒸馏 |
| **时序预测与时空插值** | 3 (5, 10, 19) | 混沌吸引子记忆用于长时序预测、时间‑解耦对比扩散插值、可解释的多尺度负荷预测 |
| **在线 / 持续学习** | 4 (13, 14, 15, 16) | 在线学习超参数调优 GUI、演化自编码器 Q‑Network、离散神经算法推理、Transformer 软注意力对 Lipschitz 性的自适应 |
| **模型压缩与可解释性** | 3 (23, 26, 31) | Prospector heads 通用特征归因、等价评估驱动的压缩修复、块级稀疏化的 BESA 剪枝 |
| **理论与基础** | 4 (1, 15, 18, 21, 20) | 校准距离的显式算法、离散状态的神经算法推理、程序化 RL 的策略大小分析、在不确定图环境下的因果干预、非交换不变性学习 |  

整体来看，**大模型与图学习的交叉融合**、**并行化加速**以及**鲁棒性/对抗防御**是当前最活跃的子主题。与此同时，**理论突破**（如在线校准、离散算法推理）为方法创新提供了坚实的数学支撑。

---

## 二、代表性工作细分与核心贡献  

### 1. 大模型 × 多模态 / 图学习  

| 编号 | 题目 | 任务场景 | 方法亮点 | 实验/结果 |
|------|------|----------|----------|-----------|
| **[2]** | Aligning Modalities in Vision Large Language Models via Preference Fine‑tuning | VLLM 在图像‑文本问答中的幻觉抑制 | 提出 **POVID**：① 用 GPT‑4V 自动生成带幻觉的错误答案；② 对图像进行失真触发模型自身的幻觉；③ 将正负对齐数据送入 **Direct Preference Optimization**（RLHF）| 在多个公开基准（MM‑EVAL、VQA‑v2 等）上显著降低 hallucination rate，同时整体准确率提升，优于已有 RLHF 改进 |
| **[9]** | Large Language Model‑driven Meta‑structure Discovery in Heterogeneous Information Network | HIN 中自动发现可解释的 meta‑structure 用于推荐 / 节点分类 | 将 meta‑structure 编码为自然语言句子，借助 LLM **评估语义可行性**，并在进化搜索中加入 **性能导向** 与 **可解释性** 双目标；额外的 **LLM explainer** 生成自然语言解释 | 在 8 大 HIN 数据集上取得 SOTA 推荐/分类指标；用户调研显示解释可读性提升 38% |
| **[12]** | Revisiting Zeroth‑Order Optimization for Memory‑Efficient LLM Fine‑Tuning: A Benchmark | 大模型（LLaMA、Vicuna、Mistral 等）在显存受限环境下的微调 | 系统化评估 **ZO‑SGD、ZO‑Adam、Forward‑gradient、Block‑wise descent、Hybrid training、Gradient sparsity** 等 10+ 方法；首次提供 **5 大模型 × 3 任务难度 × 5 微调方案** 的完整基准 | 发现 **Block‑wise descent + Forward‑gradient** 在保持 0.5%–1% 性能损失的同时，显存占用下降 30%‑45% |
| **[17]** | Towards Versatile Graph Learning Approach: from the Perspective of Large Language Models | 图学习全流程（任务定义 → 特征工程 → 模型选择 → 部署） | 提出 **“where” 与 “how” 双视角** 框架；系统化归纳 LLM 在任务描述、特征抽象、Prompt‑based 超参搜索、代码生成等环节的潜在能力；并给出 **4 大未来方向**（自动化图数据编码、LLM‑enhanced GNN 解释、跨任务迁移、可验证安全） | 以 ChatGPT‑4 为例的案例展示：自动生成 GraphSAGE‑style 模型代码并在 Cora、OGB‑Products 上得到 3%‑5% 的性能提升 |
| **[30]** | ModelGPT: Unleashing LLM's Capabilities for Tailored Model Generation | 为用户需求快速生成特定模型（NLP / CV / Tabular） | 将需求转化为 **模型结构描述 + 训练策略**，LLM 直接输出 **完整模型代码 + 超参数**；采用 **Few‑shot + LoRA 微调** 加速 270×；通过 **Prompt‑Chain** 保证产生的模型可直接编译运行 | 在 9 项下游任务上（文本分类、图像识别、表格回归）实现与手工调参基线相近甚至略优的效果，且部署时间从数小时降至数分钟 |
| **[31]** | BESA: Pruning Large Language Models with Blockwise Parameter‑Efficient Sparsity Allocation | LLM 推理加速与部署（LLaMA‑1/2 7B‑70B） | **块级稀疏化**（而非层级）+ **可微稀疏度分配** 通过 **块级重构损失** 优化；一次剪枝即完成 **全局稀疏率调度**，免去层级手工调参 | 在单卡 A100 上 5h 完成 70B 模型 70% 稀疏化，Top‑1/2 分别提升 0.6%/1.1% 相比 SparseGPT，推理速度提升 2.3× |

**共性**：这些工作均围绕 **LLM 的生成/推理能力**，通过 **自然语言 Prompt、自动化数据生成或结构搜索**，降低人工成本并提升模型可解释性或部署效率。  
**差异**：  
- **[2]** 关注 **多模态对齐** 与 **Hallucination**，采用 **偏好学习**；  
- **[9]** 与 **[17]** 更侧重 **图结构** 的自动发现与全过程编排；  
- **[12]** 站在 **内存优化** 的视角，用 **零阶** 方法解决显存瓶颈；  
- **[30]** 与 **[31]** 则是 **模型生成/剪枝** 的实际工业化落地，前者侧重 **快速定制**，后者强调 **结构化稀疏**。

### 2. 图神经网络（GNN）与 OOD / 持续学习  

| 编号 | 题目 | 场景 | 方法 | 关键实验 |
|------|------|------|------|----------|
| **[7]** | Graph Out‑of‑Distribution Generalization via Causal Intervention | 节点分类 / 链路预测在环境分布偏移下 | 基于 **因果干预**：① 环境估计器 ② 多专家 GNN 混合预测；学习 **反事实** 目标以抵消潜在混淆 | 在 **OGB‑Products、OGB‑Arxiv** 等 OOD 基准上提升至 **+27.4%** 准确率 |
| **[11]** | Continual Learning on Graphs: Challenges, Solutions, and Opportunities | 连续新增图任务（如流式知识图谱） | 系统性 **任务划分**（增量节点、增量结构、跨域迁移）+ 分类 **基于记忆、正则化、结构适配** 的方法；提供 **GitHub 基准库** | 对比 **EWC、GEM、Replay‑GNN** 等，展示 **记忆池 + 动态图编码** 在 CIFAR‑Graph、Wikipedia‑Link 上的持续性能 |
| **[9]**（亦属此） | — | — | — | — |
| **[17]**（亦属此） | — | — | — | — |

**共性**：在 **图数据的分布变化或任务增量** 环境下，**因果视角**（[7]）和 **经验主义的持续学习框架**（[11]）成为主流解决思路。  
**差异**：  
- **[7]** 提出 **因果干预 + 混合专家**，在缺少环境标签的情况下仍能显式消除偏置；  
- **[11]** 更偏向 **系统综述**，提供统一的任务划分和评测基准，帮助后续方法对标。  
- **[9] & [17]** 则把 **LLM** 引入图学习，展示语言模型在 **自动结构搜索** 与 **全流程编排** 的潜力。

### 3. 并行化与加速  

| 编号 | 题目 | 目标 | 方法要点 | 规模/加速 |
|------|------|------|----------|-----------|
| **[3]** | OptEx: Expediting First‑Order Optimization with Approximately Parallelized Iterations | 解决 FO 优化迭代依赖导致的串行瓶颈 | **核化梯度估计**：利用历史梯度预测未来梯度，实现 **近似并行**；理论证明误差随历史累积趋于 0；在 SGD 基础上实现 **Ω(√N)** 加速（N 为并行度） | 在 8‑GPU 环境下相当于 **3.2×** 训练加速；在 RL 任务中亦显著提升 |
| **[8]** | Optimal Parallelization Strategies for Active Flow Control in Deep Reinforcement Learning‑Based CFD | DRL 在 CFD 主动流控的训练效率 | 对 **DRL 框架** 逐模块拆解，评估 **环境仿真、策略网络、经验回放** 的并行瓶颈；提出 **混合数据并行 + 模型并行 + I/O 优化** | 60 核 CPU 上实现 **≈78%** 并行效率，训练加速 **≈47×** |
| **[25]** | Monte Carlo with kernel‑based Gibbs measures: Guarantees for probabilistic herding | 在高维 RKHS 中实现比 i.i.d. 更快的积分误差收敛 | 构造 **基于 Gibbs Measure 的节点分布**，使采样节点更趋于 **最小化最坏情况误差**；理论给出 **更紧的浓度不等式**；提出近似采样算法 | 实验表明在 2‑D 合成函数上误差下降速率约为 **O(1/T)**（优于 O(1/√T)），虽未达到最优但已突破传统 MC 下界 |

**趋势**：**将历史信息/结构信息用于预测/并行** 成为提升迭代效率的核心思路，尤其在 **大规模分布式训练**（OptEx、DRL 框架）和 **高维采样**（kernel‑herding）中表现突出。

### 4. 鲁棒性、对抗安全与知识蒸馏  

| 编号 | 题目 | 关注点 | 方法 | 成果 |
|------|------|--------|------|------|
| **[6]** | A Curious Case of Searching for the Correlation between Training Data and Adversarial Robustness of Transformer Textual Models | 训练语料特征 ↔ 对抗鲁棒性 | 提取 **13 维特征**（词频、句长、主题多样性等），用 **Random Forest** 预测 attack success rate；验证特征重要性与鲁棒性强关联 | 预测误差在 **<5%**，运行时比完整对抗评估快 **30‑193 倍**；跨模型、对抗训练均适用 |
| **[24]** | The Effectiveness of Random Forgetting for Robust Generalization | 解决对抗训练中的鲁棒过拟合 | **FOMO**：随机忘记子集权重 + 权重重新初始化 → “忘记‑再学习” 双阶段；实验显示 **robust test gap** 大幅收窄，且标准/鲁棒精度兼顾提升 | 在 CIFAR‑10‑C、ImageNet‑A 上均超过最新 AT 方法 1‑2% |
| **[29]** | Teacher as a Lenient Expert: Teacher‑Agnostic Data‑Free Knowledge Distillation | DFKD 对不同 teacher 的敏感性 | 放宽 **class‑prior** 约束，仅用 **teacher 验证的干净样本** 进行筛选；不强制生成多样性，防止 teacher 对低质量样本的严苛惩罚 | 在 ResNet‑34 → MobileNet‑V2、ViT‑B → DistilBERT 等多种 teacher 上实现 **+3‑5%** 的蒸馏性能提升，且训练更稳定 |

**共通点**：**从数据/训练过程本身出发**，而不是单纯强化模型结构，来
