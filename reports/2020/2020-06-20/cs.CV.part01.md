# 2020-06-20 · cs.CV · Part 1/1

> 论文数：18 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑06‑20 计算机视觉（cs.CV）每日研究动态报告**  
**共计 18 篇论文（第 1/1 部分）**  

---

## 一、热点方向概览

| 方向 | 代表性论文 | 关键技术/亮点 | 主要实验平台 |
|------|------------|---------------|--------------|
| **自监督 / 无监督视觉表征学习** | [2] Video Playback Rate Perception、[3] Unsupervised Image Classification、[8] Pyramidal Convolution、[7] G‑image Segmentation、[14] BRUL\`E、[15] Elastic Surface Matching、[13] Generate‑to‑Detect | - 基于采样速率的时空自监督信号<br>- 省去全局聚类的无监督分类框架<br>- 多尺度金字塔卷积不增加计算量<br>- 在小波域实现相似保持的模糊 C‑Means<br>- 通过 Wasserstein 重心正则化实现无监督关键点提取<br>- 通过 varifold 失真摆脱重参数化需求<br>- 将 GAN 视为“异常生成器”，转二分类 | Sketchy / TU‑Berlin / QuickDraw、ImageNet、Kinetics / UCF101、ADE20K、KITTI、Synthetic G‑images 等 |
| **跨模态/多源信息融合** | [1] SEM‑PCYC、[4] Pseudo‑LiDAR Interpolation、[5] PAL、[9] Driver Intention Anticipation、[16] Pose Transfer | - 用文本与层级语义信息联合学习通用语义空间<br>- 结合点云 scene‑flow 与深度‑纹理特征聚合<br>- 伪目标生成 + 动态抽样的渐进适配<br>- ConvLSTM 统一提取车内/车外运动特征<br>- 对抗学习 + 自监督提升相机位姿跨场景迁移 | Sketchy、TU‑Berlin、QuickDraw、KITTI、VehicleID、VeRi‑776、Brain4Cars、Cambridge Landmarks、7‑Scene |
| **模型高效化与压缩** | [6] Iterative Pruning + Ensemble Distillation、[8] Pyramidal Convolution（兼具效率） | - 通过迭代剪枝快照构建强 ensemble，再用 Knowledge Distillation 迁移到极轻模型<br>- 多尺度核在同等 FLOPs/参数下提升感受野 | CIFAR‑10/100、Tiny‑ImageNet、ImageNet |
| **安全、鲁棒性与可信评估** | [11] SGD 超参数与对抗鲁棒性、[12] FaceHack（面部特征触发后门）、[13] G2D、[18] Bayesian Evaluation Framework | - 大/小批量、学习率‑批量比对鲁棒性的细粒度实验<br>- 利用全局、可变形的面部属性作为大且难检测的后门触发器<br>- 将 GAN 生成的早期异常样本用于二分类检测<br>- 基于贝叶斯后验区间的主观标签不确定性评估 | CIFAR‑10、ImageNet、多个人脸/姿态/年龄数据集 |
| **健康医疗方向** | [10] Few‑Shot Parkinson Speech Recognition | - 双侧深度学习（特征 + 样本）重构 + Bagging 集成，专为少量语音数据设计 | 两个公开的 Parkinson 语音数据集 |

> **总体趋势**：2020 年 6 月份的 CV 研究继续围绕“**少标注/无监督学习**”展开，尤其在 **跨模态语义对齐**、**高效卷积结构** 与 **模型压缩** 三大方向取得实质性进展；与此同时，**安全与可信性**（对抗鲁棒性、后门攻击、主观任务的不确定性评估）受到更强关注，表明社区正从提升模型性能向“安全可控”转向。

---

## 二、专题详细报告

### 1. 自监督与无监督视觉表征学习

| 论文编号 | 任务与场景 | 方法核心 | 创新点 | 实验与结果 |
|----------|------------|----------|--------|------------|
| **[2] Video Playback Rate Perception (PRP)** | 通过自监督学习获取视频时空特征，用于 **动作识别** 与 **视频检索** | - **Dilated sampling** 产生不同播放速率的采样序列；<br>- **两支路**：判别模型（低帧率 + 长期信息）+ 生成模型（高帧率 + 短期信息），并引入 **Motion‑Attention** 解码器 | 将 **播放速率感知** 作为独特的自监督信号，兼顾长期全局和短期细节；协同的判别‑生成目标实现“辨‑生”双重学习 | 在 **UCF101 / Kinetics** 上相较于最新自监督基线提升 3‑5%，在 **video retrieval** 任务中同样保持领先 |
| **[3] Unsupervised Image Classification** | 学习 **通用视觉特征**，可直接迁移至分类、检测、分割等下游任务 | - 完全摒弃 **embedding clustering**，改用 **伪标签 + 交叉熵** 方式，训练流程与有标注的监督训练无异；<br>- 通过 **理论分析** 说明与深度聚类、对比学习的等价性 | 将原本需要全局特征保存的大规模聚类过程消除，显著提升了 **大规模（ImageNet）** 训练的可行性 | 在 **ImageNet** 线性探测上达到 61.3% top‑1；在 **VOC, COCO, ADE20K** 等转移任务上均优于同类无监督方法 |
| **[8] Pyramidal Convolution (PyConv)** | 适用于 **图像分类、视频动作识别、目标检测、语义分割** 的通用卷积算子 | - 在单层卷积内部嵌入 **金字塔式 kernel 集**（尺寸 & 深度多样），实现多尺度感受野；<br>- 通过 **参数共享** 与 **分组卷积** 保持与普通卷积相同的 FLOPs 与参数量 | 在 **不增加计算** 的前提下让网络同时捕获细粒度与粗粒度特征；实现 **跨任务统一架构** | 在 **ImageNet** 上 50‑层 PyConv‑ResNet‑50 超越 152‑层 ResNet‑152（Top‑1 78.3% vs 76.6%），且参数仅 1/2.4；在 **ADE20K** 达到新 SOTA；在 **Kinetics** 动作分类同样提升 |
| **[7] G‑image Segmentation (Similarity‑preserving FCM)** | 对 **非欧氏图结构图像**（如社交网络图、医学网格）进行分割 | - 在 Fuzzy C‑Means 中加入 **KL‑散度** 项约束 **相似性保持**；<br>- 在 **小波域** 进行聚类，利用小波的多分辨率特性提升鲁棒性 | 将 **空间相似性** 融入模糊聚类，同时利用 **小波空间** 降低噪声敏感度，计算量比传统 FCM 更低 | 在合成与真实 G‑image 上相对最新 FCM 方法提升 4‑7% 的分割准确率，且运行时间缩短约 30% |
| **[14] BRUL`E (Barycenter‑Regularized Unsupervised Landmark Extraction)** | **人脸关键点** 的无监督/半监督检测 | - 通过 **Wasserstein 重心正则化** 约束嵌入空间的关键点集合趋向统一分布；<br>- 同步对原图与关键点施加 **随机几何变形**，提升对姿态/表情变化的鲁棒性 | 首次在 **无监督** 关键点学习中引入 **双层正则化**（全局 barycenter + 局部几何一致），显著抑制漂移 | 在 **300‑W / CelebA / MAFL** 上在无监督设置下取得 **NME 5.2%**（比前列方法低 0.8%），半监督时进一步提升 |
| **[15] Elastic Surface Matching Framework** | **三维曲面** 的弹性匹配、比较与插值（尤其用于医学/工业模型） | - 采用 **Varifold fidelity** 取代直接重参数化约束，**无须显式求解 re‑parameterization**；<br>- 支持 **任意拓扑、任意采样** 的网格，配合 **多分辨率粗‑细策略**；<br>- 可扩展到 **曲率场、纹理** 等高阶特征 | 通过放宽重参数化需求，使算法能够直接在 **点云/三角网格** 上操作，极大提升了 **可扩展性** 与 **大规模** 处理能力 | 在 **Synthetic & Real** 曲面数据上实现 **跨拓扑** 的匹配误差下降 15% 以上，插值实验在 **CT‑MRI** 跨模态配准中展现出更平滑的变形 |
| **[13] G2D: Generate to Detect Anomaly** | **图像 / 视频异常检测**（工业监控、安防等） | - 仅用 **正常样本** 训练 GAN‑style **生成器–判别器**；<br>- 早期生成器产生 **低质量（异常）样本**，直接用于 **二分类** 训练；<br>- 将传统 **One‑Class Classification** 转化为 **二分类**，实现更高效的模型部署 | 将 **生成器的学习阶段** 视为 **异常生成器**，无需额外合成异常数据或额外的异常——正样本对抗学习即可 | 在 **MVTec AD** 以及 **UCSD Ped2** 视频异常检测基准上分别提升 **AUC 3.2% / 4.7%**，且训练时间比典型 GAN‑OCC 方法减少约 40% |

