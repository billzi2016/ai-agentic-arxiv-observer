# 2022-06-01 · cs.CV · Part 1/1

> 论文数：49 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑06‑01 cs.CV 当日研究动态报告  

## Ⅰ. 热点方向概览  

| 方向 | 关键技术/概念 | 主要驱动因素 | 典型代表 |
|------|--------------|--------------|----------|
| **生成模型 & 生成式采样** | 逐步子空间学习（SSL）、扩展的扩散采样、VQ‑VAE + Diffusion Decoder | 需要更少的训练样本、更快的采样、更强的可解释性 | **PAGER**、**Elucidating the Design Space of Diffusion‑Based Generative Models**、**DiVAE** |
| **Transformer 在视觉中的深度拓展** | 软掩码注意、跨域 token 对齐、不同尺度的高效注意、Vision GNN、动态图卷积 | 传统卷积缺乏全局建模；Transformer 已成主流但计算成本仍高 | **Differentiable Soft‑Masked Attention**、**SSTA**、**Fair Comparison between Efficient Attentions**、**Vision GNN** |
| **跨域适应 / Test‑Time Adaptation** | 点标注主动选择、类感知特征对齐、跨域 Detection Transformer | 真实部署中标注稀缺、分布漂移明显 | **Labeling Where Adapting Fails**、**CAFA**、**Cross‑domain Detection Transformer** |
| **自监督 & 对比学习的进化** | 层级增强的增强不变性、广义监督对比损失、局部掩码重建 (LoMaR) | 任务多样化要求表示可调；标注成本高 | **Rethinking the Augmentation Module in Contrastive Learning**、**Generalized Supervised Contrastive Learning**、**Efficient Self‑supervised Vision Pretraining with Local Masked Reconstruction** |
| **弱/半监督检测与高效标注** | 点标注伪标签、自动边框生成、少量训练数据 | 工业、医学等场景标注代价高 | **Point‑Teaching**、**Automatic Bounding Box Annotation with Small Training Data Sets for Industrial Manufacturing**、**Label‑Efficient Online Continual Object Detection** |
| **不确定性估计 & 鲁棒检测** | LiDAR‑MIMO、基于 MIMO 的多输入多输出 | 自动驾驶安全要求对检测置信度有严格约束 | **LiDAR‑MIMO** |
| **3D 重建、网格生成与深度隐式表征** | 两次 Chamfer Distance、单目几何先验、统一体素‑Transformer | 单目/稀疏视角仍难得到高质量三维结构 | **CD²**, **MonoSDF**, **UVTR** |
| **新数据集/基准** | Landslide4Sense、Amodal Cityscapes、DUSIA、ccHarmony、Semantic Room Wireframe | 促进特定任务的可复现研究，填补标注缺口 | **Landslide4Sense**, **Amodal Cityscapes**, **DUSIA**, **CcHarmony**, **Semantic Room Wireframe Detection** |
| **边缘/实时高效模块** | 跨注意力图像对齐块 (XABA)、高效注意力比较、3D 医学线性 Transformer | 资源受限平台（机器人、嵌入式）对时空开销敏感 | **Efficient Multi‑Purpose Cross‑Attention Based Image Alignment Block**, **Fair Comparison between Efficient Attentions**, **Dynamic Linear Transformer** |
| **视频/时序生成与理解** | 级联视频生成、基于 Transformer 的手势序列学习、弱监督视频目标分割 | 视频内容的生成与分割仍是计算与标注双刃剑 | **Cascaded Video Generation for Videos In‑the‑Wild**, **Learning Sequential Contexts using Transformer for 3D Hand Pose Estimation**, **Differentiable Soft‑Masked Attention** |

> **整体趋势**：  
> 1. **模型透明化 & 轻量化**（PAGER 用数学子空间取代深度网络、LiDAR‑MIMO 在保持精度的同时提升速度）。  
> 2. **自监督与对比学习深化**：从全局掩码重建向 **局部‑窗口**、**层级增强**以及 **标签分布化** 方向拓宽。  
> 3. **跨模态与统一表示**：UVTR、PanopticDepth 等模型尝试在同一空间统一多源特征（点云、图像、深度）。  
> 4. **标注成本削减**：点/少量框标注、自动化标注流水线以及主动学习（entropy‑based point selection）成为热点。  
> 5. **可解释/人机交互**：Deepfake Caricatures、基于原型部件的肾结石解释模型、软掩码注意力等，将 **可解释性** 直接嵌入网络结构。  

---

## Ⅱ. 代表性工作详述（按主题归类）

### 1️⃣ 生成式模型与采样流程革新  

| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|------------|
|【1】| **PAGER: Progressive Attribute‑Guided Extendable Robust Image Generation** | 首次提出 **Successive Subspace Learning (SSL)** 代替神经网络实现生成模型；三阶段（核心生成、分辨率增强、质量提升）实现从低分辨率到高分辨率的逐层细化。 | - 完全**数学透明**，解析度提升过程可解释；<br>- **训练时间更短**，对少量样本仍保持鲁棒；<br>- 可自然扩展至 **条件生成**（属性引导）。 | 在 **MNIST**, **Fashion‑MNIST**, **CelebA** 上展示生成质量与训练效率。 |
|【21】| **Elucidating the Design Space of Diffusion‑Based Generative Models** | 梳理扩散模型的设计空间，明确 **采样步数、噪声调度、网络预调** 等超参数对质量与速度的影响；提出 **更快的采样（35 次前向）** 与 **改进的预条件**。 | - 通过 **训练/采样流程分离** 达到 **FID 1.79 (CIFAR‑10, 条件)**；<br>- 复用已有预训练分数网络，显著提升 **ImageNet‑64**、**ImageNet‑256** 结果。 | 在 **CIFAR‑10**, **ImageNet‑64/64** 等基准实现 **SOTA**。 |
|【23】| **DiVAE: Photorealistic Images Synthesis with Denoising Diffusion Decoder** | 将 **VQ‑VAE** 的解码器换成 **Diffusion Decoder**，实现 **高保真重建** 与 **条件合成**；仅修改 UNet 结构即可接受离散嵌入。 | - 兼顾 **VAE 的高效压缩** 与 **Diffusion 的细节生成**；<br>- 与自回归生成器结合，可产生更具“人类感”的细节。 | 在 **ImageNet** 上实现 **SOTA** 重建分数；在条件合成任务中展示更真实的视觉效果。 |

> **新颖点**：从完全基于 **神经网络的概率模型**（如 GAN、VAE）向 **数学子空间+条件扩展**、**Diffusion‑VAE 融合** 迁移，兼顾 **可解释性、训练效率** 与 **生成质量**，为轻量生成提供新思路。

---

### 2️⃣ Transformer 与注意力机制的细粒度创新  

| 编号 | 论文 | 任务/场景 | 方法亮点 |
|------|------|-----------|----------|
|【4】| **Differentiable Soft‑Masked Attention** | Weakly‑supervised **Video Object Segmentation (VOS)** | 通过 **continuous mask probabilities** 作为注意力权重，实现 **端到端可微** 的软掩码；在仅有单帧标注的情况下，利用 **循环一致性** 促进跨帧分割。 |
|【7】| **Cross‑domain Detection Transformer based on Spatial‑aware and Semantic‑aware Token Alignment** | **跨域目标检测**（DETR 系列） | 利用 **cross‑attention map** 进行 **空间‑aware token 对齐 (SpaTA)**；借助 **类别信息** 构造 **semantic‑aware token 对齐 (SemTA)**，实现细粒度的 **domain token alignment**。 |
|【9】| **Fair Comparison between Efficient Attentions** | **Attention 计算效率** 基准评测 | 在 **ImageNet‑1K** 分类上，只替换注意力算子，统一其它设置，对 **Linformer、Performer、Reformer、Sparse‑Attention** 等进行公平对比，提供实用的 **效率‑性能** 排名。 |
|【11】| **Vision GNN: An Image is Worth Graph of Nodes** | **通用视觉任务**（分类、检测） | 将图像切成 **patch‑node**，通过 **nearest‑neighbor** 构图，使用 **graph convolution**（Grapher）和 **FFN** 两层交替；提供 **Isotropic / Pyramid** 两种规模。 |
|【49】| **Visual Transformer for Object Detection (DetTransNet)** | **目标检测**（COCO） | 使用 **self‑attention** 替代卷积，在保持 **参数量** 相近的情况下，实现 **+1.2% AP** 的提升；验证了 **全局注意力** 对检测的价值。 |

> **共性**：这些工作大都围绕 **跨注意力 (cross‑attention)**、**多尺度/多模态 token 表示** 或 **注意力计算高效化** 进行改进，体现了 **Transformer 在视觉中从“特征提取器”向“结构化建模器”** 的演进。

---

### 3️⃣ 跨域适应、Test‑Time Adaptation 与少标注学习  

