# 2023-09-28 · cs.CV · Part 1/1

> 论文数：86 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑09‑28 cs.CV 每日研究动态报告  

**总计 86 篇论文**  
本报告在严格遵循摘要原文的基础上，对同一研究方向的论文进行聚类、共性归纳，并逐篇阐述其核心贡献、技术细节、实验验证以及可能的应用场景。报告旨在帮助专业研究者快速把握本日热点，也让对计算机视觉不甚熟悉的读者能够理解关键技术背后的思路。

---  

## Ⅰ 热点研究方向概览  

| 序号 | 方向 | 涉及论文（≈） | 关键技术关键词 |
|------|------|----------------|----------------|
| 1 | **Vision Transformer（ViT）与其变种** | 1, 50, 53, 71, 72, 77, 81 | Channel ViT、Register Tokens、Mask4Former、Superpixel Transformer、跨模态自监督、轻量化ViT |
| 2 | **多模态对齐 / 跨模态检索** | 8, 10, 17, 31, 39, 56, 65, 66, 67, 68 | Context‑I2W、Align‑CMSS、VDC、FLIP、MetaCLIP、ELIP、XVO |
| 3 | **NeRF、3D 生成与新型 3D 表示** | 2, 28, 49, 57, 78, 47 | 3D‑GAN NeRF / SDF、Flow‑GAN NeRF、Gaussian Splatting、DreamGaussian、Volumetric Face Prior、MatrixCity |
| 4 | **三维感知（LiDAR / Radar / BEV）** | 6, 12, 35, 80 | Mask4Former、BEVHeight++、Radar Instance Transformer、LEF |
| 5 | **语义 / 实例分割、深度补全与域适应** | 4, 9, 15, 23, 24, 32, 36, 41, 43, 48, 60, 81, 84 | Open‑Compound DA、Active‑Learning InstSeg、Gated‑Cross‑Attention Depth, GOLO, HIC‑YOLOv5, SA2‑Net, Superpixel Transformer |
| 6 | **图像增强、低光、去雾、去噪** | 5, 40, 62, 70, 75 | JCRNet、MRFNLN、RealFill、STIR、Uncertainty‑guided Refinement |
| 7 | **鲁棒性与对抗防御** | 15, 33, 34, 44, 45, 55, 69 | Parameter‑Saving Adversarial Training、AutoCLIP、Distilled‑ODE Solvers、Latent‑Noise Segmentation、HOI4ABOT、Equivariance regularization |
| 8 | **长尾 / 类别不平衡** | 7, 41, 46, 52, 58, 59, 64, 71, 79 | Dual‑Branch LTR、Ensemble Parking、MotionLM、KV Inversion、Weapon Detection、In‑Context Segmentation、Decaf、Photonic Accelerators、Stochastic Digital Twin |
| 9 | **新数据集/基准** | 14, 20, 30, 42, 46, 68, 73, 74, 82, 85 | DiffGAN‑F2S、FORB、SciSp、BalanceCC、Waymo Open Motion, XVO, Socio‑Economic From‑Aerial, SatDM, Plug‑and‑Play Contraction, Stone‑Handling |
| 10 | **高效训练 / 采样加速** | 34, 63, 70, 73, 84 | Distilled‑ODE、单机大视频模型、RealFill‑Reference,  |

> **注**：同一篇论文可能跨多个方向；表中仅列出最具代表性的归属。

下面分主题展开，先概括该方向的共性进展，再逐篇详细说明。

---  

## Ⅱ Vision Transformer 体系的持续演进  

### 1. 方向共性与技术趋势  
- **局部‑全局信息融合**：从 1（ChannelViT）中对每个通道独立建块、再加**Channel Embedding**；到 50（Vision Transformers Need Registers）通过 **Register Tokens** 为背景提供全局占位；再到 53（Mask4Former）在 **4D Panoptic** 中使用 **Spatio‑Temporal Instance Queries** 把时空信息直接嵌入 Transformer。  
- **轻量化/参数削减**：67（ELIP）通过 **视觉 token 剪枝‑合并** 按语言监督压缩约 30% token；71（Photonic Accelerators）探索硬件层面的计算-能耗优化。  
- **跨模态自监督**：81（Superpixel Transformer）用 **超像素‑Transformer** 将稀疏结构送入自监督 MIM；73（Distilled‑ODE Solvers）在 ODE 采样阶段加入 **Transformer‑style 预测**。  

