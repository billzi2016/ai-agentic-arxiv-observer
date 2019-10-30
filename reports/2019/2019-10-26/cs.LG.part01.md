# 2019-10-26 · cs.LG · Part 1/1

> 论文数：15 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2019‑10‑26 cs.LG 研究动态报告**  
（共计 15 篇论文）

---

## 一、热点方向概览  

| 序号 | 主题 | 主要涉及的技术/模型 | 目标任务 |
|------|------|-------------------|----------|
| **模型压缩 & 稀疏化** | ①、⑨ | CCI‑Sparsity、Variational Student、稀疏正则、知识蒸馏 | 在保持或几乎不损失精度的前提下降低模型参数、加快推理 |
| **生成模型的公平性、鲁棒性与训练稳定性** | ④、⑦ | Weak‑supervision+GAN、Consistency Regularization、CR‑GAN | 消除数据偏见、提升GAN训练的稳定性、降低生成图像的 FID |
| **深度高斯过程 & 不确定性推断** | ② | Implicit Posterior Variational Inference (IPVI) | 提供无偏、计算高效的 DGP 后验估计 |
| **张量低秩恢复与新型张量秩** | ③、⑤ | PREMA/B‑PREMA、Tensor Q‑rank、VMTQN、MOTQN | 多视角聚合数据的细粒度还原、复杂张量的压缩与补全 |
| **医学成像的混合学习框架** | ⑥ | SUPER（Supervised‑Unsupervised）框架、PWLS‑ULTRA | 低剂量 CT（LDCT）图像快速、精确重建 |
| **图神经网络中的不确定性与偏差** | ⑪、⑫ | Isomorphism bias 分析、Bayesian GCN (BGCN) + 非参数图学习 | 纠正图数据集的评估偏差、在图结构不确定时提升稳健性 |
| **强化学习的表示、示教与安全** | ⑬、⑭、⑮ | 全局/局部状态表征、ZPD 教学策略、Convergent Policy Optimization (CPO) | 提升 RTS 游戏、Atari、控制任务的学习效率与安全性 |
| **对抗样本检测** | ⑩ | Chordal distance、广义 Schur 分解、正则化逻辑回归 | 环境声分类模型的对抗防御 |

> **共性**：多数工作聚焦 **“高效/安全/公平”** 三大需求——在保持模型性能的前提下，降低计算成本、提升鲁棒性或纠正数据偏差。  
> **技术趋势**：  
> 1. **稀疏结构 + 训练约束**（CCI‑Sparsity、Variational Student）正逐步取代传统的粗粒度剪枝。  
> 2. **对抗训练/一致性正则** 在生成模型中被证实可显著提升 FID 并降低训练不稳定性。  
> 3. **多视图张量融合**（PREMA）与 **可学习张量秩**（Tensor Q‑rank）为高维稀疏恢复提供了更灵活的数据依赖建模方式。  
> 4. **弱监督与小样本** 的思路（Fair Generative Modeling、SUPER）为资源受限场景（医学成像、稀缺标签）开辟新路。  
> 5. **图结构不确定性** 与 **数据集偏差**（Isomorphism bias、BGCN）正受到社区更多关注，推动更可靠的图学习基准。

---

## 二、代表性工作详述  

### 1. 模型压缩与稀疏化  

#### (1) **Cross‑Channel Intragroup Sparsity Neural Network**  
- **核心贡献**：提出 **CCI‑Sparsity**（跨通道组内稀疏）结构。该结构在同一组（filter）内部允许跨通道的细粒度稀疏，但保留了组级别的规则性，从而兼具 **Fine‑grained pruning** 的高压缩率和 **Coarse‑grained pruning** 的硬件友好性。  
- **训练方法**：设计了专门的约束优化算法，使网络在满足 CCI‑Sparsity 的前提下仍能高效收敛。  
- **实验结果**：在具备未来硬件加速器（能够识别跨通道稀疏）的假设下，推理速度提升显著，且相比已有剪枝方法（如结构化剪枝、深度可分离卷积）精度下降更小。  

#### (2) **Variational Student: Learning Compact and Sparser Networks in Knowledge Distillation Framework**  
- **核心贡献**：将 **Variational Inference (VI)** 与 **Knowledge Distillation (KD)** 结合，生成 **Variational Student**：在教师网络的软标签指导下，通过优化变分后验实现 **稀疏化**（基于变分参数）并采用 **Block Sparse Regularizer** 强化块稀疏。  
- **优势**：不需要对教师网络再训练；在 LeNet（MLP）和 VGG（CNN）上分别实现 **64×** 与 **213×** 的内存压缩，同时在低数据量 regimes 中仍优于现有 Bayesian 方法。  
- **实验细节**：通过对比标准 KD、Lottery Ticket、Sparse Variational Bayes 等基线，验证了在相同教师网络下，Variational Student 在压缩率与准确率之间获得更优的平衡。  

