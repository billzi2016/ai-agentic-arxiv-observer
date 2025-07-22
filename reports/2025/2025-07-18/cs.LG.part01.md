# 2025-07-18 · cs.LG · Part 1/1

> 论文数：50 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑07‑18 cs.LG 论文日度研究动态报告**  
（共 50 篇，分类为机器学习及其交叉应用）  

---

## 1. 本日热点方向概览  

| 方向 | 代表性论文（编号） | 关键技术关键词 |
|------|-------------------|----------------|
| **① 图神经网络与结构化数据分析** | 2、11、14、17、23、25、48 | GCN / Graph Transformer / Graph‑of‑Graphs / 双中心聚类 / 可控性 / 结构连通体 / 子图匹配 |
| **② 联邦学习与通信/安全效率** | 3、28、38 | 客户端跳跃预测、贝叶斯 GP、元学习自适应聚合 |
| **③ 强化学习·风险·多目标** | 19、21、31、32、30、27 | 子模函数、因果过程模型、偏好驱动多目标、双过程理论、稳定性‑GAP、CVaR 约束 |
| **④ 生物/化学序列与分子生成（Transformer + 生成模型）** | 4、16、22、35、6 | Transformer、Flow、GAN、跨模态、物理驱动、二值化 PI‑GNN |
| **⑤ 时间序列与早期预测** | 5、26、46、40 | KAN‑GRU/LSTM、并行短/长依赖、Transformer 预测、混合经验‑ML CHF |
| **⑥ 鲁棒性、对抗训练与公平性** | 12、23、38、39、41、45 | 对抗训练、可控性加权、元学习聚合、个人公平、影响函数、波段逻辑 |
| **⑦ 高效推理、硬件‑感知模型** | 13、15、42、45 | SpiNNaker2 神经形态、ONNX‑Olive 自动搜索、Solo‑Connection、Wavelet 逻辑 |
| **⑧ 自监督/表征学习新范式** | 20、33、34、36、37、44 | 自监督基因表达、KAN 对不平衡、张量分解因果、线性扩散映射、Unary‑Feedback、成本感知 Prompt 优化 |
| **⑨ 物理‑驱动仿真与数据驱动建模** | 8、18、29、49、22 | 空间 Tokenization、贝叶斯 NN微调、实时衍射、物理特征选择、MD‑GAN |

下面按照上述主题展开，**先归纳共性趋势，再逐篇给出核心贡献、方法要点、实验场景与结果**，并在必要时提供面向非专业读者的科普说明。

---

## 2. 详细主题及论文解读  

### 2.1 图神经网络与结构化数据分析  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **[2]** | *Tri‑Learn Graph Fusion Network for Attributed Graph Clustering* | 首次将 GCN、AutoEncoder、Graph‑Transformer 三者通过 **三通道特征增强** 融合，解决 “过平滑/过压缩”。 | - **Tri‑learning 机制**：三模块相互监督学习 <br> - **Triple‑channel Fusion**：显式利用节点属性 + 拓扑信息 <br> - 端到端深度聚类框架 | 在 ACM、Reuters、USPS 三大基准上分别提升 **0.87% / 14.14% / 7.58%**；在 Reuters 上的新闻分类潜力被突显。 |
| **[14]** | *SamGoG: A Sampling‑Based Graph‑of‑Graphs Framework for Imbalanced Graph Classification* | 解决 **类不平衡 + 图大小不平衡** 双重偏置，首次在 **Graph‑of‑Graphs** 级别进行重要度采样。 | - **重要度采样** 基于可学习相似度与自适应节点度 <br> - 可与任意下游 GNN 组合 <br> - 训练加速 **6.7×** | 在多数公开图分类基准上报 **最高 15.66%** 的准确率提升，并显著缩短训练时间。 |
| **[17]** | *Dual‑Center Graph Clustering with Neighbor Distribution* | 引入 **邻居分布** 作为可靠的伪标签，提供 **双中心（特征中心 + 邻居分布中心）** 优化。 | - 将邻居分布用于对比学习中的负样本挖掘 <br> - 双目标分布提升聚类鲁棒性 | 在多个常用图聚类数据集（如 Cora、PubMed）上显著超越仅特征中心的基线。 |
| **[23]** | *Robust Anomaly Detection with Graph Neural Networks using Controllability* | 将 **平均可控性**（控制论指标）注入图模型，提升在极度不平衡异常检测场景下的召回。 | - 两种融合方式：边权作为可控性、或一热边属性向量 <br> - 与 6 种 SOTA GNN 异常检测模型对比 | 在真实与合成网络数据集上均提升 **AUC/Precision**；证明可控性是有效的结构辅助信息。 |
| **[25]** | *Structural Connectome Harmonization Using Deep Learning: The Strength of Graph Neural Networks* | 首次在 **结构性连接组（SC）** 跨站点校正中对比 **全连接 AE、卷积 AE、图卷积 AE**，展示图卷积在保持拓扑结构方面的优势。 | - **Site‑conditioned** 深度框架，无需元数据或 Travel‑Subject <br> - 通过 **图指纹** 评估个体保真度 | 在 Human Connectome 模拟实验中，图 AE 在 **拓扑保真度** 与 **指纹识别** 上领先；LR 虽数值指标最高，却缺泛化能力。 |
| **[48]** | *Target Circuit Matching in Large‑Scale Netlists using GNN‑Based Region Prediction* | 通过 GNN 预测 **潜在子电路区域**，再局部化匹配，大幅降低大规模电路的子图匹配成本。 | - 负样本构造提升区域预测精度 <br> - 直接从整张网表抽取全局子图嵌入 <br> - 区域预测 + 细粒度匹配两阶段 | 在公开大规模电路基准上实现 **数十倍** 的时间加速，同时保持高匹配准确率。 |

