# 2022-07-25 · cs.CV · Part 1/1

> 论文数：58 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑07‑25 计算机视觉（cs.CV）每日研究动态报告**  
（共 58 篇论文，全部基于提供的摘要撰写，未自行推断）

---

## 一、热点方向概览  

| 方向 | 涉及篇数 | 代表性关键词 |
|------|----------|--------------|
| **全景/360° 语义分割与领域自适应** | 1 | Transformer, Deformable Patch Embedding, Mutual Prototypical Adaptation, SynPASS |
| **文档视觉问答 & 离散推理** | 2 | Document VQA, TAT‑DQA, Multi‑Modal Hierarchical Semantic Transformer (MHST) |
| **视觉情感分布学习（情绪主观性）** | 1 | Label Distribution Learning, Subjectivity Appraising, SAMNet |
| **多视图立体（MVS）与非Lambertian 重建** | 2 | nLMVS‑Net, cost‑volume pyramid, adaptive range searching |
| **点云显著目标检测（SOD）** | 1 | PCSOD 数据集、视角依赖显著性 |
| **光场（Light‑Field）超分辨率** | 1 | Sub‑aperture Shift block、融合块、适配 SISR 网络 |
| **人脸/行人聚类、检索与跨域搜索** | 2 | NDDe、TPDi、Domain Adaptive Person Search (DAPS) |
| **神经隐式场与三维编辑** | 2 | NeuMesh、NeuMesh、可分离几何 / 纹理码 |
| **文本检测/识别与自适应框调整** | 2 | Box Adjuster (RL)、Optimal Boxes |
| **基于 Transformer 的新范式** | 5 | Trans4PASS+、Jigsaw‑ViT、TransCL、Self‑Distilled ViT、SAMNet（情绪） |
| **跨域/领域泛化、自监督、持续学习** | 7 | AP loss 改进、Advanced Null Space、Dynamic Channel Selection、PoER、Equivariance+Invariance、Self‑Distilled ViT、MemSAC |
| **超分辨率（单图 / 参考图）** | 2 | Reference‑based SR (DATSR)、Learning‑based Light‑Field SR |
| **光学流、视频帧插值、目标跟踪** | 4 | Multi‑Scale RAFT、Error‑Aware Spatial Ensembles、YOLOv7‑DeepSORT、HybridStereoNet |
| **医学图像、健康对比、病灶定位** | 1 | 生成式对抗扩散（Diff‑SCM） |
| **大规模人脸/属性视频数据** | 1 | CelebV‑HQ |
| **弱监督/主动学习、伪标签提升** | 4 | W2N、BiB、Pseudo‑label intra‑class similarity、SegPGD |
| **其它新颖任务** | 8 | 3D 人体姿态估计、动态点云压缩、LEGO 手册到可执行计划、IoT 视频 SR 与彩色化、实时稠密 3D 重建、点云聚合、CLIP 视觉感知评估、ArtFID 量化风格迁移等 |

---

## 二、代表性工作细分解读  

### 1. 全景/360° 语义分割与域自适应  
**[1] Behind Every Domain There is a Shift: Adapting Distortion‑aware Vision Transformers for Panoramic Semantic Segmentation**  
- **核心贡献**：提出 **Trans4PASS+**，在 Transformer 中加入 **Deformable Patch Embedding (DPE)** 与 **Deformable MLP (DMLPv2)**，专门处理全景图像的畸变与物体形变；并在 **Mutual Prototypical Adaptation (MPA)** 基础上加入伪标签校正，实现 **未标注 360° 图像** 的自监督域适配。  
- **新数据**：构建 **SynPASS**（9,080 张合成全景图）用于 **Synthetic‑to‑Real** 适配；同时评估 **Pin‑to‑Pan**（针孔‑到‑全景）转移。  
- **实验**：在四个跨域全景语义分割基准（室内/室外）上均取得 **SOTA**。  
- **意义**：首次系统化地解决全景图像的畸变、标注稀缺以及跨域迁移三大痛点，为 360° 程序化感知提供统一框架。

### 2. 文档视觉问答与离散推理  
**[2] Towards Complex Document Understanding By Discrete Reasoning**  
- **数据集**：新建 **TAT‑DQA**（3,067 页金融报告文档，16,558 条 QA），包含表格与非结构化文本。  
- **模型**： **MHST**（Multi‑Modal Hierarchical Semantic Transformer），融合 **文本、布局、视觉图像** 三模态；针对不同问题采用 **抽取** 或 **推理** 两种策略。  
- **成果**：在该数据集上显著超过基线；但与人类专家仍有明显差距，强调离散数值推理的挑战。  
- **影响**：为金融文档、审计等需要精确数值推理的场景提供基准，同时鼓励更强的离散推理模型研发。

