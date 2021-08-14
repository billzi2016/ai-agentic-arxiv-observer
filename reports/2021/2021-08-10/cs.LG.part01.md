# 2021-08-10 · cs.LG · Part 1/1

> 论文数：31 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑08‑10 **cs.LG** 当日研究动态报告  

**总体概览**  
本日共有 31 篇论文，涉及 **神经网络结构搜索、对抗噪声与隐私保护、分布式/去中心化优化、时序建模与系统控制、图神经网络、强化学习在实际服务中的落地、混合模型在医学影像、数据驱动的组合优化、硬件加速与高效模型、机器学习公平性以及若干基础理论与方法** 等多个前沿方向。  
从整体来看，**隐私保护与安全**、**高效分布式训练**、**图学习新范式**、**强化学习在工业与数据处理中的迁移**、以及 **硬件友好型模型** 是本日最为集中的热点；与此同时，若干综述与基础工作为这些热点提供了理论支撑和研究路线图。

下面按主题对所有论文进行系统梳理，分别给出每篇工作的核心贡献、方法要点、实验场景以及可能的研究意义。

---

## 1. 神经架构搜索（NAS）新视角  
### 1.1 代表性工作  
- **Rethinking Architecture Selection in Differentiable NAS**  
  - **核心贡献**：指出在 **Differentiable NAS**（如 DARTS）中常用的“最大架构参数对应的操作即为最佳”这一假设不成立。提供了 **理论与实证分析**，证明架构参数的大小并不能可靠反映操作对超网络（supernet）性能的真实贡献。  
  - **新方法**：提出 **基于扰动的架构选择（perturbation‑based selection）**，通过对每个候选操作施加微小扰动，直接测量其对超网络整体性能的影响，从而决定最终结构。  
  - **实验**：对多种已有的可微 NAS 方法重新进行架构抽取，发现新选择策略能够“一致显著提升”抽取的结构质量；同时在 DARTS 的多个已知失效模式（如 “skip‑connection 过多”）下，新的选择方式显著缓解了这些问题。  
  - **意义**：突显 **NAS 研究应将“搜索阶段”与“架构抽取阶段”同等重视**，为后续可微 NAS 方法提供了可直接替换的后处理模块。

---

## 2. 对抗噪声、隐私泄露与隐式正则化  
### 2.1 对抗噪声生成  
- **On Procedural Adversarial Noise Attack And Defense**  
  - **贡献**：基于 **Procedural Noise**（Simplex noise、Worley noise）构造 **数据无关的 Universal Adversarial Perturbations (UAPs)**，即不依赖梯度信息或目标数据分布的全局扰动。  
  - **方法**：利用渲染技术生成“阴影”噪声，保持图像语义不变的同时干扰分类模型。实验表明在不改变语义表征的前提下，攻击成功率优于已有的 UAP 方法。  

### 2.2 隐私保护机器学习综述  
- **Privacy‑Preserving Machine Learning: Methods, Challenges and Directions**  
  - **贡献**：系统性梳理 **隐私保护机器学习（PPML）** 的技术栈，提出 **PGU（Phase‑Guarantee‑Utility）三元模型** 用于评估不同方案在 **隐私保障阶段、保证强度与实用性** 之间的平衡。  
  - **趋势**：指出 PPML 已跨越 **机器学习、系统、密码学、法规** 四大维度，未来需要在 **跨学科协同、可组合框架** 方面进一步突破。  

### 2.3 梯度泄露防御  
- **PRECODE – A Generic Model Extension to Prevent Deep Gradient Leakage**  
  - **核心**：在任意网络结构中插入 **Variational Modeling**（基于随机采样的变分模块），形成 **PRECODE** 插件。该插件通过在前向传播中引入随机噪声，使得攻击者从梯度中逆向重建原始数据的成功率降至 **0%**。  
  - **实验**：在两种模型架构、三类数据集上对抗最先进的梯度逆向攻击，几乎不影响模型收敛速度和最终精度，展示了 **“几乎免费”** 的隐私防护潜力。  

### 2.4 隐式正则化  
- **The Benefits of Implicit Regularization from SGD in Least Squares Problems**  
  - **贡献**：在 **线性回归（最小二乘）** 的 **过参数** 与 **欠参数** 两大情形下，给出 **SGD 与 Ridge Regression** 在 **样本需求、泛化误差** 上的严格比较。证明在同等或稍多的样本数下，**未加显式正则化的 SGD** 能至少与最佳 Ridge 解等效，且在某些实例上显著更优。  
  - **意义**：为 **“SGD 的隐式正则化”** 提供了 **实例级、非渐近的** 理论证据，解释了为何在深度学习实践中不加显式正则化仍能取得良好泛化。  

---

## 3. 联邦学习与分布式优化  
### 3.1 客户端异常检测（FL）  
- **ABC‑FL: Anomalous and Benign client Classification in Federated Learning**  
  - **问题**：在 **非 i.i.d.** 环境中，传统的 **数据投毒检测** 难以区分恶意与正常客户端。  
  - **方案**：结合 **特征降维 + 动态聚类 + 基于余弦相似度的裁剪**，实现对 **异常客户端** 与 **良性客户端** 的双向分类。实验显示该方法能够 **在保留非 i.i.d. 多样性** 的同时，有效抑制投毒攻击对全局模型的负面影响。  

