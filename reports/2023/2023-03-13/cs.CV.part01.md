# 2023-03-13 · cs.CV · Part 1/1

> 论文数：94 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑03‑13 cs.CV 每日研究动态报告  
**（共 94 篇论文）**  

---

## Ⅰ. 引言  

2023 年 3 月 13 日的计算机视觉（cs.CV）板块呈现出**“高效‑多模态‑可解释‑安全”**四大主线。  
- **高效**：通过变换域卷积、轻量化结构、参数压缩与自适应量化，把模型计算量与存储需求大幅降低。  
- **多模态 / 跨域**：大量工作聚焦在 **RGB‑NIR 融合、LiDAR‑图像融合、图像‑文本‑语言预训练**，以及 **医学‑遥感‑古籍**等跨领域数据的统一建模。  
- **可解释 / 可控**：从 **因果视角的失真不变学习**、**对抗样本可解析**、**基于 DPP 的遮挡感知** 到 **Prompt‑Driven 生成/去雾**，均在探索模型内部信息的可解释化与可控化。  
- **安全 / 稳健**：针对 **数据投毒/后门、噪声/降质鲁棒、OOD 检测** 等威胁，提出了 **ROCLIP、Self‑Prompt Dehazing、Pixel‑wise Gradient Uncertainty** 等防御和诊断技术。  

以下章节将围绕这些热点，对所有论文进行**系统归类、核心贡献概括、技术要点解释**，并对后续研究趋势给出洞察。  

---

## Ⅱ. 热点方向概览  

| 方向 | 关键技术/方法 | 代表性论文 (编号) |
|------|--------------|-------------------|
| **1) 高效模型与轻量化** | 变换域卷积 (DCT/HT/BWT)、可训练阈值层、层次化量化、仅一次训练压缩 (OTOv2)、稀疏 MoE、低位量化自适应 | 2、19、20、21、31、50、65 |
| **2) 多模态 / 跨域融合** | RGB‑NIR 融合、LiDAR‑图像融合、视觉‑语言对齐、跨数据集 3D 检测 (Uni3D)、多模态图像融合 (DDFM) | 10、47、31、24、11、66 |
| **3) 少样本 / 零样本学习** | Few‑Shot 目标检测 (TINet)、Few‑Shot 骨架 Re‑ID (TranSG)、少数标注白质束分割、跨分辨率蒸馏 (CRKD)、元学习+原型对比 | 5、6、13、7、48 |
| **4) 多任务 / 统一框架** | 对象中心多任务学习 (HCQ)、动态神经网络搜索 (MTL DAG)、跨任务自适应层 (US3L)、动态聚类‑对比学习 (DCCC) | 3、15、21、4 |
| **5) 生成模型 & 3D 表示** | 隐式 SDF + GAN (SDF‑3DGAN)、Diffusion‑驱动 3D 重建 (NeRFLiX、DR2)、NeRF 频率正则 (FreeNeRF) | 8、33、27、82 |
| **6) 表示学习与对比学习** | 视觉‑语言对比预训练鲁棒化 (ROCLIP)、基于原型的场景图 (PE‑Net)、层次化关系 (Hierarchical Relations) | 14、52、12 |
| **7) 可解释 / 因果 / 可靠性** | 失真不变表示 (DIL)、像素梯度不确定性 (Pixel‑wise Gradient Uncertainty)、概念擦除 (Erasing Concepts) | 17、34、77 |
| **8) 应用‑驱动** | 医学基因表达图谱自动化 (Instate)、ATP 非侵入式估计 (Ins‑ATP)、火灾风险遥感 (FireRisk)、古文字生成 (AGTGAN) | 1、9、46、42 |
| **9) 评价 / 质量度量** | 360°图像质量评估 (ST360IQ)、NR‑VQA 多分辨率 Transformer (MRET)、表格结构识别 (VAST) | 30、87、38 |
| **10) 其他创新** | 交互式分割指导信号比较 (Guidance Signals)、视觉常识检测 (WHOOPS)、姿态估计实时框架 (RTMPose) 等 | 37、69、79 |

---

## Ⅲ. 代表性工作细分  

