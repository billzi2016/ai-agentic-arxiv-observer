# 2022-11-30 · cs.CV · Part 1/1

> 论文数：66 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑11‑30 计算机视觉（cs.CV）研究动态报告  

**数据来源**：当天 arXiv cs.CV 栏目共 66 篇论文（标题+摘要），报告全部基于原文摘要撰写，未加入任何推断或外部信息。  

---

## 一、热点方向概览  

| 热点方向 | 涉及篇数 | 主要技术关键词 | 代表性论文 |
|----------|----------|----------------|------------|
| **3D 生成与神经场** | 9 | Triplane diffusion、NeRF‑GAN inversion、SinGRAF、Dr.3D、GeoUDF、3D Neural Field Generation、NeRFInvertor、NOPE‑SAC、DiffPose | 3D Neural Field Generation using Triplane Diffusion (7)；Dr.3D (25)；SinGRAF (57) |
| **Vision‑Language / 零样本跨模态** | 5 | CLIP、zero‑shot VLN、跨模态检索、场景素描、Prompt‑guided图像合成 | CLIP‑Nav (3)；CLIPascene (56)；Improving Cross‑Modal Retrieval with Set of Diverse Embeddings (15) |
| **轻量/高效 Transformer 与注意力结构** | 7 | Pattern Attention Transformer、Global Pixel Access、局部自注意力、Token‑aware、Hierarchical Pixel Integration | Pattern Attention Transformer with Doughnut Kernel (39)；From Coarse to Fine: Hierarchical Pixel Integration for Lightweight Image Super‑Resolution (18)；Attention‑Based Depth Distillation (20) |
| **半监督 / 弱监督学习** | 6 | Pseudo‑label、Conservative‑Progressive、Split‑PU、Neighbour Consistency、双分支网络、伪标签细化 | Conservative‑Progressive Collaborative Learning for Semi‑supervised Semantic Segmentation (9)；Split‑PU (14)；Neighbour Consistency Guided Pseudo‑Label Refinement (30) |
| **域适配 / OOD 检测** | 5 | Human‑centric OOD、BEVUDA、Multi‑space Alignment、Domain‑aware Teacher、跨域 BEV | Rethinking Out‑of‑Distribution Detection From a Human‑Centric Perspective (19)；BEVUDA (49) |
| **点云 / 3D 重建** | 5 | 点云感知质量、几何引导 UDF、法线估计、稀疏视图平面重建、点云评分 | Progressive Knowledge Transfer Based on Human Visual Perception Mechanism for Perceptual Quality Assessment of Point Clouds (2)；GeoUDF (16)；NeAF (31) |
| **图像恢复 / 超分辨率** | 4 | Fourier‑Residual GAN、轻量 SR、Diffusion‑based SR、Fast‑Fourier 结构 | FREDSR (7)；From Coarse to Fine … (18)；High‑Fidelity Guided Image Synthesis with Latent Diffusion Models (46) |
| **可解释性、鲁棒性、对抗** | 5 | Universal Perturbation for Interpretation、Adversarial MIL、梯度攻击、Plateau‑free 渲染、极端图像变换 | Interpretation of Neural Networks is Susceptible to Universal Adversarial Perturbations (65)；Extreme Image Transformations Affect Humans and Machines Differently (66) |
| **其它新颖任务** | 13 | 文档阴影去除、场景图绘制交互、医学 OCT 分类、正负样本学习、自动化布局估计、rPPG、连续手语识别、自动文本逆转 etc. | ShaDocNet (5)；SGDraw (8)；ClaRet (13)；Layout‑aware Dreamer for Embodied Referring Expression Grounding (62) 等 |

> **总体趋势**：2022‑11‑30 当天的论文集中，**3D 生成与神经场**和**Vision‑Language 零样本跨模态**是最活跃的两个方向；与此同时，大量工作聚焦在**提升模型效率**（轻量化 Transformer、参数极简 GAN）以及**降低标注成本**（半监督、Weak‑Supervision、Active Learning）。从方法上看，**生成‑判别混合、跨模态对齐、注意力结构再设计**是创新热点。

---

## 二、细分方向深度汇总  

### 2.1 3D 生成、神经场与几何表示  

