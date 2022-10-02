# 2022-09-28 · cs.LG · Part 1/1

> 论文数：51 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑09‑28 cs.LG 每日研究动态报告  

**数据来源**：当日 arXiv cs.LG 类别共 51 篇论文（标题 + 摘要）。  
**编写原则**：全部依据摘要原文，未出现的内容不作推断；专有名词、模型、数据集、算法等均保留英文原形；面向非专业读者的科普解释与高信息密度兼备。  

---

## Ⅰ. 本日热点研究方向概览  

| 序号 | 方向 | 涉及论文（题目） | 关键技术/概念 |
|------|------|------------------|--------------|
| 1 | **可逆神经网络 / 正规化流 (Normalizing Flow)** | ButterflyFlow: Building Invertible Layers with Butterfly Matrices | **Butterfly 矩阵**、可逆线性层、密度估计 |
| 2 | **模型压缩与对抗鲁棒性** | Attacking Compressed Vision Transformers；Exploring the Relationship between Architecture and Adversarially Robust Generalization | Vision Transformer、模型压缩、对抗样本转移、Weight Sparsity |
| 3 | **低秩张量补全与交通时空数据恢复** | A Parameter‑free Nonconvex Low‑rank Tensor Completion Model for Spatiotemporal Traffic Data Recovery | **TC‑PFNC / RTC‑PFNC**、ADMM、Log‑based rank 松弛 |
| 4 | **通用梯度提升机 (GBM) 及信赖域方法** | TRBoost: A Generic Gradient Boosting Machine based on Trust‑region Method | Trust‑region、二阶信息无正定要求 |
| 5 | **联邦学习 (Federated Learning) 与非 IID、隐私** | FedVeca；Momentum Gradient Descent Federated Learning with Local Differential Privacy；Securing Federated Learning against Overwhelming Collusive Attackers | **FedVeca**（向量化平均、双向梯度）、动量 SGD + LDP、图‑理论防御（MST / k‑Densest） |
| 6 | **因果视角的少样本学习** | Revisiting Few‑Shot Learning from a Causal Perspective | 前门调整 (front‑door)、因果消除 |
| 7 | **标签分布学习与噪声建模** | Label Distribution Learning via Implicit Distribution Representation；Class‑Imbalanced Complementary‑Label Learning via Weighted Loss | 隐式分布、Gaussian 先验、加权 CLL |
| 8 | **自监督/对比学习在图结构中的新范式** | Graph Soft‑Contrastive Learning via Neighborhood Ranking；Efficient block contrastive learning via parameter‑free meta‑node approximation；Global Weighted Tensor Nuclear Norm for Tensor Robust PCA；Shape‑constrained Symbolic Regression with NSGA‑III | 邻域排名、软‑Contrast、Meta‑node、GWTRPCA、NSGA‑III |
| 9 | **强化学习中的安全、鲁棒与效率** | Online Policy Optimization for Robust MDP；Guiding Safe Exploration with Weakest Preconditions；SoftTreeMax: Policy Gradient with Tree Search；Disentangling Transfer in Continual Reinforcement Learning；A simple but strong baseline for online continual learning: Repeated Augmented Rehearsal | 鲁棒 MDP、最弱前置条件、树搜索‑Policy‑Gradient、Continual‑RL、重复增强回放 |
| 10 | **时间序列与预测** | Experimental study of time series forecasting methods for groundwater level prediction；Masked Multi‑Step Multivariate Time Series Forecasting with Future Information；Active Transfer Prototypical Network for Time‑Series Data；Online Subset Selection using α‑Core；Compositional Score Modeling for Simulation‑based Inference | 全局模型、Future‑Info Mask、ProtoNet‑AL、α‑Core、Score‑based SBI |
| 11 | **解释性、可解释机器学习** | Variance Tolerance Factors For Interpreting ALL Neural Networks；L2XGNN: Learning to Explain Graph Neural Networks；Explainable classification of astronomical uncertain time series；Sparrow 对话体系统的规则‑强化学习 | VTF、Rashomon 集、子图解释、天文不确定序列 |
| 12 | **安全关键系统的认证与防护** | Toward Certification of Machine‑Learning Systems for Low Criticality Airborne Applications；On the Robustness of Random Forest Against Untargeted Data Poisoning：An Ensemble‑Based Approach | 低危航空系统认证、随机森林防中毒 |
| 13 | **多模态、数据集贡献** | VREN: Volleyball Rally Dataset with Expression Notation Language；Towards Multimodal Prediction of Spontaneous Humour：A Novel Dataset and First Results；B2B Advertising: Joint Dynamic Scoring of Account and Users；Passau‑SFCH 数据集（幽默） | 运动赛事实体语言、幽默多模态、企业广告动态打分 |
| 14 | **新型算子学习 & 计算几何** | Minimax Optimal Kernel Operator Learning via Multilevel Training；GeONet: a neural operator for learning the Wasserstein geodesic；Breaking Time Invariance: Assorted‑Time Normalization for RNNs | Hilbert‑Schmidt 操作学习、OT geodesic、时间多尺度归一化 |
| 15 | **医学/生物信息学应用** | Identifying Differential Equations to predict Blood Glucose using Sparse Identification of Nonlinear Systems；Machine Beats Machine: Machine Learning Models to Defend Against Adversarial Attacks（医学影像防御示例） | SINDy‑血糖预测、双层防御模型 |
| 16 | **其他值得关注的创新** | Pareto Actor‑Critic for Equilibrium Selection in Multi‑Agent Reinforcement Learning；TRBoost 以外的信赖域 GBM；Multiple‑scale Graph Signature for Persistence Diagrams；Masked Multi‑Step；Least‑Square‑Based Robust MDP 等等。 | 多主体均衡、持久同调、模块化对抗防御、模型压缩对鲁棒性影响 |

