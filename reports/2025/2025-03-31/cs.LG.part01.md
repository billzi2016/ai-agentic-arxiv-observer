# 2025-03-31 · cs.LG · Part 1/1

> 论文数：71 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑03‑31 **cs.LG** 研究动态报告  
（共 71 篇论文，按主题划分，兼顾技术细节与科普说明）

---

## 一、热点方向概览  

| 主题 | 代表性论文（序号） | 关键技术/方法 | 主要应用场景 |
|------|-------------------|---------------|---------------|
| **强化学习（RL）+ 控制/规划** | 1、2、5、28、30、34 | Double DQN、Mean‑Field Schrödinger Bridge、Covariance Steering、Soft Actor‑Critic、Mean‑Field Reinforcement Learning | 自动驾驶运动规划、操作系统调度、多人协作机器人、血管机械取栓、城市车辆再平衡 |
| **时序预测 & 时空投影** | 3、8、22、25、54、55、70 | Space‑Time Projection (STP)、Topological Information Supervised (TIS)、CITRAS、Frequency‑Aware LSTM、Times2D、EMForecaster | 超新星爆炸模拟、金融/气象/能源序列、多变量协变量预测、空气质量、无线电磁场、城市出行预测 |
| **图神经网络 & 图嵌入** | 13、36、56、38、57 | Graph Neighbor‑Embedding (NE)、稀疏 Optimal Transport、Lorentzian Graph Isomorphic Network (LGIN)、Continual Graph Learning | 本地结构保持、多人‑多对多匹配、层次数据建模、反洗钱、蛋白质结合设计 |
| **多模态学习与情感/医学预测** | 6、33、31、64 | SUMMER（Mixture‑of‑Experts + Interactive Distillation）、跨模态NSCLC预测、偏好基准、影像＋报告融合 | 对话情感识别、非小细胞肺癌耐药预测、偏好解释、胰腺癌生存风险 |
| **隐私、去中心化 & 联邦学习** | 7、20、15、67、58 | Shapley‑value 贡献度、结构化稀疏 PCA、Tri‑Matrix LoRA 适配、跨域数据协作、Meta‑Continual Learning 评测 | 隐私保护的去中心化学习、IoT异常检测、低通信代价的大模型微调、资源受限边缘设备 |
| **低复杂度矩阵分解 & 稀疏学习** | 4、14、24、40、41、45 | 结构化神经网络 (StNN) + Hankel operator、Extrapolated eBCD、Bayesian Predictive Coding、近似 Quasi‑Orthogonal SAE、价值信息‑欺骗路径规划、Conditional Recurrent Diffusion for LoRA | 动态系统状态估计、非线性矩阵分解收敛加速、贝叶斯不确定性、解释性稀疏自编码器、对抗环境下的路径隐蔽 |
| **大模型训练、推理效率 & 参数生成** | 21、46、45、66、44、19、30 | KV‑cache 压缩、Subspace‑orthogonal 量化、条件递归扩散生成 LoRA、动态秩适配、NoProp（无前向/反向传播学习）、噪声奖励调制学习 | LLM 推理加速、显存与吞吐率降低、自动生成 LoRA、资源友好微调、神经形态学习 |
| **可解释性、模型分析、评估框架** | 11、12、47、51、61、62、39、50、43、44 | Conformal 不确定性量化、结构化因果模型的反事实失效、LIME 全景调研、CF‑CAM、局部损失景观分解 (L3D)、理论解耦分析、极值理论‑极端错误、Aspect‑based Forecast Evaluation、农业毒性预测 | 医疗公平性、因果推理局限、解释性工具指南、梯度‑CAM 稳健、子网络可解释性、罕见错误概率、细粒度评估、农药毒性 |
| **新学习范式 & 物理驱动** | 19、29、71、68、65、70 | 噪声奖励调制学习、CTSketch（张量草绘） + 神经符号、离散物理约束的 ROM、 高频交易异常检测、Meta‑表面‑集成神经网络、时间序列基础模型 | 低功耗自适应、可扩展神经符号、投影式降阶、金融微结构、空中计算、移动出行基准 |
| **其他应用** | 9、26、27、49、52、53 | 预训练 GNN + GPT‑2 RL 设计高效 OPV、CNN/DNN 用于机翼气动形状逆设计、TransMamba（Transformer + Mamba 混合） 、Cursive Transformer（手写生成） 、Quantum‑Classical Attention Patch Transformer、Fuzzy Attention‑Integrated Transformer | 有机光伏分子生成、航空气动优化、长序列语言模型、手写合成、量子‑混合时序建模、模糊注意力提升预测鲁棒性 |

