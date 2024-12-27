# 2024-12-22 · cs.LG · Part 1/1

> 论文数：28 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑12‑22 cs.LG 当日研究动态报告  

**本文档严格基于各篇摘要撰写，所有技术细节均来源于原文，未经删改或推断。**  

---

## Ⅰ 热点方向概览  

| 方向 | 核心主题 | 代表性论文（编号） | 关键技术点 |
|------|----------|-------------------|------------|
| **持续学习（Continual / Online Learning）** | 如何在任务序列变化、资源受限或数据流动的真实系统中抑制遗忘、自动路由、利用合成数据、层次化专家 | 1、10、27、28 | NP‑hard 任务路由 / G2D 合成数据路由 / Hierarchically Gated Experts (HGE) / 参数化低阶近似 |
| **联邦学习与隐私保护** | 迁移任务、梯度隐私、压缩通信、差分隐私在大模型微调中的实现 | 7、9、12、15 | 进化博弈驱动的激励机制 / 相关噪声梯度估值 / 两阶段随机性 + 梯度自动编码器 / 非平滑优化的 MARINA‑P |
| **强化学习（离线、偏好、算法适配）** | 保守 Q‑学习、LLM 生成偏好、非平稳梯度的优化、算法公平性 | 3、5、17、18、19 | 自适应保守程度 (ACL‑QL) / LLM 自增反馈 (RL‑SaLLM‑F) / Adam‑Rel 本地时间步 / 混整数公平回归 / 基于等价度的公平 RL |
| **自适应正则化与新型优化器** | SAM 的可调锐度、动量尺度自适应、局部时间步、元学习的梯度生成 | 4、16、17、6 | SAMAR 动态锐度 / Grams 方向‑动量解耦 / Adam‑Rel 重置时间步 / Meta Gradient Generator (MGG) |
| **图神经网络与物联网** | 低成本雨量计数据、IoT 端侧学习、路由优化 | 1、2 | GNN 捕获空间依赖 / 任务路由与旅行成本联合优化 |
| **生成模型、扩散与压缩** | Diffusion 手册、生成式推荐的自改 token、科学数据压缩的基座模型 | 22、24、26 | 统一符号体系 / Self‑Improving Tokenization / VAE+超先验+超分辨率 |
| **可解释性、评价指标** | 交互式分类评估、特征解释统一框架、无标签影响函数 | 13、21、23 | 可视化 metric 交互 / fANOVA+Shapley 统一 / Influence‑SSL 基于 augment 稳定性 |
| **高效数据采样 / 训练加速** | 批次级光谱分析、正则化 I/O、MCMC 与 NF 选型 | 14、20、15 | SALN 光谱启发式 / 合约残差流 (CRF) 为通用 NF / 非平滑联邦压缩 |
| **时间序列与多尺度建模** | 多分辨率小波混合、长程预测 | 25 | Wavelet‑Patch‑MLP 结构 |
| **模型降阶、参数化期望** | 低阶近似与条件期望的对比分析 | 28 | 投影降阶 + 条件期望视角 |

---

## Ⅱ 代表性工作深度解读  

### 1. 持续学习与任务路由  
- **[1] Algorithm Design for Continual Learning in IoT Networks**  
  - **问题**：传统 CL 只在给定任务序列下最小化遗忘，若相似任务在后期频繁出现，前期任务遗忘仍然严重。  
  - **创新**：首次把 **“路由测试对象并主动改动任务顺序”** 视为决策变量，将 CL 与 IoT 车辆路径规划耦合。  
  - **模型**：将任务顺序和路由成本构成的优化问题证明为 **NP‑hard**；提出两种多项式近似算法：  
    - **欠参数化 case** (特征数 m 大于样本数 n) 近似比 $\frac{3}{2}$；  
    - **过参数化 case** ($r:=1-\frac{n}{m}$) 近似比 $\frac{3}{2}+r^{1-T}$（T 为任务数）。  
  - **实验**：在模拟 IoT 场景下与理论最优值对比，显示“接近最优”的遗忘率与交通成本平衡。  

