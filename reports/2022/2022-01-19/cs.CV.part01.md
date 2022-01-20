# 2022-01-19 · cs.CV · Part 1/1

> 论文数：31 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑01‑19 cs.CV 研究动态报告  

**数据来源**：该日 arXiv cs.CV 章节共收录 31 篇论文（标题+摘要），报告严格依据原始摘要撰写，未加入任何未在文中出现的推断。所有模型、数据集、方法名称均保留英文原文。

---

## Ⅰ. 当日热点方向概览  

| 热点方向 | 代表性论文（标题） | 主要技术趋势 |
|----------|-------------------|--------------|
| **Transformer 在视觉任务中的全面渗透** | Swin‑Pose、Poseur、Global‑Local Path Networks、Q‑ViT、TransFuse | 采用 Swin‑Transformer、纯 Transformer 或 CNN‑Transformer 混合结构，配合特征金字塔或层次化解码，实现更强的全局依赖捕获与高效量化。 |
| **跨模态对齐与多模态检索/融合** | TriCoLo、WebUAV‑3M、TransFuse、ConDor | 通过大批量对比学习、三模态（文本‑图像‑形状）嵌入或自监督破坏‑重建任务，对文本、图像、3D Shape、音频、语言等多源信息进行统一表征。 |
| **自监督 / 盲学习在低标签场景的突破** | Self‑Supervised Deep Blind Video SR、PT4AL、TransFuse、ConDor、Matched Augmentation Distributions | 设计“预文本任务”或破坏‑重建辅助任务，使网络在缺少标注的情况下学习有效特征；同时提出测试时多随机裁剪平均等“推理层面自监督”。 |
| **可逆/可压缩网络在三维/医学成像中的应用** | Variable Augmented Network for Invertible MR Coil Compression、Virtual Coil Augmentation、High‑fidelity 3D Model Compression、ConDor、Deep MVS（迭代求解器） | 正规化流（Normalizing Flow）或变量增广技术实现高保真压缩、可逆恢复；结合多视图或结构光信息提升 3D 重建与 MR 重建质量。 |
| **大规模基准与工具链建设** | WebUAV‑3M、Corona Stereo Pipeline (CoSP)、GroupGazer、Semi‑automatic 3D Object Keypoint Annotation Toolkit | 通过百万人级帧数或历史卫星胶片等极端规模数据集，提供标注、评价协议、开源代码，致力于降低新任务的门槛。 |
| **面部/姿态/情感统一感知** | KappaFace、Ensemble Model for Face Liveness Detection、DeepFEVER、The Role of Facial Expressions and Emotion in ASL、Real‑time Recognition of Yoga Poses | 在人脸识别、活体检测、情感识别、手语情感关联、瑜伽姿态等场景，引入自适应 margin、特征融合、姿态关键点回归等技术，兼顾准确率与跨域鲁棒性。 |

> **总体趋势**：Transformer 成为统一特征提取的主流；对比学习与自监督相结合的多模态框架快速增长；可逆/可压缩网络在医学与 3D 场景中获得实用突破；大规模标注与自动化标注工具持续推动数据瓶颈的缓解。

---

##Ⅱ. 代表性工作按主题细分  

### 2.1 Transformer 驱动的人体姿态与深度感知  

| 论文 | 任务 | 方法核心 | 实验亮点 |
|------|------|----------|----------|
| **Swin‑Pose: Swin Transformer Based Human Pose Estimation** | 2D 人体关键点检测 | 使用预训练 **Swin‑Transformer** 作为主干，搭建 **Feature Pyramid Fusion** 结构，从不同阶段提取特征并融合生成 heatmap。 | 在公开姿态数据集（MS‑COCO、MPII）上超越最先进 CNN‑based 方法，证明 Transformer 可兼顾局部细节和全局感受野。 |
| **Poseur: Direct Human Pose Regression with Transformers** | 2D 人体关键点回归（直接预测坐标） | 将姿态回归建模为 **序列预测**，利用 Transformer 编码图像并输出关键点序列；提出 **自适应注意力** 抑制特征错位。 | 首个回归‑based 方法在 MS‑COCO、MPII 上达到热图‑based 方法的竞争水平，展示端到端回归的可行性。 |
| **Global‑Local Path Networks for Monocular Depth Estimation with Vertical CutDepth** | 单目深度估计 | **层次化 Transformer Encoder** 捕获全局上下文；轻量 **Decoder** 通过 **Selective Feature Fusion** 将多尺度局部特征与全局解码流相连。 | 在 NYU Depth V2 上取得 SOTA，且推理 FLOPs 显著低于传统卷积解码器。 |
| **Q‑ViT: Fully Differentiable Quantization for Vision Transformer** | ViT 量化压缩 | 在每个 **Attention Head** 上学习 **可区分的 bit‑width** 与 **可学习的 scale**，引入 **switchable scale** 解决量化尺度‑bit‑width 同时优化的收敛难题。 | 将 DeiT‑Tiny 量化至 **3‑bit**，在保持精度的同时比最先进均匀量化提升 1.5%。 |
| **TransFuse: A Unified Transformer‑based Image Fusion Framework using Self‑supervised Learning** | 多模态图像融合（多曝光/多焦点/多光谱） | **CNN+Transformer 混合编码器** 捕获局部/全局特征；**破坏‑重建** 三种自监督任务（非线性像素、亮度、噪声）在自然图像上训练以学习任务特征；随机抽取破坏方式实现任务间相互促进。 | 在三个融合子任务上均达到 SOTA，且不依赖大规模任务专属标注。 |

