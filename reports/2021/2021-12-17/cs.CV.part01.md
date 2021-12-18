# 2021-12-17 · cs.CV · Part 1/1

> 论文数：48 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑12‑17 计算机视觉（cs.CV）每日研究动态报告**  
*共计 48 篇论文（第 1/1 部分），涉及图像恢复、三维重建、Transformer 应用、合成数据与域适应、医学/生物视觉、跨模态、多模态感知以及公平与隐私等热门方向。以下对每篇工作进行结构化梳理，先归类共性，再逐篇点出创新点与实验亮点。报告严格基于摘要内容，未进行任何臆测。*  

---

## 1. 热点方向概览

| 方向 | 涉及论文（编号） | 研究焦点 |
|------|-------------------|----------|
| **图像恢复与编辑** | 1, 6, 19, 24, 28, 31, 37, 41, 43 | 基于 U‑Net、卷积‑Transformer、Kernel 生成、零样本多帧去噪、知识蒸馏、隐式表面、事件摄像头去噪、光场渲染 |
| **三维点云/几何重建** | 8, 10, 15, 20, 37, 41 | CAD 逆向、几何感知隐式、全 Transformer 注册、动态稀疏卷积攻击、Patch‑Warping、事件噪声抑制 |
| **Transformer 与大模型** | 5, 9, 15, 19, 28, 32, 33, 42, 43, 45 | 编码‑压缩‑分类统一、低资源对比预训练、深度信息交互、零样本多帧恢复、像素蒸馏、视频‑语言对齐、全局可解释、实时跟踪、光场渲染、单尺度 ViT |
| **合成数据、仿真与域适应** | 3, 8, 14, 26, 34, 40 | 人体合成生成器、CAD 圆柱逆向、事件相机仿真、混凝土裂缝分割、6D 位姿合成‑实测、PRM‑增强计数 |
| **跨模态 / 多模态感知** | 2, 9, 11, 12, 22, 32, 39 | 全光子极化 ToF、资源受限对比预训练、二维/三维医学自监督、听力图解读、最优传输蒸馏、实体提示、移动端动作识别 |
| **医学/生物视觉** | 11, 12, 25, 35, 33 | 医学自监督、听力图自动读取、微化石度量学习、半监督医学分割、全局解释在视网膜图像上 |
| **人体姿态、交互与公平** | 3, 7, 16, 23, 44, 47, 48 | 合成人体数据增强、印度人脸工具审计、骨骼动作自注意、HOI 蒸馏、交叉模型伪标签、去偏蒸馏、异构图少样本检测 |
| **可解释性与隐私** | 7, 18, 31, 33, 47 | 种族/性别偏差审计、AAL 隐私技术综述、水印嵌入、全局解释、蒸馏去偏 |
| **轻量化/效率** | 21, 28, 42, 46, 45 | 自适应激活函数、像素蒸馏、Exemplar Transformer 实时跟踪、ROI 适应子采样、单尺度 ViT 目标定位 |

> **总体趋势**：2021 年底，Computer Vision 研究正从“大模型—海量数据”逐步转向**资源高效**（低算力、少数据）和**多模态融合**（视觉‑语言‑极化‑事件），并且**合成/仿真数据**与**跨域适应**成为提升模型普适性的关键手段。同时，**公平、隐私与可解释性**受到更多关注，出现专门审计与去偏方法。

---

## 2. 代表性工作细分

### 2.1 图像恢复与编辑

