# 2021-08-20 · cs.CV · Part 1/1

> 论文数：48 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑08‑20 计算机视觉（cs.CV）每日研究动态报告**  
（共 48 篇论文，约 13 000 字节，全文基于摘要，未加入任何推断）

---

## Ⅰ. 当日热点方向概览  

| 方向 | 论文数量 | 关键关键词 | 代表性创新 |
|------|----------|------------|------------|
| 多模态生成 / 视觉‑语言 | 5 | Conditional Image Generation, Vision‑Language Navigation, Image Captioning, Dual‑Projection GAN, CIGLI | 引入**语言‑图像联合条件**（CIGLI），提出**双投影对抗学习**（P2GAN），构建大规模**室内导航预训练集**（BnB） |
| 少样本 / Few‑Shot 学习 | 4 | 活动识别、Few‑Shot 检测、变分推断、Householder Flow、DeFRCN | 将**变分推断 + Householder Flow**用于活动识别（HF‑AR），通过**梯度解耦层 + 原型校准块**提升少样本目标检测（DeFRCN） |
| 域通用 / 适应 / 持续学习 | 6 | Domain Generalization, Geometry‑aware Self‑Training, Multi‑Source Adaptation, Continual Localization | **判别式特征 + 子域对齐**（DDIAN），**几何感知自训练**（GAST），**覆盖率采样缓冲**（Buff‑CS）用于视觉定位 |
| 弱监督 / 半监督学习 | 5 | Consistency Loss, Pixel‑Contrastive, Adversarial Patch, Patch2CAD, Region‑level Active Learning | **自适应混合一致性损失**（ABCL）解决医学类不平衡，**像素对比一致**（PC2Seg）兼顾标签一致与特征对比，**两轮像素遮罩**（PatchCleanser）实现可证鲁棒防御 |
| 3D 形状、姿态与虚拟标记 | 6 | Deep Virtual Markers, Spatiotemporal Texture, Indoor Scene GAN, Patch2CAD, Dual‑Neighborhood Fusion | **虚拟标记**利用稀疏卷积实现高密度点标注，**单摄像头时空纹理**通过 MRF 优化填补不可视区域，**双视角特征融合**（DNDFN）提升非理想点云分类 |
| 视频/动作识别、时空记忆 | 5 | Spatial‑Temporal Memory, MM‑ViT, MG‑GAN, Trans4Trans, STMN | **双头 Transformer**（MM‑ViT）在压缩域直接利用 I‑frame、残差、MV、音频，**空间‑时间记忆网络**（STMN）显式存储干扰特征 |
| 对抗攻击与防御 | 4 | AdvDrop, PatchCleanser, Adversarial Graphics, ReGenMorph | **信息丢弃式攻击**（AdvDrop）从根本上削弱对手信息，**像素级遮罩防御**（PatchCleanser）实现可证鲁棒性 |
| 医疗影像与生物特征 | 3 | 半监督医学分类, ViT vs CNN, Contactless Fingerprint | **自适应混合一致性损失**（ABCL）提升不平衡医学分类，**ViT 预训练自监督**在医学影像上超过 CNN，**基于 Siamese CNN 的非接触指纹**实现实时部署 |
| 图像增强、去雨、去模糊等低层任务 | 4 | Underwater Enhancement, Deraining, Defocus Deblurring, PowerLinear | **分析‑合成网络**（ANA‑SYN）结合物理先验与数据分布，**结构保留去雨网络**（SPDNet）引入残差通道先验，**核共享平行空洞卷积**（KPAC）实现高效去散焦，**PowerLinear 激活**在首层提升特征表征 |
| 其它应用与交叉技术 | 7 | Face Morphing, Specularity Prediction, Knowledge‑Modality Pre‑training, Contactless Fingerprint, etc. | **ReGenMorph** 用 GAN 重生成实现更自然的人脸融合，**JOLIMAS 扩展** 支持任意曲面高光预测，**K3M** 将知识图谱引入电商多模态预训练 |

> **总体趋势**：2021 年 8 月份的 CV 研究继续向 **多模态交叉**、**少样本/弱监督学习**、**域通用化** 以及 **对抗鲁棒性** 深入。模型层面出现 **变分推断 + Flow**、**双投影对抗**、**Transformer 多模态融合** 等新颖架构；数据层面则出现 **大规模跨域预训练集**（BnB、Indoor Scene GAN）和 **新型合成数据生成**（水下先验、雨滴残差通道）等推进实验再现性的努力。

---

