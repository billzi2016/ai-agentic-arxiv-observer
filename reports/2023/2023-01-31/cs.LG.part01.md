# 2023-01-31 · cs.LG · Part 1/1

> 论文数：84 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑01‑31 cs.LG（机器学习）每日研究动态报告  

> **报告撰写原则**  
> - 仅依据各篇摘要中的信息作阐述，严禁捏造或推断未出现的内容。  
> - 所有模型、数据集、方法的名称均保持原英文形式不翻译。  
> - 兼顾技术细节与科普解释，使非专业读者也能把握核心贡献。  
> - 对同一研究方向的多篇工作先概括共性，再逐篇指出差异与亮点。  

---

## 1. 当日热点方向概览  

| 序号 | 方向 | 涉及论文数 (约) | 关键关键词 |
|------|------|------------------|------------|
| **A** | **基于 Transformer/Attention 的新型时空建模** | 4 | Continuous Spatiotemporal Transformer (CST)、Directed‑graph Transformer、Skill Decision Transformer、Skill DT |
| **B** | **图神经网络与图对比学习的鲁棒性 / 防御** | 5 | Affinity‑uncertainty hard negative mining、GNN robustness评估、OrthoReg、Graph‑regularized MLP、Graph anomaly detection (survey) |
| **C** | **安全/鲁棒强化学习** | 8 | Optimal‑Transport Perturbations、Robust Policy Gradient (RPG)、Rectangular Robust MDP、Variance‑dependent regret、Safe combinatorial semi‑bandits、Blackwell discount factor、Policy evaluation with offline data、Robust MDP value iteration |
| **D** | **Diffusion‑based 生成模型与加速采样** | 6 | Shortcut Fine‑Tuning (SFT)、Joint Diffusion Models、DiffSTG、Salient Conditional Diffusion (Sancdifi)、DP‑KIP‑ScatterNet、Diffusion Bridges (ISB) |
| **E** | **在线学习、非平稳优化与自适应 regret** | 5 | Unconstrained Dynamic Regret (sparse coding)、Online Estimation for irregular AR、Dynamic changing process regret、Online Convex Optimization (OCO) 结合稀疏表示、Online learning in dynamically changing environments |
| **F** | **低精度、隐私与资源受限的模型训练** | 7 | Quantized NN with overflow avoidance、Mixed‑Precision Floating‑Point Assignments、DP‑KIP‑ScatterNet、DP‑KIP、Differentially‑Private Hierarchical Clustering、Personalized Privacy Auditing、Quantized NN sparsity |
| **G** | **因果推断、因果 bandit 与根因定位** | 4 | Combinatorial Causal Bandits (no graph skeleton)、Affinity Uncertainty GCL（对因果图的负例挖掘）、Recurrences reveal shared causal drivers、BALANCE (Bayesian root‑cause) |
| **H** | **多任务/辅助学习的博弈与优化** | 4 | GDOD (orthogonal gradient decomposition)、AuxiNash (asymmetric bargaining)、Multicalibration as Boosting、Support Exploration Algorithm (SEA) |
| **I** | **公平性、偏差与解释性** | 6 | Superhuman Fairness、Retiring ΔDP (new DP metrics)、Within‑Group Fairness of Screening Classifiers、Debiasing Vision‑Language Models、Fairness proof interpretation、Demographic‑parity new metrics |
| **J** | **理论分析与元学习** | 5 | Correctness of Automatic Differentiation for NN、Scaling laws for single‑agent RL、SGD‑noise phase diagram、Mathematical capabilities of ChatGPT、Curriculum Learning for Parities |
| **K** | **系统层面的大规模计算、编译与调度** | 4 | CMLCompiler (unified CML compiler)、Scheduling inference workloads on edge clusters (ASET)、Partitioning distributed compute jobs (PAC‑ML)、AI‑chip performance on brain simulation |
| **L** | **其他创新方法与工具** | 10+ | Archetypal Analysis++、Neuromechanical Autoencoders、PADL (language‑directed character control)、Blackwell Discount Factor、Dynamic Flows on Curved Space、Probabilistic Point Cloud Modeling, … |

