# 2020-10-09 · cs.LG · Part 1/1

> 论文数：52 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2020‑10‑09 cs.LG 每日研究动态报告  
**共计 52 篇论文（第 1/1 部分）**  

---

### 一、今日热点方向概览  

| 方向 | 代表性论文（序号） | 关注点 |
|------|-------------------|--------|
| 强化学习 / 控制 | 1、10、11、23、27、33、38、50、52 | 环境设计、价值函数新目标、状态‑动作联合嵌入、信息约束、元‑RL、进化策略增量学习、连续控制的样本效率提升 |
| 图神经网络 & 结构化数据 | 7、18、20、29、30、33、34、45 | 图生成、异构图注意力、超图学习、科学计量、神经架构搜索、IP 相似度、非欧几里得嵌入 |
| 隐私保护 & 公平学习 | 3、6、44、46 | 差分隐私后处理、DP‑LDA、同态加密训练/审计、DP‑FedAvg‑投票 |
| 医疗健康 & 流行病学 | 4、8、12、15、21、40 | 气候‑水文混合模型、COVID‑19 预后、流行病控制优化、血细胞图像诊断、阿片使用障碍预测、基因‑表型跨模态预测 |
| 迁移学习 / 域适应 | 5、24、28、48、22 | 半监督离散变量、因果特征选择、Invariant‑Risk 方法、对抗性域适应、硬负样本对比学习 |
| 优化算法 & 新颖学习框架 | 2、14、16、25、35、36、37、39、41、45 | 非平稳核、线性模式连通、成本感知主动学习、流形自适应、范数自适应 GD、张量编译器、局部线性蒸馏、Mixup 理论、AI 治理、Riemannian retro‑fit |
| 可解释性 / 解释模型 | 17、31、42、13 | 稀疏分子表征、密度异常检测、Box 嵌入可辨性、元学习硬编码/学习的平衡 |  

> **整体趋势**：  
> 1. **RL 环境设计与安全性** 成为新焦点，论文①、③、⑧ 等揭示环境因素对算法稳健性的决定性影响。  
> 2. **图神经网络在科学计量、化学、网络安全等跨学科任务中的渗透**（7、18、29、34），并伴随 **非欧几里得几何**（45）和 **超图**（20）方法的出现。  
> 3. **隐私、可解释、公平** 三大类约束正从理论走向系统实现，DP‑LDA、同态加密、投票‑DP 等方法实现了 **端到端** 的隐私保障。  
> 4. **混合模型（物理+深度）**（4、12、40）继续展示在气候、流行病、基因组等高风险领域的竞争优势。  

下面对每个方向进行**细致展开**，并逐篇指出核心贡献、方法特点、实验对象及创新亮点。

---

## 二、强化学习与控制  

