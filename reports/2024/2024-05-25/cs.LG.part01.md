# 2024-05-25 · cs.LG · Part 1/1

> 论文数：69 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑05‑25 cs.LG 每日研究动态报告**  
（共 69 篇论文，全文基于摘要原文撰写，未作任何捏造或推断）

---

## Ⅰ 热点方向概览  

| 序号 | 主题 | 关键技术/模型 | 主要应用/任务 |
|------|------|----------------|----------------|
| 1 | **安全、鲁棒与可信机器学习** | Verified Safe Reinforcement Learning (VSRL)、随机平滑 (Randomized Smoothing)、Certified Adapters、Catastrophic Over‑fitting分析、对抗性生成模型、梯度冲突规避 | 自动驾驶/机器人安全、图像/文本对抗鲁棒、强化学习安全证书 |
| 2 | **生成模型与扩散技术的跨域迁移** | Diffusion‑based RL (QVPO、DiffBid、DRAIL、Diffusion‑Reward Imitation)、Score‑based Generative Models (SGM)、Lie‑Group Diffusion、Conditional Diffusion for Auto‑bidding | 连续控制、广告出价、机器人模仿学习、分子/蛋白结构生成 |
| 3 | **联邦学习与分布式协同** | FedSheafHN、Client2Vec、Analytic Federated Learning (AFL)、FedGaLA、Secure Hierarchical FL、VFL Survey、Graph Hypernetworks (LoGAH) | 边缘智能、跨组织数据协同、异构设备间模型共享、隐私保护 |
| 4 | **可解释性、因果推断与弱监督** | Lamole（化学概念对齐解释）、C2VAE（因果‑相关 VAE）、Local Causal Structure Learning with Latent Variables、Proxy‑Variable 自动选择、Weak‑to‑Strong Generalization、Adversarial Weak Supervision (Convergence) | 药物发现、因果效应评估、数据标注成本降低、知识转移 |
| 5 | **大模型、稀疏化与高效推理** | MoEUT、PiToMe（Token Merging）、SLoPe（Sparse + Low‑rank adapters）、LoGAH（低秩图超网络）、Time‑SSM、BRO（Bigger‑Regularized‑Optimistic RL） | 大语言模型、Transformer 加速、连续控制、时间序列预测 |
| 6 | **学习理论与数据复杂度** | Operator‑learning data‑complexity (n‑widths)、SGD 在主导子空间的对齐误解、Adversarial Weak Supervision 收敛分析、R\'enyi Neural Processes (RNP) 对先验失配的缓解 | 理论上解释样本/参数需求、提升不确定性估计 |
| 7 | **资源调度与边缘智能** | ORRIC（在线资源分配）、On‑Device Dataset Condensation、Experience Replay、Edge‑Intelligence Retraining‑Inference Co‑location、Dynamic Quantum Resource Scheduling | 边缘服务器算力分配、实时模型更新、量子网络调度 |
| 8 | **数据合成与低资源学习** | GAN 生成医学图像、MSG‑GAN 生成乳腺癌切片、Dataset Condensation、Synthetic Data+Transfer Learning、Low‑resource Pre‑training (LoGAH) | 医疗影像、隐私保守的数据扩增、少样本学习 |

> **总体趋势**：安全/可信、生成模型与大模型的高效化、联邦/分布式协同以及从理论到系统层面的学习效率提升，正形成交叉融合的研究热点。

---

## Ⅱ 代表性工作详述（按主题聚类）

### 1️⃣ 安全、鲁棒与可信机器学习  

| 论文 | 核心贡献 | 方法要点 | 实验/场景 |
|------|----------|----------|-----------|
| **Verified Safe Reinforcement Learning for Neural Network Dynamic Models** (4) | 首个在 **非线性神经动力系统** 上通过**有限视野可达性证明**学习 **验证安全** 控制策略。提出 **三阶段 curriculum learning**（逐步扩展安全时域），**增量验证**（复用先前验证信息）以及 **多控制器**（对不同初始状态学习独立安全控制器）。 | 通过梯度‑基学习的迭代方式实现 **安全时域的渐进式扩张**，并用 **reachability proof** 作形式化保证。 | 5 个安全控制基准（包括倒立摆、双摆等），安全时域比最先进基线长 10 倍，且保持高奖励，**零安全违例**。 |
| **Certifying Adapters: Enabling and Enhancing the Certification of Classifier Adversarial Robustness** (11) | 引入 **Certifying Adapters Framework (CAF)**，把 **随机平滑** 与 **适配器层** 解耦，能够在 **未经过平滑训练的预训练模型** 上实现认证，并显著提升 **Certified Accuracy**。 | 适配器只在少量参数上学习，可插入 **CNN、ViT** 等任意特征提取器；支持 **多噪声尺度的集合适配器**。 | CIFAR‑10 / ImageNet 上在多噪声半径下超过传统随机平滑与 SmoothAdv，且对适配器超参数不敏感。 |
| **Layer‑Aware Analysis of Catastrophic Overfitting** (49) | 首次从 **层次视角** 揭示单步对抗训练中 **前层** 更易出现 **伪鲁棒捷径**，导致 **Catastrophic Overfitting (CO)**。提出 **Layer‑Aware Adversarial Weight Perturbation (LAP)** 通过 **层别权重扰动** 抑制捷径形成。 | 分析表明前层梯度对单步攻击极度敏感，后层相对稳健；LAP 在前层增加噪声、后层保持原样。 | 在 CIFAR‑10、SVHN 等数据集上显著降低 CO 频率，提升多步对抗鲁棒性。 |
| **Pessimistic Backward Policy for GFlowNets** (6) | 针对 **GFlowNets** 在轨迹采样不足导致 **高奖励对象欠采样** 的问题，提出 **Pessimistic Backward Policy (PBP‑GFN)**，在 **backward 方向** 最大化观察流量，使其更贴近真实奖励。 | 通过在 **逆向转移** 中加入 **悲观流量估计**，兼顾 **多样性** 与 **高奖励发现**。 | 在 8 项基准（hyper‑grid、分子生成、RNA 序列等）中提升最高奖励对象发现率，且保持样本多样性。 |
| **Catastrophic Overfitting** (5)（虽不直接提供防御，却重新审视 **梯度与主导子空间对齐**）| 发现 **SGD 投影到主导子空间** 并不再降低损失，说明先前的 “梯度对齐” 是 **伪现象**；投影 **排除** 主导子空间同样有效。| 对比 **Edge‑of‑Stability**, SAM, 动量与自适应优化器，均表现相同的“投影不损失”。| 解释了为何 **高维梯度信息** 并非学习关键，为安全/鲁棒的梯度裁剪提供理论依据。 |

