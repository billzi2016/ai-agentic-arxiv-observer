# 2024-11-25 · cs.CV · Part 1/1

> 论文数：143 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑11‑25 cs.CV 日度研究动态报告**  
**总览**：本日收录 143 篇稿件，主题覆盖 **视觉‑语言（VL/LLM）Prompt 与适应、视觉大模型的视觉推理与交互、3‑D 表征与渲染、生成模型（Diffusion/GAN）多样性与控制、时序视频大模型、异常检测与安全、低功耗神经网络及硬件、以及跨模态医学/农业/遥感等垂直应用**。下面按主要热点进行归类，随后逐篇列出核心贡献、方法要点、实验对象及应用场景。

---

## 1. 热点方向概览

| 热点 | 典型论文（编号） | 关键技术 | 主要任务/应用 |
|------|-------------------|----------|----------------|
| **① Vision‑Language Prompt / Adaptation** | 1, 4, 5, 10, 15, 22, 34, 42, 45, 54, 71, 94, 115 | Style‑guided prompt、Tree‑search zoom、Class‑aware prompt、图‑结构 Octree‑Graph、CLIP‑增强、跨语言 caption 等 | 零‑shot分类、跨域泛化、视觉推理、医学报告、跨语言检索 |
| **② 多模态大模型（MLLM）视觉推理 & 交互** | 4, 22, 25, 31, 32, 36, 37, 47, 56, 73, 79, 84, 102, 119, 136 | Zoom‑Eye tree‑search、对象 token、视频‑LLM、空间‑语义图、轻量化 LLM 结合视觉 | 视频问答、场景理解、机器人导航、医学问答、跨语言评测 |
| **③ 3‑D 表征、Gaussian Splatting / NeRF 及其扩展** | 6, 7, 8, 20, 23, 30, 33, 38, 39, 40, 44, 46, 48, 58, 66, 71, 85, 89, 92, 95, 98, 108, 111, 117, 121, 122, 124, 130, 139 | 3‑DGS、Deformable Gaussian、NeRF‑style 3‑D VAE、双向视角、动态‑静态分解、场景图、Patch‑采样 | 连续视角导航、实时渲染、SLAM、动态场景重建、AR/VR、机器人感知 |
| **④ Diffusion / GAN 生成与多样性、控制** | 11, 12, 14, 18, 20, 27, 28, 45, 50, 63, 70, 72, 97, 101, 107, 116, 130, 132, 138, 141 | 目标冲突样本、PBR 材质、任务特定 Prompt、控制网、噪声优化、隐私防护、跨尺度、PAC‑Bayes | AIGC 图像、室内设计、医学影像、数据增强、隐私安全、视频编辑 |
| **⑤ 视频/时序大模型（Video‑LLM / VLM）** | 22, 25, 36, 37, 48, 49, 58, 66, 70, 73, 77, 82, 90, 96, 108, 112, 125, 128, 131, 135, 140 | 对象‑动态 token、视频‑LLM、时空投射、长视频检索、动态姿态、长时序推理 | 视频问答、长视频理解、动态动作生成、视频编辑、情感分析 |
| **⑥ 异常检测 / 安全 / 隐私** | 5, 11, 24, 31, 45, 63, 69, 81, 87, 94, 115, 138, 142 | Prompt‑驱动 MUAD、bias‑conflict 生成、稀疏 patch‑攻击、事件相机匿名化、目标‑遮挡防护 | 工业异常、模型 bias 消除、对抗样本、隐私保护 |
| **⑦ 低功耗 / 脑‑类 SNN** | 7, 62, 78, 101, 108, 119, 124, 129, 134, 135 | Spike‑approximation、Spike‑Transformer、Spike‑Masked AE、梯度‑友好 SNN 训练 | 能耗敏感视觉、神经形态硬件、实时推理 |
| **⑧ 医学/农业/遥感等垂直场景** | 13, 14, 16, 17, 30, 34, 40, 41, 53, 55, 57, 60, 64, 65, 69, 71, 85, 86, 89, 94, 99, 104, 118, 126, 128, 132, 139, 143 | 视觉‑语言医学报告、果实检测、缺陷分割、糖尿病视网膜诊断、空间转录组对齐、作物产量预测等 | 医疗影像、智慧农业、遥感监测、气象预测 |
| **⑨ 机器学习基础方法创新** | 23, 27, 31, 44, 57, 71, 77, 81, 89, 92, 106, 118, 122, 123, 133, 139, 140, 146, 150, 152 | CARE‑Transformer、Tree‑Former、Dynamic‑Static Decomposition、Patch‑Sampling、量化‑VQ、结构化剪枝 | 高效 Transformer、图形生成、模型压缩、采样加速 |

