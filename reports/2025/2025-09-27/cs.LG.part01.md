# 2025-09-27 · cs.LG · Part 1/1

> 论文数：86 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑09‑27 cs.LG 研究动态报告**  
（共计 86 篇论文，覆盖 **稀疏专家模型、拓扑深度学习、表征几何、灾难性遗忘、联邦学习、LLM 安全与对齐、蒙特卡罗加速、时序建模、低比特量化、物理感知等** 多个前沿方向）

---

## Ⅰ 热点方向概览

| 序号 | 主题 | 涉及论文（序号） | 主要驱动因素 |
|------|------|-------------------|--------------|
| 1 | **稀疏专家模型 (Mixture‑of‑Experts, MoE) 的运行时可调性** | 1 | 需求在单一 checkpoint 上灵活切换稀疏度，以降低部署成本。 |
| 2 | **高阶拓扑学习 / Sheaf‑理论** | 2 | 将图卷积的 message passing 推广至 simplicial、cell、hypergraph 等更高阶结构。 |
| 3 | **语言模型表征几何及其训练阶段的几何演化** | 3 | 用谱度量（RankMe、α‑ReQ）揭示 pre‑training → post‑training 的三相几何变化。 |
| 4 | **灾难性遗忘（Catastrophic Interference）与可辨识潜在变量** | 4 | 通过 identifiability 理论把忘记现象形式化为 latent 变量对齐问题。 |
| 5 | **隐私‑感知联邦学习与自适应 NAS** | 5、8、33、34 | 结合差分隐私、个性化 NAS、服务器导向的任务分配以及微量化位宽，以满足 6G/边缘 AI 的隐私和异构性需求。 |
| 6 | **LLM 对齐、安全防御（jailbreak 防御、因果一致性、奖励‑优化）** | 6、17、22、26、38、79 | 针对 jailbreak、奖励‑hack、过度自信等安全缺陷提出图‑神经过滤、因果‑增强 PPO、可信度校准、Speculative Rollout 等方法。 |
| 7 | **基于学习的全局提案加速 MCMC / 组合优化** | 7、27、67 | 使用 Transformer 生成全局提案（IsingFormer）或统一路由求解器（URS）提升采样与多智能体 RL 效率。 |
| 8 | **时间序列 / 时空预测中的专家混合、层级 token 化** | 10、11、25、48、56、73、84 | 从动态学习率调度、可解释的时间序列原型（ProtoTS）到多尺度 token 化（RHYTHM）以及混合专家注意力（TimeExpert）。 |
| 9 | **低比特 / 极低位宽量化技术的突破** | 13、19、34、58、77、84、85 | 针对奇‑sigmoid、Muon optimizer、FP4、ternarization、diffusion LLM 等提出专门的初始化、量化或自适应位宽方案。 |
| 10 | **物理‑感知与科学机器学习** | 31、65、70、82、85、88 | 在 PDE、流体、科学仿真等场景加入频域适配、物理约束、激活‑稀疏等技巧，提升可解释性与效率。 |
| 11 | **解释性、可视化与模型稳健性分析** | 12、15、30、45、51、63、71、75、81 | 通过注意力图、sheaf laplacian、密集关联记忆、因果表示、Influence‑Function、group‑invariant Barron 框架等方法，对模型内部结构进行系统诊断。 |
| 12 | **新型训练框架与调度（动态学习率、持续学习、对抗生成）** | 9、20、36、39、44、58、69、76、83 | 包括链‑嵌入分析、潜在 ODE 调度、离散扩散的 P‑ELBO、分布式稀疏等前沿技术。 |

> **总体趋势**：  
> 1. **“一模型多任务/多稀疏度”** 由 MoE‑PHDS 启示，成为减轻模型管理成本的关键方向。  
> 2. **拓扑/高阶结构学习** 正在从图到 sheaf，理论与实践同步推进。  
> 3. **表征几何** 从 “loss 曲线” 进入 “谱几何” 视角，为理解大模型的能力出现提供量化工具。  
> 4. **隐私‑联邦 + NAS** 的深度融合，表明边缘 AI 已进入 **“模型‑即‑服务”** 阶段。  
> 5. **LLM 安全** 与 **因果‑一致性** 正在从“后处理过滤”向“训练期间因果奖励”迁移。  
> 6. **低比特／极低位宽量化** 从 8‑bit、FP4 到 1‑bit（sigma‑delta）快速演进，硬件适配力显著提升。  
> 7. **物理感知与科学仿真** 正在建立 **“物理‑约束‑异构‑适配”** 的统一框架，推动 AI 在高可信度领域的落地。  

---

## Ⅱ 代表性工作深度拆解

