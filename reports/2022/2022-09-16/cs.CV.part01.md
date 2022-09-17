# 2022-09-16 · cs.CV · Part 1/1

> 论文数：48 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑09‑16 cs.CV 研究动态报告  

## Ⅰ 总体概览  

本日（2022‑09‑16）在 **Computer Vision（cs.CV）** 方向共收录 48 篇论文，涉及 **轻量化网络、Transformer‑驱动的视觉建模、弱监督/自监督学习、跨域/跨模态适配、对抗鲁棒性、三维感知与多模态 SLAM、以及面向实际产业的专用应用** 等六大热点。  

- **热点一：轻量化与高效推理**（约 10 篇）→ 通过自注意力池化、全维度动态卷积、通道分离聚合等手段，在保持或提升准确率的同时显著压缩显存和计算量，满足嵌入式/微控制器等资源受限场景。  
- **热点二：Transformer 深度融合**（约 12 篇）→ 将 Vision Transformer、Swin、DETR、跨模态 Transformer 等结构与传统 CNN、频域卷积或空间–时间注意力结合，形成 **混合‑Transformer** 框架，以提升表示能力并兼顾轻量化。  
- **热点三：弱监督/自监督语义分割**（约 8 篇）→ 通过 CAM 扩展‑收缩、跨模态关联学习、全局‑局部一致性（CoCoNet、TSL）等策略，显著降低标注需求，甚至在 1% 甚至更少标签的情况下接近全监督水平。  
- **热点四：跨域适配与跨模态学习**（约 6 篇）→ 采用数据混合、噪声转移、记忆一致的 BN 统计适配等新颖方式，解决 **Domain Adaptive Semantic Segmentation、医学 OCT 跨设备分割** 等实际问题。  
- **热点五：对抗训练与模型鲁棒性**（约 7 篇）→ 从离散对抗训练（DAT）到对抗噪声生成（PointCAT）再到对抗攻击与防御（StyleGAN‑Encoder Attack、Robust Ensemble Morph Detection），展示 **提升视觉模型在噪声、对抗、OOD 场景下的稳健性** 的多条技术路线。  
- **热点六：三维点云、SLAM 与多模态感知**（约 5 篇）→ 融合 LiDAR‑图像、稀疏点云、运动相机背景建模等，实现 **动态语义 SLAM、道路中心线检测、点云识别的跨模态增强**。  

以下按主题对每篇论文进行 **详细梳理**，兼顾 **技术细节、核心贡献、实验验证以及潜在应用**，并在每个主题中先给出 **整体总结**，随后逐篇指出 **差异与亮点**。  

---

## Ⅱ 轻量化与高效推理  

### 2.1 主题共性  
- **目标**：在资源受限（嵌入式、移动端、微控制器）场景下，**显著削减特征图尺寸或卷积参数**，同时 **保证或提升** 任务精度（分类/检测）。  
- **技术手段**：自注意力池化、通道分离‑聚合结构、全维度动态卷积、可调感受野、通道剪枝、频域卷积等。  
- **评价指标**：ImageNet Top‑1、COCO mAP、显存占用（×22 缩减）以及在 **等显存/等计算** 条件下的 **精度提升**（1.2%~1.43%）。  

### 2.2 代表性工作  

