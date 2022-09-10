# 2022-09-06 · cs.LG · Part 1/1

> 论文数：27 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑09‑06 cs.LG 每日研究动态报告**  
（共 27 篇论文，全文基于摘要撰写，未进行任何推断或增补）

---

## 一、热点方向概览

| 热点方向 | 关联论文（编号） | 主要关注点 |
|---|---|---|
| **时序预测 & 疫情建模** | ① | 使用 LSTM 对全球 COVID‑19 恢复病例进行长序列预测。 |
| **情感/生理信号分类** | ② | 基于 EEG 的情感状态分类，比较传统机器学习与表格学习（tabular learning）方式。 |
| **模型可解释性** | ③、23 | 用 Shapley 值解释钻井事故预测模型；提出 CDLEEDS 框架检测数据流中解释的时效性。 |
| **联邦学习与分布式优化** | ④ | 在二阶相似性假设下提出 SVRP 与 Catalyzed SVRP 两种高效通信算法。 |
| **数据集与标注技术** | ⑤、20 | 高精度 AR 标注的室内定位 BLE 数据集；基于粒子形状建模的时空心脏统计形状模型。 |
| **隐私保护与可删除学习** | ⑥、15 | 机器“失忆”（Machine Unlearning）概述；全局 $\epsilon$-差分隐私带来的多臂赌博（Bandit）难度分析并给出 AdaP‑UCB / AdaP‑KLUCB。 |
| **大模型部署/推理** | ⑧ | EnergonAI 系统实现 10‑100 B 参数 Transformer 的高效多卡并行。 |
| **高频细节生成** | ⑦ | 基于小波（Wavelet）损失的生成模型，专注于恢复高频空间‑时间细节。 |
| **超复数神经网络理论** | ⑨ | 将通用逼近定理从实数扩展到广义超复数（如四元数、tessarines）网络。 |
| **不平衡 PU 学习** | ⑩ | ImPULSeS：自监督预训练 + 去偏对比损失，专注于极度不平衡的正‑未标记学习场景。 |
| **图结构自适应聚类** | ⑪、12 | 动态图结构学习（动态 affinity matrix）与更一般的对称矩阵分解（含非负约束放宽）。 |
| **强化学习 / 多智能体** | ①⁴、18、14、25 | 采用多智能体 DRL 管理混合电动车能耗；Greedy‑GQ 的有限时间误差界；零阶动量方法在风险规避在线凸游戏中的表现。 |
| **生成模型统一视角** | ⑯ | 通过 GFlowNet 框架统一各类深度生成模型的训练与推理。 |
| **样本压缩与数据削减** | ⑰ | 基于几何同质聚类（GHCIDR / Merged‑GHCIDR）在 MNIST、CIFAR 等数据集上实现高精度压缩。 |
| **激活函数综述** | ⑱ | 对固定/自适应激活函数在分类、回归及物理感知学习中的表现进行系统评测。 |
| **符号知识与场景图** | ⑳ | 用可扩展符号正则化提升 Scene Graph Generation（SGG）模型的准确率。 |
| **行业应用案例** | ②²、22、24、26、27 | 保险理赔风险预测、CO₂ 地下渗漏重建、PDE 求解的卷积 PINN、以及人类学中的 ML 滥用警示等。 |

> **总体趋势**：2022 年 9 月的机器学习研究继续围绕 **隐私/可解释/高效部署** 这三大核心需求展开，同时出现 **跨学科数据模型**（医学、地球科学、汽车、考古）以及 **理论深化**（超复数逼近、有限时间收敛）等多元化发展。

---

## 二、代表性工作详解

### 1. 时序预测与公共健康  
**① Impact analysis of recovery cases due to COVID19 using LSTM deep learning model**  
- **任务**：预测 258 个地区的 COVID‑19 恢复人数。  
- **方法**：构建基于 **Long Short‑Term Memory (LSTM)** 的时间序列模型，输入包括经纬度、死亡数等 403 天的日度数据。  
- **创新点**：强调 LSTM 对时间序列特征的自动提取能力，针对全球层面的恢复趋势进行统一建模。  
- **实验**：在 258 区域、403 天的真实数据上进行训练与评估，展示了对恢复趋势的捕捉能力。

