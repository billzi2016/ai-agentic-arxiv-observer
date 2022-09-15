# 2022-09-13 · cs.CV · Part 1/1

> 论文数：45 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2022‑09‑13 cs.CV 当日研究动态报告  
**总篇目：45 篇**  
**报告结构**  
1️⃣ 热点方向概览  
2️⃣ 代表性工作（按主题归类）  
3️⃣ 新颖方法与技术细节  
4️⃣ 值得关注的趋势与未来展望  

> **备注**：以下全部基于各篇摘要原文，未出现的信息均未加入，专有名词、模型、数据集均保留英文原名。  

---

### 1️⃣ 热点方向概览  

| 主题 | 关注要点 | 代表性论文（摘要关键词） |
|------|----------|--------------------------|
| **Vision Transformer（ViT）向多模态/多任务延伸** | 将 ViT 的强大全局建模能力搬到视频、点云、三维检测、鱼类关键点、去雾、双像素去模糊等新场景；兼顾轻量化、跨域、数据隐私。 | Semantic2Graph、PSAQ‑ViT V2、MFLD‑net、Dual‑Scale Dehazing、DMTNet、M$^2$‑3DLaneNet、SVNet、CMR3D |
| **数据‑免费或低资源模型压缩** | 通过生成合成数据或教师‑学生循环，实现在没有真实标注的情况下量化、剪枝或蒸馏模型。 | PSAQ‑ViT V2、PSAQ‑ViT（原版）、One‑shot Network Pruning with Discriminative Image Patches、Data‑free Quantization、Super Stitching |
| **标注成本降低** | 通过补全缺失标注、一次性剪枝或弱监督，实现对密集场景、视频、3D 结构等的低标注需求。 | ComplETR、OPaI‑DOP、Weakly‑Supervised Stitching、Check and Link (CL‑Net) |
| **多模态图/语义融合** | 在帧级图、颜色/灰度分支、语义/结构边等层面，将视觉、文本、结构信息统一建模。 | Semantic2Graph、CAIBC、Switchable Self‑attention Module、LBUL、FaceTopoNet |
| **自监督/表征学习** | 通过噪声/扰动重建、视角对齐、分块置换等方式，学习无需标签的高质量特征。 | Self‑supervised motion descriptor (CMR), SeRP、VASP、HistoPerm、Warm‑Start AL、Multiple View Performer、StoryDALL‑E (prompt‑tuning) |
| **医学影像与鲁棒性** | 病灶分割、皮肤疾病、乳腺肿块、心脏相位、EMG 运动意图、JND‑级压缩、对抗补丁防御等。 | Skin Lesion Hyperbolic Embedding、CMR3D‑PnP、Just‑Noticeable‑Difference for FR、Certified Defences, On the Optimal Combination of CE & Dice, etc. |
| **跨模态检索 & 文本‑图对应** | 通过共同潜在空间、全局/局部信息平衡，提升文本检索人物、文本‑图像匹配的准确率。 | CAIBC、LBUL、Look‑Before‑You‑Leap (LBUL) |
| **3D 点云、空间函数与几何不变性** | 关注 SO(3) 等变性、二进制化、点云形状补全、空间功能标注等在边缘/嵌入式环境的可用性。 | SVNet、Multiple View Performer、M$^2$‑3DLaneNet、SFS‑A68、PointScatter |
| **生成式与风格迁移** | 针对建筑、故事、全景、海底场景等，结合语义指导或局部‑全局分支实现更真实、连续的视觉合成。 | Time‑of‑Day NST、StoryDALL‑E、Weakly‑Supervised Stitching、Virtual Underwater Datasets |
| **其他应用** | 计数（蟹苗、鱼鳍点、指纹噪声去除）、车辆追踪、OCR‑压缩域、人体动画嵌入等。 | Computer Vision System to Count Crustacean Larvae、Vehicle Tracking via CV, Document Image Binarization in JPEG, PAAK, etc. |

---

### 2️⃣ 代表性工作（按主题归类并逐篇概述）

