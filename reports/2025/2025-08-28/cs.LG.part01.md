# 2025-08-28 · cs.LG · Part 1/1

> 论文数：65 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑08‑28 cs.LG 当日研究动态报告  

**报告说明**  
- 本报告基于当天 65 篇论文的标题与摘要，严格遵循原文信息，未进行任何推断或捏造。  
- 所有模型、数据集、方法等专有名词均保留英文原词。  
- 为便于非专业读者理解，报告在每个技术要点后提供简要的概念解释或业务场景说明。  

---

## 一、热点方向概览  

| 序号 | 方向 | 代表论文（标题） | 主要关注点 |
|------|------|------------------|------------|
| 1 | **图神经网络 / 超图 / 图自监督** | ① Multi‑View Graph Convolution Network for Internal Talent Recommendation ② DFAMS: Dynamic‑flow guided Federated Alignment ③ Structure‑aware Hypergraph Transformer ④ Local Virtual Nodes for Alleviating Over‑Squashing ⑤ Turning Tabular Foundation Models into Graph Foundation Models ⑥ GSTBench: Transferability of Graph SSL | ① 跨视图图卷积与可解释推荐 ② 基于 Dynamic Information Flow 的跨源检索 ③ 超图‑Transformer 捕捉高阶医学编码关系 ④ 局部虚拟节点减轻信息压缩瓶颈 ⑤ 将 Tabular FM 迁移到图任务的简单框架 ⑥ 系统评估图 SSL 在跨数据集迁移中的表现 |
| 2 | **大语言模型（LLM）对齐、安全与忘记** | ① Poison Once, Refuse Forever ② Towards Mitigating Excessive Forgetting in LLM Unlearning via Entanglement‑Guidance ③ Token Buncher: Shielding LLMs from Harmful RL‑Fine‑Tuning ④ Provable Benefits of In‑Tool Learning for LLMs ⑤ SAFEMax: Efficient Machine Unlearning for Generative AI ⑥ Mirage or Method? How Model‑Task Alignment Induces Divergent RL Conclusions | ① 利用对齐机制植入偏见/审查 ② 通过“纠缠‑约束”缓解过度忘记 ③ 基于熵约束的 RL 防御 ④ 理论证明工具调用可无限扩展事实记忆 ⑤ 信息论驱动的 Diffusion‑Unlearning ⑥ 探讨模型‑任务对齐对 RL 效果的决定性作用 |
| 3 | **可学习的优化表示与大规模求解** | ① FORGE: Foundational Optimization Representations from Graph Embeddings ② MERIT: Maximum‑normalized Element‑wise Ratio for Large‑batch Training ③ Unbiased Stochastic Optimization for Gaussian Processes ④ Dynamic‑flow guided Federated Alignment ⑤ A Hybrid Stochastic Gradient Tracking Method for Distributed Online Optimization ⑥ Sketch‑and‑Project Analysis of Subsampled Natural Gradient Algorithms | ① 用向量量化图自编码器学习 MIP 通用表征 ② 关注注意力层 max‑logit 的大批量优化器 ③ 在有限维 RKHS 上实现无偏 GP 超参数学习 ④ 在时变有向网络上实现高效分布式在线优化 ⑤ 将自然梯度视为 Sketch‑and‑Project，给出小批量收敛新解释 |
| 4 | **多模态 / 跨域机器学习** | ① Developing a Multi‑Modal Machine Learning Model For Predicting Performance of Automotive Hood Frames ② BiListing: Modality Alignment for Listings ③ MedGR²: Breaking the Data Barrier for Medical Reasoning ④ Self‑Composing Neural Operators with Depth and Accuracy Scaling ⑤ LeMat‑Traj: Large‑scale Materials Trajectories ⑥ MoE Gating for External Aerodynamics ⑦ Adaptive Segmentation of EEG for Machine Learning Applications | ① 融合结构、几何、拓扑三模态预测汽车引擎盖性能 ② LLM + CLIP 对齐文本‑图像实现 Airbnb 全局检索 ③ 生成‑奖励双环路实现医学多模态数据自生成 ④ 通过自组成提升神经算子深度与精度 ⑤ 统一 120 M 原子配置的材料数据集 ⑥ 用 MoE 动态混合三类 CFD 代理模型 ⑦ CTXSEG 自适应 EEG 分段提升癫痫检测 |
| 5 | **时序信号、EEG/ECG 与自监督** | ① Adaptive Segmentation of EEG for Machine Learning Applications ② TF‑TransUNet1D: Time‑Frequency Guided Transformer U‑Net for Robust ECG Denoising ③ EEGDM: Learning EEG Representation with Latent Diffusion Model ④ Spatiotemporal EEG‑Based Emotion Recognition Using SAM Ratings ⑤ EEGDM ⑥ Masked Autoencoders for Ultrasound Signals | ① 基于统计差异的可变长 EEG 切片（CTXSEG） ② 融合 Transformer 与 U‑Net、时频双域损失的 ECG 除噪 ③ 用潜在扩散模型生成 EEG，学到全局时空表征 ④ 多粒度情感标签＋混合深层网络实现高 F1‑score ⑤ 通过 MAE 预训练提升 1D 超声信号表征 |
| 6 | **强化学习在特定领域的突破** | ① Dynamic Synthetic Controls vs. Panel‑Aware Double Machine Learning for Geo‑Level Marketing Impact Estimation ② cMALC‑D: Contextual Multi‑Agent LLM‑Guided Curriculum Learning ③ ATM‑GAD: Adaptive Temporal Motif Graph Anomaly Detection ④ Pre‑Estimated Value‑Based Policy Optimization for Agentic Reasoning (PVPO) ⑤ Beyond Prediction: Reinforcement Learning as the Defining Leap in Healthcare AI | ① 用面板‑DML 替代 Synthetic Control，提升地理营销实验可靠性 ② LLM 生成 curriculum，结合多样性混合实现 MARL ③ 时序图动机+自适应窗口检测金融欺诈 ④ 预估值策略提升无 Critics RL 效率 ⑤ 全面回顾 RL 在临床、机器人、慢性病等领域从预测到决策的转变 |
| 7 | **新型注意力 / 线性/低复杂度 Transformer** | ① Rethinking Transformer Connectivity: TLinFormer ② Uncovering the Spectral Bias in Diagonal State Space Models ③ Manifold Trajectories in Next‑Token Prediction ④ Inference‑Time Alignment Control for Diffusion Models with Reinforcement Learning Guidance | ① 通过“连接主义”重新构造注意力实现严格线性复杂度且保持全上下文 ② 从频域视角分析对角 SSM 初始化的学习偏差 ③ 将软max 归纳为复制子流的连续轨迹，为温度、采样提供理论解释 ④ 用 RL‑Guidance 替代 Classifier‑Free Guidance，在推理阶段实时调节对齐强度 |
| 8 | **可解释/可解释性与安全审计** | ① Privacy Auditing Synthetic Data Release through Local Likelihood Attacks ② RelP: Faithful and Efficient Circuit Discovery in Language Models ③ Dimension Agnostic Testing of Survey Data Credibility ④ Understanding Incremental Learning with Closed‑form Solution to Gradient Flow ⑤ On Identifying Why and When Foundation Models Perform Well on Time‑Series Forecasting ⑥ Explainable Attention‑Enhanced BiLSTM for Weather Forecasting | ① 基于局部似然比的无模型成员推断攻击，评估合成数据隐私 ② 用 LRP 替代梯度的 Attribution Patching，提高电路发现可信度 ③ 任务‑导向的回归可信度检验，样本复杂度不随维度增长 ④ 通过 Riccati‑式求解揭示矩阵分解的增量学习机制 ⑤ 将 XAI 与 Rating‑Driven Explanations 结合，解释 Foundation Model 在不同时间序列领域的表现 ⑥ 融合注意力的双向 LSTM 解释气象特征对 48h 预测的贡献 |
| 9 | **工具化、系统化与平台** | ① GDS Agent for Graph Algorithmic Reasoning ② Adaptive LLM Routing under Budget Constraints ③ InSQuAD: In‑Context Learning for Efficient Retrieval via Submodular Mutual Information ④ Owen Sampling Accelerates Contribution Estimation in Federated Learning ⑤ Khiops: End‑to‑End, Frugal AutoML and XAI ⑥ Dynamic Low‑rank Approximation of Full‑Matrix Preconditioner for Training GLMs | ① 将图算法包装为 LLM 可调用的工具集合，实现大规模图推理 ② 将 LLM 路由建模为 Contextual Bandit（PILOT），兼顾预算与性能 ③ 用子模互信息挑选高质量、具多样性的示例提升 ICL 检索 ④ Owen‑采样高效近似 Shapley 值，提升联邦学习客户端选取 ⑤ 开源 Bayesian AutoML，支持大规模多表格数据 ⑥ 低秩全矩阵预调器 AdaGram 在 GLM 训练中实现更快收敛 |

