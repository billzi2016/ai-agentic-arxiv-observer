# 2021-08-26 · cs.CV · Part 1/1

> 论文数：44 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑08‑26 计算机视觉（cs.CV）研究动态报告  
**共计 44 篇论文（第 1/1 部分）**  

> 本报告严格依据各篇摘要撰写，所有专有名词、模型、数据集均保留原英文形式。   
> 旨在为科研人员、产业界以及对计算机视觉感兴趣的非专业读者提供一份**高信息密度、结构清晰、可科普**的每日研究快照。

---

## Ⅰ. 本日热点研究方向概览  

| 序号 | 方向（关键词） | 涉及篇数 | 代表性工作 |
|------|----------------|----------|------------|
| 1 | **数据增强 & 少样本/弱标签学习** | 9 | ChessMix、StackMix/Blot、PoissonSeg、Drop‑DTW、UD²E‑Net、Few‑shot VRC、Web Image Context Extraction、Sketch‑Lattice、Online Self‑Acquired KD |
| 2 | **Transformer / 自注意力在视觉任务中的深化** | 8 | TPH‑YOLOv5、Shifted Chunk Transformer、Dynamic Inference Network (DIN)、Cross‑modal Contrastive for Video DA、M2N (Multi‑Modulation Network)、LocTex、Self‑Attention Exploration (Glimpse‑Attend‑Explore)、Re‑using Adversarial Discriminators |
| 3 | **跨域迁移、泛化与自监督** | 7 | Single‑Domain Generalization、Reiterative Multi‑Target Adaptation、AdaptOR、Quadratic Mutual Information Regularization、Self‑Supervised Multi‑scale Consistency、Unsupervised Domain Adaptation for Clinician Pose、Cross‑Category Video Highlight Detection |
| 4 | **3D 与几何感知** | 5 | UD²E‑Net、Robust Loss for Point Cloud Registration、ICM‑3D、Geometry‑Based Machining Feature Retrieval、Probabilistic Human Mesh Recovery |
| 5 | **多模态融合 & 视觉‑语言** | 5 | Vision‑Language Navigation Survey、Audio‑Visual Event Localization (M2N)、LocTex、Stylized Image Captioning (Parallel Data Augmentation)、Learning Cross‑modal Contrastive Features for Video DA |
| 6 | **医学图像 & 不确定性建模** | 4 | Bayesian Segmentation + Curriculum Learning、PoissonSeg、Self‑Supervised Multi‑scale Consistency、Re‑using Adversarial Discriminators for Test‑time Training |
| 7 | **特定场景/应用** | 10 | ChessMix（遥感）、TPH‑YOLOv5（无人机）、Underwater Segmentation (US‑Net)、Physical Adversarial Attacks on Aerial Detection、Saliency on Multispectral Data、Action Detection (IGMN)、Group Activity (DIN)、Handwritten Text Recognition (StackMix/Blot)、Fast Human Pose (HyperPose)、Web Image Context Extraction |

> **总体趋势**  
> 1. **高效、轻量化**（Quadratic Mutual Information、Online Self‑Acquired KD、HyperPose）正在满足边缘设备和实时系统的需求。  
> 2. **自监督/无标签学习**（PoissonSeg、AdaptOR、Drop‑DTW、LocTex 等）成为突破标注瓶颈的主要手段。  
> 3. **Transformer 与自注意力**已从纯图像分类扩展到**多尺度时空、跨模态、跨域**的复杂任务。  
> 4. **对抗鲁棒性**和**不确定性建模**被视为提升真实环境部署可靠性的关键。  

---

## Ⅱ. 代表性工作细化解读  

### 1. 数据增强 & 少样本/弱标签学习  

