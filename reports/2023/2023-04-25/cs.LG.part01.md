# 2023-04-25 · cs.LG · Part 1/1

> 论文数：58 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑04‑25 cs.LG 日度研究动态报告**  
（共 58 篇论文）  

---

## 一、热点方向概览  

| 方向 | 主要研究问题 | 代表性技术/模型 | 应用场景 |
|------|--------------|----------------|----------|
| **1. 新型机器学习模型与理论** | 量子/张量网络在金融预测、深度平衡网络、DEQ 稳定性、Lyapunov‑DEQ、张量网络结构搜索、跨尺度表示等 | Quantum Neural Network、Tensor Network、Lyapunov‑DEQ、LyaDEQ、RWS‑ADMM、TnALE、Proto‑Value Networks、Score‑Difference Flow | 金融资产回报、超大规模模型训练、分布式通信约束、结构搜索 |
| **2. 强化学习（RL）方法论与安全** | 形式化规范、辅助任务、元学习、对抗/反对抗训练、离线 RL、跨任务学习、RL 资源调度、解释性 RL | ASAP‑Phi、Proto‑Value Networks、Proximal Curriculum、Loss‑/Reward‑Weighted RL、Contrastive Energy Prediction (CEP)、EL‑Lifelong、Reward Decomposition、IRL 可行奖励集、Model‑Extraction 攻击 | 金融交易、资源分配、机器人任务、医疗早期预警、自动驾驶 |
| **3. 联邦学习、隐私与公平** | 异构/基础设施缺失环境下的个性化 FL、用户中心聚合、后门持久性、LDP 对公平的影响 | RWS‑ADMM、User‑Centric FL、Chameleon、Local Differential Privacy (LDP) 分配、SAFE (Shard‑Graph) | 移动边缘计算、智能医疗、智能制造 |
| **4. 可解释性、因果推断与偏差治理** | 高维生物数据的因果网络、真值发现偏差、真值发现公平性、因果语义通信、动态因果图学习 | CIMLA、CSC、Truth‑Discovery bias analysis、Causal Semantic Communication (CSC) | 基因调控网络、数字孪生、众包标注、工业控制 |
| **5. 生成模型与合成数据** | 多模态/离散表格合成、光学神经网络、元流动、潜在流动、Diffusion‑based 逆设计、图生成算法 | CoDi、RubikONNs、Directed Chain GAN、Score‑Difference Flow、Latent Traversals、Diffusion Metasurface Design | 金融时间序列、元表面设计、图结构学习 |
| **6. 领域专用智能系统** | 股票预测、数字孪生、医疗保险费用预测、长尾查询检索、早期脓毒症预测、垃圾分类、车道变换意图、WiFi 透墙检测、RFI 抑制 | Tensor Network、CSC、Gradient Boosting、GARCIA、NPRL、GULP、Lane‑Change TCN‑ATM、ALPD、Auto‑Encoder RFI | 金融、智慧城市、健康护理、交通、物联网 |
| **7. 鲁棒性与安全防御** | 对抗训练、量化网络、Lyapun鲁棒性、后门持久、模型提取、噪声攻击防御 | Anti‑Adversaries + Adversaries、Deeply Quantized NN、LyaDEQ、Chameleon、Model‑Extraction Attack, S‑Lipschitz Ensemble Certification | 计算机视觉、嵌入式系统、联邦学习、控制系统 |
| **8. 基础工具、分析与平台** | 学习轨迹与泛化、真值发现公平、张量网络结构搜索、机器学习异常堆栈分析、生命周期管理、可解释性评估 | Learning Trajectories, TnALE, Stack‑Trace Mining, VeML, Certifying Ensembles, DuETT, TABLET, Connector | 软件工程、平台研发、模型管理 |

---

## 二、代表性工作细分解读  

### 1. **量子/张量网络与新模型结构**  

