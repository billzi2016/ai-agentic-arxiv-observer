# 2026-04-30 · cs.LG · Part 1/1

> 论文数：95 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑04‑30 cs.LG 研究动态报告  

> **统计口径**：本报告收录了 arXiv cs.LG 类目 2026‑04‑30 当天的全部 95 篇论文（标题+摘要）。所有内容均直接摘自摘要，未进行任何捏造或超出原文的推断。专有名词、模型/数据集/方法名称均保留原英文形式。  

---

## 1. 当日热点方向（主题聚类）

| 主题 | 涉及篇数 | 代表性工作 | 关键技术关键词 |
|------|----------|------------|----------------|
| **大规模自监督/基础模型 (Foundation Models)** | 6 | BrainDINO、ChipLingo、FMCL、HAIKU、PROMISE‑AD、Physical Foundation Models | self‑distillation, slice‑wise MRI pre‑training, domain‑adaptive LLM pre‑training, frozen foundation embeddings for federated clustering, tri‑modal contrastive learning, “physical” neural network实现 |
| **参数高效微调与训练稳定性** | 5 | BoostLoRA、Dynamic Scaled Gradient Descent、DSGD、AdaBFL (防御聚合)、Low‑Rank Adaptation for Adversarial Perturbation | 低秩适配器、梯度放大、逐轮有效秩增长、梯度缩放、分层防御聚合、对抗扰动低秩结构 |
| **图神经网络 / 异构图学习** | 7 | TypeBandit、IMPRESS、FedHarmony、FedHarmony、Hyper‑Dimensional Fingerprints (分子)、Unified Hyperbolic Graph Framework、ON‑SDP (GNN 表达能力) | 类型‑级 bandit 采样、双曲空间表征、标签相关性协同、超维指纹、SDP surrogate、图谱线性化 |
| **联邦学习：安全、异构性、聚类** | 5 | AdaBFL、FMCL、FedHarmony、Privacy‑Preserving FL (DP+HE)、MIFair (公平) | 多层自适应聚合、基于 foundation embedding 的一次性客户端聚类、标签相关性一致化、差分隐私 / 同态加密、互信息公平 |
| **物理约束 / PINN 与混合模型** | 5 | PINN‑Cast、AW‑PINN、Green Physics‑Informed ML、Physical Foundation Models、PhaseNet++ | 连续深度 Transformer、神经 ODE、波let‑驱动自适应 PINN、物理‑软件协同硬件、相位图网络 |
| **时间序列预测 / 不规则序列建模** | 7 | CircuITS、CastFlow、ITS‑Mina、Soft‑MSM、SPLICE、PhaseNet++、Explainable Load Forecast (SHAP for TSFMs) | 概率电路、agentic 工作流、MLP‑迭代细化、上下文感知弹性对齐、可解释 SHAP、相位一致性图 |
| **大语言模型对齐 / RLHF / 安全** | 8 | GoalCover、Mind the Gap、Kernelized Advantage Estimation、Wasserstein DRRO for RLHF、Exploration Hacking、Jailbreak‑Frontier, TOFU (Diversity SFT) | 任务覆盖诊断、结构感知一致性、核平滑价值估计、分布鲁棒 regret, RL‑hack, jailbreak 税 |
| **对抗鲁棒性 & 低秩结构** | 2 | Low‑Rank Adaptation for Adversarial Perturbation、ABC (Any‑Subset Autoregression) | 对抗扰动低秩投影、非马尔可夫扩散桥 |
| **新型损失函数 & 理论工具** | 7 | Linear‑Core Surrogates、Info‑theoretic Generalization Bounds、Cost‑Aware Learning、Exponential families from a single KL identity、OTSS (Decision‑Weight),  LC Surrogates、Optimized Deferral (Cost‑Sensitive)、Differential Subgroup Discovery | 线性核心损失、可预测虚拟噪声、成本感知 SGD、KL 单一恒等式、软分割、欠采样自适应 |
| **硬件/体系结构创新** | 3 | Physical Foundation Models、Caracal (FFT‑based Transformer)、HFF (Hyperspherical Forward‑Forward) | 物理实现、频域混合、局部 goodness‑of‑fit 原型 |
| **跨学科/应用驱动** | 15+ | 包括脑 MRI 基础模型、星链 SDN、EDA‑LLM、医学时间序列 (StructGP、PROMISE‑AD)、植被电生理、车路预测、化学反应补全、灌溉系统、VR 情感识别、医疗时间序列 fingerprint、作物收益顾问、UAV 状态估计、闪电安全检测等 | 多模态对齐、异构图优化、模型压缩、空间生物学、自动驾驶、化学材料生成、农作物经济等 |

