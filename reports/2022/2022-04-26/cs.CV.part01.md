# 2022-04-26 · cs.CV · Part 1/1

> 论文数：47 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑04‑26 cs.CV 每日研究动态报告  
**全文使用中文，严格依据摘要内容撰写，保留所有英文专有名词。**  

---

## 一、热点方向概览

| 方向 | 关键技术/关键词 | 代表性论文（编号） |
|------|----------------|-------------------|
| **1. 因果推理与鲁棒视觉** | Causal reasoning、因果图、Out‑of‑distribution、模型可解释性 | 1、27 |
| **2. 视觉模型鲁棒性与对抗安全** | Vision Transformer (ViT) 鲁棒性、Adversarial transferability、MLP‑Mixer、黑盒攻击、DeepFake 防御 | 9、16、24、26、27 |
| **3. 多模态 / 视频理解** | Video‑virtual try‑on、跨域视频翻译、视频‑文本检索、Temporal localization、声源定位 | 11、28、31、20、36 |
| **4. 图像恢复与去模糊** | Bit‑depth expansion、Defocus deblurring、Motion deblurring、结构化稀疏、Pruning | 2、6、8、19、34 |
| **5. 细粒度分割与医学影像** | Referring segmentation、Multi‑modal medical segmentation、Garment landmark、Hyperspectral unsupervised segmentation | 5、7、12、21、33 |
| **6. 3D 感知与点云处理** | LiDAR 建筑变化检测、3D 目标检测、Sparse CNN、建筑点云降维 | 15、34、41、45 |
| **7. 生成模型与隐私保护** | 可恢复对抗样本、DeepFake 对抗攻击、情感表情生成、StyleGAN 潜空间扩展 | 3、18、26、40 |
| **8. 网络结构与高效推理** | Hybrid CNN‑Transformer、Adaptive Split‑Fusion、GPUNet、Quantization、PolyLoss | 14、24、46、37 |
| **9. 注意力机制在医学中的评估** | Attention in medical AI、Transformer‑based注意力 | 30 |
| **10. 其他新兴议题** | 端到端姿态估计 (ViTPose)、自监督学习在视频流、元学习、空间‑时间对齐 | 32、35、13、17、22 |

> **趋势洞察**  
> - **因果推理**正逐步渗透到视觉表征学习，强调对“为什么”而非仅“怎么做”。  
> - **ViT 与 MLP‑Mixer**的鲁棒性、对抗迁移性成为安全评估新热点。  
> - **跨模态视频生成**（红外→可见、虚拟试衣）在工业与消费级应用中迅速成熟，重点在时空一致性。  
> - **高效模型**（结构化稀疏、低比特量化、GPU‑NAS）持续降低算力成本，推动模型在边缘端落地。  
> - **自监督+注意力**在医学影像、视频流学习中得到广泛验证，体现了大模型在小标注场景的潜力。

---

## 二、代表性工作深度拆解

### 1. 因果推理与视觉表征（论文 1 & 27）

| 论文 | 研究目标 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **1** “Causal Reasoning Meets Visual Representation Learning” | 综述因果推理在视觉表征学习中的现状，指出现有模型忽视因果关系导致泛化不足。 | 系统归纳因果图、因果推断模型、公开数据集；提出未来基准和评价标准。 | 重点讨论了 **Interpretability、Robustness、OOD Generalization** 三大挑战。 |
| **27** “Causal Transportability for Visual Recognition” | 通过因果图解释视觉分类在 OOD 场景下的失效，并提出可运输的因果效应估计方法。 | 利用深层表征作为 **proxy variables**，在无额外观测条件下推导因果效应估计量。 | 在多个图像识别基准上验证了跨域泛化提升，并给出可视化解释。 |

**共性**：都把视觉学习视为 **因果系统**，强调去除**spurious correlation**（伪相关），并通过因果图或因果效应实现跨域迁移。  
**差异**：① 论文 1 为宏观综述，面向 **方法、数据集、评测标准** 的全景式梳理；② 论文 27 则提供 **可操作的算法**（因果效应估计）并在实际任务中验证。

### 2. ViT / MLP‑Mixer 的鲁棒性与对抗安全（论文 9、16、24、26、27）

