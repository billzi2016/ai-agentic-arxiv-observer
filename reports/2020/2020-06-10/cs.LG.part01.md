# 2020-06-10 · cs.LG · Part 1/1

> 论文数：58 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2020‑06‑10 cs.LG 当日研究动态报告  

**数据来源**：当日 arXiv cs.LG 类别（共 58 篇）论文的标题与摘要。  
**撰写原则**：严格依据摘要内容，保留所有专有名词、模型/数据集名称（不翻译），不进行任何杜撰或推断；对每篇论文的核心贡献、方法要点、任务场景、实验对象或应用方向进行完整描述；在同一研究方向下先概括共性，再逐篇点出差异与亮点；报告结构清晰、信息密度高、兼具科普性，便于非专业读者快速把握本日热点与趋势。

---

## Ⅰ. 热点方向概览  

| 序号 | 方向 | 代表性论文（标题） | 关键技术/方法 | 主要实验/数据集 |
|------|------|-------------------|---------------|-----------------|
| 1 | **自监督学习（Self‑Supervised Representation Learning）** | 1. *Self-supervised Learning from a Multi‑view Perspective*  <br>31. *Self‑Supervised Relational Reasoning for Representation Learning* | 信息论框架 + 复合目标（对比+预测）<br>关系推理 head：intra / inter‑reasoning，最大化 Bernoulli 对数似然 | 多种视觉基准（ImageNet、CIFAR‑10 等） |
| 2 | **图表示学习（Graph Neural Networks, GNN）** | 2. *Contrastive Multi‑View Representation Learning on Graphs* <br>27. *Bandit Samplers for Training Graph Neural Networks* <br>22. *Interferometric Graph Transform* | 多视图对比学习（first‑order neighbours vs. diffusion）<br>基于对抗式 bandit 的采样策略<br>复数谱卷积 + 贪婪凹目标 | Cora、Reddit‑Binary、Pubmed、SBU、NTU 等 |
| 3 | **强化学习 / 控制 （RL / MDP）** | 4. *Sequential Density Ratio Estimation for Simultaneous Optimization of Speed and Accuracy* <br>10. *Simultaneously Learning Stochastic and Adversarial Episodic MDPs with Known Transition* <br>28. *Transient Non‑Stationarity and Generalisation in Deep Reinforcement Learning* <br>40. *Making Non‑Stochastic Control (Almost) as Easy as Stochastic* <br>41. *Continuous Action Reinforcement Learning from a Mixture of Interpretable Experts* | 深度 SPRT（SPRT‑TANDEM）<br>Best‑of‑both‑worlds FTRL + hybrid 正则化 <br>Iterated Relearning (ITER) <br>在线 Newton step for adversarial noise <br>策略迭代 + 可解释专家混合 | 视频数据库 Nosaic‑MNIST、UCF101、SiW；Cora、Reddit‑Binary；ProcGen、Multiroom；在线控制基准 |
| 4 | **优化、采样与数值算法** | 3. *Variational Optimization for the Submodular Maximum Coverage Problem* <br>33. *Effective Dimension Adaptive Sketching Methods for Faster Regularized Least‑Squares Optimization* <br>47. *Composite Log‑concave Sampling with a Restricted Gaussian Oracle* <br>34. *Improved Analysis for Dynamic Regret of Strongly Convex and Smooth Functions* | 变分近似 + Nemhauser 散度 <br>自适应 sketching（Gaussian / SRHT）<br>限制高斯 oracle + 复合采样 <br>改进的动态 regret 边界 | 多公开子模数据集、机器学习回归基准（CIFAR‑10、MNIST 等） |
| 5 | **模型安全 & 鲁棒性** | 6. *Adversarial Attacks on Brain‑Inspired Hyperdimensional Computing‑Based Classifiers* <br>11. *Exploring the Vulnerability of Deep Neural Networks: A Study of Parameter Corruption* <br>18. *Meta Transition Adaptation for Robust Deep Learning with Noisy Labels* <br>19. *OptiLIME: Optimized LIME Explanations for Diagnostic Computer Algorithms* <br>37. *On Noise Injection in Generative Adversarial Networks* | 基于改进遗传算法的灰盒攻击 <br>参数腐蚀指标 + 梯度估计 <br>元学习噪声转移矩阵（无需锚点）<br>稳定‑一致性 LIME 框架 <br>几何噪声注入的 Riemannian 分析 | 手写数字 (MNIST)；CIFAR‑10、ImageNet；医学诊断数据集 |
| 6 | **推荐系统 & 序列建模** | 25. *Self‑Supervised Reinforcement Learning for Recommender Systems* <br>42. *AMEIR: Automatic Behavior Modeling, Interaction Exploration and MLP Investigation in the Recommender System* <br>13. *Training with Multi‑Layer Embeddings for Model Reduction* <br>14. *Adjoined Networks: A Training Paradigm with Applications to Network Compression* | 双层输出（自监督 + RL）<br>三阶段 NAS 搜索空间 + 一次性随机搜索 <br>多层线性嵌入 + 有效秩降维 <br>同步训练教师‑学生 + 参数共享 | Criteo‑Kaggle、Avazu、ImageNet（用于压缩实验） |
| 7 | **因果结构学习 & 低秩建模** | 17. *On Low Rank Directed Acyclic Graphs and Causal Structure Learning* <br>5. *Node Embeddings and Exact Low‑Rank Representations of Complex Networks* | 低秩假设 + 现有低秩技术改编 <br>基于 Logistic PCA 的精确低维因子分解 | 多真实网络（社交、引用等） |
| 8 | **可解释性 & 解释模型** | 19. *OptiLIME* <br>55. *Scalable Partial Explainability in Neural Networks via Flexible Activation Functions* <br>45. *Gaussian Gated Linear Networks* <br>56. *Deterministic Gaussian Averaged Neural Networks* | 稳定‑一致性 LIME <br>激活函数 GP 插值 + Kolmogorov‑Arnold 超分解 <br>局部凸优化的 GLN 扩展到回归/密度建模 <br>确定性 Gaussian 平均 + 证书鲁棒性 | 医学诊断数据、回归基准（UCI） |
| 9 | **生成模型 & 正则化** | 29. *To Regularize or Not To Regularize? The Bias‑Variance Trade‑off in Regularized AEs* <br>37. *On Noise Injection in GANs* <br>49. *Learning Normalizing Flows from Entropy‑Kantorovich Potentials* | 可学习的潜在先验（FlexAE） <br>Riemannian 噪声注入新策略 <br>将连续 Normalizing Flow 表示为势函数梯度 | MNIST、CIFAR‑10、ImageNet |
| 10 | **理论分析 & 训练动态** | 39. *The Hidden Convex Optimization Landscape of Two‑Layer ReLU Neural Networks* <br>43. *Is the Skip Connection Provable to Reform the Neural Network Loss Landscape?* <br>57. *Dynamical Mean‑Field Theory for SGD in Gaussian Mixture Classification* | 全局最优等价的凸规划 <br>skip‑connection 对子层集合连通性的影响 <br>DMFT 给出高维 SGD 动力学闭式解 | 合成高斯混合、MNIST、CIFAR‑10 |
| … | **其他方向**（如分布式优化、贝叶斯学习、粒子过滤、混合专家、对抗式多臂赌博、等） | 24, 23, 46, 41, 27 等 | 见章节 12‑14 | 见对应章节 |

