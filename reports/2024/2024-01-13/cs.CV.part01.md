# 2024-01-13 · cs.CV · Part 1/1

> 论文数：24 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑01‑13   cs.CV 当日研究动态报告**  
（共 24 篇论文，按主题结构化归纳，力求全面、精准、面向非专业读者的科普说明）

---

## 一、热点方向概览

| 方向 | 关键技术 | 代表性任务 | 主要数据集/实验平台 |
|------|----------|-----------|-------------------|
| **1️⃣ 视觉‑中心 3D 感知 & 点云处理** | 单目/多模态特征融合、点云补全、跨域适配、半监督分割 | 3D 目标检测、占用预测、路面/建筑体量测、点云语义分割、卫星视频 SR | nuScenes、OpenOccupancy、Occ3D、S3DIS、ScanNet‑V2、Semantic3D、SemanticKITTI、卫星视频自建 |
| **2️⃣ Transformer 与大模型在 CV 的渗透** | Vision Transformer、跨模态 CLIP、Diffusion、注意力模块、知识蒸馏 | Re‑ID、Few‑Shot 分类、OOD 检测、跨域 BEV、脑龄预测、图像取证 | Market1501、MARS、MVTec AD、CASIA‑v2.0、COCO、ImageNet、公开医学 MRI 数据 |
| **3️⃣ 图像取证、伪造检测与安全** | 多域特征提取、轻量化双分支网络、数据集构建、对抗鲁棒性 | 拼接定位、拼接检测、DeepFake/篡改检测 | CASIA‑v2.0、CASIA‑v2.0+自建 splice 数据、公开多媒体取证基准 |
| **4️⃣ 数据高效/弱标注学习** | 零标注/少标注学习、弱标签聚类、边缘增强、零样本学习 | 农业耕地划分、图像分类、视频文字追踪、建筑能耗测量 | Africa‑cropland、CIFAR‑10、CALTECH‑101、ICDAR‑15‑video、ArTVideo |
| **5️⃣ 交叉模态/多任务融合** | 视觉‑语言知识图谱、双视角数据幻化、跨模态对齐 | 虚拟头像情感映射、跨域 BEV、跨模态 Re‑ID、图像‑文本检索 | DEAP、CLIP、OpenOccupancy、多任务数据增强方案 |

> **科普小贴士**：  
> - **点云**是激光雷达（LiDAR）产生的三维坐标集合，常用于自动驾驶的环境感知。  
> - **Transformer**最初用于自然语言，近年来凭借自注意力机制在视觉任务中实现了“通用特征”，推动了跨模态、跨任务的统一模型。  
> - **图像取证**指检测和定位图像被篡改的痕迹，关键在于捕捉微弱的压缩或拼接痕迹。  

---

## 二、代表性工作细分

### 1️⃣ 视觉‑中心 3D 感知 & 点云处理

