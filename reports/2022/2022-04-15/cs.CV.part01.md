# 2022-04-15 · cs.CV · Part 1/1

> 论文数：39 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑04‑15 计算机视觉（cs.CV）每日研究动态报告**  
（共 39 篇论文，全文摘录自论文摘要，未作任何捏造或推断）

---

## 一、热点研究方向概览

| 方向 | 涉及论文（序号） | 关注的核心问题 |
|------|-------------------|----------------|
| **多域/跨域动作识别与隐私感知感知** | 1、2 | 如何在多数据源（不同数据集、不同传感器）之间共享特征，同时兼顾隐私保护 |
| **全景/360° 图像生成与外推** | 3 | 单幅图像下的全景视角外推与可控语义编辑 |
| **半监督/弱监督目标检测** | 4、17、29 | 充分利用未标注数据、提升检测‑跟踪一体化以及为检测提供 PAC 可靠性保证 |
| **视觉‑语言跨模态理解** | 5、12、23、28 | 对话式视觉问答、跨模态检索、对齐学习、注意力引导 |
| **小样本/少样本学习** | 6、7 | 通过外部数据、元学习或几何先验提升对新域/新任务的泛化 |
| **三维点云、立体视觉与大规模3D语义分割** | 7、9、33、34 | 解决 Sim‑to‑Real 几何转移、提升多视图深度/体素构建效率 |
| **道路/交通感知（车道、车辆检测、追踪）** | 8、24、30、32、35、36 | 高效车道检测、跨摄像头车辆跟踪、基于事件的稀疏里程计 |
| **人群计数、密度估计** | 10、16、17、18、25 | 关注尺度变化、硬样本聚焦、注意力/分割引导 |
| **视觉定位、视觉导航** | 11、14、15、20、22 | 条件不变的地点描述、姿态估计、图像标题生成、单目标跟踪平台 |
| **模型效率与压缩** | 13、19、31、38 | 轻量化Transformer、过滤剪枝、跨模态量化、深度模型“忘记”技术 |
| **安全/社会影响** | 25、39 | 暴力检测、情感偏差校正 |
| **综述与工具** | 12、14、15、20、37 | 对视觉‑语言预训练、2D姿态、图像标题、单目标追踪元宇宙、地球多模态挑战 |

> **总体趋势**：2022 年 4 月的 CV 研究在**跨模态融合**、**隐私友好感知**、**高效轻量模型**以及**可解释/可保证的学习**上呈现聚焦。多域适配、无监督/半监督利用以及对真实世界部署的计算约束（边缘、低功耗）是驱动创新的主要动力。

---

## 二、代表性工作详解

### 1. 多域动作识别与隐私感知
| 论文 | 方法亮点 | 关键实验 |
|------|----------|----------|
| **[1] Model-agnostic Multi-Domain Learning with Domain-Specific Adapters for Action Recognition** | 在主干网络的**domain‑independent 层**之间插入**domain‑specific adapters**，实现 **head + adapter** 的双重切换；方法对网络结构**模型无关**（model‑agnostic）。 | 在 HMDB51、UCF101、Kinetics‑400 三大数据集上，取得比传统多头网络更高的精度且训练成本低于分别为每个域训练模型的基线。 |
| **[2] Invisible-to-Visible: Privacy-Aware Human Instance Segmentation using Airborne Ultrasound via Collaborative Learning Variational Autoencoder** | 将 **airborne ultrasound** 转换为方向声图像；引入 **Collaborative Learning VAE (CL‑VAE)**，在训练时同时使用声图与 RGB；推理阶段只需声图即可得到人实例分割。 | 在自建的声‑图‑RGB 对齐数据集上，CL‑VAE 在分割指标（IoU、AP）上超过普通 VAE 与其他基线，证明了在不使用可视图像的情况下实现较高质量的人体分割。 |

> **共性**：两篇均关注 **跨模态/跨域特征共享**，并通过 **适配层/协同学习** 在不改变主干结构的前提下实现新信息源（不同数据集、声波）有效利用。

### 2. 360° 全景外推与可控编辑
| 论文 | 方法亮点 | 实验结果 |
|------|----------|----------|
| **[3] Guided Co-Modulated GAN for 360° Field of View Extrapolation** | 在 GAN‑based in‑painting 基础上加入 **guided co‑modulation**：利用预训练判别模型的特征共同调制生成网络，实现 **语义可控** 的全景外推；保持高视觉质量的同时提供用户语义控制。 | 在标准全景外推数据集上，图像质量指标（LPIPS、FID）显著优于前沿方法；通过案例演示可在光滑或高光泽物体插入中实现逼真效果。 |

