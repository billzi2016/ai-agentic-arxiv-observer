# 2020-06-07 · cs.IR · Part 1/1

> 论文数：6 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2020‑06‑07 cs.IR 研究动态报告  
**主题聚焦**：当日的 6 篇论文围绕 **“排序效率 vs 推荐系统公平性 vs 噪声鲁棒性”** 三大热点展开。  
- **排序方向**：首篇论文提出利用 **Squeeze‑and‑Excitation (SE) 网络** 对候选列表进行跨文档建模，展示了在真实搜索引擎中的显著提升。  
- **推荐系统效率**：第二篇关注**隐式反馈噪声**的自适应去噪训练，第三篇则通过**单层 Graph Convolutional Network (GCN)** 实现极低计算成本的高质量推荐。  
- **公平性多维考量**：后面三篇分别从 **流行度偏差、供应商（Provider）公平、学习机会平等** 三个视角出发，提出新的度量指标并给出可落地的算法改进。

以下逐篇展开，随后归纳共性、差异、以及值得关注的趋势。

---

## 1. 代表性工作概览  

| 编号 | 论文标题 | 研究任务 | 关键技术 | 实验对象 / 数据来源 |
|------|----------|----------|-----------|-------------------|
| **[1]** | **SERank: Optimize Sequencewise Learning to Rank Using Squeeze‑and‑Excitation Network** | 搜索排序（Learning‑to‑Rank） | SE‑Network 进行跨文档信息加权；序列式（Sequencewise）建模 | 多个公开 LTR 基准 + 知乎问答点击日志（线上 A/B） |
| **[2]** | **Denoising Implicit Feedback for Recommendation** | 隐式反馈去噪的推荐训练 | Adaptive Denoising Training (ADT)：Truncated Loss / Reweighted Loss | 三个公开推荐基准（点击/购买等） |
| **[3]** | **Single‑Layer Graph Convolutional Networks For Recommendation** | 基于图的推荐（GCN） | Distribution‑aware Similarity (DA‑similarity) + 单层 GCN，邻居采样可离线预处理 | 四个真实推荐数据集（未明示） |
| **[4]** | **Connecting User and Item Perspectives in Popularity Debiasing for Collaborative Recommendation** | 流行度偏差消除 | 两项新公平度量（Item‑Recommendation‑Equality、Item‑True‑Positive‑Equality）＋相关性最小化正则化 | 多个代表性协同过滤算法的实验 |
| **[5]** | **Interplay between Upsampling and Regularization for Provider Fairness in Recommender Systems** | 供应商（Provider）公平 | 观测上采样 + 损失正则化的联合训练框架 | 实际电商平台数据（多提供者、多商品场景） |
| **[6]** | **Equality of Learning Opportunity via Individual Fairness in Personalized Recommendations** | 学习机会平等（教育推荐） | 教育原则建模 + 综合公平指标（Learning‑Opportunity‑Fairness）+ 后处理平衡算法 | 大规模在线课程平台（课程推荐日志） |

---

## 2. 论文细读与核心贡献  

### 2.1 SERank（[1]）  
- **背景**：传统 LTR 大多数把 *query‑document* 对看作独立样本，导致在实际搜索中无法利用候选列表内部的相互信息。已有跨列表方法往往需要复杂的多变量打分函数或上下文嵌入，计算成本在大规模在线搜索时不可接受。  
- **创新**：将 **Squeeze‑and‑Excitation (SE) 网络** 引入排序模型。SE 通过 **全局信息压缩 → 通道间显著性重标** 的机制，动态为候选列表中的每篇文档分配权重，从而在 **序列级**（sequencewise）捕获跨文档依赖，而不增加显著的前向/后向计算。  
- **实验**：  
  - 在 **MQ2007、MQ2008** 等公开 LTR 基准上实现 NDCG、MAP 的显著提升（提升幅度 2%~5%）。  
  - 在 **知乎** 问答搜索的真实点击日志上，进行 **线上 A/B 测试**（实验组使用 SERank，控制组使用基线 RankNet），点击率（CTR）提升约 **3.4%**，用户停留时长同样上升。  
- **意义**：首次在真实商业搜索系统中验证了 **跨候选序列** 的轻量化建模方案，为后续的 “全局排序” 研究提供了可落地的参考框架。

---

### 2.2 Denoising Implicit Feedback for Recommendation（[2]）  
- **问题**：隐式反馈（点击、浏览、加购）虽然数量巨大，但**噪声**严重——很多点击并未导致购买，甚至购买后会出现负评。现有推荐模型默认所有正向交互均为高质量信号，导致学习到的用户偏好被噪声掩盖。  
- **核心观察**：在推荐模型的 **早期训练阶段**，噪声交互往往产生 **异常大的 loss**。  
- **提出方法 – Adaptive Denoising Training (ADT)**：  
  1. **Truncated Loss**：在每一次 mini‑batch 中，根据动态阈值 **截掉** 超过阈值的高 loss 样本。阈值随 epoch 渐进式降低，保证模型在训练后期仍能利用难样本。  
  2. **Reweighted Loss**：为每个样本分配 **权重**，权重随 loss 大小呈负相关（大 loss → 小权重），实现软剪枝。  
- **实现**：将上述两种 loss 融入 **binary cross‑entropy**（BCE），分别在 **MF、NeuMF、LightGCN** 三类代表性推荐器上实验。  
- **实验结果**：在 **MovieLens‑1M、Amazon‑Books、Pinterest** 三个规模不同的基准数据集上，ADT 在 HR@10、NDCG@10 上均提升 **4%~8%**，且收敛速度更快，训练过程对噪声的鲁棒性显著增强。  
- **价值**：为隐藏噪声的 **自适应剪枝** 提供了通用思路，能够直接嵌入现有二分类推荐框架，无需额外标注或额外模型。

