# 2019-04-17 · cs.LG · Part 1/1

> 论文数：31 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2019‑04‑17 cs.LG 研究动态报告  
**数据来源**：arXiv cs.LG 分类当天全部 31 篇论文（标题 + 摘要）  

---  

## 一、热点方向概览  

| 方向 | 论文数量 | 主要技术关键词 | 代表性任务/数据集 |
|------|----------|----------------|-------------------|
| 图神经网络（GNN）与图表示学习 | 4 | RGNN、Self‑Attention Pooling、距离感知图注意力、组合式嵌入 | Pubmed / Reddit / PPI、蛋白质‑配体 DTI、链接预测 |
| 多标签/极端多标签分类 | 2 | Label Message Passing、Bonsai、标签交互图、浅层树结构 | 7 大公开 MLC 数据集、Amazon‑3M |
| 强化学习（RL）鲁棒性与泛化 | 4 | Rogue‑Gym、主动推断、Off‑Policy Policy Gradient、OFVF | Atari / PPO、MountainCar、离线/在线 MDP |
| 对抗样本防御与模型可解释性 | 3 | 有效路径剖析、Defensive Quantization、ZK‑GanDef | CIFAR‑10、SVHN、ImageNet 规模实验 |
| 稀疏性控制与正则化 | 1 | Sparseout、$L_q$ 正则 | 图像分类、语言建模 |
| 编译与硬件适配 | 1 | Relay 编译器、函数式 IR | CPU / GPU / 新兴加速器 |
| 语言模型与动态评估 | 1 | Transformer‑XL + 动态评估 | enwik8 / text8 / WikiText‑103 |
| 生成式视听建模 | 1 | Vid2Game（姿态‑到‑帧生成） | 视频‑到‑可控角色 |
| 医疗/生物信息学 | 4 | 在线学习 Dengue、ICU 报警特征学习、DeepNovoV2、DTI‑GNN | 病例数据、ECG、质谱、蛋白‑配体 |
| 迁移学习/元学习/在线学习 | 2 | 在线学习 Dengue、D2C 控制 | 疟疾诊断、非线性动态系统 |
| 解释性/可解释表征学习 | 1 | 对抗性 VAE | 医疗数据 |
| 开放式调查/综述 | 2 | 文本分类综述、交通信号控制综述 | NLP、交通强化学习 |
| 其它（贝叶斯优化、矩阵补全、销售预测、程序学习） | 5 | BSBO、选择性采样、随机森林集成、Procedure Learning | 蛋白质突变、矩阵结构、Kaggle 销售、视频步骤学习 |

从数量和深度来看，**图神经网络、强化学习的鲁棒/泛化、对抗防御**是当日最活跃的研究热点，且均呈现出**跨任务、跨领域的迁移趋势**（例如 GNN 同时用于药物‑靶标预测、图分类、链接预测；RL 方法从游戏扩展到控制与探索策略的理论分析）。

---

## 二、代表性工作细分  

### 1. 图神经网络与图表示学习  

| 编号 | 主要贡献 | 方法亮点 | 任务/数据集 | 结果概述 |
|------|----------|----------|------------|----------|
| **[2] Residual or Gate? Towards Deeper GNN for Inductive Graph Representation Learning** | 提出 **Recurrent Graph Neural Network (RGNN)**，使用循环单元（GRU/LSTM）在层间捕获长程依赖，缓解信息噪声积累，实现更深层 GNN。 | - 递归单元跨层共享<br>- 自动抑制噪声信息<br>- 可直接堆叠更多层 | Pubmed、Reddit、Protein‑Protein Interaction (PPI) 网络 | 在三大基准上取得 **SOTA**（指标未列明），并通过消噪实验验证深层结构的有效性。 |
| **[6] Self‑Attention Graph Pooling** | 将 **自注意力** 与图卷积结合，设计 **自注意力池化层**，在下采样阶段同时考虑节点特征与拓扑结构。 | - 同时处理特征与结构<br>- 参数量相对低<br>- 与已有池化方法统一实验设置 | 多个图分类基准（如 MUTAG、PROTEINS 等） | 在相同参数规模下显著提升分类准确率，证明注意力池化的有效性。 |
| **[12] Predicting drug‑target interaction using 3D structure‑embedded graph representations from GNNs** | 通过 **距离感知图注意力 (distance‑aware graph attention)** 与 **gate augmentation**，直接把蛋白‑配体复合物的 **3D 结构** 编码进图。 | - 将欧氏距离显式嵌入注意力权重<br>- 门控机制提升信息流动<br>- 同时完成 **虚拟筛选** 与 **姿态预测** 两项任务 | 公开 DTI 数据集（如 BindingDB） | 超越传统对接方法和现有深度学习基线，在筛选精度和姿态预测误差上均有显著提升。 |
| **[14] Compositional Network Embedding** | 引入 **可组合的网络嵌入** 框架，直接从 **节点属性** 通过 **组成函数** 生成嵌入，避免对节点 ID 的依赖，实现 **归纳（inductive）** 与 **冷启动** 能力。 | - 以属性为基本单元<br>- 学习属性嵌入与组合函数<br>- 基于图损失的端到端训练 | 链接预测任务，四种不同实验设置（包括未见节点） | 在所有设置下均优于传统基于 ID 的嵌入，尤其在 **未见节点** 场景表现突出。 |

