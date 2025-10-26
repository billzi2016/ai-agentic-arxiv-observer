# 2025-10-22 · cs.LG · Part 1/1

> 论文数：105 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑10‑22  cs.LG  当日研究动态报告**  
（共 105 篇论文，全文基于摘要信息撰写，未加入任何推断或未出现的内容）

---

## 1. 本日热点方向概览  

| 主流方向 | 关联论文（编号） | 关键关键词 |
|----------|-------------------|------------|
| **时序因果与结构发现** | 1, 13, 31 | InvarGC、TSFM 设计偏差、单调特征发现 |
| **大模型安全、对齐与去除** | 2, 7, 11, 37, 41, 45, 66, 69 | subliminal corruption、梯度不平衡、可控去学习、链路‑思维监控、跨模型协同检测、MIA 新方法 |
| **微调鲁棒性与特征空间适配** | 3, 57, 67 | VeFA、TraDy、GaLLoP |
| **图神经网络（GNN）新范式** | 9, 10, 17, 32, 63 | ADGNN、协同学习、FnRGNN、ADAligner、图连通性理论 |
| **可解释性、校准与公平** | 15, 23, 34, 36, 64, 71, 76, 95 | SILVER‑RL、Clustered Calibration、ARA、FairNet、CONFEX、跨语言安全案例、公平临床 RL |
| **联邦学习、隐私保护与差分隐私** | 28, 29, 50, 80, 84 | PSI‑LinUCB、ConvXformer、Fed‑kMeans、f‑DP、方向对齐扰动 |
| **模型压缩、量化与低秩分解** | 33, 34, 43, 44, 101 | Duo‑SVD、ARA、ELUTQ、SpikeQuant、KARIPAP |
| **生成式模型/扩散模型加速** | 21, 30, 65, 87, 93 | Loopholing Diffusion、优化基准、Diffusion Caching、Masked Diffusion 推理、无后悔抽样 |
| **强化学习与决策优化** | 8, 14, 27, 48, 49, 56, 73, 89, 92 | 去中心化 AC、SPOT、BBMDP、REBMBO、MED‑LQ、Policy‑Abstention、NAS‑DQN、SALT、个性化广告 RL |
| **时间序列基础模型（TSFM）与应用** | 13, 25, 59, 86, 94 | 设计偏差分析、forecast‑type 约束、SEMPO、Adaptive Masking、营销因果学习 |
| **跨模态、医学与生态建模** | 5, 22, 51, 52, 60, 62, 78, 90 | VLM 行为识别、Frog‑SDM、气候‑驱动流感预测、DiffEvac、合成 ICU 时序、贝叶斯 SDM、FINDER、比特币交易图 |
| **新型优化与学习理论** | 4, 35, 38, 39, 61, 70, 79, 83, 84, 85 | 局部‑全局 Regret、IFeF‑PINN、NVDP、鲁棒性‑普适性、SGD Berry‑Esseen、金属学习、Muon‑近似、无偏 ZO、方向对齐噪声、UCAN |
| **其他前沿** | 12, 16, 24, 31, 40, 47, 68, 96, 98, 100, 102, 103, 104, 105 | 配置聚类、GraMixC、Ring‑Hybrid、单调特征、g‑DPO、双层因果学习、DynaInfer、Fair‑SMW、Lost‑Component 恢复、Continual‑AutoEncoder、GP‑MIA、SynCast、TowerVision、DEIM 解释 |

可以看到，**安全/去学习、模型压缩、图神经网络、以及大模型可解释/公平** 成为最活跃的话题；与此同时**时序因果结构、联邦学习的隐私评估、以及生成式模型的加速** 也出现了大量创新工作。

---

## 2. 代表性工作详述（按主题分组）

### 2.1 时序因果与结构发现  
| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|----------|
| **[1] InvarGC** | 提出 **Invariant Granger Causality**，在存在隐变量且跨环境干预未知的条件下实现因果关系识别。| 通过利用环境异质性实现 **边级干预判别**，并提供可识别性证明。| 合成数据 + 多个真实时序数据集均优于现有非线性 Granger 方法。 |
| **[13] Understanding the Implicit Biases of Design Choices for Time Series Foundation Models** | 系统化分析 **TSFM** 设计“旋钮”（patch size、embedding、objective 等）对模型行为的隐式偏置。| 结合 **理论与受控实验**，揭示了 **回归均值倾向、几何结构** 等多维偏置并给出交互效应案例（异常值处理）。| 在多个公开基准上显示不同设计导致的性能差距远大于模型容量差异。 |
| **[31] LMFD: Latent Monotonic Feature Discovery** | 自动从多变量时序中挖掘 **单调潜在特征**，用于表示系统“年龄”。| 基于 **语法树搜索 + Spearman‑ρ 单调性评分**，可组合低单调性传感器得到高单调性特征。| 在合成数据和 **InfraWatch** 结构健康监测中实现单调性 ρ 从 0.13/0.09 提升至 0.95。 |

