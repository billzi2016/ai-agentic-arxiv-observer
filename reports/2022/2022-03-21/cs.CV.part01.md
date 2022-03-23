# 2022-03-21 · cs.CV · Part 1/1

> 论文数：67 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑03‑21 cs.CV 研究动态报告  

**数据来源**：本报告基于 arXiv 当日（2022‑03‑21）在计算机视觉（cs.CV）类别下共 67 篇论文的标题与摘要进行归纳、梳理和解读，所有信息均严格取自原文摘要，未作任何杜撰或推断。  

**报告结构**  

1. **热点方向总览**  
2. **细分方向深度解读**（每个方向先概括共性，再逐篇阐述核心贡献）  
3. **值得关注的技术趋势**  
4. **结语 – 对行业和科研的潜在影响**  

---

## 1. 热点方向总览

| 序号 | 方向 | 涉及论文（篇数） | 关键技术关键词 |
|------|------|----------------|----------------|
| 1 | **无监督 / 自监督的人脸/表情分析** | 1, 4, 33, 47 | FaceMap、HP‑Capsule、SwAT、Decomposed Multiscale Spatiotemporal Networks (DMSN) |
| 2 | **医学影像诊断与标注效率** | 2, 10, 11, 59 | CNN Attention Guidance、Active Semi‑Supervised Learning、Tree Energy Loss、PlasticNet |
| 3 | **3D/多模态感知（动作、姿态、追踪）** | 5, 7, 32, 38, 39, 41, 44, 49, 50, 52, 55, 57, 58 | LSTM cut‑in prediction、LocATe、Batch3DMOT、Continual ST‑GCN、Stereo Neural Vernier Caliper、DenseSiam、PersFormer、IA‑SSD、Drive&Segment、MaskPoint、Transformer‑based model prediction、Slot‑TTA |
| 4 | **Vision‑Transformer 体系创新** | 16, 17, 22, 43, 45, 56, 60 | GroupTransNet、ScalableViT、Hyperbolic Vision Transformers、MixFormer、CLIP + GamePhysics、Robust Visual Tracking by Segmentation、Shape‑invariant Lie Group Transformer |
| 5 | **光流与运动匹配** | 6, 64 | RAFT / PWC‑Net 再训练、GMFlowNet |
| 6 | **神经渲染与 NeRF 进阶** | 21, 61 | Sem2NeRF、NeRFusion |
| 7 | **生成模型 / OOD 检测** | 18, 46, 53 | ViM、Padding‑Space GAN Inversion、Channel Awareness for Class‑Conditional GAN |
| 8 | **自监督点云 / 上采样** | 13, 55, 48, 57 | Upsampling Autoencoder、MaskPoint、Kinet、Transformer‑based model prediction |
| 9 | **高效网络结构搜索与压缩** | 12, 27, 28, 29, 30, 31, 34, 36, 40, 51, 63, 65, 66, 67 | EAutoDet、ELIC、Re‑visiting Stereo Matching、Unified Multivariate Gaussian Mixture、Geometry‑Aware Embedding、Occlusion‑aware Coarse‑to‑Fine Depth, MonoDTR、Underwater Neural Rendering、Cross‑sensor Color Constancy、Operator Sketching、Future Hand Segmentation, AttentionMask, Background‑Character Detection, Incremental Local SGD |

> **总体观察**：本批次论文围绕 **“无监督/自监督学习”**、**“Transformer 体系的深化”**、**“3D/多模态感知”** 与 **“高效网络/压缩”** 四大主题展开，形成了从 **特征表征** → **任务适配** → **系统级加速** 的完整技术链路。  

---

## 2. 细分方向深度解读

### 2.1 无监督 / 自监督的人脸与表情分析  

**共性**：  
- 均在 **缺乏标签** 的前提下，尝试通过 **结构化先验**（图社区检测、Capsule层次结构、对比学习）或 **人类先验（注意力/几何）** 来提升特征可解释性与聚类/识别性能。  
- 关注 **可解释性**（FaceMap 的信息流熵、HP‑Capsule 的 part‑capsules）以及 **跨任务迁移**（从聚类到分割、从自监督到表情分类）。  