> **总体趋势**  
> 1. **鲁棒/安全**：从对抗攻击、数据中毒、防御到安全强化学习、航空系统认证，安全与可靠性成为跨模态、跨任务的统一议题。  
> 2. **隐私与联邦学习**：在非 IID、通信成本、局部差分隐私、以及大规模协同攻击下的防御，均呈现出更细粒度的“向量化”“图‑理论”方法。  
> 3. **因果与解释**：少样本学习、标签分布学习、神经网络解释均借助因果推断、方差容忍因子等形式化工具，提高模型对噪声与偏差的免疫力。  
> 4. **自监督与对比学习向图结构迁移**：从硬负样本抽样转向“软‑对比”“Meta‑node”近似以及多目标进化（NSGA‑III），兼顾效率与多目标约束。  
> 5. **数据集与任务扩展**：体育、幽默、航空调度、血糖动力学、天文不确定序列等新领域数据集的发布，驱动跨学科模型创新。  

---

## Ⅱ. 代表性工作详述  

### 1. **ButterflyFlow：基于 Butterfly 矩阵的可逆层**  
- **核心贡献**：提出 **ButterflyLayer** 这一新型可逆线性层，理论上可表达置换、周期性等复杂线性结构；实现了 **低内存、低计算成本** 的可逆变换。  
- **方法特点**：使用 **Butterfly 矩阵**（常用于快速傅里叶变换的稀疏结构）进行参数化；通过专门的逆向求解算法保持 Jacobian 可追踪。  
- **实验场景**：在 MNIST、CIFAR‑10、ImageNet‑32x32 等自然图像数据上取得与 SOTA 正常化流相当的密度估计分数；在 **银河图像** 与 **MIMIC‑III 病人队列** 等结构化数据上显著提升 log‑likelihood。  
- **意义**：证明了在 **真实世界数据中常见的线性周期/置换结构** 能通过 Butterfly 层高效捕获，为 Normalizing Flow 的层设计提供了新思路。

### 2. **Attacking Compressed Vision Transformers**  
- **核心贡献**：系统评估 **3 种最新的 Vision Transformer (ViT) 压缩技术**（如剪枝、量化、低秩分解）在 **对抗样本转移** 方面的脆弱性。  
- **实验设计**：在 ImageNet‑1K 等大规模视觉基准上，生成对抗样本并在 **压缩前后** 的 ViT 模型之间测量成功率；分析 **压缩比、感受野、注意力图** 对攻击可传递性的影响。  
- **发现**：压缩往往 **削弱模型的鲁棒性**，尤其是剪枝后对抗样本更易在不同压缩模型之间转移；提示在 **边缘部署** 时对安全防护需求不容忽视。  

### 3. **TC‑PFNC 与 RTC‑PFNC：参数‑免费非凸张量补全**  
- **核心贡献**：提出 **log‑based 松弛项** 来近似张量代数秩，实现 **无超参数** 的低秩张量补全；进一步扩展为 **鲁棒版本 RTC‑PFNC**，显式建模异常值（outlier）。  
- **求解方法**：基于 **ADMM** 交替方向乘子法，分别更新低秩张量、稀疏异常项以及拉格朗日乘子。  
- **实验**：在四个真实交通数据集（含缺失、腐蚀）上对比了多种 SOTA 方法，TC‑PFNC/RTC‑PFNC 在 **恢复误差** 与 **异常检测准确率** 上均领先。  
- **创新点**：完全摆脱手工调参的限制，适用于 **大规模实时交通监控系统**。

