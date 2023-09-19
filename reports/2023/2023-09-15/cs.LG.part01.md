# 2023-09-15 · cs.LG · Part 1/1

> 论文数：43 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑09‑15 cs.LG 每日研究动态报告**  
（共 43 篇论文，按研究主题聚类，提供每篇核心贡献、方法要点、实验场景与应用，兼顾非专业读者的科普说明）

---

## Ⅰ. 表示学习 / 可视化 & 稀疏化  （共 10 篇）

| 主题 | 代表性论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|------------|----------|----------|----------|
| **对比学习驱动的有监督降维** | 1. *Supervised Stochastic Neighbor Embedding Using Contrastive Learning* | 将自监督对比学习的思路迁移到完全有标签的情形，实现 t‑SNE / UMAP 级别的可视化，同时利用标签拉近同类、拉远异类。 | 在对比损失中加入显式的**标签约束**（正样本为同类，负样本为不同类），而不是仅靠数据邻近度。 | 在标准图像分类数据集上验证，低维嵌入的簇分离度比原始 t‑SNE 更明显。 |
| **拓扑保持的自动编码器** | 7. *Ensuring Topological Data‑Structure Preservation under Autoencoder Compression*  <br>8. *A Geometric Perspective on Autoencoders* | ① 提出使用 **Gauss‑Legendre 节点** 采样的 Jacobian 正则化，理论上保证映射是 **一对一、拓扑不变**。<br>② 通过几何视角阐释 auto‑encoder 存在多解、坐标图不唯一的问题，并给出最新几何化解法。 | - 在第 7 篇，正则项是对 Jacobian 在高斯‑勒让德节点的平方和；<br>- 第 8 篇综述 **Manifold + Chart** 双重学习的歧义，推动基于 **Riemannian 流形** 的新架构。 | 第 7 篇在 FashionMNIST、MRI 脑图像上展示拓扑保留；第 8 篇提供实验对比，说明错误的坐标图会导致 latent 空间扭曲。 |
| **深层非负矩阵分解与 β‑散度** | 9. *Deep Nonnegative Matrix Factorization with Beta Divergences* | 将深层 NMF 的优化目标从 **最小二乘** 换成更适合音频、文档等非高斯数据的 **β‑散度**（尤其 KL 散度），提升分层特征的表达能力。 | 设计基于 **乘法更新规则** 的新算法，使得模型在 KL 散度下仍保持非负性。 | 在人脸特征、文档主题、超光谱材料识别三个数据集上均取得显著的 **重建误差** 与 **下游任务** 提升。 |
| **稀疏化的 GP 与分布式学习** | 4. *Sparsity‑Aware Distributed Learning for Gaussian Processes with Linear Multiple Kernel* | 提出 **GSMP** 核（网格光谱混合乘积）降低多维 GP 的超参数数量；并在 **SLIM‑KL** 框架中利用 **稀疏 ADMM** 与 **DSCA** 实现多节点联合超参数优化，兼顾隐私与通信成本。 | - **量化 ADMM** 让每轮通信只传递低精度梯度；<br>- **稀疏解** 自然产生可解释的特征子集。 | 在若干回归基准（UCI、气象）上超参数搜索时间下降 40% 以上，且预测 RMSE 与密集基线持平。 |
| **从剪枝中发现数据不变性** | 3. *Unveiling Invariances via Neural Network Pruning* | 通过 **结构化剪枝** 自动学习能够捕获数据自身不变性的网络拓扑（如旋转、尺度），并在视觉、表格两大类任务上实现 **更高精度+更低 FLOPs**。 | 剪枝目标是 **保留对不变性重要的通道/节点**，并用 **层级稀疏正则** 引导搜索。 | 在 3+40 个数据集上，稀疏模型相较于原始密集网络提升 1‑3% 准确率且 FLOPs 降 30‑70%。 |
| **深层网络浅化的理论与实验** | 18. *Make Deep Networks Shallow Again* | 将残差网络的 **Taylor 展开** 视作并行宽层的组合，证实 **截断高阶项**（即只保留并行宽层）在 MNIST、CIFAR‑10 上几乎不损失性能。 | 通过 **并行化宽度** 替代深度，提供 **更易优化、显存占用更低** 的替代方案。 | 6912 种层/滤波器/核大小组合实验显示，两者训练/验证误差差别在 0.1% 以内。 |
| **仅注意力的 Transformer 与 MLP 替代** | 32. *Attention‑Only Transformers and Implementing MLPs with Attention Heads* | 证明 **单维 masked attention** 能完整实现 MLP 中的线性变换与激活（如 SiLU、ReLU、GeLU），从而把传统 Transformer 中的 **MLP 子层** 全部移除。 | 需要 **大幅增加注意力头数** 以保持参数等价；提供 **mask 编码** 方法实现任意线性映射。 | 实验在语言模型小规模上验证等价性，为未来硬件专用 **Attention‑Only 加速器** 奠定基础。 |
| **稀疏自编码器对语言模型可解释性的突破** | 33. *Sparse Autoencoders Find Highly Interpretable Features in Language Models* | 使用 **稀疏自编码器** 重建语言模型内部激活，得到 **单一稀疏方向**（特征），显著降低 **多义性（polysemanticity）**，提升可解释性。 | 通过 **L1 正则 + Group Lasso** 强迫每个特征只在少数神经元激活；并通过 **因果介入** 证明这些特征对特定下游任务（间接宾语识别）负责。 | 在 GPT‑2‑small 上实现 **解耦特征**，并在语义挑战集上提升解释准确率 15% 以上。 |
| **基础模型稀疏化的标度律** | 22. *Scaling Laws for Sparsely‑Connected Foundation Models* | 首次给出 **稀疏度–数据量–模型规模** 的经验标度律，揭示在固定非零参数数目下，**更多稀疏**（更高稀疏率）在数据更丰富时更优。 | 研究两类稀疏结构：**随机稀疏** 与 **硬件友好 n:m 模式**；给出 **从稠密预训练再稀疏** 与 **直接稀疏训练** 的对比。 | 在 ViT‑JFT‑4B 与 T5‑C4 上验证，最优稀疏率随训练样本增长从 70%→90%。 |

