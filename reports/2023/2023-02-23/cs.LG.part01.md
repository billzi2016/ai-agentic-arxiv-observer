# 2023-02-23 · cs.LG · Part 1/1

> 论文数：63 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑02‑23 cs.LG 研究动态报告  
（共 63 篇论文，涵盖 **特征/预算约束建模、OOD 检测、离线策略评估、增量与联邦学习、生成模型、时序与图网络、可靠性与公平性、理论分析等** 多个热点方向）

---

## 一、核心热点方向概览  

| 序号 | 研究主题 | 论文数量（≈） | 代表性工作 | 主要技术/方法 |
|------|----------|---------------|------------|--------------|
| 1 | **预算约束特征选择 / 大规模建模** | 2 | ① “A Deep Neural Network Based Approach to Building Budget‑Constrained Models for Big Data Analysis” ② “Data‑Free Diversity‑Based Ensemble Selection for One‑Shot Federated Learning in Machine Learning Model Market” | DNN 剪枝、弱神经元识别、特征预算约束；基于模型多样性的数据自由 ensemble 选择 |
| 2 | **Out‑of‑Distribution (OOD) / 目标域鲁棒** | 4 | VRA (Variational Rectified Activation) ②；Targeted Augmentations ⑭；Domain‑Generalisation via Adversarial Fourier Amplitude �31；Source‑Free Domain Adaptation Survey ⑩ | 变分激活、分段抑制/放大；有针对性的随机化增强；频谱幅值对抗生成；系统化 SFDA 分类 |
| 3 | **离线策略评估 & 连续学习** | 3 | Regression‑Assisted DR ③；Detachedly Learn a Classifier for Class‑Incremental Learning ④；Sequential Counterfactual Risk Minimization ⑥ | 辅助回归的双稳健估计、任务感知经验回放、序列化反事实风险最小化 |
| 4 | **联邦/分布式学习与模型市场** | 5 | FedIL ⑫；Personalized Decentralized FL with Knowledge Distillation �40；DeDES (Data‑Free Diversity‑Based Ensemble Selection) ⑥；Auto‑HeG (heterophilic GNN NAS) �61；MetaLDC (低维计算元学习) ⑧ | 增量伪标签、相似性蒸馏、数据自由 ensemble 选取、异质图结构搜索、低维计算快速适配 |
| 5 | **图神经网络·时序/动态图** | 4 | FTM (Frame‑level Timeline Modeling) ⑪；Semantic‑Fused Multi‑Granularity Transfer Learning (SFMGTL) ⑦；Grounding Graph Network Simulators ⑬；Dynamic‑Neighbor PSO for Latent Factor Analysis ⑬/⑭ | 帧级时间线、层次图聚类、四维信息融合、动态邻居粒子群 |
| 6 | **生成模型 / 逆向问题** | 5 | Physics‑Informed Fourier Networks for EPT (PIFON‑EPT) ⑱；Aligning Text‑to‑Image Models using Human Feedback ⑲；Physics‑Informed Deep Learning for Transportation ⑲/⑳；PINNs tutorial ⑳；Uncertainty Injection for Robust Optimization ⑳ | 物理信息嵌入、奖励学习、时空守恒方程、噪声注入 |
| 7 | **理论分析 / 可解释性 / 可校准性** | 8 | Sharp Calibrated Gaussian Processes ⑯；The Geometry of Mixability ⑰；Phase Diagram of Early Training Dynamics ⑱；Online Strategic Classification ⑲；Fundamental Bounds on Online Strategic Classification ⑲；Auto‑HeG (异质图学习) ⑱；Explainability‑Agnostic Metrics ⑳；Auditing for Spatial Fairness ⑳ | 统计校准、混合可行性几何、梯度下降相位、策略学习误差界、空间公平检验 |
| 8 | **应用驱动的大规模实验** | 13 | ① 交通预测跨城市 (SFMGTL) ⑦； ② 日前负荷预测比较 (N‑BEATS 等) ⑳； ③ 金融危机预测 (Relevant Vector Machine) ⑳； ④ 多模态信息分解 (PID) ⑳； ⑤ 可靠性主动学习 ⑳； ⑥ 预训练模型在时间序列“一站式” ⑱； ⑦ 机器学习模型市场 (DeDES) ⑥； ⑧ 机器人/多代理概念学习 ⑲； ⑨ 机器人-强化学习 ABM 校准 ⑲； ⑩ 结构化动作空间多样化政策 DPO ⑲； ⑪ 公开的 ImageNet‑COOD 基准 ⑱ | 为每个方向提供完整的实验基准、数据集、代码链接，推动结果可重复性 |

