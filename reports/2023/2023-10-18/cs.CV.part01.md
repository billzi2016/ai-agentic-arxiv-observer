# 2023-10-18 · cs.CV · Part 1/1

> 论文数：42 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑10‑18 计算机视觉（cs.CV）每日研究动态报告**  
**共计 42 篇论文**  

---

## 1️⃣ 本日研究热点概览  

| 主题 | 涉及篇数 | 主要技术路线 |
|------|----------|--------------|
| **3D 重建 & 视角合成** | 1, 3, 13, 15, 18, 31 | NeRF、单视图到 3D、深度‑RGB 融合、离散材料量化、LLM‑驱动布局规划 |
| **零样本 / 基础模型 & 公平性** | 2, 19, 27, 28 | ChatGPT‑增强语义、CLIP/视觉‑语言模型公平性评估、跨模态偏差分析 |
| **医学影像分割 & 域自适应** | 12, 21, 39, 40, 41 | 源‑free 测试时适配、通用恢复骨干、聚类‑驱动自监督、信息不变 TTT |
| **视频分析 & 动态恢复** | 4, 30, 35, 38 | 单视角跑者 Re‑ID、双摄像机高时空 SR、基于扩散的运动先验、视频 Transformer 综述 |
| **显著性检测 & Transformer 轻量化** | 7, 38 | VST++、注意力‑分割、Transformer 在显著性/视频分割中的进化 |
| **点云/几何配准** | 8, 10, 14 | 双分支解耦rot/tra、通用稀疏‑稠密匹配、Panoptic OOD 分割 |
| **安全 / 对抗 & 内容生成** | 20, 24, 35, 41 | Diffusion 安全性评估、面部伪造对抗、文本‑视频扩散动画、可控对抗攻击 |
| **多模态/跨域数据** | 6, 9, 11, 16, 22, 26, 33, 34, 36, 37, 42 | 音频‑视觉分离、孟加拉语辱骂 Meme、跨域活体检测、空间‑时间特征压缩、部分域适配、长尾检测、手势‑网格回收学习、相似约束改进、概念学习、GAN 稳定性 |

> **整体趋势**：  
> 1. **跨模态融合**（NeRF + 深度、语言模型 + 视觉、音视同步）愈发成为突破单一视觉瓶颈的关键。  
> 2. **“源‑free”与自监督**的域适应技术在医学、监控等对数据隐私要求高的场景获得突破。  
> 3. **大语言模型（ChatGPT、LLM）**不再局限于文本生成，而被用于提供细粒度语义、布局规划甚至安全审计。  
> 4. **公平性与安全性**的评估方法体系化（CLIP 公平性、Panoptic OOD、Diffusion 安全性）表明社区已将伦理风险视为主流技术的必要配套。  

下面对每个主题进行细分，先概括共性，再逐篇展开核心贡献与实验细节。

---

## 2️⃣ 主题细分与论文解读  

### 2.1 3D 重建 & 视角合成  

| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **[1] Towards Abdominal 3‑D Scene Rendering from Laparoscopy Surgical Videos using NeRFs** | 首次系统性评估 NeRF 在腹腔镜手术视频中的 3‑D 场景渲染能力。 | 将手术视频帧作为 NeRF 的输入，探讨与 SLAM、传统深度估计的差异；指出光照、摄像机轨迹噪声是主要瓶颈。 | 在自采的腹腔镜视频上得到可观的合成视角，虽仍受限于真实手术摄像机运动的非刚性。 |
| **[3] MOHO: Learning Single‑view Hand‑held Object Reconstruction with Multi‑view Occlusion‑Aware Supervision** | 通过“多视角遮挡感知监督”实现单张图像下的手持对象完整形状恢复。 | 双阶段：① 合成数据集 **SOMVideo**（手‑对象无遮挡）进行预训练；② 真实视频微调时使用 **amodal‑mask‑weighted** 几何监督，抑制手部遮挡误导。 | 在 **HO3D**、**DexYCB** 上 2D‑监督的 MOHO 超越 3D‑监督基线，特别在自遮挡场景提升显著。 |
| **[13] Progressive3D: Progressively Local Editing for Text‑to‑3D Content Creation with Complex Semantic Prompts** | 将复杂多对象文本提示拆解为局部编辑序列，实现细粒度 3‑D 内容生成。 | **局部编辑** 受用户定义的 region prompt 控制；**语义成分抑制** 避免不同对象之间的语义冲突。 | 在多种文本‑到‑3D 基准（DreamFusion、SDF‑Fusion）上实现更精确的几何与材质对应。 |
| **[15] ShapeGraFormer: GraFormer‑Based Network for Hand‑Object Reconstruction from a Single Depth Map** | 首个仅用单幅深度图即可同步恢复手与接触物体的完整 3‑D 形状与姿态。 | 采用 **Voxel‑to‑Vertex** 回归 + **GraFormer** 图网络进行形状生成；二次 **GraFormer** 细化交互约束。 | 在 **HO‑3D** 与 **DexYCB** 上手部姿态误差下降 >10%，物体形状重建误差也显著降低。 |
| **[18] VQ‑NeRF: Neural Reflectance Decomposition and Editing with Vector Quantization** | 引入 **Vector Quantization** 将连续材质空间离散化，提升 3‑D 材质分割与编辑的可控性。 | 双支路：持续分支预测连续 reflectance，离散支路通过 VQ‑codebook 生成离散材质标签；加入 **codeword‑ranking dropout** 自动预测材质数量。 | 在合成和真实场景（如 Blender、Real‑World）上实现噪声抑制的材质分割，并提供交互式编辑 UI。 |
| **[31] DiagrammerGPT: Generating Open‑Domain, Open‑Platform Diagrams via LLM Planning** | 虽不直接生成 3‑D，但首次将 **LLM 规划** 与 **diffusion** 图形生成结合，解决“密集布局+文字标签”难题。 | 两阶段：LLM 生成/修正 **diagram plan**（包含对象、方向箭头、文字位置），随后 **DiagramGLIGEN** 按计划渲染；配套 **AI2D‑Caption** 数据集评估。 | 在图表生成 benchmark 上显著提升布局准确率与文字清晰度，展示 LLM 在结构化视觉任务中的潜力。 |

**共性**：  
- **跨模态 supervision**（深度+RGB、文本+几何、手部+对象）被广泛使用，以缓解单视图或单源信息的不足。  
- **合成数据 + 真实微调** 的“双阶段”训练策略（如 SOMVideo、Synthetic‑to‑Real）成为实现高质量 3‑D 重建的关键套路。  
- **离散化或局部编辑**（VQ‑NeRF、Progressive3D）帮助模型在高维空间中保持一致性，提升可编辑性。

**值得关注**：  
- **NeRF 在医学场景的可行性**（论文 1）仍受摄像机轨迹不稳、组织光散射影响，未来需结合光学模型或主动光源校正。  
- **多视角遮挡感知**（MOHO）展示了在缺乏完整 3‑D 标注时，通过 **amodal mask** 进行“软监督”的有效性，可推广至 AR/VR 实时建模。  

---

### 2.2 零样本学习、视觉‑语言模型 & 公平性  

| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **[2] ChatGPT‑guided Semantics for Zero‑shot Learning** | 利用 **ChatGPT** 自动生成类描述文本，进而构造更丰富的 **word2vec** 语义向量。 | 将 **类名** 与 **ChatGPT 生成的属性描述** 拼接，采用向量融合提升语义质量；在 2‑D 图像 (CUB、AwA) 与 3‑D 点云 (ModelNet10/40、ScanObjectNN) 上均实现显著提升。 | ZSL Top‑1 提升 3–5%（相对），展示大语言模型在跨模态语义补全上的潜力。 |
| **[19] Evaluating the Fairness of Discriminative Foundation Models in Computer Vision** | 为 **CLIP / OpenCLIP** 等基础视觉模型提出系统化的偏差评估框架。 | 依据 **任务‑人类属性‑公平性目标**（公正 vs 代表性）构建三维分类轴；对 10+ 数据集的 **二元/多元受保护属性** 进行量化；发现 **Fair PCA** 在多数场景下兼顾公平性与性能。 | 实验显示在零样本分类、图像检索、图像描述等任务中，后处理的 **Fair PCA** 能将偏差指标降 30%~50%。 |
| **[27] On the use of Vision‑Language models for Visual Sentiment Analysis: a study on CLIP** | 将 **CLIP** 的视觉特征直接用于 **视觉情感分析**（VSA），并对比 **CLIP‑Zero‑Shot** 与任务专用模型。 | 构建 **CLIP‑E** 两种上层结构（线性分类头、轻量 MLP），在 **WEBEmo** 上微调；跨数据集评测证明 CLIP‑E 在细粒度情感分类上超过 SOTA，同时在未见数据集（如 FI）上 CLIP‑Zero‑Shot 仍具竞争力。 | 在 WEBEmo 的 **macro‑F1** 达 **71.2**（比基准提升 2%），跨数据集表现保持 3–4% 余差。 |
| **[28] Towards Exploring Fairness in Visual Transformer based Natural and GAN Image Detection Systems** | 首次评估 **Vision Transformer**（ViT 系列）在 **天然 vs GAN** 图像鉴别任务中的种族、性别、情感等偏差。 | 构造 **四维偏差评估集**（gender, race, affect, intersectional），在 **压缩 / 未压缩** 两种图像质量下测量偏差放大效应；发现压缩会显著放大对 GAN 类别的偏差。 | 实验显示某些 ViT‑based 检测器在压缩后对特定种族的误判率提升超过 15%。 |

