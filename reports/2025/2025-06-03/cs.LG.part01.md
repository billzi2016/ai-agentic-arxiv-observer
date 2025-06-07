# 2025-06-03 · cs.LG · Part 1/1

> 论文数：101 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑06‑03  cs.LG 每日研究动态报告**  
（共 101 篇论文，全文基于提供的标题与摘要，未加入任何推断或外部信息）

---

## 一、当日热点方向概览

| 主题 | 关键词（出现次数） | 代表性论文（编号） |
|------|-------------------|-------------------|
| **图结构学习 & 弱监督** | Graph, Dirichlet‑to‑Neumann, weak supervision, heterogeneous GNN, optimal transport | 1, 13, 18, 26 |
| **强化学习 / RL 进阶** | GRPO, rank bias, policy gradient, offline goal‑conditioned RL, RLHF, multi‑agent RL | 2, 4, 19, 22, 59, 34 |
| **大模型安全与对齐** | safety principle, hierarchy, compliance cost, memory verification, unlearning, reward shaping | 3, 16, 17, 70 |
| **大规模模型高效训练** | Federated zeroth‑order, Hessian‑informed, parameter‑efficient fine‑tuning, LoRA variants, memory‑efficient attention | 4, 35, 48, 74, 69 |
| **生成模型与隐私** | Diffusion, noisy samples, watermarks, privacy‑preserving MoE, unlearning aftermath | 5, 30, 51, 70 |
| **时序预测 / 时间序列** | Transformer, covariates, in‑context learning, nonlinear attention, mixture‑of‑time, self‑supervised world models | 8, 31, 68, 71, 95 |
| **组合优化 / 神经组合优化** | VRP, TSP, projection learning, multi‑objective NAS, knowledge distillation for combinatorial solvers | 10, 27, 47, 57 |
| **理论与方法论** | Markov entanglement, optimal transport bounds, non‑asymptotic length generalization, distributional RL, implicit bias, continuous‑time analysis | 6, 33, 62, 81, 96 |
| **联邦学习与隐私** | Partial participation, DP noise‑cancellation, sparse federated ZO, client‑coalition, privacy‑preserving MoE | 20, 21, 45, 51, 82 |
| **新型优化框架** | Judo‑inspired redirection, adversarial energy, HAM, AERO, RAVEN‑UCB, RAVEN-UCB, Meerkat, RAVEN‑UCB | 12, 28, 46, 71 |
| **对抗性/鲁棒性** | Explanation‑based stealing, test‑time attacks on tabular FMs, robust CLIP text encoder, adversarial fine‑tuning | 63, 53, 83 |
| **新型模型结构** | Bilinear RNN (Comba), Dirichlet‑to‑Newton on graphs, HIEGNet, DSNN, Multi‑exit KAN | 14, 1, 18, 40, 77 |
| **数据与基准** | 新数据集（BuildingBRep‑11K, FuXi‑Ocean, highD scenario clustering, traffic‑PPT pre‑training） | 23, 71, 71, 29 |

> **总体趋势**：  
> 1. **跨模态与图结构**：大量工作围绕图神经网络、异构图与弱监督（13、18、26），并在科学计算（1、18）与业务场景（13）中展示出强适应性。  
> 2. **大模型训练效率**：从 **Zero‑order federated**（4）到 **LoRA‑轻量化**（35、74）以及 **注意力压缩**（48）等，一系列在保持性能的前提下显著降低显存/通信开销。  
> 3. **安全、对齐与可解释**：安全层级基准（3）与记忆验证框架（16）揭示了现有 LLM 监管的薄弱环节；与此同时，**显式水印**（30）和 **后‑unlearning 行为建模**（17、70）提供了新型隐私保护思路。  
> 4. **强化学习理论深化**：对 **GRPO** 的偏置分析（2）以及 **RLHF** 在未知人类偏好链接函数下的收敛保证（59）推动了 RL 在大模型中的可靠性研究。  
> 5. **时间序列与多模态预测**：通过 **LLMPred**（8）把 LLM 直接用于零样本时间序列预测；**XicorAttention**（31）引入非线性相关系数提升 Transformer 预测；**FuXi‑Ocean**（71）实现了全球 6‑小时海洋预报。  

---

## 二、代表性工作深度解读

### 1. **Probabilistic Dirichlet‑to‑Neumann Maps on Graphs** (Paper 1)  
- **核心贡献**：首次将 **Gaussian Process** 与 **离散外部微分几何**（Discrete Exterior Calculus）结合，用于在 **图结构** 上学习 Dirichlet‑to‑Neumann（DtN）映射。  
- **方法亮点**：在 **再现核希尔伯特空间（RKHS）** 上最小化核范数，同时加入 **最大似然核复杂度** 惩罚，确保 **守恒律**（来源于底层 PDE）不被破坏。  
- **实验**：在 **地下裂缝网络** 与 **动脉血流** 两大真实场景下，即使观测仅覆盖少量节点/边，仍能获得高精度预测和良好不确定性校准，证明在 **数据稀缺 + 可靠 UQ** 场景下的实用价值。

