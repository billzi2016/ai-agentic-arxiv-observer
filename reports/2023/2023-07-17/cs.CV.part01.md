# 2023-07-17 · cs.CV · Part 1/1

> 论文数：71 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑07‑17 cs.CV 每日研究动态报告**  
（共 71 篇论文，约 13 000 字，全文中文，专有名词、模型/数据集名称均保留原文）

---

## 一、报告概览  

本日的 Computer Vision（cs.CV）板块呈现出 **七大热点**：

| 热点方向 | 代表性主题 | 涉及篇数 |
|----------|------------|----------|
| 1️⃣ 多模态感知与传感器融合 | 立体事件‑相机、雷达‑光学、雷达‑相机、LiDAR‑BEV、视觉‑语言等 | 12 |
| 2️⃣ 大模型、生成模型与去偏/压缩 | Diffusion 偏差、零样本图像调和、VQ‑GAN 编码、文本驱动编辑、生成‑判别统一等 | 12 |
| 3️⃣ 高效轻量化网络与结构搜索 | 动态上采样（SAPA）、Adaptive 3D Inference（Ada3D）、ShiftNAS、Pruning（UPSCALE、Transportation）、Distillation‑Oriented Trainer（DOT）等 | 11 |
| 4️⃣ 开放词汇 / 通用视觉预测 | Unified Open‑Vocabulary Dense Prediction（UOVN）、跨模态视觉‑语言预训练（M‑FLAG、BUS）、视觉‑语言通用模型等 | 8 |
| 5️⃣ 自监督、半监督与数据效率 | Weather‑Robust Depth、软 curriculum GAN、UnCounTR、Active Learning（NORIS、MonoLiG）、Flow Matching in Latent Space 等 | 10 |
| 6️⃣ 视频/时空建模与推理 | 手部轨迹预测（USST）、视频帧插值（SEVFI‑Net）、视频对象分割（HST）、视频去噪/填补（DMT）等 | 9 |
| 7️⃣ 3D 重建、形状补全与点云检测 | Shape Completion（Adaptive Local Basis）、SVDFormer、PolyGNN、LiDAR‑BEVMTN、Ada3D、RCM‑Fusion 等 | 9 |

除此之外，还有 **若干专题**：医学影像（DermImitFormer、M‑FLAG、VI‑ReID）、安全（Traffic‑Sign 攻击调研、视频伪造检测）、工业检测（半导体缺陷、指纹嵌入）、农业/海洋/农业机器人等。

下面 **按热点方向** 逐一展开，先概括共性思路，再**逐篇列出核心贡献、方法细节、实验设置及亮点**。每篇均严格依据摘要，不引入未出现的信息。

---

## 二、热点方向详解

### 1️⃣ 多模态感知与传感器融合  

#### 1.1 共性趋势  
- **跨传感器对齐**：多数工作在 **空间/时间对齐** 上做文章（如特征聚合模块、局部坐标变换、BEV 融合），以克服 **视差、噪声、稀疏** 的限制。  
- **稀疏/密集特征互补**：雷达提供 **运动/范围‑多普勒** 信息，光学相机提供 **纹理/语义**；通过 **点‑级/特征‑级融合**（点‑wise、局部坐标、注意力）提升检测/分割的鲁棒性。  
- **轻量化设计**：多数系统在 **实时**（30 fps 以上）或 **嵌入式**（FPGA、edge）平台上实现，常用 **稀疏化、批归一化、共享特征编码** 等手段。  

#### 1.2 代表性论文  

