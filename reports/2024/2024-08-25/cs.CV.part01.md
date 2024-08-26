# 2024-08-25 · cs.CV · Part 1/1

> 论文数：52 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑08‑25 cs.CV 研究动态报告  

**总体概览**  
本日共收录 52 篇 cs.CV 预印本文献，涵盖**生成式模型安全、医学图像分割、室内深度估计、3‑D 场景/点云生成、跨模态检索、时序动作定位、稀疏/高效检测、低资源多模态以及大模型可解释性等**多条前沿方向。整体呈现以下几大趋势：

1. **数据高效与可泛化**：多篇工作通过**冻结网络 + 专用引导模块**（如 ForgeLens）或 **少样本学习**（InSpaceType、RMARN、FMI‑TAL）实现在极少标注下的强泛化。  
2. **生成式‑几何融合**：从 **Diffusion‑Driven 3‑D 重建**（SceneDreamer360、TranSplat、Splatt3R）到 **物理约束的部件补全**（PhysPart），生成式模型正向可交互、物理可信的几何建模迈进。  
3. **Transformer 与卷积协同**：在 **医学分割**（CTRCL、MSVM‑UNet、ICFRNet）与 **点云/多视图特征匹配**（TranSplat、TraIL‑Det）中，**CNN‑Transformer 互补、局部‑全局注意力融合**成为提升精度与效率的主流手段。  
4. **多模态与跨语言**：**低资源语言视觉检索**（LowCLIP）和 **多模态大模型幻觉抑制**（ConVis）展示了对 **语言‑视觉跨域** 的深入探索。  
5. **安全与鲁棒性**：从 **伪造图像检测**（ForgeLens）到 **Kolmogorov‑Arnold 网络对抗鲁棒性**（On the Robustness of KANs），以及 **西部印迹伪造定位**（Localization of Synthetic Manipulations），图像安全仍是热点。

以下对每个主题进行细分，罗列代表性工作、核心方法、实验对象与亮点，并对同一方向的多篇论文进行横向比较。

---

## 1. 生成式模型安全与伪造检测  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|------------|
| **[1] ForgeLens** | **Data‑Efficient Forgery Focus for Generalizable Forgery Image Detection** | 在极少（1%）训练数据的情况下，实现对 19 种生成模型（GAN + Diffusion）的强泛化检测。 | ① **Weight‑Shared Guidance Module (WSGM)** 引导冻结网络关注伪造特征；② **FAFormer** 融合多层特征；③ 采用 **特征引导 + 冻结 backbone** 方案，克服通用特征“噪声”。 | Avg.Acc 提升 13.61%，Avg.AP 提升 8.69%。 |
| **[21] Localization of Synthetic Manipulations in Western Blot Images** | 对科研图像（Western blot）进行局部伪造定位 | 基于 **小块分类器 + 热图聚合** 的两阶段检测框架，能够在 **未知 AI 生成手法**（自动/手动）下仍保持高召回率。 | 采用 **patch‑level二分类网络** 并通过 **滑动窗口聚合** 生成伪造热图；对跨数据集（不同实验领域）鲁棒性进行评估。 | 在两套西方印迹伪造数据上均显著优于传统图像取证方法。 |

**共性与趋势**  
- 传统的“巨型特征提取 + 大规模标注”思路被 **轻量化、特征引导** 的方案所取代。  
- **冻结 backbone + 任务专用引导模块** 已成为在 **数据稀缺、伪造类型多变** 的场景下的首选设计模式。  

---

## 2. 医学图像分割及相关技术  

### 2.1 CNN‑Transformer 协同学习  