| 编号 | 题目 | 关键技术 | 任务/数据集 | 主要贡献 |
|------|------|----------|--------------|----------|
| **[1]** | **ChessMix:** Spatial Context Data Augmentation for Remote Sensing Semantic Segmentation | 将训练图像划分为棋盘格子，随机混合变换后的小块（mini‑patch），优先使用包含稀有类别的块 | 遥感语义分割（三大公开数据集） | 通过空间上下文混合显著提升稀少类分割效果；在数据极少情形下仍能提升网络性能。 |
| **[12]** | **StackMix and Blot Augmentations for Handwritten Text Recognition** | 两种数据增广：① StackMix — 把印刷文本叠加生成手写文本；② HandWritten Blots — 模拟划线噪声 | 手写文字识别（IAM、Bentham、Saint Gall、Peter the Great、HKR） | 在六个数据集上刷新 SOTA；增广方法同样适用于生成任务。 |
| **[15]** | **PoissonSeg: Semi‑Supervised Few‑Shot Medical Image Segmentation via Poisson Learning** | 基于 **Poisson Learning** 的图传播；**Spatial Consistency Calibration**；不将未标记样本直接进入端到端训练 | 医学少样本分割（ISIC、MRI、CT） | 通过图传播把未标记数据转化为监督信号，显著超越现有无监督方法 24%（Faust Inter）并在医学数据上实现 SOTA。 |
| **[9]** | **Few‑shot Visual Relationship Co‑localization** | 关系嵌入（subject→object 的平移向量）+ 元学习（Meta‑learning）+ 贪婪近似搜索 | 两个公共数据集 VrR‑VG、VG‑150，袋大小 2‑10 张 | 首次定义 VRC 任务，提出少样本优化框架，实现了在极少图像上定位共同关系的高精度。 |
| **[10]** | **Web Image Context Extraction with Graph Neural Networks and Sentence Embeddings on the DOM tree** | 将网页 DOM 树建模为异构图，使用 GNN 进行文本特征传播；代理任务：寻找与图像标题语义最近的文本 | 大规模网页（无专用标注） | 通过结构化的网页信息实现“仅 HTML 即可”的图像语义抽取，显著降低渲染成本。 |
| **[11]** | **SketchLattice: Latticed Representation for Sketch Manipulation** | 从像素草图抽取点并构成 *lattice* 图；使用轻量图神经网络（参数比 SOTA 少 13.5×） | 草图生成/修复、图像‑to‑草图合成 | 在保留结构信息的同时摆脱对矢量顺序的依赖，提升草图抽象建模与操作效率。 |
| **[41]** | **Drop‑DTW: Aligning Common Signal Between Sequences While Dropping Outliers** | 在标准 DTW 动态规划中加入“删除异常点”机制，保持可微分 | 视频检索、跨模态音视频对齐、步骤定位 | 解决含噪序列对齐难题，提供统一的相似度度量并在弱监督设置下实现 SOTA。 |
| **[8]** | **Unsupervised Dense Deformation Embedding Network (UD²E‑Net)** | **Extrinsic‑Intrinsic Autoencoder** + **Bounded MMD** + 参数化变形图 + **Trace‑Propagation** 算法 | 非刚性 3D 形状对应（FAUST） | 完全无标注学习高质量形变，分别在跨类（Inter）和同类（Intra）任务上超越有监督基线。 |
| **[5]** | **XCI‑Sketch: Extraction of Color Information from Images for Generation of Colored Outlines and Sketches** | 两路方法：① k‑means 颜色聚类 + 图像处理渲染彩色轮廓；② GAN 直接生成彩色草图 | 基于 Contour Drawing Dataset | 量化与定性评估表明 GAN 方案在生成自然彩色草图方面更具优势。 |

> **共性**：均在**标注稀缺**的场景下通过**生成式或图结构**手段制造额外监督，提升模型对少量真实标记的利用率。  
> **差异**：ChessMix 针对遥感**空间上下文**；StackMix/Blot 针对**文字形态**；PoissonSeg 强调 **图传播**；UD²E‑Net 关注 **3D 形变无监督**；Drop‑DTW 则把焦点放在 **序列对齐** 而非视觉。  

