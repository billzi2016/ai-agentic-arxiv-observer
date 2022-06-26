# 2022-06-22 · cs.LG · Part 1/1

> 论文数：56 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑06‑22  cs.LG 当日研究动态报告**  
（共 56 篇论文，全文概括、核心贡献、方法要点、实验场景与数据集、趋势洞察）

---

## 1. 本日热点方向概览  

| 方向 | 涉及篇数 | 关键技术关键词 |
|------|----------|----------------|
| **图神经网络 (GNN) 与图‑语言融合** | 6 (1, 22, 25, 28, 36, 39) | 异构图、图卷积能量、子图‑增强、Relation‑aware 能量、Agent‑based 探索 |
| **联邦学习与去中心化模型校准** | 6 (2, 7, 12, 16, 44, 45) | 迁移‑层次回归、全局‑局部校准、量化鲁棒、Variational Bayes 聚合、系统异构 NAS、随机 DNN 层数上界 |
| **生成模型、预训练与防御** | 6 (3, 14, 15, 18, 40, 34) | 黑盒优化预训练 (BONET)、鲁棒通用对抗扰动、Diffusion‑驱动净化、NITS 采样、Tensor‑Network 学习、FID/IS 评估批判 |
| **鲁棒性、公平性与模型校正** | 5 (8, 10, 11, 17, 55) | Priming 逃逸 Shortcut、贝叶斯对抗解释、偏差‑委员会、FairGrad 重新加权、Gaussian 参数平滑 |
| **强化学习、模仿学习与离线/多智能体控制** | 9 (5, 24, 46, 49, 52, 53, 56, 31, 30) | Sim‑to‑Real、Auto‑Encoder 对抗模仿、行为 Transformer、潜在策略、层级前向模型、好奇心结构化世界模型、车库多车位 RL、Neural‑ODE 控制、行为学度量 |
| **医疗/健康与科学决策** | 3 (6, 21, 43) | 基于向量量化的癌症亚型、气象驱动交通拥堵预测、离线 RL 治疗败血症 |
| **解释性、可解释 AI 基准与可视化** | 3 (23, 29, 33) | 表示路径几何、OpenXAI 评测平台、解释‑基对抗再训练 |
| **优化与算法分析** | 4 (32, 41, 47, 48) | mini‑batch SGD 生成函数、PAC‑Bayes 冷后验、Langevin MC Thompson 采样、最优加权回归集成 |
| **系统与硬件层面加速** | 3 (27, 51, 54) | Tensor‑Streaming BERT 加速、激活压缩训练 GACT、FINGER 图近邻加速 |
| **其他新颖任务** | 2 (4, 38) | 多分辨率光伏功率预测+PSO 组合、共享子模型应对缺失值 |

> 以上热点相互交叉：如 **联邦学习** 与 **模型校准/公平** 常见于同一篇（FedBC、FedBC、Quantization‑Robust FL），**生成模型** 与 **对抗鲁棒** 同时出现于 **UAP** 与 **Diffusion Purification**。

---

## 2. 代表性工作深度解读  

