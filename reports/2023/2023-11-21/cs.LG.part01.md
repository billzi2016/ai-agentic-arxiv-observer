# 2023-11-21 · cs.LG · Part 1/1

> 论文数：56 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑11‑21 cs.LG 每日研究动态报告  
**共计 56 篇论文**（第 1/1 部分）  

---

## 1. 本日热点研究方向概览  

| 方向 | 关键论文数量 | 主要技术/方法 | 典型应用场景 |
|------|--------------|---------------|---------------|
| **图神经网络 (GNN) 与时序/物理建模** | 12 | 动态图神经网络、图注意力、图 Transformer、E(3) 等变换、图 ODE、图池化 | 动态链路预测、配电网 OPF/SCUC 替代模型、协同过滤、风场功率预测、碳水化合物 NMR、医学影像配准 |
| **大模型 / 基础模型在时序 / 结构数据中的迁移** | 8 | 监督对比预训练、时间粒度探讨、Looped Transformer、Foundational‑time‑series、Transformer 解释/改进 | 时间序列异常检测、医用信号、肺部健康评估、LLM 在图任务中的增强 |
| **联邦学习、分布式优化与公平性** | 6 | 共识机制 (FedCOME)、分布式组成优化 (FedDRO)、对抗重加权、隐私‑公平攻击 | 跨设备模型训练、分布式鲁棒学习、算法安全 |
| **因果表示学习与可辨识性** | 2 | 多环境线性因果模型、LiNGCReL、SNA（Surrounded‑Node Ambiguity） | 低层观测数据→高层因果结构 |
| **新型损失函数与不确定性估计** | 5 | Random Linear Projections (RLP) loss、Favour（快速方差算子）、CatLog‑Derivative、ROC‑正则化等 | 提升训练样本效率、提升模型校准、加速贝叶斯推断 |
| **模型压缩 / 可解释性** | 3 | Gumbel‑Softmax 剪枝、梯度裁剪式剪枝、可解释异常检测 (TimeVQVAE‑AD) | 轻量化部署、医学、工业实时监控 |
| **大模型机理解释、合成能力** | 4 | 细粒度机制分析、组合能力实验、包装器 (wrapper) 视角、Autoregressive Transformer 组合能力 | 语言模型安全、可解释性、算法合成 |
| **综述 / 资源类论文** | 4 | 图‑LLM 融合综述、低样本图分类综述、IoT 时间序列图像化综述、数据中心机器学习研究回顾 | 为后续研究提供结构化指路图 |

> **总体趋势**：  
> 1. **图‑大模型融合** 正在从“把 LLM 当作特征提取器”迈向 **LLM 驱动的图推理框架**（见论文 [10]）。  
> 2. **时间粒度对动态图学习的影响** 被系统实验验证（[2]），提示 **记忆机制 + 合适时间窗口** 是提升动态链路预测的关键。  
> 3. **联邦学习公平性** 从“全局收敛保证”扩展到 **客户端风险保证**（[8]）以及 **针对公平的对抗重加权**（[33]），并出现 **公平攻击**（[37]）的安全警示。  
> 4. **可辨识的因果表征** 通过 **多环境干预** 打破单节点干预的假设，提出了 **SNA 不可避免性**（[3]），为因果机器学习提供了更实用的理论基础。  
> 5. **新型损失与不确定性传播**（[7]、[55]）在 **小样本** 与 **实时推断** 场景展现出 **更高的鲁棒性与计算效率**。  

---

## 2. 代表性工作深度拆解  

### 2.1 图神经网络在代数/物理建模中的突破  

