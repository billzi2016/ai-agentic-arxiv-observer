# 2023-11-24 · cs.CV · Part 1/1

> 论文数：58 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑11‑24 cs.CV 每日研究动态报告  
（共 58 篇论文，全文基于摘要撰写，未加入任何推断）

## 1. 报告概览  

本日的 **Computer Vision（cs.CV）** 版块呈现出 **五大热点**：

| 热点方向 | 代表性主题 | 关键技术/模型 | 主要关注的任务 |
|---|---|---|---|
| **3D/多模态姿态与形体估计** | 短基线双目姿态、二值化姿态、统一姿态框架 | RSB‑Pose、BinaryHPE、UniHPE、OneFormer3D、GeoViT | 3D 人体/手/面部姿态、点云分割、遥感排放估计 |
| **跨模态/零样本知识迁移** | 2D→3D 零样本分割、文本提示驱动的 SR、长段落‑图像生成 | ZeroPS、PromptSR、ParaDiffusion、Inferring Latent Class Statistics | 零‑Shot 3D 部件分割、图像‑文本‑多模态对齐 |
| **模型压缩、蒸馏与高效推理** | 混合结构稀疏、能量‑驱动蒸馏、适配 SNN、稀疏转换 | CRISP、Energy KD、Cosine Similarity KD、AdaFire、Adaptive‑Firing Neuron | 分类/检测模型加速、能耗降低、边缘部署 |
| **生成模型（Diffusion）加速、控制与长时序** | 多帧同步、层次化编辑、可控 3D 生成、步骤自适应 | Synchronized Multi‑Frame Diffusion、GaussianEditor、MVControl、AdaDiff、ToddlerDiffusion | 视频/3D 编辑、文本‑引导生成、实时渲染 |
| **大模型评估、解释与跨域适应** | 自动基准、概念分布分析、视觉‑语言对话、鲁棒分割攻击 | Auto‑Bench、GRIFFON、SEGIC、SafeSea、Segment (Almost) Nothing | VLM 评估、解释、跨域迁移、对抗鲁棒性 |

以下章节分别对每个热点进行 **共性概述**，随后 **逐篇详述**（保留所有专有名词），最后简要 **趋势与展望**。

---

## 2. 热点方向深度解析  

### 2.1 3D/多模态姿态与形体估计  

#### 共同挑战  
- **设备可携带性 vs 深度精度**：短基线双目、单目或单张图像的硬件受限，导致深度歧义与视角误差。  
- **遮挡与细粒度部件（手、面部）**：多人或复杂姿态场景容易出现关键点遮挡。  
- **算力限制**：边缘设备（AR/VR、移动端）难以部署全精度的大模型。  

#### 代表性创新  

| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|---|---|---|---|
| **RSB‑Pose** | 在 **短基线 binocular** 设置下实现鲁棒 3D 人体姿态估计，并专门处理遮挡。 | ① **Stereo Co‑Keypoints Estimation**：利用 disparity 与 **Stereo Volume Feature (SVF)** 同时回归左右视角 2D 关键点，实现视角一致性。② **Pre‑trained Pose Transformer**：通过掩码关节恢复的预训练任务感知 **pose coherence**，对遮挡关键点进行细化。 | 在 **Human3.6M (H36M)** 与 **MHAD** 数据集上取得显著提升，配有可视化分析。 |
| **BinaryHPE** | 将 **全精度 3D 人体/面部/手部** 估计模型 **二值化**，实现 **22.1 % 参数 & 14.8 % 计算** 的压缩。 | 提出 **Binarized Dual Residual Network (BiDRN)** 作为二值化骨干，最大化保留全精度信息；**Binarized BoxNet** 用于高效预测面部/手部框。 | 在 **Hand4Whole** 基准上保持相近精度，显著优于现有二值化方法。 |
| **UniHPE** | 首个 **统一** 的 2D、提升式 (lifting‑based) 与 **图像‑to‑3D** 姿态对齐框架，采用 **奇异值 (Singular‑value) 对比学习损失** 对多模态特征进行统一。 | 同时对三种姿态表示进行对比学习，促进跨模态特征一致性；在 **Human3.6M** 与 **3DPW** 上分别取得 **50.5 mm** 与 **51.6 mm** 的 MPJPE/PAMPJPE。 | 实验展示统一框架相较于单独模型的显著提升。 |
| **OneFormer3D** | 将 **语义、实例、全景** 点云分割统一到 **单一 Transformer** 架构。 | 使用 **可学习的 kernel** 产生实例或语义 mask；统一 **instance 与 semantic queries** 送入 Transformer 解码器。 | 在 **ScanNet**、**ScanNet200** 与 **S3DIS** 三大基准上均刷新 SOTA，Test‑set **+2.1 mAP₅₀**、**+21 PQ** 等。 |
| **GeoViT** | 将 **Vision Transformer** 用于 **卫星遥感** 多任务（CO₂/NO₂ 排放）回归及分割，显著压缩模型体积。 | 紧凑的 ViT 结构，支持 **多模态分割、分类、回归**；在 CO₂ 排放功率、燃料类型、 plume 覆盖率及 NO₂ 高分辨率浓度预测上超过前沿模型。 | 各任务均展示更高精度与更小模型体积。 |

