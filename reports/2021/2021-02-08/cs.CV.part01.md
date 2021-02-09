# 2021-02-08 · cs.CV · Part 1/1

> 论文数：34 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑02‑08 cs.CV 当日研究动态报告**  
（共 34 篇 arXiv 论文，全文摘要已全部阅读，报告严格基于摘要内容撰写）

---

## 1. 本日热点方向概览

| 方向 | 代表性论文（编号） | 关键技术关键词 |
|------|-------------------|----------------|
| **纹理合成与质量评估** | 1、2、5 | GAN、视觉质量主观/客观测评、纹理描述子 |
| **少样本 / 零样本学习** | 3、4、8、26 | 层级微调、外观自适应归一化、统一框架、端到端生成 |
| **3D 点云表示与度量** | 7、17、31 | 切片 Wasserstein、无监督对象 Embedding、注意力特征融合 |
| **Transformer 在视觉中的渗透** | 22、25、28 | Transformer‑U‑Net、纯 Transformer ReID、Colorization Transformer |
| **多模态定位、SLAM 与跟踪** | 14、16、18、19 | 多线程在线 SLAM、跨相机在线聚类、GAN‑+CNN 融合定位 |
| **数据集与基准建设** | 21、27、30、33 | Overhead MNIST、Multi‑Temporal Urban Development SpaceNet、植物病害、HTMask R‑CNN |
| **评估指标与度量方法** | 7、20、29 | 切片 Wasserstein、Multi‑level Distance Regularization、记忆库改进 |
| **可解释 / 不确定性模型** | 15、34 | 概率人脸嵌入、Explainable‑AI 视频分析平台 |
| **结构化稀疏网络** | 6 | N:M 细粒度结构化稀疏、SR‑STE 梯度估计 |
| **其他应用** | 11、12、13、23、24、31、32 | 游戏建筑布局、RGB‑D 显著性、容器液位分类、足球事件检测、密集目标计数、LiDAR 语义分割、标签不确定性处理 |

下面对每个方向进行深入梳理，逐篇概括核心贡献，并指出同类工作之间的共性与差异。

---

## 2. 纹理合成与质量评估

### 2.1 代表工作概述

| 编号 | 论文标题 | 主要贡献 |
|------|----------|----------|
| **1** | **STS‑GAN: Can We Synthesize Solid Texture with High Fidelity from Arbitrary 2D Exemplar?** | 提出 **STS‑GAN**：使用多尺度 2D 纹理判别器对生成 3D 体积纹理的切片进行评估，促使 3D 生成器学习到与 2D 示例相同的视觉特性，实现高保真固体纹理合成。 |
| **2** | **Subjective and Objective Visual Quality Assessment of Textured 3D Meshes** | 首次系统化 **纹理‑几何混合** 的主观实验（配对比较），并据此构造 136 种失真模型的数据库。基于几何与纹理质量的线性组合提出两种新客观指标，显著提升与人类感知的一致性。 |
| **5** | **Identifying the Origin of Finger Vein Samples Using Texture Descriptors** | 采用 **八种经典纹理描述子 + SVM**，在 8 大公开指纹血管数据集上实现对传感器型号的精准识别，证明纹理特征在生物特征防伪中的竞争力，克服了 PRNU 方法在生物场景中的局限。 |

### 2.2 共性与创新点比较

| 维度 | **STS‑GAN** | **3D Mesh 质量评估** | **Finger Vein 纹理识别** |
|------|-------------|----------------------|--------------------------|
| **任务** | 生成 3D 体纹理 | 评价已有纹理‑几何模型质量 | 判别采集传感器来源 |
| **方法核心** | GAN + 多尺度 2D 判别器 | 主观配对实验 + 线性组合客观指标 | 纹理描述子 + 传统机器学习 |
| **数据** | 任意 2D 示例 → 3D 体 | 5 个基准模型 + 136 种失真 | 8 套指纹血管数据集 |
| **创新点** | 通过切片判别直接约束 3D 合成质量 | 首个针对纹理映射 Mesh 的主客观关联数据库 | 将传统纹理特征提升到传感器辨识任务，展示 PRNU 替代方案 |

