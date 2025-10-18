# 2025-10-17 · cs.CV · Part 1/1

> 论文数：89 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑10‑17 计算机视觉（cs.CV）当日研究动态报告**  
（共计 89 篇论文，按研究主题聚类，随后给出每篇论文的核心贡献、方法要点、实验任务与数据集信息）

---

## 一、热点主题概览

| 主题 | 主要技术路线 | 关键趋势 |
|------|---------------|----------|
| **多模态医学影像与诊断** | 融合超声/心脏影像、临床表格、MRI/ECoG 多序列、跨模态自监督 | ① 公开大规模多模态医学数据（CARDIUM、UniMed‑5M、Valeo Near‑Field）<br>② 采用 Transformer / Vision‑Transformer 对齐图像‑表格、图像‑文本、图像‑信号等多源信息<br>③ 通过后处理（后置 U‑Net、SAM）提升无标签/弱标签分割的临床可用性 |
| **扩散模型与潜在空间创新** | 去除 VAE、结构化噪声、低步采样、控制噪声引导 | ① 直接在自监督特征空间（DINO）上进行扩散（SVG）<br>② 通过噪声层面检测与抑制（NDM、LoD）提升安全性<br>③ 高效微调＋语义控制实现高质量视频编辑（Ditto、Editto） |
| **3D 重建、场景生成与渲染** | 视频扩散 + 3D 高斯 Splatting、CUDA 加速 SfM、几何先验 | ① 从 2D 视频生成时空连续的 3D 场景（DriveGen3D、FastDrive‑DiT、FastRecon3D）<br>② GPU‑并行 SfM（cuSfM、MRASfM）显著加速且提升全局一致性<br>③ 融合几何先验（GPEM、SAIM）或光流（PFGS、GuideFlow3D）实现更完整、细节保真的 3D 重建 |
| **公平性、偏见与安全** | 方向性潜在空间对齐、属性‑自由子群发现、跨模态对抗 | ① 在人脸嵌入空间发现交叉属性子群（LatentAlign）<br>② 对广告、文本‑图像模型进行人口偏见分析（Face of Persuasion）<br>③ 开发隐蔽攻击检测框架（LoD）和隐式性暗示过滤（NDM） |
| **视频理解与动作识别** | 长序列 SSM、跨视图注意、证据‑优先采样 | ① StretchySnake 通过分辨率‑可变训练提升 SSM 对长短视频的适配性<br>② MAVR‑Net 通过多视角（RGB、光流、分割）+ 交叉‑视图注意实现微型飞行器（MAV）动作识别<br>③ EARL 通过证据‑优先强化帧采样，实现 “Select Less, Reason More” 的视频推理 |
| **低资源学习与数据集发布** | 大规模标注/弱标注数据集合、少样本/自监督 | ① CARDIUM、ClapperText、Aria Gen‑2 Pilot、Valeo Near‑Field 等提供全新跨模态标注资源<br>② 采用模型蒸馏、任务自适应微调、Few‑Shot Augmentation（如阶段性冻结的外科工具检测）降低标注门槛 |
| **高效轻量模型与加速** | CUDA、量化、结构化剪枝、轻量化生成网络 | ① cuSfM、PyCuSfM 用 CUDA 将 SfM 推到 5‑10× 加速<br>② 轻量 CycleGAN（仅 9k 参数）在荧光显微镜跨模态转化中保持性能<br>③ Quantized FCA、Noise2Detail、HiMA 在资源受限场景实现实时推理 |
| **跨模态多任务与统一框架** | 统一观测‑知识‑分析（OKA）范式、可混合 MoE、深度‑概念瓶颈 | ① UniMedVL 用 OKA 将图像、文字、实验报告统一到一个模型中<br>② FlexiReID 通过自适应 MoE 支持 7 种跨模态检索<br>③ LDCBM 用轻量解耦概念瓶颈提升解释性与鲁棒性 |

---

## 二、代表性工作与细节解析（按主题聚类）

### 1️⃣ 多模态医学影像与诊断