| 编号 | 论文 | 核心贡献 & 方法亮点 | 任务/数据集 | 结果/影响 |
|------|------|-------------------|------------|----------|
| 1 | **FaceMap** | 将人脸聚类建模为 **非重叠社区检测**，最小化 **Map Equation**（信息流熵）; 提出 **基于秩转移概率的异常检测**，自适应调节图的转移概率。 | 大规模人脸聚类（MS1M、VGGFace2 等） | Pairwise F‑score 提升 **>10 %**（相对无监督基线）和 **4 %**（相对监督基线）。 |
| 4 | **HP‑Capsule** | 首次把 **Capsule Network** 引入 **无监督人脸子部件发现**；使用 **Transformer‑based Parsing Module (TPM)** 将子部件 capsule 组装为部件 capsule，实现层次化解析；同时输出 **无监督分割**（通过 capsule 覆盖区域）。 | BP4D、Multi‑PIE | 在无监督子部件发现与分割上均优于已有方法，展示了 capsule 对同质结构（人脸）的适配性。 |
| 33 | **SwAT**（基于 SwAV 的等变自监督） | 将 **SwAV** 的在线聚类改为 **等变（Equivariant）** 版本，专为 **视线估计** 设计；利用 **几何变换（水平翻转、旋转）** 进行对比学习。 | ETH‑XGaze、Gaze360、MPIIFaceGaze | 在跨数据集和同数据集评测中分别提升 **57 %** 与 **25 %**，证明等变自监督在结构化回归任务中的优势。 |
| 47 | **DMSN**（Decomposed Multiscale Spatiotemporal Networks） | 通过 **Decomposed Multiscale Spatiotemporal Block**（A/B/C 三种变体）实现 **多尺度时空特征解耦**，显著降低计算复杂度；针对 **抑郁检测**（时序变化小）与 **疼痛估计**（时序变化大）提供专属块。 | DEPRESSION‑DATASET、PAIN‑DATASET | DMSN‑C 在抑郁检测上达 **最高**，DMSN‑A 在疼痛估计上兼顾效率与精度，展示了“模块化时空解耦”思路的普适性。 |

**创新点对比**：  
- **FaceMap** 与 **HP‑Capsule** 均侧重 **结构化先验**（图社区 / 组合 capsule），但前者针对 **聚类**，后者针对 **子部件分解**，两者可视为“从宏观到微观”的互补。  
- **SwAT** 把 **等变性** 明确为自监督目标，填补了对 **回归任务**（如视线）自监督的空白。  
- **DMSN** 通过 **块级多尺度解耦** 提供了一个 **可插拔** 的时空特征抽取模块，可直接迁移到其他视频情感分析任务。  

### 2.2 医学影像诊断与标注效率  

**共性**：  
- 受 **标注成本高**、**数据稀缺** 的限制，论文普遍采用 **注意力引导、主动学习、半监督** 手段，在保持或提升诊断性能的同时 **显著降低标注需求**。  

| 编号 | 论文 | 方法要点 | 任务/数据 | 关键结果 |
|------|------|--------|-----------|----------|
| 2 | **CNN Attention Guidance** | 人工提供 **注意力图**（医生标注的关注区域）作为正则化，引导网络注意力匹配；在 **两类正骨X光骨折分类** 数据集上显著提升精度。 | 骨折分类（两套X光） | 与未使用注意力的 CNN 相比，准确率提升 **≈10 %**（具体数值在实验中给出）。 |
| 10 | **Semantic Segmentation with Active Semi‑Supervised Learning** | 结合 **主动学习**（挑选最有信息的图像块）与 **半监督学习**（教师‑学生伪标签），并针对 **标签不平衡** 引入专门机制。 | CamVid、CityScapes | 使用 **<17 %** 的标注数据即可达到 **>95 %** 的全标注性能；对比前沿方法的 **40 %** 数据需求，提升约 **2.35 倍**。 |
| 11 | **Tree Energy Loss** | 将图像建模为 **最小生成树（MST）**，在树上顺序传播 **低层‑高层相似度**，生成 **软伪标签**（在线自训练），无需多阶段训练或后处理。 | 多种稀疏标注场景（点、笔画、块） | 超越所有同类 SASS 方法，且 **实现简单**（只需在原有 loss 上叠加 Tree Energy Loss）。 |
| 59 | **PlasticNet**（面向短波红外高光谱塑料分析） | 提出专用的 **PlasticNet** 架构（轻量化卷积 + 频谱注意力），并系统评估 **预处理**（光谱校正、噪声抑制）对分割的影响；构建 **最大规模塑料高光谱数据集**。 | 短波‑红外高光谱塑料图像 | 在多种塑料类别上显著优于通用分割网络，且参数/算力消耗 **≈30 %**。 |

