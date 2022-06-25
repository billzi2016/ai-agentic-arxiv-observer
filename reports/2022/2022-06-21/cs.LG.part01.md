# 2022-06-21 · cs.LG · Part 1/1

> 论文数：57 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑06‑21 cs.LG 每日研究动态报告  

**全文基于 57 篇论文的标题与摘要撰写，所有专有名词均保留原文（英文）**  

---

## 1. 当日热点研究方向概览  

| 方向 | 代表性论文（序号） | 研究动机 | 主要技术/方法 |
|------|-------------------|----------|----------------|
| **鲁棒强化学习 / 对抗安全** | 1、11、37、18 | 强化学习在现实系统中会受到观测噪声、通信篡改或对手攻击的威胁。 | **Bootstrapped Opportunistic Curriculum Learning (BCL)**、**Message‑Ensemble Policy**、**Certified Randomized Smoothing (RDDRS)**、**Denoised Smoothing + Diffusion Model** |
| **图神经网络与图异常检测** | 2、9、41、47、30、17 | 大规模属性图、子图分布不均与噪声结构使得节点/图异常检测、嵌入、分布外检测变得困难。 | **BOND** 基准、**Propagation‑with‑Adaptive‑Mask‑then‑Training (PAMT)**、**Tensor‑Train (TT) 嵌入**、**Shifted Compression 框架**、**FED‑PUB**（个性化子图 FL） |
| **高效模型压缩与稀疏化** | 4、16、29、45、30 | 过参数化网络在推理阶段浪费算力与能源，尤其在边缘设备与大模型时代。 | **Renormalized Sparse Pruning**、**近似 Softmax / Squash**（CapsNet）、**EarlyCroP**（梯度流保持的早期剪枝）、**Iterative Charted Refinement (ICR)‑GP**、**Shifted Compression** 统一视角 |
| **联邦学习 / 隐私‑可持续 AI** | 13、15、24、26、39、52、45、30 | 多方协同训练面临通信瓶颈、异构硬件、隐私泄露、能耗与碳排放等实际限制。 | **Markov‑Noise Federated SA**、**FedFix**（异步 FedAvg），**能源/碳足迹分析框架**、**WrapperFL**（模型即插即用）、**sqSGD**（本地隐私 + 低比特量化）、**非均匀 Lipschitz‑DP‑SGD** |
| **预训练与合成任务** | 7、21、22、36、53 | 预训练的有效性是否依赖于真实大规模语料或可由简易合成任务替代仍是未解之谜。 | **LIME**、**Set‑function 合成任务**、**Algorithmic Gaussianization via LESS Sketching**、**Marginal Tail‑Adaptive Normalizing Flows**、**基于密度估计的元强化学习** |
| **安全/可解释的决策学习** | 6、20、35、40、34、31、42 | 在交通、医疗、能源、流体模拟等领域，模型必须满足安全、可解释或物理一致性要求。 | **Action‑Masking + 相位约束的 TSC**、**深度因果学习框架**、**Lyapun‑Density 模型**、**梯度增强物理信息网络 (gPINN)**、**PDE‑约束光流 + 物理纠正器**、**数字孪生与混合物理‑ML 框架**、**D‑CIPHER**（微分方程发现） |
| **可持续与绿色 AI** | 24、45、44、16、29 | 计算与能源成本成为模型规模的主要瓶颈。 | **能源/碳足迹分析框架**、**ICR‑GP 线性时空复杂度**、**CoCoPIE XGen**（全栈优化）、**近似计算的 CapsNet**、**早期剪枝** |
| **其他新颖应用** | 3、8、10、12、14、18、19、33、38、49、54、55、56、57 | 包括高维点云特征、知识图谱负采样、加密流量分类、智能泊车预测、情感识别主动学习、流体动力学、存活分析、RL 环境并行引擎、流行病预测、团队表现预测、交易执行、合成生物特征数据、奖励‑免费探索等。 | **Manifold Scattering Transform**、**负采样理论分析**、**OSF‑EIMTC 框架**、**Graph‑to‑Sequence 停车预测**、**CPC+降维 在情感 AL**、**RDDRS**、**R2‑AD2**、**Survival‑Kernets**、**EnvPool**、**EWNet**、**ST‑GCN**、**Dual‑Window Denoise PPO**、**BiometricBlender**、**RFOLIVE** |

> **总体趋势**：  
> 1. **安全/鲁棒**贯穿 RL、通信、模型压缩和认证方法；  
> 2. **联邦学习**从理论收敛、异步优化、隐私量化到**能耗/碳足迹**的系统化评估；  
> 3. **图学习**逐渐从单一节点预测走向 **子图联邦**、**嵌入压缩**、**OOD 检测**；  
> 4. **模型压缩**不再是训练后剪枝，而是 **早期/结构化剪枝** 与 **硬件感知近似** 的协同设计；  
> 5. **合成任务/理论分析**成为解释预训练、负采样、梯度分布等“黑盒”行为的主要手段；  
> 6. **跨学科融合**（物理信息网络、数字孪生、微分方程发现）正加速 AI 向真实系统迁移。  

---

## 2. 代表性工作深度解读  

### 2.1 鲁棒强化学习  
- **BCL (Bootstrapped Opportunistic Curriculum Learning)【1】**  
  - 将 **curriculum learning** 与 **bootstrapping** 结合：每个阶段先保留上一次跑出最高质量的解，再**跳跃**到更难的对手扰动阶段。  
  - 在 Atari **Pong** 中实现对抗噪声 **25/255** 的稳健性，远超现有 **5/255** 的上限。  
  - 代码已开源，提供可直接复现的基准。  