**共性对比**：两篇工作均关注 **在不显著牺牲精度的前提下实现模型压缩**，但方法路径不同：① 通过 **结构化稀疏约束**（硬件友好）实现；② 通过 **后验稀疏推断 + 蒸馏** 达到更高压缩率且无需教师网络再训练。两者的实验均表明，在未来硬件或特定部署场景中，有极大实用价值。

---

### 2. 生成模型的公平性与训练稳定性  

#### (1) **Fair Generative Modeling via Weak Supervision**  
- **问题**：无监督生成模型难以发现并纠正潜在的 **种族、性别** 等人口统计偏差，因为偏差往往是隐式且缺少标注。  
- **方法**：利用一个 **小规模、未标注的参考数据集** 作为弱监督信号。通过 **density‑ratio estimation** 检测偏差，然后在 GAN 训练中引入该比率，引导生成器在 **数据效率**（利用偏置数据 + 参考数据）和 **公平性**（生成分布接近参考分布）之间取得平衡。  
- **实验**：在若干图像生成基准上（包括 CelebA、LSUN），相较于普通 GAN、WGAN‑GP，偏差下降 **平均 34.6%**，且图像质量保持可比。  

#### (2) **Consistency Regularization for Generative Adversarial Networks**  
- **问题**：GAN 训练不稳定且对正则化高度敏感，现有的正则（如梯度惩罚）计算成本大且与 **Spectral Normalization** 冲突。  
- **方法**：借鉴 **半监督学习** 中的 **Consistency Regularization**（CR），在 **判别器** 的输入端施加数据增强（旋转、翻转等），并在判别输出上加入 **一致性损失**，强制判别器对增强前后的样本保持相似响应。  
- **优势**：实现 **轻量正则**（几乎不增加显存），且可无缝与 **Spectral Normalization**、多种 GAN 结构、损失函数、优化器配合。  
- **实验结果**：在 CIFAR‑10、CelebA 上的 **FID** 超越所有已有正则方法；在 **条件 GAN**（ImageNet‑2012）上，将 FID 从 14.73 降至 11.48（CIFAR‑10）和从 8.73 降至 6.66（ImageNet），显示出显著的生成质量提升。  

**共性对比**：两篇均针对 **生成模型的质量/公平/鲁棒**，分别从 **数据层面（弱监督）** 与 **训练层面（一致性正则）** 入手。它们展示了在不大幅修改原有模型结构的情况下，通过 **少量额外信息或轻量正则** 就能实现显著的性能提升，提示未来的生成模型研究可更多考虑 **数据驱动的偏差校正** 与 **训练过程的稳定化手段**。

---

### 3. 深度高斯过程的无偏推断  

#### **Implicit Posterior Variational Inference for Deep Gaussian Processes**  
- **背景**：**Deep Gaussian Process (DGP)** 通过层叠 GP 获得强表达能力，但**精确后验推断** 不可行。已有 **确定性近似**（如层均值场）会导致 **偏置**，而 **随机近似**（如 MCMC、SGD‑VI）计算代价高。  
- **创新**：将 DGP 推断视为 **两玩家博弈**（受 **GAN** 启发），构建 **Implicit Posterior Variational Inference (IPVI)** 框架。  
  - **生成器**：模拟 DGP 的潜在后验样本。  
  - **判别器**：区分生成的后验样本与真实后验（通过采样）。  
  - **Nash 均衡** → **无偏后验**。  
- **算法**：提出 **Best‑Response Dynamics** 用于在交替更新中寻找 Nash 均衡。  
- **实验**：在回归与分类基准上（UCI 数据集、航空航天时间序列），IPVI 的预测误差低于 **Variational DGP（VDGP）**、**SVI** 等最先进的近似方法，且训练时间仅略高于确定性方法，远低于 MCMC。  

**意义**：为 **层次贝叶斯深度模型** 提供了 **兼顾准确性与可计算性** 的新路径，开启了更多 **生成式对抗推断** 在非生成模型中的潜在应用。

---

### 4. 多视角张量恢复与数据依赖张量秩  

#### (1) **PREMA: Principled Tensor Data Recovery from Multiple Aggregated Views**  
- **任务**：从 **多个不同维度聚合**（时间、空间、业务属性等）的粗粒度视图中 **恢复细粒度张量**，场景包括零售销售、犯罪统计、气象监测等。  
- **方法**：  
  - 采用 **低秩张量分解 (CP / Tucker)** 将多个视图统一到同一潜在低秩空间。  
  - 引入 **视图融合约束** 与 **聚合矩阵的可学习参数**，在缺失/部分观测、双重聚合甚至 **盲聚合**（未知聚合模式）情形下仍可恢复。  
  - **B‑PREMA** 是盲聚合的变体，通过交替优化聚合模式与低秩因子实现。  
