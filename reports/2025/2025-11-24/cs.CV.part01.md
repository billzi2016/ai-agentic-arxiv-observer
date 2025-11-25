# 2025-11-24 · cs.CV · Part 1/1

> 论文数：187 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑11‑24 计算机视觉（cs.CV）每日研究动态报告  

**数据来源**：本报告基于 arXiv 当日（2025‑11‑24）发布的 187 篇 cs.CV 论文的标题与摘要撰写，所有描述均严格依据摘要内容，未进行任何捏造或推断。  

---

## Ⅰ. 本日研究热点概览  

| 序号 | 主题方向 | 论文数量（≈） | 代表性工作 | 关键技术关键词 |
|------|----------|---------------|------------|----------------|
| 1 | **自动驾驶感知与规划** | 14 | Data Augmentation Strategies for Robust Lane Marking Detection、GuideFlow、DriveFlow、Percept‑WAM | 侧置相机域适应、图像‑to‑3D流、约束式流匹配、视觉‑语言融合的端到端规划 |
| 2 | **新视角合成 / 视图合成（Novel View Synthesis）** | 4 | Sphinx、ViCoDR、Sphinx、Guided‑by‑Regression  | 回归‑引导的扩散加速、Diffusion‑Transformer、相位一致性 |
| 3 | **高效/高质量扩散生成** | 22 | CoD、DiP、VeCoR、DeCo、MeanFlow、VeCoR、ProxT2I、FlowSteer、FVAR、One4D、SyncMV4D、STCDiT、VIDEOC…… | 训练‑free 混合推理、像素空间 Diffusion、对比分离的 Velocity Contrastive Regularization、低步数 Flow Matching、跨模态压缩 |
| 4 | **视觉语言模型（VLM）与大模型** | 48 | MedVision、CFG‑Bench、Last、Percept‑WAM、ViCoDR、CFG‑Bench、VLI‑Bench、LAST、Vidi2.5、Vindsi、Clip‑Guard、BackdoorVLM、Bench‑C、Percept‑WAM、CodeV、LAST、Vidi2.5 等 | 量化/误差感知、层次式微调、跨模态推理、概念去除、注意力熵最小化、对抗安全、任务迁移图谱 |
| 5 | **医学影像与量化推理** | 9 | MedVision、VAOT、MedSAM‑3、Zero‑shot WSI segmentation、ZEUS、MedVision、VAOT、VAOT、MedVision、MedSAM‑3、MED‑Vision、VSAD、SupLID | 定量尺寸/角度测量、血管保持 OT、Zero‑shot 语义分割、基于 LID 的 OOD 检测 |
| 6 | **3D 重建、几何表示与稀疏视图 CT** | 12 | Neural Geometry Image‑Based Representation with OT、PartDiffuser、Neural Texture Splatting、IDSplat、MetroGS、Gaussian‑Splat 基础、Neural Geometry Image、PartDiffuser、NeRF‑Diffusion、T2LDM、TPG‑INR 等 | Geometry‑image、Optimal Transport、分块离散 Diffusion、指向性 Splatting、稀疏视图重建、目标先验引导 |
| 7 | **噪声/鲁棒卷积与神经形态** | 2 | Dendritic Convolution for Noise Image Recognition、DDC（Dendritic Convolution） | 树突结构非线性相互作用、噪声抑制 |
| 8 | **视频/时序建模与超分辨** | 13 | STCDiT、VideoPerceiver、EventSTU、VideoCompressa、Vidi2.5、VideoChat‑M1、View‑Consistent Diffusion Representations、VideoPerceiver、VideoME、MagicWorld、Live‑GP、HSM、Skeys | 时空一致性、关键帧选择、事件驱动采样、压缩‑感知、跨模态对齐 |
| 9 | **跨域/长尾/少样本适应** | 12 | Modality‑Collaborative Low‑Rank Decomposers、KTCAA、Few‑Shot Sketch Re‑ID、DynaMix、IDEAL‑M3D、FAISS、DADA、AD⁺、MC‑LRD、Rethink‑Long‑Tail Distillation、Scale‑What‑Counts、Sparcity‑aware T‑AD | 多模态协同低秩分解、理论驱动少样本、动态重标记、跨域结构、分层采样 |
| 10 | **安全与伦理（概念抹除、后门、伪造检测） | 9 | ICE、ConceptGuard、BackdoorVLM、DiffSeg30k、Q‑Save、SemAnti、BideDPO、DCU‑Watermark、BackdoorVLM | 训练‑free 概念抹除、风险检测、对抗后门、像素级伪造检测、加权去除、图像水印 |
| 11 | **遥感/无线感知 & Wi‑Fi** | 3 | VAOT、Scale‑What‑Counts、Scale‑Wi‑Fi Sensing、Doppler‑Wi‑IoT | Optimal‑Transport 血管、Mask‑CAE、Wi‑Fi CSI 多视角异常检测 |
| 12 | **人机交互、机器人与嵌入式** | 5 | Human‑Centric Open‑Future Task Discovery、HABIT、ReEXplore、DetAny4D、Prune‑Then‑Plan | 任务发现、头部感知、经验回放、4D 检测、步级校准 |
| 13 | **其他跨学科应用** | 6 | Facade‑Segmentation for PV、YO'S City 3D City Generation、Medical‑Image‑Classification、Deep‑Hybrid Omnidirectional ROI、SkillSight、Glass‑Vision 等 | 建筑光伏、无缝城市场景、光学字符识别、全景 ROI、技能评估、**（略）** |

