# 2025-10-05 · cs.LG · Part 1/1

> 论文数：62 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑10‑05 cs.LG 研究动态报告**  
（共 62 篇稿件，涵盖图神经网络、Transformer 与注意力、扩散模型、强化学习、物理约束预测、隐私/公平/鲁棒性、模型压缩与高效推理、因果发现、联邦学习、评测基准以及理论尺度等多个前沿方向）

---

## 1. 热点方向概览

| 热点方向 | 论文数量（近似） | 核心关键词 | 代表性技术/理论 |
|---------|----------------|------------|----------------|
| **图结构学习 & Pooling** | 2 | 层次池化、跨簇连接、图重构 | ICEPool、Diffusion‑Assisted Distillation (DAD‑SGM) |
| **Transformer 与注意力效率/理论** | 9 | 线性‑时间注意力、位置嵌入、连续数学框架、低精度训练、量化、可解释性 | RACE、Exact Causal Attention、Wave‑PDE Nets、Position‑Only Linear Attention (POLA) 体系、Arithmetic‑Mean μP、Low‑precision FlashAttention analysis |
| **扩散模型（生成 & LLM）** | 6 | Diffusion LLM、后训练RL、机器忘记、性能对比、去噪扩散 | AGRPO、VDU、MLLMEraser、Beyond Next‑Token Characterization、Diffusion‑Assisted Distillation、Exact Causal Attention（用于计算加速） |
| **强化学习 / 推理** | 5 | 直接策略梯度、慢‑快优化、模型‑基规划、RLVR 边界 | Slow‑Fast Policy Optimization、Simple Policy Gradients for Diffusion LLM、Spatiotemporal Forecasting as Planning、RLVR 两阶段动态、PO‑MPC（KL‑regularized MBRL） |
| **物理/天气/时序预测（约束、主动学习）** | 9 | 4D‑Var、潜在空间约束、Fourier‑ODE、PhaseFormer、PAINET、FNO‑类、Neural ODE、Causal‑Sphere Hypergraph Transformer | Latent‑space 4D‑Var、Fourier ODE、PhaseFormer、PAINET、SFP、CSHT、FNO‑类、SSM‑CGM、Causal‑Sphere HT、Curriculum‑Driven Chaos Forecasting |
| **隐私、公平、可解释、鲁棒性** | 9 | 差分隐私、模糊学习、置信度估计、误差放大检测、权重低秩、未训练知识遗忘 | DP‑Multi‑class SVM、KOTARO、PatternKV、Spectral Alignment、DoRAN、FairAgent、Ambiguity Measure、Regression Fairness via Wasserstein, 低精度 Transformer 失稳分析 |
| **模型压缩、参数高效适配** | 5 | KAN 压缩、LoRA‑改进、超网络、低秩适配、核 SGD | PolyKAN、HyRA、DoRAN、Truncated Kernel SGD、Hypernetwork‑Driven LoRA |
| **因果结构学习 & 统计查询** | 4 | 隐变量因果、评分搜索、半自动测试、统计查询硬度 | BOSS‑FCI/GRaSP‑FCI、FCIT、Score‑Based Greedy Search (LGES)、Semiautomata SQ Hardness |
| **联邦学习、自适应系统** | 2 | 动力系统视角、动态学习率、动量调节 | Adaptive Federated Learning via Dynamical System Model、OptiFLIDS |
| **评测/基准、理论尺度** | 7 | 交叉熵分解、学习率尺度、经济任务基准、置信度线性探针、扩散 vs AR, … | Error‑Entropy Scaling Law、AM‑μP、GDPval、Linear Probe Uncertainty、RACE‑Attention scaling, … |
| **其他（少量）** | 5 | MIP 在线学习、航空气流、离子计量、量子神经元等 | Influence Branching、FoilDiff、Discretized QIF Neuron、Carbon‑Emission Attention, … |

