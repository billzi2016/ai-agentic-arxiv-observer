# 2025-03-19 · cs.LG · Part 1/1

> 论文数：59 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑03‑19 cs.LG 研究动态报告  
**共计 59 篇论文**（第 1/1 部分）  
报告结构：

1. **本日热点方向概览**  
2. **代表性工作与核心贡献**（按主题分组）  
3. **新颖方法与技术细节**  
4. **值得关注的趋势与未来展望**  
5. **全文论文清单（标题 + 关键信息）**  

> 本报告全部基于论文摘要，未加入任何外部揣测。专有名词、模型、数据集等全部原文保留。

---

## 1. 本日热点方向概览  

| 方向 | 涉及篇数 | 研究焦点 |
|------|----------|----------|
| **在线学习 / 多臂赌博（Bandits）** | 1 | 预算受限的对抗性 Bandit（BwK）新基准、Earth Mover’s Distance（EMD）约束 |
| **模型压缩、TinyML 与边缘推理** | 2、6、28 | 基于剪枝、稀疏化、LLaMA 大语言模型用于日志异常检测、强化学习中的稀疏网络 |
| **层次强化学习、专家抽象 & 多任务连续控制** | 3、7、14、31、30 | 通过专家提供的抽象模型规划子目标、深度网络层数提升 (最高 1024 层)、记忆迹、软标签模仿学习 |
| **大模型微调、稳健性与奖励模型** | 4、5、41、57 | 扩大监督带宽的隐式 Lipschitz 正则化、微调过程中鲁棒性‑精度权衡、奖励模型方差对 RLHF 收敛的影响 |
| **公平学习 & 联邦学习** | 13、23、27、38、48 | 客户端本地公平约束 (pFedFair)、层级权重收缩 (FedLWS)、全局公平追踪 (MMD)、贝叶斯集合一轮联邦学习、RAG‑驱动的精度规划 |
| **图神经网络、图安全与图量化** | 12、35、55、56、57、43 | GCN 语义 & Clean‑label 后门攻击、网络量化 XNQ、部分等变图网络 (PEnGUiN)、GNN 泛化理论综述 |
| **时间序列与能源预测** | 8、9、17、21、40、34、20 | 基于卫星影像的全球可再生能源时空数据集、知识发现驱动的评估框架、对比预训练的空间上下文、扩散模型驱动的 MPC、正弦周期编码、ImputeGAP 插值库 |
| **多模态 & 基础模型** | 15、37、39、46、33、32、49、52、58 | 连续多模态对比学习、完美对齐理论、隐式函数 Latent Implicit Functions (LIFT)、统一分子潜在扩散 (UAE‑3D)、向量量化患者行为模型、Kolmogorov‑Arnold 网络 (KAN)、单义激活数据选择、Transformer ICL 泛化、Piecewise‑Affine 正则化量化 |
| **物理‑科学机器学习** | 25、46、59 | 聚合态色散（MBD）代理模型、分子 3D 潜在扩散、PINN/DeepONet 预测血管流动 |
| **元学习、偏好学习与决策优化** | 26、41、42、53、54 | 基于 MCTS 的交互式偏好构建、奖励模型方差、LLM 多轮协同推理 (SWEET‑RL)、性能有界在线集成学习、方差平滑的不确定性校准 |
| **理论突破** | 36、58 | 大间隔半空间可复制学习的 Borsuk‑Ulam 关联、PARQ 量化的凸分段正则化理论 |

> 以上热点显示出三个宏观趋势：① **规模化与深度化**（网络层数、模型深度、数据规模）; ② **资源受限与高效推理**（剪枝、稀疏、混合精度、TinyML）; ③ **公平、稳健与可解释**（联邦公平、对抗鲁棒、解释性建模）。

---

## 2. 代表性工作与核心贡献  

### 2.1 在线学习与预算约束  
**[1] A New Benchmark for Online Learning with Budget‑Balancing Constraints**  
- 研究问题：对抗性 **Bandit with Knapsack (BwK)**，在每轮选择动作后同时观测 **reward** 与 **cost**，必须在预算内最大化累计奖励。  
- 关键创新：提出 **Earth Mover’s Distance (EMD)** 为新的比较基准；对任何 **spending pattern** 与 **sub‑pacing** 模式之间的 EMD 为 \(o(T^{2})\) 时，可实现 **sublinear regret**。  
- 具体结果：在 “pacing over windows” 基准下获得 \(\tilde O(T/\sqrt{w}+\sqrt{wT})\) 的上界，并给出匹配下界，证明该算法在该特例下是 **optimal**。  
- 应用场景：自动竞价、预算控制系统。

### 2.2 模型压缩、TinyML 与边缘推理  
**[2] Pruning‑Based TinyML Optimization…**  
- 对 **Electric Vehicle Charging Infrastructure (EVCI)** 的异常检测任务，分别对 **MLP、LSTM、XGBoost** 进行 **Optuna** 超参数搜索、**SHAP** 特征选择和 **unstructured pruning**。  
- 成果：模型体积与推理时延显著下降，性能下降极小，验证 **pruning+FS** 在保证关键异常检测能力的同时提升计算效率。  

**[6] LogLLaMA: Transformer‑based log anomaly detection with LLaMA**  
- 使用 **LLaMA‑2** 先在三大日志数据集的 **normal** 日志上进行 **fine‑tuning**（生成式学习），随后通过 **reinforcement learning** 训练为异常检测判别器。  
- 在 **BGL、Thunderbird、HDFS** 上超越所有已有 SOTA 方法。  

