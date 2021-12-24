# 2021-12-22 · cs.CV · Part 1/1

> 论文数：48 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑12‑22 cs.CV 研究动态报告  
（共 48 篇论文，重点摘要提炼）

---

## Ⅰ. 关键热点概览  

| 热点方向 | 代表性工作 | 主要技术趋势 |
|----------|-----------|--------------|
| **跨域/跨数据集适应** | AdaptPose、MCRN、BAL、BEVDet、YOLO‑Z、Ghost‑dil‑NetVLAD | 通过生成式合成、对抗学习或多中心记忆实现 **数据分布迁移**；强调 **无标签/少标签** 适应、在线可信度评估。 |
| **轻量化与边缘部署** | MOSAIC、Ghost‑dil‑NetVLAD、EyePAD、EyePAD++、YOLO‑Z、Reflash Dropout (SR) | 采用 **硬件友好算子**（深度可分离卷积、Ghost 模块、稀疏 dropout）和 **蒸馏/多任务学习**，在移动端实现 **准确率+计算效率** 双提升。 |
| **少样本 / 零样本学习** | VAT（Few‑Shot Seg）、Few‑Shot Font Generation、Meta‑Learning Image Translation、Barely‑Supervised Learning、Few‑Shot Object Detection Survey | 融合 **对比学习、生成式数据扩增、任务元学习**；从 **few‑shot分割** 到 **few‑shot字体**、**few‑shot目标检测** 全面覆盖。 |
| **多模态融合与医学智能** | 融合 EHR+影像注意力模块、AdaCon（对比回归）、DepthNet+Mask‑Guided RGB‑D Face、MEEP、Self‑Supervised Curricular DL（皮肤病） | **跨模态注意力、对比学习、信息增益正则** 成为提升医学诊断可靠性的核心手段。 |
| **3D 人体姿态与点云理解** | AdaptPose (3D Pose)、Multi‑modal 3D Pose for AV、CLEVR3D (VQA‑3D)、NICE‑SLAM、MVP 点云挑战、Geodesic GP‑Kernel | **跨视角合成、弱监督 2D → 3D、点云自监督、层次式隐式表示** 是推动 3D 场景感知的关键。 |
| **生成式模型与伪造检测** | JoJoGAN、DA‑FDFtNet、DeepFake 检测 (Dual Attention) | **单例学习、GAN‑逆映射、双注意力特征融合** 实现 **高速高质量风格迁移** 与 **AI 伪造图像检测**。 |
| **可解释性与可信度评估** | 眼动‑显著图比较 (Grad‑CAM)、Maximum Entropy on Erroneous Predictions (MEEP)、Credibility Scoring for AV Perception、BAL OOD 检测 | 通过 **眼动数据、熵正则、对抗生成特征** 为模型提供 **可视化解释** 与 **可信度度量**。 |
| **时空建模与动作识别** | Temporal Shape 数据集、Recur‑Attend‑Convolve 研究 | **递归结构 vs. 3D‑CNN vs. Transformer** 在跨域鲁棒性上进行系统化对比，显示 **递归 inductive bias** 对域迁移有潜在优势。 |

下面对每篇论文逐一归类、阐释其贡献及实验设置，帮助非专业读者快速把握研究要点。

---

## Ⅱ. 详细论文梳理  

### 1. 跨域适应与可信度评估  

