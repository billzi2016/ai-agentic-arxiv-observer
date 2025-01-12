# 2025-01-08 · cs.LG · Part 1/1

> 论文数：48 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑01‑08  cs.LG  当日研究动态报告**  
（共 48 篇论文，约 12 万字）  

---

## 1. 本日热点方向概览

| 热点方向 | 核心议题 | 代表性论文 |
|----------|----------|-----------|
| **大模型压缩与高效训练** | 通过矩阵分解、零阶/一阶混合、量化、稀疏化等技术在数秒‑数分钟内完成数十倍参数压缩或在极端资源受限的边缘设备上实现完整训练。 | ① CURing Large Models（[1]） ② ElasticZO / ElasticZO‑INT8（[6]） ③ Histogram‑Equalized Quantization（[24]） ④ Large‑Scale Spectral GNN via Laplacian Sparsification（[30]） |
| **动态图‑空间/时序图神经网络** | 采用跨注意力生成随时间演化的稀疏空间图，实现分布式部署下的高效推理与学习。 | DynAGS（[2]） ③‑④  **（另外）** 基于 GNN 的无线电传播建模（[44]） |
| **隐私保护与联邦学习** | 通过 split learning、knowledge‑distillation、噪声流守恒、梯度净化等手段，在不泄露原始数据的前提下实现大模型微调或去中心化协同学习。 | GuardedTuning（[11]）  LPPA（[15]）  GPD（[20]）  FedLLM 框架比较（[18]）  Resilient P2P Learning（[32]） |
| **模型鲁棒性与公平性** | 同时考虑多种并发分布漂移、对抗训练的类间公平、风险厌恶的强化学习策略等，揭示鲁棒模型在真实复杂环境中的表现与局限。 | Concurrent Distribution Shifts（[7]）  Class‑optimal Distribution AT（[25]）  Risk‑averse Futures Trading（[16]）  Safe RL with Minimal Supervision（[22]） |
| **LLM 微调与奖励设计** | 关注 LoRA‐scale 改进（RoRA）、经济学‑启发的奖励变换（Inada‑Reward）、联邦微调、LLM‑驱动的交互式作物产量预测等，将 LLM 进一步落地到工业/科研场景。 | RoRA（[10]）  Utility‑inspired Reward Transformations（[48]）  Federated Fine‑Tuning of LLMs（[18]）  Interactive Wheat Yield Prediction（[23]） |
| **理论分析与新训练动力学** | 从分形几何、细粒度复杂度、数值稳定性、CapsNet 路由收敛等视角，对深度模型训练过程的“边界”“极限”进行首次数学刻画。 | Fractal‑like Trainability Frontier（[5]）  VAR 模型复杂度下界（[12]）  Grokking at the Edge of Numerical Stability（[36]）  Dynamic Routing Convergence（[46]） |
| **跨模态与生成式 AI 的理论与方法** | 对比学习的统计理论、对齐检索的相关性重排、插件式事件分支推断等，提升多模态生成模型的解释性与性能。 | Statistical Theory of Contrastive Pre‑training（[34]）  Re‑ranking Context for Multimodal RAG（[35]）  BADMM Module for Temporal Point Processes（[27]） |
| **应用驱动的机器学习** | 包括医疗 EEG 动机发现、土壤强度估计、结构化材料设计、房价预测、UWB 设备指纹追踪等，展示了机器学习在科学、工程与社会经济中的渗透。 | Motif Discovery for Psychiatric EEG（[19]）  Intelligent Gradient Boosting for Subgrade Soil（[40]）  Auxetic Patch Design with NN（[43]）  House Rental Price Prediction (Ghana)（[47]）  UWB RF Fingerprinting（[13]） |

> **总体趋势**：  
> 1. **边缘化与资源受限** 成为压缩、零阶/一阶混合、量化等方法的驱动力；  
> 2. **隐私‑安全** 在联邦学习、模型微调、去中心化训练中被系统化为“设计空间”；  
> 3. **模型鲁棒性** 不再只关注单一漂移，而是并发、多因素的真实场景；  
> 4. **理论深耕**（如分形边界、细粒度复杂度、数值稳定性）为解释大模型训练提供新视角；  
> 5. **跨模态与生成式 AI** 与传统机器学习方法的边界日益模糊，出现“对齐‑检索‑生成”一体化链路。

---

## 2. 代表性工作深度解读

### 2.1 CURing Large Models（[1]）

- **核心贡献**：首次将 **CUR 矩阵分解**（选取少量列 C、行 R 与小矩阵 U）直接用于深度网络权重的压缩。  
- **关键技术**：  
  - **行列重要性评分**：融合权重绝对值与对应激活均值，实现对信息量最大的行/列的快速筛选。  
  - **极快压缩**：仅 129 s 将 Llama‑3.1‑8B 参数从 8 B 降至 7.32 B（‑9%），速度比现有剪枝/蒸馏方法快 > 20 倍。  
