# 2021-07-15 · cs.CV · Part 1/1

> 论文数：31 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑07‑15 cs.CV 研究动态报告  

> 本报告基于当天 arXiv 31 篇论文的标题与摘要，严格按原文信息撰写。所有专有名词、模型、数据集、方法等均保留英文原词。报告分为 **热点方向**、**代表性工作**、**新颖方法**、**值得关注的趋势** 四大板块，并在每个板块中对同一方向的多篇论文先概括共性，再逐篇指出差异与亮点，力求让非专业读者也能快速把握核心贡献。

---

## 一、热点方向概览  

| 方向 | 涉及论文数量 | 主流任务/应用 | 关键技术关键词 |
|------|------------|--------------|----------------|
| 基础图像处理与感知增强 | 6 | 图像平滑、裁剪、抠图、光照重渲染、深度估计 | Truncated Huber、Sparse Transformer、Semantic Cropping、Lambertian Prior、PRT+SH |
| 视频时序理解与关联建模 | 5 | 多目标跟踪与分割（MOTS）、动作识别、视频关系检测、时序稀疏激活 | Space‑Time Memory (STM)、Sparse Transformer、Temporal Span Proposal Network、Delta Activation Layer |
| 合成数据/生成模型 | 5 | 合成视频、动物图像、风格混合、食物实例分割 | StyleGAN、DynaDog+T、StyleFusion、Mask R‑CNN (synthetic), 3D graphics (Blender) |
| 跨模态/语言‑视觉 | 2 | Vision‑Language Navigation（VLN）、多任务感知攻击 | Neighbor‑View Enhanced Model、Multi‑task adversarial attacks |
| 轻量化/高效推理 | 4 | 参数生成器、可任意采样压缩感知、边缘上采样、模型稀疏化 | Recurrent Parameter Generator (RPG)、COAST、Deconvolution‑inference, Multi‑level Contrastive |
| 视觉应用（实用场景） | 6 | 房价预测、害虫识别、食品分割、安检异常检测、高碳储量映射、游戏关卡生成 | Shannon entropy、ExquisiteNet、Unsupervised anomaly segmentation、GAN‑based level generation |
| 其他创新 | 3 | 零样本跨域、Amodal 分割、Few‑shot 对比学习 | COCOA BN、Jigsaw‑style amodal segmentation、Multi‑level contrastive loss |

> **整体趋势**：在提升模型表达力的同时，**轻量化、可解释性与跨域适应**成为研究热点；**合成/伪数据**被频繁用于降低标注成本；**物理先验**（如 Lambertian、PRT）与 **深度学习** 的融合进一步提升感知精度。

---

## 二、代表性工作与核心贡献  

### 1. 基础图像处理与感知增强  

| 编号 | 论文 | 任务 | 关键贡献 |
|------|------|------|----------|
| **[1]** | *A Generalized Framework for Edge‑preserving and Structure‑preserving Image Smoothing* | 多场景图像平滑（细节增强、伪影去除、深度图恢复等） | 引入 **Truncated Huber penalty**，在同一框架内通过参数调节实现 **edge‑preserving 与 structure‑preserving** 两种互相冲突的平滑行为；提供 **非凸非光滑** 的收敛保证及加速技巧；在 7 项下游任务上超越现有 SOTA。 |
| **[6]** | *Semantic Image Cropping* | 语义驱动的自动裁剪 | 首次引入 **语义信息**（而非仅美学）作为裁剪依据，构建 100 张多实体数据集并提供四种人工标注裁剪；提出 **深度网络** 同时预测美学与语义得分，显著提升对特定实体的裁剪质量。 |
| **[14]** | *Deep Automatic Natural Image Matting* | 无 trimap 的自然图像抠图 | 通过 **统一的语义 trimap** 预测与 **注意力引导** 的双分支网络，实现对 **透明/细致前景与非显著前景** 的鲁棒抠图；构建 **AIM‑500** 测试集，证明在多种复杂场景上优于现有方法。 |
| **[15]** | *Single-image Full-body Human Relighting* | 人体全身重光照 | 利用 **预计算辐射传输（PRT）+球面谐波（SH）** 实现场景分解，突破 **Lambertian** 限制，引入 **光照残差** 分支；自研网络在 L1、对数及渲染损失上共同优化，在合成与真实图片上均领先。 |
| **[10]** | *Incorporating Lambertian Priors into Surface Normals Measurement* | 光度立体（Photometric Stereo） | 将 **Lambertian 先验** 作为网络的 **权重再参数化**，缩小学习空间并提升细节恢复；在挑战性 GEDI/LiDAR 数据集上显著降低法线误差。 |
| **[4]** | *Compact and Optimal Deep Learning with Recurrent Parameter Generators* | 参数压缩/模型轻量化 | 通过 **Recurrent Parameter Generator (RPG)** 将少量自由度（DoF）映射至大规模网络参数，使用随机线性约束实现 **参数解耦**；实验表明 **ResNet‑18** 的 96% 精度可由仅 18% DoF 实现，概念上展示了 **约束优化** 的强大潜力。 |

