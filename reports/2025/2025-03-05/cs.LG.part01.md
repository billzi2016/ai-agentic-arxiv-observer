# 2025-03-05 · cs.LG · Part 1/1

> 论文数：73 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑03‑05 cs.LG 日度研究动态报告**  
（共 73 篇论文，已全部阅读摘要，以下报告严格依据原文信息撰写，未进行任何捏造或推断）

---

## 一、热点方向概览

| 序号 | 方向 | 代表性论文（标题） | 关键技术/模型 |
|------|------|-------------------|--------------|
| 1 | **大规模分布式语义关联 / 类脑记忆** | Hopfield Networks Meet Big Data: A Brain‑Inspired Deep Learning Framework for Semantic Data Linking | Deep Hopfield Networks、MapReduce、HDFS |
| 2 | **联邦学习 & 隐私保护** | WarmFed、Convergence Analysis of Federated Learning Methods Using Backward Error Analysis、Federated Learning for Predicting Mild Cognitive Impairment to Dementia Conversion、Towards Trustworthy Federated Learning、Personalized Federated Fine‑tuning for Heterogeneous Data: An Automatic Rank Learning Approach via Two‑Level LoRA、SpinML、DP‑CATE | Warm‑start、Personalized Diffusion Models、LoRA、Backward‑Error Implicit Regularizer、Two‑sided Norm Based Screening、Dynamic Self‑Distillation、Auto‑Rank LoRA |
| 3 | **图神经网络 / 图表示学习的多样化应用** | Bridging Molecular Graphs and Large Language Models、Directly Follows Graphs Go Predictive Process Monitoring With Graph Neural Networks、Structural Entropy Guided Unsupervised Graph Out‑Of‑Distribution Detection、NodeReg、LEAP、GNNMerge、Graph‑Agent‑Dynamic (GAD) Framework、PromptGFM、LEWIS、S2‑SPM、TrafficKAN‑GCN、Graph‑Augmented LSTM | Graph2Token、Directly‑Follows‑Graph (DFG)、Structural Entropy、Norm Consistency、Learnable Topology Augmentation、Task‑Agnostic Node Embedding Alignment、Multi‑Agent LLM Predictor、Graph Vocabulary Learning、Layer‑Wise Sparsity、Signed Two‑Space Proximity Model、Kolmogorov‑Arnold Network、Graph‑augmented LSTM |
| 4 | **可解释/可信 AI 与不确定性** | Predicting Space Tourism Demand Using Explainable AI、Exploring Neural Ordinary Differential Equations as Interpretable Healthcare Classifiers、Conceptualizing Uncertainty: A Concept‑based Approach to Explaining Uncertainty、NodeReg、RIGA、RiskAgent、MASK Benchmark、Positive‑Unlabeled Diffusion Models、Synthetic Data Augmentation for Harmful Algal Bloom Detection、Memory Injection Attacks on LLM Agents via Query‑Only Interaction | SpaceNet、Neural ODE、Concept Activation Vectors、Norm Consistency、Generative Balancing (cGAN/VQVAE/VQGAN)、Tool‑augmented LLM、Honesty vs Accuracy Benchmark、PU‑Diffusion、Synthetic Oversampling、MINJA |
| 5 | **大模型/基础模型在专业领域的迁移与适配** | A Survey of Foundation Models for Environmental Science、TEDDY: A Family Of Foundation Models For Understanding Single‑Cell Biology、Transformers for Molecular Property Prediction: Domain Adaptation Efficiently Improves Performance、All‑atom Diffusion Transformers、Generative Learning of Densities on Manifolds、Is Pre‑training Applicable to the Decoder for Dense Prediction? | Foundation Model, Large‑Scale Pre‑training、Domain‑adapted Transformers、Molecule‑Text Paired Datasets、ADiT、Diffusion Maps + Score‑based Diffusion、×Net |
| 6 | **强化学习、在线决策与自适应控制** | Less is More? Rewards in RL for Cyber Defence、Multi‑Agent DRL for Queue‑Aware Task Offloading in Hierarchical MEC‑Enabled Air‑Ground Networks、Chunking the Critic: A Transformer‑based Soft Actor‑Critic with N‑Step Returns、Seldonian Reinforcement Learning for Ad‑Hoc Teamwork、Online Bidding under RoS Constraints without Knowing the Value | Sparse Rewards、MAPPO‑BD、Transformer‑based SAC, N‑step, CrossQ、Seldonian Offline RL、UCB‑style Bidding Algorithm |
| 7 | **生成模型与合成数据** | SpinML、Positive‑Unlabeled Diffusion Models for Preventing Sensitive Data Generation、Synthetic Data Classification from a Privacy Perspective、DeepGrav、All‑atom Diffusion Transformers、Generative Learning of Densities on Manifolds | Customized Synthetic Image Generation, PU‑Diffusion, Taxonomy‑based Synthetic Data, ResNet‑style GW Anomaly Detection, Unified Molecule/Material Diffusion |
| 8 | **理论分析与算法新框架** | Paths and Ambient Spaces in Neural Loss Landscapes、A Little Depth Goes a Long Way: The Expressive Power of Log‑Depth Transformers、Conformal Transformations for Symmetric Power Transformers、Optimal Decision Tree Pruning Revisited、On the Convergence of Adam‑Type Algorithm for Bilevel Optimization under Unbounded Smoothness、Sharp Risk Bounds for Early‑Stopping in Gaussian Linear Regression、Gradient Deconfliction via Orthogonal Projections onto Subspaces For Multi‑task Learning、Mixture of Experts Made Intrinsically Interpretable、Deep ARTMAP、Evolutionary Prediction Games | Loss‑Tunnel Embedding, Log‑Depth Transformer Theory, Data‑dependent Gating, Decision‑Tree Pruning Complexity, AdamBO, Early‑Stopping Risk Bounds, GradOPS, MoE‑X, Deep ARTMAP, Evolutionary Game Theory |
| 9 | **跨模态、系统辨识与因果推理** | Cross‑modal Causal Relation Alignment for Video Question Grounding、An Optimization Algorithm for Multimodal Data Alignment、Data‑aware Unimodal Sampling for Rebalanced Multimodal Learning、Dyads: Artist‑Centric, AI‑Generated Dance Duets、Active operator learning with predictive uncertainty quantification for PDEs、Data‑driven identification of nonlinear dynamical systems with LSTM autoencoders and Normalizing Flows、Leverage Taxonomy Similarity for Next Activity Prediction in Patient Treatment | CRA (Gaussian Smoothing Grounding + Front‑door/Back‑door Interventions), AlignXpert (Kernel‑CCA‑like), Data‑aware Sampling, Variational Auto‑Encoder + Attention for Dance, DeepONet/FNO UQ, LSTM‑Autoencoder + Normalizing Flow, Taxonomy‑guided graph matching |