| 编号 | 题目 | 方法亮点 | 任务与数据 | 关键实验/结果 |
|------|------|-----------|------------|---------------|
| **1** | *Image Inpainting Using AutoEncoder and Guided Selection of Predicted Pixels* | 类 U‑Net 结构，提取多尺度特征；在输出图像中用复原像素直接替换受损像素（guided selection）。| 图像缺失区域填补 | 在多种传统基线上实现更高质量恢复，实验显示视觉质量优于传统方法。 |
| **6** | *Procedural Kernel Networks* | 轻量 CNN 在低分辨率上生成传统滤波器或算法参数；实现 **kernel‑as‑output** 的端到端学习，显著降低内存/计算。| 去噪、去马赛克、上采样等低层任务 | 在移动端实现高效图像处理，提升传统算法性能；统一框架解释了多种已有低层恢复方法。 |
| **19** | *SiamTrans: Zero-Shot Multi-Frame Image Restoration* | 预训练 Siamese Transformers（时空注意层 + 自注意层）实现 **零样本** 多帧去雨/去雪/去摩尔纹；硬补丁精炼提升细节。| 多帧视频去噪 | 在三大低层任务上超越监督学习基线，展示跨任务零样本能力。 |
| **24** | *Weakly Supervised Semantic Segmentation via Alternative Self-Dual Teaching* | 将分类与掩码细化统一为单一网络；提出 **Alternative Self‑Dual Teaching (ASDT)**，用 PWM 脉宽调制交替蒸馏两个教师分支的知识。| 弱监督语义分割（图像级标签） | 在 PASCAL VOC 2012、COCO‑Stuff 10K 上取得 SOTA，显著降低计算与参数冗余。 |
| **28** | *Pixel Distillation* | 第一次将 **KD 拓展到输入像素层**，通过 **Input Spatial Representation Distillation (ISRD)** 将大图像的空间知识转移至小图像；构建 **Teacher‑Assistant‑Student (TAS)** 框架，实现网络结构与图像分辨率双向压缩。| 分类、目标检测 | 在 ImageNet、COCO 上实现同等或更好精度的同时，显著降低带宽与计算；对检测加入 **AFP**（Aligned Feature for Preservation）保持特征对齐。 |
| **31** | *Watermarking Images in Self-Supervised Latent Spaces* | 将水印嵌入自监督预训练网络的潜在空间，利用数据增强实现 **分辨率无关**、对旋转、裁剪、JPEG 等多种攻击的鲁棒性。| 图像水印嵌入 | 在零比特与多比特任务上均优于现有方法，代码公开。 |
| **37** | *Improving neural implicit surfaces geometry with patch warping* | 在隐式表面优化中加入 **patch‑wise warping**（基于占据率与法线）并使用 **SSIM** 进行多视图一致性约束；处理可视性与遮挡的加权机制。| 多视图 3D 重建（DTU、EPFL） | 超过 20% 的几何误差提升，跑在无监督设置下也优于最先进方法。 |
| **41** | *Neuromorphic Camera Denoising using Graph Neural Network-driven Transformers* | 结合 **EventConv**（基于 GNN 的时空消息传递）与 **Transformer** 对事件流像素级判别噪声；提出 **KoGTL** 生成近似真实标签的标注方案。| 事件摄像机噪声抑制 | 在自建噪声数据集和公开数据集上分别提升 8.8% 的滤波准确率。 |
| **43** | *Light Field Neural Rendering* | 双阶段 **Transformer**：先沿极线聚合特征，再沿参考视图聚合，实现稀疏视角下的 **view‑dependent** 效果；加入几何约束实现隐式几何学习。| 新视角合成（前向、360° 场景） | 在多个基准上明显领先，尤其在强视角依赖场景上优势显著。 |

> **共性**：多数工作围绕 **Transformer/自注意力** 或 **轻量化 CNN** 进行特征提取；在 **多帧/多视角** 或 **跨分辨率** 场景中加入 **时空/跨模态一致性约束**（如 19‑SiamTrans 的时空注意、37‑PatchWarp 的多视图 SSIM、41‑GNN‑Transformer 的事件时间关联），显著提升了对细粒度信息的捕捉能力。

### 2.2 三维点云与几何逆向

