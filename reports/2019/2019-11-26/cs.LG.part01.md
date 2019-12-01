# 2019-11-26 · cs.LG · Part 1/1

> 论文数：45 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2019‑11‑26 机器学习（cs.LG）日度研究动态报告**  
（共 45 篇论文，≈ 13 个主题方向）  

---

## 一、热点方向概览  

| 方向 | 代表性论文 (篇号) | 关键技术 / 任务 | 主要实验/数据集 |
|------|-------------------|----------------|----------------|
| **1. 图结构学习与匹配** | 1、2、10、11、20、21 | 有向/无向图匹配、图自编码、深度多视图聚类、图表示解耦、递归图信号预测、基于 LSTM 的网络入侵检测 | 合成图、QAPLIB、COCO‑Style 图、真实社交网络、UNSW‑NB15 |
| **2. 强化学习与决策理论** | 3、6、13、25、14 | 保守组合上下文 bandit、离线 RL（BRAC）、控制‑辅导 Q‑learning、DDPG 在稀疏奖励下的失效分析、带机会约束的子模函数优化 | 合成 bandit 环境、MuJoCo、OpenAI Gym、真实灾害 UAV 场景 |
| **3. 生成模型与多模态合成** | 5、8、9、45、43、44 | 语义瓶颈 GAN、细粒度文本‑人脸生成、Physics‑Informed 超分辨 GAN、分子图 Transformer、可视化 GAN 框架、非迭代 RNN 并行训练 | ADE20K、CelebA、燃烧 LES、QM9/ZINC、MNIST、十多个时序预测基准 |
| **4. 隐私保护与安全** | 7、21、22、36、38 | 梯度扰动 DP、基于 LSTM+Embedding 的入侵检测、\(f\)‑DP（Gaussian DP）、联邦学习排序、测试时平滑防御 | 公开网络流量数据、TensorFlow‑Privacy、Firefox URL‑bar、ImageNet 对抗样本 |
| **5. 自动化机器学习（Auto‑ML）与模型推荐** | 12、15、40 | 数据驱动模型推荐、元学习架构排序、模型共享与容器化平台 | CIFAR‑10/100、ImageNet、公开模型库 |
| **6. 时序预测、动态图与跨域迁移** | 16、19、31、35、39、27 | 生成式时序连边预测、1‑D CNN 电力负荷、无硬件 Wi‑Fi 感知、Capsule 时间序列、城市空间表示翻译、预测水平分区代价 | 5 大真实时序网络、美国电网负荷、Wi‑Fi CSI、ECG 数据、日本两城市移动数据 |
| **7. 其它前沿理论与应用** | 4、24、26、28、34、37、41、42、33、18、17、32、30、29、14 | UAV 频谱共享、语言起源‑反身性、动态网络结构自组织、网络嵌入综述、解耦度量失效、永久矩阵采样、稀有病检测、域感知动态网络、层分区半监督、词‑类嵌入、FCA2Vec、Spearman 文本相似、作曲家分类、 invariant 推断、机会约束子模 | 多 UAV 场景、对比语言实验、合成图像、三大网络嵌入基准、 mpi3d、目标跟踪、IBD/IPF 病例、BDD100K、短文情感、Wiki44、新闻语料、KernScores、合成程序等 |

> **总体趋势**：  
> 1. **图‑网络方法正向深度跨模态融合**（从纯匹配到超图、多视图、多任务解耦）；  
> 2. **生成模型把“物理先验”与“可解释结构规则”嵌入学习过程**（GAN+Physics、Transformer 处理分子结构）；  
> 3. **隐私/安全把差分隐私理论与实际系统（联邦学习、入侵检测）结合**，强调可解释的隐私预算计算；  
> 4. **离线强化学习与保守决策在风险敏感场景获得突破**（BRAC、保守 bandit、UAV 频谱管理）；  
> 5. **Auto‑ML 正在从“性能预测”向“元学习排序/模型推荐”转型**，配套平台化（ModelHub）加速复现；  
> 6. **时序图与跨域表示迁移成为城市计算、医学、能源等领域的核心工具**。

下面逐篇展开核心贡献、方法特征、实验与应用场景。

---

## 二、代表性工作详解  

