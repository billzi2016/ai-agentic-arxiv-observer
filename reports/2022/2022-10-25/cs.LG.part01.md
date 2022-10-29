# 2022-10-25 · cs.LG · Part 1/1

> 论文数：65 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑10‑25 cs.LG 每日研究动态报告  

**概览**  
本日共收录 65 篇论文，围绕 **联邦学习 / 图神经网络安全**、**模型压缩与稀疏化**、**生成式与扩散模型的表征学习**、**强化学习与离线‑在线迁移**、**可解释与可靠性**、**隐私‑差分隐私**、**贝叶斯优化与多保真**、**医学与环境科学的深度学习应用** 等若干热点方向展开。下面按主题梳理核心贡献、方法要点、实验设置以及值得关注的趋势，并在每个子主题中列出对应论文的具体亮点。

---

## 1️⃣ 热点方向一：联邦学习与图神经网络（GNN）安全/防御  
### 1.1 代表性工作与共性  
- **核心问题**：在分布式/隐私敏感场景中，推荐系统、图节点分类等任务需要在 **不共享原始数据** 的前提下保持性能；与此同时，GNN 易受到 **后门、数据投毒** 等攻击。  
- **共性技术**：  
  1. **显式维护潜在嵌入（latent embeddings）** 以弥补本地缺失的交互图（FedGRec）。  
  2. **多模型协同训练**（Triple Cooperative Defense、Alignedahead++）利用模型之间的高置信预测互相增强鲁棒性。  
  3. **结构化触发子图（Motif‑Backdoor）** 与 **图净化器（FocusedCleaner）** 从图的子结构角度解释或修复攻击。  
  4. **个性化/异构网络联邦学习**（FedClassAvg）通过仅聚合分类层实现通信高效且支持不同模型结构。  

### 1.2 具体论文  

| 编号 | 题目 | 方法亮点 | 任务/实验 | 主要结论 |
|------|------|----------|-----------|----------|
| **[2] FedGRec** | **Federated Graph Recommender System with Lazy Update of Latent Embeddings** | 在服务器与本地用户显式保存**潜在嵌入**，嵌入捕获多阶间接交互；采用 lazy‑update 机制避免频繁同步。 | 推荐系统（用户‑物品交互图） | 与多种基线相比，显著提升推荐精度，验证了潜在嵌入可作为缺失交互图的有效代理。 |
| **[4] Motif‑Backdoor** | **Rethinking the Backdoor Attack on GNNs via Motifs** | 将触发子图选自 **低频出现的图 motif**，提供了触发结构的解释性；无需目标模型反馈，快速生成有效触发。 | GNN 对抗攻击（黑盒 & 防御场景） | 在3个模型、4个数据集上实现 SOTA 攻击效果；展示了 motif 与攻击成功率的紧密关联。 |
| **[7] Alignahead++** | **Online Cross‑Layer Knowledge Distillation on GNNs with Deep Supervision** | **在线交叉层蒸馏**：在两个同步训练的学生模型之间交替把上一层特征对齐；加入每层辅助分类器防止 over‑smoothing。 | 大规模图数据（PPI、Cora、PubMed、CiteSeer） | 学生模型在无预训练教师的情况下持续提升性能，且学生数量越多提升越明显。 |
| **[9] Triple Cooperative Defense (TCD)** | **Towards Robust Recommender Systems via Triple Cooperative Defense** | **三模型协同训练**：轮流使用两模型的高置信预测作为第三模型的伪标签，避免删除正常样本。 | 推荐系统（遭受5种注入攻击） | 在3个真实数据集上显著提升鲁棒性，同时保持或提升一般化能力。 |
| **[13] FocusedCleaner** | **Sanitizing Poisoned Graphs for Robust GNN‑based Node Classification** | 双模块：**双层结构学习**（逆向恢复干净图）+ **受害节点检测**（聚焦搜索区域）交替迭代。 | 节点分类任务（受数据投毒） | 在所有基线之上实现更高的净化效果和模型鲁棒性。 |
| **[45] FedClassAvg** | **Local Representation Learning for Personalized Federated Learning on Heterogeneous Neural Networks** | 仅聚合 **分类层权重**（“决策边界”），配合本地特征学习；支持 **异构模型结构** 与 **非 i.i.d. 数据**。 | 多客户端图像分类（异构网络） | 与现有个性化联邦方法相比，显著提升精度且通信开销极低。 |
| **[58] Federated Learning Using Variance Reduced Stochastic Gradient** | **SVRG‑based FL for Probabilistically Activated Agents** | 两层结构：服务器层传播参数，客户端层使用 **SVRG** 进行方差降低；理论上收敛速率提升至 $O(1/K)$。 | 合成数值实验 | 证明在随机激活的客户端环境下可实现更快收敛。 |

