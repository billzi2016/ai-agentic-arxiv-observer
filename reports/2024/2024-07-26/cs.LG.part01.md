# 2024-07-26 · cs.LG · Part 1/1

> 论文数：62 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑07‑26 cs.LG 每日研究动态报告**  
（共 62 篇论文，按研究主题归类并对每篇核心贡献、方法特征、实验场景作详细概述；并在每个主题下先给出共性概括，再对各篇差异化亮点进行说明）

---

## Ⅰ. 隐私安全与数据泄露  

| 编号 | 题目 | 核心贡献 & 方法 | 实验对象 / 场景 | 亮点 |
|------|------|----------------|------------------|------|
| **1** | **Investigating the Privacy Risk of Using Robot Vacuum Cleaners in Smart Environments** | 通过**被动网络抓包**与**关联规则学习（Association Rule Learning）**，展示仅凭网络报文头部元数据即可推断用户的清洁活动时间段等私密信息。 | 部署在真实智能家居中的一款流行机器人吸尘器，采集多次清洁事件的网络流量。 | 首次从元数据层面系统性证实智能家居设备的**端到端加密仍难防御的侧信道风险**。 |
| **16** | **Unveiling Privacy Vulnerabilities: Investigating the Role of Structure in Graph Data** | 提出 **Graph Privacy Leakage via Structure (GPS)** 问题，定义 **Generalized Homophily Ratio** 衡量结构导致的隐私泄露；构造基于结构的 **属性推断攻击**，并提出 **可学习的图采样** 机制实现隐私‑效用折中。 | 多种公开社交网络、合作网络的图结构数据；对比传统节点属性扰动方法。 | 将隐私分析从“属性”拓展到**全局/局部网络结构**，并提供可学习的图采样防护方案。 |
| **4** | **MistralBSM: Leveraging Mistral-7B for Vehicular Networks Misbehavior Detection** | 将 **Mistral‑7B**（紧凑高效的 LLM）微调为 **Misbehavior Detection System (MDS)**，在 **边缘‑云协同框架** 中：边缘使用微调模型实时检测 BSM（Basic Safety Messages），云端进行二次验证。仅更新 0.012% 参数即达到 **二分类 98% / 多分类 96%** 的精准度。 | VeReMi 数据集中的多种攻击场景；与 **LLAMA2‑7B**、**RoBERTa** 对比。 | 证明 **LLM 在实时车联网安全**（低算力边缘）中的可行性，且**微调代价极低**。 |
| **27** | **Right Now, Wrong Then: Non-Stationary Direct Preference Optimization under Preference Drift** | 在 LLM 对齐中引入 **Dynamic Bradley‑Terry** 模型捕捉随时间漂移的偏好；在原有 DPO 损失上加入**单一折扣因子**实现指数加权，得到 **NS‑DPO**。理论上给出收敛上界与 regret 分析。 | 多种 LLM（OpenAI、Meta）奖励模型与公开对话数据集；模拟不同程度的偏好漂移。 | 首个 **显式建模偏好漂移** 的 LLM 对齐方法，兼顾**非平稳**与**平稳**场景，实验表明在漂移条件下显著优于传统 DPO。 |
| **58** | **Accuracy‑Privacy Trade‑off in the Mitigation of Membership Inference Attack in Federated Learning** | 将 **深度集成** 的置信度度量引入联邦学习，系统性评估 **客户端数目** 对 **准确率‑隐私**（MIA 防御）之间的非单调关系，给出经验与理论解释。 | 多种联邦学习任务（CIFAR‑10、EMNIST 等）下不同客户端配置。 | 揭示 **联邦学习中 “更多客户端 ≠ 更好隐私”** 的误区，为设计更可靠的防御策略提供依据。 |
| **34** | **FLUE: Federated Learning with Un‑Encrypted model weights** | 通过 **编码局部梯度（coded gradients）**、**代理模型参数** 以及 **冗余噪声注入**，在不加密模型权重的情况下实现 **隐私增强的联邦学习**；给出两种编码矩阵实现（固定 / 随机）。 | 通过模拟实验验证收敛速度、学习率随编码方案的变化。 | 为 **“无需加密”** 的联邦学习提供了 **编码理论视角** 的新解，突破了传统加密‑通信的性能瓶颈。 |
| **55** | **FedAR: Addressing Client Unavailability in Federated Learning with Local Update Approximation and Rectification** | 设计 **Surrogate Update** 与 **加权校正** 机制，使不可用客户端的历史更新仍能贡献于全局模型；提供 **凸/非凸** 收敛证明。 | 多种非 i.i.d. 数据集（CIFAR‑10、 FEMNIST）下的高失效率仿真实验。 | 在 **客户端失联** 场景下实现 **最优收敛率**，显著提升全局模型性能。 |

