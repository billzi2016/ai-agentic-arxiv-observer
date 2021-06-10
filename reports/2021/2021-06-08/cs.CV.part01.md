# 2021-06-08 · cs.CV · Part 1/1

> 论文数：56 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑06‑08 cs.CV 日度研究动态报告  

**数据来源**：本日 arXiv cs.CV 类别共计 56 篇论文（标题+摘要）。  

**撰写原则**  

* 仅依据摘要内容，绝不捏造或推断。  
* 专有名词、模型、数据集名称原文保留（不译）。  
* 对同一研究方向先概括共性，再逐篇对比亮点。  
* 以 **热点方向 → 代表性工作 → 方法细节 → 关键实验 → 发展趋势** 的层次结构展开，兼顾非专业读者的科普理解。  

---  

## Ⅰ. 当日热点研究方向概览  

| 方向 | 论文数量 | 主要任务 | 关键技术关键词 |
|------|----------|----------|----------------|
| 语义分割（全监督 / 弱监督） | 10 | 城市场景、通用物体分割 | Spatial Context Memoization、Meshgrid Atrous Convolution、Affinity Attention Graph Neural Network、Fully‑Transformer、Multi‑Dataset Pretraining、CSRNet、Low‑Artifact Interpolation、Semantic Adversarial Generation、Semantically Adversarial Scenario Generation |
| Vision Transformer 与 Transformer‑only 视觉模型 | 8 | 分类、分割、鲁棒性、稀疏化 | Pyramid Group Transformer、Feature Pyramid Transformer、Local Transformer (Homography)、Local Attention ↔ Dynamic Depth‑wise Convolution、Chasing Sparsity in Vision Transformers、Scaling Vision Transformers、On Improving Adversarial Transferability of ViTs、Mask Vision Transformer (MVT) |
| 跨域适应 / 领域泛化 | 5 | 语义分割、目标检测、特征对齐 | Affinity Attention GNN、Adversarial Semantic Hallucination (ASH)、Cross‑Domain Gradient Discrepancy Minimization (CGDM)、On the role of feedback (Predictive Coding)、Domain‑generalized semantic segmentation |
| 3D / 点云跨模态迁移 | 4 | 3D 点云分类、点云分割、自动驾驶 3D 场景生成 | Image2Point、Semantically Adversarial Scenario Generation (T‑VAE)、Semantically Adversarial Generation (SAG)、3D Human Pose → 2D‑3D Consistency |
| 人体姿态、动作定位、Re‑ID | 5 | 关键点、全身姿态、动作定位、行人重识别 | HPRNet、3D Human Pose (GAN + KCS)、Few‑Shot Action Localization, Deep Reinforcement Learning LV‑contour, Part‑Aware Transformer (PAT) for occluded Re‑ID, Salve of Supervision (SoS‑WSOD) 对象检测 |
| 医学影像、强化学习 | 3 | 心脏左室分割、脑瘫预测、最小侵入性导航 | Left Ventricle Contouring (RL), Interpreting Deep Learning based Cerebral Palsy Prediction (Channel Attention), Automatic 2D‑3D Registration without Contrast |
| 对抗场景 / 生成式测试 | 4 | 自动驾驶对抗场景、Face‑Recognition 对抗测试、GAN 子空间控制 | Semantically Adversarial Scenario Generation (SAG), Low‑Rank Subspaces in GANs, Simulated Adversarial Testing of Face Recognition, Synthetic Referring Expressions (SynthRef) |
| 视觉‑语言、交互式检索 | 3 | 对话式时尚检索、VQA 鲁棒性、视觉问答进阶 | Conversational Fashion Image Retrieval, Are VQA Systems RAD?, Check It Again (VQA via Visual Entailment) |
| 少样本 / 自监督学习 | 4 | 光流、光流知识蒸馏、光流、视觉表征 | DistillFlow (Optical Flow), Learning by Distillation (self‑supervised), Multi‑Dataset Pretraining (semantic seg), Contrastive Representation Learning for Hand Shape |
| 其它（插值、图像质量、稀疏学习） | 5 | 插值核设计、局部注意与深度卷积、稀疏 ViT、数据效率 | Design of Low‑Artifact Interpolation Kernels, On the Connection between Local Attention and Dynamic Depth‑wise Convolution, Chasing Sparsity in Vision Transformers, Data‑Efficient Instance Generation (InsGen), Low‑Rank Subspaces in GANs |