| 论文 | 核心贡献 | 方法要点 | 实验/数据 | 亮点 |
|------|----------|----------|-----------|------|
| **[1] The cross‑sectional stock return predictions via quantum neural network and tensor network** | 首次系统评估量子神经网络（QNN）和量子‑启发式张量网络（TN）在日本股市的横截面收益预测能力。 | QNN 适用于 NISQ 设备；TN 采用张量分解实现非线性特征捕获。 | 与线性回归、普通神经网比较；构建投资组合评估风险‑调整收益。 | TN 在最新市场环境下明显优于经典基线；QNN 在风险‑调整收益上虽不及经典 NN，但在波动市场表现出更强的非线性适应性。 |
| **[25] Alternating Local Enumeration (TnALE): Solving Tensor Network Structure Search with Fewer Evaluations** | 提出 TnALE——通过交替局部枚举显著降低张量网络结构搜索的评价次数。 | 将结构变量分块局部枚举，理论上将评估复杂度从 Ω(2ⁿ) 降至 O(N²R)。 | 在 11 个真实数据集上对比 TNLS，验证评估次数削减 10‑100 倍仍能找到高质量 TN‑rank 与排列。 | 为张量网络在实际机器学习任务中实现可扩展搜索提供了可行路线。 |
| **[16] Lyapunov‑Stable Deep Equilibrium Models** | 将 Lyapunov 稳定性理论引入 DEQ，构造 LyaDEQ，保证固定点在小扰动下不失稳。 | 通过 Lyapunov 函数约束 DEQ 层；随后正交化后层以防止相邻固定点过于接近。 | 在 CIFAR‑10、SVHN 等标准对抗攻击基准上实现 30%+ 稳健性提升；可与对抗训练进一步叠加。 | 为隐式网络提供了第一个可证明的鲁棒性理论框架。 |
| **[15] Communication‑Constrained Bandits under Additive Gaussian Noise** | 在通信受限、噪声扰动的分布式多臂赌博机设定下给出信息论下界并提出匹配算法 UE‑UCB++. | 采用多阶段策略：均匀探索 → 基于探索结果优化编码 → UCB 细化。 | 通过理论下界 Ω(√(KT/(SNR ∧1))) 与实验验证，证明算法接近最优。 | 为边缘智能场景（IoT 设备受限上传）提供了完整的上/下界闭环分析。 |
| **[30] Latent Traversals in Generative Models as Potential Flows** | 将潜在空间遍历建模为物理潜在势流，学习 PDE 形式的潜在势以实现解耦、可解释的潜在移动。 | 多势函数 + 分类器约束实现语义一致性；潜在流通过梯度下降实现。 | 在 CelebA、3D‑Shapes 等数据上实现更高的潜在解耦度和生成质量。 | 提供了生成模型潜在空间的连续动力学解释，连接了最优传输、神经网络与物理流体模型。 |
| **[41] Diffusion Probabilistic Model Based Accurate and High‑Degree‑of‑Freedom Metasurface Inverse Design** | 首次将扩散概率模型用于电磁超材料逆设计，克服 GAN 不稳定问题。 | 学习从结构到高斯噪声的马尔可夫过程；逆向去噪生成满足 S‑参数的元胞。 | 与 GAN 基线相比在收敛速度、生成精度、质量上均有显著提升。 | 为高维物理逆设计提供了更稳健的生成框架。 |

### 2. **强化学习理论、方法与安全**  