> **整体趋势**：  
> 1. **图/超图与跨模态检索** 正在从单一视图的 GCN 向多模态、跨源、跨领域的 **Dynamic‑Flow‑Guided** 与 **Hypergraph‑Transformer** 迁移；与此同时 **Graph SSL** 的迁移能力被系统性评估（GSTBench），显示 **Mask‑Autoencoder** 等预训练方式仍具优势。  
> 2. **LLM 安全** 的攻击面不断被细化：从 **对齐注入**（SAI）到 **RL‑Fine‑Tuning** 的新型毒化（TokenBuncher），再到 **大批量训练** 中 **max‑logit** 带来的潜在泄露（MERIT）与 **忘记边界**（EGUP）问题。防御方法开始关注 **熵约束**、**代理约束** 与 **工具化学习**（in‑tool learning）等更根本的机制。  
> 3. **学习优化表征**（Forge）与 **大批量优化器**（MERIT）表现出 **跨问题分布通用** 的趋势，预训练图嵌入可直接用于 **积分缺口**、**变量提示** 等下游任务，显著降低对高质量标注实例的依赖。  
> 4. **自监督时序/信号模型** 通过 **扩散生成**（EEGDM、VarDiU）或 **自适应分段**（CTXSEG）提升了对长程依赖的捕获能力，已经在 **癫痫检测、情感识别、心电去噪** 等实际医疗场景取得可观的性能提升。  
> 5. **强化学习** 正从 **离线/模拟** 向 **工具化、可解释、预算感知**（cMALC‑D、PVPO、Adaptive LLM Routing）方向演进，显示出在 **金融欺诈、营销实验、医疗决策** 等高价值领域的落地潜力。  

