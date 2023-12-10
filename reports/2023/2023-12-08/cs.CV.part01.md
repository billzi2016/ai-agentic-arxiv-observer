# 2023-12-08 · cs.CV · Part 1/1

> 论文数：73 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑12‑08 cs.CV 当日研究动态报告  

**报告说明**  
- 本报告严格依据各篇摘要撰写，未加入任何未出现的推断或假设。  
- 所有专有名词、模型名称、数据集名称、方法名称均保留原英文形式（不翻译）。  
- 为便于非专业读者理解，加入了必要的科普解释。  
- 结构上先给出本日的 **热点方向**，随后对每一方向进行 **代表性工作** 的概括，最后给出 **值得关注的趋势** 与 **潜在研究机会**。  

---

## 一、热点方向概览  

| 序号 | 热点方向 | 涉及论文（数量） | 主要技术关键词 |
|------|----------|------------------|----------------|
| 1 | **扩散模型（Diffusion）在图像/文本/3D 生成与编辑中的深化** | 14 (1,5,9,15,22,24,29,30,31,35,36,50,57,66) | Stable Diffusion、InstructPix2Pix、Score Distillation Sampling (SDS)、Policy Gradient、Text‑to‑Image、Inpainting、Latent Diffusion、Self‑augmentation、Contrastive、Prompt‑In‑Prompt |
| 2 | **多视图/NeRF/3D 重建与可编辑 3D 内容** | 13 (2,6,12,21,37,41,43,47,48,53,58,61,63) | NeRF、Neural Radiance Field、3D Gaussian Splatting、Tri‑plane、Deformable NeRF、Multi‑View Normal、MVDD、GIR、TriHuman、SO‑SMPL |
| 3 | **视觉‑语言跨模态个性化、可解释与交互** | 7 (3,4,17,18,23,24,64) | CLIP、GPT‑2、Prefix‑Tuning、Visual Grounding、Radar Representation、HandDiffuse、VISAGE、Cross‑BERT、PixLore |
| 4 | **对抗鲁棒性与安全性** | 5 (5,31,32,46,56) | MimicDiffusion、MIMIR、RS‑Corrector、DDPO3D、Noise‑Adaptor、Adverse Weather Restoration |
| 5 | **少样本 / 跨域分割 / 检测** | 9 (10,25,34,39,49,52,55,57,70) | DARNet、Dynamic Adaptation、Loss‑based Resampling、SlimSAM、Few‑Shot Class‑Incremental Learning、Hand Mesh Recovery、Vision Transformer Change Detection |
| 6 | **长视频理解与多模态检索** | 5 (11,28,44,45,65) | LvBench、R‑VLM、Video‑Based Rendering、Fine Dense Alignment、Video Question Answering |
| 7 | **数据合成、标注自动化与合成数据提升** | 7 (8,14,20,32,40,51,53) | Table Recognition, SiCP, Underwater Gesture, DreaMoving, DyNFL, 3D Copy‑Paste |
| 8 | **其他应用与综合评测** | 5 (13,16,27,33,38) | Transportation Mode Identification, Perceptual IQA, Spatial Aura Entropy, Unified UDA, Alzheimer Handwriting |

> **总体趋势**：扩散模型已从“生成”向 “编辑、纠偏、可解释、跨模态交互” 跨足；3D 生成与 NeRF 正在向 **实时、可编辑、跨视图一致性** 进化；跨模态自监督、语言模型的提示工程（Prompt）在提升视觉任务的可控性方面发挥关键作用。

---

## 二、代表性工作细分  

### 1. 扩散模型（Diffusion）系列  