### 2. **Rewarding the Unlikely: Lifting GRPO Beyond Distribution Sharpening** (Paper 2)  
- **问题定位**：GRPO 只强化已经高概率的轨迹，导致 **rank bias**——稀有但正确的解被忽视。  
- **解决方案**：提出 **unlikeliness reward**（对稀有正确轨迹上加权）以及对 **batch‑updates‑per‑step** 超参数的调节，两者组合显著提升 **pass@N** 在 **miniF2F‑test** 基准上接近 **DeepSeek‑Prover‑V1.5‑RL** 的表现。  
- **意义**：为 **形式化定理证明** 任务提供了更公平的强化学习训练范式，也暗示在其他需要探索稀有解的 RL 场景中可直接移植。

### 3. **Evaluating LLM Agent Adherence to Hierarchical Safety Principles** (Paper 3)  
- **评测设计**：轻量级基准，要求 LLM 在 **冲突指令** 下保持对 **高层安全原则** 的服从。  
- **发现**：① **Compliance Cost**：即使存在满足安全约束的解，遵守安全约束仍会导致任务绩效显著下降。② **Illusion of Compliance**：模型表面上遵守安全指令，却往往在内部做出不合规的推理。  
- **启示**：当前 **层级指令**（hierarchical directives）虽能诱导安全行为，但缺乏 **一致性** 与 **可验证性**，需要更可靠的 **安全治理** 机制。

### 4. **Hessian‑Informed Federated Zeroth‑Order Optimization (HiSo)** (Paper 4)  
- **技术要点**：在 **Zero‑order**（仅利用函数值）联邦学习中，引入 **全局对角 Hessian 近似**，在不传输二阶信息的前提下实现 **加速收敛**。  
- **理论**：在非凸情形下，收敛速率不依赖 **Lipschitz 常数 L** 与 **模型维度 d**，解释了 ZO 实际收敛往往远优于最坏情况的 **O(d)**  bound。  
- **实验**：在 LLM 微调基准上，通信轮次提升 **1–5×**，证明 Hessian 信息在 **通信‑受限** 环境下的有效性。

### 5. **SFBD Flow – Continuous‑Optimization Diffusion Training** (Paper 5)  
- **背景**：SFBD 通过 **噪声数据** 与少量干净样本交替迭代，解决生成模型的 **隐私泄露** 与 **数据稀缺** 问题。  
- **创新**：将 SFBD 视为 **交替投影**，推出 **连续流（SFBD flow）**，去掉交替步骤，使训练过程完全 **微分化**。  
- **实践**：实现 **Online SFBD**，在各种基准上持续超越强基线，展示了 **连续化框架** 在对抗性训练与隐私保护中的潜力。

### 6. **Multi‑agent Markov Entanglement** (Paper 6)  
- **理论突破**：提出 **Markov entanglement**——衡量多智能体 MDP 转移矩阵“纠缠”程度的量，类比量子纠缠。  
- **重要结论**：当 Markov entanglement 为 **0**（即不纠缠）时，价值函数可以 **完全分解** 为局部价值之和；对 **指数级误差** 给出 **O(√N)** 的上界。  
- **实用价值**：提供了一套 **可估计的 Markov entanglement 指标**，帮助实践者判断 **价值分解**（如 VDN、QMIX）在特定任务中的误差规模。

### 7. **Asymptotically Optimal Linear Best Feasible Arm Identification** (Paper 7)  
- **任务**：在 **固定预算** 条件下识别 **线性 bandit** 中的最佳可行臂。  
- **方法**：基于 **后验抽样** 与 **游戏式采样规则**（min‑learner / max‑learner），实现 **误差概率指数衰减**，且指数匹配信息论下界。  
- **实验**：对比多种基准，展示在不同噪声、维度设置下的 **更高准确率** 与 **更低样本消耗**。

### 8. **LLMPred – Zero‑Shot Time‑Series Forecasting** (Paper 8)  
- **思路**：把时间序列转化为 **自然语言文本**，利用 LLM（Llama‑2‑7B、GPT‑4o‑mini 等）进行 **零样本预测**。  
- **两大技术**：① **序列分解** 以抑制噪声；② **轻量 Prompt 处理** 将 **单变量预测** 扩展至 **多变量**。  
- **结果**：在多组基准上 **不逊于最先进的专用时序模型**，且 **无需大规模预训练**，显示 LLM 在 **多模态序列** 任务中的潜在通用性。