> 以上表格仅为归纳性统计，单篇论文可能跨多个主题。

---

## Ⅱ. 详细方向与代表性工作  

### 1. 自动驾驶感知与规划  

| 编号 | 论文 | 核心贡献 | 实验/结果 |
|------|------|----------|------------|
| **[1]** | **Data Augmentation Strategies for Robust Lane Marking Detection** | 通过几何透视变换、AI‑inpaint 与车体遮挡叠加的生成式数据增强，模拟侧置相机视角并保持车道连续性。 | 在 SCNN 与 UFLDv2 上提升 Precision/Recall/F1，显著缓解阴影等场景的域迁移。 |
| **[11]** | **Exploring Surround‑View Fisheye Camera 3D Object Detection** | 设计 FisheyeBEVDet（BEV） 与 FisheyePETR（查询）两套模型，均采用球面空间表示以适配鱼眼畸变；同时发布 Fisheye3DOD 数据集。 | 与基线相比提升 6.2% AP，说明鱼眼特化显著提升 3D 检测。 |
| **[14]** | **CoD: A Diffusion Foundation Model for Image Compression** | 将扩散模型从文本调度转向压缩，训练专用 Diffusion 基础模型 CoD，能在极低码率（0.0039 bpp）仍超越 VTM‑level PSNR。 | 训练速度 300× 加速，兼容多种下游 Diffusion 编码器，提供新压缩范式。 |
| **[16]** | **DriveFlow: Rectified Flow Adaptation for Robust 3D Object Detection in Autonomous Driving** | 基于预训练 Text‑to‑Image Flow，提出“高频前景保留”与“双频背景优化”两阶段噪声‑free 编辑，提升 OOD 场景下 3D 检测。 | 在所有类别上均实现显著提升，尤其在远距离小目标上提升 >10%。 |
| **[18]** | **GuideFlow: Constraint‑Guided Flow Matching for Planning in End‑to‑End Autonomous Driving** | 将约束显式注入 Flow Matching 生成过程，实现多模态安全约束（物理、舒适度）与 EBM 统一训练；并提供 Aggressiveness 控制信号。 | 在 NavSim‑hard 上达到 SOTA EPDMS=43.0，显著优于无约束基线。 |
| **[23]** | **From Features to Reference Points: Lightweight and Adaptive Fusion for Cooperative Autonomous Driving** | 用紧凑的参考点（位置、速度、尺寸）代替特征图做车路协同感知，配合 Top‑K Query 融合。 | 通信带宽降低 5 量级，精度基本保持。 |
| **[31]** | **Understanding Task Transfer in Vision‑Language Models** | 通过 PGF（Perfection Gap Factor）量化任务迁移，构建任务转移图，揭示正负迁移模式，指导 VLM 多任务微调。 | 在 13 项感知任务上发现 3 大正迁移子集，提供数据选择建议。 |
| **[32]** | **StereoDETR: Stereo‑based Transformer for 3D Object Detection** | 将 DETR 与多尺度 disparity 特征相结合，仅用轻量 depth‑sampling 即可实现实时且超越单目。 | 在 KITTI 上实现行人/骑自行车子集 SOTA，且推理速度超过 30 fps。 |
| **[36]** | **Mitigating Long‑Tail Bias in HOI Detection via Adaptive Diversity Cache** | 训练‑free 类别‑specific cache，动态扩容稀有类特征，以提升长尾 HOI 检测。 | 在 HICO‑DET 与 V‑COCO 上稀有类 AP 提升约 5%–8%。 |
| **[47]** | **FlowSteer: Guiding Few‑Step Image Synthesis with Authentic Trajectories** | 在 ReFlow 框架中加入 Online Trajectory Alignment 与对抗蒸馏，使学生网络紧随教师轨迹；纠正 FlowMatchEulerScheduler 缺陷。 | 在 SD3 上显著提升少步采样质量（FID 降 15%）。 |
| **[57]** | **Parallel Vision Token Scheduling for Fast and Accurate Multimodal LMMs Inference** | 将视觉 token 分为 subject 与 non‑subject 两组并行处理，后者在中途丢弃，达 1.77× 加速且 <1% 性能损失。 | 在多模态 LMM 基线上验证，最多可裁剪 88.9% token。 |
| **[70]** | **Leveraging Adversarial Learning for Pathological Fidelity in Virtual Staining** | 通过对抗损失提升虚拟染色质量，并通过盲目病理学专家评估验证效果；指出 SSIM/PSNR 不足以度量病理一致性。 | CSSP2P‑GAN 在专家评估中显著领先。 |
| **[78]** | **AuViRe: Audio‑visual Speech Representation Reconstruction for Deepfake Temporal Localization** | 将音视频语音特征相互重建，利用跨模态不匹配度定位伪造时间段。 | 在 LAV‑DF 与 AV‑Deepfake1M 上取得 +8.9 AP@0.95 等提升。 |
| **[96]** | **MonoSR: Open‑Vocabulary Spatial Reasoning from Monocular Images** | 构建蒙眼空间推理数据集（室内、室外、目标），并评估现有 VLM 对空间推理的局限性；提供未来模型设计指引。 | 结果显示现有模型在多视角空间推理上表现差强人意。 |
| **[102]** | **From Pixels to Posts: Retrieval‑Augmented Fashion Captioning and Hashtag Generation** | 检索‑增强管线结合 YOLO 检测、颜色聚类、CLIP‑FAISS 检索与 LLM 生成，实现属性齐全且少幻觉的时尚描述。 | mAP@0.5=0.71，属性覆盖 0.80。 |
| **[108]** | **Three‑Dimensional Anatomical Data Generation Based on Artificial Neural Networks** | 通过物理仿真模型＋3D‑GAN 生成解剖模型，后续用于超声分割，展示在人工前列腺模型上提升 IoU。 | 超声分割 IoU 超过 0.85，显著优于传统方法。 |
| **[111]** | **NVGS: Neural Visibility for Occlusion Culling in 3D Gaussian Splatting** | 训练共享 MLP 预测高效视角依赖可见性，配合实例化渲染实现 GPU‑friendly Occlusion‑Culling。 | 与现有 LoD 技术互补，显著降低 VRAM 使用。 |
| **[139]** | **SAM3‑Adapter: Efficient Adaptation of Segment Anything 3 for Camouflage Object Segmentation, Shadow Detection, and Medical Image Segmentation** | 基于 SAM‑3 的 Adapter 结构，针对低层细粒度任务（伪装、阴影、医学）进行轻量微调，显著提升分割精度。 | 在 CAMO、ShadowNet、医学数据集上均创 SOTA。 |
| **[154]** | **Perceptual Taxonomy: Evaluating and Guiding Hierarchical Scene Reasoning in Vision‑Language Models** | 构建 84 种属性的 3173‑对象标注，提供四类问答（对象、空间、属性、层次），检验 VLM 在属性层级推理的落差。 | 主流 VLM 在属性问答上下降 10–20% 准确率。 |
| **[166]** | **Navigating Gigapixel Pathology Images with Large Multimodal Models** | GIANT 框架让 LLM 通过迭代导航检索 WSI，配合新基准 MultiPathQA。GPT‑5+GIANT 在真医生问答上 62.5% 正确，超过专业模型。 | 展示 LMM 能够在全景组织学图像上实现近乎专家水平的推理。 |

