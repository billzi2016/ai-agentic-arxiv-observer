# 2023-06-30 · cs.LG · Part 1/1

> 论文数：39 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑06‑30 cs.LG 研究动态报告  
（共 39 篇论文，完整覆盖每篇工作）

---

## 1 热点方向概览  

| 方向 | 关注点 | 代表性论文（编号） |
|------|--------|-------------------|
| **因果推断与结构学习** | 非线性因果机制、局部结构变化检测、全局最优性证明 | ① iSCAN、④ Bivariate DAG Learning |
| **联邦学习 & 隐私保护** | 异构客户端、质量感知聚合、规模化多任务、差分隐私、跨机构目标检测 | ② Deep Unfolding FL、⑤ FedBone、⑮ FL‑YOLOv5、⑲ Differential‑Privacy FL |
| **模型‑决策感知（Decision‑aware）强化学习** | 决策感知模型学习、风险‑敏感策略、探索改进 | ③ λ‑models、⑦ Landmark‑guided Exploration、⑳ Risk‑sensitive Actor‑free、⑯ Thompson‑sampling GFlowNets |
| **图神经网络（GNN）理论与工具** | 表达能力上限、身份效应、通用性边界 | ⑥ Graphtester、⑻ Generalization Limits of GNNs |
| **深度学习+数值/科学计算** | 多尺度预条件、物理信息网络、PDE 参数逆问题、Helmholtz 求解 | ⑧ Multigrid‑augmented Preconditioner、⑩ TTSWING（数据集）、⑮‑⑦‑⑧‑⑮‑⑦‑⑧‑⑨‑⑩‑⑪‑⑫ 等 |
| **模型解释、公平性、数据平衡** | 训练样本对不公平性的影响、平衡对行为的副作用、可解释性度量 | ⑧ Unfairness‑Root‑Cause、③0 Dataset balancing, ③1 On the Cause of Unfairness |
| **生成模型、合成数据、蒸馏** | 稳定、快速、隐私/公平生成、扩散模型蒸馏、合成药/药剂 | ⑪ Diffusion‑based Replay、③7 FFPDG、⑨ Stable Shallow ReLU |
| **特定行业/任务数据集** | 表格网球、建筑能耗、医疗影像、药物预测、过程监控 | ⑩ TTSWING、③4 BuildingsBench、⑳ Vision‑Privacy‑FL、⑧ Precision Anti‑Cancer Drug Selection、⑨ Inter‑case PPM |
| **算法与优化新视角** | TD学习的优化解释、优化器复位、梯度流守恒律、隐式偏差分析 | ⑱ TD‑Convergence、⑳ Resetting Optimizer、③5 Conservation Laws、⑨ Implicit Bias of Minima Stability |
| **跨模态、跨任务组合** | 多模态欺骗检测、主动探索、时间序列迁移 | ③9 Voting‑based Deception、⑦ Landmark‑guided Exploration、⑭ Decomposition‑Adaptation (SeDAN) |

> **总体趋势**：  
> 1. **从完整因果结构学习转向局部机制变化检测**（iSCAN），配合 **非线性 ANM** 与 **Jacobian‑score** 理论，表明因果分析正向更细粒度与更宽模型类扩展。  
> 2. **联邦学习正从“单任务聚合”向 “大模型＋多任务 + 隐私/公平” 迁移**（FedBone、差分隐私 FL、FL‑YOLOv5），并结合 **深度展开网络** 与 **梯度投影** 以缓解异构性。  
> 3. **决策感知与风险感知正在成为强化学习的新标准**：λ‑models 对 MuZero‑style 结构的批判、风险‑敏感 Convex‑ICNN、以及对 **GFlowNet** 的 **Thompson 采样** 探索，都在提升 **样本效率** 与 **安全/风险约束**。  
> 4. **理论工具化** 越来越成熟：**Graphtester** 为 GNN 表达上限提供实验平台，**Conservation Laws** 与 **Implicit Bias** 分析帮助解释深模型的几何/优化行为。  
> 5. **大规模合成数据与生成模型**（Stable Diffusion Replay、FFPDG）正被用于 **增量学习、隐私保护** 与 **公平性** 场景，体现生成模型从“生成逼真”向 “满足约束/公平/隐私” 的多维目标演进。

---

## 2 代表性工作细分

### 2.1 因果机制移动检测（iSCAN）【1】

