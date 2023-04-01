# 2023-03-31 · cs.CV · Part 1/1

> 论文数：73 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑03‑31 cs.CV 每日研究动态报告  

**数据来源**：本日报告基于 arXiv 当日（2023‑03‑31）发布的 73 篇计算机视觉（cs.CV）论文的标题与摘要，所有信息均直接来源于摘要，未做任何推断或增添。  

---

## Ⅰ. 研究热点概览  

| 热点方向 | 代表性工作（篇目） | 关键技术/创新点 |
|---|---|---|
| **3D 点云、几何与场景理解** | MLGCN、APPT、EA‑LSS、CrossLoc3D、RDMNet、IC‑FPS、Semi‑Weakly Supervised Object Kinematic Motion Prediction、CIMI4D、CIRCLE、STMT、GVP、VDN‑NeRF、Point‑cloud Few‑Shot (PCIA) | 多层图卷积、全局‑局部融合 Transformer、边缘感知深度融合、跨源特征对齐、稠密匹配、轻量采样、半弱监督运动预测、跨模态爬墙数据集、人体动作生成、体素原语、视点归一化 |
| **轻量化 Vision Transformer 与局部感受** | CloFormer、LaCViT、Hierarchical Vision Transformers for Cardiac EF、Siamese DETR、Patch‑wise / 参数高效调优 | AttnConv 局部增强、标签感知对比学习、层次注意、跨模态对齐、参数‑Adapter 设计 |
| **跨模态/大模型迁移、源‑自由适配** | SODA‑SR、DATUM、DIME‑FM、MapFormer、STFAR、SODA‑SR（Wavelet Augmentation Transformer）、ADAPT‑TTA、Domain‑Generalization (CORAL / MMD) | 伪标签教师‑学生、波束增强、未标记目标自训练、跨模态对比、图像‑文本 CLIP、扩散模型生成合成目标域、特征对齐正则 |
| **图像/视频降噪、天气去除与恢复** | DEMore‑Net、CAP‑VSTNet、GlyphDraw、Rolling‑Shutter (QRS/RSA2‑Net)、Efficient Multi‑frame Denoising (MPF) | 深度‑姿态联合、Hybrid Normalization、可逆残差、草图‑条件扩散、二次曲线滚动快门、平面特征体积渲染 |
| **零样本 / 文字驱动任务** | Zero‑shot RIS、Reference‑based Image Composition、Hybrid Normalization Block、语言‑驱动文字生成、Hybrid Normalization Block | CLIP 跨模态特征、结构化草图、混合归一化 |
| **视频与过程学习** | Procedure‑VRL、Paprika、Diffusion Action Segmentation、Long‑Short Temporal Co‑Teaching、STMT、Procedure‑Aware Pretraining | 过程知识图、时序依赖建模、扩散式迭代细化、长短时记忆协同、自监督关键点/网格 |
| **医学/生物图像分割** | Learning with Explicit Shape Priors、Retinal Arteriole‑Venule Segmentation、Uncertainty‑aware UDA for SR、Medical MRI‑Factor Model、Super‑Class Discovery (长尾) | 形状先验、拓扑约束、频域正则、运动补偿、多任务不确定性 |
| **异常检测与安全** | DADF、Fooling Polarization‑based Vision、Out‑of‑Body Frame Detection、Injectable Noise Discriminator (INoD) | 双层注意、正则化流、极化投影攻击、噪声判别、隐私检测 |
| **自监督、基础模型压缩** | Siamese DETR、DIME‑FM、Parameter‑Efficient Tuning (Adapters) | 视图不变检测、跨模态蒸馏、Adapter 输入位置研究 |
| **其他新兴方向** | 3D‑aware Image Generation via 2D Diffusion、Trade‑offs in Fine‑tuned Diffusion, 3D‑aware Generative Volumetric Primitives、FlexDM（多模态文档）、LivePose（动态图像重建） | 2D‑扩散 → 3D‑视图、解释性‑准确性权衡、体素原语、文档多模态、在线位姿更新 |

