# 2020-07-07 · cs.LG · Part 1/1

> 论文数：62 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2020‑07‑07 cs.LG 每日研究动态报告  

**报告撰写原则**  
- 仅依据摘要中的信息进行阐述，杜绝任何推断或臆造。  
- 所有模型、数据集、方法名称均保持原英文，且不做翻译。  
- 兼顾专业深度与科普可读性，力求让非专业读者也能把握核心贡献。  

---

## Ⅰ. 当日热点方向概览  

| 方向 | 关键关键词 | 代表性论文（序号） |
|------|------------|-------------------|
| **1. 强化学习的安全与评估** | LoCA regret、Safe exploration、干扰（interference）测度、OOD 检测、模型‑基 RL | 4、5、21、38、47、58 |
| **2. 模型压缩、剪枝与高效训练** | 结构化剪枝、记忆–遗忘、频域正则化、Meta‑pruning、On‑device 训练 | 13、14、15、17、24、60 |
| **3. 图神经网络 / 图表示学习** | 半监督 GNN、图共凝、协同过滤、图生成、极度不平衡标签 | 8、26、27、35、41 |
| **4. 联邦学习、自动化算法选择与安全** | Auto‑CASH、Fed‑AMP、Fed‑FEARE、Backdoor 防御、分布鲁棒 | 16、34、40、53、56 |
| **5. 生成模型与设计空间探索** | GAN‑3D、MO‑PaDGAN、深度潜变量模型、生成对抗网络 | 33、44、62 |
| **6. 组合优化 + 学习启发式** | 多层组合优化、Set‑Cover+TSP、#SAT 分枝、离线策略评估、子模最大化 | 2、10、11、28、39 |
| **7. 鲁棒统计与 OOD / 分布外检测** | 软标签、频域正则、条件梯度、分布鲁棒优化、Littlestone 维度 | 12、15、37、49、46 |
| **8. 领域特定应用** | 认知无线电、故障诊断、关键性能指标预测、三维拓扑、运动模仿 | 1、3、5、6、9、21、30、32、33 |

> **趋势解读**：  
> - **安全与可解释性**成为 RL 与深度模型的核心评价维度，尤其是 **LoCA regret** 这一以神经科学为灵感的度量，提供了区分“模型‑基”与“模型‑自由”学习行为的统一标准。  
> - **压缩与高效训练**继续向“无损”边界推进，**ResRep**、**Meta‑Learning with Network Pruning** 等方法在保留或提升精度的同时，实现了 70% 以上 FLOPs 缩减。  
> - **图结构学习**从 **半监督** 向 **跨尺度、极度不平衡** 进化，**GraphOpt** 将逆强化学习引入图生成，以解释图结构形成机制。  
> - **联邦学习**不再单纯关注隐私，还引入 **自动化算法选择**（Auto‑CASH）与 **后门防御**（Robust Learning Rate），体现了对部署成本与安全的双重关注。  
> - **生成模型**在**多目标、跨模态**设计领域展示出突破性潜力，**MO‑PaDGAN** 用 Determinantal Point Processes 同时提升多样性与性能。  

---

## Ⅱ. 代表性工作详解（按方向组织）

### 1️⃣ 强化学习的安全、评估与解释  

| 论文 | 核心贡献 | 方法亮点 | 实验/任务 |
|------|----------|----------|------------|
| **[4] Dual Mixup**（非 RL） → **[4] LoCA Regret** | 提出 **Local Change Adaptation (LoCA) regret**——衡量 RL 算法在局部环境变化下的适应速度。借鉴神经科学对人/动物模型‑基行为的检测方式。 | 与传统单任务样本效率指标不同，LoCA 能独立捕捉模型‑基学习的特征，即使表示学习较差也能评估。 | 在 **MuZero** 的 Mountain Car 变体上演示，清晰区分模型‑基 vs. model‑free 行为。 |
| **[5] Cognitive Radio Network Throughput Maximization with Deep RL** | 使用 **Deep Q‑Network (DQN)** 让 RF‑供能认知无线电网在无中心控制下自适应调度，以最大化整体吞吐。 | 对比先进 DQN 结构，提出改进的 DQN 配置实现 **1.8×** 训练速度提升。 | 基于仿真频谱环境，评估吞吐率与收敛速度。 |
| **[21] Predictive Maintenance for Edge‑Based Sensor Networks** | 基于 **模型‑自由深度强化学习**（无模型的 RL）为边缘传感网络学习最优维护策略。每台设备本地聚合原始传感数据并进行异常检测。 | 与传统回归模型相比，算法直接输出维护决策，具备 **自学习** 与 **实时性**。 | 在仿真工业设备上证明比回归模型更快检测故障并给出维护建议。 |
| **[38] Provably Safe PAC‑MDP Exploration Using Analogies** | 提出 **Analogous Safe‑state Exploration (ASE)**：通过在状态‑动作空间中寻找“类比”关系，在保证 **PAC‑MDP** 采样效率的同时实现安全探索。 | 只使用 **未知、随机转移动力学**；对比传统安全探索方法，显著提升样本效率。 | 在多种合成 MDP 环境下实验，展示更低的累计 regret 与安全约束违背率。 |
| **[47] See, Hear, Explore: Curiosity via Audio‑Visual Association** | 将 **跨模态 (视觉 + 音频) 关联** 作为内在奖励，推动智能体在无外部奖励的环境中主动探索。 | 基于 **音‑视关联网络**，在 Atari 与 Habitat 环境中取得比单模态好 2‑3 倍的探索效率。 | 在 Atari 10 环境以及 Habitat 导航任务中对比标准基于预测误差的好奇心机制。 |
| **[58] Towards a practical measure of interference for reinforcement learning** | 正式定义 **interference**（梯度更新对已有知识的破坏）并提供系统评估方法。发现 **target‑network 更新频率** 与 **最后层更新** 为主要干扰来源。 | 提出可计算代理度量以降低测量成本。 | 在 DQN、DDPG 等多种深度 RL 架构上验证干扰度量与学习性能的强相关性。 |