### 2.3 研究趋势

- **从 2D 到 3D 的纹理迁移**：STS‑GAN 表明利用 2D 判别器可以有效监督 3D 生成，未来可能出现更多 **跨维度对抗学习** 的框架（如体素‑图像混合判别）。
- **质量评估标准化**：2 中的数据库与指标为后续纹理‑几何质量评测提供统一基准，预期将催生 **纹理感知度量学习**。
- **纹理特征的跨域应用**：5 展示传统纹理描述子在生物特征、传感器鉴别等非传统视觉任务中的价值，暗示 **纹理特征＋深度学习的混合管线** 可能成为防伪与来源追踪的主流。

---

## 3. 少样本 / 零样本学习新进展

### 3.1 代表工作概述

| 编号 | 论文标题 | 关键技术 |
|------|----------|----------|
| **3** | **Partial Is Better Than All: Revisiting Fine‑tuning Strategy for Few‑shot Learning** | **进化搜索** 自动决定哪层冻结/微调及对应学习率，实现**层级选择性微调**；在 CUB、mini‑ImageNet 上取得 SOTA。 |
| **4** | **One‑shot Face Reenactment Using Appearance Adaptive Normalization** | 引入 **Appearance Adaptive Normalization (AAN)** 将输入人脸外观信息调制至生成器特征图；并设计 **Local Net** 先重建局部（眼、鼻、口），再全局重演。 |
| **8** | **An Efficient Framework for Zero‑Shot Sketch‑Based Image Retrieval** | 只用单个 CNN（预训练 ResNet‑50）并通过 **Domain‑aware Quadruplet Loss、Semantic Classification Loss、Semantic Knowledge Preservation Loss** 实现无需类别标签的 ZS‑SBIR。 |
| **26** | **End‑to‑end Generative Zero‑shot Learning via Few‑shot Learning** | 将 **ZSL 生成器** 与 **Few‑shot Learner** 端到端共同训练（Z2FSL），把 ZSL 问题转化为 FSL，提升传统 ZSL、GZSL 基准。 |

### 3.2 方法对比与亮点

| 维度 | **Partial‑Fine‑Tune (3)** | **One‑shot Face (4)** | **ZS‑SBIR (8)** | **Z2FSL (26)** |
|------|---------------------------|----------------------|-----------------|----------------|
| **任务** | Few‑shot 分类（有标签支撑集） | 单张人脸姿态‑表情迁移 | 草图 → 图像检索（零样本） | 零样本分类（生成‑Few‑shot） |
| **核心思路** | 只微调**部分层**并采用**进化搜索**确定学习率 | 用 **AAN** 将外观信息注入生成器 + **Local Net** 先学习局部 | **单 CNN** + 三种损失实现 **domain‑aware** 表征，免语义标签 | **生成器** 产新样本 → **Few‑shot** 分类，两端同训 |
| **实验数据** | CUB、mini‑ImageNet | **单张**人脸 + 驱动图像 | Sketch‑Image 对齐数据（无需类别标签） | 常用 ZSL 数据集（CUB, AWA2, FLO) | 
| **显著优势** | 自动搜索层/学习率，提升 **SOTA**，兼容 meta 与非‑meta 流派 | 通过 AAN 有效保留外观细节，局部‑全局协同提升重演质量 | 极简框架（只需一张 CNN），显著降低算力需求 | 将 ZSL 与 FSL 融合，统一训练，提升 **通用性** |
| **局限** | 仍依赖基模型的预训练质量；搜索成本虽低但仍额外开销 | 仅适用于**单张**输入；对极端姿态仍有挑战 | 对于极端草图抽象度可能下降 | 生成器质量仍受限于少样本学习能力 |

### 3.3 趋势分析

