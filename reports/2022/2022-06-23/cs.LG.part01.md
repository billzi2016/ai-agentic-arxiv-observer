# 2022-06-23 · cs.LG · Part 1/1

> 论文数：53 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑06‑23 **cs.LG** 研究动态报告  
（共 53 篇论文，全文基于原始摘要撰写，未添加任何未出现的信息）

---

## Ⅰ. 研究热点概览

| 热点方向 | 代表性论文（编号） | 关键创新点 |
|----------|-------------------|-----------|
| **递归与层次强化学习** | 1、8、9、25、34、35 | 将递归结构、线性函数逼近、约束优化、状态空间模型等引入 RL，首次实现 **递归 MDP（RMDP）** 理论收敛、**最小化 regret 的线性 MDP**、**Critic‑Guided Action Redistribution**、**部分可观测环境的模型学习** 与 **约束 RL 的模型无关算法** |
| **联邦学习 / 分布式优化** | 3、7、23、29、49 | **EAFO** 通过自适应本地更新与参数压缩平衡通信‑计算‑精度；**预训练在非 i.i.d. 场景下显著缩小 FL 与中心学习差距**；**EFFGAN** 用局部专家生成器集合化解 client drift；**FPGA‑ML 代码设计** 将 TinyML 基准迁移至硬件；**量化联邦贝叶斯学习** 在 F‑RAN 中实现低通信代价的内容流行度预测 |
| **不确定性校准 & 可靠性** | 5、13、37、52 | **Modular Conformal Calibration (MCC)** 可把任意回归模型转化为校准概率模型并提供有限样本保证；**几何距离校准** 用训练样本几何信息提升实时不确定性估计；**STIR** 度量两网络共享不变性以量化鲁棒性；**WeShort** 通过残差层结构抑制 OOD 过置信号 |
| **图神经网络 & 表征学习** | 27、38、39、40、41、44、45、46、58（实际编号 33、38 等） | **GNN 预测离子液体活度系数**、**Affinity‑Aware GNN** 将随机游走亲和度特征融入消息传递并在 OGB‑LSC‑PCQM4Mv1 上创纪录；**相似性驱动的正实例采样** 解决对比预训练的正样本质量问题；**Task‑Adaptive Few‑shot Node Classification** 用节点/类别/任务三级适配提升长尾节点分类；**Equiformer** 用 SE(3)/E(3) 等变操作改写 Transformer 以处理 3D 原子图；**ScaLed** 用稀疏围绕子图实现大规模链接预测 |
| **生成模型、密度估计 & 少样本学习** | 14、15、30、31、47、48 | **LED** 将 GAN 与 flow‑based生成器结合，实现高质量采样与精确密度估计；**NPC‑LV** 只用无监督生成模型构建压缩器，实现“压缩即分类”并在极少标注情形下超越监督基线；**Video PreTraining (VPT)** 用少量标注的逆动力学模型为海量无标签视频打标签，得到具备零‑shot 能力的行为先验；**Quant‑BnB** 通过特征分位数划分搜索空间，得到可处理连续特征的最优决策树；**Indecision Trees** 将不确定性显式建模并输出可解释的论证结构 |
| **自动化机器学习与工具平台** | 4、29、43、51 | **pyKT** 为深度知识追踪提供统一数据预处理、评估协议和 10 种基线实现；**Open‑source FPGA‑ML** 将 TinyML 基准完整流水线（量化‑训练‑部署）开源；**STREAMLINE** 构建透明、端到端的 AutoML 流程并兼容多种模型解释；**MTPP‑Missing** 提出基于变分推断的无监督缺失事件建模框架 |
| **公平性、因果解释 & 可靠决策** | 2、11、20、22、24、28、42 | **Spatial distribution shift** 实证表明公平度在州际人口分布变动下剧烈波动；**解释性因果效应** 通过“理想实验”定义局部与全局因果贡献；**Invariant Causal Mechanisms** 通过分布匹配学习不变表示，提升跨域泛化；**Backward Baselines** 提供检测模型是否只在“复述过去”的统计基准；**OMGP** 为复合机体的振动特征提供统一 “form”；**Convex Chasing with Black‑Box Advice** 给出一致性‑鲁棒性权衡的两种新算法；**Choice‑Based Borda Count** 在选择数据上实现极快且最优的 Top‑K 恢复 |
| **对抗训练 & 鲁棒优化** | 50、51 | **InfoAT** 依据信息瓶颈原理挑选互信息大的“硬样本”增强对抗训练；**MTPP‑Missing** 在不完整的连续时间序列上实现无监督缺失事件插补，间接提升时序鲁棒性 |
| **跨模态感知与情感计算** | 53 | **MuSe‑2022** 三大子赛分别针对幽默检测、细粒度情感反应和应激情绪的连续预测，提供 LSTM 基线并发布多模态特征集合 |