- **任务**：在多个相关数据集上定位 **因果机制的变化**，而不必完整重建每个数据集的 **DAG**。  
- **模型假设**：每个 **SCM** 属于 **非线性 Additive Noise Model (ANM)**，摆脱了已有工作只能处理 **线性 & 高斯噪声** 的限制。  
- **技术贡献**：利用 **混合分布的score函数的Jacobian** 证明在 **非参数** 环境下可以辨识 **shifted variables**；随后调用已有方法对已识别变量的 **结构差异** 进行估计。  
- **实验**：合成数据验证理论可区分 shift，真实基因调控网络实验展示对 **健康 ↔ 癌症** 之间机制变化的检测。  
- **代码**：已开源（GitHub）。

### 2.2 全局最优的双变量有向图学习【4】

- **任务**：在 **bivariate**（两变量）非凸 DAG 学习问题中，证明 **路径跟随 (path‑following)** 方案能全局收敛到 **population loss** 的全局最小值。  
- **意义**：为此前只能提供 **局部收敛** 的第一阶方法（如 NOTEARS）提供了理论保证，凸显 **非良性非凸** 问题仍可通过特定算法得到全局解。

### 2.3 深度展开网络提升联邦聚合【2】

- **核心**：将 **Deep Unfolding Network (DUN)** 结构嵌入 **FedAvg**，学习 **自适应权重**，消除 **客户端异构（系统/统计）** 对聚合的偏差。  
- **创新点**：提出 **best‑weighted normalization** 方案，降低聚合计算负担；通过可解释的 **unbiased weights** 进行 **quality‑aware aggregation**。  
- **实验**：在多种异构场景（不同模型规模、数据分布）展示 **显著的准确率提升** 与 **更平稳的收敛曲线**。

### 2.4 大规模联邦多任务学习（FedBone）【5】

- **问题**：在 **HFMTL** 场景下，传统方法无法直接使用 **大模型**（GPU/内存受限）且 **梯度冲突** 影响多任务优化。  
- **方案**：采用 **server‑client split learning**：  
  - **General model**（大规模）置于云服务器；  
  - **Task‑specific client models** 在边缘设备上轻量运行。  
- **冲突处理**：使用 **gradient projection** 将不同任务的梯度投影到共享子空间，以提升 **general model** 的 **跨任务泛化**。  
- **评测**：在两个公开基准与 **真实眼科（ophthalmic）数据** 上，FedBone 在 **密集预测** 与 **分类** 任务上均超越现有 FL 方法，且对客户端算力要求低。

### 2.5 联邦目标检测（YOLOv5 + FedAvg）【15】

- **场景**：制造业质量检验，多个工厂共享 **非IID** 数据。  
- **方法**：在 **YOLOv5** 基础上直接使用 **FedAvg** 聚合；  
- **结果**：全局模型在 **整体测试集** 上的 **mAP** 超过单客户端本地模型，且预测框更精确，证明 **联邦目标检测** 的可行性。

### 2.6 差分隐私在医学图像联邦学习中的应用【20】

- **核心**：在 FL 框架中加入 **Differential Privacy (DP)**，通过 **噪声注入** 控制 **隐私预算 (ε)**。  
- **发现**： **隐私预算** 与 **分类精度** 之间呈 **权衡曲线**；但在 **合理预算**（ε≈4‑6）下，模型仍保持 **可接受的医学图像分类性能**。  
- **意义**：为 **跨机构医学 AI** 提供了 **可量化的安全保障**，并发布了 **完整实现**。

### 2.7 决策感知强化学习（λ‑models）【3】

- **背景**：**Decision‑aware model learning** 要求模型在 **决策关键区域** 更准确。  
- **贡献**：  
  - 系统性分析 **MuZero** 系列的关键设计（**latent模型**、**价值‑策略‑动态模型** 等），指出 **MuZero loss** 在 **随机环境** 中存在 **偏差**。  
  - 通过实验对比 **λ‑models** 与 **MuZero**，展示在 **连续控制** 环境（MuJoCo）中 **显著提升**。  
  - 为 **何时使用何种 decision‑aware loss** 提供 **实用指南**。

### 2.8 主动探索与子目标平衡（Landmark‑guided Exploration）【7】

- **任务**：在 **Goal‑conditioned Hierarchical RL** 中提升 **高层策略** 的探索效率。  
- **方法**：  
  - 基于 **goal‑conditioned value function** 计算 **prospect**（子目标的潜在收益）。  
  - 将 **prospect** 与 **novelty** 融合，形成 **landmark‑guided** 探索奖励。  
  - 引入 **state‑specific balance coefficient** 动态调节两者权重。  
- **实验**：在多个 **长时程任务**（Maze、Fetch）上相较基线提升 **样本效率** 超过 **30%**。

### 2.9 风险敏感无演员策略（Risk‑sensitive Actor‑free）【33】