### 2. 生理信号情感识别  
**② Machine Learning For Classification Of Antithetical Emotional States**  
- **任务**：利用 EEG 信号对情感状态进行二分类。  
- **方法**：在公开 **DEAP** 数据集上对传统机器学习分类器（如 SVM、Random Forest）进行基准评测；同时提出一种 **tabular learning** 方案，借助轻量化深度结构提升性能，而不需构建庞大神经网络。  
- **贡献**：在数据稀缺且特征抽取困难的情况下，展示了轻量模型亦可达到“可比”状态‑‑‑为资源受限场景提供了可行路径。

### 3. 可解释机器学习  
**③ Making the black-box brighter: interpreting machine learning algorithm for forecasting drilling accidents**  
- **任务**：在油气钻井过程中预测事故与异常。  
- **方法**：对已有的 **Bag‑of‑features** 采样模型采用 **Shapley Additive Explanations (SHAP)** 进行局部解释；构建专门的解释模型，输出对特征的贡献度。  
- **结果**：解释模型在 70% 召回率下实现 15% 精度，优于随机基线和多头注意力网络；更符合钻井工程师的直觉。  

**23 Change Detection for Local Explainability in Evolving Data Streams**  
- **问题**：流式学习环境中，局部特征归因会随概念漂移失效。  
- **方案**：提出 **CDLEEDS** 框架，监测局部解释随时间变化的异常（local change detection），并在检测到漂移时提示重新计算归因。  
- **实验**：在合成及真实数据流上验证了对局部及全局概念漂移的高检出率，提升了在线解释的可靠性。

### 4. 联邦学习与通信效率  
**④ Faster federated optimization under second-order similarity**  
- **场景**：多客户端在通信受限下共同训练模型（联邦学习）。  
- **假设**：各客户端的本地目标函数在 **二阶相似性**（二阶梯度相似）下满足强凸性。  
- **算法**：  
  - **SVRP**：基于近似随机近端点（Stochastic Proximal Point）评估、客户端抽样、方差约减。  
  - **Catalyzed SVRP**：在 SVRP 上加入 **Catalyst** 加速框架，进一步降低通信轮数。  
- **理论贡献**：提供了对 **Stochastic Proximal Point Method (SPPM)** 的新分析，证明在二阶相似性足够强时通信复杂度优于普通分布式 SGD。  

### 5. 高精度定位数据集  
**⑤ An Indoor Localization Dataset and Data Collection Framework with High Precision Position Annotation**  
- **技术**：利用 **Augmented Reality (AR)** 标记系统对 BLE 信号进行亚厘米级位姿标注（误差 < 0.05 m）。  
- **流程**：摄像头捕获视频 → 标记识别 → 子集筛选与过滤 → 计算高精度姿态 → 同步记录 BLE 信号。  
- **价值**：为无线信号定位算法提供了可靠的 **ground truth**，可用于精度对比与新方法验证。

### 6. 机器“失忆”综述  
**⑥ A Survey of Machine Unlearning**  
- **核心**：系统梳理 **机器失忆**（Machine Unlearning）概念、场景、算法、评价指标与应用。  
- **贡献**：指出当前缺乏统一框架与公共资源，提供了 GitHub 资源库（awesome‑machine‑unlearning），并展望在隐私法规（GDPR）驱动下的研究热点。  

### 7. 高频细节生成  
**⑦ Wavelet-based Loss for High-frequency Interface Dynamics**  
- **任务**：在生成模型中保留高频细节（如物理表面粗糙度）。  
- **方法**：替换传统 **L1/L2** 损失为 **小波（Wavelet）** 损失，使网络在频域上直接惩罚高频误差。  
- **实验**：在合成波函数、2D/3D 弹塑材料模拟等任务上，展示了对空间‑时间高频细节的显著恢复能力。  

### 8. 大规模 Transformer 推理系统  
**⑧ EnergonAI: An Inference System for 10-100 Billion Parameter Transformer Models**  
- **难点**：10‑100 B 参数模型在单/多 GPU 上的 **延迟、吞吐、内存** 限制。  
- **系统架构**：**hierarchy‑controller**，在单控制器下调度子模型，在多控制器下实现 **tensor parallelism** 与 **pipeline parallelism**。  
- **创新技术**：  
  - **非阻塞管线并行**；  
  - **分布式冗余计算消除**；  
  - **对等内存池（peer memory pooling）**。  
- **性能**：相较于 FasterTransformer，Tensor Parallelism 延迟降低 37%，Pipeline 并行可扩展性提升 10%，单 GPU 可推理更大模型（通过异构内存扩容），性能下降有限。