---

### 2. Transformer 与自注意力的多维扩展  

| 编号 | 题目 | Transformer/自注意力创新点 | 任务场景 | 实验亮点 |
|------|------|----------------------------|----------|----------|
| **[2]** | **TPH‑YOLOv5: Improved YOLOv5 Based on Transformer Prediction Head for Object Detection on Drone‑captured Scenarios** | 在 YOLOv5 基础上 **增加一个预测头** 并用 **Transformer Prediction Head (TPH)** 替换原有头；加入 **CBAM** 注意力模块 | 无人机航拍检测（VisDrone2021、DET‑test‑challenge） | AP 提升至 39.18%（比 DPNetV3 高 1.81%），整体比 YOLOv5 提升约 7%。 |
| **[7]** | **Shifted Chunk Transformer for Spatio‑Temporal Representational Learning** | **Shifted chunk** 机制：在局部 tiny‑patch 上做自注意力，再逐层扩展到全局视频；提供 **Clip Encoder** 捕获长期依赖 | 视频动作识别（Kinetics‑400/600、UCF101、HMDB51） | 在所有基准上超越前沿 ConvNet/LSTM 方法，显示纯 Transformer 可兼顾效率与精度。 |
| **[19]** | **Spatio‑Temporal Dynamic Inference Network for Group Activity Recognition** | **Dynamic Relation (DR)** 与 **Dynamic Walk (DW)** 两模块共同生成 **person‑specific交互图**；动态 walk 更新图结构 | 群体活动识别（两个流行数据集） | 同时提升精度并显著降低推理计算开销。 |
| **[24]** | **Multi‑Modulation Network (M2N) for Audio‑Visual Event Localization** | **Cross‑modal normalization** 与 **intra‑modal normalization** 对齐两模态；**多尺度提案调制** 与 **多对齐段落调制** 捕获跨段关联 | AVE 数据集 | 在监督与跨模态定位两项指标上均刷新 SOTA。 |
| **[40]** | **Learning Cross‑modal Contrastive Features for Video Domain Adaptation** | 把每个模态视作 **view**，使用 **对比学习** 同时实现 **跨模态** 与 **跨域** 对齐 | 视频动作识别域适应（UCF、HMDB、EPIC‑Kitchens） | 在保持源域性能的同时显著提升目标域准确率。 |
| **[16]** | **Glimpse‑Attend‑and‑Explore: Self‑Attention for Active Visual Exploration** | 用 **自注意力** 替代任务特定不确定性图，支持 **稠密&稀疏** 任务；加入 **对比学习** 流提高表示 | 重建、分割、分类等多任务 | 在不同任务上均表现出更少的偏置依赖，展示通用探索框架。 |
| **[35]** | **Parallel Data Augmentation for Stylized Image Captioning** | **Extract‑Retrieve‑Generate** 框架：情感信号提取 → 检索相似场景 → 情感感知生成器 | 风格化图像描述（有/无监督） | 实验显示在句子相关性和风格度上均大幅超越现有方法。 |
| **[36]** | **Re‑using Adversarial Mask Discriminators for Test‑time Training under Distribution Shifts** | 将已训练的 **GAN 判别器** 重新用于 **测试时训练**，配合 **重建代价** 形成 **因果损失** | 医学图像分割（跨域） | 简单实现，却显著提升测试时性能，并兼容常规后处理。 |

> **共性**：大多数工作**将自注意力/Transformer** 用于**跨尺度、跨模态或跨域**的特征交互，突破了传统卷积网络局部感受野的限制。  
> **亮点**：  
> - **TPH‑YOLOv5** 通过 **Transformer** 替换检测头，兼顾尺度变换和密集目标。  
> - **Shifted Chunk Transformer** 引入 **shifted chunk** 机制，解决纯 Transformer 在细粒度视频上**内存/计算**瓶颈。  
> - **DIN** 与 **M2N** 将 **动态/跨模态对比学习** 融入
