# 2021-07-19 · cs.CV · Part 1/1

> 论文数：35 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑07‑19 计算机视觉（cs.CV）每日研究动态报告**  
**共 35 篇论文（第 1/1 部分）**  

---

## 一、热点方向概览

| 方向 | 代表性主题 | 关键技术/模型 |
|------|------------|---------------|
| **3D 点云 & 立体感知** | 点云高维嵌入、跨数据集骨架动作识别、低成本自动驾驶感知 | **PE‑Net**、**UNIK**、**Disentangling‑Vectorization**（围绕围视鱼眼相机） |
| **人类行为、姿态 & 动作预测** | 动作预测、骨架动作识别、单阶段多人姿态估计 | **Feature‑wise Self‑Attention**, **UNIK**, **InsPose** |
| **人脸隐私及识别** | 脸部去身份化、全功能人脸识别库、对抗攻击可感知性 | **属性分离生成网络**, **face.evoLVe**, **黑盒对抗攻击感知实验** |
| **迁移学习·域适应·自监督** | 非二元迁移学习、半监督细胞检测、域自适应热图、SetSim 自监督 | **L2‑SP+L2**, **SCDTC**, **Pseudo‑Cell‑Position Heatmap**, **SetSim** |
| **语义分割 & 医疗图像** | 知识蒸馏提升轻量分割、Transformer 医疗分割、跨域医学分割 | **DSD**, **LeViT‑UNet**, **Transductive Segmentation** |
| **目标检测 & 关键点检测** | 病灶关键点检测、深度姿态关键点聚类、密集 SLAM 建图 | **RECIST‑Net**, **Joint Implicit Image Function**, **CodeMapping** |
| **人群/聚集分析** | 视频人群定位、无人机人群计数、跨尺度注意力 | **GNANet (GNA)**, **VisDrone‑CC2020** |
| **跨模态 / 传感器融合** | 多光谱卫星联合嵌入、Radar→Camera 合成、图像融合 Transformer | **Joint Embedding of Satellite Sensors**, **GenRadar**, **Image Fusion Transformer** |
| **不确定性与可靠性** | OOD 检测 Transformer、医学皮肤病不确定性建模、Uncertainty Momentum Embedding | **OODformer**, **Joint Dermatological Lesion Classification**, **Unsupervised Embedding Learning** |
| **增量学习 & 小样本学习** | Few‑Shot 类增量学习、Few‑Shot 类增量学习、Energy‑Based 多属性模型 | **Self‑Promoted Prototype Refinement**, **Direct Joint EBM** |
| **自动驾驶感知加速** | 重量共享加速、实时密集映射、汽车场景感知模型压缩 | **Accelerating DNNs for ACPS**, **CodeMapping**, **LeViT‑UNet** |
| **高层认知任务** | VQA 技能/概念分离、社交导航合成、姿态估计动态网络 | **Separating Skills and Concepts**, **DeepSocNav**, **InsPose** |

> **总体趋势**：2021 年 7 月的稿件显示，**跨域/跨模态适应**、**轻量化/高效模型**（蒸馏、权重共享、Transformer 加速）以及**不确定性/可靠性**（OOD、置信度、对抗感知）仍是社区的核心驱动力，并且**自监督与集合相似度**的新思路正快速渗透到密集预测任务中。

---

## 二、代表性工作详细解读

### 1. 3D 点云与立体感知
| 论文 | 核心贡献 | 方法要点 | 任务/数据集 |
|------|----------|----------|---------------|
| **Learning point embedding for 3D data processing**（PE‑Net） | 首次把点云映射到高维空间，使 2D CNN 可直接处理；克服了点数固定的限制。 | 将无序点集编码为特征向量 → 2D CNN；网络自动适配点数变化。 | ModelNet 分类、ShapeNetPart 分割，均达到 SOTA。 |
| **UNIK: A Unified Framework for Real‑world Skeleton‑based Action Recognition** | 通过 **多头注意力** 学习统一依赖矩阵，使 GCN 能跨不同骨架拓扑结构迁移；在新建 **Posetics** 数据集上验证跨域泛化。 | 统一依赖矩阵来源于均匀分布 + 多头注意力；预训练 → 多目标数据集（Toyota Smarthome、Penn Action、NTU‑RGB+D）上迁移学习。 | 骨架动作识别，跨数据集迁移。 |
| **Disentangling and Vectorization for Autonomous Driving (Surround‑View Fisheye)** | 把 3D 检测分解为 **接触点检测、类型分类、再识别、向量组装**，提出 **多维向量** 表达，避开大规模 3D 标注需求。 | 通过多任务分解 + 多维向量统一；实现实时、精度领先。 | 真实鱼眼图像的 3D 目标检测，已经在实车场景达成实时。 |

