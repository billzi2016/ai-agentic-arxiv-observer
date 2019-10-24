# 2019-10-20 · cs.LG · Part 1/1

> 论文数：24 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2019‑10‑20 cs.LG 每日研究动态报告**  

---

## 1️⃣ 热点方向概览  

| 方向 | 关联论文 | 关键技术/概念 |
|------|----------|--------------|
| **隐私保护与文本分析** | [2]、[5] | dx‑privacy、向量扰动、超曲面（Hyperbolic）嵌入、GloVe/fastText、欧氏 vs 超曲面噪声模型 |
| **弱监督/小样本学习** | [1]、[8]、[10]、[13]、[18] | 半监督层次聚类、强化学习的少量观测、信息瓶颈视角、风险校正、专家‑数据加权 |
| **高效/可解释模型结构** | [3]、[4]、[15]、[16]、[17] | 自适应剪枝、稀疏‑密集子空间聚类、权重可分离度评价、可微分深度聚类、随机游走在超图中的着陆概率 |
| **生成模型与 GAN 训练技巧** | [11]、[12]、[21]、[22] | Discrepancy、 curriculum learning、Optimal Transport（OT）用于零样本学习、DR‑Policy‑Gradient |
| **跨域/迁移学习** | [7]、[9]、[20]、[24] | 冰流视频预测+对抗学习、在线 Bagging + Anytime Transfer、通用概率编程的拒绝采样、Rational Kernels（序列核） |
| **公平性、因果推断** | [23] | 路径特定反事实公平（PC‑Fairness）统一框架 |
| **集成/多模型组合** | [6]、[11]、[15] | Neuro‑SERKET（深度概率生成模型组合）、Ensemble GAN（EDGAN） |
| **应用驱动的机器学习** | [7]、[8]、[19] | 冰川动态、疟疾政策、无标注大规模图像分类 |

> **总体趋势**：2019 年底的 cs.LG 研究正向 **“隐私‑可解释‑跨域”** 三大轴心聚拢。文本隐私保护引入几何度量（dx‑privacy）并在超曲面上实现噪声扰动；模型压缩与结构可解释性通过自适应剪枝、权重正交性、稀疏‑密集相结合的聚类方法得到系统性提升；最优传输（OT）与信息瓶颈（IB）被不断迁移到 **GAN 训练、零样本识别、深度聚类** 等场景，显示出信息论工具的跨任务通用性。

---

## 2️⃣ 代表性工作细分  

### 2.1 隐私保护与文本分析  
| 论文 | 核心贡献 | 方法特点 | 实验/数据 |
|------|----------|----------|-----------|
| **[2] Privacy- and Utility-Preserving Textual Analysis via Calibrated Multivariate Perturbations** | 首次在 **dx‑privacy**（位置的 geo‑indistinguishability 推广）框架下，对 **词向量** 施加多变量噪声，实现可量化的隐私-效用平衡。 | - 在高维 **word‑embedding** 空间（GloVe、fastText）加入符合 **dx‑privacy** 的噪声；<br>- 给出 **ε** 参数的理论隐私证明并通过**可辩解性**统计指导 ε 取值；<br>- 与两种基线模型对比，提供 **<2%** 的分类效用损失。 | 实验覆盖 3 种下游任务（情感分析、主题分类等），在 2 个基线模型上进行隐私审计。 |
| **[5] Leveraging Hierarchical Representations for Preserving Privacy and Utility in Text** | 将 **超曲面（Hyperbolic）空间** 的词表示用于**dx‑privacy**噪声分布，首次在非欧几里得空间实现文本隐私保护。 | - 证明在 **Hyperbolic** 空间可满足 **dx‑privacy**；<br>- 设计高维超曲面概率分布并给出采样算法；<br>- 噪声导致的语义“泛化”。 | 与欧氏基准比较，隐私保证提升 **>20×**；在作者身份辨识攻击和多个下游任务上显示效用几乎不受影响。 |

**共性**：两篇均围绕 **dx‑privacy**，但分别在 **欧氏词向量** 与 **超曲面层次表示** 上实现。**差异**在于噪声分布的构造及对高维几何的利用，后者在隐私上更为强劲（20 倍），在语义保留上表现相当。两篇均提供**理论隐私证明**并通过大规模嵌入实验验证**效用-隐私折中**。

---

### 2.2 弱监督 / 小样本学习  

