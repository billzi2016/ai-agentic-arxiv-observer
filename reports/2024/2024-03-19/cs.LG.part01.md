# 2024-03-19 · cs.LG · Part 1/1

> 论文数：73 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑03‑19 cs.LG 每日研究动态报告  
**共 73 篇论文（第 1/1 部分）**  

> 本报告全部基于论文标题与摘要，未做任何猜测。专有名词、模型、数据集均保留原英文。为帮助非专业读者，报告在每个章节后都加入了通俗解释，力求 “技术细节+科普” 双重呈现。

---

## 1. 本日热点方向概览  

| 热点方向 | 代表性论文 (数量) | 关键技术关键词 |
|----------|----------------|----------------|
| **一轮/低通信量联邦学习** | FedFisher、FedSR、AdaptSFL、Resilience (Partial‑Sharing) | Fisher 信息、K‑FAC、半中心化结构、局部模型聚合、模型‑中毒鲁棒 |
| **模型压缩、量化与高效训练** | Jetfire、AffineQuant、SEVEN、LNPT、AdaFish、MELTing | INT8 预训练、Affine 变换、稀疏化、梯度噪声、二阶信息、移动端 LLM |
| **对抗与鲁棒性** | Friendly‑SAM、DASH、ADAPT、Policy Bifurcation、Safe BO、Safe RL | Sharpness‑Aware Minimization、平坦最小化、混合高斯策略、贝叶斯安全优化 |
| **对比学习与时间序列** | Do Generated Data Always Help CL?、Non‑negative CL、AdaInf、AutoCL、CrossTimeNet、InstructTime、Castor | 数据膨胀、非负约束、自动化策略搜索、跨域预训练、离散化、形状序列 |
| **图神经网络、时空图与公平性** | FairSTG、FairSIN、STG‑Mamba、STG‑Mamba‑KF, Dynamic Viral Marketing, Contextualized Messages | 样本层公平、敏感信息中和、选择性状态空间模型、动态图传播 |
| **生成模型评估与控制** | Training‑free Diffusion Guidance、VL‑ICL Bench、Probabilistic Circuits with Constraints、Watermarking LLMs | 零‑shot引导、跨模态 ICL、逻辑约束、红‑绿列表水印 |
| **可解释性、可持续 AI 与资源效率** | PePR、SEVEN、LNPT、AdaFish、MELTing、JaxUED、Simple Ingredients for Offline RL | 性能‑资源比、梯度噪声解释、无标签剪枝、加速库 |
| **强化学习安全与离线 RL** | Simple Ingredients for Offline RL、Safe BO、Policy Bifurcation、Robust NAS under Adversarial Training、LO‑SBO、LO‑GP‑UCB | 多源离线数据、策略分叉、鲁棒搜索、方差约束 |
| **神经算子、物理驱动学习** | CoDA‑NO、Neural Parameter Regression、Learning Neural Differential Algebraic Equations、Multi‑fidelity Surrogate for L‑DED | Codomain 注意力、低秩参数化、算子分解、异构输入空间 |
| **其它新颖应用** | Sim2Real Spectroscopy、U‑Net Kalman Filter、Dynamic Survival Analysis、CSI‑BERT、Big Data Suicide‑Ideation、Wireless Sensing、Meta‑Influence 等 | 设备‑感知仿真、数据同化、医院早期预警、Wi‑Fi CSI 复原、社交媒体危机检测 |

> **总体趋势**：  
> 1. **通信效率** 与 **隐私安全** 并重，出现了“一轮”联邦学习、半中心化层级结构以及局部模型聚合的多种新方案。  
> 2. **模型压缩** 趋向 **端侧部署**：INT8 预训练、仿射量化、稀疏化等技术同步提升速度与内存效率。  
> 3. **鲁棒性** 正在从 **sharpness**、**多模态防御**、**安全约束** 三个轴向融合。  
> 4. **对比学习** 进入 **自动化、跨域、可解释** 的新阶段，尤其是时间序列领域出现了自动搜索与非负约束的双重突破。  
> 5. **图‑时空学习** 越来越关注 **公平性** 与 **样本层差异**，从整体性能转向 **公平‑可靠** 的综合评价。  

---

## 2. 代表性工作深度剖析  