> **总体趋势**  
> 1️⃣ **Transformer 彻底嵌入视觉任务**：从纯 Encoder‑Decoder 语义分割（FTN）到局部 Transformer 跨分辨率同伦（LocalTrans）、再到稀疏化训练（Sparsity‑ViT）均表现出“全 Transformer 取代 CNN” 的强劲势头。  
> 2️⃣ **弱监督/多源标注的统一利用**：通过 **Affinity‑Attention GNN、SpaceMeshLab、Multi‑Dataset Pretraining、SoS‑WSOD** 等方法，显式把图像级、框级、伪标签等多种稀疏监督信息“回收”，实现了与全监督相近的精度。  
> 3️⃣ **跨域/领域泛化的对抗/生成式策略**：ASH、SAG、CGDM、Predictive‑Coding 反馈等均在 **没有目标域数据** 的前提下提升模型的鲁棒性，显示出对 **隐私受限、数据分布漂移** 场景的前瞻探索。  
> 4️⃣ **3D → 2D 跨模态迁移**（Image2Point、T‑VAE）以及 **语义驱动的对抗场景生成**（SAG）说明 **跨模态共享语义表征** 已成为提升数据效率的关键手段。  

下面依次展开每一热点方向的 **共性技术概览** 与 **单篇论文亮点**。  

---  

## Ⅱ. 语义分割与弱监督学习  

### 2.1 共同技术脉络  

| 方法 | 典型创新点 | 解决的核心问题 |
|------|-----------|---------------|
| **空间上下文记忆 (SpaM) + Meshgrid Atrous (MetroCon²)**（SpaceMeshLab） | – 保持输入分辨率，显式在旁路分支中循环传递空间上下文； – 采用“meshgrid‑like scattered dilation rates”实现细粒度多尺度感受野 | 传统迁移学习在语义分割中缺失空间上下文；多尺度感受野对齐误差 |
| **Affinity Attention Graph Neural Network (A²GNN)** | – 使用 **Affinity CNN** 生成语义种子图，建图后通过 **affinity attention 层** 融合短/长程信息； – 仅挑选极少置信种子，辅以 **bounding‑box 一致性 loss** | 只用框标注时种子稀疏导致监督不足 |
| **Fully Transformer Networks (FTN)** | – **Pyramid Group Transformer (PGT)** 逐层抽象特征，降低 ViT 计算； – **Feature Pyramid Transformer (FPT)** 融合语义与空间层级信息 | 探索纯 Transformer 能否匹配或超越 CNN‑Transformer 混合模型 |
| **Multi‑Dataset Pretraining (MDP)** | – **Pixel‑to‑Prototype 对比学习** 跨数据集统一特征； – **Cross‑Dataset Mixing** 与 **Pixel‑to‑Class 稀疏编码** 强化类间相似度 | 利用碎片化标注提升单域分割，摆脱单一数据集预训练偏差 |
| **CSRNet** | – **Shorted Pyramid Fusion Module (SPFM)** 扩大感受野并加入全局上下文； – **Selective Resolution Module (SRM)** 通过软通道注意融合多分辨率特征 | 实时分割对速度与多尺度对象的兼顾 |
| **Low‑Artifact Interpolation Kernels** | – 通过 **计算机代数（Mathematica）** 对 piecewise‑polynomial 核进行符号优化，最小化各向异性伪影 | 插值质量在图像放大、后处理中的基础支撑 |
| **Semantically Adversarial Scenario Generation (SAG) / T‑VAE** | – 将 **对象属性** 与 **对象关系** 明确为显式知识，约束 **树形 VAE** 生成 3D 场景； – 可产生针对 **3D 点云分割模型** 的对抗场景 | 生成符合交通规则且对模型具挑战性的驾驶场景 |
| **Discriminative Triad Matching (Triad‑Level Matching)**（弱监督指代表达定位） | – 将查询句子拆解为 **discriminative triads**，实现轻量化三倍速匹配/重建 | 传统弱监督指代定位匹配+重建不精准、慢 |

> **科普解释**：语义分割是把每个像素标记为“道路”“行人”等类别的任务。传统方法在训练时需要大量像素级标注，代价高。本日的研究大多致力于 **“用更少的标签、或更弱的标签（只框、只图像标签）也能让网络学到精细的像素级知识**。核心思路是：① 将图像的 **空间上下文** 或 **多尺度信息** 通过新型卷积/图结构显式保留；② 构造 **伪标签**（种子）并用 **图神经网络** 或 **Transformer** 把信息在像素间传播；③ 在跨数据集预训练阶段，用对比学习让网络学习 **跨域共享的像素表征**；④ 通过 **显式知识约束**（如交通规则）生成 **高难度对抗场景**，促使模型在真实驾驶中更稳健。  

### 2.2 逐篇亮点  

