# 2026-05-26 · cs.LG · Part 1/1

> 论文数：134 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑26 cs.LG 当日研究动态报告  
（共 134 篇论文，全部基于摘要信息，未进行任何推断）

---

## 1. 因果发现与时间序列建模  

| # | 论文标题 | 关键贡献与方法 | 实验或应用 |
|---|-----------|----------------|------------|
| 1 | **Function‑Valued Causal Influence in Nonlinear Time Series** | ① 指出传统因果发现只给出标量边分数，会把 **状态依赖的因果响应函数** 丢失。<br>② 对 **可加、可贡献分解** 的神经自回归模型（如 **Neural Additive Vector Autoregression**）给出 **函数‑valued** 因果定义。<br>③ 用 **Individual Conditional Expectation** 直接从训练好的模型中估计 **因果响应函数**。 | 在合成数据上展示同分数的边可呈现单调、阈值、饱和、符号翻转等多样函数形态；在 **民主发展** 实证案例中揭示了传统标量分数遗漏的 **制度‑特定** 因果结构。 |
| 44 | **Time Series Causal Discovery via Context‑Conditioned and Causality‑Augmented Pretraining (PTCD)** | ① 通过 **双尺度迭代注意力** 捕获窗口级因果；<br>② 引入 **高斯混合 + 上下文路由** 处理异构外生分布；<br>③ 采用 **synthetic‑intervention + causal‑mixup** 进行大规模 **预训练**，提升跨数据集的因果发现与根因定位能力。 | 在多个 OOD（分布外）真实时间序列上击败现有因果发现基线，尤其在根因定位任务上表现更稳健。 |
| 22 | **Distribution‑Aware Conformal Prediction (DCP)** | 将 **Monte‑Carlo dropout / deep ensembles / quantile regression** 与 **score‑agnostic conformal校准** 统一；采用 **数值反演** 求解预测区间；提出 **modified Winkler score** 衡量 **有效性 + 效率**。 | 在合成和真实时间序列上实现了 **自适应** 置信区间校准，显著提升了区间紧凑度且保持覆盖率。 |
| 45 | **Adversarial Training for Robust Coverage Network under Worst‑case Facility Losses** | 将 **最大覆盖选址** 与 **最坏情形干预** 双层结构转化为 **Dual‑Agent DRL**（位置 agent 与干预 agent）并使用 **Surrogate‑based Ensemble Inference** 让下层干预策略在上层决策中直接作为高保真近似。 | 在合成与真实设施选址数据上取得 **计算效率** 与 **解质量** 双提升，验证了对抗式双智能体学习的可行性。 |
| 46 | **Towards Generalization‑Oriented Models for Vehicle Routing Problems with Mixture‑of‑Experts** | 提出 **Residual Refined Expert (R2E)** 与 **Instance‑level Gating**；结合 **Dynamic Weight Adaptation** 在多分布训练中动态加权样本；实现跨分布的 **VRP** 泛化。 | 在合成与公开基准的 VRP 上，R2E‑IG 在 **in‑distribution** 与 **out‑of‑distribution** 场景均领先现有 DRL‑based 方法。 |
| 66 | **Convergence of Spectral Descent for Non‑smooth Optimization** | 对 **Spectral Descent (SD)** 与 **Truncated SD** 在 **非平滑凸** 环境下给出 **全局线性收敛**（在 L‑smooth、Lipschitz、Sharp 条件下）；在 **正则化** 变体中给出 **次线性** 收敛并将其与 **Frank‑Wolfe** 关联。 | 通过 **低秩矩阵恢复** 实验证明理论速率，进一步支撑 Muon/其变体在 **非平滑** 场景的收敛解释。 |
| 71 | **The Role of Causal Features in Strategic Classification for Robustness and Alignment** | 建立 **因果特征** 与 **策略分类** 的理论联系：在满足噪声有界假设时，因果分类在任意大规模适应后可保持 **最优错误率**；若不满足，则错误率分解为 **OOD 偏差** 与 **特征缺失项**。 | 在合成数据上验证了理论预测，展示了因果特征在 **长期激励对齐** 中的潜在优势。 |
| 134 | **Towards Continuous‑time Causal Foundation Models** | 对离散因果 PNN 进行 **连续时间** 推导，提出 **轨迹‑law 不变性** 作为连续化准则；实现 **细格积分 + 干预解耦** 的三层体系并在 **药代动力学** 与 **物理系统** 上验证。 | 实验显示 **细格积分** 明显优于 **朴素网格**，在非均匀观测间隔下保持轨迹一致性。 |