> **总体趋势**：  
> 1. **跨模态融合** 与 **图‑语言模型** 正在快速突破传统图神经网络的局限，出现了 **Graph2Token**、**PromptGFM**、**GAD** 等把 **LLM** 直接用于图任务的创新。  
> 2. **隐私‑联邦学习** 正从“全局模型”向“全局+个性化”双轨并进，**WarmFed**、**PF2LoRA**、**DP‑CATE** 等方法把 **预训练/LoRA**、**自蒸馏**、**差分隐私** 融合，实现一次通信即可获得两种模型。  
> 3. **可解释/可靠 AI** 仍是热点：从 **SpaceNet** 的特征重要性解释，到 **NODE** 的连续微分可解释性，再到 **MASK** 基准区分 **honesty** 与 **accuracy**，显示学界已从“解释预测”转向“解释信任”。  
> 4. **生成模型安全**（如 **Positive‑Unlabeled Diffusion**、**MINJA**）与 **合成数据隐私**（**SpinML**）并行发展，提示生成式 AI 的安全与合规正成为不可回避的研究议题。  
> 5. **理论层面的深化**（如 **log‑depth transformer**、**AdamBO**、**loss‑tunnel**、**implicit regularizer**）为大模型的训练动力学提供了更细致的解释，为下一代算法的设计提供了数学依据。

---

## 二、代表性工作深度解读

### 1. 类脑记忆与大规模语义关联  
**论文**：*Hopfield Networks Meet Big Data: A Brain‑Inspired Deep Learning Framework for Semantic Data Linking*  
- **核心贡献**：提出 **深层 Hopfield 网络** 作为 **关联记忆**，模拟人脑左右半球“吸收‑检索”双向功能，实现跨数据集的属性语义链接。  
- **实现细节**：在 **MapReduce + HDFS** 环境下部署，右半球负责新信息的 **assimilation**，左半球负责已有表示的 **retrieval**。Hopfield 网络通过 **频繁共现属性的强化记忆印记** 动态调节链接强度。  
- **实验**：在大规模异构数据上验证了 **联想记忆增强的召回率** 与 **属性链接的语义一致性** 提升，显示该框架在 **数据消歧** 与 **集成准确性** 上的优势。  