> **总体趋势**：  
> 1. **高效推理** 与 **可解释性** 并重：大量工作在削减注意力的时间/空间复杂度（RACE、Exact Causal Attention、PatternKV、Wave‑PDE）或提供理论解释（Transformer 连续微分方程、位置嵌入 LRC/SRC、错误熵分解）。  
> 2. **扩散技术从生成到推理**：从 Diffusion‑LLM 的强化学习后训练（AGRPO）到模型忘记（VDU、MLLMEraser），再到对比 AR‑LLM 的性能特征（Beyond Next‑Token）。  
> 3. **物理约束与时序建模的深度融合**：利用 4D‑Var、Fourier ODE、PhaseFormer、PAINET、CSHT 等方法，把 **物理/几何先验** 直接嵌入学习目标，以提升长程预测、极端事件捕获以及多尺度一致性。  
> 4. **隐私与公平成为系统层面必选项**：DP‑SVM、KOTARO、DoRAN、FairAgent、PatternKV 等展示了在 **高效训练** 与 **合规/公平** 之间的平衡探索。  
> 5. **理论尺度**（学习率、交叉熵、因果复杂度）获得更细粒度的数学表述，为模型设计提供 **可量化的指引**。

---

## 2. 代表性工作详解

### 2.1 图神经网络与池化新范式  
| 论文 | 关键贡献 | 方法亮点 | 研究场景 |
|------|----------|----------|----------|
| **ICEPool**（[1]） | 在层次图池化中显式建模 **簇间连通性**，并提供可重建性理论证明 | 与任意基于 pooling 的 GNN 兼容；通过强化跨簇边的保留提升图级表征 | 图分类、化学分子属性预测等需要保持全局结构的任务 |
| **Diffusion‑Assisted Distillation (DAD‑SGM)**（[35]） | 使用 **去噪扩散模型** 作为教师助理，将 GNN 的自监督知识迁移至轻量 MLP | 解决 GNN→MLP 知识鸿沟，保留自监督的归纳偏置 | 大规模图嵌入、社交网络、推荐系统中的快速推理 |

> **共性**：均关注 **跨层/跨结构信息的完整保留**，区别在于 ICEPool 侧重 **结构层级抽象**，而 DAD‑SGM 则在 **知识蒸馏** 中利用 **扩散生成的中介**。

### 2.2 Transformer / 注意力的效率与理论突破  
| 论文 | 新方法 | 主要优势 | 实验/可推广性 |
|------|--------|----------|----------------|
| **RACE Attention**（[5]） | 使用 **Gaussian random projection + soft‑LSH** 替代 Softmax；时间/空间复杂度 **线性** | 在 4 M‑12 M token（GPU/CPU）规模上实现单层前向‑反向；对 64 K+ 长序列保持或超越基线 | 大模型长上下文预训练、文档级检索 |
| **Exact Causal Attention**（[59]） | **Strassen‑style** 矩阵乘法，专为 **上/下三角** 矩阵（因果遮挡）削减 10% 计算 | 适用于 **计算受限** 场景，补足 FlashAttention 的 FLOPs 限制 | 计算密集型推理、边缘部署 |
| **Wave‑PDE Nets**（[40]） | 将 **二阶波动方程** 作为层结构，使用 **FFT‑based 对称谱求解**（O(n log n)） | 兼具 **全局信息传播** 与 **物理可解释**；在语言/视觉基准上匹配或超越 Transformer，显著降低时空开销 | 替代注意力的通用神经块，特别适用于 **长序列** 与 **稀疏交互** |
| **Position‑Only Linear Attention (POLA) 分析**（[22]） | 提出 **Linear Representation Complexity (LRC)** 与 **Sequential Representation Complexity (SRC)**，阐明 **位置嵌入** 对 **长度泛化** 的限制 | 理论解释为何传统 PE 不扩大计算能力，但可 **结构化** 计算；提出 **Scale Hint** 与学习型 PE 方案 | 为长序列模型设计提供 **可度量的指引** |
| **Arithmetic‑Mean μP (AM‑μP)**（[45]） | 对 **CNN/ResNet** 提出 **网络宽度‑深度统一学习率标度**（η∝L⁻³ᐟ²） | 解决残差/卷积网络在 **深度扩展** 时的学习率失衡，支持 **零-shot** 学习率迁移 | 大规模视觉模型训练、迁移学习 |
| **Low‑precision Transformer Training Failure Analysis**（[31]） | 阐明 **FlashAttention** 在低位宽下因 **相似低秩表示 + 偏置舍入** 产生的梯度爆炸机制；提供 **微小改动** 解决方案 | 为 **FP16/ BF16** 训练提供 **可实装的修正**，兼容现有硬件优化 | 低精度大模型预训练、资源受限环境 |

