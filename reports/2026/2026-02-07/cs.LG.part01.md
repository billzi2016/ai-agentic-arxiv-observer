# 2026-02-07 · cs.LG · Part 1/1

> 论文数：63 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑02‑07  cs.LG 每日研究动态报告**  
（共 63 篇论文，按照研究主题归类，先概括共性，再逐篇指出核心贡献、技术要点、实验场景与应用方向，兼顾科普解释，帮助非专业读者快速把握前沿）

---

## 一、热点主题概览

| 主题 | 代表性方向 | 关键技术关键词 |
|------|------------|----------------|
| **图神经网络（GNN）与谱分析** | 过平滑、物理驱动、解释性、稀疏度 | Laplacian‑LoRA、FEM‑Informed Hypergraph NN、Spectral Gating Networks、GNN 解释度量 |
| **联邦学习 & 隐私** | 垂直聚类、分布漂移、差分隐私 | VertCoHiRF、Feroma、DP‑Winnow、Decision‑List 私密学习 |
| **公平性与校准** | 充分性约束、组校准、最优阈值 | Calibrated‑Score 分类、Sufficiency‑Optimal Classifier |
| **鲁棒性 & 优化几何** | 权重扰动、偏置噪声、对齐安全 | Incorruptible NN、ShaPO、Sign‑Based Optimizers、Astro 量化、MaCa 多尺度量化 |
| **大语言模型（LLM）对齐与高效推理** | 价值编辑、偏好优化、稀疏注意、KV‑Cache、MoE 路由、量化 | NeVA、ShaPO、Sketch&Walk、ParisKV、SERE、AngelSlim |
| **低秩适配 & 连续优化** | LoRA 进化、ODE 动力学 | Laplacian‑LoRA、ODELoRA |
| **强化学习与规划** | 离线 RL、行为库、零样本控制 | PAR、Model‑Introspection、Laplacian Keyboard |
| **理论尺度律 & 超参数迁移** | 神经尺度律、超参数转移、优化器尺度 | 数据限定尺度律、Hyperparameter Transfer Laws、Robust Optimizer Scaling |
| **生成模型与物理仿真** | 变分桥、物理约束、MD 生成 | PVB、FHGNN、ChiDeK（分子手性） |
| **评估方法与可靠性** | 解释评估、O​OD 泛化、带宽约束、实验可重复性 | Explanation‑Generalization Score、Compact Conformal Subgraphs、Zero‑Shot Posterior Sampling |
| **其他** | 机器人远程示教、主动学习、基准多准则、元学习等 | AR‑Remote Dexterous Learning、Aggregated Acquisition Functions、Beyond Arrow、Continuous Program Search、Rational Transductors 等 |

---

## 二、详细论文拆解

### 1. 图神经网络（GNN）与谱分析

| 编号 | 关键贡献 | 方法核心 | 任务/实验 |
|------|----------|----------|-----------|
| **[1] Laplacian‑LoRA** | 通过低秩谱适配显式延迟 GCN 的**oversmoothing**（深层节点表征坍缩） | 在固定的拉普拉斯传播算子上加入可学习的低秩修正，使收缩程度被削弱但仍保持低通偏好 | 多数据集（Cora、PubMed、Reddit 等）不同深度实验，方差诊断表明表征在更深层仍保持多样性 |
| **[9] FEM‑Informed Hypergraph NN (FHGNN)** | 将有限元（FEM）计算嵌入图/超图消息传递层，实现 **物理驱动的无标签学习**（弹塑性材料） | 节点与高斯点上直接执行 FEM 运算，采用变分损失保持数值一致性 | 3D 循环加载基准（各向同性/动刚性硬化），在准确度与 GPU 效率上优于最新 PINN |
| **[49] Spectral Gating Networks (SGN)** | 在不增加参数预算的前提下为 MLP/FFN 注入 **高频谱表达能力**，兼顾训练稳定性 | 采用随机傅里叶特征 (RFF) 形成频谱通道，配以可学习门控决定何时使用高频特征 | 多模态基准（视觉、NLP、音频、PDE）显示在相同 FLOPs 下 CIFAR‑10 达 93.15% 及 11.7× 推理加速 |
| **[52] Explanation‑Generalization Score (EGS)** | 首次用 **OOD 泛化** 评估 GNN 解释的因果有效性 | 训练 GNN 只利用解释子图，并在跨分布测试上衡量性能下降程度 | 11,200 组合实验（合成 + 真实数据）证明 EGS 能可靠排序解释方法，弥补 fidelity / sparsity 的不足 |
| **[53] Towards Robust Scaling Laws for Optimizers** | 揭示 **不同优化器**（AdamW、Mu​on、Shampoo 等）在 **Chinchilla‑style** 规模律中的统一指数 | 通过共享幂律指数与优化器特有的尺度因子，实现跨优化器直接比较 | 在 LLM 预训练的模拟任务上验证理论（误差分解为不可约、逼近、优化三项） |