| 论文 | 核心贡献 | 方法要点 | 实验/数据 | 亮点 |
|------|----------|----------|-----------|------|
| **[3] Fulfilling Formal Specifications ASAP by Model‑free Reinforcement Learning** | ASAP‑Phi 框架引入分段奖励，使 RL 代理在满足形式化规范的同时尽快完成任务。 | 采用软 Actor‑Critic (SAC) 或 DDPG；高奖励给满足规范的轨迹，低奖励对未满足的轨迹进行量化。 | 在 7 大公开基准（如 Mujoco、Robot‑Gym）上实现 97% 任务成功率，显著快于基线。 | 首次在模型无关的 RL 中提供“尽快满足规范”的理论保证。 |
| **[9] Proto‑Value Networks: Scaling Representation Learning with Auxiliary Tasks** | 将原始的 Proto‑Value Functions（马哈德文）推广为深度辅助任务，实现大规模表示学习。 | 基于后继测度构造无限辅助任务集合；结合 off‑policy 学习实现线性近似。 | 在 Arcade Learning Environment（8M 交互）上仅用线性层即可达接近 DQN 的表现。 | 证明大量辅助任务可在不增加网络规模的情况下提升表示质量。 |
| **[14] A Multi‑Task Approach to Robust Deep Reinforcement Learning for Resource Allocation** | 将 Elastic Weight Consolidation (EWC) 与 Gradient Episodic Memory (GEM) 融入 Actor‑Critic，针对罕见“黑天鹅”事件的资源调度进行稳健学习。 | 多任务学习框架保留关键旧任务信息，防止灾难性遗忘；对比数据增强方法。 | 在通信系统模拟的稀有故障场景中实现显著的鲁棒提升（成功率提升 30%+）。 | 为关键行业（医疗、航空）中对异常事件的 RL 抗风险提供了实用方案。 |
| **[26] Proximal Curriculum for Reinforcement Learning Agents** | 受“最近发展区”（ZPD）启发，提出 ProCuRL 自动生成适度难度的任务 curriculum。 | 基于学习进度函数动态调节任务难度；提供理论上对任务难度的上、下界。 | 在 Mini‑Grid、Meta‑World 等多任务环境中比基线自动 curriculum 提升收敛速度 2‑3 倍。 | 为无监督任务调度提供了可解释的数学框架。 |
| **[21] Contrastive Energy Prediction for Exact Energy‑Guided Diffusion Sampling in Offline RL** | 引入 Contrastive Energy Prediction (CEP) 让离线 RL 中的扩散采样能够精确遵循能量函数指导。 | 对中间指引分布给出闭式解；使用对比学习逼近能量梯度。 | 在 D4RL 基准（HalfCheetah、Ant）上超过 SAC、CQL 等最新方法 5%‑10%。 | 将能量‑引导采样与离线 RL 完全对齐，为高维连续控制提供新采样技术。 |
| **[7] Combining Adversaries with Anti‑adversaries in Training** | 在对抗训练中加入“反对抗”样本，使模型在公平性、鲁棒性、泛化之间取得更好折衷。 | 为每个样本设定不同的扰动方向与幅度；使用元学习自动调节组合权重。 | 在噪声标签学习、类别不均衡任务上实现 fairness‑robustness trade‑off 的理论与实证提升。 | 打破了单纯对抗扰动的训练范式，为公平机器学习提供新思路。 |
| **[20] Loss‑ and Reward‑Weighting for Efficient Distributed Reinforcement Learning** | 提出两种基于奖励或损失加权的梯度合并策略，使分布式 RL 中不同环境的学习信息得到差异化利用。 | R‑Weighted：梯度乘以相对奖励比例；L‑Weighted：梯度乘以相对损失比例。 | 在 Atari、MuJoCo 多环境实验中提升样本效率 30%‑45%。 | 为多智能体或多任务分布式 RL 提供了轻量化的协同学习机制。 |
| **[33] Towards Theoretical Understanding of Inverse Reinforcement Learning** | 给出有限时域、生成模型下可行奖励集合的下界并提供匹配的上界（US‑IRL），填补 IRL 样本复杂度理论空白。 | 引入 PAC 视角，推导 Ω(H³SA/ε²) 的样本下界；US‑IRL 通过均匀采样实现该上界。 | 在 GridWorld、Mini‑CartPole 等小规模 MDP 上验证紧致性。 | 为安全关键领域的 IRL 提供了理论可靠性保证。 |

### 3. **联邦学习、隐私与后门**  

| 论文 | 核心贡献 | 方法要点 | 实验/数据 | 亮点 |
|------|----------|----------|-----------|------|
| **[5] Mobilizing Personalized Federated Learning in Infrastructure‑less and Heterogeneous Environments via Random Walk Stochastic ADMM** | 通过 **RWS‑ADMM** 让移动服务器在无基础设施、数据异构的 FL 场景下实现快速收敛与个性化。 | 随机游走决定服务器位置；硬不等式约束代替全局一致性；局部近似求解 + 随机梯度。 | 在 FEMNIST、Shakespeare 两大异构数据集上相较 FedAvg、FedProx 下降 30%+ 收敛时间。 | 对边缘设备、无人机网络等移动 FL 场景提供了实用的算法框架。 |
| **[29] User‑Centric Federated Learning: Trading off Wireless Resources for Personalization** | 基于梯度相似性设计用户中心聚合规则，实现 **个性化** 模型同时降低通信开销。 | 利用梯度上界构造加权聚合；引入用户聚类的通信‑高效
