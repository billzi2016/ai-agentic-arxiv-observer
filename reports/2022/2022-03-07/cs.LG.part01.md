# 2022-03-07 · cs.LG · Part 1/1

> 论文数：48 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑03‑07  cs.LG（机器学习）每日研究动态报告  

**文献总数：48 篇**  
本报告基于当日公开的全部标题与摘要，系统梳理了本日的研究热点、代表性工作、创新方法以及值得关注的趋势。所有专有名词、模型、数据集、方法名称均保留原英文写法，严格遵循摘要内容，未进行任何捏造或推断。

---

## Ⅰ. 当日热点方向概览  

| 序号 | 热点方向 | 涉及论文（篇数） | 研究焦点 |
|------|----------|------------------|----------|
| 1 | **强化学习（RL）及其安全/层次化/多智能体扩展** | 2、7、14、27、29、30、32、34、36 | 从像素级离线学习、风险敏感 regret、层次信用分配、位置感知调度、多智能体长期行为影响、图结构 RL、Markov 匹配市场、泛化理论、超曲面优化 |
| 2 | **隐私保护与联邦学习** | 5、31、39、40 | 用户级差分隐私 (DP)、局部正则化与稀疏、滑动窗口私有 ERM、SecAgg 通信下的 DP 基础限、动态图 GCN 的贝叶斯自监督 |
| 3 | **图神经网络（GNN）及其鲁棒性/迁移** | 24、40、41、48 | 图像‐GNN 表示、动态图扰动防御、图结构强化学习、数据分布迁移下的节点分类 |
| 4 | **时序预测与能源/交通等实际应用** | 4、13、20、21、22、23、24、33、34、44、45、46 | 交通事故预测、混合模型（GAM+ DNN）做高分辨率负荷估计、潜在图推断的多变量 TS、时间序列 Rocket 变体、时间序列自动化、能耗监测、建筑占用检测 |
| 5 | **少样本/元学习、持续学习** | 19、26、43、45、48 | 通过双层规划实现少样本 TS、超大模型的零样本超参数迁移、Few‑Shot 学习综述、TinyML 嵌入式学习、跨域图学习 |
| 6 | **模型压缩、边缘推理** | 18、45、46 | 嵌套稀疏 ConvNet、Processing‑in‑Pixel‑in‑Memory (P2M)、基于统计模型的占用检测 |
| 7 | **理论分析与优化工具** | 3、9、10、12、22、35、36、37、38、39、42、43、45、47 | 矩阵奇异值扰动、SGD 多遍风险界、腐化 bandit 下界与 HubUCB、最大化条件独立、Leave‑One‑Out 泛化、解释方法鲁棒性、超曲面线性化、Push‑Relabel OT、平坦极小点、零延迟样条、Few‑Shot 学习综述、TinyML 能效、临床压疮分类 |
| 8 | **对抗鲁棒与自动化安全** | 8、17、35、40、45 | A³D 平台的架构搜索 + 攻击搜索、显式正则化提升数据增强不变量、解释方法的鲁棒/可用性评估、动态图 GCN 对抗自监督、防御‑攻击统一框架 |
| 9 | **生成模型与合成数据** | 28、44、30 | 将专家知识（DAG）嵌入 Tabular GAN、Score‑Based 生成分子、时序交互图的可扩展生成模型 |

以上热点相互交叉：例如 **强化学习** 与 **隐私** 的交叉出现（在 federated RL 场景尚未直接出现，但强化学习的样本高效性与 DP 的数据限制形成潜在合作空间）；**图神经网络** 与 **时序预测** 通过**潜在图推断**进行融合；**理论分析**（如矩阵扰动、OT 近似）为 **鲁棒性** 与 **压缩** 提供底层数学保障。

---

## Ⅱ. 代表性工作细分（按热点方向排列）

### 1. 强化学习及其扩展  

