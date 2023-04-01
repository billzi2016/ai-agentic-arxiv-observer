# 2023-03-27 · cs.LG · Part 1/1

> 论文数：50 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑03‑27  cs.LG 研究动态报告**  
（共 50 篇论文，按主题归类后详细解读）

---

## 1️⃣ 图神经网络（GNN）与分布外（OOD）泛化

| 论文 | 核心贡献 | 方法亮点 | 任务/数据集 | 备注 |
|------|----------|----------|--------------|------|
| **[1] Mind the Label Shift of Augmentation‑based Graph OOD Generalization** | 首次指出在使用图编辑产生增强环境时会出现 **标签漂移**（结构改动导致标签不一致），并提出 **LiSA** 通过抽取 **标签不变子图** 生成多样化、标签一致的增强环境。 | - 变分子图生成器 <br>- 能量‑基正则化扩大不同环境分布的距离 | 节点‑级和图‑级 OOD 基准（多种 GNN 骨干） | 代码已开源，实验表明在 OOD 环境下显著提升鲁棒性。 |
| **[10] Towards Open Temporal Graph Neural Networks** | 聚焦 **开放类集合** 的时间图（新类别随时间出现），提出 **OTGNet**：信息瓶颈‑驱动的 **类‑无关消息传递** + **多样三元子图选择** 进行增量学习。 | - 类‑相关 / 类‑无关特征解耦 <br>- 通过三元子图提升类增量学习效率 | 三个真实时间图数据集（社交、交通等） | 对比多种增量 GNN，显著降低遗忘。 |
| **[4] Model‑Based Reinforcement Learning with Isolated Imaginations** | 解决 **可控 / 不可控** 动力学混合问题（如自动驾驶中其他车辆的行为），通过 **逆动力学正则化** 把可控状态与不可控状态分离，随后在 **解耦的 latent 想象** 中进行策略优化。 | - 逆动力学学习 <br>- “孤立想象”‑式长时域规划 | CARLA 自动驾驶仿真、DeepMind Control | 在转移学习情境下也保持优势。 |
| **[9] Forget‑free Continual Learning with Soft‑Winning SubNetworks** | 受 **Regularized Lottery Ticket Hypothesis** 启发，提出 **WSN**（二进制子网）和 **SoftNet**（非二进制软子网）分别学习任务‑专属子网并在推理时通过加入噪声实现 **前向迁移**。 | - 子网二进制掩码 Huffman 编码压缩 <br>- SoftNet 噪声注入提升 Few‑shot 类增量学习 | 任务增量学习、Few‑shot 类增量学习 | 子网共享使模型天然防忘，且压缩率高。 |

**共性**：三篇聚焦 **如何在图结构或时序环境中保持模型对新出现的标签/类别的辨识能力**；**LiSA** 与 **OTGNet** 均通过 **信息解耦**（标签不变子图 / 类‑无关消息）来避免因结构变化引入的标签噪声；**Iso‑Dream++** 则在 **强化学习** 场景下用 **逆动力学** 进行相似的“解耦”。  
**差异**：LiSA 侧重 **数据增强**，OTGNet 侧重 **消息传递机制**，Iso‑Dream++ 侧重 **策略学习**；实验对象从 **节点层级 OOD**（LiSA）到 **时间图增量分类**（OTGNet）再到 **视觉控制**（Iso‑Dream++）不尽相同，展示了 OOD 与增量学习在图/时序领域的广泛需求。

---

## 2️⃣ 联邦学习（Federated Learning）新挑战与资源高效化