### 2.1 图神经网络与图‑语言融合  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/数据集 |
|------|------|----------|----------|--------------|
| 1 | **Efficient and effective training of language and graph neural network models** | 首次在同一框架 **LM‑GNN** 中实现大规模 **BERT** 与 **GNN** 的阶段式微调，兼顾 **节点/边分类** 与 **链接预测**。 | - 先用异构图信息微调 BERT，再微调 GNN<br>- 多项系统优化（显存复用、梯度累积）提升训练可伸缩性 | Amazon query‑purchase‑product 图、多个公开异构图数据 |
| 22 | **Understanding convolution on graphs via energies** | 通过 **多粒子能量** 分析证明线性图卷积既能 **平滑** 也能 **锐化**（over‑sharpening），从能量视角解释 **同质** 与 **异质** 图的表现差异。 | 解析 Dirichlet 能量的推广，正负特征值分别对应 **吸引** 与 **排斥**；扩展到非线性 GNN 与时连续模型 | 合成与真实图（包括异质图）实验验证 |
| 25 | **Agent‑Net: Agent‑based Graph Neural Networks** | 引入 **神经代理 (Neural Agents)** 在图上自行漫游，计算复杂度 **独立于图规模**，理论上可超越 2‑WL 表达力。 | - 代理采用 **子线性** 探索策略<br>- 通过 **代理协作** 完成图级预测<br>- 证明可区分 2‑WL 无法区分的结构 | 合成难辨图、多个真实图分类基准 |
| 28 | **Descent Steps of a Relation‑Aware Energy Produce Heterogeneous GNNs** | 设计 **关系感知能量函数**，用 **优化下降步** 直接生成异构 GNN 层，兼顾 **长程依赖** 与 **防止过平滑**。 | - 能量函数的 **双线性** 设计捕获不同节点类型间异质关系<br>- **双层优化**（外层学习能量参数，内层执行一步梯度下降） | 8 大异构图基准，节点分类 |
| 36 | **Understanding and Extending Subgraph GNNs by Rethinking Their Symmetries** | 对 **Subgraph‑GNN** 的 **对称性** 进行系统分析，提出 **SUN**（统一子图网络），表达力上界 **3‑WL**，并提供更轻量的消息传递层。 | - 通过 **对称群约简** 降低设计空间<br>- 统一现有子图方法为一套 **可学习的** 消息层 | 多个标准图分类/回归数据集 |
| 39 | **Ordered Subgraph Aggregation Networks** | 首次使用 **可学习的子图采样**（基于离散概率的反向传播）替代手工或随机子图，解释 **子图大小 ↔ 表达力** 的理论关系。 | - 通过 **梯度可穿透的抽样** 学习子图分布<br>- 证明 **子图尺寸递增** 必然提升表达力（对应 k‑WL） | 标准 GNN 基准，计算时间显著下降 |

#### 趋势解读  
- **能量 / 优化视角** 正在取代传统的纯消息传递：从 **能量最小化**（22、28）到 **对称性约束**（36）再到 **优化步生成层**（28），为解释 GNN 何时平滑、何时锐化提供了理论依据。  
- **子图/代理模块化** 成为提高表达力的主流：**Agent‑Net**（25）与 **SUN**（36）/ **Ordered Subgraph**（39）展示了“**图‑内部搜索** + **可学习子结构**”的组合策略，显著突破 2‑WL 限制。  
- **跨模态融合**（语言+图）依然是工业落地热点，LM‑GNN（1）展示了 **stage‑wise 微调** 与 **系统级加速** 的可行路径，尤其在电商推荐等业务场景中已取得竞争性能。

---

### 2.2 联邦学习、去中心化训练与模型校准  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/数据集 |
|------|------|----------|----------|--------------|
| 2 | **Federated Latent Class Regression for Hierarchical Data** | 在联邦环境中引入 **层次潜类回归 (HLCR / FEDHLCR)**，通过 **混合线性回归** 兼顾 **非IID** 收敛与 **防过拟合**。 | - 贝叶斯推断 → 收敛保证<br>- 只需少量通信 | 噪声、层次结构的表格型数据 |
| 7 | **FedBC: Calibrating Global and Local Models via Federated Learning Beyond Consensus** | 将 **多准则优化** 表述为约束问题，提出 **FedBC**（原始‑对偶）实现 **全局‑局部模型精度平衡**。 | - Lagrangian 松弛<br>- 误差项随容忍参数可调 | Synthetic、MNIST、CIFAR‑10、Shakespeare |
| 12 | **Quantization Robust Federated Learning for Efficient Inference on Heterogeneous Devices** | 为 FL 引入 **量化感知** 的多变体 **FedAvg‑Q**，训练的模型在 **不同位宽** 下几乎不损失精度。 | - 量化感知损失<br>- 收敛分析（理论） | 标准 FL 基准（CIFAR‑10、FEMNIST 等） |
| 16 | **How to Combine Variational Bayesian Networks in Federated Learning** | 研究 **变分贝叶斯神经网络** 在 FL 中的 **聚合策略**，发现 **聚合分布的方差扩散** 对学习至关重要。 | - 实验评估 **不同聚合尺度**（均值/方差权重）<br>- 提供 **基准代码** | CIFAR‑10、SVHN、Fashion‑MNIST |
| 44 | **FedorAS: Federated Architecture Search under system heterogeneity** | 将 **NAS** 与 **跨设备 FL** 融合，自动搜索 **多规模模型**（适配算力不同的终端）并在 **非IID** 数据上共同训练。 | - 资源感知搜索空间<br>- 跨模态（视觉、语音、文本）实验 | 多任务数据集（CIFAR‑10、Speech Commands、EMNLP） |
| 45 | **Concentration inequalities and optimal number of layers for stochastic deep neural networks** | 给出 **随机深度网络** 隐层输出的 **浓度不等式**，并通过 **最优停机** 确定 **层数** 的理论上限。 | - 期望分类器 (EC) 误差上界<br>- 适用于 **SDNN** 结构 | ReLU SDNN 实例分析 |

