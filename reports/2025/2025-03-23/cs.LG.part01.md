# 2025-03-23 · cs.LG · Part 1/1

> 论文数：35 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑03‑23 cs.LG 日度研究动态报告**  
（共 35 篇论文，全部基于提供的标题‑摘要撰写，未加入任何推断或捏造信息）

---

## 1. 本日热点研究方向概览  

| 方向 | 涉及篇数 | 核心议题 |
|------|----------|----------|
| **图结构学习 & 图‑级异常检测 / 数据价值评估** | 5（[1],[3],[16],[17],[26]） | 用 **Mamba‑style state‑space模型**、负样本削减、Shapley‑价值、公平去学习、对抗校准提升图模型的检测、解释与公平性。 |
| **数据蒸馏 / 训练数据压缩** | 3（[2],[4],[8]） | 将 **Dataset Distillation** 推向 **量子神经网络**、**网络剪枝（Lottery Ticket）**、以及 **Meta‑Black‑Box Optimization** 中的代理模型学习。 |
| **自监督对比学习在图 / 多模态** | 2（[3],[19]） | 重新审视负样本数量（E2Neg）和 **视频‑训练的价值函数** 用于稀疏奖励的在线 RL。 |
| **可解释/可校准的模型** | 4（[6],[7],[10],[26]） | 决策后校准误差、统计自监督特征交互、业务流程自解释网络、GNN 对抗式置信度校准。 |
| **大模型微调与高效推理** | 5（[20],[23],[30],[32],[24]） | **RaNA 适配器**、**DeLoRA**、**SplitFrozen**、**HAT**、以及 **自适应多保真度 RL**。 |
| **强化学习与决策系统** | 4（[13],[18],[25],[24]） | RLHF 奖励过度优化、供应链多代理 RL、稀疏奖励探索 (KEA) 与多保真度方差降低。 |
| **物理/微分方程求解的神经网络** | 2（[15],[21]） | **PINN** 自适应/迁移学习综述、理论‑实践采样复杂度差距。 |
| **元学习、领域泛化、优化** | 4（[31],[22],[11],[12]） | 算术元学习、黑箱鞍点贝叶斯优化、神经算子超参数搜索库、表示几何视角的特征学习。 |
| **公平性、隐私 & 机器学习法规** | 2（[5],[17]） | 采样偏差的公平度量、**FROG** 图结构公平去学习。 |
| **医学/健康相关的联邦学习** | 2（[9],[27]） | 医疗场景的 **FedDAH** 动态分配超网络、无聚合的 **FedSKD** 异构联邦蒸馏。 |
| **应用层面：系统诊断、预测、生成** | 5（[14],[33],[34],[35],[28]） | 因果位置预测、脊柱手术结局预测、LLM 生成因果回路图、MILP 约束排序、学习者数据 GAN 填补。 |
| **其它新颖方法** | 2（[29],[30]） | **LoRA‑Subtraction** 形成抗漂移空间、**SplitFrozen** 的设备‑端冻结 + LoRA 服务器微调。 |

> 综上，**图结构学习、数据蒸馏、模型可解释/可校准、以及大模型高效微调/推理** 是本日最为集中且交叉最多的研究热点。

---

## 2. 代表性工作细分及技术要点  

### 2.1 图‑级异常检测：**GLADMamba**（[1]）  
- **任务**：无监督图‑级异常检测（UGLAD），适用于社交网络、药物发现、毒性分子等。  
- **创新**：首次把 **Mamba（Selective State‑Space Model）** 融入图异常检测。提出两大模块：  
  1. **View‑Fused Mamba (VFM)**：Mamba‑Transformer 结构，融合多视图图信息并通过选择机制聚焦异常相关特征。  
  2. **Spectrum‑Guided Mamba (SGM)**：利用 **Rayleigh 商** 引入谱信息，引导嵌入的细化。  
- **优势**：动态抑制无关信息，线性时间复杂度捕获长程依赖。实验证明在 12 个真实数据集上超越所有 SOTA。  

### 2.2 负样本重新思考：**E2Neg**（[3]）  
- **核心发现**：在 InfoNCE 损失中，**大量负样本** 反而削弱语义区分能力；少量高质量、拓扑上不耦合的负样本即可提升判别性。  
- **方法**：从图全局结构中挑选 **代表性负样本**，并在训练时只使用这些负样本。  
- **效果**：显著降低计算开销（约 80% 训练时间缩减），在多个公开图数据集上保持或提升性能。  

### 2.3 数据蒸馏的跨域扩展  