| 论文 | 任务 | 创新点 | 关键实验 |
|------|------|--------|----------|
| **9** “Deeper Insights into the Robustness of ViTs towards Common Corruptions” | 探究 ViT 各变体在 **Common Corruptions**（噪声、模糊等）下的鲁棒性差异。 | 找到 **overlapping patch embedding** 与 **convolutional FFN** 对鲁棒性有显著提升；提出 **conditional dynamic augmentation**。 | 在 ImageNet‑C 上实现 **state‑of‑the‑art** 鲁棒性。 |
| **16** “Boosting Adversarial Transferability of MLP‑Mixer” | 提升 **MLP‑Mixer** 对抗样本的跨模型迁移能力。 | **Maxwell’s demon Attack (MA)**：在每层 Mixer 中遮蔽部分输入，破坏 channel‑mixing 与 token‑mixing；可与已有方法叠加。 | 在 **ResMLP** 上提升转移率至 **38%**，对 CNN（DenseNet）同样有效。 |
| **24** “RAPQ: Rescuing Accuracy for Power‑of‑Two Low‑bit PTQ” | 低比特 **Power‑of‑Two** 量化（硬件友好）后保持精度。 | 动态全网调节 **Power‑of‑Two** 缩放因子，利用 BN 信息做 **reconstruction**。 | 在 ImageNet 中 **INT2/INT4** 量化后 ResNet‑18、MobileNetV2 仍保持 **65% / 48%** top‑1。 |
| **26** “Restricted Black‑box Adversarial Attack Against DeepFake Face Swapping” | 在无查询的 **black‑box** 环境下攻击 DeepFake 替换模型。 | 训练 **Transferable Cycle Adversary GAN (TCA‑GAN)**，使用 **后正则化** 提升迁移性；构建 DeepFake 攻击基准。 | 生成的对抗图像显著降低 DeepFake 视觉质量，易于人类/算法检测。 |
| **27**（已在上表） | 通过因果效应提升跨域鲁棒性。 | 通过 **proxy representation** 估计因果效应，实现 **transportable** 分类。 | 在多个 OOD 数据集上验证提升。 |

**共性**：这些工作聚焦 **模型在分布迁移或攻击下的脆弱性**，通过 **结构改进、数据增强或算法层面**（如因果、对抗）提升稳定性。  
**趋势**：对 **Transformer/MLP‑Mixer** 的安全评估正在进入系统化阶段，且 **硬件友好量化** 与 **对抗防御** 同时受到关注。

### 3. 多模态 / 视频跨域生成（论文 11、28、31、20、36）

| 论文 | 任务 | 方法核心 | 数据/结果 |
|------|------|----------|-----------|
| **11** “ClothFormer: Taming Video Virtual Try‑on in All Module” | 在视频中 **虚拟试衣**，要求时空一致性。 | 三模块：**双阶段抗遮挡 warping** → **appearance‑flow tracking**（ridge 回归 + 光流校正） → **dual‑stream transformer** 融合衣物、人物、背景特征。 | 在公开视频试衣基准上，**定量 & 定性** 皆显著超越基线。 |
| **28** “ROMA: Cross‑Domain Region Similarity Matching for Unpaired Nighttime Infrared to Daytime Visible Video Translation” | **红外→可见** 跨域视频翻译（无配对）。 | 引入 **cRoss‑domain regiOn siMilarity mAtching (ROMA)** 进行跨域区域相似性匹配；多尺度 **region‑wise discriminator** 保证细节。 | 提出 **InfraredCity** 数据集（603 k 帧），在多场景下领先已有方法。 |
| **31** “MILES: Visual BERT Pre‑training with Injected Language Semantics for Video‑text Retrieval” | **视频‑文本检索**（dual‑encoder）。 | **Masked visual modeling** + **Injected Language Semantics**：使用 **snapshot video encoder** 生成重建目标，使被遮挡的 video patch 学会恢复与文本对齐的特征。 | 在四个检索数据集上，**零样本 + 微调** 均取得 SOTA；亦提升 **zero‑shot 动作识别**。 |
| **20** “Contrastive Language‑Action Pre‑training for Temporal Localization” | **长视频** 的 **行为定位** 与 **视频‑语言对齐**。 | **Masked contrastive learning**：在未冻结 video encoder 的前提下，对 **动作、背景、语言** 进行对比学习，捕获时序关系。 | 在 **Temporal Action Localization、Few‑shot Localization、Video‑Language Grounding** 三任务上刷新 SOTA。 |
| **36** “Sound Localization by Self‑Supervised Time Delay Estimation” | **声源定位**（两麦克风立体声）。 | 采用 **self‑supervised contrastive random walk** 学习跨声道对应；扩展至 **视觉‑引导的多模态对比学习**，定位特定说话者。 | 在社交媒体录音上，性能接近监督式方法；实现 **视觉‑声音** 联合定位。 |

**共性**：均围绕 **跨模态、跨域、时空一致性** 展开，强调 **自监督/对比学习** 与 **专门的对齐模块**（如 ROMA 的区域匹配、ClothFormer 的双阶段 warping）对提升质量的关键作用。  

### 4. 图像恢复与去模糊（论文 2、6、8、19、34）