#### 2.1 Vision Transformer 的跨域扩展  
| 编号 | 核心贡献 | 方法亮点 | 任务/数据集 | 关键结果 |
|------|----------|----------|------------|----------|
| **[1] Semantic2Graph** | 首个在**帧‑级图结构**上使用 **GNN** 对视频动作分段进行 **长时依赖** 建模，采用 **正/负语义边** 捕获短/长距离语义关系。 | 多模态节点属性（视觉、结构、标签文本）+时间边 + 语义边 → 轻量化且精度提升。 | 视频动作分段（GTEA、50Salads） | 超越最先进方法，显著提升精度，且计算成本大幅降低。 |
| **[5] PSAQ‑ViT V2** | **数据‑免费量化** 的通用框架，加入 **自适应教师‑学生循环**，在无真实数据情况下实现 8‑bit 量化，兼容分类/检测/分割。 | 采用 **Patch Similarity** 生成合成样本；无需类别引导的 **任务无关先验**；适配 Swin‑S、Swin‑B等。 | ImageNet、COCO、ADE20K | 8‑bit Swin‑S：Top‑1 82.13% / COCO box AP 50.9 / mask AP 44.1 / ADE20K mIoU 47.2。 |
| **[12] MFLD‑net** | 轻量级 **Transformer‑CNN 混合** 结构用于 **鱼类关键点检测**，在小数据集上仍保持或超越 CNN。 | Patch‑Embedding + MLP + 部分卷积 → 保留 ViT 表达力且具 **局部归纳偏置**。 | 鱼类图像关键点数据集（小规模） | 与 SOTA CNN 持平或更佳，且无需预训练。 |
| **[22] Dual‑Scale Dehazing** | 将 **模型驱动的传输图/大气光估计** 与 **双尺度 GAN** 融合，实现 **快速收敛** 的单图去雾。 | 先基于物理模型得到粗估计，后用 GAN 精细化；兼顾真实/合成雾图。 | 合成 & 真实雾图 | PSNR/SSIM 在合成数据上提升，真实场景去雾效果更自然。 |
| **[29] DMTNet** | **Dual‑pixel** 去聚焦模糊的 **动态多尺度 Transformer‑CNN 融合** 网络，首次在该任务中使用 Vision Transformer。 | Transformer 负责全局特征抽取； **DMSSRM** 根据模糊分布自适应多尺度加权。 | 双像素相机数据集（常用 defocus 基准） | 超越所有 SOTA，展示 Transformer 可在小数据上获益。 |
| **[27] M$^2$‑3DLaneNet** | 融合 **LiDAR depth‑completion** 与 **BEV 跨模态融合**，实现 **3D 车道线** 检测。 | 2D 特征升维 → 与 LiDAR 特征交叉融合 → 多传感器提升。 | OpenLane（75 m / 100 m） | 明显提升车道检测准确率，证实 LiDAR 对 3D 车道仍有价值。 |
| **[24] SVNet** | **SO(3) 等变性** 与 **网络二值化** 同时实现，保持几何信息并大幅降低算力。 | scalar‑feature 二值化 + vector‑feature 保持旋转不变性；可嵌入 PointNet、DGCNN。 | ModelNet40、ShapeNet、ScanObjectNN | 在保持精度的同时实现显著加速，适用于嵌入式 3D 任务。 |
| **[41] CMR3D** | 通过 **多层次上下文增强** 与 **多阶段细化**，显著提升 **3D 目标检测** 与 **计数**。 | Context‑enhancement network 捕获局部与全局上下文；多阶段 refiners 逐步校正。 | ScanNetV2 | 2 % 绝对提升（mAP），证明上下文对 3D 检测的价值。 |
| **[42] Robust MVD Benchmark & Baseline** | 首个跨领域 **多视图深度估计基准**，并提出 **Scale Augmentation** 的鲁棒基线。 | 统一评估 depth‑from‑video 与 multi‑view stereo；scale‑aug 使 cost‑volume 更稳健。 | 多公开数据集 | 基线在跨域评估上显著优于原有方法，提供统一检验平台。 |

