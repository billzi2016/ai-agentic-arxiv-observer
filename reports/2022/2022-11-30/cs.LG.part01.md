# 2022-11-30 · cs.LG · Part 1/1

> 论文数：67 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑11‑30 cs.LG（机器学习）每日研究动态报告**  
（共 67 篇论文，全文基于摘要，未作任何推断或捏造）

---

## 1. 本日热点方向概览  

| 热点方向 | 主要研究议题 | 代表性论文（编号） |
|----------|--------------|-------------------|
| **时间序列预测与模型结构创新** | 将时间序列分解与神经网络深度融合、提升长短期预测精度；在线/多视角集成 | ① Correlation Recurrent Units (CRU) ； 24 Context‑Aware Ensemble Learning |
| **稀疏/高效训练及模型压缩** | 通过动态稀疏化、梯度提升、硬件感知张量分解等在保持或提升精度的同时大幅削减参数、算力、存储 | ② Dynamic Sparse Training； 10 Boosted Dynamic Neural Networks (BoostNet)； 13 HEAT； 46 Speculative Decoding； 49 Pex |
| **联邦学习与异构系统优化** | 针对移动端/医疗/农业等场景的资源、数据、系统异构，设计能自适应全局/局部参数、通信压缩或隐私保护的算法 | ③ FedGPO； 30 CEFL； 31 Privacy‑Preserving Federated Deep Clustering； 29 Causal Evaluation of Digital Agriculture； 34 Fair Ranking with Noisy Protected Attributes |
| **图神经网络（GNN）与结构学习** | 引入节点协作信息、解释导向消息传递、谱熵正则化、可变曲率空间、动态图‑DAG 学习、跨模态蒸馏等，提升表征、鲁棒性和可解释性 | 5 NGCN； 11 EXPASS； 18 MEGAE； 27 GraphVAE for Relational Data； 33 GraphNOTEARS； 35 RieGrace； 28 Quadapter (GPT‑2 Quantization)（虽是语言模型，但使用了图‑Adapter 思路） |
| **强化学习（RL）新范式** | 通过探索‑利用平衡、规则约束、连续空间的策略镜像下降、终身学习、多人协同、车辆路径等，解决样本效率、收敛速度与安全性问题 | 2 Dynamic Sparse Training (RL view)； 6 Targeted Exploration with Simple Rules； 9 Policy Optimization over General State and Action Spaces； 17 General Policy Mapping (insect‑brain inspired)； 37 Multi‑Truck VRP； 59 Lossless Sparse Communication |
| **可解释性、透明度与公平性** | 解释‑驱动的模型训练、模型‑级别信息瓶颈、特征重要性可视化、对受影响群体的公平排位 | 7 Interpretability & Accessibility in Food/Agriculture/Health； 12 Transit Ridership under Equity； 25 A Unifying Theory of Distance from Calibration； 45 Nonlinear Advantage (解释网络内部非线性分布) |
| **跨模态与生成模型** | 3D→2D 分子属性蒸馏、光学多任务 D2NN、可变维度降维、变分拉普拉斯自编码器、UNOT（神经最优传输） | 8 Coordinating Cross‑modal Distillation； 56 Optical Multi‑task Learning via Multi‑wavelength D2NN； 52 Variational Laplace Autoencoders； 62 Universal Neural Optimal Transport |
| **信息论与统计度量** | 低秩 Rényi 熵、矩阵‑基‑信息量、校准距离的统一理论、信息瓶颈在多智能体通信中的新解释 | 20 Low‑rank Rényi Entropy； 25 A Unifying Theory of Distance from Calibration； 59 Information‑Maximizing Gated Sparse Multi‑Agent Communication |

