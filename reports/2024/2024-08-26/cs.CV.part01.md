# 2024-08-26 · cs.CV · Part 1/1

> 论文数：70 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**cs.CV – 2024‑08‑26   当日研究动态报告**  
（共 70 篇论文，约 4,600 字。为便于阅读，报告按**研究热点**分块，每块先概述共性，再逐篇详述核心贡献、方法要点、实验场景以及意义。所有模型、数据集、算法名称均保留原英文形式，避免译名混淆。）

---

## Ⅰ. 动态场景重建、三维重构与新视角合成  

### 1）共性趋势  
- **把 4D/时空表示与几何约束结合**：多篇工作在高帧率渲染的同时，强调表面几何的准确性（如法向量正则、局部刚性约束）。  
- **Gaussian Splatting 与点云‑体素混合**：从离散的 3D Gaussian 点云出发，引入平面化、深度引导的注意力机制，以提升像素级对齐。  
- **利用可微分 3D 人体/解剖模型（SMPL‑X、EM、Mamba）**：在生成/重建环节注入先验骨架或局部形状描述，显著改善跨视角一致性。  
- **自监督 / 伪标签**：对深度、姿态等稀缺标注采用大模型产生的伪标签，降低对真实标注的依赖。  

### 2）单篇解读  

| # | 题目 | 关键技术 | 任务/数据 | 主要贡献 |
|---|------|----------|-----------|----------|
| **1** | **DynaSurfGS: Dynamic Surface Reconstruction with Planar‑based Gaussian Splatting** | 4D‑GS、平面‑based Gaussian Splatting、**normal regularization**、**ARAP**（as‑rigid‑as‑possible）约束 | 动态场景的 **高保真表面重建 + 实时渲染**（无公开数据，使用自制动态捕获） | 首次在 4D‑GS 框架中加入平面化高斯点云并通过法向正则和 ARAP 约束实现逼真表面，实验显示在细节保留和渲染质量上均超越 SOTA。 |
| **7** | **Avatar Concept Slider: Controllable Editing of Concepts in 3D Human Avatars** | **Concept Sliding Loss**（线性判别分析找概念轴）、**Attribute Preserving Loss**（PCA 保持身份）、概念‑敏感 **3D Gaussian Splatting** 选取 | 文本‑驱动的 **3D 人体 Avatar** 语义编辑（无公开数据，使用 RenderPeople） | 将概念编辑抽象为在概念轴上的线性滑动，提供“滑块”式交互；通过只更新概念敏感的高斯原语实现高效、身份保留的编辑。 |
| **10** | **Pixel‑Aligned Multi‑View Generation with Depth‑Guided Decoder** | **Depth‑truncated epipolar attention**（在 VAE 解码器中跨视图注意），**深度扰动训练**，结合 **NeuS** 进行粗深度估计 | 单图像 → 多视角图像生成（基于 **latent video diffusion**） | 解决传统多视图扩散中 **像素级错位**，在解码阶段引入深度引导的跨视图注意，实现更精准的多视图对齐，实验显示对下游 3D 重建有显著提升。 |
| **35** | **MagicMan: Generative Novel View Synthesis of Humans with 3D‑Aware Diffusion and Iterative Refinement** | 预训练 2D diffusion + **SMPL‑X** 3D 人体先验、**Hybrid Multi‑View Attention**、**Geometry‑aware Dual Branch**（RGB+法线） 、**Iterative SMPL‑X refinement** | 单张人像 → 多视角新视图（用于 3D 人体重建） | 通过在 2D diffusion 中注入 3D 结构信息，实现跨视角一致的图像生成；迭代优化 SMPL‑X 减少姿态误差，显著提升新视角质量和后续 3D 重建精度。 |
| **41** | **Learning Local Pattern Modularization for Point Cloud Reconstruction from Unseen Classes** | **Local pattern modularization**（在已见类别上学习局部几何模式），**object‑centered 坐标系**，**无额外分割/相机信息** | 单张 2D 图像 → 未见类 **点云** 重建（ShapeNet、Objaverse） | 将局部模式抽象为类‑无关的 “模块”，在测试时通过图像驱动的细化实现对未知类别的高保真点云恢复，实验在多类通用基准上刷新 SOTA。 |
| **23** | **2D‑Malafide: Adversarial Attacks Against Face Deepfake Detection Systems**（虽不直接属于重建，但涉及图像细粒度扰动） | **2D convolutional filter 生成的轻量扰动**，在 **FaceForensics++** 上的 **白盒/黑盒** 攻击 | 人脸 **Deepfake 检测** 对抗攻击 | 通过学习少量卷积核系数的方式，生成对检测器高度迁移的对抗噪声，展示现有检测系统的显著脆弱性。 |

