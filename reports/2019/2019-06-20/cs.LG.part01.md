# 2019-06-20 · cs.LG · Part 1/1

> 论文数：30 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2019‑06‑20 cs.LG 研究动态报告（第 1/1 部分，共 30 篇）**  

---

## 1️⃣ 本日热点方向概览  

| 序号 | 主题 | 涉及论文 |
|------|------|----------|
| **A. 数据增强 / 正则化与训练效率** | Mixup‑类数据插值、对抗正则、梯度裁剪、子集选择、批次采样、过滤器裁剪 | 1、2、21、22、24 |
| **B. 图/知识推理与结构化学习** | 图神经网络主动学习、概率逻辑神经网络、Max‑Plus MDP、图‑基设备放置、子图匹配 | 4、7、9、29、30 |
| **C. 贝叶斯不确定性与安全关键应用** | Bayesian coresets、Bayesian神经网络在ICU、未知MDP的贝叶斯RL、视频流描述符检测 | 8、11、20、30 |
| **D. 强化学习（模型‑基、分布式、多智能体）** | 基于模型的规划+策略网络、控制系统Boosting、无线资源分配、全局路由、设备放置 | 13、19、23、24、29 |
| **E. 循环网络与动力系统预测** | RNN梯度平滑性分析、Reservoir‑Computing/ANN/LSTM 在 Lorenz‑96 上的对比 | 3、26 |
| **F. 可解释性、特征影响与学习理论** | 解耦影响审计、ID3 对 Juntas 的学习、One‑vs‑All 异步训练、有限多标签层 | 14、15、28、17 |
| **G. 应用与综述** | 数据预处理综述、深度学习在汽车行业的进展 | 6、27 |
| **H. 其它新方法** | SARAH‑RBB 步长、视频操纵检测、跨受试者 EEG 统计偏移、概率逻辑网络、匹配追踪 | 5、20、25、12、7 |

> **总体趋势**：2020 年前后，机器学习社区正从**“提升模型性能”**转向**“提升模型可信度、训练效率和可解释性”**。本日稿件中，**贝叶斯不确定性、数据增强的理论解释、子集/子批采样的组合优化、以及强化学习的可扩展/可解释框架**都是最活跃的研究点。

---

## 2️⃣ 代表性工作（按方向细分）

### 2.1 数据增强与训练效率  

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **[1] Data Interpolating Prediction (DIP)** | 将 Mixup 的“样本混合”封装进分类器的假设空间，使训练与测试样本在同一分布下进行 | 通过假设类的重新定义实现*等价*训练‑测试分布；给出 **Rademacher 复杂度** 的下降上界 | 在若干常用图像分类数据集上，DIP 超越传统 Mixup 与 CutMix |
| **[2] Adversarial Regularization for VQA** | 系统性评估 AdvReg 在 VQA‑CP 上的性能提升与副作用 | 通过**对抗子网络**约束问题，提高对语言偏差的鲁棒性；实验发现梯度不稳定、对域内样本表现下降 | 在 VQA‑CP、VQA‑v2 两套数据集上进行对比；提出**逐步引入正则**的缓解方案 |
| **[21] Progressive Gradient Pruning (PGP)** | 在训练期间逐层**渐进式过滤器剪枝**，兼顾硬、软剪枝策略并动态调整动量 | 剪枝依据**权重变化率**；通过**硬剪枝+软剪枝**的交替实现更平滑的收敛 | 在 CIFAR‑10/100、COCO‑检测、Domain‑Adaptation 数据集上实现 2‑3× 参数压缩且保持或提升精度 |
| **[22] Submodular Batch Selection** | 将 **子模函数最大化** 用于 Mini‑Batch 采样，实现信息量与多样性的显式平衡 | 采用 **贪心近似** 求解 NP‑hard 子集选择；支持多种距离度量（欧氏、余弦等） | 在 ResNet、Transformer 等模型上对 ImageNet、CIFAR‑100、WMT‑14 进行实验，整体泛化提升约 0.5‑1% |
| **[24] Deep RL for Global Routing** | 将 **深度强化学习** 用于 PCB/IC 全局布线，突破传统贪心+硬编码的局限 | 使用 **Actor‑Critic**+对抗式奖励设计；提供 **全局路由问题生成器** 以支撑数据驱动评估 | 与经典 A* 基线比较，成功率提升 12%，路线长度平均缩短 8% |
| **[5] MB‑SARAH‑RBB** | 为 **SARAH** 递归梯度方法引入 **随机 Barzilai‑Boris (RBB)** 步长估计，提升小批量收敛速度 | 证明 **线性收敛**（强凸）并提供复杂度上界；实验覆盖 Logistic、SVM、深度网络 | 在 LIBSVM、MNIST、CIFAR‑10 上表现优于 Adam、AdaGrad、原 SARAH |

