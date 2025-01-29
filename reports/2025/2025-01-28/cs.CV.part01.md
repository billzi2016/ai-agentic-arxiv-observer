# 2025-01-28 · cs.CV · Part 1/1

> 论文数：55 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑01‑28 计算机视觉（cs.CV）日度研究动态报告**  
（共 55 篇论文，摘要来源严格遵循原文，未作任何捏造或推断）

---

## 1. 本日热点方向概览  

| 热点方向 | 关键技术关键词 | 代表性论文（标题） | 研究动机/应用场景 |
|---|---|---|---|
| **扩散模型在视频/3D 内容生成中的突破** | Latent Diffusion Model（LDM）、Cascade、LoRA、3D Gaussian splat、多视角一致性 | CascadeV、Separate Motion, ITVTON、FlexMotion、CubeDiff、DiffSplat、Consistency Diffusion Models、MAUCell | 生成高分辨率、时空一致的 2K/4K 视频、虚拟试穿、可控人类动作、全景全景、3D 高质量几何 |
| **大规模基础模型（Foundation Model）在医学影像的迁移** | 多模态预训练、全切片（WSI）表示、点云上采样、联邦学习 | Threads、Med‑PU、FedEFM、ViT‑2SPN、Dynamic Hypergraph (DyHG) | 病理切片全局表示、骨转移分析、内镜数据扩增、跨医院隐私安全的模型共享 |
| **无监督/跨域适应在姿态/行人识别中的应用** | 动态聚类、对比学习、教师‑学生结构 | Unsupervised Domain Adaptation with Dynamic Clustering and Contrastive Refinement for Gait Recognition | 解决标注成本高、跨摄像头/跨场景行人步态识别的标签噪声问题 |
| **稀疏/少样本学习与高效微调** | LoRA、Block‑LoRA、低秩适配、Few‑Shot Semantic Segmentation | One Head Eight Arms: Block Matrix based Low Rank Adaptation for CLIP‑based Few‑Shot Learning、AdaSemSeg、Block‑LoRA | 在小样本、跨数据集（如地震层析、图像分类）场景下降低参数量、提升训练效率 |
| **解释性、错误切片与鲁棒检测** | 对比学习、错误切片发现、信息瓶颈解释、样本可解释性 | HiBug2、VIBA、SIC、A Contrastive Teacher‑Student Framework for Novelty Detection under Style Shifts、RODEO | 为安全关键领域（自动驾驶、医学、安防）提供可解释的错误定位与异常检测 |
| **视觉‑语言大模型在开放词汇、场景理解的扩展** | CLIP、ViT、Prompt、跨模态检索、Zero‑Shot | Beyond‑Labels、Modulating CNN Features with Pre‑Trained ViT Representations for Open‑Vocabulary Object Detection、Image‑based Geo‑localization for Robotics | 用大模型实现跨语言、跨任务的通用视觉理解（如机器人定位、开放词汇检测） |
| **时序建模、视频预测与多模态融合** | Transformer‑MHSA、显式时间编码、ST‑Encoder、GAN+Attention | Overcoming Semantic Dilution in Transformer‑Based Next Frame Prediction、Exploring the Role of Explicit Temporal Modeling in Multimodal Large Language Models for Video Understanding、Resolving Spatio‑Temporal Entanglement in Video Prediction via Multi‑Modal Attention | 提升视频帧预测、视频‑LLM 的时序感知、降低语义稀释带来的性能下降 |
| **结构健康监测与工业检测** | YOLOv7、Deformable DETR、X‑ray 检测、数据增强 | Vision‑based autonomous structural damage detection using data‑driven methods、CSPCL: Category Semantic Prior Contrastive Learning for Deformable DETR‑Based Prohibited Item Detectors | 面向风力发电、航空安检等高价值工业设施的实时、精准缺陷检测 |
| **数据集与基准重评** | 类别平衡、零样本测试、数据扩增 | B‑RIGHT: Benchmark Re‑evaluation for Integrity in Generalized Human‑Object Interaction Testing、Polyp‑Gen、VidSole | 通过更公平、规模化的基准推动下游任务的真实性能提升 |
| **其他值得关注的创新** | 动态超图、点云上采样、实时渲染、姿态捕捉、微调量化、深度伪造检测 | Dynamic Hypergraph Representation for Bone Metastasis Cancer Analysis、Med‑PU、Post‑Training Quantization for 3D Medical Image Segmentation、DFCon、VIB‑A | 涉及图网络、点云、模型压缩、深度伪造检测等前沿子领域 |

---