#### 趋势解读  
- **模型校准/公平** 与 **联邦学习** 正在合并：从 **FedBC**（全局/局部平衡）到 **Quantization‑Robust FL**（硬件感知）再到 **FedorAS**（自动匹配硬件），发展出 **全链路系统‑算法协同** 的新范式。  
- **贝叶斯/概率聚合** 正在摆脱传统 **FedAvg** 的点估计局限，**Variational Bayesian** 与 **FEDHLCR** 展示了 **分布级合并** 的潜在优势。  
- **层数/噪声分析**（45）为 **深层随机网络** 在联邦噪声环境中的设计提供了 **理论指导**，对后续 **随机深度模型** 与 **FL** 的融合具有启示意义。

---

### 2.3 生成模型、预训练与防御  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 评估 |
|------|------|----------|----------|------|
| 3 | **Generative Pretraining for Black‑Box Optimization** | 提出 **BONET**：使用 **autoregressive Transformer** 在离线轨迹上预训练，随后在黑箱优化任务中作为 **优化器** 使用。 | - 单调转移采样策略<br>- Causal‑masked Transformer | Design‑Bench，平均排名第一 |
| 14 | **Robust Universal Adversarial Perturbations** | 生成 **对真实世界变换鲁棒** 的 UAP，利用 **概率鲁棒性界** 与 **子可微变换组合**。 | - 迭代算法，可支持任意可微变换<br>- 对未见雾化、JPEG 等也有效 | CIFAR‑10、ImageNet，提升 23% 鲁棒性 |
| 15 | **Guided Diffusion Model for Adversarial Purification from Random Noise** | 将 **扩散模型** 与 **随机平滑** 结合，实现 **对抗样本净化** 并提供 **可认证鲁棒性**。 | - 指导扩散过程 (+gradient) <br>- 认证 L2 半径 > 0.5 时比随机平滑提升 5% | CIFAR‑10，PGD‑L∞ 89.62% 鲁棒精度 |
| 18 | **A Study on the Evaluation of Generative Models** | 通过 **高质量合成数据集** 检验 **FID、IS** 与 **f‑divergence** 等真实分布度量的对应关系，指出细粒度比较的局限性。 | - 生成可评估的合成数据<br>- 系统化关联度量 | 多种 GAN / Diffusion 输出 |
| 40 | **Neural Inverse Transform Sampler (NITS)** | 将 **神经网络** 直接建模 **CDF**，实现 **一维/多维** 完全可微的 **逆变换采样**，兼具 **快速采样** 与 **准确似然**。 | - 精确计算归一化常数 Z<br>- 端到端可微 | CIFAR‑10、UCI 基准，达 SOTA |
| 34 | **tntorch: Tensor Network Learning with PyTorch** | 提供 **统一 API** 支持 **CP、Tucker、Tensor‑Train** 等张量分解，并兼容 **自动求导、GPU**。 | - 可微分张量代数<br>- 批处理、低秩截断 | 多任务张量学习实验 |

#### 趋势解读  
- **预训练 + 任务适配** 成为黑箱优化新范式：BONET（3）展示了 **离线数据 → 生成式优化器** 的完整流程，为高维实验设计提供了更高效的“先验”。  
- **鲁棒对抗** 与 **可认证防御** 双向推进：UAP（14）在 **变换鲁棒** 上取得突破
