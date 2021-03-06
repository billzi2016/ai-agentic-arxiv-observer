# 2021-03-05 · cs.CV · Part 1/1

> 论文数：43 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑03‑05 cs.CV 每日研究动态报告  

**数据来源**：本日 arXiv cs.CV 类别共 43 篇论文（标题 + 摘要）。以下报告完全基于摘要内容，未进行任何捏造或推断。专有名词、模型/数据集名称均保留原英文写法。

---

## 一、总体热点概览  

1. **单视图 3D 重建与点云感知**：围绕“从单张 2D 图像生成 3D 形状”以及“点云/深度数据的端到端估计”展开，出现了 **无渲染 loss、层次化里程计、稀疏点云‑到‑网格、LiDAR‑+‑Stereo 融合** 等多种思路。  
2. **医疗影像的异常检测与鲁棒性**：包括 **自监督对比学习的异常检测、GAN‑驱动的缺陷检测、对抗攻击与防御、跨模态医学图像合成** 等方向，体现了对 **无标注大规模健康数据** 的深度利用。  
3. **自监督 / 对比学习的表征学习**：出现 **Constrained Contrastive Distribution (CCD)、Mean‑Teacher‑plus‑Contrastive、长时序邻域嵌入 (LNE)** 等方法，致力于在缺少标签的情况下学习细粒度或时间连续的特征。  
4. **生成模型的压缩与可解释化**：从 **GAN‑Teacher‑Student 压缩、CoDeGAN 对比解耦、稀疏 DCT‑Transformer 生成** 到 **基于特征相似的全局核对齐 (GKA)**，呈现出 **高质量生成 ↔ 低计算成本** 的平衡探索。  
5. **视觉‑语言与注意力机制创新**：**Causal Attention (CATT)**、**Structured Scene Memory (SSM)**、**Self‑Attentive Spatial Adaptive Normalization** 等结构，旨在 **消除注意力偏差、增强跨模态推理**。  
6. **领域自适应与模型鲁棒性评估**：提出 **Vicinal‑CatDA、ViCatDA、MPAdvT / MAAdvT 防御、Multi‑Perturbation Adversarial Training**，以及针对 **诊断模型的对抗攻击实验**。  
7. **机器人感知与导航**：涵盖 **离线/实时 3D 人体姿态估计、Off‑road 细粒度分割、Vision‑Language Navigation、手术相位识别** 等，显示 **实时性 + 多传感融合** 正在成为趋势。  
8. **隐私保护与分布式学习**：**FedPerl** 融合 **半监督、同伴学习、去中心化匿名**，解决了医学/皮肤癌等领域的 **数据孤岛**。  
9. **细分应用与工具**：包括 **昆虫/线虫分类、太阳能电池缺陷检测、盲文转写纠错、3D 标注工具、髓内标签工具** 等，体现 **计算机视觉向工业/生物/教育等垂直场景的渗透**。  

下面按照上述主题展开，**每篇论文都给出核心贡献、技术要点、实验对象或应用场景**。随后给出 **值得关注的趋势** 与 **潜在研究空白**。

---

## 二、单视图 3D 重建与点云感知  