> **科普说明**：传统点云网络需要固定数量的点，导致在实际场景中难以处理稀疏或密集的点云。PE‑Net 把点云看作“词向量”，把它们映射到高维空间后，直接使用成熟的 2D 卷积网络，像处理图片一样处理点云。UNIK 则解决了**骨架结构差异**带来的跨数据集迁移难题，用注意力学习一张“万能依赖图”。而围视鱼眼相机的做法则把 3D 检测拆解成若干子任务，用向量拼接而非传统 3D 框，省去了大量标注成本。

### 2. 动作预测与姿态估计
| 论文 | 核心贡献 | 方法要点 | 任务/数据集 |
|------|----------|----------|---------------|
| **Action Forecasting with Feature‑wise Self‑Attention** | 将 **时间递归编码器** 与 **特征维度自注意力** 结合，加入 **特征掩码** 与 **已观测动作辅助分类器**，实现对未来动作的高精度生成。 | 1) 时间递归 Encoder 捕获时序；2) Self‑Attention 选取对预测最相关的特征维度；3) 辅助分类器保证已观测动作的精准识别。 | 两个标准动作预测基准（未指明），取得 SOTA。 |
| **InsPose: Instance‑Aware Networks for Single‑Stage Multi‑Person Pose Estimation** | **实例感知动态网络**：为每个人实例动态调节网络参数，显著提升单阶段多人姿态估计的精度与效率。 | 在特征图上加入 **Instance‑aware Module**，依据每个人的 ROI 自动生成子网络参数。 | MS‑COCO 多人姿态，准确率超过多数两阶段方法。 |
| **UNIK**（同上） | 同时兼顾 **时空特征学习** 与 **跨域泛化**，在真实 Kinetics‑400 转 Pose‑估计后评估。 | 多头注意力学习依赖矩阵，预训练在 Posetics 再迁移。 | 骨架动作识别跨多数据集。 |

> **科普说明**：动作预测需要先“读懂”已经出现的动作片段，再推断接下来可能出现的动作。本文提出的 **特征维度自注意力** 类似于在一大堆特征中挑选最有用的那几个，配合时间递归网络，像是把观众的注意力聚焦在关键的画面细节上。**InsPose** 则解决了单阶段姿态估计中“一个网络同时预测所有人”导致的表达力不足问题——它相当于为每个人“装配”一套小型专属网络。

### 3. 人脸隐私、识别与对抗安全
| 论文 | 核心贡献 | 方法要点 | 任务/数据集 |
|------|----------|----------|---------------|
| **A Systematical Solution for Face De‑identification** | 提出 **属性 disentanglement + 生成网络** 与 **对抗向量映射网络** 双管齐下，实现可控、人脸去身份化且保持高画质。 | 1) 将人脸分为 **身份特征**（嘴、鼻、眼）与 **表情/姿态/光照**；2) 通过 **换脸** 完全去除原 ID；3) 对抗向量扰动潜在码，降低模型识别相似度。 | 多种 De‑ID 场景，实验显示图像质量高、ID 相似度显著下降。 |
| **Face.evoLVe: A High‑Performance Face Recognition Library** | 构建 **全流程人脸分析库**，包括对齐、数据处理、各种 Backbone、Loss、技巧；支持 **PyTorch / PaddlePaddle** 多 GPU 训练，已在多个比赛获第一。 | 代码开源、提供对齐前后图像、模型、数据处理管线，便于复现实验与快速迭代。 | 大规模人脸识别（数百万图像）与少样本任务。 |
| **Examining the Human Perceptibility of Black‑Box Adversarial Attacks on Face Recognition** | 通过用户调研评估 **黑盒对抗攻击** 的 **人类可感知性**，揭示 **ℓ2、ℓ∞** 等常用度量并不与人眼感知线性相关。 | 实验：在公开人脸数据上生成攻击样本 → 组织问卷测量人类感知 → 对比不同范数度量。 | 对抗攻击与感知评估，提示需重新审视攻击隐蔽性的评估指标。 |