### 1️⃣ 高效模型与轻量化  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/数据 |
|------|------|----------|----------|-----------|
| **2** | *Multichannel Orthogonal Transform‑Based Perceptron Layers for Efficient ResNets* | 用 **离散余弦变换 (DCT)、Hadamard、双正交小波 (BWT)** 替代 3×3 Conv2D，利用卷积定理在频域实现 **点乘**，大幅降低参数 & 乘法次数，同时提升 ImageNet‑1K 分类精度。 | 位置‑特定+通道‑特定的可训练软阈值层；可直接插入 ResNet 末端。 | 图像分类 (ImageNet) |
| **19** | *OTOV2: Automatic, Generic, User‑Friendly* | 第一次实现 **一次训练‑一次压缩**：从零开始自动划分 **Zero‑Invariant Groups (ZIGs)**，并使用 **Dual Half‑Space Projected Gradient (DHSPG)** 进行结构稀疏优化。 | 完全自动、插件化、无需手工微调；覆盖 VGG、ResNet、ConvNeXt 等。 | 多任务视觉基准 (CIFAR‑10/100, ImageNet 等) |
| **20** | *Adaptive Data‑Free Quantization* | 将 **生成器‑量化网络** 看作 **零和博弈**，通过 **disagreement / agreement 样本** 边界调节样本适配度，避免生成样本过于“信息化”导致量化模型过拟合。 | 理论证明确度适中才是最优；实现 8‑bit 量化无精度下降。 | 量化 ResNet50 / MobileNetV2 (ImageNet) |
| **21** | *Three Guidelines for Universally Slimmable Self‑Supervised Learning* | 首次把 **SSL** 与 **可伸缩网络** 结合，提出 **时间一致性指导** 三条准则，配合 **动态采样 + 分组正则**，实现一次训练、一套权重即可在不同 FLOPs 预算下部署。 | 在 ConvNet 与 Vision Transformer 上均验证；在检测、分割等下游任务均超越专门训练的基线。 | 多任务视觉基准 (COCO、ImageNet) |
| **31** | *CrossFormer++* | 引入 **跨尺度嵌入层 (CEL)** 与 **长短距离注意力 (LSDA)**，并通过 **逐步组大小 (PGS)** 与 **幅度冷却层 (ACL)** 解决自注意力图膨胀和幅度爆炸问题。 | 在分类、检测、实例分割、语义分割均刷新 SOTA，展示跨尺度注意力的普适价值。 | ImageNet、COCO、ADE20K 等 |
| **50** | *Bag of Tricks with Quantized CNNs for Image Classification* | 系统化 **后训练量化 (PTQ)** 指南：在 8‑bit 直接量化后 **不产生精度下降**；结合 **稀疏化** 与 **量化感知训练**，在 30% 稀疏度下 MobileNetV2 超越全精度模型。 | 通过实验验证各技巧对精度/计算/存储的贡献比例。 | ImageNet 分类 |

> **科普解释**：  
> - **变换域卷积**：把图像先变到频域（如 DCT），卷积运算就变成简单的点乘，省去大量乘法。  
> - **Zero‑Invariant Group**：把网络中对输出没有影响的参数集合在一起，一次性删掉，免去多轮剪枝。  
> - **后训练量化**：在模型训练完成后直接把浮点权重压成整数，省去额外的量化训练过程。

---

### 2️⃣ 多模态 / 跨域融合  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/数据 |
|------|------|----------|----------|-----------|
| **10** | *DarkVisionNet: Low‑Light Imaging via RGB‑NIR Fusion* | 首创 **Deep Structure + Deep Inconsistency Prior (DIP)**，在深层多尺度特征空间抽取结构信息，再利用两者结构不一致性指导 **RGB‑NIR 融合**，显著提升极低照度图像 PSNR/SSIM。 | 同时发布 **Dark Vision Dataset (DVD)**，首个公开 RGB‑NIR 对齐基准。 | 低光成像 (DVD) |
| **47** | *A Generalized Multi‑Modal Fusion Detection Framework* | 设计 **Voxel Local Perception Module** 与 **Multi‑modal Feature Fusion Module**，实现 LiDAR‑图像特征的 **自适应选择与融合**，在 KITTI 上对自行车/行人检测提升 3%+。 | 框架兼容任意单模态特征提取网络，实现模块化融合。 | 自动驾驶 3D 检测 (KITTI, nuScenes) |
| **24** | *Uni3D: A Unified Baseline for Multi‑dataset 3D Object Detection* | 通过 **数据层级校正** 与 **语义耦合‑解耦模块** 缓解不同 LiDAR 采样、标注体系导致的 **数据/类别差异**，实现一次训练即可在 Waymo、nuScenes、KITTI 三数据集上共享模型。 | 参数增长仅 1.04×，显著提升跨数据集泛化。 | 3D 检测 (多数据集) |
| **11** | *DDFM: Denoising Diffusion Model for Multi‑Modality Image Fusion* | 将 **DDPM** 视为 **条件生成器**，把融合任务拆解为 **无条件生成** + **最大似然子问题**，并用 **EM** 在采样过程中注入跨模态信息，无需对生成模型进行微调。 | 只需要预训练的通用 Diffusion 模型即可完成红外‑可见或医学图像融合。 | 红外‑可见融合、医学图像融合 |
| **66** | *PMC‑CLIP: Contrastive Language‑Image Pre‑training using Biomedical Documents* | 构建 **PMC‑OA**（1.6M 医学图文对）并在 CLIP 框架上进行预训练，显著提升 **ROCO 图文检索**、**MedMNIST** 分类、**Medical VQA** 等医学下游任务。 | 公开数据集与代码，推动医学视觉‑语言模型发展。 | 医学图文检索、分类、VQA |
| **65** | *Scaling Vision‑Language Models with Sparse Mixture of Experts* | 将 **稀疏 MoE** 引入大规模 VLM，使用 **门控路由** 动态激活子专家，实现 **相同 FLOPs 下性能跃升**，并系统分析 **训练稳定性、可解释性**。 | 为未来数十亿参数 VLM 的高效扩展提供方案。 | 多模态基准（COCO‑Captions、VQA 等） |