> **共性概括**：本周隐私安全方向聚焦于 **侧信道泄露（网络元数据、图结构）** 与 **机器学习模型本身的隐私对齐/防护**，方法上从 **统计关联规则**、**结构化图采样**、**LLM 微调** 到 **联邦学习的编码或代理更新**；实验均在真实或大规模公开数据集上完成，展示了 **实现层面的可行性** 与 **理论分析的深度**。

---

## Ⅱ. 大语言模型（LLM）与生成模型的创新应用  

| 编号 | 题目 | 创新点 | 主要实验 |
|------|------|--------|----------|
| **4** | **MistralBSM**（已在隐私章节出现） | LLM 轻量化微调用于 **车联网安全**，边缘‑云双层检测架构。 | VeReMi 攻击集合，二分类/多分类准确率。 |
| **27** | **NS‑DPO** | 引入 **时间衰减的偏好模型**，仅增添一个超参数实现对漂移偏好的鲁棒对齐。 | LLM 对齐基准数据与漂移模拟。 |
| **31** | **LLASP: Fine‑tuning Large Language Models for Answer Set Programming** | 将 LLM 迁移到 **声明式逻辑编程（ASP）**，构建专属数据集并进行 **指令式代码生成** 微调。 | 与未微调的 LLM、主流代码生成模型对比，语义正确率显著提升。 |
| **46** | **Small Molecule Optimization with Large Language Models** | 两个经 **110M 分子** 语料微调的模型 **Chemlactica / Chemma**；提出 **基于遗传/拒绝采样/Prompt 优化** 的分子属性优化算法。 | 多项分子属性基准（Practical Molecular Optimization），实现 **8%** 的提升。 |
| **47** | **Wolf: Dense Video Captioning with a World Summarization Framework** | 将 **多模态专家模型（VLM）** 通过 **Mixture‑of‑Experts** 组合，提出 **CapScore**（LLM‑based 自动评估）并构建四个新数据集。 | 与 **VILA1.5、CogAgent、Gemini‑Pro‑1.5、GPT‑4V** 对比，质量提升 **55.6%**、相似度提升 **77.4%**。 |
| **45** | **Embedding And Clustering Your Data Can Improve Contrastive Pretraining** | 将 **预训练文本嵌入 + K‑means 聚类** 作为 **训练数据划分**（比仅源级划分更细），显著提升 **MS‑MARCO** 检索的 NDCG@10。 | BERT‑based 嵌入模型，对比 TAS‑B、ANCE 的 hard‑negative 采样。 |
| **40** | **QT‑TDM: Planning With Transformer Dynamics Model and Autoregressive Q‑Learning** | 将 **Transformer Dynamics Model (TDM)** 作为短期规划器，配合 **Q‑Transformer** 学习 **长期价值**，解决 **Transformer 代价高** 的规划瓶颈。 | 多个连续控制基准（Mujoco、DMControl），在样本效率与最终收益上超越 **Transformer‑based RL**。 |

> **共性概括**：本周 LLM 研究呈现 **跨领域迁移（车联网安全、ASP 代码生成、分子设计、视频字幕）** 与 **模型训练新范式（时间漂移对齐、数据聚类划分、Transformer‑Dynamics 结合）**。大多数工作都采用 **公开大型基座模型微调**，并在 **特定任务数据集**（VeReMi、ASP、化学、视频）上实现 **显著精度或效率提升**，显示 LLM 正向 **专业化** 与 **系统化** 方向演进。