> **总体热点**：  
> 1. **自监督与多视图对比**在视觉与图结构两大域均取得突破，出现信息论驱动的统一框架（论文 1）以及针对图的多视图对比学习（论文 2）。  
> 2. **强化学习/控制的鲁棒性**：从传统 SPRT 到对抗噪声的在线 LQR 再到元学习噪声转移矩阵，呈现“从理论到系统实现”的完整链路。  
> 3. **模型安全与可解释性**：跨越对抗攻击（6）→参数腐蚀度量（11）→解释方法的稳定化（19）→整体可解释网络结构（55），形成安全‑解释闭环。  
> 4. **低秩与嵌入的重新审视**：低秩假设被用于因果结构学习（17）和网络嵌入的精确分解（5），展示低维模型在稀疏高三角度网络中的潜力。  
> 5. **压缩与自动化架构搜索**：Adjoined Networks（14）与 AMEIR（42）展示了“训练‑压缩‑搜索”三位一体的趋势。  

---

## Ⅱ. 代表性工作细节  

### 1. 自监督学习从多视角出发  
- **论文 1**：《Self‑supervised Learning from a Multi‑view Perspective》  
  - **核心贡献**：提出基于信息论的框架，解释为何自监督能够“保留任务相关信息、排除任务无关信息”。在此框架下，作者设计**复合目标**，桥接对比学习（contrastive）和预测学习（predictive），并额外加入**去除无关信息**的项。  
  - **实验**：在受控实验中验证复合目标对任务相关/无关信息的影响；进一步检验在传统多视图不可见的跨视图冗余场景下的泛化能力。  

- **论文 31**：《Self‑Supervised Relational Reasoning for Representation Learning》  
  - **核心贡献**：构造**关系推理头**，在自监督阶段学习 **intra‑reasoning**（同体关系）与 **inter‑reasoning**（跨体关系），并证明该目标等价于最大化 Bernoulli 对数似然，进而可视作 **互信息** 的高效近似。  
  - **实验**：在 ImageNet、CIFAR‑10、Image Retrieval 等基准上，整体准确率比最强对手平均提升 14%，对比损失比最新 SOTA 提升 3%。  

> **科普解释**：自监督学习不需要人工标签，而是让模型自己产生“伪标签”。这里的“多视角”把原始图像和经过数据增强得到的图像视作同一信息的不同表达；信息论框架告诉我们，好的自监督目标应当让模型学会保留对下游任务有用的特征，丢弃无用的噪声。  