| 论文 | 核心贡献 | 方法亮点 | 任务/数据集 | 备注 |
|------|----------|----------|--------------|------|
| **[2] The Resource Problem of Using Linear Layer Leakage Attack in Federated Learning** | 发现现有 **Linear Layer Leakage** 攻击把 **聚合更新** 当作单个大批次误估，导致资源开销随客户端数线性增长。通过 **稀疏化** 只攻击局部更新，实现 **327×** 模型大小、**3.34×** 计算时间的降低，泄露率保持 77%。 | - 将聚合视为多客户更新的叠加 <br>- 稀疏化技巧显著削减资源 | 多达 1000 客户端的安全聚合实验 | 为攻击者与防御方提供资源基准。 |
| **[16] Personalized Federated Learning on Long‑Tailed Data via Adversarial Feature Augmentation** | 处理 **长尾分布 + 数据异构** 的个性化联邦学习，提出 **FedAFA**：利用 **对抗特征增强** 把多数类特征转化为少数类的对抗样本，形成平衡特征空间。 | - 对抗特征生成 <br>- 类别平衡的特征 Augmentation | 多语言、图像、文本长尾基准 | 与 SOTA PFL 方法相比显著提升个性化精度。 |
| **[22] Asynchronous Online Federated Learning with Reduced Communication Requirements** | 为 **异步在线 FL** 设计 **PAO‑Fed**：基于 **partial‑sharing** 的通信压缩，并引入 **延迟补偿聚合**，在异构客户端/网络延迟场景下保持 **一阶/二阶收敛**，通信量降低 **98%**。 | - 部分共享梯度 <br>- 延迟容忍的聚合公式 | 合成数据 + 真实流式数据 | 首次给出严格的收敛证明。 |
| **[30] CoDeC: Communication‑Efficient Decentralized Continual Learning** | 将 **持续学习** 与 **去中心化**（无服务器）相结合，提出 **CoDeC**：① **正交梯度投影** 防忘；② **Gossip averaging** + **梯度子空间压缩**（系数传输），通信削减 **4.8×**。 | - 子空间线性组合压缩 <br>- 理论收敛率分析 | 多任务分布式实验 | 与中心化 FL 对比，保持等效性能。 |
| **[50] Neural Collapse Inspired Federated Learning with Non‑iid Data** | 将 **Neural Collapse**（分类特征在简单几何结构上聚合）引入 FL：所有客户端固定 **simplex ETF** 作为目标，并加入 **全局记忆向量** 缓解类内分布差异。 | - ETF 初始化 + 固定 <br>- 类记忆向量缓冲偏差 | 多种规模图像数据集 | 加速收敛、提升非 i.i.d. 场景下精度。 |

**共性**：四篇（2、16、22、30、50）都在 **资源、通信或模型结构** 上寻求 **“轻量化 + 鲁棒性”** 的平衡。  
- **资源/通信压缩**：2（稀疏化攻击模型）、22（partial‑sharing）、30（梯度子空间），均通过 **结构化稀疏** 或 **压缩系数** 大幅降低带宽。  
- **模型层面的偏置校正**：16 用 **对抗特征** 解决长尾偏差；50 通过 **几何约束（ETF）** 抑制非 i.i.d. 差异；而 2 则从 **攻击视角** 揭示了错误的资源估计。  

**趋势**：未来的联邦学习工作将更强调 **“可解释的资源模型」**（如 2 的资源评估），以及 **几何/对抗约束**（如 16 与 50）在 **非均匀数据** 上的系统性利用。

---

## 3️⃣ Transformer 与硬件协同设计

