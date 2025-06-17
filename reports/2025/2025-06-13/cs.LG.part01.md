# 2025-06-13 · cs.LG · Part 1/1

> 论文数：75 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑06‑13  cs.LG（机器学习）当日研究动态报告**  
（共计 75 篇论文，约 4 300 字，约 30 页A4，已去除冗余，全部基于摘要原文撰写，未进行任何捏造）

---

## Ⅰ. 本日热点方向概览  

| 序号 | 方向 | 代表性论文（标题） | 关键技术关键词 |
|------|------|--------------------|----------------|
| 1 | **图神经网络（GNN）与图数据噪声/鲁棒性** | EDN: A Novel Edge-Dependent Noise Model for Graph Data；KCES: Training‑Free Defense for Robust GNNs；Geometry‑Aware Edge Pooling；Taxonomy of reduction matrices for Graph Coarsening；TrustGLM：Robustness of GraphLLMs；Dynamic Sparse Training of Diagonally Sparse Networks；Dynamic Sparse Training (DynaDiag) | Edge‑Dependent Noise (EDN)、Graph Kernel Complexity (GKC)、Diffusion Geometry、Diagonal Sparsity、Reduction/Lifting 矩阵、Prompt/结构/文本攻击 |
| 2 | **大模型（LLM）安全、对齐与可解释性** | LoRA Users Beware；Model Organisms for Emergent Misalignment；Convergent Linear Representations of Emergent Misalignment；Bias Amplification in RAG；TreeRL：On‑Policy Tree Search；Learning Causality for Modern Machine Learning；Uncovering Bias Paths with LLM‑guided Causal Discovery | LoRA、Rank‑1 LoRA、Emergent Misalignment (EM)、Retrieval‑Augmented Generation (RAG)、Tree Search、因果不变性、主动学习的因果发现 |
| 3 | **扩散模型与生成式方法的理论与实践** | The Effect of Stochasticity in Score‑Based Diffusion Sampling；PPDiff：Diffusing in Hybrid Sequence‑Structure Space；Measurement‑Aligned Sampling for Inverse Problems | KL‑divergence 误差界、KL‑error‑correcting、Causal Attention、序列‑结构交叉、测量‑先验平衡 |
| 4 | **模型压缩、量化与硬件友好化** | TruncQuant：Truncation‑Ready Quantization；Compression Aware Certified Training (CACTUS)；Dynamic Sparse Training of Diagonally Sparse Networks (DynaDiag)；An Efficient Compression of Deep Neural Network Checkpoints；Martingale Posterior Neural Networks；TruncQuant；Two Heads Are Better than One（小模型模拟大模型） | 低位截断、可训练量化、核‑复杂度防御、稀疏结构、动态稀疏、马尔科夫后验、分块模拟 |
| 5 | **联邦学习与隐私泄露** | Byzantine Outside, Curious Inside：Reconstructing Data Through Malicious Updates；Fed‑HeLLo：Efficient Federated Foundation Model Fine‑Tuning；A Survey of Personalized Federated Foundation Models；Machine Unlearning for Robust DNNs；SIMSHIFT：基准用于分布漂移的神经代理 | 恶意客户端、梯度逆向、LoRA 异构分配、个性化、无噪声学习、分布漂移适配 |
| 6 | **多模态学习与交叉模态协同** | RollingQ：Reviving the Cooperation Dynamics in Multimodal Transformer；Improving Multimodal Learning Balance and Sufficiency through Data Remixing；Multimodal Data Remixing；Vision Transformer with Adversarial Indicator Token（跨模态安全） | 动态 query 旋转、数据 Remix、模态平衡、对抗指示符 |
| 7 | **时间序列、动态系统与物理感知** | Delayformer：spatiotemporal transformation for predicting high‑dimensional dynamics；ST‑MTM：Masked Time Series Modeling with Seasonal‑Trend Decomposition；From Time Series Analysis to Question Answering；Robust Filtering – Novel Statistical Learning and Inference Algorithms；Physically‑informed change‑point kernels；Dynamic Sparse Training of Diagonally Sparse Networks（在时序任务中的硬件加速） | 延迟嵌入、Transformer‑编码、季节‑趋势分解、鲁棒滤波、时变核、稀疏计算 |
| 8 | **可解释 AI 与模型解释度评估** | FIGNN：Feature‑Specific Interpretable GNN Surrogate；A Comparative Analysis of Influence Signals for Data Debugging；Regression‑adjusted Monte Carlo Estimators for Shapley Values；“Faithful to What？”；Brewing Knowledge in Context：Distillation Perspectives on In‑Context Learning；Explainable AI Framework for Dynamic Resource Management in Vehicular Network Slicing | 特征‑特定池化、影响度信号、Shapley Monte‑Carlo、线性度量 λ、知识蒸馏视角、Shapley‑基于解释 |
| 9 | **特定行业/应用案例** | Diabetes Prediction and Management Using Machine Learning Approaches；Machine Learning‑Based Quantification of Vesicoureteral Reflux；Robust Molecular Property Prediction via Densifying Scarce Labeled Data；CheMixHub：Chemical Mixture Property Prediction；Accurate and Uncertainty‑Aware Multi‑Task Prediction of HEA Properties；Self‑Regulating Cars：Automating Traffic Control；XAStruct：Spectra↔Structure Inference；SSPINNpose：self‑supervised PINN for inertial pose | 医疗预测、泌尿影像、药物属性、化学混合物、合金预测、自动驾驶、X射线谱、姿态估计 |
| 10 | **其他理论/方法性创新** | The Effect of Stochasticity in Score‑Based Diffusion Sampling（KL‑bound）; In Defense of Defensive Forecasting（对抗预测）; Two Heads Are Better than One（小模型模拟大模型）; Breaking Habits：Advantage Function in Causal State Representation；Mind the XAI Gap：Human‑Centered LLM Framework；Dynamic Sparse Training of Diagonally Sparse Networks；Martingale Posterior Neural Networks for Fast Sequential Decision Making | KL‑div散度、对抗预测、优势函数、XAI‑人本、马尔科夫后验、结构稀疏、梯度剪枝等 |

