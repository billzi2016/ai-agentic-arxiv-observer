# 2023-11-02 · cs.LG · Part 1/1

> 论文数：70 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑11‑02 cs.LG（机器学习）每日研究动态报告  

## Ⅰ 总体概览  

本日 70 篇论文覆盖了 **因果学习、代码缺陷预测、遥感生态建模、扩散模型、联邦学习公平性、在线/离线强化学习、图神经网络安全与公平、时序/时间序列预测、模型可解释性与可靠性、以及大模型推理加速** 等多个前沿主题。  

- **扩散模型 (Diffusion Models)**：出现 7 篇专门围绕 **采样求解、Gaussian‑Mixture 迭代、非自回归时序点过程、强化学习中的扩散、以及针对大模型推理的优化**，显示出该生成式框架正迅速渗透到生成、推理、强化学习与时序建模等任务。  
- **联邦学习 (Federated Learning)**：包括 **公平性、带约束的线性赌博、边缘设备、低轨卫星网络** 三个子方向，凸显多设备协同训练在 **公平、通信开销与异构资源** 上的实际挑战。  
- **因果与结构学习**：从 **深度因果模型的三类数据划分**、**时序因果 regime 结构学习 (CASTOR)** 到 **TRIALSCOPE 结合生物语言模型实现真实世界证据生成**，体现因果推断正从理论向大规模、跨模态应用迈进。  
- **图机器学习 (Graph ML)**：涉及 **公平图学习、比特翻转攻击、类不平衡图生成 (VIGraph)**、**链路预测鲁棒性 (RGIB)** 与 **知识图谱高效传播 (TAGNet)**，说明 **安全、可靠与公正** 已成为图网络研究的核心考量。  
- **时序与时间序列**：**深度双重下降 (Deep Double Descent) 对 Transformer 训练的洞察**、**基于扩散的异常检测**、**非自回归扩散点过程 (ADD‑THIN)** 以及 **决策导向的库存路由学习**，凸显 **训练范式、模型鲁棒性与端到端优化** 正在重塑时序预测的技术栈。  
- **大模型推理与量化**：**FlashDecoding++**、**AWEQ**、**Tensor Trust** 数据集、**DP‑Mix**、**TEXP 层** 等工作展示了从 **硬件加速、后训练量化、隐私保护数据增强** 到 **安全对抗** 的完整生态。  

下面将按照 **主题聚类 → 代表性工作 → 关键创新点 → 趋势洞察** 的结构逐一展开，保证每篇论文的核心贡献均被覆盖。  

---

## Ⅱ 主题聚类与代表性工作  

### 1. 扩散模型 – 生成、采样、推理与强化学习  
| 论文 | 任务/场景 | 关键创新 | 实验/效果 |
|---|---|---|---|
| **Bridging the Gap: Addressing Discrepancies in Diffusion Model Training for Classifier‑Free Guidance** (4) | 生成模型的 classifier‑free guidance 采样 | 重新设计训练损失，使训练目标与高 guidance scale 采样行为对齐；在 CIFAR‑10 上显著降低 FID，且对 guidance scale 更鲁棒 | 在 Stable Diffusion 微调实验中也验证了同样提升 |
| **Gaussian Mixture Solvers for Diffusion Models** (5) | 采样求解 (SDE/ODE) | 通过在每一步估计一阶到三阶矩并用 **广义矩方法** 拟合 **Gaussian Mixture** 转移核，突破传统单 Gaussian 假设的限制 | 在多种扩散模型上提升图像质量和笔触合成，代码已公开 |
| **Non‑Autoregressive Diffusion‑based Temporal Point Processes for Continuous‑Time Long‑Term Event Prediction** (18) | 长期时序事件预测 (连续时间) | 将离散的事件序列映射到欧氏空间，使用 **非自回归** 扩散去噪网络一次性生成完整序列，首次将扩散模型用于 TPP | 在标准 TPP 基准上超过最先进的自回归模型 |
| **Add and Thin: Diffusion for Temporal Point Processes** (27) | 同上，提升长序列预测 | **ADD‑THIN** 采用 **Add‑&‑Thin** 操作对离散+连续混合数据进行去噪，兼容离散 timestamp 与 continuous marks | 在合成与真实数据集上在密度估计上匹配 SOTA，在预测上显著领先 |
| **Diffusion Models for Reinforcement Learning: A Survey** (34) | RL 中的扩散模型综述 | 系统归类 **扩散在 RL 中的角色**（policy 采样、探索、奖励建模等），并提供挑战与未来方向 | 为后续算法设计提供参考框架 |
| **FlashDecoding++: Faster Large Language Model Inference on GPUs** (38) | LLM 推理加速 | 解决 **partial‑softmax 同步、平坦 GEMM** 低效、静态 dataflow** 三大瓶颈；提出 **异步 softmax、双缓冲 flat GEMM、启发式 dataflow** | 在 NVIDIA 与 AMD GPU 上分别实现最高 4.86×、2.18× 加速 |
| **DreamSmooth: Improving Model‑based Reinforcement Learning via Reward Smoothing** (57) | MBRL 中的奖励预测 | 通过学习 **时间平滑的奖励** 而非瞬时奖励，缓解稀疏/不确定奖励对规划的负面影响 | 在长程稀疏奖励任务上取得 SOTA，且不影响常规基准表现 |

