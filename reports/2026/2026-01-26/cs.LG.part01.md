# 2026-01-26 · cs.LG · Part 1/1

> 论文数：94 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑01‑26  cs.LG（机器学习）当日研究动态报告**  
（共 94 篇论文，按主题分组并逐篇概述核心贡献，兼顾非专业读者的科普解释）

---

## 1.  稀疏、几何驱动与新型网络结构

| 论文 | 关键创新 | 任务/实验 | 结果亮点 |
|------|----------|-----------|----------|
| **Resonant Sparse Geometry Networks (RSGN)** | 脑启发的**稀疏层级连接**：节点嵌入超曲面（hyperbolic space），连接强度随测地距离衰减，实现 **输入‑依赖的稀疏图**；双时间尺度：快速可微激活传播 + 慢速 Hebbian 结构学习。 | 长程依赖序列任务、层级分类 | 长程依赖任务 96.5% 正确率，参数仅 15× 少于 Transformer；层级分类 23.8%（>5% 随机基线）使用 41k 参数，仅 1/10 Transformer 参数量。 |
| **Superlinear Multi‑Step Attention** | 将自注意力重新表述为 **N 步搜索**，复杂度从 O(n²) 降至 O(n^{1+1/N})；提供随机访问（无 token 被结构性排除）。 | N=2 实例实现，对 256K 长序列的 Needle‑In‑A‑Haystack 任务 | 计算吞吐 1M‑10M 长度下 80–114 token/s；在长上下文检索任务上保持竞争性能。 |
| **LatentMoE** | 从 **硬件‑软件协同视角** 重新审视 Mixture‑of‑Experts；提出 *latent routing* 使专家选择与 token 表示解耦，显著提升 **accuracy / FLOP** 与 **accuracy / 参数** 比率。 | 规模至 95B 参数、1T token 训练；用于 Nemotron‑3 系列模型 | 在同等 FLOP 下比标准 MoE 提升 1.2–1.5% 准确率；已被 Nvidia 商业模型采纳。 |
| **LipNeXt** | 首个 **无约束、无卷积的 1‑Lipschitz 网络**：采用正交流形优化 + Spatial Shift Module，保持严格的 Lipschitz 常数同时实现大规模表达。 | CIFAR‑10/100、Tiny‑ImageNet、ImageNet（1‑2B 参数） | 在 ImageNet ε=1 条件下 Certified Robust Accuracy 提升最高 8%，且训练稳定、低精度友好。 |
| **HeterCSI** | 对 **无线信道状态信息 (CSI)** 的异构尺度/场景进行 **通道自适应预训练**：梯度分析 → 零填充最小化 + 双遮罩 (double‑masking) 机制。 | 12 大 CSI 数据集，零射线 (zero‑shot) 评估 | NMSE 相比 WiFo 基准提升 4‑7 dB；训练时延下降 53%，跨场景泛化提升 1.53 dB。 |
| **A Dynamic Framework for Grid Adaptation in Kolmogorov‑Arnold Networks** | 将 KAN 的节点网格划分视作 **密度估计任务**，使用基于曲率的 **Importance Density Functions** 动态决定 knot 布局。 | 合成函数拟合、Feynman 数据集子集、Helmholtz PDE | 相对误差分别下降 25.3%、9.4%、23.3%；显著优于仅依据输入密度的基线。 |
| **Geometry‑Free Conditional Diffusion for Inverse ECGI** | 使用 **条件扩散模型** 直接学习从体表电位到心表电位的 **概率映射**，不依赖患者特定网格。 | 实际 ECGI 数据集，与 CNN、LSTM、Transformer 对比 | 复原误差显著降低，展示扩散模型在医学逆问题上的潜力。 |

> **科普解读**：传统 Transformer 在序列长度上呈二次增长，导致算力飙升。上述工作通过**稀疏化（RSGN）**、**多步搜索（Superlinear Attention）**、或**几何约束（LipNeXt）**等手段，让网络只在“必要”位置进行计算，从而在保持或提升精度的同时大幅削减资源消耗。

---

## 2.  大模型效率、量化与裁剪