**趋势解读**  
- **递归/注意力机制** 逐渐成为深化图网络层次的核心手段（RGNN、Self‑Attention Pooling）。  
- **结构信息的更细粒度编码**（3D 距离、属性组合）正在推动 GNN 从 **图分类** 向 **药物发现**、**冷启动推荐** 等高价值任务迁移。  
- **可解释/可归纳** 的嵌入方法（Compositional Embedding）对工业化部署更友好，呼应了对 **模型可解释性** 与 **冷启动** 的实际需求。

---

### 2. 多标签与极端多标签分类  

| 编号 | 主要贡献 | 方法亮点 | 数据集/任务 | 结果 |
|------|----------|----------|-------------|------|
| **[3] Neural Message Passing for Multi‑Label Classification** | 提出 **Label Message Passing (LaMP)**，把标签视为图中的节点，在 **注意力‑驱动的消息传递** 中学习标签间的交互。 | - 同时建模输入‑条件与标签‑标签依赖<br>- 高度并行、结构无关<br>- 可解释每个标签受哪些特征和其他标签影响 | 7 大真实世界 MLC 数据集（覆盖文本、图像、音频等） | 在所有基准上 **超越** 现有 SOTA，且提供直观的交互解释图。 |
| **[15] Bonsai – Diverse and Shallow Trees for Extreme Multi‑label Classification** | 设计 **Bonsai** 系列算法，利用 **多视角标签表示**（输入空间、输出空间、联合空间）进行 **多路划分**，构建 **浅层树**，兼顾 **训练速度** 与 **尾标签精度**。 | - 约束自由的多路划分<br>- 三种标签表示的统一框架<br>- 极浅树结构（层数大幅降低） | Amazon‑3M（300 万标签）等 XMC 基准 | 在 **预测准确率**（尤其 tail‑label）上优于最新的 **One‑vs‑Rest** 方法，且 **训练速度提升约 200 倍**。 |

**趋势解读**  
- **交互建模**（LaMP）正在从传统的二元相关或链式方法转向 **图神经网络式的标签图**，实现更细致的标签依赖捕获。  
- 在 **极端标签规模**（数百万）下，**浅层树结构** 与 **多视角标签表示** 的结合（Bonsai）显著提升 **尾标签** 的召回，是应对长尾分布的关键思路。

---

### 3. 强化学习的鲁棒性、泛化与探索  

| 编号 | 主要贡献 | 方法亮点 | 评估环境 | 关键发现 |
|------|----------|----------|----------|----------|
| **[11] Rogue‑Gym: A New Challenge for Generalization in RL** | 构建 **Rogue‑Gym**（基于 Roguelike 的程序生成地牢）作为 **RL 泛化基准**，检验策略在训练/测试环境的转移能力。 | - 程序化内容生成<br>- 多样化关卡结构<br>- 与标准 PPO 对比 | Rogue‑Gym（自定义） | 常规 PPO 以及若干已知“增强泛化”的技巧 **未能显著提升** 泛化，说明当前方法仍易过拟合。 |
| **[13] Bayesian policy selection using active inference** | 将 **主动推断（Active Inference）** 与 **自由能原理** 引入 RL，利用 **贝叶斯模型** 把动作选择视为 **推理问题**，在 **MountainCar** 上展示兼容 RL 与示教学习的统一框架。 | - 基于自由能的动作选择<br>- 融合 RL 与模仿学习 | MountainCar（经典控制） | 证明了主动推断能够产生与传统 RL 相当的策略，且自然包含示教信息。 |
| **[22] Off‑Policy Policy Gradient with State Distribution Correction** | 设计 **状态分布校正** 的 **Off‑Policy Policy Gradient**，显式估计行为策略与目标策略的状态分布比率，纠正分布不匹配导致的偏差。 | - 基于最近的状态分布比例估计<br>- 理论收敛保证<br>- 与无校正基线对比显著提升 | 合成 MDP 环境 | 在实验中显著提升学习到的策略质量，验证了 **分布校正** 的必要性。 |
| **[27] Robust Exploration with Tight Bayesian Plausibility Sets** | 提出 **OFVF**（Optimism in the Face of Sensible Value Functions），使用 **贝叶斯后验** 构造 **紧致的可信集合**（非传统置信区间），以更细粒度的乐观估计进行探索。 | - 直接利用值函数结构优化可信集合形状与位置<br>- 支持先验信息<br>- 理论上提供 **最坏情况** 探索成本上界 | 离散 MDP 实验 | 实证表明 OFVF 在探索效率上优于传统基于置信区间的算法，兼具鲁棒性。 |

