# 2025-11-14 · cs.LG · Part 1/1

> 论文数：96 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑11‑14  cs.LG 每日研究动态报告  

**数据来源**：当日 arXiv cs.LG 类别（共 96 篇）所有标题与摘要。  
**撰写原则**  
- 完全基于摘要，严禁虚构信息。  
- 专有名词、模型、数据集、算法名称均保留原英文。  
- 结构化呈现：热点主题 → 代表性工作 → 创新方法 → 值得关注的趋势。  
- 对每篇论文给出 **核心贡献、技术要点、实验场景/数据集、主要实验结论**。  
- 兼顾学术深度与科普可读性，使非专业读者也能把握要旨。  

---  

## Ⅰ. 当日热点主题概览  

| 序号 | 主题 | 涉及篇数 | 研究焦点 |
|------|------|----------|----------|
| 1 | **图机器学习（GNN 与图算法）** | 13 | 图表示学习、图注意力、图核、图隐私、图重构、图聚类、图未学习安全等。 |
| 2 | **大语言模型（LLM）微调/推理/安全** | 14 | 单语言模型的任务微调、推理加速、模型合并、对齐、可信度、攻击与防御、代价感知调度等。 |
| 3 | **强化学习与层次/多阶段决策** | 7 | 目标‑条件层次 RL、零样本协作、空间‑强化学习、机器人定位、航天轨迹、混合策略、带约束的多臂赌博。 |
| 4 | **生成式模型与概率推断** | 6 | 扩散/流匹配生成、生成模型量化、速率‑时序采样、概率电路、生成式条件模型、可解释的多标记预测。 |
| 5 | **分布式学习（联邦/分散）与隐私** | 8 | 联邦聚类、联邦早停、半中心化通信、能量收集 FL、客户端隐私图聚合、稳健的离线 RL、对抗防御、有效的无标签利用。 |
| 6 | **鲁棒性、对抗安全与公平** | 9 | 对抗性训练在领域适应、KL 对称化、鲁棒指标（VC、Volatility）、对抗性检测、可信度‑约束 RL、全局公平聚类、误差分解、模型提取攻击、透明‑安全权衡。 |
| 7 | **跨学科应用（金融、气候、材料、生物、医学）** | 9 | 单元测试生成（Go）、电网停电预测、晶体缺陷分割、聚合物属性预测、降水预报、癌症早筛、材料力场、脑‑EEG 表示、遥感气象等。 |
| 8 | **训练优化、硬件加速与编译** | 10 | 大模型训练优化、虚拟宽度网络、零阶优化、MiBA 路由、图卷积加速、稀疏卷积、编译‑微内核、动态温度调度、子空间旋转、数学框架（sheaf cohomology）等。 |
| 9 | **理论分析与新数学工具** | 4 | Tsallis‑INF 最优证明、Self‑Attention 动力学多稳态、Simplicial Covering Dimension、Sheaf Cohomology for Predictive Coding。 |

> **整体趋势**：图机器学习继续向“结构化隐私”“全图重建攻击”与“图核多尺度”扩展；LLM 生态从单一模型向**多模型协同、成本感知**和**可解释/可信**方向深化；强化学习在**层次化、零样本协同**与**跨任务统一**上取得可观进展；分布式学习在**隐私、通信效率和早停**方面涌现新范式；生成模型方面，**流匹配**正取代传统扩散以提升采样速度，并伴随**量化压缩**技术进入边缘设备。  

---  

##Ⅱ. 主题一：图机器学习与图算法（13 篇）