### 1. 图结构学习与匹配  
| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|------------|
| **[1] Neural Graph Matching Network (NGM)** | 首个直接在 **Lawler’s QAP**（通用二次指派问题）上端到端学习的网络；通过 **关联图（association graph）** 将匹配转为受约束的 **顶点分类**。 | ① 嵌入网络 + Sinkhorn 归一化 + 交叉熵；② 引入 **matching‑aware Sinkhorn 约束** 与 **dummy node** 处理不等图大小；③ 可扩展到 **超图** 与 **多图匹配**。 | 合成图、真实图像（如 Pascal VOC）、QAPLIB 基准；在速度上显著优于传统 QAP 求解器。 |
| **[2] Triadic Closure Decoder** | 为 **Graph Auto‑Encoder** (GAE / VGAE) 引入 **三元闭合（triadic closure）** 机制，解码时一次预测 **三条边** 而非单条边，捕获局部三角形依赖。 | ① “Triad Decoder” 可直接替换任意 GAE 编码器；② 兼容 **变分** 形式；③ 通过 **闭合系数** 强化结构一致性。 | 链路预测、节点聚类、图生成实验（Cora、Citeseer、Pubmed），全部指标胜过传统二元解码器。 |
| **[10] Multi‑View Multiple Clusterings via Deep Matrix Factorization (DMClusts)** | 首次在 **多视图** 环境下生成 **多个互异且高质量聚类**，突破单一聚类输出的局限。 | ① **深层矩阵分解** 按层逐层因式分解多视图数据矩阵；② 每层输出一次聚类；③ 引入 **冗余量化项**（基于样本在子空间的接近度）保证聚类间 **多样性**。 | 在多视图基准（NUS‑WIDE、Caltech‑101）上超过现有多聚类方法（如 MSC、MVSC）。 |
| **[11] Independence Promoted Graph Disentangled Networks (IPGDN)** | 将 **解耦表示** 引入 **GCN**，通过 **邻域路由** 产生因子化的节点特征，并用 **Hilbert‑Schmidt Independence Criterion (HSIC)** 作为正则化提升潜在因子 **独立性**。 | ① 路由机制在图卷积层内部实现因子分离；② HSIC 直接作用于输出层，保持端到端可训练；③ 在 **半监督分类、图聚类、可视化** 三类任务上均显著提升。 | 实验使用 Cora、Citeseer、Pubmed、Wikipedia 等真实图，效果优于 GraphSAGE、GAT 等基线。 |
| **[20] Recursive Prediction of Graph Signals with Incoming Nodes** | 针对 **动态图**（节点不断加入）提出递归求解 **Linear Regression over Graphs (LRG)** 系数的闭式更新公式，避免每次重训练。 | 通过 **C(W) 结构** 分解实现 **增量回归**，在新节点加入时仅更新局部矩阵；复杂度随新节点线性增长。 | 在交通传感器网络、社交网络信号预测实验中，误差接近一次性全图回归的水平。 |
| **[21] Network Intrusion Detection based on LSTM and Feature Embedding** | 首次结合 **时序 LSTM** 与 **离散特征嵌入（Embedding）** 处理网络流量的时间序列与类别信息，显著提升 IDS 准确率。 | ① 通过 **Embedding** 将协议、服务等离散字段映射到稠密向量；② LSTM 捕获长程依赖；③ 与传统机器学习对比，二分类 **99.72%** 准确率。 | 使用 UNSW‑NB15 数据集，验证在大规模网络流量下的稳健性。 |

#### 方向共性与趋势  
- **从特征学习到结构约束**：NGM、Triad Decoder、IPGDN 均在原始图（或关联图）上直接加入 **全局或局部约束**（Sinkhorn、闭合、HSIC），显示出图学习正从“特征提取”转向 **可解释的结构正则化**。  
- **多视图 & 多聚类**：DMClusts 将 **层次化分解** 与 **多样性度量** 结合，为未来的 **跨模态聚类** 提供新思路。  
- **动态图增量学习**：[20] 通过递归更新展示了 **在线图回归** 的可行路径，与实际网络拓扑（如 IoT、社交）不断扩展的需求相契合。  

---

### 2. 强化学习、决策理论与保守策略  
| 论文 | 核心贡献 | 方法要点 | 任务/实验 |
|------|----------|----------|------------|
| **[3] Contextual Combinatorial Conservative Bandits** | 将 **保守 Bandit** 框架推广到 **上下文 & 组合** 设置，兼顾 **短期安全** 与 **长期收益**。 | 提出 **Conservative Reward** 约束；算法在每轮选择组合臂时保证累计奖励不低于基准；理论上获得 **\(\tilde O(d^2+d\sqrt{T})\)**  regret 上界。 | 合成上下文数据集以及真实广告推荐实验，演示保守约束下的稳健性能。 |
| **[6] Behavior Regularized Offline RL (BRAC)** | 系统化评估 **离线 RL** 中的行为正则化方法，提出 **BRAC 框架** 并展示多数 **复杂技术** 并非必要。 | ① 行为策略正则化作为 **KL/Maximum Mean Discrepancy** 项加入 actor‑critic；② 在 **MuJoCo** 连续控制任务上对比 CQL、BCQ 等最新方法。 | 在 **Pendulum、HalfCheetah、Ant** 等 6 个任务中，简化版 BRAC 达到或超越最先进成绩。 |
| **[13] Control‑Tutored Q‑Learning (CTQL)** | 引入 **模型‑基** 控制导师为 **Q‑Learning** 提供安全探索指引，针对 **多智能体放牧（herding）** 问题。 | 将 **经典控制律** 作为先验，引导 Q‑Learning 收敛到安全可行策略；实验表明在连续状态空间中收敛速度提升。 | 多智能体放牧模拟，展示对比纯 Q‑Learning 的收敛性。 |
| **[25] The problem with DDPG** | 对 **DDPG** 在 **稀疏奖励、确定性** 环境中的**失败模式**进行理论剖析，发现 **固定点** 现象导致学习停滞。 | 通过 **线性化分析** 证明在稀疏奖励下梯度更新会把策略推向 **局部平衡点**，并给出 **改进方向**（如噪声注入、探索策略）。 | 采用 **Mountain Car**、**Inverted Pendulum** 等基准，验证模型收敛到次优解的现象。 |
| **[14] Optimization of Chance‑Constrained Submodular Functions** | 首次系统分析 **子模函数** 与 **机会约束** 的交叉，给出 **Chernoff 上界** 的 **surrogate** 目标并证明 **贪婪算法** 的近似保证。 | 对 **社交网络影响力最大化** 与 **资源分配** 等问题，展示在高概率约束下仍能获得 **高质量解**。 | 在 **IC、LT** 传播模型实验中，比较基准 vs. 机会约束贪婪
