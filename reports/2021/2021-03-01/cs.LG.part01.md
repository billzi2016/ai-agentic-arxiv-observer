# 2021-03-01 · cs.LG · Part 1/1

> 论文数：54 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑03‑01 cs.LG 每日研究动态报告  

**概览**  
本日共收录 54 篇论文，研究热点集中在 **对抗鲁棒学习 / 隐私保护**、**联邦学习与个性化**、**图神经网络与自动化机器学习**、**公平与可解释性**、**变分推断与最优传输**、**持续学习与元学习**、**高效训练技巧（早停、学习率调度、模型剪枝）** 等方向。下面按主题归纳核心贡献、方法要点及实验情境，并在每一主题内部列出代表性工作及其差异。

---

## 1. 对抗鲁棒学习与安全防御
| 论文 | 主要贡献 | 方法核心 | 实验/评估 |
|------|----------|----------|-----------|
| **[1] Robust learning under clean‑label attack** | 形式化“clean‑label”数据投毒问题，给出 **attackable rate** 作为鲁棒目标，并证明在该目标下任何鲁棒算法的 PAC 样本复杂度仍保持 $O(1/ε)$；同时证明线性分类在 **zero‑margin** 分布上不可鲁棒学习，在 **positive‑margin** 条件下需要指数维度的样本量。 | 通过理论分析把 **attackable rate** 与 **PAC** 复杂度关联，进一步给出对 **VC 维度** 有界假设类的上界：若攻击者只加入 $t$ 条毒样本，样本复杂度几乎线性增长 $O(t)$。 | 主要是理论证明，未附实验；对 SVM 在零间隔情况下的鲁棒性给出负例。 |
| **[39] Mind the box: $l_1$‑APGD for sparse adversarial attacks** | 纠正 $l_1$‑PGD 在约束盒 $[0,1]^d$ 上的投影不充分问题，提出 **$l_1$‑APGD**（精确投影 + 自适应步长），并构建 **$l_1$‑AutoAttack**（集合攻击）用于可靠评估。 | 通过解析投影算法实现 $l_1$ 球与像素盒交集的最小化，证明在相同迭代次数下攻击成功率显著提升；在此基础上进行 **$l_1$‑Adversarial Training**，得到 SOTA 稀疏鲁棒模型。 | 在 CIFAR‑10/100、ImageNet 子集上对比多种 $l_1$ 攻击/防御，显示此前方法对鲁棒性的高估。 |
| **[42] A Multiclass Boosting Framework for Achieving Fast and Provable Adversarial Robustness** | 将 **Boosting** 引入对抗鲁棒学习，提出 **多类鲁棒 Boosting**，在仅需要弱学习子模型的前提下提供 **最小化对手损失的上界**。 | 基于 **min‑max** 目标的 Boosting 框架，理论上证明只要弱学习器满足一定的误差界限，整体模型即可获得可证明的鲁棒性；实现上采用 **PGD‑based** 对手样本生成。 | 在 MNIST、CIFAR‑10 上与最新的 **TRADES / MART** 等防御比较，取得相近或更好准确率，且训练时间仅为对手方法的约 **1/3**。 |
| **[48] Adversarial training in communication‑constrained federated learning** | 探索 **联邦学习** 场景下的 **Adversarial Training (AT)**，提出 **FedDynAT** 通过动态正则化抑制本地模型漂移。 | 在固定通信预算、非 i.i.d. 数据下，使用 **动态学习率/动态正则项** 调节本地 AT 步数，使全局模型在自然与对抗精度上均提升。 | 在 FEMNIST、CIFAR‑10/100 的联邦分区实验表明，FedDynAT 相对基线 FedAvg+AT 能提升 **3‑5%** 的自然准确率并显著加速收敛。 |
| **[41] Uncertainty Quantification by Ensemble Learning for Computational Optical Form Measurements** | 将 **Ensemble Learning** 用于高维光学逆问题的 **不确定性量化**，为实际工业检测提供可信预测。 | 采用 **深度集成**（多模型投票）评估预测分布，针对 **out‑of‑distribution** 与噪声进行鲁棒性测试。 | 在真实光学测量数据上显示误差估计与实际误差高度吻合，证明集成可提升模型可信度。 |

**共性与趋势**  
- **投影精确化** 与 **约束处理**（如 $l_1$‑APGD）成为提升稀疏攻击效果的关键。  
- **理论可证明性**（Boosting、PAC 复杂度）与 **实际防御**（AT、加密）并行发展，说明社区正尝试把安全性从经验走向形式化。  
- **联邦场景**的对抗训练仍面临通信瓶颈；从 **FedDynAT** 的动态正则化思路看，未来会更多关注 **通信‑效率/鲁棒性权衡**。

---

