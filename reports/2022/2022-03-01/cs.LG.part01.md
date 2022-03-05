# 2022-03-01 · cs.LG · Part 1/1

> 论文数：34 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑03‑01 cs.LG 研究动态报告  
（共 34 篇论文，全部基于摘要撰写，未进行任何捏造）

---

## 一、热点方向概览  

| 序号 | 方向（关键词） | 涉及论文（序号） |
|------|----------------|-------------------|
| 1 | **分布回归与几何度量** | 1 |
| 2 | **部分 AUC（pAUC）优化 + 分布鲁棒优化（DRO）** | 2 |
| 3 | **深度网络可控修复 / 回归控制** | 3 |
| 4 | **Out‑of‑Distribution（OOD）检测**（层自适应、评价协议） | 4、13 |
| 5 | **图神经网络（GNN）+ 位置编码 / 可扩展架构** | 5、28、18 |
| 6 | **医学图像分割不确定性分类** | 6 |
| 7 | **信息论视角下的学习复杂度** | 7 |
| 8 | **基于领域理论的鲁棒性分析** | 8 |
| 9 | **情感/精神疾病自动检测（视觉特征）** | 9 |
|10 | **可解释性 + 脆弱群体公平性** |10 |
|11 | **差分隐私 + 网络结构改进** |11 |
|12 | **IID 表征学习 & OOD 泛化（生物医药）** |12 |
|13 | **强化学习抽象理论** |14 |
|14 | **0/1 损失的核支持向量机** |15 |
|15 | **人本机器学习（HCML）实践框架** |16 |
|16 | **模型逆向 / 反演攻击利用对手先验** |17 |
|17 | **多目标潜空间优化‑分子生成** |22 |
|18 | **强化学习中的表示泛化** |23 |
|19 | **全局‑局部正则化（基于 Wasserstein‑DRO）** |24 |
|20 | **深度贝叶斯线性回归：随机特征 vs 学习特征** |25 |
|21 | **具身‑符号双层概念表征** |26 |
|22 | **低维嵌入数据的副作用分析** |27 |
|23 | **医学风险预测（脑卒中）** |20 |
|24 | **空间场预测的扩展线性协同模型** |21 |
|25 | **无变分的自动编码器（DAE）生成模型** |29 |
|26 | **零样本文化传输学习** |30 |
|27 | **Boosting 与 GBM 在图像/序列上的新插件** |31 |
|28 | **混合神经‑主题模型（侧信息）** |32 |
|29 | **临床模型随时间漂移的再现研究** |33 |
|30 | **双重视角解释 DNN（DLGN）** |34 |

可以看到 **鲁棒性 / OOD 检测**、**可解释/公平**、**图神经网络可扩展性**、**深度学习理论（信息论、领域理论、样本复杂度）** 以及 **机器学习在医学/生物领域的应用** 是当日最活跃的几个研究前沿。

---

## 二、代表性工作细分

### 1. 分布回归与几何度量  
**[1] “Performance of Distribution Regression with Doubling Measure under the seek of Closest Point”**  
- **核心贡献**：针对分布回归（即输入为概率分布，输出为标量/向量）构建了“**doubling measure > 1**” 的几何理论。  
- **方法要点**：先分析具有该度量的分布的几何性质，进而提出一种自适应寻找最近分布的算法，并基于这些最近邻分布完成回归。  
- **实验/理论**：提供了方法的精度上界，并给出理论证明，未报告具体数据集。

### 2. 部分 AUC（pAUC）优化 + DRO  
**[2] “When AUC meets DRO: Optimizing Partial AUC for Deep Learning with Non-Convex Convergence Guarantee”**  
- **核心贡献**：把 **Distributionally Robust Optimization (DRO)** 融入 pAUC 的 surrogate 目标，解决了传统 pAUC 目标不平滑、难以优化的问题。  
- **两种 DRO 形式**  
  1. **基于 CVaR（Conditional‑Value‑At‑Risk）**——得到精确但非光滑的 pAUC 估计。  
  2. **基于 KL‑正则化**——得到光滑的软估计。  