> **趋势解读**  
> 1. **预算/计算资源感知**——从特征预算（论文 1）到模型规模调度（论文 28、63），研究正从纯性能追求转向 **“性能/资源双向优化”**。  
> 2. **跨域/无源适应**——大量工作聚焦 **“无源（source‑free）”** 或 **“目标域自适应”**（10、14、31），强调在隐私、数据稀缺环境下的模型迁移。  
> 3. **自监督+校准**——自监督被用于 **不确定性校准**（43、46）以及 **对抗鲁棒性**（27），显示 **“可靠性 = 可靠预测 + 可解释/可校准”** 成为主流需求。  
> 4. **小模型与边缘部署**——MetaLDC、Auto‑HeG、LightCTS 等工作把 **“轻量+高效”** 作为核心衡量标准，预示 **边缘 AI** 将是下一波热点。  
> 5. **理论与实践结合**：从 **混合性几何**（20）到 **非平稳带宽**（44）再到 **早期训练相位图**（48），理论工作提供了 **解释深度学习训练行为** 的新视角，为后续算法设计提供约束。

---

## 二、代表性工作深度剖析  

### 1. 预算约束特征选择（Paper 1）  
- **核心贡献**：提出基于 **Deep Neural Network（DNN）** 的特征重要性评估框架，先训练全特征 DNN，再检测 **“弱连接/弱神经元”** 并逐步剔除低贡献特征，使模型成本满足用户预设预算。  
- **方法要点**：利用梯度/激活阈值定位弱神经元，采用 **逐步特征削减** 与 **重新训练** 相结合的迭代流程。  
- **实验**：在多尺度大数据集上展示了 **“预算—精度”** 曲线的可调性，证明在固定预算下仍能保持可接受的预测精度。  

### 2. Variational Rectified Activation (VRA)（Paper 2）  
- **核心贡献**：通过 **变分推断** 发现 OOD 检测中 **仅压制高激活**（如 ReAct）并非最优，而是需要 **抑制异常低/高激活、放大中等激活**。  
- **技术实现**：设计 **分段线性函数**（piecewise functions）模拟这些操作，兼容任意网络结构及评分函数（如 MSP、ODIN）。  
- **实验**：在 CIFAR‑10/100、ImageNet 等标准 OOD 基准上，VRA 超越 ReAct、ODIN 等后置策略。  

### 3. Regression‑Assisted DR Off‑policy Evaluation（Paper 3）  
- **核心贡献**：在 **非平稳环境** 中复用历史日志数据而不产生大偏差；提出 **回归辅助双稳健（DR）估计器**，融合 **辅助回归信息** 与 **基准双稳健形式**。  
- **理论保障**：证明 **渐近无偏**，并给出 **一致的方差估计**，从而构造有效置信区间。  
- **实验**：在新闻推荐、广告投放等非平稳场景展示了 **估计误差显著降低**，且置信区间覆盖率接近目标 95%。  

### 4. Detachedly Learn a Classifier for Class‑Incremental Learning（Paper 4）  
- **核心贡献**：从 **概率分析** 出发指出经验回放（ER）在增量学习中会出现 **不必要的旧任务再学习**，导致 **知识退化** 与 **预测偏差**。  
- **新策略**：提出 **Task‑aware Experience Replay**，在损失函数中 **重新平衡** 旧任务权重并 **分离** 分类器权重，使旧任务的权重不更新。  
- **实验**：在 Split‑CIFAR‑100、Split‑MiniImageNet 等增量基准上，显著超过 EWC、DER++ 等最先进方法。  

### 5. DeDES – Data‑Free Diversity‑Based Ensemble Selection（Paper 5）  
- **核心贡献**：针对 **机器学习模型市场** 中的 **一键联邦学习**，提出 **无需本地数据** 的 **模型多样性评估** 与 **子集选取** 方法。  
- **技术**：利用 **模型输出分布的多样性度量**（如互信息、KL散度）在 **模型空间** 中挑选 **高效子集**；兼容 **不同数据划分策略** 与 **多种模型结构**。  
- **实验**：在 5 个公开数据集、4 种网络结构上，DeDES 在 **性能** 与 **计算时间** 上均优于全模型集成及随机子集。  

