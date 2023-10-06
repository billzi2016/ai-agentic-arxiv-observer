# 2023-10-02 · cs.LG · Part 1/1

> 论文数：88 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑10‑02 cs.LG 论文动态报告**  
（共 88 篇，依据标题+摘要，严格不增补信息）

---

## 1. 本日热点研究方向概览  

| 方向 | 代表性子主题 | 关键技术/模型 |
|------|--------------|---------------|
| **差分隐私与安全学习** | 动态裁剪阈值、隐私‑效用权衡 | 在线敏感度优化 (DP‑SGD) |
| **生成模型×逆问题 / 逆向工程** | Wasserstein GAN 与 ES‑MDA、扩散模型逆问题、Prompt‑tuning 逆向、噪声注入灰箱建模 | WGAN‑GP、ES‑MDA、Latent Diffusion、P2L、噪声注入 |
| **药物发现 & 分子生成** | 目标感知片段提取、动态词汇更新 | GEAM 框架 |
| **OOD 与模型外推行为** | 常数外推、线性‐Transformer 简化模型、梯度下降相位分析 | 常数最优解 (OCS)、Linear Transformer、三次映射相位图 |
| **对比学习与特征几何** | Supervised‑Contrastive loss、CCA 系列、SSL 与 CCA 统一 | SCL、原型‑对比、Deep CCA、Unconstrained CCA |
| **图神经网络创新** | 动态消息策略、负伪标签、可解释维度、图‑ODE、图‑Transformer、局部‑重排 | GIN、GCN+Neural‑ODE、NP²E、DINE、DINE、K‑尺度、Locality‑Aware Rewiring |
| **大模型可解释性 & 迁移** | 表征工程、等变适配、跨模态 CLIP、参数隔离持续学习 | RepE、Equivariant Adaptation、CLIP‑Analysis、Elephant 激活 |
| **联邦学习 & 分布式优化** | 梯度稀疏化、窗口模型平均、多任务多代理、非交换式 Conformal、加密/隐私‑HE 剪枝 | MiCRO、WIMA、FedRR、Non‑Exchangeable Conformal Risk Control、Artemis |
| **强化学习 & 核心算法** | 离线 RL 悲观价值迭代、QAP 深度 RL、批次适配性、样本效率下界 | PNLSVI、Double‑Pointer Net、多批次 RL 框架 |
| **理论分析 & 基础统计** | 有限秩 Kernel Ridge、核回归误差、离散对数梯度极限、梯度下降动力学 | 有限秩 KRR, Gradient‑Concentration, 三次映射 |
| **多模态与时间序列** | 金融多模态 Transformer、时序对抗、OT Barycenter、时间序列预测 | Modality‑aware Transformer、Energy‑Guided Barycenter、TACTiS‑2 |
| **行业应用** | 5G 路径损耗、列车系统负载均衡、能源排放预测、火灾处方、建筑损伤检测、加密货币投资、医疗影像解释、猴痘症状诊断 | SVR/CBR/XGBR、GBR/ADA‑Boost、CNN‑based Emissions, etc. |

> **总体趋势**：  
> 1) **隐私‑效用的自适应机制**（如动态裁剪阈值）正从离散网格搜索转向可微分学习；  
> 2) **生成模型与逆问题的深度融合**（GAN+ES‑MDA、Diffusion+Prompt‑tuning）成为提升逆向推断与样本稀缺情形的主流手段；  
> 3) **图神经网络的消息传递正向更灵活**（节点自选“听/广播”等策略、负伪标签、维度可解释化），显示出对不确定图结构的鲁棒性提升；  
> 4) **大模型的可解释性和等变适配**（RepE、Equivariant Adaptation）逐步进入实际部署阶段；  
> 5) **分布式/联邦学习从通信压缩向稳健聚合（窗口平均）与安全检测（非交换式 Conformal、FedRR）扩展**。  

---

## 2. 代表性工作详解（按方向组织）