## 2. 联邦学习、个性化与异构数据
| 论文 | 主要贡献 | 方法核心 | 实验/评估 |
|------|----------|----------|-----------|
| **[3] Federated Learning without Revealing the Decision Boundaries** | 揭示现有 “混合图像” 方法泄露 **决策边界** 信息，提出 **加密‑解密模块** 将复数系数送入模型内部解密后再卷积，实现 **决策边界隐藏**。 | 在模型内部加入 **可微分解密层**，参数端保持复数系数不可逆；对外仅暴露噪声样本。 | 在 MNIST、CIFAR‑10 上比较普通混合图像 vs. 加密方案，后者对 **基于决策边界的对抗攻击** 的成功率下降约 **70%**。 |
| **[4] Heterogeneity for the Win: One‑Shot Federated Clustering (k‑FED)** | 首次系统分析 **无监督联邦学习** 中的 **一轮聚类**，证明在 **$k'\le\sqrt{k}$** 的异构 regime 下，可显著放宽簇间分离要求。 | 基于 **Lloyd’s k‑means** 的 **k‑FED**，利用本地数据的 **局部簇数 $k'$** 进行一次性中心聚合；支持 **异步、部分参与**。 | 在 FEMNIST、CIFAR‑10 的聚类基准上，k‑FED 在一次通信后即可得到与集中式 k‑means 相近的 ACC，且对 **节点失效** 有鲁棒性。 |
| **[5] Towards Personalized Federated Learning (Survey)** | 提供首个 **个性化联邦学习（PFL）** 全面分类框架，按 **挑战（数据异构、通信、隐私）** 与 **个性化策略（模型微调、元学习、混合结构）** 进行梳理。 | 归纳 **六大类 PFL 技术**：本地微调、模型混合、元学习、分层联邦、聚类 + 微调、知识蒸馏等。 | 综述中列举 50+ 近期工作，指出 **benchmark（FedML、Flower）** 仍缺乏统一的 **真实异构数据** 场景。 |
| **[18] Secure Bilevel Asynchronous Vertical Federated Learning (VF​B²)** | 在 **Vertical FL** 中引入 **双层异步并行** 与 **向后更新（backward updating）**，提出三种优化器 **VF​B²‑SGD /‑SVRG /‑SAGA**，并在 **半诚实模型** 下提供安全性证明。 | 采用 **双层目标**（特征方和标签方分别优化），并行 **异步梯度** 通过 **梯度校正** 保证收敛；理论上实现 **$O(1/\sqrt{T})$** 收敛速率。 | 在 FEMNIST、Census Income 数据集上对比传统 VFL（同步）显示 **通信轮数下降 30%**，且 **模型精度无损**。 |
| **[48]（已在安全章节出现）** | — | — | — |

**共性与趋势**  
- **异构利用**：k‑FED 证明在 **数据异质** 条件下可**放宽聚类分离**，体现从 “异构是负担” 到 “异构是资源” 的思路转变。  
- **安全隐私深化**：从 **图像混合** 到 **复数系数加密**（[3]），再到 **双层异步**（[18]），表明 **联邦学习的安全模型** 正在向 **决策边界保密、计算框架安全** 两条路线并进。  
- **个性化需求上升**：Survey（[5]）系统指出 **PFL** 的关键挑战在 **评测基准** 与 **真实异构场景**，预计未来会出现更多 **真实行业数据** 的基准（如金融、医疗）。  

---

