# 2023-04-24 · cs.CV · Part 1/1

> 论文数：69 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑04‑24 cs.CV 论文动态报告**  
（共 69 篇论文，覆盖对象检测、3D 重建、Transformer、少样本学习、文档理解、跨模态等多个热点）

---

## Ⅰ. 当日热点主题概览

| 主题 | 涉及论文数量（≈） | 研究核心 |
|------|-------------------|----------|
| **① Occlusion（遮挡）处理** | 7 | 部分遮挡图像分类、UAV 检测、视频目标分割、3D 姿态估计、视频对象检测、点云上采样、姿态估计 |
| **② Transformer 与自注意力** | 13 | 视觉 Transformer 在点云去噪、风格迁移、Diffusion Auto‑Encoder、NeRF 加速、3D 目标检测、稀疏融合、视频动作定位等 |
| **③ 3D 重建 & NeRF 系列** | 10 | 点云去噪、稀疏视图人形重建、通用 NeRF、显式对应匹配、基于 SDF 的 3D 人脸、可编辑神经隐式形状、可视化/渲染等 |
| **④ 少样本 / 零样本学习** | 9 | Meta‑Style Transformer 零/少样本风格迁移、Few‑Shot Open‑Set、Few‑Shot Pill‑Incremental、Few‑Shot Image‑Inpainting、Few‑Shot Object Detection、Few‑Shot Class‑Incremental 等 |
| **⑤ 文档 / OCR 与视觉语言** | 6 | 语言无关布局分析（Paragraph2Graph）、OCR‑free信息抽取（DocParser）、Seal‑title 竞赛、跨域文档分类对抗鲁棒性、文档图像分割、跨语言布局 |
| **⑥ 多模态/跨域 + 硬件协同** | 7 | UAV 多任务检测（OGMN）、Auto‑CARD 轻量化 Avatar、Gen‑NeRF 硬件‑算法协同、视频隐写 LF‑VSN、全光谱点云 denoising、代价感知的 3D 对齐、可扩展的 AR/VR 编码 |
| **⑦ 高效轻量模型（Edge/实时）** | 8 | Auto‑CARD、AutoFocusFormer、Efficient Halftoning、Robust‑Efficient Memory Net、Sparse Fusion、视频对象分割 REMN、点云上采样 Grad‑PU、AV‑NAS 结构搜索 |
| **⑧ 任务‑跨域自监督 / 对比学习** | 5 | Multi‑cropping Contrastive I2I、Unsupervised Domain Adaptation综述、Domain Generalization Augmentation、Gluocal Energy‑based FSOR、Unseen Transition Suss GAN 等 |

> **总体趋势**：  
> 1. **遮挡仍是视觉系统的最大瓶颈**，从 2D 分类到 3D 姿态、视频分割均出现专门的遮挡建模或数据增强。  
> 2. **Transformer 成为统一建模工具**：从点云、图像、NeRF 到多模态融合，注意力机制被用于捕获跨视图、跨模态、跨尺度关系。  
> 3. **少样本/零样本学习结合元学习或自监督**，实现在数据稀缺场景（如药丸增量、风格迁移、开放集识别）的快速适配。  
> 4. **硬件‑算法协同设计**（Gen‑NeRF、AV‑NAS、LF‑VSN）在移动/AR/VR 场景中实现了实时、低功耗的高质量渲染或推理。  
> 5. **文档智能化正从 “OCR+后处理” 向端到端、语言‑独立、鲁棒对抗方向迈进**。  

---

## Ⅱ. 代表性工作细分与对比

### 1️⃣ Occlusion‑Robust 系列