### 2.1 差分隐私学习  
| 编号 | 核心贡献 | 方法亮点 | 评估与实验 |
|------|----------|----------|------------|
| **[1] Online Sensitivity Optimization in Differentially Private Learning** | 将梯度裁剪阈值设为可学习参数，利用梯度下降共同优化阈值与模型权重，几乎不增加隐私开销。 | 将阈值与损失函数建立闭式关系，使其可以直接参与梯度更新；无需在隐私预算内进行网格搜索。 | 在多数据集、模型规模、隐私 ε 上对比固定阈值、已有自适应策略，表现相当或更佳。 |

> **意义**：消除传统 DP‑SGD 对裁剪阈值的手动调参，开启“端到端”隐私训练范式。

### 2.2 生成模型与逆问题  
| 编号 | 任务 | 关键技术 | 主要发现 |
|------|------|----------|----------|
| **[2] Subsurface Characterization using Ensemble‑based Approaches with Deep Generative Models** | 逆推地下水导水率 **K** 场 | WGAN‑GP 生成高维 **K** 场 → ES‑MDA 在潜在空间同化观测 | 对比变分逆问题，深生成‑集成方法在通道/裂缝场上更准，且集成逼近多模态目标函数。 |
| **[24] Prompt‑tuning latent diffusion models for inverse problems** | 超分、去模糊、修复等成像逆问题 | 在潜空间逆向扩散期间同步优化文本嵌入（Prompt‑tuning）+投影约束 | 与传统空提示或像素‑Diffusion 方法相比，P2L 在 PSNR/SSIM 上提供显著提升并抑制伪影。 |
| **[53] The Benefit of Noise‑Injection for Dynamic Gray‑Box Model Creation** | 灰箱热交换器模型 | 在训练数据上注入高斯噪声，提高模型对未建模动力学的鲁棒性 | RMSE 从 0.68 °C 降至 0.27 °C，验证噪声注入对动态模型准确性的提升。 |
| **[54] Nowcasting day‑ahead marginal emissions using multi‑headed CNNs and deep generative models** | 预测电网边际排放 | 多头 CNN + 生成模型生成排放情景 | 在真实 ISO 数据上实现近实时排放预报，为碳‑调度提供基础。 |

### 2.3 药物发现与分子生成  
| 编号 | 目标 | 创新点 | 成果 |
|------|------|--------|------|
| **[3] Drug Discovery with Dynamic Goal‑aware Fragments** | 目标属性导向的分子片段生成 | 用信息瓶颈自动抽取目标相关片段 → 动态更新词汇表 | 在多项药物筛选基准（如 DRD2、JAK2）中提升 Top‑k 命中率，且代码已开源。 |

### 2.4 OOD 行为与模型外推  
| 编号 | 关键发现 | 理论/实验支撑 |
|------|----------|---------------|
| **[4] Deep Neural Networks Tend To Extrapolate Predictably** | 在高维 OOD 输入下，网络预测趋向常数，且该常数逼近 **Optimal Constant Solution (OCS)**。 | 在 8 种数据集、CIFAR‑10‑C、ImageNet‑R、不同 loss、CNN 与 Transformer 上实验验证；理论上在深层均匀 ReLU 网络中证明。 |
| **[20] Linear attention is (maybe) all you need (to understand transformer optimization)** | 通过浅层线性 Transformer 回归任务捕捉 Transformer 训练动态，复现多种已知训练现象。 | 说明线性化模型可作为理解大型 Transformer 优化的“可解释原型”。 |
| **[78] From Stability to Chaos: Analyzing Gradient Descent Dynamics in Quadratic Regression** | 梯度下降在二次回归中的五大相位（单调、Catapult、周期、混沌、发散），并提出轨迹平均可稳住测试误差。 | 通过三次映射理论与数值实验，阐明非单调阶段训练的潜在优势。 |

