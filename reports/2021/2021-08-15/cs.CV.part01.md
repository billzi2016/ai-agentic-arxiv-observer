# 2021-08-15 · cs.CV · Part 1/1

> 论文数：34 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2021‑08‑15 cs.CV 研究动态报告  
**（共 34 篇论文）**  

> 本报告严格依据各篇摘要撰写，所有模型、数据集、方法名称均保留原文英文。旨在为 **非专业读者** 说明当日计算机视觉领域的主要技术走向、代表性创新以及可能的研究趋势。

---

## Ⅰ. 当日研究热点概览  

| 热点方向 | 涉及论文（篇号） | 关键技术关键词 |
|----------|-------------------|----------------|
| **3D 目标检测与跨域适应** | 3, 7, 8, 13 | 半监督伪标签、伪标签去噪、向量分解、语义点生成 |
| **弱/自监督学习与跨模态生成** | 2, 12, 15, 25, 14, 29, 31 | Few‑shot、对比学习、双向注意力、条件 VAE、事件相机、偏振摄像 |
| **Transformer 与新型网络结构** | 16, 17, 6, 30 | 双塔 Transformer、分类‑自由提议、粒度蒸馏、动态通道搜索 |
| **医学影像与不确定性评估** | 1, 19, 22, 20 | 算法展开、密‑稀训练、非参数贝叶斯、双眼相关 |
| **数据集/基准建设** | 21, 24, 23, 26, 33 | 视频对象填补基准、声呐碎片分割、在线持续学习、航空多标签自适应、索引式模式识别 |
| **可解释/可信模型** | 32, 11, 9, 34 | 边框约束学习、张量回归、时间一致性检测、对比度自适应直方图均衡 |
| **工业/应用场景** | 18, 5, 4, 8, 13, 14, 31 | 纺织缺陷、手写字符、无监督光谱重建、域不变特征、姿态估计等 |

> **共性**：在标注成本高、跨域迁移困难的任务（3D 检测、医学成像、跨模态生成）中，**伪标签质量提升、对比/自监督学习、结构化先验（物理模型、几何先验）** 成为突破口；与此同时，**Transformer 与轻量化搜索** 再次成为提升统一表示能力的主流手段。

---

## Ⅱ. 3D 视觉与跨域适应  

### 1. 代表性工作  

| 篇号 | 题目 | 任务 | 创新点 | 数据集 / 实验 |
|------|------|------|--------|----------------|
| **3** | *Semi-supervised 3D Object Detection via Adaptive Pseudo-Labeling* | 室外点云 3D 检测 | - **Adaptive Class Confidence Selection (ACCS)** 动态筛选高置信度伪标签<br>- **Holistic Point Cloud Augmentation (HPCA)** 对未标记点云做整体增强，提高鲁棒性 | KITTI（检测指标） |
| **7** | *ST3D++: Denoised Self‑training for Unsupervised Domain Adaptation on 3D Object Detection* | 跨域 3D 检测（源→目标） | - 先验 **Random Object Scaling (ROS)** 缓解尺度偏差<br>- **Hybrid Quality‑aware Triplet Memory** 提升伪标签质量<br>- **Curriculum Data Augmentation** 与 **Source‑assisted Training** 抑制噪声梯度 | Waymo → KITTI / Lyft / nuScenes（AP₃D 提升 9.6%~38%） |
| **8** | *Vector‑Decomposed Disentanglement for Domain‑Invariant Object Detection* | 域适应目标检测（单/复合目标） | - **向量分解** 将特征划分为域不变与域特有两部分<br>- 差分操作放大 domain‑specific 与 domain‑invariant 的差距，促使不变特征更纯粹 | 四种单目标域迁移场景、复合目标实验（≈4%提升） |
| **13** | *SPG: Unsupervised Domain Adaptation for 3D Object Detection via Semantic Point Generation* | LiDAR 3D 检测跨域 | - 在预测前景区域 **生成语义点**，弥补 occlusion、低反射等导致的点云缺失<br>- 将生成点并入原点云，直接喂给检测器（PointPillars / PV‑RCNN） | Waymo DA、KITTI、Waymo Open Dataset（均显著提升） |
| **19** | *Multi‑Slice Dense‑Sparse Learning for Efficient Liver and Tumor Segmentation* | 3D 医学分割（肝脏/肿瘤） | - **Dense‑Sparse 训练流**：密集相邻切片 + 稀疏相邻切片 双路输入，强化跨切片信息<br>- **2.5D nnU‑Net** 采用 depthwise separable 卷积，实现轻量化 | LiTS 数据集（显著提升） |