### 1. 稀疏专家模型：**MoE‑PHDS**（[1]）  
- **核心贡献**：提出 **Post‑Hoc Declared Sparsity (PHDS)**，只需一次 **SFT**（轻量微调）即可在同一 checkpoint 上实现任意 **k‑top** 稀疏度。  
- **方法亮点**：跨稀疏度混合训练 + 高稀疏度 Curriculum，保持模型结构不变，避免 token‑level heuristics。  
- **实验**：在 OLMoE‑1B–7B、Qwen1.5‑MoE‑A2.7B 等模型上，同等或超过 oracle 级别表现，跨稀疏度一致性提升 **22 %**。  
- **意义**：把 **全局稀疏度** 设为 **一等服务原语**，显著简化多任务部署。

### 2. 高阶消息传递与 Sheaf‑理论（[2]）  
- **贡献**：系统化 **Sheaf Laplacian** 对 **Hodge Laplacian** 的改进，展示在 **k>0** 时的局限并提供 **higher‑order sheaf diffusion** 的新理论与实现。  
- **实验**：对 simplicial、hypergraph 数据集进行对比，证明 **sheaf‑diffusion** 在捕获高阶拓扑特征上更具表达力。  
- **意义**：为 **Topological Deep Learning** 提供了从 **抽象代数** 到 **可实现算法** 的完整桥梁。

### 3. 语言模型表征几何（[3]）  
- **贡献**：提出 **RankMe** 与 **α‑ReQ** 两个几何度量，发现 **pre‑training** 经过 **warm‑up → entropy‑seeking → compression‑seeking** 三阶段。  
- **实验**：在 OLMo (1B‑7B) 与 Pythia (160M‑12B) 上复现，验证相同几何转变对应 **n‑gram 记忆峰值** 与 **下游任务跃升**。  
- **后训练分析**：SFT/DPO 增强 “entropy‑seeking”，强化 **in‑distribution** 表现却削弱 **OOD**；RLVR 则推动 “compression‑seeking”，提升 **reward alignment**。  
- **意义**：提供一种 **可视化几何轨迹**，帮助解释大模型能力的出现与消亡。

### 4. 迁移学习视角下的灾难性遗忘（[4]）  
- **创新**：把忘记现象建模为 **Partial‑Task‑Aware (PTA) 与 All‑Task‑Aware (ATA) 表征距离**，并利用 **identifiability** 理论通过 **KL‑最小化** 学到共享潜在变量。  
- **方法**：两阶段训练（MLE + KL）形成 **\ourmeos** 框架。  
- **实验**：在合成任务与 benchmark（如 Permuted MNIST、Split CIFAR‑10）上显著降低忘记率，验证理论保证。  

### 5. 隐私‑感知联邦学习 + NAS（[5]）  
- **核心**：**DP‑FedNAS**（DP‑enhanced Federated Neural Architecture Search）在 **样本级表示** 上实现 **personalized DP**，并通过 **privacy‑aware NAS** 自动搜索本地化网络结构。  
- **实验**：在 CIFAR‑10/100 上相比 **PerFedRLNAS** 提升 **6.82 %** 准确率，同时模型体积压缩 **10×**、通信量压缩 **20×**。  
- **意义**：首次把 **DP** 与 **NAS** 同时加入联邦学习，兼顾 **隐私、效率、异构适配**。

### 6. LLM jailbreak 防御：**GuardNet**（[6]）  
- **方法**：构建 **结构化图**（顺序、句法、注意力）并在 **prompt‑level** 与 **token‑level** 双层 GNN 过滤。  
- **成果**：在 LLM‑Fuzzer、PLeak 数据集上 **prompt‑F1** 从 **66.4 % → 99.8 %**，**token‑F1** 提升 **48 %→91 %**，且 latency 仍可接受。  

### 7. 学习式全局 MCMC 提案：**IsingFormer**（[7]）  
- **核心**：使用 **Transformer** 学习 **Ising** 系统的全局自回归提案，在 **Parallel Tempering** 中加入一次全局提案即可显著加速热化。  
- **实验**：2D Ising 采样、3D Spin‑glass 优化、整数分解任务均呈现 **数千倍** 加速或更低能量解。  

### 8. “服务器导向”联邦学习（[8]）  
- **创新**：在 **FedDRM** 框架中，中心服务器通过 **密度比模型 + 经验似然** 同时完成 **本地模型学习** 与 **新 query → 最佳 client** 匹配。  
- **实验**：在医学、金融 benchmark 中实现 **模型精度提升 + 客户端匹配准确率提升**，展示 **heterogeneity as a feature**。  

### 9. LVLM 语言先验分析（[9]）  
- **方法**：提出 **Visual Integration Point (VIP)** 与 **Total Visual Integration (TVI)**，通过 **chain‑of‑embedding** 定量衡量视觉信息对输出的影响。  
- **发现**：所有 10+ LVLM 在 **中层** 出现 VIP，且 **TVI** 能稳健预测 **语言先验强度**。  

