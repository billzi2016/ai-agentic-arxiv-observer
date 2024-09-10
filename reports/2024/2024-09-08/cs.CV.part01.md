# 2024-09-08 · cs.CV · Part 1/1

> 论文数：33 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑09‑08 cs.CV 当日研究动态报告  

**总览**  
本日共收录 33 篇计算机视觉（Computer Vision）论文，涵盖 **自监督/无监督特征学习、跨模态感知融合、医学影像诊断、数据集与基准、模型效率与轻量化、对抗安全与隐私、三维重建与几何压缩、以及公平性/可解释性** 等多个热点方向。以下报告按主题对工作进行归类、比较，提炼核心贡献、方法亮点以及可能的研究趋势，力求让非专业读者也能把握每项技术的意义。

---

## 1. 热点方向概览  

| 方向 | 涉及论文（序号） | 主要技术关键词 |
|------|------------------|----------------|
| **自监督/无监督特征学习** | 1、4、14、15、19、26 | Predictive Coding、3D Gaussian Splatting、Multilevel Correlation Balanced Optimization、Sight View Constraint、Variational Distribution Mapping、Continual Neural Graphics Primitives |
| **跨模态感知与融合** | 4、8、9、11、12、18、31 | Transformer、Radar‑Camera Fusion、V2X 多模态、Conditional Adaptation、Multimodal PCL检测、Listening‑Head Modeling、Mamba‑Enhanced Alignment |
| **医学影像诊断与分割** | 2、6、13、20、28、29 | Active Learning‑to‑Rank、Fairness‑Driven Alignment、Self‑Cleansing Segmentation、Progressive Mean Teacher、Deformable‑DETR for Lung Nodule、数据增广比较 |
| **数据集、基准与工具** | 9、21、24、30 | Multi‑V2X、PdfTable、Smooth‑TPS3D、SynoClip |
| **模型效率、轻量化与新算子** | 7、15、26、27 | 并行膜电位估计、Sight View Constraint、参数复用的哈希编码、概念漂移驱动的农业平台 |
| **对抗安全、隐私与可解释性** | 5、10、16、25、32 | Neuron‑Attribution Steganography、2D‑Signature Anomaly Detection、Attention‑Pattern Probe (PIP)、Foundation‑Model OOD 合成、Alignment‑Importance Heatmaps |
| **三维重建、几何压缩与生成** | 19、23、26、33 | VDM+SDS、Temporal Mesh Compression (Ultron)、Continual NGP、Image‑Conditioned CAD Generation |
| **其他应用** | 17、18、22、31 | 痛感评估、Listening‑Head生成、UAV 单目深度标定、情感识别（ERC） |

> **趋势提示**：  
> 1. **自监督 + 多模态** 正在成为提升 3D/2D 表征的主流思路（如 GS‑PT、GS‑PT 融合 2D‑3D 对比，GS‑PT 采用 3DGS 生成多视图图像）。  
> 2. **公平性与可解释性** 的需求日益突显，尤其在皮肤病诊断（PatchAlign）和人类感知解释（Alignment‑Importance Heatmaps）上。  
> 3. **大模型与生成式基础模型** 被用于数据增强和 OOD 检测（SyncOOD），标志着“生成‑检验”闭环的形成。  
> 4. **时域/空间压缩**（Ultron、CD‑NGP）对动态 3D 场景的存储与实时渲染提出了更高要求，哈希编码与时序对应成为关键技术。  

---

## 2. 代表性工作深度解析  

### 2.1 自监督 / 无监督特征学习  