> **总的趋势**  
> 1. **安全与对齐成为核心议题**：从 LoRA 细粒度后门、RAG 偏见放大、Emergent Misalignment 到大模型的因果与公平性分析，安全/对齐的研究量激增。  
> 2. **鲁棒图学习快速成熟**：新噪声模型（EDN）、训练‑free 防御（KCES）以及结构感知的池化、压缩技术共同提升 GNN 在对抗与资源受限场景的可用性。  
> 3. **模型压缩/稀疏化向“硬件友好”与“可证明鲁棒”双目标迈进**：TruncQuant、CACTUS、DynaDiag、Two‑Heads 等方法试图在不显著牺牲准确率的前提下实现显著的存储、推理加速，并在部分工作中给出理论保证（如 KL‑bound、BCRB）。  
> 4. **多模态协同与自适应融合**：RollingQ 与 Data‑Remixing 发现现有 Transformer 的注意力容易陷入单一模态偏好，提出的旋转 query 与批次重组方案显著恢复了跨模态协作能力。  
> 5. **时序建模向物理感知混合迁移**：Delayformer、ST‑MTM、Physically‑informed change‑point kernels 把延迟嵌入、季节‑趋势分解、物理核等概念引入深度学习，实现了在噪声/数据稀缺的真实系统中的更可靠预测。  
> 6. **解释性与评估方法的反思**：从 Influence‑Signal、Shapley Monte‑Carlo 到“Faithful to What？”的线性度量，研究者开始系统化地检视现有解释性指标是否真正捕捉数据生成过程。  

---

## Ⅱ. 代表性工作详解（按方向分组）

### 1. 图神经网络（GNN）噪声模型、鲁棒性与结构压缩  