> **科普说明**：人脸去身份化（De‑ID）是将照片中的身份信息“抹掉”。本工作先把身份特征和表情等分离，换掉身份后再用对抗向量进一步“干扰”识别系统，使得即使是强大的 AI 也难以辨认。**face.evoLVe** 则是一个“一站式”的人脸识别工具箱，省去研究者自行拼装各种模块的时间。对抗攻击感知实验告诉我们，常用的数学范数并不能直接代表人眼是否能察觉扰动，这对未来的 **隐私保护** 研究具有重要意义。

### 4. 迁移学习、域适应与自监督
| 论文 | 核心贡献 | 方法要点 | 任务/数据集 |
|------|----------|----------|---------------|
| **Non‑binary deep transfer learning for image classification** | 打破传统“预训练或不预训练”的二元划分，提出 **层级学习率、层选择、L2‑SP 与 L2 混合正则** 的 **非二元迁移** 框架。 | 1) 根据 **预训练权重与目标数据匹配度** 调整层数、学习率；2) 组合 **L2‑SP** 与 **L2** 正则；3) 提供启发式超参选择准则。 | 多个小样本或难迁移的视觉任务，结果接近或超越 SOTA。 |
| **Semi‑supervised Cell Detection in Time‑lapse Images Using Temporal Consistency (SCDTC)** | 利用 **单帧标注 + 时间一致性** 生成高置信度伪标签，实现 **半监督细胞检测**。 | 1) 用单帧标注训练网络；2) 在未标记帧中追踪细胞，选取高置信度位置；3) 生成伪标签再训练。 | 7 种公开显微镜数据集，实验显示优于其他半监督方法。 |
| **Cell Detection in Domain Shift Problem Using Pseudo‑Cell‑Position Heatmap** | 通过 **伪细胞位置热图 + 贝叶斯网络筛选** 的 **自监督域适应**，缓解跨域细胞检测性能下降。 | 1) 将细胞中心映射为高斯热图；2) 对目标域预测的热图重新生成更标准的高斯形；3) 用贝叶斯网络挑选可信热图进行迭代训练。 | 8 种源‑目标域组合，显著优于已有域适应方法。 |
| **Exploring Set Similarity for Dense Self‑supervised Representation Learning (SetSim)** | 将 **像素‑级相似度** 扩展到 **集合相似度**，通过 **注意力特征集合** 过滤噪声背景，提高自监督密集特征的鲁棒性。 | 1) 为每个视图构造注意力特征集合；2) 计算跨视图最近邻集合；3) 使用结构化邻域信息进行对比学习。 | 在目标检测、关键点、实例分割、语义分割上优于最新方法。 |

> **科普说明**：传统迁移学习把 **预训练** 当成开关：要么全部使用，要么全不使用。**非二元迁移** 通过细粒度调节每层的学习率、正则方式，让模型在新任务上更“贴合”。在生物医学图像中，**时间一致性** 与 **伪热图** 为“只标一帧就能教会机器识别整段视频”提供了思路；而 **SetSim** 通过把相似度提升到“集合”层级，有效剔除背景噪声，使得自监督学习的特征更加稳健。

### 5. 语义分割、知识蒸馏与医学影像
| 论文 | 核心贡献 | 方法要点 | 任务/数据集 |
|------|----------|----------|---------------|
| **Double Similarity Distillation for Semantic Image Segmentation (DSD)** | 设计 **像素‑相似蒸馏 (PSD)** 与 **类别‑相似蒸馏 (CSD)** 两路知识蒸馏，提升轻量分割网络的精度且几乎不增加 FLOPs。 | PSD 用残差注意力图捕捉多层空间依赖；CSD 通过构造 **类别相关矩阵** 强化全局类别关联。 | Cityscapes、CamVid、ADE20K、Pascal VOC 2012，均超过 SOTA。 |
| **LeViT‑UNet: Make Faster Encoders with Transformer for Medical Image Segmentation** | 将 **LeViT Transformer** 作为 UNet 编码器，兼顾 **速率** 与 **全局上下文**，并通过 **多尺度 skip‑connection** 将 transformer 与卷积特征融合。 | LeViT 具备轻量化 Transformer 结构；跨层特征直接送入解码器，提升细粒度定位。