| 序号 | 题目 | 核心贡献 | 方法要点 | 实验与效果 |
|------|------|----------|----------|------------|
| **1** | **Fast Deep Predictive Coding Networks for Videos Feature Extraction without Labels** | 将 **深度预测编码网络（DPCN）** 的推断速度提升 10 倍以上，同时实现更高稀疏性和特征聚类准确率。 | - 引入 **自适应动态规划 + 主极小化（MM）框架** 来快速求解内部状态/因子。<br>- 采用 **FISTA** 进行稀疏化，但在此基础上改进收敛速度。 | 在 **CIFAR‑10、Super Mario Bros 视频、COIL‑100** 上的学习率、稀疏比例和聚类准确率均优于前代 DPCN。 |
| **4** | **GS‑PT: Exploiting 3D Gaussian Splatting for Comprehensive Point Cloud Understanding via Self‑supervised Learning** | 首次把 **3D Gaussian Splatting (3DGS)** 融入点云自监督学习，实现 **三模态（点云、深度图、渲染图）对比学习**。 | - 主干使用 **Transformer** 进行掩码点云重建。<br>- 3DGS 根据多视角渲染图生成增强的点云分布并产生新视图图像。<br>- 融合 **深度图特征** 参与对比任务。 | 在 **3D 对象分类、真实场景分类、少样本学习、分割** 等下游任务上均超越现有自监督基线。 |
| **14** | **Unsupervised Multimodal 3D Medical Image Registration with Multilevel Correlation Balanced Optimization** | 通过 **多层金字塔融合** 与 **相关平衡优化**，在无标注情况下实现多模态医学图像配准。 | - 使用 **Modality‑Independent Neighborhood Descriptor** 提取特征并映射至统一特征空间。<br>- 多尺度 **稠密相关分析 + 权重平衡耦合凸优化**。<br>- 最大融合多尺度位移场完成配准。 | 在 **Learn2Reg 2024** 两项任务中均获得 **验证集第二名**。 |
| **15** | **Sight View Constraint for Robust Point Cloud Registration** | 提出 **Sight View Constraint (SVC)**，一种判别错误变换的通用约束，用于提升 **部分‑到‑部分点云配准** 的鲁棒性。 | - 通过生成“视野”图像衡量候选变换是否能产生合理的可视区域。<br>- 将该约束嵌入现有配准流水线（如 RANSAC、Deep Global Registration）。 | 在 **3DLoMatch** 数据集上召回率从 78% 提升至 82%，刷新该任务 SOTA。 |
| **19** | **DreamMapping: High‑Fidelity Text‑to‑3D Generation via Variational Distribution Mapping** | 对 **Score Distillation Sampling (SDS)** 进行理论剖析，提出 **Variational Distribution Mapping (VDM)** 与 **Distribution Coefficient Annealing (DCA)**，显著提升文字到 3D 的质量与效率。 | - 将渲染图视为 **diffusion** 生成的退化实例，直接学习 **变分分布**，省去 U‑Net 的 Jacobian 计算。<br>- 使用 **Gaussian Splatting** 作为 3D 表示。 | 实验显示在视觉保真度和渲染时间上均优于传统 SDS，生成的 3D 资产更具细节。 |
| **26** | **CD‑NGP: A Fast Scalable Continual Representation for Dynamic Scenes** | 为 **动态场景新视图合成（NVS）** 提供 **持续学习** 框架，显著降低显存需求（< 14 GB）并实现 **0.4 MB/frame** 流式带宽。 | - 结合 **空间 + 时间哈希编码**，实现特征的紧凑复用。<br>- 参数 **复用 + 逐帧增量学习**，避免特征冲突。<br>- 同时提供 **长时序 (>1200帧)** 视频数据集。 | 在公开动态 NVS 基准及自建长视频上，重建质量和训练效率均领先于离线/在线基线。 |

**小结**：本方向的共同趋势是 **利用更丰富的跨模态/跨视角信息**（3DGS、渲染图、深度图）以及 **更高效的优化/递归结构**（MM、哈希编码、SVC）来克服数据稀缺或配准困难，实现 **更快、更稀疏、更鲁棒** 的特征学习。

---

### 2.2 跨模态感知与融合  