> **科普点**：   
> - **模型‑基 RL**不只是“记忆过去”，它还能推理“一步之外”会发生什么；  
> - **LoCA regret** 就像给模型装了“突发事件报警器”，当环境微调时能立刻感知是否适应好。  
> - **安全探索**把“试错”限制在“不会把实验室炸了”的范围内，类似实验室的安全手套。

---

### 2️⃣ 模型压缩、剪枝与高效训练  

| 论文 | 核心贡献 | 方法亮点 | 实验/任务 |
|------|----------|----------|------------|
| **[13] Enabling On‑Device CNN Training by Self‑Supervised Instance Filtering and Error Map Pruning** | 两阶段 **实例过滤 + 误差图剪枝** 大幅降低训练时计算量，实现 **68% → 96%** 的 FLOPs 节省。 | ① 通过自监督预估实例重要性；② 误差图 pruning 只保留对 loss 贡献大的梯度。 | 在 CIFAR‑10 上训练 ResNet‑110，保持或略降精度；在 MNIST 上 LeNet 训练上提升精度。 |
| **[14] Meta‑Learning with Network Pruning** | 通过 **网络剪枝**（DSD、IHT）控制元学习模型容量，显著降低 **meta‑over‑fit**。 | 采用 **Uniform Concentration Analysis** 证明容量约束可减小泛化间隙。 | 在 few‑shot 分类基准（mini‑ImageNet、CUB）上提升准确率并降低过拟合。 |
| **[15] Robust Learning with Frequency Domain Regularization** | 将 **频谱约束** 直接嵌入卷积核训练过程，防止网络只依赖低频特征。 | 频域约束不要求连续频段；通过 **反向传播端到端** 学习有效频率范围。 | 在对抗攻击防御、跨域泛化、迁移学习三种任务上验证提升。 |
| **[17] ResRep: Lossless CNN Pruning via Decoupling Remembering and Forgetting** | 将卷积层 **结构重参数化** 为 “记住部分” + “忘记部分”，仅对后者施加稀疏化惩罚，实现 **45% FLOPs**、**无精度损失**的剪枝。 | 首次把 **结构重参数化** 与 **记忆‑遗忘分离** 结合，避免传统稀疏化抑制关键权重。 | 在 ImageNet 上 ResNet‑50，从 76.15% → 同等精度，压缩率创纪录。 |
| **[24] RIFLE: Re‑Initializing the Fully‑connected Layer** | 在微调阶段周期性 **随机重初始化** 全连接层，使深层特征得到更大更新。 | 与 Dropout、StochasticDepth 等“随机化”技巧比较，RIFLE 在 0.5‑2% 精度提升上更稳定。 | 在多种目标数据集（CIFAR‑10/100、Flowers）上验证。 |
| **[60] Bypassing the Ambient Dimension: Private SGD with Gradient Subspace Identification** | 提出 **Projected DP‑SGD**：先在小公共数据集上找出梯度主子空间，再将噪声投影至该子空间，显著降低维度依赖的隐私噪声。 | 只需 **log(p)** 的公共样本即可确定子空间；理论与实验均显示在强隐私（低 ε）下精度提升。 | 在 MNIST、CIFAR‑10、SVHN 上对比标准 DP‑SGD，误差降低 30%‑50%。 |

> **科普点**：  
> - **记忆‑遗忘分离**像大脑把“必须记住的知识”与“可以舍弃的冗余”拆分，剪枝时只删掉后者。  
> - **频域正则**把“只能听低音” 的网络改成 “能同时听高低频”，从而更不容易被高频对抗噪声欺骗。  

---

### 3️⃣ 图神经网络 (GNN) 与图表示学习  

| 论文 | 核心贡献 | 方法亮点 | 实验/任务 |
|------|----------|----------|------------|
| **[8] ASGN: An Active Semi‑supervised Graph Neural Network** | **teacher‑student** 框架结合 **主动学习**，在标记稀缺的化学空间中实现高效分子属性预测。 | ① 半监督学习 via **结构‑分布联合表示**；② 基于 **分子多样性** 的主动采样策略。 | 在公开分子数据集（QM9、PCBA）上超越传统 GNN 与半监督基线。 |
| **[26] Hierarchical and Unsupervised Graph Representation Learning with Loukas's Coarsening** | 利用 **Loukas 图粗化** 以多尺度方式学习 **属性图** 表示，兼具 **归纳性** 与 **可微性**。 | 将 **互信息最大化** 与 **理论保证的粗化** 结合，实现端到端学习。 | 在 Cora、PROTEINS 等基准图分类任务上
