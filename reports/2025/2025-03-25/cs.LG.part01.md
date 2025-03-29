# 2025-03-25 · cs.LG · Part 1/1

> 论文数：69 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑03‑25 cs.LG 研究动态报告  
（共 69 篇论文）

> 本报告严格依据各篇摘要撰写，保持所有专有名词、模型名称、数据集名称的原文形式。  
> 为方便非专业读者，报告在每个技术点后都提供简要科普解释。  
> 结构分为 **热点方向概览**、**代表性工作与新颖方法**、**值得关注的趋势**，随后对 **每篇论文的核心贡献、方法特点、实验任务与数据** 进行一一归纳。

---

## 一、热点方向概览  

| 方向 | 涉及篇数 | 关键关键词 |
|------|----------|------------|
| **大模型效能与压缩** | 9 | 4‑bit 量化 (`QUAD`)、2‑bit KV‑Cache 量化 (`LogQuant`)、低秩参数高效微调 (`VectorFit`、`LoRA`)、低秩结构综述 (`Low‑Rank Structures`)、激活异常抑制 (`E‑PINNs`)、稀疏 INRs (`SINR`) |
| **联邦学习 / 隐私保护** | 11 | 过空中聚合噪声鲁棒 (`NoROTA‑FL`)、自适应 Trust Calibration (`SAFE`)、多模态联邦解释 (`FedMM‑X`)、LLM‑辅助图学习 (`LLM4FGL`)、客户端聚类鲁棒 (`RCC‑PFL`)、任意客户端参与的线性收敛 (`FOCUS`) |
| **可解释性 & 隐私攻击** | 6 | 临床特征交叉注意 (`TFCAM`)、图神经网络规则解释 (`LogicXGNN`)、后置校准异常检测 (`Post‑Hoc Calibrated AD`)、医药因果推断 (`CausaLM`)、成员推断攻击综述 (`MIAs on LLMs/LMMs`) |
| **强化学习、RLHF 与离线 RL** | 8 | NeoRL‑2 离线 RL 基准、AGRO / JEPO LLM‑RL 微调、统一 RLHF 框架 (`GRO`)、多智能体安全驾驶 (`DS‑MADRL`)、元学习生成网络 (`FLoWN`)、可扩展规划 (`Extendable Planning`) |
| **生成模型、扩散 & 记忆** | 5 | 多域 3D 分子生成 (`UniMoMo`)、天气预报扩散+Swin‑Unet、记忆易复制度量 (`Diffusion Memorization`)、扩散规划 (`Multiscale Diffuser`) |
| **物理驱动学习、算子方法** | 4 | E‑PINNs（不确定性）、IKNO（可逆 Koopman 神经算子）、数据驱动 PDE well‑posedness、物理信息网络(`E‑PINNs`) |
| **图学习与图神经网络** | 6 | 地理网络因果不变 (`FSM‑IRL`)、结构/特征分布偏移 (`FSM‑IRL`)、图学习在异常检测 (`Social‑GNN`)、图结构学习的 Graphical Lasso 改进 (`GL‑ATAIS`)、大模型图解释 (`LogicXGNN`) |
| **连续学习 & 记忆保持** | 6 | 经验回放解决塑性丧失 (`Experience Replay`)、Quasi‑Newton 连续学习 (`CSQN`)、隐私保持的 WBC 连续学习 (`Domain‑incremental WBC`)、梯度微调 (`CSQN`)、持续学习的经验回放 (`Experience Replay`) |
| **理论与数学工具** | 7 | Rademacher 误差界机械化检验 (`Lean Formalization`)、容量受限在线学习 (`Capacity‑Constrained Online Learning`)、张量 AMP (`TeG‑AMP`)、低秩表示理论 (`Why RepE Works`) |
| **其他新兴应用** | 7 | 多模态情感分析 (`HAEMSA`)、文本‑SQL 推理 (`ExCoT`)、Prompt‑gradient 优化 (`IPGO`)、图像‑LLM 推理 (`LayerCraft`)、核概念抹除极限 (`Perfect Concept Erasure`) 等 |

---

## 二、代表性工作与新颖方法  

### 1. 大模型效能与压缩  

