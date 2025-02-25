# 2025-02-21 · cs.LG · Part 1/1

> 论文数：73 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑02‑21  cs.LG 当日研究动态报告**  
（共 73 篇预印本）  

---

## Ⅰ. 热点概览  

| 方向 | 关键趋势 | 代表性工作 |
|------|----------|------------|
| **大模型训练/推理效率** | – **低位/稀疏 KV 缓存**（SVDq、CoKV）。 <br>– **新学习率调度**（线性‑to‑Zero）显著削减算力。 <br>– **尺度化 RL 架构**（SimbaV2、Hyperspherical Normalization）实现数十任务的状态‑级提升。 | SVDq【15】、CoKV【72】、Straight to Zero【54】、SimbaV2【13】、Hyperspherical Normalization【13】 |
| **Mixture‑of‑Experts（MoE）路由与稀疏化** | – **自适应聚类路由**提升收敛与鲁棒性。 <br>– **二元整数规划**实现全程负载均衡。 <br>– **LoRA‑类高效联邦微调**把通信成本压到常数级。 | Tight Clusters【16】、BIP‑Based Balancing【24】、Fed‑SB【23】、R‑LoRA【25】 |
| **强化学习（RL）与人类反馈** | – **多目标 RLHF** 用线性子问题实现非线性聚合，理论保证子线性 regret。 <br>– **Reward‑Free RL** 直接学习目标状态，摆脱手工奖励。 <br>– **安全/持续 RL** 开始关注在非平稳、约束环境下的灾难性遗忘。 | Projection Optimization【4】、Reward‑Free RL Framework【12】、Safe Continual RL【53】 |
| **时间序列 / 多变量时序预测** | – **大规模基准库**（MONSTER）推动对可扩展性更严格的评测。 <br>– **扩展变量预测（EVTSF）** 与 **Flat Scheme + Focal Learning** 解决新传感器加入带来的形状不一致。 <br>– **时间序列基础模型**（Mantis）以及 **CoRe** 的软一致性正则化正逐渐成熟。 | MONSTER【2】、STEV（EVTSF）【14】、Mantis【39】、CoRe【61】 |
| **模型可信度、隐私与可解释性** | – **Model‑Privacy** 框架统一攻击/防御度量。 <br>– **质量 Gap Estimate (QGE)** 为解释质量提供相对基准。 <br>– **IPAD、SPD** 用逆向提示或 logit‑层信息实现更鲁棒的 LLM 文本检测。 | Model Privacy【34】、QGE【21】、IPAD【51】、Single‑Pass Detection【22】 |
| **跨模态 LLM/VLM 与 RL 融合** | – **LLM/VLM 充当规划器、奖励或代理** 的系统性综述，明确三类角色。 <br>– **MinionS** 展示在本地‑云协同中通过任务分解大幅降低云端调用成本。 | Survey on LLM/VLM‑RL【8】、MinionS【59】 |
| **基础理论与算法分析** | – **对比 PAC 学习**给出首个有效 SDP 求解器。 <br>– **协方差迁移、梯度流动、对比学习的样本复杂度** 进行新层次的上界/下界。 | Efficient Contrastive PAC Learning【58】、Towards Efficient Contrastive PAC Learning (same) <br>Gradient Flow Dynamics【57】、Covariate Shift Algorithms【19】 |

---

## Ⅱ. 代表性工作详解  

下面按研究主题对 **每篇论文**（共 73 篇）进行归纳，说明 **核心贡献、技术要点、实验场景**。为方便阅读，已在相同方向下先给出共性概述，再列出单篇亮点。

### 1️⃣  大模型训练与推理效率  