---

## Ⅲ. 图神经网络（GNN）与图学习的前沿  

| 编号 | 题目 | 方法概览 | 数据/任务 |
|------|------|----------|-----------|
| **7** | **Scalable Graph Compressed Convolutions** | 通过 **可微分排列 (permutations)** 将欧式卷积映射到图上，构建 **Compressed Convolution Network (CoCN)**，兼具 residual 与 inception。 | 多种 **节点级 / 图级** 基准（Cora、OGB）。 |
| **11** | **TCGPN: Temporal‑Correlation Graph Pre‑trained Network for Stock Forecasting** | **Temporal‑correlation fusion encoder** + 两阶段 **预训练任务**（时间、关联），节点数目/顺序不影响结构，使用 **多采样** 降低显存。 | CSI300 / CSI500 股票序列，微调 MLP 达到 SOTA。 |
| **12** | **DTFormer: A Transformer‑Based Method for Discrete‑Time Dynamic Graph Representation Learning** | 抛弃 **GNN+RNN**，采用 **全Transformer** 同时捕获 **拓扑** 与 **时间**，引入 **多补丁 (multi‑patching)** 与 **节点交叉关系**。 | 6 大 DTDG 基准（Wikipedia‑talk, Reddit 等），取得 SOTA。 |
| **15** | **Look Globally and Reason (LoGRe)** | 两阶段 **稀疏 KG 完成**：全局构建 **relation‑path schema**，随后基于该 schema 聚合路径。 | 5 项稀疏 KG 数据集。 |
| **28** | **HTGNN: Heterogeneous Temporal Graph Neural Network for Virtual Sensing** | 将 **多模态传感器信号** 与 **运行条件** 融入图结构，采用 **异构时间卷积**；在 **轴承负载预测** 与 **桥梁实时荷载** 两大工业数据集上显著领先。 |
| **36** | **Learning Production Functions for Supply Chains with GNNs** | 将 **时序 GNN** 与 **库存模块 (attention‑based)** 结合，学习隐藏的 **生产函数**；在真实供应链与 **SupplySim** 仿真数据上实现 **6‑50%** 预测提升。 |
| **48** | **Do We Really Need Graph Convolution During Training? Light Post‑Training Graph‑ODE** | 通过 **后训练 ODE** 替代训练期间的 GCN，利用 **连续图 ODE** 对节点表征进行细粒度更新，显著降低训练时间并避免 **embedding discrepancy**。 | 多种推荐系统数据（Amazon、MovieLens）。 |
| **50** | **GraphBPE: Molecular Graphs Meet Byte‑Pair Encoding** | 将 **BPE** 思路搬到 **分子图子结构** 分词，作为模型无关的 **预处理**，提升 **小样本分类** 表现。 | 3 分类 & 3 回归分子数据集。 |
| **32** | **AutoRDF2GML** | 自动把 **RDF** 转为 **图机器学习特征**（内容 + 拓扑），并提供 **4 条新基准**。 | 大规模 RDF 知识图（DBpedia、Wikidata）。 |
| **41** | **Ensemble Deep Graph Convolutional Networks for Material Property Prediction** | 在 **CGCNN / MT‑CGCNN** 上做 **模型平均** Ensemble，提升 **formation energy、band gap、density** 预测精度。 | 33 990 种无机材料。 |
| **42** | **Downlink Channel Covariance Matrix Estimation via Representation Learning with Graph Regularization** | 使用 **Gaussian RBF kernel** 进行 **UL→DL** 映射，加入 **Lipschitz 正则** 与 **图正则化**，误差指标全线优于基准。 | FDD massive MIMO 仿真。 |
| **43** | **GAN for Imputing Sparse Learning Performance** | 基于 **GAIN** 框架的 **3‑维张量**（学习者×题目×尝试）插值，加入 **CNN** 编码/解码与 **最小二乘** 损失。 | 6 大 ITS 数据集（AutoTutor、ASSISTments）。 |
| **53** | **Regularized Multi‑Decoder Ensemble