> **共性**：均以 **形式化安全/鲁棒保证** 为目标，聚焦 **模型内部结构（层、流、子空间）** 与 **外部约束（可达性、对抗噪声）** 的交叉。  
> **差异**：4 号侧重 **控制系统的可验证安全**，11 号侧重 **分类器的认证鲁棒**，49 号与5 号从 **训练过程的误区** 出发，6 号则针对 **生成流网络的采样偏差**。

---

### 2️⃣ 生成模型与扩散技术的跨域迁移  

| 论文 | 关键创新 | 采用的扩散/生成框架 | 评估任务 |
|------|----------|-------------------|----------|
| **R\'enyi Neural Processes (RNP)** (2) | 用 **R\'enyi 散度** 替代 KL，减弱**先验失配**对后验更新的负面影响。 | Neural Processes (NP) → **RNP**；实验覆盖 **回归** 与 **图像修复**。 | 在多个基准上 Log‑likelihood 明显优于 KL‑NP，尤其在真实世界的 **不确定性估计** 场景。 |
| **Diffusion‑Reward Adversarial Imitation Learning (DRAIL)** (37) | 将 **扩散模型** 作为 **判别器**，生成 **平滑的奖励信号**，克服 GAIL 的不稳定性。 | 采用 **diffusion discriminative classifier**；奖励通过 **diffusion 输出** 计算。 | 在导航、抓取、步态等任务上比 GAIL 更稳健、数据更高效。 |
| **QVPO – Q‑Weighted Variational Policy Optimization** (34) | 引入 **Q‑weighted 变分损失** 使 **扩散策略** 可在 **在线 RL** 中直接优化。 | **Diffusion Policy** + **Q‑weight 转换函数**；加 **熵正则化** 与 **高效行为策略**。 | MuJoCo 连续控制基准上实现 **SOTA** 累积奖励与样本效率。 |
| **Diffusion‑Based Auto‑Bidding (DiffBid)** (27) | 将 **条件扩散模型** 用于 **广告竞价生成**，直接建模 **回报–全轨迹** 关联，避免长时序误差传播。 | **Conditional Diffusion**；支持 **目标导向轨迹生成** 与 **约束满足**。 | 阿里巴巴线上 A/B 测试显示 GMV 提升 2.81%，ROI 提升 3.36%。 |
| **Trivialized Momentum for Diffusion on Lie Groups** (63) | 在 **Lie 群** 上引入 **trivialization 动量**，使扩散过程完整保持 **流形结构**，避免投影误差。 | **Diffusion + Momentum** 在 **Special Orthogonal / Unitary** 群上；结合 **流形保持积分器**。 | 在蛋白质、RNA 构象生成以及高维群（SO、U）上达到 **SOTA**。 |
| **PiToMe – Spectrum‑Preserving Token Merging** (28) | 用 **能量分数 (energy score)** 区分 **高能聚类** 与 **低能孤立 token**，实现 **40‑60% FLOPs** 削减且 **保持频谱特性**。 | 基于 **Bipartite Soft Matching** 的改进；理论证明 **谱保持**。 | ViT‑MAE‑H、CLIP、LLaVA‑7B 等在分类、检索、VQA 上几乎无性能下降。 |
| **MoEUT – Mixture‑of‑Experts Universal Transformers** (12) | 将 **Mixture‑of‑Experts** 融入 **共享层 Universal Transformer**，并通过 **专用层归一化与分组** 克服参数‑计算比瓶颈。 | **MoE** 让 Feed‑Forward 与 Attention 层拥有 **稀疏专家**；保持 **层共享**。 | 在 BLiMP、PIQA 语言建模上轻微超越标准 Transformer，且 **计算/内存显著降低**。 |
| **Time‑SSM** (58) | 基于 **Dynamic Spectral Operator** 理论提供 **更直观的 SSM 参数化**；实现 **1/7 参数量** 的时间序列基座模型。 | **SSM** 与 **频谱算子** 结合；相较于 Mamba 参数更紧凑。 | 多种时序基准显示 **超越** 同规模 SSM，验证理论框架有效性。 |

> **共性**：**扩散/生成模型** 正从 **离线/后验** 向 **在线/决策** 迁移，核心在于 **把生成能力嵌入策略或奖励**，并通过 **新颖的损失（Q‑weight、R\'enyi）** 或 **结构（trivialized momentum、MoE）** 保证 **训练稳定** 与 **效率**。  
> **新颖点**：RNP 对先验失配的 **信息论调优**；DRAIL 与 QVPO 将 **扩散模型的多模态性** 直接用于 **RL/模仿学习**；PiToMe 与 MoEUT 在 **Transformer 计算瓶颈** 上提供 **频谱/专家** 视角的
