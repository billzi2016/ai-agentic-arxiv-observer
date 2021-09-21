# 2021-09-17 · cs.LG · Part 1/1

> 论文数：31 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑09‑17 cs.LG 研究动态报告  

> 本报告基于当天 arXiv ⟨cs.LG⟩ 类别全部 31 篇论文的标题与摘要，严格遵循原文信息撰写，避免任何自行推断。所有专有名词、模型、数据集、方法均保留英文原文不翻译，力求让非专业读者亦能快速把握每篇工作的核心贡献与技术要点。  

---

## 1. 热点方向概览  

| 方向 | 涉及篇数 | 主要技术/问题 | 代表性论文 |
|------|----------|---------------|------------|
| **隐私保护与联邦学习** | 5（[1],[5],[6],[18],[20]） | 机器“unlearning”、垂直联邦学习公平性、压缩通信、差分隐私下的公平约束、PATE 的偏差分析 | **Hard to Forget**、**Achieving Model Fairness in VFL**、**Comfetch**、**Enforcing fairness in private federated learning**、**A Fairness Analysis on PATE** |
| **可解释性 & 公平性** | 4（[2],[7],[9],[23]） | 空间模态逻辑决策树、稀疏非凸面部动画、跨模态注意力可解释 DTI、判别式相似度聚类 | **Decision Tree Learning with Spatial Modal Logics**、**Accurate, Interpretable, and Fast Animation**、**An Interpretable Framework for DTI**、**Discriminative Similarity for Data Clustering** |
| **强化学习、离线 RL 与仿真** | 4（[3],[4],[13],[14]） | 离线 RL / OPE 在广告/推荐的仿真平台、Dream‑2‑Real、整数动作的 SAC、深度 RL+生成式地图预测 | **Accelerating Offline RL…**、**Dropout's Dream Land**、**Integrating Deep Reinforcement and Supervised Learning…**、**Soft Actor‑Critic With Integer Actions** |
| **图神经网络与时空建模** | 3（[8],[25],[21]） | 动态时空图卷积、跨域先修链学习、制造业认知数字孪生的图学习 | **Dynamic Spatiotemporal GCN**、**Efficient Variational Graph Autoencoders**、**Graph Learning for Cognitive Digital Twins** |
| **大模型效率 / Transformer 轻量化** | 2（[22],[28]） | 低层原语搜索的 Primer、基于语法层次的长文件建模 eWASH | **Primer**、**Long‑Range Modeling of Source Code Files with eWASH** |
| **时间序列预测 & 解释** | 3（[10],[11],[26]） | 引入未来知识的 Transformer、时序 LIME（TS‑MULE）、分布式 RL 对噪声鲁棒性 | **From Known to Unknown…**、**TS‑MULE**、**Exploring the Training Robustness of Distributional RL** |
| **其他新颖方法** | 10（其余论文） | 决策树空间逻辑、交通缺失数据插补、GPS 轨迹公开数据、推荐系统排序、好奇心行为保留、UAV 自动降落、微泵 RBF 控制、Tsetlin 机收敛性、物理感知模拟、整数动作 SAC） | 各自对应的论文（[2],[8],[15],[16],[17],[19],[24],[30],[31]） |

> **总体趋势**：隐私、公平与可解释性持续交叉渗透；离线 RL 与仿真平台被提出以降低真实系统实验成本；图神经网络在动态时空、跨域知识迁移等实际场景中取得突破；大模型效率成为工业落地的迫切需求；对“可解释+高效”的追求在动画、决策树、药物相互作用等任务中显现。

---

## 2. 代表性工作详述（按主题分组）

### 2.1 隐私保护与联邦学习  

#### 2.1.1 共同挑战  
- **机器“unlearning”**（[1]）与 **差分隐私**（[18],[20]）都关注在 **删除或隐藏用户数据** 后仍能保证模型功能与隐私。  
- 在 **联邦学习** 场景，通信成本、模型规模、以及 **公平性**（对弱势群体的误差放大）是核心难点。  

#### 2.1.2 论文概览  