- **实验**：在真实数据集上实现 **RMSE**、**MAE** 显著优于传统逆向聚合方法（如基于线性回归的解聚、单视图分解），并对 **噪声鲁棒性** 有良好表现。  

#### (2) **Tensor Q‑Rank: New Data Dependent Definition of Tensor Rank**  
- **动机**：传统 **Tensor Nuclear Norm (TNN)** 基于 **t‑SVD**，对第三维的平滑性有强假设，导致在 **非平滑、低采样** 场景下表现不佳。  
- **核心概念**：引入 **可学习正交矩阵 Q**，对原始张量进行 **旋转**，使其在 **Q‑变换空间** 中呈现更显著的 **低秩结构**——即 **tensor Q‑rank**。  
- **两种实现**：  
  - **VMTQN**（Variance Maximization Tensor Q‑Nuclear norm）：通过 **方差最大化** 选取 Q，使奇异值分布更集中，核函数的核范数更小。  
  - **MOTQN**（Manifold Optimization Tensor Q‑Nuclear norm）：将 Q 视作 **流形上的点**，直接在 **Stiefel manifold** 上最小化核范数。  
- **应用**：针对 **tensor completion**（缺失条目填补）任务，在 **低采样率**（<10%）的真实数据（视频、医学成像）上显著提升恢复 PSNR／SSIM，优于基于 **TNN、t‑SVD、TRPCA** 等方法。  

**共性对比**：两篇都聚焦 **张量低秩建模**，但 **PREMA** 强调 **多视图融合** 与 **聚合逆向**，而 **Tensor Q‑Rank** 则通过 **可学习的旋转矩阵** 直接改造张量的秩定义，以适应 **复杂、稀疏** 的数据分布。二者共同体现了 **数据依赖的低秩建模** 正在从固定数学假设向 **可学习、可适配** 的方向演进。

---

### 5. 医学成像的混合监督框架  

#### **SUPER Learning: A Supervised‑Unsupervised Framework for Low‑Dose CT Image Reconstruction**  
- **背景**：低剂量 CT（LDCT）图像质量受噪声影响显著。现有 **监督** 方法依赖大量配对高剂量/低剂量图像，**无监督/模型驱动** 方法虽省数据但收敛慢。  
- **框架**：**SUPER** 将 **深度监督网络** 与 **基于 PWLS‑ULTRA 的自适应迭代重建** 交替融合：  
  - 每一层首先使用 **监督学习的 CNN** 产生初步重建；  
  - 随后进入 **无监督的迭代模块**（包含图像自适应聚类、稀疏变换学习），对网络输出进行细化。  
- **训练策略**：采用 **贪心层层学习**，每层仅需要前层的输出作为输入，减轻整体训练难度。  
- **实验**：在公开的 LDCT 数据集（NIH AAPM）上，SUPER 在 **PSNR/SSIM** 上超过单独的监督网络约 **2.5 dB**，且所需迭代次数仅为传统 PWLS‑ULTRA 的 **1/4**，证明了 **高效与高质量的兼得**。  

**意义**：展示了 **监督‑无监督混合** 在医学成像中的实际价值，为资源受限的临床场景提供了 **低剂量、低成本** 的可行方案。

---

### 6. 图神经网络的偏差与不确定性  

#### (1) **Understanding Isomorphism Bias in Graph Data Sets**  
- **发现**：在 54 个常用图分类数据集上，**同构重复实例** 导致模型通过记忆训练集的特定图结构而获得 **虚高的准确率**（即 **isomorphism bias**）。  
- **后果**：对比 **Graph Kernels** 与 **Graph Neural Networks (GNNs)** 时，实验结果难以反映真实的泛化能力。  
- **建议**：  
  - 在划分训练/测试集时 **去同构**；  
  - 引入 **cross‑validation** 时确保同构图不跨 fold；  
  - 公开 **去同构后的新版数据集**，供后续研究使用。  

#### (2) **Bayesian Graph Convolutional Neural Networks Using Non‑Parametric Graph Learning**  
- **动机**：传统 GCNN 假设图结构已知且确定，难以捕捉 **结构不确定性**。  
- **方法**：在 **BGCN** 框架中，采用 **非参数图生成模型**（基于 Dirichlet‑Process 族）将 **节点特征 + 标签** 作为生成图的条件，使得 **后验推断** 同时学习 **图结构** 与 **GCNN 权重**。  
- **优势**：在 **节点分类** 基准（Cora、Citeseer、PubMed）上，BGCN 与 **参数化 BGCN**、**标准 GCN** 持平或略优，且对 **噪声边** 更具鲁棒性。  

**共性**：两篇都强调 **图学习的评价公平性** 与 **结构不确定性**。前者提供了数据层面的警示（