### 2. 共同技术趋势  

1. **伪标签质量控制** 是当前半监督/自监督 3D 检测的核心。ACCS、ROS、Triplet Memory、语义点生成等手段均指向“去噪+增强”。  
2. **跨域先验融合**：从物体尺度（ROS）到前景语义点（SPG），再到显式的向量分解（8），研究者倾向于在网络结构层面嵌入 domain‑invariant 信息，而不是仅靠对抗学习。  
3. **轻量化 3D 网络**（如 2.5D nnU‑Net）正在与高精度需求并行发展，满足算力受限的实际部署。  

> **值得关注**：未来可能出现 **统一的伪标签生成框架**，结合尺度、语义、向量分解多层次噪声抑制，同时兼容点云、图像、雷达等多源输入。

---

## III. 弱监督 / 自监督 与跨模态生成  

### 1. 细粒动作、时序与多视角学习  

| 篇号 | 题目 | 任务 | 关键方法 | 数据集 / 结果 |
|------|------|------|----------|----------------|
| **2** | *Few‑Shot Fine‑Grained Action Recognition via Bidirectional Attention and Contrastive Meta‑Learning* | 仅几张样本的细粒子动作识别 | - **Bidirectional Attention Module (BAM)**：自上而下任务驱动 + 自下而上显著刺激，捕捉细微时空区域<br>- **Contrastive Meta‑Learning (CML)**：在每个 meta‑episode 中利用全部潜在对比对，提升在低类间差异数据上的判别力 | 两大细粒动作数据集（SOTA） |
| **12** | *Temporal Action Segmentation with High‑level Complex Activity Labels* | 只给整体活动标签的动作分段 | - **Constituent Action Discovery (CAD)**：通过 activity classification 让网络学习 **有限的潜在动作原型**，并用 Hungarian 匹配把原型对齐到真实动作标签<br>- **全局匹配** 允许跨活动共享动作 | 多种视频数据集（首次仅高层标签即可实现分段） |
| **15** | *Self‑supervised Contrastive Learning of Multi‑view Facial Expressions* | 多视角表情识别 | - 两阶段：自监督对比学习生成 **视角不变特征** → 有监督微调<br>- 在 KDEF、DDCF 上取得 SOTA | KDEF、DDCF（跨角度鲁棒） |
| **25** | *SSH: A Self‑Supervised Framework for Image Harmonization* | 图像融合颜色匹配 | - **双流表示融合**：前景/背景分别抽取特征，解决遮挡问题<br>- **无监督数据增广**：3D LUT 颜色查表 + 随机裁剪产生伪 GT 组合 | 多种合成与真实调和数据（超越已有方法） |

#### 2. 跨模态生成  