| 编号 | 核心贡献 | 方法要点 | 实验/评估 |
|------|----------|----------|-----------|
| **[1] Hard to Forget** | 揭示 **机器 unlearning** 的新攻击面：**投毒攻击** 通过在训练阶段植入特制样本，使得一旦需要删除这些样本，模型必须**完全重新训练**，从而大幅提高删除成本。 | 1）形式化 **certified machine unlearning** 的安全假设；2）构造 **poisoning data** 使其在未删除时不影响模型性能，但在删除后触发 **误差累积** 需要全量再训练。 | 通过理论推导证明攻击可触发 **完整重训**；实验在公开数据集上展示攻击成功率与计算开销对比。 |
| **[5] Achieving Model Fairness in VFL** | 首次在 **垂直联邦学习 (VFL)** 中系统化 **公平约束**，将公平学习建模为 **约束最小化**（dual form），并提出 **异步梯度坐标下降上升** (**asynchronous gradient coordinate‑descent ascent**) 方案。 | - 将原始 min‑max 约束转化为对偶形式；- 设计 **信息安全的服务器‑到‑被动方消息**，在不泄露特征或敏感属性的前提下完成局部更新；- 证明在 **非凸‑凸** 设置下的 **δ‑stationary** 收敛率为 **O(δ⁻⁴)** 通信轮次。 | 在 **三大基准数据集**（包括金融、医疗等）上对比基线方法，显示在 **公平指标（如均衡误差率）** 与 **整体精度** 上的明显提升。 |
| **[6] Comfetch** | 解决 **资源受限客户端** 无法下载完整模型的问题——通过 **Count Sketch** 对全局网络参数进行 **压缩/解压**，显著降低本地 **计算与内存** 需求以及 **双向通信** 开销。 | - 将全局网络的权重用 **Count Sketch** 表示（线性映射+哈希）；- 客户端仅在 **sketched 结构** 上进行本地梯度更新；- 提供 **非凸收敛保证**。 | 在 **CIFAR‑10/100** 分类任务中，使用 **深度卷积网络** 的 sketched 版仍能达到与完整模型相近的测试准确率，且通信量下降 60%+。 |
| **[18] Enforcing fairness in private federated learning** | 将 **差分隐私** 与 **公平约束** 结合，首次在 **私有联邦学习** 场景下给出 **modified method of differential multipliers** 的全局优化框架 (**FPFL**)。 | - 将 **公平约束**（如 demographic parity）加入经验风险最小化的 **拉格朗日乘子**；- 采用 **差分乘子** 方法在本地噪声注入的同时保持约束的可追踪性；- 实现 **端到端** 的 **Federated Adult** 与 **FEMNIST** 实验。 | 实验显示在加入 **FPFL** 后，模型对少数族裔组的 **误差差距** 明显缩小，且整体精度损失控制在 1% 以内。 |
| **[20] A Fairness Analysis on Private Aggregation of Teacher Ensembles** | 对 **PATE** 框架进行 **公平性** 检测，发现 **噪声投票机制** 会导致 **不同群体间的精度差异**，并提供 **缓解指南**（如均衡教师样本、调节噪声幅度）。 | - 系统化分析 **算法属性**（教师数量、噪声规模）与 **数据属性**（类别不平衡）对**公平指标**的影响；- 给出 **“公平‑隐私折中”** 的经验建议。 | 在 **MNIST、CIFAR‑10** 等公开数据集上进行对比实验，展示 **调参** 后公平性提升可达 15%‑20% 绝对值。 |

#### 2.1.3 小结  
- **攻击视角**（[1]）提醒我们在设计 **unlearning** 机制时必须考虑 **数据投毒** 的潜在风险。  
- **算法层面**（[5],[6],[18])）提供了 **可扩展的通信/计算压缩** 与 **公平约束** 的新工具。  
- **系统层面**（[20])）警示在 **隐私保护框架** 中仍需**公平审计**，为后续标准制定提供基准。  

---

### 2.2 可解释性与公平性（非联邦场景）

#### 2.2.1 共同需求  
在 **模型可解释** 与 **结果可解释** 越来越受监管和行业关注的背景下，论文围绕 **规则型模型**（决策树、动画 rig）以及 **注意力机制可视化** 进行创新。

| 编号 | 任务/场景 | 关键技术 |
|------|-----------|----------|
| **[2] Decision Tree Learning with Spatial Modal Logics** | 多类 **图像分类**（空间数据） | 将 **空间模态逻辑** 引入决策树学习，扩展 C4.5 为 **Spatial Decision Tree**，并在公开图像数据集上对比传统命题决策树，展示 **准确率提升 + 解释力度增强**。 |
| **[7] Accurate, Interpretable, and Fast Animation** | 人脸 **Blendshape Rig** 的逆向求解 | 使用 **二阶（quadratic）模型** 替代传统线性近似；在 **Levenberg‑Marquardt** 框架下加入 **稀疏正则** 与 **Majorization‑Minimization**，实现 **8% 误差下降** 与 **更稀疏的参数向量**（便于艺术家解读）。 |
| **[9] An Interpretable Framework for Drug‑Target Interaction** | DTI 预测 | 设计 **Gated Cross‑Attention**：双向注意力在 **drug** 与 **protein** 序列特征上交叉；**gate** 过滤重要区域；输出的 **attention map** 直接解释 **交互位点**，并在两个 DTI 数据集上取得 **SOTA** 表现。 |
| **[23] Discriminative Similarity for Data Clustering** | 无监督聚类 | 提出 **CDS**：为每个 **数据划分** 训练一个 **无监督相似度分类器**；通过 **Rademacher 复杂度** 推导 **判别式相似度** 的误差上界；实现 **kernel‑based** 聚类（CDSK）在多数据集上优于传统相似度方法。 |

