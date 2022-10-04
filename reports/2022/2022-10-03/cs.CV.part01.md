# 2022-10-03 · cs.CV · Part 1/1

> 论文数：54 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑10‑03 cs.CV 每日研究动态报告  
**共 54 篇论文**（第 1/1 部分），涵盖 **多模态感知、Transformer 与轻量化网络、数据合成与生成、少样本/跨域适应、三维姿态与几何推理、图像增强与恢复、视觉‑语言、以及面向实际应用的系统化方案** 等前沿方向。以下报告在严格遵循摘要内容的前提下，系统梳理每篇工作的核心贡献、技术要点、实验任务与数据集，并对同一方向的多篇工作进行归纳比较，指出共性、差异与亮点，最终给出值得关注的趋势与潜在研究机会。

---

## 1. 热点方向概览  

| 方向 | 关键技术/概念 | 代表性论文（编号） | 研究动机 |
|------|--------------|-------------------|----------|
| **多模态/传感器融合** | 深度+压力、RGB‑D、音视频、光谱等多源信息；统一生成框架 | 1、6、7、12、15、28、31、32 | 解决单一模态在遮挡、低光或标注稀缺等场景的局限，提升鲁棒性与泛化 |
| **轻量化与高效 Transformer** | 轻量 NAS、层级预训练、特征金字塔、混合 Conv‑Transformer、无微调加速 | 3、12、14、19、29、36、39 | 在算力受限的嵌入式/机器人平台上实现接近 SOTA 的视觉功能 |
| **数据合成与大规模仿真** | 生成式 3D 场景、单场景生成体积、自动标注流水线 | 6、44、53、54 | 降低昂贵的采集与标注成本，提高模型对真实世界的迁移能力 |
| **少样本 / 跨域适应** | 视觉参数高效迁移 (PETL)、自监督蒸馏、对抗+自训练、跨客户端风格迁移 | 13、14、21、45、47 | 在标注稀缺或隐私受限的场景（医疗、工业）保持高性能 |
| **三维姿态、结构推理与图形表示** | 图网络、强化学习生成拓扑、渲染‑对比、语义原语 | 16、25、37、41 | 从 2D/单视角图像恢复完整的 3D 拓扑或姿态，支撑机器人与 AR/VR 应用 |
| **图像增强、去噪与超分辨** | 无监督极端光照增强、噪声清洗、Diffusion 自注意力引导 | 5、4、27、39 | 提升低质量图像的可视化与后续任务（OCR、检测）的质量 |
| **视觉‑语言 & Prompt‑Tuning** | CLIP‑to‑点云、视觉软提示、Optimal‑Transport Prompt 学习 | 38、42、48、33、35 | 将大规模语言‑视觉预训练模型迁移至小样本、特定领域任务 |
| **系统/多任务感知平台** | 多任务汽车感知、跨摄像头目标检测、可解释深度跟踪、机器人感知框架 | 11、15、19、49、52 | 把单任务模型整合为统一推理管线，以适配资源受限的边缘平台 |

---

## 2. 代表性工作细分与核心贡献  

### 2.1 多模态感知与数据集