- **Certifiable Robust Multi‑agent Policy (Message‑Ensemble)【11】**  
  - 假设攻击者能篡改少数（< (N‑1)/2）通信消息。  
  - 通过 **随机遮蔽 (random ablation)** 多套消息集合并 **ensemble**，理论上在任意攻击算法下保持安全。  
  - 实验验证在多环境中显著提升对抗鲁棒性。  

- **Certified Free Robustness via Denoised Diffusion【37】**  
  - 将 **pre‑trained denoising diffusion probabilistic model** 与已有高精度分类器结合，实现 **2‑norm** ε=0.5 下 **71%** 认证准确率（ImageNet），无需任何微调。  

- **Riemannian Data‑Dependent Randomized Smoothing (RDDRS)【18】**  
  - 针对 **ANCER** 对输入旋转不变性缺失的问题，提出 **Riemannian** 参数化协方差矩阵的平移不变形式。  
  - 在 **MNIST** 上证实可认证更大的椭圆区域。  

### 2.2 图神经网络、异常检测与子图联邦  
- **BOND ① (Benchmark for Unsupervised Outlier Node Detection)【2】**  
  - 首个统一基准，评测 14 种从 **矩阵分解** 到 **最新 GNN** 的算法。  
  - 包含 **真实异常** 与两类 **合成异常**，并提供大规模 synthetic graph 生成器用于跑时/内存评估。  

- **PAMT (Propagation with Adaptive Mask then Training)【9】**  
  - 在 **结构感知** 传播中加入 **属性相似度掩码**，降低结构噪声的影响；采用 **迭代掩码更新**。  
  - 在四个真实属性网络上明显提升半监督节点分类的准确率与鲁棒性。  

- **TT‑Embedding for GNNs (Nimble GNN)【41】**  
  - 用 **Tensor‑Train (TT) 分解** 将节点嵌入表压缩至 **1.6k‑至 81k‑倍** 的压缩率，仍保持或提升精度。  
  - 对大规模图（如 OGB‑Products）在多 GPU 上实现显著加速。  

- **FED‑PUB (Personalized Subgraph Federated Learning)【17】**  
  - 传统子图 FL 只学习全局模型，忽视 **子图间的异构**。  
  - 采用 **功能嵌入 + 随机图输入** 计算本地 GNN 相似度，服务器端加权聚合；每个客户端再学习 **稀疏个性化掩码** 只更新相关参数。  
  - 在六个有/无重叠子图数据集上显著胜过已有基线。  

- **OOD 检测在图分类中的不确定性视角【47】**  
  - 系统比较近期 **不确定性估计** 方法在图分类 OOD 检测上的表现，发现没有“一刀切”方案，特征表示与 **预测分布** 的配合同等重要。  

### 2.3 高效模型压缩与稀疏化  
- **Renormalized Sparse Pruning【4】**  
  - 传统剪枝后直接使用稀疏网络，误差不会收敛。作者提出 **参数重新标定 (renormalization)**，在 MNIST、Fashion‑MNIST、CIFAR‑10 上实现 **显著精度提升**。  

- **近似 Softmax / Squash 用于 CapsNet Edge 部署【16】**  
  - 通过 **近似计算**（查表、线性近似）实现 **Capsule Networks** 中两大瓶颈算子的硬件友好版，评估 ASIC area、功耗、延迟，并量化对模型精度的影响。  

- **EarlyCroP (Early Compression via Gradient Flow Preservation)【29】**  
  - 通过 **梯度流保持** 在训练早期即确定稀疏结构，支持 **结构化剪枝**（如通道/块），实现稀疏网络在普通 GPU 上可直接训练。  

- **Shifted Compression 框架【30】**  
  - 统一 **梯度/模型差分压缩** 的理论视角，引入 **辅助向量** 来降低压缩方差。框架可推广至现有多种压缩算法并改进其收敛速度。  

- **Sparse Kernel GP via Iterative Charted Refinement (ICR)【45】**  
  - 对 **核高斯过程** 采用 **O(N)** 近似，结合多分辨率坐标图，实现 **1220 亿参数** 的 GPU 加速推理，精度与 SOTA 相当。  

### 2.4 联邦学习、隐私与可持续性  
- **Federated Stochastic Approximation with Markov Noise【13】**  
  - 证明在 **马尔科夫噪声 + 数据异构** 条件下 **线性加速**（N 次速）可实现，适用于 **on‑policy TD、off‑policy TD、Q‑learning**。  

- **FedFix (异步 FedAvg 的收敛强化)【15】**  
  - 引入 **随机聚合权重** 描述客端更新时延，提出 **FedFix** 实现异步聚合同时保持 **收敛稳定性**。实验显示在异步环境下收敛速度快而不牺牲稳健性。  

- **能源/碳足迹分析框架（Distributed & FL）【24】**  
  - 通过 **能耗模型 + 碳排放等价** 量化 **中心化、FL、全去中心化** 三类方案，给出 **通信效率、学习者规模** 的绿色设计准则。  
  - 两个 5G 场景（持续学习、强化学习）证实在满足 **通信/模型规模** 前提下才能实现真正绿色。  

- **WrapperFL（模型即插即用的工业 FL）【26】**  
  - 把 **现有模型的输入/输出** 包装为 FL 客户端，不需要重写模型结构或重新训练，适配 **异构模型、异构数据** 场景。实验表明在多任务、非 i.i.d. 条件下仍