#### 2.2.2 小结  
- **逻辑层面的可解释**（[2]）通过 **空间模态逻辑** 直接将空间关系编码进树结构，兼具 **解释性** 与 **准确率**。  
- **稀疏非凸优化**（[7]）展示了在高维动画 rig 中 **模型解释性** 与 **实时性** 可以共存。  
- **跨模态注意力**（[9]）提供了 **药物‑蛋白相互作用** 的可视化证据，有助于 **药物设计** 的解释性决策。  
- **判别式相似度**（[23]）为 **聚类** 引入 **学习相似度** 的概念，提升聚类质量同时保留理论可解释性。  

---

### 2.3 强化学习、离线 RL 与仿真平台  

#### 2.3.1 共性问题  
- **离线 RL / OPE** 需要 **仅使用日志数据** 完成策略评估与优化，避免线上风险。  
- **仿真环境** 能提供 **安全、可重复** 的实验平台，却面临 **现实‑仿真差距**（reality gap）。  

| 编号 | 场景 | 创新点 |
|------|------|--------|
| **[3] Accelerating Offline RL…** | 推荐系统 & 实时竞价（RTB） | 提出 **Simulation‑first** 的离线 RL 研究路线；分析真实实验的 **可重复性风险** 与 **成本**；提供 **开源仿真平台**（正在进行中），并给出 **融合真实日志 + 仿真** 的混合实验框架。 |
| **[4] Dropout's Dream Land** | 从 **World Model** 生成的 **dream 环境** 迁移到真实环境 | 通过 **Dropout** 在 **World Model** 训练阶段生成 **无限多的梦环境**（每个 mask 对应一个环境），实现 **Domain Randomization** 的效果，且无需手工配置的仿真器。实验显示在 **Dream‑2‑Real** 任务上显著提升迁移成功率。 |
| **[13] Integrating Deep Reinforcement and Supervised Learning to Expedite Indoor Mapping** | 室内环境建图 | 将 **深度 RL** 用于 **运动规划**，并加入 **预训练生成式网络** 预测地图；两者均为 **神经网络**，实现 **常数时间** 决策，并在实际机器人实验中将建图时长 **缩短至 1/4**。 |
| **[14] Soft Actor‑Critic With Integer Actions** | 整数控制（机器人、配电系统） | 在 **SAC** 中加入 **整数重参数化**，利用整数的 **可比较性** 设计 **低维表示**（不需 one‑hot），在机器人控制任务上与 **连续 SAC** 持平，在配电系统上优于 **PPO**。 |

#### 2.3.2 小结  
- **仿真 + 离线 RL** 的结合被视为 **降低实验风险** 与 **提升 reproducibility** 的关键途径（[3]）。  
- **Dropout‑driven 多样化仿真**（[4]）提供了无需显式 simulator 参数的 **Domain Randomization**，为 **Dream‑2‑Real** 研究提供新思路。  
- **整数动作的软 actor‑critic**（[14]）直接针对 **工业级离散控制** 场景，突破了传统连续动作的限制。  

---

### 2.4 图神经网络与时空建模  

| 编号 | 任务 | 方法亮点 |
|------|------|----------|
| **[8] Dynamic Spatiotemporal GCN (DSTGCN)** | 交通速度数据缺失插补（四种缺失模式） | 结合 **时间递归** 与 **图卷积**；创新 **图结构估计** 动态捕获 **实时路网变化**；在两个公开交通数据集上对比 **SOTA** 深度模型，全部缺失类型均显著领先。 |
| **[25] Efficient Variational Graph Autoencoders (DAVGAE)** | 跨域 **先修链** 学习（概念先修关系） | 将 **VGAE** 与 **domain discriminator** 结合实现 **domain‑adversarial** 学习；只需 **同构图** 输入，使用 **1/10 图规模** 与 **1/3 计算时间** 即超过现有图基准。 |
| **[21] Graph Learning for Cognitive Digital Twins** | 制造业 **认知数字孪生** | 提出 **图学习** 作为实现 **认知功能**（