#### 2.2 降低标注成本与弱监督  
| 编号 | 核心贡献 | 方法亮点 | 数据集/场景 | 关键结果 |
|------|----------|----------|------------|----------|
| **[2] ComplETR** | 基于 **DETR** 的 **缺失标注补全** 框架，利用 **patch‑level query** 自动寻找未标注的对象。 | 对象查询与图像 patch 信息结合 + 匹配损失 → 直接在检测器上完成补全。 | 密集场景（如 CrowdHuman 等）| 超越 Soft Sampling、Unbiased Teacher；并可与它们联合使用。 |
| **[4] One‑shot Network Pruning at Initialization (OPaI) – DOP & Super Stitching** | 通过 **高层辨别图像块**（Discriminative Patches）进行一次性剪枝，证明 OPaI 依赖 **有信息的数据**。 | 两种新剪枝策略：DOP（基于辨别块） & Super Stitching（块拼接提升稀疏模型）。 | ImageNet（高度压缩） | Super Stitching 在极端压缩下显著优于传统 OPaI。 |
| **[25] Weakly‑Supervised Stitching** | 采用 **感知 + SSIM** 损失的 **弱监督** 学习，实现 **360° 全景生成**，不需真实全景标签。 | 多输入鱼眼 → 颜色校正 + warping + blending；仅利用真实场景的局部对齐。 | 两个真实全景数据集 | 与 SOTA 方法相比在视觉质量上更佳，突破了标注瓶颈。 |
| **[16] Check and Link (CL‑Net)** | 对 **乳腺 X‑光双视图** 建立 **配对病灶对应**，利用 **Transformer** 同时学习检测与配对。 | View‑Interactive Detector + Lesion Linker（利用配对监督） | DDSM + 自建数据集 | 在低 FPI 区间显著提升，首次在端到端框架中加入配对监督。 |

#### 2.3 多模态/语义融合（图‑或分支结构）  
| 编号 | 核心贡献 | 方法亮点 | 任务/数据集 | 关键结果 |
|------|----------|----------|------------|----------|
| **[1] Semantic2Graph**（已在 2.1） | 通过 **语义边+时间边** 融合视觉、结构、标签文本。 |
| **[9] CAIBC** | 三分支 **RGB / Grayscale / Color** 同时学习，外加 **相互学习** 机制，破解 **颜色过度依赖**。 | 颜色、灰度、RGB 三路共享信息 | CUHK‑PEDES、RSTPReid（监督 / 弱监督） | 在所有任务上实现 SOTA，显著提升对非颜色线索的利用。 |
| **[3] Switchable Self‑attention Module (SEM)** | 根据 **输入特征** 自动选择并融合多种 **注意力算子**（例如卷积‑注意力、全局‑注意力等），实现 **层级自适应**。 | 采用 “备选注意力算子” + 决策网络 | 多个视觉基准（如 ImageNet、COCO） | 与固定注意力模块相比，显著提升精度且无需手工调参。 |
| **[35] LBUL (Look‑Before‑You‑Leap)** | 在 **跨模态共形空间** 中加入 **前瞻 (look) 步骤**，先评估视觉/文本分布再映射，解决 **CDCP** 难题。 | 两阶段映射：先观察分布 → 再跳转至共形空间 | CUHK‑PEDES、RSTPReid | 超越所有已有方法，获得新 SOTA。 |
| **[40] FaceTopoNet** | 学习 **面部拓扑树**，先构建结构流（landmark 位置）再融合纹理流，实现 **顺序注意力** 融合。 | 结构‑纹理双流 + 树形拓扑学习 | AffectNet、FER2013、ExpW、RAF‑DB、CK+ | 在 3/5 数据集取得 SOTA，且对遮挡更鲁棒。 |

#### 2.4 自监督与表征学习  
| 编号 | 核心贡献 | 方法亮点 | 下游任务 | 关键结果 |
|------|----------|----------|----------|----------|
| **[13] Self‑supervised motion descriptor** | 将 **离散向量场**（由 deformable registration 获得）转换为 **1‑D 运动描述符**，再用 **规则** 自动定位 5 个心动阶段（ED、ES 等），无需人工标注。 | 基于 3D+t 向量场 → 1D 描述 → 物理规则 | 多中心、多疾病 CMR 数据集 | 与人工标注/监督基线相比，误差更低，接近或优于专家水平。 |
| **[
