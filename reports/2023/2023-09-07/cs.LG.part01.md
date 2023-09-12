# 2023-09-07 · cs.LG · Part 1/1

> 论文数：39 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023 年 9 月 7 日 cs.LG 领域研究动态报告  

**信息来源**：当日 arXiv cs.LG 类别（共 39 篇论文）完整标题与摘要。  

**报告原则**  
- **仅依据摘要**，不进行任何推断或补写。  
- **专有名词、模型/数据集/方法名称** 保留原英文。  
- **覆盖每篇论文**：核心贡献、方法亮点、实验任务与数据集、应用场景。  
- **同一方向的工作先归纳共性，再逐篇对比差异**。  
- **结构化呈现**：热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势。  
- **加入科普式解释**，帮助非专业读者把握技术要点。  

---  

## Ⅰ 热点方向概览  

| 序号 | 方向 | 代表性关键词 | 涉及篇数 |
|------|------|----------------|----------|
| 1 | 大语言模型（LLM）在非传统任务中的“外部智能” | **Optimization by Prompting (OPRO)**、Prompt 优化 | 1 |
| 2 | 公平性与鲁棒性（长远公平、图模型公平、对抗攻击） | **ELBERT**、**Lipschitz bound**、**DiffDefense**、**Adversarial robustness** | 4 |
| 3 | 联邦学习 + 隐私 / 鲁棒性 | **Byzantine‑Robust FL**, **Privacy‑preserving Continual FL**, **Sparse Federated Object Detection**, **FedWeg** | 4 |
| 4 | 半监督学习（SSL）训练效率提升 | **Curriculum Batch Size (CBS)**、Fast FixMatch、Fast MixMatch | 1 |
| 5 | 时序数据相似度与生成 | **DTW+S**, **TSGBench**, **Optimal Transport regularized divergences** | 3 |
| 6 | 超参数优化与交互式偏好学习 | **Interactive HPO via Preference Learning** | 1 |
| 7 | 动态/时变图学习 | **Filtration Surfaces** | 1 |
| 8 | 可解释 AI 在生物/医学中的应用 | **Integrated Gradients for Protein Transformers**, **Alzheimer detection via Topological ML** | 2 |
| 9 | 对抗防御新范式 | **DiffDefense**, **ARMOR_D**, **REALM** | 3 |
|10| 强化学习状态表示与价值函数 | **λ‑representation**, **Successor Representation** | 1 |
|11| 持续学习 / 数据流预测 | **Natural Gas Forecasting with Hoeffding Trees**, **Continual Federated Clustering**, **HOEFFding‑Tree + PELT** | 3 |
|12| 因果推断与个性化定价 | **Loan Pricing under Selection Bias**, **CADR estimation with representation balancing** | 2 |
|13| 聚类算法创新与评估 | **Medoid Silhouette**, **Personalized Tucker Decomposition**, **DBsurf for discrete gradient**, **CenTime (survival)** | 4 |
|14| 分布式优化理论 | **Decentralized ASGD (DASGD) Convergence** | 1 |
|15| 其他新技术（低秩加速、概念嵌入、宽度‑样本‑计算权衡） | **Low‑Rank Decomposition training acceleration**, **ACEM**, **Pareto Frontiers in Neural Feature Learning** | 3 |

下面将按上述方向逐一展开，**每篇论文均有对应小节**，并在每个方向的结尾给出**趋势与潜在研究机会**。

---  

## Ⅱ 方向 1：大语言模型（LLM）作为“外部优化器”

### 1.1 代表性工作  
**Paper [1] – “Large Language Models as Optimizers”**  

- **核心思想**：将优化问题描述为自然语言提示（prompt），让 LLM 本身在每一步生成新的候选解。  
- **方法流程**：  
  1. **Prompt** 包含已评估的解与对应目标值。  
  2. LLM **生成**若干新解（文本形式），随后外部评估函数计算真实目标。  
  3. 将新解及其评价 **追加**到提示中，进入下一轮迭代。  
- **实验**：在 **线性回归**、**旅行商问题（TSP）** 以及 **Prompt 优化**（寻找能最大化任务准确率的指令）上进行。  
- **结果**：在 **GSM8K** 上最优提示比人工设计提升 **8 %**，在 **Big‑Bench Hard** 上提升 **50 %**。  
- **意义**：首次把 LLM 当作**黑箱优化器**使用，展示了 LLM 在无需梯度信息的情形下的搜索能力。  

### 1.2 趋势与展望  