| 编号 | 论文 | 关键技术 | 主要贡献 & 实验表现 |
|------|------|----------|-------------------|
| **[1]** | **Self‑Attentive Pooling for Efficient Deep Learning** | Patch‑embedding + 多头自注意力 + 空间‑通道恢复 + sigmoid + exponential soft‑max | 将非局部依赖引入池化层，取代 Max/Average/Stride‑Conv；在 MobileNet‑V2 上 ImageNet Top‑1 提升 **+1.2%**；激活图首层 **22×** 内存压缩，且配合 **通道剪枝** 进一步降低显存。 |
| **[4]** | **LO‑Det: Lightweight Oriented Object Detection** | Channel Separation‑Aggregation (CSA) + Dynamic Receptive Field (DRF) + Diagonal Support Constraint Head (DSC‑Head) | 轻量化 OBB 检测；CSA 简化堆叠可分离卷积，DRF 动态调节卷积核感受野；DSC‑Head 对 OBB 形状施加对角支撑约束，提升定向框的几何准确性；在遥感数据集上 **可在嵌入式设备实时运行**。 |
| **[28]** | **Omni‑Dimensional Dynamic Convolution (ODConv)** | 多维注意力（kernel‑count / spatial‑size / in‑channel / out‑channel）并行加权 | 与传统单维动态卷积相比，跨四维度学习注意力；在 MobileNet‑V2、ResNet 系列上 ImageNet Top‑1 提升 **+3.77%~+5.71%**（轻量）且 **参数增幅极低**；单核也能匹配多核动态卷积。 |
| **[27]** | **Traffic Congestion Prediction using Deep CNN: A Color‑coding Approach** | 视频 → 图像 → YOLO‑v3 检测 → 二值化颜色编码 → 深度 CNN 分类 | 采用 **颜色编码** 将时序交通流信息压缩为单帧二值图；在 UCSD 数据集上 **98.2%** 分类准确率；展示了 **数据前处理+轻量 CNN 组合** 在特定任务中的高效性。 |
| **[5]** | **A Mosquito is Worth 16×16 Larvae** | Vision Transformer (ViT‑Base, CvT‑13) vs CNN (ResNet‑18, ConvNeXT) | 对比显示 **ConvNeXT** 在蚊子幼虫二分类上指标最高，说明在 **小样本、细粒度任务** 中传统 CNN 仍可竞争；提供了 **CNN ↔ Transformer** 互补的实验基准。 |
| **[26]** | **DPFNet: Dual‑branch Dilated Network with Phase‑aware Fourier Convolution** | FFT‑相位约束 + 多尺度空洞卷积 + 自适应特征融合 | 通过 **频域相位信息** 恢复低光纹理；在低光增强基准上 **超过多数 SOTA**；展示 **空间‑频域双分支** 在光照恢复中的有效性。 |
| **[25]** | **A Deep Moving‑camera Background Model (DeepMCBM)** | 空间变换网络 + 自动编码器（对齐后中心矩） | 端到端 **无正则化** 的移动相机背景建模；支持 **广泛相机运动**，在多场景视频上达 **SOTA** 背景分离。 |

### 2.3 亮点对比  

- **自注意力池化** 与 **全维度动态卷积** 均在 **特征图降维阶段** 引入 **非局部信息**，但前者侧重 **注意力聚合**（patch‑wise），后者在 **所有四维卷积空间** 同时学习加权，后者的通用性更强。  
- **LO‑Det** 与 **Self‑Attentive Pooling** 都关注 **显存/计算削减**，前者专注 **方向框（OBB）** 的几何约束，后者是 **通用池化层**；两者可 **组合**：使用 Self‑Pooling 进一步压缩 LO‑Det 的特征图。  
- **ODConv** 在 **单核** 场景下已能媲美多核动态卷积，提供 **更低硬件门槛**；而 **DPFNet** 通过 **频域** 设计，为 **低光增强** 提供全新思路，表明 **动态卷积** 与 **频域卷积** 可在不同任务中互补。  

---

## Ⅲ Transformer 深化与跨模态融合  

### 3.1 主题共性  
- **核心驱动**：采用 **Swin / ViT / DETR / Transformer‑Encoder‑Decoder** 等架构，结合 **多尺度、跨视图、跨模态** 机制，实现 **更强的全局建模能力**。  
- **创新点**：加入 **二次特征（Quadratic）**、**多尺度训练**、**跨模态关联学习**、**多分支查询（Curve Queries）**、**自适应 Token Pruning** 等。  
- **实验覆盖**：ImageNet、ADE20K、NuScenes、Waymo、KITTI、LiDAR 序列、道路中心线、3D 车道等。  

### 3.2 代表性工作  