| 编号 | 题目 | 方法概述 | 任务/数据集 | 关键成果 |
|------|------|----------|------------|----------|
| **1** | *Under the Cover Infant Pose Estimation using Multimodal Data* | 建立 **SMaL** 数据集，采集婴儿模型的 **depth + pressure** 双模态，利用 **Transformer‑层级预训练** 跨模态迁移学习，实现被毯遮挡下的全身关节估计。 | 婴儿睡姿监测（医疗+家庭） | 86% 关节在 25 mm 内定位，整体均误差 16.9 mm；代码、模型公开。 |
| **6** | *WorldGen: A Large Scale Generative Simulator* | 开源 **WorldGen** 框架，可配置纹理、运动、相机、镜头等属性，自动生成 **光真实感 3D 场景** 与 **全套标注**（光流、深度等）。| 大规模合成数据源，评估深度光流 | 展示在光流基准上显著提升，可用于机器人视觉、SLAM、自动驾驶等。 |
| **7** | *rPPG-Toolbox: Deep Remote PPG Toolbox* | 完整工具箱，涵盖 **无监督/监督 rPPG** 网络、数据增强、统一评估和公开基准。| 基于摄像头的心率估计 | 为该新兴领域提供复现与基准平台，助力科研与工业落地。 |
| **12** | *Fully Transformer Network for Change Detection of Remote Sensing Images* | 采用 **全 Transformer** + **金字塔多层特征** + **Progressive Attention Module**，并加入 **多尺度边界感知监督**。| 遥感图像变化检测（4 公共基准） | 取得新 SOTA，显著提升分割完整性和边界细节。 |
| **15** | *A Multi Camera Unsupervised Domain Adaptation Pipeline for Object Detection in Cultural Sites* | 采集 **多摄像头无标签目标检测** 数据，提出 **特征+像素对齐 + 自训练** 的域适配方案。| 文化遗产现场 AR 目标检测（提供新数据集） | 超越现有方法，代码/数据集公开。 |
| **28** | *Unsupervised Multimodal Change Detection Based on Structural Relationship Graph Representation Learning* | 构建 **结构关系图**，使用 **SR‑GCAE** 学习图表示，比较 **顶点/边重构损失** 生成两张差异图并融合。| 多模态（光学、SAR 等）变化检测，5 数据集 | 在跨模态条件下实现无需配对标注的高质量检测。 |
| **31** | *DOTIE - Detecting Objects through Temporal Isolation of Events using a Spiking Architecture* | 采用 **事件相机**，基于 **时间隔离** 的 **Spiking Neural Network** 分离不同速度的事件，完成 **快速、低功耗** 目标检测。| 事件相机实时检测 | 兼容静态背景噪声，提供异步、能耗极低的检测方案。 |
| **32** | *Uncertainty‑Driven Active Vision for Implicit Scene Reconstruction* | 基于 **体素占用不确定性** 指导 **下一视角 selection**；提出 **基于体素渲染的占用网络**，兼容 2D/3D 监督。| 隐式场景重建（ABC、CO3D） | 提升视角利用率，显著降低所需视图数量。 |

> **共性**：几乎所有多模态工作均强调 **统一标注生成**（WorldGen、SMaL）或 **跨域对齐**（15、28、12），并通过 **Transformer/图网络** 跨模态学习提升鲁棒性。  
> **差异**：1 侧重 **生理姿态**，6/44 提供 **大规模数据合成**，7/31 为 **硬件感知**（摄像头/事件相机）提供软件支撑，12/28 则聚焦 **遥感/结构图** 的 **无监督** 变化检测。

---

### 2.2 轻量化与高效 Transformer 设计  

| 编号 | 题目 | 方法创新 | 目标/数据集 | 结果要点 |
|------|------|----------|------------|----------|
| **3** | *NAS‑based Recursive Stage Partial Network (RSPNet) for Light‑Weight Semantic Segmentation* | 两阶段 NAS：**cell 结构搜索** + **指数增长路径**；引入 **路径注意力** 选取融合路径；提出 **RSP**（递归阶段部分）结构。| 语义分割（Cityscapes）| 参数仅 ¼ SOTA，保持同等精度，搜索只需 2 × V100 5 天。 |
| **12** | *Fully Transformer Network*（同上） | 完全基于 **Transformer** 的 **金字塔+PAM**，多层监督边界损失。| 遥感变化检测 | 四基准新 SOTA。 |
| **14** | *Towards a Unified View on Visual Parameter‑Efficient Transfer Learning* | 系统化 **V‑PETL** 框架，分析 **前缀‑tuning**、**Adapter**、**Prompt** 在视觉任务的位置与数据规模关系；提出 **Parallel Attention (PATT)** 前缀模块。| 多任务视觉微调（Swin‑B 等）| Swin‑BAPAT 超越 AdaptFormer‑Swin，且参数更少。 |
| **19** | *Early or Late Fusion Matters: Efficient RGB‑D Fusion in Vision Transformers for 3D Object Recognition* | 对比 **early vs. late fusion** 在 **ViT** 中的实现方式，验证 **late fusion** 在 RGB‑D 3D 目标识别上更优。| Washington RGB‑D (ROD) | Top‑1 95.4%，SOTA，后续在合成‑真实迁移、终身学习中提升 >8%。 |
| **29** | *Attention Distillation: self‑supervised vision transformer students need more guidance* | **AttnDistill**：直接蒸馏 **attention map** 从教师 ViT 到学生 ViT，提升自监督学习的 k‑NN 精度。| ImageNet‑Subset / ImageNet‑1K | 超越所有自监督蒸馏基线，首次在 ViT‑T 上实现有效自监督。 |
| **36** | *Expediting Large‑Scale Vision Transformer for Dense Prediction without Fine‑tuning* | **非参数 Token Clustering / Reconstruction**，在保持空间结构的前提下 **大幅度降低 token 数**，并 **无需再训练**。| 5 大密集预测任务（检测、分割等）| 提升推理速度，显著降低 GPU 显存占用。 |
| **39** | *Dual‑former: Hybrid Self‑attention Transformer for Efficient Image Restoration* | 编码器/解码器使用 **卷积局部特征提取**，仅在 **latent 层** 采用 **Hybrid Transformer Block**（自注意力 + 通道注意力）。| 去雾、去雨、去雪等恢复任务 | 与 MAXIM 比显存下降至 4.2%+，PSNR 提升 1.91 dB（去雾），整体计算量大幅削减。 |