### 3. 视觉情感分布学习（主观性）  
**[3] Seeking Subjectivity in Visual Emotion Distribution Learning**  
- **问题定位**：传统情感分布学习忽视 **主体主观性**（每个人的情绪评估不同）。  
- **方法**： **SAMNet**（Subjectivity Appraise‑and‑Match Network），采用多分支 **Subjectivity Appraising**，通过 **注意力‑驱动的情感记忆** 生成个体化情绪分布；使用 **Hungarian 匹配** 与 **subjectivity loss** 强化分支间差异；**Subjectivity Matching** 负责将无序情绪标签匹配到有序个体预测。  
- **实验**：在公开情感分布数据集上超越所有 SOTA，且通过可视化证明了对个体情绪记忆的解释性。  

### 4. 多视图立体（MVS）与非Lambertian 重建  
**[4] nLMVS‑Net: Deep Non‑Lambertian Multi‑View Stereo**  
- **创新点**：统一 **形状‑从‑光照（shape‑from‑shading）网络** 估计 **像素级法线分布**，并将其与多视图图像一起构建 **cost volume**；随后使用 **cost‑volume filtering network** 同时恢复 **深度** 与 **法线**，并交替估计 **反射率**。  
- **数据**：新建 **合成 + 真实** 两类数据集，验证对 **纹理少、复杂非Lambertian** 表面的恢复能力。  

**[18] Cost Volume Pyramid Network with Multi‑strategies Range Searching for Multi‑view Stereo**  
- **思路**：在 **金字塔 cost‑volume** 各层采用 **不同深度采样策略** 与 **自适应单峰过滤**，提升低分辨率阶段的深度精度，再逐层 **上采样** 至任意分辨率。  
- **结果**：在 **DTU** 与 **BlendedMVS** 数据集上超过多数 SOTA，展示 **层次化搜索策略** 对 MVS 的显著收益。

### 5. 点云显著目标检测（SOD）  
**[5] Salient Object Detection for Point Clouds**  
- **新任务**：首次提出 **点云显著目标检测**，指出点云的 **注意力转移** 会导致 “显著‑与‑非显著” 冲突。  
- **数据**：构建 **PCSOD**（2,872 幅室内/室外 3D 视图），提供 **层次化标注**（超类/子类、边框、分割）。  
- **模型**：基于 **视角依赖** 的显著性定义，设计专属 **baseline**，在不显著冲突的前提下取得 **显著优势**。  

### 6. Light‑Field 超分辨率  
**[6] Sub‑Aperture Feature Adaptation in Single Image Super‑resolution Model for Light Field Imaging**  
- **技术路线**：在已有 **单图像 SR（SISR）** 网络上添入 **Sub‑aperture Shift block** 与 **Fusion block**，实现对 **空间‑角度** 双信息的再利用。  
- **效果**：相较于现有 Light‑Field SR 方法，在所有基准上 **PSNR 提升 >1 dB（scale‑2）**，**0.6‑1 dB（scale‑4）**。  

### 7. 人脸/行人聚类、跨域搜索  
**[7] On Mitigating Hard Clusters for Face Clustering**  
- **难点**：传统人脸聚类对 **稀疏/小簇**（hard clusters）表现不佳。  
- **模块**：提出 **NDDe（Neighborhood‑Diffusion‑based Density）** 与 **TPDi（Transition‑Probability‑based Distance）**，在 **Density Peak Clustering** 里仅使用统一阈值即可处理异质聚类。  
- **实验**：在多项基准上提升显著，可直接嵌入其他高阶聚类方法形成 **SOTA**。  

**[8] Domain Adaptive Person Search**  
- **任务**：在 *检测 + Re‑ID* 统一框架下进行 **无标签目标域适配**（DAPS）。  
- **设计**：① **Domain Alignment Module**（图像层级 + 任务敏感实例层级）削减跨域偏差；② **动态聚类 + 伪框** 支持目标域的检测与 Re‑ID 共同学习。  
- **结果**：在 **PRW** 上 **mAP 34.7 %**、**Top‑1 80.6 %**，超过直接迁移基线，并在无监督设定下已超越部分有监督方法。  