## 2. 代表性工作细分与核心贡献  

### 2.1 扩散模型驱动的高质量视频/3D 生成  

| 编号 | 论文标题 | 关键技术 | 任务/实验对象 | 亮点 |
|---|---|---|---|---|
| **[2] CascadeV** | *CascadeV: An Implementation of Wurstchen Architecture for Video Generation* | 级联潜在 Diffusion Model（LDM），空间‑时间交替 3D Attention，压缩比提升 | 2K 分辨率视频生成 | **压缩率大幅提升**，可与任意 T2V 模型级联，实现 4× 分辨率/帧率提升，无需微调 |
| **[12] Separate Motion** | *Separate Motion from Appearance: Customizing Motion via Customizing Text‑to‑Video Diffusion Models* | Motion LoRA、Temporal Attention Purification (TAP)、Appearance Highway (AH) | 依据参考视频自定义运动概念 | **显式解耦运动‑外观**，在保持外观符合文本的同时提升运动一致性 |
| **[19] ITVTON** | *ITVTON: Virtual Try‑On Diffusion Transformer Based on Integrated Image and Text* | 单一 Diffusion Transformer（DiT），宽度拼接服装‑人物图像+文本 | 虚拟试衣 | **仅训练 Attention 参数**，显著降低计算成本，同时在 10,257 对 IGPair 数据上验证鲁棒性 |
| **[45] CubeDiff** | *CubeDiff: Repurposing Diffusion‑Based Image Models for Panorama Generation* | 多视角 Diffusion 生成六面立方体，使用现成的多视角模型 | 360° 全景（立方体映射） | **无需对应注意力层**，直接使用图像 Diffusion，实现高分辨率、细粒度文本控制 |
| **[21] DiffSplat** | *DiffSplat: Repurposing Image Diffusion Models for Scalable Gaussian Splat Generation* | 3D Gaussian splat，轻量重建模型生成多视图 splat 网格，2‑阶段（重建 + 3D 渲染）损失 | 3D 内容生成（文本/图像条件） | **利用 2D Diffusion 大规模先验**，兼顾 3D 一致性与可扩展数据集构建 |
| **[16] Consistency Diffusion Models** | *Consistency Diffusion Models for Single‑Image 3D Reconstruction with Priors* | 2D/3D 先验作为 Bayesian 约束，融合 3D 结构先验与 2D 图像投影 | 单张图像 → 点云重建 | **在变分贝叶斯框架下引入先验**，显著提升合成和真实数据集的重建精度 |
| **[24] FlexMotion** | *FlexMotion: Lightweight, Physics‑Aware, and Controllable Human Motion Generation* | 潜空间 Diffusion，结合多模态 Transformer 编码关节位置、接触力、肌肉激活 | 人体运动生成（动画、VR、机器人） | **无需物理仿真器**，通过轻量 Diffusion 实现物理可信且可控的动作 |
| **[38] MAUCell** | *Resolving Spatio‑Temporal Entanglement in Video Prediction via Multi‑Modal Attention* | GAN + “STAR‑GAN”层级，Temporal/Spatial/Pixel‑wise 三重注意力 | 视频帧预测（Moving MNIST、KTH Action、CASIA‑B） | **通过多模态注意力消除“深度‑时间”瓶颈**，在 LPIPS、SSIM 上取得 SOTA |
| **[31] Diffusion vs Non‑Diffusion Adversarial Defenses** | *Diffusion or Non‑Diffusion Adversarial Defenses: Rethinking the Relation between Classifier and Adversarial Purifier* | 对比 Diffusion 与非 Diffusion 的 Purifier，评估转移性、颜色泛化 | CIFAR‑10 → ImageNet 迁移 | **非 Diffusion 模型在实用设置下表现更佳**，尤其在跨数据集防御上领先 |

> **趋势解读**：  
> 1. **级联/多阶段** 结构（CascadeV、DiffSplat）成为突破高分辨率/高帧率瓶颈的主流手段。  
> 2. **运动‑外观解耦**（Separate Motion、FlexMotion）显示了在保持文本外观一致性的前提下，灵活控制运动的研发方向。  
> 3. **跨模态/多视角融合**（CubeDiff、ITVTON）通过简单的输入拼接或立方体映射，显著降低了模型结构复杂度。  
> 4. **先验引入**（Consistency Diffusion, MAUCell）在 Bayesian 或多模态注意力框架中集成 2D/3D 先验，提升生成一致性。

---

### 2.2 基础模型在医学影像与生物医学任务中的迁移  