> **整体趋势**：  
> 1. **从“Prompt‑only”向“Style/Distribution‑guided Prompt”迁移**（Style‑Pro、Zoom‑Eye、ROADS），强调在保持预训练模型零样本能力的同时抑制过拟合。  
> 2. **视觉推理向“视觉‑层级”深入**：Zoom‑Eye、ZoomEye‑Tree、Zoom‑Eye、Zoom‑Eye‑Tree 将图像视作层次树结构，实现“人类式放大”。  
> 3. **3‑D Gaussian Splatting 成为**实时渲染、跨模态感知的核心框架，各类 **Deformable‑3D‑GS、Event‑Boosted‑GS、Quadric‑GS** 进一步提升几何精度和动态捕捉能力。  
> 4. **生成模型多样性评估与提升**（IRS、DiADM、CoCoNO）得到系统化思考，提示“质量 vs. 多样性”仍是关键平衡点。  
> 5. **跨语言/跨模态评测基准**（All‑Languages‑Matter、MOSABench、GEMeX）开始关注低资源语言、情感细粒度与医学解释性，推动大模型公平性与可解释性。  
> 6. **隐私/安全防护从图像扩展到视频、事件流**（CoPSAM、UVCG、AnonyNoise），显示对生成式 AI 潜在滥用的快速响应。  

---

## 2. 代表性工作与详细拆解

> 为便于阅读，已按热点分块，每篇论文均给出 **核心贡献、方法亮点、实验对象/数据集、适用场景**。所有专有名词均保留原英文。

### 2.1 Vision‑Language Prompt / Adaptation  

| 编号 | 题目 | 核心贡献 | 方法特色 | 实验/数据 |
|------|------|----------|----------|-----------|
| **1** | *Style‑Pro: Style‑Guided Prompt Learning for Generalizable Vision‑Language Models* | 提出 **Style‑Pro**，在 CLIP 上通过 **learnable style bases** 合成多样分布迁移，加入 **style diversity loss** 与 **content integrity loss**，并通过权重映射保持原 CLIP 对齐。 | 兼顾 **over‑fitting 抑制** 与 **zero‑shot 保留**，使用两阶段的 style‑to‑prompt 映射。 | 11 个下游基准（Base‑to‑New、跨数据集、Domain Generalization）。 |
| **4** | *ZoomEye: Enhancing Multimodal LLMs with Human‑Like Zooming Capabilities through Tree‑Based Image Exploration* | **Training‑free、模型无关** 的 **tree‑search** 算法，将图像层次化为 **root‑leaf** 树，每一步放大子区域供 MLLM 重新推理。 | 通过 **视觉层级搜索** 替代仅文本组合的推理，显著提升 HR‑Bench 上 InternVL2.5‑8B（+15%+）。 | 高分辨率基准（HR‑Bench）以及多个 MLLM（InternVL2.5‑8B、3‑8B）实验。 |
| **5** | *ROADS: Robust Prompt‑driven Multi‑Class Anomaly Detection under Domain Shift* | **ROADS** 通过 **层次类‑感知 prompt** 将类别信息注入检测头，加入 **domain adapter** 学习 domain‑invariant 表征。 | 解决 **MUAD** 中类间干扰与域漂移问题。 | MVTec‑AD、VISA 数据集；在异常检测 & 定位上均领先 SOTA。 |
| **15** | *ENCLIP: Ensembling and Clustering‑Based Contrastive Language‑Image Pretraining for Fashion Multimodal Search* | 多实例 **CLIP** 集成 + **聚类** 对齐，专为 **fashion** 低质量、少数据场景设计。 | 通过 **模型集成+聚类** 消除噪声，提升检索鲁棒性。 | 时尚检索数据（未公开）实验显示显著提升。 |
| **34** | *Learn from Foundation Model: Fruit Detection Model without Manual Annotation* | 两阶段 **Segmentation‑Description‑Matching (SDM)**：使用 **SAM2** 分割 + **OpenCLIP** 零‑shot分类，实现无需标注的水果检测。随后 **SDM‑D** 进行知识蒸馏得到轻量部署模型。 | 完全无人工标注，兼顾 **检测、分割、实例分割**。 | 新建 **MegaFruits** 数据集 25k+ 图像；在所有任务上接近全标注模型。 |
| **42** | *Open‑Vocabulary Octree‑Graph for 3D Scene Understanding* | 将 **Octree‑Graph** 作为 3‑D 场景的 **自适应 octree** 节点，存储语义与占据信息；通过 **CGSM** 与 **IFA** 构造实例。 | 兼顾 **open‑vocabulary** 与 **稀疏占据**，便于路径规划与文字检索。 | 多个公开 3‑D 数据集（如 ScanNet）评测，展示显著提升。 |
| **54** | *CapHDR2IR: Caption‑Driven Transfer from Visible Light to Infrared Domain* | 使用 **HDR 图像 + Dense Caption** 作为输入的 **Vision‑Language Model**，实现高质量 **可见光 → 红外** 合成。 | 引入 **高动态范围** 与 **语义 caption** 双重约束，缓解伪‑热交叉伪影。 | HDRT 数据集，广泛超越传统 IR‑translation 方法。 |
| **115** | *CLIPS: An Enhanced CLIP Framework for Learning with Synthetic Captions* | 两个创新：① **Partial synthetic caption** 输入（短句表现更好）② **Autoregressive captioner** 在图像‑文本对上学习完整 caption。 | 通过 **自回归重写** 利用大语言模型合成的长 caption，提升 CLIP 零样本检索。 | MS‑COCO、Flickr30K 零样本检索显著提升并提升 LLaVA 的跨模态能力。 |

