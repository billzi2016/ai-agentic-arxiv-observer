# 2022-12-12 · cs.CV · Part 1/1

> 论文数：58 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑12‑12 cs.CV 当日研究动态报告**  
（共 58 篇论文，依据摘要原文撰写，未添加任何未出现的信息）

---

## 一、热点方向概览

| 方向 | 论文数量 | 研究重点 |
|------|----------|----------|
| **跨模态/多模态学习** | 5（[1],[2],[12],[13],[54]） | 3D‑Deformable Transformer 跨模态动作识别、媒体篡改检测综述、深度‑自监督单目深度估计的语义‑感兴趣区（ROI）Transformer、遥感图文检索的尺度‑语义联合解耦、3D 语义‑视觉对应数据集 ScanEnts3D。 |
| **对抗攻击与防御** | 5（[5],[8],[19],[38],[39]） | 实际场景下的对抗补丁基准 REAP、红外可穿戴对抗块 HOTCOLD、几乎无约束的 carpet‑bombing patch、视频预测 Transformer 对抗鲁棒性、利用等变性约束的推理时防御。 |
| **行人/目标检测（尤其遮挡/低分辨率）** | 5（[6],[9],[24],[44],[50]） | CircleNet 循环特征适应、FC‑Net 特征校准、CountingMOT 计数‑检测‑ReID 联合、NMS vs. 一对一匹配的 DETR 重新评估、脆弱行人检测数据集 BGVP 与多模型基准。 |
| **点云、3D 检测与自监督预训练** | 5（[4],[14],[25],[53],[46]） | 进化式点云配准与解空间切割、BEV‑MAE Bird‑Eye‑View 掩码自编码、ALSO LiDAR 表面重建自监督、PathFusion LiDAR‑Camera 深层特征对齐、ROAD 递归八叉树隐式解码器。 |
| **自监督、掩码自动编码器 (MAE) 及其轻量化** | 4（[3],[10],[31],[30]） | 小数据集上 MAE 结构简化与对比学习、变换张量‑张量乘积的图像对齐、可解释的部件‑原型网络评估、SRoUDA 元自训练提升 UDA 稳健性。 |
| **生成模型、扩散与字体/图像编辑** | 4（[26],[32],[35],[43]） | Diff‑Font 基于扩散的一次性字体生成、实用 Plug‑and‑Play 扩散导向、Stable Artist 细粒度语义编辑、Rodin 2D‑展开 3D 神经辐射场的扩散生成。 |
| **医学/生物图像应用** | 4（[56],[57],[58],[34]） | Ultra‑wide OCTA 糖尿病视网膜病变分级集成、nnU‑Net 贝叶斯不确定性估计、Octree 在文物点云中的压缩与分析、基于嘴部检测的情绪识别。 |
| **其它** | 28 | 包括动作序列生成（[27]）、视频对象分割新数据 VOST（[47]）、零样本检测冲突缓解（[40]）、多任务计数‑检测‑跟踪（[24]）、矩阵分解图像对齐（[10]）等。

> **总体结论**：2022‑12‑12 当天的 CV 论文聚焦在 **跨模态特征融合、对抗安全、稀疏/小样本自监督、以及行人/目标检测在遮挡/低分辨率情境下的鲁棒性**。同时，**生成模型（尤其扩散模型）的可解释与实际可用性** 以及 **医学/工业视觉的可靠性评估** 也是显著趋势。

---

## 二、细分方向深入解读 & 代表性工作

### 1. 跨模态 / 多模态学习
| 论文 | 核心贡献 | 方法亮点 | 场景/数据 |
|------|----------|----------|-----------|
| **[1] Cross‑Modal Learning with 3D Deformable Attention for Action Recognition** | 提出 **3D Deformable Transformer**，通过 **3D Deformability / Local Joint Stride / Temporal Stride** 三类注意力模块实现跨模态（RGB + 姿态）时空特征自适应。 | 1) **自适应感受野** 可在不同时间/空间尺度上聚焦关键关节；2) **跨模态 token** 生成解释性可视化。 | NTU‑60/120、FineGYM、PennAction；对比无预训练也可匹配 SOTA。 |
| **[2] Fighting Malicious Media Data: A Survey on Tampering Detection and Deepfake Detection** | 系统综述 **媒体篡改检测** 与 **Deepfake 检测** 的最新方法，归纳数据集、模型、评估指标，指出 **跨模态（图像‑视频‑音频）** 检测的挑战。 | 通过对比 **图像篡改** 与 **人脸伪造** 两大类，梳理防御技术的共性与差异。 | 面向社交媒体与公共安全的全景评估。 |
| **[12] ROIFormer: Semantic‑Aware Region of Interest Transformer for Efficient Self‑Supervised Monocular Depth Estimation** | 将 **语义 ROI** 融入自监督单目深度估计：使用语义信息学习局部自适应框，限制注意力搜索空间，提高特征区分度并加速收敛。 | 多头层次化 ROI‑Attention，兼容 **Transformer** 框架，显著提升 KITTI 深度估计。 |
| **[13] Scale‑Semantic Joint Decoupling Network for Image‑text Retrieval in Remote Sensing** | 首次在遥感图文检索中 **联合** 规模‑解耦（Bidirectional Scale Decoupling）和语义‑解耦（Label‑supervised Semantic Decoupling），并提出 **Semantic‑guided Triple Loss**。 | 双向尺度特征提取 + 类别标签引导，使检索在 **大尺度/小尺度** 场景下均有优势。 | 四个遥感基准数据集，超越现有 SOTA。 |
| **[54] ScanEnts3D: Exploiting Phrase‑to‑3D‑Object Correspondences for Improved Visio‑Linguistic Models in 3D Scenes** | 构建 **ScanEnts3D** 数据集，提供 369k 物体‑句子对应，能够让 3D 语言模型在 **听（指令）** 与 **说（生成）** 两个方向均受益。 | 通过 **明确的对象‑语言对应 loss**，提升 Nr3D 与 ScanRefer 上的 SOTA（分别 +4.3% / +5.0%）。 | 大规模室内 3D 场景，支持跨语言任务。 |