| 论文 | 核心贡献 | 方法特点 | 实验场景/任务 |
|------|----------|----------|----------------|
| **[2] Fast and Data Efficient RL from Pixels via Non‑Parametric Value Approximation** | 提出 **NAIT**（Nonparametric Approximation of Inter‑Trace returns），一种懒学习（lazy‑learning）算法，等价于 **episodic Monte‑Carlo** 但能够在回合进行中逐步加入奖励，极大提升样本与计算效率。 | 1）使用固定、领域无关的特征表示；2）基于 **距离** 的探索；3）**近邻图**（proximity graph）加速查询；4）实现 **>100×** 的墙时加速。 | 在 **ATARI100k**（26 与 57 游戏变体）上进行在线学习评估。 |
| **[7] Cascaded Gaps: Towards Gap‑Dependent Regret for Risk‑Sensitive RL** | 为 **entropic risk measure** 的风险敏感 RL 引入 **cascaded gaps**（层叠的次优差距），并基于此推导 **对数级** 的非渐进 regret 上界。 | 1）gap‑依赖的 regret 直接利用问题结构；2）提供 **gap‑dependent** 的下界，证明上界的近似最优性。 | 两个模型‑自由算法在 **episodic MDP** 环境中实验验证；在特定情形下实现 **指数级** 改进。 |
| **[14] On Credit Assignment in Hierarchical RL** | 从 **多步备份（multistep backup）** 视角解释 **层次信用分配**，展示 1‑step “层次备份” 等价于在时间轴上添加 **skip connections**。 | 通过 **Hier\(Q_k(\lambda)\)**，仅利用层次信用分配即可提升性能；分析了分区环境轨迹对层次回报估计的影响。 | 任务为 **HRL** 环境，实验表明仅层次信用分配即可取得显著提升。 |
| **[27] Reinforcement Learning for Location‑Aware Scheduling** | 为仓库调度场景设计 **紧凑的状态‑动作表示**，仅保留 **自身位置 + 任务坐标**（部分可观测），从而降低状态空间维度。 | 1）系统性实验量化 **楼层平面复杂度、实时位置信息、任务并行度** 对性能的影响；2）展示在未见地图上的 **跨域迁移** 能力。 | 多智能体仓库调度仿真。 |
| **[29] Influencing Long‑Term Behavior in Multi‑agent RL** | 引入 **far‑sighted** 目标：在考虑 **其他代理的极限策略**（time→∞）的前提下最大化单个智能体的平均回报。 | 通过 **新优化目标** 与 **解决方案概念**（如 **farsighted equilibrium**）实现对长远行为的影响；提供实践算法。 | 多代理基准（多种游戏、协作任务），显著超越 SOTA 方法。 |
| **[30] TIGGER: Scalable Generative Modelling for Temporal Interaction Graphs** | 首次在 **temporal interaction graphs** 上实现 **可扩展** 的生成模型，结合 **temporal point processes** 与 **autoregressive** 结构，提供 **transductive** 与 **inductive** 两种变体。 | 1）支持 **上/下采样** 节点规模；2）实现 **3 order‑of‑magnitude** 的速度提升；3）提供 **完整传输计划**（transport plan）与 **dual** 近似。 | 在真实时序图数据集上评估，生成质量与效率均领先现有方法。 |
| **[32] Learn to Match with No Regret: RL in Markov Matching Markets** | 将 **optimistic value iteration** 与 **最大权匹配** 结合，解决 **Markov matching market** 中的 **序列探索、匹配稳定性、函数逼近** 三大难题。 | 提出 **sublinear regret** 的理论保证。 | 典型场景：**共享出行**（ridesharing）平台的匹配调度。 |
| **[36] Singular Value Perturbation and Deep Network Optimization** | 通过 **矩阵奇异值扰动** 分析 **残差网络、DenseNet 与普通 ConvNet** 的优化难易度差异。 | 1）给出 **局部线性表示**，证明带 **skip connection** 的网络奇异值更稳定、条件数更小；2）阐释激活函数对奇异值的影响。 | 对 **回归与分类**（平方误差）任务提供理论解释，验证 **ResNet/DenseNet** 更易优化的经验观察。 |
| **[38] Flat minima generalize for low‑rank matrix recovery** | 在 **低秩矩阵恢复**（包括矩阵感知、鲁棒 PCA、协方差估计、单层二次激活网络）中，以 **Hessian trace** 衡量平坦极小点，证明 **平坦极小点可实现精确恢复**。 | 通过 **统计假设** 推导 **exact recovery**，并提供 **实验验证**。 | 关注 **over‑parameterized** 的线性/二次模型。 |

**共性**：这些工作均围绕 **提升样本/计算效率**（NAIT、TIGGER、HubUCB 等）、**风险/鲁棒性**（风险敏感 RL、层次信用分配、跨时序图生成）以及 **理论解释**（奇异值扰动、平坦极小点）展开；在 **实验上** 多数使用 **离散动作、像素输入或图结构** 作为测试平台。