| 编号 | 论文标题 | 关键贡献 | 方法亮点 | 任务场景 & 实验 |
|------|----------|----------|----------|----------------|
| **[1]** | *3D Object Detection and High‑Resolution Traffic Parameters Extraction Using Low‑Resolution LiDAR Data* | 仅用单个低分辨率 LiDAR 完成 3D 检测并自动生成交通参数（车速、加速度等）。 | - **点云补全（PCC）**：基于点密度预测缺失区域；<br>- **Zero‑shot 学习**检测车辆/行人，无需标注 3D 框；<br>- 利用 2D 包围框＋高度信息逆推出 3D 包围框，实现全自动。 | 交通流量监测、城市规划；在公开路面数据上展示了自动生成高精度交通参数的可行性。 |
| **[4]** | *Domain Adaptation for Large‑Vocabulary Object Detectors* | 解决大词汇目标检测器在跨域时的类别识别问题。 | - **KGD（Knowledge Graph Distillation）**：从 CLIP 中抽取视觉/文本隐式知识图谱；<br>- 两阶段：KG 抽取 → KG 封装，分别对检测器的定位与分类进行知识迁移。 | 在 COCO、LVIS 等多类检测基准上均取得显著提升，验证了“视觉‑语言知识图谱+检测器”组合的有效性。 |
| **[5]** | *Class‑Imbalanced Semi‑Supervised Learning for Large‑Scale Point Cloud Semantic Segmentation via Decoupling Optimization* | 针对点云数据的长尾类别和少标注问题提出去耦优化框架。 | - **两轮伪标签生成**确保头尾类均被抽样；<br>- **Multi‑class Imbalanced Focus Loss**自适应加权；<br>- **特征‑分类器交替训练**，分类器在固定特征上重新校准。 | 在 S3DIS、ScanNet‑V2、Semantic3D、SemanticKITTI 上 1% 标注实验均超越前沿，尤其对少数类（如柱子、栏杆）提升显著。 |
| **[8]** | *UniVision: A Unified Framework for Vision‑Centric 3D Perception* | 第一次把 **占用预测** 与 **目标检测** 在同一网络中统一训练，提供统一的 2D‑3D 特征转换。 | - **显式‑隐式视图变换**实现 2D↔3D 特征互补；<br>- **局部‑全局特征提取与融合**适配体素 & BEV（鸟瞰视图）；<br>- **多任务数据增强**与 **渐进损失权重**提升训练稳定性。 | 在 nuScenes（检测 & LiDAR 分割）、OpenOccupancy、Occ3D 上均刷新 SOTA，mIoU 与 NDS 均提升约 1.5‑1.8%。 |
| **[19]** | *Deep Blind Super‑Resolution for Satellite Video* | 首个针对卫星视频的 **盲 SR**（无需预设降采样模型），兼顾时序信息与像素级模糊估计。 | - **多尺度可变形卷积**聚合临近帧；<br>- **可变形注意力**依据像素模糊程度动态加权；<br>- **金字塔空间变换**让特征在多尺度上自适应。 | 在自建卫星视频数据集（模拟 & 实际）上对比非盲 SR 方案，PSNR/SSIM 均有 0.4‑0.6dB 提升。 |
| **[22]** | *DA‑BEV: Unsupervised Domain Adaptation for Bird's Eye View Perception* | 首个 **无监督** 跨域相机‑only BEV 框架，解决不同城市/天气数据的迁移难题。 | - **Query‑Based Adversarial Learning (QAL)** 与 **Query‑Based Self‑Training (QST)**，分别在 Image‑View 与 BEV 特征间互相约束；<br>- 通过查询向量捕获跨视图共享信息，提升领域对齐。 | 在 nuScenes→KITTI、Waymo→nuScenes 迁移实验中，3D 检测 AP 提升 3‑5%。 |

### 2️⃣ Transformer 与大模型在 CV 的渗透

| 编号 | 论文标题 | 关键贡献 | 方法亮点 | 任务 & 数据 |
|------|----------|----------|----------|------------|
| **[3]** | *Transformer for Object Re‑Identification: A Survey* | 系统梳理 **Transformer** 在 **Re‑ID**（行人、车辆、动物）全谱的进展，提出 **UntransReID** 作为统一基线。 | - 分类四大子任务：Image/Video‑ReID、少样本 ReID、跨模态 ReID、特殊场景 ReID（如动物）；<br>- **UntransReID** 采用纯 Transformer 编码器 + 匹配头，兼容监督/无监督。 | 在 Market1501、MARS、Animal‑ReID 基准上均刷新 SOTA。 |
| **[4]**（已在 3D 感知中出现） | *Domain Adaptation for Large‑Vocabulary Object Detectors* | 利用 **CLIP** 隐式知识图谱对检出器进行跨域适配，展示了 **Vision‑Language 基础模型** 在检测领域的迁移潜力。 |
| **[14]** | *Dual‑View Data Hallucination with Semantic Relation Guidance for Few‑Shot Image Recognition* | 通过 **语义关系** 引导 **双视图（实例‑原型）** 数据幻化，显著提升 few‑shot 分类的多样性与鲁棒性。 | - **实例视图**：局部语义相关注意力 + 全局语义特征融合；<br>- **原型视图**：语义感知度量生成稳定原型并进行大规模采样。 | 在 miniImageNet、tieredImageNet、CUB‑200-2011 上，5‑way‑1‑shot Top‑1 提升 1‑2%。 |
| **[16]** | *Exploring Adversarial Attacks against Latent Diffusion Model from the Perspective of Adversarial Transferability* | 研究 **Diffusion**（LDM）对抗样本的 **迁移性**，提出在 MC‑based 攻击中挑选 **更平滑的时间步 surrogate**，提升攻击成功率。 | - 通过理论分析解释平滑模型为何更易转移；<br>- 实验验证在 Stable Diffusion、Stable Diffusion‑XL 上均显著提升。 | 对 LDM 生成图像的安全防护提供了新的威胁模型。 |
| **[23]** | *NODI: Out‑Of‑Distribution Detection with Noise from Diffusion* | 首次将 **Diffusion 噪声向量** 作为 OOD 评分的全局信息来源，兼容多种 **Encoder**（ResNet、ViT、MAE）。 | - 推导闭式解 “stable point”，无需额外网络；<br>- 在 OpenOOD 基准上超越所有传统 OOD 方法，MAE‑Encoder 上提升 3.5%。 | 对部署模型的安全监控、异常检测具备直接落地价值。 |
| **[24]** | *Triamese‑ViT: A 3D‑Aware Method for Robust Brain Age Estimation from MRIs* | 将 **ViT** 迁移到 3D 医学影像，通过 **三视角 ViT**（轴、冠、矢状）实现 3D 信息捕获。 | - 三个方向的 ViT 并行训练，随后**注意力图融合**得到类 3D‑Attention；<br>- 通过 2D‑Attention 合成 3D 解释图，帮助临床解释。 | 在 1351 例 MRI 数据上 MAE=3.84，Spearman‑r=0.90，显著优于 3D‑ResNet。 |
| **[21]** | *Attention Modules Improve Modern Image‑Level Anomaly Detection: A DifferNet Case Study* | 在 **DifferNet**（基于 Flow‑based 模型的无监督异常检测）中嵌入 **SENet/CBAM** 注意力模块，提升小缺陷检测能力。 | - 通过 **AttentDifferNet** 在 MVTec AD、InsPLAD‑fault、Semiconductor Wafer 三大数据集上 AUC 提升约 1‑2%。 | 说明 **注意力** 在无监督视觉检验中的普适价值。 |