| 编号 | 任务场景 | 方法亮点 | 实验与结果 |
|------|----------|----------|------------|
| **[1] Now You See Me** | 车辆标志、行人等 **部分遮挡** 图像分类 | 合成 Stanford Car 数据集并在 VGG‑19、ResNet‑50/101、GoogleNet、DenseNet‑121 上系统评估；对比 **遮挡比例/遮挡类型**、**有/无遮挡混合训练** 的鲁棒性 | 发现 **ResNet‑101** 在 30%~50% 遮挡时相对稳健；混合训练显著提升所有模型的准确率（+≈5%~12%） |
| **[2] OGMN** | UAV 航拍 **遮挡目标检测**（VisDrone、UAVDT） | 首次引入 **Occlusion Estimation Module (OEM)** 定位遮挡；两类 **多任务交互**：① 解耦检测头 ODH，② 两阶段渐进细化 TPP；利用 **局部聚合特性** | 在 VisDrone 上 **mAP=35.0%**，比基线提升 **5.3%**；在 UAVDT 同样取得显著增益 |
| **[9] REMN** | 半监督 **视频目标分割**（DAVIS‑2017、YouTube‑VOS‑2018） | ① **局部注意力** 通过前帧掩码强化前景；② **自适应记忆更新** + **动态记忆库** 通过软门削减冗余 | DAVIS‑2017 **J&F=86.3%**，YouTube‑VOS **G=85.5%**；推理 **25+ FPS**，内存占用显著低于同类 |
| **[36] Occlusion‑Robust 3D Pose** | 单目 **3D 人体姿态**（Human3.6M 等） | **StridedPoseGraphFormer**（图卷积 + Transformer）+ **Synthetic Occlusion Augmentation**；对不同遮挡强度做系统评估 | 在严重遮挡下误差下降 **≈30%**，整体性能接近最先进方法 |
| **[37] Aug‑Based DG**（虽然主题是 Domain Generalization，但使用了 **遮挡类 augment** 如遮挡、噪声） | 语义分割跨域（SYNTHIA→Cityscapes） | 通过 **Blur / Noise / Color‑Jitter** 等简单增强的组合，证明 **多增强** 能匹配或超过复杂 DG 方法 | 采用 DAFormer 时 mIoU **44.2%**（比最佳 DG 方法 40.9%） |
| **[41] Meta‑tuning for Few‑shot OD** | 少样本 **目标检测**（Pascal VOC、COCO） | **元学习调节 Loss & Aug**，在 fine‑tuning 框架中加入 meta‑learned 动态权重 | 在 Pascal‑VOC **+6.4% mAP**，COCO **+4.9% AP** |
| **[34] VR Facial Animation** | 实时 **VR 头像** 面部驱动 | **快速适配**（1 分钟训练）+ **关键点映射 + 动态辅助帧**，实现低延迟、单目视觉驱动 | 在 ANA Avatar XPRIZE 场景下保持 **<10 ms** 延迟，视觉质量与原始模型相当 |

> **共性**：均通过 **显式遮挡建模**（定位、注意力或数据增强）提升鲁棒性；**[2]、[36]** 侧重 **特征解耦**，**[9]、[1]** 通过 **记忆/混合训练** 抗噪；**[34]** 则把遮挡视作 **极端表情** 的数据冗余。

### 2️⃣ Transformer & Attention‑Driven 方法

| 编号 | 任务 | 关键模型 | 创新点 |
|------|------|----------|--------|
| **[4] NoiseTrans** | 点云去噪 | **Transformer Encoder** + **Local Point Attention** + **Sparse Encoding** | 将自注意力用于无序点云，局部注意力防止过度平滑 |
| **[5] Master** | **Zero‑shot / Few‑shot 艺术风格迁移** | **Meta‑Style Transformer**：层共享参数、可调层数、可学习的内容缩放 | 参数量仅 1/3，推理时可自由堆叠层数控制风格强度；few‑shot 只微调 **Encoder** |
| **[6] HDAE** | Diffusion‑based **图像编辑** | **Hierarchical Diffusion Auto‑Encoder**（多层 latent）+ **Truncated‑Feature**  disentanglement | 通过细‑粗层级 latent 让编辑更细粒度、保留细节 |
| **[15] UniAM** | **通用领域适配** | **Vision Transformer** 自注意力 + **Compressive Attention Matching (CAM)** | 直接在 **ViT Attention** 上做 **压缩表示** 判断目标是否为公共类别 |
| **[19] TS3D** | **双目 3D 目标检测** | **Transformer** + **Disparity‑Aware Positional Encoding (DAPE)** + **Stereo‑Preserving FPN** | 把视差信息编码进注意力，实现 88 ms/帧、AP=41.29%（KITTI） |
| **[33] MixPro** | ViT 数据增强 | **MaskMix**（网格遮罩混合）+ **Progressive Attention Labeling (PAL)** | 兼容 ViT Patch 大小，逐步调节注意力权重，提高鲁棒性 |
| **[45] Explicit Correspondence Match‑NeRF** | **通用 NeRF** | **Transformer Cross‑Attention** 对跨视图特征进行显式匹配，余弦相似度作为几何先验 | 只需 2 张视图即可实现 SOTA 合成视图 |
| **[48] SA3D** | **3D 语义分割**（利用 SAM） | 2D **Segment Anything** + **Radiance‑Field 逆渲染** + **跨视图自提示** | 仅 1 次 2D 提示即可得到 3D 分割，实现在秒级 |
| **[55] AutoFocusFormer** | **图像分割** | **点‑基局部注意力 Transformer** + **平衡聚类 + 可学习邻域合并** | **自适应下采样** 按重要像素保留，提升小目标分割 |
| **[58] Rank Flow Embedding** | 无监督/半监督 **流形学习** | **图嵌入 + Rank‑Flow 迭代**，兼容 CNN & ViT 特征 | 在检索、分类、Re‑ID 等任务上均优于 SOTA |
| **[65] 文档图像对抗鲁棒性** | 文档分类对抗攻击 | 对 **ResNet‑50 / EfficientNet‑B0** 进行 **对抗训练、JPEG 压缩、灰度化** | 在多种攻击下提升 10%~30% 的鲁棒性 |