### 2.2 图/结构化推理  

| 论文 | 核心贡献 | 方法特点 | 应用 |
|------|----------|----------|------|
| **[4] Probabilistic Logic Neural Network (pLogicNet)** | 将 **Markov Logic Network** 与 **知识图谱嵌入** 联合优化，兼顾规则可解释性与高效推理 | **Variational EM**：E 步使用 TransE/DistMult 推断缺失三元组，M 步更新规则权重 | 在 FB15k‑237、WN18‑RR 等 KG 上超过传统 MLN 与纯嵌入基线 |
| **[7] Max‑Plus Matching Pursuit for Deterministic MDPs** | 用 **Max‑Plus 代数** 近似值迭代，通过字典学习降低维度 | 采用 **匹配追踪** 思路自适应构造基函数；理论上复杂度与状态覆盖数相关而非状态数 | 在低维连续控制（Pendulum、MountainCar）上得到接近最优解的价值函数 |
| **[9] Regional‑based Query in Graph Active Learning** | 引入 **邻域不确定性** 与 **页面‑Rank‑扩展** 作为主动学习查询准则 | 当标记比例低于 $1/\bar d$（平均度）时，PageRank‑式更优；高比例时区域不确定性领先 | 在 Cora、Citeseer、Pubmed 上显著降低标记成本（≈30%） |
| **[29] Placeto – Generalizable Device Placement** | 将 **RL** 与 **图嵌入** 结合，实现 **迭代改进** 的设备放置策略，可跨图泛化 | 采用 **GraphSAGE**/GCN 生成节点向量，策略网络输出 **迁移动作**；训练一次即可适用于同族计算图 | 在 ResNet‑50、Inception‑v3、Transformer 计算图上比原 RL‑Place‑2x 提速且无需重新训练 |
| **[30] Near‑optimal Bayesian Solution for Unknown Discrete MDP** | 设计 **BUCRL**，在 **未知奖励/转移** 的离散 MDP 中实现 $\tilde O(\sqrt{DSAT})$ 的**高概率** regret 上界 | 关键技术包括 **KL‑Bernoulli 上界**、**Beta 与 Binomial 分位数** 的紧致界 | 在随机网格、Maze、Finetuned Atari 环境中实验，显著优于 UCRL2、PSRL |

### 2.3 贝叶斯与安全关键应用  

| 论文 | 贡献 | 方法要点 | 场景 |
|------|------|----------|------|
| **[8] Bayesian Coresets for Network Intrusion Detection** | 将 **Bayesian Coreset** 用于大规模流量数据的 **样本压缩**，在离线与流式两种模式下保持后验精度 | 通过 **重要性采样 + 迭代优化** 构造子集；评估 **准确率 vs. 样本比例** 的权衡 | 在 UNSW‑NB15、CIC‑IDS2017 数据集上实现 90% 以上原始检测率的同时，将数据量削减至 5% |
| **[11] Bayesian Modelling in ICU** | 在 **MIMIC‑III** 病人死亡风险预测中加入 **贝叶斯神经网络**，输出预测不确定性并给出 **风险界** | 解析推导 **不确定性‑风险上界**；使用 **Monte‑Carlo Dropout** 近似后验 | 实验证明高不确定样本往往对应 **离群/跨域** 病人，提升临床决策安全性 |
| **[20] Video Manipulation Detection Using Stream Descriptors** | 完全 **摆脱像素空间**，仅通过 **多媒体流描述符**（容器元数据、码流特征） 检测伪造 | 采用 **二元线性 SVM / XGBoost**，特征包括帧率、码率、封装层信息 | 在 DeepFake、Face2Face 合成视频数据集上，若未对流描述符做净化，检测准确率可达 94% |
| **[30]（见上）** | 同时提供 **贝叶斯** 与 **强化学习** 交叉的理论 guarantee，为安全关键决策（如机器人导航）提供可靠性 | ... | ... |

### 2.4 强化学习与控制  

