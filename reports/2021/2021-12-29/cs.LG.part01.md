# 2021-12-29 · cs.LG · Part 1/1

> 论文数：29 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑12‑29 cs.LG 研究动态报告**  
（共 29 篇论文，按主题梳理并逐篇概述核心贡献、方法要点、实验场景与意义）

---

## Ⅰ. 本日热点主题概览  

| 主题 | 代表性论文 | 研究动机 | 关键创新点 | 应用/实验 |
|------|------------|----------|------------|-----------|
| **联邦学习 & 元学习在稀缺/跨域数据上的突破** | 2 *Federated Learning for Cross‑block Oil‑water Layer Identification*；3 *Feature‑context driven Federated Meta‑Learning for Rare Disease Prediction* | 传统 AI 受限于数据孤岛、分布不均（石油勘探、罕见疾病） | • 动态加权融合 + F1‑score 重加权（论文 2）<br>• 注意力‑驱动元学习 + 动态客户端挑选（论文 3） | 实际油田测井数据、真实医院病例；均显著提升准确率（最高 +13.28%） |
| **隐私保护机器学习的新路径** | 7 *DP‑FP: Differentially Private Forward Propagation for Large Models*；11 *Differentially‑Private Clustering of Easy Instances* | DP‑SGD 在大模型上导致性能大幅下降、内存膨胀 | • 前向传播阶段裁剪+噪声（DP‑FP），消除梯度偏差<br>• 将非私有聚类直接用于“易”实例，再私密合并（论文 11） | 在 RoBERTa‑large、图像聚类等任务上，DP‑FP 只损失 ≤1% 相比非私有模型；DP‑聚类在分离良好的高斯混合上样本复杂度更低 |
| **图神经网络（GNN）结构与训练的新范式** | 10 *Deformable Graph Convolutional Networks*；15 *GPS: A Policy‑driven Sampling Approach for Graph Representation Learning*；16 *Designing the Topology of Graph Neural Networks: A Novel Feature Fusion Perspective*；23 *Deep Graph Clustering via Dual Correlation Reduction* | GNN 在长程依赖、异质图、过平滑、采样效率等方面仍受限 | • 学习节点位置信息并在潜在空间可变形卷积（Deformable GCN）<br>• 基于自适应策略的采样决定邻居权重（GPS）<br>• 通过特征融合视角统一拓扑设计，利用 NAS 搜索最优融合方式（F²GNN）<br>• 双层相关性约束防止表示坍塌，实现自监督聚类（DCRN） | 在六类异质图、机器翻译、节点分类等任务上均取得 SOTA 或显著提升，验证了对长程依赖、异构邻居及采样质量的有效处理 |
| **Transformer 与 Hawkes 过程的深度建模** | 12 *Temporal Attention Augmented Transformer Hawkes Process*；13 *Bayesian Neural Hawkes Process for Event Uncertainty Prediction*；14 *Universal Transformer Hawkes Process with Adaptive Recursive Iteration* | 传统 RNN‑based Hawkes 受梯度爆炸/消失、时间信息利用不足限制 | • 在注意力中直接加入时间编码（TAA‑THP）<br>• 引入贝叶斯推断实现预测不确定性（BNHP）<br>• 融合递归层与卷积‑Feed‑Forward，实现更强局部感知（UTHP） | 在合成和真实事件序列（如社交媒体、地震记录）上均提升对事件类型、时间预测的对数似然与精度，且 BNHP 提供可解释的置信区间 |
| **大模型稀疏化与专家混合（Mixture‑of‑Experts, MoE）** | 6 *EvoMoE: An Evolutional Mixture‑of‑Experts Training Framework via Dense‑To‑Sparse Gate* | 现有 MoE 采用固定稀疏门，导致专家未成熟、训练不稳 | • 先单专家预训练 → 多专家分叉 → 动态稀疏门从密到稀（DTS‑Gate），实现专家与门的解耦训练 | 在 RoBERTa、GPT、Transformer‑MT 等基准上超越 Switch、BASE、StableMoE，显著提升收敛速率与最终性能 |
| **对抗样本的类感知可转移性** | 1 *Closer Look at the Transferability of Adversarial Examples: How They Fool Different Models Differently* | 早期研究只关注 **能否** 转移，忽视 **转移到哪个错误类别** | 将转移划分为“同一错误类”(same mistake) 与“不同错误类”(different mistake)，并用 **非稳健特征** 解释差异 | 实验证明不同模型对同一 AE 的非稳健特征利用方式不同，是导致类差异转移的根本原因 |
| **在线学习的自适应与无尺度（Scale‑Free）理论** | 4 *Adaptivity and Non‑stationarity: Problem‑dependent Dynamic Regret for Online Convex Optimization*；18 *Isotuning With Applications To Scale‑Free Online Learning*；19 *Universal Online Learning with Bounded Loss: Reduction to Binary Classification* | 环境非平稳、损失规模差异大，传统 regret 只能保证最坏情况 | • 动态 regret 用 **梯度变化、累计损失** 替代时间 T（论文 4）<br>• **Isotuning** 统一自适应学习率、在线校正、空更新，实现快速、无先验的尺度自由算法（论文 18）<br>• 将所有有界损失的在线学习归约到二分类，构造性提供最近邻实现（论文 19） | 在光滑损失、易分数据等情形下显著缩小 regret，上述理论框架可直接迁移到多种在线任务 |
| **公平性、可解释性与可解释聚类** | 8 *EiFFFeL: Enforcing Fairness in Forests by Flipping Leaves*；20 *Shallow decision trees for explainable k‑means clustering*；27 *An Efficient and Accurate Rough Set for Feature Selection, Classification and Knowledge Representation* | 社会敏感场景需要 **公平** 与 **可解释** 的模型，但往往牺牲性能 | • 通过叶子节点标签翻转实现树森林的群体公平（EiFFFeL）<br>• 兼顾叶深度与 k‑means 代价的浅树聚类算法，提供理论近似界限（论文 20）<br>• 采用相对重要度的 **粗糙概念树** 同时实现特征选择、分类与知识表达（论文 27） | 实验表明在不显著降低准确率的前提下，公平度提升 10%+；浅树聚类得到更易解释的分割；粗糙集框架在多个公开基准上优于七种主流特征选择方法 |
| **时间序列异常检测与不规则采样特征工程** | 9 *Monte Carlo EM for Deep Time Series Anomaly Detection*；25 *AutoFITS: Automatic Feature Engineering for Irregular Time Series* | 传统时序模型假设训练数据异常稀少，且忽略观测时间本身的信号 | • 引入隐变量 **异常指示器** 并用 Monte Carlo EM 同步学习预测与异常位点（论文 9）<br>• 自动化特征工程聚焦 “观察时间” 信息，提升对间歇性序列的预测能力（论文 25） | 在多个合成及真实数据集上，两种方法均显著提升异常检测召回率和预测 RMSE |
| **其他值得关注的独立工作** | 2、3、5、13、14、17、21、22、24、26、28、29 | 包括：变分学习用于 Inverted Beta‑Liouville 混合模型（5）；UAV 基站高度优化（17）；基于记忆的 Episodic Control（21）；相关性转移下的可解耦表示学习（22）；基于采样的高效大规模聚类（24）；主动学习驱动的科学实验设计（26）；短期负荷预测综述（28）；变分密度峰聚类（VDPC，29） | 这些工作分别在 **统计推断、遥感/通信、强化学习、表征学习、大规模聚类、实验设计、能源预测** 等细分方向提供了新方法或系统性评估 |