| 编号 | 论文 | 核心模型 | 创新细节 | 任务/数据集 | 性能亮点 |
|------|------|----------|----------|-------------|----------|
| **[2]** | **SQ‑Swin: Pretrained Siamese Quadratic Swin for Lettuce Browning** | Siamese **Quadratic Swin** Transformer | 1）Quadratic‑feature 替代线性 2）多尺度训练 3）Siamese 结构 4）Reptile meta‑learning + ImageNet 预训练 | 包装生菜切边棕变预测（自建数据集） | 超越传统方法及其他 DL 主干；首次在农产品质量检测上使用 **Quadratic Swin**。 |
| **[6]** | **CenterLineDet: CenterLine Graph Detection for Road Lanes** | DETR‑like Transformer + Imitation Learning | 通过 **图结构输出** 直接预测车道中心线；利用 **GRU** 融合相机+LiDAR 时序特征 | NuScenes 大规模自动驾驶数据 | 端到端检测 **图拓扑**（交叉路口）表现领先；显著提升 **HD Map** 自动生成。 |
| **[8]** | **DMFormer: Closing the Gap Between CNN and Vision Transformers** | Vision‑Transformer‑style Backbone + **Dynamic Multi‑level Attention (DMA)** | 多核尺寸卷积 + **门控自适应权重** → 动态捕获多尺度模式 | ImageNet‑1K、ADE20K | 超越同等规模 ViT 与 CNN，展示 **CNN‑style 局部感受野 + Transformer 全局注意** 的互补性。 |
| **[13]** | **A Large‑scale Multiple‑objective Method for Black‑box Attack against Object Detection** | 基于 **GARSDC**（Genetic Algorithm + Random Subset + Divide‑and‑Conquer） | 多目标优化（降低 TP、提升 FP） + 梯度先验初始化 | COCO/YOLO/SSD 黑盒攻击 | mAP 降低 **12.0**，查询次数降低 **≈1000×**；展示 **进化算法 + 迁移梯度** 的强大攻击效率。 |
| **[28]** | **Omni‑Dimensional Dynamic Convolution** | **ODConv**（四维注意力） | 同时对 **kernel‑count / spatial‑size / in‑channel / out‑channel** 加权 | ImageNet、MS‑COCO | Top‑1 提升 **3.77%–5.71%**（轻量）；即使 **单核** 也能匹配多核动态卷积。 |
| **[29]** | **SeqOT: Spatial‑Temporal Transformer for Place Recognition Using Sequential LiDAR** | 多尺度 Transformer 编码 **LiDAR Range Image 序列** → 全局描述子 | 同时学习 **空间 + 时间** 信息；端到端训练 | 4 大 LiDAR 数据集（不同厂商） | 超越 SOTA LiDAR‑Place‑Recognition，且 **实时**（快于传感器帧率）。 |
| **[32]** | **CurveFormer: 3D Lane Detection by Curve Propagation** | 单阶段 Transformer + **Curve Queries** + 曲线交叉注意力 | 动态锚点集 → 迭代细化 3D 车道；配套 **Context Sampling** 捕获局部特征 | Synthetic & Real 3D 车道数据 | 略胜传统 BEV‑CNN 方法，摆脱视角变换瓶颈。 |
| **[46]** | **PPT: token‑Pruned Pose Transformer** | Transformer‑based 2D/多视角姿态估计 + **Token Pruning** | 先粗略定位人形 mask，随后只对 mask 内 token 计算自注意力；多视角 **Human Area Fusion** | COCO、MPII、Human3.6M、Ski‑Pose | 计算量大幅下降，仍保持 SOTA 精度；多视角版本创下新纪录。 |
| **[31]** | **Towards Bridging the Performance Gaps of Joint Energy‑based Models** | JEM + **Sharpness‑Aware Minimization (SAM)** + **SADA**（去除数据增广） | 改进训练技术以同步提升分类 & 生成质量；多任务评估（校准、OOD、鲁棒） | 多数据集（CIFAR‑10/100, ImageNet‑30） | 统一模型 **SOTA** 分类、生成、校准、OOD 检测与对抗鲁棒性。 |

### 3.3 亮点对比  

- **Quadratic Swin vs. 常规 Swin**：Quadratic 通过 **二次特征** 捕获更丰富的非线性交互，尤其在 **叶菜褐变** 这类细粒度图像上表现出显著优势。  
- **DETR‑style CenterLineDet** 与 **SeqOT** 都采用 **Transformer** 处理序列信息；前者输出 **图结构**（节点/边），后者输出 **全局描述子**。两者展示了 **Transformer 在不同结构化输出**（图 vs. 向量）上的灵活性。  
- **DMA (DMFormer)** 与 **ODConv** 均为 **动态注意力** 的实现方式；DMA 聚焦 **多尺度卷积核权重**，ODConv 更进一步，对 **四维卷积空间** 同时加权。ODConv 的 **参数可解释性** 更高，适配更广的网络。  
- **GARSDC** 在 **黑盒攻击** 场景下的 **多目标优化** 与 **进化搜索** 形成新范式，提醒防御侧在 **多目标评估**（TP 降低 + FP 增加）时需要更广的视角。  

---

## Ⅳ 弱监督 / 自监督 语义分割与关联学习  

### 4.1 主题共性  
- **核心难点**：仅有 **图像级标签** 或 **极少点标签** 时，如何生成高质量的 **伪标注 / CAM**，并让模型在 **细粒度定位** 与 **全局一致性** 之间取得平衡。  
- **主要思路**：  
  1. **CAM 扩展‑收缩**（基于可变形卷积 offset 学习）  
  2. **跨模态关联**（图像 ↔ 点云）  
  3. **全局一致性正则