| 编号 | 题目 | 方法亮点 | 任务/数据 | 关键实验 |
|------|------|----------|-----------|----------|
| **8** | *Point2Cyl: Reverse Engineering 3D Objects from Point Clouds to Extrusion Cylinders* | 先做点级分割 + 基部/柱体标签 + 法线预测，再以 **闭式可微分** 公式估计圆柱参数；针对 CAD 常用的 **extrusion‑cylinder** 表示。| 点云 → CAD 圆柱序列（Fusion Gallery、DeepCAD） | 在两大 CAD 数据集上取得最佳分解精度，演示了逆向编辑潜力。 |
| **10** | *Domain Adaptation on Point Clouds via Geometry-Aware Implicits* | 引入 **自监督几何隐式**（unsigned distance field）保持几何信息，利用 **geometry‑aware implicits** 抹平源/目标域差异；提供 **自适应 unsigned distance** 估计策略。| 点云跨域（PointDA‑10、GraspNet） | 超越基于对抗对齐的 SOTA，尤其在噪声与稀疏情况下表现更稳。 |
| **15** | *Full Transformer Framework for Robust Point Cloud Registration with Deep Information Interaction* | 新的 **Deep Interaction Transformer (DIT)**：① Point Cloud Structure Extractor (PSE) 捕获全局结构；② 深层窄宽 Point Feature Transformer (PFT) 加强跨点云的信息交互并加入位置编码；③ 基于三角化描述子的 **Geometric Matching‑based Correspondence Confidence Evaluation (GMCCE)** 评估内点置信度。| 点云配准（噪声、部分重叠） | 在多种噪声/遮挡条件下显著超越现有 Transformer/Deep Learning 基线。 |
| **20** | *Dynamics‑aware Adversarial Attack of 3D Sparse Convolution Network* | 针对 **输入依赖执行** 的稀疏卷积网络提出 **Leaded Gradient Method (LGM)**，重新计算梯度以考虑架构动态变化，解决 “滞后梯度” 问题。| 对点云分割/分类的对抗攻击（ScanNet、S3DIS） | 与动态盲目方法相比，mIoU 平均下降约 20%，在多数据集上取得更强攻击成功率。 |
| **37**（已列） | *Improving neural implicit surfaces geometry with patch warping* | 通过跨视图 **patch warping** 强化隐式表面几何一致性。| 多视图 3D 重建 | 参考基准提升 20%+。 |
| **41**（已列） | *Neuromorphic Camera Denoising using GNN‑Transformer* | 同时涉及点云（事件）层面的时空噪声抑制。| 事件流去噪 | 8.8% 准确率提升。 |

> **共性**：在点云/几何任务中，**全 Transformer 结构**（15）和 **几何感知隐式表示**（10）成为提升鲁棒性的主要思路；**可微分几何参数化**（8）让逆向工程更直接可编辑；**对抗攻击**（20）提醒了稀疏卷积网络在实际部署中的安全隐患。

### 2.3 Transformer 与大模型（资源/效率/跨模态）

| 编号 | 题目 | 方法核心 | 资源/任务 | 实验亮点 |
|------|------|----------|-----------|----------|
| **5** | *Towards End-to-End Image Compression and Analysis with Transformers* | 将 ViT 前端的 **patchify** 替换为轻量卷积编码器，产生 **压缩特征**；特征聚合模块把压缩特征与 Transformer 中间特征融合后送去解码器重构；两步训练实现 **率‑失真‑精度** 三目标优化。| 云端图像分类（压缩后直接分类） | 同时提升压缩质量和分类精度，超越传统编解码＋分类组合。 |
| **9** | *Contrastive Vision‑Language Pre‑training with Limited Resources* | 通过 **ZeroVL**：① 仅 14M 公共数据 + 8 V100 GPU；② 提出 **资源‑友好** 的对比学习技巧；③ 再额外采集 100M 网页数据验证可扩展性。| V‑L 对齐（对比 CLIP/ALIGN） | 在大规模（100M）上匹配或超越 SOTA；在小规模（14M）上提供可复现基线。 |
| **15**（已列） | *Full Transformer Framework for Robust Point Cloud Registration* | 完全基于 Transformer 的点云配准框架，解决特征模糊、