### 2.5 对比学习、CCA 与表示几何  
| 编号 | 贡献 | 关键方法 | 实验 |
|------|------|----------|------|
| **[5] Engineering the Neural Collapse Geometry of Supervised‑Contrastive Loss** | 通过在每批次加入“原型”(固定嵌入) 调控 SCL 学到的特征几何，连接到 CE‑Loss 与固定分类器的等价。 | 在 CIFAR‑10/100 等视觉基准上验证特征对齐效果。 |
| **[9] Understanding Transferable Representation Learning and Zero‑shot Transfer in CLIP** | 形式化 CLIP 的跨模态对齐机制，提出改进的 CLIP‑type 结构获得更好零样本性能。 | 在 ImageNet‑R、CoCo 等基准上超越原 CLIP。 |
| **[17] Unconstrained Stochastic CCA: Unifying Multiview and Self‑Supervised Learning** | 通过无约束目标函数将 CCA、PLS、Deep CCA 统一，使用 SGD 加速收敛；首次在 UK‑Biobank 大规模数据上进行 PLS 分析。 | 在标准 CCA、Deep CCA 基准上取得更高相关系数和更快收敛。 |

### 2.6 图神经网络与图结构创新  
| 编号 | 任务 | 方法要点 | 结果 |
|------|------|----------|------|
| **[8] Integration of Graph Neural Network and Neural‑ODEs for Tumor Dynamic Prediction** | PDX 肿瘤生长动态预测 | 双部图卷积 + Neural‑ODE 建模横向（基因）与纵向（时间）交互 | 相比经验模型显著提升 R²，展示跨模态图‑ODE 的潜力。 |
| **[11] Distilling Influences to Mitigate Prediction Churn in Graph Neural Networks** | 预测 churn (模型间预测不一致) | 引入 Influence Difference (ID) 指标 → DropDistillation (DD) 用边删除扰动匹配教师模型 | 在 6 项节点分类基准上降低 churn 并提升整体精度。 |
| **[21] NP²L: Negative Pseudo Partial Labels Extraction for Graph Neural Networks** | 负伪标签提升 GNN 学习 | 通过非重叠的负伪标签构建签名图，增强消息传递 | 在链接预测与节点分类上取得 SOTA。 |
| **[30] DINE: Dimensional Interpretability of Node Embeddings** | 提升嵌入维度可解释性 | 通过全局可解释度度量并 retrofit 现有嵌入 | 在合成与真实图上保持任务性能的同时显著提升解释度。 |
| **[42] Cooperative Graph Neural Networks** | 动态节点策略 (听、广播、隔离) | 将每个节点视作玩家，策略由状态决定 | 在人造与真实数据上展示更高的鲁棒性与信息流控制。 |
| **[68] Deep Insights into Noisy Pseudo Labeling on Graph Data** | 误标签对图学习的影响分析 | 给出置信阈值与多视图一致性的误差上界 | 提出高置信度+多视图筛选的谨慎伪标签方案，实验表明显著提升。 |
| **[75] Locality‑Aware Graph‑Rewiring in GNNs** | 解决 over‑squashing 与稀疏性 | 设计局部感知的序列化重连操作，兼顾信息流与稀疏度 | 在多种基准上匹配或超越已有重连方法。 |
| **[80] Transformers are efficient hierarchical chemical graph learners** | Subgraph‑级别的图 Transformer | SubFormer 以子图为 token，结合 MP‑机制降低二次代价 | 在分子属性预测上达到 SOTA 同时训练时间仅数分钟。 |

### 2.7 大模型可解释性、等变与迁移学习  
| 编号 | 主题 | 创新 | 实验 |
|------|------|------|------|
| **[31] Towards guarantees for parameter isolation in continual learning** | 参数隔离在持续学习中的理论保证 | 通过分析损失景观几何，统一多种参数隔离方法，给出忘记上限 | 在标准 CL 任务上提供首个形式化的忘记上界。 |
| **[36] From Bricks to Bridges: Product of Invariances to Enhance Latent Space Communication** | 将多组不变性显式嵌入潜空间，支持模型拼接/融合 | 构造不变性乘积空间，无需预先知道目标不变性 | 在分类、重建、零样本拼接实验中显著提升相似度与性能。 |
| **[37] ScaLearn: Simple and Highly Parameter‑Efficient Task Transfer by Learning to Scale** | 任务适配只学习少量缩放系数 | 通过线性放大源任务适
