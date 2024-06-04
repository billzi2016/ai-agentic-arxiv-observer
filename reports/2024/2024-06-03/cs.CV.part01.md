# 2024-06-03 · cs.CV · Part 1/1

> 论文数：101 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑06‑03 cs.CV 每日研究动态报告**  
（共 101 篇论文）  

> 本报告遵循“**严格依据摘要**”，未出现的内容不做推断。所有模型、数据集、方法名称均保留原英文，便于检索。报告分为 **热点方向、代表性工作、创新方法、趋势与展望、全部论文摘要** 五大板块，兼顾专业深度与科普可读性。

---

## 1️⃣ 本日热点研究方向（多主题并行）

| 方向 | 关键关键词 | 代表性论文（编号） |
|------|------------|-------------------|
| **自监督 / 对比学习在医学影像中的定制化** | Dimensionality Driven Augmentation (DDA)、Pseudo‑3D Transformation、Cross‑dimensional SSL | 1、7 |
| **视频生成与帧率提升** | Diffusion‑based video generation、ZeroSmooth、Self‑cascaded diffusion、Training‑free interpolation | 2 |
| **多模态显著目标检测（RGB‑T / RGB‑D）** | Alignment‑free RGBT SOD、SACNet、UVT2000、Adaptive Fusion Bank | 3、33 |
| **弱监督音视视频解析** | Segment‑wise pseudo‑labeling、CLIP/CLAP‑guided标签、LLP 数据集 | 4 |
| **视觉里程计 / SLAM 的自监督初始化** | Geometry‑guided priors、DROID‑SLAM、深度估计冻结模型 | 5 |
| **自动驾驶感知鲁棒性（车道线、场景分割等）** | 环境幻觉 (Illusion) 数据集 LanEvil、Attention Area Mixing (AAM) | 6 |
| **大模型在视觉‑语言、跨模态和高分辨率推理** | Dragonfly、MiniGPT‑Reverse‑Design、Uni‑ISP、ATTIQA、UniQA、VIP、SceneTextGen、Delta‑DiT、ED‑SAM | 11‑14、22‑24、32‑35 |
| **在线学习 / 边缘微调提升大模型分割** | Auxiliary Online Learning (AuxOL)、Segment Anything Model (SAM) 的在线微调 | 9 |
| **生成式编辑、编辑一致性、逆向设计** | ParallelEdits、pOps、DiffUHaul、Diffusion‑Prior‑based操作 | 12、47、86 |
| **数据蒸馏 / 数据压缩** | DANCE、BACON、Dataset condensation、Data‑free diffusion distillation | 24、31、79 |
| **新型 3D 表示与新视图合成** | Gaussian Splatting、Self‑calibrating 4D NVS、Tetrahedron Splatting、Mesh‑adsorbed Gaussian Splatting (MaGS) | 20、80、85 |
| **交互式与多轮生成** | AutoStudio、L‑MAGIC、VIP、UniAnimate | 60、97、38 |
| **异常检测、合成异常、合成肿瘤** | AnomalyAnything、FreeTumor、Synthetic data for myocardium deformation | 29、44、19 |
| **强化学习 / 任务图学习 (egocentric)** | Differentiable Task Graph Learning、Object‑aware egocentric OAD | 72、30 |
| **模型鲁棒性 / OOD 检测** | Outlier Label Exposure (OLE)、Zero‑Shot OOD、Robustness‑enhancing augmentations | 37、75、63 |
| **大模型安全与偏见 (logo、spurious correlation)** | SLANT、SLANT‑Toolkit | 66 |
| **多视角、跨域、跨模态适应** | Cross‑view Geometric Constraint、EAGLE、CYCLO、Uni‑QA、Multi‑Perspective LIP | 64、62、17、25、69 |
| **其他**：高效 Transformer（Softmax‑Free、Mamba）、低光增强、运动合成、姿态恢复、手部网格、点云建筑、医学超分辨率、遥感、森林高度估计等（详见 5. 全部摘要）。

> **整体趋势**：  
> 1. **自监督与对比学习继续渗透医学影像**——通过对数据增广、维度转换、伪标签等技术实现跨域、跨维度的知识迁移。  
> 2. **视频生成的帧率与时长突破**——训练‑free 的插帧/自级联技术让生成数十帧甚至分钟级视频成为可能。  
> 3. **大模型在高分辨率细粒度视觉‑语言任务上实现突破**（Dragonfly、Uni‑ISP、UniQA 等），并通过 **多模态融合、注意力池化、轻量化模块** 缓解计算瓶颈。  
> 4. **鲁棒性评估与防御成为热点**——从车道线幻觉、环境噪声、异常合成、logo 偏见到 OOD 检测，研究者在构建更安全、更可靠的视觉系统。  
> 5. **在线学习/测试时微调 与 大模型交互**（AuxOL、AutoStudio、ParallelEdits）展示了 **“大模型 + 小专用模型”** 的新范式。  

---