**趋势解读**  
- **泛化基准**（Rogue‑Gym）暴露了大多数深度 RL 方法在 **环境转移** 上的脆弱性，推动社区关注 **程序化内容生成** 与 **跨域评估**。  
- **贝叶斯视角** 正在渗透到 RL 的核心算法（主动推断、状态分布校正、可信集合），提供 **样本效率** 与 **稳健探索** 的双重提升。  

---

### 4. 对抗样本防御与模型可解释性  

| 编号 | 主要贡献 | 方法亮点 | 防御对象 | 实验结果 |
|------|----------|----------|----------|----------|
| **[7] Adversarial Defense Through Network Profiling Based Path Extraction** | 通过 **每张图像的 Effective Path**（关键神经元通路）进行 **类级聚合**，发现对抗样本的路径分布与正常样本显著不同，提出 **路径相似度** 检测器。 | - 基于模型内部路径的解释性特征<br>- 可解释的检测模型 | 图像分类 DNN（未知网络） | 检测准确率 **优于** 最新的对抗检测方法，且适用范围更广。 |
| **[21] Defensive Quantization: When Efficiency Meets Robustness** | 研究 **量化** 对抗攻击的脆弱性，提出 **Defensive Quantization (DQ)**：在量化过程中 **约束网络 Lipschitz 常数**，防止噪声放大。 | - 通过 Lipschitz 控制抑制误差放大<br>- 同时保持硬件效率 | CIFAR‑10、SVHN | DQ 在对抗攻击下的鲁棒性 **超过** 全精度模型，且对普通精度无显著下降；量化精度保持不变。 |
| **[26] ZK‑GanDef: A GAN based Zero Knowledge Adversarial Training Defense** | 使用 **GAN** 生成 **零知识（不依赖对抗样本）** 的对抗训练数据，实现 **高效防御**；训练时间显著缩短，且在未知攻击上保持竞争性。 | - 零知识生成器无需真实对抗样本<br>- 训练效率提升 5‑10 倍<br>- 仅在测试精度上略有下降 | 多种图像分类基准 | 对抗样本准确率提升 **最高 49.17%**，且与最强的“全知识”防御相差不到 **8.46%**。 |

**趋势解读**  
- **可解释路径 / Lipschitz 控制** 成为 **防御机制的可解释化切入点**。  
- **零知识防御**（ZK‑GanDef）显示了 **不依赖对抗样本** 也能取得可观鲁棒性的可能，为 **防御成本** 与 **实用部署** 提供新思路。  

---

### 5. 稀疏性控制与正则化  

| 编号 | 主要贡献 | 方法亮点 | 关键实验 | 结论 |
|------|----------|----------|----------|------|
| **[4] Sparseout: Controlling Sparsity in Deep Networks** | 提出 **Sparseout**，一种 **Dropout** 的推广，可通过 **$L_q$ 正则** 直接调节激活稀疏度。 | - 理论上等价于对特征的 $L_q$ 惩罚<br>- Dropout 是 $q=2$ 的特例 | 图像分类（CIFAR） & 语言建模（Penn Treebank） | 激活稀疏对 **语言模型** 有显著提升（更好泛化），而 **图像分类** 更倾向于 **密集** 激活。 |

**趋势解读**  
- 稀疏性不再是单纯的正则手段，而是 **可调的模型属性**，在不同任务上表现差异显著
