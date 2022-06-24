# 2022-06-20 · cs.LG · Part 1/1

> 论文数：53 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑06‑20  cs.LG 研究动态报告  

报告正文全部采用中文撰写，所有专有名词、模型、数据集、算法名称均保留原英文形式。以下内容基于当天 53 篇论文的标题和摘要，**严格忠实原文**，不做任何捏造或推断。报告按研究热点划分章节，先给出每个热点的共性概览，再逐篇说明各篇论文的核心贡献、技术亮点、实验对象与应用场景，并在最后给出整体趋势与值得关注的方向。报告兼具学术深度，也尽量使用通俗语言，使非专业读者能够把握核心意义。

---

## Ⅰ. 热点方向概览  

| 序号 | 主题 | 代表性论文（编号） |
|------|------|-------------------|
| 1 | **AI 功能性与政策治理** | 1 |
| 2 | **联邦学习（Federated Learning）与隐私/通信压缩** | 2, 5, 24, 41, 45, 32 |
| 3 | **鲁棒性、对抗攻击与安全评估** | 8, 9, 21, 23, 36 |
| 4 | **图神经网络（GNN）及其解释性、可视化** | 4, 13, 14, 18 |
| 5 | **强化学习（RL）新算法、任务约束与多智能体** | 3, 8, 40, 46, 47, 53 |
| 6 | **数据不平衡、类偏差与相关损失函数** | 7, 16, 19, 33, 34, 35 |
| 7 | **公平性、垂直公平与信息瓶颈** | 22, 43 |
| 8 | **采样、低精度与概率模型** | 27, 28, 30 |
| 9 | **异构环境下的决策与学习** | 10, 31, 32 |
| 10| **其它应用与工具**（体育预测、自动布局、医学噪声、审计工具等）| 11, 48, 49, 50, 51, 52, 44, 25, 38, 39, 42 |

下面按照上述顺序对每个热点进行详细展开。

---

## Ⅱ. 详细章节

### 1️⃣ AI 功能性与政策治理  （论文 [1]）

**核心论点**  
- 现有的 AI 部署往往“功能不达标”：系统被随意构建、无差别上线、甚至被误导性宣传。  
- 学术界、媒体和政策制定者对“功能性”（即系统能否真正完成预期任务、带来收益）关注不足，导致大量技术与政策方案只围绕“伦理”或“价值对齐”，而忽视先决的功能验证。  

**贡献**  
1. **案例库与分类体系**：作者通过若干真实案例，梳理出一套“AI 功能性问题”的 taxonomy（功能缺失、性能失效、收益不足等）。  
2. **政策与组织建议**：指出在功能性被纳入评估后，哪些被忽视的组织或政策手段可以发挥作用（如功能基准测试、第三方审计、功能导向的监管框架）。  

**影响**  
- 为后续 AI 监管提供了“功能先行”的概念框架，提醒研发者在追求公平、解释性之前先确保系统可以正常工作。  

---

### 2️⃣ 联邦学习（Federated Learning）与隐私/通信压缩  

> **共同挑战**：在跨设备、跨组织的分布式学习中，**数据异构（non‑IID）** 与 **通信成本** 是制约实际部署的两大瓶颈；同时，**隐私保护**（如差分隐私）常导致额外开销。下面的六篇论文在不同层面提供了解决思路。

| 编号 | 论文标题 | 主要创新点 | 实验/评估 |
|------|----------|-----------|-----------|
| 2 | **Robust One Round Federated Learning with Predictive Space Bayesian Inference** | 将 **贝叶斯预测后验**（而非模型参数后验）在 **单轮** 进行聚合；每个客户端使用 MCMC 采样本地预测后验；预测空间维度低，近似误差小。 | 在若干分类与回归任务上，仅 1 轮通信即达到与传统多轮 FL 方法相当甚至更优的性能，尤其在数据异构情形下表现突出。 |
| 5 | **FedSSO: A Federated Server-Side Second-Order Optimization Algorithm** | 将 **Quasi‑Newton 二阶信息** 完全搬到服务器端；无需客户端上传任何数据，仅在服务器上近似 Hessian；消除二阶更新的额外通信。 | 在凸和非凸任务上理论收敛证明；实验显示收敛速度明显快于一阶 FedAvg，通信次数显著下降。 |
| 24 | **SoteriaFL: A Unified Framework for Private Federated Learning with Communication Compression** | **统一框架**：同时支持 **本地差分隐私** 与 **通用压缩算子**（包括最新的 shifted compression）；兼容多种本地梯度估计器（如 SVRG、Shifted‑Compression）。 | 给出隐私‑效用‑通信三者的完整权衡理论；实验证明在相同隐私预算下，SoteriaFL 的通信量比不压缩的私有 FL 更低，且精度保持。 |
| 41 | **Communication‑Efficient Federated Learning With Data and Client Heterogeneity** | 在经典 **FedAvg** 基础上加入 **数据异构容忍**、**部分客户端异步** 以及 **梯度压缩**；提供新的收敛分析。 | 在 LEAF 基准（300 节点）上实验，收敛速度和最终精度均超过已有的量化或异步方案。 |
| 45 | **FedER: Federated Learning through Experience Replay and Privacy‑Preserving Data Synthesis** | **去中心化** 联邦学习框架；使用 **Experience Replay**（本地经验缓冲）和 **GAN 产生的合成样本** 进行知识蒸馏；避免原始模型更新被逆向重构。 | 在结核病与黑色素瘤分类任务（多个医院数据，强非 IID）上，性能几乎等同于集中式训练，显著优于现有中心化 FL 方法。 |
| 32 | **Mitigating Data Heterogeneity in Federated Learning with Data Augmentation** | 把 **Domain Generalization（DG）** 思路引入 FL；在每个客户端使用 **数据增强**（如随机裁剪、颜色抖动）来“平滑”分布差异；配合最基础的 **FedAvg** 即可得到 SOTA。 | 实验显示在 10‑20% 通信轮次下即可超越多种专门为异构设计的算法。 |