### 8. 神经隐式场与三维编辑  
**[9] NeuMesh: Learning Disentangled Neural Mesh‑based Implicit Field for Geometry and Texture Editing**  
- **核心**：在 **网格顶点** 上编码 **几何码** 与 **纹理码**，实现 **网格引导几何编辑**、**纹理交换/填充/绘制**。  
- **技术**：**Learnable sign indicators** 增强空间可辨识度；**Distillation + Fine‑tuning** 保证收敛；**Spatial‑aware 优化** 实现精细纹理编辑。  

**[12] Reference‑based Image Super‑Resolution with Deformable Attention Transformer (DATSR)**  
- **任务**：利用 **参考图** 进行单图 SR。  
- **模块**：多尺度框架下的 **Texture Feature Encoder (TFE)**、**Reference‑based Deformable Attention (RDA)**、**Residual Feature Aggregation (RFA)**。RDA 能在 **显著差异** 的 LR‑Ref 对之间建立 **多尺度对应**，实现 **SOTA** 重建质量。  

### 9. 文本检测/识别与框自适应  
**[11] Optimal Boxes: Boosting End‑to‑End Scene Text Recognition by Adjusting Annotated Bounding Boxes via Reinforcement Learning**  
- **问题**：紧贴文字的检测框往往与 **文本识别网络** 的特征分布不匹配，导致识别性能下降。  
- **方案**：**Box Adjuster** 使用 **强化学习** 学习每个框的 **形状调节**，使其更适配识别网络，并在 **Synthetic‑to‑Real** 跨域场景下缓解分布差异。  
- **提升**：端到端文字识别 **F‑Score** 提升 **≈2 %**（整体）及 **≈4.6 %**（跨域适配）。  

### 10. 基于 Transformer 的新范式  
- **Trans4PASS+**（已在 1 中介绍）展示了 **Transformer** 在 **全景畸变** 环境下的适配能力。  
- **Jigsaw‑ViT**（[13]）在 **Vision Transformer** 上加入 **拼图自监督** 任务：① 去除位置嵌入；② 随机遮挡 Patch；显著提升 **ImageNet** 泛化与对噪声标签、对抗样本的鲁棒性。  
- **TransCL**（[14]）将 **可学习块级压缩感知** 与 **纯 Transformer** 融合，实现 **任意 CS 比例**（1%‑10%）下的 **图像分类 / 语义分割**，在高分辨率 HR 数据上保持接近原始图像的性能。  
- **Self‑Distilled ViT**（[47]）通过在 Transformer 各层加入 **非零熵监督信号** 实现 **Domain Generalization**，无需额外参数，显著提升在五大 DG 基准上的表现。  

### 11. 跨域/领域泛化、自监督、持续学习  
| 论文 | 关键点 |
|------|--------|
| **[20] Revisiting AP Loss for Dense Object Detection** | 通过 **Adaptive Pairwise Error (APE)** 与 **归一化排名+定位聚类** 改进 AP‑loss 对正负样本的配对策略。 |
| **[22] Balancing Stability and Plasticity through Advanced Null Space** | 用 **低秩近似** 构建 **null space** 防止旧任务被新梯度干扰；引入 **非均匀约束强度** 与 **intra‑task distillation**。 |
| **[23] Dynamic Channel Selection in Self‑Supervised Learning** | 将监督学习的 **通道选择** 方法迁移至自监督网络，显著压缩 FLOPs 且保持 CIFAR‑10/100、ImageNet‑100 上的精度。 |
| **[33] Domain Decorrelation with Potential Energy Ranking (PoER)** | 通过 **潜能能量排序** 分离 **对象特征** 与 **域特征**，在浅层捕获域信息、深层提炼判别特征，实现 **+1.2 %** Top‑1 提升。 |
| **[36] Equivariance and Invariance Inductive Bias for Learning from Insufficient Data** | 将 **对比学习** 视为 **等变性** 引入，提出 **类级不变风险最小化 (IRM)** 处理缺失环境标签，提升 VIPriors、ImageNet‑100、NICO 等小样本基准。 |
| **[45] MemSAC** | **Memory‑augmented** 相似度检索 + **对比损失变体**，在 **DomainNet (345 类)** 与 **CUB‑200** 上实现大幅提升。 |
| **[47] Self‑Distilled Vision Transformer for Domain Generalization** | 通过 **自蒸馏** 为中间 Transformer 块提供 **non‑zero entropy** 目标，显著提升 DG 能力。 |

### 12. 超分辨率（单图 / 参考图）  
- **[12] DATSR**（已在 8 中详述