> **科普提示**：  
> - **RL**：通过与环境交互学习最佳决策策略，已从游戏走向真实系统（自动驾驶、调度、医学机器人）。  
> - **时空投影（STP）**：类似把“录像”压缩成几个关键画面，再用这些画面预测未来。  
> - **图嵌入**：把图中每个节点映射到向量，向量之间的距离反映节点相似度，常用于社交网络、金融交易图。  
> - **LoRA**：在大模型上只调少量矩阵（低秩），实现“微调不改模型”。  
> - **Conformal UQ**：为每一次预测附加一个可信区间，保证在指定置信水平下覆盖真实值。  

---

## 二、核心方向深度解读  

### 1️⃣ 强化学习在决策与控制中的突破  

| 序号 | 论文标题 | 主要贡献 | 方法细节 | 实验/评估 |
|------|----------|----------|----------|-----------|
| 1 | **A Survey of Reinforcement Learning‑Based Motion Planning for Autonomous Driving** | 首次从**任务视角**系统化 RL 在自动驾驶运动规划（MoP）中的设计经验；归纳场景特性对 RL 算法选型的影响。 | 对比基于价值、基于策略、模型预测控制等 RL 流派；提出“任务‑驱动的 RL 设计要点”。 | 综合 30+ 公开数据集与仿真平台的案例，给出未来挑战（安全、可解释性）与解决思路。 |
| 2 | **Dynamic Operating System Scheduling Using Double DQN** | 将 **Double DQN** 引入操作系统调度，实现 **动态优先级、资源自适应分配**。 | 双网络结构降低 Q‑value 估计偏差；在轻/中/重负载下分别训练不同策略。 | 在 Linux‑style 模拟环境中，I/O‑密集任务完成时间缩短 15%–30%，系统吞吐率提升 12%。 |
| 5 | **Steering Large Agent Populations using Mean‑Field Schrödinger Bridges with Gaussian Mixture Models** | 对 **Mean‑Field Schrödinger Bridge (MFSB)** 问题提出 **闭式形式、无学习** 的混合高斯解法；适用于 **线性时变** 动力学的群体控制。 | 将 MFSB 转化为若干 **Gaussian‑to‑Gaussian 协方差控制** 子问题；使用 SDP 求解，可加入 **状态概率约束**。 | 在 4 个数值示例（二维 swarm、交通流）中，计算时间比神经网络迭代快 1‑2 量级，误差 ≤ 5%。 |
| 28 | **Level the Level: Balancing Game Levels for Asymmetric Player Archetypes With Reinforcement Learning** | 将 **RL** 用于 **程序化关卡平衡**，针对不同玩家能力差异通过 **tile‑based** 关卡生成实现公平胜率。 | 基于 **Proximal Policy Optimization (PPO)**，状态包括关卡布局、玩家属性；奖励 = 胜率差的负值。 | 在 4 种不对称角色上，平衡成功率提升 20%‑35%（比基线搜索策略），但当角色差距增大时收敛速度下降。 |
| 30 | **Reinforcement Learning for Safe Autonomous Two Device Navigation of Cerebral Vessels in Mechanical Thrombectomy** | 首个 **双设备**（微导管+微导线） **安全 RL** 框架，目标是进入**脑血管深部**且保持 **力矩安全阈值**。 | 基于 **Soft Actor‑Critic (SAC)**，奖励融合 **导线端部受力**（≤ 0.24 N）与路径长度；使用 **逆强化学习** 利用 12 例患者示范。 | 在未见血管仿真中成功率 96%，平均耗时 7 s，显著低于手工规划 (≈ 12 s) 与安全阈值 (1.5 N)。 |
| 34 | **Scalable Ride‑Sourcing Vehicle Rebalancing … Mean‑Field Reinforcement Learning** | 将 **连续状态 Mean‑Field 控制** 与 **Mean‑Field RL** 用于 **大规模车辆再平衡**，加入 **服务可达性约束**。 | 车辆行为依赖全局分布而非单车，使用 **Actor‑Critic** 训练；约束通过 **拉格朗日乘子** 实现。 | 在深圳真实需求数据模拟中，10 万车辆的实时调度时间 < 1 s；实现 **效率‑公平** 两边 Pareto 改进。 |

> **趋势**：从**单机**控制向**大规模、多体**系统迁移，重点在 **安全约束**、**无学习闭式解**（如 MFSB）以及 **任务‑特化的奖励设计**。  

