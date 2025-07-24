# 2025-07-23 · cs.CV · Part 1/1

> 论文数：86 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑07‑23 计算机视觉（cs.CV）每日研究动态报告**  
（共 86 篇论文，全部基于摘要信息，未进行任何推断或捏造）

---

## 一、热点方向概览

| 方向 | 涉及篇数 | 典型代表 | 研究动机/核心问题 |
|------|----------|----------|-------------------|
| **视觉‑语言模型（Vision‑Language Models, VLM）在大规模、跨域、个性化与安全中的拓展** | 12 | FedVLM、MaskedCLIP、VisionTrap、VLM‑Guided Geo‑Localization、BetterCheck、Perceptual Classifiers、Dynamic‑DINO、URPO、URPO、URPO、URPO、URPO | ① 在联邦学习/去中心化环境中保持隐私并实现个性化微调 ② 融合有标签与无标签图像实现半监督预训练 ③ 处理不可回答的 VQA、生成式伪造检测以及对抗攻击 ④ 将 VLM 作为检索先验提升行星尺度定位 ⑤ 通过轻量化 PEFT 达到实时检测 |
| **点云 & 三维感知（稀疏点云、LiDAR、自动驾驶、3D 重建）** | 9 | PointLAMA、SRMambaV2、DeMo++、Pi3DET、Ultra3D、RemixFusion、SRMambaV2、SRMambaV2、SRMambaV2 | 高效捕获全局序列信息的 State‑Space（Mamba）结构、稀疏点云上采样、跨平台几何对齐、局部‑全局注意力压缩、混合显式‑隐式表示 |
| **医学影像与生物特征分析** | 11 | DR 严重程度分级、ScSAM、UNICE、MaskedCLIP、DOOMGAN、VBCD、VLM‑Guided Geo‑Localization（医学版）、CNS‑Bench（医学场景）、CAPRI‑CT、AnoBFN、VLM‑Guided Geo‑Localization（医学版） | ① 类别不平衡和小样本问题 ② 子细胞结构的高变异性 ③ 图像对比度的通用增强 ④ 双模态（图‑文）预训练 ⑤ 可见光眼睛伪造攻击 ⑥ 个性化牙冠设计 ⑦ CT 图像因果分析 ⑧ 无监督异常检测（FDG‑PET） |
| **目标检测、缺陷检测 & 轻量化** | 12 | Multi‑Scale PCB‑YOLOv8、FishDet‑M、YOLOv5 木材直径、CartoonAlive（Live2D）、PARTE、SC‑SAM、Dynamic‑DINO、Swin‑TUNA、YOLOv8‑PCB、DesignLab、ULICE、VLM‑Guided Geo‑Localization | 高密度 PCB、鱼类跨域检测、低成本木材直径估计、实时轻量化语义分割、统一的图像对比度增强、非线性稀疏检测等 |
| **姿态估计、运动预测与自动驾驶** | 8 | IONext、DeMo++、PRIX、Physics‑DynPose、Pi3DET、Perspective‑Invariant 3D 检测、Reusing Attention for Lane Topology、Dynamic‑DINO | 从惯性测量单元到多模态轨迹预测，兼顾全局意图与细粒度时空演进 |
| **生成式模型、图像质量提升与编辑** | 9 | UNICE、Detail++、Lumina‑mGPT 2.0、PolarAnything、DFDNet、URPO、Ultra3D、Yume、ERMV、Dynamic‑DINO | HDR‑驱动的全局对比度、渐进细节注入、训练‑free 细节增强、偏振图像合成、去耀斑、跨模态编辑、3D 场景交互 |
| **主动学习、少标签学习 & 领域自适应** | 6 | Active Learning for Semantic NeRF、Active Learning for Semiconductor Defect Segmentation、Spatial Diversity for Region‑based Active Learning、CasP、AFRDA、VGS‑ATD | 用主动采样降低标注代价，结合对抗/对齐机制提升跨域鲁棒性 |
| **多模态表征学习 & 统一对齐** | 3 | PMRL、MMPT、Principled Multimodal Representation Learning | 同时对齐多模态、消除锚点依赖、稳定奇异值优化 |
| **安全、可解释性 & 评估基准** | 7 | BetterCheck、VisionTrap、Probing Vision‑Language Understanding、CNS‑Bench、Attention as Discrete‑Time Markov、BetterCheck、CNS‑Bench | 大模型幻觉检测、不可回答问题评估、连续扰动鲁棒性、注意力马尔可夫解释 |
| **其 他（人机交互、机器人、艺术生成等）** | 7 | DesignLab、CartoonAlive、PARTE、Talk2Event、Synergos‑VQA、Yume、SV3.3B | 迭代式幻灯片设计、Live2D 角色快速生成、3D 人体纹理、事件相机语言 grounding、知识‑驱动 VQA、交互式世界生成、轻量化体育视频理解 |