| 编号 | 题目 | 关键创新 | 对比优势 |
|------|------|----------|----------|
| **[2] CNN‑Transformer Rectified Collaborative Learning (CTRCL)** | 通过 **双向知识转移**（logit‑wise 与 feature‑wise）让 CNN 与 Transformer 互补学习。 | RLCL：利用 ground‑truth 动态校正学生 soft‑label；CFCL：在特征层面让两者具备相同的类别感知能力。 | 在 3 大 MIS 基准上超越多数协同学习方法，兼顾 **定位精度** 与 **全局语义一致性**。 |
| **[10] MSVM‑UNet** | 将 **Vision Mamba (SSM)** 与多尺度卷积融合，解决 **方向敏感** 与 **多尺度特征聚合** 问题。 | 引入 **多尺度卷积 + LKPE (Large Kernel Patch Expanding)** 上采样层，提升对细粒度结构的捕捉。 | 在 Synapse、ACDC 两大医学分割数据集上实现更佳的 **多尺度细节保留** 与 **长距离依赖建模**。 |
| **[11] Enhancing Adaptive Deep Networks via Uncertainty‑aware Decision Fusion** | 对 **自适应深度网络** 的多头分类器进行 **不确定性感知融合**（基于 Evidential Deep Learning），并使用 **Guided Collaborative Decision Making (GCDM)** 进行早期分类器正则化。 | 在 ImageNet 上实现 **0.4%‑2.8%** 的整体精度提升，在计算资源受限时仍保持高效。 | 侧重 **推理层面资源弹性**，适用于移动端医学影像诊断。 |
| **[13] Multimodal Ensemble with Conditional Feature Fusion for Dysgraphia Diagnosis** | 将 **在线/离线手写特征** 融合，提出 **条件特征融合**（confidence‑guided）的方法。 | 在单模态 SVM/XGBoost 基准上提升 **12‑14%**，在多模态基准上再提升 **3‑5%**。 | 为 **儿童书写障碍** 的快速诊断提供了 **低成本、单次采集** 的实用方案。 |

### 2.2 其他创新分割方案  

| 编号 | 题目 | 创新点 | 目标/数据 |
|------|------|--------|-----------|
| **[14] Self‑Parameterization Based Multi‑Resolution Mesh Convolution Networks** | **区域感知的 Mesh 金字塔** 与 **面积感知采样/上采样**，保持高分辨率特征跨尺度融合。 | 直接在 **3‑D 网格** 上实现 **密集预测**，避免传统图卷积的 “重采样误差”。 | 在多个 3‑D 网格密集预测任务上取得显著提升。 |
| **[18] ICFRNet** | 将 **图像复杂度先验** 融入分割特征（ICGA），对高复杂度像素做注意力加权。 | 同时学习 **分割 + 复杂度预测**，在 Cityscapes、CamViD 实时分割中取得更好的 **速度‑精度平衡**。 |
| **[29] PAM (Propagating Anything Model)** | 只需 **2‑D 提示（框/草图）** 即可完成 **3‑D 医学体积分割**。 | 融合 **CNN‑UNet（切片内）** + **Transformer‑Attention（跨切片）**，实现 **跨模态、跨任务的通用分割**。 |
| **[50] Transformer‑Enhanced Iterative Feedback Mechanism for Polyp Segmentation (FANetv2)** | 引入 **迭代反馈注意力** 与 **文本‑驱动的多任务信息**（数量、大小）提升结肠镜息肉分割。 | 在 BKAI‑IGH、CVC‑ClinicDB 上分别取得 **DSC 0.9186 / 0.9481**，显著优于现有方法。 |

**集体趋势**  
- **CNN 与 Transformer 的协同** 已成为提升医学分割精度的关键；  
- **不确定性/复杂度先验**（ICFRNet、GCDM）正被用于 **推理阶段的动态资源调度**；  
- **多模态/提示驱动**（PAM、Multimodal Ensemble）使模型更易于 **快速适配新任务**，降低标注成本。

---

## 3. 室内单目深度估计与空间类型鲁棒性  

| 编号 | 题目 | 关键发现 | 方法亮点 |
|------|------|----------|----------|
| **[3] InSpaceType** | 首次对 **空间类型（head/tailed）** 对深度估计的影响进行系统评估，发布高质量 **RGB‑D** 数据集。 | 13 种 SOTA 方法在 **少见空间类型** 上表现明显退化，部分甚至逆转整体排名。 | 提出 **跨数据集分析** 与 **合成数据最佳实践**；提供 **数据/代码** 促进社区复现。 |

**意义**  
- 该工作提醒我们 **“数据分布偏差”**（如空间类型不均）是深度估计模型实际部署的主要瓶颈，未来应在 **数据多样性与评估协议** 上投入更多精力。

---

## 4. 3‑D 场景生成、点云建模与物理约束  

### 4.1 文本驱动的全景/稀疏视图 3‑D 重建  

