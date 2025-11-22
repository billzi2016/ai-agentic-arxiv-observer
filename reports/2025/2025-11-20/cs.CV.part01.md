# 2025-11-20 · cs.CV · Part 1/1

> 论文数：113 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2025‑11‑20 CS.CV 每日研究动态报告  
（共 113 篇论文，≈ 12 k 中文字符）  

> **报表说明**  
> 1. 全文基于论文摘要，未进行任何推断或杜撰。  
> 2. 所有模型、数据集、方法名称均保留原英文写法。  
> 3. 为了便于阅读，报告按研究主题划分，每个主题先给出整体趋势概述，再逐篇列出核心贡献、技术要点、实验对象与应用场景。  
> 4. 采用 **简明‑完整** 的表述风格，兼顾学术与科普读者，让非专业人员也能把握每项工作的技术要点与意义。  

---

## Ⅰ. 多模态医学影像 & 公平/鲁棒性  
**热点概述**  
- 随着 **CLIP**‐类视觉‑语言预训练模型在医学影像中的迁移，研究重点从单一标签、单粒度对齐（如图‑文匹配）转向 **多标签、跨粒度、跨模态一致性** 的精细对齐。  
- 同时，**公平性**（性别、种族）与 **对抗鲁棒** 成为不可回避的问题，研究者尝试 **提示工程 / In‑Context Learning**、**软标签约束**、**噪声正则化** 等轻量化手段，避免大规模再训练。  