### 9. 超复数网络的理论扩展  
**⑨ Extending the Universal Approximation Theorem for a Broad Class of Hypercomplex-Valued Neural Networks**  
- **理论**：对 **非退化超复数代数**（包括复数、四元数、tessarines）定义的网络，证明单隐层可任意逼近连续函数。  
- **意义**：为 **hypercomplex‑valued** 网络在信号处理、3D 旋转等领域提供理论支撑。

### 10. 不平衡正‑未标记学习  
**⑩ Robust and Efficient Imbalanced Positive‑Unlabeled Learning with Self‑supervision**  
- **问题**：真实 PU 场景常呈 **极度不平衡**（负例占多数），传统方法假设平衡数据。  
- **方案** **ImPULSeS**：  
  - **自监督预训练** 使用 **去偏对比损失（debaised contrastive loss）**；  
  - **重新加权 PU 损失** 结合先验估计。  
- **结果**：在多个数据集上误差率降低约 50%，对先验估计不敏感，甚至在跨数据集预训练时仍保持优势。  

### 11. 动态图结构的半监督聚类  
**⑪ Semi‑Supervised Clustering via Dynamic Graph Structure Learning**  
- **不足**：传统半监督图聚类使用 **静态 affinity matrix**，无法随学习过程自适应。  
- **提出**：**动态图结构学习**，在交替优化中同步更新低维嵌入和 affinity 矩阵；对差异化表示的点直接置零，以强化约束。  
- **实验**：在 8 组基准数据集上显著提升聚类指标（Acc、NMI）。  

### 12. 对称矩阵分解新框架  
**⑫ Rethinking Symmetric Matrix Factorization: A More General and Better Clustering Perspective**  
- **创新**：放宽 **非负约束**，引入正则项提升聚类效果；提出可兼容不同因子矩阵约束的通用框架。  

### 13. 主动推理（Active Inference）策略搜索  
**⑬ Efficient search of active inference policy spaces using k‑means**  
- **思路**：将每个政策映射到向量嵌入空间，先用 **k‑means** 选取代表点采样期待自由能（expected free energy），再在最佳代表点附近细致搜索。  
- **应用**：在图遍历任务中显著降低了暴力搜索的计算复杂度。  

### 14. 强化学习理论进展  
**⑭ Finite‑Time Error Bounds for Greedy‑GQ**  
- **算法**：Greedy‑GQ（两时间尺度、非凸目标）在 **线性函数逼近** 下的 **离线** 与 **马尔科夫** 环境中的收敛速率。  
- **结果**：在 i.i.d. 环境下误差 $O(1/\sqrt{T})$，在马尔科夫环境下 $O(\log T/\sqrt{T})$；提出 **nested‑loop** 变体，样本复杂度 $O(\log(1/\epsilon)\epsilon^{-2})$，与最优 SGD 相匹配。  

### 15. 差分隐私多臂赌博  
**⑮ When Privacy Meets Partial Information: A Refined Analysis of Differentially Private Bandits**  
- **分析**：在 **$\epsilon$‑global DP** 约束下，对 **随机** 与 **线性** 多臂赌博给出 **极小化 regret** 的上/下界。  
- **发现**：存在 **高隐私**（小 $\epsilon$）与 **低隐私**（大 $\epsilon$）两个硬度 regimes。  
- **算法**：基于 **Laplace 机制**、**自适应回合**、仅使用最近回合奖励的 **AdaP‑UCB** 与 **AdaP‑KLUCB**，后者在问题‑依赖下的 regret 与下界相差仅为常数因子。  

### 16. 生成模型统一视角  
**⑯ Unifying Generative Models with GFlowNets and Beyond**  
- **核心**：把 **GAN、VAE、Flow、Diffusion** 等生成框架映射到 **GFlowNet**（把采样视作决策过程的概率推理机器）上，展示它们在 **马尔可夫轨迹学习** 层面的等价性。  
- **贡献**：提供统一的训练/推理视角，并给出提升生成质量的实用经验（如采样策略、奖励设计）。  

### 17. 图像数据削减  
**⑰ Merged‑GHCIDR: Geometrical Approach to Reduce Image Data**  
- **动机**：大规模图像数据训练成本高。  
- **方法**：在 **同质聚类**（RHC）基础上加入 **几何分布权重** 与 **合并同标签聚类**，生成 **GHCIDR** 与 **Merged‑GHCIDR** 两个改进版。  
- **实验**：在 MNIST、Fashion‑MNIST、CIFAR‑10、Tiny‑Imagenet 四个数据集
