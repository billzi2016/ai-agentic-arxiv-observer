# 2023-12-07 · cs.LG · Part 1/1

> 论文数：59 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑12‑07  cs.LG  当日研究动态报告**  
（共 59 篇论文，全文摘要已全部阅读，以下全部基于原文信息撰写，未进行任何捏造或推断）

---

## 一、热点方向概览

| 方向 | 代表性论文（编号） | 核心关注点 |
|------|-------------------|------------|
| **1. 图神经网络（GNN）安全与鲁棒性** | 1、15、22、52、11、25 | 认证鲁棒性、同质/异质图、图自注意力、图分布漂移、图聚类与主动学习 |
| **2. 时序 / 时空自监督表示学习** | 4、16、40、41、9、2 | 时间序列相似度学习、双层解耦嵌入、离散化流量建模、因果感知多主体交互、轨迹时空图学习 |
| **3. 强化学习（RL）及其可解释/鲁棒/离线变体** | 3、21、32、35、57、29 | 保守贝尔曼、解释性聚类、价值不确定性、无视规划时长的 regret、模型参数交易、任务子空间匹配 |
| **4. 联邦学习、去中心化与通信效率** | 17、38、51、55、56 | 本地累积更新、邻居通信、6G 协议栈融合、核化多臂带、文本属性图的端到端微调 |
| **5. 可解释、可撤销、隐私‑公平机器学习** | 14、33、36、42、49、50 | 投影梯度机器撤销、LDP 多维公平、可学习水印、对抗式特征漂移检测、PAC‑Bayes 置信集、ReLU 逆向工程 |
| **6. 元学习、模型合并与参数市场** | 29、37、57、39、48 | 任务子空间线性系统、元网络处理权重图、参数买卖平台、LLM 辅助超参搜索、阈值主动学习 |
| **7. 应用驱动的深度学习创新** | 2、8、18、28、31、45、46、58、59 | 高能 X‑射线异常检测、无时间标签动力系统重构、混合 DVAE 多源轨迹、轻量海冰预测、两阶段电网测量恢复、AI‑Truck 施工废料预测、驾驶异常检测、Test‑time CNN 正则化、双机器学习 CO₂ 估计 |

> **总体趋势**  
> 1) **安全/鲁棒性** 成为图学习与强化学习的主流议题，尤其是“认证鲁棒”（certifiable robustness）和跨分布泛化的系统化方法。  
> 2) **自监督时序表示** 正向从单模态（仅时间）向多模态、时空交互和因果结构扩展，Transformer‑style 生成式模型与相似度预测相结合的方案层出不穷。  
> 3) **去中心化联邦学习** 趋向于“本地聚合‑少通信”设计，配合图结构的邻居通信或梯度压缩，实现在异构网络中的高效训练。  
> 4) **可解释与可撤销** 需求推动了投影梯度、影响函数、PAC‑Bayes 等理论工具在实际系统（如电网、汽车、隐私合规）中的落地。  
> 5) **模型经济学**（参数市场、模型合并）开始出现，表明大模型训练成本的协同共享正被系统化研究。  

下面逐篇详细阐述每篇论文的贡献、方法与实验场景，并在同一方向内部进行横向对比。

---

## 二、方向 1——图神经网络的安全与鲁棒性

| 编号 | 题目 | 贡献要点 |
|------|------|----------|
| **1** | **Node‑aware Bi‑smoothing: Certified Robustness against Graph Injection Attacks** | - 首个针对 **Graph Injection Attacks (GIAs)** 提供 **认证鲁棒** 的节点分类框架。<br>- **Node‑aware bi‑smoothing** 为模型无关（model‑agnostic）的方法，可同时防御 **evasion** 与 **poisoning** 两类注入攻击。<br>- 给出理论证书（certifiable conditions），并在推荐系统与真实 GIAs 场景下验证其 **empirical** 防御效果。 |
| **15** | **Breaking the Entanglement of Homophily and Heterophily in Semi‑supervised Node Classification** | - 提出 **AMUD** 统计量量化节点特征与拓扑的关系，决定在 **Undirected** 还是 **Directed** 图上进行学习。<br>- **Adaptive Directed Pattern Aggregation (ADPA)** 通过自适应有向图建模，实现在 **homophily / heterophily** 两种极端图结构上均有 **+3.96%** 的提升。 |
| **22** | **Graph Convolutions Enrich the Self‑Attention in Transformers!** | - 从 **图信号处理 (GSP)** 视角把 **self‑attention** 看作图滤波器，设计 **Graph‑Filter‑based Self‑Attention (GFSA)**，在保持注意力机制的同时加入 **图卷积的局部平滑**。<br>- 在 CV、NLP、语音、图任务上均展示 **性能提升**，证明 Transformer 与 GNN 的互补性。 |
| **52** | **GraphMETRO: Mitigating Complex Graph Distribution Shifts via Mixture of Aligned Experts** | - 采用 **Mixture‑of‑Experts (MoE)** 与 **gating** 机制，以 **aligned expert representations** 捕获 **自然的分布漂移**（GOOD 基准）。<br>- 在 **WebKB**、**Twitch** 两大数据集上分别提升 **67%** 与 **4.2%**，实现 **复杂漂移** 的 **state‑of‑the‑art**。 |
| **11** | **MeanCut: A Greedy‑Optimized Graph Clustering via Path‑based Similarity and Degree Descent Criterion** | - 使用 **路径相似度** 替代欧氏相似度，构造 **Maximum Spanning Tree (MST)** 并在 **度下降** 顺序贪心优化 **MeanCut** 目标，实现 **任意形状** 聚类且对噪声鲁棒。 |
| **25** | **A Structural‑Clustering Based Active Learning for Graph Neural Networks** | - 将 **SCAN 社区检测** 与 **PageRank** 评分结合形成 **SPA**，在 **图结构** 与 **信息性** 上双向挑选样本，显著提升 **主动学习** 效率，且仅增添两个易调参超参数（ε, μ）。 |