**共性与趋势**  
- **谱视角**成为解释与改进 GNN 的统一语言：从 Laplacian‑LoRA 的低秩谱校正到 SGN 的随机傅里叶频谱，再到 FHGNN 把 FEM 计算视作离散谱算子。  
- **物理信息融合**：FHGNN 与 FEM‑Informed 方法展示了在 **无标签** 环境下直接利用离散物理方程驱动学习的可行性。  
- **解释评估**转向 **因果 OOD** 视角（EGS）而非纯粹的局部特征重要性。  

---

### 2. 联邦学习、差分隐私与分布漂移

| 编号 | 关键贡献 | 方法核心 | 场景/实验 |
|------|----------|----------|-----------|
| **[2] VertCoHiRF** | **完全去中心化** 的垂直联邦聚类框架，避免任何特征依赖统计的交换 | 每方本地使用任意聚类器，后通过 **标识级共识** 与分层聚类（CFH）在 P2P 网络中统一 | 在多个垂直联邦基准（异构特征、重叠分区）上实现竞争性能，通信仅限 ID 与排序 |
| **[10] Privately Learning Decision Lists & Differentially Private Winnow** | 为 **决策列表** 与 **大间隔半空间** 设计 **差分隐私** PAC 与在线学习算法 | 在 PAC 中几乎无额外样本开销；在在线中给出类似 Winnow 的 **私有错误界** | 理论证明 + 实验验证在合成与真实数据上接近非私有基准 |
| **[47] Feroma** | 同时处理 **分布漂移** 与 **分布漂移** 的联邦学习框架，无需客户端身份或聚类数先验 | 通过**分布概貌（Profile）**（压缩的本地数据分布表示）在聚合时做相似度加权，支持在线模型分配 | 在 6 大基准（FedEM、DomainNet 等）上相较最强基线提升 **12%**，通信/计算开销仍与 FedAvg 相当 |
| **[24] Bipartite Graph Attention‑based Clustering (BGFormer)** | 解决 **大规模 scRNA‑seq** 聚类的二次复杂度瓶颈 | 引入 **锚点 token** 与 **双向图注意力**，实现 **线性** 计算复杂度 | 在 10+ 大型单细胞数据集上展示与 SOTA 方法相当的 ARI 与运行时间 |
| **[8] UTOPIA** | 将 **不可学习样本（UE）**概念扩展至**表格数据**，实现隐私保护 | 利用特征冗余构造 “高显著” 与 “低显著” 双通道，使 **超相关快捷方式** 蝉联主流模型 | 在金融/医疗表格数据上实现接近随机性能的未授权训练，且迁移性好 |

**共性与趋势**  
- **去中心化 & 隐私优先**：VertCoHiRF 与 Feroma 均强调 **最小信息泄露**（仅共享 ID / 概貌），并通过 **共识/加权** 机制保持全局一致性。  
- **多模态/多视图兼容**：VertCoHiRF 允许不同本地聚类算法；Feroma 的概貌可适配任意模型结构。  
- **表格数据隐私**仍是新兴方向，UTOPIA 的 **双通道 shortcut** 为后续研究提供可复制思路。  

---

### 3. 公平性、校准与最优阈值