| 论文 | 恢复任务 | 方法要点 | 亮点 |
|------|----------|----------|------|
| **2** “Learning Weighting Map for Bit‑Depth Expansion within a Rational Range” | **Bit‑depth expansion (LBD → HBD)** | 设计 **BRNet** 学习每像素 **weight**，在 **合理范围** 内恢复高位信息；使用 **Wasserstein distance** 评估颜色分布；**渐进训练** 适应不同深度降级。 | 在 PSNR/SSIM、Wasserstein 上均优于 SOTA，代码将公开。 |
| **6** “Learning Dual‑Pixel Alignment for Defocus Deblurring” | **单帧散焦去模糊**（利用 DP 双视图） | **DPANet**：双分支 encoder‑decoder，**Encoder Alignment Module (EAM)** 使用相关层 + **deformable conv** 对齐视差；**Decoder Alignment Module (DAM)** 进一步融合特征。 | 在真实 DP 数据集上显著降低模糊，恢复细节纹理。 |
| **8** “Neural Maximum A Posteriori Estimation on Unpaired Data for Motion Deblurring” | **动态场景运动去模糊**（无成对数据） | **NeurMAP**：联合 **motion estimation network** 与 **deblurring network**；通过 **re‑blurring likelihood** 和 **implicit motion prior** 实现 **无配对训练**。 | 首个在 **unpaired** 数据上训练去模糊网络，定量与视觉上均优于现有方法。 |
| **19** “Attentive Fine‑Grained Structured Sparsity for Image Restoration” | **结构化稀疏剪枝**（针对 SR & deblur） | 针对每层 **N:M** 稀疏率自适应决定，结合 **attention** 估计层重要性；保持 **layer‑wise complexity/性能平衡**。 | 在超分辨率与去模糊任务上显著优于已有剪枝技术。 |
| **34** “Focal Sparse Convolutional Networks for 3D Object Detection” | **3D 目标检测**（稀疏点云） | 提出 **Focal Sparse Conv** 与 **Focals Conv‑F**（多模态融合），通过 **位置‑wise importance prediction** 学习稀疏度。 | 在 KITTI、nuScenes、Waymo 上刷新单模型记录，代码开源。 |

**共性**：围绕 **对齐、稀疏、无配对学习** 三大技术路线提升恢复质量，同时兼顾 **计算效率**（BRNet、Focals Conv）。  

### 5. 细粒度分割与医学影像（论文 5、7、12、21、33）

| 论文 | 任务 | 方法 | 数据/表现 |
|------|------|------|-----------|
| **5** “U‑Net with ResNet Backbone for Garment Landmarking” | 2D 服装关键点检测 | **U‑Net** + **ResNet** 作为编码器，热图回归定位边缘/角点。 | 在自建服装图像集上实现 **中等鲁棒** 的关键点定位，可用于 3D 服装重建。 |
| **7** “Instance‑Specific Feature Propagation for Referring Segmentation” | 语言指示分割（RefCOCO） | 为每实例生成 **Instance‑Specific Feature (ISF)**，通过 **Feature Propagation Module (FPM)** 进行跨实例信息交换，实现 **同步检测+分割**。 | 在 RefCOCO 系列全部数据集上超越 SOTA。 |
| **12** “TranSiam: Fusing Multimodal Visual Features Using Transformer for Medical Image Segmentation” | 多模态医学分割（BraTS） | **Dual‑path** CNN 主干 + **ICMT block**（卷积+Transformer）提取全局信息；**TMM block**（cross‑self attention）实现模态融合。 | 在 BraTS‑2019/2020 上显著提升分割准确率。 |
| **21** “Unsupervised Segmentation of Hyperspectral Remote Sensing Images with Superpixels” | 高光谱无监督分割 | 先用 **mean‑shift** 基于 **superpixel** 生成初始区域，再结合光谱信息进行 **层次聚类**；无需预设类别数。 | 在 Salinas、Pavia 系列数据上，以 **NMI、ARI、F1** 指标均优于现有方法。 |
| **33** “Differentiable Zooming for Multiple Instance Learning on Whole‑Slide Images” | 病理 WSIs 多实例学习 | **ZoomMIL** 学习 **多尺度 zoom**，在不同放大倍率间动态聚合特征；显著降低 FLOPs（最高 40×） | 在两大病理数据集上超过 SOTA MIL 方法。 |

**共性**：**跨尺度/跨模态融合** 与 **自适应特征传播** 是提升细粒度分割的核心手段；医学和遥感任务均受益于 **Transformer‑CNN 混合** 与 **无监督/少监督** 设计。  

### 6. 3D 感知、点云与建筑变化（论文 15、34、41、45）

| 论文 | 任务 | 方法 | 结果 |
|------|------|------|------|
| **15** “Urban Change Detection Using a Dual‑Task Siamese Network and Semi‑Supervised Learning” | 城市建
