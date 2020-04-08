# 2020-04-07 · cs.CV · Part 1/1

> 论文数：44 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑04‑07 计算机视觉（cs.CV）当日研究动态报告**  
（共 44 篇论文，覆盖医学影像、深度感知、姿态/动作、生成模型、弱监督学习、跨模态交互、数据集构建等多个前沿方向）

---

## 1. 本日热点方向概览

| 热点方向 | 涉及篇数 | 关键技术/关键词 | 主要应用场景 |
|----------|----------|------------------|--------------|
| **弱监督 / 少标签学习** | 4 | Manifold‑driven attention, image‑level labels, pseudo‑LiDAR end‑to‑end, motion‑supervised co‑part segmentation | 医学图像分割、3D 目标检测、视频分割 |
| **长距离深度感知与伪 LiDAR** | 4 | 三摄系统、Change‑of‑Representation (CoR) 模块、Disp R‑CNN、Pseudo‑LiDAR | 自动驾驶、室外 3D 检测 |
| **人体姿态、动作与骨架建模** | 6 | 视角预测、空间‑语义双视角、时空网络、显式遮挡训练、共部件分割、Temporal Pyramid Network | 单目 3D 人体姿态、动作识别、动作迁移 |
| **人脸/表情/属性识别** | 5 | 面部数据集清洗、相对动作单元、多尺度光照不变特征、Co‑Attentive Sharing、Inclusive GAN | 人脸验证、表情编辑、属性识别、公平生成 |
| **生成模型的多模态/公平性** | 5 | KG‑GAN、Inclusive GAN、Text‑Guided Dual Attention (TDANet)、Conditional IMLE、PatchVAE | 零样本学习、少数族群覆盖、文本引导修复、多样化合成 |
| **视觉导航与强化学习** | 1 | Graph‑based Value Estimation (GVE) | 目标检索导航 |
| **事件相机与高频眼动追踪** | 2 | Input‑filtering Neural ODE (INODE)、Hybrid frame‑event gaze tracker | 低功耗分类、10 kHz 眼动捕获 |
| **多任务特征共享与金字塔结构** | 4 | Co‑Attentive Sharing、Feature Pyramid Grids、Temporal Pyramid Network、Multi‑Scale Illumination‑Invariant Feature | 行人属性、目标检测、动作识别 |
| **数据集与基准拓展** | 5 | JHU‑CROWD++、Palmprint 手机数据、Group Caption、CT‑CT 超分、Mutation‑Predict CT | 人群计数、掌纹识别、跨模态描述、医学影像超分、基因突变预测 |
| **端到端自监督/迁移学习** | 4 | End‑to‑end Pseudo‑LiDAR、Exemplar Fine‑Tuning、DRN 视频定位、Motion‑supervised co‑part | 3D 目标检测、3D 姿态、视频定位、无标注分割 |
| **工业/农业应用** | 2 | Banana disease mobile detection、Keystroke Biometrics (TypeNet) | 农业病害诊断、键盘行为验证 |
| **其他** | 3 | 3D 人体模型拟合、长尾识别、单图生成（AugurOne） | 人体姿态、类别不平衡、单图生成 |

> **科普提示**：  
> - *弱监督* 是指只给模型极少、甚至只有图像级标签，而不是每个像素的标注，极大降低标注成本。  
> - *伪 LiDAR* 把 2D 深度图转化为 3D 点云，让纯摄像头系统也能使用 LiDAR‐级的检测框架。  
> - *图结构（graph）* 与 *注意力（attention）* 在视觉导航和属性识别中被用来把先验知识或局部重要性显式编码进网络。

---

## 2. 代表性工作细分（按主题）