| 编号 | 论文标题 | 核心贡献 & 方法 | 任务/实验 | 关键结果 |
|------|----------|----------------|----------|----------|
| 1 | **Boosting Medical Visual Understanding From Multi‑Granular Language Learning** | 提出 **Multi‑Granular Language Learning (MGLL)**：在 CLIP 对齐中加入结构化多标签监督、跨粒度文本描述、点级软标签约束，使用 **平滑 KL 散度** 保持跨粒度一致性，插件化即可加入任意 Vision‑Language 模型。 | 多标签医学影像分类、跨粒度标签对齐（疾病类别 ↔ 诊断描述）。在自建的大规模多粒度医学数据集上显著超越 SOTA。 | 在下游任务上提升 2–5% 的准确率，代码已开源。 |
| 2 | **Automated Interpretable 2D Video Extraction from 3D Echocardiography** | 端到端框架：深度学习视图分类 + 基于解剖标记的启发式规则 → 自动从 3D 心脏超声体积中抽取标准 2D 超声视频。 | 心脏结构检视、AI 超声模型（EchoPrime、PanEcho）验证；临床级测量（EchoNet‑Measurement）。 | 在 2 家医院 1 600 条视频中取得 96% 视图抽取准确率，且保持空间校准，支持真实临床使用。 |
| 7 | **Fairness in Multi‑modal Medical Diagnosis with Demonstration Selection** | 通过 **Fairness‑Aware Demonstration Selection (FADS)**，在 In‑Context Learning 中使用聚类抽样实现人口均衡、语义相关的示例；对比传统 Demo 选择显著降低性别/种族差距。 | 多模态医学影像基准（眼底、胸片等）。 | 在所有基准上公平性指标提升 10–15%（相对差距下降），准确率基本保持。 |
| 5 | **Externally Validated Multi‑Task Learning via Consistency Regularization Using Differentiable BI‑RADS Features for Breast Ultrasound Tumor Segmentation** | 通过 **BI‑RADS‑Inspired 可微形态特征** 对分割‑分类多任务进行 **一致性正则化**，显著抑制任务干扰。外部数据集（UDIAT、BUSI、BUS‑UCLM）上均取得显著提升。 | 超声肿瘤分割 | UDIAT Dice 0.81（vs 0.59 基线）等，创下外部验证 SOTA。 |
| 33 | **Layer‑wise Noise‑Guided Selective Wavelet Reconstruction for Robust Medical Image Segmentation** | 在多层注入细微噪声学习 **频率偏置先验**，随后进行 **小波选择性重构**，兼容任意 backbone，显著提升对 PGD、SSAH 攻击的鲁棒性。 | CT / 超声分割（对抗和标准训练） | 在强攻击下 Dice / IoU 衰减 ≤ 5%（比纯 AT 下降 10%+）。 |
| 36 | **Target Refocusing via Attention Redistribution for Open‑Vocabulary Semantic Segmentation: An Explainability Perspective** | 通过分析 CLIP 注意力“分散”现象，提出 **RF‑CLIP**：在推理时剔除维度‑特异性过激活的噪声 token，重新聚焦目标区域。 | 开放词汇像素级分割 | 在 8 项基准上刷新 SOTA，同时保持推理效率。 |
| 34 | **An Image Is Worth Ten Thousand Words: Verbose‑Text Induction Attacks on VLMs** | 两阶段攻击：① 强化学习搜索导致 VLM **生成冗长输出** 的 Prompt；② 对抗优化图像使其视觉嵌入匹配恶意 Prompt，实现 **长文本输出来提升计算成本**。 | 对抗攻击（VLM 生成） | 在 4 种 VLM 上实现 > 30% 生成 token 数增长，且攻击成功率 > 80%。 |
| 24 | **How Noise Benefits AI‑generated Image Detection** (PiN‑CLIP) | 在 CLIP 特征空间加入 **Positive‑Incentive Noise**，通过变分正激励抑制检测模型对生成图像的 “Shortcut” 依赖，提升跨模型、跨生成器的泛化。 | AI‑生成图像检测（42 种生成模型） | 平均精度提升 5.4%（SOTA）。 |
| 77 | **Supervised Contrastive Learning for Few‑Shot AI‑Generated Image Detection and Attribution** | 两阶段：① 使用监督对比学习提取判别特征；② 在未见生成模型上仅用 150 张图片完成 **few‑shot** K‑NN 分类，实现 91.3% 检测准确率。 | AI‑图像检测 & 归属 | 在跨模型评测中领先 5.2% 点。 |
| 71 | **Acquisition Time‑Informed Breast Tumor Segmentation from DCE‑MRI** | 将 **FiLM** 层嵌入到分割网络，以 **对比剂注射时间** 为调制信号，实现跨相位特征自适应。 | DCE‑MRI 乳腺肿瘤分割（内部/外部数据集） | 兼顾不同采集协议，Dice 提升 2–3%。 |
| 83 | **Erase to Retain: Low Rank Adaptation Guided Selective Unlearning in Medical Segmentation Networks** | **LoRA‑驱动的蒸馏式擦除**：在教师‑学生框架下仅在低秩子空间中对指定类别/样本进行 “忘记”，保持整体解剖知识。 | 医学分割（ISIC、CHASE） | “忘记”集合 IoU 降至 0.51，保留集合性能几乎不变。 |
| 68 | **FastSurfer‑CC: A robust, accurate, and comprehensive framework for corpus callosum morphometry** | 完整的全自动 CC/胼胝体分割‑计量流水线，包含中矢切片定位、分割、厚度剖面等步骤。 | 脑 MRI 结构测量 | 在 HD‑HD/PD‑PD 数据上准确率 > 95%，检测到临床显著差异。 |
| 108 | **Mesh RAG: Retrieval Augmentation for Autoregressive Mesh Generation** | 类似语言模型的检索增强，将点云分割、空间变换、配准作为 **外部记忆** 接入 autoregressive mesh 生成，降低序列依赖，支持并行编辑。 | 3D 网格生成 | 在多基准上实现 30% 速度提升，质量提升 0.3 dB。 |
| 65 | **StreetView‑Waste** | 城市废物管理的多任务数据集（容器检测/跟踪/溢出分割），并提供 **几何先验 + 启发式追踪** 的基线。 | 城市场景视觉感知 | 对容器计数误差降低 79.6%，分割 mAP↑27%。 |
| 27 | **A Spatial Semantics and Continuity Perception Attention for Remote Sensing Water Body Change Detection** | 新数据集 **HSRW‑CD**（> 3 m 分辨率）+ **SSCP** 注意力模块（MSA / SRGA / CSA）用于高分辨率水体变化检测。 | 水体变化检测 | 在 HSRW‑CD 与 Water‑CD 上提升 4–6% mIoU。 |