| 编号 | 论文 | 任务 | 关键技术 |
|------|------|------|----------|
|【3】| **Labeling Where Adapting Fails: Cross‑Domain Semantic Segmentation with Point Supervision via Active Selection** | 语义分割跨域 | ① **无监督域适应** + ② **熵‑基不确定度** 主动挑选目标域点标注 → **点级人类标注**；在多个基准上超越纯无监督方法。 |
|【5】| **CAFA: Class‑Aware Feature Alignment for Test‑Time Adaptation** | Test‑time 适应 | **Class‑Aware Feature Alignment**：不需要任何超参数/额外损失，直接在 **特征空间** 通过类区分信息对齐目标分布；在 **6 个数据集** 均实现显著提升。 |
|【7】| **Cross‑domain Detection Transformer based on Spatial‑aware and Semantic‑aware Token Alignment** | 目标检测跨域 | **SpaTA** 与 **SemTA** 双层 token 对齐，利用 **cross‑attention map** 的空间信息与 **类别嵌入** 的语义信息，提升 DETR 在跨域场景的鲁棒性。 |
|【16】| **Label‑Efficient Online Continual Object Detection in Streaming Video (LEOCOD)** | 在线持续检测 | 引入 **Efficient‑CLS** 插件，可在 **仅 25%** 帧标注下超越全标注基线；兼顾 **低遗忘** 与 **快速适配**。 |

> **趋势**：从 **离线大规模标注** 向 **主动点标注 + 类感知对齐** 迁移；Test‑time 适应只利用 **目标域无标签**，不依赖源域标签，降低部署成本。

---

### 4️⃣ 自监督 / 对比学习的层次化、分布化提升  

| 编号 | 论文 | 贡献要点 |
|------|------|----------|
|【8】| **Rethinking the Augmentation Module in Contrastive Learning: Learning Hierarchical Augmentation Invariance with Expanded Views** | ① **层级学习**：在网络不同深度学习不同增强的 **不变性**；② **扩展对比内容**：加入 **augmentation embedding**，减轻强增强的负面影响。 |
|【22】| **Generalized Supervised Contrastive Learning** | 将 **标签相似度** 视为 **分布**（非二元），引入 **交叉熵式对比损失**；支持 **CutMix、知识蒸馏** 等软标签；在 ImageNet、CIFAR‑10/100 上创下 **SOTA**。 |
|【45】| **Efficient Self‑supervised Vision Pretraining with Local Masked Reconstruction (LoMaR)** | 将 **MAE** 的全局遮盖改为 **7×7 窗口局部遮盖**，提升 **预训练速度**（对 448×448 图像 3.1×）并略微提升 **分类、检测、分割** 精度。 |
|【27】| **Where are my Neighbors? Exploiting Patches Relations in Self‑Supervised Vision Transformer (RelViT)** | 对 **ViT** 补充 **patch‑level关系任务**（相邻性、相似性等），在 **小数据集** 上显著超越 SOTA SSL 方法。 |

> **亮点**：对比学习不再是“统一增强不变”，而是 **层次化、数据驱动的增强权重学习** 与 **标签分布化**，并通过 **局部遮盖** 兼顾 **效率** 与 **表达能力**。

---

### 5️⃣ 弱/半监督检测、标注自动化  

| 编号 | 论文 | 目标 | 方法 |
|------|------|------|------|
|【12】| **Point‑Teaching: Weakly Semi‑Supervised Object Detection with Point Annotations** | 使用 **点标注** 提升检测 | **Hungarian 点匹配** 生成伪框；**MIL** 在图像/点层面监督；**点导向 copy‑paste** 增强数据。 |
|【13】| **Automatic Bounding Box Annotation with Small Training Data Sets for Industrial Manufacturing** | **工业自动标注**（同质背景） | 对 **Faster‑R-CNN** 与 **Scaled YOLOv4‑p5** 进行适配，仅用 **少量训练** 即可区分未知物体。 |
|【10】| **Interpretable Deep Learning Classifier by Detection of Prototypical Parts on Kidney Stones Images** | **可解释的肾结石分类** | 学习 **部件原型 (Part‑Prototypes)**，提供类似 MCA 的可解释诊断；兼具 **高准确率** 与 **可解释性**。 |
|【14】| **Needle In A Haystack, Fast: Benchmarking Image Perceptual Similarity Metrics At Scale** | 评估 **感知相似度** 算法 | 发现在 **大规模** 场景下 **Dhash** 与 **SimCLR‑v2 ResNet** 组合最优；为后续 **图像检索、去重** 提供基准。 |

> **共同点**：**点/少量框** 成为降低标注成本的核心；通过 **伪标签、MIL、主动学习** 使检测模型快速适配新任务。

---

### 6️⃣ 不确定性估计与安全感知  

| 编号 | 论文 | 任务 | 创新 |
|------|------|------|------|
|【6】