> **整体趋势**：  
> 1. **自监督基础模型向跨模态、跨任务统一**（BrainDINO、ChipLingo、HAIKU）。  
> 2. **参数高效微调逐渐突破“低秩瓶颈”**（BoostLoRA、DSGD）。  
> 3. **图神经网络在异构/多模态场景的细粒度调度**（TypeBandit、IMPRESS、FedHarmony）。  
> 4. **联邦学习从“防御攻击”迈向“语义聚类/公平”**（AdaBFL、FMCL、MIFair）。  
> 5. **物理信息与数据驱动深度模型的混合渗透**（PINN‑Cast、AW‑PINN、PhaseNet++）。  
> 6. **时间序列模型向“连续深度”“可解释”“多视角”迁移**（CastFlow、ITS‑Mina、SPLICE）。  
> 7. **LLM 对齐体系从“微调”到“任务覆盖诊断+结构一致性”**（GoalCover、Mind the Gap、TOFU）。  
> 8. **理论层面在优化、泛化、信息论、概率分布的可解释性上取得突破**（Cost‑Aware Learning、Info‑theoretic bounds、KL identity）。  

---

## 2. 代表性工作深度解读（按主题细分）

### 2.1 大规模自监督 / 基础模型  

| 编号 | 论文 | 核心贡献 | 方法要点 | 任务/实验 |
|------|------|----------|----------|-----------|
| 1 | **BrainDINO** | 首个基于 **6.6M** 未标注 axial 切片的 **self‑distilled** 脑 MRI 基础模型。使用 **DINO** 自监督框架对切片级别进行学习，**冻结编码器 + 轻量任务头** 即可在 10 项临床任务（肿瘤分割、神经退行性疾病分类、脑龄预测、卒中时间预测、分子状态预测、序列分类、存活建模）中实现 **等同或优于** 自然图像与专用 MRI 自监督基线，尤其在 **标签匮乏** 场景表现突出。<br>解剖结构化、病理敏感的特征在无任务监督下自然形成。 | - 采用 **self‑distillation**（teacher‑student 同构）<br>- **切片‑级**而非体积‑级预训练，显著降低计算需求<br>- 冻结主干，仅训练轻量 **task head**<br>- 通过 **t‑SNE** 等可视化验证特征的解剖组织聚类 | - Tumor segmentation (Dice) <br>- Neurodegenerative / neurodevelopmental disease classification (ACC) <br>- Brain age regression (MAE) <br>- Post‑stroke temporal prediction (R²) <br>- Molecular status prediction (ACC) <br>- MRI sequence classification (ACC) <br>- Survival analysis (C‑index) |
| 10 | **ChipLingo** | 面向 **EDA**（Electronic Design Automation）构建的 **三段式 LLM 域适应流水线**，解决 “跨工具知识混淆” 与 “检索增强生成(RAG) 退化”。三阶段：① 多源语料 + QA 增强 → ② 参数训练策略对比（Partial‑FT、LoRA 等） → ③ 使用 **检索条件** 的指令对齐。发布 **EDA‑Bench** 基准。 | - **Domain corpus construction**（多来源、自动 QA）<br>- **Partial FT**（仅更新部分层）<br>- **RAG‑scenario training**（在不同检索质量下调优）<br>- 评测使用 **accuracy** 统计 | - ChipLingo‑8B 在 EDA‑Bench 上 **59.7%**，超出同规模基线；ChipLingo‑32B 达 **70.02%**，接近闭源商用模型 |
| 16 | **FMCL** | 利用 **冻结的 foundation model**（如 CLIP、DINO‑v2）提取 **class‑aware embeddings** 为每个联邦客户端构建 **语义签名**，一次性完成 **客户端聚类**，无需在联邦训练期间额外通信。聚类后对每个簇单独训练模型，显著提升 **非 i.i.d.