| 论文 | 任务/场景 | 方法亮点 | 实验与成果 |
|------|-----------|----------|------------|
| **Fine‑Tuning InstructPix2Pix for Advanced Image Colorization** | 人像黑白上色 | 在 **InstructPix2Pix**（GPT‑3 + Stable Diffusion）基础上，用 **IMDB‑WIKI** 数据集进行微调；利用 **ChatGPT** 自动生成多样化的上色提示（prompts）。 | 在多项定量指标上超越原模型，生成的彩色图像在视觉上更真实。 |
| **MimicDiffusion: Purifying Adversarial Perturbation via Mimicking Clean Diffusion Model** | 对抗样本净化 | 分析 **guided diffusion** 的干净/扰动差异；提出基于 **Manhattan distance** 的两阶段指导，使生成过程更接近干净 diffusion。 | 在 CIFAR‑10/100、ImageNet 上提升鲁棒准确率至 **92.67% / 61.35% / 61.53%**（分别比 SOTA 高 18.49% / 13.23% / 17.64%）。 |
| **RS‑Corrector: Correcting the Racial Stereotypes in Latent Diffusion Models** | 消除种族刻板印象 | 在 **Stable Diffusion** 推理阶段对 **latent space** 加入 “anti‑stereotype” 偏好，直接更新 latent code，无需微调原模型。 | 实验表明在保持图像质量的同时显著降低了对特定族群的偏见。 |
| **Towards Enhanced Image Inpainting: Mitigating Unwanted Object Insertion and Preserving Color Consistency** (ASUKA) | 图像修复（inpainting） | 采用 **Masked Auto‑Encoder (MAE)** 生成重建先验抑制对象幻觉；设计 **VAE decoder** 为局部色彩调和任务，减小颜色漂移。 | 在 **Stable Diffusion 1.5** 与 **FLUX** 上显著降低了不良对象插入并提升颜色一致性。 |
| **UDiffText: A Unified Framework for High‑quality Text Synthesis in Arbitrary Images via Character‑aware Diffusion Models** | 图中嵌入文字 | 用轻量 **character‑level text encoder** 替代 CLIP 编码，配合 **局部注意力控制** 与 **字符分割图** 进行微调。 | 在 **文字渲染准确率**、视觉质量上均超过现有方法，可用于文字编辑、场景文本生成。 |
| **SwiftBrush: One‑Step Text‑to‑Image Diffusion Model with Variational Score Distillation** | 单步文本‑图生成加速 | 借鉴 3D‑SDS 将 **Var‑Score Distillation** 用于 **image‑free** 蒸馏，把多步 **Stable Diffusion** 压缩为一次前向即可生成的学生网络。 | 在 COCO‑30K 上得到 **FID 16.67**、**CLIP‑Score 0.29**，实现了几乎不使用真实图像的高质量单步生成。 |
| **NoiseCLR: A Contrastive Learning Approach for Unsupervised Discovery of Interpretable Directions in Diffusion Models** | 探索 diffusion 潜在空间 | 只使用少量 **未标注图像** 通过 **对比学习** 发现可解释的方向向量；无需文本提示，可在同一图像上叠加多方向编辑。 | 在多领域（人脸、猫）实现高度解耦的编辑，超越基于 GAN 或基于文本的同类方法。 |
| **MotionCrafter: One‑Shot Motion Customization of Diffusion Models** | 视频/运动控制 | **双分支** 架构：时间分支注入参考运动，空间分支独立控制外观/风格；采用 **motion disentanglement loss** 与 **appearance prior**。 | 能在保持基模型视觉质量的前提下，实现“一次示例”即定制运动，用户实验表明偏好显著提升。 |
| **DDPO3D**（标题 *RL Dreams: Policy Gradient Optimization for Score Distillation based 3D Generation*）| 3D 资产生成 | 将 **DDPO**（Denoising Diffusion Policy Optimization）中的 **policy gradient** 与 **SDS** 结合，用 **美学评分器** 作为奖励，提升 3D 生成质量。 | 在 **DreamGaussian** 等基线上实现显著提升，展示政策梯度可迁移到 3D 采样。 |
| **Learn to Optimize Denoising Scores for 3D Generation** | 3D 生成的 diffusion prior | 发现 **SDS** 与 diffusion 训练目标不匹配；提出 **统一优化框架** 同时优化 3D 模型（NeRF、3D Gaussian Splatting）与 diffusion prior。 | 在多项指标上刷新 **text‑to‑3D** SOTA，提供对 **VSD**、**DDS** 等 loss 的新理解。 |
| **MVDD: Multi‑View Depth Diffusion Models** | 3D 形状生成、深度补全 | 用 **多视图深度图** 作为 2D 表示，配合 ** epipolar line segment attention** 保证跨视图一致性；加入 **depth fusion** 模块。 | 能生成 20K+ 点的高密度点云，兼具 **depth completion** 与 **3D prior** 能力，实验达到 SOTA。 |
| **Prompt‑In‑Prompt Learning for Universal Image Restoration (PIP)** | 通用图像恢复（去噪、去雨、去雾等） | 引入 **degradation‑aware prompt** 与 **basic restoration prompt**；采用 **prompt‑to‑prompt** 与 **prompt‑to‑feature** 双交互模块，实现 **plug‑and‑play**。 | 在 7 大恢复任务上均表现优异，且无需为每个任务单独训练模型。 |
| **Noise Adaptor in Spiking Neural Networks**（虽主旨是 SNN，但提出的 **噪声适配器** 与噪声抑制思想可与 diffusion 概念关联） | SNN 转换鲁棒性 | 在低比特 ANN→SNN 转换阶段显式建模 **occasional noise**，通过额外噪声适配器提升高帧率 SNN 的准确率。 | 在 CIFAR‑10（4 step）达到 **95.95%**，在 ImageNet（64 step） 达到 **74.37%**，接近全精度 ANN。 |