- **算法**：针对单向（只对正例）和双向（对正负例）pAUC，各设计了两套梯度基算法并证明了 **非凸收敛**。  
- **实验**：在多个公开数据集上验证了对深度模型的 pAUC 提升（具体数据未列出）。

### 3. 深度网络可控修复  
**[3] “NeuRecover: Regression‑Controlled Repair of Deep Neural Networks with Training History”**  
- **核心挑战**：传统“重新训练”常导致 **回归**（已正确处理的样本出现错误）。  
- **创新点**：利用 **训练历史**（每个参数在不同 epoch 的梯度/损失信息）判断哪些 **“责任参数”** 必须更改，哪些应保持不变，从而在局部进行 **参数级别的有目的修复**。  
- **实现**：工具 **NeuRecover**，在 3 个公开数据集上与已有方法对比，**回归率**常降至原来的 **1/4‑1/10**，在严格的修复需求下回归率低于 **2%**。  

### 4. OOD 检测的层自适应与评估随机性  
**[4] “Layer Adaptive Deep Neural Networks for Out‑of‑distribution Detection”**  
- **问题**：传统 OOD 检测只利用 **最后一层** 表征，忽视中间层语义。  
- **方案**：在多个 **中间层** 同时训练 **One‑Class SVM** 检测器，并通过 **层自适应策略** 为每个 OOD 样本挑选最合适的层。  
- **优势**：无需 OOD 样本，兼容任意已有 DNN；在三种网络上对多种 OOD 复杂度表现出 **显著优势**（实验数据未给出）。  

**[13] “Addressing Randomness in Evaluation Protocols for Out‑of‑Distribution Detection”**  
- **问题**：常用的 OOD 评估（如 open‑set simulation）只取 **5 次随机划分**，但 DNN 性能受随机因素影响大。  
- **贡献**：把评估过程视为 **随机过程**，提出 **Monte‑Carlo** 方式对 OOD 方法进行多次抽样，得到更可靠的期望性能估计。  

### 5. 图神经网络 (GNN) 与位置编码 / 可扩展架构  
**[5] “Equivariant and Stable Positional Encoding for More Powerful Graph Neural Networks”**  
- **痛点**：传统 GNN 在 **节点集合任务**（如 link/motif 预测）上表现差，现有随机/距离特征收敛慢、复杂度高。  
- **提出** **PEG（Positional Encoding Graph）层**：  
  - 将 **原始节点特征** 与 **位置特征** 分别独立更新。  
  - 对原始特征保持 **置换等变性**，对位置特征保持 **O(p)（正交群）等变性**（p 为位置特征维度）。  
- **实验**：在 8 个真实网络的 link prediction 上，展示出更好的 **泛化** 与 **可扩展性**。  

**[28] “PaSca: a Graph Neural Architecture Search System under the Scalable Paradigm”**  
- **动机**：现有可扩展 GNN 研究多聚焦单一设计，缺少 **系统化的搜索空间**。  
- **方法**：  
  - **SGAP（Scalable Graph Neural Architecture Paradigm）**：对消息传递机制进行解构，得到能够 **线性‑时间** 处理的大规模图的基本构件。  
  - 构建 **150k** 设计的 **搜索空间**。  
  - 采用 **多目标（准确率 vs 训练速度）** 优化的 **自动搜索引擎**。  
- **结果**：在十个基准上，发现的 **PasCa‑V3** 在大型工业数据集上比最新的 **JK‑Net** 提升 **0.4%** 准确率，同时实现 **最高 28.3×** 的训练加速。  