| 论文 | 核心贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|-----------|
| **Iterative Scene Graph Generation with Generative Transformers** (1) | 首次使用生成式 Transformer 直接采样场景图结构，再做谓词分类，实现 **低推理开销** 的 SGG。 | 两阶段 Transformer：① 结构采样，② 边缘谓词分类。 | 在 Visual Genome 上取得 **mR@100 = 20.7%**，超越 SOTA。 |
| **3D Neural Field Generation using Triplane Diffusion** (6) | 将 3D **triplane** 特征视为 2D 平面，直接在这些特征上训练 2D diffusion，完成 **高质量、多样化** 3D 神经场生成。 | 预处理：把 ShapeNet 网格转为连续占用场，拆解为三组轴对齐平面；对 diffusion 模型做轻微改动使其易学习。 | 在 ShapeNet 多类别上达到 **SOTA**。 |
| **FREDSR: Fourier Residual Efficient Diffusive GAN for Single Image Super Resolution** (7) | 仅 **37k 参数** 的 GAN，结合 **FFT、残差预测、diffusive 判别器**，在 UHDSR4K 数据集上实现 3× 超分 **显著** 提升。 | 极端参数效率（相对其他 GAN），专注单一数据集，牺牲跨数据集泛化。 | 3× 超分辨率 (360p→1080p) 实验。 |
| **Dr.3D: Adapting 3D GANs to Artistic Drawings** (25) | 将已有 3D GAN（主要用于真实人像）迁移至 **艺术素描**，克服 **几何歧义**。三大组件：变形感知 3D 合成网络、姿态‑图像交替适应、几何先验。 | 支持多视角一致的语义编辑。 | 在艺术素描数据集上成功保持 3D 一致性。 |
| **NOPE‑SAC: Neural One‑Plane RANSAC for Sparse‑View Planar 3D Reconstruction** (26) | 用 **单平面** 3D 位置假设学习相机姿态，**仅需要少量平面对应** 即可在稀疏视图下得到稳健估计。 | 基于 siamese 平面检测网络 → MLP 生成单平面位姿假设 → RANSAC 重加权。 | 在 MatterPort3D、ScanNet 上创下 **SOTA**。 |
| **GeoUDF: Surface Reconstruction from 3D Point Clouds via Geometry‑guided Distance Representation** (16) | 通过 **几何引导的 UDF** 表示，利用邻近点的切平面距离进行**仿射加权**，同时学习二次多项式建模局部几何，提供 **法线、上采样**。 | 设计自定义的 edge‑based marching‑cube 用于网格提取。 | 在多项基准上显著提升重建精度与效率。 |
| **NeRFInvertor: High Fidelity NeRF‑GAN Inversion for Single‑shot Real Image Animation** (55) | 通过 **单张真实图像** 优化 NeRF‑GAN 的潜在代码，使用 2D 视觉损失 + **3D 区域正则**（邻域采样）消除几何/视觉伪影。 | 兼容多种 NeRF‑GAN 架构。 | 在真实人脸动画任务上取得高保真、3D 连贯结果。 |
| **SinGRAF: Learning a 3D Generative Radiance Field for a Single Scene** (57) | 只用 **少量同一场景图像** 训练 3D‑aware GAN，采用 **渐进尺度 patch 判别**，生成同一场景的多样化 3D 布局。 | 与同类少样本 3D 生成方法相比，质量·多样性均显著提升。 | 在单场景数据上验证效果。 |
| **DiffPose: Toward More Reliable 3D Pose Estimation** (36) | 将 **3D 人体姿态估计** 视作 **逆扩散过程**，引入姿态特定不确定性分布、GMM 前向扩散、条件逆扩散。 | 在 Human3.6M、MPI‑INF‑3DHP 上显著领先。 | 生成更可靠的 3D 姿态。 |

**共性与亮点**  
- **生成式模型 + 3D 结构约束**：多数工作通过对 **几何先验**（平面、切平面、对称等）进行显式建模，使得纯生成模型在真实 3D 场景中保持一致性。  
- **从 2D 到 3D 的桥接**：Triplane diffusion、UDF、NeRF‑GAN inversion 等方法把 **2D 表征**（如 diffusion、GAN）映射到 **三维空间**，有效降低 3D 生成的计算成本。  
- **参数极简化**：FREDSR 只用 37k 参数实现单图像 3× 超分，展示了 **高效 GAN** 的潜在商业价值。  