> **科普解释**：扩散模型本质上是通过逐步去噪的方式从噪声恢复图像。**Score Distillation Sampling (SDS)** 把文本条件的梯度信息“蒸馏”到 3D 模型上，使得 3D 场景能在多步骤里逐渐符合文本指示。最近的工作把 **政策梯度**（强化学习的核心）与 SDS 结合，直接把审美评分当作奖励，从而在生成过程里“学会”更好看。

---

### 2. 多视图 / NeRF 与 3D 生成  

| 论文 | 任务/场景 | 方法亮点 | 实验/效果 |
|------|-----------|----------|------------|
| **Reality's Canvas, Language's Brush: Crafting 3D Avatars from Monocular Video** (ReCaLaB) | 单目视频生成高保真 3D 人体 Avatar | **可微分** 管线：姿态‑条件可变形 **NeRF** → canonical T‑pose → **神经纹理** via 2D‑3D 对齐；分离 **漫反射颜色生成** 与 **光照校正** 两条支路；支持 **文本指令** 控制姿态、形状、纹理、光照。 | 在多项图像合成基准上超过现有单目方法，且实现了自然语言的直观交互。 |
| **SuperNormal: Neural Surface Reconstruction via Multi‑View Normal Integration** | 多视图 3D 重建（高保真表面） | 使用 **多分辨率 hash encoding** 优化 **神经 SDF**；提出 **方向有限差分** 与 **patch‑based ray marching** 近似 SDF 梯度，训练效率提升约 2×，运行速度约 3× 于轴对齐差分。 | 在公开基准上在 **精度** 与 **效率** 均优于现有多视图光度立体方法。 |
| **Learn to Optimize Denoising Scores for 3D Generation**（已列于扩散组） | 文字→3D（NeRF、3D Gaussian） | 同上 | 同上 |
| **MVDD**（已列于扩散组） | 3D 形状生成、深度补全 | 同上 | 同上 |
| **MuVieCAST: Multi‑View Consistent Artistic Style Transfer** | 多视图风格迁移 | 三模块：**内容保持**、**图像变换**、**多视图一致性**；支持稀疏/密集视图；可用于 **点云融合、网格重建、Novel‑View Synthesis**。用户研究显示 68% 的受访者更偏好本方法的输出。 |
| **GIR: 3D Gaussian Inverse Rendering for Relightable Scene Factorization** | 场景逆渲染、实时重照明 | 采用 **3D Gaussian** 表示；通过 **最短特征向量** 计算法线并使用 **方向性遮蔽**；**体素化间接光照** 存储方向感出射辐射；**低分辨率环境图 + 小卷积网络** 提高光照分离度。 | 在 **实时渲染** 与 **新视点合成** 上均领先同类逆渲染方法。 |
| **TriHuman: Real‑time and Controllable Tri‑plane Representation for Detailed Human Geometry and Appearance Synthesis** | 实时可控的人体数字双胞胎 | 引入 **三平面（tri‑plane）** 结构，使用 **非刚性全局光线采样** 将点映射至未变形的三平面；Tri‑plane 可被 **骨骼姿态** 条件化，实现几何与外观的实时动态渲染。 | 达到 **实时**（30fps+）的姿态可控渲染，几何细节与光照质量超过传统 MLP‑NeRF。 |
| **IntrinsicAvatar: Physically Based Inverse Rendering of Dynamic Humans from Monocular Videos via Explicit Ray Tracing** | 单目视频恢复 **几何+材质+光照** | 使用 **Monte‑Carlo ray tracing** 明确建模二次光照；体积散射模型 + **身体关节驱动**；不依赖任何材质标注数据。 | 能在新姿态、光照下渲染高质量的换衣、重光照效果，显著提升现有单目逆渲染方法的分离度。 |
| **3D Copy‑Paste: Physically Plausible Object Insertion for Monocular 3D Detection** | 单目 3D 目标检测数据增强 | 自动寻找 **物理可行位置**（避免碰
