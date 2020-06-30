# 2020-06-29 · cs.CV · Part 1/1

> 论文数：30 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2020‑06‑29 计算机视觉（cs.CV）研究动态报告  
**来源：arXiv（共30篇）**  

---

## 1. 当日热点方向概览  

| 热点方向 | 参与论文（编号） | 关注的核心问题 | 代表性技术/数据 |
|----------|----------------|----------------|----------------|
| **轻量化/实时嵌入式视觉** | 1、9 | 实时在人机交互、自动驾驶等低功耗平台上运行 | **EmotionNet Nano**、**MoNet3D**、ARM 嵌入式处理器、KITTI |
| **少样本 / Few‑Shot 学习** | 5、28 | 训练样本极少的分类或分割任务的特征通用性 | **Composite Rotation** 辅助任务、元学习‑Meta‑学习框架 |
| **自监督 / 多模态自监督** | 21、11 | 仅依赖未标注视频/RGB数据学习通用表征 | **Self‑Supervised MultiModal Versatile Networks**、**Artificial Modalities**（rank‑pooling、optical flow） |
| **模型压缩与张量分解** | 6、23 | 大模型的存储/计算开销 vs. 精度的权衡 | **Hybrid Tensor Decomposition**（TT + HT），**Layer‑Wise Differentiated Network Architecture (LW‑DNA)** |
| **跨域/迁移学习（尤其医药/遥感）** | 2、7、24、30 | 目标域数据稀缺或分布不匹配 | **Active Ensemble Deep Learning (AEDL)**、**Adversarial Multi‑Source Transfer**, **Asymmetric Metric Learning**, **DDSTN**（LUPI + MMD） |
| **可解释/解释性卷积** | 8、14、15、16 | 让“黑箱”模型的决策过程可视化或量化 | **3TConv**、**Patch‑SVDD**、**Level Set Stereo**、**Iris Degrees of Freedom** |
| **特殊成像任务（水下、PolSAR、医学影像、文档）** | 3、4、10、13、18、19、20、25、26、27 | 处理独特的物理成像约束或缺乏标注的场景 | **OUC** 数据集、**GraftNet**、**Intrinsic Autoencoders**、**K‑means** 文档伪造检测、**Dynamic Spatio‑Temporal Relations**, **Surgical Activity Recognition**, **ULCM**, **Construction Material Recognition**, **Vehicle Attribute Recognition**, **Unsupervised Landmark Learning** |
| **鲁棒性 / OOD 泛化** | 22、17 | 在真实分布漂移或合成纹理生成上提升性能 | **Real‑World Distribution Shift Datasets**、**GramGAN** |
| **综述/数据资源** | 12、29 | 把已有技术与资源进行系统梳理 | **Visual Kinship Survey**、**MIDL 2020** 论文集 |

> **非专业解释**：  
> - *轻量化*指把模型压得更小、算力更低，使得它们可以在手机、车载电脑这类“瘦肉体”上跑得流畅。  
> - *少样本学习*是指只给模型几张（甚至一张）标记图片，就要求它在新类别上也能辨认。  
> - *自监督*让模型自己制造“谜题”，比如预测图像被旋转了多少度，从而学到有用特征。  
> - *跨域迁移*相当于把在 A 地学到的经验迁移到 B 地，即使两地数据差别很大。  

---

## 2. 代表性工作细分  

### 2.1 轻量化与实时视觉  
- **[1] EmotionNet Nano**  
  - **目标**：在低功耗 ARM 嵌入式处理器上实现 **实时**（>25 FPS at 15 W，>70 FPS at 30 W）的人脸表情识别。  
  - **方法**：采用 **human‑machine collaborative design**，即人类经验指导网络宏观结构，机器自动搜索细节参数，得到两种架构（在参数量上比 SOTA 减少 23 倍，精度保持或提升）。  
  - **实验**：在 **CK+** 基准上达到与当时最先进模型相当的准确率，同时实现 **1.7 images / sec / W** 的能效。  

- **[9] MoNet3D**  
  - **任务**：单目图像的 **3D 目标定位**（预测每个目标的空间坐标并画出 3D 框）。  
  - **创新**：在网络中显式建模 **相邻目标几何相关性** 作为先验，使深度网络在学习时能够利用空间约束。  
  - **结果**：在 **KITTI** 上深度（z）预测精度 96.25 %，水平坐标 94.74 %，且 **27.85 FPS**，适用于车载 ADAS。  