> **总体趋势**：  
> 1. **跨域/跨模态迁移** 越来越依赖 **自监督或大模型的跨模态知识（CLIP、Stable Diffusion 等）**，并通过伪标签、噪声估计或波束增强实现 **源‑自由** 适配。  
> 2. **3D 视觉** 正在从单一点云卷积向 **图‑Transformer 融合、全局‑局部并行结构** 迁移，同时出现了 **跨源、跨视角、稠密匹配** 的新数据集（CS‑Campus3D、CIMI4D、CIRCLE）。  
> 3. **轻量化 ViT** 通过 **局部感知增强（AttnConv）**、**标签感知对比学习** 或 **Adapter** 位置调优实现了 **移动端/嵌入式** 的可行性。  
> 4. **扩散模型** 已从纯生成扩展至 **领域适配、结构化编辑、噪声‑不确定性建模**，成为 **视觉生成与适配的统一框架**。  
> 5. **自监督与解释性** 再次受到关注——从 **输入无关的 saliency mapping** 到 **跨模态对比蒸馏**，致力于提供 **模型可解释性、鲁棒性**。  

---

## Ⅱ. 细分方向深度解读  

### 1️⃣ 3D 点云、几何与场景理解  

| 论文 | 任务/场景 | 方法核心 | 数据集/实验 | 亮点 |
|------|-----------|----------|-------------|------|
| **MLGCN** (1) | 3D 点云分类 & 部分分割 | 多层图卷积网络 (MLGCN)，预计算 K‑NN 图共享于 GCN 块 | ModelNet40、ShapeNet 等 | FLOPs 降低 1000×，存储大幅压缩，适用于资源受限工业场景。 |
| **APPT** (10) | 3D 语义分割 / 分类 / 部分分割 | **Global Pivot Attention** 提取全局特征 + **Asymmetric Parallel** 融合局部/全局 | S3DIS、ModelNet40、ShapeNet | 统一捕获全局视野，显著提升多任务性能，达 SOTA。 |
| **EA‑LSS** (21) | 摄像头‑only 或 多模态 3D 目标检测 | **Edge‑aware Depth Fusion** 与 **Fine‑grained Depth** 消除深度跳变 | nuScenes | 在 mAP/NDS 上取得 76.5%／77.6%（SOTA），几乎无额外推理开销。 |
| **CrossLoc3D** (4) | 跨源（空中‑地面）3D 场所识别 | 多粒度特征 + 迭代扩散‑式空间对齐 → 统一嵌入空间 | 新建 **CS‑Campus3D**（空中+地面 LiDAR） | Top‑1 Recall 提升 4.74%‑15.37%，跨视角鲁棒。 |
| **RDMNet** (41) | 点云配准（自动驾驶） | **3D‑RoFormer** 融合位置编码的 Transformer 提取超点 (super‑points) + 稠密传播 | 多种城市/高速数据集 | 超点匹配可靠、配准误差低于所有 SOTA。 |
| **IC‑FPS** (26) | 大规模点云目标检测的下采样 | **Local Feature Diffusion Background Filter (LFDBF)** + **Centroid‑Instance Sampling Strategy (CISS)** 替代 FPS | Waymo | 推理加速 3.8×，实现实时检测。 |
| **Semi‑Weakly Supervised Object Kinematic Motion Prediction** (3) | 3D 机械运动部件识别 | 图神经网络在 PartNet‑Mobility 与 PartNet 间传递层级分割 → 产生伪标注的运动信息 | PartNet 系列 | 通过伪标签显著提升在部分扫描上的运动预测。 |
| **CIMI4D** (28) | 攀岩人‑场景交互动作捕捉 | 多模态传感（IMU、LiDAR、RGB、点云）+ 触点标注 | 12 人、13 墙、≈180k 帧 | 首个大规模爬墙数据集，提供姿态估计、预测、生成四大任务基准。 |
| **CIRCLE** (25) | 复杂场景下的全身运动捕捉 | 虚拟‑现实混合捕捉系统，提供 10h 高质量全身动作 + 环境 RGB‑D | 5 人、9 场景 | 为 “情境化” 动作生成提供数据基础。 |
| **STMT** (49) | 基于 MoCap 网格的动作识别 | **Spatial‑Temporal Mesh Transformer**：层级 Transformer + 交叉帧自监督（遮蔽顶点、未来帧预测） | 常用 MoCap 基准 | 直接对网格进行建模，超越骨架/点云方法。 |
| **GVP** (51) | 纯 3D 生成‑渲染（512² 实时） | **Generative Volumetric Primitives**：2D 卷积生成体素原语 + 知识蒸馏 | 多种 3D 数据集 | 高分辨率、真实感渲染，保持多视图一致性。 |
| **VDN‑NeRF** (31) | 消除视角依赖的形状‑光照歧义 | **View‑Dependence Normalization**：在 NeRF 训练时对视角变化做归一化 | 合成/真实场景 | 在不改变体积渲染管线的前提下显著提升几何重建。 |
| **Point‑cloud Few‑Shot (PCIA)** (52) | 3D 少样本分类 | **Salient‑Part Fusion**, **Self‑Channel Interaction Plus**, **Cross‑Instance Fusion Plus** 插件 | ModelNet40‑FS、ShapeNet70‑FS、ScanObjectNN‑FS | 通过特征交互显著提升 Few‑Shot 基准。 |

