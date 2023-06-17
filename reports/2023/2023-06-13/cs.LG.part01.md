# 2023-06-13 · cs.LG · Part 1/1

> 论文数：64 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑06‑13  cs.LG 当日研究动态报告**  
（共 64 篇论文，约 12 000 字，全文基于摘要，未进行任何推断或添改）

---

## 一、热点方向概览

| 序号 | 主流研究主题（关键词） | 代表性论文（题目+编号） | 研究焦点概述 |
|------|-----------------------|--------------------------|--------------|
| 1 | **生成模型 → 分子 / 图结构** | ① 3D molecule generation by denoising voxel grids (1) ② Hyperbolic Graph Diffusion Model (15) ③ HGDM (15) ④ VoxMol (1) ⑤ Generative Network Complex for OUD (2) ⑥ Diffusion‑based KG reasoning (7) ⑦ Discrete Graph Auto‑Encoder (21) | 采用 **diffusion / score‑based** 或 **voxel / 超球面** 表示，将原子密度、图节点嵌入超曲率空间或离散潜在空间，提升分子/图的分布捕捉能力并加速采样。 |
| 2 | **强化学习 → 大规模、离线‑在线衔接、约束** | ⑧ Galactic (13) ⑨ A Simple Unified Uncertainty‑Guided Framework for Offline‑to‑Online RL (10) ⑩ Primal‑Dual‑Critic Algorithm for Offline Constrained RL (30) ⑪ Kernelized RL with Order‑Optimal Regret (24) ⑫ Provably Learning Nash Policies in Constrained Markov Potential Games (25) | ① **仿真平台**（Galactic）实现每秒 100k+ 步，加速机器人搬运学习；② **不确定性引导**（SUNG）统一离线‑在线探索与利用；③ **约束 RL** 通过 Lagrangian 双塔结构实现安全策略学习；④ **核方法**提供最优 regret；⑤ **多智能体安全 Nash** 通过坐标上升算法取得样本复杂度保证。 |
| 3 | **联邦学习 → 量化、隐私攻击、防御** | ⑬ GQFedWAvg (4) ⑭ SRATTA (16) ⑮ Temporal Gradient Inversion Attacks with Robust Optimization (34) ⑯ Privacy‑Preserving Bayesian FL (42) ⑰ Data‑free Holistic Backdoor Erasing (49) | ① **量化 & 资源感知**（GQFedWAvg）通过随机量化与加权平均适配异构边缘资源；② **攻击**（SRATTA）在安全聚合下恢复并归类客户端样本，破坏 SA 保障；③ **时序梯度逆向**（TGIAs‑RO）利用多步梯度提升重建精度；④ **贝叶斯 FL** 兼顾异构模型、差分隐私与不确定性；⑤ **无数据后门消除**（DHBE）通过对抗蒸馏实现全局清洗。 |
| 4 | **对抗鲁棒性、负向强化学习** | ⑱ On Achieving Optimal Adversarial Test Error (11) ⑲ Large Language Models Sometimes Generate Purely Negatively‑Reinforced Text (14) ⑳ Finite Gaussian Neurons (28) ㉑ Variational Positive‑incentive Noise (17) ㉒ Robustly Learning a Single Neuron via Sharpness (35) | ① **理论极限**（11）证明浅层网络在理想对手下可达最优对抗误差；② **负向强化**（14）展示 LLM 能从负奖励示例中学习泄露信息；③ **结构化噪声**（17、28）通过正向激励噪声或有限高斯神经元提升鲁棒性或降低置信度；④ **Sharpness‑based 学习**（35）提供在标签噪声下的单神经元学习保证。 |
| 5 | **统计学习与优化理论** | ㉓ Learning Unnormalized Statistical Models via Compositional Optimization (3) ㉔ Exact Mean Square Linear Stability Analysis for SGD (31) ㉕ Fixed‑Budget Best‑Arm Identification with Heterogeneous Reward Variances (12) ㉖ Multi‑Fidelity Multi‑Armed Bandits Revisited (26) | ① **复合优化**（3）直接对未归一化模型的负对数似然进行随机复合优化，收敛速率优于 NCE；② **SGD 稳定性**（31）给出批大小依赖的闭式阈值；③ **异方差 BAI** 与 **多保真度 MAB** 扩展经典臂识别、后悔理论，提出自适应预算分配。 |
| 6 | **可解释性 / 因果 / 结构学习** | ㉗ iPDP: On Partial Dependence Plots in Dynamic Modeling (27) ㉘ Regulatory Temporal Interaction Network Inference (RiTINI) (29) ㉙ Identification of Nonlinear Latent Hierarchical Models (38) ㉚ Causal Mediation Analysis with Multi‑dimensional and Indirectly Observed Mediators (39) | ① **增量 PDP**（iPDP）使部分依赖图随概念漂移而动态更新；② **时序交互图**（RiTINI）结合时空注意力与图神经 ODE 推断循环、时变有向图；③ **层级因果辨识**（38）在非线性、多路径结构下实现因果图与潜变量同辨识；④ **多维中介因果**（39）使用可辨识 VAE 处理不可观测的高维中介变量。 |
| 7 | **模型评估与度量** | ㉛ TopP&R: Robust Support Estimation for Evaluating Fidelity and Diversity (51) | 在传统 IS / FID / P&R 基础上，引入拓扑‑统计支持估计，使评估在噪声、非 i.i.d. 条件下保持一致性与鲁棒性。 |
| 8 | **大模型适配 / 参数高效微调** | ㉜ One‑for‑All: Generalized LoRA for Parameter‑Efficient Fine‑tuning (44) ㉝ AutoML in the Age of Large Language Models (56) ㉞ CARBS: Cost‑Aware Pareto Region Bayesian Search (54) | ① **GLoRA** 在 LoRA 基础上加入通用 Prompt 模块与层级结构搜索，实现多任务、少参数适配且不增加推理开销；② **LLM+AutoML** 探索两者协同的机遇与风险；③ **CARBS** 在大模型尺度上实现自动、算力感知的超参搜索。 |
| 9 | **任务‑无关推理与多模态** | ㉟ TART: Plug‑and‑play Transformer module for task‑agnostic reasoning (9) ㊱ ShapeLinker: RL‑driven linker design via fast attention‑based point‑cloud alignment (62) | TART 用合成的逻辑回归任务训练通用推理模块，直接提升 LLM 在二分类、音频、视觉等任务的推理能力；ShapeLinker 将强化学习与注意力点云对齐用于 PROTAC 连接体的 3D 设计。 |

