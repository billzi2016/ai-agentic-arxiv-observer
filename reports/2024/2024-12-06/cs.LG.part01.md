# 2024-12-06 · cs.LG · Part 1/1

> 论文数：60 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑12‑06 cs.LG 研究动态报告  
（共 60 篇论文，摘要全部基于原文，未作虚构或推断）

---

## 一、热点方向概览  

| 方向 | 关键技术/模型 | 代表性任务/应用 | 主要趋势 |
|------|---------------|----------------|----------|
| **大模型高效训练与量化** | IterL2Norm、Direct Quantized Training、APOLLO、One‑shot Federated Learning (FedSD2C) | 层归一化、低位权重训练、内存‑节约优化、单轮联邦聚合 | 从 **GPU‑层面**（IterL2Norm、APOLLO）到 **通信‑层面**（FedSD2C）实现训练/推理的显著内存/算力压缩；低位 / 量化权重直接参与反向传播成为可行方案。 |
| **生成模型在科学与工程** | Zephyr quantum‑assisted Calo4pQVAE、Wavelet Diffusion Neural Operator、Deep Hidden Physics Operator (DHPO)、Variational Encoder‑Decoder (VED)、Rectifiable‑measure NN, WaveToken | 粒子卡洛里计量、PDE 仿真、隐藏物理发现、物理系统潜在空间、合成医学表格 | **混合经典‑量子**、**波let‑域扩散**、**算子学习**等手段提升对**高维、突变**物理信号的模拟与解释能力；同时在 **药物人源化**、**合成患者表格**等生命科学场景出现生成式条件建模。 |
| **图神经网络 / Graph Transformer 扩展** | DHIL‑GT、Graph Neural Network Action Ranking、TOBUGraph、Transformers Meet Relational Databases | 大规模图任务、规划动作排序、知识图谱检索、关系型数据库 | **计算复杂度**从二次降低至线性（DHIL‑GT）并通过 **图标签层次** 预计算；**信息检索**从纯向量相似转向 **结构化图遍历**（TOBUGraph）。 |
| **公平性、因果与安全** | Two‑stage domain‑invariant UDA、EXOC (counterfactual fairness)、BATOD (backdoor outlier), SAM for OOD, Sharpness‑aware SAM, Privacy Drift, Counterfactual fairness via exogenous variables, Shortcut‑learning taxonomy | 跨域分类、敏感属性保护、异常检测安全、鲁棒优化、隐私泄漏随增量学习变化 | 从 **表示不变**（UDA）到 **因果推理**（EXOC）再到 **攻击防御**（BATOD）形成完整链路；**Sharpness‑aware** 与 **非贪婪** 采集函数的理论分析逐步深入 OOD 与公平性问题。 |
| **强化学习探索与规划** | TeCLE (Temporally Correlated Latent Exploration)、Graph‑based Action Ranking, Multi‑step Maze Transformer (MLM‑U) | 好奇心驱动探索、动作排序规划、长程路径搜索 | 引入 **时间相关的潜在空间**（TeCLE）或 **多步预测目标**（MLM‑U）显著提升对噪声环境的鲁棒性和样本效率。 |
| **时序/交通/时间序列建模** | Survey & Benchmark of Traffic Imputation, NNCL‑TLLM (LLM‑based forecasting), KEDformer, WaveToken, RNN‑free traffic crash transformer (FGTT) | 交通数据缺失填补、少样本预测、长时序预测、交通事故因果分析 | 强调 **缺失模式统一基准**、**LLM‑与波let‑token 融合**、以及 **特征组 token 化** 以提升解释性与跨数据集泛化。 |
| **联邦学习、增量学习与隐私** | CCS (continuous customized wireless sensing), Privacy Drift, One‑shot FL (FedSD2C) | 无线感知服务连续化、隐私泄漏随时间变化、单轮模型聚合 | 从 **本地自适应**（CCS）到 **概念漂移下的隐私漂移**（Privacy Drift），展示了 **增量学习** 与 **隐私保护** 的交叉研究新趋势。 |
| **理论分析与可解释性** | Latent Space Characterization of Autoencoders, ε‑rank & Staircase Phenomenon, Stably Unactivated Neurons, ε‑rank pre‑training, Granular Ball K‑Class Twin SVM, Random Feature Ensemble Scaling Laws | 潜在空间几何、训练动力学、网络表达能力、SVM 多类扩展、随机特征集成 | 提供 **数学度量**（ε‑rank、stable‑unactivated probability）解释深层网络的学习行为；**随机特征** 与 **正则化** 的理论收敛性得到系统化。 |
| **跨模态/复合系统** | Power Plant Detection (GIS+CNN+ViT), CoDiffMob (urban mobility diffusion), HiVeGen (hierarchical Verilog generation), RetroChimera (retrosynthesis ensemble) | 能源设施监测、城市移动轨迹合成、硬件代码生成、化学合成规划 | 通过 **多模态特征融合**（CNN+ViT）、**噪声先验协同**（CoDiffMob）以及 **层次化 LLM**（HiVeGen）实现系统级性能提升。 |