| 编号 | 论文 | 关键贡献/实验 | 数据集 & 结果 |
|------|------|---------------|---------------|
| 1 | **SpaceMeshLab** | - SpaM 旁路分支保持输入尺寸，持续相互通信； - MetroCon² 使用网格式稀疏膨胀率实现细粒度多尺度； - 端到端 **ResNet‑101 + SpaM + MetroCon²** 在 **Cityscapes test 82.0% mIoU**、**Pascal‑Context val 53.5% mIoU** | Cityscapes, Pascal‑Context |
| 4 | **Affinity Attention GNN (A²GNN)** | - 先生成 **语义种子** → 建图 → 通过 **affinity attention** 传播； - 引入 **bounding‑box 一致性 loss** 进一步约束； - 在 **Pascal VOC 2012** 上 **val 76.5% / test 75.2% mIoU**，领先所有弱监督方法 | Pascal VOC 2012 |
| 11 | **Fully Transformer Networks (FTN)** | - 编码器 **PGT**：层级特征、降低 ViT 计算； - 解码器 **FPT** 融合语义 & 空间多层信息； - 在 **PASCAL Context, ADE20K, COCOStuff, CelebAMask‑HQ** 均超越混合 CNN‑Transformer 基线 | 多个分割基准 |
| 13 | **Multi‑Dataset Pretraining (MDP)** | - **Pixel‑to‑Prototype 对比学习** 跨多个数据集； - **Cross‑Dataset Mixing** 与 **Pixel‑to‑Class 稀疏编码**，提升类间相似度； - 相比 ImageNet 预训练 **提升显著**（使用 <10% 预训练样本） | 多个分割基准 |
| 35 | **CSRNet** | - **SPFM** 引入全局上下文、扩大感受野； - **SRM** 用软通道注意融合多尺度特征； - 面向 **实时** 场景（计算量低） | 多个实时分割基准 |
| 10 | **Low‑Artifact Interpolation Kernels** | - 利用 **Mathematica** 对 **piecewise‑polynomial** 插值核进行符号优化； - 通过 **14 种图像质量评估指标** 对比，表现优于现有线性插值器 | 多图像质量评估实验 |
| 5 | **Semantically Adversarial Scenario Generation (SAG)** | - 将 **对象属性** 与 **对象关系** 编码为显式语义规则； - **Tree‑structured VAE (T‑VAE)** 学习层次化场景表示； - 生成的对抗场景成功击败多种 **3D 点云分割模型**，且符合交通规则 | 合成示例 + 真实自动驾驶场景 |
| 3 | **Discriminative Triad Matching** | - 引入 **discriminative triad** 表示查询，支持 **triad‑level 匹配 & 重建**； - 轻量化（比 SOTA 快 3 倍）且 **准确率大幅提升**：RefCOCO 39.21%（+4.17%）等 | RefCOCO 系列数据集 |
| 6 | **LocalTrans**（跨分辨率 Homography） | - 把跨分辨率配准视作 **多模态** 问题； - **局部 Transformer** 为每个位置学习局部 attention，嵌入 **多尺度结构**； - 在 **MS‑COCO** 与 **真实跨分辨率** 数据集上超越所有特征‑based 与深度学习基准，成功对齐 **10×** 分辨率差 | MS‑COCO + 自采集跨分辨率数据 |
| 7 | **Salvage of Supervision (SoS‑WSOD)** | - 同时利用 **图像级标签、伪标签、半监督检测**； - 提出新的 **信号利用策略**； - 在 **VOC2007 64.4 mAP₅₀ / VOC2012 61.9 mAP₅₀ / COCO 16.6 mAP₅₀₋₉₅** 上领先现有 WSOD 方法，并保持 **快速推理** | VOC, COCO |

> **趋势解读**：  
> * **空间上下文记忆**（SpaM） 与 **Affinity‑Attention** 表明 **显式空间/图结构** 正在取代仅靠卷积堆叠的隐式感受野。  
> * **全Transformer**（FTN） 证明 **无CNN** 的语义分割已经可以在多个大型基准上匹配甚至超越混合模型。  
> * **多数据集对比学习**（MDP） 为 **标注碎片化** 场景提供了统一的预训练框架，显著降低对大规模像素标注的依赖。  

---  

## Ⅲ. Vision Transformer 系列与稀疏化趋势  

### 3.1 共同技术脉络  

| 方法 | 关键机制 | 目的/优势 |
|------|----------|-----------|
| **Pyramid Group Transformer (PGT) / Feature Pyramid Transformer (FPT)**（FTN） | 逐层分组、层级特征提取、特征金字塔融合 | 降低 ViT 计算、提升分割细粒度 |
| **Local Transformer**（LocalTrans） | **局部 attention** 对每个位置单独学习，嵌入 **多尺度结构** | 跨分辨率对应关系建模，提升同质性 |
| **On the Connection between Local Attention and Dynamic Depth‑wise Convolution** | 把 **局部注意** 视为 **channel‑wise 局部连接层**，分析 **稀疏连接 + 权重共享 + 动态权重** 三大正则 | 解释 Swin、Local ViT 与 Depth‑wise Convolution 的等价性 |
| **Chasing Sparsity in Vision Transformers** | 动态抽取 **稀疏子网络**（train‑time prune‑grow），兼顾 **结构稀疏（head‑prune）** 与 **数据稀疏（token selector）** | 同时降低显存、推理 FLOPs，且在某些设置下还能微提升准确率 |
| **Scaling Vision
