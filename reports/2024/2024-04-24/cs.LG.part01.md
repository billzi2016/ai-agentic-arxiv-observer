# 2024-04-24 · cs.LG · Part 1/1

> 论文数：51 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑04‑24 cs.LG 研究动态报告  
（共 51 篇论文，全文基于摘要信息撰写，未作任何捏造或推断）

---

## 一、热点方向概览

| 方向 | 代表性论文 | 关键技术/关键词 |
|------|------------|-----------------|
| **去中心化/隐私保护的联邦学习** | 1、4、9、30、31、44 | Swarm Learning、Label Correlation、子网络推断、逐元素聚合、稀疏‑to‑稀疏、模糊粒子群 |
| **长序列建模与状态空间模型（SSM）** | 20、29、38 | Mamba、Bi‑Mamba+、ST‑MambaSync、S4/Hyena 系列、时空融合 |
| **不平衡（长尾）分类** | 2 | 长尾分类 taxonomy、特征/分类器分析、性能指标 |
| **基于物理先验的强化学习** | 5 | Differential RL、Hamiltonian 结构、dfPO |
| **图神经网络的自监督 & 结构感知** | 14、24、6 | Gradformer、StructMAE、正向‑逆图预测 |
| **模型不确定性与可靠性评估** | 9、12、25、32、33、45、46、50 | 贝叶斯子网络、Diffusion Schrödinger Bridge、LLM Uncertainty、BLE Distillation、层熵 |
| **对抗攻击与防御** | 8、16、22、40、41、42 | SHAP + Optimal Epsilon、GAFSI、Aegis、量子‑经典鲁棒性、Actor‑Free Critic、Over‑certainty |
| **自动化/高效推理（编译、压缩、采样）** | 21、23、25、27、30、31、50 | Speculative Decoding、Intent‑Based Tool Selection、Diffusion Bridge、OpTC、逐元素聚合、层削减 |
| **医学/健康数据建模** | 1、3、12、17、39 | 糖尿病视网膜、变分生存机器、MRI 重建、GC‑IMS 感染检测、CLABSI 竞争风险 |
| **数据合成与评估框架** | 26、28、48 | SynthEval、2D Word Embedding、Data‑centric 时间序列 |
| **大模型与多模态 AutoML** | 47、36、37 | AutoGluon‑Multimodal、真实知识冲突、Zero‑Knowledge Proof for LLMs |

> **整体趋势**  
> 1. **去中心化学习**继续突破中心服务器瓶颈，结合进化算法（BSO）或标签相关性（FedALC）提升模型收敛与隐私。  
> 2. **状态空间模型（SSM）**在长序列预测上快速取代传统 Transformer，Mamba 系列的“前向‑后向”设计与轻量化求解器成为热点。  
> 3. **不确定性/鲁棒性**被多维度渗透：从贝叶斯子网络在联邦学习中的不确定量化，到 LLM 预测置信度、以及量子‑经典模型对抗行为的比较。  
> 4. **自监督图表示**通过结构导向的掩码（StructMAE）或双视图图预测（FR‑NAS）显著提升图结构信息利用率。  
> 5. **自动化与高效推理**在大型模型部署、微控制器（OpTC）以及 speculative decoding（BASS）上实现显著的时延、能耗、GPU 利用率提升。

---

## 二、代表性工作详解

