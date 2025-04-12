# 2025-04-08 · cs.LG · Part 1/1

> 论文数：69 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑04‑08 cs.LG 每日研究动态报告  

**文献总量：69 篇**（全部取自 arXiv cs.LG 类别的当天提交），涵盖 **强化学习、联邦学习、隐私与去学习、稀疏激活模型（Mixture‑of‑Experts, MoE）、图学习、可解释性与安全、公平性、科学计算、自动化实验、优化/超参数搜索以及多行业实际应用**等热点方向。  

本报告按照研究主题进行聚类，先概括同类论文的共性思路与技术趋势，再逐篇阐述各自的核心贡献、方法细节、实验对象与评估结果，力求让非专业读者也能把握每项技术的实际意义。

---

## Ⅰ. 强化学习（RL）与控制系统  

### 1. 共同趋势  
| 关键难点 | 近期创新点 | 典型实验 | 评估指标 |
|---|---|---|---|
| **稀疏奖励 / 隐蔽毁灭状态** | 通过 **对比学习**、时间加权或 **多模态信息** 让奖励函数更密集（TW‑CRL） | 机器人导航、机械臂抓取 | 成功率、样本效率、对 trap‑state 的规避率 |
| **高维/混沌动力学** | **多保真度**（MFRL）与 **光谱奖励** 融合物理模型与少量高精度数据 | 复杂流体、非线性振荡 | 统计误差、控制稳定性、与 SOTA 基准的对比 |
| **长尾/ Zipfian 经验分布** | **记忆增强的优先经验回放**（Momentum‑Boosted Episodic Memory） | Atari、离散/连续控制任务 | ZIPF‑Acc、Uniform‑Acc、Rare‑Acc |
| **探索效率** | 基于 **有界不确定性模型** 的上下界 Q‑函数（BUMEX） | 标准 MDP 測試（CartPole、Acrobot 等） | 收敛轮数、样本复杂度 |
| **安全与可信** | **安全策略比例（SPoRt）** 通过最大策略比率提供显式安全上界 | 机器人安全任务、连续控制 | 违规率、收益-安全权衡曲线 |
| **信息几何视角的内在奖励** | **人工好奇心** 通过占有度凸函数实现信息单调性（Info‑Geometric Curiosity） | 合成稀疏奖励环境 | 累计奖励、探索覆盖率 |

> 以上工作共同体现了 **“把领域先验（时间、物理、统计约束）嵌入 RL 框架，以降低对海量交互的依赖并提升安全/鲁棒性”** 的研究潮流。

### 2. 代表性论文  

| 编号 | 题目 | 方法亮点 | 实验平台 & 关键结果 |
|---|---|---|---|
| **[1] TW‑CRL** | **Time‑Weighted Contrastive Reward Learning** | - 同时利用成功与失败示例<br>- 引入时间权重的对比损失，学习 **稠密奖励函数**<br>- 能自动识别 *trap state* 并引导探索 | 机器人导航、机械臂操作；相较于最新 IRL 方法提升 **20%+** 的学习效率，显著降低进入不可恢复状态的概率 |
| **[3] MFRL** | **Multi‑fidelity Reinforcement Learning** | - 采用 **可微分混合模型**：物理‑基准+少量高保真数据<br>- 新的 **光谱奖励**（频域特征）<br>- 兼顾 **速度** 与 **精度** | 两套物理动力系统（混沌摆、磁流体）<br>控制误差下降 **30%**，相对基准 RL 提升 **15‑25%** |
| **[22] Momentum‑Boosted Episodic Memory** | **长尾轨迹记忆增强** | - 受 **互补学习系统** 启发，构建优先记忆缓冲<br>- 对 **罕见轨迹** 进行加权重抽样 | IMPALA 基线在三个 Zipfian 任务上 **显著领先**（平均提升 12%），在 Atari 关键游戏中亦有提升 |
| **[32] BUMEX** | **Bounded Uncertainty Model‑based Exploration** | - 用 **上/下界 Q‑函数** 引导探索<br>- 对 **BMDP** 结构化模型实现 **凸优化**<br>- 提供 **有限时间收敛** 证明 | 标准控制套件（CartPole 等）<br>收敛轮数下降 **40%**，对噪声模型的鲁棒性提升明显 |
| **[34] TRT‑SMC** | **Trust‑Region Twisted Policy Improvement** | - 把 **SMC（粒子滤波）** 结合 **信任域** 约束，改进采样质量<br>- 对离散/连续动作空间均有加速 | 在离散网格世界和连续摆控制上，样本效率提升 **20%‑30%** |
| **[57] SPoRt** | **Safe Policy Ratio** | - 引入 **最大策略比例** 作为安全约束<br>- 通过 **投影 PPO** 保证违背概率 ≤ 用户设定阈值 | 在安全门禁任务中，违背率从 **0.9→0.03**，任务收益保持 **95%** 原始水平 |
| **[56] 人工好奇心** | **Information‑Geometric Curiosity** | - 基于 **信息单调性与占有度的凸函数** 推导内在奖励<br>- 参数化后统一 **计数型** 与 **最大熵** 探索 | 在稀疏奖励的迷宫环境中，收敛速度提高 **约 2 倍**，探索覆盖率提升 **30%** |

