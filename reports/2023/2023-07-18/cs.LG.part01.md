# 2023-07-18 · cs.LG · Part 1/1

> 论文数：55 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑07‑18 机器学习（cs.LG）当日研究动态报告  
**来源：arXiv 第 1/1 部分（共 55 篇论文）**  

> 本报告严格依据各篇摘要撰写，所有模型、数据集、方法名称均保留原英文，未出现的内容不作推断。为方便非专业读者，报告在每个技术点后加入简短科普说明。  

---

## Ⅰ. 本日热点方向概览  

| 方向 | 代表性论文（篇号） | 核心关键词 |
|------|-------------------|-------------|
| **图神经网络（GNN）在推荐、药物发现与算法推理** | 1、14、52 | gSAM、GraphCL‑DTA、Neural Priority Queues |
| **自监督学习（SSL）中的投影头稀疏化** | 2 | SparseHead、对比学习、维度坍缩 |
| **训练平坦性、优化理论与可解释性** | 3、46、47、50、55 | 乐观估计、记忆定位、语义景观、CMOptimizer、ReLU 可注入性 |
| **元学习与任务抽样** | 4 | Adaptive Sampler（ASr） |
| **大模型 + 联邦学习（LLM‑FL）** | 5、22、49、18 | LLM 结合 FL、异构设备、区块链数据交换 |
| **差分隐私、标签偏差与可信数据蒸馏** | 8、12、21 | DeCoLe、DP‑decaying sums、TrustDD |
| **模型压缩/轻量化** | 6、7、13、15、31、35、36、34 | Multi‑stage NN、MLP Fusion、光谱保持剪枝、Multicalibration、Hyperbox、Zero‑cost proxies、稀疏 Gaussian 图 |
| **可解释/安全生成** | 9、29、32、42、43、44 | LFIT (Transformer)、Selective Generation、Monte‑Carlo CP、Circuit Analysis、Overthinking、Hybrid Quantum‑Classical |
| **科学计算与工程预测** | 17、44、53、41、45、54 | DiTTO、Parallel Hybrid NN、BO‑ML‑ROM、Conditional Slot Attention、PLiNIO、Dynamic Graph Transformers |
| **强化学习、属性‑Factored 世界模型** | 23、40、39、19、38 | DAFT‑RL、模仿学习 scaling law、成本特征 Bandit、延迟组合半臂、RL 交易 |
| **其他应用** | 25、26、27、28、30、33、48、50、51 | 喉癌语音检测、能效 NILM、风功率 BERT、UniTabE、持久同调过滤、量子传输逆问题、因果发现兼容性、关键动量 Adam、HAT‑CL |

> **整体趋势**：  
> - **跨模态 / 跨领域融合**（如 LLM 与联邦学习、Transformer 与物理模型、图‑记忆结构）。  
> - **从“更大”到“更稳/更解释”**：大量工作聚焦平坦最小值、稀疏投影、记忆定位，以提升模型在分布迁移和安全性方面的可靠性。  
> - **理论驱动的实用突破**：乐观估计、可注入性几何、零成本代理等理论工具直接催生新型网络结构（多阶段 NN、MLP‑Fusion）。  
> - **模型压缩与能效**：针对边缘设备的多阶段训练、MLP‑Fusion、稀疏图学习以及自动化压缩库（PLiNIO）等，呈现快速增长。  

---

## Ⅱ. 代表性工作详解（按主题）  

### 1. 图神经网络与结构化推理  
| 论文 | 核心创新 | 实验场景 |
|------|----------|----------|
| **[1] Sharpness‑Aware Graph Collaborative Filtering** | 提出 **gSAM**（graph SAM）——在 **双层优化** 框架中，外层做常规 GNN 训练，内层通过 “跳出锐利最小值” 来正则 **loss landscape 的平坦度**。理论依据：平坦极小点更具 **泛化** 能力。 | 在协同过滤任务上实验，显示出相较于普通 GNN 更好的准确率，尤其在训练‑测试分布不匹配时优势明显。 |
| **[14] GraphCL‑DTA** | 设计 **图对比学习** 框架 **GraphCL‑DTA**，在不使用额外监督的情况下学习药物的分子图表示；引入 **uniformity loss** 直接调节药物与靶标表示的 **均匀性**。 | 在 **KIBA** 与 **Davis** 两个公开药物‑靶点结合亲和力数据集上取得 SOTA。 |
| **[52] Neural Priority Queues for Graph Neural Networks** | 为 GNN 引入可微分的 **Priority Queue**（神经优先队列），满足 **记忆模块** 的四大需求；在 **CLRS‑30**（算法推理基准）和 **Long‑Range Graph Benchmark** 上验证了对 **长距离交互** 的捕获能力。 | 通过对比实验，展示在算法推理任务中显著提升准确率，且在长程图上表现优于传统 GNN。 |

> **科普**：图神经网络是把图结构（如社交网络、分子）映射到向量的模型。gSAM 通过让模型“跳出尖锐的山谷”来防止过拟合；对比学习让模型自行发现哪些节点相似，省去大量标注；神经优先队列相当于在网络里装了一个“堆”。  

### 2. 自监督学习中的投影头稀疏化  
| 论文 | 核心创新 | 实验场景 |
|------|----------|----------|
| **[2] Towards the Sparseness of Projection Head in Self‑Supervised Learning** | 通过理论分析发现 **投影头** 只需保留 **子集特征** 即可完成对比损失；提出 **SparseHead** 正则化，使投影头 **稀疏**，从而提升 **泛化**。 | 在多个 **contrastive SSL** 基线（如 SimCLR、MoCo）上加入 SparseHead，实验显示在 ImageNet、CIFAR 上均得到精度提升。 |