### 2. 论文逐篇亮点  

| # | 题目 | 核心贡献 | 方法要点 | 实验/数据 |
|---|------|----------|----------|-----------|
| **1** | **Channel Vision Transformers: An Image Is Worth 1×16×16 Words** | 通过 **Channel‑wise Patch Tokenization** + **Learnable Channel Embedding**，实现多光谱图像（显微、卫星）在 **ChannelViT** 上的鲁棒分类；额外提出 **Hierarchical Channel Sampling (HCS)** 作为正则化，使模型在缺失部分通道时仍保持性能。 | - 对每个输入通道独立构建 patch token <br> - Channel embedding 类似 Positional Encoding <br> - HCS 随机采样子集进行训练/测试 | 在 ImageNet、JUMP‑CP（显微细胞）和 So2Sat（卫星）上 **全线超越原始 ViT**；在**缺失通道**情形仍保持 90%+ 的准确率。 |
| **50** | **Vision Transformers Need Registers** | 发现 ViT 在低信息背景区域会产生 **高范数噪声 token**，提出 **Register Tokens**（额外的占位 token）来吸收这些噪声，显著提升 **密集视觉任务**（如语义分割、目标检测）以及 **object discovery**。 | - 在输入序列前添加若干可学习的 Register Tokens <br> - 仅在下游任务中使用，无需重新预训练 | 在 COCO、ADE20K、Cityscapes 等基准上 **提升 1–2% AP/mIoU**；对自监督模型（MAE、DINO）同样有效。 |
| **53** | **Mask4Former: Mask Transformer for 4D Panoptic Segmentation** | 首个将 **Transformer** 与 **稀疏点云** 直接结合的 **4D Panoptic** 框架；通过 **Spatio‑Temporal Instance Queries** 同时输出语义实例和时间关联；引入 **6‑DOF Box 回归** 作为辅助任务，强制空间紧凑性。 | - 点云 → Patch Tokens <br> - Instance Queries 编码语义+几何 <br> - 多任务头：Mask、Class、Box、Track | 在 **SemanticKITTI** 测得 **LSTQ 68.4**（新 SOTA），对稀疏点云的 **时空一致性** 明显提升。 |
| **81** | **Superpixel Transformers for Efficient Semantic Segmentation** | 将 **超像素分割** 视作 **稀疏 token**，先用 **Local Cross‑Attention** 把像素映射到超像素，再在 **超像素空间** 进行 **全局 Multi‑Head Self‑Attention**，实现 **显著降低算力**（≈ 40% 参数）且保持或超越 SOTA。 | - 超像素 → Token（空间下采样） <br> - 双阶段注意力（局部 → 全局） <br> - 预测后映射回像素 | 在 **Cityscapes**、**ADE20K** 上达到 **80.6% mIoU**（与 Swin‑Transformer 相近）但 FLOPs 更低。 |
| **67** | **ELIP: Efficient Discriminative Language‑Image Pre‑training with Fewer Vision Tokens** | 基于 **ViT**，在 **语言监督** (CLIP‑style) 下 **动态剪枝** 不重要的视觉 token；梯度不回传至被剪枝的 token，保持 **零额外参数**，显著降低显存与训练时间。 | - 逐层计算 token 重要性（语言梯度） <br> - 在 12 层中约 **30%** token 被删除 <br> - 通过 **Progressive‑Pruning** 维持性能 | 在 **ImageNet‑1K Zero‑Shot**、**Flickr30K Retrieval** 等任务中仅 **0.3%** 性能下降，却节省 **约 40%** 训练显存。 |
| **71** | **Photonic Accelerators for Image Segmentation in Autonomous Driving and Defect Detection** | 首次系统评估 **光子计算** 在 **语义分割** 上的 **吞吐量 / 能耗**；发现 **DeepLabV3+** 与 **SegFormer** 在光子平台上误差几乎不下降，且功耗下降 70%。 | - 将卷积/注意力算子映射到光子相干网络 <br> - 采用 **误差容忍** 的模型蒸馏 <br> - 实测光子芯片的功耗曲线 | 在 **KITTI**、**Cityscapes** 语义分割上实现 **≥ 89%** 原始精度，功耗下降 **∼10×**。 |