| 论文 | 核心创新 | 方法细节 | 实验与结果 |
|------|----------|----------|------------|
| **[13] POPLIN – Model‑Based Policy Planning** | 将 **策略网络** 作为 **动作序列的初始化**，在 **模型预测控制**（MPC）内部进行 **在线梯度优化** | 两种优化：① 对动作序列直接梯度；② 对策略网络参数梯度（更平滑） | 在 MuJoCo 的 HalfCheetah、Walker2d、Ant 上比 PETS、TD3、SAC 快 3× 收敛，最终奖励提升 5‑12% |
| **[19] Boosting for Control of Dynamical Systems** | 将 **Boosting** 思路引入 **在线控制**，将若干**弱控制器**组合成更强的控制律 | 采用 **AdaBoost‑style 加权** 与 **线性系统理论** 证明错误率下降 | 在倒立摆、CartPole、双摆系统上实现 20%‑30% 的稳态误差降低 |
| **[23] Distributed Radio Resource Management (RRM) via Multi‑Agent RL** | 每个基站配备 **深度RL代理**，利用 **部分观测** 进行 **分布式链路调度**；奖励兼顾 **平均** 与 **第5百分位** 吞吐 | 使用 **独立 Q‑学习 + 经验共享**；奖励函数设计保证 **最小吞吐** 的保障 | 在 19‑cell 网络仿真中，平均吞吐提升 17%，第5% 吞吐提升 25%，且在网络密度改变时仍保持鲁棒 |
| **[24] Deep RL for Global Routing** | 同 **[24]** 前文所述（见 **B**），是 RL 在大规模组合优化中的典型案例 |
| **[29] Placeto** | 同 **[29]** 前文所述（见 **B**），在 **分布式机器学习** 训练任务中的资源调度问题上采用 RL，属于强化学习的系统级应用 |

### 2.5 循环网络与混沌系统预测  

| 论文 | 主要发现 | 方法对比 | 关键结论 |
|------|----------|----------|----------|
| **[3] Beyond exploding and vanishing gradients** | 将梯度爆炸/消失重新表述为 **成本函数平滑性** 与 **吸引子学习** 的问题，解释 **unitary/orthogonal RNN** 产生的稳态 | 通过 **二阶导数** 与 **局部最小值密度** 分析；对 **Stable RNN**、**Unitary RNN** 进行理论解读 | 为新型 RNN 结构（如 **Deep Orthogonal RNN**) 提供了更细致的设计准则 |
| **[26] Data‑driven prediction of Lorenz‑96** | 对 **多尺度 Lorenz‑96** 系统分别使用 **RC‑ESN、ANN、RNN‑LSTM** 进行短期/长期预测 | **RC‑ESN** 在 100+ 步的短期预测上误差最低；在统计分布（PDF）上 **RC‑ESN** 与 **RNN‑LSTM** 均保持尾部一致性 | 表明 **Reservoir Computing** 在高维混沌预测上具备 **更强的记忆** 与 **泛化** 能力，为天气/气候数值模型提供数据辅助方案 |

### 2.6 可解释性、特征影响与学习理论  

| 论文 | 贡献 | 方法 | 说明 |
|------|------|------|------|
| **[14] Disentangled Influence Audits** | 提出 **解耦表示** 用于 **间接影响** 的审计，可对 **代理特征** 进行定量评估 | 先用 **VAE/β‑VAE** 获得解耦 latent，再计算 **SHAP‑like** 影响度 | 在 COMPAS、Adult 数据集上成功定位隐蔽的 **种族/性别偏差** |
| **[15] ID3 Learns Juntas for Smoothed Product Distributions** | 在 **平滑分析模型** 下证明 **ID3** 能在 **$k=\log n$** 限制内学习 **$k$‑Junta**，提供 **多项式时间** 的理论保证 | 结合 **Kalai‑Teng 平滑分布** 与 **信息增益** 分裂准则 | 为决策树在 **高维稀疏目标** 上的可学习性提供新视角 |
| **[28] One‑vs‑All Models for Asynchronous Training** | 量化 **OVA** 各子模型训练数据分布差异，对 **异步更新** 对整体准确率的影响进行实验 | 定义 **Dataset Divergence Metric**；在 **Spoken Language Understanding** 上验证 | 发现 **类目数** 与 **数据不平衡** 是导致整体性能下降的主因 |
| **[17] The Limited Multi‑Label Projection Layer
