# 2023-11-04 · cs.CV · Part 1/1

> 论文数：19 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑11‑04 cs.CV 日度研究动态报告**  
（共 19 篇论文）

---

## 一、热点方向概览

| 方向 | 代表性议题 | 关键技术/模型 | 主要实验平台/数据集 |
|------|-----------|--------------|-------------------|
| **自动驾驶与地图表示** | 用更轻量、可获取的地图支撑长期轨迹预测与语义映射 | OpenStreetMap (OSM)、HD‑Map、Octree‑based 隐式特征、LiDAR‑NeRF、Camera‑LiDAR 校准 | nuScenes、KITTI、SemanticKITTI、SemanticPOSS |
| **跨域/开放世界目标检测** | 消除已知/未知类别偏差、无监督域适配 | Unsupervised Domain Adaptation (UDA)、self‑training、proposal‑level adaptation | COCO‑O, LVIS‑O, OpenImages‑O |
| **持续学习 & 少样本学习** | 防止灾难性遗忘、跨域少样本适配、低算力增量训练 | Cross‑level Knowledge Distillation、LoRA + Task Arithmetic、Dual‑Memory Rehearsal、Feature Denoising | BSCD‑FSL、ImageNet‑R、KITTI depth video |
| **生成式模型在艺术/创作** | 多条件控制、二次绘画、降低艺术家工作负担 | Stable Diffusion Reference Only、ControlNet 替代方案 | 自建漫画/动画数据、Line‑art 上色基准 |
| **医学影像报告与诊断** | 多器官掩码引导、热成像分类、蛋白质微图像分割 | COMG、ResNet‑50/VGG‑19 + Kalman Filter、SAM + Prompt | IU‑Xray、MIMIC‑CXR、Cryo‑EM 微图 |
| **专用视觉任务** | 立体匹配、计数、姿态/年龄估计、3D 头模型、动作识别硬件加速 | MC‑Stereo、Anisotropic Gaussian Kernel、AgeFormer、SPHEAR、FPGA‑QHAR | KITTI‑2012/2015、ETH3D、UCF101、UCF24、Pexels‑Age |
| **机器人与交互动画** | 多角色对抗模仿学习、物理驱动角色动画 | Multi‑Agent GAIL、Adversarial Interaction Priors | 打拳、全身武术数据集 |

以上方向在本日稿件中出现频次最高，尤其**地图/语义感知**、**跨域/开放世界检测**以及**持续学习**三大块，分别对应自动驾驶、通用视觉系统与大模型在实际部署中的核心瓶颈。

---

## 二、代表性工作细分

### 1. 自动驾驶与大尺度三维映射

| 论文 | 核心贡献 | 方法亮点 | 场景/任务 | 实验结果 |
|------|----------|----------|-----------|----------|
| **OSM vs HD Maps: Map Representations for Trajectory Prediction** | 首次将 **OpenStreetMap** 作为长期（双倍时长）轨迹预测的地图入力，提出 **扩展感受野 + 交叉口先验** 的策略，使粗糙 OSM 接近 HD‑Map 性能。 | - 将 OSM 转化为图结构特征并喂入预测网络。<br>- 引入交叉口先验提升转弯区域的预测精度。 | 自动驾驶中 **长时程运动预测**（10 s+） | 在多个城市场景中，OSM‑模型的 **误差仅比 HD‑Map 低 5–8 %**，并显著缩短地图准备时间。 |
| **LISNeRF Mapping: LiDAR‑based Implicit Mapping via Semantic Neural Fields for Large‑Scale 3D Scenes** | 提出仅使用 **LiDAR 点云** 的 **隐式神经场**（Octree+MLP）实现大尺度 **语义+几何** 重建，加入 **自监督几何** 与 **伪监督语义** 双端优化。 | - Octree 层级存储隐式特征，兼顾记忆与分辨率。<br>- 使用浅层 MLP 解码 **Signed Distance Function** 与 **语义向量**。<br>- **Map Stitching** 解决内存限制。 | 自动驾驶、机器人 **大范围 3D 语义地图** 构建 | 在 **SemanticKITTI** 与 **SemanticPOSS** 上获得 **mIoU 提升 4.3%**，重建速度比传统体素方法快 2.1×。 |
| **P2O‑Calib: Camera‑LiDAR Calibration Using Point‑Pair Spatial Occlusion Relationship** | 基于 **2D‑3D 边缘点** 提取的 **空间遮挡关系** 实现 **target‑less** 的外参标定，提出 **遮挡引导配对** 降低误匹配。 | - 仅依赖自然场景的几何遮挡，无需人工标定板。<br>- 计算量低，适合实时或在线校准。 | 自动驾驶感知系统的 **多传感器融合** | 在 **KITTI** 上实现 **平移误差 ≤ 2 cm、旋转误差 ≤ 0.1°**，优于同类无标定算法。 |