**共性**：均强调**显式的空间/语义约束**（如 ROI、尺度解耦、跨模态 token），把 **结构化先验** 引入 Transformer 或特征学习中，以提升小样本或跨域表现，并在可解释性上提供可视化或标签级对齐。

### 2. 对抗攻击与防御
| 论文 | 核心贡献 | 方法亮点 | 备注 |
|------|----------|----------|------|
| **[5] REAP: A Large‑Scale Realistic Adversarial Patch Benchmark** | 基于 **Mapillary Vistas** 构建 14k 交通标志的 **真实感对抗补丁** 基准，提供几何/光照变换，使数字补丁更贴近真实部署。 | 首次大规模评估 **补丁攻击成功率** 与真实世界差距，发现代码模拟常高估真实威胁。 |
| **[8] HOTCOLD Block: Fooling Thermal Infrared Detectors with a Novel Wearable Design** | 利用 **可穿戴加热/冷却膏**（颜色块）实现 **红外对抗**，采用 **SSP‑oriented** 优化仅需纯色块，探索 **尺寸‑形状‑位置** 对攻击效果的影响。 |
| **[19] Carpet‑bombing patch: attacking a deep network without usual requirements** | 直接攻击 **特征表示层**，不需任务信息、目标模型结构或标签，能够在 **ImageNet、Pascal VOC、Cityscapes** 上统一降低分类/检测/分割性能。 |
| **[38] Video Prediction by Efficient Transformers** | 虽为预测模型，但提出 **局部时空分离注意力** 降低计算量，可在 **噪声/对抗扰动** 场景下保持性能，为对抗鲁棒性提供高效基线。 |
| **[39] Robust Perception through Equivariance** | 在 **推理阶段** 强制 **等变性约束**（特征保持在几何变换下不变），实现对抗鲁棒性提升，兼容分类、语义分割、实例分割四大任务。 |

**共性**：从 **攻击侧**（[5],[8],[19]）到 **防御侧**（[39]），研究者越来越关注 **实际部署的可行性**（物理可穿戴、几何真实感）以及 **推理时的约束式防护**（等变性），并通过 **大规模基准**（REAP）统一评估标准。

### 3. 行人/目标检测（遮挡 / 低分辨率）
| 论文 | 核心贡献 | 方法特点 |
|------|----------|----------|
| **[6] CircleNet: Reciprocating Feature Adaptation for Robust Pedestrian Detection** | 引入 **循环特征适应**（多层自上而下/下而上路径）和 **实例分解训练**，专门强化 **遮挡/低分辨率** 行人特征。 |
| **[9] Feature Calibration Network for Occluded Pedestrian Detection** | 通过 **自激活 (SA) 模块** 生成行人激活图，再用 **特征校准 (FC) 模块** 在像素与区域层面抑制遮挡特征，实现对遮挡行人 AP 提升约 10%。 |
| **[24] Joint Counting, Detection and Re‑Identification for Multi‑Object Tracking** | **CountingMOT** 将 **计数子任务** 与检测、ReID 共同训练，使用 **计数约束** 纠正检测漏检/误检，显著提升 MOT16/17/20 上的 MOTA。 |
| **[44] NMS Strikes Back** | 对比 **DETR** 的一对一 Hungarian 匹配与传统 **NMS** 的一对多标签分配，发现 **NMS + IoU‑基标签** 在相同资源下更优，证明 Transformer 架构本身已提供足够表达力。 |
| **[50] Comparison Of Deep Object Detectors On A New Vulnerable Pedestrian Dataset** | 发布 **BGVP** 脆弱行人数据集（儿童、老人、残障等四类），并对 **YOLOv4 / YOLOv5 / YOLOX / Faster‑RCNN / EfficientDet** 进行完整基准，提供真实世界中 **弱势群体** 检测的参考。 |