> **技术趋势**：  
> - **图‑Transformer 融合** 成为提取全局几何依赖的主流（MLGCN、APPT、EA‑LSS、CrossLoc3D）。  
> - **稀疏‑高效采样**（IC‑FPS）与 **边缘感知深度**（EA‑LSS）解决大规模点云的实时性瓶颈。  
> - **跨源/跨模态数据集**（CS‑Campus3D、CIMI4D、CIRCLE）正在推动算法对视角、密度、噪声差异的鲁棒性。  

---

### 2️⃣ 轻量化 Vision Transformer 与局部感知  

| 论文 | 任务 | 方法要点 | 性能 / 数据 |
|------|------|-----------|-------------|
| **CloFormer** (7) | 图像分类 / 目标检测 / 语义分割 | **AttnConv**：共享卷积权重 + 上下文感知权重，结合普通 Attention, 高频‑低频并行 | ImageNet, COCO, ADE20K 等 | 在同等 FLOPs 下超越多数轻量 ViT。 |
| **LaCViT** (34) | 图像分类的微调阶段 | **Label‑aware Contrastive Fine‑tuning**：对比学习代替交叉熵，显著提升 ViT 的迁移性能 | 8 个 ImageNet 细分数据集 | Top‑1 提升最高 10.78%。 |
| **Hierarchical Vision Transformers for Cardiac Ejection Fraction** (70) | 心脏超声 EF 估计 | 层次 ViT 直接对视频帧序列建模，无需左心室分割 | EchoNet‑Dynamic | MAE 5.59，R² 0.59，领先 UVT。 |
| **Siamese DETR** (47) | 目标检测的自监督预训练 | 两阶段自监督 (Multi‑View Region Detection + Multi‑View Semantic Discrimination) 通过 Siamese 框架学习检测导向特征 | COCO, PASCAL VOC | 在多种 DETR 变体上实现 SOTA 迁移性能。 |
| **Parameter‑Efficient Tuning in Diffusion Models** (50) | 大规模扩散模型微调 | **Adapter** 位置分析：跨 attention‑block 输入最优；仅 0.75% 参数即可匹配全微调 | Stable Diffusion 等 | 为实际部署提供高效调优方案。 |
| **Vision Transformers for Embodied Intelligence (VC‑1)** (56) | Embodied AI 基线评估 | 大规模 egocentric 视频 + ImageNet 预训练 MAE，评估 17 项任务 | CortexBench | 规模化数据并未全局提升表现，但在多数任务上仍领先。 |

> **观察**：  
> - **局部感知模块**（AttnConv）被证实能在保留轻量特性的同时补足 ViT 对高频细节的不足。  
> - **对比学习**（LaCViT）正在逐步取代传统交叉熵，成为 ViT 微调的标准做法。  
> - **Adapter 位置研究** 表明，跨注意力层后的输入位置最能捕获任务相关信息，为工业化微调提供了明确指引。  

---

### 3️⃣ 图像/视频恢复、去雨、风格迁移与光学畸变  

| 论文 | 问题 | 创新点 | 实验/数据 |
|------|------|--------|-----------|
| **DEMore‑Net** (2) | **Mixture of Rain**（雨滴+雨线+雾）去除 & 深度估计 | 联合深度预测引导雨水去除；**Hybrid Normalization Block (HNB)** 改进归一化 | 合成雨景 + 真实 MOR 照片 | 在多项雨去除指标上超越单一雨模型。 |
| **CAP‑VSTNet** (17) | 照片/视频风格迁移的 **内容亲和** 损失 | 可逆残差网络 + **Matting Laplacian** 损失抑制像素亲和失真 | 多种风格基准 | 兼顾保真度与结构，无明显伪影。 |
| **GlyphDraw** (18) | 生成图像中 **精细文字**（尤其中文） | 利用 **glyph & position** 信息的 **diffusion** 条件；参数有效微调防灾忘记 | 多语言文本‑
