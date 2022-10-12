# 2022-10-09 · cs.LG · Part 1/1

> 论文数：22 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑10‑09  cs.LG（机器学习）日度研究动态报告**  
（共 22 篇论文，全文基于摘要撰写，未加入任何未出现的信息）

---

## 一、总体热点概览  

| 研究方向 | 涉及论文编号 | 关键技术/概念 |
|---------|--------------|--------------|
| **少样本 / 持续学习** | 1、3 | Few‑Shot Continual Active Learning、Hierarchical Optimal Transport、伪回放、Gaussian Mixture、分布校准 |
| **强化学习（RL）理论与方法** | 5、9、13、14 | 覆盖性（coverability）/Sequential Extrapolation 系数、解耦上下文学习、状态优势加权、Wasserstein DR‑优化的 Coreset |
| **大规模/高效模型推理与压缩** | 11、17、20 | 衰减快权（decaying fast weights）、无对抗样本的鲁棒剪枝、DL 推理框架综合基准 |
| **不确定性估计与分布漂移校准** | 7、15 | 测度保守性（conformal predictor）再校准、Score‑FPE 正则化 |
| **聚类 / 新类别发现** | 2、8 | 深度聚类全景调研、连续类别发现（Continuous Category Discovery） |
| **数据压缩 / Coreset** | 12、14 | 关系型数据的 Aggregation‑Tree、Wasserstein‑DR‑优化的双重 Coreset |
| **异常检测与可解释性** | 4、19 | 序列异常条目定位（Counterfactual）、自适应 Adam 关键因素剖析 |
| **结构动力学建模** | 6 | 神经化扩展卡尔曼滤波（Neural EKF） |
| **大数据/不平衡采样** | 16 | 基于 LSH 的实例选择（Instance Selection） |
| **生成模型与对抗训练** | 19 | 归一化 SGDA（nSGDA）在 GAN 训练中的作用 |
| **对称性学习** | 21 | 从网络中抽取 Lie‑group 生成元 |
| **降维 / 统计学习** | 22 | 基于随机神经网络的非线性充分降维 |
| **应用层面** | 18 | 基于马尔可夫链的 Rasch 模型参数估计（教育/推荐） |

> **趋势解读**  
> 1. **少样本与持续学习** 正在向“主动获取标签 + 分布校准”融合的方向发展，凸显机器人/边缘设备在标签稀缺环境中的实用需求。  
> 2. **RL 的结构性分析**（coverability、状态优势）和 **元学习的上下文解耦**，表明社区在寻找更具理论解释力且跨域可迁移的样本效率提升方式。  
> 3. **模型压缩与高效推理** 从算法层面的“快权”到硬件层面的“无对抗样本剪枝”，体现了对部署成本（GPU/边缘）和鲁棒性的双重关切。  
> 4. **不确定性校准** 与 **生成模型的自适应梯度** 正在借助更严谨的数学约束（Score‑FPE、梯度归一化）提升模型可靠性。  
> 5. **Coreset 与数据压缩** 正向关系型数据、Wasserstein‑DR‑优化等复杂场景扩展，体现了“大数据+鲁棒性”需求的交叉。

---

## 二、代表性工作详解  

### 1. 少样本 / 持续学习（Few‑Shot Continual Learning）

#### 共性  
- 目标：在**标注预算极其有限**的情境下，持续学习新类别并避免对旧知识的灾难性遗忘。  
- 关键技术：**伪回放（pseudo‑rehearsal）**、**主动学习（active learning）**、**分布校准**，并且**统一的概率模型**（如高斯混合）在多个任务之间共享。

#### 1.1 论文 [1] “Few‑Shot Continual Active Learning by a Robot”  
- **框架**：每个类别用**统一的 Gaussian Mixture Model (GMM)** 表示；在新增任务中，利用 **不确定性度量**（基于 GMM）挑选最具信息量的未标记样本进行标注。  
- **防忘机制**：**伪回放**（生成伪样本模拟旧任务数据）减轻灾难性遗忘。  
- **实验**：在 **CORe‑50**（对象分类）以及真实 humanoid 机器人平台上，取得 **SOTA** 结果，验证了在真实环境中仅凭少量用户标注即可完成 **持续对象学习**。  