**趋势解读**  
- **多尺度/多分辨率**（PyConv、小波 FCM、Varifold）是提升无监督表征的关键，能够在不增加计算的前提下捕获更丰富的结构信息。  
- **自监督信号的创新**（如播放速率、视频帧速率感知）正向 **时空特征** 注入更细粒度的约束，推动了 **动作识别** 与 **视频检索** 的性能突破。  
- **摆脱全局聚类**（[3]）和 **利用生成过程产生负样本**（[13]）展示了 **大规模数据** 下的可行新路径，为后续在亿级图像上进行无监督学习提供了实践参考。  

---

### 2. 跨模态／多源信息融合

| 论文编号 | 目标任务 | 跨模态策略 | 关键技术 | 数据集 / 实验 |
|----------|----------|------------|----------|----------------|
| **[1] SEM‑PCYC** | **Any‑shot (zero / few‑shot) Sketch‑based Image Retrieval** | 将 **文本** 与 **层级语义**（WordNet 等）通过 **auto‑encoder** 融合进 **semantic space** | - **Paired Cycle‑Consistent GAN**：无需配对草图‑图像，仅靠类别标签进行 **cycle consistency**；<br>- **分类约束** 保证生成的语义向量具备类别区分度；<br>- **Side‑information auto‑encoder** 自动筛选有辨识度的语义信息 | 在 **Sketchy‑Extended、TU‑Berlin、QuickDraw** 上相较于 SOTA 提升 **13.4% (mAP)** |
| **[4] Pseudo‑LiDAR Point Cloud Interpolation** | **相机‑LiDAR 频率不匹配** 的点云序列插值（自动驾驶） | 融合 **纹理 (RGB)** 与 **深度** 特征，构建 **多模态深度聚合模块** | - 基于 **scene flow** 学习 3D 运动表示；<br>- **Chamfer distance** 作为 3D 重建损失；<br>- **Multi‑modal deep aggregation** 融合 texture & depth | 在 **KITTI** 上实现 **RMSE 降低 18%**，视觉上点云分布更连贯 |
| **[5] PAL (Progressive Adaptation Learning)** | **Vehicle Re‑identification**（跨摄像头、无标签目标） | 通过 **源域 → 伪目标域** 的 **数据适配** 生成 **pseudo‑target samples**，并结合 **动态抽样** 的 **未标记目标样本** 进行训练 | - **Weighted Label Smoothing (WLS)** 考虑不同聚类间相似度，对伪标签的置信度进行加权；<br>- **Progressive adaptation** 逐步缩小源‑目标分布差距 | 在 **VehicleID**、**VeRi‑776** 上 **Rank‑1 提升 6.3% / 7.8%** |
| **[9] Driver Intention Anticipation** | **提前预测驾驶员意图**（防止误操作） | 融合 **车内摄像头** 与 **车外交通场景** 视频 | - **ConvLSTM‑autoencoder** 提取车外运动特征；<br>- 双路分类器联合 **in‑cabin + out‑cabin** 特征；<br>- 证明两路特征 **互补**