## 2️⃣ 代表性工作详解（按方向归类）

### 2.1 自监督与对比学习在医学图像的专属增广

| 编号 | 论文 | 核心贡献 | 方法亮点 | 任务 & 数据 |
|------|------|----------|----------|-------------|
| **1** | **DDA: Dimensionality Driven Augmentation Search for Contrastive Learning in Laparoscopic Surgery** | 自动搜索对比学习的增广策略，使用 **深层特征的局部维度** 作为代理目标，差分搜索增广集合。 | ① 维度感知的增广搜索框架；② 在 LAP（腹腔镜）图像分类 & 分割任务上显著提升；③ 揭示 **hue** 等自然图像增广在医疗场景不适用。 | 3 项腹腔镜手术数据集（分类 & 分割）。 |
| **7** | **Cross‑Dimensional Medical Self‑Supervised Representation Learning Based on a Pseudo‑3D Transformation (CDSSL‑P3D)** | 将 **2D 与 3D 医学图像** 统一到伪‑3D 表示，利用 **im2col** 将 2D 转为 3D‑compatible 列向量，实现跨维度 SSL。 | ① 伪‑3D 转换实现 2D→3D 对齐；② 同时预训练 13 项下游任务（2D/3D 分类 & 分割），优于现有 SSL。 | 多种医学影像（CT、MRI、X‑ray 等）。 |

> **科普说明**：自监督学习通过让模型自己生成监督信号，避免昂贵的人工标注。这里的创新在于“让模型自己找出最有效的图像增强方式”，并实现 2D/3D 数据的统一学习，等于让模型在看平面切片的同时也能理解体积结构。

### 2.2 视频生成与高帧率/长时序

| 编号 | 论文 | 核心贡献 | 方法亮点 | 任务 & 数据 |
|------|------|----------|----------|-------------|
| **2** | **ZeroSmooth: Training‑free Diffuser Adaptation for High Frame Rate Video Generation** | **训练‑free** 视频帧率提升，设计 **hidden‑state correction modules** 将原始帧模型自级联为高帧率模型。 | ① 在特征空间发现非线性，构建自级联结构；② 与多种基准视频扩散模型兼容；③ 与专门训练的帧率提升模型相媲美。 | 常用视频扩散模型（如 Stable Video Diffusion），多种视频数据集。 |
| **38** | **UniAnimate: Taming Unified Video Diffusion Models for Consistent Human Image Animation** | 长时长（>1 min）的人体动画，使用 **统一噪声输入** 与 **状态空间模型** 替代沉重的 Temporal Transformer。 | ① 统一视频扩散 + 参考姿态引导；② 支持随时帧条件；③ 运行效率提升。 | 人体姿态驱动的动画，定量和定性均优于 SOTA。 |
| **55** | **Unleashing Generalization of End‑to‑End Autonomous Driving with Controllable Long Video Generation** | 生成 **40 帧** 长视频（5×于 SOTA），通过 **多视角共享噪声** 与 **特征对齐模块** 保证时空一致性，并利用 **失败案例驱动采样** 提升规划模型。 | ① 长时序生成 + 规划提升 (+25%);② 兼顾感知、预测、规划三个层级。 | 自动驾驶仿真场景（CARLA），提高端到端规划鲁棒性。 |

> **科普**：传统视频扩散模型只能一次生成少量帧，因为每帧都要反复推理，算力吃紧。ZeroSmooth 用 **插帧‑无训练** 的方式把原始低帧视频补满；UniAnimate 和 Delphi（55）则实现 **长视频** 的统一生成，能让自动驾驶系统在“虚拟世界”里训练更真实的长时序数据。

### 2.3 对齐‑自由的 RGBT/ RGB‑D 显著目标检测

| 编号 | 论文 | 核心贡献 | 方法亮点 | 数据集 |
|------|------|----------|----------|--------|
| **3** | **Alignment‑Free RGBT Salient Object Detection** | 首次在 **未对齐的 RGB‑Thermal 对** 上做 SOD，提出 **Semantics‑guided Asymmetric Correlation Network (SACNet)**。 | ① 语义引导的**不对称相关模块**捕捉跨模态对应；② **关联特征采样** 根据 RGB 采样热特征；③ 新建 **UVT2000**（2000 对未对齐图像）。 | UVT2000 + 公开对齐 RGBT 数据。 |
| **33** | **Learning Adaptive Fusion Bank for Multi‑modal Salient Object Detection** | 设计 **自适应融合库（Adaptive Fusion Bank）**，包含 5 种针对中心偏差、尺度变化、图像混乱、低光、深/热交叉的融合方案。 | ① 可扩展的融合库；② **自适应集成模块** 自动选择最合适的融合方案；③ 兼容层级特征。 | 3 套 RGBT + 7 套 RGB‑D 数据集。 |