- **提示工程向自动化**：OPRO 给出一种通用框架，未来可结合 **强化学习** 或 **进化算法** 进一步提升搜索效率。  
- **跨任务迁移**：LLM 在不同任务间的通用搜索能力值得探索，如 **组合优化**、**超参数调优**。  
- **可解释性**：因为 LLM 生成的解是自然语言，研究如何把“搜索轨迹”解释给人类成为新兴需求。  

---  

## Ⅲ 方向 2：公平性与鲁棒性（长远公平、图模型公平、对抗稳健）

### 2.1 长期公平在序列决策中的新概念  

**Paper [2] – “Adapting Static Fairness to Sequential Decision‑Making: Bias Mitigation Strategies towards Equal Long‑term Benefit Rate”**  

- **问题**：传统公平指标（如 demographic parity）只考虑一次决策；在连续决策（MDP）中可能导致**时间累积的偏差**。  
- **提出**：**Equal Long‑term Benefit Rate (ELBERT)**，衡量在整个 Markov 决策过程里，各群体累计获得的收益是否相等。  
- **技术**：将 ELBERT 嵌入 MDP，推导 **Long‑term Benefit Rate** 的政策梯度可化简为标准的 **policy gradient**，从而可以使用现有的 **policy‑gradient** 训练算法。  
- **实验**：在多种序列决策环境（如资源分配、招聘）中，**ELBERT‑PO** 能显著降低偏差且保持高效用。  

### 2.2 图神经网络（GNN）在公平性中的 Lipschitz 约束  

**Paper [12] – “Promoting Fairness in GNNs: A Characterization of Stability”**  

- **核心**：利用 **Lipschitz bound**（输入‑输出最大变化率）来约束 GNN 对 **偏置特征** 的敏感度，进而提升公平性。  
- **贡献**：  
  - 首次在 **非欧几里得**（图）数据上形式化 **Lipschitz 常数**。  
  - 证明在训练阶段加入 Lipschitz 正则化可以 **同时兼顾准确率与公平性**。  
- **实验**：在常见图数据集（如 **Cora**, **Citeseer**）上对比基线，显示 **偏差指标** 明显下降。  

### 2.3 对抗攻击的根本原因与防御  

| 论文 | 关键贡献 | 实验/评估 |
|------|----------|----------|
| **[14] “How adversarial attacks can disrupt seemingly stable accurate classifiers”** | 通过理论框架解释 **高维数据导致的*易受小扰动攻击*但对随机噪声鲁棒** 的现象；指出 **小 margin** 隐蔽对抗脆弱性。 | 实验验证在 CIFAR‑10/Imagenet 上的对抗样本与随机噪声的差异。 |
| **[16] “DiffDefense: Defending against Adversarial Attacks via Diffusion Models”** | 提出 **Diffusion Model 重建** 作为 **plug‑and‑play 防御**，不改动分类器；兼顾 **速度、干净数据精度**。 | 在 **CIFAR‑10/100** 上对比 AutoAttack，保持干净精度并显著提升鲁棒性。 |
| **[26] “Optimal Transport Regularized Divergences: Application to Adversarial Robustness”** | 引入 **OT‑regular化信息散度 $D^c$**，形成 **ARMOR\_D** 框架，统一 **样本搬运** 与 **权重重加** 两种对抗手段。 | 在 **CIFAR‑10/100** 上加入 ARMOR\_D 至 **UDR / TRADES / MART**，对 AutoAttack 提升 1.9%–2.1% 的鲁棒率。 |

### 2.4 趋势与研究机会  

- **长远公平的政策约束**：ELBERT 为 **马尔可夫决策** 中的公平提供可优化目标，未来可以与 **因果推断** 结合，辨别偏见的根本因子。  
- **Lipschitz‑基准的可推广性**：GNN 上的 Lipschitz 估计仍是上限，需开发 **高效数值计算** 与 **自适应正则化** 方法。  
- **对抗防御的组合策略**：DiffDefense、ARMOR\_D 及理论解释均指向 **多模态防御**（重建+正则化）的方向，可能成为标准防线。  

---  

## Ⅳ 方向 3：联邦学习——隐私、鲁棒性与资源受限

### 3.1 鲁棒隐私的统一框架  

**Paper [3] – “Byzantine‑Robust Federated Learning with Variance Reduction and Differential Privacy”**  

- **难点**：FL 必须同时防御 **隐私泄露**（DP）和 **拜占庭攻击**（恶意模型更新）。  
- **方案**：在 **客户端‑DP** 中加入 **稀疏化 + 动量驱动的方差缩减**，既不破坏 DP 的 **ε‑隐私**，又降低拜占庭噪声的影响。  
- **实验**：在 **IID / non‑IID** 数据、多个任务（图像分类、语言模型）上，针对 **Gaussian/ sign-flipping** 等拜占庭攻击，显著提升收敛精度且保持相同的 DP 保护。  