**共性**：所有工作均在 **“难检测”** 场景（遮挡、低分辨率、弱势人群）上做细粒度特征适配或任务联合，体现出 **行人安全** 仍是计算机视觉的关键应用驱动。

### 4. 点云、3D 检测与自监督预训练
| 论文 | 核心贡献 | 方法要点 |
|------|----------|----------|
| **[4] Evolutionary Multitasking with Solution Space Cutting for Point Cloud Registration** | 采用 **进化多任务优化 (EMTO)** 与 **解空间切割**，实现两任务互助逃离局部极小点，提高 **成功配准率**。 |
| **[14] BEV‑MAE: Bird's Eye View Masked Autoencoders for Point Cloud Pre‑training** | 在 **鸟瞰图 (BEV)** 上做掩码，自监督学习 **点密度预测** 与 **可学习点 token**，显著提升 nuScenes 上的 3D 检测指标 (NDS 73.6, mAP 69.6)。 |
| **[25] ALSO: Automotive Lidar Self‑supervision by Occupancy estimation** | 通过 **表面重构** 作为自监督任务学习稀疏点云特征，无需对比学习，兼容 **单流** 网络结构，在多种 LiDAR 与任务（语义分割、检测）上表现领先。 |
| **[53] PathFusion: Path‑consistent Lidar‑Camera Deep Feature Fusion** | 引入 **多阶段路径一致性损失**，对齐深层 **2D‑CNN** 与 **3D‑LiDAR** 特征，提升 nuScenes、KITTI 上 3D 检测精度 (+1.6% mAP)。 |
| **[46] ROAD: Learning an Implicit Recursive Octree Auto‑Decoder** | 递归遍历 **隐式八叉树** 在潜在空间中编码 3D 形状，实现 **>99%** 压缩率且重建精度 SOTA，提供可伸缩的形状数据库表示。 |

**共性**：大幅度降低 **对标注数据依赖**（自监督、进化搜索），并通过 **几何先验（BEV、Octree、Occupancy）** 强化网络对稀疏点云的感知能力，推动 **自动驾驶** 与 **数字文化遗产** 场景的实用化。

### 5. 小样本自监督 / MAE 轻量化
| 论文 | 核心贡献 | 方法细节 |
|------|----------|----------|
| **[3] Masked autoencoders are effective solution to transformer data‑hungry** | 为小数据集（医学/科学）设计 **简化解码器 + 位置预测 + 对比学习** 的 MAE（SDMAE），在不引入额外网络的情况下提升 ViT 表现至 SOTA。 |
| **[10] Tensor Factorization via Transformed Tensor‑Tensor Product for Image Alignment** | 将 **变换张量‑张量乘积** 与 **ℓₚ 稀疏噪声模型** 结合，在 **图像批量对齐**（包含高斯与稀疏噪声）上以更低复杂度取得更快收敛。 |
| **[31] Evaluation and Improvement of Interpretability for Self‑Explainable Part‑Prototype Networks** | 提出 **一致性分数 / 稳定性分数** 两项指标量化原型网络解释性，并通过 **浅‑深特征对齐 (SDFA)** 与 **得分聚合 (SA)** 提升解释质量与分类准确率。 |
| **[30] SRoUDA: Meta Self‑training for Robust Unsupervised Domain Adaptation** | 结合 **随机掩码增强 (RMA)** 与 **元学习** 的自训练框架，实现 **UDA** 在不牺牲干净精度的前提下显著提升对抗鲁棒性。 |

**共性**：围绕 **“数据不足”** 场景，提出 **结构简化+额外任务**（位置预测、对比学习）或 **元学习** 的方式，旨在让 **Transformer/自编码器** 在小样本或跨域情境下保持稳定表现。

### 6. 生成模型、扩散与编辑
| 论文 | 核心贡献 | 关键创新 |
|------|----------|----------|
| **[26] Diff‑Font: Diffusion Model for Robust One‑Shot Font Generation** | 首个 **扩散模型** 用于 **一次性字体生成**，通过 **笔画级别数据集** 与 **笔画‑扩散** 保证结构完整，显著提升中日韩等复杂字符的生成质量。 |
| **[32] Towards Practical Plug‑and‑Play Diffusion Models** | 引入 **多专家（不同噪声范围）** 方案与 **参数高效微调 + 数据无监督知识转移**，实现无需大量标签即可在 **图像分类、深度估计、语义分割** 上指导公开 Diffusion（如 GLIDE）。 |
| **[35] The Stable Artist: Steering Semantics in Diffusion Latent Space** | 提出 **语义引导 (SEGA)**，在扩
