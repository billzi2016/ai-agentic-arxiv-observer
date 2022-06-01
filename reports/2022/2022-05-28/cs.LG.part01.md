# 2022-05-28 · cs.LG · Part 1/1

> 论文数：39 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑05‑28  cs.LG 论文日度研究动态报告**  
（共 39 篇，全文基于摘要原文，无任何捏造或推断）

---

## 一、热点方向概览

| 方向 | 代表性论文 | 主要创新点 |
|------|------------|------------|
| **分子/材料机器学习 & 物理约束** | So3krates（[1]） | 通过 **球面调和坐标 (SPHC)** 与 **球面自注意力** 捕获任意尺度的非局部量子效应，参数更少、训练/推理更快。 |
| **隐私保护、合成数据 & 联邦学习** | MC‑GEN（[2]）<br>Federated Neural Bandits（[8]）<br>Efficient Federated Learning with Spike Neural Networks（[10]）<br>Large‑Scale Privacy‑Preserving Network Embedding（[26]） | 多层聚类 + 差分隐私生成高效合成数据； **FN‑UCB** 融合两种上置信界实现通信高效的联邦 bandit；在 IoV 场景中用 **SNN** 替代 CNN，兼顾能耗与隐私；通过网络扰动实现对 **私有链接** 推断攻击的防御。 |
| **鲁棒学习 & 标签噪声** | Deep Learning with Label Noise（[3]）<br>Approximate Conditional Coverage & Calibration（[9]）<br>Fair Labeled Clustering（[18]） | **层次标签结构** 融入训练，无需改网络结构；基于 **KNN‑Transformer** 的 **Venn‑ADMIT** 预测集实现条件校准；在聚类‑决策后置标签的公平性设定下，提供多项多项式时间可解算法。 |
| **频率偏置 & 损失函数设计** | Tuning Frequency Bias（[4]） | 通过 **NTK** 与 **Sobolev‑norm** 损失，理论化非均匀数据下的频率偏置，可主动放大、抑制或逆转。 |
| **图神经网络、图表示学习与图聚类** | Deep Embedded Clustering for Attributed Networks（[5]）<br>Going Deeper into Permutation‑Sensitive GNNs（[19]）<br>Rethinking Semi‑supervised Learning on Graphs（[20]） | 统一拓扑‑属性视图的 **分布一致性约束**； **Permutation‑Sensitive** 聚合在 2‑WL 与 3‑WL 间取得更强判别力；提出 **IGB** 基准，解决半监督图学习的过度调参问题。 |
| **时序知识图谱推理** | TFLEX（[7]） | 首个在 **Temporal KG** 上实现 **复杂查询嵌入** 的框架，向量逻辑同时处理实体集合逻辑和时间戳逻辑（After/Before/Between）。 |
| **强化学习在组合优化中的新方法** | Retro Branching（[17]）<br>Multi‑Source Transfer RL (Deep Model‑Based)（[21]）<br>Task‑Agnostic Continual RL (3RL)（[32]） | 通过 **回溯路径** 将 MILP 的 B&B 过程拆解为短轨迹，实现无专家的 RL 分支；自动从多源任务抽取转移信息；在 **任务无关** 连续 RL 中引入 **Replay‑based RNN**，提升在高维连续任务上的适应性。 |
| **统计鲁棒估计 & 结构化稀疏学习** | List‑Decodable Sparse Mean Estimation（[16]）<br>Feature Subset Selection for Kernel SVM via MIO（[13]） | 首个 **多项式时间**、**poly‑log 维度** 的稀疏均值估计算法；基于 **kernel‑target alignment** 的 **MILO** 框架实现 SVM 特征子集最优选择。 |
| **模型压缩、通信效率与硬件容错** | Gating Dropout（[15]）<br>ByteComp（[29]）<br>Efficient‑Adam（[31]）<br>Fault‑Aware Design & Training（[23]） | 在 **MoE** 中加入 **Gating Dropout** 降低跨机通信并提升正则化； **ByteComp** 用决策树抽象统一压缩策略并在毫秒级给出近最优方案； **Efficient‑Adam** 通过双向量化与误差反馈实现 **Adam** 的通信压缩；提出 **零开销** 硬件故障鲁棒训练方法。 |
| **应用层面：数学推理、建筑脆弱性评估、医学 ECG 等** | Learning Math Reasoning from Self‑Sampled Solutions（[11]）<br>Visual Perception of Building Vulnerability（[28]）<br>Core‑set Selection for ECG (CSUME)（[34]）<br>LPANet（[24]） | 通过 **自采样全对/部分正确解** 扩大数学任务的解空间；用街景图像+深度学习生成 **块级建筑脆弱指数**；基于 **解释性度量** 的 ECG 核心集选取将标注成本降低 50%。 |
| **其他新颖方法** | List‑Decodable Sparse Mean Estimation（[16]）<br>Optimal Decision Diagrams（[33]）<br>Group‑wise Reinforcement Feature Generation（[36]）<br>Functional Linear Regression of CDFs（[37]）<br>Unified Weight Init for TCNNs（[38]）<br>Parameter‑Efficient KD (PESF‑KD)（[39]） | 从 **稀疏多项式过滤** 到 **混合整数规划** 训练 **决策图**； **层级强化学习** 自动生成解释性特征； **CDF 回归** 给出 **最小化误差** 的上界；为 **张量化卷积网络** 提供统一的 **方差保持初始化**；提出只更新适配器的 **KD** 方案，实现 **学生友好、参数高效** 的知识蒸馏。 |