> **总体趋势**：  
> 1. **算力/资源压缩**（量化、低位训练、记忆‑高效优化）已经从实验室走向工业级部署的可行路径。  
> 2. **生成模型的领域迁移**（从图像/文本到物理、药物、医疗表格）继续加速，尤其是 **条件生成+先验物理约束** 的组合。  
> 3. **公平、因果、隐私** 研究从单一指标转向 **整体系统安全**：包括对抗/后门攻击、迁移学习中公平性、以及概念漂移下的隐私泄漏。  
> 4. **LLM 与传统时序模型的融合**（WaveToken、NNCL‑TLLM）展示了大模型在 **少样本/跨域** 时间序列任务的潜力。  
> 5. **图结构学习** 正在跨越 **计算瓶颈**（DHIL‑GT）与 **语义检索**（TOBUGraph）两个方向并行发展。  

---

## 二、代表性工作细分

### 1. 大模型高效训练与量化

| 编号 | 关键贡献 | 方法亮点 | 实验对象 / 结果 |
|------|----------|----------|----------------|
| **[10]** | 提出 **IterL2Norm**，一种 1‑维向量的快速迭代 L2‑归一化算法，收敛于 5 次迭代，显著低于 Fast‑Inv‑Sqrt。| 在 **32/28 nm CMOS** 实现，针对 **d∈[64,1024]** 的向量，延迟 116‑227 cycles（100 MHz）。| 在 OPT 系列模型的 FP32、BF16 场景下，5/9 与 5/9 配置上性能更佳。 |
| **[14]** | **Direct Quantized Training**：直接在 **低位（ternary）** 权重上进行反向传播，使用 **stochastic rounding** 替代 STE。| 支持 **8‑bit** 与 **ternary** 两种精度；在 LLaMA‑结构模型上保持与 **BitNet b1.58** 等价的性能。| 在 FP32→BF16/FP8 的内存‑缩减实验中，性能降幅几乎可忽略；亦支持推理阶段 **ternary** 权重。 |
| **[47]** | **APOLLO** 与 **APOLLO‑Mini**：用 **随机投影** 生成低秩优化器状态，实现 **AdamW 级别** 性能但 **SGD‐级别** 内存。| 通过 **结构化学习率缩放** 替代 AdamW 的矩阵‑级别二阶信息；Mini 版仅保留 **rank‑1** 状态。| 在 LLaMA‑13B（8×A100‑80GB）上实现 **3×吞吐**；单卡 12 GB 内存即可训练 LLaMA‑7B。 |
| **[42]** | **FedSD2C**：一轮联邦学习框架，**Distiller‑Distillate** 直接在本地数据上合成 **synthetic distillates**，替代本地模型上传。| 解决 **数据异构** 与 **两阶段信息丢失**，通过合成信息直接共享。| 在复杂真实数据集上相较于最优基线提升 **2.6×** 性能。 |
| **[41]** | 引入 **privacy drift** 概念，类比概念漂移，分析 **Fed** 环境中模型隐私泄漏随增量训练的演化。| 通过 **membership inference** 实验发现模型精度提升常伴随 **隐私风险** 增大。| 使用 CIFAR‑100 定制数据集展示概念/隐私漂移的相互作用。 |

> **解读**：这些工作共同指向一种 **“从硬件到算法全栈压缩”** 的思路：底层算子（IterL2Norm）→模型层的量化训练（Direct Quantized Training）→优化器记忆压缩（APOLLO）→通信层的合成蒸馏（FedSD2C），并且在增量学习环境下注意 **隐私漂移**。

### 2. 生成模型在科学与工程