### 1. 去中心化/隐私保护联邦学习系列
| 编号 | 论文标题 | 核心贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|----------|-----------|
| **1** | **Brain Storm Optimization Based Swarm Learning for Diabetic Retinopathy Image Classification** | 将 **Brain Storm Optimization (BSO)** 融入 **Swarm Learning**，在无中心服务器的去中心化环境下实现医学影像分类。 | - 将相似客户端聚类；<br>- 基于 BSO 的概率机制让客户端在聚内/聚外协作，避免局部最优。 | 在真实糖尿病视网膜图像数据集上验证，显著提升分类效果。 |
| **4** | **Federated Learning with Only Positive Labels by Exploring Label Correlations** | 解决 **多标签联邦学习** 中仅有正标签的极端稀疏情形，引入 **Label Correlation** 进行模型提升。 | - 服务器端正则项利用类嵌入学习标签间相关性；<br>- 可选 **固定类嵌入** 只需一次通信，降低带宽。 | 在多个公开多标签数据集上实验，较现有方法显著提升。 |
| **9** | **FedSI: Federated Subnetwork Inference for Efficient Uncertainty Quantification** | 在 **个性化联邦学习** 中实现系统不确定性量化，使用 **子网络推断** 只对高方差权重做贝叶斯推断。 | - 客户端子网络 = 高方差参数 → 采样后验；<br>- 其余参数固定为确定性。 | 三个异构数据集实验表明在准确率和收敛速度上均优于传统 Bayesian/非 Bayesian FL。 |
| **30** | **An Element‑Wise Weights Aggregation Method for Federated Learning** | **逐元素聚合**（EWWA-FL）细粒度调节每个权重的贡献比例，提升全局模型鲁棒性与收敛速度。 | - 通过 **元素级加权策略** 考虑每个客户端数据分布差异；<br>- 兼容多种加权函数。 | 多基线网络与公开 benchmark 实验显示显著的精度与收敛提升。 |
| **31** | **Decentralized Personalized Federated Learning based on a Conditional Sparse‑to‑Sparser Scheme** | 提出 **稀疏‑到‑更稀疏** 训练框架 **DA‑DPFL**，在去中心化网络中显著降低能耗。 | - 动态聚合使模型参数逐步稀疏；<br>- 只保留关键信息，保证学习效果。 | 在标准去中心化联邦学习基线上实现最高 5 倍能耗下降且精度提升。 |
| **44** | **Blind Federated Learning without initial model** | 使用 **粒子群优化**（PSO）在 **模糊（blind）** 环境下训练 **模糊认知图**（Fuzzy Cognitive Maps），无需预训练模型。 | - 两种基于 PSO 的联邦学习方案；<br>- 完全“盲”初始化，直接从数据学习。 | 在多个公开数据集上实验，展示更高的准确率和精度。 |

**共性与趋势**  
- **去中心化** 替代传统中心服务器，借助区块链或直接点对点交互。  
- **通信压缩**（固定类嵌入、子网络推断、逐元素聚合）成为提升可扩展性的关键。  
- **隐私‑效率平衡** 通过 **进化/稀疏化算法**（BSO、PSO、Sparse‑to‑Sparser）降低算力需求，同时保持模型效用。

### 2. 长序列建模与状态空间模型（SSM）
| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 数据/实验 |
|------|----------|----------|----------|-----------|
| **20** | **Bi‑Mamba+: Bidirectional Mamba for Time Series Forecasting** | 在 **Mamba** 基础上加入 **双向结构** 与 **forget gate**，提升对极长依赖的捕获能力。 | - 前向 + 逆向 Mamba；<br>- “Series‑relation‑aware decider” 动态选择通道‑独立或混合 tokenization。 | 8 大真实多变量时间序列数据集，整体误差显著低于 SOTA（Transformer、Informer等）。 |
| **29** | **ST‑MambaSync: The Complement of Mamba and Transformers for Spatial‑Temporal in Traffic Flow Prediction** | 将 **Mamba** 与 **Transformer** 结合，形成 **ST‑MambaSync**，专用于交通流时空预测。 | - Mamba 作为 **注意力‑加‑ResNet** 模块嵌入 Transformer；<br>- 解释性更强，推理更快。 | 在多城市交通流数据集上达到最新精度且显著降低推理时间。 |
| **38** | **Mamba‑360: Survey of State Space Models as Transformer Alternative for Long Sequence Modelling** | 系统 **survey**，分类 SSM（Gating、Structural、Recurrent）以及在 **视觉、语言、时间序列** 等多领域的应用。 | - 汇总 S4、Hippo、Hyena、Mamba、DSS、GSS 等最新模型；<br>- 对 LRA、WikiText、ImageNet、Kinetics 等基准进行性能对比。 | 为后续研究提供完整路线图，尤其指出 **计算复杂度 O(N)** 与 **长程依赖捕获** 的平衡点。 |