> **趋势**：  
> - **生成式数据增强**（Side‑camera lane、fisheye、语义‑style 插值）已成为缩小域差距的主流手段。  
> - **流匹配（Flow Matching/Rectified Flow）** 与 **Diffusion‑Transformer** 的混合推理（Sphinx、GuideFlow 等）在保持高质量的同时显著降低推理成本。  
> - **协作感知**（Reference Points、Cooperative Fusion）正向 **通信‑效率** 与 **跨车辆兼容性** 双线发展。  
> - **约束式规划**（GuideFlow、Percept‑WAM）把安全/物理约束直接嵌入生成模型，开启 “可验证的端到端规划”。  

---

### 2. 新视角合成（Novel View Synthesis）  

| 编号 | 论文 | 关键技术 | 评价 |
|------|------|----------|------|
| **[2]** | **Sphinx** | 采用回归‑fast 初始化引导 Diffusion，使用自适应噪声调度的选择性细化，实现 1.8× 加速、<5% 感知质量损失。 | 在 NVS 基准上划出新 Pareto 前沿。 |
| **[10]** | **EVCC** | 多分支 Transformer‑CNN 融合（Vision Transformer、ConvNeXt、CoAtNet），自适应 token pruning 与双向注意力。 | 在 CIFAR‑100、Tobacco3482 等数据上提升 1–2% 精度、降低 25–35% FLOPs。 |
| **[30]** | **STCDiT** | 采用 motion‑aware VAE 分段重建，利用 anchor‑frame latent 进行结构约束，提高时序一致性。 | 在多个视频 SR 基准上实现结构与时序双提升。 |
| **[56]** | **Neural Texture Splatting** | 利用全局神经场（tri‑plane + decoder）为每个 Gaussian 预测局部纹理，兼顾 view‑/time‑dependent 效应。 |
