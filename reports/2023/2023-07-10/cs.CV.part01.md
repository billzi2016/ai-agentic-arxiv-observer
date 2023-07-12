# 2023-07-10 · cs.CV · Part 1/1

> 论文数：43 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑07‑10 cs.CV 研究动态报告  
（共 43 篇论文）

---

## 一、总体概览与热点方向

在本日的 **Computer Vision (cs.CV)** 版面中，研究热点高度聚焦在以下六大主题：

| 序号 | 热点方向 | 关键技术/关键词 | 代表性任务 |
|------|----------|------------------|-----------|
| 1 | **标签噪声与鲁棒特征学习** | 无监督增强恢复、聚类正则化、渐进自举 | 分类在高噪声标签下的鲁棒性 |
| 2 | **视觉–语言跨模态与可解释性** | CLIP、Segment Anything、稀疏逻辑回归、Prompt‑Learning、语义树概念漂白 | 少样本学习、图像质量评估、关系预测、分割与识别的跨模态解释 |
| 3 | **模型轻量化、迁移与快速适配** | 一次性剪枝、任务相似度掩码、量化感知训练、NAS、硬件约束搜索 | 边缘部署、移动/嵌入式设备、实时自动驾驶感知 |
| 4 | **医学影像与开放集/弱标注学习** | 开放集诊断、半监督原型学习、弱标签对比学习、跨域自适应 | 糖尿病视网膜、膝关节骨关节炎、肝硬化、冠状动脉、皮肤病变 |
| 5 | **视频理解与无监督目标分割** | 流引导图割、时序一致性、主动学习、帧级查询 | 视频目标分割、动作识别、视频分类标注效率 |
| 6 | **遥感/卫星影像与环境监测** | 多模态（光学+SAR）UNet、注意力机制、大型卫星数据融合 | 森林砍伐估计、火灾检测、土地覆盖分割 |

除此之外，还出现了大量 **生成模型（Diffusion、T2I）** 的进阶应用、**3D 视觉**（头部 Avatar）以及 **交叉任务学习**（显著/伪装目标、点式编辑）等前沿尝试。

---

## 二、代表性工作与核心贡献

### 1. 鲁棒特征学习与噪声标签

| 论文 | 关键贡献 | 方法要点 |
|------|----------|----------|
| **[1] Robust Feature Learning Against Noisy Labels** | 提出了 **无监督增强恢复 + 聚类正则化** 的双重机制，以学习对噪声标签不敏感的特征；并加入 **渐进自举 (progressive self‑bootstrapping)**，在训练过程中逐步减弱噪声标签的负面影响。 | - 通过图像增强生成“恢复目标”，让网络在无标签条件下学习稳定特征；<br>- 聚类正则化强制特征空间保持一致性；<br>- 方法可无缝嵌入任意分类网络，开销极低。|

### 2. 视觉–语言跨模态与可解释性

| 论文 | 关键贡献 | 方法要点 |
|------|----------|----------|
| **[2] Text Descriptions are Compress‑i ve and Invariant Representations for Visual Learning** | 首次系统验证 **自然语言描述**（由 LLM 自动生成多条）在 **Few‑Shot** 场景下比传统图像嵌入更具 **不变性** 与 **压缩性**。提出 **SLR‑AVD**（Sparse Logistic Regression using Augmented Visual Descriptors），利用 VLM 将文本映射为视觉特征，再通过稀疏逻辑回归挑选关键特征。 | - 多描述生成提升对域偏移的鲁棒性；<br>- 稀疏逻辑回归实现特征子集选择，显著降低维度；<br>- 与微调结合后在 **ID / OOD** 均优于 SOTA。 |
| **[5] Hierarchical Semantic Tree Concept Whitening** | 在训练阶段主动 **植入** 语义概念树，使隐藏层的每一维对应特定概念，并保持概念层级关系，提升模型可解释性且不牺牲分类性能。 | - 通过 **概念漂白 (Concept Whitening)** 对特征做正则化，使其对齐语义轴；<br>- 层级结构保持概念之间的上下位关系。 |
| **[12] SAM‑IQA** | 将最新的 **Segment Anything (SAM)** 编码器作为高层语义特征提取器，结合 **空间卷积 + 频域傅里叶卷积**，实现图像质量评估的 **跨模态特征融合**，在四大 IQA 数据集上超越 SOTA。 | - 通过 SAM 捕获全局语义；<br>- 频域特征捕获噪声/模糊信息；<br>- 多尺度融合提升鲁棒性。 |
| **[36] CREPE** | 将 **CLIP** 的文本嵌入直接用于 **视觉关系预测**（UVTransE 框架），通过 **可学习的 Prompt** 为主体/客体/并集框产生最优文本描述，显著提升 Visual Genome 上的谓词预测。 | - 统一使用 CLIP 文本编码代替传统视觉特征；<br>- 对并集框采用对比学习自动推导 Prompt。 |