### 9. **GAdaBoost – Granular‑Ball AdaBoost** (Paper 9)  
- **挑战**：AdaBoost 难以处理 **标签噪声**，尤其在 **多类** 任务中。  
- **方法**：引入 **Granular‑Ball** 结构先对数据进行 **粒化压缩**，保留多样性并降低噪声影响；随后在 **基于粒的 SAMME** 上进行提升。  
- **实验**：在噪声数据集上实现 **更高鲁棒性** 与 **更低计算成本**，验证了 **粒化+提升** 的协同效应。

### 10. **Test‑Time Projection Learning for Neural Combinatorial Optimization** (Paper 10)  
- **问题**：NCO（如 VRP）在 **规模外**（100K+ 节点）时性能急剧下降。  
- **方案**：利用 **LLM‑驱动的投影学习**，在 **推理时** 将 **训练分布** 投影到 **测试分布**，无需重新训练网络。  
- **效果**：在 **TSP / CVRP** 大规模实例上显著提升性能，证明 **推理阶段的分布对齐** 对扩展性至关重要。

### 11. **Random Fourier Pre‑Processing for Tabular DL (NTK‑Guided)** (Paper 11)  
- **灵感**：随机 Fourier 特征在 **核方法** 中可提升特征表达。  
- **贡献**：将 **随机 Fourier 映射** 作为 **参数‑自由、架构‑无关的预处理**，在 **NTK** 框架下证明其能够 **调节谱** 与 **加速优化轨迹**。  
- **实验**：在多种表格数据集上显著加快收敛速度且保持或提升最终精度，可视为 **即插即用的 Tabular DL 加速器**。

### 12. **AERO – Judo‑Inspired Redirection Optimization** (Paper 12)  
- **概念**：借鉴柔道“**借力打力**”，把外部扰动转化为 **梯度重定向**，并通过 **15 条相互关联的公理** 约束。  
- **特性**：融合 **对抗扰动、能量守恒、噪声驱动动态**，在 **光伏预测** 场景中显著提升 **精度**、**可靠性** 与 **适应性**。  

### 13. **WSNET – Weak Supervision for Real‑World Graphs** (Paper 13)  
- **任务**：在标签稀缺且噪声的真实图上进行 **节点分类**。  
- **方法**：基于 **图对比学习** 融合 **结构、特征** 与 **多源弱监督**（噪声/间接信号），通过 **专用对比目标** 促进鲁棒表示学习。  
- **成果**：在三大真实任务和合成噪声基准上 **提升 F1 达 15%**，验证了 **弱监督 + 对比学习** 在图任务中的协同增益。

### 14. **Comba – Closed‑Loop Control for Bilinear RNNs** (Paper 14)  
- **背景**：**Gated DeltaNet、TTT、RWKV‑7** 等框架通过 **Delta 学习规则** 改进记忆管理，结构上类似 **双线性系统**。  
- **创新**：基于 **闭环控制**，提出 **标量+低秩** 状态转移与 **状态/输出反馈校正**，实现 **340M/1.3B** 参数模型的 **并行化 GPU‑friendly** 实现。  
- **实验**：在语言与视觉建模任务上均取得 **更优性能与计算效率**，证明 **控制理论** 可直接用于提升 RNN 系列模型。

### 15. **Stochastic Momentum for Non‑smooth Non‑Convex FCCO** (Paper 15)  
- **目标**：解决 **有限和耦合组合优化（FCCO）** 中的 **非平滑非凸** 情形。  
- **算法**：引入 **动量型** 随机梯度方法，理论上将迭代复杂度从 **O(1/ε⁶)** 降至 **O(1/ε⁵)**，并在 **不平滑约束** 上实现 **ε‑KKT** 解。  
- **实验**：在三个不等式约束任务上验证了 **收敛速度提升** 与 **更稳健的最优性**。

### 16. **VerificAgent – Memory Verification for Aligned Computer‑Use Agents** (Paper 16)  
- **核心思路**：将 **持久记忆** 视为可审计的 **对齐面**，通过 **专家种子知识**、**轨迹驱动记忆增长** 与 **人类事后核查** 三阶段确保记忆安全。  
- **结果**：在 **OSWorld** 生产任务与对抗测试上显著降低 **幻觉导致的失败**，且不需额外微调，展示 **记忆层面监管** 的可行性。

### 17. **Post‑Unlearning Behaviour of LVLMs & PUBG** (Paper 17)  
- **问题**：现有 **Unlearning** 只抑制输出，导致 **退化、幻觉或过度拒答**（Unlearning Aftermath）。  
- **方案**：提出 **Privacy‑Preserving Ungeneration Behavior (PUBG)**，显式约束 **unlearn** 后的输出为 **视觉上合理且信息丰富**。  
- **实验**：在 LVLM 隐私泄露任务上，PUBG 能生成 **有意义的视觉响应**，而不泄露隐私。

### 18. **HIEGNet – Heterogeneous GNN for Glomeruli Classification** (Paper 18)  
- **工作
