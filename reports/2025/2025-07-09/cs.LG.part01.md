# 2025-07-09 · cs.LG · Part 1/1

> 论文数：91 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑07‑09 cs.LG（机器学习）每日研究动态报告  

> **报告撰写方式**：严格依据各篇摘要内容，所有模型、数据集、方法名称均保留原英文形式，未出现的内容绝不捏造。  
> **篇幅说明**：本报告覆盖 91 篇论文，已按照研究主题进行聚类，并在每个子主题中先概括共性，再逐篇点出创新点与实验亮点，兼顾科普性与信息密度。  

---

## Ⅰ. 能耗、算力与模型压缩——“更小更快更省”  
**热点概述**：随着大模型的算力需求呈指数级增长，降低训练/推理能耗、简化硬件实现成为重要方向。2025‑07‑09 的论文围绕 **二值前向‑前向（Forward‑Forward）训练、轻量优化器、低比特量化、稀疏适配器、边缘 MoE 缓存** 等多条技术路径展开。

| # | 论文标题 | 关键贡献 |
|---|----------|----------|
| **1** | *Energy‑Efficient Supervised Learning with a Binary Stochastic Forward‑Forward Algorithm* | 将 **Forward‑Forward** 训练扩展到 **二值、随机单元**；二值化把矩阵乘法转化为索引查找，硬件实现成本大幅下降；使用 **p‑bits（probabilistic bits）** 的磁性器件实现高速二值抽样；在 MNIST、Fashion‑MNIST、CIFAR‑10 上保持与实值 FF 相近的精度，估计可节约约 **10× 能耗**。 |
| **2** | *SoftSignSGD(S3): An Enhanced Optimizer for Practical DNN Training and Loss Spikes Minimization Beyond Adam* | 提出 **SignSoftSGD (S3)**：① 用 **p‑阶动量** 替代 Adam 的二阶方差预处理，提升鲁棒性；② 统一指数移动平均系数，使更新幅度始终被限制在 \([-1,1]\)，显著抑制 **loss spikes**；③ 融入 **Nesterov 加速**；理论证明收敛率 \(O(T^{-1/4})\)。实验表明在 10× 更大学习率下仍保持稳定，性能相当或优于 **AdamW**（需 2× 训练步数）。 |
| **14** | *The Primacy of Magnitude in Low‑Rank Adaptation* | 揭示 **LoRA** 性能的根本驱动是 **权重更新幅度**；提出 **LoRAM**：仅使用 **预训练权重的模** 来尺度正交基，既保留 **光谱初始化** 的优势，又无额外计算/存储开销。实验显示 LoRAM 在所有基准上与或超越光谱初始化，保持 LoRA 的高效特性。 |
| **56** | *Small Batch Size Training for Language Models: When Vanilla SGD Works, and Why Gradient Accumulation Is Wasteful* | 重新审视 **小 batch (≤1)** 训练，提出 **半衰期保持** 的 Adam 二阶动量调节规则；发现小 batch **不但训练稳定，还更高效**，在相同 FLOP 下常超越大 batch；甚至在不使用动量的 **Vanilla SGD** 下也能收敛。给出实用的 batch‑size 与超参数选取建议，反对 **gradient accumulation** 除非多机并行。 |
| **63** | *CCQ: Convolutional Code for Extreme Low‑bit Quantization in LLMs* | **2.0‑2.75 位** 量化方案 **Convolutional Code Quantization (CCQ)**：采用硬件感知的 **bit‑shift 编码 + 卷积码**，实现 **lookup‑free** 线性映射；在 **DeepSeek‑V3 (671B)** 与 **ERNIE‑4.5‑300B‑A47B** 上成功压至 2‑bit，单 GPU 可部署 300B 模型，显著降低显存与通信开销。 |
| **15** | *SlimCaching: Edge Caching of Mixture‑of‑Experts for Distributed Inference* | 针对 **MoE** 在边缘设备的存储瓶颈，提出 **Top‑K** 专家缓存优化；当 \(K=1\) 时转化为 **单调子模** 最大化问题，用 **\(1-1/e\)** 近似贪心算法求解；针对 \(K≥1\) 的非子模情形，设计 **递进贪心分解 + 动态规划**（加速版使用 **max‑convolution**），实现大幅推理时延下降。 |
| **60** | *Exploring Sparse Adapters for Scalable Merging of Parameter Efficient Experts* | 研究 **稀疏适配器**（只训练基网络的子集权重）作为 **PEFT** 的新基石；提出极简的稀疏适配器训练流程，性能**超过 LoRA 与全量微调**；进一步实验显示，在 **20 任务合并** 场景下，稀疏适配器的 **合并后内分布性能** 领先于 LoRA，尽管跨任务泛化仍有提升空间。 |
| **58** | *Automating Evaluation of Diffusion Model Unlearning with (Vision‑) Language Model World Knowledge* | 虽非压缩本身，但提供 **自动化评估框架**，帮助量化 **diffusion model** 在 **unlearning** 后的残余误伤；此类工具在 **模型压缩/微调后安全评估** 中将成为标准流程。 |
| **57 / 68 / 71** | *Does Data Scaling Lead to Visual Compositional Generalization?* / *Scaling can lead to compositional generalization* / *Simple Yet Effective: An Information‑Theoretic Approach to Multi‑LLM Uncertainty Quantification* | 这三篇虽然聚焦 **通用大模型**，但共同指出 **规模 (数据+模型) 与多视图/多模型融合** 能显著提升 **组合泛化** 与 **不确定度估计**，间接推动 **更小更稳的模型**（如在稀疏/低比特场景下仍保持鲁棒）。 |