### 3. 模型轻量化、快速适配与硬件感知 NAS

| 论文 | 关键贡献 | 方法要点 |
|------|----------|----------|
| **[6] One‑Shot Pruning for Fast‑adapting Pre‑trained Models on Devices** | 通过 **相似任务的剪枝掩码**，一次性得到适配新任务的子网络，避免从零剪枝的高成本。实验证明在 **CNN** 与 **ViT** 上均实现更高精度‑效率比。 | - 收集已有任务的剪枝信息，生成 **Score Mask**；<br>- 只进行一次剪枝，随后在少量迭代内完成微调。 |
| **[11] Search‑time Efficient Device Constraints‑Aware NAS** | 提出 **DCA‑NAS**，在搜索阶段即考虑 **模型大小、FLOPs** 等设备约束，利用 **权值共享 + 通道瓶颈** 加速搜索。实验在 **CIFAR‑10/100、ImageNet‑1k** 上与手工模型及 MobileNet 等对齐或超越。 | - 在 **DARTS/NAS‑Bench‑201** 搜索空间上验证通用性；<br>- 在 **Hardware‑NAS‑Bench** 中发现低延迟的硬件‑特定结构。 |
| **[13] Night‑TTA** | 首个 **测试时自适应 (Test‑Time Adaptation)** 框架，针对 **RGB‑Thermal 夜间语义分割**，无需访问源（白天）数据。提出 **Imaging Heterogeneity Refinement**, **Class‑Aware Refinement**, 并使用三支学生‑教师协同学习，使 mIoU 提升 13.07%。 | - 利用 RGB 与热成像的异构特性做跨模态校正；<br>- 通过类感知融合提升置信度。 |
| **[19] Learning Large Margin Sparse Embeddings for Open Set Medical Diagnosis** | 为 **开放集医学诊断** 设计 **Open‑Margin Cosine Loss (OMCL)**，包括 **自适应尺度 Margin Loss** 与 **Open‑Space Suppression**，在稀疏嵌入空间中区分已知/未知类别。 | - 大间隔保证已知类紧凑且互相分离；<br>- 稀疏空间自然成为未知类的“空白”。 |
| **[20] Customizing Synthetic Data for Data‑Free Student Learning** | 在 **数据无关的知识蒸馏** 中引入 **学生能力自监督估计**，动态生成 “hard” 合成样本，使学生在没有原始数据的情况下仍能获得有效梯度。 | - 通过交叉熵放大学生‑任务不匹配度；<br>- 实验显示在多数据集上均提升学生性能。 |

### 4. 医学影像、弱标注与开放集学习

| 论文 | 关键贡献 | 方法要点 |
|------|----------|----------|
| **[7] GDRNet** | 针对 **糖尿病视网膜** 在未见域的鲁棒分级，提出 **FundusAug**（视觉‑退化增强）、**DahLoss**（像素‑语义混合）与 **DCR**（域‑类重平衡），并发布统一基准。 | - 多样化数据增强模拟真实光学/降解；<br>- 动态混合监督提升跨域特征。 |
| **[14] Partial Vessels Annotation‑based Coronary Artery Segmentation** | **PVA**（仅标记 24.29% 血管）配合 **自训练 + 原型学习**，在 CCTA 上实现接近全标注模型的干分支连续性。 | - 先学习局部局部特征再全局结构；<br>- 使用特征原型纠正传播误差。 |
| **[16] Efficient Match Pair Retrieval for Large‑scale UAV Images** | 利用 **VLAD + HNSW** 建立 **全局描述子图索引**，显著加速 **Structure‑from‑Motion** 中的匹配对检索（速度提升 36‑108 倍），并保持高精度。 | - 现场训练 Codebook，避免跨数据集噪声；<br>- 图索引实现快速 NN 搜索。 |
| **[17] Preventing Errors in Person Detection** | **部件‑自监控框架**（检测人体部件）显著降低漏检（最高 9 倍）和误检（最高 50%），在 **DensePose / Pascal VOC** 上验证。 | - 多任务联合训练提升整体鲁棒性；<br>- 运行时实时 plausibility 检查。 |
| **[24] A Graph Multi‑separator Problem for Image Segmentation** | 将 **图像分割** 抽象为 **多分隔符 (multi‑separator)** NP‑hard问题，提出两种 **局部搜索** 算法，在模拟体积图像（泡沫细胞、细丝）上表现优异。 | - 与传统 **lifted multicut** 区别在于显式建模分隔像素；<br>- 特殊情形可多项式求解。 |
| **[25] Distill‑SODA** | 首个 **source‑free open‑set domain adaptation** 框架，用 **自监督 ViT 蒸馏 + 样式对抗增强** 适应 **组织病理学** 的 **颜色/语义迁移** 与 **未知类检测**。 | - 通过风格对抗产生硬正样本；<br>- CSAS 纠正伪标签置信度。 |
| **[26] SPLAL** | 在 **半监督医学图像分类** 中，引入 **相似度‑伪标签 + 对齐损失**，显著提升在 **ISIC‑2018**（皮肤病）和 **BCCD**（血细胞）上的准确率与 F1。 | - 通过类原型加权组合多分类器获得更可靠伪标签；<br>- 对齐损失抑制多数类偏置。 |
| **[28] Weakly‑supervised Positional Contrastive Learning** | 将 **2D 切片位置信息 + 低置信度放射学标签** 融入 **核函数‑对比学习**，在 **肝硬化（LIHC）** 数据上提升 AUC 26%。 | - 位置嵌入和弱标签共同构造正负对；<br>- 适用于高内存需求的 3D 图像。 |
| **[29] Joint Salient & Camouflaged Object Detection** | 通过 **不确定性感知学习** 将 **显著目标检测** 与 **伪装目标检测** 进行 **跨任务对抗**，利用易样本/难样本互补提升两任务鲁棒性。 | - 数据层面互补（Camouflaged 难样本 → Salient 强化）；<br>- 任务层面对比学习捕获矛盾特征。 |
| **[31] CVPR MultiEarth 2023 Deforestation Estimation Challenge** | 使用 **注意力引导 UNet** 同时处理 **光学 (Landsat‑8)** 与 **SAR (Sentinel‑1)**，在像素精度、F1、IoU 上均取得约 84%‑93% 的成绩。 | - 分别训练光学、雷达模型克服配准缺失；<br>- 多尺度注意力提升边界细节。 |