> **技术趋势**：ViT 正向 **多尺度、时空、跨模态** 方向渗透，同时 **算力/参数压缩**（Register、Token 剪枝、光子加速）成为实用化关键。

---  

## III 多模态对齐与跨模态检索  

### 1. 方向共性  
- **对齐细粒度**：10（Align CMSS）通过 **视觉‑语言共现结构** 把广告图像细粒度部件映射到文字；17（VDC）利用 **Multimodal 大语言模型** 检测 **视觉‑语言不一致**（噪声/后门）；56（FLIP）把 **CLIP** 的文本描述作为 **Class‑Description Ensemble** 来提升 **跨域人脸活体检测**。  
- **零样本 / Prompt‑优化**：8（Context‑I2W）将图像映射为 **伪词 token** 以实现 **Zero‑Shot Composed Image Retrieval**；33（AutoCLIP）在推理时 **自适应加权** 多 Prompt；65（MetaCLIP）在 **元数据驱动** 的大规模爬虫文本中 **重新筛选** 训练集提升 CLIP 零样本性能。  
- **跨模态自监督**：68（XVO）借助 **音频、分割、光流** 辅助任务进行 **半监督视觉里程计**；66（Learning to Transform for Generalizable Instance‑wise Invariance）用 **法线流 (normalizing flow)** 为每张图像预测 **变换分布**，进而实现 **实例级不变性**。  

### 2. 论文逐篇亮点  

| # | 题目 | 关键创新 | 方法细节 | 数据/实验 |
|---|------|----------|----------|----------|
| **8** | **Context‑I2W: Mapping Images to Context‑dependent Words for Accurate Zero‑Shot Composed Image Retrieval** | **图像→伪词 token** 的 **上下文依赖映射**，无需任何标注；使用 **Intent View Selector** 生成任务特定视角，再用 **Visual Target Extractor** 抽取局部特征。 | - 训练时仅靠 **对比学习** <br> - 两阶段（CNN + ViT）实现 **局部→全局** 融合 <br> - 伪词和真实文字拼接进入检索 | 在 **4** ZS‑CIR 基准上提升 **1.9–3.6%**，刷新 SOTA。 |
| **10** | **Align before Search: Aligning Ads Image to Text for Accurate Cross‑Modal Sponsored Search** | **两阶段**：先 **细粒度对齐**（视觉部件 ↔ 文本 token），再 **跨模** 匹配；无需额外标注，仅利用 **共现结构一致性**。 | - **Co‑Occurrence Graph** 生成视觉‑语言对齐矩阵 <br> - **轻量对齐网络** 替代传统的全局相似度学习 <br> - 只使用 **½** 训练数据即可 | 在商业广告数据集上提升 **2.57%** mAP；在 **MS‑COCO** 跨模检索同样提升 **1.3%**。 |
| **17** | **VDC: Versatile Data Cleanser based on Visual‑Linguistic Inconsistency by Multimodal Large Language Models** | 首次利用 **MM‑LLM**（如 **GPT‑4V**）进行 **视觉‑语言不一致检测**，统一识别 **后门、噪声、混合** 样本。 | 1️⃣ 生成图像相关问题 <br> 2️⃣ 用 LLM **视觉问答** 获得描述 <br> 3️⃣ 评估 **回答与标签** 的语义差异 | 在 **三个** 垃圾样本类型上均取得 **≥ 90%** 检测率，显著优于单模检测器。 |
| **31** | **Align before Search**（同上，已列） | — | — | — |
| **56** | **FLIP: Cross‑domain Face Anti‑spoofing with Language Guidance** | 将 **CLIP** 的 **文本类描述** 作为 **对齐目标**，并加入 **多模态对比学习**，实现 **few‑shot 零样本** 跨域活体检测。 | - 使用 **类描述 ensemble**（如 “real face