> **共性**：这些工作均围绕 **提升因果解释的时空分辨率**、**跨分布鲁棒性** 与 **预测不确定性校准** 展开，方法上从 **函数化因果响应**、**上下文条件预训练**、**分布感知的后验校准** 到 **双层对抗学习** 多角度展开，显示了因果发现正从 **标量评分** 向 **可解释函数**、**跨域泛化** 迁移的方向演进。

---

## 2. 强化学习、资源调度与对齐  

| # | 论文标题 | 关键贡献 |
|---|-----------|----------|
| 2 | **When Does Deep RL Beat Calibrated Baselines? A Benchmark Study on Adaptive Resource Control** | 构建 **RLScale‑Bench**（Kubernetes HPA 场景），对 6 种 DRL（PPO、DQN、A2C、SAC、TD3、DDPG）与 **精调规则基准** 进行 240 次实验。发现 **离散‑action DRL** 在约束违规上优于连续‑action；但 **基准校准** 是主要瓶颈，RL 只在极端突发流量上略胜一筹。 |
| 24 | **Focal Reward: Balanced Reinforcement Learning under Rubric‑Based Rewards** | 引入 **inverse reward projection** 估算每个 rubric 项的饱和度，随后依据 **饱和度自动重加权**，实现对多维评分的 **自适应平衡**。在 3 种模型尺度、6 个基准上均显著提升。 |
| 29 | **Spend Your Rollouts Where It Counts: Rollout Allocation for Group‑Based RL Post‑Training** | 提出 **Pilot‑Commit** 两阶段预算分配：① 用少量预算快速评估每个 Prompt 的信息量；② 将剩余预算集中在 **高方差** Prompt 上。相比 GRPO 与 DAPO 在数学推理基准上 **加速 1.9–4.0×**。 |
| 33 | **Bilevel Optimization over Saddle Points of Zero‑Sum Markov Games** | 为上层‑下层 **min‑max** 结构提出 **PANDA**（Penalty‑augmented Nikaido‑Isoda descent‑ascent），在不计算二阶超梯度的情况下收敛到 **stationary points**，样本复杂度与单策略 Bilevel RL 同阶。 |
| 34 | **WINDQuant: Weight‑Informed Neural Decision‑Making for Global Mixed‑Precision LLM Quantization** | 通过 **RL (PPO)** 在 **列块** 级别为 LLM 分配 **非均匀位宽**，并加入 **激活‑感知标定**、**轻量化单元量化器**，实现 **超低位 (≤4bit)** 量化中 **性能-效率** 的显著提升。 |
| 47 | **Ratio‑Variance Regularized Policy Optimization (R²VPO)** | 将 **策略比率方差** 直接作为软约束，引入 **primal‑dual** 求解，取代 PPO 的硬截断。实验表明在 **LLM 推理** 与 **机器人控制** 两类任务上均提升 **样本效率** 与 **最终表现**。 |
| 51 | **Innovation: An Almost Characterization of Hallucination** | 给出 **innovation**（产生训练集外输出的倾向）作为 **hallucination** 的几乎等价表征，并通过 **missing mass** 与 **innovation rate** 建立 **下界**。为 LLM 抑制幻觉提供新的理论视角。 |
| 57 | **RAPNet: Accelerating Algebraic Multigrid with Learned Sparse Corrections** | 用 **GNN** 学习 **稀疏粗网格算子**，在 **设置层级训练** 下实现从小子图到百万节点的 **跨尺度泛化**，保持 AMG 的线性求解特性并提升收敛速率。 |
| 63 | **Agile Online Model Selection: Resolving Adaptation Lag via Safeguarded Large Learning Rates** | 提出 **optimistic online mirror descent** + **后验 penalty** 机制，使学习率可在 **Θ(T)** 量级动态扩展，仅付出 **O(log T)** 的惩罚，显著降低 **概念漂移** 场景下的适应延迟。 |
| 69 | **Sampling Data with Chains of Forward‑Backward Diffusion Steps** | 引入 **U‑turn Chains**（短前‑后扩散循环）并配以 **Metropolis‑Hastings** 校正，系统性分析 **ergodicity‑break** 与 **特征层级松弛**，解释了为何小幅 U‑turn 在语言/图像上的 **慢速高层特征收敛**。 |
| 76 | **Trust Region Q‑Adjoint Matching (TRQAM)** | 对 **离线 RL** 中的 **预训练 flow policy** 引入 **路径空间 KL** 约束，利用 **投影双重下降** 精确控制 **信任域 λ**，在 50+ OGBench 任务上实现 **68%** 成功率，显著提升 **离线‑to‑online** 效率。 |
| 78 | **Adversarial Dual On‑Policy Distillation from Expressive Flow‑based Teacher (FA‑OPD)** | 通过 **Flow Matching** 教师在示范状态上提供 **奖励信号** 与 **动作信号** 双向指导，解决 OPD 在 **离线示范** 场景下的信号稀缺问题；在 6 项机器人基准上实现 **SOTA**。 |
| 84 | **Nonlinear Data Integration via Kernel Methods for Data Collaboration Analysis** | 将线性协作分析 **kernelize** 成 **NKI**（Nonlinear Kernel Integration），通过 **图正则化 + 中心化约束** 融入 **几何信息 & 目标变量**，在图像分类协作数据上提升 **准确率** 并降低 **重构风险**。 |
| 93 | **BASIS: Batchwise Advantage Estimation from Single‑Rollout Information Sharing for LLM Reasoning** | 只采集每个 Prompt **一次 rollout**，但在 **批次层面** 共享价值信息，实现 **价值估计 MSE** 降低 69%，并在 **LLM 推理** 中以 **单 rollout** 达到 **多 rollout** 基线的效果。 |
| 98 | **Guiding LLM Post‑training Data Engineering with Model Internals from Sparse Autoencoders (SAERL)** | 用 **Sparse Autoencoder** 抽取 **多样性、难度、质量** 三大信号，对 **批次混合、从易到难课程、质量过滤** 进行自动化数据工程；在 Qwen2.5‑Math‑1.5B 上提升 **3%** 效率且 **20%** 训练步数即可达标。 |
| 118 | **Transferable Reinforcement Learning via Probabilistic Latent Embeddings and Dynamic Policy Adaptation for Sim‑to‑Real Deployment** | 在 **Constrained MDP** 家族中引入 **隐式上下文变量** 与 **分布式 RL**，实现 **风险自适应** 动态策略调节；在多机器人的 Sim‑to‑Real 实验中显著提升安全性与收敛速度。 |
| 119 | **When the Optimizer Shapes Learned Solutions in Equivariant Neural Networks** | 对比 **Muon** 与 **Adam** 在 **Equivariant** 网络（点云、分子）上的表现，发现 Muon 产生 **更大 Hessian 曲率**、**更规则的损失表面** 以及 **更高的有效秩**，说明 **优化器** 与 **几何约束** 交互是提升等变模型性能的关键。 |
| 124 | **Bayesian Deployment Approval for Learned Landing Controllers under Finite Rollout Validation** | 将 **贝叶斯后验** 与 **有限 rollout** 结合，提出 **批准概率** 与 **部署风险** 两大指标，为 RL 控制器的 **安全部署** 提供统计学保障。 |

> **共性趋势**：  
> 1. **基