| 论文 | 任务 | 关键思路 | 实验亮点 |
|------|------|----------|----------|
| **[1] Identification of Interaction Clusters Using a Semi‑supervised Hierarchical Clustering Method** | 基因调控网络（GRN）交互簇的发现 | - 引入 **在线富集工具** 作为弱标签；<br>- 对 **相关矩阵** 进行去卷积，构造 **SHC‑DC**（半监督层次聚类‑去卷积相关矩阵）。 | 在 **E. coli** 与两套 **Yeast** 基准网络上验证半监督效果；在 **睡眠研究** 中发现与 **细胞因子通路** 相关的模块。 |
| **[8] Policy Learning for Malaria Control** | 用强化学习制定五年抗疟政策 | - 面对仅 **20 条轨迹 / 100 次评估** 的极少样本，探索 **遗传算法、贝叶斯优化、序列切分 Q‑learning**；<br>- 与随机搜索基准对比。 | Q‑learning + sequence breaking 获 **KDD Cup 2019 第 7 名**。 |
| **[10] Towards Further Understanding of Sparse Filtering via Information Bottleneck** | 解释 **Sparse Filtering (SF)** 的学习动力 | - 将 **特征分布学习 (FDL)** 形式化为 **信息瓶颈 (IB)** 两目标（MI 与熵）优化问题；<br>- 使用 **信息平面** 观察 SF 动态。 | 在多个公开数据集上实验，提供初步经验验证，指出 SF 可能在 **压缩‑保持** 之间取得平衡。 |
| **[13] Mitigating Overfitting in Supervised Classification from Two Unlabeled Datasets** | **UU** 分类（仅两组未标记数据）防止过拟合 | - 观察到 **负经验风险** 伴随过拟合，提出 **风险校正函数** 包裹产生负值的项；<br>- 证明校正后风险估计 **一致**，给出 **误差上界**。 | 在合成与真实数据上显著提升分类准确率，且不再出现负风险。 |
| **[18] Learning from both experts and data** | 将专家先验与少量观测数据融合估计离散分布 | - 建立 **加权贝叶斯框架**，自动学习 **专家权重 vs 数据权重**；<br>- 理论证明该估计器在 **常数因子** 范围内优于单纯专家或单纯数据模型。 | 在合成实验及真实医学诊断数据集上验证效率提升。 |

**共性**：这些工作都聚焦 **信息缺乏**（数据稀缺、标签缺失）的问题，采用 **半监督/先验引导** 或 **风险校正** 的方式提升学习质量。  
**差异**：  
- 论文 1 侧重 **层次聚类** 与 **生物网络**；  
- 论文 8 使用 **强化学习** 的 **序列切分** 技巧；  
- 论文 10 与 **信息论** 结合，对 **无监督特征学习** 进行解释；  
- 论文 13 与 **经验风险** 直接关联，提供 **校正函数**；  
- 论文 18 引入 **专家‑数据加权的客观选择**，针对 **离散分布估计**。  

这些方法的共同价值在于提供 **可解释的理论保障**（一致性、误差界）并在 **真实稀缺数据** 场景下展现**实用性**。

---

### 2.3 高效/可解释模型结构  