### 2.2 Vision‑Language 与零样本跨模态  

| 论文 | 核心贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|-----------|
| **CLIP‑Nav: Using CLIP for Zero‑Shot Vision‑and‑Language Navigation** (3) | 首次直接使用 **CLIP** 完成 **零样本 VLN**，仅凭自然语言指代对象，无任何微调。 | 通过 CLIP 计算 **视觉‑语言相似度** 来做逐步导航决策；在 REVERIE 的粗粒度指令跟随任务上 SR、SPL 均超越监督基线。 | 对比 SOTA 完全监督方法，**相对成功率提升**（RCS）更稳。 |
| **Improving Cross‑Modal Retrieval with Set of Diverse Embeddings** (15) | 提出 **smooth‑Chamfer similarity** 与 **slot‑attention** 驱动的 **集合嵌入**，捕捉图像/文本多样语义。 | 通过集合间相似度函数克服单向嵌入的歧义；在 COCO、Flickr30K 上 **显著** 超越已有方法（包括更大计算量的对手）。 |
| **CLIPascene: Scene Sketching with Different Types and Levels of Abstraction** (56) | 将 **场景图像 → 多层抽象草图** 的生成拆分为 **两阶 MLP**：① 生成笔画位置，② 逐步剔除笔画保持语义。 | 支持 **细节保真度** 与 **简化程度** 双轴控制，适用于复杂背景与主体。 |
| **ObjCAViT: Improving Monocular Depth Estimation Using Natural Language Models And Image‑Object Cross‑Attention** (54) | 引入 **ObjCAViT** 模块，从大语言模型抽取 **世界知识**，并在 transformer 中实现 **图像‑对象跨注意力**（显式使用对象大小与关系）。 | 在 NYUv2、KITTI 上取得 **竞争性** 结果， Ablation 表明语言+跨注意力显著提升。 |
| **Multiresolution Textual Inversion** (48) | 让 **Textual Inversion** 学习 **分辨率层级的伪词**，能够在同一概念下生成 **细节‑粗略** 两种图像；通过伪词权重 (0~1) 控制细节层级。 | 可组合多分辨率伪词，实现细节层级的混合生成。 | 开源代码，展示在多个生成模型上的灵活性。 |

**共性**  
- **大规模预训练模型的“零样本”迁移**：CLIP‑Nav 直接利用 CLIP 的对齐能力，展示了 **语义 grounding** 可以不依赖专门数据集。  
- **集合／多样化嵌入**：针对跨模态检索的歧义问题，smooth‑Chamfer 与集合预测提供了更细致的语义划分。  
- **抽象控制**：CLIPascene 与 Multires Textual Inversion 把 **抽象度**（细节‑简化）硬编码为可调参数，拓展了用户交互的可能。  

### 2.3 轻量 / 高效 Transformer 与注意力结构  

| 论文 | 核心贡献 | 方法亮点 | 实验结果 |
|------|----------|----------|----------|
| **Pattern Attention Transformer with Doughnut Kernel** (39) | 引入 **doughnut kernel**：将传统方形 patch 改为 **感受野分为 sensor 与 updating 区**，提升 self‑attention 效率；结构采用 **正八边形** 形状。 | 在 ImageNet‑1K 上 **吞吐量 +10%**，Top‑1 精度 **+0.8%** 超 Swin。 |
| **From Coarse to Fine: Hierarchical Pixel Integration for Lightweight Image Super‑Resolution** (18) | 基于 **Local Attribution Map (LAM)** 设计两层注意力： **Global Pixel Access (GPA)**（跨‑patch） + **Intra‑Patch Self‑Attention (IPSA)**（局部），再配 **3×3 卷积** + **Cascaded Patch Division**。 | 在轻量 SR 基准上显著领先；代码已公开。 |
| **Attention‑Based Depth Distillation with 3D‑Aware Positional Encoding for Monocular 3D Object Detection** (20) | 设计 **3D‑aware self‑attention** 与 **target‑aware cross‑attention**，在 **teacher‑student** 框架中使用 **ground‑truth depth** 作为 teacher 输入，避免 domain gap。 | 在 KITTI 上 **无额外推理成本**，实现 SOTA。 |
| **Pattern Attention Transformer with Doughnut Kernel**