### 2.2 多模态大模型（MLLM）视觉推理与交互  

| 编号 | 题目 | 贡献概述 | 方法关键点 | 实验对象 |
|------|------|----------|-----------|----------|
| **22** | *VideoOrion: Tokenizing Object Dynamics in Videos* | 将 **detect‑segment‑track** 的对象动态抽象为 **object tokens**，供 Video‑LLM 消化。 | 1️⃣ 高效对象提取 2️⃣ 语义离散化 3️⃣ 支持视频‑referring 任务。 | 视频问答、视频‑referring 基准；显著超越下采样或特征聚合方法。 |
| **31** | *Event‑boosted Deformable 3D Gaussians for Dynamic Scene Reconstruction* | 引入 **event camera** 高帧率信息，与 **Deformable 3D‑GS** 共同提升动态场景重建。 | 1️⃣ **GS‑Threshold Joint Modeling** 2️⃣ **Dynamic‑Static Decomposition** 3️⃣ 首个 event‑inclusive 4D 基准。 | 合成 + 实际事件摄像头数据集；SOTA 重建误差。 |
| **36** | *VIRES: Video Instance Repainting via Sketch and Text Guided Generation* | 通过 **Sequential ControlNet** 与 **sketch attention** 让视频实例在 **草图+文本** 引导下完成重绘、替换等操作。 | 融合 **Sketch‑aware Encoder** 与 **Diffusion‑Transformer**，实现时空一致性。 | 人体对象检测数据集（VireSet），在编辑质量、时序一致性上领先。 |
| **37** | *SAVEn‑Vid: Synergistic Audio‑Visual Integration for Enhanced Understanding in Long Video Context* | 首个 **长时音视频 LLM** 数据集（58k 指令），提出 **AV‑LLM**（SAVEnVideo）并设计 **AVBench**。 | 将 **音频** 信息显式嵌入 LLM，提升长视频情感、事件理解。 | 与 Video‑MME、Music‑AVQA 对标，7B 参数下刷新 SOTA。 |
| **62** | *TopV‑Nav: Unlocking the Top‑View Spatial Reasoning Potential of MLLM for Zero‑shot Object Navigation* | 用 **top‑view map** 而非文字描述进行空间推理，配 **Adaptive Visual Prompt Generation (AVPG)**、**Dynamic Map Scaling (DMS)**、**Potential Target Driven (PTD)**。 | 让 MLLM 直接利用 **空间拓扑**，实现 ZSON 任务显著提升。 | MP3D、HM3D 标准导航基准。 |
| **73** | *All Languages Matter: Evaluating LMMs on Culturally Diverse 100 Languages* | 建立 **ALM‑bench**，覆盖 100 语言、13 文化维度，用 **多样化题型** 系统评估 LMM。 | 首套大规模多语言 LMM 基准，凸显低资源语言的瓶颈。 | 多种开源/闭源 LMM（如 GPT‑4V、LLaVA）实验，普遍表现欠佳。 |
| **84** | *Diffusion Features for Zero‑Shot 6DoF Object Pose Estimation* | 将 **Latent Diffusion Model (LDM)** 特征用于 6DoF 目标姿态的 **零样本** 估计，构建 **template‑based 多阶段** 流程。 | 对比 ViT 自监督特征，LDM 能提升平均召回 27%。 | 三个标准 6DoF 数据集（如 LINEMOD、YCB‑V）。 |
| **119** | *ReflectiVA: Augmenting Multimodal LLMs with Self‑Reflective Tokens for Knowledge‑based VQA* | 引入 **Reflective Token** 自动判断是否需要外部知识检索并融合检索结果。 | 两阶段两模型训练，兼顾 **外部知识** 与 **流畅生成**。 | 知识型 VQA 基准，显著超越 LLaVA、MiniGPT‑4。 |
| **136** | *Unlocking the Potential of LVLM via Enriched Visual Knowledge* | 通过 **Entity‑Enhanced Cognitive Alignment (EECA)** 将 **多粒度视觉实体** 与 LLM 认知框架对齐