---

## 二、代表性工作深度剖析

### 1. So3krates：从几何到非局部注意力的跨尺度量子建模  
- **核心技术**：使用 **球面调和坐标 (SPHC)** 为每个原子提供高阶几何信息；在 SPHC 空间构造 **球面过滤器**，实现 **球面自注意力**。  
- **创新意义**：传统 Message Passing Neural Network (MPNN) 只能捕获局部相互作用，So3krates 通过 **几何与特征解耦**，能够在任意距离上捕获电子的非局部效应。  
- **实验表现**：在公开 QM9、MD17 等基准上 **参数量仅为 0.25‑0.4×**，训练提速 **6‑14 倍**，推理加速 **2‑11 倍**，并匹配或超越最先进模型。  

### 2. MC‑GEN：差分隐私合成数据的层次聚类框架  
- **方法概述**：先对原始数据进行 **多层聚类**，再在每个聚类内部使用 **差分隐私生成模型**（DP‑GAN）生成合成子数据。  
- **优势**：聚类降低了高维数据的噪声放大效应，使得在相同隐私预算下的 **实用性显著提升**。实验在多个分类任务上验证了 **效用 > 其他三种基准**。  

### 3. 深度学习与标签噪声的层次化处理  
- **思路**：引入 **标签层次结构**（如 “动物 → 哺乳动物 → 狗”），在训练时让网络在每个层次上分别学习。  
- **特点**：不需要改动网络结构或优化器；在合成噪声数据、真实噪声数据以及 **预训练模型** 上均取得 **SOTA**。  
- **对非专业读者的解释**：想象把“狗”这层标签拆成“动物→哺乳动物→狗”，即使“狗”标签被错标，网络仍能在更粗的层次上得到正确的信号，从而降低错误传播。  

### 4. Tuning Frequency Bias：利用 Sobolev 损失调节频率偏置  
- **理论贡献**：在 **Neural Tangent Kernel (NTK)** 分析框架下，以 **数据依赖的 quadrature** 推导非均匀采样情况下的频率偏置公式。  
- **实践方案**：将原始 **L2** 损失换成 **Sobolev** 范数（引入梯度信息），可以 **放大、抑制甚至逆转** 高频学习的速度。  
- **意义**：为解决实际数据分布不均匀导致的“低频先学、高频滞后”提供了可操作的工具。  

### 5. Deep Embedded Clustering for Attributed Networks（DCP）  
- **模型结构**：双 AutoEncoder —— **Graph AE** 捕捉拓扑结构，**Attribute AE** 捕捉节点属性；在 **潜空间** 引入 **分布一致性约束**，强制两视图的聚类分布保持一致。  
- **实验**：在 Cora、Citeseer 等数据集上表现优于或持平于最新的 **属性网络** 聚类方法。  