**整体趋势**：  
- **二值/稀疏 + 前向‑前向** 取代传统 **反向传播**，有望在 **专用硬件 (p‑bit, FPGA)** 上实现 **10× 能耗降低**。  
- **优化器层面** 正在向 **sign‑like、p‑阶动量** 与 **统一 EMA** 迁移，以在 **更大学习率** 下保持收敛并抑制 loss spikes。  
- **低比特量化** 与 **稀疏适配器** 正在实现 **百亿参数 LLM 的边缘部署**，为 **“一机单卡”** 场景提供可行路径。  
- **小 batch + 轻量 SGD** 重新证明 **无需 gradient accumulation**，对显存受限的训练平台（尤其是 **边缘与移动设备**）意义重大。  

---

## Ⅱ. 联邦学习、去中心化与分布式协同——隐私、异构与通信的三重平衡  

| # | 论文标题 | 亮点摘要 |
|---|----------|----------|
| **5** | *FedDifRC: Unlocking the Potential of Text‑to‑Image Diffusion Models in Heterogeneous Federated Learning* | 将 **diffusion 表征** 引入联邦学习；提出 **文本驱动对比** 与 **噪声驱动正则化** 两大机制，缓解 **数据非 i.i.d.**；提供 **自监督** 版可在无标签下运行，理论上证明 **非凸目标下收敛**。 |
| **4** | *Mitigating Message Imbalance in Fraud Detection with Dual‑View Graph Representation Learning* | 对 **GNN** 诈骗检测的 **消息失衡**（欺诈节点信息被稀释）进行双视图建模；使用 **拓扑可达性模块** 与 **局部混淆去偏模块**；在三大公开诈骗数据集上显著提升检测率。 |
| **12** | *On the Surprising Effectiveness of a Single Global Merging in Decentralized Learning* | 通过 **单步全局模型合并**（final‑step merging）实现 **去中心化 SGD** 在 **高度异构数据** 下的 **收敛率等价于并行 SGD**；理论解释局部模型差异的“噪声”实际上是 **有益的正向信号**。 |
| **35** | *Intrinsic Training Signals for Federated Learning Aggregation* | **LIVAR** 利用 **Layer‑Importance 与 Variance** 以及 **SHAP‑驱动 LoRA 合并**，在不改模型结构的前提下实现 **联邦聚合** 的 **状态‑of‑the‑art** 表现。 |
| **46** | *DICE: Data Influence Cascade in Decentralized Learning* | 首次在 **去中心化网络** 中给出 **数据影响级联** 的可解释模型；提供 **近似闭式解** 说明影响传播受 **数据、拓扑、梯度曲率** 三要素共同决定。 |
| **42** | *Horizontal and Vertical Federated Causal Structure Learning via Higher‑order Cumulants* | 统一 **横向** 与 **纵向** 联邦因果发现，使用 **高阶累计量** 进行全局累计估计并递归源节点识别，实现 **因果强度矩阵** 的全局重建，实验覆盖合成与真实数据。 |
| **48** | *Noisy PDE Training Requires Bigger PINNs* | 虽主旨是 **PINN 大小下界**，但其 **噪声下的网络规模需求** 为 **联邦/去中心化** 场景提供了 **模型容量规划** 的理论依据。 |
| **53** | *On‑Device Training of PV Power Forecasting Models in a Smart Meter for Grid Edge Intelligence* | 在 **资源受限的智能电表** 上实现 **梯度下降 + 混合/低精度训练**，验证了 **边缘 FL** 训练的可行性，突破了传统 “云端训练” 的瓶颈。 |
| **54** | *Self‑Supervised Learning at the Edge: The Cost of Labeling* | 对 **SSL** 在边缘设备的 **能耗‑标签成本** 进行系统评估，提出 **半监督 + 资源感知** 的训练策略，为 **低功耗联邦预训练** 奠定实证基础。 |
| **57** | *Does Data Scaling Lead to Visual Compositional Generalization?* | 通过控制 **数据多样性** 与 **组合覆盖**，展示 **多样性是实现组合泛化的关键**；对 **联邦学习** 中 **数据分布多样化** 政策提供了方向性指南。 |
| **61** | *Str‑GCL: Structural Commonsense Driven Graph Contrastive Learning* | 引入 **一阶逻辑结构常识** 到 **GCL**，在 **去中心化图学习** 场景（例如跨边缘节点的协同）提供更稳健的表示。 |
| **68** | *Scaling can lead to compositional generalization* | 证明 **线性规模** 的 **MLP** 能实现 **任务组合的任意精确逼近**，对 **分布式** 与 **联邦** 场景中 **任务迁移** 有理论支撑。 |
| **71** | *Simple Yet Effective: An Information‑Theoretic Approach to Multi‑LLM Uncertainty Quantification* | 通过 **Jensen‑Shannon Divergence** 选取子集 LLM，提升 **多模型不确定度估计**，同样适用于 **联邦聚合时的模型不确定性评估**。 |
| **78** | *Natural Evolutionary Search meets Probabilistic Numerics* | 将 **贝叶斯数值** 与 **自然进化策略** 融合，为 **黑盒超参数搜索**（尤其在 **分布式/联邦** 环境下）提供更 **样本高效** 的优化方案。 |
| **81** | *AdeptHEQ‑FL: Adaptive Homomorphic Encryption for Federated Learning of Hybrid Classical‑Quantum Models* | 融合 **同态加密、差分隐私、量子电路**