### 1.3 值得关注的趋势  
- **从“全局聚合”向“局部/局部结构化”迁移**：如 FedClassAvg 只聚合分类层、Motif‑Backdoor 直接利用图的统计子结构。  
- **协同学习的多模型框架**（TCD、Alignedahead++）正在成为提升鲁棒性、兼顾泛化的新范式。  
- **解释性与防御并行**：Motif‑Backdoor 为后门攻击提供结构解释，为后续防御提供了可利用的先验。  

---

## 2️⃣ 热点方向二：模型压缩、稀疏化与剪枝的泛化研究  
### 2.1 代表性工作与共性  
- **剪枝对泛化的双重作用**：不仅仅是“减小模型”导致偏差‑方差平衡，而是 **在特定稀疏度提升训练质量**（[6]）以及 **提供额外正则化**（[6]）。  
- **跨域/分布鲁棒剪枝**（[12]）关注 **out‑of‑distribution（OOD）** 场景，使用 **域风险方差** 重新评分过滤。  
- **稀疏训练的权重密度自适应**（[30]）通过全局梯度信息动态分配层密度，突破传统仅按层大小分配的限制。  

### 2.2 具体论文  

| 编号 | 题目 | 方法要点 | 实验/数据 | 关键发现 |
|------|------|----------|-----------|----------|
| **[6] Pruning's Effect on Generalization** | **通过训练与正则化视角审视剪枝的泛化提升** | 将剪枝视为 **“改进训练（降低训练误差）”** 与 **“额外正则化（降低噪声样本影响）”** 两个因素的组合；系统实验验证两者缺一不可。 | 多种网络、多个稀疏度 | 仅靠模型规模缩小无法解释泛化提升；在特定稀疏度下训练误差下降是主要驱动力。 |
| **[12] Toward Domain‑Generalized Pruning** | **基于 OOD 重要性评分的过滤剪枝** | 通过 **域风险方差** 估计滤波器在未见分布上的风险，优先保留跨域鲁棒的过滤器。 | 多数据集、跨域实验 | 同等剪枝比例下，该方法的跨域精度明显优于传统重要性评分。 |
| **[30] Gradient‑based Weight Density Balancing** | **全局梯度驱动的稀疏层密度分配** | 使用 **全局梯度大小** 动态决定每层保留多少参数，弥补高稀疏（≥90%）时的层间失衡。 | 多模型（ResNet、VGG 等）在 CIFAR‑10/100 | 在极高稀疏下仍能找到比固定密度更优的子网络，提升了极端稀疏训练的可行性。 |
| **[31] The Curious Case of Benign Memorization** | **数据增强下的“良性记忆”现象**（虽不直接涉及剪枝，但对过参数化模型的泛化机制提供新视角） | 发现 **数据增强** 将记忆分配到网络最末层，而前层仍学习有用特征；提出 **记忆‑特征权衡** 的概念。 | 多数据集、随机标签实验 | 解释了为何大模型在随机标签下仍能保持一定的下游性能，为剪枝后仍保留有用特征提供理论依据。 |

### 2.3 值得关注的趋势  
- **剪枝与训练过程的耦合**：未来剪枝策略可能更多考虑 **训练动态（梯度、损失降低）** 而非单纯的权重大小。  
- **面向 OOD 的剪枝**：随着模型部署在多样化环境，**跨域鲁棒性** 将成为剪枝评估的新指标。  

---

## 3️⃣ 热点方向三：生成模型、扩散模型与表示学习的无限维/物理约束探索  
### 3.1 代表性工作与共性  
- **从点到函数的无限维表征**（[10]）提出 **多时步信息混合**，通过注意力/递归模块在 diffusion 轨迹的不同时间点提取更丰富特征。  
- **物理信息驱动的 AGB 估计**（[8]）使用 **UNet‑变体 + SIF‑based GPP** 融合雷达、光谱与物理气候变量，显著降低预测误差。  
- **FO‑PINNs**（[53]）将 PDE 的 **一阶形式** 直接嵌入损失，实现更快收敛与更准确的边界条件强制。  

### 3.2 具体论文  