| 论文 | 主要贡献 | 方法亮点 | 试验/数据 |
|------|-----------|----------|----------|
| **QUAD** (8) | 首次将 **SVD‑激活分解** 与 **4‑bit 量化** 结合，实现 Llama‑3‑8B、Qwen‑2.5 的 4‑bit 量化几乎不损失精度。 | 在离线校准阶段把激活的异常值（outliers）投射到全精度子空间，剩余成分量化。 | 在多模型上实现 94‑96% 精度 (W4A4)，加上参数‑高效微调后可达 98%。 |
| **LogQuant** (47) | **2‑bit KV‑Cache** 量化方案，利用 **对数分布过滤** 把重要信息保留在少数位上。 | 与传统 “后面的 token 更重要” 假设不同，整体压缩而不牺牲重要上下文。 | 对 Math、Code Completion 等基准提升吞吐 25%，批大小 60%，精度提升 40‑200%。 |
| **VectorFit** (22) | **适配奇异向量 + 偏置** 的 PEFT 方法，直接在预训练权重的 SVD 基础上微调，参数量比 LoRA 少 9×。 | 通过调节已有的奇异向量捕捉高秩增量，几乎等价于全参数微调。 | 在 19 个语言/视觉任务上均超越主流 PEFT。 |
| **Low‑Rank Structures Overview** (42) | 系统性回顾 **低秩结构** 的理论来源（梯度动力学、隐式正则化）与实践（LoRA、Dropout 等）。 | 为后续 **低秩微调** 与 **结构化稀疏** 提供理论依据。 | 综述文献、实验验证低秩现象的普遍性。 |
| **E‑PINNs** (6) | 在已有 PINNs 基础上加入 **小型 “epinet”** 用于 **epistemic 不确定性** 估计，计算开销仅为原模型的少量。 | 与 Bayesian PINNs (HMC) 对比，覆盖率更好、锐度相当；Dropout‑PINNs 校准更差。 | 多个 PDE 正向/逆向任务。 |
| **SINR** (25) | 用 **稀疏字典编码** 对 **INR 权重空间** 进行压缩，字典不需传输，仅利用稀疏系数。 | 与纯量化/熵编码相比，存储显著降低且解码质量保持。 | 在图像、occupancy field、NeRF 等多模态数据上验证。 |
| **Quantifying Diffusion Memorization** (15) | 通过 **逆扩散 ODE** 与 **体积增长率** 直接度量 **训练样本再现难易度**。 | 计算代价低，可用于检测并剔除易被记忆的版权敏感样本。 | 对若干 unconditional diffusion 模型验证。 |
| **Optimization of K‑means (ECAC)** (5) | 提出 **ECAC**（Extended‑Center‑Augmentation Component），在任意中心‑基聚类算法中插入 **多扩展中心** 以增强对复杂簇形的表示。 | 与聚类核心流程解耦，可直接装配到 K‑means、Spectral‑Clustering 等。 | 多数据集实验显示 NMI 提升 33.4%，RI 提升 64.1%。 |
| **Lean Formalization of Rademacher Bounds** (28) | 在 **Lean 4** 形式化系统中机械验证 **Rademacher 复杂度** 与 **Dudley entropy** 的泛化误差界。 | 解决可数/不可数假设的度量难题，为机器可证明机器学习理论提供基石。 | 在线性预测、覆盖数等经典场景进行形式化验证。 |

> **趋势解读**：  
> - **量化+激活/偏置分解** 与 **低秩微调** 成为当前大型模型部署的主流技术路线，兼顾 **算力/存储** 与 **精度保持**。  
> - **不确定性量化**（E‑PINNs）与 **记忆易复制度量**（Diffusion Memorization）为模型安全与版权风险提供了可操作的评价工具。  

---

### 2. 联邦学习、分布式协同与隐私  

| 论文 | 贡献概览 | 创新点 | 评估数据 |
|------|----------|--------|----------|
| **NeoRL‑2** (2) | 7 个近真实离线 RL 数据集 + 对应评估仿真，涵盖 **极端保守数据、延迟动作、外部扰动、全局安全约束**。 | 填补离线 RL 基准中 **真实系统挑战** 的空白。 | 与 SOTA 离线 RL 方法对比，表现常不超过行为策略。 |
| **NoROTA‑FL** (23) | 噪声鲁棒 OTA‑FL 框架，引入 **局部近似解 + 额外的 proximal 约束**，兼顾 **噪声、衰落、数据/系统非均匀**。 | 证明在非凸任务、异构数据下仍可收敛到全局最优。 | FEMNIST、CIFAR‑10/100，稳健性显著优于 COTAF、FedProx。 |
| **SAFE** (68) | 四大自适应策略（类‑平衡、特征对齐、双因子调制、上下文增强）实现 **卫星遥感协同感知**。 | 完全 **去中心化**、支持 **大规模分布式卫星** 场景。 | 多种遥感分类/分割基准。 |
| **FedMM‑X** (24) | 跨模态联邦学习 + 可解释推理，通过 **跨模态一致性检查** 与 **客户端层级解释** 实现 **信任校准**。 | 提出 **全局信任分数聚合**，对抗 adversarial / spurious 关联。 | Vision‑Language 联邦基准，准确率 & 可解释性同步提升。 |
| **LLM4FGL** (16) | 利用 **LLM** 生成缺失邻居并推断边，**不微调** LLM，仅基于 **联邦生成‑反思** 机制提升图数据异构性。 | 将 **LLM 文本推理** 与 **图结构补全** 结合，直接在 **数据层面** 缓解非 i.i.d.。 | 三个真实图数据集，显著超越现有 FGL 基线。 |
| **RCC‑PFL** (45) | **标签无关** 的 **相似度聚类** 方法，一次性完成客户端聚类，降低通信/计算。 | 通过 **