> **总体印象**：当日的 84 篇论文呈现出“**跨模态/跨任务的 Transformer 与 Diffusion 进化**”、**“强化学习安全化的最前沿理论+实用实现”**以及**“低精度/隐私友好模型训练的系统化探索”**三大主线。与此同时，**因果推断、图模型鲁棒性、以及公平性/解释性**也形成了显著的子热点。

---

## 2. 代表性工作与方向细分

### 2.1 基于 Transformer 的连续时空建模  
| 论文 | 核心贡献 | 方法特点 | 任务/实验 | 亮点 |
|------|----------|----------|-----------|------|
| **[1] Continuous Spatiotemporal Transformers** | 提出 **CST**，确保输出在 **Sobolev 空间** 连续光滑，直接针对 **连续动力系统** 进行建模 | 采用 Sobolev 正则化，使 Transformer 参数在 **时间/空间上连续**；与离散 Transformer 对比可提供 **采样无关的保证** | 合成动力学、真实脑钙成像 (calcium imaging) 动态学习 | 在多项合成/真实任务上超越传统 Transformer 与其他时空建模方法 |
| **[68] Transformers Meet Directed Graphs** | 为 **有向图** 设计两种 **方向感知位置编码**：磁拉普拉斯特征向量 & 方向随机游走 | 位置编码显式嵌入 **边的方向信息**；配合标准 Transformer 架构 | 代码排序网络正确性、源码理解等 **有向图任务** | 在 Open Graph Benchmark Code2 上提升 **14.7%**，证明方向信息对 Transformer 的重要性 |
| **[30] Skill Decision Transformer** | 将 **Skill Discovery** 与 **Decision Transformer** 结合，利用 **hindsight relabeling** 与 **skill primitive** 的方式进行离线 RL | 通过无奖励的 **skill discovery**，实现 **offline state‑marginal matching**；在 D4RL 基准上与监督离线 RL 相竞争 | 离线强化学习基准 D4RL | 展示了仅靠 **skill‑level序列建模** 即可实现高质量离线策略 |
| **[31] Straight‑Through meets Sparse Recovery** | 将 **Straight‑Through Estimator (STE)** 用于 **稀疏支持恢复**，提出 **Support Exploration Algorithm (SEA)** | 采用 STE 对稀疏信号的 **支持集合** 进行探索；理论分析基于 **RIP** 条件 | 经典稀疏恢复 (coherent 设计矩阵) 实验 | 为 STE 在离散优化中的有效性提供了明确实验与理论支持 |

**共性**：均围绕 **Transformer/Attention** 结构对 **连续或结构化（有向）信息** 进行更细致的编码或约束，以提升 **可解释性、采样一致性或任务适配性**。  

**差异**：  
- **CST** 着眼于 **连续动力学**（物理系统）并使用 **Sobolev 正则化**；  
- **Directed‑graph Transformer** 侧重 **图结构的方向性**，通过 **磁拉普拉斯** 位置编码实现；  
- **Skill DT** 将 **skill discovery** 嵌入 **决策序列**，关注 **离线 RL**；  
- **SEA** 关注 **离散可微** 与 **稀疏恢复** 的交叉点，提供 **支持集合的探索策略**。

---