> **总体趋势**：  
> 1. **递归结构与约束的 RL** 正在突破传统 Markov 假设，提供更强的表达能力并实现理论最优性。  
> 2. **联邦学习** 正从单纯的参数平均向 **预训练、压缩、生成模型** 多维度优化，兼顾通信效率与模型性能。  
> 3. **不确定性校准** 与 **后验解释** 越来越多地结合几何、对偶优化与因果视角，以提升模型在安全关键场景（OOD、决策、隐私）中的可靠性。  
> 4. **图神经网络** 正在突破消息传递步数的限制，借助 **随机游走亲和度**、**等变特征** 与 **正样本采样策略** 实现更高效、更具可解释性的图表征。  
> 5. **生成模型的密度估计** 与 **少样本学习** 通过 **流模型**、**压缩理论** 与 **对比学习** 的深度融合，正在形成一个统一的 “生成‑推断‑评估” 生态。  
> 6. **自动化平台化**（pyKT、STREAMLINE、FPGA‑ML）持续降低科研与工业落地的门槛，推动 reproducibility 与跨领域复用。

---

## Ⅱ. 细分方向深度报告

### 1. 递归与层次强化学习

| 编号 | 关键贡献 | 方法要点 | 适用场景 |
|------|----------|----------|----------|
| **1** “Recursive Reinforcement Learning” | **递归 MDP (RMDP)**：把环境建模为多层 MDP 的递归调用，等价于 **probabilistic pushdown system**，能够直接表达带栈的程序控制流。 | 提出 **Recursive Q‑learning**（模型自由）并证明在 **有限、单入口‑单出口** 以及 **确定性多出口** RMDP 上收敛。 | 程序化决策、可调用子任务的机器人控制、递归程序的策略优化。 |
| **8** “Nearly Minimax Optimal RL with Linear Function Approximation” | 对 **线性 MDP** 给出 **最小化 regret** 的 **LSVI‑UCB⁺**，实现 **\(\widetilde{O}(Hd\sqrt{T})\)** 上界，几乎匹配已知下界。 | 采用 **加权岭回归 + Bernstein‑type 探索奖励**，并创新 **椭圆势自归一化界** 与 **校正项的细致分析**。 | 高维特征空间下的离线/在线 RL（如机器人、推荐系统）。 |
| **9** “CGAR: Critic Guided Action Redistribution” | 发现在 **off‑policy actor‑critic** 中，**Critic** 的 Q 值对期望回报的贡献不低于 **Actor**，因而可用作 **动作再分配** 的信号。 | **CGAR** 用 Critic 预测的 Q 值对 Actor 采样的动作进行重加权，显著提升 **样本效率**；在 **MuJoCo** 任务上实现 SOTA。 | 连续控制、机器人运动学习、需要高效探索的 RL 场景。 |
| **25** “Reinforcement Learning under Partial Observability Guided by Learned Environment Models” | 将 **Q‑learning** 与 **IoAlergia**（MDP 学习算法）结合，在 **部分可观测** 环境中通过 **学习的抽象状态** 替代显式记忆。 | 通过在学习到的 MDP 上 **模拟新经验** 来补足历史信息，无需 RNN 或外部记忆。 | 传感器缺失、隐蔽系统的控制（如网络安全、自动驾驶）。 |
| **34** “Provably Efficient Model‑Free Constrained RL with Linear Function Approximation” | 第一次在 **约束 MDP**（奖励 + 公用约束）中给出 **模型无关** 的 **sublinear regret 与约束违规** 上界 **\(\tilde{O}(\sqrt{d^3 H^3 T})\)**。 | 将 **primal‑dual** 融入 **LSVI‑UCB**，并用 **soft‑max** 代替贪心策略以满足 **uniform concentration**。 | 安全关键 RL（如医疗、工业），需要同时满足性能与约束。 |
| **35** “On the Parameterization and Initialization of Diagonal State Space Models” | 系统化 **Diagonal SSM (DSS / S4D)** 的参数化与初始化，证明 **对角化** 仍可保持 **S4** 的长程依赖核，且实现 **仅两行代码** 的核计算。 | 通过 **HiPPO 矩阵近似** 进行初始化，展示在 **Long‑Range Arena**、图像、音频、医学时序上 SOTA。 | 替代 RNN/Transformer 的高效序列模型，适用于资源受限的 Edge 设备。 |