| 序号 | 题目 | 核心贡献 | 方法特点 | 实验场景 / 任务 |
|------|------|----------|----------|-----------------|
| **1** | *Learning to Locomote: Understanding How Environment Design Matters for Deep Reinforcement Learning* | 系统化分析 **RL 环境设计**（状态表征、奖励结构、控制频率、终止条件、课程学习、动作空间、扭矩限制）对学习成功的影响，指出不恰当设计会导致结果脆弱。 | 通过大量物理‑动画仿真对比实验，提出 **environment‑design checklist**。 | 物理驱动的 locomotion（连续动作）任务。 |
| **10** | *Learning Value Functions in Deep Policy Gradients using Residual Variance* | 为 **actor‑critic** 重新定义 critic 目标：学习 **相对价值**（相对于均值的残差），而非绝对价值。| 证明梯度估计一致性；在连续控制基准（MuJoCo）上显著提升收敛速度和稀疏奖励任务的表现。| 连续控制基准（HalfCheetah、Walker等）。 |
| **11** | *Jointly-Learned State‑Action Embedding for Efficient Reinforcement Learning* | 首次在 **state‑action 双嵌入** 上提供理论依据，并结合 **model‑based 环境模型** 生成嵌入。| 统一 **模型‑自由** 与 **模型‑基** 思路；嵌入空间捕捉状态‑动作相似性，适用于离散 & 连续大空间。| 经典 Atari、机器人控制、推荐系统实验显示 2–4× 性能提升。 |
| **23** | *Instance Weighted Incremental Evolution Strategies for Reinforcement Learning in Dynamic Environments* | 提出 **IW‑IES**：在演化策略中引入 **实例权重**（新知识 vs 旧知识）实现快速适应环境变化。| 两种权重计算：**instance novelty** 与 **instance quality**；保持 ES 的并行优势。| 机器人导航、跳阶式 locomotion、MuJoCo 任务的环境切换实验。 |
| **27** | *Deep RL With Information Constrained Policies: Generalization in Continuous Control* | 将 **率失真理论** 引入 RL，构造 **Capacity‑Limited Actor‑Critic (CLAC)**，在信息流受限下学习更具 **泛化** 的策略。| 与 SAC、MIRL 对比，展示在 **训练/测试分布差异** 场景（噪声、动力学改动）下的优势。| 连续控制 Benchmarks（HalfCheetah、Ant）以及扰动环境。 |
| **33** | *Graph Convolutional Value Decomposition in Multi‑Agent Reinforcement Learning* | 引入 **GraphMIX**：使用 **全连接有向图 + 注意力** 将团队 Q‑函数分解为单体 Q，实现精细的 **credit assignment**。| 中央训练、去中心化执行；利用 GNN 做混合层；兼容层次 MARL 框架。| StarCraft II 微观管理（SMAC）多智能体基准，显著超越 QMIX、QTRAN。 |
| **38** | *Characterizing Policy Divergence for Personalized Meta‑Reinforcement Learning* | 将 **逆强化学习** 引入元‑RL，用 **policy divergence** 评估历史任务之间的相似性，从而在 **few‑shot** 环境中实现 **个性化快速适应**。| 基于 **KL‑divergence** 与 **IRL** 计算任务相似度，调度经验采样。| 新设计的导航多环境基准，针对不同动态显示更快收敛。 |
| **50** | *Parameterized Reinforcement Learning for Optical System Optimization* | 将 **离散+连续** 多层光学系统设计建模为 **parameterized RL**，把每层堆叠视作 **参数化动作**。| 指数变换奖励、改进的 **Q‑learning** 变体；学习得到的 Q‑值可解释光学特性。| 多层介质光学堆叠的透射/反射目标，实验表明超越人类专家和朴素 RL。 |
| **52** | *Hindsight Experience Replay with Kronecker Product Approximate Curvature* | 将 **自然梯度**（KFAC）与 **TD3** 融合到 **HER** 中，形成 **TDHER+KFAC**，解决 HER 采样效率低、DDPG 过估计问题。| 采用 **Kronecker‑factor** 近似的二阶信息，加速收敛；兼容离散目标空间的 HER。| OpenAI Mujoco（Fetch、Hand）等稀疏奖励任务，显著提升成功率与收敛速度。 |

### 小结  
- **环境设计**（①）与 **信息约束**（27）被认为是提升 RL 稳定性和跨分布泛化的关键新维度。  
- **价值函数新目标**（10）和 **状态‑动作共享嵌入**（11）提供了更高效的 **critic** 学习路径。  
- **演化策略增量学习**（23）显示了 **黑盒优化** 在动态环境中的可扩展性。  
- **多智能体 GNN 分解**（33）与 **个性化元‑RL**（38）表明图结构与元学习正融合进入 RL 前沿。  

---

## 三、图神经网络与结构化数据  

| 序号 | 题目 | 创新点 | 方法细节 | 评测数据 |
|------|------|--------|----------|----------|
| **7** | *Dirichlet Graph Variational Autoencoder* | 将 **VAEs** 的潜在变量解释为 **图聚类 membership**，把 **重构项** 与 **balanced graph cut** 关联。| 新 GNN 编码器 **Heatts**（泰勒展开热核）提升低频特性；采用 **Dirichlet** 先验约束。| Graph generation & clustering 数据集（COLLAB、PROTEINS）。 |
| **18** | *Meta Graph Attention on Heterogeneous Graph with Node‑Edge Co‑evolution* | 对 **异构图** 同时演化 **节点** 与 **边** 表征，引入 **meta‑graph attention**。| 设计 **CoMGNN** 与时空版 **ST‑CoMGNN**，在注意力层上加入 **节点‑边共演化**。| 两大真实异构图（学术网络、交通网络），显著超越 HAN、HGNN。 |
| **20** | *HyperSAGE: Generalizing Inductive Representation Learning on Hypergraphs* | 首次在 **超图** 上实现 **GraphSAGE‑式** 的 **两层消息传递**，保持 **inductive** 能力。| 支持多种 **聚合函数**（mean、max、attention），实现 **节点‑超边** 双向传播。| 超图基准（Cora‑Hyper、DBLP‑Hyper），在准确率、显著性上领先。 |
| **29** | *Using Graph Neural Networks for Mass Spectrometry Prediction* | 将 **分子图** 直接输入 **GNN** 预测 **LC‑MS** 谱图，优于传统 **fingerprint + NEIMS**。| 采用 **Message‑Passing GNN**，对比 **NEIMS** 及 **Random Forest** 基线。| NIST 17 LC‑MS 数据库，Top‑k 准确率提升约 8%。 |
| **30** | *Smooth Variational Graph Embeddings for Efficient Neural Architecture Search* | 提出 **双侧 VAE**（encoder+decoder）实现 **神经网络架构的平滑嵌入**，实现 **外