> **科普**：在实际监控、夜视等场景里，可见光摄像头和热像仪往往 **位置不匹配**。SACNet 通过 “语义注意力” 找到两幅图像中对应的显著区域，而 Adaptive Fusion Bank 则像一个 “调味师”，根据不同的拍摄难点挑选合适的融合方法。

### 2.4 弱监督音视视频解析（Audio‑Visual Video Parsing）

| 编号 | 论文 | 核心贡献 | 方法亮点 | 数据 |
|------|------|----------|----------|------|
| **4** | **Advancing Weakly‑Supervised Audio‑Visual Video Parsing via Segment‑wise Pseudo Labeling** | 利用 **CLIP (视觉)** 与 **CLAP (音频)** 大模型在 **segment‑level** 生成伪标签，推动标签从 **视频级** 到 **片段级** 的迁移。 | ① 结合类别丰富性 & 片段丰富性损失；② 前向损失异常大时进行 **标签去噪**（翻转标签）。 | LLP 数据集，涵盖 Audio, Visual, Audio‑Visual 事件。 |

> **科普**：传统弱监督只能知道 “这段视频里出现了狗叫”，但不知道 **何时何地**。本工作通过强大的跨模态模型（CLIP/CLAP）把每一小段（segment）标记上具体的声音或画面，使得时间定位更精确。

### 2.5 单目视觉里程计的几何先验

| 编号 | 论文 | 核心贡献 | 方法亮点 | 数据 |
|------|------|----------|----------|------|
| **5** | **Self‑Supervised Geometry‑Guided Initialization for Robust Monocular Visual Odometry** | 用 **冻结的大规模单目深度估计器** 生成 **几何先验** 作为 DROID‑SLAM 中 **稠密束束优化** 的初始化，提高大运动和动态场景下的稳健性。 | ① 不需微调 SLAM 主干；② 两个公开基准（KITTI, DDAD）显著提升。 | KITTI Odometry、DDAD（多样化户外） |

> **科普**：视觉里程计是机器人/自动驾驶中定位的核心。传统纯学习方法需要大量标注数据，且在快速运动或动态场景下容易失效。该工作把 **预训练深度模型** 的输出当作“先验”，帮助图像匹配过程更快收敛。

### 2.6 自动驾驶感知鲁棒性（Lane Detection, Semantic Segmentation）

| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验 |
|------|------|----------|----------|------|
| **6** | **LanEvil: Benchmarking the Robustness of Lane Detection to Environmental Illusions** | 首个 **环境幻觉**（shadow、reflection、tire‑mark 等）专用基准 **LanEvil**（94 3D 场景、90 k 张图），揭示现有 LD 方法在幻觉下 **平均 -10.70% F1** 消耗。 | ① 设计 **Attention Area Mixing (AAM)** 通过硬样本提升鲁棒性（+3.76%）。② 对 **OpenPilot / Apollo** 进行安全评估。 | 多种主流 LD 方法、商业系统。 |
| **63** | **Adaptive Sensitivity Analysis for Robust Augmentation against Natural Corruptions in Image Segmentation** | 提出 **自适应灵敏度导向的数据增广**，在 **10×** 更快的感受度分析下实现 **实时** 增广策略，提升分割在自然腐蚀下的鲁棒性。 | ① 计算量降低 200×；② 与现有 SOTA 增广方法对比有显著提升。 | 多种室内/室外分割数据集。 |
| **64** | **EAGLE: Efficient Adaptive Geometry‑based Learning in Cross‑view Understanding** | 为 **跨视角** 语义分割提供 **几何结构约束** 与 **视角条件提示**，在无配对数据上实现 **SOTA** 跨视角适配。 | ① 交叉视角几何约束；② 基于 **Geodesic Flow** 的相关度度量；③ 视角条件提示提升开放词汇分割。 | 多视角语义分割基准。 |

> **科普**：真实道路上常出现 “影子遮挡” 或 “道路痕迹” 影响车道线检测，LanEvil 用真实的 3D 场景合成这些幻觉并评估模型弱点。EAGLE 则关注 **摄像机换位**（如 车头摄像头 vs 侧视镜）时的分割一致性。

### 2.7 大模型在高分辨率细粒度视觉‑语言任务的突破

| 编号 | 论文 | 核心贡献 | 方法亮点 | 任务 |
|------|------|----------|----------|------|
| **11** | **Dragonfly: Multi‑Resolution Zoom‑In Encoding Enhances Vision‑Language Models** | 通过 **Zoom‑In 编码**（大量子裁剪 + 平均池化）捕获细粒度对象、图表、文字，显著提升 **TextVQA、ChartQA、Path‑VQA** 等。 | ① 大量 sub‑crops，令 ViT 能看到 “放大镜”视角；② 简单 mean‑pool 代替复杂 token‑合并。 | 10+ 通用&医学 V‑L 基准（ScienceQA, AI2D, SLAKE 等）。 |
| **35** | **Uni‑ISP: Toward Unifying the Learning of ISPs from Multiple Mobile Cameras** | 用 **device‑aware embedding** 同