### 2. 图神经网络的多视图对比与高效采样  
- **论文 2**：《Contrastive Multi‑View Representation Learning on Graphs》  
  - **核心贡献**：在图上构造两种结构视图——**一阶邻居视图** 与 **图扩散视图** ——进行对比学习。实验发现，**超过两视图或多尺度对比**并不提升性能；最佳结果由上述两视图实现。  
  - **实验**：在 8 项节点/图分类基准（Cora、Reddit‑Binary 等）下采用 **线性评估协议**，取得 **86.8%**（Cora）和 **84.5%**（Reddit‑Binary）的准确率，分别比前 SOTA 提升 5.5% 与 2.4%。  

- **论文 27**：《Bandit Samplers for Training Graph Neural Networks》  
  - **核心贡献**：把 **采样方差最小化** 看作 **对抗式 bandit** 问题。提出 **探索‑利用** 的采样策略，使得在邻居嵌入或学习权重随训练动态变化的情况下，也能逼近最优采样分布（误差上界为最优的 3 倍）。  
  - **实验**：在多个公开图数据集（包括 Cora、Pubmed、Reddit 等）上验证采样效率和模型精度的提升。  

- **论文 22**：《Interferometric Graph Transform: a Deep Unsupervised Graph Representation》  
  - **核心贡献**：提出 **复数谱图卷积** 的深层无监督网络（IGT），通过 **贪婪凹目标** 学得 **判别+不变** 双重特征。实验显示 IGT 能够在 **MNIST、CIFAR‑10、Authorship、Facebook、SBU、NTU** 等任务上设立光谱图领域的**新 SOTA**。  

> **科普解释**：图神经网络的目标是把网络结构（节点、边）映射成向量，使得相似结构的节点在向量空间里靠近。对比学习相当于让网络学会区分“来自相同视角的两个图”与“来自不同视角的两个图”。在图上，“视角”可以是“只看直接邻居”或“看更远的扩散”。  

### 3. 强化学习与在线控制的“最佳两边”  
- **论文 4**：《Sequential Density Ratio Estimation for Simultaneous Optimization of Speed and Accuracy》  
  - **核心贡献**：将传统 **SPRT**（序列概率比检验）与 **深度神经网络** 结合，提出 **SPRT‑TANDEM**。创新的 **LLLR** 损失能够在 **有相关性（最多 N 条前向样本）** 的序列数据上估计对数似然比。  
  - **实验**：在 **Nosaic‑MNIST、UCF101、SiW** 三个视频数据集上，使用更少的样本实现显著更高的分类准确率。  

- **论文 10**：《Simultaneously Learning Stochastic and Adversarial Episodic MDPs with Known Transition》  
  - **核心贡献**：利用 **Follow‑the‑Regularized‑Leader (FTRL)** 与 **混合正则化器**（受 Zimmert 等 2019 年工作启发）实现 **“best‑of‑both‑worlds”**：在 **随机** 环境下实现 **O(log T)** regret；在 **对抗** 环境下实现 **~O(√T)** regret；在 **受噪声 C** 的中间情形实现 **~O(√C)** regret。  
  - **技术要点**：正则化器的 **非对角 Hessian** 及其复杂逆矩阵的分析是关键创新，可独立用于其他 bandit/MDP 场景。  

- **论文 28**：《Transient Non‑Stationarity and Generalisation in Deep Reinforcement Learning》  
  - **核心贡献**：发现 **训练过程中的短暂非平稳**（行为策略随时间变化）会在神经网络内部留下“记忆痕迹”，削弱泛化。提出 **Iterated Relearning (ITER)**，即周期性把当前策略迁移到 **全新初始化的网络** 中继续训练，以降低非平稳影响。  
  - **实验**：在 **ProcGen、Multiroom** 两大通用 RL 任务上，ITER 显著提升泛化性能。  

- **论文 40**：《Making Non‑Stochastic Control (Almost) as Easy as Stochastic》  
  - **核心贡献**：针对 **非随机控制**（对手噪声）提出基于 **Online Newton Step** 的新算法，实现 **~O(√T)** regret（未知动力学）和 **poly(log T)** regret（已知动力学），表明 **随机噪声对 regret 的帮助极其有限**。  
  - **技术亮点**：构造了针对 **任意对手噪声、非二次成本、部分观测** 的统一框架，使用 **OCO‑with‑memory** 的政策 regret 分析。  

- **论文 41**：《Continuous Action Reinforcement Learning from a Mixture of Interpretable Experts》  
  - **核心贡献**：在 **策略迭代** 框架中保持 **值函数的深度网络**，但策略本身由 **可解释专家混合**（每个专家依据与原型状态的距离选取动作）构成；解决了 **原型状态选取的不可微** 问题。  
  - **实验**：在 **连续