### 5. 视频理解、无监督目标分割与主动学习

| 论文 | 关键贡献 | 方法要点 |
|------|----------|----------|
| **[3] New Variants of Frank‑Wolfe for Video Co‑localization** | 基于 **条件梯度滑动 (CGS)**，提出 **改进的 Frank‑Wolfe** 变体，以 **Wolfe Gap** 收敛速率为评价，在 **YouTube‑Objects** 视频上展示更快定位同类对象的能力。 | - 旨在提升视频共定位的优化效率。 |
| **[8] FODVid** | 通过 **光流‑引导图割 + 时序一致性** 设计 **Flow‑guided Object Discovery**，在 **DAVIS16** 上仅损失约 2 mIoU 即可匹配最先进的无监督 VOS 方法。 | - 将光流信息直接融入图割能量函数；<br>- 简洁框架展现强鲁棒性。 |
| **[40] Active Learning for Video Classification with Frame Level Queries** | 首次提出 **帧级查询** 主动学习框架，仅标注视频中的若干关键帧即可完成视频标签，显著降低人工观看成本。 | - 不确定性＋多样性双指标挑选视频；<br>- 代表帧抽取策略保证信息完整。 |
| **[34] Learning Spatial Features from Audio‑Visual Correspondence in Egocentric Videos** | 使用 **掩码自编码** 合成 **双声道音频**，学习 **空间音视频对应**，在 **EgoCom / EasyCom** 上提升 **活跃说话者检测** 与 **空间音频去噪**。 | - 将视觉信息作为音频恢复的约束；<br>- 生成的特征可迁移到多任务。 |

### 6. 生成模型、文本‑图像对齐与 3D Avatar

| 论文 | 关键贡献 | 方法要点 |
|------|----------|----------|
| **[32] AnimateDiff** | 在 **Stable Diffusion** 等已有 **个性化 T2I** 模型上加入 **可插拔运动模块**（MotionLoRA），实现 **无需重新调优的动画生成**；并提供轻量化微调技术以适配不同拍摄手法。 | - 训练一次通用运动先验；<br>- 插入后即可生成时序平滑动画。 |
| **[33] Divide, Evaluate, and Refine** | 提出 **Decompositional‑Alignment‑Score**：将复杂文本分解为子断言，使用 **VQA** 评估每个子断言的匹配度，进而得到更贴合人类感知的 **文本‑图像对齐分数**，并通过 **迭代反馈** 改进生成图像。 | - 解决 CLIP/BLIP 对长文本失效的问题；<br>- 迭代提升高阶语义表达。 |
| **[35] Semantic‑SAM** | 将 **SA‑1B**、通用分割与部件分割数据统一训练，提出 **多粒度多选学习**，实现“一键点击”即生成 **不同语义层次（对象、部件）** 的掩码。 | - 同时学习 **语义感知** 与 **粒度多样性**；<br>- 为后续细粒度交互提供通用基座。 |
| **[37] Articulated 3D Head Avatar Generation** | 基于 **3DMM** 与 **2D 文本‑图像 Diffusion** 双向优化，保持 **2D/3D 跨模态特征一致**，生成可驱动的 **3D 头部**，在形状与纹理上超越传统 CLIP‑驱动方法。 | - 直接在几何和纹理上进行梯度更新；<br>- 支持文本驱动的姿态变化。 |
| **[43] Exact Diffusion Inversion via Bi‑directional Integration Approximation** | 提出 **BDIA‑