**趋势**  
- **结构化多标签与跨粒度对齐** (MGLL、InfoCLIP) 正在取代单标签 CLIP 训练模式。  
- **In‑Context / Prompt‑Based 公平与鲁棒策略** (FADS、RF‑CLIP) 通过 **轻量化控制** （示例抽样、注意力重分布）实现对大模型的即时调节，避免昂贵的全模型微调。  
- **噪声与对抗正则化** (PiN‑CLIP、LNG‑SWR、Verbose‑Text Induction) 成为提升 **检测与分割鲁棒性** 的新范式。  

---

## Ⅱ. 视频场景图、视频分割与跨任务视觉推理  
**热点概述**  
- 传统的 **Video Scene Graph Generation (VSGG)** 为闭环、一次性推断，缺少人机交互；本日有 **Click2Graph** 首次实现 **交互式全景视频场景图**，结合 **SAM2** 的交互分割能力。  
- **视觉‑语言‑Action (VLA)** 与 **视频推理** 方向出现 **强化学习、层‑级推理、跨任务规划** 的新尝试。  
- **跨任务 VICL**（T2T‑VICL、Video2Layout）尝试让 VLM 在 **不同视觉任务间进行 In‑Context Learning**，突破单一任务瓶颈。  

| 编号 | 论文标题 | 核心贡献 & 方法 | 任务/实验 | 关键结果 |
|------|----------|----------------|----------|----------|
| 3 | **Click2Graph: Interactive Panoptic Video Scene Graphs from a Single Click** | 将 **SAM2** 的交互分割与 **动态交互发现模块** 相结合：单次点击 → 主体分割‑跟踪 → 自动发现交互对象 → 生成时间一致的 **<subject, object, predicate>** 三元组。 | Panoptic Video Scene Graph (OpenPVSG) | 在 OpenPVSG 基准上首次实现交互式图生成，显著提升用户可控性。 |
| 17 | **VideoSeg‑R1: Reasoning Video Object Segmentation via Reinforcement Learning** | 将 **RL** 引入视频分割：① 层次化文本引导帧采样；② 生成 **显式推理链**；③ 使用 **SAM2 + XMem** 完成分割‑传播。 | 视频推理分割（refer & propagation） | 在多项基准上夺得 SOTA，推理链长度自适应。 |
| 20 | **T2T‑VICL: Unlocking the Boundaries of Cross‑Task Visual In‑Context Learning via Implicit Text‑Driven VLMs** | 构建 **跨任务** VICL 数据集并设计 **文本提示生成/选择机制**，自动描述两低层视觉任务的差异；结合 **感知得分推理**。 | 12 种跨任务 VICL 场景 | 多数场景 Top‑1，跨任务能力大幅提升。 |
| 31 | **Video2Layout: Recall and Reconstruct Metric‑Grounded Cognitive Map for Spatial Reasoning** | 从视频学习 **连续坐标边界** → 构建 **度量化空间布局**；使用 **强化学习** 微调以提高真实环境泛化。 | 空间推理基准（AI2‑THOR）| 在 12 项基准上平均提升 3.24% mAP。 |
| 21 | **Clustered Error Correction with Grouped 4D Gaussian Splatting** | 两阶段：① 椭圆错误聚类 + 颜色/遮挡错误分类 → 添加纠错 splat；② **Grouped 4DGS** 改进动态物体映射一致性。 | 4DGS 动态场景（Neural 3D Video, Technicolor） | PSNR 提升 0.39 dB，动态一致性显著提升。 |
| 30 | **Pluggable Pruning with Contiguous Layer Distillation for Diffusion Transformers** | 针对 **DiT** 进行 **结构化剪枝 + 连续层蒸馏**，一次性得到多个剪枝比的模型，无需重新训练。 | 多模态 Diffusion Transformers | 参数削减 50%，客观指标下降 ≤ 3%。 |
| 42 | **Can MLLMs Read the Room? A Multimodal Benchmark for Assessing Deception in Multi‑Party Social Interactions** | 引入 **MIDA** 数据集（同步视频+文字，标注真伪），系统评估 12 种 MLLM 在社交欺骗判断上的缺陷；