> **科普提示**  
> - **时间序列**：像天气、股价等随时间变化的数据。传统的 RNN/LSTM 只能逐步学习，CRU 让网络内部先把序列拆成趋势、季节等部分，再学习它们之间的相互关联，从而提升预测。  
> - **稀疏训练**：把“大脑”里不常用的连接删除，只保留关键的 2%‑10% 权重，既省显存又省算力。动态稀疏训练把这一步做成“探索‑利用”游戏，避免卡在局部最优。  
> - **联邦学习**：把模型训练留在手机、医院等本地设备上，只把“参数摘要”发回云端。FedGPO、CEFL 等通过强化学习或聚类把通信量降到 1% 以下，同时保证模型收敛。  
> - **图神经网络**：把社交网络、分子结构等抽象成“点-线”图，GNN 学会在图上“信息传递”。本日的多篇工作通过引入“节点协作”“解释信息”“可变曲率”等概念，让 GNN 更懂图、也更透明。  
> - **强化学习**：让机器在没有明确指令的环境里自己尝试、学习。新方法把人类经验写成“简单规则”，或直接把策略的数学形式（policy mirror descent）推广到连续空间，显著加速学习。  
> - **可解释性/公平**：在金融、医疗、交通等高风险领域，模型必须能说明“为什么”。本日有针对食品加工、低收入通勤、选举公平等场景的解释框架，也有对“校准误差”提供统一度量的理论工作。

---

## 2. 代表性工作细分

### 2.1 时间序列预测

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验与数据 |
|------|----------|----------|----------|------------|
| **①** | *Correlation Recurrent Units: A novel neural architecture for improving the predictive performance of time‑series data* | 首次在单个 RNN 单元内部实现 **时间序列分解**（季节‑趋势‑残差）并同步学习 **自相关/交叉相关**；预测误差整体提升 >10% | - 将 STL（季节‑趋势分解）同层嵌入 → 端到端学习 <br>- 设计了 **Correlation Recurrent Unit (CRU)**，在细胞内部完成分解与相关性学习 | 5 组单变量 + 4 组多变量数据集，分别验证 **短期/长期** 预测效果 |

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验与数据 |
|------|----------|----------|----------|------------|
| **24** | *Context‑Aware Ensemble Learning for Time Series* | 将 **元学习器** 直接对 **所有基模型特征向量的并集** 进行加权，而不是对基模型的预测值进行二次学习；提供 **凸/仿射/无约束** 三种组合约束，并在在线场景中自适应切换 | - 使用梯度提升树 / 多层感知机作为元学习器 <br>- 自动在约束空间中求解最优组合 <br>- 兼容任何可微分损失函数 | 在 K‑aggr 竞赛常用的合成与真实时间序列数据集上显著超越传统集成方法；代码已开源 |

### 2.2 稀疏训练与模型压缩

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验与数据 |
|------|----------|----------|----------|------------|
| **②** | *Dynamic Sparse Training via Balancing the Exploration‑Exploitation Trade‑off* | 将稀疏训练视作 **稀疏连接搜索问题**，构造 **获取函数**（exploration & exploitation）帮助模型跳出局部最优；提供 **收敛理论** | - 采用 **采样‑增长**（drop‑and‑grow）以外的 **贝叶斯采集函数** <br>- 在 VGG‑19、ResNet‑50 等视觉网络上 98% 稀疏度仍**超过**最强稀疏基线，部分情况下 **超过稠密模型** | CIFAR‑10/100、ImageNet；最优稀疏模型在 ResNet‑50/ImageNet 上提升 **8.2%** 准确率 |
| **10** | *Boosted Dynamic Neural Networks* | 将 **早退出（early‑exiting）** 动态网络视作 **梯度提升模型**，提出 **BoostNet** 训练技术，解决 **训练‑测试分布不匹配** 问题 | - 预测头在训练阶段全部参与，但在测试时仅在高置信度时退出 <br>- 通过 **加法模型**（类似 Boosting）同步优化每个子网络 | 在 CIFAR‑100、ImageNet 上实现 **SOTA** 任意预算（any‑time）性能；代码已公开 |
| **13** | *HEAT: Hardware‑Efficient Automatic Tensor Decomposition for Transformer Compression* | 首个 **硬件感知** 的张量分解搜索框架，自动寻找 **张量化形状 + 分解秩**，并配合 **两阶段知识蒸馏** 缓解可训练性瓶颈 | - 结合 **张量收缩路径优化** 与 **融合 Einsum 映射** <br>- 采用 **随机投影 + Lanczos** 近似加速 | 量化 BERT 在 **5.7×** 能耗‑延迟提升，准确率下降 <1.1%；优于手工调优与启发式基线 |
| **46** | *Fast Inference from Transformers via Speculative Decoding* | 通过 **“投机执行+采样”**（speculative decoding）并行生成多个 token，保持 **输出分布不变**，实现 **2‑3×** 加速 | - 先用轻量模型生成 **候选 token 序列** <br>- 大模型仅在 **候选区间** 校正，保证严格采样分布 | 在 T5‑XXL 上验证；无需重新训练或改动模型结构 |
| **49** | *Pex: Memory‑efficient Microcontroller Deep Learning through Partial Execution* | 在 MCU（< 512 KB SRAM）上通过 **分块执行**（partial execution）消除完整 buffer 需求，配合 **结构化剪枝**，实现 **4‑10×** 内存缩减 | - 编译器自动把运算划分到 **通道（channel）维度** 上 <br>- 采用 **“软‑硬件协同”** 设计，使模型在更高分辨率输入下仍保持或提升精度 | 在图像/音频分类任务上实现 **+2.9%** 精度提升 + **10.5×** SRAM 节省；可直接用于实际 MCU 部署 |