**差异亮点**  
- **NAIT** 采用懒学习 + 距离图，强调 **极高的 wall‑time 加速**。  
- **Cascaded Gaps** 首次在 **风险敏感 RL** 中提出 **gap‑dependent** regret，填补了之前 **gap‑independent** 理论的空白。  
- **Hierarchical credit assignment** 通过 **skip‑connection‑like** 的时间跳跃提供 **层次化的梯度传播**，为 HRL 提供更直观的解释。  
- **TIGGER** 将 **时序点过程** 与 **自回归生成** 融合，实现 **规模可伸缩** 与 **节点身份隐私**。  
- **Singular Value Perturbation** 将 **线性代数理论** 与 **深度网络结构** 直接挂钩，为 **架构选择** 提供数学依据。

---

### 2. 隐私保护与联邦学习  

| 论文 | 核心贡献 | 方法特点 | 实验/应用 |
|------|----------|----------|-----------|
| **[5] Differentially Private Federated Learning with Local Regularization and Sparsification** | 通过 **Bounded Local Update Regularization** 与 **Local Update Sparsification** 两项技术，显著提升 **用户级 DP** 联邦学习的 **隐私‑效用权衡**。 | 1）理论收敛分析；2）严格的 **用户‑level DP** 证明；3）局部更新范数约束 + 稀疏化。 | 多种基准数据集实验表明超越现有 DP‑FL 方法。 |
| **[31] Continual and Sliding Window Release for Private Empirical Risk Minimization** | 提出 **滑动窗口** 与 **全历史** 两种 **私有 ERM** 方案，保证在 **无限时间** 下每个数据点的 **ε‑DP** 常数不变。 | 基于 **SGD** 的正则化 ERM，分别使用 **全体历史** 与 **固定窗口** 进行模型更新。 | 在 **MNIST** 与 **ArXiv** 论文元数据上验证理论与实验一致性。 |
| **[39] The Fundamental Price of Secure Aggregation in Differentially Private Federated Learning** | 给出 **SecAgg** 场景下 **DP‑FL** 的 **通信下界**：每位客户端 **Θ(min(n²ε², d))** 位是 **必要且充分** 的。提出基于 **稀疏随机投影** 的 **线性方案**，在实践中实现 **< 1.2 bits/参数** 的通信。 | 完整理论证明 + 实验验证（真实联邦任务）。 | 对比现有 SecAgg‑DP 实现，显著降低通信开销。 |
| **[40] Defending Graph Convolutional Networks against Dynamic Graph Perturbations via Bayesian Self‑supervision** | 将 **噪声监督** 视为自监督，提出 **GraphSS**（Bayesian Self‑supervision）来提升 **动态图** 上 GCN 的鲁棒性，兼具 **异常检测** 与 **恢复** 功能。 | 1）贝叶斯噪声建模；2）使用 **自监督伪标签**；3）在 **5 个公开数据集** 上验证。 | 对比三种经典 GCN，显著提高动态扰动下的节点分类精度。 |

**共性**：所有工作均聚焦 **在保证强隐私（DP）或安全汇聚 (SecAgg)** 的前提下 **提升模型效能**，并提供 **理论保证**（收敛、上界、下界）。  

**差异亮点**  
- **[5]** 通过 **本地范数约束** 与 **稀疏化** 两个 **前置** 手段直接在 **本地更新** 层面降低 DP 噪声的负面影响。  
- **[31]** 通过 **滑动窗口** 解决 **概念漂移** 场景中模型老化问题，且保持 **固定 ε**。  
- **[39]** 从 **通信复杂度** 的根本角度给出 **必然成本**，并提供 **稀疏随机投影** 的实用实现。  
- **[40]** 将 **贝叶斯自监督** 与 **动态图扰动** 结合，是 **鲁棒 GCN** 在 **标签稀缺** 环境中的首个系统性方案。

---

### 3. 图神经网络（GNN）与鲁棒/迁移学习  

| 论文 | 核心贡献 | 方法特点 | 场景 |
|------|----------|----------|------|
| **[24] Graph Neural Networks for Image Classification and Reinforcement Learning using Graph representations** | 探索 **图像** 与 **RL** 两大领域中将 **像素→节点** 的 **非冗余图表示** 是否能提升 **分类** 与 **策略学习**。 | 1）对比 **像素‑to‑node** 与 **传统卷积**；2）在图像分类与 Rubik’s Cube RL 上分别评估。 | CIFAR‑style 数据集、Rubik’s Cube 环境。 |
| **[40] (已列于隐私)** | 同上。 |
| **[48] Shift‑