**趋势解读**  
- **Mamba 系列** 正在从单向模型向 **双向+融合** 方向演进，兼顾 **记忆保留** 与 **计算效率**。  
- **SSM 与 Transformer 的混合**（如 ST‑MambaSync）成为解决 **时空耦合** 场景的主流思路。  
- **Survey（Mamba‑360）** 为社区提供了技术选型与实验基准的统一视角，推动 SSM 向更广泛的实际业务迁移。

### 3. 不平衡（长尾）分类系统综述
| 编号 | 论文标题 | 主要内容 |
|------|----------|----------|
| **2** | **A Survey of Deep Long‑Tail Classification Advancements** | 提出 **统一数学框架** 对过去几年出现的长尾分类方法进行 **taxonomy**（重采样、损失重加权、特征/分类器调节等），并对 **评估指标、收敛性、特征分布** 进行细致分析，给出 **SOTA** 方法的定量对比与未来挑战。 |

**价值**：为从事小样本学习、行业数据偏斜的研究者提供了系统参考与实验基准。

### 4. 基于物理先验的强化学习（Differential RL）
| 编号 | 论文标题 | 贡献要点 |
|------|----------|----------|
| **5** | **A Differential and Pointwise Control Approach to Reinforcement Learning** | - 将 RL 重新表述为 **连续时间控制** 的 **Hamiltonian** 双对偶结构；<br>- 提出 **Differential Policy Optimization (dfPO)**，在每个时间点对局部运动算子进行点式优化；<br>- 给出 **点式收敛** 证明与 **\(\mathcal{O}(K^{5/6})\)** regret 上界；<br>- 在 **表面建模、网格控制、分子动力学** 等科学计算任务中显著超过标准 RL 基线。 |

**创新点**：在科学计算场景下通过 **物理约束的 Hamiltonian** 把握轨迹一致性，提升样本效率。

### 5. 图神经网络的结构感知自监督
| 编号 | 论文标题 | 核心技术 |
|------|----------|----------|
| **14** | **Gradformer: Graph Transformer with Exponential Decay** | 在自注意力矩阵上施加 **指数衰减掩码**，使远节点仍可接收信息但更强调局部结构；掩码可学习以实现多头多样化。 |
| **24** | **Where to Mask: Structure‑Guided Masking for Graph Masked Autoencoders** | 提出 **StructMAE**：先对节点进行 **结构评分**（预定义或可学习），再采用 **easy‑to‑hard** 掩码顺序，使模型逐步学习重要结构。实验显示在 **无监督 + 转移学习** 上均优于现有 GMAE。 |
| **6**  | **FR‑NAS: Forward‑and‑Reverse Graph Predictor for Efficient Neural Architecture Search** | 将 **神经网络 DAG** 同时编码为 **正向图** 与 **逆向图**，使用 **双视图 GNN** 预测性能，结合 **自定义损失** 有效利用少量（50‑400）训练样本，Kendall‑tau 提升 3‑16%。 |

**共性**：通过 **图结构先验**（衰减、评分、双视图）提升自监督或 NAS 预测的精度，说明在图任务上 **结构信息仍是关键瓶颈**。

### 6. 模型不确定性、可靠性与校准
| 编号 | 论文标题 | 关键贡献 |
|------|----------|----------|
| **9** | **FedSI**（已在去中心化章节出现） | 通过 **贝叶斯子网络** 实现 **系统性不确定性量化**，子网络只对高方差参数采样后验。 |
| **12** | **Deep Learning for Accelerated and Robust MRI Reconstruction: a Review** | 回顾 **DL‑MRI** 在 **加速、鲁棒性、分布迁移** 方面的