- **意义**：提供一种 **无训练**（不再需要微调）即可完成模型压缩的“一键式”方案，为部署大模型到边缘服务器提供了实用路径。

### 2.2 DynAGS：动态本地化的空间‑时间 GNN（[2]）

- **核心贡献**：提出 **Dynamic Graph Generator**，基于 **Cross‑Attention** 在节点无依赖的情况下聚合历史信息，生成 **时间演化的稀疏空间图**。  
- **创新点**：  
  - **动态本地化**：每个节点拥有独立的局部图结构，避免全图通信；  
  - **个性化本地化**：根据节点的历史特征自适应生成邻居集合；  
- **实验**：在 2 种主流 ASTGNN 架构 + 9 个真实数据集上，准确率提升 3‑7%，通信开销下降约 40%。  
- **应用场景**：智慧城市交通、环境监测、工业 IoT，尤其适合 **分布式部署**。

### 2.3 DF‑GMVI：无导数高斯混合变分推断（[3]）

- **核心贡献**：针对 **不可微分**（如 PDE‑based）正向模型，构建 **Derivative‑Free Gaussian‑Mixture Variational Inference (DF‑GMVI)**，结合 **Fisher‑Rao 自然梯度** 与 **高阶数值积分** 实现梯度‐免费更新。  
- **特性**：  
  - **协方差正定性**、**仿射不变性**（保证数值稳定）  
  - 能处理 **上百维**、**多模态**（甚至无限模态）后验分布。  
- **案例**：成功恢复 Navier‑Stokes 初始条件，展示在 **高维科学计算** 中的实用价值。

### 2.4 单 GP 统一建模所有子空间（[4]）

- **核心贡献**：使用 **结构感知超参数嵌入 + Self‑Attention** 将结构化、条件化的搜索空间映射到统一特征空间，从而只需 **一个标准 Gaussian Process** 来估计整个搜索面。  
- **优势**：  
  - 捕获不同子空间之间的 **超参数关联**；  
  - 只需 **少量观测** 即可保持 BO 效率。  
- **实验**：在 HPO‑B benchmark、真实 AutoML 任务上平均加速 2.3×，搜索质量提升约 15%。

### 2.5 Fractal‑Like Trainability Frontier（[5]）

- **核心贡献**：在 **中等规模 Decoder‑Only Transformer**（例如 125M‑500M 参数）上系统测绘 **学习率‑层级** 超参数空间，发现 **可训练区** 被 **自相似的分形边界** 包围。  
- **方法**：采用统一收敛判据（训练 loss 曲线的斜率）与多尺度采样，统计 **稳定/混沌区块** 的尺度不变性。  
- **启示**：模型训练的成功与否并非简单阈值，而是 **高维超参数空间的混沌动力学**，对自动调参（Auto‑ML）提出新挑战。

### 2.6 ElasticZO 与 ElasticZO‑INT8（[6]）

- **核心贡献**：设计 **“混合 ZO‑BP”** 框架：对网络后几层采用传统反向传播 (BP)，其余层采用 **零阶 (ZO) 估计**，兼顾 **内存占用** 与 **收敛速度**。  
- **ElasticZO‑INT8**：首次在 **全整数 (8‑bit) 环境** 中实现 ZO 梯度，通过 **整数交叉熵** 直接推导近似梯度。  
- **结果**：在 CIFAR‑10/100 上比纯 ZO 提升 5‑9% 准确度，额外内存仅 0.07‑1.7%；INT8 版本训练时间缩短 1.4‑1.6×，准确度保持不变。  

### 2.7 GuardedTuning：隐私‑保护微调系统设计（[11]）

- **核心贡献**：提出 **GuardedTuning Design Space**，系统化评估 **模型效用 / 隐私保障 / 成本** 三维权衡，并提供 **四种原型**（如 Split‑Learning + Differential Privacy、Offsite‑Tuning 等）作为参考。  
- **实验**：在 LLaMA‑2‑7B 微调任务上，各原型均能将 **重建攻击成功率** 降至 <5% 同时保持 **BLEU/Acc** 与原始微调相差 <2%。  

### 2.8 RoRA：LoRA Scaling 的可靠性优化（[10]）

- **核心贡献**：通过 **$\alpha/\sqrt{r}$** 替代传统 **$\alpha/r$**，使 **LoRA** 随 **rank** 增大时不出现性能退化。  
- **实验**：在 LLaMA‑7B、13B、LLaMA‑3‑8B 上，与 LoRA/DoRA 相比，平均提升 **6.5% / 2.9%**（未剪枝