| # | 论文 | 核心贡献 | 方法亮点 | 实验/数据 | 关键结论 |
|---|------|----------|----------|----------|----------|
| **5** | **Graph Attention Network for Predicting Duration of Large‑Scale Power Outages** | 首个基于 **GAT** 预测自然灾害导致的大规模停电时长。 | 采用 **无监督预训练 → 半监督学习** 两阶段结构；对 501 个县的 4 场飓风数据进行训练。 | 与 XGBoost、Random Forest、GCN、普通 GAT 比提升 2%‑15%。 | 达到 >93% 准确率，证明空间依赖与异质性可通过 GAT 有效捕获。 |
| **13** | **Enhancing Graph Representations with Neighborhood‑Contextualized Message‑Passing** | 提出 **NCMP** 框架，用 **邻域上下文** 丰富传统 GNN 信息流。 | 在 **SINC‑GCN** 中实现 **Soft‑Isomorphic NCMP**；保留注意力的上下文特性。 | 在合成与公开基准（包括图属性预测）上验证。 | 在大多数基准上显著超越卷积/注意力基准，尤其在图属性预测上提升显著。 |
| **14** | **Echoless Label‑Based Pre‑computation for Memory‑Efficient Heterogeneous Graph Learning** | 解决 **HGNN** 预计算中的标签回声（label leakage）问题。 | 引入 **PFEP**：分区‑回声消除传播；配合 **APS** 与 **PostAdjust** 缓解信息损失。 | 大规模异构图公开数据。 | 在保持内存效率的同时显著提升预测性能；兼容任意消息传递层。 |
| **25** | **Dynamic Deep Graph Learning for Incomplete Multi‑View Clustering** | 为 **IMVC** 引入 **动态图学习** 与 **Masked Graph Reconstruction Loss**。 | 动态视图‑特定图结构、全局缺失鲁棒图、对比学习；掩码重构降低梯度噪声。 | 多个多视图数据集。 | 超越静态 KNN 图构建方式，显著提升聚类纯度与鲁棒性。 |
| **33** | **Heterogeneous Attributed Graph Learning via Neighborhood‑Aware Star Kernels** | 提出 **NASK** 图核：同时捕获 **数值 & 类别属性** 与 **多尺度邻域**。 | 利用 **Gower 相似度 exponential** 与 **WL‑star 子结构**；理论正定性证明。 | 11 个属性图 + 4 大规模真实图基准。 | 在 16 项基准中统一超越 9 种 GNN 与 7 种传统核方法。 |
| **38** | **When Genes Speak: A Semantic‑Guided Framework for Spatially Resolved Transcriptomics Clustering** | 将 **LLM** 的基因语义嵌入与 **GNN** 空间邻域结合用于空间转录组聚类。 | 通过 **LLM‑驱动的基因语义向量** → **FSM（Fine‑grained Semantic Modulation）** 对空间特征进行仿射调节。 | 公共空间转录组数据集。 | 达到 SOTA 聚类指标，同步提升跨模型的插件效应。 |
| **43** | **Differentiation Strategies for Acoustic Inverse Problems** | 展示 **JAX‑FEM** 自动微分在声学逆问题中的直接梯度计算。 | 通过 **AD** 直接求解壁面阻抗；使用 **随机有限差分** 做形状优化。 | 人工噪声数据、真实声学实验。 | 以 48.1% 能量降低、30‑倍 FEM 计算量下降，实现高效逆向设计。 |
| **45** | **HealSplit: Towards Self‑Healing through Adversarial Distillation in Split Federated Learning** | 首个面向 **SFL** 的完整防御框架，涵盖 **检测‑恢复‑蒸馏** 三阶段。 | 用 **拓扑异常评分（TAS）** 在 smashed data 上构建图；**生成式恢复** + **多教师蒸馏**（Vanilla、AD Teacher）。 | 四个基准数据集，5 类攻击。 | 在全部攻击上显著超越 10 种已有防御，提升鲁棒性与检测精度。 |
| **49** | **MoCap2Radar: A Spatiotemporal Transformer for Synthesizing Micro‑Doppler Radar Signatures** | 将 **Transformer** 用于 **MoCap → Radar** 频谱合成。 | 窗口化 **Seq2Seq** 结构捕获空间标记关系与时间动态。 | 实际 MoCap 与 Radar 数据对比。 | 生成的雷达频谱在视觉与量化指标上均接近真实，计算量远低于物理模型。 |
| **55** | **Generalizing Fair Clustering to Multiple Groups** | 将 **fair clustering** 从二元组扩展到 **多保护组**。 | 证明 NP‑hard；提出 **近线性近似算法** 处理任意组数与大小。 | 多组合成与真实数据。 | 在公平聚类及公平关联聚类上获得更强近似保证，首次支持多组公平性。 |
| **58** | **Optimizing Mixture of Block Attention** | 对 **MoBA**（稀疏块注意）进行理论分析并实现 **FlashMoBA** 高效 GPU kernel。 | 建立 **信噪比模型**，指明 **更小 block + 短卷积** 有助路由精度；硬件感知实现。 | 从头训练 LLM，比较 Dense、FlashAttention‑2、FlashMoBA。 | 在小 block 场景实现最高 14.7× 加速，保持与 Dense Attention 等价的性能。 |
| **73** | **A Systematic Study of Model Extraction Attacks on Graph Foundation Models** | 首次系统评估 **GFMs**（图 + 文本预训练模型）在 **模型提取攻击（MEAs）** 下的安全风险。 | 定义 6 种攻击场景；提出轻量 **embedding 回归** 攻击。 | 7 个数据集，跨模态零样本任务。 | 攻击仅需原模型 < 1% 训练成本即可复制性能，现有防御基本失效。 |
| **75** | **Beyond the Laplacian: Interpolated Spectral Augmentation for GNNs** | 提出 **ILEs**（Interpolated Laplacian Embeddings），从 **多种图矩阵** 生成谱特征。 | 通过 **谱理论** 解释 ILEs 捕获的结构信息；在节点特征缺乏时提供补充。 | 多个真实图数据集。 | 增强的节点特征显著提升 GNN（GCN、GAT）性能，验证谱矩阵的多样性价值。 |

### 主题小结  
- **结构化隐私**：SPP‑FGC、HealSplit、GraphToxin 展示了从图结构本身进行隐私/安全防护或攻击的最新思路。  
- **表达增强**：NCMP、NASK、IELs、PFEP 等方法通过 **多视角、上下文或谱融合** 提升 GNN 表示能力。  
- **跨模态与语义**：SemST（基因语义）以及 GraphToxin（攻击）体现图学习正向与逆向的双向推动。  
- **可解释与公平**：Fair Clustering 多组扩展、NASK 正定性证明、SINC‑GCN 的邻域上下文提供了更透明的建模依据。  

---  

##Ⅲ. 主题二：大语言模型（LLM）微调、推理、对齐与安全（14 篇）

| # | 论文 | 核心贡献 | 方法细节 | 任务/数据 | 主要发现 |
|---|------|----------|----------|-----------|----------|
| **1** | **Go‑UT‑Bench: A Fine‑Tuning Dataset for LLM‑Based Unit Test Generation in Go** | 构建 **5264 对** Go 代码‑单元测试数据集，解决 LLM 在低资源语言（Golang）上单元测试生成的不足。 | 对 **Mixture‑of‑Experts** 与 **Dense Decoder** 两类 LLM 进行微调，比较微调前后在 75%+ 任务上的提升。 | 10 个开源 Go 项目（Permissive License）。 | 微调后模型在 75%