- **[10] Expert Routing with Synthetic Data for Continual Learning**  
  - **背景**：跨机构共享模型但受限于数据不可迁移，需在 **domain‑incremental** 场景下保持旧任务性能。  
  - **方法**：提出 **G2D (Generate‑to‑Discriminate)**，使用 **合成数据** 训练 **domain‑discriminator**，在推理时将样本路由至对应的 **domain‑specific expert**。实验发现，合成数据用于 **路由** 的效果显著优于直接用来训练下游分类器。  
  - **实验**：在视觉（CIFAR‑100 split）与语言（GLUE‑split）任务上均超过当前领域增量学习基线。  

- **[27] Hierarchically Gated Experts for Efficient Online Continual Learning**  
  - **核心**：在 **Online CL**（数据流无任务标签）中，提出 **Gated Experts (GE)** 与 **Hierarchically Gated Experts (HGE)**。  
  - **机制**：专家集合动态增长；HGE 通过层次化门控结构在 **O(log K)**（K 为专家数量）时间内定位最匹配专家，显著降低推理开销。  
  - **结果**：在 **Split‑MNIST、Permuted‑MNIST、Split‑CIFAR‑100** 等基准上，性能接近 SOTA，同时计算成本更低。  

- **[28] Reduced Order Models and Conditional Expectation**  
  - **视角**：从 **参数化低阶模型** 与 **机器学习的条件期望** 双重角度审视 **降阶** 方法。提出将 **投影降阶** 与 **贝叶斯均方误差** 期望统一，开启理论上比较不同降阶技术的新路径。  

> **共性总结**：这些工作均把 **任务分配 / 路由** 视为核心变量，利用 **合成/生成数据**、**层次化专家** 或 **优化理论** 来实现 **遗忘最小化 + 计算/通信开销控制**，显示了持续学习在 **资源受限、隐私受限** 场景下的系统化进展。  

### 2. 联邦学习、隐私与通信效率  
- **[7] FedCross: Intertemporal Federated Learning Under Evolutionary Games**  
  - **挑战**：移动终端高迁移性导致 **模型更新频繁中断**，传统 FL 只能在固定节点上训练。  
  - **框架**：两阶段：  
    1. **Stage 1** – **多目标迁移算法** 在资源约束下分配任务；采用 **进化博弈** 预测用户在各区域的迁移比例，降低任务迁移次数。  
    2. **Stage 2** – **采购拍卖** 为基站分配奖励，激励提供高质量模型的节点。  
  - **实验**：在移动网络模拟中，FedCross 相比基线 **降低约 30%** 的通信开销，且模型精度保持。  

- **[9] Data value estimation on private gradients**  
  - **问题**：在 **DP‑SGD** 中向梯度添加 i.i.d. 高斯噪声后，传统 **Shapley/值估计** 方法的方差随预算线性增长，导致几乎随机的价值评估。  
  - **解决方案**：改用 **相关噪声**（carefully correlated noise）来 **抹去** 估计不确定性随预算的线性放大。  
  - **实验**：在图像分类、语言建模等任务上，对比传统 DP‑SGD，提出方法在 **数据价值估计误差** 上下降约 **40%**，并可直接用于 **数据定价、FL 贡献度评估**。  

- **[12] DR‑Encoder: Encode Low‑rank Gradients with Random Prior for Large Language Models Differentially Privately**  
  - **目标**：在 **FedLLM** 场景下提供 **端到端差分隐私** 保证。  
  - **两阶段随机性**：  
    1. **梯度自编码器**：利用 **Gaussian random prior** 学习低秩梯度表示。  
    2. **微调阶段**：在自编码器输出上再加入 **Gaussian DP noise**，实现 **GDP / RDP** 隐私分析。  
  - **结果**：在 **LLaMA‑7B、OPT‑13B** 等模型上，多个下游任务（阅读理解、机器翻译）保持 **≤ 2%** 的性能下降，同时隐私预算显著低于直接噪声注入。  

- **[15] MARINA‑P: Superior Performance in Non‑smooth Federated Optimization with Adaptive Stepsizes**  
  - **贡献**：首次在 **非平滑凸** 联邦学习中提供 **服务器‑至‑客户端**（downlink）压缩的理论分析。  
  - **技术**：将 **EF21‑P** 与 **MARINA‑P** 的 **压缩算子** 结合，支持 **常数、递减、Polyak‑type 自适应步长**。证明收敛速率 $O(1/\sqrt{T})$ 并匹配经典子梯度下界。  
  - **实验**：在 **Logistic Regression** 与 **Deep CNN** 上，MARINA‑P 在 **通信轮数** 与 **收敛误差** 上均优于 **Q‑SGD、SignSGD**，且对 **非平滑正则化**（如 L1）同样有效。  