### 3.2 高效通信的联邦算法  
- **FedPAGE: A Fast Local Stochastic Gradient Method for Communication‑Efficient Federated Learning**  
  - **核心创新**：将 **PAGE（Variance‑reduced Gradient）** 融入 **FedAvg** 框架，形成 **FedPAGE**。  
  - **理论**：在 **凸** 与 **非凸** 两类目标上分别得到 **通信轮数** 的最优上界  
    - **凸**：\(O\!\left(\frac{N^{3/4}}{S\epsilon}\right)\)（相较 SCAFFOLD 提升 \(N^{1/4}\)）  
    - **非凸**：\(O\!\left(\frac{\sqrt{N}+S}{S\epsilon^{2}}\right)\)（相较 SCAFFOLD 提升 \(N^{1/6}S^{1/3}\)）  
  - **实验**：在大规模客户端（\(N\) 上万）场景中验证了 **通信轮数显著下降**，且每轮通信成本与 SCAFFOLD 相同。  

### 3.3 去中心化复合优化（含压缩）  
- **Decentralized Composite Optimization with Compression**  
  - **目标**：在 **去中心化** 环境下解决 **带有非光滑项的随机复合优化**，并兼容 **通信压缩**（任意精度）。  
  - **算法**：提出 **Prox‑LEAD**（Proximal‑Gradient Linear‑Convergent Decentralized algorithm with compression），提供 **泛化的随机设置** 与 **有限和无限样本** 两种收敛分析。  
  - **实验**：在多个基准任务上对比最先进的去中心化算法，显示 **收敛速度更快** 且 **通信量大幅下降**（几乎“免费”）。  

### 3.4 近端点算法复杂度  
- **Complexity of Inexact Proximal Point Algorithm for minimizing convex functions with Holderian Growth**  
  - **贡献**：给出 **Exact / Inexact Proximal Point Algorithm (PPA)** 在 **\(\gamma\)-Holderian 增长** 条件下的 **非渐近迭代复杂度**：  
    - \(\gamma\in[1,2]\) 时为 \(\mathcal{O}(\log(1/\epsilon))\)；  
    - \(\gamma>2\) 时为 \(\mathcal{O}(1/\epsilon^{\gamma-2})\)。  
  - **新颖**：当内部子过程采用 **Proximal Subgradient Method** 时推导出 **Restarting Inexact PPA** 的新复杂度界，实验表明相较已有的 **Subgradient 重启** 方法有 **显著加速**。  

---

## 4. 时序建模、动力系统与系统控制  
### 4.1 深度学习‑动力学模态分解  
- **Deep Learning Enhanced Dynamic Mode Decomposition**  
  - **思路**：结合 **Koopman 运算子**（线性化非线性动力系统的理论工具）与 **自动编码器（AE）**，自动学习 **可观测函数（observables）**，从而改进 **Extended DMD (EDMD)** 中手工指定观测函数的限制。  
  - **模型**：AE 编码生成 **全局流的嵌入**，解码器提供 **从观测空间逆映射**；在嵌入空间使用 **EDMD** 进行谱分解与预测。  
  - **实验**：在若干经典非线性数据集（如流体、摆动系统）上超越标准 **DMD**，实现了 **更精确的状态预测**，尤其在标准 DMD 失效的场景仍保持鲁棒。  

### 4.2 时序分布漂移自适应  
- **AdaRNN: Adaptive Learning and Forecasting of Time Series**  
  - **问题**：时序数据的 **统计属性随时间变化（Temporal Covariate Shift, TCS）** 导致模型分布失配。  
  - **方法**：提出 **Temporal Distribution Characterization**（刻画时间段分布） 和 **Temporal Distribution Matching**（通过分布距离约束降低训练‑测试分布差距），实现 **自适应 RNN**。框架支持 **任意分布距离**（如 Wasserstein、MMD）。  
  - **实验**：在人类活动识别、空气质量预测、金融序列上分别提升 **分类准确率 2.6%** 和 **RMSE 9.0%**；并展示该匹配模块可迁移至 **Transformer** 结构，进一步提升其时序适应性。  

### 4.3 基于 RNN 的内部模型控制  
- **Recurrent Neural Network‑based Internal Model Control design for stable nonlinear systems**  
  - **目标**：将 **GRU / LSTM** 用于 **非线性系统的内部模型控制（IMC）**。  
  - **流程**：① 用 **门控 RNN** 学习未知稳定被控对象的输入‑输出模型；② 再训练一个 **控制 RNN** 逼近模型逆。通过特定的训练策略确保 **闭环输入‑输出稳定性**。  
  - **实验**：在 **Quadruple Tank** 基准系统上对比多种传统控制器，展示 **更优的闭环性能** 与 **对控制饱和的鲁棒性**，且实现 **低功耗嵌入式** 部署（仅需有限在线计算）。  

---

## 5. 图神经网络与图算法创新  
### 5.1 融入标签信息的结构学习  
- **Label‑informed Graph Structure Learning for Node Classification**  
  - **突破**：在 **图结构学习** 时加入 **标签转移矩阵**（class transition matrix），显式利用已知标签信息来指导图的重构。  
  - **结果**：在七个节点分类基准数据集上，方法 **对标或超越** 现有最先进的结构学习基线，说明 **标签信息** 能显著提升 **图神经网络** 对噪声或缺失结构的鲁棒性。  

### 5.2 GNN 用于影响力最大化  
- **Maximizing Influence with Graph Neural Networks**  
  - **核心**：构建 **GLIE**（Graph Neural network for Influence Estimation），通过 **上界（theoretical upper bound）** 监督学习，实现对 **