## Ⅱ. 代表性工作详细拆解  

下面按照 **热点方向** 逐一列出每篇论文的核心贡献、技术要点、使用数据集/实验场景以及创新亮点。每篇均保持摘要原有信息，无额外推断。

### 1. 多模态生成与视觉‑语言理解  

| 编号 | 题目 | 核心贡献 | 方法关键点 | 任务/数据集 |
|------|------|----------|-----------|-------------|
| **[1]** | **CIGLI: Conditional Image Generation from Language & Image** | 提出**CIGLI**任务：在给定文字描述 + 一张图像提示的情况下生成新图像。 | - 新建 **语言‑图像融合模型**；<br>- 设计专用数据集，使文字描述需要两幅图像信息才能完成；<br>- 超越两个基准的定量（自动）与定性（人工）评估。 | 代码/数据开源；实验在自建 CIGLI 数据集上。 |
| **[10]** | **Dual Projection Generative Adversarial Networks for Conditional Image Generation** | 解析 **data‑matching** vs **label‑matching** 两种判别器条件方式的权衡，提出 **P2GAN** 同时学习两者。 | - 通过 **双投影** 让判别器在 $P(\text{image}|\text{class})$ 与 $P(\text{class}|\text{image})$ 之间取得平衡；<br>- 在 Mixture‑of‑Gaussian 合成数据以及 CIFAR‑100、ImageNet、VGGFace2 等真实数据上验证。 |
| **[21]** | **Airbert: In-domain Pretraining for Vision-and-Language Navigation** | 构建大规模 **BnB** 数据（租房列表图像‑字幕对 + 自动生成的路径‑指令对），并加入 **shuffling loss** 学习时序顺序。 | - 先在 BnB 上预训练 **Airbert**；<br>- 在 R2R 与 REVERIE 基准上实现新 SOTA；<br>- 同时在 **few‑shot VLN** 场景下显著提升。 |
| **[27]** | **Group-based Distinctive Image Captioning with Memory Attention** | 首次在 **同组图像** 之间进行对比，提升描述的独特性。 | - **Group‑based Memory Attention (GMA)** 存储跨图像组的低相似度对象特征；<br>- 通过 **DistWordRate** 评价指标量化独特词率。 | 在 COCO 与 Flickr30k 上提升 BLEU/CIDEr 同时提升 DistWordRate。 |
| **[30]** | **Self-Rule to Multi-Adapt: Generalized Multi-source Feature Learning Using Unsupervised Domain Adaptation for Colorectal Cancer Tissue Detection** | 将 **自监督学习** 与 **多源域适应** 结合，摆脱对全标注源数据的依赖。 | - **Intra‑domain / cross‑domain self‑supervision**；<br>- 支持 **多源** 学习框架；<br>- 在公开结直肠组织图库以及内部临床队列上超过所有基线。 |

#### 小结  
- **任务创新**：CIGLI 扩展了文本‑图像生成的方向，从“文字→图像”到“文字+图像→图像”。  
- **模型创新**：P2GAN 的“双投影”理念在判别器层面兼顾 **data‑matching** 与 **label‑matching**，为后续条件 GAN 设计提供新思路。  
- **数据创新**：BnB、CIGLI、Group‑Caption 数据集均强调 **跨模态、跨图像组** 的多源信息，说明社区正向 **大规模、结构化的跨模态预训练** 迁移。  

---

### 2. 少样本 / Few‑Shot 学习  