| 编号 | 论文标题 | 核心贡献 & 方法要点 | 任务/数据集 |
|------|-----------|----------------------|-------------|
| **[1]** | **CARDIUM: Congenital Anomaly Recognition with Diagnostic Images and Unified Medical records** | 首个公开 **胎儿超声 + 心脏彩超 + 母体临床表格** 多模态数据集（CARDIUM），并提出 **跨模态 Transformer + Cross‑Attention** 融合图像与表格特征，提升 CHD 检测 F1 至 **79.8%±4.8**，比单模态提升 11%（图像）/50%（表格）。 | 先天性心脏病（CHD）产前筛查；数据集已开源（GitHub、项目网站）。 |
| **[5]** | **Post-Processing Methods for Improving Accuracy in MRI Inpainting** | 对现有 MRI 病灶 inpainting 方法进行系统评估，发现单模型已进入性能瓶颈。提出 **模型集合 + 中值滤波/直方图匹配/像素平均 + 轻量 U‑Net 精细化** 流水线，显著提升解剖逼真度与定量指标；提供 2025 BraTS inpainting Docker。 | 脑部肿瘤 MRI 病灶填补（BraTS 2025）。 |
| **[12]** | **Cortical‑SSM: A Deep State Space Model for EEG and ECoG Motor Imagery Decoding** | 将 **深度状态空间模型** 扩展至 **时‑空‑频** 三维特征捕获，针对 EEG/ECoG MI 任务。实验覆盖 **2 大公开 EEG MI 数据集 + 1 ALS 患者 ECoG 临床数据**，在全部基线上取得领先。可视化解释表明模型关注神经学相关脑区。 | 运动意象（MI）分类/解码。 |
| **[13]** | **Adaptive transfer learning for surgical tool presence detection in laparoscopic videos through gradual freezing fine‑tuning** | 两阶段自适应微调：线性探测 → **渐进冻结**（逐层降低可学习参数），实现一次训练循环即完成。在 **Cholec80** 与 **CATARACTS** 两大内镜数据集上分别达到 **mAP 96.4%**，显著优于传统微调。 | 腹腔镜手术工具检测。 |
| **[18]** | **Robust High‑Resolution Multi‑Organ Diffusion MRI Using Synthetic‑Data‑Tuned Prompt Learning** | 通过 **Locally Smooth Phase (LoSP)** 高阶相位模型 + **合成 DWI 数据驱动的 Prompt 学习** 自动设定低秩 Hankel 重建参数，实现 **2×空间分辨率提升**，兼容 7 种解剖部位，获得 11 位放射科医师的统计显著优势（p<0.05）。 | 多器官多方向多 b‑值 DWI 重建（10k+ 临床扫描）。 |
| **[34]** | **Diffusion Bridge Networks Simulate Clinical‑grade PET from MRI for Dementia Diagnostics** | **3D diffusion bridge** 将 MRI + 病人基本信息映射到 **FDG‑PET**，在盲测中把三类（AD、bvFTD、健康）诊断准确率从 **75%→84.7%**，并提升医生诊断置信度。只需 **20 例本地病例** 即可微调部署。 | MRI→PET 跨模态模拟（阿尔茨海默等）。 |
| **[46]** | **Towards Label‑Free Brain Tumor Segmentation: Unsupervised Learning with Multimodal MRI** | 基于 **Multimodal Vision‑Transformer Auto‑Encoder (MViT‑AE)**，仅在健康 MRI 上自监督训练，利用 **早‑晚融合** 与 **SAM 后处理** 产生肿瘤分割。BraTS‑GoAT 2025 测得 **Whole‑Tumor Dice 0.437**，异常检测率 89.4%。 | 无标签脑肿瘤定位。 |
| **[47]** | **UniMedVL: Unifying Medical Multimodal Understanding And Generation Through Observation‑Knowledge‑Analysis** | 构建 **UniMed‑5M（5.6M 观测‑知识‑分析三元组）**，提出 **Progressive Curriculum Learning** 与 **UniMedVL** 单模型同时完成 **图像理解、报告生成、分割、合成** 8 项任务，实验显示在 5 项理解基准上超越专用模型，生成质量匹配专用合成模型。 | 医学多模态统一模型。 |
| **[45]** | **Valeo Near‑Field: a novel dataset for pedestrian intent detection** | 发布 **多模态近域感知数据集**（鱼眼摄像、LiDAR、超声、MoCap 3D Pose），并提供 **基准评估、嵌入式推理基准**。基准模型在姿态、轨迹预测上实现 85%+ 精度。 | 行人意图检测与 3D 姿态估计。 |
| **[54]** | **Mitigating Spurious Background Bias in Multimedia Recognition with Disentangled Concept Bottlenecks** | 轻量 **LDCBM** 在无区域标注的情况下实现 **概念解耦**（Grouper loss + joint concept supervision），显著提升概念与类别的对应度，并在背景掩码干预实验中验证对背景噪声的抑制能力。 | 多媒体识别的概念瓶颈改进。 |

> **趋势解读**：医学影像正从单一模态走向 **多源信息统一**（图像+表格+信号），Transformer 与 Vision‑Transformer 成为跨模态对齐的主流手段；同时 **无标签/弱标签自监督**、**后处理**（U‑Net、SAM）被广泛用于提升临床可用性。

---

### 2️⃣ 扩散模型与潜在空间创新

| 编号 | 论文标题 | 创新点与实验表现 |
|------|-----------|----------------|
| **[8]** | **Latent Diffusion Model without Variational Autoencoder** | **SVG** 直接在 **冻结 DINO 特征空间** 上训练扩散，配合轻量 Residual 分支恢复细节；训练加速、Few‑step 采样、生成质量提升（FID/CLIPScore 超基线）。 |
| **[11]** | **SHARE: Scene‑Human Aligned Reconstruction** | 通过 **单目 RGB → 人体网格 + 场景点云** 双向对齐，迭代关键帧位姿优化，实现更精确的人体‑场景耦合。 |
| **[14]** | **FreqPDE: Rethinking Positional Depth Embedding for Multi‑View 3D Object Detection Transformers** | 引入 **Frequency‑aware Spatial Pyramid Encoder** + **Cross‑view Scale‑invariant Depth Predictor**，利用混合深度监督提升 nuScenes 3D 检测 mAP。 |
| **[15]** | **PFGS: Pose‑Fused 3D Gaussian Splatting for Complete Multi‑Pose Object Reconstruction** | 对 **多姿势图像** 进行 **全局/局部配准 + 3D Gaussian Splatting 融合**，克服单姿势导致的遮挡缺失，实验在多基准上超越传统 3DGS。 |
| **[16]** | **LILAC: Long‑sequence Incremental Low‑latency Arbitrary Motion Stylization via Streaming VAE‑Diffusion with Causal Decoding** | 将 **离线 VAE‑Diffusion** 改为 **流式滑窗因果解码**，实现实时任意