### 2.1 弱监督医学图像分割与自监督共部件分割  
| 编号 | 论文标题 | 核心贡献 & 方法特点 | 关键实验/结果 |
|------|-----------|---------------------|----------------|
| **[1]** | *Manifold‑driven Attention Maps for Weakly Supervised Segmentation* | 提出 **Manifold‑driven Attention Network**，在推理阶段直接生成强化的注意力图（无需额外计算），提升基于图像级标签的分割质量。 | 在公开皮肤病变分割基准上 Dice 提升约 **22%**，显著超越 Grad‑CAM。 |
| **[5]** | *End‑to‑End Pseudo‑LiDAR for Image‑Based 3D Object Detection* | 引入 **Differentiable Change‑of‑Representation (CoR) 模块**，实现深度估计 → 点云 → 3D 检测的全链路端到端训练；兼容主流深度/检测网络。 | 在 KITTI 图像‑基 3D 检测排行榜上夺冠（最高 entry），比传统两段式 PL 提升 5%+。 |
| **[15]** | *Motion‑supervised Co‑Part Segmentation* | 利用相邻视频帧的运动信息作为自监督信号，学习 **共部件（co‑part）分割**；网络同时预测分割与运动表示，用于重建目标帧。 | 在多个公开视频数据集上，比现有自监督共部件方法提升 3–7% 的 mIoU。 |
| **[29]** | *Disp R‑CNN: Stereo 3D Object Detection via Shape Prior Guided Instance Disparity Estimation* | 设计 **iDispNet** 只对感兴趣目标像素估视差，结合 **类别形状先验**；在缺少 LiDAR 真实视差的情况下，用统计形状模型生成伪标签。 | 在 KITTI 仅使用 stereo（无 LiDAR）时，AP 提升 **20%**，接近 LiDAR‑supervised 方法。 |

**共性**：均围绕 **减少标注需求**（弱标签、光流、视差先验）展开，通过 **几何先验**（流形、形状模型）或 **自监督运动** 提升空间结构的学习能力。**差异**在于任务不同（2D 分割 vs 3D 检测）和采用的信号来源（注意力/视差/运动）。

---

### 2.2 深度感知、伪 LiDAR 与长距离深度估计  
| 编号 | 论文标题 | 方法亮点 | 实验验证 |
|------|-----------|----------|----------|
| **[2]** | *Depth Sensing Beyond LiDAR Range* | **三摄小视场系统** + **无需完整预标定** 的深度计算算法，可在 LiDAR 覆盖不足的远距生成稠密深度图。 | 在长距道路场景中得到“可接受”精度，展示比单摄/单 LiDAR 更远的感知范围。 |
| **[5]** | 同上 | **CoR** 端到端训练，使深度估计与检测共享梯度，提升整体检测性能。 | KITTI 最高分，详见表 1（已述）。 |
| **[29]** | 同上 | **iDispNet** + **类别形状先验**，只估计目标像素视差，降低计算并提升精度。 | KITTI 无 LiDAR 训练 → 竞争性 AP，提升 20%。 |
| **[30]** | *Event Based, Near Eye Gaze Tracking Beyond 10,000 Hz* | **混合帧‑事件摄像头** + **在线 2D 瞳孔拟合 + 多项式视线回归**，实现 10 kHz 眼动采样，误差 0.45–1.75°。 | 与高端桌面追踪器相当，首次公开事件眼动数据集。 |

**趋势**：从 **硬件创新**（三摄、事件相机）到 **算法端到端**（CoR、iDispNet）共同推动 **远程、稠密深度** 在自动驾驶和高频眼动追踪中的落地。  

---

### 2.3 人体姿态、动作及骨架建模  
| 编号 | 论文标题 | 关键技术 |
|------|-----------|----------|
| **[9]** | *Predicting Camera Viewpoint Improves Cross‑dataset Generalization for 3D Human Pose Estimation* | 将 **相机视角预测** 设为辅助任务，显著提升跨数据集 3D 姿态的泛化。 |
| **[17]** | *What and Where: Modeling Skeletons from Semantic and Spatial Perspectives for Action Recognition* | **双视角**（语义 + 空间）骨架建模；语义视角使用 **Transformer‑like** 网络，空间视角使用 **稀疏卷积**。 |
| **[28]** | *Temporal Pyramid Network for Action Recognition* | **特征层级金字塔**（Temporal Pyramid Network）在 2D/3D 主干上可插拔，捕获不同 **视觉节奏**；对 Kinetics‑400 提升 2%。 |
| **[44]** | *3D Human Pose Estimation using Spatio‑Temporal Networks with Explicit Occlusion Training* | **多尺度空间特征 + 多步长时间卷积 (TCN)**；**显式遮挡模拟** + **姿态判别器** 强化对遮挡的鲁棒性。 |
| **[8]** | *Human Motion Transfer from Poses in the Wild* | **姿态增强**、**配对/非配对混合学习**、**两阶段生成**（粗到细）实现对未见舞蹈动作的鲁棒迁移。 |
| **[15]** | 同上（共部件分割） | 通过 **运动自监督** 学习部件，对视频中人物运动的局部结构有更好感知。 |