> **科普要点**：这些工作共同朝向“**动‑静统一**”的目标——让机器在捕捉瞬间动态的同时，能够输出与真实几何结构相匹配的模型。Gaussian Splatting 是一种把离散点云渲染成连续图像的技术，加入平面约束或深度‑引导的注意力后，能够在渲染帧率不受影响的前提下，显著提升模型的表面细节与几何精度。

---

## Ⅱ. Vision‑Language（视觉‑语言）模型、Prompt 与跨模态交互  

### 1）共性趋势  
- **Prompt 正则化**：从 **soft‑prompt** 向量的 **norm**（模长）角度切入，发现低模长往往提升性能。  
- **利用大模型的** “**解释/交互**” 能力：通过 **cross‑attention**、**causal masks**、**second‑order attribution** 等手段，让 LLM 更好地处理长视频或细粒度对齐任务。  
- **从语言到视觉的逆向生成**：如 **SurGen** 用文本生成手术视频、**Foodfusion** 用扩散模型合成食物图像。  

### 2）单篇解读  

| # | 题目 | 关键技术 | 任务/数据 | 主要贡献 |
|---|------|----------|-----------|----------|
| **2** | **Nemesis: Normalizing the Soft‑prompt Vectors of Vision‑Language Models** | **Low‑Norm Effect** 系统实验、软提示向量 **L2‑norm** 正则化 | CLIP 系列 **soft‑prompt 调优**（各类下游任务） | 首次系统化软提示向量模长对 VLM 性能的影响，提出 **Nemesis** 正则化方法，实验表明在多数 Down‑stream 任务上均有提升。 |
| **3** | **FusionSAM: Visual Multi‑Modal Learning with Segment Anything** | **Latent Space Token Generation (LSTG)**、**Fusion Mask Prompting (FMP)**、跨模态 **cross‑attention** 融合 | 自动驾驶 **多模态图像分割**（RGB + 深度/热成像） | 将 **Segment Anything Model (SAM)** 的灵活提示机制引入多模态分割，使用 LSTG 抽取两模态潜特征并以其作为 mask 提示，显著提升 mIoU（+4.1%）。 |
| **11** | **LMM‑VQA: Advancing Video Quality Assessment with Large Multimodal Models** | **spatio‑temporal visual encoder**、**vision‑language Q&A 形式**、**spatio‑temporal projector** | 视频质量评估（5 大 VQA 基准） | 首个将 **GPT‑4V** 类 LMM 用作 VQA 的框架，将质量回归转为 Q&A，提升 5% 泛化性能，并在一般视频理解任务上也表现优异。 |
| **25** | **Explaining Caption‑Image Interactions in CLIP Models with Second‑Order Attributions** | 二阶特征交互归因、**gradient‑Hessian** 分析 | 解释 CLIP **图片‑文字匹配** 机制 | 推导第二阶归因方法，揭示 CLIP 对 **局部 caption‑region 对齐** 的细粒度学习过程，定位特定类别的系统性失效点。 |
| **53** | **Social Perception of Faces in a Vision‑Language Model** | 系统化 **CLIP** 对 **社会心理学属性**（年龄、性别、种族、表情） 的感知实验 | 合成面孔数据（6 维属性） | 证明 CLIP 在未经显式训练的情况下拥有 **类人社会感知**，但对 **黑人女性** 显著偏差，提供可量化的 bias 检测方法。 |
| **65** | **MMR: Evaluating Reading Ability of Large Multimodal Models** | **11 任务**、**人工标注**+LLM 生成的基准 | 文本丰富图像阅读（如报纸、表格） | 填补现有 OCR‑类评测的“高分即好”漏洞，展示 GPT‑4o 等模型在细粒度文本推理仍受限。 |
| **44** | **ConceptMix: A Compositional Image Generation Benchmark with Controllable Difficulty** | **GPT‑4o** 生成多概念 Prompt、**VLM** 自动评估 | T2I **概念组合** 能力评测（k‑概念复杂度） | 首个可控难度的开放式组合基准，揭示多数开源模型在概念数目增多时性能骤降，提供模型训练/数据集的改进指向。 |