| 论文 | 核心贡献 | 方法亮点 | 数据集 / 实验 |
|------|----------|----------|----------------|
| **[1] An Effective Loss Function for Generating 3D Models from Single 2D Image without Rendering** | 提出 **不使用可微渲染** 的单视图 3D 重建框架，利用 **silhouette‑coverage loss** 直接衡量点云投影与真实轮廓的匹配度。 | - 与 Insafutdinov & Dosovitskiy 相同的 CNN 预测点云 + 位姿。<br>- 采用 Poisson Surface Reconstruction 将点云转为网格。<br>- 进一步用 **GAN‑based texture mapping** 为网格上色。 | ShapeNet、CUB‑200‑2011、Pascal3D+；在 **性能、准确度、训练时长** 上均超越现有监督/无监督方法。 |
| **[12] IAFA: Instance-aware Feature Aggregation for 3D Object Detection from a Single Image** | 首次在单图像 3D 检测中引入 **实例感知特征聚合 (IAFA) 模块**，显式收集局部与全局特征，以提升 3D 边框回归。 | - 利用 **粗粒度实例标注** 学习空间注意力，使注意力在 \*实例层面\* 可解释。<br>- 与基准方法对比，显著提升 KITTI 上 **3D 检测** 与 **BEV 检测**。 | KITTI（车辆类别）；在所有单图像基线（包括使用深度辅助信息的）上取得 **SOTA**。 |
| **[2] Point Cloud based Hierarchical Deep Odometry Estimation** | 设计 **层次化点云里程计**，直接从原始点云预测帧间位姿；提供 **局部 Bundle‑Adjustment** 变体（LSTM‑驱动）。 | - 端到端学习 **raw point clouds → odometry**，无需手工特征。<br>- 通过 **层次结构** 捕获局部/全局几何信息。 | 在公开驾驶场景点云上与最先进的里程计方法进行全面对比，展示了 **精度提升** 与 **模型可扩展性**。 |
| **[39] ES‑Net: An Efficient Stereo Matching Network** | 只使用 **2D 卷积** 并通过 **warping‑based 多尺度代价体** 实现高效、精细的立体匹配；提出 **ES‑Net‑M** 通过无监督学习预测遮挡掩码。 | - 省去昂贵的 3D 卷积，显著降低计算量。<br>- **数据集调度 + 无监督预训练** 的新训练策略提升鲁棒性。 | Scene Flow、DrivingStereo、KITTI‑2015；在 **低成本** 前提下达到 **SOTA**。 |
| **[42] Sparse LiDAR and Stereo Fusion (SLS‑Fusion) for Depth Estimation and 3D Object Detection** | 首次在 **深度估计网络** 中融合 **4‑beam LiDAR** 与 **立体相机**，为低成本传感器组合提供高质量稠密深度，进而提升 3D 检测。 | - 通过神经网络融合稀疏 LiDAR 与 Stereo，弥补各自的弱点。<br>- 在 KITTI 上实现 **低成本传感器** 的 **新 SOTA**。 | KITTI 深度估计、3D 检测基准。 |
| **[43] labelCloud: A Lightweight Domain‑Independent Labeling Tool for 3D Object Detection in Point Clouds** | 提出 **轻量化的 3D 标注工具**，解决现有工具依赖自动驾驶、缺乏灵活性的痛点；支持多数据格式、降低标注成本。 | - 与底层点云 API 解耦，适用于任意领域的 3D 检测任务。 | 未提供实验数据，但对后续 3D 数据集构建有重要支撑作用。 |

### 小结  
- **去渲染化**（[1]）打开了 **仅基于几何约束** 的单视图 3D 重建新路径，能够显著降低渲染与光照求解的计算开销。  
- **实例感知**（[12]）与 **层次化点云处理**（[2]）表明 **从原始点云直接学习语义/几何** 正在成为趋势。  
- **高效立体匹配**（[39]）与 **稀疏 LiDAR‑Stereo 融合**（[42]）展示了 **2D‑卷积‑主导** 的轻量化方案，适配实时自动驾驶需求。  
- **标注工具**（[43]）为上述方法提供了更快捷的数据准备手段。

---

## 三、医疗影像异常检测、诊断鲁棒性与跨模态合成  