> **科普**：对比学习把一张图像的两个增强版拉近、其他图像推远。投影头是把特征映射到更低维空间的“桥”。SparseHead 让这座桥只保留必要的几根柱子，简化模型、提升效果。  

### 3. 训练平坦性、优化理论与可解释性  
| 论文 | 关键贡献 | 主张或发现 |
|------|----------|------------|
| **[3] Optimistic Estimate Uncovers the Potential of Nonlinear Models** | 引入 **optimistic sample size**，预测非线性模型（矩阵分解、深度全连接/卷积）在 **过参数化** 条件下能够拟合的 **最小样本量**；提出 **“宽度自由、连接成本高”** 的 DNN 设计原则。 | 实验验证宽度增大几乎不增成本，而增加连接（深度）会显著提升样本需求。 |
| **[46] Can Neural Network Memorization Be Localized?** | 通过 **gradient accounting、layer rewinding、retraining** 三种实验，证明 **记忆**（对异常样本的完美拟合）并非仅在最后几层，而是集中在 **少数神经元（≈5）**；提出 **example‑tied dropout** 可抑制记忆，显著缩小 **generalization gap**。 | 在 CIFAR‑10/100、ImageNet 上验证，记忆神经元被 dropout 后异常样本准确率从 100% 降至 3%。 |
| **[47] The Semantic Landscape Paradigm for Neural Networks** | 将 **训练动态** 抽象为 **图上的轨迹**，节点对应 **网络内部出现的算法/概念**；用 **渗透（percolation）** 解释 **grokking** 与 **规模化出现**，用 **随机游走** 解释 **神经网络标度律**。 | 通过实验展示该框架能够统一解释多种现象，提供新的理论分析视角。 |
| **[50] Promoting Exploration in Memory‑Augmented Adam using Critical Momenta** | 为 Adam 添加 **critical momentum buffer**，在训练中主动 **overshoot** 锐利极小值，引导网络探索 **更平坦的最小点**。 | 在 ImageNet、CIFAR‑10/100、Penn Treebank 以及在线学习任务上均有 **5‑10%** 的精度提升。 |
| **[55] Convex Geometry of ReLU‑layers, Injectivity on the Ball and Local Reconstruction** | 从 **框架理论** 出发，给出 **ReLU 层在闭球/非负球上可注入性** 的几何判据；提供 **上界** 与 **显式重构公式**，实现对输入的 **局部可逆** 重建。 | 通过数值实验验证判据的可计算性，为网络可解释性与逆向任务提供理论工具。 |

> **科普**：  
> - **平坦极小值** 类似于山谷底部宽阔平缓的区域，模型在此更不容易因为噪声而“跌出”。  
> - **记忆定位** 表明网络只用极少的“神经元”记住异常样本，类似于把少数笔记本用来记下特殊案例。  
> - **语义景观** 把学习过程想象成在“概念图”上行走，帮助我们理解网络何时“顿悟”。  

### 4. 元学习与任务抽样  
| 论文 | 关键方法 | 结果亮点 |
|------|----------|----------|
| **[4] Towards Task Sampler Learning for Meta‑Learning** | 通过理论与实验表明 **“任务多样性” 并非单调提升**；提出 **Adaptive Sampler (ASr)**，在训练时根据 **task diversity、entropy、difficulty** 动态调节 **任务权重分布**。 | 在多种 **Meta‑Learning** 基准（如 MiniImageNet、Omniglot）上，ASr 相比固定采样策略提升 **3‑7%** 准确率。 |

> **科普**：元学习相当于教学生学会快速适应新任务，ASr 是老师在上课前先挑选最有“教学价值”的练习题。  

### 5. 大语言模型（LLM） 与 联邦学习（FL） 的深度融合  
| 论文 | 研究内容 | 关键结论 |
|------|----------|----------|
| **[5] Integration of Large Language Models and Federated Learning** | 系统化梳理 **LLM‑FL** 的三类融合路径（LLM 子技术 ↔ FL、FL 子技术 ↔ LLM、整体融合），并细述在 **医疗、金融、教育** 等关键场景的优势与挑战。 | 指出 **数据稀缺** 与 **模型通用性** 双向互补，是推动该方向的核心动力。 |
| **[22] Federated Learning for Computationally‑Constrained Heterogeneous Devices: A Survey** | 综述 **计算异构**（设备算力差异）对 **FL** 的影响，区分 **架构适配**（网络结构）与 **系统层面**（同步/异步、蒸馏、拆分学习）两大类技术。 | 认为 **异构感知的 FL** 是实现大模型在边缘设备上可用的关键。 |
| **[49] Towards Federated Foundation Models: Scalable Dataset Pipelines for Group‑Structured Learning** | 开源 **Dataset Grouper**，支持 **超大规模组结构（如真实联邦）** 数据切分与加载，已在 **数百千万参数的语言模型** 上完成 **FedAvg** 训练。 | 实验证明 **FedAvg** 在大规模基础模型上更像 **元学习** 而非传统经验风险最小化，提示其在 **个性化/下游适配** 上的潜力。 |
| **[18] A Federated learning model for Electric Energy management using Blockchain Technology** | 结合 **区块链** 与 **FL**，在 **能源供需** 场景下实现 **隐私保护的需求预测** 与 **