**共性**：这些工作均把 **扩散的去噪逆过程** 视为 **强大的概率建模工具**，并分别从 **采样效率（GMS）**、**任务适配（非自回归 TPP）**、**跨模态推理（RL、LLM）** 以及 **硬件实现（FlashDecoding++）** 四个维度推进。  

**亮点差异**：  
- (5) 通过 **Gaussian Mixture** 拓展了逆转移核的表达力；  
- (18、27) 将扩散从 **图像/连续空间** 扩展到 **离散+连续混合的时序点过程**；  
- (4) 直接对 **classifier‑free guidance** 的训练目标进行校正，解决了 **scale‑w 导致的模式坍缩**；  
- (38) 把 **LLM 推理** 的瓶颈抽象为 **矩阵运算调度**，为工业部署提供了可落地的加速方案。  

---

### 2. 联邦学习 – 公平性、约束、异构资源与卫星网络  
| 论文 | 目标/场景 | 创新技术 | 实验/结果 |
|---|---|---|---|
| **Dynamic Fair Federated Learning Based on Reinforcement Learning** (6) | 通过 **α‑fairness** 在聚合阶段实现设备间公平性 | 将 **强化学习** 用于动态调节客户端权重，实时平衡公平度与全局性能 | 在多个异构数据集上比 SOTA 更好地兼顾整体精度、收敛速度与公平性 |
| **Federated Linear Bandits with Finite Adversarial Actions** (10) | 联邦线性赌博 (bandits) | **FedSupLinUCB**：融合 SupLinUCB 与 OFUL，提供 **order‑optimal** regret 与通信开销 (同步/异步两种控制) | 在合成与真实数据集上验证理论界限 |
| **Federated Learning on Edge Sensing Devices: A Review** (32) | 边缘传感设备的 FL 综述 | 系统梳理 **FL 框架、软硬件平台、感知应用**，并讨论 **隐私、算力、带宽** 挑战 | 为后续研究指明了 **感知‑FL 接口** 与 **跨域数据协同** 的关键点 |
| **FedSN: A Federated Learning Framework over Heterogeneous LEO Satellite Networks** (60) | LEO 卫星上进行 FL | 引入 **子结构模型** 适配不同算力/存储的卫星，配合 **伪同步聚合** 抵消模型时滞 | 在空间调制识别与遥感图像分类任务上优于现有基线，显著降低通信/计算开销 |
| **High‑dimensional Linear Bandits with Knapsacks** (43) | 结合背包约束的高维线性赌博 | **在线硬阈值** 与 **原始‑对偶** 组合，实现 **对维度对数** 的 regret | 实验证明在大特征维度下仍保持优秀的资源遵守能力 |

**共性**：所有工作都 **围绕通信‑计算‑公平三要素** 进行设计，**强化学习**、**稀疏估计**、以及 **模型切分** 成为解决 **异构资源** 的主要技术手段。  

**亮点差异**：  
- (6) 通过 **RL 动态调参** 将公平性直接映射到 **聚合权重**，实现端到端的公平优化；  
- (10、43) 在 **线性赌博** 场景提供 **严格的 regret 上界**，并给出 **通信成本** 的闭式表达；  
- (60) 特别针对 **卫星通信窗口短** 的物理限制，提出 **伪同步** 与 **子结构** 两大创新。  

---

### 3. 因果结构学习与真实世界证据生成  
| 论文 | 任务 | 创新点 | 结果 |
|---|---|---|---|
| **A Review and Roadmap of Deep Causal Model from Different Causal Structures and Representations** (1) | 对 **深度因果模型** 的系统梳理 | 将因果数据划分为 **definite / semi‑definite / indefinite** 三类，并给出对应的 **数据集、任务、研究路线图** | 为后续跨模态因果模型提供统一概念框架 |
| **Causal Temporal Regime Structure Learning (CASTOR)** (50) | 多阶段时序因果结构学习 | **EM** 框架同时学习 **regime 划分** 与 **DAG**，并提供 **identifiability** 证明 | 在合成及真实金融/神经数据集上显著优于传统单‑regime 方法 |
| **TRIALSCOPE: A Unifying Causal Framework for Scaling Real‑World Evidence Generation with Biomedical Language Models** (40) | 基于 EMR 的真实世界证据 (RWE) 生成 | 将 **生物医学 LLM** 与 **因果推断**（倾向得分、Denoising）结合，自动结构化临床文本并进行 **confounder 调整** | 在 100 万癌症患者数据上复现肺癌 RCT 效果，并模拟胰腺癌试验 |

**共性**：从 **概念层面的因果数据划分**、**时序因果 regime 的自动发现**，到 **实际医疗文本的因果推断**，展示了 **深度因果方法正从理论走向工业级、跨模态应用** 的趋势。  

**亮点差异**：  
- (1) 侧重 **数据层面的重新定义**，提供 **roadmap**，对整个社区的研究方向具有指导意义。  
- (50) 将 **regime 变化** 与 **DAG 结构** 同时捕获，克服传统稳态假设。  
- (40) 将 **大型语言模型** 融入 **因果处理**，实现 **规模化 RWE**，并提供 **模拟未进行的临床试验** 能力。  

---

### 4. 图神经网络的安全、可解释与不平衡学习  
| 论文 | 场景 | 创新 | 实验 |
|---|---|---|---|
| **Dynamic Fair Federated Learning Based on Reinforcement Learning** (6) | **公平聚合** – 交叉领域 | 已在联邦学习章节说明，此处重复列出以示其在图学习中也适用。 |
| **Injectivity Bit Flip Attack** (33) | **权重量化比特翻转攻击** | 首个针对 **GNN** 量化模型的 **Bit‑Flip** 攻击，破坏 **WL 测试** 表达力，仅翻转极少位即可将预测随机化 | 在多种图属性预测任务上验证攻击效率 |
| **Robust Graph Information Bottleneck (RGIB)** (30) | **双向边噪声鲁棒链接预测** | 将 **信息瓶颈** 拓展为 **RGIB**，解耦拓扑、标签与表示之间的相互依赖；提出 **RGIB‑SSL** 与 **RGIB‑REP** 两种实现 | 在六个噪声场景下显著提升稳定性 |
| **VIGraph** (28) | **类不平衡节点分类** | 基于 **Variational GAE** 的 **生成式自监督学习**，在 **latent space** 直接生成少数类节点，配合 **跨视图对比学习** 与 **邻接矩阵重建** | 在多种不平衡图数据上优于 SMOTE‑based 方法 |
| **TAGNet** (17) | **Knowledge Graph Reasoning** | 只在 **固定窗口** 内聚合路径信息，复杂度与层数无关，实现 **90% 消息削减** 同时保持竞争性能 | 在 FB15k‑237、WN18‑RR 等 KG 数据集上验证 |
| **Better with Less: Data‑Active Graph Pre‑training (APT)** (19) | **图预训练** | **图选择器** 基于 **预测不确定性** 挑选最具信息的子图，配合 **渐进式记忆** 形成 **少量高质量数据** 的预训练管线 | 在 OGB‑MolPCBA、OGB‑Arxiv 等下游任务中，以更少数据实现更好效果 |

**共性**：**安全**（比特翻转、噪声鲁棒）、**公平**（联邦学习层面的公平权重）、**数据效率**（VIGraph、APT） 成为图学习的三大热点。  

**亮点差异**：  
- (33) 首次从 **量化硬件** 角度分析 GNN 脆弱性，突显 **硬件层面安全** 的必要性。  
- (30) 将 **信息瓶颈** 原理系统化为 **RGIB**，兼顾 **自监督** 与 **显式重参数化** 两种实现。  
- (28) 通过 **Variational GAE** 直接在潜在空间生成少数类节点，避免了传统 **SMOTE** 的图结构破坏。  

---

### 5. 时序 / 时间序列预测、异常检测与长程规划  
| 论文 | 任务 | 创新 | 结果 |
|---|