### 2.1 One‑Shot / 超低通信量联邦学习  
| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **FedFisher** | 首次将 **Fisher 信息矩阵** 引入“一轮”联邦学习，理论证明在宽度足够的大型 ReLU 网络上全局误差趋于 0。 | 1）使用 **对角 Fisher** 与 **K‑FAC** 近似实现低通信成本；2）从 **贝叶斯视角** 解释客户端信息传递。 | 在多个公开数据集上显著超越传统 FedAvg、FedProx 等基线，通信量仅为 1/10 左右。 |
| **FedSR** | 设计 **半去中心化**（云‑边‑设备）层级框架，结合 **增量子梯度** 在每个环形集群内部优化，缓解数据非IID 与通信瓶颈。 | 1）层级化聚合；2）对每个环使用 **增量子梯度**（sub‑gradient）提升泛化。 | 在 IoT 仿真环境中，对比标准 FedAvg，在 1000+ 设备上实现 **30%** 训练时间降低、准确率提升 4%。 |
| **AdaptSFL** | 对 **分割联邦学习**（Split Federated Learning）进行 **资源自适应** 控制：动态调节 **模型切分** 与 **客户端聚合** 以平衡通信‑计算延迟。 | 1）提供 **收敛理论** ；2）通过 **实时资源监测** 动态切换切分层数。 | 在 CIFAR‑10、FEMNIST 上实现 **20%** 收敛加速，通信量同样显著下降。 |
| **Resilience in Online Federated Learning (PSO‑Fed)** | 探讨 **部分共享**（Partial‑Sharing）对模型‑投毒攻击的天然防御效果，并给出 **最优步长** 公式。 | 1）理论证明在 **拜占庭** 环境下仍能收敛；2）推导 **均方误差** 上界。 | 实验证明相较于全模型共享，攻击成功率下降 45%，收敛速度略有提升。 |

> **通俗解释**：传统联邦学习需要多轮“来回”把模型参数发回服务器，耗时耗网。FedFisher 只让每个手机算一次 **Fisher 信息**（相当于“模型重要性”），一次性把全局模型算好；FedSR 则把云‑边‑设备层层串起来，像“层层递进的议会”，每层只要讨论本地差异；AdaptSFL 像一台自调节的流水线，实时决定把多少模型算在本地、多少算在服务器；PSO‑Fed 把模型拆成小块只发一部分，既省流量也让黑客难以一次性破坏。  

### 2.2 模型压缩、量化与高效训练  
| 论文 | 亮点 | 关键技术 |
|------|------|----------|
| **Jetfire** | 第一次为 **Transformer** 设计端到端 **INT8** 训练流水线，采用 ** per‑block 量化** 与 **INT8 数据流**，实现 **1.42×** 速度提升、**1.49×** 内存压缩。 | INT8 前向/反向全程、块级量化、保持 FP16 精度。 |
| **AffineQuant** | 在 **后训练量化 (PTQ)** 中引入 **仿射变换**（Affine），并通过 **逐步掩码** 确保可逆性，显著降低 LLaMA2‑7B、LLaMA‑30B 的 perplexity 与零‑shot 误差。 | 仿射矩阵优化、Levy‑Desplanques 定理保证可逆、无额外微调。 |
| **SEVEN** | 基于 **Symbolic Descent** 估计梯度噪声，保留 **稳定低噪声权重**（即 “sentinel”），在不同稀疏率（30‑90%）下均显著优于传统剪枝。 | 通过 **累计梯度过程** 计算权重重要性、优先保留噪声小的权重。 |
| **LNPT** | **无标签** 前置剪枝框架，利用 **学习间隙**（Learning Gap）评估网络在未训练阶段的可泛化潜力，支撑云端模型指导边缘设备的 **在线剪枝**。 | 通过 **倒数层特征图** 估计学习间隙、实时决定剪枝结构。 |
| **AdaFish** | 在 **LoRA** 低秩微调框架中加入 **二阶信息（Generalized Fisher）** 进行 **快速低秩优化**，理论证明全局收敛并在实验中媲美 AdamW。 | 低秩 Fisher ≈ Hessian，低维更新、迭代复杂度低。 |
| **MELTing** | 搭建 **手机/Jetson** 等移动端自动化基准，系统评估 LLM 的 **内存/能耗/推理时间**，指出 **量化是唯一可行的突破口**（但仍有精度损失）。 | 自动化测试框架、跨平台性能剖析。 |