### 3.2 持续学习的联邦聚类  

**Paper [6] – “Privacy‑preserving Continual Federated Clustering via Adaptive Resonance Theory”**  

- **问题**：传统联邦聚类需要预先设定 **簇数**，无法适应 **分布漂移**。  
- **方法**：采用 **Adaptive Resonance Theory (ART)** 作为本地聚类器，具备 **持续学习** 能力；在联邦层面聚合聚类参数，实现 **隐私保护** 与 **增量簇发现**。  
- **结果**：在合成与真实数据（如 **IoT 传感器**）上，比最先进的联邦聚类取得更高聚类质量，同时保持数据隐私。  

### 3.3 资源受限的 IoV 对象检测  

**Paper [7] – “Sparse Federated Training of Object Detection in the Internet of Vehicles”**  

- **背景**：IoV 需要 **低延迟、隐私保护** 的对象检测，但边缘设备算力有限。  
- **技术**：  
  - **稀疏训练**：边缘设备使用不同稀疏率（剪枝）来减轻计算量。  
  - **FedWeg**：基于 **FedAvg** 的改进聚合策略，权重为 **稀疏率倒数**，保证不同设备的模型贡献平衡。  
- **实验**：在真实 **YOLO** 数据集上，保持检测精度的同时显著降低通信开销。  

### 3.4 趋势与机会  

- **“隐私 + 鲁棒性” 重叠层**：方差缩减、稀疏化等技术可在 **DP** 与 **拜占庭防御** 中双向利用，未来可能出现 **统一的联邦安全协议**。  
- **持续学习与自适应簇数**：ART 或 **自组织映射 (SOM)** 类型的模型在 **概念漂移** 环境下显示优势，值得在 **跨域联邦** 场景进一步验证。  
- **异构设备的聚合**：FedWeg 展示了 **稀疏率逆比例** 的聚合思路，可拓展到 **模型结构异构**（如不同网络深度）场景。  

---  

## Ⅴ 方向 4：半监督学习（SSL）训练效率提升

### 4.1 Curriculum Batch Size（CBS）加速 FixMatch  

**Paper [5] – “Fast FixMatch: Faster Semi‑Supervised Learning with Curriculum Batch Size”**  

- **问题**：最新 SSL（如 FixMatch）在 **标签极少** 时取得极高精度，但训练计算量大幅增加。  
- **创新**：**Curriculum Batch Size (CBS)**：在训练初期使用 **小的无标签 batch**，随训练进展逐步增大。  
- **组合**：与 **强标签增强**、**Curriculum Pseudo‑Labeling (CPL)**（FlexMatch 中的技术）一起，构成 **Fast FixMatch**。  
- **效果**：在 **CIFAR‑10/100、SVHN、STL‑10** 上实现 **2.1×‑3.4×** 计算量下降，同时保持或超过原 FixMatch 的错误率。  
- **更广泛**：同样的 CBS 思想用于 **Fast MixMatch** 在 **联邦 SSL**、**在线/流式学习** 中也取得 **2.6×‑3.3×** 计算节省，证明了 **可迁移性**。  

### 4.2 趋势  

- **动态批量大小** 已成为降低 SSL 计算成本的有效“训练课程”。  
- 未来可能将 **CBS** 与 **自适应学习率**、**自适应伪标签阈值** 进一步耦合，实现 **全自动训练调度**。  

---  

## Ⅵ 方向 5：时序数据的相似度度量、生成与评估基准

### 5.1 形状感知的 DTW+S  

**Paper [8] – “DTW+S: Shape‑based Comparison of Time‑series with Ordered Local Trend”**  

- **动机**：传统 **DTW** 只对齐时间轴，忽略 **局部形状趋势**（如上升‑峰值‑下降的顺序）。  
- **方法**：  
  1. 将每段**局部趋势**映射为矩阵列（形状维度）。  
  2. 对这些矩阵使用 **Dynamic Time Warping** 计算距离。  
  3. 产生 **“closeness‑preserving”** 矩阵，使得局部趋势的相似性直接体现在距离上。  
- **实验**：在 **疫情曲线聚类**、**ensemble 生成 + barycenter**、以及 **形状导向的分类任务** 中，DTW+S 均显著优于传统 DTW、欧式等基准。  

### 5.2 时