### 4. **TRBoost：信赖域梯度提升机**  
- **核心贡献**：在每次提升迭代中构造 **受限二次模型**（trust‑region），用信赖域算法求解得到新基学习器，**不需要 Hessian 必为正定**，从而兼顾 **一阶通用性** 与 **二阶收敛速度**。  
- **理论分析**：给出 **收敛性证明**，证明在任意损失函数下均能得到与 Newton‑Boost 相近的收敛速率。  
- **实验**：在回归、二分类、多分类等多种公开数据集上，TRBoost 与 **XGBoost / LightGBM** 相比保持相近甚至更好的验证误差，同时在 **非凸损失**（如自定义鲁棒损失）上展现优势。  

### 5. **FedVeca：联邦向量化平均**  
- **核心思路**：每个本地梯度被表示为 **双向向量**（步长 = 本地更新次数，方向 = 正/负），全局模型目标与这些向量关联。  
- **关键技术**：  
  1. 依据 **步长‑方向 关系** 对本地向量做 **加权平均**，缓解不同客户端更新次数导致的梯度偏差。  
  2. 通过 **上界分析** 推导每轮通信的 **步长上限**，并在服务器‑客户端之间 **自适应调节**。  
- **实验**：在 FEMNIST、CIFAR‑10、语言模型等非 IID 场景中，与 FedAvg、FedProx 等基线相比，FedVeca 在 **收敛速度** 与 **最终精度** 均有提升。  

### 6. **因果视角的 Few‑Shot Learning**  
- **理论贡献**：将 **Metric‑based Few‑Shot**（如 Matching Networks、CLIP‑Adapter）解释为 **前门调整（front‑door adjustment）**，从因果图角度说明它们能够削弱 **虚假相关** 的影响。  
- **方法创新**：在此因果框架上额外加入（1）**关系多样性正则**，（2）**表示多样性奖励**，得到两种 **因果‑增强的度量学习** 方法。  
- **实验**：在 Mini‑ImageNet、Tiered‑ImageNet、CUB 等常用 few‑shot 基准上，所提因果方法在 **5‑way‑1‑shot**、**5‑way‑5‑shot** 场景下均取得 **2%‑4%** 的准确率提升。  

### 7. **Label Distribution Learning via Implicit Distribution Representation**  
- **问题**：手工标注或标签增强生成的 **标签分布** 存在噪声、uncertainty。  
- **解决方案**：使用 **深度隐式表示学习** 构造 **Gaussian‑先验约束的标签分布矩阵**，每行对应单标签的分布估计。随后通过 **自注意力** 将每行转化为标准标签分布。  
- **优势**：先验 Gaussian 抑制噪声，对抗 **标签不确定性**，实验在 **人物情感、图像标签** 多任务上提升了 **1‑3%** 的指标。  

### 8. **Graph Soft‑Contrastive Learning via Neighborhood Ranking (GSCL)**  
- **核心问题**：传统 GCL 依赖 **硬负样本抽样**（绝对相似/不相似），在图结构上难以保证视图有效性。  
- **创新点**：引入 **邻域排序 (neighborhood ranking)** 概念，利用 **节点在图中距离的递减相似性**，提出 **pairwise / listwise gated‑InfoNCE** 损失，避免对“绝对相似”进行刻画。  
- **效率提升**：通过 **邻域采样** 将节点邻域指数膨胀的计算成本控制在可接受范围。  
- **实验**：在 11 个公开图数据集（8 同质、3 异质）上，对比 20 种 SOTA GCL 方法，GSCL 在 **节点分类** 与 **图分类** 上取得 **平均 2‑4%** 的提升。  

### 9. **Efficient Block Contrastive Learning via Parameter‑free Meta‑node Approximation (PamC)**  
- **问题**：图对比学习的 **负样本二次复杂度** 限制了规模。  
- **技巧**：将 **负样本集合** 从节点层面提升到 **簇（meta‑node）层面**，利用 **软聚类分配** 形成 **cluster‑pair** 近似，计算代价从 **O(N²)** 降至 **O(C²)**（C 为簇