**[18] “Attention‑based Contextual Multi‑View Graph Convolutional Networks for Short‑term Population Prediction”**  
- **任务**：城市短期人口预测，需捕获 **时空依赖 + 城市环境（铁路、POI）**。  
- **技术**：  
  - 多视图图构建：分别基于不同城市环境信息（如铁路网、兴趣点）生成图。  
  - **GCN** 在每个视图上进行空间特征提取。  
  - **注意力模块** 融合视图并考虑 **天气、星期等上下文**。  
- **实验**：在移动手机收集的人口统计数据上显著优于基线，并通过注意力权重可视化解释了模型对不同环境信息的依赖。  

### 6. 医学图像分割不确定性分类  
**[6] “Uncertainty categories in medical image segmentation: a study of source‑related diversity”**  
- **目标**：比较 **epistemic**（模型）与 **aleatoric**（数据）不确定性来源在 **大小** 与 **空间分布** 上的差异。  
- **方法**：使用 **test‑time dropout**（估计 epistemic）和 **test‑time augmentation**（估计 aleatoric）在 **BraTS**（脑肿瘤分割）数据集上进行实验。  
- **发现**：两类不确定性在 **幅值** 与 **空间模式** 上均表现出 **显著差异**，说明它们提供了互补信息，建议在实际医学决策中同时考虑。  

### 7. 信息论框架下的深度学习样本复杂度  
**[7] “An Information‑Theoretic Framework for Supervised Learning”**  
- **新框架**：以 **信息论**（Regret、样本复杂度）为核心，避免传统理论在 **深层网络** 中出现的指数依赖。  
- **步骤**：  
  1. 用 **标量估计** 与 **线性回归** 进行直观示例。  
  2. 推导 **ReLU 网络**（特定权重先验）在 **宽度无关、深度线性** 的样本复杂度上界。  
  3. 该先验使得高维潜在表示在 **高概率** 下可被 **低维近似**。  
- **实验**：在随机单隐藏层网络上验证理论预测。  

### 8. 基于领域理论的鲁棒性分析  
**[8] “A Domain‑Theoretic Framework for Robustness Analysis of Neural Networks”**  
- **核心**：使用 **Edalat 的 L‑导数**（等价于 **Clarke 广义梯度**）在 **域理论** 中构建 **全局** 与 **局部** 鲁棒性分析。  
- **成果**：  
  - 给出 **全局鲁棒性**（对整个输入空间的最坏情况）分析方法。  
  - 通过 **L‑导数** 实现 **攻击不可知的局部鲁棒**（不依赖特定对抗样本）。  
  - 实现 **Lipschitz 常数** 验证算法，基于 **任意精度区间算术**，在 **可微网络** 与 **ReLU 一般位置网络** 上均有 **完整性证明**。  

### 9. 自动抑郁检测（视觉特征）  
**[9] “Automatic Depression Detection via Learning and Fusing Features from Visual Cues”**  
- **任务**：从长视频序列中检测抑郁症（**DAIC_WOZ** 数据集）。  
- **模型**：  
  - **Temporal Dilated Convolutional Network (TDCN)**：堆叠 **Dilated Convolution Blocks** 捕获长程时间依赖。  
  - **Feature‑Wise Attention (FWA)**：对不同 TDCN 输出的特征通道加权融合。  
- **结果**：在仅使用视觉特征的基线中取得 **state‑of‑the‑art** 表现，证明了 **时序膨胀卷积 + 注意力融合** 的有效性。  

### 10. 可解释性与脆弱群体公平性  
**[10] “Explainability for identification of vulnerable groups in machine learning models”**  
- **问题**：传统公平性关注 **受保护群体**（如种族、性别），但 **脆弱群体**（情境依赖）往往被忽视，且缺乏 **是否被模型识别** 的可解释手段。  
- **提出**：使用 **XAI（可解释人工智能）** 方法（如特征重要性、局部解释）来 **分析模型是否在识别脆弱性**，并讨论了 **情境依赖性**、**伦理风险** 与 **评估框架**。  

### 11. 差分隐私 + 残差网络结构改进  
**[11] “Differentially private