### 2.3 联邦学习与隐私保护

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验与数据 |
|------|----------|----------|----------|------------|
| **③** | *FedGPO: Heterogeneity‑Aware Global Parameter Optimization for Efficient Federated Learning* | 采用 **强化学习** 为每轮聚合动态选取 **全局超参 (B, E, K)**，适配系统/数据异构和运行时波动 | - RL Agent 学会在每轮训练结束后评估 **能耗‑收敛时间** 关系 <br>- 与基线比较提升 **收敛时间 2.4×**、**能耗效率 3.6×** | 在多种真实移动设备模拟环境中验证 |
| **30** | *On the Design of Communication‑Efficient Federated Learning for Health Monitoring* | 引入 **客户端聚类 + 领头客户端（leader）** 进行 **层级 FL**，再用 **传输学习** 将领头模型微调到成员端，配合 **局部层更新**（partial‑layer aggregation） | - 基于 **模型相似度** 自动分群 <br>- 只在 **领头** 之间进行全模型同步，成员端仅接收 **子网络更新** | 在健康监测数据集上实现 **98.45%** 通信成本削减、**<3%** 精度损失；对小样本或不均衡客户端表现尤佳 |
| **31** | *Privacy‑Preserving Federated Deep Clustering based on GAN* | 将 **GAN 生成的合成数据** 作为跨客户端共享的“中间体”，在服务器端执行 **深度聚类**，再下发 **k** 个质心供本地分配 | - 通过 **GAN** 保证 **差分隐私**（理论证明） <br>- 适应 **非 IID** 高维数据 | 在公开大规模图像/文本数据上显著超过 K‑means、模糊 C‑means 等基线 |
| **29** | *Evaluating Digital Agriculture Recommendations with Causal Inference* | 通过 **观测性因果图** + **后门准则** 量化智能播种建议对棉花产量的因果提升，提供 **12‑17%** 的产量显著提升 | - 将推荐系统输出作为 **处理变量**，植入因果图 <br>- 使用 **线性回归、匹配、IPS、元学习器** 多种因果估计器交叉验证结果 | 在 2021 年棉花种植合作社的真实田间实验数据上验证，四次 **refutation test** 均通过 |
| **34** | *Fair Ranking with Noisy Protected Attributes* | 研究 **属性噪声** 对公平排序的影响，提出 **概率可扰动模型** 与 **信息‑理论上不可超越的上界** | - 同时约束 **比例/均等代表** 等多属性公平 <br>- 给出 **不可逾越的理论极限** | 在 多种公开排序基准上实验，显著提升公平度且效用不下降 |

### 2.4 图神经网络（GNN）与结构学习

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验与数据 |
|------|----------|----------|----------|------------|
| **5** | *A Node‑collaboration‑informed Graph Convolutional Network for Precise Representation to Undirected Weighted Graphs* | 引入 **节点协作模块**（对称潜在因子分析）捕获 **隐式协同信息**，结合 **残差+加权传播** 改进 UWG 表征 | - 端到端