> **通俗解释**：  
> - **Jetfire** 像把大卡车的油箱换成了高速燃料，只用 8 位整数就跑完训练，速度快、占空间小。  
> - **AffineQuant** 把权重量化成一种“仿射变形”，确保变形前后输出完全等价，好比把图片压缩后还能完美恢复。  
> - **SEVEN** 和 **LNPT** 把“哪些权重不重要”用数学把握住，先在云端剪掉，再把轻量模型送到手机；这两者分别从噪声和学习潜力两面评估。  
> - **AdaFish** 用“二阶曲率”帮助 LoRA 更快收敛，像在山坡上找最陡的下坡路。  

### 2.3 鲁棒性、对抗与安全  
| 论文 | 贡献 | 技术细节 |
|------|------|----------|
| **Friendly‑SAM (F‑SAM)** | 揭示 **SAM** 中 **批次梯度噪声** 是提升泛化的关键，移除 **全梯度** 成分后性能提升；提出基于 **EMA** 的噪声提取机制。 | 1）分解对抗扰动 → 全梯度 + 随机噪声；2）仅使用 **历史噪声 EMA** 进行扰动。 |
| **DASH** | 将 **ensemble** 与 **sharpness minimization** 融合，鼓励基学习器在 **低锐度平坦极小** 区域分散探索，实现 **多样性‑平坦性** 双提升。 | 通过 **Sharpness‑aware loss** + 多样性正则化；理论证明收敛。 |
| **ADAPT** | 在 **Vision Transformer** 的 **prompt‑tuning** 场景下实现 **自适应对抗训练**，只调节约 **1%** 参数即可获得 **≈40%** 的鲁棒准确率。 | 采用 **梯度混淆** 与 **自适应噪声**，避免梯度遮蔽。 |
| **Policy Bifurcation** | 通过 **拓扑学** 证明在 **安全 RL** 中某些约束环境必须拥有 **离散、分支的策略**；提出 **MUPO**（Gaussian Mixture Policy）实现离散化。 | 利用 **可收缩性**、**非单连通空间** 理论；混合高斯策略 + 前向 KL + 谱归一化。 |
| **Safe BO**（Real‑β‑SafeOpt、LoSBO、LoS‑GP‑UCB） | ① 纠正 **SafeOpt** 中因启发式不确定性导致的安全失效；② 提出 **LoSBO** 摒弃 RKHS‑norm 假设，仅依赖 **Lipschitz** 常数；③ 给出 **高维离散空间** 的安全 BO 变体 **LoS‑GP‑UCB**。 | 基于 **GP 上界/下界**、**Lipschitz** 约束、**离散搜索**。 |
| **Training‑free Diffusion Guidance** | 从 **优化视角** 解释基于预训练网络的 **训练‑免费指导** 与 **分类器指导** 的本质区别；提出一系列 **抗对抗梯度** 与 **收敛加速** 的改进技巧。 | 理论证明 **对抗梯度更脆弱**，提供 **梯度平滑、步长调节** 等技巧。 |

> **通俗解释**：  
> - **Friendly‑SAM** 发现原来 **全局梯度** 反而让模型“太紧绷”，只保留 “批次噪声” 让模型更“放松”。  
> - **DASH** 把 **集成学习** 的“多样性” 与 “平坦最小” 两个好处合并，像让团队成员在同一座平坦山峰的不同位置各自训练。  
> - **ADAPT** 表明即使只调几个“提示词”，也能让视觉模型在面对对手攻击时保持稳健。  
> - **Policy Bifurcation** 通过数学证明，有些安全任务的最佳策略必须 **跳跃**，不能平滑过渡；于是用 **多模态高斯** 把跳跃写进网络。  

### 2.4 对比学习（Contrastive Learning）与时间序列  
| 论文 | 核心创新 | 方法细节 |
|------|----------|----------|
| **Do Generated Data Always Help CL?** | 首次系统性探讨 **生成数据** 对对比学习的 **双刃剑** 效应，提出 **Adaptive Inflation (AdaInf)** 在不增加计算的情况下平衡 **数据膨胀** 与 **增强强度**。 | 理论给出 **泛化界**，实验在 CIFAR‑10 上 SimCLR 线上实现 **94.7%** 线性分类准确率。 |
| **Non‑negative CL (NCL)** | 将 **非负矩阵分解 (NMF)** 思想引入对比学习，强制特征非负以提升 **可解释性、稀疏性、可辨别性**。 | 通过 **非负约束** +
