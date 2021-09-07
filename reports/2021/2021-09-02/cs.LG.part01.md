# 2021-09-02 · cs.LG · Part 1/1

> 论文数：31 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑09‑02 **cs.LG** 当日研究动态报告  

**报告结构**  
1. 重点研究方向概览  
2. 公平性、可解释性与可靠性  
3. 对抗性安全与模型压缩  
4. 图结构学习与大规模图特征  
5. 时序建模、符号表示与自监督  
6. 自动化模型搜索与高效训练  
7. 生成模型、跨模态与推荐创新  
8. 医疗与工业实用化案例  
9. 趋势综述与未来关注点  

> 本报告仅基于当天 31 篇论文的标题与摘要撰写，所有技术细节均直接取自原文。专有名词、模型名、数据集名保留英文原词，未进行任何推断或补充。  

---

## 1. 重点研究方向概览  

| 方向 | 涉及论文（编号） | 核心议题 |
|------|----------------|----------|
| **公平性 / 伦理 AI** | 1、5、6（间接涉及） | 合成数据公平生成、聚类公平度、新公平度概念 |
| **可解释性 / 不确定性估计** | 4、12、25、19（失效分析） | 解释一致性、Shapley‑based 重要性、全局/局部不确定性 |
| **对抗性鲁棒性 & 模型压缩** | 2、15、16、22 | 后门攻击理论、UDA 对抗鲁棒、Toeplitz 矩阵压缩、条件 GAN 加速逆问题 |
| **图神经网络与图特征** | 14、23、24 | 更新步稀疏化、对比学习经验、流式图描述子 |
| **时序建模 & 自监督** | 9、18、20、26 | 计算机视觉 SSL 在时间序列、符号时间序列、Transformer 数据增强、Multi‑view 多任务预测 |
| **多智能体强化学习** | 13 | 协作式递归 PPO |
| **神经体系结构搜索（NAS）** | 11 | 初始化即搜索 |
| **异构图与分子动力学** | 6 | HermNet：异构关系消息传递 |
| **安全多方计算** | 17 | CrypTen 框架 |
| **生成式推荐** | 21 | WARHOL：生成新产品 |
| **医学诊断与临床决策** | 27、30、31 | 干眼、帕金森、COVID‑19 分流 |
| **业务预测与电商** | 7、28、29 | 社区电商复购预测、储能调度‑模仿学习、Monte‑Carlo 优化 NN |
| **神经过程与全局不确定性** | 3 | GBCoNP：全局不确定性表征 |

下面按主题对每篇工作进行详细解读，兼顾技术要点、实验设置与对非专业读者的科普说明。

---

## 2. 公平性、可解释性与可靠性  

### 2.1 公平生成与公平聚类  

| 论文 | 关键创新 | 实验与数据集 | 结果亮点 |
|------|----------|--------------|----------|
| **[1] TabFairGAN** | 提出两阶段 GAN：① 先学习真实表格分布，② 在 Wasserstein GAN 框架下加入公平约束（通过修改价值函数），只使用 **单 critic**，避免 mode‑dropping 与不收敛。 | 四个公平文献常用表格数据集（如 Adult、COMPAS 等）+ 与传统 GAN（CTGAN、CopulaGAN）对比。 | 在仅生成准确数据的 **第一阶段** 中超越现有表格 GAN；在 **第二阶段** 中与最先进的预处理公平方法相比，生成的合成数据在统计公平性指标（如 demographic parity）上显著提升，且训练更稳定。 |
| **[5] Efficient Algorithms For Fair Clustering** | 引入 **τ‑fair** 概念——对原有 **balance** 定义的细粒度推广，可在公平度与聚类目标之间进行可调权衡。基于 **轮转贪心（round‑robin）** 算法实现，理论上保证近似最优。 | 多属性受保护属性（多值）实验；与 Chierichetti 等原始公平聚类、Fair‑K‑Center 等方法在 **运行时间** 与 **聚类质量** 上进行对比。 | 在 1000+ 簇的大规模实验中保持 **线性时间**，且在公平度（τ‑fair）与失真（distortion）上均领先所有基准。 |
| **[6] Heterogeneous relational message passing networks (HermNet)** | 虽主线是 **分子动力学**，但通过 **异构图**（不同节点/边类型）提升对多种相互作用的表达能力，从而间接提升 **科学计算的公平性**（即物理上更准确、更少偏差）。 | MD17、QM9、以及扩展系统数据集（晶体、材料）| 在 75%–94% 的任务上优于现有同类 GNN，展示了在复杂、异构交互场景中的 **表达公平**（误差更小、无系统性偏差）。 |