| 编号 | 关键贡献 | 方法核心 | 实验设置 |
|------|----------|----------|----------|
| **[3] Fair Decisions from Calibrated Scores** | 给出 **sufficiency**（预测充足性）约束下的 **最优二元分类** 方案（可能随机化） | 几何刻画 **PPV‑FOR** 可实现区域，提供 **后处理** 算法仅使用校准分数和组信息 | 在公开的 **UCI** 与 **医疗** 二元数据集上验证，与独立性/分离约束的阈值对比显示更高的 **整体效用** |
| **[11] Dichotomy of Feature Learning and Unlearning** | 从 **SGD 大批量** 动力学视角解释 **特征忘却**（长时间训练后特征丢失） | 通过 **快‑慢时间尺度** 分析，指出二层权重的 **初始尺度** 能抑制忘却 | 通过 Tensor Programs 与数值实验验证，提供 **缩放律** 与 **设计建议**（如增大二层初始尺度） |

**共性与趋势**  
- **校准分数**是实现 **统计公平** 的关键入手点，本文提供了 **几何可视化** 与 **可实现算法**，为实际系统（如信贷、医疗）提供可直接部署的后处理步骤。  
- **特征忘却**的理论分析为 **长期训练** 模型的稳健性提供了新视角，提示在大规模训练中应关注 **二层权重** 的初始化策略。  

---

### 4. 鲁棒性与优化几何（安全对齐、权重扰动、噪声）

| 编号 | 关键贡献 | 方法核心 | 场景/实验 |
|------|----------|----------|------------|
| **[4] Incorruptible Neural Networks** | 通过 **SAM** 与 **随机权重扰动（RWP）** 训练出 **对内部权重大幅扰动** 仍保持性能的网络 | 对 **小噪声** 使用 SAM，对 **大噪声** 使用 RWP；提出 **噪声自适应** 调度策略 | 在 CIFAR‑10/100 与 ImageNet 子集上验证，显示在 **噪声鲁棒性** 与 **一般化** 中的互补性 |
| **[5] ShaPO** | 关注 **偏好优化几何**，提出 **选择性几何控制** 以提升 LLM 安全对齐的鲁棒性 | 在 **关键子空间** 强化最坏情况对齐目标，避免全局正则导致的 **过度正则化** | 在多项安全基准（如 TruthfulQA、OpenAI Safety Suite）以及 **噪声偏好** 场景中优于常用 PPO/DAE |
| **[17] Sign‑Based Optimizers Are Effective Under Heavy‑Tailed Noise** | 在 **重尾梯度噪声** 环境下给出 **SignSGD、Lion、Muon** 的收敛理论 | 建立 **广义重尾噪声模型**，证明这些符号优化器拥有 **更快收敛率**，并提供 **矩阵优化** 的 Muon 分析 | 在 LLM 预训练（7B‑30B）实验中验证噪声分布与理论匹配，显著提升训练效率 |
| **[22] MaCa (Matryoshka Calibration)** | 发现 **多尺度序列长度** 对 **PTQ** Hessian 估计的重要性 | 在校准阶段采样多长度序列，分别构建 Hessian 并正则化 | 在 Qwen‑3、Gemma‑3、LLaMA‑3 等模型的 **4‑bit/3‑bit** 量化上显著提升准确度 |
| **[38] Astro** | 对 **LLM 权重异常值** 进行 **激活引导结构正则化**，实现零推理延迟的量化 | 利用 **Flat‑Minima** 视角，直接在权重空间抑制对应高激活的异常值 | 在 LLaMA‑2‑7B 上以 **1/3** 量化时间实现比 GPTQ‑based 旋转方法更好精度 |
| **[43] Neural Networks With Dense Weights Are Not Universal Approximators** | 通过 **弱正则性引理** 与 **GNN 视角** 证明 **稠密 ReLU 网络** 在自然权重约束下不是通用近似器 | 给出具体 **Lipschitz** 函数构造不可逼近的例子 | 为 **稀疏连接**（如 KAN、SGN）提供理论动机 |

**共性与趋势**  
- **几何视角**（ShaPO、Astro）正在成为**安全对齐**和**量化**的核心思路——通过约束特定子空间或激活模式来提升鲁棒性。  
- **符号优化** 在面对 **重尾噪声**（尤其是 LLM 预训练）时提供了更稳健的收敛保证，理论与实证高度吻合。  
- **权重扰动的鲁棒性**（Incorruptible NN）与 **量化校准**（MaCa、Astro）共同表明：在 **硬件受限** 场景下，**噪声/异常值抑制**是提升实际部署质量的关键手段。  

---

### 5. 大语言模型（LLM）对齐、价值编辑与高效推理