### 3️⃣ 图像取证、伪造检测与安全

| 编号 | 论文标题 | 关键贡献 | 方法亮点 | 数据 & 实验 |
|------|----------|----------|----------|------------|
| **[9]** | *A Visually Attentive Splice Localization Network with Multi‑Domain Feature Extractor and Multi‑Receptive Field Upsampler* | 首次将 **RGB、边缘、深度** 三域特征通过 **视觉注意力** 融合，实现高精度拼接定位。 | - **VA‑MDFE**：多域注意力特征抽取；<br>- **VA‑DS**：自适应下采样；<br>- **VA‑MRFU**：多感受野上采样提升细粒度定位。 | 在 CASIA‑v2.0 上 IoU=0.851、F1=0.9195、AUC=0.8989，显著领先。 |
| **[10]** | *Towards Effective Image Forensics via A Novel Computationally Efficient Framework and A New Image Splice Dataset* | **双分支轻量框架** + **新建拼接数据集（代码生成+手工编辑）**，兼顾空间特征与压缩痕迹。 | - 空间分支：轻量 CNN 捕获局部纹理；<br>- 压缩分支：直接使用原始分辨率的 JPEG 双压缩信息；<br>- 两分支通过 **score‑fusion** 产生最终判决。 | 综合自建数据 + CASIA‑v2.0，整体准确率 93.8%，优于同类深度模型。 |
| **[11]** | *Datasets, Clues and State‑of‑the‑Arts for Multimedia Forensics: An Extensive Review* | 全面梳理 **多媒体取证** 数据集、篡改线索、主流 DL 架构及各子任务 SOTA。 | - 列举 30+ 公共数据集（DeepFake、Splice、Copy‑Move 等）；<br>- 对比 **CNN、Transformer、GNN** 等在取证任务中的表现；<br>- 指出 **跨模态证据融合** 与 **可解释取证** 的研究空白。 | 为后续研究提供路线图与基准选型指南。 |

### 4️⃣ 数据高效/弱标注学习

| 编号 | 论文标题 | 关键贡献 | 方法亮点 | 场景/实验 |
|------|----------|----------|----------|----------|
| **[12]** | *Weak Labeling for Cropland Mapping in Africa* | 用 **无监督聚类** 精炼全球弱标签，再结合极少人工标注，实现耕地精准分割。 | - 先聚类生成 **负标签**（不耕地），再与 33 条人工正标签一起训练；<br>- 采用 **语义一致性约束**提升标签质量。 | F1 从 0.53 提升到 0.84，展示弱标签 + 聚类在资源匮乏地区的潜力。 |
| **[13]** | *Image edge enhancement for effective image classification* | 将 **高通边缘增强** 与原始图像融合，提升分类器的细粒度特征感知。 | - 基于 **高增益滤波**提取边缘；<br>- 与原图拼接形成 **增强通道**；<br>- 在 CIFAR‑10、CALTECH‑101 上对 ResNet‑18、LeNet‑5、CNN‑9 均提升 1‑2% 精度并加速收敛。 |
| **[15]** | *GoMatching: A Simple Baseline for Video Text Spotting via Long and Short Term Matching* | 将 **查询‑based 长短期匹配**（Transformer）引入视频文字追踪，实现 **高精度+低计算** 的统一框架。 | - **Rescoring Head** 为检测结果提供置信