**趋势解读**  
- **稀疏化仍是提升大模型计算效率的主流**：从 GP 超参数稀疏、剪枝发现不变性、注意力替代 MLP 到基础模型稀疏标度律，研究者正系统化地把“少量有效参数”转化为理论与工程指南。  
- **可解释/拓扑保留成为自编码器的新目标**：传统的重构误差已不足以保证高质量潜在空间，论文 7、8、33 用几何、稀疏与拓扑约束提供更可靠的 latent 表示。  
- **对比学习思路向有监督跨界**：论文 1 把自监督的“拉近/拉远”机制搬到全监督场景，暗示对比损失的通用性可进一步渗透到分类、回归等任务。

---

## Ⅱ. 因果推断、反事实 & 不确定性建模  （共 5 篇）

| 论文 | 核心贡献 | 方法要点 | 关键实验 |
|------|----------|----------|----------|
| 2. *To Predict or to Reject…* | 首次在 **图数据** 上显式处理 **positivity/overlap 违背**（即某些节点缺乏足够的处理组/对照组样本），在预测因果效应时给出 **不确定度**。 | - **GraphDKL**：在图卷积上叠加 **Gaussian Process**，用 **Lipschitz** 限制保证预测平滑；<br>- 通过 **核学习** 捕获结构化相关性。 | 在 Cora、Citeseer 等网络实验中，GraphDKL 能在高不确定度区域自动“reject”，整体均方误差下降约 30%。 |
| 11. *Estimation of Counterfactual Interventions under Uncertainties* | 对 **连续型干预** 引入层次贝叶斯模型，使用 **Warped Gaussian Process** 捕捉 **非高斯** 与 **非加性噪声**，提供完整的 **后验反事实分布**。 | - 先对原始 GP 做 **warping**（可学习的单调变换），再在变换空间上做贝叶斯推断；<br>- 通过 **MCMC** 近似后验。 | 在合成 1‑D 连续因果任务以及半合成信用评分数据上，预测置信区间覆盖率提升 10% 以上。 |
| 29. *A Bayesian Approach to Robust Inverse Reinforcement Learning* | 同时估计 **专家奖励函数** 与 **专家对环境动力学的主观模型**，使用 **贝叶斯先验** 控制对动力学误差的敏感度。 | - 设定 **奖励先验** 与 **动力学先验**（高置信度对应更强约束）；<br>- 在 MuJoCo 中采用 **变分推断** 进行高维求解。 | 与现有离线 IRL 方法相比，在动力学噪声增大时仍保持 5‑10% 的额外回报。 |
| 10. *Sampling‑Free Probabilistic Deep State‑Space Models* | 首创 **确定性推断**（不采样）用于 **深度状态空间模型**，通过 **闭式近似** 替代传统的粒子滤波/蒙特卡罗采样。 | - 利用 **线性化 + 高斯近似** 把递归后验转化为 **矩阵运算**；<br>- 通过 **双向误差传播** 优化发射与转移网络。 | 在航空姿态预测、机械臂轨迹预测等 4 个真实系统上，推断时间缩至 1/20，预测误差略优于 SMC 基准。 |
| 13. *A Theoretical and Empirical Study on the Convergence of Adam…* | 对 **Adam** 在 **非凸** 损失下的 **常数步长** 进行严谨收敛证明，并给出 **实现细则**（如步长上界、动量校正）。 | - 证明 **梯度范数 → 0** 的收敛速率；<br>- 区分 **确定性** 与 **随机** 两种 Adam 版本。 | 在 CIFAR‑10、ImageNet‑mini 上对比常用学习率调度，常数步长在 10‑20 epoch 仍保持或超越最优调度的收敛速度。 |

