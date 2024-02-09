# 2024-02-04 · cs.LG · Part 1/1

> 论文数：70 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑02‑04 cs.LG 研究动态报告  

**全文基于本日 70 篇论文的标题与摘要撰写，严格遵循原文信息，未进行任何捏造或推断。**  
以下报告按**研究热点→代表性工作→新颖方法→值得关注的趋势**四大层次展开，并在每一层次中尽量覆盖所有论文的核心贡献、方法特点、实验对象及应用场景。为方便非专业读者理解，文中对关键概念提供了通俗解释。  

---

## 1️⃣ 热点方向概览  

| 序号 | 研究主题（关键词） | 涉及论文 |
|------|-------------------|----------|
| **① 安全与鲁棒性** | Jailbreak 攻击、Diffusion 分类器鲁棒性、对抗安全认证、硬件噪声抑制 | [1], [3], [57], [48] |
| **② 大模型选型与高效微调** | 规模律（Scaling Law）校正、指令数据子集挑选、LoRA 预条件、低秩量化、LLM 选型 | [2], [5], [14], [33], [36] |
| **③ 优化、元学习与自动算法发现** | 目标函数自适应步长、最佳子集、动量分析、Symbolic 方程、Pruner 程序调度、ReLU‑NMD、IRL 加速、IRL 悲观策略 | [7], [8], [9], [12], [16], [18], [32], [52], [53] |
| **④ 图/组合优化与几何学习** | 路由问题（TSP/CVRP）→INViT、噪声图主动学习、图生成/表示（GraphsGPT、LGD、Transolver）、多模态因果结构、DAG 结构学习、Topological ML、Weisfeiler‑Leman 等 | [4], [6], [21], [39], [45], [17], [60], [31], [43] |
| **⑤ 大模型与时间序列** | 大规模时间序列预训练（Timer、Moirai、AutoTimes、Minusformer、FreDF、Pathformer、TimeSiam） | [10], [22], [23], [24], [25], [40], [49], [65] |
| **⑥ Transformer 理论与可解释性** | 损失地形退化、算子对称性、算术电路、早停判据、梯度噪声、双曲空间表征 | [19], [20], [54], [44], [8], [41] |
| **⑦ 强化学习与人类反馈** | RLHF 平台与基准（Uni‑RLHF）、分布式奖励匹配（BRAIn）、离线 RL 数据增强（DiffStitch）以及信息论 COMRL | [26], [42], [30], [28] |
| **⑧ 应用驱动的跨模态/科学计算** | 多模态医疗诊断、空气质量遥感、流体动力学预测、PDE 数据生成、神经算子、C* 代数 ML、相干量子桥等 | [37], [68], [27], [66], [59], [70] |
| **⑨ 机器学习系统与工具** | 统一训练框架（LGD、DGBF、TopoX、EasyFS、CompeteSMoE） | [45], [61], [31], [63], [46] |

> **总体观察**：本日稿件呈现出 **“大模型 + 自适应/元学习 + 结构化/几何信息”** 三大交叉趋势；同时 **安全/鲁棒性** 与 **高效训练/推理** 依旧是两条主线。  
> 下面在每个热点下进一步展开代表性工作及细节。

---

## 2️⃣ 代表性工作详解  

### 2.1 安全与可证鲁棒性  

| 论文 | 核心贡献 | 方法亮点 | 实验与结果 |
|------|----------|----------|------------|
| **[1] Jailbreaking Attack against Multimodal Large Language Model** | 首个针对 **多模态大语言模型（MLLM）** 的 **image Jailbreaking Prompt（imgJP）** 攻击。通过 **最大似然** 搜索得到在未见图像与文本提示下均能触发模型生成有害内容的通用 Prompt。 | ① **数据‑Universal**（跨图像、跨提示）<br>② **模型‑Transferable**（可黑盒迁移至 MiniGPT‑v2、LLaVA、InstructBLIP、mPLUG‑Owl2）<br>③ 进一步将 MLLM‑jailbreak 与 LLM‑jailbreak 关联，提出 **构造‑Based** 更高效的 LLM 攻击方法。 | 在四个目标模型上均实现成功 jailbreak；对比现有 LLM 攻击方法表现出 **更高的成功率与更少的查询次数**（具体数值需查论文）。 |
| **[3] Your Diffusion Model is Secretly a Certifiably Robust Classifier** | 证明 **Diffusion Classifier** 天然 **\(O(1)\) Lipschitz**，从而具备 **可证鲁棒性**；进一步提出 **Noised Diffusion Classifiers (NDCs)** 通过对 **Gaussian‑Corrupted 数据** 做 ELBO 近似提升认证紧度。 | ① 理论上给出 **Lipschitz 常数** 与 **证书半径** 的上界。<br>② 只使用 **单个 off‑the‑shelf diffusion模型**（无需额外数据）即可实现。 | 在 CIFAR‑10 上，\(\ell_2\) 半径 0.25 与 0.5 时的 **certified accuracy** 分别超过 **80%** 与 **70%**，显著优于已有扩散分类器。 |
| **[57] PROSAC: Provably Safe Certification for Machine Learning Models under Adversarial Attacks** | 引入 **\((\alpha,\zeta)\)-safe** 概念与 **校准集** 假设，给出 **统计显著的对抗风险上界**；提供 **贝叶斯优化** 寻找最小安全半径的算法。 | ① 将 **假设检验** 与 **贝叶斯优化** 结合，能够在 **有限的验证集** 上给出 **置信度** 保证。<br>② 在 ViT 与 ResNet 上实验，表明 **大模型与大尺度 ViT 更鲁棒**。 | 在多个对抗攻击（PGD、Momentum、GenAttack、Bandit）下，验证了 **ViT** 相比 **ResNet** 的安全性更高，且随模型规模增大鲁棒性提升。 |
| **[48] ClipFormer: Key‑Value Clipping of Transformers on Memristive Crossbars for Write Noise Mitigation** | 针对 **非易失存储器（NVM）交叉阵列** 上执行 **Transformer** 的 **写噪声** 敏感性，提出 **Key/Value Clip**（对注意力的 K、V 矩阵进行截断）以提升实际硬件上的推理准确率。 | ① **硬件无侵入**：不改变模型结构或训练流程。<br>② 只在 **Inference** 阶段做 **矩阵截断**，兼容任何基于 Memristive Crossbar 的加速器。 | 在 ImageNet‑1k 上使用 **DeiT‑S**，在高写噪声条件下 **提升 10‑40%** 的准确率。 |