| 论文 | 目标 | 关键技术 | 实验亮点 |
|------|------|----------|----------|
| **[2] Finding Stable Subnetworks at Initialization with Dataset Distillation** | 在迭代幅度剪枝（Lottery Ticket）中使用蒸馏数据 | 将 **蒸馏样本** 作为内部循环的训练集；分析**线性模式连通性**；发现蒸馏剪枝倾向于去除导致 **loss landscape sharpness** 的参数 | 用 **150×** 更少的训练点匹配 ResNet‑18 / CIFAR‑10 的 Lottery Ticket 性能；在更高稀疏度下仍保持强鲁棒性 |
| **[4] Dataset Distillation for Quantum Neural Networks** | 为 **QNN** 降低训练成本 | 设计 **残差 LeNet‑style 量子模型**，在PQCs 中加入 **可训练 Hermitian 可观测量**；引入 **非可训练 Hermitian** 以提升稳定性 | 在 MNIST、CIFAR‑10 上，量子 LeNet 在 91.9% / 50.3%（接近经典 LeNet）下获得相似精度；蒸馏后只需极少训练样本 |
| **[8] Surrogate Learning in Meta‑Black‑Box Optimization** | 减少 **MetaBBO** 的函数评估开销 | 训练 **Kolmogorov‑Arnold Networks (KAN)** 作为目标函数的 **相对顺序感知** 代理；RL‑驱动的 **Differential Evolution** 配合代理进行策略学习 | 在高维基准上保持与最新方法相当的收敛速度，评估次数显著降低；提供开源实现 |

### 2.4 图神经网络校准与公平性  

| 论文 | 关注点 | 方法细节 | 实验结论 |
|------|--------|----------|----------|
| **[26] Enhance GNNs with Reliable Confidence Estimation via Adversarial Calibration Learning** | 解决 **Group‑wise** 置信度失效 | 用 **对抗训练** 自动发现校准差的节点子群；引入 **可微分 Group‑ECE** 损失进行细粒度校准 | 在多种真实图数据上全局和局部 ECE 均显著下降，优于传统后处理校准 |
| **[17] FROG: Fair Removal on Graphs** | 图去学习过程中的 **公平性** 失衡 | 联合优化 **图结构重连** 与 **模型参数**；在删除冗余边的同时通过 **目标导向的边增添** 维持公平；设计 **最坏情形评估** 机制 | 在社交网络/推荐系统的真实数据上实现更低的公平差距（ΔDP）且去学习效果更佳 |
| **[5] On the Origins of Sampling Bias** | 采样偏差对 **公平测度** 的影响 | 明确定义 **Sample Size Bias (SSB)** 与 **Underrepresentation Bias (URB)**；系统实验评估两者在多个基准数据集与主流学习算法中的表现 | 给出 **实践建议**：在数据收集阶段控制 SSB 与 URB，避免对特定子群的系统性放大偏差 |

### 2.5 可解释/自解释模型  

| 论文 | 任务 | 创新点 | 结果 |
|------|------|--------|------|
| **[6] Decision from Suboptimal Classifiers: Excess Risk Pre- and Post-Calibration** | 量化 **近似后验** 的决策风险 | 推导 **miscalibration‑induced regret (R^CL)** 与 **grouping‑loss regret (R^GL)** 的解析式与紧上/下界；提供通过 **校准曲线** 与 **grouping loss estimator** 的实用估计方法 | 在 NLP 二分类任务中展示可辨别何时仅校准足够，何时需要更高级的后训练 |
| **[7] Interpretable Feature Interaction via Statistical Self‑supervised Learning on Tabular Data** | 高维表格数据的 **解释性特征交互** | 三阶段管线 **Spofe**：① 基于 **Kernel PCA** 生成自监督信号；② 将信号提炼为 **稀疏多项式**；③ 采用 **多目标 Knockoff** 进行 FDR‑控制与显著性检验 | 在回归/分类基准上超越 KPCA、SKPCA，提供明确的特征交互解释 |
| **[10] Self‑Explaining Neural Networks for Business Process Monitoring** | 业务流程的 **预测+解释**（Next Activity Prediction） | 将 **LSTM** 与 **自解释模块** 同步训练，使每次预测伴随简洁、可信解释；引入解释正则化提升解释 **faithfulness** 与 **效率** | 与后置解释方法相比，解释质量更高且推理成本降低 30%——预测准确率未受影响，甚至略有提升 |
| **[26] (同上)** | GNN 校准 | 对抗式自适应校准 | 同上 |

### 2.6 大模型微调与推理加速  