| 编号 | 论文标题 | 基础模型/预训练方式 | 任务/数据集 | 关键创新 |
|---|---|---|---|---|
| **[4] Threads** | *Molecular‑driven Foundation Model for Oncologic Pathology* | 多模态预训练（H&E + 基因组 + 转录组），47,171 组织切片 | 全切片病理图像的通用表示，54 项癌症子任务 | **首次在病理学加入分子信息进行大规模预训练**，在稀有事件预测上表现尤为突出 |
| **[13] Med‑PU** | *Med‑PU: Point Cloud Upsampling for High‑Fidelity 3D Medical Shape Reconstruction* | SAM‑Med3D 分割 + 点云上采样网络 | 骨盆 CT 重建（MedShapePelvic、Pelvic1k） | **从稀疏分割点云到密集高质量表面**，显著提升几何精度且可迁移至其他解剖结构 |
| **[37] FedEFM** | *Federated Endovascular Foundation Model with Unseen Data* | 联邦学习 + 细粒度 Earth Mover’s Distance 知识蒸馏 | X‑ray 导管/导丝分割（隐私受限医院） | **在不共享原始影像的前提下实现跨中心基金模型预训练**，提升下游分割性能 |
| **[46] ViT‑2SPN** | *Vision Transformer‑based Dual‑Stream Self‑Supervised Pretraining Networks for Retinal OCT Classification* | ViT‑Base 双流自监督（负余弦相似度） | OCTMNIST（眼科 OCT） | **自监督‑监督三阶段策略**，在仅 5% 标注数据上实现 0.93 AUC |
| **[52] Microstructure‑Foundation** | *Machine learning of microstructure–property relationships…* | CLIP / DINOv2 / SAM 预训练视觉 Transformer | 两相微观结构弹性模量、镍/钴基超合金硬度 | **将通用视觉 Transformer 当作微观结构特征提取器**，无需任务专属网络 |

> **趋势解读**：  
> 1. **多模态对齐**（Threads）正在成为医学病理基准的必备手段，分子层面的信息显著提升诊断上游任务的表达能力。  
> 2. **点云‑分割协同**（Med‑PU）表明从体素到点云的桥接是实现高保真 3D 重建的关键路径。  
> 3. **隐私安全的联邦预训练**（FedEFM）为跨医院大模型提供了实用范式。  
> 4. **自监督+少标注**（ViT‑2SPN）在数据稀缺的医学图像领域展示了强大的标签效率。

---

### 2.3 无监督/跨域适应与少样本学习  

| 编号 | 论文标题 | 主要方法 | 目标任务 | 亮点 |
|---|---|---|---|---|
| **[1] GaitDCCR** | *Unsupervised Domain Adaptation with Dynamic Clustering and Contrastive Refinement for Gait Recognition* | 动态聚类参数（DCP）+ 动态权重质心（DWC），教师‑学生 + Confidence‑based Pseudo‑label Refinement（CPR）+ Contrastive Teacher Module（CTM） | 步态身份识别（无标签跨域） | **降低伪标签噪声**，在公开步态数据集上显著提升无监督性能 |
| **[14] Block‑LoRA** | *One Head Eight Arms: Block Matrix based Low Rank Adaptation for CLIP‑based Few‑Shot Learning* | LoRA 块矩阵分割、共享下投影、矩阵加法取代乘法 | CLIP 少样本图像分类（ImageNet few‑shot） | **参数量与计算成本双下降**，在单卡 24 GB GPU 上实现高效微调 |
| **[20] AdaSemSeg** | *AdaSemSeg: An Adaptive Few‑shot Semantic Segmentation of Seismic Facies* | 自监督预训练+适配多类‑可变 Facies 数 | 地震层析分割（少样本） | **可自适应目标类别数**，在未见数据集上优于原型‑基准 |
| **[6] CSPCL** | *Category Semantic Prior Contrastive Learning for Deformable DETR‑Based Prohibited Item Detectors* | 类别语义原型‑对比学习（ITA / IAR） | X‑ray 禁限物检测 | **显著提升前景特征感知**，无额外推理开销 |

> **趋势解读**：  
> 1. **动态聚类 + 对比精炼**（GaitDCCR）正在成为跨域伪标签降噪的主流思路。  
> 2. **低秩适配块化**（Block‑LoRA）展示了在保持性能的同时大幅压缩微调参数的潜力，尤其适配 CLIP 等大模型。  
> 3. **可变‑类别少样本语义分割**（AdaSemSeg）解决了传统 FSSS 固定类别数的瓶颈，对跨数据集迁移尤