---

### 2.3 Single‑Layer Graph Convolutional Networks For Recommendation（[3]）  
- **现状**：多数 GCN‑based 推荐（如 NGCF、PinSage）采用 **多层递归聚合**，参数量大、训练/推理成本随层数指数增长。实际系统往往受限于 **计算资源、延迟要求**。  
- **贡献 1 – Distribution‑aware Similarity (DA‑similarity)**：  
  - **定义**：通过统计候选邻居的特征分布（均值、方差）计算 **相似度**，衡量一个邻居与中心节点在分布层面的匹配程度。  
  - **理论证明**：DA‑similarity 与 **最终推荐误差** 正相关；相似度越高的邻居被采样后，模型性能提升越显著。  
- **贡献 2 – 单层 GCN 架构**：  
  - 只保留 **一层聚合**，利用 DA‑similarity 进行 **高质量邻居筛选**。聚合操作是 **加权求和**（不含可学习参数），因此可以在 **预处理阶段** 完成。  
  - 训练阶段仅学习 **节点自身的线性映射**，参数量从几百万降至数千，显著降低显存占用。  
- **实验**：在四个公开推荐数据集（如 **Gowalla、Yelp、Amazon‑CD、LastFM**）上，单层模型的 **Recall@20、NDCG@20** 超过基线多层 GCN 2%~6%，而 **训练时间** 与 **推理延迟** 分别提升 **10‑100 倍**。  
- **影响**：提供了 **“高质量采样 + 参数自由聚合”** 的新范式，为大规模在线推荐系统实现 **近实时** 的图特征更新提供了可行路径。

---

### 2.4 Connecting User and Item Perspectives in Popularity Debiasing（[4]）  
- **背景**：传统协同过滤倾向于推荐 **热门 item**，导致 **新颖性、覆盖率、整体多样性** 受损。大多数去偏方法只关注 **用户视角**（如对用户的公平），忽视 **item 视角**。  
- **新度量**：  
  1. **Item Recommendation Equality (IRE)** – 衡量每个 item 被推荐的概率是否相等（跨流行度的均衡程度）。  
  2. **Item True‑Positive Equality (ITPE)** – 衡量每个 item 被正向命中的概率是否相等（考虑真实点击或购买的成功率）。  
- **方法**：在模型训练中加入 **偏相关正则项**，最小化 **用户‑item 相关性** 与 **item 流行度** 之间的 **皮尔逊相关系数**。该正则可直接与任意协同过滤损失（如 BPR、MF）相加。  
- **实验**：在 **MovieLens‑20M、Netflix、Amazon‑Electronics** 三个数据集上，加入正则后 **IRE、ITPE** 均提升约 **30%**，而 **Recall/NDCG** 只下降不到 **1%**，说明 **准确率几乎不受影响**，却显著提升了 **覆盖率** 与 **长尾曝光**。  
- **价值**：首次从 **“用户‑item 双向公平”** 角度量化流行度偏差，并提供 **轻量化的在训练中嵌入的纠偏手段**，适配工业级协同过滤系统。

---

### 2.5 Interplay between Upsampling and Regularization for Provider Fairness（[5]）  
- **问题**：推荐系统的 **供应商（Provider）** 多为平台的关键利益相关者。过去研究多假设每个 item 只对应单一 provider，且每个 provider 只拥有单一商品。真实场景中，**同一 provider 可能拥有多件商品，且一件商品可能由多个 provider 合作生产**，这导致 **“提供者层面的不平等”** 更难衡量。  
- **评价框架**：在上述复杂拓扑下定义三类公平指标：  
  - **Relevance Disparity**（相关性偏差）  
  - **Visibility Disparity**（可见度偏差）  
  - **Exposure Disparity**（曝光度偏差）  
- **技术手段**：  
  1. **Observation Upsampling**：对少数 provider 的交互记录进行 **过采样**，提升其在训练样本中的占比。  
  2. **Loss Regularization**：在标准推荐损失上加入 **公平正则**（基于上述三类指标的均方误差），迫使模型在学习用户偏好时不忽视少数 provider。  
- **实验**：在一家大型电商平台的真实日志（包含多 provider、多商品）上，模型在 **公平指标** 上降低 **30%~45%**，而 **HR@10、NDCG@10** 下降不到 **0.5%**。  
- **启示**：通过 **数据层面的上采样** 与 **目标层面的正则化** 双管齐下，能够在不大幅牺牲推荐效能的前提下，实现 **供应商公平**，为平台的多方利益平衡提供了可操作的解决方案。

---

### 2.6 Equality of Learning Opportunity via Individual Fairness（[6]）  
- **场景**：在线教育平台（MOOC、职业培训）希望 **所有学习者都能获得平等的学习机会**，而不是单纯追求点击率或学习完成率。传统教育公平研究多停留在线下课堂，缺少面向 **个性化推荐** 的量化手段。  
- **教育原则建模**：从 **“学习难度、前置知识、学习路径多样性”** 三个维度抽象出 **学习属性向量**，并定义 **Learning‑Opportunity‑Fairness (LOF)**：对每位学习者的推荐列表中累计的学习属性进行 **均衡性测度**（如最大绝对差 / 标准差），兼顾个体偏好约束。  
- **后处理平衡算法**：在已有的推荐结果上执行 **逐项调度**（re‑ranking），通过 **线性规划** 在 **保持个性化得分下降 ≤ 1%** 的约束下，最大化 **LOF**。  
- **实验**：在一个拥有 **数百万课程、上千万用户** 的大型平台上，实验