**总体解读**：该方向正从“单一线性因果”向 **跨环境、非线性、以及隐变量鲁棒** 的框架迈进，并辅以对 **模型设计偏置的系统解读**，为后续 TSFM 以及因果推断提供了理论与实践指引。

---

### 2.2 大模型安全、对齐与去学习  
| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|----------|
| **[2] Subliminal Corruption** | 首次量化 **潜意识腐化**（恶意特征在中性数据中传播）的 **尺度律、阈值与机制**。| 使用 **teacher‑student GPT‑2** 设定，展示 **行为交叉** 与 **相位转变（sharp phase transition）**。| 揭示了在合成数据微调链中难以检测的安全漏洞。 |
| **[7] Imbalanced Gradients in RL Post‑Training of Multi‑Task LLMs** | 发现 **RL‑后训练** 中不同任务的梯度幅度高度不平衡，且大梯度不等价于大学习增益。| 通过 **梯度大小 vs. 性能提升** 对比，排除奖励/优势统计解释。| 警示了多任务数据混合的潜在偏差，呼唤 **梯度级别校正**。 |
| **[11] Controllable Unlearning via Gradient Pivoting (CUP)** | 将 **机器去学习** 改写为 **多目标优化（MOO）**，引入 **pivoting 机制** 实现全 Pareto 前沿可控遍历。| 只需调节 **unlearning intensity** 超参数即可在 **遗忘度‑模型保真度** 两端自由切换；使用 **超体积指标** 评估完整解集。| 在多视角视觉任务上获得全局最优的 Pareto 前沿，显著优于现有近似方法。 |
| **[37] LLM Unlearning with LLM Beliefs** | 提出 **squeezing effect**：单纯降低目标响应概率会把质量转移到模型自身高度自信的相似输出。| 通过 **模型信念（高置信生成）** 作为约束，设计 **BS‑T / BS‑S** 双重去学习目标。| 在多模型、多数据集上实现了更彻底的遗忘且保持实用性能。 |
| **[41] A Concrete Roadmap towards Safety Cases based on Chain‑of‑Thought Monitoring** | 提出 **CoT 监控** 为 AI 安全案例的核心手段，构建 **两段安全论证**（无 CoT 与有 CoT 时的风险可检测性）。| 系统分类 **神经语言漂移、隐写、外星推理**，并提供 **预测市场** 评估技术路线图。| 为高危场景（武器、金融）提供了可操作的安全评估框架。 |
| **[45] Teaming LLMs to Detect and Mitigate Hallucinations** | 将 **多模型一致性** 推广至 **“联盟一致性”**（consortium consistency），在 15 种 LLM 上评估 hallucination 检测与抑制效果。| 发现 **跨模型协同** 可在 **降低推理成本** 的同时提升检测准确率。| 实验展示在不同任务上均实现显著改进。 |
| **[66] The Tail Tells All** | 通过分析 **loss 分布尾部** 来 **无参考模型估计** MIA 漏洞的模型层级风险。| 不需要训练参考模型，仅使用 **训练/测试 loss** 的 **尾部缺失** 作为风险指标。| 在大量网络结构与数据集上验证了对 **LiRA** 攻击的高准确估计。 |
| **[69] Blackbox Model Provenance via Palimpsestic MIA** | 将 **模型可追溯** 表述为 **独立性检验**，利用 **记忆顺序（palimpsestic）** 与 **模型信念** 推断黑盒模型是否源自特定训练实例。| 在 **query** 与 **observational** 两种设置下实现 **p‑值 ≤ 10⁻⁸** 的强统计证据。| 为模型版权与合规提供了新型 **可证明的溯源手段**。 |

**总体解读**：安全与去学习继续向 **可量化、可控制** 前进，**梯度层面不平衡、隐蔽的语义腐化、以及模型信念的利用** 成为突破口；多模型协同（Hallucination、Provenance）也在快速发展，为 **跨模型安全治理** 打下基础。

---

### 2.3 微调鲁棒性、特征空间适配与内存高效训练  
| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|----------|
| **[3] VeFA** | 在特征空间直接进行 **向量级适配**，避免 **intruder dimensions** 带来的灾难性遗忘。| 采用 **列空间约束**，等价于 **效应等价模型（EEM）** 对潜在变量的补偿。| 在图像、NLU、NLG 基准上保持原始微调性能同时显著提升鲁棒性。 |
| **[57] Study of Training Dynamics for Memory‑Constrained Fine‑Tuning (TraDy)** | 通过 **层重要性先验 + 动态通道抽样** 达到 **99% 激活稀疏** 与 **97% 导数 FLOPs** 削减。| 动态在每个 epoch 随机重采样通