> **共性**：这些工作均围绕 **“在保持或提升感知质量的前提下，降低计算/标注成本”** 这一核心需求展开，分别从 **先验约束**（Lambertian、PRT）、**任务通用框架**（Generalized smoothing、Semantic cropping）以及 **网络结构压缩**（RPG）三个维度提供了解决方案。

### 2. 视频时序理解与关联建模  

| 编号 | 论文 | 任务 | 关键贡献 |
|------|------|------|----------|
| **[2]** | *MeNToS: Tracklets Association with a Space‑Time Memory Network* | 多目标跟踪与分割（MOTS） | 首次将 **Space‑Time Memory (STM)**（原用于单目标分割）用于 **tracklet 间的时空关联**，实现对出现空洞的轨迹的补全；无需针对每个基准微调，RobMOTS 比赛取得 **第 4 名**。 |
| **[3]** | *STAR: Sparse Transformer-based Action Recognition* | 骨骼动作识别 | 设计 **稀疏空间注意力 + 分段线性时间注意力**，显著降低参数（模型体积 1/7‑1/15）并实现 **4‑18×** 训练/推理加速；支持可变长度视频批处理。 |
| **[7]** | *Temporal Span Proposal Network for Video Relation Detection* | 视频视觉关系检测（VidVRD） | 提出 **TSPN**：① 通过 **relationness 评分** 稀疏搜索对象对；② 同时预测 **起止时间段 + 类别**，利用全局视频上下文；训练提速 >2×，在 ImageNet‑VidVRD 与 VidOR 上表现竞争。 |
| **[16]** | *Training for temporal sparsity in deep neural networks, application in video processing* | 激活时序稀疏化 | 引入 **Delta Activation Layer**，把 **时间稀疏** 转化为 **空间稀疏**，配合标准稀疏张量乘法；在 UCF101 上实现约 **3×** 稀疏度提升，精度几乎无损。 |
| **[30]** | *Multi-Level Contrastive Learning for Few-Shot Problems* | Few‑shot 表征学习（用于下游任务如视频动作识别） | 在 **Encoder 多层** 同时施加 **对比损失**，得到多粒度特征并通过 **ensemble** 提升少样本分类；在 mini‑ImageNet 与 tiered‑ImageNet 上刷新 SOTA。 |

> **共性**：这些工作均聚焦 **时序信息的高效捕获**：  
> - **记忆网络**（STM、Delta Activation）用于 **跨帧关联** 与 **稀疏化**；  
> - **稀疏 Transformer** 与 **多层对比学习** 通过 **参数/计算削减** 兼顾 **准确性**；  
> - **Temporal Span** 与 **Tracklet‑STM** 同时解决 **“何时出现”** 与 **“如何关联”** 的双重难题。  

### 3. 合成数据与生成模型  

| 编号 | 论文 | 任务 | 关键贡献 |
|------|------|------|----------|
| **[12]** | *StyleVideoGAN: A Temporal Generative Model using a Pretrained StyleGAN* | 视频生成 | 将 **StyleGAN** 的 **潜在空间** 作为 **帧级生成基底**，仅对潜在码序列训练 **时序网络**，只需 **10 分钟** 视频样本即可学习；实现 **高分辨率、视觉质量** 的人物肖像视频生成，且可推广至未见主体。 |
| **[18]** | *DynaDog+T: A Parametric Animal Model for Synthetic Canine Image Generation* | 合成犬只图像 & 二值分割 | 构建 **参数化犬类模型**，可随意渲染不同姿态、光照、材质；利用生成数据提升 **二值分割** 的训练，缓解真实犬只标注稀缺。 |
| **[22]** | *StyleFusion: A Generative Model for Disentangling Spatial Segments* | 语义分段混合 | 在 **StyleGAN** 上设计 **多层融合** 结构，将 **多个潜码** 融合为单一 **style code**；实现 **局部‑全局可控** 的图像编辑（如仅修改车轮、脸部）并支持 **跨图像语义混合**。 |
| **[9]** | *Deep Learning based Food Instance Segmentation using Synthetic Data* | 食物实例分割 | 使用 **Blender** 自动生成 **合成餐盘数据**，训练 **Mask R‑CNN**；在真实食物数据上仅用合成数据即达 **52.2%** mask AP，微调后提升 **+6.4%**，证实 **合成‑真实迁移** 的可行性。 |
| **[20]** | *Level generation and style enhancement – deep learning for game development overview* | 游戏关卡/纹理生成 | 综合 **GAN、超分辨率、风格迁移、语义翻译 (GauGAN)、分割 (U‑Net)、Tile2Vec、InGAN** 等技术，提供 **七大方向** 的系统化方案，帮助游戏设计师实现 **无限/自适应** 场景生成。 |