### 10. 动态学习率调度（[10]）  
- **核心**：将学习率调度建模为 **latent ODE**，在 **HPO Run** 中学习训练过程的潜在动力学，预测未来最优学习率曲线。  
- **结果**：在 CNN/ResNet 图像分类、Transformer 语言建模上均实现 **SOTA** 泛化，且找到的学习率曲线明显偏离传统 **cosine / step** 形式。  

### 11. 可预测性对齐的时间序列评估（[11]）  
- **贡献**：提出 **Spectral Coherence Predictability (SCP)** 与 **Linear Utilization Ratio (LUR)**，解耦 **数据本身的可预测性** 与 **模型利用度**。  
- **洞察**：证实 **predictability drift**（难度随时间波动），并提出 **复杂模型 ↔ 低可预测性**、**线性模型 ↔ 高可预测性** 的架构选型原则。  

### 12. 可穿戴多传感器持续学习（[12]）  
- **框架**：**CLAD‑Net** 融合 **self‑supervised Transformer**（长时记忆） + **CNN + 知识蒸馏**（防忘记），实现 **跨主题、少标注** 的持续 activity recognition。  
- **实验**：在 PAMAP2 上 **最终精度 91.36 % / 忘记率 8.78 %**，显著优于 **ER、EWC** 等基线。  

### 13. 奇‑Sigmoid 激活的信号保持初始化（[13]）  
- **技术**：针对 **odd‑sigmoid**（如 **SiLU、Swish** 的奇函数形式），提出 **Signal‑Preserving Weight Init**，在保持 **前向方差** 与 **梯度范数** 两方面均优于传统 Gaussian init。  
- **实验**：在 CIFAR、ImageNet、物理信息神经网络（PINN）上表现出对 **深度‑宽度** 的鲁棒性提升。  

### 14. 分布式 Critic 赋能 Flow‑Policy（[15]）  
- **方法**：**Distributional Flow Critic (DFC)** 使用 **flow matching** 学习 **return distribution**，为 **flow‑based policy** 提供更丰富的贝尔曼目标。  
- **效果**：在 D4RL 与 OGBench 上在 **多模态** 动作空间任务上显著超越传统 scalar critic。  

### 15. 网络基础模型 (NFM) 的表征分析（[16]）  
- **三阶段评估**：**Embedding Geometry**、**Metric Alignment**、**Causal Sensitivity**。  
- **发现**：四大 NFMs 均表现出 **高度各向异性**、**特征敏感度不一致**，但通过 **微调对齐** 可提升 **F1 +0.35**。  

### 16. 扩散模型灵敏度分析（[17]）  
- **技术**：利用 **黑箱 score 网络** 与其输入梯度，推导 **方向导数** 公式，实现 **样本级** 对 **训练集扰动** 的敏感度估计，仅需 **一次采样**。  
- **验证**：与实际再训练后样本变化高度相关，提供 **高效的安全审计** 手段。  

### 17. 因果‑增强 RL 策略优化（[18]）  
- **框架**：**Causally‑Enhanced Policy Optimization (CE‑PO)**，在 PPO/GRPO 中加入 **因果一致性** 奖励（基于 **Jacobian‑sensitivity** 与 **counterfactual hardening**），通过 **Minkowski mean‑power** 融合准确率与因果连贯度。  
- **实验**：四大 reasoning 基准上 **准确率提升 5.5 %**，对 **correlation‑causation flips** 与 **轻度 counterfactual edits** 显著更稳健。  

### 18. 区块链欺诈检测的 Ensemble GNN（[19]）  
- **模型**：融合 **GCN、GAT、GIN** 的 **软投票** Ensemble，在 **Elliptic** 数据集上实现 **<1 %** 假阳率，召回率领先单模型基准。  
- **特色**：提供 **quantum‑ready** 接口，为未来 **量子特征映射** 留下扩展空间。  

### 19. Muon Optimizer 8‑bit 量化（[20]）  
- **贡献**：在 **Muon**（基于矩阵正交化的优化器）上实现 **块级 8‑bit 量化**，兼容 **线性量化**，在 **Chinchilla‑optimal** 规模模型上保持 **验证损失** 与 **下游表现** 不变，同时 **状态内存削减 62 %**。  

### 20. 人类迁徙预测的层级时间 Token 化（[21]）  
- **框架**：**RHYTHM** 将每日轨迹切分为 **层级 token**，使用 **LLM** 作为通用时空预测器，加入 **prompt embedding** 进行 **双向信息流**。  
- **结果**：在三大真实移动数据集上 **整体精度 +2.4 %**，