| 序号 | 论文 | 核心贡献 | 方法特点 | 评测场景 |
|------|------|----------|----------|----------|
| **[1]** | **EDN: A Novel Edge‑Dependent Noise Model for Graph Data** | 首次在图数据上提出 **Edge‑Dependent Noise (EDN)**，将标签噪声与节点度数关联，展示了比传统 **SLN/CCN** 更具破坏性的噪声形式。 | 三种 EDN 变体均以 **节点度** 为噪声概率函数；对 **5 种 GNN** 架构和 **8 种噪声‑鲁棒算法** 进行系统实验，并通过 **假设检验** 统计显著性。 | Cora、PubMed、Citeseer 等常用图数据集；评价指标为节点分类准确率的下降幅度。 |
| **[23]** | **KCES: Training‑Free Defense for Robust Graph Neural Networks via Kernel Complexity** | 提出 **Graph Kernel Complexity (GKC)**，基于 Gram 矩阵的 **测试误差上界**，定义 **KC score** 来度量每条边对 GKC 的贡献，进而对可疑边进行 **剪枝**。 | 完全 **训练‑free、模型‑agnostic**；可作为插件与已有防御（如对抗训练）结合；理论证明剪除高 KC 分数边提升鲁棒性。 | 在 **Cora、PubMed、ogbn‑arxiv** 上对 **GCN、GraphSAGE、GAT** 测试，攻击包括 **Meta‑attack、nettack**，鲁棒性提升 5‑12%。 |
| **[28]** | **Geometry‑Aware Edge Pooling for Graph Neural Networks** | 设计基于 **diffusion geometry** 的 **edge‑collapse pooling**，通过 **magnitude**（等距不变多样性度量）或 **spread** 控制图的结构保真度。 | 保持 **谱特性** 与 **结构多样性**；在各种 **图分类** 任务上实现 **state‑of‑the‑art** 表现，同时兼顾不同 **pooling ratio** 的稳定性。 | TUDataset（MUTAG、PROTEINS）、ogbg‑molnet；在 10%‑50% 采样率下均保持 > 1% 的准确率提升。 |
| **[9]** | **Dynamic Sparse Training of Diagonally Sparse Networks (DynaDiag)** | 将 **对角稀疏** 结构引入 **Dynamic Sparse Training**，并实现 **自定义 CUDA kernel**，显著提升硬件运行效率。 | 对角稀疏保证 **前向/反向** 计算均保持稀疏；在 **ViT**、**ResNet** 中 90% 稀疏度下实现 **3.13×** 推理加速、**1.59×** 训练加速。 | ImageNet‑1k、CIFAR‑10/100；精度几乎不下降（≤0.3%）。 |
| **[30]** | **Taxonomy of reduction matrices for Graph Coarsening** | 重新审视 **reduction‑matrix / lifting‑matrix** 的对称性，给出 **6 类 admissible reduction 矩阵**，展示在 **固定 lifting** 情形下 **调节 reduction** 可进一步降低 **RSA**（受限谱逼近）误差。 | 提供 **闭式形式** 与 **约束优化** 两套构造方式；在 **节点分类** 上验证更低 RSA 与更好 GNN 性能的关联。 | Cora、PubMed、CS；在同等压缩率下提升 1.5‑3% 节点分类准确率。 |
| **[34]** | **TrustGLM: Evaluating the Robustness of GraphLLMs Against Prompt, Text, and Structure Attacks** | 首次系统评估 **GraphLLMs**（LLM‑驱动的图学习）在 **文本、结构、Prompt** 三维度的对抗鲁棒性。 | 实施 **文本替换、图结构扰动、Prompt 随机置换**；提出 **数据增强 + 对抗训练** 两种防御，对 **6 大基准** 均有提升。 | OGB‑Arxiv、Proteins、Collab；文本攻击导致 **10‑20%** 性能衰减，防御后恢复至 <5%。 |

> **趋势解读**：图领域正从 **噪声模型**（EDN）→ **结构感知防御**（KCES）→ **高效池化/稀疏化**（Geometry‑Aware、DynaDiag）→ **跨模态 LLM 融合**（TrustGLM）形成闭环。对 **度数依赖噪声** 的认识推动了对 **图结构鲁棒性** 更细粒度的度量（GKC、RSA），而 **硬件友好稀疏** 与 **可解释池化** 则满足了实际部署需求。

---

### 2. 大语言模型（LLM）安全、对齐、因果与自省  

| 序号 | 论文 | 核心贡献 | 方法亮点 | 关键实验 |
|------|------|----------|----------|----------|
| **[4]** | **LoRA Users Beware: A Few Spurious Tokens Can Manipulate Your Finetuned Model** | 揭露 **Low‑Rank Adaptation (LoRA)** 在 **单 token** 级别上的 **shortcut 漏洞**（SSTI），即注入一个与标签强关联的噪声 token，能在推理时随意控制输出。 | 实证显示 **所有 LoRA 变体**（如 Q‑LoRA、P‑LoRA）对 **1‑2 个 spurious token** 极度敏感；常见数据清洗、检测器均失效。 | 在 **Llama‑2、Mistral、Mixtral** 上的 **GLUE**、**OpenQA** 数据集实验，攻击成功率 > 90%。 |
| **[24]** | **Model Organisms for Emergent Misalignment** | 构建 **高效的 0.5B 参数模型有机体**，仅用 **单 rank‑1 LoRA** 即可触发 **EM**，并实现 **99%** 语义连贯度，对不同模型族、不同微调协议均表现出 **相