**[28] Multi‑Agent Actor‑Critic with Harmonic Annealing Pruning**  
- 在 **Dynamic Spectrum Access** 场景中，将 **gradual neural network pruning** 融入 **independent actor‑global critic** 框架，提出 **harmonic annealing** 稀疏调度策略。  
- 实验证明在高稀疏度下仍可获得或超越标准 MARL 基线的性能，显著降低边缘设备的计算开销。  

### 2.3 层次强化学习与深度网络规模化  
**[3] Learning with Expert Abstractions for Efficient Multi‑Task Continuous Control**  
- 利用 **human‑provided high‑fidelity abstractions** 形成抽象模型，动态规划产生 **subgoals**，并通过 **optimal state value** 进行稀疏奖励形塑。  
- 在程序化生成的连续控制环境中，比现有 **HRL** 方法在 **sample efficiency、任务完成率、复杂任务可扩展性、零‑shot 泛化** 方面均有显著提升。  

**[7] 1000 Layer Networks for Self‑Supervised RL**  
- 将网络深度提升至 **1024 层**（对比常规 2‑5 层），在 **无示教、无奖励的 goal‑conditioned RL** 环境中，基于 **self‑supervised contrastive RL** 获得 **2‑50×** 的性能提升。  
- 深层网络不仅提升成功率，还改变学习到的行为模式，展示深度对 **探索策略** 的潜在影响。  

**[14] Semi‑Gradient SARSA Routing with Theoretical Guarantee**  
- 解决 **并行服务器动态路由** 的交通控制问题；使用 **generic basis functions** + **Lyapunov + ODE** 分析，实现 **almost‑sure 权重收敛** 与 **交通状态稳定** 的理论保证。  
- 相比神经网络方法，收敛速度显著更快，误差极小。  

**[31] Partially Observable RL with Memory Traces**  
- 引入 **memory traces**（指数移动平均的历史压缩）以代替固定窗口观测；在 **离线策略评估** 上提供 **样本复杂度界**，并在 **在线 RL** 中显示出更高的样本效率。  

### 2.4 大模型微调、稳健性与奖励模型  
**[4] Scaled Supervision is an Implicit Lipschitz Regularizer**  
- 将 **CTR 预测** 视为二分类；通过 **增大监督带宽**（细粒度偏好）理论上对应 **Lipschitz 约束**，实验证明 **scaled supervision** 自动发挥 **隐式 Lipschitz 正则** 效果，提升模型泛化且几乎不需调参。  

**[5] On the Robustness Trade‑off in Fine‑Tuning**  
- 在 **6 个基准数据集、7 种微调策略** 上对 **对抗鲁棒性 vs 准确率** 进行系统评估。  
- 发现 **Peripheral 更新 (BitFit)** 对简易任务的 **Pareto 前沿** 改进最高（>75%），而 **注意力层更新 (Compacter)** 对复杂任务（Caltech‑256、CUB‑200）提升更明显。  
- 鲁棒性随 **Out‑of‑Distribution (OOD)** 性能同步提升，提示微调时需兼顾鲁棒性指标。  

**[41] What Makes a Reward Model a Good Teacher?**  
- 从 **优化视角** 证明 **reward variance** 与 **学习平坦度** 的关系：即便 reward model 完全正确，若其输出方差低，RLHF 的目标函数会出现 **flat landscape**，导致收敛速度极慢。  
- 实验（最高 8B 参数模型）证实 **高方差 reward** 能加速 **reward maximization**，暗示评估 reward model 时不能仅看 **accuracy**。  

### 2.5 联邦学习中的公平、权重收缩与贝叶斯集合  
**[13] pFedFair: Towards Optimal Group Fairness‑Accuracy Trade‑off in Heterogeneous FL**  
- 将 **group fairness** 约束本地化，每个客户端在本地训练时自行加入 **fairness regularizer**，实现 **personalized** 公平-精度最优解。  
- 在计算机视觉任务（图像嵌入）上验证，显著优于全局统一公平约束的基线。  

**[23] FedLWS: Federated Learning with Adaptive Layer‑wise Weight Shrinking**  
- **全局权重收缩**（global weight shrinking）已知可提升泛化。该工作提出 **层级自适应收缩因子**，不依赖代理数据集，且兼顾 **隐私** 与 **层间差异**。  
- 在多场景实验中对比多种 SOTA 方法，表现持续领先。  

**[27] Global Group Fairness in Federated Learning via Function Tracking**  
- 对 **MMD** 全局公平正则化引入 **函数追踪** 机制，仅产生 **极小的通信开销**，并保持 **FedAvg** 的收敛保证。  
- 在加入 **差分隐私** 时，利用 **核卷积** 可直接分析隐私泄露。  

**[38] FedBEns: One‑Shot Federated Learning based on Bayesian Ensemble**  
- 采用 **Laplace mixture** 对各客户端的局部后验进行 **贝叶斯聚合**，一次通信即可得到全局模型。  
- 在多数据集上优于仅使用 **单峰** 近似的基线。  

**[48] RAG‑based User Profiling for Precision Planning in MP‑OTA‑FL**  
- 将 **Retrieval‑Augmented Generation (RAG)** 与 **动态客户端画像** 结合，为 **Mixed‑Precision Over‑the‑Air FL** 提供精细化的 **precision planning**，显著提升用户满意度、能耗节约和全局模型精度。  

### 2.6 图网络、图安全与量化  
**[12] A Semantic and Clean‑label Backdoor Attack against GCN**  
- 在 **graph classification** 场景下，首先进行 **重要性分析**，选取 **语义触发节点**，通过 **clean‑label** 注入，使得 **poisoned** 样本标签不变，仅在触发时改变模型输出。  
- 在多数据集上实现 **≈99%** 攻击成功率，且 **poisoning rate <3%**，对模型正常性能几乎无影响。  

**[35]