> **共同趋势**：Transformer 已从 **特征提取** 转向 **几何/跨视图建模**（如 DAPE、CAM、跨视图注意力），并通过 **轻量化结构（层共享、点‑基）** 兼顾实时性。

### 3️⃣ 3D 重建、NeRF 与渲染

| 编号 | 任务 | 方法 | 关键技术 |
|------|------|------|----------|
| **[4] NoiseTrans** | 点云去噪 | Transformer + 局部点注意力 | 细节保留的稀疏编码 |
| **[18] Visibility Field** | 人体细粒度 **3D 重建+再照明** | **稀疏视图 occupancy + 可视域字段** + **TransferLoss** | 同时解决遮挡歧义与光照衰减 |
| **[19] TS3D** | 双目 3D 目标检测 | **Disparity‑Aware Positional Encoding** | 把视差信息融入 Transformer |
| **[43] HOSNeRF** | 单视频 **全景自由视点渲染**（人+物+场景） | **对象骨骼 + 对象状态嵌入** | 兼容大幅运动的对象‑人交互 |
| **[45] Explicit Match‑NeRF** | 通用 NeRF（少视图） | **跨视图 Transformer** + **余弦相似度几何先验** | 2‑view即可 SOTA |
| **[57] TextMesh** | **文本 → 3D Mesh** | **NeRF‑SDF hybrid** + **纹理微调** | 解决 NeRF 生成的 mesh 过度饱和问题 |
| **[59] UE3DST** | 单图 **显式 3D 脸部重建+风格迁移** | **GAN (StarGAN‑v2) + 3D 重建网络** | 生成可编辑显式 3D 形状 |
| **[60] TensoIR** | 逆渲染（几何+材质+光照） | **Tensorial NeRF (TensoRF) 扩展** + **低秩张量** | 高效、支持多光照、次级阴影 |
| **[61] Synthetic‑to‑Real** | 生成更真实的 **合成数据** | **GAN 对抗迁移** 采用 **无标注真实图片** | 为后续视觉任务提供改进的合成训练集 |
| **[64] DocParser** | OCR‑free **文档信息抽取** | **端到端视觉‑语言模型**（不依赖 OCR） | 通过字符特征直接抽取关键信息 |
| **[66] Critical Forgery Mining** | 人脸伪造检测 | **细粒度三元组 + 渐进学习控制器** | 超越基于先验的特征，提升跨数据集鲁棒性 |

> **总体趋势**：  
> - **显式几何先验**（可视域、视差、对应匹配）与 **神经隐式表示** 相结合，提升 **跨视图/跨场景** 泛化能力。  
> - **张量/低秩** 表示（TensoIR）与 **硬件‑算法协同**（Gen‑NeRF）成为实现 **实时渲染** 的关键手段。  
> - **可编辑性** 正从“黑盒 NeRF”向 **显式 SDF / Mesh** 迁移，满足工业/AR‑VR 对模型可操作性的需求。

### 4️⃣ Few‑Shot / Zero‑Shot 与元学习

| 编号 | 目标 | 创新点 |
|------|------|--------|
| **[5] Master** | 任意/少样本风格迁移 | **层共享 + 内容缩放**；元学习快速适配少量风格 |
| **[12] Glocal Energy‑based FSOR** | Few‑shot 开放集识别 | **全局‑局部能量** 双分支，兼顾类级与像素级特征 |
| **[23] DBC‑FSCIL** | 药丸少样本增量分类 | **虚拟类别 + Center‑Triplet**；**不确定性驱动的伪特征重放** |
| **[30] DFU Grand Challenge** | 糖尿病足溃疡分割（大量标注） | **HarDNet‑MSEG** 变体实现 **Dice=0.7287**（SOTA） |
| **[32] GRIG** | 少样本 **图像修复** | **CNN+Transformer Residual Reasoning** + **Forgery‑