| 论文 | 贡献要点 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **[1] The limitation of neural nets for approximation and optimization** | 系统评估 **神经网络** 作为 **优化目标函数的代理模型**；识别 **SiLU** 为最优激活函数；提出 **激活函数 + 二次插值自然基** 的混合方式，可去除交叉项，参数更少。 | 与传统插值/回归模型对比：在 **0‑阶、1‑阶** 近似可竞争，但 **2‑阶**（Hessian）表现欠佳；证明 **导数自由优化（DFO）** 在使用这些代理时难以获得提升。 | 经典非线性优化测试函数（Rosenbrock、Ackley 等）；对比 **BFGS、CMA‑ES** 等 DFO 算法。 |
| **[5] Power grid operational risk assessment using graph neural network surrogates** | 用 **GNN** 替代 **OPF / SCUC** 求解器，实现 **大规模蒙特卡洛风险评估**；在 **热电生成、负荷切除** 两类 QoI 上误差 < 2 %。 | 将 **时空相关的随机变量** 采样后直接喂入 GNN；评估 **可靠性** 与 **风险** 两种指标的预测精度。 | 采用公开电网数据集（IEEE 118‑bus、Polish system），Monte Carlo 取 10⁴‑10⁵ 样本。 |
| **[6] Graph Neural Ordinary Differential Equations-based method for Collaborative Filtering (GODE‑CF)** | 将 **GCN** 看作 **ODE**，通过 **节点嵌入的连续演化**，跳过多层堆叠，显著降低训练时间。 | **单/双层 GCN** 作为微分方程的初始阶段，使用 **NODE 求解器** 直接预测最终嵌入；实现 **参数量/计算量** 双下降。 | 在 **MovieLens‑1M、Amazon‑Books、Last‑FM** 上超过传统 GCN‑CF 与 **LightGCN** 的 Recall@20。 |
| **[28] Carbohydrate NMR chemical shift predictions using E(3) equivariant graph neural networks** | 首次用 **E(3) 等变 GNN** 直接从 **三维分子构型** 预测 **碳水化合物** 的 NMR 化学位移，MAE 降至 **原方法的 1/3**。 | 采用 **SE(3)‑Transformer** 之类的等变层，保持 **旋转/平移不变性**；在数据稀少情况下仍保持鲁棒。 | 公开碳水化合物 NMR 数据库（≈ 4000 分子），对比 **传统 2D‑GNN** 与 **随机森林**。 |
| **[43] Learning to Optimise Wind Farms with Graph Transformers** | 将 **风电场** 抽象为 **全连接图**，使用 **Graph Transformer** 预测 **每台风机的功率**，并在 **遗传算法** 中嵌入进行 **偏航角** 优化。 | 图 Transformer 捕获 **拓扑 + 气象** 交互；实现 **秒级** 推断，替代数分钟的 CFD/数值模拟。 | 在 **美国 3‑风场案例** 上与 **WAsP、SOWFA** 对比，误差 < 5 %。 |
| **[46] Enhancing Solutions for Complex PDEs: Complementary Convolution and Equivariant Attention in Fourier Neural Operators** | 发现 **FNO** 低频偏好导致对 **快速变化系数** 的 PDE 失效；提出 **层次化 Fourier Neural Operator**，结合 **卷积‑残差层** 与 **相位注意力**，提升高频表达能力。 | 通过 **频域/空域互补**，在 **多尺度椭圆方程、Navier‑Stokes** 等基准上均取得 **10‑30 %** 的误差下降。 | 与原始 FNO、DeepONet、Neural Operator 进行对比实验。 |

**共性总结**：  
- **图结构信息** 与 **物理/时空约束** 的深度融合是提升**代数/物理求解速度**的关键。  
- **等变性**（E(3)）和 **连续动力学视角**（NODE）为 **模型参数量** 与 **训练时间** 双重压缩提供了新路径。  
- **实验上**，大多数工作均使用 **公开电网/风场/分子数据库**，并通过 **Monte Carlo、遗传算法** 等传统数值手段验证 **预测质量** 与 **下游优化效果**。

---

### 2.2 大模型‑时间序列/动态图的融合  