| 论文 | 主要方法 | 实验/应用 | 关键结果 |
|------|----------|----------|----------|
| **From LLMs to LRMs – Pruning for Reasoning‑Centric Models** | 系统比较 **深度裁剪（depth）**、**宽度裁剪（width）**、**动态裁剪** 在 **指令‑型** 与 **思考‑型** 两类模型上的差异。 | 17 项任务（分类、生成、推理） | 深度裁剪对分类优势；宽度裁剪对生成/推理更稳健；静态剪枝保留推理性能最佳。 |
| **FP8‑RL** | **FP8 W8A8** 低精度卷积 + KV‑cache FP8 量化 + 重要性采样校正（TIS/MIS） | LLM RL（RLHF）中 rollout 阶段，针对 Dense 与 MoE 模型 | 通过量化得到最高 44% rollout 吞吐提升，学习曲线与 BF16 基线无显著差异。 |
| **Is Finer Better? – Microscaling Formats** | 解析 **块级微缩 (microscaling) 量化** 在块尺寸过小导致误差增大的现象；提出 **UE5M3** 作为 block‑scale 的 **无符号 FP8** 方案。 | 多个公开 LLM（GPT‑NeoX、Llama‑2） | UE5M3 在保持精度的前提下消除全局尺度操作，显著简化硬件实现。 |
| **Gradient‑Regularized Natural Gradients (GRNG)** | 将 **梯度正则化** 融入 **自然梯度**：显式 (RENG) 与隐式 (RING) 版本；提供 **贝叶斯 Kalman** 近似免除 Fisher 矩阵求逆。 | 视觉（CIFAR‑10/100）与语言（GPT‑2）基准 | 收敛速度提升 1.3‑1.8×，泛化优于 SGD/AdamW 与 K‑FAC、Sophia。 |
| **Rank‑1 Approximation of Inverse Fisher for Natural Policy Gradients** | 用 **秩‑1 近似** 替代 Fisher 矩阵求逆，保留自然梯度的协方差特性。 | 多种 RL 环境（MuJoCo、Atari） | 与标准 Actor‑Critic、TRPO 相比取得更快收敛且计算成本仅为原来的 10%。 |
| **FP8‑RL 与 MoE 结合**（在 FP8‑RL 摘要中已有） | - | - | - |

> **科普**：LLM 规模已达百亿参数，直接使用 32‑bit 浮点数成本高昂。**FP8**、**微缩格式**、**稀疏专家路由 (MoE)** 等技术可在不显著牺牲性能的前提下，把显存与算力需求削减至原来的 1/10‑1/20。

---

## 3.  安全、隐私与对齐（Alignment / Alignment Evaluation）

| 论文 | 研究焦点 | 方法概览 | 实验亮点 |
|------|----------|----------|----------|
| **AttenMIA** | 基于 **自注意力** 的 **成员推断攻击（Membership Inference Attack）** | 使用多层注意力头特征 + 扰动分歧度量训练二分类攻击器 | 在 WikiMIA‑32 基准上 Llama‑2‑13B 获得 ROC‑AUC 0.996、TPR@1%FPR 87.9%。 |
| **TriPlay‑RL** | 三角色循环强化学习（攻击者/防御者/评估者）实现 **LLM 安全对齐** | 近零人工标注、迭代共进的 RL 框架 | 攻击成功率提升 20‑50%，防御安全提升 10‑30%（不损失推理能力）。 |
| **HalluGuard** | 将 **Hallucination Risk Bound** 理论化为 **数据‑驱动** 与 **推理‑驱动** 两类幻觉；提出基于 **NTK** 的统一检测分数。 | NTK‑based LLM 幻觉评分 | 在 10 大基准、11 种对比模型、9 种 LLM 上均取得 SOTA 检测性能。 |
| **Comparison requires valid measurement** | 评估 **AI Red‑Team** 中攻击成功率 (ASR) 的 **度量有效性**，提出社会科学测量理论与统计推断框架。 | 系统性概念与理论分析，举 jailbreak 示例说明 “苹果比橙子” 比较的危害。 | 为后续红队实验提供 **测量有效性** 指南，避免误导性结论。 |
| **What Do Learned Models Measure?** | 引入 **measurement stability** 概念，强调模型输出作为 **测量仪器** 时需检验跨分布一致性。 | 案例研究展示同等预测误差的模型在分布漂移时测量不稳定。 | 为科学实验、医疗等需要 **可靠测量** 的领域提供评价新维度。 |
| **PRECISE** | 结合少量人工标注与 LLM 评分，用 **Prediction‑Powered Inference** 纠正评估偏差。 | 仅 100 人工查询 + 10k LLM 预测即可估计 Precision@K | 方差显著降低，适用于低标注成本的检索评估。 |
| **Grounded Constitutional AI (GCAI)** | 用 **人类理由** 与 **价值观** 生成宪法（principle）集合，实现更具**公平性** 与 **可解释性** 的对齐。 | 扩展 ICAI，加入“reason‑guided” 生成；对比人类偏好实验 | 人类更倾向 GCAI 生成的宪法，认为更 **道德、连贯、包容**。 |
| **Safe RL via ADRC‑Lagrangian** | 将 **Active Disturbance Rejection Control** 融入 Lagrangian 约束，以降低安全违规的振荡。 | 统一框架兼容传统 PID/Lagrangian 方法 | 安全违规下降 74%，约束违反幅度下降 89%。 |
| **Verifiable Prefix Policy Optimization (VPPO)** | 基于 **过程奖励模型 (PRM)** 的 **精确错误惩罚**：仅在首次错误后施加惩罚，保留正确前缀的奖励。 | 多项推理基准 | 相比传统 sparse‑reward RL，Pass@1/Pass@K 提升 5‑12%。 |
| **TriTrust‑PBRL** | 多专家偏好学习时引入 **trust / ignore / flip** 参数，实现对 **对抗性** 标注的自动翻转。 | 四类任务（MetaWorld、DM‑Control） | 在存在恶意标注的情境下仍接近 oracle 表现，显著优于现有鲁棒 PBRL。 |