| 编号 | 题目 | 贡献要点 |
|------|------|----------|
| **[1] AdaptPose** | **AdaptPose: Cross‑Dataset Adaptation for 3D Human Pose Estimation by Learnable Motion Generation** | - 解决 3D 人体姿态在 **跨数据集** 时的显著下降。<br>- 采用 **对抗式生成器**：从源数据产生带有目标视角、摄像机姿态的合成 3D 动作序列，仅依赖 **2D 姿态标注**。<br>- 在 **Human3.6M、MPI‑INF‑3DHP、3DPW、Ski‑Pose** 四大基准上，比前人提升 **14%**（跨数据集）与 **16%**（半监督）。 |
| **[7] BAL** | **Out‑of‑distribution Detection with Boundary Aware Learning** | - 引入 **生成式 OOD 特征**（从易到难）并用 **判别器** 学习 ID/ OOD 边界。<br>- 在多种分类基准上将 **FPR95** 降低最高 **13.9%**，实现 **SOTA**。 |
| **[6] Credibility Scoring** | **Exploring Credibility Scoring Metrics of Perception Systems for Autonomous Driving** | - 评估多种 **离线/线上评分指标** 在 **天气、噪声** 等真实扰动下对检测可信度的表现。<br>- 通过 **非对抗扰动** 的实验，展示离线指标可转化为 **在线预警** 的潜力，为安全决策提供设计指引。 |
| **[21] BEVDet** | **BEVDet: High‑performance Multi‑camera 3D Object Detection in Bird‑Eye‑View** | - 将 3D 检测任务搬到 **鸟瞰视图 (BEV)**，实现 **高精度 + 低计算**。<br>- **BEVDet‑Tiny** 只需 **215.3 GFLOPs**，速度 **9.2×**（15.6 FPS）且 mAP ≈ 31.2%；**BEVDet‑Base** 超越所有已发布结果（+9.8% mAP）。<br>- 采用专用 **数据增强** 与 **改进 NMS**。 |
| **[22] YOLO‑Z** | **YOLO‑Z: Improving small object detection in YOLOv5 for autonomous vehicles** | - 针对 **小目标**（远距离行人、路标）在 **YOLOv5** 基础上进行结构、连接和参数微调。<br>- 在 50% IOU 小目标评测上提升 **6.9% mAP**，仅增加 **3 ms** 推理时延。 |
| **[8] Ghost‑dil‑NetVLAD** | **Ghost‑dil‑NetVLAD: A Lightweight Neural Network for Visual Place Recognition** | - 结合 **GhostCNN（轻量 Ghost 模块）** 与 **可学习 VLAD**，加 **膨胀卷积** 获得更强空间语义。<br>- FLOPs 与参数分别比 **VGG16‑NetVLAD** 下降 **99.04% / 80.16%**，并保持相当识别精度。 |
| **[30] DA‑FDFtNet** | **Dual Attention Fake Detection Fine‑tuning Network** | - 将 **预训练模型 + Fine‑Tune Transformer + MBBlockV3 + 通道注意力** 融合，用于检测 **GAN/DeepFake** 人脸图像。<br>- 在 **FaceForensics++** 与多种 GAN 数据集上超越基线。 |
| **[45] MEEP** | **Maximum Entropy on Erroneous Predictions (MEEP): Improving model calibration for medical image segmentation** | - 仅对 **错误像素** 施加 **最大熵正则**，提升模型 **校准度** 与 **分割质量**（白质高信号、心房 MRI）。<br>- 与主流分割损失兼容，无模型结构改动。 |

**共性与趋势**  
- **生成式对抗学习**（AdaptPose、BAL）与 **记忆/多中心对比**（MCRN）成为跨域适应的主流手段。  
- 对 **实时可信度评估**（Credibility Scoring、BAL）和 **小目标检测**（YOLO‑Z）需求驱动了 **轻量化、在线指标** 的研究。  

---

### 2. 轻量化与边缘智能  

