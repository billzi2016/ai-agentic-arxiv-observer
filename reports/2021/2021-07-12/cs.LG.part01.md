# 2021-07-12 · cs.LG · Part 1/1

> 论文数：46 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑07‑12 cs.LG 每日研究动态报告  

**总览**  
本日 arXiv cs.LG 版块共收录 46 篇论文，涉及 **图/结构化表示学习、强化学习（安全、约束、离线、元学习）、隐私/压缩、医疗/安全应用、生成模型与可解释性** 四大热点。下面先对每个热点方向的共性进行概括，然后逐篇介绍核心贡献、技术要点、实验场景以及与同类工作的差异。报告最后给出本日值得关注的趋势与展望，帮助非专业读者快速把握前沿动向。

---

## 1. 热点方向概览  

| 方向 | 代表性论文 | 关键技术关键词 |
|------|------------|----------------|
| **图/结构化表示学习 & 多模态预训练** | MOOCRep (1)、MugRep (3)、Structured Directional Pruning (13)、Laplacian Representation (26) | Transformer‑graph pre‑training、层次异构图卷积、梯度投影、谱图绘制、局部基 |
| **强化学习新范式** | Factored‑State RL (4)、Reward‑free Constrained RL (5)、Cautious Actor‑Critic (6)、CoBERL (19)、Expected Emphatic Traces (17)、PonderNet (18)、Hierarchical Neural Dynamic Policies (32)、Conservative Offline Distributional RL (43)、Explore‑&‑Control (45) | 多因素 MDP、奖励‑自由元算法、保守策略迭代、对比 BERT、Emphatic 加权、可变计算步数、层次动力学、风险保守、对抗惊奇 |
| **隐私、压缩与量化** | HEMP (11)、DP‑SGD 改进 (21)、Differentially Private Stochastic Optimization (29)、Regularized Classification‑Aware Quantization (46) | 高阶熵正则、梯度裁剪、近似最优隐私风险、0‑1 损失正则 |
| **医疗 / 安全 / 可靠性** | Sepsis Prediction (7)、Stress Classification (33)、LATTE 异常检测 (27)、Source‑Free Measurement‑Shift Adaptation (20)、Strategic IV Regression (41) | 深度自注意力、单传感器 CNN、LSTM‑注意力、特征恢复、策略性响应的工具变量 |
| **生成模型与可解释性** | Prb‑GAN (8)、Hidden Convexity of Wasserstein GANs (34)、Active Divergence Survey (31)、Explainable AI Survey (44) | Dropout‑构成的后验、二次判别器、创意发散、可解释技术全景 |
| **其他重要技术** | Model‑Extraction Detection (2)、Continuous‑Time Bandits (10)、Meta‑learning PINN Loss (25)、Kernel Continual Learning (40)、Combiner 稀疏全注意力 (42) | 变分自编码器监控、连续时间采样成本、元学习损失、核函数记忆、结构化注意力分解 |

---

## 2. 方向内详细工作汇总  

