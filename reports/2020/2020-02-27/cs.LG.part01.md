# 2020-02-27 · cs.LG · Part 1/1

> 论文数：52 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2020‑02‑27   cs.LG   当日研究动态报告  

**报告撰写原则**  
- 完全基于各篇摘要，未加入任何未出现的推断。  
- 专有名词、模型、数据集、方法均保留原英文。  
- 面向非专业读者，尽量以通俗语言解释核心贡献，同时保持信息密度。  

---

## 1. 本日热点方向概览  

| 方向 | 涉及篇数 | 关键关键词 |
|------|----------|------------|
| **图神经网络（GNN）** | 4 | GNN 综述、异构 GNN 检测恶意账号、少样本图分类、图结构特征学习 |
| **深度强化学习（Deep RL）** | 7 | 多智能体通信、通用深度RL框架、状态表示学习、奖励驱动探索、约束 RL、对抗测试、可视化通信图 |
| **生成模型与正则化流（Normalizing Flow）** | 5 | Gradient‑Boosted NF、Woodbury 变换、拓扑距离评估 GAN、FMix 数据增强、深度 3D 对抗攻击 |
| **元学习 / 超参数搜索** | 5 | TaskSet 超参数学习、Meta‑Learned Confidence、MLTP 元学习训练、Few‑Shot 图学习、离散/连续干预估计（SCIGAN） |
| **鲁棒性与安全性** | 6 | 语义变换证书(TSS)、随机平滑对变换、Isometry 攻击、对抗控制策略、三方模仿学习、Delusional bias 纠正 |
| **优化与在线学习** | 5 | Lipschitz‑适应在线学习、同步 Bandit、Nesterov 随机收敛、偏置压缩、梯度提升正则化 |
| **模型压缩与轻量化** | 2 | BERT 压缩综述、偏置压缩的分布式学习 |
| **特征选择 / 数据价值评估** | 3 | 高维基因特征选择（DRPT）、分布式 Shapley、LEEP 迁移性度量 |
| **时序/时间序列** | 3 | 时间序列特征复杂度、时间序列数据增强综述、Tmall 销售预测 |
| **推荐系统、协同过滤** | 2 | CATA++ 双注意力自编码器、协同过滤与排序综述 |
| **其他** | 5 | 模块化算法归纳（Main）、自由能表示学习、离散/连续干预 GAN（SCIGAN）、理论学习‑学习模型（Meta‑learning 理论） |

> **总体趋势**：2020 年 2 月的 cs.LG 版块呈现出**方法论跨域融合**的强烈倾向——从图结构到强化学习再到生成模型，研究者们大多尝试把**理论分析与实际系统实现**相结合，既有严谨的数学框架（如局部最小极大点、拓扑距离、TSS 证书），也有面向工业落地的系统（Alipay 欺诈检测、BERT 压缩、On‑Device Federated Learning）。同时，**“可解释性/鲁棒性”**和**“高效训练/压缩”**成为横跨多个方向的共同关注点。

---

## 2. 代表性工作细分与核心贡献  

### 2.1 图神经网络（GNN）  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|------|----------|----------|-----------|
| **[1]** | Bridging the Gap between Spatial and Spectral Domains: A Survey on Graph Neural Networks | 提出统一框架，将几乎所有已有 GNN 统一在**空间域**与**谱域**两大类下，系统阐释二者之间的数学联系（谱图理论 + 近似理论） | 通过统一视图揭示不同 GNN 之间的等价变换、相互转化 | 文献综述，提供后续工作统一比较的基准 |
| **[31]** | Heterogeneous Graph Neural Networks for Malicious Account Detection | 首个面向**异构图**的 GNN（GEM）用于支付宝恶意账号检测，利用**注意力机制**区分多类节点重要性，采用**求和聚合**捕获设备/行为聚集特征 | 兼顾**设备聚合**与**行为聚合**两大攻击弱点 | 与多种基线在真实支付宝数据上对比，显著提升检测率 |
| **[51]** | Few-Shot Learning on Graphs via Super‑Classes based on Graph Spectral Measures | 为**少样本图分类**引入基于 **归一化拉普拉斯谱** 的概率度量，使用 **Lp Wasserstein** 将图聚类成 **超类**，在超类图上训练 GNN 以利用类间关系 | 将图光谱信息转化为层次结构，提升少样本分类的类间分离度 | 在多数据集（包括化学分子和社交网络）上超越现有少样本 GNN 基线 |
| **[23]** | On Isometry Robustness of Deep 3D Point Cloud Models under Adversarial Attacks | 系统研究 **等距（isometry）变换**（保持欧氏距离的线性投影）对 3D 点云网络的脆弱性，提出基于 **Thompson Sampling** 的黑盒攻击和基于 **受限等距属性** 的白盒攻击 | 攻击成功率 95%‑100%，即使在极小旋转（±2.81°）下仍保持高成功率；攻击转移性强 | 在 ModelNet40 上对多种点云分类网络进行评估，证明现有模型缺乏等距鲁棒性 |
| **[32]** | Advances in Collaborative Filtering and Ranking (Dissertation) | 系统化 **协同过滤** 与 **排序** 的最新进展，提出 **Stochastic Shared Embeddings (SSE)** 作为新型正则化，扩展到 *序列推荐*、*自然语言*等多个任务 | SSE 兼顾 **共享噪声** 与 **嵌入正则化**，提升模型泛化且防止过拟合 | 在多个公开推荐数据集上展示 SSE 对基线的显著提升 |
| **[26]** | CATA++: A Collaborative Dual Attentive Autoencoder Method for Recommending Scientific Articles | 引入 **双注意力自编码器**（分别对文章内容的两种上下文进行学习），在 MF 框架中加入 **注意力加权** 的侧信息提升推荐 | 双路径学习 + 注意力 → 更精准的文章表示 | 在三个真实科学文献数据集上对比 SOTA MF‑based 推荐模型，显著提升 Recall/Precision |