### 2.2 大模型选型、微调与高效推理  

| 论文 | 核心贡献 | 方法亮点 | 实验/性能 |
|------|----------|----------|----------|
| **[2] Selecting Large Language Model to Fine‑tune via Rectified Scaling Law** | 将 **Fine‑tuning 性能预测** 形式化为 **Scaling Law** 问题，引入 **“pre‑learned data size”** 纠正传统 Scaling Law 在 **pre‑power 阶段** 的失效，提出 **Rectified Scaling Law**。 | ① 通过少量微调数据即可 **预测** 大模型的微调效果；<br>② 选型算法在 **资源消耗上比穷举少数百倍**，而且传统方法甚至出现负相关。 | 在多个公开 LLM（规模从 1B 到 10B）上验证，选出的 **近最优模型** 与真实微调表现高度吻合。 |
| **[5] Diversity Measurement and Subset Selection for Instruction Tuning Datasets** | 使用 **Determinantal Point Processes (DPP)** 捕捉指令微调数据的 **多样性与质量**，提出 **log‑determinant distance** 在 **归一化梯度空间** 中度量子集之间的多样性。 | ① 通过 **梯度空间** 的多样性度量，与下游 **指令遵循** 性能呈显著相关；<br>② 可用于 **数据选取时机** 的判定以及 **数据集策划** 的分析。 | 对多种公开指令微调数据集（如 Alpaca、OpenAI‑instruct）进行子集实验，发现 **30‑40%** 数据子集即可保持 **90%+** 的下游指令跟随性能。 |
| **[14] Riemannian Preconditioned LoRA for Fine‑Tuning Foundation Models** | 在 **LoRA**（低秩适配）微调中加入 **\(r\times r\) Riemannian 预条件矩阵**（\(r\) 为 LoRA 秩），从理论上证明其在 **无限宽网络** 下 **特征学习** 更稳定。 | ① 只需 **微量代码改动**，几乎无额外存储/计算开销。<br>② 对 **SGD 与 AdamW** 的收敛速度、鲁棒性均有显著提升，且对 **学习率** 选择更宽容。 | 在 LLM（如 LLaMA‑7B）和 **文本到图像 diffusion**（Stable DiffNet）上实验，收敛速率提升 **~1.5×**，对学习率变化的敏感度下降约 **50%**。 |
| **[33] LQER: Low‑Rank Quantization Error Reconstruction for LLMs** | 将 **量化误差** 与 **低秩近似** 结合，提出 **Low‑rank Quantization Error Reduction (LQER)**，通过 **激活诱导的尺度矩阵** 调整奇异值分布，实现 **W4A8**（4‑bit权重、8‑bit激活）几乎无损的后训练量化。 | ① **无需 knowledge‑distillation**、网格搜索或梯度迭代。<br>② 消除对 **Scatter / Gather** 的需求，硬件实现更简洁。 | 在六个常用下游任务上（如 MMLU、TREC）实现 **近零性能下降**，硬件资源使用比现有最优方案 **降低 1.36×**。 |
| **[36] tnGPS: Discovering Unknown Tensor Network Structure Search Algorithms via Large Language Models** | 提出 **tnGPS**——利用 **LLM** 通过 **迭代提示（prompt）** 与 **自我改进** 自动生成 **Tensor Network Structure Search (TN‑SS)** 算法的框架。 | ① 把 **人类创新流程** 抽象为 **LLM Prompt‑Refine** 循环。<br>② 自动搜索空间极大（指数级），克服手工启发式的局限。 | 在标准 Tensor Network 基准（如 TT, PEPS）上生成的新算法 **显著优于** 现有 **state‑of‑the‑art** 方法。 |

### 2.3 优化、元学习与自动算法发现  

| 论文 | 核心贡献 | 方法特色 | 关键实验 |
|------|----------|----------|----------|
| **[7] Dynamic Incremental Optimization for Best Subset Selection** | 研究 **\(\ell_0\)** 正则化的 **双对偶形式**，提出 **增量式 primal‑dual** 算法，利用 **dual 范围估计** 减少冗余计算。 | ① 兼顾 **统计效率** 与 **计算效率**。<br>② 对合成与真实数据集均表现出 **更快收敛** 与 **更好稀疏恢复**。 |
| **[8] Momentum Does Not Reduce Stochastic Noise