**共性**：  
- **跨域/跨视角**：显式预测相机视角、引入语义/空间双视角、姿态增强均旨在 **缩小训练‑测试分布差距**。  
- **时空层次化**：TPN、时空金字塔、两阶段生成网络等，把 **时间尺度** 融入特征金字塔，提升对不同运动节奏的捕获。  
- **遮挡/噪声鲁棒**：显式遮挡训练、姿态增广、混合配对学习提升在野外（in‑the‑wild）姿态/动作的可用性。

---

### 2.4 人脸/表情/属性识别与数据清洗  
| 编号 | 论文标题 | 主要贡献 |
|------|-----------|----------|
| **[4]** | *A Method for Curation of Web‑Scraped Face Image Datasets* | **半自动清洗流水线**：去除近重复、合并同一主体、纠正标签、过滤姿态/质量；在 AFD 与 VGGFace2 上显著提升识别准确率。 |
| **[7]** | *Toward Fine‑grained Facial Expression Manipulation* | 使用 **相对动作单元（relative AUs）** 替代绝对条件，仅编辑非零 AU 区域；生成器基于 **U‑Net + 多尺度特征融合（MSF）**。 |
| **[10]** | *Adaptive Multiscale Illumination‑Invariant Feature Representation for Undersampled Face Recognition* | 结合 **SVD 灯光级别判别** 与 **对数边缘特征（LEF）**，并通过 **自适应多尺度融合** 生成 **JLEF / AJLEF**，在低样本、强光照下显著超越深度学习基线。 |
| **[12]** | *Multi‑Task Learning via Co‑Attentive Sharing for Pedestrian Attribute Recognition* | **Co‑Attentive Sharing (CAS)** 模块：三分支分别负责通道共享、注意力生成、任务专属特征增强，提升行人属性多任务表现。 |
| **[22]** | *Inclusive GAN: Improving Data and Minority Coverage in Generative Models* | 在 **GAN** 训练中加入 **重建生成** 目标，显式控制 **少数族群覆盖率**；可通过 **子群约束** 指定需要确保覆盖的族群。 |

**共性**：  
- **数据质量提升**（[4]）为后续所有人脸/属性任务提供更可靠的基准。  
- **细粒度控制**：相对 AU、光照不变特征、Co‑Attentive 共享分别在 **编辑精度**、**光照鲁棒**、**跨任务特征共享** 上做细化。  
- **公平性**：Inclusive GAN 将 **数据覆盖率** 纳入生成目标，回应生成模型可能的偏见问题。

---

### 2.5 生成模型的多模态与公平性（除人脸外）  
| 编号 | 论文标题 | 创新点 |
|------|-----------|--------|
| **[6]** | *Generative Adversarial Zero‑shot Learning via Knowledge Graphs* | 将 **知识图谱（KG）** 编码进 **GAN**，使用 **图神经网络** 从 **类视图** 与 **属性视图** 同时学习语义嵌入，提升 ZSL 视觉特征合成。 |
| **[13]** | *Text‑Guided Neural Image Inpainting* | **双模态注意力**（图像‑文本 reciprocal attention）+ **图‑文匹配损失**，实现 **文本驱动的图像修复**，在两大数据集上刷新 SOTA。 |
| **[32]** | *Multimodal Image Synthesis with Conditional Implicit Maximum Likelihood Estimation* | 基于 **IMLE** 而非 GAN，解决 **模式崩溃**，在 **单图超分** 与 **布局→图像** 两任务上实现更高多样性。 |
| **[34]** | *PatchVAE: Learning Local Latent Codes for Recognition* | **Patch‑level VAE** 通过 **局部瓶颈** 强化中层 “风格” 编码，