> **总体趋势**：  
> 1. **跨模态大模型** 逐步渗透到细分应用（医用、工业、机器人）并通过 **PEFT / LoRA / Adapter** 等技术实现 **轻量化、个性化**。  
> 2. **稀疏点云** 与 **State‑Space（Mamba）** 结构成为提升 **长序列全局建模** 与 **计算效率** 的热点。  
> 3. **无监督/半监督** 与 **主动学习** 成为 **降低标注成本**（尤其在医学、半导体、三维重建）的主流路线。  
> 4. **安全与可解释**（幻觉检测、不可回答 VQA、注意力马尔可夫）在大模型部署前的评估基准逐步完善。  
> 5. **端到端生成与编辑**（UNICE、Detail++、Ultra3D、Yume）在 **HDR、Polarization、实时交互** 三大方向取得突破。  

---

## 二、代表性工作细分解读

### 1. 视觉‑语言模型（VLM）与联邦学习
| 编号 | 贡献 | 方法要点 | 任务 & 数据 | 关键结果 |
|------|------|----------|-------------|----------|
| **[1] FedVLM** | 首个 **联邦 LoRA 微调框架**，在分散、非 i.i.d. 环境下对 VLM 进行个性化适配，保持模型隐私。 | - 基于 LoRA 的参数高效微调<br>- 引入 **personalized LoRA (pLoRA)**，根据客户端数据分布动态调整 LoRA 参数<br>- 全局模型聚合 + 本地适配 | 视觉‑语言任务 (RLAIF‑V 数据集) | pLoRA 在非 i.i.d. 场景下提升 **24.5%** 客户端性能；相比标准 LoRA 显著提升收敛与泛化。 |
| **[15] MaskedCLIP** | **半监督** V‑L 预训练：同时利用配对 (图‑文) 与单独图像，克服仅使用单一数据源的局限。 | - Masked Image Modeling (MIM) + CLIP 对比学习<br>- **桥接 Transformer** 将 masked 特征空间映射到 CLIP 空间<br>- **Masked Knowledge Distillation** 让两空间相互蒸馏 | 视网膜图像分析 (DR) | 在低标注数据下实现 **更高的下游任务鲁棒性**，实验显示对 Retina 数据集的显著提升。 |
| **[18] VisionTrap** | 构建 **不可回答 VQA** 数据集，系统评估 VLM 是否会“自我幻觉”。 | - 三类不可回答问题：混合实体、违背常识场景、虚构人物<br>- 对现有 VLM（如 CLIP‑ViT）进行零样本评估 | 真实图像 + 合成图像 | 揭示多数模型倾向 **直接生成答案**，即使问题逻辑上不可解，强调评估基准的必要性。 |
| **[43] VLM‑Guided Geo‑Localization** | 将 VLM 所生成的 **地理先验** 与传统视觉检索相结合，实现 **行星尺度定位**。 | - VLM 生成坐标先验 → 限定检索空间<br>- 采用视觉检索（特征相似度）+ 重新排名（几何一致性） | 多个公开城市/街道定位数据集 | 在街道层级提升 **4.51%**，城市层级提升 **13.52%**，证明 VLM 先验的实用价值。 |
| **[42] Dynamic‑DINO** | 在 **实时开放词汇检测** 中引入 **Mixture‑of‑Experts (MoE) 调优**，在浅层让专家协作、深层形成固定合作结构。 | - 将 **Grounding‑DINO 1.5 Edge** 转为 **动态专家网络**<br>- **Granularity Decomposition** 将 FFN 划分为多个小专家<br>- **权重分配 + 路由初始化** 保证微调初期稳定 | 开放词汇目标检测 (COCO+OpenImages) | 在仅 1.56M 开源数据预训练的情况下，超过使用 20M 私有数据的基线。 |