| 篇号 | 题目 | 跨模态 | 创新点 | 实验 |
|------|------|--------|--------|------|
| **14** | *Audio2Gestures: Generating Diverse Gestures from Speech Audio with Conditional VAEs* | 音频 → 手势 | - **双码结构**：shared latent 捕捉 audio‑motion 同步；motion‑specific latent 捕捉多样性<br>- **Mapping Network + BicycleGAN 约束 + Diversity Loss** 解决 VAE 训练难点 | 3D/2D 手势数据集（运动多样性与真实感提升） |
| **29** | *EventHPE: Event‑based 3D Human Pose and Shape Estimation* | 事件流 → 3D 姿态/形状 | - 两阶段：**FlowNet**（无监督光流） → **ShapeNet**（姿态/形状）<br>- **Flow Coherence Loss** 确保光流与形状流的一致性 | DHP19 + 自建事件姿态数据集（领先） |
| **31** | *Human Pose and Shape Estimation from Single Polarization Images* | 偏振图 → 姿态/形状 | - **Polar2Normal** → 高精度表面法线<br>- **Polar2Shape** 将法线与偏振图一起恢复人体形状<br>- 构建 **PHSPD** 数据集（>500k 帧） | PHSPD、SURREAL（显著精度提升） |

#### 3. 共同趋势  

- **对比/度量学习**（BAM、CML、CL‑MEx）在缺乏细粒标签的场景中表现出强大的特征分离能力。  
- **跨模态解耦**（Audio2Gestures、EventHPE、Polar2Shape）通过将**共享/专有**潜在空间分离，成功捕获“一对多”映射的多样性。  
- **少标注学习**（Few‑Shot、CAD）正从“只要有标签”转向“仅需弱标注或高层标签”，降低数据收集成本。  

> **展望**：当视觉模型能够 **统一处理音频、事件、偏振、RGB** 等多源信号时，跨模态生成与理解将进入“统一表征 + 可解释分解”的新阶段。

---

## IV. Transformer、蒸馏与网络结构创新  

| 篇号 | 题目 | 核心贡献 | 亮点 |
|------|------|----------|------|
| **16** | *SOTR: Segmenting Objects with Transformers* | 用 Transformer 直接生成实例分割掩码 | - **Twin‑Transformer**（行/列注意）资源高效<br>- 与 FPN、CNN 主干轻松融合，实现 COCO SOTA | 代码公开 |
| **17** | *Learning Open‑World Object Proposals without Learning to Classify* | “分类‑自由”目标提议网络 OLN | - 只学习 **objectness**（中心度 + IoU）而不依赖类别标签<br>- 在 COCO、RoboNet、Object365、EpicKitchens 上均显著提升跨类/跨域提议质量 | 适用于长尾检测 |
| **6** | *Multi‑granularity for knowledge distillation* | 学生网络的多粒度知识蒸馏 | - **Self‑analyzing 模块** 自动识别教师网络的多种教学模式<br>- **Stable Excitation Scheme** 让监督更稳健<br>- 可插拔至任意蒸馏框架 | 基准提升 0.58%‑1.08% |
| **30** | *CONet: Channel Optimization for Convolutional Neural Networks* | 自动化 **通道数** 搜索 | - **Rank / Rank‑Average‑Slope** 两种训练信息度量，引导动态 up/down scaling<br>- 在 CIFAR‑10/100、ImageNet 上显著提升效率/精度 | 代码公开 |

### 关键趋势  

1. **轻量化 Transformer**：SOTR 通过行列交叉注意降低计算复杂度，证明 Transformer 在实例分割等高分辨率任务上已不是“仅用于自然语言”。  
2. **去分类化目标提议**：OLN 的“纯 objectness”思路为 **开放世界** 检测（Open‑World Detection）提供了新的训练目标，避免了类别偏见。  
3. **蒸馏粒度细分**：多粒度蒸馏表明学生网络对教师的学习可以是 **多层次、可解释** 的，而非单一的 logits 匹配。  
4. **结构搜索的可解释度**：CONet 通过训练期间的 “信息累积” 曲线决定通道规模，提供了相较于离散搜索更细腻的调优手段。  

> **未来可能**：将 **多粒度蒸馏** 与 **通道自适应搜索** 结合，形成 **自适应压缩 Transformer**，兼顾高效与精度。

---

## V. 医