> **共性**：这些工作都在 **“扩展 RL 的可表达能力”**（递归、线性逼近、约束、部分可观测）上进行理论与算法创新，同时提供 **收敛/ regret / 约束** 的显式保证。  
> **差异**：1) 1 侧重 **递归调用结构**；2) 8、34 关注 **线性函数逼近下的 regret**；9 提出 **Critic‑驱动的动作再分配**；25 用 **环境模型学习** 替代记忆；35 则从 **序列建模视角** 为 RL 提供新型函数近似器。

---

### 2. 联邦学习与分布式优化

| 编号 | 关键贡献 | 方法要点 | 评价/实验 |
|------|----------|----------|----------|
| **3** “Efficient Adaptive Federated Optimization (EAFO)” | 同时自适应 **本地更新次数** 与 **参数压缩率**，在 **通信‑计算‑精度** 三者之间实现动态平衡。 | 将 **局部梯度步数** 与 **压缩系数** 视为可调变量，利用 **误差上界** 指导自适应更新。| 在多个 FL 基准上比最先进算法 **收敛更快、精度更高**。 |
| **7** “On the Importance and Applicability of Pre‑Training for FL” | 系统实验表明 **预训练**（真实、合成或去中心化）能显著缩小 **FL 与中心学习的性能差距**，尤其在 **非 i.i.d.** 场景。 | 探索 **Synthetic‑Data、去中心化预训练**，并发现预训练使 **全局模型落入同一 loss basin**，提升聚合稳态。 | 在多个视觉基准上实现 **接近中心学习的精度**；但 **未消除本地漂移**。 |
| **23** “EFFGAN: Ensembles of fine‑tuned federated GANs” | 通过 **本地专家生成器集合（Ensemble）** 解决 **client drift & mode collapse**，支持 **大量本地 epoch**，提升通信效率。 | 每个客户端独立训练 GAN，随后在服务器端 **微调** 并 **集成**。 | 在标准图像基准上显著优于已有联邦 GAN，**通信轮数仅为 1/5**。 |
| **29** “Open‑source FPGA‑ML codesign for the MLPerf Tiny Benchmark” | 完整 **从量化感知训练 → HLS → FPGA 实现** 的开源工作流，针对 **keyword spotting、anomaly detection、image classification** 进行 **<20 µs** 延迟、**<30 µJ** 能耗的实现。 | 使用 **hls4ml、FINN**，提出 **通用优化与空间数据流架构**，并在 **Pynq‑Z2** 与 **Arty A7‑100T** 上部署。 | 获得 **MLPerf Tiny** 多项子任务的最高分数，推动 TinyML 硬件生态。 |
| **49** “Content Popularity Prediction Based on Quantized Federated Bayesian Learning in Fog RAN” | 将 **Gaussian Process** 结合 **贝叶斯学习** 与 **量化联邦学习**，在 **F‑RAN** 场景实现 **高精度–低通信** 的内容流行度预测。 | 使用 **SVRG‑HMC** 近似后验；梯度在客户端 **量化编码** 后上传。 | 仿真表明在同等通信预算下 **预测误差降低 15%**。 |

> **共性**：所有论文均聚焦 **提升分布式训练的效率/鲁棒性**，从 **自适应通信（3）**、**预训练加速收敛（7）**、**模型结构创新（23）**、**硬件‑软件协同设计（29）**、**贝叶斯推断与量化通信（49）** 五个维度展开。  
> **趋势**：联邦学习正从 **“仅共享模型参数”** 向 **“共享预训练知识、生成模型、贝叶斯不确定性”** 方向