- **目标**：在 RL 中直接 **优化 CVaR（Conditional Value at Risk）**，避免传统 **actor‑critic** 结构。  
- **实现**：使用 **Input‑Convex Neural Network (ICNN)** 作为 **价值函数**，保证 **对动作的凸性**，从而通过 **梯度下降** 获得 **全局最优动作**。  
- **实验**：在 **安全关键的控制任务**（如倒立摆）上实现 **显著的风险降低**（CVaR 减少约 40%），同时保持 **平均回报**。

### 2.10 Thompson 采样驱动的 GFlowNet 探索【16】

- **背景**：**GFlowNets** 将 **组合对象采样** 看作 **序列决策**，但 **trajectory采样策略** 仍是开放问题。  
- **创新**：将 **贝叶斯后验** 估计用于 **策略分布**，通过 **Thompson Sampling** 从后验中抽样形成 **训练轨迹**。  
- **结果**：在 **分子生成** 与 **路径规划** 两个基准上，**TS‑GFlowNet** 的 **模式覆盖** 与 **收敛速度** 均优于此前的 **off‑policy** 或 **uniform** 采样。

### 2.11 图神经网络表达能力上界（Graphtester）【6】

- **工具**：提供 **层数‑上限**、**WL‑等价**、**Positional Encoding** 等多维度的 **理论/实验分析**。  
- **使用案例**：对 **40+ 图数据集**（化学分子、社交网络等）进行 **上限估计**，发现 **3‑层 GNN** 对多数数据集已接近 **理论极限**。  
- **拓展**：同一框架适用于 **Graph Transformers**（基于 **Positional Node Encodings**），并提供 **合成基准** 用于 **特征重要性** 评估。

### 2.12 GNN 在 Identity Effects 学习的极限【32】

- **任务**：判断 **对象是否由两个相同子部件组成**（“identity effect”），对应 **两字母单词** 与 **二环图**。  
- **发现**：  
  - 使用 **one‑hot** 编码的 GNN 在 **未见字母** 上 **无法泛化**（负例率高）。  
  - 对 **dicyclic graphs**，利用 **WL 测试** 的等价性可实现 **正向泛化**（存在学习策略）。  
- **意义**：揭示 **GNN** 对 **离散结构**（字母）和 **循环结构** 的不同学习能力，提供 **认知建模** 与 **化学属性预测** 的理论依据。

### 2.13 多尺度预条件求解 Helmholtz 方程（Multigrid‑augmented DL）【8】

- **问题**：高波数 **Helmholtz 方程** 在传统 **Multigrid** 中因 **视野限制** 难以高效收敛。  
- **方案**：  
  - 构建 **U‑Net‑like encoder‑solver CNN**，在 **最粗层** 引入 **隐式层**（卷积核矩阵可逆），克服视野局限。  
  - **多尺度训练** 使网络能 **推广到未见尺寸**。  
- **实验**：在 **二维异质介质** 的多种波数设置下，**收敛次数** 比纯 Multigrid 快 **≈2‑3 倍**，且参数量显著降低。

### 2.14 参数逆问题的 Physics‑Informed NN（PINN）框架【25】

- **任务**：从 **时空观测数据** 中恢复 **PDE** 参数（如 **Burgers** 的时间变系数、**2D 波** 的空间变系数）。  
- **框架**：  
  - **自适应约束的 PINN**：内部子网络学习 **物理残差**，外部 **有限混合模型** 捕获 **参数变化区域**。  
- **结果**：在两种数值实验中，能够 **精准定位** 参数的 **时空变化**，证明对 **多态系统** 的逆问题具备 **高鲁棒性**。

### 2.15 神经网络的 Implicit Bias（Minima Stability）【9】

- **研究**：分析 **SGD** 在 **多变量浅层 ReLU 网络** 中收敛到的 **稳定最小值** 的性质。  
- **理论**：证明 **Laplacian**（而非二阶导）受 **步长** 控制，步长越大解越 “平滑”。  
- **深度分离**：展示 **单层** 稳定网络 **不具备** 逼近某些函数的能力，而 **两层** 可实现。  
- **实验**：在 **MNIST** 上验证 **梯度步长** 与 **解的光滑度** 之间的对应关系。

### 2.16 TD 学习的优化视角【18】

- **视角**：把 **Temporal‑Difference (TD) 学习** 看作 **每轮目标函数变化** 的 **迭代优化**。  
- **核心发现**：存在两个相互作用的 **力**（梯度方向与噪声调节），决定 **收敛/发散**。  
- **理论**：在 **线性 TD + 二次损失** 环境下，给出 **收敛条件**，并扩展到 **更广的非线性、非二次情形**。  
- **价值**：为 **TD** 在深度 RL 中的成功提供 **数学解释**，指导算法改进（如 **学习率调度**）。

### 2.17 优化器复位在深度 RL 中的效用【23】

- **问题**：在