1. **细粒度微调**：第 3 篇的“部分层微调 + 进化搜索”展示了 **知识迁移的细粒度控制**，预计会出现更多基于 **层重要性评估** 的自适应微调方法（如基于信息瓶颈或梯度稀疏性）。
2. **外观信息的显式调制**：AAN 体现了 **归一化层**（如 AdaIN）在**保留输入纹理**方面的潜力，未来可能扩展到 **跨模态**（如语音‑图像）或 **多视角** 重建。
3. **统一生成‑少样本框架**：Z2FSL 把 **生成式 ZSL** 与 **Few‑shot** 融合，暗示 **生成模型**（GAN/VAEs）将在 **数据稀缺** 场景中起到桥接作用，尤其是 **跨域**（文本‑图像）和 **跨任务**（检测‑分割）之间的迁移。

---

## 4. 3D 点云表示与度量创新

### 4.1 核心论文

| 编号 | 论文标题 | 关键创新 |
|------|----------|----------|
| **7** | **Point‑set Distances for Learning Representations of 3D Point Clouds** | 系统评估 Chamfer、EMD 等距离；提出 **切片 Wasserstein Distance (SWD)** 及高效估计算法，使网络学习更紧凑、更有效。 |
| **17** | **Points2Vec: Unsupervised Object‑level Feature Learning from Point Clouds** | 利用 **无监督** 语言‑类比思路（上下文）对 3D 对象进行 **点云‑嵌入**，通过空间上下文提升聚类可分性，演示了 **插值平滑** 的语义连贯性。 |
| **31** | **(AF)2‑S3Net: Attentive Feature Fusion with Adaptive Feature Selection for Sparse Semantic Segmentation Network** | 融合 **体素‑vs‑点** 两种特征流的 **多分支注意力融合**，并在解码器使用 **自适应特征选择**；在 **SemanticKITTI** 上取得 **第一**。 |

### 4.2 方法对比

| 维度 | **SWD (7)** | **Points2Vec (17)** | **AF2‑S3Net (31)** |
|------|-------------|---------------------|--------------------|
| **目标** | 设计更好 **距离度量** 供点云自监督学习/生成 | 学习 **对象级向量**（类似 word2vec） | 高效 **语义分割**（稀疏 LiDAR） |
| **技术要点** | 通过随机投影并计算 1‑D Wasserstein → **Fast SWD** | 对点云构建 **上下文窗口**，使用 **无监督聚类** 产生嵌入 | **多分支注意力块** 融合 voxel/point，**自适应权重** 重加权 |
| **实验场景** | 点云 auto‑encoder、生成模型、迁移学习、配准 | 大规模室内扫描, 聚类实验 | 3D LiDAR 语义分割（SemanticKITTI） |
| **优势** | 计算更轻，梯度更平滑，提升表示学习 | 捕捉对象间 **语义关系**，插值实验展现连续语义空间 | 兼顾 **全局上下文** 与 **局部细节**，显著提升 mIoU |
| **局限** | 仍需大量随机投影，估计误差需自行控制 | 只在 **无监督** 场景表现优，需大量未标记扫描 | 对 **稀疏** 场景专用，难直接迁移至密集点云 |

### 4.3 趋势洞察

- **距离度量的可微化**：SWD 的成功表明 **可微分距离** 能直接驱动网络学习，未来可能出现 **基于概率流的点云距离**（如 Sliced KL）用于更复杂的生成任务（如体素‑点云混合）。
- **跨模态上下文学习**：Points2Vec 把 **语言模型的上下文学习** 跨到 3D 点云，预示 **跨域自监督**（点云‑图像‑文本）将成为新潮流，尤其在 **AR/VR 场景** 中对空间语义的需求日益增长。
- **融合多尺度/多模态特征**：AF2‑S3Net 的 **体素+点** 融合方式为 LiDAR 语义分割设立新标杆，预计会有 **统一点云‑体素‑图像编码器** 出现，以统一处理多传感器数据。

---

## 5. Transformer 在视觉中的渗透

| 编号 | 论文标题 | 关键创新 |
|------|----------|----------|
| **22** | **TransUNet: Transformers Make Strong Encoders for Medical Image Segmentation** | 把 **Transformer** 作为 U‑Net 编码器，结合 **CNN** 高分辨率特征实现 **全局‑局部** 双重感知，在多器官、心脏分割上取得 SOTA。 |
| **25** | **TransReID: Transformer‑based Object Re‑Identification** | 完全基于 **Transformer** 的