| # | 论文 | 核心贡献 | 方法特点 | 实验与效果 |
|---|------|----------|----------|------------|
| 15 | **SVDq: 1.25‑bit and 410x Key Cache Compression for LLM Attention** | 首个基于 **奇异值分解 + 重要度感知混合精度** 的 KV‑cache 压缩方案。 | 将 KV 投影到 SVD 基底，仅保留前几大奇异值并对其采用不同位宽量化；提供误差上界证明。 | 在 **RULER** 与 **LongBench** 上保留原模型性能，键压缩率高达 410×，最低 1.25‑bit。|
| 72 | **CoKV: Optimizing KV Cache Allocation via Cooperative Game** | 将注意力头之间的 **协同贡献** 用 **合作博弈** 建模，得到全局最优的 KV‑budget 分配。 | 通过 Shapley‑like 价值函数评估每个头在整体推理中的增益，随后在预算限制下求解最优分配。 | 在 **Llama‑3‑8B‑Instruct** 与 **Mistral‑7B** 上的 **LongBench** 取得 SOTA，显著提升推理速度与显存效率。|
| 54 | **Straight to Zero: Why Linearly Decaying the Learning Rate to Zero Works Best for LLMs** | 大规模实验表明 **线性衰减至 0**（D2Z）在计算‑最优数据规模下 consistently 超越 cosine/10× 衰减。 | 通过将 AdamW 解释为权重更新的 EMA，论证 D2Z 能更好平衡早期探索与后期噪声消减。 | 对 610M、7B、286 TPP 等模型，D2Z 在 **60 %** 计算节省的同时实现更低的验证损失。|
| 13 | **Hyperspherical Normalization for Scalable Deep Reinforcement Learning** | 引入 **超球面归一化** 限制权重/特征范数，配合 **分布式价值估计 + reward scaling**，在大模型上保持训练稳定。 | 基于 **Soft Actor‑Critic**，把权重投射到单位球面，梯度不随模型放大而爆炸。 | 在 57 个连续控制任务（4 大域）中实现 **SOTA**，展示随模型规模线性提升的可扩展性。|
| 13 (SimbaV2) | **SimbaV2**（同上） | 通过 **超球面归一化 + 分布式价值估计** 实现大模型 RL，可直接迁移大模型训练经验到 RL 场景。 | 同上。 | 同上，验证 57 项任务的 **state‑of‑the‑art**。|

### 2️⃣  Mixture‑of‑Experts（MoE）与低秩适配  

| # | 论文 | 核心贡献 | 方法特点 | 实验与效果 |
|---|------|----------|----------|------------|
| 16 | **Tight Clusters Make Specialized Experts** | 从 **聚类优化视角** 推导 **Adaptive Clustering (AC) Router**，在特征空间中放大类间距离。 | 为每个专家学习一组特征权重，以拉伸该专家所在的紧密簇；路由在改造空间完成。 | 在语言建模 & 图像识别 MoE 主干上取得 **收敛加速、鲁棒性提升、性能提升**，在噪声/污染数据上表现尤佳。|
| 24 | **Binary‑Integer‑Programming Based Algorithm for Expert Load Balancing in MoE Models** | 首个 **全程负载均衡** 的路由方案：在每层维护向量 **q**，通过 **极小时间成本的 BIP** 调整 Top‑K 顺序。 | 与 Loss‑Controlled/Free 方法相比，保持每一步均衡；在 16‑expert (0.3B) 与 64‑expert (1.1B) 语言模型上 **降低 13 %** 预训练时间，获得更低困惑度。 |
| 23 | **Fed‑SB: A Silver Bullet for Extreme Communication Efficiency and Performance in (Private) Federated LoRA Fine‑Tuning** | 通过 **LoRA‑SB** 学习 **方阵 R** 把每个客户端的 **A/B** 适配器映射到理想低秩投影；直接 **对 R 做平均** 即可实现全局更新。 | 通信开销 **与客户端数独立**，并在差分隐私设置下降低噪声需求。 | 在常识推理、算术推理、语言推理任务上 **领先 230×** 通信成本，并在私有设定下进一步提升性能。|
| 25 | **R‑LoRA: Randomized Multi‑Head LoRA for Efficient Multi‑Task Learning** | 在 LoRA 之上加入 **多头随机化**（Dropout + 随机初始化），提升多任务学习时的 **任务特异性表示**。 | 通过多头分支增加 head 矩阵的多样性，保持共享底层。 | 在多任务基准上取得 **显著性能提升**，且 **GPU 内存 & 训练时长** 均下降。|
| 56 | **Optimizing Pre‑Training Data Mixtures with Mixtures of Data Expert Models** | 利用 **Mixture of Data Experts (MDE)** 近似每种数据混合的交叉熵损失，结合回归模型预测最佳混合比例。 | 在 **SlimPajama** 数据上对 70 M‑1 B 参数模型进行实验，显著优于仅使用混合比例的回归。 | 与 **端任务交叉熵** 目标联合优化后，在 **few‑shot** 下的下游表现更佳。|