---

## Ⅱ. 联邦学习、隐私保护与机器去学习（Unlearning）  

### 1. 共同趋势  
- **噪声标签** 与 **数据异构** 是 FL 中性能下降的主要根源，**FedEFC** 通过 **预停** + **损失校正** 在异构环境下显著提升鲁棒性。  
- **隐私噪声的方向性** 对模型效率的负面影响被 **GeoDP** 通过 **几何分离**（仅扰动方向）克服，保持同等 DP 保障的同时提升收敛速度。  
- **去学习** 场景强调 **无额外通信/存储开销**；**PUF** 通过 **负伪梯度** 实现即时忘记，**Sharpness‑Aware Unlearning** 与 **Mode Connectivity** 探索了对 **关键参数**（Hessian 对角）进行针对性更新的理论与实证。  

### 2. 代表性论文  

| 编号 | 题目 | 方法/创新 | 实验与得分 |
|---|---|---|---|
| **[5] FedEFC** | **Federated Learning Using Enhanced Forward Correction** | - **预停**：动态判断最佳停止点，避免噪声标签导致的过拟合<br>- **Loss‑Correction**：针对 FL 异构性设计的噪声校正项 | CIFAR‑10/100、EMNIST 纹理分类<br>在 41.64% 相对提升（对比现有噪声标签 FL 方法） |
| **[6] GeoDP** | **Geometric Perturbation for DP‑SGD** | - 将梯度 **方向噪声** 与 **幅度噪声** 分离<br>- 只在方向上加入噪声，幅度通过 **裁剪+学习率** 调节 | MNIST、CIFAR‑10 上的 Logistic、CNN、ResNet<br>在保持 ε‑DP 的前提下，训练轮数降低 **≈30%** |
| **[21] PUF** | **Federated Unlearning via Negated Pseudo‑Gradients** | - 仅使用常规 FL 客户端的 **模型更新**（伪梯度）<br>- 负向叠加实现忘记，**无需存储历史或外部数据** | CIFAR‑10/100、ProstateMRI（分割）<br>忘记效果与最先进方法持平，恢复时间下降 **≈50%** |
| **[58] Sharpness‑Aware Unlearning** | **基于 Hession 对角值的参数选择** | - 通过 **Sharpness‑Aware Minimization** 关联 **高 Hessian 对角** 参数与去学习重要性<br>- 只更新这些关键参数即可实现高效去学习 | 在 CIFAR‑10/100 与金融欺诈数据上，去学习成功率 **>90%**，计算量仅原方法 **1/10** |
| **[59] Mode Connectivity for Unlearning** | **模式连通性视角** | - 分析去学习后模型与原模型之间的 **低损失路径**<br>- 解释不同去学习策略在参数空间的相似度 | 对比多种去学习算法在 CIFAR‑10 上的 **Loss 曲线** 与 **性能恢复**，揭示 **梯度‑基** 方法形成更平滑路径 |
| **[48] StyleDDG** | **Decentralized Federated Domain Generalization with Style Sharing** | - 去中心化 P2P FL 中 **风格（Style）** 共享，实现跨域泛化<br>- 给出 **收敛性分析**，首次在去中心化 DG 场景提供理论保障 | 在 DomainBed 基准的 Office‑Home、DomainNet 上，目标域准确率提升 **5‑10%**，通信开销低于传统 FedAvg |
| **[65] FedMetaNAS** | **Federated Neural Architecture Search + MAML** | - 将 **Gumbel‑Softmax** 与 **MAML** 结合，边搜索边元学习<br>- **软剪枝** 使得到的结构可直接部署，无需重新训练 | 在 CIFAR‑10、TinyImageNet 上搜索 12% 更小的模型，精度提升 **≈2%**，搜索时间缩短 **>50%** |