| 论文 | 任务 | 创新点 | 实验/数据 |
|------|------|--------|-----------|
| **[3] Self‑Adaptive Network Pruning (SANP)** | CNN 计算预算下的自适应通道裁剪 | - 为每层加入 **Saliency‑and‑Pruning Module (SPM)**，学习 **通道重要度** 并在 **每个样本** 级别动态裁剪；<br>- 在给定总 FLOPs 预算下自动决定层级剪枝比例。 | 在 **2** 数据集（CIFAR‑10、ImageNet‑subset）和 **3** 主干网络（ResNet、MobileNet 等）上，剪枝率 + 精度均超前 **SOTA**。 |
| **[4] Sparse‑Dense Subspace Clustering (SDSC)** | 高维子空间聚类（大规模） | - 提出 **Iterative Maximum Correlation (IMC)** 生成稀疏亲和矩阵；<br>- 用 **Piecewise Correlation Estimation (PCE)** 对 IMC 产生的矩阵进行 **密化**；<br>- 将密化过程放入 **三阶段** 框架（Sparse → Dense → Spectral）。 | 在多种大规模数据集（Handwritten, Motion, COIL‑20）上显著提升聚类准确率且计算效率高。 |
| **[15] Boosting Network Weight Separability via Feed‑Backward Reconstruction** | 改进神经网络权重的线性独立性 | - 定义 **Weight Separability Metric**（基于半正交性与 Frobenius 距离）；<br>- 引入 **Feed‑Backward Reconstruction Loss**，直接在 **权重列向量** 间强制正交。 | 在 ImageNet、FaceBench 上显示 **分类/识别精度提升**，且对不同网络结构均适用。 |
| **[16] Differentiable Deep Clustering with Cluster Size Constraints** | 可微分深度聚类，加入簇大小约束 | - 将 **k‑means** 用 **Optimal Transport (OT)** 形式化并加 **熵正则**；<br>- 添加 **簇大小约束**，得到 **端到端可导** 的损失；<br>- 与 **Soft‑k‑means** 等最新方法对比。 | 在 MNIST、CIFAR‑10 上取得更高的 **无监督分类准确率**，且无需预训练。 |
| **[17] Landing Probabilities of Random Walks for Seed‑Set Expansion in Hypergraphs** | 超图社区扩张的种子集合扩散 | - 首次对 **超图随机游走的落点概率** 做 **Mean‑Field** 分析；<br>- 比较 **Clique‑Expansion** 与 **Tensor** 两种投影方式的性能；<br>- 提出 **Hybrid Expansion**：部分 Clique‑Expansion + 低复杂度 Tensor。 | 在合成随机超图模型上展示 **不同参数区间下** 的优劣互补。 |

**共性**：这些工作均致力于 **结构层面的可解释性或计算效率**：从 **通道重要性**、**权重正交**、**稀疏‑密集亲和** 到 **簇大小约束的 OT**，都提供了 **可量化的评价指标**（如 FLOPs、Weight Separability、Affinity Accuracy）并通过 **实验验证** 了 **实际提升**。  
**交叉点**：  
- **SDSC** 与 **DiffDeepClustering** 都围绕 **Affinity/距离矩阵的构造** 进行创新，只是前者聚焦 **稀疏‑密集**，后者则把 **OT 框架** 引入 **深度聚类**。  
- **SANP** 与 **Weight‑Separability** 均在 **网络内部** 引入 **可学习的正则/模块**，前者控制 **计算成本**，后者提升 **表示的线性独立性**，两者可在同一网络上互补使用。

---

### 2.4 生成模型与 GAN 训练技巧  

| 论文 | 目标 | 关键技术 | 结果亮点 |
|------|------|----------|----------|
| **[11] Learning GANs and Ensembles Using Discrepancy** | 用 **Discrepancy**（来源于领域适配）训练 GAN 与组合多GAN | - 将 **Discrepancy** 视为 GAN 的 **损失函数**（DGAN），捕获 **假设空间 + 损失** 信息；<br>- 提出 **Ensemble Discrepancy GAN (EDGAN)**，在已有 GAN 之间做 **加权组合**。 | 在 toy 数据和多种基准图像集上，DGAN 与 **AdaGAN** 相当，EDGAN 在 **生成质量、模式覆盖** 上显著领先。 |
| **[12] Image Difficulty Curriculum for Generative Adversarial Networks (CuGAN)** | 通过 **Curriculum Learning** 降低 GAN 训练难度 | - 使用 **Image Difficulty Predictor** 为每张真实图像打分；<br>- 三种 curriculum：① 按难度分批次；② **Discriminator Curriculum Loss** 加入难度权重；③ **Evolving Sampling Distribution**（从易到难渐变为均匀）。 | 在 **SNGAN** 与 **CycleGAN** 上均实现 **收敛更快、生成更逼真**：CIFAR‑like 图像骗过人类的比例从 **18.4% → 25.0%**，图像翻译中 Preference 为 **40.5% vs 19.8%**。 |
| **[21] Zero‑Shot Recognition via Optimal Transport** | **GZSL**（Seen/Unseen 类别均需识别） | - 用 **Conditional Generative Model** 将 **属性 → 特征** 进行合成；<br>- 在 **生成特征分布** 与 **真实特征分布** 之间求 **Optimal Transport**，最小化两者差异；<br>- 加入 **属性正则** 增强判别性。 | 在 **AWA2、CUB、SUN** 等标准 ZSL 数据集上，OT‑based 方法在 **Top‑1** 与 **H‑score** 上均超越现有 SOTA。 |
| **[22] From Importance Sampling to Doubly Robust Policy Gradient** | 将 **重要性采样（IS）** 与 **策略梯度（PG）** 统一 |