*趋势*：两篇工作均围绕 **“边缘端部署”**，强调 **模型压缩 + 先验约束** 的组合，以实现 **低延迟、高能效**。  

### 2.2 少样本学习与元学习  
- **[5] Composite Rotation Auxiliary Task**  
  - **核心**：在主分类任务之外，引入 **内外两层旋转**（patch‑level + whole‑image）产生 16 类自监督标签。网络需同时预测这两类旋转，从而学习 **更通用、判别性强的特征**。  
  - **实验**：在多套 **few‑shot** 基准（mini‑ImageNet、tiered‑ImageNet 等）上超越已有方法。  

- **[28] Few‑Shot Microscopy Cell Segmentation**  
  - **任务**：显微镜细胞分割，在目标领域仅有 1‑10 张带标签的图像。  
  - **方法**：将 **元学习** 与 **三重损失**（分割、跨域任务、特征不变性）相结合，利用多个公开细胞数据集作为 **source domains**，在目标域进行快速微调。  
  - **结果**：在 5 个公开数据库上实现 1‑shot至10‑shot均显著提升，证明少标注医学图像也能通过元学习受益。  

*趋势*：**自监督辅助任务** 与 **跨域元学习** 成为提升少样本表现的重要手段，尤其在医学/生物图像这类标注成本极高的领域。  

### 2.3 自监督多模态学习  
- **[21] Self‑Supervised MultiModal Versatile Networks**  
  - **思路**：利用 **视频** 天然携带的 **视觉、音频、文字** 三种信号，构造 **跨模态对齐** 的自监督任务。提出 **Versatile Network** 能同时接受单一或多模态输入，并通过 **deflation** 机制在不需要视频帧的情况下直接作用于单张图片或音频。  
  - **结果**：在 **UCF101、HMDB51、Kinetics600、AudioSet、ESC‑50** 等多项基准上刷新自监督记录，显示单一模型可兼容多任务。  

- **[11] Creating Artificial Modalities for RGB Liveness**  
  - **目标**：在只能获取 **RGB** 视频的场景下，实现 **人脸活体检测**（防止欺骗）。  
  - **技术**：从原始序列生成 **rank‑pooling**（捕捉时序动态）和 **optical flow**（运动信息）两种 **人工模态**，并在端到端网络中联合学习。实验表明此种“降维”特征更少受身份信息干扰，对 **未见攻击** 与 **未见种族** 均表现出更好鲁棒性（在 **CASIA‑SURF CeFA** 上创下 SOTA）。  

*趋势*：**利用无标签视频的内在多模态信息**（时序、声纹、文字）是提升模型通用性的热点，且 **人工模态**（如光流、rank‑pooling）能够在硬件受限的场景下弥补原始 RGB 的信息缺失。  

### 2.4 模型压缩与结构异质性  
- **[6] Hybrid Tensor Decomposition**  
  - **背景**：张量分解（TT、TR）是压缩 CNN 参数的常用手段。  
  - **贡献**：引入 **Hierarchical Tucker (HT)**，系统评估 **HT** 与 **TT** 在 **全连接层** 与 **卷积层** 上的压缩效果，发现 **HT 更适合权重矩阵**，而 **TT 更适合卷积核**。基于此提出 **混合策略**：卷积层使用 TT，FC 层使用 HT，显著提升压缩后模型的精度。  

- **[23] The Heterogeneity Hypothesis (LW‑DNA)**  
  - **核心思想**：不同网络层对 **通道数** 的需求并不一致，统一的宽度配置是次优的。通过 **缩小已有宽层网络**（不增加训练成本）来寻找 **层级差异化通道配置**（LW‑DNA），在 **图像分类、视觉跟踪、图像恢复** 等任务中均超过原始基线。  

*趋势*：从 **单一压缩方式** 向 **层级化、任务感知的混合压缩** 迁移，且 **通道异质性** 被证实能在不增加计算预算的前提下提升性能。  

### 2.5 跨域/迁移学习（医疗、遥感等）  
- **[2] Active Ensemble Deep Learning (AEDL) for PolSAR**  
  - **难点**：PolSAR 图像标注成本极高，训练样本极少。  
  - **方法**：利用 **模型快照（snapshots）** 形成 **committee**，在 **主动学习** 框架下评估未标记样本的信息量。实验在 **Flevoland** 数据集上，仅使用 **86 %**（相较于 **breaking ties**）或 **55 %**（相较于 **random selection**）的标注即可达到相同精度。  