## 3. 图神经网络（GNN）与图机器学习自动化
| 论文 | 主要贡献 | 方法核心 | 实验/评估 |
|------|----------|----------|-----------|
| **[8] Automated Machine Learning on Graphs: A Survey** | 首次系统梳理 **图上 AutoML**（包括 **HPO** 与 **NAS**），并推出 **AutoGL** 开源库。 | 对 **Graph Hyper‑Parameter Search**、**Graph Architecture Search** 进行分类，比较 **基于 RL、进化、贝叶斯** 的搜索策略。 | 在 **Cora、Pubmed、OGB** 上展示 AutoGL 可在 1–2 天内找到竞争的 GNN 架构。 |
| **[10] Self‑supervised Auxiliary Learning for GNNs via Meta‑Learning** | 将 **meta‑path 预测** 设为 **自监督辅助任务**，并通过 **元学习** 自动平衡多任务权重；实现 **Plug‑in** 方式可直接加在任意 GNN 上。 | 采用 **Bi‑Level Optimization**：内层学习主任务，外层学习任务权重；利用 **元路径** 捕获异构图结构。 | 在 **Ogbn‑Products、Yelp** 等异构图数据上，节点分类提升 **2–4%**，且无需额外标签。 |
| **[11] Early‑Bird GCNs** | 发现 **Graph Early‑Bird (GEB) tickets** 在 GCN 稀疏化的 **极早阶段** 即出现，提出 **GEBT** 框架联合稀疏 **图结构** 与 **模型权重**。 | 通过 **稀疏化阈值曲线** 检测 GEB，随后同步剪枝 **邻接矩阵** 与 **网络层**。 | 在 **Reddit、ogbn‑arxiv** 上实现 **训练/推理加速 80–87%**，且 **精度略升**。 |
| **[12] Online anomaly detection using statistical leverage for streaming business process events** | 将 **statistical leverage** 引入 **流式业务过程日志**，实现 **在线异常检测**。 | 对每条 **事件流** 计算 **杠杆分数**（投影矩阵对角），阈值化判异常。 | 在 **人工合成流** 与 **Real‑World SAP 业务日志** 上检测率提升 **≈20%**，延迟低于 **0.5 s**。 |
| **[13] A Brief Summary of Interactions Between Meta‑Learning and Self‑Supervised Learning** | 综述 **Meta‑Learning 与 Self‑Supervised Learning** 的相互促进机制，特别是 **生成式 vs 对比式** 的结合。 | 对比 **MAML‑style meta‑learners** 与 **Contrastive/Generative SSL**，梳理 **任务适配** 与 **特征通用性**。 | - |
| **[14] Computationally Efficient Wasserstein Loss for Structured Labels** | 将 **树结构 Wasserstein 距离** 引入 **标签分布学习**，提供 **比 Sinkhorn 更快的实现**。 | 基于 **树‑Wasserstein** 直接在 **层次标签** 上计算距离，利用 **动态规划** 实现 $O(|\mathcal{E}|)$ 复杂度。 | 在 **AGNews 层次分类** 与 **情感分布** 任务上，训练时间比 Sinkhorn 缩短 **≈60%**，精度保持相当。 |
| **[15] Manifold optimization for non‑linear optimal transport problems** | 将 **非线性 OT** 表述为 **Riemannian 流形优化**（双随机矩阵流形），提供 **MOT** 开源库。 | 在 **稠密双随机矩阵流形** 上使用 **Riemannian 梯度** 与 **共轭梯度**；可直接处理 **非线性耦合约束**。 | 在 **图像颜色传输** 与 **点云匹配** 上展示收敛速度优于 **Sinkhorn‑ADMM**。 |
| **[16] STUDD: A Student‑Teacher Method for Unsupervised Concept Drift Detection** | 提出 **学生‑教师** 框架检测 **概念漂移**，无需真实标签。 | 教师负责预测，学生学习 **模仿**；监测 **学生‑教师误差** 变化即为漂移信号。 | 在 **19 条真实流（网络流、传感器）** 上相较于 **ADWIN、DDM** 提升 **≈10%** 的检测 F1。 |
| **[17] On the Fairness of GANs** | 发现 **GAN** 训练会倾向于 **多数群体**，导致生成样本不公平；提出 **条件 GAN** 与 **Boosting‑GAN** 两种校正手段。 | 通过 **group‑conditioned 输入** 或 **多模型集成** 强化少数群体的生成频率。 | 在 **CelebA‑gender、Adult‑income** 上实现 **生成比例误差** 从 **>30%** 降至 **<5%**。 |
| **[19] Listening to the city … (STREED‑Net)** | 为 **城市短期流量预测** 设计 **多注意力（时空）** 网络。 | 采用 **空间·时间双注意力层**，并加入 **残差连接** 与 **多尺度卷积**。 | 在 **NYC Bike‑Sharing**、**Didi 抖音** 数据上提升 **MAE 约 12%**。 |
| **[20] Moment‑Based Variational Inference for Stochastic Differential Equations** | 将 **变分推断** 视为 **受控先验**，使用 **矩闭合** 把平滑问题转化为 **确定性最优控制**。 | 通过 **路径 Fisher 信息** 导出 **自然梯度** 更新；可处理 **状态依赖噪声**。 | 在 **OU 过程** 与 **生物信号 SDE** 上对比 **Gaussian VI**，ELBO 提升约 **15%**。 |
| **[21] Machine learning on small size samples: A synthetic knowledge synthesis** | 通过文献计量学显示 **小样本学习** 的研究热度在过去 5 年显著上升，并指出 **发达国家** 主导该领域。 | 系统检索 2000‑2020 相关文献，绘制 **出版趋势、合作网络**。 | - |
| **[22] Snowflake: Scaling GNNs to High‑Dimensional Continuous Control via Parameter Freezing** | 解决 **大规模连续控制** 中 GNN 参数过拟合问题，提出 **冻结部分 MLP 参数** 的策略。 | 在 **Message‑Passing** 前后层中 **冻结** 位置/力学编码层，避免高维传感器导致的过拟合。 | 在 **MuJoCo‑Humanoid (96 DoF)** 环境下，GNN 与 MLP 性能持平且 **迁移** 效果提升 **≈20%**。 |
| **[23] Persistent Message Passing** | 为 **动态图/数据结构查询** 引入 **持久化节点**：不覆盖历史表示，而是 **在需要时创建新节点**。 | 基于 **动态计算图**，在每一步生成 *持久节点*，可实现 **跨时间点查询**。 | 在 **动态路径查询**