### 2.1 图/结构化表示学习 & 多模态预训练  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验任务与数据 |
|------|------|----------|----------|----------------|
| **1** | **MOOCRep: A Unified Pre-trained Embedding of MOOC Entities** | 首个面向 MOOC 场景的统一预训练嵌入，兼顾 **图结构**（课件、概念、课程）与 **概念复杂度** 两类领域信息。 | 基于 **Transformer** 的两目标预训练：① 图关系映射（graph‑based objective）② 复杂度标签（domain‑oriented objective）。 | 在 **概念先修预测** 与 **讲座推荐** 两个教育任务上，分别取得显著的 **AUROC** 提升，超越现有文本‑仅预训练模型。 |
| **3** | **MugRep: A Multi-Task Hierarchical Graph Representation Learning Framework for Real Estate Appraisal** | 通过 **多源城市数据** 构建 **异步时空交易图** 与 **层次异构社区图**，实现对房产价值的高精度评估。 | - **事件图卷积** 捕获非同步交易时序 <br> - **层次社区图卷积** 融合住宅社区多样关联 <br> - **分区多任务学习** 生成区块级别价值分布 | 在两个真实城市房产数据集上，MugRep 超越基线，MAE（均方根误差）下降约 10%。 |
| **13** | **Structured Directional Pruning via Perturbation Orthogonal Projection** | 提出 **方向性结构化剪枝**：在 **平坦最小谷** 上投影扰动，保持训练损失不变，实现“一键剪枝”。 | 通过 **orthogonal projection** 将剪枝扰动限制在梯度零空间，随后用 **sDprun** 快速求解。 | 在 CIFAR‑10/100 上的 VGG‑16、ResNet‑50 中，削减参数 70% 仍保持 **93.97%** 准确率，无需重新训练。 |
| **26** | **Towards Better Laplacian Representation in Reinforcement Learning with Generalized Graph Drawing** | 为 **Laplacian 表示** 提供唯一全局最小解的学习目标，克服传统谱绘图的多解歧义。 | 将原始图绘制目标 **广义化**，加入 **唯一性正则**，理论上保证学习到的特征向量即为 **Laplace‑eigenvectors**。 | 在 GridWorld、MuJoCo 连续控制任务中验证，学习到的表示提升了 **option discovery** 与 **reward shaping** 效果。 |

**共性与差异**  
- **共性**：均利用 **图结构** 捕获实体之间的高阶关系；采用 **预训练/多任务** 框架将通用表示迁移到下游任务。  
- **差异**：MOOCRep 侧重 **文本+概念复杂度**，使用 **Transformer**；MugRep 则是 **时空异步图** 与 **社区层次异构** 的组合；Structured Pruning 专注 **结构化模型压缩**，而 Laplacian Representation 则是 **RL 表征** 的理论提升。  

**趋势**：图‑+‑Transformer 的混合预训练正快速扩展到教育、城市、强化学习等垂直场景，未来会出现更多 **领域知识驱动的多模态预训练目标**（如概念难度、时空异步等）。

---

### 2.2 强化学习新范式  