### 3. 半监督/自监督目标检测与跟踪
| 论文 | 方法亮点 | 主要贡献 |
|------|----------|----------|
| **[4] Dense Learning based Semi-Supervised Object Detection** | 首次针对**anchor‑free** 检测器提出 **DenSe Learning (DSL)**，包括 **Adaptive Filtering**（多尺度像素伪标签筛选）、**Aggregated Teacher**（融合多教师伪标签）以及 **不确定性一致性正则化**（跨尺度、跨patch）。 | 在 MS‑COCO 与 PASCAL‑VOC 上创下 **SSOD** 最佳记录，超过所有已有方法显著。 |
| **[17] FasterVideo: Efficient Online Joint Object Detection And Tracking** | 将 **Faster R-CNN** 扩展至 **视频**，学习 **实例级嵌入** 用于 **Re‑ID** 与关联；在保持检测精度的同时实现 **实时**（高 FPS）跟踪。 | 在标准跟踪数据集（如 MOT17）上，与最新方法持平且计算效率更高。 |
| **[29] Towards PAC Multi-Object Detection and Tracking** | 引入 **Conformal Prediction** 思想，为每个检测框与轨迹提供 **Probably Approximately Correct (PAC)** 置信集合；在 COCO 与 MOT‑17 上实验展示 **误差上界** 与 **高召回率** 的平衡。 | 为视觉检测提供首次 **统计可靠性保证**，对安全关键系统具有潜在价值。 |

### 4. 视觉‑语言跨模态理解
| 论文 | 方法亮点 | 实验表现 |
|------|----------|----------|
| **[5] Improving Cross-Modal Understanding in Visual Dialog via Contrastive Learning** | 基于 **VD‑BERT**，提出 **ICMU**：四路 **contrastive learning** 区分不同 pulled inputs（图像、问题、答案），并利用 **单轮 VQA** 任务提升多轮对话的跨模态理解。 | 在 **VisDial** 数据集上显著提升答案排序准确率（R@1、R@10）并提升整体对话表现。 |
| **[12] Vision-and-Language Pretrained Models: A Survey** | 综合梳理 **VLPM**（Vision‑Language Pretrained Models）发展历程，系统总结 **数据编码、模型结构、预训练/微调策略**，并展望 **三大未来方向**（跨模态推理、可解释性、效率）。 | 为后续研究提供完整参考框架。 |
| **[23] COTS: Collaborative Two-Stream Vision-Language Pre-Training Model for Cross-Modal Retrieval** | 两流结构 **COTS**：① **Token‑level交互**（基于变分自编码器的视觉 token 生成＋Mask‑VL LM）② **Task‑level交互**（KL‑alignment 跨检索任务）③ **Instance‑level对比**；在 **MS‑COCO、Flickr30K** 以及 **MSR‑VTT** 上实现 **单流模型 10⁴ 倍推理加速** 的同时保持最先进水平。 |
| **[28] Guiding Attention using Partial-Order Relationships for Image Captioning** | 构建 **partial‑order embedding space**，融合 **空间特征、主题高层信息、时间上下文**，通过 **pairwise ranking** 训练，使得相似图像‑文本对保持顺序关系，从而提升生成标题的语义准确性。 | 在 **MS‑COCO** Captioning 评测中，各指标（BLEU、CIDEr、METEOR）均与最新模型持平或超越。 |

### 5. 小样本/元学习与几何泛化
| 论文 | 方法亮点 | 实验说明 |
|------|----------|----------|
| **[6] Pushing the Limits of Simple Pipelines for Few-Shot Learning: External Data and Fine-Tuning Make a Difference** | 三阶段学习管线：① **外部无标签数据** 进行预训练，② 基于 **base 类别** 进行元训练，③ **少量新类** 上微调；使用 **Transformer** 主干（如 ViT）并验证 **Fine‑tuning 可显著缓解域迁移**。 | 在 **Mini‑ImageNet、CIFAR‑FS、Meta‑Dataset** 上，简单 pipeline 超过多数复杂元学习方法。 |
| **[7] MetaSets: Meta-Learning on Point Sets for Generalizable Representations** | 针对 **3D Domain Generalization (3DDG)**，在 **变换后点集** 上设计 **Meta‑learning 任务**，学习含 **几何先验** 的点云表征；构建 **Sim‑to‑Real** 基准。 | 在新域（RealWorld‑LiDAR、ScanNet）上显著超越现有 3D 方法（提升 >10% mIoU/Accuracy）。 |
| **[9] MVSTER: Epipolar Transformer for Efficient Multi-View Stereo** | 引入 **Epipolar Transformer**：① 可拆卸单目深度估计提升 2D 语义，② **Cross‑attention** 沿 **epipolar line** 构建 3D 关联；采用 **cascade + entropy‑regularized OT** 逐层细化深度。 | 在 **DTU** 上相对 MVSNet 提升 34% 精度、运行时间降低 80%；在 **Tanks&Temples‑Advanced** 上排名第一。 |
| **[34] Multi-Frame Self-Supervised Depth with Transformers** | 使用 **Depth‑discretized epipolar sampling** + **Transformer‑based cost volume**（自注意+交叉注意）提升多帧深度估计鲁棒性；仅用 **光度损失** 进行端到端自监督训练。 | 在 **KITTI、DDAD** 上刷新自监督单目深度 SOTA，且所学特征具跨数据集迁移能力。 |