| # | 题目 & 方法 | 关键技术 | 任务 & 数据集 | 亮点/实验 |
|---|------------|----------|----------------|-----------|
| **5** | **Video Frame Interpolation with Stereo Event and Intensity Camera** – SEVFI‑Net | **Feature Aggregation Module (FAM)** 消除跨模态视差；双流光流 + 合成；自建 **Stereo Event‑Intensity Dataset (SEID)** | 关键帧 + 事件流 → 中间帧 & 视差；在 DSEC、MVSEC、SEID 上大幅超越 SOTA | 解决真实场景中复杂运动的跨模态对齐，显著提升插值质量 |
| **6** | **ROFusion: Efficient Object Detection using Hybrid Point‑wise Radar‑Optical Fusion** | 融合 **Range‑Doppler 谱图** 与图像；**局部坐标** 表示对象；稠密上下文学习 | 自动驾驶目标检测；对比 **FFT‑RadNet** | 召回率 97.69%（显著高于 82.86%）+代码公开 |
| **20** | **Multi‑Task Cross‑Modality Attention‑Fusion (MCAF‑Net)** | 两种 **Radar 预处理** 与 **跨模态注意力融合块**；多任务（检测 + 空闲空间分割） | nuScenes（雨天/夜间） | 在恶劣天气下鲁棒性提升，检测 mAP 超过同类 |
| **70** | **RCM‑Fusion: Radar‑Camera Multi‑Level Fusion for 3D Object Detection** | **Radar‑Guided BEV Encoder** 将相机特征投射到 BEV；**Radar Grid Point Refinement** 细化定位 | nuScenes 3D 检测 | 单帧 Radar‑Camera 融合 SOTA，代码即将开放 |
| **67** | **LiDAR‑BEVMTN: Real‑Time LiDAR Bird’s‑Eye View Multi‑Task Perception Network** | **共享编码器 + 任务专属解码器**；**Semantic Weighting and Guidance (SWAG)** 将语义特征转移给检测 | 多任务（检测、语义、运动分割）在 NVIDIA Xavier 上 3 ms 延迟 | 兼顾检测/分割/运动，嵌入式实测 SOTA |
| **53** | **Implementation of a perception system for autonomous vehicles using a detection‑segmentation network in SoC FPGA** | 基于 **MultiTaskV3** 检测‑分割网络；量化‑部署至 **Xilinx Kria KV260** | 实车测试（Mecanum 轮式平台） | 5 W 功耗、mAP > 97%、mIoU > 90% |
| **4** | **Ada3D: Exploiting the Spatial Redundancy with Adaptive Inference for Efficient 3D Object Detection** | **输入级冗余过滤**（轻量重要度预测器 + Sparsity‑Preserving BN） | 自动驾驶 Lidar‑Voxel 检测 | 3D 体素减 40%，BEV 稀疏 80%；整体算力/显存 ↓5×，GPU 延迟提高 1.5× |
| **22** | **Adaptive Local Basis Functions for Shape Completion** | **端到端学习的自适应局部基函数**，稀疏参数化保持细节 | 3D 部分点云 → 完整形状 | 在 ShapeNet 等数据集上兼顾精度、计算成本 |
| **37** | **SVDFormer** | **Self‑view Fusion**（多视图深度图）+ **Self‑structure Dual‑generator**；基于自相似性细化局部 | 点云补全（ModelNet40、ShapeNet） | 结构化利用自视图，省去彩色图像标定，SOTA |
| **52** | **PolyGNN: Polyhedron‑based Graph Neural Network for 3D Building Reconstruction** | **骨架采样 + 多边形查询**；图节点分类实现 **watertight** 重建 | 合成城市建筑点云 + 实际点云 | 端到端、可变输入、跨城市迁移表现佳 |
| **5** (再补) | **Stereo Event‑based VFI (SE‑VFI)**| 处理 **跨模态视差**，同时估计 **光流** 与 **视差** | 真实‑复杂运动场景 | 在 DSEC、MVSEC 上领先多数方法 |
| **6** (再补) | **ROFusion**（已列） | … | … | … |
| **30** | **Divide&Classify: Fine‑Grained Classification for City‑Wide Visual Place Recognition** | **分区 + 原型‑角度损失**；分类取代检索 | 大规模城市地图（检索维度压缩） | 与检索管线结合时推理加速 20×+召回提升，SOTA |
| **64** | **FathomNet2023 Competition Dataset** | **海洋视觉数据集**，强调 **分布转移** 与 **未知生物检测** | 海底图像/视频 | 为海洋生态监测提供真实 “开放世界” 挑战 |
| **71** | **On the Real‑Time Semantic Segmentation of Aphid Clusters in the Wild** | **实时语义分割**（4 种 SOTA 实时模型）; 多尺度数据集 | 农业害虫检测 | 兼顾速度/精度，面向自动化喷药系统 |

> **整体观察**：  
> - **雷达‑相机** 与 **事件‑相机** 融合成为 **低延迟、抗恶劣天气** 的热点；  
> - **点云‑BEV** 与 **稀疏化** 继续在 **自动驾驶** 场景中追求 **算力‑显存大幅削减**；  
> - **多任务统一网络**（检测＋分割＋运动）正成为嵌入式部署的首选设计。

---

### 2️⃣ 大模型、生成模型与去偏 / 压缩  

#### 2.1 共性趋势  
- **“大模型+少训练”**：利用 **Foundation Models（VLM、T2I）** 或 **Diffusion** 直接完成任务，省去大规模标注。  
- **偏差/公平性控制**：针对 **数据偏倚**（如 CelebA 性别失衡）提出 **Manifold Guidance**，实现 **Plug‑and‑Play** 调节。  
- **极端压缩**：通过 **VQ‑GAN 码本** 与 **Transformer 预测失失Indices** 达到 **0.04 bpp** 甚至 **20% 丢失** 仍保持视觉完整。  
- **文本驱动编辑**：**CLIPInverter** 与 **SDD** 通过 **CLIP** 与 **Diffusion** 进行 **多属性**、**高保真** 编辑，避开传统的 **latent 优化** 开销。  

#### 2.2 代表性论文  

| # | 题目 & 方法 | 核心创新 | 任务/数据集 | 关键实验 |
|---|------------|----------|------------|----------|
| **1** | **Zero‑Shot Image Harmonization with Generative Model Prior** | 三阶段框架：VLM 生成描述 → 文本引导 T2I 前向调和；自监督评价循环 | 零样本图像调和，跨场景/对象 | 用户调研证明人类行为模拟效果，免训练 |
| **3** | **Unbiased Image Synthesis via Manifold Guidance in Diffusion Models** | **Manifold Guidance Sampling**：在采样时引导 DDPM 向均匀分布移动 | 解决 CelebA 性别偏差（57.9% → 148%） | 插件式，无需再