> **共性**：围绕 **降低计算/参数** 与 **保持或提升精度** 两大目标，借助 **NAS、轻量 Transformer、混合卷积‑自注意力** 结构实现。  
> **亮点**：3 提出 **递归阶段** 兼顾宏观与微观搜索；14 系统化 **视觉 PETL** 并创新 **并行前缀**；19 实证 **late fusion** 在 ViT 中的优势；36 展示 **无微调** 加速大模型的可行性，为嵌入式部署打开新思路。

---

### 2.3 少样本、跨域与参数高效迁移  

| 编号 | 题目 | 方法要点 | 目标/数据集 | 主要贡献 |
|------|------|----------|------------|----------|
| **13** | *Few‑Shot Segmentation via Rich Prototype Generation and Recurrent Prediction Enhancement* | **RPGM** 结合 **超像素 + K‑means** 生成多尺度原型；**RPEM** 循环式解码，实现双向信息流。| PASCAL‑5ⁱ、COCO‑20ⁱ | 在两大基准持续领先，显著提升小目标分割。 |
| **21** | *Federated Domain Generalization for Image Recognition via Cross‑Client Style Transfer* | **CCST**：跨客户端风格迁移（单图像或整体域风格）在不传输数据的前提下 **均衡源域分布**。| PACS、OfficeHome、Camelyon17 (FL) | 超越 SOTA DG 方法，且可与其他 DG 技术叠加。 |
| **45** | *A Reproducible and Realistic Evaluation of Partial Domain Adaptation Methods* | 构建统一 **BenchmarkPDA** 框架，系统评估 7 种 PDA 方法与 7 种模型选择策略。| 两真实 PDA 数据集 | 发现 **无目标标签模型选择** 会导致精度下降 30%+；仅有单一组合在两数据集均表现好。 |
| **47** | *Event‑based Temporally Dense Optical Flow Estimation with Sequential Learning* | 将 **EV‑FlowNet** 改为 **LSTM** 或 **SNN**，实现 **100 Hz** 稠密光流；SNN 只消耗 **1.5%** LSTM 能量。| DSEC 数据集 | 相比基线 10× 频率提升，误差降低 13%。 |
| **48** | *PLOT: Prompt Learning with Optimal Transport for Vision‑Language Models* | 使用 **Sinkhorn OT** 将视觉特征与多个文本 Prompt 对齐，学习 **多样化 Prompt 集**。| Few‑shot 图像分类 | 与单一 Prompt 方法相比显著提升，代码公开。 |
| **33** | *Visual Prompt Tuning for Generative Transfer Learning* | 将 **视觉 Transformer（VIT）生成模型** 通过 **可学习 Prompt** 迁移到新视觉域；提出新 Prompt 设计。| 多视觉任务基准 | 在少量样本下实现与 GAN 相比更佳的生成质量。 |
| **35** | *LPT: Long‑tailed Prompt Tuning for Image Classification* | 将 **共享 Prompt** + **分组 Prompt** 结合两阶段训练，实现长尾分类的高效微调（仅约 1.1% 参数增量）。| 多长尾基准 | 与全模型微调相当或更好，且对域迁移更稳健。 |

> **共性**：多采用 **微调少量参数**（Prompt、Adapter、Style Transfer）或 **自监督/蒸馏** 来提升 **少样本/跨域** 能力。  
> **亮点**：21 的 **跨