> **趋势解读**：从传统的高精度 HD‑Map 向 **开源、可获取的 OSM** 转变；隐式神经场正成为 **大规模 LiDAR 语义映射** 的新主流；**遮挡关系** 让标定更“无感”。这些技术为部署在城市级别的大规模自动驾驶系统提供了更低成本、可扩展的解决方案。

---

### 2. 跨域/开放世界目标检测

| 论文 | 核心贡献 | 方法亮点 | 场景/任务 | 实验表现 |
|------|----------|----------|-----------|----------|
| **Proposal‑Level Unsupervised Domain Adaptation for Open World Unbiased Detector** | 将 **Open World Object Detection (OWOD)** 重新表述为 **UDA** 问题，使用 **自监督的前景‑背景划分** 构造源/目标域，借助 **self‑training** 学习域不变特征，实现对未知类别的 unbiased 检测。 | - 将 **已知前景** 与 **高置信背景** 视作 source，**模糊区域** 为 target。<br>- 可插入任意检测框架（Faster‑RCNN、DETR）和 UDA 方法。 | 动态环境下的 **增量检测**（如城市监控） | 在 **OWOD benchmark** 上 **mAP 提升 3.2%**，未见已知/未知类别偏差下降 12%。 |

> **趋势解读**：传统的“先训练后迁移”模式已不能满足 **开放、增量** 的视觉需求；**域适配视角**与 **自训练循环** 正成为解决未知类别偏差的关键思路。

---

### 3. 持续学习 / 跨域少样本学习

| 论文 | 核心贡献 | 方法亮点 | 场景/任务 | 关键结果 |
|------|----------|----------|-----------|----------|
| **Cross‑Level Distillation and Feature Denoising for Cross‑Domain Few‑Shot Classification** | 通过 **cross‑level 知识蒸馏** 将高层语义信息引导到浅层特征，同时 **特征去噪** 降低目标域的特征冗余，提升跨域 FSL 效果。 | - 设计 **层间蒸馏 loss**，浅层学习高层判别。<br>- **Feature Denoising** 在评估阶段减轻过拟合。 | 跨域 **few‑shot**（如从 ImageNet‑R 转到 Sketch） | 在 **BSCD‑FSL** 基准上，1‑shot 提升 **5.44%**，5‑shot 提升 **1.37%**。 |
| **Task Arithmetic with LoRA for Continual Learning** | 采用 **Low‑Rank Adaptation (LoRA)** 与 **任务算术** 直接在 **Transformer** 权重空间进行任务叠加，**无需显式防忘** 机制，仅凭少量记忆（10 样本/类）即可保持旧任务性能。 | - LoRA 参数极小（<1%），实现 **高效增量**。<br>- **Task Arithmetic** 通过线性组合实现新旧任务的平衡。 | 连续视觉任务（分类+检测） | 与 **full‑set fine‑tuning** 相比，准确率仅下降 **0.8%**，训练时间缩短 **70%**。 |
| **Continual Learning of Unsupervised Monocular Depth from Videos** | 首次系统化 **CUDE (Continual Unsupervised Depth Estimation)** 场景，提出 **双记忆 (dual‑memory) + 时空一致性** 的 **MonoDepthCL** 框架，在无需已知相机内参的情况下实现跨域深度模型的增量学习。 | - **Rehearsal‑based** 双记忆池保存旧域的帧对。<br>- **Spatio‑temporal consistency** 作为自监督约束。 | 自动驾驶、机器人 **单目深度** 持续更新 | 在 **KITTI → Cityscapes → BDD** 三阶段实验中，深度误差 **< 0.02 m** 的退化幅度显著低于 naive fine‑tuning（提升 35%）。 |

> **趋势解读**：  
> 1. **跨层蒸馏** 与 **特征去噪** 正在桥接 **domain shift** 与 **few‑shot** 的双重挑战。  
> 2. **LoRA + Task Arithmetic** 展示了大模型在 **资源受限** 环境下的**高效增量学习**潜力。  
> 3. **Unsupervised深度估计** 的 **持续学习框架** 为大规模野外视频数据的长期利用提供了新思路。

---

### 4. 生成式模型在二次创作中的应用

| 论文 | 核心贡献 | 方法亮点 | 场景/任务 | 实验/效果 |
|------|----------|----------|-----------|-----------|
| **Stable Diffusion Reference Only: Image Prompt and Blueprint Jointly Guided Multi‑Condition Diffusion Model for Secondary Painting** | 提出 **Reference‑Only** 方案，仅使用 **两类条件图像**（概念图 + 结构蓝图）完成 **图像‑对‑图像** 的高精度控制，省去 **ControlNet** 等额外网络，直接嵌入 **UNet**。 | - **Image Prompt** 提供颜色/概念信息。<br>- **Blueprint** 控制整体布局。<br>- 完全自监督，无需文本输入。 | 二次绘画、漫画上色、动画帧填充 | 在自建的 **角色线稿上色** 基准上实现 **SOTA**，艺术家主观满意度提升约 **27%**，且推理时间比 ControlNet 快 **1.4×**。 |
| **(无其它生成类论文)** – 本日仅此一篇聚焦多条件扩散，显示 **多模态控制** 正向 **艺术工作流** 深入渗透。