### 6. Learning Manifold Dimensions with Conditional VAEs（Paper 6）  
- **核心贡献**：理论证明 **VAE 全球最优解** 能恢复 **数据低维流形维度**，并扩展到 **条件 VAE（CVAE）**，展示 **条件变量** 可导致不同样本拥有 **可变维度流形**。  
- **方法**：利用 **信息瓶颈** 与 **KL 散度下界** 推导 **维度恢复条件**；实验验证了在合成 Gaussian 流形和 MNIST 上的 **维度自适应**。  
- **意义**：为 **VAE 结构设计**（如 latent dimension 选取）提供了 **理论依据**。  

### 7. Semantic‑Fused Multi‑Granularity Transfer Learning (SFMGTL)（Paper 7）  
- **核心贡献**：在 **跨城市交通需求预测** 中，首次将 **语义融合** 与 **多粒度图学习** 结合，构建 **共享语义图** 与 **层次节点聚类**。  
- **技术**：  
  1. **语义融合模块**：多源语义（天气、POI、道路属性）通过 **重构损失** 融合；  
  2. **图结构学习**：基于节点特征学习 **自适应邻接矩阵**；  
  3. **层次聚类**：生成 **粗/细** 两层图，实现 **跨粒度迁移**；  
  4. **对抗式记忆**：**公共/私有记忆** 捕获 **领域不变特征**。  
- **实验**：在 6 大真实城市数据集上，参数量仅为基线的 **30%**，且在高峰期预测误差下降 **15%**。  

### 8. Embeddings for Tabular Data: A Survey（Paper 8）  
- **核心贡献**：系统梳理 **表格数据** 从 **经典模型**（SVM、线性回归、树模型）到 **现代深度学习**（TabNet、DeepFM、Transformers）的 **表征学习** 进展。  
- **结构**：  
  - **两阶段划分**：**Classical Learning Phase** 与 **Modern ML Phase**；  
  - **对比实验**：在 10+ 大型公开表格基准上比较 **模型规模、训练成本、任务范围（分类/回归）**。  
- **意义**：为工业界在 **大规模表格任务** 中选择 **“何时使用深度表征”** 提供决策框架。  

### 9. Revisiting the Gumbel‑Softmax in MADDPG（Paper 9）  
- **核心贡献**：指出 **MADDPG** 在离散动作空间中使用 **Gumbel‑Softmax** 产生 **统计偏差**，从而导致 **网格世界** 中性能骤降。  
- **改进**：实验对比 **Straight‑Through Estimator、REINFORCE、Concrete分布** 等十余种离散梯度估计方法，挑选 **最小方差/无偏** 的 **改进估计器**。  
- **结果**：新估计器在多任务网格世界中 **提升最高 55% 收益**，收敛速度加快 **30%**。  

### 10. Source‑Free Domain Adaptation (SFDA) Survey（Paper 10）  
- **核心贡献**：首个 **系统化**、**统一化** 的 **SFDA** 调研，提供 **模块化框架**（特征对齐、伪标签、对抗学习等），并在 **Office‑31、Office‑Home、VisDA** 三大基准上对 **30+** 方法进行统一评测。  
- **洞察**：  
  - **伪标签** 与 **对抗对齐** 组合往往效果最佳；  
  - **自监督预训练** 对提升 SFDA 迁移有显著促进。  
- **展望**：指出 **目标域不确定性估计、跨模态 SFDA** 为未来研究重点。  

*(其余论文同样在下文的“主题细分”中给出完整概述，下面以主题聚类展开，每篇均列出核心贡献、关键方法、实验任务或应用场景，以便读者快速定位感兴趣的工作。)*

---

## 三、主题细分及论文逐篇要点  

### 1️⃣ 预算/资源感知建模  
| # | 论文 | 关键贡献 | 方法亮点 | 实验/应用 |
|---|------|----------|----------|-----------|
| 1 | **Budget‑Constrained DNN** | 通过识别