#### 1.2 论文 [3] “Adaptive Distribution Calibration for Few‑Shot Learning with Hierarchical Optimal Transport”  
- **核心思路**：将 **分布校准** 建模为 **层次式 Optimal Transport (H‑OT)**，学习 **新类 ↔ 基类** 的自适应权重矩阵。  
- **两层 OT**：  
  - **高层 OT**：最小化新样本分布与基类分布之间的距离，得到 **自适应传输计划（权重）**。  
  - **低层 OT**：在基类内部进一步考虑样本级别的权重，使得 **统计转移** 更细粒度。  
- **优势**： plug‑and‑play 方案，可直接嵌入现有 few‑shot 分类器；在跨域任务上表现出 **更强的泛化**。  

> **科普**：想象把新菜的味道配方“借”自已有大量实验记录的老菜，Optimal Transport 就像在寻找两道菜之间的最省“调味料”搬运方案，从而让新菜的配方快速可靠。

---

### 2. 强化学习（RL）理论与方法  

#### 2.1 论文 [5] “The Role of Coverage in Online Reinforcement Learning”  
- **概念引入**：**Coverability**（存在一个满足 *concentrability* 条件的采样分布）被视为 **MDP 的结构属性**，即便在线算法并不知道该分布，也能利用它实现 **样本高效探索**。  
- **结果**：标准探索算法（如 UCB‑type、Posterior Sampling）在 **coverable MDP** 中可获得 **更佳的样本复杂度**；而 **弱覆盖**（offline RL 常用）不足以保证在线学习效率。  
- **新度量**：提出 **Sequential Extrapolation Coefficient**，统一解释 **Bellman rank**、**Bellman‑Eluder dimension** 等已有复杂度度量的不足。  

#### 2.2 论文 [9] “Decomposed Mutual Information Optimization for Generalized Context in Meta‑Reinforcement Learning” (DOMINO)  
- **任务**：在 **Meta‑RL** 中学习一个 **紧凑上下文向量**，帮助策略快速适应 **多变的转移动态**。  
- **技术**：最大化 **上下文 ↔ 历史轨迹的互信息**，同时最小化 **状态转移预测误差**。通过 **信息分解**（Decomposed Mutual Information）实现 **上下文的可解释且去耦**。  
- **实验**：在多种动态变化环境下，DOMINO 所学上下文提升了 **模型‑基** 与 **模型‑自由** RL 的 **样本效率** 与 **未见环境的性能**。  