| 编号 | 题目 | 亮点 |
|------|------|------|
| **[2] EyePAD / EyePAD++** | **Distillation‑based joint Eye Authentication & PAD** | - 仅使用 **眼眶图像**（无虹膜切割），通过 **蒸馏** 消除 **任务忘记**。<br>- EyePAD++ 在 **PAD** 上突破 SOTA，验证同等 **EA** 性能，并在 **用户‑用户** 验证中表现稳健。 |
| **[3] MOSAIC** | **Mobile Segmentation via decoding Aggregated Information and encoded Context** | - **非对称 Encoder‑Decoder**：轻量多尺度编码 + 混合解码。<br>- 以 **MLPerf** 为基准，实现 **5%** 绝对精度提升，成为移动端语义分割新标杆。 |
| **[4] Breast Cancer CNN** | **Convolutional neural network based on transfer learning for breast cancer screening** | - 将 **多网络平行融合 + 投票机制** 用于 **乳腺超声** 分类。<br>- 通过 **5‑fold CV + Bagging** 达到 **99.5%** 准确率、**99.6%** 敏感度。 |
| **[5] JoJoGAN** | **One Shot Face Stylization** | - 只需 **1 张参考风格图** + **30 秒** 训练，即可在 **StyleGAN** 上完成 **高分辨率** 风格迁移。<br>- 通过 **GAN 逆映射 + Style‑mixing** 生成配对数据，支持极端风格（如动物脸）。 |
| **[20] IGNet** | **Exploring Inter‑frequency Guidance of Image for Lightweight Gaussian Denoising** | - 采用 **离散小波变换 (DWT)** 将特征分为 **低/高频**，低频指引高频去噪。<br>- 轻量结构在 **PSNR/SSIM** 上与 SOTA 相当。 |
| **[36] Reflash Dropout** | **Dropout in Image Super‑Resolution** | - 将 **Dropout** 放在网络尾部，实现 **多退化** 场景下的 **泛化提升**。<br>- 通过 **网络解释工具** 阐释 Dropout 对低频/高频特征的影响。 |
| **[38] Ultra‑Low‑Latency SNN** | **Can Deep Neural Networks be Converted to Ultra Low‑Latency Spiking Neural Networks?** | - 通过 **分布匹配** 改进 **DNN→SNN** 转换，使 **CIFAR‑100** 在 **2‑time‑steps** 下达到 **64.19%**，能耗降低 **~159×**。 |
| **[23] 2‑Stage U‑Net Skeletonization** | **Binary Image Skeletonization Using 2‑Stage U‑Net** | - 将 **U‑Net** 拆分为 **形状最小化** 与 **细化** 两阶段，显著提升骨架视觉质量。<br>- 提出 **M‑CCORR**（归一化相关系数）作为评价指标，克服 F1 的像素偏移敏感性。 |

**共性**：大量工作围绕 **“计算预算‑精度平衡”** 展开，**蒸馏、轻量卷积（Ghost、Depthwise）、对抗/生成式数据扩增** 成为核心技术手段。

---

### 3. 3D 人体姿态与点云理解  

| 编号 | 题目 | 贡献 |
|------|------|------|
| **[1] AdaptPose**（已在跨域章节出现） |  |  |
| **[39] Multi‑modal 3D Pose for AV** | **Multi‑modal 3D Human Pose Estimation with 2D Weak Supervision in Autonomous Driving** | - 使用 **Waymo Open Dataset**：RGB + LiDAR + 弱监督 **2D 关键点**。<br>- 辅助 **分割分支** 帮助 LiDAR‑RGB 融合。<br>- 相比仅相机或仅 LiDAR，分别提升 **22%** 与 **6%**。 |
| **[11] CLEVR3D** | **Comprehensive Visual Question Answering on Point Clouds through Compositional Scene Manipulation** | - 首个大规模 **VQA‑3D** 数据集：**171K** 问题，**8,771** 场景（包含 44K 实际 + 127K 增强）。<br>- 引入 **场景图驱动的问句生成** 与 **组合场景操作**，显著提升 3D 场景理解模型。 |
| **[34] MVP Point Cloud Challenge** | **Multi‑View Partial (MVP) Point Cloud Challenge 2021 on Completion and Registration** | - 基于 **MVP** 超大规模 **部分点云** 数据集（>100k），组织 **31 支有效队伍** 报名。<br>- 评测聚焦 **单视图补全** 与 **多视图配准** 两大任务，为后续算法提供基准。 |
| **[37] NICE‑SLAM** | **Neural Implicit Scalable Encoding for SLAM** | - 引入 **层次化隐式表示**（多层局部 MLP）并利用 **预训练几何先验**，实现 **大规模室内场景** 的细粒度重建。 |
| **[26] Geodesic GP‑Kernel** | **Geodesic squared exponential kernel for non‑rigid shape registration** | - 在 **Gaussian Process Morphable Models (GPMMs)** 中加入 **测地线距离** 作为核函数，提高 **面部非刚性配准**（FaceWarehouse 20 表情）精度。 |
| **[48] NVS‑MonoDepth** | **Improving Monocular Depth Prediction with Novel View Synthesis** | - 先用 **单目深度网络** 生成深度图并 **warp** 到新视角；再用 **图像合成网络** 修复扭曲 RGB；最后在新视角上重新估计深度，强制 **深度一致性**。<br>- 在 **KITTI** 与 **NYU‑Depth‑v2** 达到 SOTA 或可比水平，且仅使用 **轻量 U‑Net**。 |

**共性**：  
- **弱监督 + 多模态**（RGB+LiDAR）成为自动驾驶 3D 姿