> **趋势提示**：从 **硬件友好**（短基线、二值化）到 **跨模态统一表示**（UniHPE、OneFormer3D），3D 姿态领域正向 **多任务共享特征** 与 **轻量化可部署** 双轨并进。  

---

### 2.2 跨模态 / 零样本知识迁移  

#### 共同挑战  
- **跨视角/跨模态对应关系**：如何把 2D 大规模 **Foundation Models**（FMs）知识迁移到稀缺的 3D 点云或纹理？  
- **缺少标注**：零样本或少样本场景中往往没有任何 3D 标记。  

#### 代表性创新  

| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|---|---|---|---|
| **ZeroPS** | **Zero‑Shot 3D 部件分割**：把 2D 预训练的 **SAM** 与 **GLIP** 通过 **多视图对应 + Prompt 机制** 迁移到 3D 点云。 | 1️⃣ 利用 **co‑viewed regions** 将 2D → 3D；2️⃣ 用 **GLIP Prompt** 将 1D 类别映射到 3D 部件；3️⃣ **多视图观测** 提升鲁棒性。 | 在 **PartNetE** 与 **AKBSeg** 基准上显著超越 SOTA，且对 **域迁移** 不敏感。 |
| **PromptSR** | 将 **文本 Prompt** 作为 **降解先验** 注入 **图像超分辨率 (SR)**。 | ① 构建 **text‑image generation pipeline**，把降解信息映射为离散文本；② 使用 **MLLM**（如 GPT‑4V）生成 Prompt；③ 采用 **预训练语言模型 T5/CLIP** 加强文本理解。 | 在合成与真实 SR 场景上均实现“惊人”提升。 |
| **ParaDiffusion** | **段落 → 图像** 生成的长文本对齐模型，利用 **大型语言模型 Llama V2** 编码长段落，配合 **LoRA** 对齐视觉特征空间。 | - **ParaImage** 数据集：少量高质量手标注 + 大规模合成长文本‑图像对。<br>- 在 **ViLG‑300** 与 **ParaPrompts** 上分别提升 **15 %**（视觉吸引力）与 **45 %**（文本忠实度）的人类投票率。 | 代码与数据集将公开，促进长文本‑图像对齐研究。 |
| **Inferring Latent Class Statistics for Robust Visual Few‑Shot Learning** | 用 **文本派生的均值/协方差** 来预测每类视觉特征分布，从而提升 **Few‑Shot** 学习的鲁棒性。 | 将 **CLIP** 文本嵌入转换为 **统计量**（均值、协方差），在特征空间中补足少量样本的分布信息。 | 在多种 Few‑Shot 数据集上验证，显著改善跨域少样本分类。 |

> **趋势提示**：**文本/语言** 与 **视觉** 的双向桥接正成为 **跨模态迁移** 的核心手段，尤其在 **零样本 3D** 与 **长文本‑图像生成** 场景。  

---

### 2.3 模型压缩、蒸馏与高效推理  

#### 共同挑战  
- **保持精准度的同时削减存储/功耗**：尤其在 **边缘、移动** 与 **实时** 场景。  
- **蒸馏目标的单一尺度**（KL、温度）难以适配样本间的差异。  

#### 代表性创新  

| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|---|---|---|---|
| **CRISP** | **类感知混合结构稀疏** 剪枝框架，结合 **N:M** 与 **block** 稀疏，实现 **14×** 延迟/能耗降低。 | ① **梯度‑驱动类感知显著性分数** 指导剪枝；② **Hybrid structured sparsity**（细粒度 N:M + 粗粒度 block）。 | 在 **ResNet‑50 / VGG‑16 / MobileNetV2** 上的 ImageNet、CIFAR‑100 实验均保持高精度。 |
| **Energy KD** | 使用 **能量函数** 区分 **低能量（高置信）** 与 **高能量（低置信）** 样本，分别使用 **高/低温度** 进行蒸馏。 | ① 引入 **HE‑DA**（高能量数据增强）只对部分样本进行增强，兼顾资源受限。 | 在 **CIFAR‑100‑LT** 与 **ImageNet** 上显著提升，对困难样本尤为有效。 |
| **Cosine Similarity KD** | 通过 **余弦相似度** 衡量 **批次级别**（batch‑wise）教师‑学生预测相似性，提出 **Cosine Similarity Weighted Temperature (CSWT)**。 | ① **尺度不变** 的余弦相似度让学生学习教师方向而非固定分布；② 温度随相似度自适应。 | 实验表明在多数据集上可与或超越现有 KD 方法。 |
| **Adaptive Calibration** | 面向 **Spiking Neural Networks (SNNs)** 的 **AdaFire** 动态发放神经元模型 + **Sensitivity Spike Compression (SSC)** 与 **Input‑aware Adaptive Timesteps (IAT)**，降低转换误差并提升能效。 | ① **AdaFire** 在不同层自适应发放模式；② **SSC** 压缩不重要的脉冲；③ **IAT** 根据输入自适应时间步数。 | 在 2D/3D/事件驱动图像分类、目标检测、分割等任务上均超越 SOTA SNN 方法。 |
| **TVT: Training‑Free Vision Transformer Search** | **零成本代理** + **教师感知相似度**（attention map 相似）+ **权重 L2‑norm** 进行 **Tiny 数据集** 上的 ViT 架构搜索。 | 首次在 **teacher‑aware metric** 条件下进行 **training‑free** 搜索，提升搜索效率。 | 在多个 tiny 数据集上胜过现有训练‑free 搜索方法。 |

> **趋势提示**：**细粒度稀疏 + 类感知**、**样本自适应温度** 与 **跨模态蒸馏** 成为压缩与蒸馏的 **新范式**；同时 **SNN** 与 **Training‑Free NAS** 为 **低功耗/无训练** 场景提供可行路径。  

---

### 2.4 Diffusion 生成模型：加速、控制与长时序  

#### 共同挑战  
- **采样成本**：传统 Diffusion 需要 50‑100 步，真实时间不可接受。  
- **长文本/多帧一致性**：文本‑到‑长段落、视频帧之间的语义/时序一致性难以保证。  
- **可控性**：在 3D/多视角场景中加入 **用户条件**（边缘、视角、几何）仍是难点。  

#### 代表性创新  

| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|---|---|---|---|
| **Synchronized Multi‑Frame Diffusion** | **同步多帧** 扩散框架，用 **光流** 在去噪初期共享帧间信息，实现细节与时间一致性。 | ① 同步去噪；② 早期通过光流达成 **结构/颜色共识**；③ 兼顾高细节与低漂移。 | 在多种视频编辑基准上超越 SOTA，质量/一致性均有显著提升。 |
| **GaussianEditor** | 基于 **Gaussian Splatting (GS)** 的 3D 编辑，提出 **Gaussian semantic tracing** 与 **Hierarchical Gaussian splatting (HGS)**，并结合 2D Diffusion 的 **噪声引导**。 | ① 精确语义追踪编辑目标；② HGS 支持 **层次化** 细节控制；③ 支持 **对象移除、融合**。 | 实验显示编辑精度、速度均优于 NeRF‑类方法。 |
| **MVControl** | 在 **多视图 2D Diffusion (MVDream)** 基础上加入 **条件插件**（如边缘图），实现 **可控 3D 内容生成**。 | ① 新的 **embedding‑predicting 条件机制**（空间+视角）全局注入网络；② 通过 **Hybrid diffusion prior**（Stable‑Diffusion + MVControl）进行 **Score‑Distillation (SDS)** 优化。 | 生成的 3D 内容在质量与视角一致性上均表现出鲁棒的通用化能力。 |
| **AdaDiff** | **自适应步数选择**：根据文本丰富度为每张样本分配不同的去噪步数，使用 **policy gradient** 训练的 **step‑usage policy**。 | ① **样本‑特异** 步数策略；②