---

## 二、代表性工作细分

### 1. 图神经网络与跨模态检索  

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 | 备注 |
|------|----------|----------|-----------|------|
| **Multi‑View Graph Convolution Network for Internal Talent Recommendation** | 将员工任务相似度（WHAT）与合作网络结构（HOW）建模为两张独立图，使用 **Dual GCN + gating** 融合，实现 **Hit@100=40.9%**，且不同职类自动学习最优融合比例。 | 双图卷积、门控融合、可解释性（不同岗位家族对应不同融合策略）。 | 企业内部邮件数据 → 人才推荐。 | 为企业 HR 场景提供可解释的内部调岗工具。 |
| **DFAMS: Dynamic‑flow guided Federated Alignment based Multi‑prototype Search** | 利用 **Dynamic Information Flow (DIF)** 产生的梯度信号与 **Shapley attribution** 构建语义对齐的知识分区，实现跨知识库检索。 | 多原型对比学习、跨源语义对齐、显著提升检索 Recall（+5.38%）及 QA 准确度（+6.45%）。 | 五个跨域检索基准。 | 解决 LLM‑检索中“歧义查询”问题。 |
| **Structure‑aware HyperGraph Transformer (SHGT)** | 首次在 EHR 诊断预测中引入 **超图结构编码器** + **Transformer**，并设计 **超图重建损失** 保持高阶医学编码关系。 | 超图‑Transformer、专属结构保留损失 | 真实 EHR 数据集 | 超越仅使用 pairwise GNN 的局限。 |
| **Local Virtual Nodes (LVN)** | 在图中引入 **基于中心性选取的局部虚拟节点**，以可学习的嵌入补足长程信息传递，避免全局图改造。 | 节点中心性定位、共享嵌入、无额外层数 | 多个图分类基准 | 有效缓解 **over‑squashing**。 |
| **Turning Tabular Foundation Models into Graph Foundation Models (G2T‑FM)** | 将 **Tabular FM**（TabPFNv2、LimiX）通过 **邻居特征聚合 + 结构嵌入** 直接用于图任务，取得 **in‑context** 与 **微调