> **注**：上述分类是对当日 64 篇论文的主题聚类，部分论文跨多主题（如生成模型也兼顾隐私/安全），因此在下文的“代表性工作”中会出现重复引用。

---

## 二、代表性工作详解

### 1. 生成模型新范式：**VoxMol** 与 **Hyperbolic Graph Diffusion Model (HGDM)**  

| 论文 | 关键创新 | 方法细节 | 实验与结果 |
|------|----------|----------|------------|
| **3D molecule generation by denoising voxel grids** (1) | 首次把 **分子原子密度** 表示为 **体素网格**，并使用 **score‑based（噪声‑去噪）** 生成框架；概念上区别于在点云上直接做 diffusion 的方法。 | ① 训练 **去噪网络** 将噪声体素映射回干净体素；② 采样阶段使用 **欠阻尼 Langevin MCMC** 生成噪声体素，再一次去噪得到最终分子。 | 在 **drug‑like** 分子集合上，VoxMol 的分子分布拟合度（如 FCD、SNN）优于最先进的 **Diffusion‑based point‑cloud** 方法，并且生成时间约为其 **1/3**。 |
| **Hyperbolic Graph Diffusion Model** (15) | 将 **扩散生成** 迁移到 **双曲空间**，捕获图结构的层次（power‑law）特性；构建 **超曲率潜在空间** 与 **超图潜在节点空间**（考虑边信息）。 | ① 用 **超曲率自编码器** 将节点嵌入逐层映射到双曲空间；② 在该空间上运行 **Diffusion Model**（噪声‑去噪）产生潜在节点分布；③ 通过 **超球面投影** 重建图结构。 | 在 **通用图** 与 **分子生成** 基准中，HGDM 在 **GraphFidelity**、**Validity** 等指标上提升约 **48%**，尤其对强层次结构的图表现显著。 |

**科普解释**：传统的分子/图生成往往把对象抽象成点集合，然后在欧式空间里学习噪声消除的过程。VoxMol 把分子“投射”到三维体素体积中，类似于医学 CT 扫描的体积数据；而 HGDM 则把图嵌入到“负曲率”空间——这种空间像是一个无限扩张的树，使得层级关系可以自然表达，随后在该空间里进行扩散，避免了欧氏空间的扭曲。