**共性**：  
- **LLM / 大语言模型** 已从“生成文本”转向 **提供细粒度语义**（ChatGPT/CLIP‑E），提升零样本学习与情感分析的语义覆盖。  
- **公平性评估** 正从单一指标 (“accuracy”) 迁移到 **多维度、任务感知的偏差度量**（如在 CLIP、ViT、GAN 检测中）。  
- **跨模态微调**（如在 CLIP 上添加线性头）已足以在多数下游视觉任务中匹配或超越专门模型。

**值得关注**：  
- **ChatGPT 生成的类描述**质量仍受 Prompt 设计影响，未来可以结合 **链式思考** 或 **few‑shot 示例** 进一步提升语义一致性。  
- **公平性指标的统一化**（不同任务、不同受保护属性的度量标准）仍是开源社区需要共同制定的标准。

---

### 2.3 医学影像分割 & 域自适应  

| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **[12] Multi Task Consistency Guided Source‑Free Test‑Time Domain Adaptation Medical Image Segmentation** | 在 **源‑free** 条件下，通过 **边界一致性** 与 **全局原型一致性** 双约束提升测试时分割鲁棒性。 | 引入 **局部边界一致性约束**（分割 vs 边缘定位）和 **全局特征一致性**（类原型紧凑）；无需源域数据，仅在目标域推理时自适应。 | 在 **RIM‑ONE‑r3**、**Drishti‑GS** 两大眼底数据集上 Dice 分别提升 **6.27%**、**0.96%**，显著超过 SimDA、AdaBN 等基线。 |
| **[21] A Comparative Study of Image Restoration Networks for General Backbone Network Design** | 对 **5 种典型图像恢复网络**（去噪、超分辨率、去雨等）进行全方位可比性分析，并据此设计通用骨干 **X‑Restormer**。 | 在 **任务通用性** 视角设计 **多尺度残差‑注意力块**，实现在不同恢复任务上均为 SOTA；展示单一骨干可同时支撑 **去噪、去雨、去模糊、SR、去JPEG**。 | 在 **SIDD、Rain100H、MIRFLICKR** 等 benchmark 上平均提升 0.3‑0.7dB PSNR，且参数量仅为原模型 1/3。 |
| **[39] Improving Representation Learning for Histopathologic Images with Cluster Constraints** | 将 **聚类约束** 融入自监督学习，提升病理切片（WSI）特征的可迁移性与语义聚类质量。 | 同时优化 **不变性 loss**（对比学习）与 **聚类 loss**（k‑means 软标签），实现特征在不同病理子类间更分离。 | 在 **Camelyon16**、**Pancreatic Cancer** 两数据集上，下游分类提升 **3‑5%**，聚类 NMI 提升 12%。 |
| **[40] ClusT3: Information Invariant Test‑Time Training** | 提出 **基于 Mutual Information 最大化的 TTT** 方法，在测试时通过无标签聚类提升分类鲁棒性。 | 将 **离散潜变量** 与 **多尺度特征图** 共同优化，使信息在不同尺度间保持不变；可直接作为 **auxiliary clustering task** 融入已有训练流程。 | 在 **CIFAR‑10‑C、ImageNet‑C** 等噪声/风格转移基准上，较原始 TTT 提升 1.5‑2% 准确率。 |
| **[41] Tailoring Adversarial Attacks on Deep Neural Networks for Targeted Class Manipulation Using DeepFool Algorithm** | 在 **DeepFool** 基础上加入 **目标类指定** 与 **最小置信度阈值**，实现更细粒度的对抗攻击控制。 | 通过 **增强的目标约束** 与 **置信度调节**，在保持图像感知质量 (PSNR>30