---

## Ⅱ. 主题深度剖析与代表性工作

### 1. 联邦学习 & 元学习在跨域/稀缺数据上的创新

| 论文 | 方法核心 | 关键技术 | 实验亮点 |
|------|----------|----------|----------|
| **2** *Cross‑block Oil‑water Layer Identification* | **Dynamic‑fusion Federated Learning**：在多块地质区块间进行模型聚合 | • **动态加权融合**（根据每块块的表现加权）<br>• **基于 F1‑score 的重加权** 解决长尾类别不平衡<br>• **地质知识掩码注意力** 增强特征提取 | 在油田实际测井数据与公开 3W 数据集上，F1 提升 7%‑12%，显著超越传统单块模型 |
| **3** *Feature‑context driven Federated Meta‑Learning for Rare Disease Prediction* | **ATML**：注意力驱动的元学习 + **动态权重客户端挑选** | • 通过训练效果自动调节任务注意力<br>• 动态挑选高精度本地模型参与聚合 | 用 5‑shot 稀有疾病数据（仅 5 例）实现 **13.28%** 平均提升，收敛速度提升 2× |

> **趋势**：联邦学习正从“统一全局模型”向“针对异构数据的自适应融合”转变，注意力/元学习机制成为提升稀缺任务性能的关键。