### 2.2 图神经网络、图对比学习与鲁棒性  
| 论文 | 核心贡献 | 方法特点 | 实验/评估 | 亮点 |
|------|----------|----------|-----------|------|
| **[2] Affinity Uncertainty‑based Hard Negative Mining in Graph Contrastive Learning** | 在 **GCL** 中通过 **集合亲和力的** 不确定性来衡量负样本硬度，形成 **自适应权重** | 负样本硬度由 **不确定性** 决定；等价于 **triplet loss** 的自适应 margin | 10 个图数据集，提升 **分类鲁棒性**，对抗攻击更强 | 解决了典型 GCL 对 **负样本误判**（假负）的根本原因 |
| **[43] Are Defenses for Graph Neural Networks Robust?** | 系统评估 **7 大 GNN 防御**，在 **自适应攻击** 下多数失效 | 强调 **攻击者适配** 与 **黑盒单元测试** | 对比多种防御（结构、架构、训练） | 揭示现有防御的 **过度乐观**，提出自适应攻击评估框架 |
| **[79] OrthoReg: Improving Graph‑regularized MLPs via Orthogonality Regularization** | 分析 **GR‑MLP** 的 **维度坍塌**，提出利用 **软正交正则化** 的 **OrthoReg** | 正则化 **节点嵌入相关矩阵**，鼓励 **正交** 表征 | 半监督分类、冷启动任务 | 在不使用 GNN 的情况下显著提升 **图结构信息利用** |
| **[69] Graph Anomaly Detection in Time Series: A Survey** | 综述 **G‑TSAD**（基于图的时序异常检测） | 分类、回归、图卷积等方法 | 详列 **图‑时间序列** 任务的最新进展 | 为时序异常检测提供 **系统化路线图** |
| **[41] Exploring QSAR Models for Activity‑Cliff Prediction** | 对 **QSAR** 的 **activity cliff** 预测进行系统评估，比较 **ECFP、物理描述、GIN** 三类特征 | 通过 **二分类** 任务评估 AC 敏感度 | 3 个药物靶点的实验 | 验证 **传统指纹** 在整体预测仍优，但 **GIN** 在 AC 检测上更有潜力 |

**共性**：所有工作围绕 **图结构的表征学习** 与 **鲁棒性**，关注 **负样本硬度、维度坍塌、攻击防御、异常检测** 四大痛点。  

**创新点**：  
- **Affinity‑uncertainty** 将 **不确定性度量** 引入负样本权重，理论上等价于 **自适应 margin**；  
- **OrthoReg** 用 **软正交** 解决 **GR‑MLP** 的维度塌陷，提供 **非 GNN** 的图学习新思路；  
- **[43]** 强调 **自适应攻击评估**，为 GNN 防御研究设立 **金标准**；  
- **[69]** 为 **时序异常检测** 汇聚 **图‑时间序列** 交叉方法，指明未来 **跨模态** 研究方向。

---

### 2.3 安全/鲁棒强化学习（Robust / Safe RL）  
| 论文 | 关键贡献 | 方法核心 | 评测场景 | 突出亮点 |
|------|----------|----------|-----------|----------|
| **[7] Optimal Transport Perturbations for Safe RL** | 引入 **OT‑cost 不确定集** 生成 **最坏情形虚拟转移**，无需改动采样过程 | 通过 **Optimal Transport Perturbations** 实现安全约束 | 连续控制任务（安全约束） | **安全性能提升显著**，且不依赖仿真器内部信息 |
| **[32] Policy Gradient for Rectangular Robust MDPs** | 给出 **RPG**，闭式求解 **最坏占占度量**；证明 **最坏核** 为 **秩‑1 扰动** | 直接在 **policy gradient** 中加入 **鲁棒梯度**，计算复杂度与普通 PG 相同 | 多种离线/在线 RL 基准 | 将 **强鲁棒性** 与 **PG 的高效性** 统一 |
| **[20] Sharp Variance‑Dependent Bounds in RL** | 提出 **两种新环境范数** 捕获 **细粒度方差**，设计 **MVP‑variant** 与 **capped‑doubling reference** 两类算法 | 同时在 **随机 MDP** 与 **确定性 MDP** 上达到 **最小化 regret** 的 **最优** 上下界 | 经典控制 + 随机 MDP | 首次实现 **“双重最优”(stochastic & deterministic)** |
| **[65] Reducing Blackwell Discount Factor** | 引入 **Blackwell discount factor**，当 **γ > γ_bw** 时 **discount‑optimal** 政策即 **Blackwell / average‑optimal