> **共性**：这些工作均强调**结构化信息的显式建模**（图的谱/异构结构、注意力、超类层次），并通过**更丰富的表示学习**提升在真实业务（支付安全、文献推荐）或科研任务（少样本图分类）中的性能。

### 2.2 深度强化学习（Deep RL）  

| 编号 | 题目 | 核心贡献 | 关键技术 | 实验/应用 |
|------|------|----------|----------|----------|
| **[4]** | A Visual Communication Map for Multi‑Agent Deep Reinforcement Learning | 提出 **全局可视化通信图（Visual Map）**，将所有智能体状态映射为图像输入，共享参数网络，使 **A3C** 能在 **大规模、异构** 多智能体环境中训练 | 视觉化状态 + 共享 A3C | 在多智能体协作任务中提升学习速度、奖励和鲁棒性 |
| **[5]** | Review, Analysis and Design of a Comprehensive Deep Reinforcement Learning Framework | 构建 **通用深度RL框架**，强调 **灵活性、可扩展性、算法无关**（不绑定特定算法、网络结构或智能体数量） | 框架化设计 + 软件工程最佳实践 | 为快速原型与工业落地提供“即插即用”式研发平台 |
| **[9]** | Acceleration of Actor‑Critic Deep Reinforcement Learning for Visual Grasping in Clutter by State Representation Learning Based on Disentanglement of a Raw Input Image | 在 **视觉抓取** 场景中，先用 **图像解耦**（分离背景/目标）得到紧凑状态表示，再进行 **Actor‑Critic** 学习，大幅提升在复杂、稀疏奖励环境中的收敛速度 | 解耦式 SRL + Actor‑Critic | 在仿真抓取环境中验证，不同解耦程度对学习效率的影响 |
| **[29]** | RIDE: Rewarding Impact‑Driven Exploration for Procedurally‑Generated Environments | 为 **程序化生成** 环境设计新的 **内在奖励**——奖励导致 **状态表示显著变化** 的行为；对 MiniGrid 等稀疏奖励任务表现出更高样本效率 | 基于 **表示变化的奖励**，而非传统计数/预测误差 | 与现有探索方法对比，在 MiniGrid 与高维观察任务上显著提速 |
| **[44]** | Learning in Markov Decision Processes under Constraints | 在 **平均成本约束** 下设计 **模型基 RL（UCRL‑CMDP）**，提出 **多维 regret 向量**（奖励 regret + 多成本 regret）并给出 **\tilde{O}(T^{2/3})** 上界，可根据需求调节不同成本的 regret 权重 | 约束 RL + 目标调节 | 为工业安全、资源受限 RL 场景提供可调节的理论保障 |
| **[20]** | Training Adversarial Agents to Exploit Weaknesses in Deep Control Policies | 使用 **对抗强化学习** 训练攻击智能体，使其让目标控制策略（自动驾驶）失效，进而自动发现安全漏洞 | 对抗 RL 攻击 + 黑盒测试 | 在两种自动驾驶网络上发现未在在线测试中暴露的缺陷 |
| **[30]** | An On‑Device Federated Learning Approach for Cooperative Model Update between Edge Devices | 将 **OS‑ELM**（在线顺序极限学习机） 与 **自编码器** 结合，实现 **边缘设备的单轮联邦学习**，用于异常检测；相比传统全梯度回传，计算与通信成本更低 | OS‑ELM + 边缘联邦 + 自动编码器 | 在驾驶数据、人体活动数据、MNIST 上实现与传统联邦学习相近的精度，且更轻量 |