**共性**：所有工作均围绕 **增强全局感受野**（Transformer）或 **跨尺度特征融合**（金字塔/Selective Fusion）展开；在评测上普遍使用 **MS‑COCO、MPII、NYU Depth V2** 等主流基准，证明了 Transformer 在 **姿态、深度、图像融合** 等不同视觉任务中的普适性。

**差异化亮点**  
- Swin‑Pose 侧重 **金字塔特征融合**，保持卷积式局部细节。  
- Poseur 抛弃 heatmap，创新 **序列回归 + 关键点自适应注意力**，实现端到端可微。  
- Global‑Local Path Networks 将 **Transformer 编码** 与 **轻量解码** 结合，实现高效深度估计。  
- Q‑ViT 关注 **硬件友好** 的 **bit‑width 自适应** 与可微量化，适配边缘设备。  
- TransFuse 将 **自监督破坏‑重建** 与 **Transformer 编码器** 融合，提升跨任务泛化。

---

### 2.2 多模态检索、融合与大规模基准  

| 论文 | 多模态类型 | 关键技术 | 数据/基准 | 贡献 |
|------|------------|----------|-----------|------|
| **TriCoLo: Trimodal Contrastive Loss for Text to Shape Retrieval** | 文本 ↔ 多视图图像 ↔ 3D Shape (voxel) | **大批量对比学习 (Trimodal Contrastive Loss)**，不使用复杂注意力或多任务结构 | Text‑to‑Shape 检索基准（未具体命名） | 证明仅靠 **大批量对比学习** 也可在三模态嵌入上取得优秀检索性能，为后续 **text‑image‑shape** 联合表示奠定基础。 |
| **WebUAV‑3M: A Benchmark for Unveiling the Power of Million‑Scale Deep UAV Tracking** | 视频 (UAV) + 语言描述 + 音频 | **3.3 M 帧、4 500 条视频**，提供 **SATA** 半自动标注、自然语言规格、音频描述；新增 **UTUSC** 场景约束评估协议 | UAV 跟踪社区首个百万级、多模态基准 | 为 **语言/音频驱动的 UAV 跟踪** 开辟新研究方向，附带 43 个代表性追踪器的基准评测。 |
| **ConDor: Self‑Supervised Canonicalization of 3D Pose for Partial Shapes** | 3D 点云（全/部分） | 基于 **Tensor Field Networks (TFNs)** 的 **旋转/平移不变** 编码；自监督约束学习 **canonical pose**；兼具 **共分割** 能力 | 四个新评价指标，实验覆盖完整/部分点云 | 实现 **无标注** 的 3D 形体姿态归一化，打开在 **互联网模型库** 与 **深度传感** 中直接使用的可能。 |
| **Corona KH‑4 Stereo Pipeline (CoSP)** | 旧式全景立体卫星影像 | 使用 **SuperGlue** 深度特征匹配生成 GCP，**时间依赖的相机模型**（修正共线方程）实现严谨几何校正 | 800 k+ Corona 影像，验证 4 000 km² DEM 误差 ~ 4 m | 将 **深度学习特征匹配** 与 **传统摄影测量** 结合，提供历史遥感数据的大规模 DEM 生产流水线。 |

**共性**：所有工作均关注 **跨域信息对齐**（文本‑形状、语言‑音频‑视频、3D‑姿态、历史影像‑现代影像），并通过 **对比学习**、**自监督破坏‑重建** 或 **几何约束 + 深度匹配** 实现 **无或极少人工标注** 的高质量表征。

**差异化**  
- TriCoLo 侧重 **三模态统一嵌入**，利用 **大批量对比** 消除注意力模块的必要性。  
- WebUAV‑3M 将 **语言/音频** 引入 UAV 跟踪，提出 **UTUSC** 场景细分评估，扩大了多模态跟踪的评测维度。  
- ConDor 用 **等变网络** 直接输出 **canonical pose**，并实现 **零监督的部件共分割**。  
- CoSP 通过 **SuperGlue** 自动匹配并通过 **时间依赖相机模型** 达到亚像素级精度，面向历史影像的 **大尺度 DEM** 生成。

---

### 2.3 自监督与低标注学习  

| 论文 | 场景 | 关键自监督机制 | 主要实验 |
|------|------|----------------|----------|
| **Self‑Supervised Deep Blind Video Super‑Resolution** | 视频盲 SR（未知模糊核） | 从 LR 视频生成**辅助配对**（采用视频 SR 的图像形成模型），联合 **blur kernel 估计** 与 **HR 视频恢复**；加入 **光流估计** 融合相邻帧信息 | 在 Benchmarks 与真实视频上均超越 SOTA，展示无监督 SR 的可行性。 |
| **PT4AL: Using Self‑Supervised Pretext Tasks for Active Learning** | 主动学习（分类、分割） | 预训练 **旋转预测** 等简单自监督任务；利用预文本任务的 **loss 作为难度指标**，先按难度划分批次，再在每批次中挑选 **最大不确定性** 样本标注 | 在 CIFAR‑10、Caltech‑101、ImageNet、Cityscapes 上显著提升标注效率，亦能处理 **类别不平衡** 与 **cold‑start** 场景。 |
| **TransFuse**（已在 2.2） | 图像融合 | 三种 **破坏‑重建** 任务（非线性像素、亮度、