| 论文 | 关键贡献 | 方法要点 | 实验结论 |
|------|----------|----------|----------|
| **[2] Exploring Time Granularity on Temporal Graphs for Dynamic Link Prediction** | 首次系统化 **时间粒度** 对 **DGNN**（如 **TGN、DySAT、EvolveGCN**）的性能影响；发现 **记忆机制 + 适当粒度** 是提升 **动态链接预测** 的核心。 | 在 **4 种粒度**（秒、分钟、小时、天）上对 **社交、金融、通信** 三类真实动态图进行对比；分析 **负采样策略** 与 **模型结构** 的交互。 | **TGN** 在 **分钟粒度** 上取得最高 **AP@50**，而 **粗粒度**（天）导致显著性能下降。 |
| **[4] A Supervised Contrastive Learning Pretrain‑Finetune Approach for Time Series** | 引入 **监督对比学习** 进行 **时间序列** 预训练，得到 **概率相似度** 用于指导 **微调**；解决跨数据集迁移的 “表示偏移”。 | 预训练阶段通过 **标签驱动的对比损失** 学习 **类内聚合 / 类间分离**；微调阶段利用 **相似度阈值** 进行 **加权损失**。 | 在 **UCR、UEA** 多任务基准上相较于 **TS2Vec、Informer** 提升 **5‑8 %** 的分类准确率。 |
| **[12] Looped Transformers are Better at Learning Learning Algorithms** | 设计 **循环结构**（Looped Transformer）以模拟 **迭代算法**，参数量仅为标准 Transformer 的 **<10 %**，却保持相近的 **函数拟合** 能力。 | 通过 **循环闭环**（输出再次作为输入）实现 **多步迭代**；训练时使用 **梯度截断** 防止梯度爆炸。 | 在 **线性回归、二次函数、神经网络元学习** 三类任务上对标 **原始 Transformer**，误差差距 < 0.02。 |
| **[20] Explainable Time Series Anomaly Detection using Masked Latent Generative Modeling (TimeVQVAE‑AD)** | 将 **TimeVQVAE** 的离散潜空间用于 **异常检测**，并通过 **频域掩码** 提供 **异常源频段解释**；同时生成 **对抗样本** 作为 **可解释的反事实**。 | 采用 **VQ‑VAE** 先学习 **时频离散编码**，异常分数通过 **masked reconstruction error** 计算；对每个频段单独评估。 | 在 **UCR Anomaly** 数据集上 **F1** 提高 **12 %**，且可视化频段异常图帮助临床解释。 |
| **[31] Contrastive Left‑Right Wearable Sensors (IMUs) Consistency Matching for HAR** | 使用 **左右手腕/腿部 IMU** 的 **对称性** 进行 **自监督对比学习**，无需任何数据增强；在 **小样本** 场景显著提升 **HAR** 性能。 | 构造 **正样本** 为同一时间点左/右传感器数据，负样本为不同时间点；在 **SimCLR** 基础上改进 **对比损失**。 | 在 **MM‑Fit** 上对比 **SimCLR** 提升 **+6.4 %** F1；在 **Opportunity** 上亦优于有监督基线。 |
| **[32] Interpretation of the Transformer and Improvement of the Extractor** | 对 **Transformer** 进行 **结构化解释**，提出 **Extractor**（替代多头自注意力）系列改进方案，在 **不增参数** 前提下提升 **下游任务** 表现。 | 通过 **梯度/注意力可视化** 解释多头自注意力的 “信息筛选” 机制；改进 **Extractor** 采用 **局部卷积 + 线性投影**。 | 在 **GLUE、SQuAD** 等 NLP 基准上 **+1.2 %** 精度，且训练时间略降 **3 %**。 |

**共性总结**：  
- **时间粒度** 与 **记忆机制**（如 TGN 的 memory）是动态图学习的瓶颈；细粒度（分钟级）与合理 **负采样** 能显著提升 **链接预测** 稳定性。  
- **监督对比学习** 与 **对称性对比** 在 **跨域迁移** 与 **小样本** 场景表现尤为突出，说明 **对比视角** 正成为时间序列/传感器学习的主流范式。  
- **循环/迭代 Transformer** 与 **Extractor** 的轻量化改进展示了 **在保证表达力的前提下降低参数** 的可行路径，为 **资源受限** 的边缘部署提供了新思路。

---

### 2.3 联邦学习、分布式优化与公平性  

| 论文 | 核心创新 | 方法细节 | 实验与发现 |
|------|----------|----------|------------|
| **[8] Federated Learning via Consensus Mechanism on Heterogeneous Data (FedCOME)** | 引入 **共识机制** 让每轮训练后 **所有客户端风险** 均下降；通过 **服务器侧梯度微调** 生成 **锐角梯度** 与其它客户端区分。 | 设计 **梯度纠正矩阵**，并提出 **代表性客户端抽样** 以适配 **部分参与** 场景。 | 在 **CIFAR‑10、EMNIST、Shakespeare** 四数据集上，FedCOME 在 **全局收敛速度** 与 **客户端公平性（risk reduction）** 上均优于 **FedAvg、FedProx、FedAvg+FedSoft**。 |
| **[27] FedDRO: Federated Compositional Optimization for Distributionally Robust Learning** | 证明 **Vanilla FedAvg** 无法直接解决 **组合优化（CO）** 中的 **偏差放大**；构造 **DRO‑结构通信** 使得 **偏差受控**。 | 利用 **分布鲁棒（DRO）** 的 **对偶结构** 设计 **梯度校正** 与 **双层抽样**；算法复杂度 **O(ε⁻³⁄²)** 通信，**O(ε