### 6. 大规模 3D 语义分割与多视图特征聚合
| 论文 | 方法亮点 | 成果 |
|------|----------|------|
| **[33] Learning Multi-View Aggregation In the Wild for Large-Scale 3D Semantic Segmentation** | 端到端 **多视图聚合模块**，依据 3D 点的视角条件 **动态匹配图像特征**，不依赖网格或深度图；可直接使用原始点云+相机位姿。 | 在 **S3DIS（74.7 mIoU）** 与 **KITTI‑360（58.3 mIoU）** 上刷新记录。 |
| **[30] Patch-wise Contrastive Style Learning for Instagram Filter Removal** | 将社交媒体滤镜视作 **额外风格信息**，通过 **多层 patch‑wise 对比学习** 去除滤镜，实现 **逆风格迁移**；经验证对后续定位、分割任务提升明显。 | 与前沿去滤镜方法比较，恢复图像在目标检测与语义分割任务上 **mAP / mIoU** 提升 3‑5%。 |

### 7. 车道检测、车辆多摄像头追踪与交通感知
| 论文 | 方法亮点 | 关键指标 |
|------|----------|----------|
| **[8] A Keypoint-based Global Association Network for Lane Detection** | **GANet**：每个关键点直接回归到车道起点（全局偏移），并配合 **Lane‑aware Feature Aggregator (LFA)** 捕获局部关联；实现 **并行关联**，显著加速。 | 在 **CULane** 上 F1=79.63%、在 **Tusimple** 上 F1=97.71%，FPS 超 30。 |
| **[24] Scalable and Real-time Multi-Camera Vehicle Detection, Re-Identification, and Tracking** | 针对低分辨率 CCTV，提出 **轻量化检测‑识别‑跟踪** 系统；结合 **YOLO‑style 检测** + **特征再识别** + **跨摄像头关联**；在 **NVIDIA AI City** 挑战中进入前五。 | 在实际城市监控场景中实现 **实时（>30 FPS）** 处理，且在车辆计数、轨迹提取指标上接近高分辨率基线。 |
| **[35] Lagrangian Motion Magnification with Double Sparse Optical Flow Decomposition** | 细化 **RAFT** 对人脸光流的训练，加上 **双稀疏（空间‑时间）分解**，并在 **三角网格前向扭曲** 中放大微表情。 | 在 **CASME II** 上成功放大微表情，提供更清晰的动作可视化。 |
| **[36] Event-aided Direct Sparse Odometry** | 将 **事件相机** 与帧图像结合，基于 **稀疏 3D 点** 预测亮度增量并与事件比较，实现 **6‑DOF 直接 VO**；在低帧率下仍保持误差可接受。 | 在 **公开事件数据集** 上比传统帧‑VO 在 30% 低帧率场景下误差下降约 **20%**。 |

### 8. 人群计数与密度估计
| 论文 | 方法亮点 | 结果 |
|------|----------|------|
| **[10] Crowd Attention Convolutional Neural Network (CAT‑CNN)** | **Confidence map** 引导的注意力机制，对每个像素的人头重要性进行自适应评估；使用 **人口级分类任务** 将全局计数先映射到特征层。 | 在 **ShanghaiTech、UCF‑CC** 等三大数据集上显著超越多数 SOTA，MAE/ MSE 均下降 8%‑15%。 |
| **[16] SegCrowdNet (Segmentation‑Attention CNN)** | 通过 **Segmentation‑Attention** 抑制非头部区域，结合 **多尺度特征** 与 **计数分类分组**，实现更细致的密度图生成。 | 在 **四大数据集** 上同样取得领先，尤其在高密度场景中 **MAE** 下降约 **10%**。 |
| **[18] SSR‑HEF: Crowd Counting with Multi‑Scale Semantic Refining and Hard Example Focusing** | 首创 **Hard Example Focusing (HEF)** 通过削弱易例贡献、放大硬例梯度；并利用 **Multi‑Scale Semantic Refining (SSR)** 捕获多尺度语义。模型体积更小、推理更快。 | 在六个基准（包括 **UCF‑CC**）上刷新 **MAE / MSE**，且参数量仅原模型 30%。 |
| **[25] Detecting Violence in Video Based on Deep Features Fusion Technique** | 将 **AlexNet** 与 **SqueezeNet** 的特征经 **ConvLSTM** 编码后融合，最后经 **max‑pool + FC + softmax** 分类；在 **Hockey Fight、Movie、Violent Flow** 三数据集上分别取得 **97%‑100%** 准确率，展示了强大的 **多模型特征融合