### 3️⃣  强化学习、RLHF 与安全/连续学习  

| # | 论文 | 核心贡献 | 方法特点 | 实验与效果 |
|---|------|----------|----------|------------|
| 4 | **Projection Optimization: A General Framework for Multi‑Objective and Multi‑Group RLHF** | 将 **非线性聚合** 转化为 **一系列线性子问题**，实现 **近似免训练** 的多目标 RLHF。 | 利用已解的单目标策略，组合成线性聚合子任务；理论上获得 **子线性 regret**，并可扩展到多组权重情形。 | 在语言模型对齐实验中，展示 **几乎零训练** 代价即可获得 Pareto‑optimal 策略。|
| 12 | **Towards a Reward‑Free Reinforcement Learning Framework for Vehicle Control** | 提出 **Reward‑Free RL**：使用 **目标状态预测网络 (TSPN)** 与 **状态引导策略网络 (RFSGPN)**，直接最小化预测状态与专家状态差。 | 摒弃手工奖励，采用 **状态‑导向 loss**；不需要显式奖励函数。 | 在车辆控制仿真中显示 **学习效率提升** 与 **对 Reward‑Free 环境的适应性**。|
| 13 | **Hyperspherical Normalization…** | 同上（见表 1） | 同上 | 同上 |
| 32 | **SALSA‑RL: Stability Analysis in the Latent Space of Actions for Reinforcement Learning** | 将动作映射至 **潜在连续空间**，通过 **预训练编码‑解码器 + 线性系统** 进行 **局部稳定性预判**。 | 可在不侵入原策略的情况下评估动作的 **瞬时增长**，提供解释性安全检查。 | 在多种基准 RL 环境部署，保持 **原策略性能** 的同时提供 **可解释的安全边界**。|
| 53 | **On the Design of Safe Continual RL Methods for Control of Nonlinear Systems** | 系统评估 **Elastic Weight Consolidation** 与 **Constrained Policy Optimization** 在 **非线性、非平稳** 环境中的安全性。 | 通过 **奖励形状改造** 让 EWC 同时记忆安全约束与任务性能。 | 在 MuJoCo HalfCheetah、Ant 环境下验证 **安全约束的灾难性遗忘** 与改进方案的缓解效果。|
| 10 | **Multi‑agent Multi‑armed Bandits with Minimum Reward Guarantee Fairness** | 引入 **RewardFairUCB** 同时优化 **社会福利** 与 **最低奖励比例**。 | 基于 UCB，提供 **\~O(T^{1/2})** 社会福利 regret 与 **\~O(T^{3/4})** 公平 regret。 | 在模拟与真实数据上展示 **公平/效益权衡** 的可调节性。|
| 17 | **Learning with Limited Shared Information in Multi‑agent Multi‑armed Bandit** | 在 MAB 中加入 **信息共享约束**，提出 **Balanced‑ETC**，并给出 **激励机制** 保证参与者收益。 | 只共享愿意公开的信息；渐进最