> **共同趋势**：**隐私‑友好** 与 **通信‑节约** 成为联邦学习的双驱动力；**博弈论激励**、**噪声结构设计** 与 **压缩算子自适应** 分别从任务调度、价值评估、模型微调与收敛速度四个层面提供了系统化方案。  

### 3. 强化学习（离线、偏好、适配）  

- **[3] ACL‑QL: Adaptive Conservative Level in Q‑Learning for Offline Reinforcement Learning**  
  - **痛点**：离线 RL 中常用 **保守 Q‑函数** 以防估计过高，但保守度往往 **过度**，导致策略过于保守。  
  - **核心**：引入 **状态‑动作对自适应保守权重**，用 **两个可学习的权重函数** 对每条转移分别调节保守度，使 “好” 转移的 Q 值被 **提升**、 “坏” 转移的 Q 值被 **抑制**。  
  - **训练**：交叉 **单调性 loss** 与 **代理 loss** 交替优化 **权重函数、Q‑网络、策略网络**。  
  - **实验**：在 **D4RL** 基准（HalfCheetah, Walker2d 等）上，ACL‑QL 超过前沿 **CQL、TD3‑BC**，平均提升约 **4%** 的累计奖励。  

- **[5] Online Preference‑based Reinforcement Learning with Self‑augmented Feedback from Large Language Model**  
  - **背景**：PbRL 需要 **人类偏好** 反馈；但在线任务中实时收集极难。  
  - **方法**：利用 **LLM** 的 **反思与辨别** 能力生成 **自增轨迹**（imagined trajectories）并给出 **偏好标签**。解决 “查询歧义” 问题后，加入 **双重检查机制** 过滤随机标签。  
  - **实验**：在 **MetaWorld** 10+ 机器人任务中，RL‑SaLLM‑F 与 **脚本教师**（基于已知奖励）的表现相当，且 **无需任何在线特权信息**。  

- **[17] Adam on Local Time: Addressing Nonstationarity in RL with Relative Adam Timesteps**  
  - **观察**：RL 中目标网络或策略更新会导致 **梯度幅度突变**，传统 Adam 使用全局 timestep 会产生 **过大** 的学习率更新。  
  - **方案**：提出 **Adam‑Rel**，在 **每次目标网络切换后** 将 Adam 的 timestep **重置为 0**（局部时间），从而实现自适应的 **学习率衰减**。  
  - **结果**：在 **Atari** 与 **Craftax** 两类基准上，Adam‑Rel 相比原始 Adam 提升 **10‑15%** 的最终得分，并显著降低学习过程的波动。  

- **[18] Fair and Accurate Regression: Strong Formulations and Algorithms**  
  - **任务**：在回归模型中加入 **公平约束**（如对不同群体的误差平衡）。  
  - **技术**：通过 **混合整数规划** 对 **单因素** 与 **单样本** 子问题构造 **闭式凸包**，得到 **强形式**（strong formulations），再利用 **分支‑界限** 或 **坐标下降** 求解。  
  - **实验**：在 **公平最小二乘** 与 **公平逻辑回归** 数据集上，模型在 **误差** 与 **公平性指标**（如 Demographic Parity 差距）之间实现更优的 **Pareto** 权衡，训练时间比基线 **30%** 下降。  

- **[19] Fairness in Reinforcement Learning with Bisimulation Metrics**  
  - **核心**：将 **bisimulation metric**（度量状态/动作对在奖励/转移上相似性的度量）用于 **强化学习公平**。  
  - **方法**：在 **奖励函数学习** 与 **观察动力学建模** 时加入 **bisimulation 正则化**，迫使不同群体的状态在学习空间中保持相似，从而实现 **长期公平**。  
  - **实验**：在 **贷款** 与 **大学招生** 两个序列决策基准上，公平度（如 Disparate Impact）显著下降，累计奖励下降 ≤ **3%**。  

> **趋势**：从 **保守度自