> **共性**：大多数工作关注**提升可扩展性**（大规模多智能体、异构系统）、**提升样本效率**（状态解耦、内在奖励）以及**安全/约束**（对抗测试、成本约束）。框架层面的抽象（如 VMA3C、通用 RL 框架）与具体算法创新（解耦 SRL、RIDE）并行出现。

### 2.3 生成模型与 Normalizing Flow  

| 编号 | 题目 | 核心贡献 | 新颖之处 | 实验 |
|------|------|----------|----------|------|
| **[8]** | Gradient Boosted Normalizing Flows | 把 **梯度提升** 思路引入 NF，**逐步加入新 flow** 以拟合前一模型的残差，形成 **混合模型**（Mixture of Flows） | 通过 **样本加权似然** 训练新 component，避免单一深层流的复杂度 | 在密度估计、VAE‑Coupled 生成任务上超过同等规模的非提升 NF |
| **[24]** | Woodbury Transformations for Deep Generative Flows | 引入 **Woodbury 矩阵恒等式** 实现高维交互的可逆变换，兼具 **快速逆映射** 与 **行列式** 计算 | 同时满足 (1) 高维交互, (2) 高效采样, (3) 高效似然 | 在多图像数据集上实现 **更高的对数似然**，且保持与 1×1 卷积等同的计算成本 |
| **[19]** | Topology Distance: A Topology‑Based Approach For Evaluating Generative Adversarial Networks | 提出 **TD**：基于 **Vietoris‑Rips 复形** 与 **持久同调** 比较真实与生成数据的拓扑结构 | 侧重 **几何/拓扑差异** 而非仅像素分布 | 与 IS、FID、KID、GS 在多数据集上对比，表现更能捕捉模式崩塌 |
| **[18]** | FMix: Enhancing Mixed Sample Data Augmentation | 将 **随机低频傅里叶掩码** 生成任意形状的二值遮罩（相较于方形 CutMix），实现 **mask‑based MSDA**，并证明其对 **MixUp 的对抗性** 影响更小 | 融合 **频域随机性** 与 **mask 多样性**，可在 1D/2D/3D 上直接使用 | 在 CIFAR‑10、ImageNet 子集等多个基准上超过 MixUp 与 CutMix，且训练时无需额外开销 |
| **[23]**（已在 GNN 部分出现） | On Isometry Robustness of Deep 3D Point Cloud Models | 虽非 NF，但属于 **生成/对抗模型** 方向的安全评估，展示 **等距变换** 对点云分类网络的极端脆弱性 | 黑盒 + 白盒两类攻击，成功率 95‑100% | 同上 |

> **趋势**：在生成模型中，“**组合而非堆叠**”成为热点——GBNF 用 **Boosting** 组合若干简易流，Woodbury 用 **矩阵恒等式** 在保持可逆性的同时实现高维交互；同时对 **评价指标** 的深化（Topology Distance）表明社区正努力克服仅靠像素统计的评估局限。

### 2.4 元学习、超参数搜索与少样本学习  

| 编号 | 题目 | 关键贡献 | 方法亮点 | 实验 |
|------|------|----------|----------|------|
| **[7]** | Using a thousand optimization tasks to learn hyperparameter search strategies | 构建 **TaskSet**（>1000 任务，涵盖 CNN、VAE、Flow 等），利用 **元学习** 产生 **排序的超参数列表**，显著提升 **样本效率**（相较随机搜索） | 大规模任务库 + 超参数序列学习 | 在 ImageNet‑ResNet50、LM1B‑Transformer 上验证通用性 |
| **[16]** | Meta‑Learned Confidence for Few‑shot Learning | 对 **few‑shot 迁移推理** 中的 **confidence weight** 进行 **元学习**，并加入 **高维嵌入一致性正则化**，在四个基准上取得 SOTA | 元学习自适应距离度量 + 可信度权重 | 4 数据集 + 半监督 Few‑Shot 实验均显著提升 |
| **[46]** | Is the Meta‑Learning Idea Able to Improve the Generalization of Deep Neural Networks on the Standard Supervised Learning? | 将 **元学习训练过程（MLTP）** 融入普通 **监督学习**：把一个 mini‑batch 视为任务，梯度更新要同时提升 **新任务** 的性能 |