> **科普解释**：  
> - **RGB‑NIR 融合**：在光照不足时，近红外 (NIR) 能提供结构信息，两者合并能恢复更自然的颜色与细节。  
> - **Diffusion Fusion**：利用噪声扩散模型的强大生成能力，将多源图像信息“注入”噪声过程，生成的图像自然融合了所有模态特征。  
> - **MoE**：把巨大的模型拆成若干“小专家”，每次只激活一部分，既保留专家化特征，又不增加计算。

---

### 3️⃣ 少样本 / 零样本学习  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/数据 |
|------|------|----------|----------|-----------|
| **5** | *Transformation‑Invariant Network for Few‑Shot Object Detection in Remote Sensing* | 引入 **Feature Pyramid + Prototype Enhancement** (Strong Baseline) 以及 **TINet** 通过显式几何对齐解决遥感目标姿态差异，实现 FSOD 在 **NWPU VHR‑10.v2、DIOR、HRRSD** 上显著提升。 | 同时保持与基线相同的推理速度。 | 遥感少样本目标检测 |
| **6** | *TranSG: Transformer‑Based Skeleton Graph Prototype Contrastive Learning* | 设计 **Skeleton Graph Transformer (SGT)** + **Graph Prototype Contrastive (GPC)** + **Structure‑Trajectory Prompted Reconstruction (STPR)**，在 3D 骨架 Re‑ID 上取得 SOTA，兼容 RGB‑估计骨架与无监督情形。 | 同时学习 **身体局部关系** 与 **时空轨迹**，提升辨识度。 | 3D 骨架 Re‑ID |
| **7** | *Continuous Sign Language Recognition based on Cross‑Resolution Knowledge Distillation* | 通过 **跨分辨率知识蒸馏 (CRKD)**：学生网络接受低分辨率输入，教师网络使用高分辨率；在帧级特征尺度保持一致的前提下，大幅降低 FLOPs 与推理时延，且保持 CSLR 精度。 | 与 **TSCM+2D Hybrid Conv** 结合构成 **LRINet**。 | 连续手语识别 |
| **13** | *One‑Shot Segmentation of Novel White Matter Tracts via Extensive Data Augmentation* | 在 **单标注** 的新白质束上进行 **多策略遮罩数据增强**，生成大量合成标注，提升一拍分割精度。 | 通过 **mask‑out**、随机几何变换等生成多样化训练样本。 | 医学白质束分割 |
| **48** | *MSINet: Twins Contrastive Search of Multi‑Scale Interaction for Object Re‑ID* | 在 **NAS** 框架下加入 **Twins Contrastive Mechanism (TCM)** 与 **Multi‑Scale Interaction (MSI)** 搜索专用 Re‑ID 网络，显著提升跨域、跨摄像头检索性能。 | 通过 **空间对齐模块 (SAM)** 进一步提升跨域一致性。 | 行人 Re‑ID |

> **科普解释**：  
> - **Few‑Shot Detection**：在仅有极少标注样本的场景（如遥感新类别）中，利用 **原型特征** 与 **跨尺度特征金字塔** 来增强检索鲁棒性。  
> - **跨分辨率蒸馏**：教师网络看高分辨率图像，学生网络看低分辨率图像，两者在 **帧级特征空间** 对齐，让学生在低算力设备上也能拥有教师的表现。  

---

### 4️⃣ 多任务 / 统一学习框架  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/数据 |
|------|------|----------|----------|-----------|
| **3** | *Object‑Centric Multi‑Task Learning for Human Instances* | 提出 **Human‑centric Query (HCQ)**，在 Transformer Decoder 中将 **检测、分割、姿态** 三任务的查询共享，显著减小计算量且保持 SOTA 精度。 | HCQ 同时进入预测头和 Deformable Attention，强化对象中心表征。 | 人体检测、分割、姿态 (COCO‑based) |
| **4** | *Dynamic Clustering and Cluster Contrastive Learning for Unsupervised Person Re‑identification* | **DCPS** 动态调节聚类超参数，**DyCL** 匹配聚类向量权重，配合 **Label‑Smoothing Soft Contrastive Loss** 实现无标签 Re‑ID 的最佳性能。 | 通过动态聚类避免特征分布漂移。 | 无监督行人 Re‑ID (Market‑1501, DukeMTMC‑reid) |
| **15** | *Dynamic Neural Network for Multi‑Task Learning Searching across Diverse Network Topologies* | 用 **限制性 DAG**