**共性与亮点**  
- **鲁棒性** 研究从 **后验防御**（1）转向 **结构感知**（15）与 **图卷积增强**（22），强调图的 **方向性** 与 **局部平滑** 对抗攻击的重要性。  
- **分布漂移**（52）和 **聚类算法**（11）提供了 **无监督** 的 **数据结构理解** 手段，为后续防御提供 **先验信息**。  
- **主动学习**（25）通过结合 **结构聚类** 与 **中心性度量**，在标注成本受限的场景中进一步提升 GNN 的 **可用性**。

---

## 三、方向 2——时序 / 时空自监督表示学习

| 编号 | 题目 | 关键方法 |
|------|------|----------|
| **4** | **Series2Vec: Similarity‑based Self‑supervised Representation Learning for Time Series Classification** | - 通过 **自监督相似度预测**（Temporal & Spectral）训练网络，避免对 **正样本增强** 的依赖。<br>- 引入 **order‑invariant attention** 强化批内相似样本对齐。<br>- 在 **UCR/UEA** 及 9 大真实数据集上超越现有自监督方法，接近 **全监督** 表现。 |
| **16** | **TimeDRL: Disentangled Representation Learning for Multivariate Time‑Series** | - **双层解耦**：时间戳层（CLS‑token）+实例层，分别通过 **timestamp‑predictive** 与 **instance‑contrastive** 目标学习；不使用数据增强，避免 **变换不变性** 的偏置。<br>- 在 6 个预测、5 个分类任务上分别实现 **MSE 改善 58.02%** 与 **ACC 改善 1.48%**。 |
| **40** | **Trajeglish: Traffic Modeling as Next‑Token Prediction** | - 将多主体轨迹离散化为 **cm 级 token 序列**，使用 **GPT‑style Encoder‑Decoder** 对 **时空交互** 进行自回归建模。<br>- 在 **Waymo Sim Agents Benchmark** 中实现 **realism +3.3%**、**interaction +9.9%** 的领先。 |
| **41** | **Sim‑to‑Real Causal Transfer: A Metric Learning Approach to Causally‑Aware Interaction Representations** | - 通过 **因果标注的度量学习** 正则化潜在表征，使模型在 **非因果干预** 下更稳健；提出 **跨域多任务** 迁移框架，实现 **sim→real** 的因果感知提升。 |
| **9** | **Jointly spatial‑temporal representation learning for individual trajectories** | - 构建 **加权有向时空图**，两阶段 **解耦‑融合** 编码捕获空间‑时间依赖；解码器模拟 **时空分布**，在 3 大人类移动数据集上提升 **空间‑时间相关性**。 |
| **2** | **Rapid detection of rare events from in situ X‑ray diffraction data using machine learning** | - 采用 **self‑supervised图像表征 + 聚类** 将 **高能 X‑射线显微数据** 转化为紧凑语义向量，实现 **塑性起始** 检测速度提升 **≥50×**，并支持 **稀疏 (1/9) 数据**。 |

**共性与亮点**  
- **相似度驱动**（4、41）已证明比传统 **对比学习** 更稳健，尤其在 **时间序列** 的 **非平稳性** 环境下。  
- **解耦嵌入**（16、9）展示了 **时间戳 vs. 实例** 的 **双向分离** 能提升 **预测与分类** 双任务。  
- **离散化生成式**（40）打开了 **交通/自动驾驶** 场景的大规模 **自回归** 训练新路径。  
- **无增强**（16）与 **自监督相似度**（4）共同指向一个趋势：**去除人为数据增强**，让模型自行发现 **结构化相似性**。

---

## 四、方向 3——强化学习（RL）及其可解释/鲁棒/离线变体

| 编号 | 题目 | 贡献要点 |
|------|------|----------|
| **3** | **MICRO: Model‑Based Offline RL with a Conservative Bellman Operator** | - 在 **模型‑基** 离线 RL 中引入 **Robust Bellman Operator**（仅选 **最小 Q**），在保持 **计算效率** 的同时显著提升 **对抗扰动鲁棒性**。|
| **21** | **CODEX: A Cluster‑Based Method for Explainable Reinforcement Learning** | - 使用 **语义聚类**（Counterfactual Demonstrations）对 **MiniGrid / StarCraft II** 中的 **状态‑动作空间** 进行抽象，总结 **关键情节**，实现 **可解释 RL**。|
| **32** | **Model‑Based Epistemic Variance of Values for Risk‑Aware Policy Optimization** | - 提出改进的 **Uncertainty Bellman Equation (UBE)**，精确估计 **值函数后验方差**，推动 **QU‑SAC** 在 **风险规避/风险寻求** 两种策略下显著降低 **regret**。|
| **35** | **Horizon‑Free and Instance‑Dependent Regret Bounds for RL with General Function Approximation** | - 首个 **无规划时长 (horizon‑free)**、**实例相关** 的 regret 上界，利用 **Weighted Value‑Targeted Regression** 与 **高阶矩估计** 达到 **线性混合 MDP** 的 **最优**（准）下界。|
| **57** | **Train ’n Trade: Foundations of Parameter Markets** | - 将 **模型参数