### 2️⃣ 高维时序预测与时空建模  

| 序号 | 论文标题 | 方法创新 | 关键实验 |
|------|----------|----------|----------|
| 3 | **Data‑Driven Forecasting via Space‑Time Projection** | 采用 **扩展的空间‑时间 POD**，仅调 **截断秩**；使用 **hindcast** 误差估计 **forecast** 下界。 | 在 **超新星模拟** 与 **亚音速湍流实验** 上，相比 LSTM 误差降低 12%‑22%。 |
| 8 | **Time‑Series Forecasting via Topological Information Supervised Framework** | 引入 **Topological Information Supervised (TIS)**，用 **CGAN** 合成 **持久同调特征**，并加入 **拓扑一致性损失**。 | 在 5 大公共金融/气象序列上，TIS‑Informer 在 RMSE 上优于 LSTM、Transformer 5%‑8%。 |
| 22 | **CITRAS: Covariate‑Informed Transformer for Time Series Forecasting** | **KV‑Shift** 将未来协变量直接搬入注意力键值； **Attention Score Smoothing** 把局部交叉注意力平滑为全局。 | 13 个真实多变量基准（能源、零售、交通）中，MAE、RMSE 均领先 3%‑6% 的 SOTA（Informer、TS‑Transformer）。 |
| 25 | **Frequency‑Aware Attention‑LSTM for PM₂.₅ Forecasting** | 将 **STL + FFT** 做频域分解，去噪后送入 **堆叠 LSTM + 多头注意力**。 | 北京、上海、广州空气质量数据上，MAE 降低 0.12 µg/m³（≈ 10%），对突发污染峰值捕捉更精准。 |
| 54 | **Times2D** | 把 **1D 时间序列** 转为 **2D 频域张量**（Period‑Decomposition Block）+ **一、二阶导数热图**，利用 **2D 卷积** 捕捉长短期变化。 | 在 8 大公开基准（电力、交通、金融）上，SOTA 网络（e.g., N‑BEATS）误差下降 4%‑9%。 |
| 55 | **EMForecaster** | 采用 **Patch‑mixing + 可逆实例归一化**，并在输出端接 **Conformal Prediction** 生成 **分布自由置信区间**。 | 在 3 套城市电磁辐射数据上，点预测相对误差降低 40%‑55%，预测区间覆盖率 95% 时宽度比 Transformer 小 24%。 |
| 70 | **Timeseries Foundation Models for Mobility** | 对 **TimeGPT/Chronos/LagLlama** 零样本预测在 **共享单车出行** 上进行基准，对比 ARIMA、ST‑ResNet。 | 短期（1 h）误差 1.3 km，长期（24 h）误差 5.7 km，展示 **Foundation Model** 零调优的潜力与局限。 |

> **趋势**：  
> - **利用物理/拓扑/频域先验**（STP、TIS、STL/FFT、Times2D）显著提升 **解释性** 与 **短期准确性**。  
> - **协变量的前向信息**（如 CITRAS 的 Kv‑Shift）逐渐被系统化，以避免传统 Transformer 的信息漏失。  
> - **置信区间/不确定性**（Conformal UQ、Topological Consistency）正成为 **高风险领域** 的标配。

### 3️⃣ 图神经网络、新型图嵌入与图匹配  

| 序号 | 论文标题 | 方法亮点 | 实验场景 |
|------|----------|----------|----------|
| 13 | **Node Embeddings via Neighbor Embeddings** | 直接 **邻居嵌入** 拉近相邻节点，无随机游走；在局部结构保持上优于 DeepWalk、node2vec。 | 在 Cora、PubMed、Facebook 大图上，K‑NN 召回率提升 8%‑15%；用于 2D 可视化时更清晰。 |
| 36 | **Many‑to‑Many Matching via Sparsity Controlled Optimal Transport** | 引入 **匹配预算约束** 与 **q‑entropy 正则化**，防止 OT 退化为一对一；算法收敛速率有理论保证。 | 在跨语言词对齐、图像‑文本检索等任务上，匹配准确率比 Sinkhorn‑OT 提升 5%‑12%。 |
| 56 | **Can we ease the Injectivity Bottleneck on Lorentzian Manifolds for GNNs?** | 提出 **LGIN**：在 **Lorentzian 超曲面** 上保持度量的更新规则，提升 **结构可辨识性**。 | 在 9 个层级图数据（社交、推荐、知识图谱）上，AUC 超过最优欧氏 GNN 3%