> **趋势解读**：从 **文本‑驱动** 向 **图‑图多模态** 迁移，**条件图像** 直接嵌入扩散网络将大幅降低艺术家的学习成本，成为专业二次创作的“新标准”。

---

### 5. 医学影像报告生成与诊断

| 论文 | 核心贡献 | 方法亮点 | 任务 | 关键指标 |
|------|----------|----------|------|----------|
| **Complex Organ Mask Guided Radiology Report Generation** | 首创 **多器官掩码**（骨骼、肺、心脏、纵隔）引导的报告生成模型 **COMG**，在融合阶段加入 **器官‑疾病先验**，并使用 **cosine similarity loss** 保证跨模态一致性。 | - 同时处理 **多张 X‑ray**（多视角）。<br>- 器官掩码提升病灶定位精准度。<br>- **Cosine loss** 促进视觉–语言对齐。 | 自动生成 **Chest X‑ray** 报告 | 在 **IU‑Xray** 上 **BLEU@4 +11.4%**，在 **MIMIC‑CXR** 上 **+9.7%**，超过 SOTA KiUT。 |
| **Thermal Face Image Classification using Deep Learning Techniques** | 将 **ResNet‑50 / VGG‑19** 与 **Kalman Filter** 融合，用于 **热成像** 人脸分类，解决噪声与标注稀缺问题。 | - 先对热图像做 **Kalman 去噪**，再送入 CNN。<br>- 对比实验显示 **准确率提升 3.2%**。 | 安防、医疗热成像人脸识别 | 在自建热图像数据集上 **Top‑1 Accuracy 94.6%**。 |

> **趋势解读**：  
> 1. **多器官掩码** 与 **先验知识** 的结合正成为医学报告自动化的突破口。  
> 2. 将 **传统滤波** 与 **深度特征提取** 融合，可在噪声高的热成像等特殊模态上取得显著提升。

---

### 6. 视觉计数与专用分类任务

| 论文 | 任务 | 关键技术 | 亮点 | 实验结果 |
|------|------|----------|------|----------|
| **Counting Manatee Aggregations using Deep Neural Networks and Anisotropic Gaussian Kernel** | 水下 **海牛 (Manatee) 聚集体计数**（类 crowd counting） | **Anisotropic Gaussian Kernel (AGK)** 可调旋转&方差，结合 **VGG, SANet, CSRNet, MARUNet** 等网络学习密度图 | AGK 更好捕获不规则水面反射、遮挡 | **MAE 0.73, RMSE 1.12**，在低质量监控视频上误差最小。 |
| **Potato Leaf Disease Classification using Deep Learning: A Convolutional Neural Network Approach** | 土豆叶片疾病识别（Early‑Blight, Late‑Blight, Healthy） | 标准 **CNN** 分类流水线，完整数据预处理 | **Overall Accuracy 99.1%**，对严重感染仍能准确辨别 | 有望用于 **农业现场自动化诊断**。 |
| **AgeFormer + P‑Age dataset**（见第 9 条） | 视频中 **显性年龄 (Apparent Age) 分类** | 双流 **TimeSformer + EfficientNet** 捕捉面部+全身时空动态；构建 **Pexels Age (P‑Age)** 大规模视频数据集 | 在 **遮挡/模糊/蒙面** 场景下优于传统面部‑only 方法 | 在 **Charades, Smarthome, Thumos‑14** 上均取得 **+4~6%** 的准确率提升。 |

> **趋势解读**：针对 **稀缺或低质量数据**（热成像、海牛监控、农业现场），通过 **专门的核函数或双流时空模型** 能显著提升鲁棒性；同时新数据集 **P‑Age** 为视频年龄估计提供了实验基准。

---

### 7. 立体匹配、3D 头模型、动作识别硬件加速

| 论文 | 任务 | 方法 | 关键创新 | 实验/性能 |
|------|------|------|----------|----------|
| **MC‑Stereo: Multi‑peak Lookup and Cascade Search Range for Stereo Matching** | 稠密视差估计 | **Multi‑peak lookup** 解决匹配多峰分布；**Cascade search range** 引入 coarse‑to‑fine 搜索；使用 **pre‑trained feature extractor** 加强特征表达 | 在 KITTI‑2012/2015 上 **第一**，在 ETH3D 也达 **SOTA**；误差 **< 1.2px**。 |
| **SPHEAR: Spherical Head Registration for Complete Statistical 3D Modeling** | 完整 3D