> **科普**：大模型在公开数据上“记忆”了大量信息，导致 **隐私泄露**（成员推断）和 **幻觉**（虚假信息）等风险。本周出现三大趋势：① **利用内部注意力信号**（AttenMIA）提升攻击与防御的细粒度；② **系统化安全对齐框架**（TriPlay‑RL、HalluGuard、VPPO）通过循环学习或细粒度奖励来降低有害生成；③ **度量理论**（Comparison requires valid measurement、What Do Learned Models Measure?）为评估安全性提供 **统计学根基**。

---

## 4.  持续学习与灾难性遗忘（Continual / Catastrophic Forgetting）

| 论文 | 关键思路 | 实验设置 | 成效 |
|------|----------|-----------|------|
| **Orthogonal Subspace Wake‑up (OSW)** | 先 **唤醒阶段** 通过少量 rehearsal 确定旧任务重要子空间；新任务参数更新 **正交** 于该子空间。 | 四任务序列（NLP 分类、代码生成等） | 在代码生成等 **结构化** 任务上保持 0% 退化；同时保持新任务学习率。 |
| **FGGM** | 使用 **对角 Fisher 信息** 动态生成二值 mask，保护关键参数不被更新。 | TRACE 基准、代码生成任务 | 对一般能力的保持提升 9.6%（相对 SFT），对代码生成提升 4.4% 以上。 |
| **Mechanistic Analysis of Catastrophic Forgetting** | 系统实验揭示 **梯度干扰**、**表示漂移**、**损失平坦化** 为三大根因；量化任务相似度与遗忘程度的关联（r=0.87）。 | 规模 109B‑400B 参数 LLM，任务序列 | 约 15‑23% attention heads 严重被破坏，底层层更脆弱。 |
| **Beyond Retention – Structural Safety in Continual LLMs** | 观察 ER（Experience Replay）在 **结构化** 任务（代码生成）产生负向迁移；提出 **OSW**（同上）作为解决方案。 | 同上 | 显示 ER 只能帮助“鲁棒、无结构”任务，对代码等结构化能力有害。 |
| **Self‑Distilled Reasoner (OPSD)** | 单模型 **自我蒸馏**：教师拥有“特权信息”（推理轨迹），学生仅见问题；在同一模型内部实现教师‑学生角色。 | 数学推理基准 | 与 RLHF、离线蒸馏相比，token 效率更高，准确率提升 2‑4%。 |
| **Just‑In‑Time RL (JitRL)** | **Training‑free** RL：在推理时使用非参数经验库即时估计优势并直接调节 logits（闭式解）。 | WebArena、Jericho 环境 | 超越基于微调的 WebRL，成本降低 >30×，且表现更佳。 |
| **PrefixRL** | 在硬样本上 **复用离线前缀**（成功的部分轨迹），只在其后执行 on‑policy RL，以提升硬问题的学习信号。 | 难题集合（数学、代码） | 达到