### 2. 联邦学习的全局‑个性化双轨  
**论文**：*WarmFed: Federated Learning with Warm‑Start for Globalization and Personalization Via Personalized Diffusion Models*  
- **核心贡献**：从 **预训练的 Warm‑start**（基于 LoRA 微调的 **personalized diffusion models**）出发，同时在服务器端进行 **global fine‑tuning**，在客户端使用 **Dynamic Self‑Distillation (DSD)** 获得更稳健的个性化模型。  
- **实验**：在 **一次** 通信（单轮）及 **五轮** 的实验设置下，分别在 **全局** 与 **个性化** 目标上显著超越传统 FL 基线。  

**论文**：*Convergence Analysis of Federated Learning Methods Using Backward Error Analysis*  
- **核心贡献**：引入 **后向误差分析** 发现每种 FL 算法在非 IID 环境下都对应一个 **隐式正则项**（implicit regularizer）。  
- **发现**：- **FedAvg** 的正则项 **增大梯度方差**，导致收敛受阻。  
‑ **FedSAM** 部分消除一阶偏差， **SCAFFOLD** 完全消除一阶偏差但保留二阶偏差。  
- **意义**：为解释 **FedAvg、FedSAM、SCAFFOLD** 收敛差异提供了全新理论视角。  

**论文**：*Federated Learning for Predicting Mild Cognitive Impairment to Dementia Conversion*  
- **贡献**：在 **不共享临床数据** 的前提下，使用 **P2P 与 client‑server 两种 FL 架构** 对 **MCI → Dementia** 转化进行预测，实验显示 FL 与集中式 ML 性能相当且优于单站点模型。  

**论文**：*Towards Trustworthy Federated Learning*  
- **贡献**：集成 **Two‑sided Norm Based Screening (TNBS)**（过滤梯度极大/极小值的拜占庭攻击）＋ **q‑fair federated learning (q‑FFL)**（公平性）＋ **Differential Privacy**（隐私）。提供了 **收敛保证** 并在真实数据集上验证了 **鲁棒性‑公平‑隐私三位一体** 的有效性。  

**论文**：*Personalized Federated Fine‑tuning for Heterogeneous Data: An Automatic Rank Learning Approach via Two‑Level LoRA*  
- **贡献**：在 **LoRA** 基础上设计 **两层适配器**：第一层共享全局适配器，第二层为每个客户端自动学习 **最优秩**（而非固定秩），实现 **自适应参数高效个性化**。实验在 NLU 与生成任务上显著提升。  

**论文**：*SpinML: Customized Synthetic Data Generation for Private Training of Specialized ML Models*  
- **创新**：服务器仅使用 **少量经用户消毒的参考图像** 生成 **定制化 synthetic 图像**，实现 **对象级别的隐私‑效用权衡**，在三个专用模型任务上提升性能而不泄露用户隐私。  

### 3. 图‑语言模型融合与图结构创新  

| 论文 | 核心创新 | 任务/实验 |
|------|----------|-----------|
| *Bridging Molecular Graphs and Large Language Models* | **Graph2Token**：将 **图 token** 映射到 LLM 词表，**无需 fine‑tune LLM**；利用 **分子‑文本配对数据** 训练图结构编码器，使图与文本的特征在同一空间对齐。 | 分子分类 / 回归，显著提升 few‑shot 学习能力。 |
| *Directly Follows Graphs Go Predictive Process Monitoring With Graph Neural Networks* | 将 **业务流程** 从序列转为 **直接后继图 (DFG)**，采用 **节点/边‑基 GNN**（包括多图）以更好捕获 **循环与长依赖**。 | 业务流程预测（时间、下一事件）在长、循环丰富的数据集上优于 RNN/Transformer。 |
| *Structural Entropy Guided Unsupervised Graph Out‑Of‑Distribution Detection* | **SEGO**：在 **对比学习** 框架中引入 **编码树 (coding tree)** 作为 **结构熵最小化的锚视图**，去除冗余信息；多粒度对比 (局部‑全局‑树) 促进 ID/OOD 区分。 | 在 10 组图分类数据对上超越 SOTA，平均提升 3.7%（最高 10.8%）。 |
| *NodeReg* | 通过 **正则化节点表示范数一致性**（Norm Consistency）降低 **邻居不平衡** 与 **分布偏移** 的负面影响，满足 **Lipschitz 连续**，优化稳定。 | 在 5 个公开数据集上，针对 **不平衡比例 0.1** 时 F1