### 6. TFLEX：时序复杂查询嵌入  
- **挑战**：在 **Temporal KG** 上解答需要返回 **实体** 或 **时间戳** 的查询，且需同时处理 **集合逻辑** 与 **时间逻辑**。  
- **解决方案**：用 **向量逻辑** 表示实体集合操作，用 **时间向量逻辑** 处理 After/Before/Between 三类时间操作；构造 **三套数据集** 来评估。  
- **贡献**：首个在 TKG 上实现 **FOL** 全部逻辑操作的嵌入模型，显著提升多模式查询的准确率。  

### 7. Federated Neural Bandits（FN‑UCB）  
- **设置**：多个代理在不共享原始观测的情况下协同进行 **上下文 bandit** 学习。  
- **技术细节**：组合 **两种 UCB**：① 基于共享观测的 **UCB^a**（加速探索），② 基于 **联邦平均 NN 参数** 的 **UCB^b**（提升利用）。理论上证明 **累计 regret** 与 **通信轮次数** 均为 **子线性**。  

### 8. Approximate Conditional Coverage & Calibration via Neural Model Approximations  
- **目标**：为分类模型输出 **条件单例校准集合**，即在每个类上都能提供 **可靠的置信集合**。  
- **方法**：利用 **KNN‑近似 Transformer** 挖掘 **预测可靠性信号**，在此基础上构建 **Mondrian Conformal Predictors** + **Inductive Venn‑ADMIT**，得到保守且稳健的校准。  
- **实验**：在 NLP 分类的 **长尾** 与 **分布漂移** 情境下优于最新的 **Conformal Predictors**。  

### 9. Efficient Federated Learning with Spike Neural Networks（SNN）  
- **动机**：IoV 端设备算力受限，传统 CNN 训练成本高。  
- **创新**：引入 **脉冲神经网络 (SNN)**，并基于 **神经接受域** 设计 **像素/空间编码**，实现 **高精度 + 能耗低**。  
- **结果**：相较于联邦 CNN，SNN 在 **准确率、噪声鲁棒性、能耗** 三方面均有优势。  

### 10. List‑Decodable Sparse Mean Estimation  
- **问题**：在 **α ≤ 0.5** 的 **列可解** 设置下，样本中混有大量对手干扰。  
- **算法**：使用 **低阶稀疏多项式过滤** 来剔除异常；随后在残余样本上进行 **稀疏均值估计**。  
- **理论保证**：**多项式时间**、**样本复杂度 O(poly(k, log d))**，即在高维环境下仍保持 **对数级样本需求**。  

### 11. Retro Branching（RL for B&B）  
- **核心想法**：将完整的 **branch‑and‑bound 树** 拆分为 **子树路径**（retro trajectories），每条路径长度较短，奖励更密集。  
- **优势**：摆脱对 **专家标签** 的依赖，实现 **纯 RL** 学习；在 4 项组合优化任务上 **3‑5 倍** 超越现有 RL 分支算法，逼近 **模仿学习** 的上限。  

### 12. Fair Labeled Clustering  
- **场景**：聚类后人工为每个聚类打标签（如 “雇佣/拒绝”），公平要求 **标签层面** 的族群比例平衡，而非每个簇内部。  
- **算法**：提供 **多项多项式时间** 的精确/近似解法；在 **噪声水平** 不同的约束下给出 **随机** 最优解的期望保证。  
- **实验**：在真实招聘数据集上展示 **公平性** 与 **聚类质量** 的双提升。  

### 13. Gating Dropout（MoE 通信压缩）  
- **问题**：在 **Mixture‑of‑Experts** 的 **分布式训练** 中，token‑expert 路由导致跨机器大量通信。  
- **方案**：在训练时以一定概率 **丢弃 gating**，让 token 直接在本机执行；同时，这种随机性在数学上等价于 **正则化**，提升模型泛化。  
- **实验**：在多语言机器翻译任务上显著 **加速收敛**（更低 wall‑clock time）且 **BLEU** 提升。  

### 14. ByteComp：统一的梯度压缩策略搜索  
- **抽象层**：构造 **决策树** 表达所有可能的 **压缩‑顺序‑位置** 组合，建立 **张量交互模型**（计算、通信、压缩），并在 **毫秒级** 内通过 **启发式搜索** 选出近似最优方案。  
- **收益**：在 ResNet‑50、BERT 等 DDL 任务上 **提升吞吐量 77%**，并且所选压缩策略仅 **比全局最优差几％**。  

### 15. Efficient‑Adam：通信高效的分布式 Adam  
- **