> **共性**：**合成数据** 与 **预训练生成模型** 成为降低标注成本、提升跨域适应性的关键手段；尤其是 **StyleGAN 潜在空间** 的二次学习（StyleVideoGAN、StyleFusion）展示了“**模型即数据**”的范式。

### 4. 跨模态 / 语言‑视觉  

| 编号 | 论文 | 任务 | 关键贡献 |
|------|------|------|----------|
| **[11]** | *Neighbor-view Enhanced Model for Vision and Language Navigation* | VLN（指令驱动导航） | 引入 **邻视图 (neighbor view) 融合**：全局 **subject module** 与局部 **reference module** 通过注意力自适应挑选邻视图，提升对指令中提及的“远处地标”匹配；在 **R2R / R4R** 上超越多项 SOTA，甚至击败一些基于大规模预训练的模型。 |
| **[23]** | *Adversarial Attacks on Multi-task Visual Perception for Autonomous Driving* | 多任务感知攻击（距离估计、语义分割、运动检测、目标检测） | 系统性评估 **white‑box / black‑box** 攻击对 **多任务网络** 的跨任务影响；展示 **针对单任务的攻击** 也会显著削弱其它任务的表现；提供 **防御 baseline** 与可视化案例。 |

> **共性**：均在 **多模态信息融合** 上作出创新——**邻视图** 通过空间上下文补足视觉盲区，**攻击研究** 则揭示跨任务共享特征的脆弱性，为安全感知提供警示。

### 5. 实用视觉应用  

| 编号 | 论文 | 场景 | 关键技术 |
|------|------|------|----------|
| **[5]** | *What Image Features Boost Housing Market Predictions?* | 房价与寿命预测 | 评估 **Shannon entropy、重心、图像分割、CNN 特征**；发现 **熵** 最适合价格预测，**分割** 最能预测房屋寿命；构建 **40 维图像特征** 超越传统元数据。 |
| **[8]** | *An Efficient and Small Convolutional Neural Network for Pest Recognition – ExquisiteNet* | 农业害虫识别（移动端） | 设计 **DFSEB block + ME block**，参数仅 **0.98M**，速度接近 **SqueezeNet**；在 IP102 上无数据增强即达 **52.32%** 准确率，超过多种 SOTA 大模型。 |
| **[9]** | *Deep Learning based Food Instance Segmentation using Synthetic Data* | 食物分割（健康监测） | （同合成数据章节）利用 **Blender** 生成合成餐盘，训练 **Mask R‑CNN**，在真实数据上无需标注即可实现可用分割。 |
| **[19]** | *Unsupervised Anomaly Instance Segmentation for Baggage Threat Recognition* | 机场安检异常检测 | 基于 **Encoder‑Decoder + stylization loss** 学习正常行李重建，利用 **重建误差** 直接定位异常；无标注，跨四个 X‑ray 数据集均取得 **0.79‑0.86 mAP**，显著超越半监督/无监督基线。 |
| **[21]** | *High carbon stock mapping at large scale with optical satellite imagery and spaceborne LIDAR* | 森林碳储量大尺度映射 | 结合 **Sentinel‑2** 光学图像与 **GEDI LIDAR** 稀疏测高，对每像素预测 **树冠高度**（RMSE 6.3 m），进而分类 **高碳存量森林**，在印尼、马来西亚、菲律宾实现 **86%** 准确率的全覆盖地图。 |
| **[28]** | *Real-Time Face Recognition System for Remote Employee Tracking* | 远程考勤 | 使用 **FaceNet + KNN** 在 **LFW** 上训练