> **整体共性**：所有工作均围绕 **“如何在保持或提升模型表现的前提下，大幅削减计算/存储成本”** 这一核心问题展开，分别从 **核算算法、结构替代、理论上界、学习率标度** 四个层面提供创新。

### 2.3 扩散模型的前沿探索  
| 论文 | 目标 | 关键技术 | 任务 |
|------|------|----------|------|
| **AGRPO**（[6]） | 为 **Diffusion LLM** 开发 **策略梯度** 训练框架 | 基于 **多步马尔可夫** 的 denoising 步骤进行 **局部目标** 优化 | 数学推理（GSM8K、MATH、Countdown、Sudoku） |
| **VDU (Variational Diffusion Unlearning)**（[11]） | 在 **数据受限** 环境下实现 **类/特征忘记** | **变分推断** + **塑性诱导 / 稳定正则** 双目标 | 从 DDPM、Stable Diffusion 中删除不良类/特征 |
| **MLLMEraser**（[32]） | **Test‑time** 对 **多模态 LLM** 进行 **无参数更新的忘记** | **激活 steering** + **输入感知掩码**，对图文对进行 **对抗扰动** | LLaVA‑1.5、Qwen‑2.5‑VL 的隐私/有害内容擦除 |
| **Beyond Next‑Token Prediction**（[26]） | 系统性比较 **Diffusion LM** 与 **Autoregressive LM** 的 **算力/并行** 与 **长上下文** 性能 | **算术强度** 分析、**块式解码**、**批量推理** 对比 | 生成式任务、代码/文档生成 |

> **趋势**：扩散模型正从 **生成“前端”** 向 **推理/后训练** 与 **合规/安全控制** 迁移，且 **策略梯度**、**变分未学习** 等强化学习/贝叶斯工具成为关键。

### 2.4 强化学习驱动的推理与规划  
| 论文 | 设计思路 | 关键创新 | 实验表现 |
|------|----------|----------|----------|
| **Slow‑Fast Policy Optimization (SFPO)**（[13]） | 将 **快速内部轨迹** 与 **慢速全局校正** 分离，加入 **重新定位（reposition）** 防止偏离分布 | 与 **GRPO** 相比，提升 **2.8 分**、 **5 倍** 减少 roll‑out 需求 | 多数学推理基准 |
| **Simple Policy Gradients for Diffusion LLM (AGRPO)**（[6]） | 针对 **dLLM** 单步去噪，提出 **Amortized Group Relative Policy Optimization** | 在数学推理数据集上实现 **+9.9%~+69.7%** 增益 | GSM8K、MATH、Countdown、Sudoku |
| **Spatiotemporal Forecasting as Planning (SFP)**（[7]） | 将 **时空预测** 看作 **模型‑基 RL**，使用 **生成式世界模型** + **束搜索** 以非可微指标为奖励 | 自监督生成的伪标签推动 **极端事件** 捕获 | 气象/交通等高维物理预测 |
| **RLVR 思考边界两阶段模型**（[9]） | 理论化 **利用‑探索** 两阶段概率质量动态解释 **RLVR** 对 **推理能力** 的收缩/扩张 | 提出 **相对负梯度** 的长期训练策略 | 大语言模型推理实验 |
| **PO‑MPC (KL‑regularized MBRL)**（[38]） | 将 **MPPI** 规划分布作为 **先验** 融入 **策略优化**，统一先前的 KL‑正则化方法 | 通过 **KL‑trade‑off** 探索更灵活的政策更新 | 连续控制基准显著提升 |

> **共性**：强调 **局部（step‑wise）** 与 **全局（plan‑wise）** 的 **层次梯度** 设计，以 **降低噪声**、**加速收敛**，并对 **非可微指标**（如极端异常）提供 **规划式奖励**。

### 2.5 物理约束与时序预测的深度模型  
| 论文 | 物理/约束机制 | 所属框架 | 显著效果 |
|------|----------------|