| 论文 | 场景 | 方法 | 关键实验 |
|------|------|------|----------|
| **[20] Adaptive Rank Allocation: Speeding Up Modern Transformers with RaNA Adapters** | LLM 推理加速 | **RaN​A** 结合 **低秩分解** 与 **自适应遮罩**，对 **MLP** 与 **Attention** 线性层统一降维 | 在 SOTA Transformer 上 **≈44%** FLOPs 减少时，困惑度提升 ≤7，准确率提升 ≤8% |
| **[23] DeLoRA: Decoupling Angles and Strength in Low‑rank Adaptation** | 参数高效微调 (PEFT) | 对 LoRA 矩阵进行 **归一化 + 强度缩放**，实现 **角度学习** 与 **强度学习** 解耦 | 在图像生成、NLU、指令微调三个任务上匹配或超越 LoRA、ETHER 等基线，且对超参数更稳健 |
| **[30] SplitFrozen** | 边缘设备上 LLM 私有化微调 | **Split Learning**+ **模型层冻结**（设备端） + **LoRA**（服务器端）+ **流水线并行** | 在 GPT‑2 / LLaMA‑3.2 上，模型精度提升 69.4%（极度不平衡数据），设备计算下降 86.8%，总训练时间下降 50.2% |
| **[32] HAT** | 端‑云协同 LLM 推理 | **U‑shape**+**Speculative Decoding**，分为 **输入/输出子模型 + 适配器**（端），**中间解码层**（云）并采用 **prompt chunking** 降低隐藏状态传输 | 30 台 Jetson + 8×A6000 GPU 实验显示 **TTFT** 降低 41‑54%，**TBT** 降低 41‑77%。 |
| **[24] Adaptive Multi‑Fidelity RL** | 工程设计优化（octocopter） | 同时使用 **多个非层级低保真模型** 与 **高保真模型**，依据 **低保真策略/经验** 与 **高保真策略对齐** 动态调度 | 与传统层级多保真 RL 相比，方差降低 30%+，收敛更快，且无需手动调度计划 |

### 2.7 强化学习、RLHF 与供应链  

| 论文 | 关键任务 | 方法亮点 | 实验验证 |
|------|----------|----------|----------|
| **[13] Mitigating Reward Over‑Optimization in RLHF via Behavior‑Supported Regularization** | 防止 LLM 在 RLHF 中的 **奖励过度优化** | 引入 **行为政策（行为分布）** 作为 **in‑distribution** 区域；构造 **Behavior‑Supported Bellman Operator** 对 OOD 值进行惩罚 | 与 SOTA RLHF 基线相比，BSPO 生成的 OOD 响应显著减少，奖励与真实人类偏好更一致 |
| **[18] Iterative Multi‑Agent Reinforcement Learning for Real‑World Multi‑Echelon Inventory Optimization** | 供应链多层库存调度 | 结合 **图神经网络** 与 **多代理 RL**，提出 **Iterative MARL (IMARL)**，在 13 种网络结构/参数组合下均优于传统 DRL 与启发式 | 在真实仿真环境中，库存成本下降 12%‑18%，且可扩展至更高维度 |
| **[25] KEA: Keeping Exploration Alive** | SAC 在稀疏奖励下的 **探索效率** | 将 **novelty‑augmented SAC** 与 **标准 SAC** 通过 **切换机制** 协作，保持高新颖区域的随机性 | 在 DeepSea、DM‑Control 稀疏任务上，比最先进的 novelty 探索方法提升 30%‑45% 学习速度 |
| **[19] ViVa: Video‑Trained Value Functions for Guiding Online RL** | 利用 **非任务视频** 为在线 RL 提供细粒度奖励 | 训练 **目标‑条件价值函数**（intent‑conditioned）从多源视频学习，直接加入奖励 shaping | 在多个连续控制任务中，使用视频预训练价值函数可加速收敛 2‑3 倍，且对未见目标具备迁移能力 |

### 2.8 机器学习理论与算子学习  

| 论文 | 关注点 | 主要贡献 |
|------|--------|----------|
| **[15] Adaptive Physics‑informed Neural Networks: A Survey** | PINN 在 **收敛、再训练** 方面的局限 | 系统归纳 **迁移学习** 与 **元学习** 在 PINN 中的最新进展，展示如何在少量数据/计算下快速适配新 PDE 参数 |
| **[21] Theory‑to‑Practice Gap for Neural Networks and Neural Operators** | **采样复杂度** 与 **参数复杂度** 之间的差距 | 在 $L^p$ 与 Bochner $L^p$ 框架下给出 **上界**，证明在 ReLU 网络与 Deep Operator Networks（包括 Fourier Neural Operator）中，最优收敛速率受 **Monte‑Carlo $1/p$** 限制，量化理论‑实践差距 |
| **[12] Feature Learning beyond the Lazy‑Rich Dichotomy** | 传统 **lazy / rich** 二元划分不足 | 通过 **