> **科普要点**：Vision‑Language 大模型（如 CLIP、GPT‑4V）已经不再是“**图像检索**”工具，而是 **跨模态推理** 的平台。最新工作表明：① **Prompt 的向量模长** 直接影响模型的语义聚焦；② 通过 **cross‑attention** 与 **causal mask**，模型能够保留视频的时间顺序，从而在长视频问答、质量评估中表现更稳；③ 解释技术（二阶归因）帮助我们发现模型的隐性偏见，为公平性审计提供工具。

---

## Ⅲ. 医疗影像、放射治疗与医学数据增强  

### 1）共性趋势  
- **深度学习从“端‑到‑端”预测剂量、分割**：引入 **残差‑注意力**、**深度监督**、**多尺度特征**，提升对 **PTV** 与 **OAR** 的精准度。  
- **针对不均衡/稀缺标注的“子类正则化”**：如 **BSR‑Net** 通过平衡子类聚类生成均衡子类标签，辅助主任务学习。  
- **轻量‑高效 ROI 检测（LSM‑YOLO）**：在医学 ROI（肿瘤、血细胞）上实现 **实时** 与 **高 AP**。  
- **自监督/伪标签**：**NimbleD**、**SurGen** 等利用大模型产生的伪深度或文本标签，降低对手工标注的依赖。  

### 2）单篇解读  

| # | 题目 | 关键技术 | 任务/数据 | 主要贡献 |
|---|------|----------|-----------|----------|
| **4** | **ARANet: Attention‑based Residual Adversarial Network with Deep Supervision for Radiotherapy Dose Prediction of Cervical Cancer** | **Multi‑scale residual attention**、**Adversarial loss**、**Deep supervision** | CT + 结构分割 → **3D 放疗剂量** 预测（自建 54 例子宫颈癌数据） | 将注意力残差块嵌入剂量预测网络，并加入对抗学习以提升剂量分布的真实感，实验显著优于现有剂量预测模型。 |
| **14** | **Alleviating Class Imbalance in Semi‑supervised Multi‑organ Segmentation via Balanced Subclass Regularization** | **Balanced subclass generation**（基于聚类），**Auxiliary subclass segmentation (SCS)** | 多器官分割（MICCAI FLARE 2022、WORD） | 两阶段方案：先生成像素比例均衡的子类，再在多任务框架中加入子类分割辅助，显著提升对小器官的分割准确性。 |
| **18** | **LSM‑YOLO: A Compact and Effective ROI Detector for Medical Detection** | **Lightweight Adaptive Extraction (LAE)**、**Multipath Shunt Feature Matching (MSFM)** | ROI 检测（胰腺肿瘤、血细胞、脑肿瘤） | 在保持 YOLO 实时性的前提下，通过 LAE 捕获高分辨特征，MSFM 融合多尺度信息，实现 48.6%–73% AP 的 SOTA 表现，参数极少。 |
| **20** | **ShapeMamba‑EM: Fine‑Tuning Foundation Model with Local Shape Descriptors and Mamba Blocks for 3D EM Image Segmentation** | **Mamba (SSM) + Local shape adapters**、**Long‑range dependency adapters** | 电子显微镜 (EM) 3D 分割（5 任务、10 数据集） | 通过在基础模型中插入局部形状描述和 Mamba 块，实现对高维体数据的全局‑局部信息兼顾，准确率刷新 EM 分割 SOTA。 |
| **21** | **GenFormer – Generated Images are All You Need to Improve Robustness of Transformers on Small Datasets** | **生成图像数据增强**（Diffusion + LoRA），**Tiny ImageNetV2/‑R/‑A**、**MedMNIST‑C**、**EuroSAT‑C** | 小规模图像分类（多域） | 用生成图像显著提升 ViT 在小数据集上的 **准确率 & 鲁棒性**，并通过与蒸馏、测试时增强等组合实现跨域泛化提升。 |
| **28** | **NimbleD: Enhancing Self‑supervised Monocular Depth Estimation with Pseudo‑labels and Large‑scale Video Pre‑training** | **伪深度标签**（大视觉模型生成）、**无相机内参**、**大规模视频预训练** | 单目深度估计（轻量模型） | 将大模型产生的伪标签注入自监督训练，使轻量模型在精度上与 SOTA 持平，且无额外推理开销，适用于 AR/VR 低延迟场景。 |
| **12** | **SurGen: Text‑Guided Diffusion Model for Surgical Video Generation** | **文本‑驱动扩散模型**、**高分辨率/长时长**生成、**手术特定评估 classifier** | 手术视频合成（医学教育） | 在手术视频合成上实现最高分辨率与最长时长，