| 论文 | 核心贡献 | 方法亮点 | 数据集 / 应用 |
|------|----------|----------|----------------|
| **[4] Constrained Contrastive Distribution Learning for Unsupervised Anomaly Detection and Localisation in Medical Images** | 通过 **对比学习 + 前置约束** 学习细粒度特征，提升对 **小病灶** 的检测与定位能力。 | - 同时预测 **数据增强分布** 与 **图像上下文**。<br>- 生成 **更敏感的低维表示** 供后续异常检测模型使用。 | 三个结肠镜与眼底筛查数据集，显著超越现有 UAD 方法。 |
| **[7] Towards Evaluating the Robustness of Deep Diagnostic Models by Adversarial Attack** | 系统评估 **医学诊断模型** 在 **单标签 & 多标签** 任务中的对抗鲁棒性，并提出 **MPAdvT** 与 **MAAdvT** 两种防御方案。 | - 对三种诊断模型进行 **FGSM / PGD** 等攻击，分析特征层变化。<br>- 防御通过 **多扰动对抗训练** 与 **误分类感知对抗训练** 实现。 | 未指明具体医学数据集；实验表明防御显著提升鲁棒性。 |
| **[17] Anomaly detection and automatic labeling for solar cell quality inspection based on GAN** | 在 **太阳能电池** 质量检测中，先用 **GAN‑驱动的异常检测** 自动标注缺陷，再用 **FCN** 进行多类故障分割。 | - 完全 **无标签** 训练异常检测，后期利用自动标注提升监督模型。<br>- 在 **1873 张 EL 图像** 上验证了 **自动标注的有效性**。 | 单光伏电池 EL 图像。 |
| **[18] Use of Transfer Learning and Wavelet Transform for Breast Cancer Detection** | 将 **分割 + 小波增强** 作为预处理，提升 **Mammography** 上的乳腺癌检测精度。 | - 通过 **小波变换** 加强特征，再进行 **迁移学习**。<br>- 在 **Mini‑MIAS** 数据集上显著提升检测率。 | Mini‑MIAS。 |
| **[20] Self‑supervised Mean Teacher for Semi‑supervised Chest X‑ray Classification** | 将 **自监督 Mean‑Teacher（基于无限正例对比）** 与 **半监督微调** 结合，提升 **Chest X‑ray14 / CheXpert** 及 **ISIC2018** 多标签/多类分类。 | - **Joint Contrastive Learning** 产生无限正样本对，增强教师表征。<br>- 通过 EMA‑teacher 框架实现 **半监督学习**。 | Chest X‑ray14、CheXpert、ISIC2018。 |
| **[32] Self‑Attentive Spatial Adaptive Normalization for Cross‑Modality Domain Adaptation** | 引入 **自注意空间归一化** 于 **医学图像跨模态（MRI↔CT）** 合成网络，保持结构一致性同时实现风格迁移。 | - 采用 **GAN‑对抗** + **自注意归一化**；兼容 **有配对 & 无配对** 两种训练。<br>- 在 **Whole‑Heart** 与 **Brain Tumor** 数据集上达到 SOTA。 | 多模态心脏与脑肿瘤 MRI/CT 数据。 |
| **[23] Effects of Image Compression on Face Image Manipulation Detection: A Case Study on Facial Retouching** | 探讨 **JPEG / JPEG2000** 不同压缩率对 **人脸美颜检测** 的影响，提出 **纹理描述子+深度人脸特征** 两套检测方案。 | - 在 **两千余张人脸** 上进行 **跨库实验**，发现 **深度特征在压缩下更鲁棒**。<br>- 在 **差分场景** 中表现尤为突出。 | 两个公开人脸库（符合 ICAO 标准），自制 9k+ 美颜图像。 |
| **[25] ASC‑Net : Adversarial‑based Selective Network for Unsupervised Anomaly Segmentation** | 将 **对抗学习** 与 **剪切（Cut）** 机制结合，使网络在 **用户提供的参考分布** 上进行 **自我分割**，实现无监督异常分割。 | - 通过 **Adversarial Selective Cutting** 将图像划分为 “参考” 与 “异常”。<br>- 在 **Brain Tumor (BraTS)、Liver (LiTS)、MS‑SEG2015** 上显著优于 AnoGAN 系列。 | BraTS、LiTS、MS‑SEG2015。 |
| **[28] Semi‑Supervised Federated Peer Learning for Skin Lesion Classification** | 在 **联邦学习** 场景下，引入 **Peer Learning** 与 **匿名化 (PA)**，实现少标注条件下的 **皮肤病变分类**。 | - 自动生成 **伪标签**，基于客户端相似度构建社区互学。<br>- PA 降低通信开销，提升隐私安全。 | 5 大公开皮肤病变数据集共 71k 张图像。 |
| **[22] Fine‑Grained Off‑Road Semantic Segmentation and Mapping via Contrastive Learning** | 使用 **对比学习** 与 **人工标注锚点** 学习 **细粒度可通行性特征**，生成带置信度的 **off‑road 地图**。 | - 通过 **锚点‑对比** 使网络区分不同遍历难度的地形。<br>- 通过 LiDAR 关联验证映射的 **地形硬度/高程**。 | 3