**共性趋势**：  
- **多模态/多任务融合**（Tri‑GFN、SamGoG、Dual‑Center）正在成为提升图聚类与分类鲁棒性的关键。  
- **结构化先验信息**（可控性、站点条件、可控性）被显式注入 GNN，以缓解数据稀缺或分布不平衡。  
- **效率导向**（采样、区域预测）在大规模电路或社交网络等实际场景中取得显著加速。  

---

### 2.2 联邦学习与通信/安全效率  

| 编号 | 题目 | 关键创新 | 实验设置 | 结果 |
|------|------|----------|----------|------|
| **[3]** | *FedSkipTwin: Digital‑Twin‑Guided Client Skipping for Communication‑Efficient Federated Learning* | 使用 **服务器侧轻量 LSTM 数字孪生** 预测客户端更新幅度与不确定性，只在必要时请求通信，实现 **预测‑驱动跳过**。 | 10 客户端，UCI‑HAR 与 MNIST，非 IID 分布 | **12‑15.5%** 通信削减，模型精度提升 **≤0.5%**（相较 FedAvg） |
| **[28]** | *Byzantine‑resilient federated online learning for Gaussian process regression* | 将 **Product‑of‑Experts** 与 **鲁棒聚合规则** 结合，用于 **联邦 GP** 并容忍任意拜占庭客户端。 | 1 toy + 2 中等规模真实数据集 | 在存在最多 **30%** 拜占庭客户端时仍保持 **≈90%** 的全局预测准确率。 |
| **[38]** | *FedStrategist: A Meta‑Learning Framework for Adaptive and Robust Aggregation in Federated Learning* | 把 **自适应聚合** 看作 **上下文化多臂赌博**，通过元学习的轻量 **Contextual Bandit** 动态选择最优防御（Krum、Trimmed Mean、Median 等）。 | 多种攻击模型（Krum‑友好、Stealth），不同数据异构度 | 在无单一聚合规则能够全胜的情况下，代理学习的策略整体 **>10%** 超越最佳固定聚合。 |

**共性趋势**：  
- **预测／元学习** 正在取代固定的通信或防御策略，显著降低带宽或提升鲁棒性。  
- **贝叶斯/不确定性建模**（数字孪生、GP）在决定是否参与本轮通信方面发挥关键作用。  

---

### 2.3 强化学习、风险感知与多目标决策  

| 编号 | 题目 | 主要问题 | 方法核心 |
|------|------|----------|----------|
| **[19]** | *Scalable Submodular Policy Optimization via Pruned Submodularity Graph* | RL 中 **子模奖励**（如覆盖、路径规划）难以直接优化。 | 构建 **剪枝子模图**，在可行计算时间内获得近似最优策略。 |
| **[21]** | *Causal Process Models: Reframing Dynamic Causal Graph Discovery as a Reinforcement Learning Problem* | 学习 **时变稀疏因果图**（仅在交互时出现） | 将因果边的生成视为 **多代理 RL**，每个代理决定对象间的因果连线；结构化表示分解为 **可变性 / 因果相关性 / 控制相关性** 三维向量。 |
| **[31]** | *Preference‑based Multi‑Objective Reinforcement Learning* | 传统 MORL 依赖 **固定奖励权重**，难以捕获用户偏好。 | 通过 **偏好注入** 构造多目标奖励模型，证明在理论上可以覆盖整个 **Pareto 前沿**；实验覆盖能源管理、自动驾驶等真实任务。 |
| **[30]** | *Noradrenergic‑inspired Gain Modulation Attenuates the Stability Gap in Joint Training* | **Stability‑Gap**（新任务引入时旧任务性能瞬间下降）在 **联合训练** 中仍然显著。 | 引入 **双时尺度增益调制**（模仿去甲肾上腺素突发），在学习率与参数空间重新参数化之间切换，实现 **梯度平滑**。 |
| **[27]** | *On the Fundamental Limitations of Dual Static CVaR Decompositions in MDPs* | 动态规划在 **CVaR**（条件风险价值）双对偶形式下失效的根本原因。 | 将评估错误形式化为 **风险分配一致性约束**，证明若约束集合空则导致 **评估差距**，并给出不存在统一最优策略的 MDP 示例。 |

**共性趋势**：  
- **结构化风险建模**（子模、CVaR、因果）与 **RL 结合** 成为提升决策可靠性的热点。  
- **生物学启发**（如去甲肾上腺素增益）正被用于解决 **学习稳定性** 与 **梯度冲突** 问题。  

---

### 2.4 生物序列、分子生成与跨模态模型  

| 编号 | 题目 | 研究对象 | 创新方法 | 关键实验 |
|------|------|----------|