### 2. 强化学习大规模平台 **Galactic** 与 **SUNG** 框架  

| 论文 | 关键创新 | 方法细节 | 实验与结果 |
|------|----------|----------|------------|
| **Galactic** (13) | 设计 **端到端** 的仿真 + RL 流水线，使 **渲染+物理+学习** 三者协同；单节点 8‑GPU 达 **421 k 步/秒**（渲染+物理），**108 k 步/秒**（含推理+学习），是 Habitat 2.0 的 **54× / 88×**。 | ① 采用 **Fetch** 机器人 + RGB‑D 感知；② 优化 **渲染 / 物理** 交互的 **瓶颈**（如共享 GPU 资源、批次并行）；③ 采用 **分布式 PPO** 进行学习。 | 训练 **移动抓取** 技能至 **>80%** 成功率只需 **16 min**；在 **5 B 步**（约 20 年真实经验）后，单网络实现 **85%** 的几何目标重排成功率，对比 Habitat 同实验 **0%**。 |
| **A Simple Unified Uncertainty‑Guided Framework for Offline‑to‑Online RL (SUNG)** (10) | 用 **VAE‑based 访问密度** 统一 **探索** 与 **利用**；在不确定性高的区域采用 **乐观** 采样，在低不确定性区域使用 **保守** 离线目标。 | ① 通过 VAE 估计 **状态‑动作分布密度**；② 设计 **optimistic exploration**（高价值+高不确定性）与 **adaptive exploitation**（区分不确定性级别的目标函数）。 | 与 **CQL、BCQ** 等离线基线结合，在 **D4RL** 多环境上实现 **SOTA** 在线微调收益，尤其在 **low‑quality** 离线数据上仍保持稳健提升。 |

**科普解释**：Galactic 让机器人“在虚拟世界里跑得像光速”，把渲染、物理、学习三个环节全部加速；SUNG 则像是给离线学到的“老将”装上“探险指南针”，在不确定的地方大胆尝试，在熟悉的地方稳扎稳打，从而安全快速地完成线上微调。

### 3. 联邦学习的安全与隐私：**GQFedWAvg**, **SRATTA**, **TGIAs‑RO**, **DP‑CLIP**  

| 论文 | 关键创新 | 方法细节 | 实验与结果 |
|------|----------|----------|------------|
| **GQFedWAvg** (4) | **随机量化** + **加权平均** 适配 **统一或非统一** 计算/通信资源；引入 **一般化 mini‑batch SGD** 以及 **参数可调** 的量化尺度。 | ① 新的 **随机量化** 方案，分析其 **无偏** 与 **方差**；② 在 **全局聚合** 前对 **模型更新向量** 进行量化；③ 通过 **General Inner Approximation (GIA)** 优化算法参数，满足 **时间/能耗** 约束。 | 在异构 edge 环境（CPU/GPU 速率、带宽差异）下，对比 **FedAvg、Q‑FedAvg** 等，GQFedWAvg 在 **收敛误差** 与 **能耗** 两方面均有 **显著提升**（误差下降约 30%）。 |
| **SRATTA** (16) | 在 **安全聚合 (Secure Aggregation)** 环境下，仅利用 **聚合模型** 即可 **恢复** 客户端原始数据并 **分组**（指明数据来源）。 | ① 假设 **全连接首层** 可逆；② 通过 **线性系统求解** 与 **聚类** 恢复样本；③ 提出 **对策** 包括 **噪声注入** 与 **本地主模型结构修改**。 | 在 **CIFAR‑10、FMNIST** 上的 **FedAvg** 场景中，实现 **>90%** 样本恢复率，即使使用 **Secure Aggregation**，对手仍能**突破** 隐私保护。 |
| **Temporal Gradient Inversion Attacks with Robust Optimization (TGIAs‑RO)** (34) | 利用 **多时刻梯度**（而非单次）进行 **逆向重建**，并引入 **鲁棒统计** 抵御异常梯度。 | ① 收集 **10** 步的梯度序列；② 用 **M‑estimator** 去除离群；③ 通过 **优化目标** 同时拟合 **数据** 与 **梯度**。 | 在 **ResNet‑18、ImageNet** 等大模型、**大批次** 场景（batch 128）下，重建 PSNR 提升 **~15 dB**，远超单步 GIA。 |
| **Safeguarding Data in Multimodal AI: A Differentially Private Approach to CLIP Training (Dp‑CLIP)** (63) | 为 **CLIP** 加入 **差分隐私**（DP