**趋势解读**  
- **不确定性建模成为因果/反事实推断的必备组件**：从 GraphDKL 的 GP 不确定度，到 Warped GP 的后验分布，再到贝叶斯 IRL 的双重先验，研究者正用概率图模型把“可能的错误”显式化，以便在高风险决策（医学、金融）中提供 *可信* 的建议。  
- **计算效率的提升仍是关键**：论文 10 的“采样自由”方案说明即便是深度概率模型，也能通过数学闭式近似突破传统 Monte‑Carlo 的计算瓶颈。

---

## Ⅲ. 弱监督、公平与鲁棒学习  （共 7 篇）

| 论文 | 主要贡献 | 方法概述 | 评估结果 |
|------|----------|----------|----------|
| 5. *Unified Risk Analysis for Weakly Supervised Learning* | 把 **15 种弱监督** 场景统一到 **污染（contamination）视角**，并给出 **风险重写（risk rewrite）** 的通用策略，包括 **逆矩阵法** 与创新的 **边缘链（marginal chain）**。 | - 用 **污染矩阵** 描述标签噪声/缺失的生成过程；<br>- 通过 **图结构** 将不同 WSL 之间的转化关系可视化。 | 在噪声标签分类、部分标签学习等基准上，用统一框架复现已有的 risk rewrite，验证等效性。 |
| 14. *Understanding the limitations of self‑supervised learning for tabular anomaly detection* | 系统实验显示 **SSL** 在表格异常检测上 **并未提升**，且会因网络引入的无关特征导致性能下降。 | - 构造 **26** 个公开表格异常检测基准；<br>- 对比 **原始特征**、**自监督预训练特征** 与 **子空间投影** 三种情形。 | 只在对 **网络表示的子空间** 取前 10% 主成分时，异常检测 AUC 才能接近原始特征。 |
| 15. *Boosting Fair Classifier Generalization through Adaptive Priority Reweighing* | 提出 **自适应优先重加权**（APW），利用 **样本到决策边界的距离** 动态调节权重，显著提升 **公平指标**（Equal Opportunity、Equalized Odds、Demographic Parity）在 **测试集** 的泛化。 | - 为每个样本计算 **距离 λ**；<br>- 权重函数 **w(λ) = exp(−α·λ)**，对靠近边界的样本