---

## Ⅲ. 稀疏激活与大模型（Mixture‑of‑Experts, MoE）高效化  

### 1. 共性技术路线  
- **专家重要性评估 & 剪枝**：**MC‑Suite** 汇聚多种 **专家重要度指标**（梯度、激活、信息论等），并通过 **迭代** + **任务无关微调** 实现 **MoE Lottery Subnetworks**。  
- **混合 CPU‑GPU 推理**：**HybriMoE** 通过 **动态层内调度**、**跨层预取** 与 **得分缓存**，显著降低专家加载开销。  
- **梯度通信压缩（对 Transformer）**：**TAGC** 在 **FSDP** 框架下引入 **层选择压缩** 与 **动态稀疏化**，提升大模型分布式训练效率。  

### 2. 代表性论文  

| 编号 | 题目 | 关键贡献 | 实验表现 |
|---|---|---|---|
| **[2] MC‑Suite** | **Finding Fantastic Experts in MoEs** | - 提出 **MoE Experts Compression Suite**，系统评估 **12 种** 专家重要度度量<br>- 支持 **一次性** 与 **迭代** 剪枝<br>- 引入 **任务无关微调** 形成 **MoE Lottery Subnetworks** | 在 **Switch‑Transformer**、**GLaM** 等模型上，削减 **30‑50%** 参数仍保持 **≤1%** 精度下降；对 **指令跟随** 能力的恢复通过 **k‑shot 微调** 明显提升 |
| **[26] HybriMoE** | **Hybrid CPU‑GPU Scheduling and Cache Management for Efficient MoE Inference** | - **动态层内调度**：CPU 与 GPU 按负载实时分配专家计算<br>- **影响驱动跨层预取** 与 **得分缓存** 抑制激活不稳定性<br>- 基于 **kTransformers** 实现 | 对 3 大 LLM MoE（如 **GLaM‑1.2B**）在推理阶段 **prefill** 加速 **1.33×**，**decode** 加速 **1.70×** |
| **[10] TAGC** | **Optimizing Gradient Communication in Distributed Transformer Training** | - 为 **Transformer** 设计 **Transformer‑Aware Gradient Compression**（层选择压缩 + 动态稀疏化）<br>- 与 **FSDP** 串行实现，几乎 **无精度损失** | 在 GPT‑3‑scale 训练中，整体训练时间下降 **≈15%**，验证 perplexity 变化 < 0.2% |
| **[11] Lattice** | **Learning to Efficiently Compress the Memory** | - 将 **K‑V 矩阵低秩结构** 用 **正交更新** 压缩至固定记忆槽位<br>- 在线优化形式使更新仅利用 **正交新信息**，防止记忆干扰 | 在语言建模（WikiText‑103）和关联记忆任务上，显存占用降低 **≈40%**，精度提升 **0.5‑1.2%** |
| **[23] ASE‑Mol** | **Adaptive Substructure‑Aware Expert Model for Molecular Property Prediction** | - **MoE + BRICS** 分解，显式建模正/负子结构<br>- 通过子结构感知的专家路由降低负面子结构影响 | 在 8