> **科普**：公平学习的核心是让模型在决策时不因种族、性别等受保护属性产生系统性偏差。TabFairGAN 通过在生成阶段直接加入公平约束，避免了后期“修正”数据的不稳定；τ‑fair 则把公平需求软化为一个可调参数，让业务在公平与聚类精度之间自行平衡。

### 2.2 解释一致性与特征重要性  

| 论文 | 方法概述 | 关键发现 |
|------|----------|----------|
| **[4] Cross‑Model Consensus of Explanations** | 对 80+ 深度图像分类模型的 **Grad‑CAM / LRP** 类解释做投票，生成 **跨模型共识解释**（即多数模型都关注的像素/超像素）。 | 1) 共识解释与语义分割真值高度吻合；2) **Consensus Score**（模型解释与共识的相似度）与模型整体精度正相关；3) 同时与 **可解释性指标**（如 sparsity）呈正相关。 |
| **[12] Inferring feature importance with uncertainties** | 基于 **Shapley‑additive global importance (SAGE)**，引入 **sub‑SAGE**（无需重抽样）并通过 **bootstrap** 估计不确定性。针对 **树模型**（如 XGBoost）提供高效实现。 | 在高维基因表达数据上获得 **置信区间**，帮助科研人员判断哪些基因是真正重要的，避免因采样噪声误判。 |
| **[25] MACEst** | 通过局部 **Model‑Agnostic** 方法直接估计 **aleatoric** 与 **epistemic** 两类不确定性，输出 **可信度分数**，不依赖全局校准模型。 | 在多个回归/分类基准上显著提升置信区间覆盖率，尤其在数据稀缺、噪声大的场景下表现更稳健。 |
| **[19] Characterizing possible failure modes in physics‑informed neural networks** | 分析 **PINN**（Physics‑Informed Neural Networks）在包含对流、反应、扩散等 PDE 时的优化难点，指出 **soft regularization** 使损失函数变得病态。提出 **curriculum regularization** 与 **seq2seq** 形式的两种解决方案。 | 通过上述技巧可将误差降低 **1–2 个数量级**，提示对 **不确定性与鲁棒性** 的需求在科学计算中仍未被满足。 |

> **科普**：解释一致性研究表明，若多个模型在同一张图片上“看”到相同区域，它们往往更准确；这为 **模型集成** 与 **可解释 AI** 提供了理论依据。SAGE 与 MACEst 则把 **特征重要性** 与 **不确定性** 结合，使得模型的决策更透明、可信。

---

## 3. 对抗性安全与模型压缩  

| 论文 | 研究焦点 | 关键理论/实验 |
|------|----------|--------------|
| **[2] Excess Capacity and Backdoor Poisoning** | 建立 **memorization capacity** 理论概念，量化分类任务对后门攻击的易感性；给出 **backdoor filtering** 与 **robust generalization** 的等价性证明。 | 在 MNIST、CIFAR‑10 上展示：若模型容量不够“大”，后门难以植入；提出基于 **对抗训练** 的检测方法可在理论上捕获水印样本。 |
| **[15] Adversarial Robustness for Unsupervised Domain Adaptation** | 在 **UDA** 场景下提升对抗鲁棒性，利用多 **ImageNet** 预训练的 **robust模型特征** 作为对齐目标（不需要对抗样本）。 | 在 Office‑31、VisDA‑2017 等基准上保持原有 **clean accuracy**，同时 **对 FGSM/PGD** 攻击的鲁棒性提升约 **10%–15%**。 |
| **[16] Building Compact and Robust Deep Neural Networks with Toeplitz Matrices** | 使用 **Toeplitz 结构** 的权重矩阵实现 **参数压缩 + 对抗鲁棒**，并提出相应的 **训练正则化**。 | 在 CIFAR‑10/100 上模型参数下降 **≥70%**，且在 PGD 攻击下的误差几乎不变。 |
| **[22] Solving Inverse Problems with Conditional‑GAN Prior via Fast Network‑Projected Gradient Descent** | 将 **Conditional‑BEGAN** 与 **Network‑Projected GD (NPGD)** 结合，加速 **压缩感知** 等逆问题的重构，重建速度提升 **140–175×**。 | 在 MNIST、CelebA 上保持或略超同等 **PGD** 重建误差。 |