**整体趋势**  
- **单轮/低轮次**聚合（论文 2）正在探索，以降低链路延迟。  
- **二阶信息与服务器端计算**（论文 5）正在把计算负担从边缘设备转移至算力更强的服务器。  
- **隐私‑通信统一理论**（论文 24）为未来的法规合规提供了数学依据。  
- **去中心化与经验回放**（论文 45）表明在医疗等高隐私领域，中心化的聚合不再是唯一路径。  
- **数据增强**（论文 32）被证实是一种“软硬件皆可实现”的异构缓解手段。

---

### 3️⃣ 鲁棒性、对抗攻击与安全评估  

| 编号 | 论文标题 | 关键技术 | 实验亮点 |
|------|----------|----------|----------|
| 8 | **Sampling Efficient Deep Reinforcement Learning through Preference‑Guided Stochastic Exploration** | 在 **DQN** 上加入 **preference 分支**，学习一个与 Q‑value 曲面匹配的动作偏好分布；实现 **偏好引导的 ε‑greedy**，既保留探索又避免偏差。 | 在 9 种环境、4 种 DQN 变体上均提升收敛速度与最终回报。 |
| 9 | **Diversified Adversarial Attacks based on Conjugate Gradient Method** | 采用 **共轭梯度（CG）** 代替传统的梯度上升，以更好处理 **病态（ill‑conditioned）** 优化问题；提出 **Auto Conjugate Gradient (ACG)** 攻击。 | 对最新的鲁棒模型，ACG 在迭代次数更少的情况下比 **Auto‑PGD (APGD)** 产生更多成功对抗样本；引入 **Diversity Index (DI)** 衡量搜索多样性。 |
| 21 | **Understanding Robust Learning through the Lens of Representation Similarities** | 通过 **表示相似度指标**（例如 CCA、SVCCA）在层级上对比 **鲁棒训练模型** 与 **标准模型**；重点分析 **块结构（block structure）** 与 **特征专一化**。 | 发现鲁棒网络的表示缺乏专一化，深层块结构消失，且过拟合主要发生在深层。 |
| 23 | **Breaking Down Out‑of‑Distribution Detection** | 系统性比较所有使用 **OOD 训练数据** 的检测方法，展示它们在本质上等价于 **binary discriminators**；指出 **Outlier Exposure**、**Energy‑Based**、**背景类**等方法在相同训练设置下表现几乎相同。 | 通过统一实验框架，对比 7 种方法，显示差异主要来自实现细节而非核心原理。 |
| 36 | **Limitations of the NTK for Understanding Generalization in Deep Learning** | 通过 **scaling law** 分析 **Neural Tangent Kernel (NTK)** 与实际网络的 **数据规模指数** 对比；展示 **有限宽度** 网络在真实数据上拥有更好指数，且 NTK 在训练后仍在演化。 | 在 CIFAR‑10、ImageNet 等数据集上实验，证明 NTK 在解释泛化方面的根本局限。 |

**共性与差异**  
- **攻击层面**（论文 9）侧重 **优化器**（共轭梯度），而 **防御层面**（论文 21）则用 **表示分析** 解释鲁棒训练的隐蔽代价。  
- **探索效率**（论文 8）与 **对抗多样性**（论文 9）都强调 **“多样化”**：前者在行为空间中更均衡地采样，后者在攻击空间中搜索更广。  
- **OOD 检测**（论文 23）提供了**方法等价性**的理论视角，提示研究者在选择方法时更关注实现细节与计算成本。  
- **NTK 的局限**（论文 36）提醒大家不能把核方法当作解释真实深度网络的唯一工具。

---

### 4️⃣ 图神经网络（GNN）及其解释性、可视化  

| 编号 | 论文标题 | 创新点 | 评估/实验 |
|------|----------|--------|----------|
| 4 | **Two‑Dimensional Weisfeiler‑Lehman Graph Neural Networks for Link Prediction** | 将 **2‑WL（二维 Weisfeiler‑Lehman）** 直接用于 **边（link）** 级别信息传递；理论证明 2‑WL 在判别非同构链接上优于传统 1‑WL。 | 在多个真实链接预测数据集上，2‑WL‑GNN 超越最先进的 1‑WL‑GNN 基线。 |
| 13 | **GraphFramEx: Towards Systematic Evaluation of Explainability Methods for Graph Neural Networks** | 首次构建 **系统化评估框架**，从 **充分性 vs. 必要性** 两维度打分；同时推出 **新度量** 融合 **fidelity**。 | 在合成数据和真实 eBay 交易图（欺诈解释）上，发现 **Personalized PageRank** 在轻量数据上最快，复杂结构下 **梯度方法** 更佳，且无单一方法能统治所有维度。 |
| 14 | **GiDR‑DUN; Gradient Dimensionality Reduction — Differences and Unification** | 通过 **归一化参数** 在 **TSNE** 与 **UMAP** 之间切换，实现 **一次实现** 兼容两者；提出新算法 **GDR**，在保持嵌入质量的同时速度提升一个数量级。 | 在多种高维数据集上对比运行时间与可视化质量，验证 GDR 既能复制 TSNE/UMAP 结果，又更快。 |
| 18 | **Shapley‑NAS:
