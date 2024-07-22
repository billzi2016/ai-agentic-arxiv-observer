# 2024-07-18 · cs.LG · Part 1/1

> 论文数：64 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑07‑18 cs.LG 日度研究动态报告  
**数据来源**：本日 arXiv cs.LG 类别共 64 篇论文（标题 + 摘要）。  

---

## Ⅰ 研究热点概览  

| 热点方向 | 涉及论文（序号） | 关键技术/关键词 |
|---|---|---|
| **1. 图神经网络安全与表达** | 1、8、16 | Backdoor 攻击（Krait）、层次异构图 Transformer（HHGT）、对抗式 Counterfactual 生成（MotifCAR） |
| **2. 神经架构搜索 & 硬件协同设计** | 3、6、59 | 多目标进化 NAS（MO‑EMT‑NAS）、硬件架构+设备放置联合优化（PHAZE）、跨层 ASIC‑NN 协同搜索（BiaslessNAS） |
| **3. 时间序列建模、预测与生成** | 11、17、34、49、61 | 联合概率图模型（JointPGM）、TSLib 基准与调研、Diffusion‑based 能源时序生成（EnergyDiff）、频谱注意力（FSatten/SOatten） |
| **4. 强化学习新范式** | 7、12、18、24、30、46、48 | 分布式 RL（PG‑Rainbow、Ensemble++、Random Latent Exploration）、目标对齐（Discount vs Total Return）、几何主动探索（GAE）、符号世界模型、乐观 Q‑learning |
| **5. 大模型压缩、加速与硬件实现** | 9、23、52、54 | 压缩模型行为差异（Compressed models are NOT miniature）、线性插值重建（LIAR）、GPU 性能预测（NeuSight）、SRAM‑注意力加速（Tenstorrent Grayskull） |
| **6. 多模态/基础模型的应用与解释** | 10、25、28、58、60 | 空间转录组预测（SpaDiT）、零样本神经符号推理（Open‑World Visual Reasoning）、跨模型潜在空间相似性、足球动作预测、内部表征开放访问 |
| **7. 公平性、隐私与可解释性** | 13、39、53、55、62、35、44 | GPU‑检索系统（LiNR）、多语言认知障碍检测（CogniVoice）、同态加密联邦学习、NAS‑公平（BiaslessNAS）、语义原型、机制解释公理化、学习‑推迟一致性 |
| **8. OOD 检测与鲁棒性** | 5、27、36 | 非负核回归软聚类（OOD detection）、轨迹预测的 OoD 测试、物理‑引导样本重加权（P‑GASR） |
| **9. 医疗/健康信息系统** | 2、26、31、39、51 | 临床试验入组预测（TrialEnroll）、动态特征获取（Conditional Mutual Info）、Indic QA 多语言基准、认知障碍评估、可解释生存分析（CoxSE） |
| **10. 边缘计算 & V2X 通信** | 4、56 | RIS‑辅助车载边缘计算（DRL‑DDPG/MADDPG）、事件触发 URLLC 资源分配（RL） |

> **总体趋势**：  
> 1. **跨模态、跨任务的统一表示学习**（图‑时序‑多语言‑视觉）正成为新热点；  
> 2. **安全与公平并重**：从图模型后门到大模型压缩再到公平 NAS，安全、隐私、偏见的综合考量日益重要；  
> 3. **硬件‑算法协同共设计**进入成熟期，尤其在 **GPU / ASIC / RIS** 及 **向量指令** 上的专用加速；  
> 4. **强化学习的理论与实践桥接**（分布式、目标对齐、抽象）持续深化，推动更高效的探索与样本利用。  

---

## Ⅱ 代表性工作深度剖析（按热点方向）

### 1. 图神经网络安全与表达  

| 论文 | 核心贡献 | 方法亮点 | 实验/任务 |
|---|---|---|---|
| **[1] Krait** | 首次系统化研究 **Graph Prompt Tuning** 的后门攻击，提出隐藏在图提示中的后门 (backdoor)。 | - **Label Non‑Uniformity Homophily**：模型无关的候选节点筛选度量，显著降低搜索成本。<br>- 三类可定制触发生成方式；<br>- **Centroid Similarity‑based loss** 使攻击既高效又隐蔽。 | 4 真实图数据，仅 0.15%‑2% 训练节点被投毒，单节点攻击成功率 100%。在黑盒设置、不同 GNN Backbone、转移学习场景均表现出强攻击力。 |
| **[8] HHGT** | 为 **异构信息网络** 设计 **Hierarchical Heterogeneous Graph Transformer**，克服传统 HGNN 语义混淆与过平滑。 | - **(k,t)‑ring 邻域**：按距离划分 k‑ring 再按类型划分子组，保留距离‑类型层次信息。<br>- **Type‑level Transformer** + **Ring‑level Transformer** 双层聚合。 | 在 ACM、DBLP、IMDB 等数据上，节点聚类 NMI 提升至 **+24.75%**，ARI **+29.25%**。 |
| **[16] MotifCAR** | 将 **Motif‑Consistent Counterfactual** 与 **GAN‑Refinement** 结合，用于 **图级异常检测**。 | - 生成原始 counterfactual：把目标图的核心 motif 与另一图的上下文子图拼接。<br>- **GAN‑优化器** 保证四大属性（Realism、Validity、Proximity、Sparsity）。 | 在 MUTAG、PROTEINS 等基准上，指标显著优于仅使用 Edge‑Flip 的对抗方法。 |

**小结**：这三篇工作共同揭示了 **图模型的安全脆弱性**（后门、异常检测）与 **表达提升的结构创新**（层次化 Transformer），表明图神经网络在安全、可解释和异构场景中的研究热度持续上升。

---

### 2. 神经架构搜索 & 硬件协同设计  

| 论文 | 核心贡献 | 方法亮点 | 实验/任务 |
|---|---|---|---|
| **[3] MO‑EMT‑NAS** | 首次在 **不同数据集的多任务** 场景下进行 **多目标** NAS，解决“小模型陷阱”。 | - **Evolutionary Multi‑Tasking** 框架，实现跨任务 **架构知识迁移**。<br>- 引入 **auxiliary objective** 保持大模型精度。<br>- 并行化超网络训练/验证，加速 59.7%‑77.7%。 | 7 数据集、2‑4 任务组合，Pareto 前沿表现优于单任务 MO‑NAS 与传统 MT‑NAS。 |
| **[6] Integrated Hardware Architecture & Device Placement Search (PHAZE)** | **硬件微架构** 与 **设备放置** 同时搜索，首次将 **ILP** 与 **DP**（动态规划）结合。 | - 搜索张量/向量单元数、维度、On‑/Off‑chip memory。<br>- 对每个硬件配置，用 **整数线性规划** 求最优算子调度。<br>- 将调度结果喂入 DP 决定 **数据、管线、张量并行** 的混合方案。 | 在 LLaMA、GPT‑3 等大模型上，吞吐量超 TPUv4、Spotlight 框架。 |
| **[59] Automated & Holistic Co‑design of NN & ASIC for In‑Pixel Intelligence** | 用 **多目标贝叶斯优化** 同时搜索 **神经网络** 与 **ASIC** 版图，实现像素级实时特征提取。 | - 将 **Neural Architecture Search** 与 **ASIC 综合**（时延、功耗、面积）闭环。<br>- 通过 **跨域反馈** 捕捉硬件‑算法耦合。 | 在放射线探测 ASIC 场景，发现数组 Pareto‑optimal 设计，满足纳秒延迟、亚毫瓦功耗。 |

**小结**：从 **跨任务多目标 NAS** 到 **硬件‑软件协同搜索**，本日的工作体现出 **“算法‑硬件共进化”** 的强烈趋势。特别是 **ILP‑DP** 的组合以及 **贝叶斯多目标优化** 已经在实际大模型（LLM）与极端边缘芯片上取得实效。

---

### 3. 时间序列建模、预测与生成  

| 论文 | 核心贡献 | 方法亮点 | 实验/任务 |
|---|---|---|---|
| **[11] JointPGM** | 提出 **统一概率图模型** 捕捉 **内部/跨序列相关性** 与 **时变转移分布**，用于非平稳 MTS 预测。 | - 用 **Fourier 基函数** 学习动态时间因子。<br>- **Intra‑Series Learner**（时间门）+ **Inter‑Series Learner**（多跳传播 + Gumbel‑Softmax）。<br>- 将两者融合为 **潜变量** 进行预测与重构。 | 在 6 大非平稳 MTS 数据集上，MAE / RMSE 均领先 4‑8%（SOTA 包括 DeepAR、Informer 等）。 |
| **[17] Deep Time Series Models: Survey & Benchmark** | 完整梳理 **深度时间序列模型**（41 种）并实现 **TSLib** 基准平台。 | - 按 **基本模块**（卷积、注意力、图）与 **整体架构** 分类。<br>- 统一评测 30 数据集、5 任务（预测、异常检测、分类等）。 | 评估 16 种流行模型与 6 种 foundation model，给出“模型‑任务匹配指南”。 |
| **[34] EnergyDiff** | 首个 **Diffusion‑based** 通用能源时序数据生成框架，支持分钟级分辨率。 | - **Marginal Calibration** 技术提升边缘分布对齐。<br>- 专门的 **高分辨率时序去噪网络**。 | 在 4 类能源数据（电力、热泵、光伏）上，MAE 减少 **>30%**，1‑min 分辨率尤为突出。 |
| **[49] FSatten / SOatten** | 将 **频谱空间** 与 **正交注意力** 引入 MTS 预测，取代传统 Q/K/V 线性映射。 | - **Fourier 变换 + 多头谱尺度 (MSS)** 捕获周期依赖。<br>- **Head‑Coupling Convolution** 实现邻域相似性偏置。 | 在 ETT、Electricity、Traffic 等数据集上，CRPS、MSE 均超过基于普通 Self‑Attention 的 SOTA。 |
| **[61] Long Input Sequence Network (LISN)** | 通过 **多尺度 Token** 与 **Series‑Decomposition (MPSD)**，实现 **10× 更长输入** 而不出现过拟合。 | - 将不同周期对应的 **Token 长度** 解耦，使用 **Multi‑Token Pattern Recognition (MTPR)** 捕捉多尺度模式。<br>- 计算复杂度仅 **0.22×** 传统 Transformer。 | 长序列预测（最长 2‑3 年）上，准确率提升 **38%**，训练时显著节省显存。 |

**小结**：本日时间序列研究聚焦