| 编号 | 题目 | 方法概述 | 实验亮点 |
|------|------|----------|----------|
| **[4] SceneDreamer360** | **Panoramic Gaussian Splatting** + 文本驱动全景生成；三阶段全景增强 + **点云融合初始化**。 | 相比单视图拼接，确保 **3‑D 视角一致性**，生成高分辨全景图。 | 在多种文本提示下，生成的 3‑D 场景在细节与空间连贯性上优于竞争方法。 |
| **[17] TranSplat** | **Generalizable 3‑D Gaussian Splatting**，在稀疏多视图上加入 **深度置信图 * 匹配引导** 与 **单目深度先验**。 | 在 **RealEstate10K** 与 **ACID** 上取得 SOTA，表现出跨数据集强泛化。 |
| **[43] Splatt3R** | **姿态自由**（pose‑free）从 **未标定双目** 图像直接预测 **3‑D Gaussian Splats**；采用 **MASt3R 基础几何** 与 **Loss Masking**。 | 4 FPS、512×512 实时渲染，展示了 **无相机参数** 条件下的高效 3‑D 重建。 |
| **[25] TripleMixer** | 针对 **恶劣天气** 的点云去噪网络，整合 **空间 / 频率 / 通道** 三类 Mixer。 | 在 **Weather‑KITTI / Weather‑NuScenes** 上提升去噪、语义分割、定位与检测等下游任务。 |
| **[8] PhysPart** | **Diffusion‑based 部件生成** + **物理约束（稳定性、可动性）**，实现可交互对象的 **物理可信** 完形。 | 引入 **运动成功率** 评估指标，显著优于仅形状约束的基线；展示了在 **3‑D 打印、机器人操控** 中的实际价值。 |
| **[5] RMARN** | **Riemann‑based Multi‑scale Attention** 对 **文本‑3‑D 检索**（point cloud ↔ 文本）进行几何感知匹配。 | 创新 **Riemann Attention** 学习隐式流形距离；提供 **T3DR‑HIT**（3 380 对）数据集，验证检索性能。 |
| **[9] 3D‑RCNet** | 把 **ViT 自注意力** 嵌入 **卷积** 形成 **3‑D 关系卷积**，兼具 ConvNet 效率与 ViT 灵活性。 | 在三个 HSI 基准上均领先 ConvNet 与 ViT 方法，证明可迁移至 **点云/体素** 场景。 |

**共性**  
- **Gaussian Splatting** 成为稀疏视图 3‑D 重建的核心技术；  
- **Diffusion + 物理约束** 正在推动 **可交互、可操作的 3‑D 模型**（PhysPart、RMARN）向真实世界转移；  
- **跨模态生成**（文本→3‑D、图像→3‑D）与 **稀疏视图泛化**（TranSplat、SceneDreamer360）是当前最热的研究热点。

### 4.2 点云/网格高效表示  

| 编号 | 题目 | 创新点 | 适用场景 |
|------|------|--------|----------|
| **[12] Localization and Expansion (DLE)** | **Decoupled Localization + Expansion** 结构对点云少样本分割；引入 **结构定位模块** 与 **自我扩张模块**。 | 在两大 PC‑FSS 基准上显著领先。 |
| **[24] Selectively Dilated Convolution (SD‑Conv)** | 对 **Sparse Pillar** 检测的 **细粒度空间信息流** 进行选择性膨胀，配合 **SPADE+** 加速器。 | 在嵌入式平台实现 **18.1×** 计算削减，保持检测精度。 |
| **[40] TraIL‑Det** | **Transformation‑Invariant Local (TraIL)** 特征在 **坐标/密度变化** 下保持不变；配合 **MAE** 编码器提升检测。 | 在 KITTI / Waymo 20% 标注比例下均超越现有自监督检测。 |
| **[42] LowCLIP** | 将 **CLIP** 架构迁移至 **低资源语言**（阿塞拜疆语）图像检索；使用 **机器翻译合成数据、图像增强** 与 **多语言 BERT**。 | 在 COCO / Flickr 数据集上实现 **MAP** 提升 0.04‑0.1，展示跨语言多模态检索的可行性。 |

---

## 5. 跨模态检索、文本‑3‑D 与细粒度视觉分类  

| 编号 | 题目 | 方法 & 数据 | 主要贡献 |
|------|------|-------------|-----------|
| **[5] RMARN** | 如