- **[7] Adversarial Multi‑Source Transfer for Glucose Prediction**  
  - **场景**：糖尿病患者血糖预测受限于每个机构/患者的数据量。  
  - **方案**：构建 **对抗性多源特征对齐** 网络，使来自不同数据源的特征分布统一。使用 **全卷积网络（FCN）** 进行时序血糖预测。实验在 **3 份互异血糖数据** 上证明对抗学习提升 **统计与临床** 预测精度，尤其在 **跨数据集** 和 **极少样本** 情况下效果显著。  

- **[24] Asymmetric Metric Learning**  
  - **任务**：实例级 **图像检索**，数据库使用 **teacher**（大模型），查询使用 **student**（小模型）。  
  - **创新**：在训练时直接对 **不对称表示**（teacher‑student）进行度量学习，使用 **回归损失** 即可得到超越对称测试的效果，student 有时还能 **超越 teacher**。  

- **[30] DDSTN (Doubly Supervised Transfer Network)**  
  - **问题**：乳腺超声 CAD 中 **EUS（弹性成像）** 与 **BUS（常规 B‑mode）** 采集量不平衡，导致传统迁移学习难以利用少量的 EUS 数据。  
  - **技术**：结合 **Learning Using Privileged Information (LUPI)** 与 **Maximum Mean Discrepancy (MMD)**，在 **双监督**（标签+特权信息）下进行跨模态迁移，提升在 BUS 主导的目标任务上的准确率，超过所有已比较的 SOTA 方法。  

*趋势*：**主动学习 + 多模型委员会**、**对抗特征对齐**、以及 **特权信息 (LUPI)** 成为 **小样本跨域** 场景的主流解决方案。  

### 2.6 可解释/可视化模型  
- **[8] 3TConv (Temporal‑Factorized 3D Conv)**  
  - **概念**：将 3D 卷积拆解为 **2D 空间卷积 + 时间变换参数**，得到稀疏的时序滤波器。变换参数可直接解释为“帧间运动”，并可与现有 2D 可视化工具（Grad‑CAM、特征图）结合使用。实验表明 **预训练的 2D Conv** 权重可迁移至 3TConv，保持或提升性能。  

- **[14] Patch‑SVDD**  
  - **任务**：图像异常检测与像素级分割（工业缺陷）。  
  - **方法**：从 **SVDD**（支持向量数据描述）出发，引入 **patch‑level** 表征并使用 **自监督** 学习得到更精细的异常定位。对 **MVTec AD** 数据集的 AUROC 提升 **9.8 %**（检测）和 **7.0 %**（分割）。  

- **[15] Level Set Stereo**  
  - **核心**：在立体视觉中加入 **遮挡约束**：遮挡的空间宽度必须等于视差跳跃幅度。通过 **能量函数 + level‑set 优化**，显著提升遮挡边界定位精度。  

- **[16] Iris Degrees of Freedom**  
  - **贡献**：通过 **像素‑级直接比较**，发现人类虹膜的 **固有自由度** 至少为 **536**（高于 Daugman 的 244），并提供不同分辨率下自由度随图像质量下降的平滑曲线。  

*趋势*：**将模型内部的时空或几何约束显式化**（3TConv、Level Set）以及 **基于统计描述的异常检测**（Patch‑SVDD）正逐步提升深度网络的可解释性，帮助工业与安全等高风险领域的审计。  

### 2.7 特殊成像与应用场景  
| 编号 | 场景 | 关键贡献/数据集 |
|------|------|----------------|
| **[3]** | 水下图像增强 & 目标检测 | 提供 **OUC** 数据集（bounding box + 高质量参考图），用于系统评估 **增强 → 检测** 的因果关系。 |
| **[4]** | 电梯乘客流异常行为捕获 | 融合 **instance segmentation、GraftNet（细粒度属性识别）** 与 **层次聚类**，实现对 **电梯内部异常活动** 的自动报告。 |
| **[10]** | 神经渲染与内在图像分解 | 采用 **Unpaired** 训练：小规模 3D 模型 + 大规模未配对真实图像，实现 **真实感渲染** 与 **intrinsic decomposition**（形状/外观）双向学习。 |
| **[13]** | 超光谱文档伪造检测 | 用 **K‑means** 对 **光谱特征** 进行聚类，实现墨水成分的自动区分，辅助法医鉴定。 |
| **[18]** | 人体活动识别（时空关系） | 构建 **spatio‑temporal graph** 表征单一动作，利用 **离