### 2. 隐私保护：从梯度到前向传播，再到聚类

| 论文 | 创新点 | 何以提升效率/精度 |
|------|--------|-------------------|
| **7** *DP‑FP* | 将 **噪声注入前向传播的表示**，而非梯度；**微批采样** 实现 **DP‑amplification** | ① 无梯度偏差，噪声随模型规模线性增长；② 内存占用仅与前向激活有关，解决 DP‑SGD 的显存瓶颈；③ 在 RoBERTa‑large 四任务上比最新 DP‑SGD 提升 3.8% |
| **11** *Differentially‑Private Clustering of Easy Instances* | **框架**：先用非私有聚类处理“易”实例，再用 DP‑合并 | 在高斯混合、k‑means 等分离良好的数据上，样本复杂度比传统 DP‑k‑means 好 30%‑50% |

> **趋势**：从“在训练全程加噪”向“只在特定阶段加噪、利用数据结构”迁移，使得大模型或大规模聚类在保持强隐私的同时仍然可用。

### 3. 图神经网络：从结构到采样再到自监督聚类

1. **结构创新** – *Deformable GCN*（10）通过学习节点的 **位置嵌入** 与 **变形向量**，在隐空间实现可变形卷积，显著缓解 **异质图（heterophily）** 与 **长距依赖**；在六个异构图上比标准 GCN 提升 4‑12%。
2. **采样策略** – *GPS*（15）提出 **Policy‑driven Sampling**：每层邻居挑选依据自适应相关性评分，直接影响消息聚合与图读出；在多项图分类基准上提升 3‑8%。
3. **拓扑设计** – *F²GNN*（16）从 **特征融合** 视角统一 **层叠** 与 **多聚合** 两大拓扑，借助 **神经架构搜索 (NAS)** 发现不同层次的特征选择/融合策略；实验在 8 大数据集上显著削弱 **过平滑** 现象。
4. **自监督聚类** – *DCRN*（23）使用 **双层相关性约束**（跨视图样本 & 跨视图特征）逼近单位矩阵，防止 **表示坍塌**；加入 **传播正则** 解决 GCN 过平滑；在 6 大图聚类基准中达 SOTA。

> **趋势**：GNN 正在从“更深更宽”转向 **结构自适应 + 采样智能 + 自监督约束**，以兼顾 **表达能力**、**计算效率** 与 **鲁棒性**。

### 4. Transformer‑Hawkes 系列：把 **时间** 融入 **自注意力**

| 论文 | 主要改进 | 结果 |
|------|----------|------|
| **12** *TAA‑THP* | 在 **点乘注意力** 中加入 **Temporal Encoding**，让时间间隔直接参与注意力权重计算 | 在 8 个合成/真实数据集上 Log‑Likelihood 提升 5‑10%，事件类型/时间预测误差下降 12% |
| **13** *BNHP* | 采用 **贝叶斯推断** 为 Hawkes 过程提供 **不确定性量化**，并扩展至 **时空** 预测 | 同时输出时间与空间置信区间，实验表明置信区间覆盖率提升至 93%（基准 85%） |
| **14** *UTHP* | **递归层** 与 **自注意力** 双重机制 + **CNN** 在 FFN 中增强局部感知 | 在多个异步序列数据上整体性能比标准 Transformer‑Hawkes 提升 3‑7% |

> **趋势**：在异步事件序列建模中，**时间信息的显式编码** 与 **递归/卷积的混合** 成为提升模型表达力的新方向。

### 5. 大模型稀疏化：EvoMoE 与 Dense‑to‑Sparse Gate

*EvoMoE*（6）通过 **两阶段进化**：

1. **专家多样化**：单专家预训练 → 参数扰动生成多专家；
2. **Gate‑Sparsify**：使用 **DTS‑Gate** 从全连接（dense）逐步稀疏到 **Top‑k**，并动态决定激活专家数。

实验在 **RoBERTa‑masked LM**、**GPT‑LM**、**Transformer‑MT** 上均取得 **+1.2% – 2.5%** 的 BLEU/Perplexity 改善，且收敛 step 减少约 **30%**。

> **趋势**：从“一次性随机初始化+固定稀疏门”向 **“渐进式、可适应的稀疏化”** 演进，使得 **专家成熟度** 与 **门的稳定性** 成为收