| 序号 | 题目 | 目标场景 | 创新点 |
|------|------|----------|--------|
| **4** (同上) | **GS‑PT** | 点云感知 + 2D 图像对比 | 3DGS 为点云生成多视角渲染图，支持跨模态对比。 |
| **8** | **RCBEVDet++: Toward High‑accuracy Radar‑Camera Fusion 3D Perception Network** | 自动驾驶 3D 检测、分割、追踪 | - **RadarBEVNet** 将稀疏雷达点映射为密集 BEV；<br>- **Cross‑Attention Multi‑layer Fusion (CAMF)** 使用 **可变形注意力** 对齐雷达/摄像机特征；<br>- **Sparse Fusion** 与 **query‑based 多视角相机** 兼容。 |
| **9** | **Multi‑V2X: A Large Scale Multi‑modal Multi‑penetration‑rate Dataset for Cooperative Perception** | V2X（车‑车/车‑路）协同感知 | - 同时提供 **RGB、LiDAR、标注 3D 框**；<br>- 可调 **CAV 渗透率**（最高 86.21%）以模拟不同市场渗透情形；<br>- 基准覆盖 **3D 检测**、**多目标追踪** 等任务。 |
| **11** | **Visual Grounding with Multi‑modal Conditional Adaptation** | 语言指引的视觉定位 | 引入 **Multi‑modal Conditional Adaptation (MMCA)**：使用跨模态嵌入生成权重系数，对视觉编码器进行 **动态权重重排**，实现对同一图像不同描述的区分。 |
| **12** | **Towards Patronizing and Condescending Language in Chinese Videos: A Multimodal Dataset and Detector** | 中文视频微侵害言论检测 | 构建 **PCLMM**（715 条 B 站视频）并提出 **MultiPCL** 检测器，结合 **面部表情检测模块**，展示多模态互补提升。 |
| **18** | **Leveraging WaveNet for Dynamic Listening Head Modeling from Speech** | 人机交互中“倾听者”面部表情生成 | 使用 **WaveNet + LSTM** 的 **序列‑到‑序列** 架构，从说话者语音生成 **听者头部视频**，保持身份与情感一致性。 |
| **31** | **Mamba‑Enhanced Text‑Audio‑Video Alignment Network for Emotion Recognition in Conversations** | 多轮对话情感识别（ERC） | - 采用 **Mamba（长序列状态空间模型）** 强化 **长时序建模**；<br>- 对齐 **文本‑音频‑视频** 三模态特征，提高对话情感捕获能力。 |

**共同特征**：  
- **跨模态对齐** 从 **注意力机制**（可变形注意力、Cross‑Attention）或 **条件权重重排**（MMCA）实现；  
- **生成式/合成数据**（如 Multi‑V2X 中的仿真、PCLMM 真实视频）提供更丰富的训练信号；  
- **多任务兼容**（RCBEVDet++ 同时支持检测、分割、追踪）显示了 **统一感知框架** 的趋势。

---

### 2.3 医学影像诊断与分割  

| 序号 | 题目 | 医学任务 | 方法亮点 |
|------|------|----------|----------|
| **2** | **Deep Bayesian Active Learning‑to‑Rank with Relative Annotation for Estimation of Ulcerative Colitis Severity** | 内镜图像溃疡性结肠炎严重度排序 | - **相对注释**（图像对比）代替离散标签，降低标注难度。<br>- **Bayesian Active Learning‑to‑Rank** 自动挑选高信息量的图像对，利用模型不确定性。 |
| **6** | **PatchAlign: Fair and Accurate Skin Disease Image Classification by Alignment with Clinical Labels** | 皮肤病多肤色公平分类 | - 使用 **Graph Optimal Transport (GOT) Loss** 对齐图像特征与 **临床文本表征**。<br>- 引入 **Learnable Masked GOT** 抑制噪声，提高跨肤色 **TPR 均衡**。 |
| **13** | **Deep Self‑Cleansing for Medical Image Segmentation with Noisy Labels** | 噪声标签的肝肿瘤、心脏分割 | - **Gaussian Mixture Model** 区分噪声/干净标签。<br>- **Label Cleansing Module** 生成低噪声伪标签；两者共同监督网络。 |
| **20** | **PMT: Progressive Mean Teacher via Exploring Temporal Consistency for Semi‑Supervised Medical Image Segmentation** | 半监督 CT/MRI 分割 | - **Progressive Mean Teacher**：两套 Mean Teacher 通过 **迭代间差异** 保持模型多样性；<br>- **差分驱动对齐正则** 加速落后模型学习；<br>- **伪标签过滤** 提高质量。 |
| **28** | **Lung‑DETR: Deformable Detection Transformer for Sparse Lung Nodule Anomaly Detection** | CT 肺结节稀疏检测（异常检测） | - 将结节检测视为 **稀疏异常检测**。<br>- **7.5 mm MIP** 融合相邻切片，提高上下文；<br>- 使用 **Deformable‑DETR** + **自定义 focal loss** 处理极度不平衡。 |
| **29** | **Comparison of Two Augmentation Methods in Improving Detection Accuracy of Hemarthrosis** | 超声血腔出血（罕见病）检测 | - 对比 **合成图像** 与 **传统翻转/旋转** 数据增强；<br>- 使用 **VGG‑16 特征提取 + Cosine 相似度** 分析分布差异；<br>- **EfficientNet‑B4** 为分类网络，结果显示传统增强优于合成。 |

**共性与趋势**  
1. **标签稀缺/噪声** 是医学影像的核心瓶颈