**技术路径比较**：  
- **CNN Attention Guidance** 通过 **外部显式注意力**（医生指示）直接约束网络，可视为 **“人‑机协同”** 的一种；  
- **Active Semi‑Supervised** 与 **Tree Energy Loss** 则更偏 **算法层面** 的 **数据效率提升**，前者通过 **主动挑选**，后者通过 **图结构自监督**。  
- **PlasticNet** 在 **硬件约束**（光谱仪算力受限）下展示了 **专用网络+预处理** 的综合优化思路。  

### 2.3 3D / 多模态感知（动作、姿态、追踪）  

**共性**：  
- 大多数工作聚焦 **端到端** 或 **统一框架**，把 **检测 / 关联 / 时序建模** 融为一体，避免传统 “两阶段‑级联” 导致的误差累积。  
- **Transformer**、**图神经网络**、**稀疏注意力** 等新型结构被大量引入，以处理 **高维时空序列** 与 **跨模态（RGB‑Depth‑LiDAR）** 的信息融合。  

| 编号 | 论文 | 方法核心 | 主要任务 | 关键数据 / 结果 |
|------|------|----------|----------|-----------------|
| 5 | **Monocular Vision‑based Prediction of Cut‑in Maneuvers** | 仅用单目 RGB 摄像头 → CNN 检测‑跟踪 + LSTM 分类；特征数极少，计算量低。 | 切入（cut‑in） vs. 直行预测 | 准确率 **0.9585**，在公开数据集上超越最先进的基线。 |
| 7 | **LocATe** | 端到端 **Transformer** 进行 **3D‑Temporal Action Localization**；采用 **稀疏注意力** 解决长序列的注意力扩散。 | 3D‑TAL（PKU‑MMD、BABEL‑TAL‑20） | mAP **93.2 %**（PKU‑MMD），在新建 BT20 基准上显著领先。 |
| 32 | **Batch3DMOT** | 把 3D MOT 视作 **有向无环图**，使用 **跨模态注意力** 跨摄像头 / LiDAR / Radar；加入 **注意力加权卷积** 进行跨图连通。 | 3D‑MOT（nuScenes、KITTI） | AMOTA 提升 **3.3 %**，刷新 SOTA。 |
| 38 | **Continual Spatio‑Temporal GCN** | 将 ST‑GCN 改写为 **Continual Inference**（逐帧递进），并提出 **CoST‑GCN、CoAGCN、CoS‑TR** 等变体；实现 **在线** 推理时 **>100×** 计算减半。 | 人体姿态动作识别（NTU‑RGB‑D、Kinetics‑Skeleton） | 保持精度的同时 **时延下降 26×**，显存降低 **52 %**。 |
| 39 | **Stereo Neural Vernier Caliper** | 以 **object‑centric** 思路在立体视觉中先生成 **粗糙 3D cuboid**，再用局部网络 **Refine**；兼容 **多分辨率** 与 **模型‑agnostic** 精修。 | KITTI 3D 检测 | 达到 SOTA，展示了 **粗‑细二阶段** 的灵活性。 |
| 41 | **DenseSiam** | 纯 **Siamese** 框架，分别最大化 **像素一致性** 与 **区域一致性**（无负样本、无动量编码），可直接迁移到 **密集预测**（分割、检测）。 | ImageNet 预训练 → 多任务下游 | 在无监督语义分割基准上 **+2.1 mIoU**，且训练成本仅 **28 %**。 |
| 44 | **PersFormer** | 通过 **Perspective Transformer** 将前视图特征映射至 **BEV**，利用相机参数进行 **跨视角注意力**；并推出 **OpenLane**（200k 帧）大规模 3D 车道数据集。 | 单目 3D