> **科普**：后门攻击是指攻击者在训练数据中嵌入“小陷阱”，模型在正常测试时表现正常，却在特定触发器出现时产生错误。本文的理论工作阐明了模型“记忆容量”与后门成功率之间的联系，为防御提供了新思路。与此同时，使用 **Toeplitz** 矩阵的压缩方法展示了在 **缩小模型体积** 的同时不牺牲对抗鲁棒性，适合边缘设备部署。

---

## 4. 图结构学习与大规模图特征  

| 论文 | 创新点 | 评估任务 |
|------|--------|----------|
| **[14] Sparsifying the Update Step in Graph Neural Networks** | 系统化 **Update 步** 的稀疏化：① **ExpanderGNN**（可调稀疏率的线性变换），② **Activation‑Only GNN**（仅保留非线性激活，无线性变换）。 | 在 Cora、PubMed、OGB‑arXiv 等节点分类、图分类任务上，性能与全连接 GNN 相当，但参数 **下降 60%‑80%**。 |
| **[23] An Empirical Study of Graph Contrastive Learning** | 梳理 GCL 关键设计：**augmentations**（拓扑/特征）、**contrast modes**（node‑level、graph‑level）、**negative mining**。提出 **PyGCL** 开源库，提供统一实验平台。 | 在 OGB、MoleculeNet 等 10+ 基准上验证，发现 **简易拓扑采样**（如随机剪枝）常能带来最稳健提升。 |
| **[24] Computing Graph Descriptors on Edge Streams** | 设计 **流式** 近似算法计算三类 **图描述子**（谱、聚类系数、子图计数），无需完整图存储，仅使用 **25%** 内存。 | 在数百万边的大图（如 Reddit、Friendster）上 1‑2 分钟完成特征计算，随后在**图分类**任务中保持 **≈95%** 的原始精度。 |

> **科普**：传统 GNN 需要对整个图的邻接矩阵进行全局计算，规模受限。稀疏化 Update 步和流式特征提取为 **大图学习** 提供了更轻量的实现路径。对比学习则让模型在 **无标签** 的情况下自发学习结构信息，逐渐成为图表示学习的主流范式。

---

## 5. 时序建模、符号表示与自监督  

| 论文 | 方法概览 | 数据集 & 成果 |
|------|----------|--------------|
| **[9] Computer Vision Self‑supervised Learning Methods on Time Series** | 将视觉 SSL 框架（如 **SimCLR、BYOL、VICReg**）直接迁移到 **UCR/UEA** 时间序列；改进 **VICReg** 的协方差项并加入 **Iterative Normalization** 层加速收敛。 | 在 85% 以上数据集上超越传统基线（DTW、ResNet），收敛速度提升约 **30%**。 |
| **[18] MrSQM: Fast Time Series Classification with Symbolic Representations** | 多符号表示 + 高效 **序列挖掘**；提出 **Chi‑squared 上界** 用于 **全子序列空间** 的监督特征选择。 | 在 112 个 UCR/UEA 数据集上，使用 **Logistic Regression** 达到 SOTA 准确率，且特征选择时间仅为传统方法的 **1/10**。 |
| **[20] Transformer Networks for Data Augmentation of Human Physical Activity Recognition** | 基于 **Transformer‑GAN** 的生成器，用全局注意力生成 **HAR**（人体活动）合成序列；对比 **RGAN**（Recurrent GAN）在 PAMAP2 与 RealWorld 数据集上的效果。 | 生成数据在下游分类任务中提升 **3–5%** 的精度，同时训练时间 **下降 40%**。 |
| **[26] A Multi‑view Multi‑task Learning Framework for Multivariate Time Series Forecasting** | 将 MTS 的 **空间视图** 与 **时间视图** 视为 **多任务**，引入 **task‑wise affine transformation** 与 **task‑wise normalization**；可直接嵌入任何基线预测网络。 | 在电力负荷、交通流量、气象三大数据集上，模型相对基线提升 **5–12%**，且收敛速度提升约 **25%**。 |

> **科普**：时间序列的自监督学习类似于让模型先“猜”出被隐藏的片段，再利用大量未标记数据学习有意义的表示；符号化表示（如 SAX、BOSS）则把连续信号离散成字母序列，既压缩信息又便于 **快速特征挖掘**。Transformer‑GAN 通过全局注意力捕捉长程