| 编号 | 题目 | 创新点 | 实验/数据 | 结果要点 |
|------|------|--------|-----------|----------|
| **[10] From Points to Functions** | **Diffusion 模型的多时步信息混合** | 引入 **attention + recurrence** 模块学习不同 diffusion 步的特征加权组合；实现下游任务（如分类）上的更佳表示。 | 标准图像、文本数据集 | 在多任务评估中超越 SOTA 表征学习方法，证明信息融合的有效性。 |
| **[8] Aboveground Carbon Biomass Estimate** | **Physics‑informed Deep Network for AGB** | **Masked UNet** 融合雷达、光谱与 **SIF‑based GPP**（光合有效辐射指数）作为物理约束；对比 Random Forest。 | CONUS 2021 年 30 m 分辨率遥感数据 | UNet RMSE 37.93 Mg C/ha，优于 RF（52.30 Mg C/ha）且加入 SIF‑GPP 再降 ~10%。 |
| **[53] FO‑PINNs** | **First‑Order Physics‑Informed Neural Networks** | 将 PDE 损失改写为 **一阶形式**，去掉二阶反向传播，兼容 **精确边界条件**（via distance functions）。 | 三个参数化 PDE 示例 | 相比原始 PINNs 提升精度并 **加速 30%+** 训练；边界条件实现无误差。 |
| **[41] MOFormer** | **Self‑Supervised Transformer for MOF Property Prediction** | 使用 **MOFid 文本串** 替代 3D 结构；自监督预训练最大化 **结构无关表示** 与 **CGCNN 结构基表示** 的交叉相关。 | >400k 公共 MOF 数据 + 多下游属性任务 | 预训练后在少量标签情形下优于结构基模型，展示了 **结构无关大模型** 的潜力。 |
| **[33] Whitening Convergence Rate of Coupling‑based Normalizing Flows** | **理论收敛速率** | 首次给出 **耦合流对数据 whitening 的线性收敛率** 证明；实验验证理论趋势。 | 合成与真实数据 | 表明深层 RealNVP 等流模型在最大似然训练下会快速实现协方差对角化。 |

### 3.3 值得关注的趋势  
- **多尺度信息融合**（Diffusion 时步、物理约束）正成为提升生成/预测模型 **可解释性与精度** 的关键。  
- **自监督跨模态预训练**（MOFormer）证明了仅凭文本描述即可捕获隐含的三维结构信息，为材料科学的高通量筛选提供了新思路。  

---

## 4️⃣ 热点方向四：强化学习（RL）离线‑在线迁移、算法蒸馏与元学习  
### 4.1 代表性工作与共性  
- **自适应行为克隆权重**（[14]）在 **offline‑to‑online** 微调阶段，根据 **性能稳定性** 动态加权 BC 损失，兼顾探索与安全。  
- **算法蒸馏（Algorithm Distillation, AD）**（[43]）将 RL 训练历史视作 **因果序列**，用 **Transformer** 直接在上下文中学习强化策略，无需参数更新。  
- **基于注意力的辅助任务发现**（[57]）通过 **generate‑and‑test** 循环自动产生并筛选有价值的辅助任务，提升数据效率。  

### 4.2 具体论文  

| 编号 | 题目 | 方法核心 | 任务/实验 | 关键优势 |
|------|------|----------|----------|----------|
| **[14] Adaptive Behavior Cloning Regularization** | **离线‑在线 RL 的自适应 BC 加权** | 根据 **当前表现 & 训练稳定性** 动态调节 BC 权重；引入 **随机 Q‑函数 ensemble** 加速在线学习。 | D4RL 基准 | 在多任务上实现 SOTA 离线‑在线性能，显著缓解 “性能崩塌”。 |
| **[43] In‑context Reinforcement Learning with Algorithm Distillation** | **AD：用因果序列模型蒸馏 RL 算法** | 收集 **源 RL 算法的学习轨迹**，训练 **causal transformer** 预测“下一步动作”。 | 稀疏奖励、组合任务、像素观测 | 通过 **in‑context 推理** 超越源算法的样本效率，展示出“学习如何学习”潜能。 |
| **[57] Auxiliary task discovery through generate‑and‑test** | **自动生成并筛选辅助任务** | 持续 **生成新任务 → 通过“有用性度量”筛选**；使用 **特征贡献** 评估任务价值。 | 多 RL 环境（Atari、MuJoCo 等） | 在不依赖人工设计的前提下，显著提升主任务学习效率。 |
| **[54] ANACONDA** | **自适应动态 regret 的非平稳二元对抗带** | **消元‑重排策略** 自动适应 **Condorcet winner 变化次数**，提供近似最优 $\tilde O(\sqrt{S^{\text{CW}}T})$ 动态 regret。 | 对抗式偏好学习（dueling bandits） | 首次实现 **未知非平稳复杂度** 的自适应 regret 保证。 |
| **[55] Multi‑Domain Long‑Tailed Learning by Augmenting Disentangled Representations** | **TALLY**：长尾 + 多域数据增强 | **选择性平衡抽样** + **语义–域噪声混合**；利用 **域不变类原型** 强化语义分离。 | 多域长尾数据集 | 在子群体与域迁移上均显著优于 SOTA。 |

### 4.3 值得关注的趋势  
- **“在上下文中学习”**（AD）突破了传统离线训练 → 在线微调的两阶段模式，预示 **模型即服务（Model‑as‑a‑Service）** 时代的 RL 可能转向 **一次