| 编号 | 题目 | 核心贡献 | 方法关键点 | 任务/数据集 |
|------|------|----------|-----------|-------------|
| **[4]** | **Few Shot Activity Recognition Using Variational Inference** | 首次把 **变分推断 + Householder Flow** 引入 **few‑shot 行动识别**，实现 **full‑rank 协方差** 表示。 | - 基础网络 ResNet‑152 + LSTM 编码；<br>- **Adapter** 使用 **Householder 变换** 产生灵活后验；<br>- 在 UCF‑101、HMDB‑51、Something‑Something‑V2 上 1‑shot/5‑shot 超越 SOTA。 |
| **[11]** | **DeFRCN: Decoupled Faster R-CNN for Few-Shot Object Detection** | 从 **多阶段**（RPN vs RCNN）与 **多任务**（分类 vs 回归）两方面解耦 Faster‑RCNN，提出 **Gradient Decoupled Layer** 与 **Prototypical Calibration Block**。 | - **Gradient Decoupled Layer** 重新定义前向 / 反向传播路径，实现层间梯度解耦；<br>- **Prototypical Calibration** 通过离线原型计算对分类分数进行校准。 | 在 COCO‑FS、PASCAL‑VOC‑FS 等少样本检测基准上刷新 SOTA。 |
| **[14]** | **Pixel Contrastive-Consistent Semi-Supervised Semantic Segmentation** | 将 **像素‑L2 一致性** 与 **像素对比学习** 同时引入，兼顾 **标签空间一致** 与 **特征空间对比**。 | - 采用 **DeepLab‑v3+** 作为主干；<br>- 负采样技巧（hard‑negative、random‑negative）降低计算和噪声； | 在 VOC、Cityscapes、COCO‑Stuff 半监督设置中取得 SOTA。 |
| **[31]** | **Boosting of Head Pose Estimation by Knowledge Distillation** | 通过 **两阶段 KD**（先构建卷积集合，再蒸馏到单头网络），学生网络 **超过老师**，首次出现 **响应式 KD 能提升回归任务**。 | - 基础网络含 **4 个回归‑via‑classification** 头；<br>- 构建 **卷积集合**（不同人脸框偏移）；<br>- 用 **响应式 KD** 把集合知识迁移到单一 **RvC** 头。 | 在 AFLW2000、300W‑LP、BIWI 上均创纪录。 |
| **[33]** | **Towards Photorealistic Colorization by Imagination** | 引入 **想象模块** 先生成 **多样化彩色草图**，再在 **颜色化模块** 中利用想象结果，实现更真实的图像上色。 | - 想象模块基于 **条件图像合成网络**（如 semantic image synthesis）；<br>- 颜色化阶段采用 **对齐感知的注意力** 融合想象特征。 | 在 ImageNet、COCO‑Colorization 等公开上色基准上超越已有方法。 |

#### 小结  
- **变分流 + Householder** 为少样本 **高阶后验建模** 提供了可解释且高效的实现路径。  
- **解耦机制**（GD‑Layer、Prototypical Calibration）显示出在 **多阶段/多任务** 结构中，**梯度与目标的解耦** 能显著提升极端数据稀缺情形下的检测性能。  
- **知识蒸馏** 在回归任务（头部姿态）中也能实现 **学生>老师** 的逆向提升，开启了 KD 在 **姿态/关键点回归** 的新方向。

---

### 3. 域通用、适应与持续学习  

| 编号 | 题目 | 核心贡献 | 方法关键点 | 实验/数据 |
|------|------|----------|-----------|----------|
| **[5]** | **Discriminative Domain‑Invariant Adversarial Network for Deep Domain Generalization** | 通过 **判别特征模块** 与 **全局/子域对齐** 双重机制，使特征既 **判别** 又 **域不变**。 | - **全局域对齐**（全局特征分布）+ **子域局部对齐**（细粒度类簇）;<br>- **判别特征模块** 强化类间分离。 | 在 PACS、VLCS、Office‑Home 等 DG 基准上优于 SOTA。 |
| **[28]** | **Geometry‑Aware Self‑Training for Unsupervised Domain Adaptation on Object Point Clouds** | 为点云分类提出 **几何感知自训练**（GAST），利用 **线性 MixUp + 旋转标签** 与 **曲率感知失真定位** 两个自监督任务。 | - MixUp 产生跨域点云混合样本并生成 **自监督旋转标签**；<br>- 曲率感知实现 **局部形状归一化**。 | 在 PointDA‑10 上显著提升，超越现有 UDA 方法。 |
| **[23]** | **Continual Learning for Image‑Based Camera Localization** | 首次把 **视觉定位** 放入 **持续学习** 框架，提出 **覆盖率采样缓冲 (Buff‑CS)**。 | - 基于 **图像回放** 的缓冲区；<br>- **Coverage Score** 评估每张图像的空间覆盖，动态更新缓冲。 | 在 7Scenes、12Scenes、19Scenes 上降低灾难性遗忘。 |
| **[40]** | **Discriminative Region‑based Multi‑Label Zero‑Shot Learning** | 通过 **双层注意力 (BiAM)** 保持 **区域级特征分辨率**，并在 **类语义映射** 前保持 **特征去耦**。 | - 先 **BiAM** 融合局部与全局上下文；<br>- 仅在 **类预测后** 做空间池化，避免特征混叠。 | 在 NUS‑WIDE、OpenImages ZSL 基准上分别提升 6.9% 与 4.2% mAP。 |
| **[34]** | **Exploring Data Aggregation and Transformations to Generalize across Visual Domains** | 提出 **特征