| 论文 | 核心贡献 | 方法亮点 | 任务/数据集 | 备注 |
|------|----------|----------|--------------|------|
| **[3] TransCODE: Co‑design of Transformers and Accelerators for Efficient Training and Inference** | 端到端 **模型‑硬件协同**：① **DynaProp**‑式运行时激活/梯度剪枝降低显存，② **ELECTOR** 仿真框架评估 **硬件‑模型** 组合，③ **TransCODE** 搜索得到 **高精度 + 5.2× 低延迟 / 3× 低能耗** 的 transformer‑accelerator 对。 | - 激活/梯度在线剪枝 <br>- 设计空间遍历的硬件‑模型协同搜索 | 各类 NLP/视觉 transformer 基准 | 首次统一 **训练** 与 **推理** 的协同优化。 |
| **[25] Improving Dual‑Encoder Training through Dynamic Indexes for Negative Mining** | 解决 **双编码器** 训练中 “硬负例” 过期问题：① **树结构软近似** 软化 softmax，② **Nystrom 低秩** 近似梯度更新后编码的变化，实现 **动态负例索引**，显存需求下降 **150×**，误差减半。 | - 动态树结构 + 误差界 <br>- Nystrom 近似梯度 | 超过 2000 万目标的检索数据集 | 对大规模检索和对比学习极具价值。 |
| **[45] Core‑Periphery Principle Guided Redesign of Self‑Attention in Transformers** | 受 **脑网络 Core‑Periphery 组织** 启发，将 ViT 的自注意力改写为 **稀疏 CP 图**：核心节点负责全局信息聚合，外围节点交互局部信息，提升 **解释性** 与 **性能**（在 INbreast、ImageNet 等数据上均优）。 | - 生物启发的稀疏注意力结构 <br>- 任务相关核心节点可视化 | 医学影像、自然图像 | 为 **神经科学‑AI 跨学科** 提供可落地示例。 |
| **[33] On the Stepwise Nature of Self‑Supervised Learning** | 通过 **线性化 Barlow Twins 模型**（无限宽网络）证明自监督学习会 **逐维度学习**（一步步捕获特征空间的主特征），并在实际 ResNet、SimCLR、VICReg 训练中观测同样的 **阶梯式学习**。 | - Kernel‑PCA 视角解释 SSL <br>- 解析收敛步骤 | 多个视觉基准 | 为解释 SSL 的收敛机制提供理论依据。 |
| **[14] Contrastive Learning Is Spectral Clustering On Similarity Graph** | 证明 **InfoNCE** 与 **谱聚类** 等价，进一步分析 **CLIP** 多模态对齐，并提出 **Kernel‑InfoNCE**（混合核）在多视觉数据集上超越标准高斯核。 | - 理论等价证明 <br>- 新核函数设计 | 多模态视觉基准 | 为 **对比学习** 的设计提供“谱”视角。 |
| **[35] Transfer‑Once‑For‑All: AI Model Optimization for Edge** | **一次训练，多场景部署**：在小数据集上使用 **统一半监督损失** 同时训练所有子网，部署时即时选取合适子网，**训练成本不随边缘场景数线性增长**。 | - 超小数据集的 weight‑sharing NAS <br>- On‑the‑fly 架构选择 | 多任务边缘基准 | 解决 Edge AI “模型库‑部署”痛点。 |

**共性**：这些工作都把 **模型结构** 与 **硬件/系统约束** 紧密耦合，强调 **资源‑感知训练**（3、25、35）或 **结构稀疏化**（45、3）对 **能耗/延迟** 的直接收益。  
**亮点**：  
- **DynaProp** 与 **ELECTOR** 让 **训练时的显存** 成为首要瓶颈，首次在硬件层面提供 **激活/梯度剪枝** 的实时实现。  
- **Core‑Periphery** 把 **神经科学组织规律** 直接映射到 Transformer 的注意力矩阵，既提升 **解释性** 又提升 **性能**。  
- **Stepwise SSL** 与 **Contrastive‑as‑Spectral‑Clustering** 为自监督学习的 **内部动力学** 提供全新理论视角，帮助研究者在设计 loss/核函数时更有指导性。

---

## 4️⃣ 可解释、白盒与透明模型

| 论文 | 核心贡献 | 方法亮点 | 任务/数据集 | 备注 |
|------|----------|----------|--------------|------|
| **[6] LEURN: Learning Explainable Univariate Rules with Neural Networks** | 将 **单变量决策树规则** 嵌入 **全连接网络**，每层都生成可解释的 **univariate rule**，提供 **特征重要性、相似度、置信度**，并通过 **平滑参数** 在树‑型与普通 NN 之间切换。 | - 规则嵌入 + 线性组合解释 <br>- 可调平滑度 | 30+ Tabular 数据集（分类/回归） | 与 SOTA Tabular 方法性能相当，且保持完全可