#### 2.3 论文 [13] “State Advantage Weighting for Offline RL”  
- **创新**：从 **动作优势** $A(s,a)$ 转向 **状态优势** $A(s,s')$，并基于 **Q\_{ss}** 学习。  
- **理念**：先把 **高奖励状态** 找出来，再让策略学习 **如何到达** 这些状态，进而 **解耦动作价值**。  
- **实验**：在 **D4RL** 基准上显著超越了常见的离线 RL 基线，并在 **从离线到在线迁移** 时保持稳健。  

#### 2.4 论文 [14] “Coresets for Wasserstein Distributionally Robust Optimization Problems”  
- **目标**：为 **WDRO**（Wasserstein 鲁棒优化）构造 **$\epsilon$‑coreset**，降低 **min‑max** 计算的复杂度。  
- **核心方法**：利用 **强对偶性** 将原始 WDRO 转为 **对偶形式**，进而在对偶空间上进行 **网格采样（grid sampling）**，得到 **“双重 Coreset”**。  
- **理论保障**：证明 **误差上界** 与原始 WDRO 目标直接挂钩。实验表明在 **logistic regression、SVM** 等任务上可实现 **数十倍加速**。  

> **科普**：在 RL 里，“覆盖”就像城市里每条街都有监控摄像头——即使我们不直接看到摄像头的画面，只要它们存在，算法就能更快找到有价值的路线。

---

### 3. 大规模/高效模型推理与压缩  

| 论文 | 关键贡献 | 场景/实验 |
|------|----------|-----------|
| **[11] Fine‑Tuning Pre‑trained Transformers into Decaying Fast Weights** | 提出 **衰减快权（decaying fast weights）** 替代自注意力的 **kernel‑based 循环近似**，实现 **GPU 上 O(1) 生成复杂度**，在 **GPT‑2** 上性能几乎与完整注意力持平（99%）。 | 在 **WikiText‑103** 上验证，可直接用于大模型的推理加速。 |
| **[17] Pruning Adversarially Robust Neural Networks without Adversarial Examples** | **无对抗样本** 进行鲁棒剪枝：用 **自蒸馏 + Hilbert‑Schmidt 信息瓶颈** 约束，在保持 **对五种 SOTA 攻击** 的鲁棒性的同时显著压缩模型。 | 在 **MNIST、CIFAR‑10/100** 上实验，代码已开源。 |
| **[20] Deep Learning Inference Frameworks Benchmark** | 对四大 **DL 推理框架**（未列名）在 **CPU‑GPU 多配置** 下进行 **速度、显存、算力** 综合评测；首次定位 **同一 GPU 上多模型并行推理** 的加速空间。 | 为云/边缘服务提供 **部署选型指南**。 |

> **科普**：传统 Transformer 生成每个词时都要“看一遍”所有已生成词，计算量随句长线性增长。Fast‑weight 方法像在记忆里放一个 **“衰减的快速通道”**，每次只取最新信息，从而让生成时间几乎不随句子长度变化。

---

### 4. 不确定性估计与分布漂移校准  

#### 4.1 论文 [7] “Test‑time Recalibration of Conformal Predictors Under Distribution Shift Based on Unlabeled Examples”  
- **问题**：Conformal predictor 需要 **校准集** 与测试分布一致；在分布漂移情况下缺少标记数据，传统校准失效。  
- **方案**：利用 **未标记样本** 估计新的 **阈值（cutoff）**，在 **自然漂移** 场景下实现 **可靠的集合预测**；并在特定漂移模型下提供 **理论保证**（虽然无法对所有漂移保证）。  

#### 4.2 论文 [15] “FP‑Diffusion: Improving Score‑based Diffusion Models by Enforcing the Underlying Score Fokker‑Planck Equation”  
- **核心洞见**：现有 **Denosing Score Matching (DSM)** 训练的 **score** 并不满足 **Score‑FPE**（噪声条件 score 必须满足的 Fokker‑Planck 方程）。  
- **改进**：在 DSM 目标上加入 **Score‑FPE 正则化项**，强迫学习的 score 具备 **自洽性**，提升 **似然** 与 **保守性**。实验在多数据集上证实 **生成质量提升**。  

> **科普**：Conformal 方法像给模型“信心区间”，而 FP‑Diffusion 则确保“噪声去除的数学方程”始终成立，使生成的图像更“合规”。

---

### 5. 聚类与新类别发现  

#### 5.1 论文 [2] “Deep Clustering: A Comprehensive Survey”  
- **结构化综述**：从 **数据来源** 划分四大类：① 单视图深度聚类、② 半监督深度聚类、③ 多视图深度聚类、④ 迁移深度聚类。  
- **贡献**：系统对比 **方法论、先验、网络结构**，并指出 **跨模态、跨领域** 的应用场景仍缺乏统一框架。  

#### 5.2 论文 [8] “Grow and Merge: A Unified Framework for Continuous Categories Discovery”  
- **新任务**：**连续类别发现（Continuous Category Discovery，CCD）**——在 **流式未标记数据** 中持续发掘新类别，同时保持已知类别的分类性能。  
- **两阶段机制**：  
  1. **Grow**：通过 **自监督学习** 增强特征多样性，提升对新类的挖掘能力。  
  2. **Merge**：将 **增长的模型** 与 **静态分类模型** 融合，保证已知类的判别力。  
- **实验**：在多个基准上显著超越当前 **静态新类发现** 方法。  

> **科普**：想象一个图书馆在不断收到新书，系统需要 **不停学习** 这些新书的类别，同时不忘记已经归类好的旧书。Grow‑Merge 就是先 **扩充视野** 再 **统一归档** 的策略。

---

### 6. 数据压缩与 Coreset 研究  

#### 6.1 论文 [12] “Coresets for Relational Data and The Applications”  
- **挑战**：传统 Coreset 假设 **完整数据矩阵** 已经 materialized；而 **关系型数据** 需要多表 Join，代价高。  
- **方案**：提出 **Aggregation‑Tree with Pseudo‑Cube**，自底向上构建 **层次式聚合树**，在不完全展开 Join 的情况下生成 **小规模 Coreset**。  
- **应用**：在 **聚类、逻辑回归、SVM** 等学习任务上，理论上保证 **误差界**，并在实际数据上验证 **计算量显著下降**。  

#### 6.2 论文 [14]（同上）  
- 已在第 2 节详细阐述 **Wasserstein‑DR‑优化的 dual Coreset**。

---

### 7. 异常检测与可解释性  

#### 7.1 论文 [4] “Fine‑grained Anomaly Detection in Sequential Data via Counterfactual Explanations”  
- **两层框架**：  
  - **深度 SVDD**：先对整条序列判定是否异常。  
  -