### 2. 点云、稀疏 LiDAR 与 3D 生成
| 编号 | 贡献 | 方法要点 | 任务 & 数据 | 关键结果 |
|------|------|----------|-------------|----------|
| **[21] PointLAMA** | 将 **Latent Attention** 与 **Mamba** 结合，实现 **轻量化点云预训练**。 | - 任务感知序列化（Hilbert 曲线、轴排序）<br>- **PMLA**（点级多头潜在注意力）与 Mamba 共享潜在空间<br>- **Conditional Diffusion** 替代点‑水平重建 | ModelNet40、ScanObjectNN | 在参数与 FLOPs 均显著低于同类模型的同时，保持竞争性能。 |
| **[47] SRMambaV2** | 针对 **自动驾驶稀疏点云上采样**，提出 **生物感知 2D 选择性扫描自注意力**（2DSSA），实现远程稀疏区域的细节恢复。 | - 2DSSA 模拟人类司机的视觉扫描机制<br>- 双支路网络 + **渐进自适应损失** (PAL) 细化几何细节 | KITTI、nuScenes 稀疏点云上采样 | 在长距离稀疏区提升 **上采样精度**，整体几何保持度优于基线。 |
| **[28] DeMo++** | 将 **运动意图** 与 **时空状态** 解耦，引入 **跨场景轨迹交互** 与 **Attention+Mamba 混合模型**。 | - 双阶段：全局意图 + 细粒度时空状态<br>- **Cross‑scene interaction** 捕捉相邻场景间的协同<br>- Attention 用于信息聚合、Mamba 负责时序建模 | Argoverse 2、nuScenes 轨迹预测 | 在运动预测、规划、端到端规划三大基准上均 **SOTA**，显示解耦设计的有效性。 |
| **[70] Pi3DET** | 首个 **跨平台 LiDAR 3D 检测基准**（车、四足、无人机），并提出 **视角不变适配框架**。 | - 几何层面对齐 + 特征层面对齐，实现跨平台 domain‑adaptation<br>- 兼容多视角多平台数据 | 自建 Pi3DET 数据集 | 与传统单平台方法相比，跨平台检测 AP 提升 **≈12%**，验证了视角不变框架的可行性。 |
| **[74] Ultra3D** | 提出 **Part Attention** 在稀疏体素生成中局部化注意力，配合 **VecSet** 大幅降低 token 数量。 | - VecSet 表示减少 2‑3 量级 token<br>- Part Attention 只在同一部件内部计算注意力，避免全局二次复杂度<br>- 自动化部件标注流水线 | 3D 生成 (ShapeNet、PartNet) | 最高 **6.7×** 推理加速，保持 1024 分辨率的高保真度。 |
| **[59] RemixFusion** | **显式‑隐式混合表示**（Coarse TSDF + Neural Residual），实现 **大规模在线 RGB‑D 重建**。 | - 采用 **残差混合**：显式网格提供粗糙几何，隐式网络预测细节残差<br>- **局部移动体积** 与 **自适应梯度放大** 加速 BA 优化 | 大规模室内/室外 RGB‑D 序列 | 在映射与跟踪误差上均超越纯隐式或纯显式基线，兼具细节与实时性。 |

### 3. 医学影像、细胞与生物特征
| 编号 | 贡献 | 方法要点 | 任务 & 数据 | 关键结果 |
|------|------|----------|-------------|----------|
| **[3] Diabetic Retinopathy Grading** | 结合 **类平衡增广 + 迁移学习**，在 APTOS 2019 上实现二分类 **98.9%**、五分类 **84.6%** 的高精度。 | - 评估多种 ResNet / EfficientNet 预训练模型<br>- 大规模几何/颜色增广 + 类别平衡采样 | DR 眼底图像 (APTOS 2019) | EfficientNet‑B0、ResNet34 成为 **精度/效率平衡** 的首选。 |
| **[4] ScSAM** | 将 **Segment Anything Model (SAM)** 与 **Masked AutoEncoder (MAE)** 融合，解决 **亚细胞形态/分布变异导致的偏置**。 | - 特征对齐与融合模块将 SAM 与 MAE 融合<br>- **余弦相似度矩阵 class prompt encoder** 激活类特定特征 | 多种亚细胞图像数据集 | 在子细胞语义分割上显著优于 SOTA，尤其在类别不平衡情况下表现更稳健。 |
| **[5] UNICE** | 构建 **HDR‑驱动的通用对比度增强**，规模达 **46,928** HDR 原始图 → 328,496 sRGB 多曝光序列，无需人工标注。 | - 生成 **MES**（多曝光序列） → 再融合得到增强图<br>- 两阶段网络分别负责 MES 生成与融合 | 多任务对比度提升（低光、背光、曝光过