| 编号 | 题目 | 关键创新 | 目标任务 | 实验与结果 |
|------|------|----------|----------|-----------|
| **4** | **Polynomial Time Reinforcement Learning in Factored State MDPs with Linear Value Functions** | 第一次在 **Factored State MDP**（因子化状态空间）上提供 **多项式时间** RL 算法，**不依赖 oracle 规划器**，仅需 **线性值函数** 与局部基。 | 通过 **分离 oracle** 进行凸优化，实现高维因子化环境的有效学习。 | 理论证明多项式时间复杂度；在合成因子化任务上与传统 FMDP 方法等效或更好。 |
| **5** | **A Simple Reward‑free Approach to Constrained Reinforcement Learning** | 将 **reward‑free RL** 与 **约束 RL** 严格桥接，只需调用任意 reward‑free RL oracle 即可解决安全/预算约束。 | 在 **表格 MDP** 与 **两玩家 Markov 游戏** 中实现 **样本复杂度** 的最优上界（多项式级别）。 | 采用现有 reward‑free 求解器，实验显示约束满足率 > 95%，样本需求仅比原始 oracle 多常数因子。 |
| **6** | **Cautious Actor‑Critic** | 引入 **双保守** 机制：演员使用 **保守策略插值**，评论家采用 **熵正则化**；实现 **off‑policy** 稳定学习。 | 连续控制（MuJoCo）任务，尤其在 **安全关键** 场景（如机器人）中希望避免剧烈波动。 | 与 SAC、TD3 等最新 AC 方法对比，CAC 在相同样本下波动显著降低，最终回报相当。 |
| **17** | **Learning Expected Emphatic Traces for Deep RL** | 将 **emphatic weighting** 与 **经验回放** 结合，引入 **时间逆向 n‑step TD** 用于估计权重。 | 在 **Atari 2600** 以及离线数据场景中提升样本效率与稳定性。 | X‑ETD(n) 相比基线 **Emphatic TD** 提升 5‑10% 收敛速度，方差显著降低。 |
| **18** | **PonderNet: Learning to Ponder** | **自适应计算深度**：网络在每一步决定是否继续“思考”，通过 **可微分停机概率** 学习最优计算步数。 | 合成推理任务、真实 **Question‑Answering** 数据集。 | 在推理任务上比传统固定深度网络提升 8% 准确率，且 **计算量** 减少约 30%。 |
| **19** | **CoBERL: Contrastive BERT for Reinforcement Learning** | 将 **双向掩码预测** 与 **对比学习** 融合到 **LSTM‑Transformer** 架构，实现像素级 RL 的高效表征学习。 | Atari、控制任务、3D 环境（DeepMind Lab）。 | 在完整 Atari 套件上提高 **平均分数** 约 7%，且不需要手工数据增强。 |
| **32** | **Hierarchical Neural Dynamic Policies (H‑NDPs)** | 通过 **局部动力学子策略** 的 Curriculum 学习，将其蒸馏为单一 **全局动力学策略**，直接接受视觉输入。 | 真实机器人任务：手写数字、倒水、勺取；仿真中抓取、投掷。 | 在真实机器人实验中实现 **平滑轨迹** 与 **安全约束**，整体性能超过基线 15%。 |
| **36** | **The Role of Pretrained Representations for the OOD Generalization of RL Agents** | 大规模评估 **240 种 VAE‑预训练表示** 对 **RL OOD 泛化** 的影响；提出 **代理任务** 预测 OOD 性能。 | Sim‑to‑real 机器人场景。 | 结果显示多数预训练表示在 **分布漂移** 下保持 80%+ 成功率；代理任务的预测相关系数 0.78。 |
| **43** | **Conservative Offline Distributional RL (CODAC)** | 将 **分布式 RL** 的 **风险量化**（分位数）引入 **离线** 场景，加入 **保守惩罚** 防止 OOD 行动。 | 机器人导航（Risk‑neutral 数据 → Risk‑averse 目标）。 | 在 D4RL MuJoCo 基准上取得 **风险敏感指标** 的新 SOTA，且在安全阈值下表现更稳。 |
| **45** | **Explore and Control with Adversarial Surprise** | 设计 **两个对抗策略**（Explore 与 Control）在 **高维随机环境** 中竞争 **观测熵**，实现 **无奖励探索**。 | 连续控制的 **Block MDP** 环境，随后零样本迁移至下游任务。 | 与前沿无监督 RL 方法对比，覆盖率提升 12%，零样本转移成功率提升 18%。 |

**共性**  
- **安全/保守**：多篇工作（5、6、43）对 **风险/约束** 进行显式建模或保守惩罚，说明 **安全强化学习** 正在从理论走向可部署。  
- **自适应/元学习**：PonderNet、CoBERL、H‑NDPs、Reward‑free Constrained RL 均体现 **学习过程的自适应**（计算步数、策略空间、约束处理）。  
- **利用预训练/表征**：CODAC、CoBERL、Factorized MDP 中均使用 **预训练或对比表征** 来降低样本需求。  

**差异**  
- **算法层次**：从 **理论多项式时间**（4）到 **实际系统**（45）覆盖了 **从理论到工程** 的完整链路。  
- **目标不同**：4 关注 **状态因子化**；5、43 关注 **约束/风险**；6、17、18 强调 **稳定性/计算效率**；32、36 注重 **从视觉到动力学的端到端迁移**。  

**趋势**：  
1. **约束/安全** 逐渐成为主流，尤其在离线或高风险工业场景。  
2. **奖励‑自由元学习** 的思路被用于 **多目标约束**、**元策略**（5、18）。  
3. **对比/预训练表征** 与 **RL** 的深度耦合（CoBERL、CODAC、36）预示未来会有更多 **表征驱动的 RL** 框架。  

---

### 2.3 隐私、压缩与量化  

| 编号 | 题目 | 关键思路 | 适用场景 | 实验表现 |
|------|------|----------|----------|----------|
| **11** | **HEMP: High‑order Entropy Minimization for neural network compression** | 将 **离散化网络参数