| 编号 | 任务 | 生成模型核心 | 创新点 | 评估数据/结果 |
|------|------|----------------|--------|----------------|
| **[1]** | 粒子‑卡洛里计量 **shower generation**（CaloChallenge 2022） | **Quantum‑assisted hierarchical VAE** + **energy‑conditioned RBM** 作为先验 | 将 **D‑Wave Zephyr QA** 的拓扑映射到 **4‑partite RBM**，加速生成；混合 **经典‑量子** 先验 | 在 CaloChallenge 2022 Dataset 2 上显著降低生成时间，展示量子先验的可行性。 |
| **[4]** | **Therapeutic antibody humanization** | 基于 **语言模型** 进行 **conditional generative**，采样人类化突变；加入 **binding affinity** 约束 | 将 **语言模型** 视作 **候选空间**，并通过 **属性模型** 过滤，提高亲和力与人源化度 | In‑silico 与实验验证显示生成的抗体具 **高人源化**、**更好结合** 等优势。 |
| **[17]** | PDE **模拟与控制**（1D/2D 流体、Navier‑Stokes 等） | **Wavelet Diffusion Neural Operator (WDNO)**：在 **小波域** 进行扩散生成 + **多分辨率训练** | 解决 **突变** 与 **跨分辨率** 泛化难题；在 5 项物理系统上实现长时预测与控制的显著提升 | 在 2D 高维控制任务（烟雾泄漏）上降低泄漏 **78%**，超越第二基线。 |
| **[35]** | **Hidden physics & 参数识别** | **Deep Hidden Physics Operator (DHPO)** 与 **DeepONet‑+‑PI** 组合 | 将 **隐物理模型** 拓展到 **算子学习** 框架；利用 **预训练 DeepONet** + **Physics‑informed 逆建模** | 在 Reaction‑Diffusion、Burgers、2D Heat/Helmholtz 等基准上误差分别达到 **O(10⁻²)**（解）与 **O(10⁻³)**（参数）。 |
| **[32]** | **Rectifiable measures** 生成 | 通过 **ReLU NN** 将 **1‑维 Lebesgue** 推送为 **m‑rectifiable measures**，权重量化、节点数 **2^{b(ε)}** | 证明 **近似误差** 与 **rectifiability 参数 m** 成正比，显著提升理论紧致度。 | 仅在 **理论** 层面提供误差上界，未给出具体实验。 |
| **[38]** | **Synthetic patient tabular data**（无需原始数据） | 利用 **LLM** 的 **in‑context learning** 生成符合医学描述的表格数据 | 零‑样本/低资源下通过 **prompt engineering** 产生数据；对比现有 SDG 方法在 **fidelity/utility** 上虽不占优，但 **privacy** 更有保障。 | 实验显示在 **临床相关性**、**统计特征保持** 上可接受；代码公开。 |
| **[48]** | **Tabular data generation**（混合特征） | **VAE** + **Tensor Contraction Layers** + **Transformers**（四种架构对比） | 通过 **张量收缩层** 捕获特征间复杂关系，提升 **密度估计** 指标；保持机器学习下游效率。 | 在 OpenML CC18 多数据集上，密度估计提升明显，ML 效率保持竞争。 |
| **[49]** | **Verilog 代码生成**（层次化硬件设计） | **HiVeGen**：层次化 LLM 生成 + **自动 DSE**、**权重检索**、**人机交互** | 将 **大模型** 与 **层次化硬件模块** 对齐，降低**幻觉**风险，提高 **代码复用** 与 **可调度性**。 | 未提供量化实验；概念验证展示了生成质量提升。 |
| **[46]** | **化学逆合成** | **RetroChimera**：两种具互补 **inductive bias** 模型的 **learning‑based ensembling** | 通过 **学习型融合框架** 将 **模板驱动** 与 **基于图的** 两类模型结合，显著提升稀有反应的覆盖。 | 在多规模数据集上超越所有主流模型；化学家主观评价亦更好。 |

> **解读**：生成模型正从 **“纯数据驱动”** 向 **“物理/生化先验 + 条件约束”** 演进。量子先验（[1]）或小波域（[17]）等物理层面的先验提供了 **更快、更稳** 的生成过程；在生命科学，**语言模型** 与 **属性约束** 的结合则让 **序列级** 优化成为可能。

### 3. 图
