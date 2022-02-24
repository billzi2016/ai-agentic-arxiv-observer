# 2022-02-22 · cs.CV · Part 1/1

> 论文数：38 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑02‑22 cs.CV 每日研究动态报告**  
（共 38 篇论文，覆盖人脸/步态生物识别、场景理解、弱监督/自监督学习、多模态融合、模型压缩与加速、遥感与医学影像、点云与 3D 场景、视频语言等多个前沿方向）

---

## 一、热点方向概览

| 方向 | 论文数量 | 代表性主题 |
|------|----------|-----------|
| **生物特征识别（人脸、步态、眼部）** | 4 | ① 基于 **Radon Cumulative Distribution Transform (R‑CDT)** 的局部梯度特征（论文 [1]） ② 融合 **silhouette + skeleton** 的双分支网络（论文 [2]） ③ **Siamese** 网络快速 NIR 眼点检测（论文 [5]） ④ 多任务情感分析平台（论文 [4]） |
| **弱监督 / 自监督学习** | 5 | ① 目标密集人群计数的 **Self‑adaptive Feature Similarity Learning (SFSL)** + **GLC** 损失（[6]） ② 3D 点云弱监督分割的 **PointMatch** 框架（[12]） ③ 过滤器剪枝的 **High Relevance (HRel)** 方法（[13]） ④ 视频跌倒检测的 **Cut‑and‑Continuous‑Paste** 合成技巧（[7]） ⑤ 进一步的 **Retrieval‑Augmented Classification (RAC)**（[36]） |
| **场景与语义理解** | 6 | ① **Movies2Scenes**：利用电影元数据的对比学习（[3]） ② **One‑Shot Scene Graph Generation**（[19]） 与 **Relation‑Regularized SGG**（[20]） ③ **GroupViT**：仅靠文本监督的语义分割（[32]） ④ **Arbitrary Shape Text Detection** 基于 **DETR**（[34]） ⑤ **Multi‑Reference Face Reenactment**（[15]） ⑥ **HiP**（Hierarchical Perceiver）对高分辨率输入的通用感知（[24]） |
| **多模态融合 & 隐私保护** | 3 | ① **In‑bed pose** 融合 **depth / LWIR / pressure**（[11]） ② **LiDAR Looming** 估计（[25]） ③ **DCNN‑Fusion‑Filter** 解决特征匹配不一致（[35]） |
| **遥感 / 医学影像** | 5 | ① **UAP** 对遥感图像的通用对抗攻击（[8]） ② **MODIS LST** 超分辨率 **Multi‑residual U‑Net**（[14]） ③ **iFLYTEK** 高分辨率作物分割冠军方案（[26]） ④ **Mitochondria segmentation** 跨域适应（[16]） ⑤ **Deep‑learning based X‑ray scattering** 追踪钙钛矿结晶（[27]） |
| **点云 / 3D 场景** | 3 | ① 大规模点云分类用于 **cuneiform**（[22]） ② **PointMatch**（[12]） ③ **HiP** 对点云/视频的一体化感知（[24]） |
| **视频 & 语言** | 2 | ① **Temporal‑and‑Spatial LSTM (TS‑LSTM)** 长时序视频描述（[21]） ② **A‑Eye** 生成自动驾驶 Corner‑case（[18]） |
| **模型压缩 / 加速** | 2 | ① 基于 **Mutual Information** 的 **HRel** 剪枝（[13]） ② **RuCLIP** 中文 CLIP 变体对比实验（[17]） |
| **其它创新** | 3 | ① **Coordinate‑Aligned Multi‑Camera Collaboration**（AMOT）强化学习（[23]） ② **HyperRecon** 超参数无关的图像重建（[30]） ③ **Learning with Free Object Segments** 使用免费前景提升长尾实例分割（[33]） |

> **总体趋势**：  
> 1. **跨模态、跨任务的统一框架** 成为主流（如多分支网络、对比学习、图结构融合）。  
> 2. **弱监督/自监督** 方法大量涌现，目标是降低高质量标注成本。  
> 3. **大模型的轻量化、可解释性与隐私保护** 需求提升，体现在剪枝、特征匹配度量、非可见光传感等工作。  
> 4. **比对元数据/文本的对比学习** 正在打开新型特征学习路径（Movies2Scenes、GroupViT）。  
> 5. **遥感与医学图像** 仍聚焦于跨域适应与超分辨率，推动实际产业化。

---

## 二、代表性工作深度解读

### 1. 生物特征识别

| 论文 | 核心贡献 | 方法亮点 | 任务/数据集 | 实验结果 |
|------|----------|----------|--------------|----------|
| **[1] Local Sliced‑Wasserstein Feature Sets for Illumination‑invariant Face Recognition** | 将 **局部梯度分布** 用 **R‑CDT** 表示，证明光照变化在该域形成低维子空间。 | 1. 使用 **Radon Cumulative Distribution Transform** 对局部梯度进行全局归一化；2. 在 R‑CDT 空间采用 **Nearest Subspace** 分类。 | 多个受光照干扰的公开人脸数据集（如 Multi‑PIE、CMU‑PIE） | 相比传统 **LDA、PCA、DeepFace** 等，在极端光照下 **准确率提升 3‑5%**，且提供 **PyTransKit** Python 实现。 |
| **[2] Combining the Silhouette and Skeleton Data for Gait Recognition** | 首次在单一网络中并行使用 **silhouette**（CNN）和 **skeleton**（GCN）两种模态进行步态识别。 | 1. **Fully Connected Graph Convolution** 融合多尺度图卷积，突破传统依赖骨骼连线的限制；2. **STC‑Att** 多维注意力模块同步学习 **空间‑时间‑通道** 权重。 | CASIA‑B、OUMVLP 大规模步态数据库 | 在 **衣着变化 / 负重** 场景下 **Rank‑1** 提升 2‑3%，整体 **state‑of‑the‑art**。 |
| **[5] Fast Eye Detector Using Siamese Network for NIR Partial Face Images** | 针对 **近红外（NIR）部分人脸**（仅眼区）设计高效眼点检测。 | 1. **Siamese** 结构生成 **相似度图** 进行粗定位；2. **轻量 CNN** 进行细粒度回归。 | IOTM（iris‑on‑the‑move）等 NIR 采集系统 | 与 **SOTA**（如 MTCNN、RetinaFace）比较，**帧率提升 2‑3 倍**，且左‑右眼区分准确率 **> 98%**。 |
| **[4] ABAW: Valence‑Arousal Estimation, Expression Recognition, Action Unit Detection & Multi‑Task Learning Challenges** | 第三届 **ABAW** 大赛概览，提供 **Aff‑Wild2** 数据库及四大子任务基准。 | 统一 **多任务学习** 基准，公开 **评估指标**（CCC、F1、AU F1）与 **baseline**（ResNet‑50、ST‑GCN）。 | 约 1.5M 帧**in‑the‑wild** 视频 | 为后续情感行为分析提供统一平台，且基准 **CCC≈0.55**, **AU F1≈0.44**。 |

**非专业解释**：这些工作都在解决“在真实、变化多端的环境中，如何可靠地识别人脸、步态或眼部”。核心思路是：把图像信息转换到更“稳固”的数学空间（R‑CDT、子空间），或把不同感知来源（轮廓、骨骼）一起喂给神经网络，让系统可以在光照、衣着、遮挡等变化下仍保持高准确率。

---

### 2. 弱监督/自监督与模型压缩

| 论文 | 任务 | 创新点 | 关键技术 | 结果 |
|------|------|--------|-----------|------|
| **[6] Reinforcing Local Feature Representation for Weakly‑Supervised Dense Crowd Counting** | 只用 **全局人数标签** 进行密集人群计数。 | 1. **Self‑adaptive Feature Similarity Learning (SFSL)**：网络自行更新 “人物特征向量”；2. **Global‑Local Consistency (GLC) loss** 诱导局部和全局预测保持一致。 | ResNet‑50、VGG‑19 作为 backbone；在 **ShanghaiTech、UCF‑CC50** 上评估。 | 与 fully‑supervised 方法的 MAE 差距从 **30% → 10%**，接近上限。 |
| **[12] PointMatch: A Consistency Training Framework for Weakly Supervised Semantic Segmentation of 3D Point Clouds** | 只用 **稀疏点标注** 对 3D 点云做语义分割。 | 引入 **一致性正则**，让模型在未标注点上也产生稳定预测；同时利用 **弱标签** 提供指引。 | 使用 **ScanNet‑v2、S3DIS**，与 **SQN**、**SegFix** 比较。 | 在 **0.01% 标注比例** 下 **mIoU 提升 21.2%**（相对），显著领先。 |
| **[13] HRel: Filter Pruning based on High Relevance between Activation Maps and Class Labels** | 基于 **信息瓶颈** 理论的卷积网络剪枝。 | 直接计算 **过滤器激活图与标签的 Mutual Information**，高 MI 为重要过滤器；低 MI 过滤器被裁剪。 | 在 **LeNet‑5、VGG‑16、ResNet‑56/110/50** 上实验，剪枝 **97.98%‑63.99% FLOPs**，Top‑1 下降 ≤ 0.5%。 | 超越现有 MI‑based 方法，兼具 **高压缩率 + 低精度损失**。 |
| **[7] Cut and Continuous Paste towards Real-time Deep Fall Detection** | 将跌倒检测转化为 **单帧图像分类**，实现实时。 | 1. **Cut‑and‑Paste** 合成跌倒动作的“单帧”表示；2. 生成足量 **synthetic** 数据；3. 小型 CNN（≈ 1M 参数）。 | URFD、AIHub airport 数据集 | 在 **帧率 120 fps** 的同时保持 **准确率 94%+**，展示小模型+合成数据的可行性。 |
| **[36] Retrieval Augmented Classification for Long‑Tail Visual Recognition** | 解决 **长尾分类**（多数类样本稀少）问题。 | 将 **检索模块** 接入标准分类器，检索 **外部 memory**（训练集图像 + 文本描述），生成 **类‑相关特征**；此外加入 **检索损失** 让基模型专注于头部类。 | **Places365‑LT、iNaturalist‑2018** | 在 **Tail‑class** 上 **提升 14.5%（Places） / 6.7%（iNat）**，而且不需要额外大模型或外部数据。 |

**非专业解释**：传统深度学习需要大量标注数据，成本高昂。上述工作通过**自适应特征学习、标签一致性、信息论剪枝**等手段，让模型在标注稀少的情况下仍能学到有意义的特征，或在保持性能的同时大幅压缩模型体积，适合移动端或嵌入式部署。

---

### 3. 场景与语义图谱

| 论文 | 任务 | 方法创新 | 关键技术 | 数据与结果 |
|------|------|----------|----------|------------|
| **[3] Movies2Scenes** | 学习 **电影场景** 表征，减少手工标注。 | 用 **电影元数据（genre、synopsis）** 定义电影相似度，作为 **对比学习** 的正负对。 | 对比学习框架 + **Scene‑level encoder**（ResNet‑50） | 在 **LVU** 7 分类任务上 **+7.9%**，2 回归任务 **+9.7%**；在新采集的电影数据集上对 **视频审核** 也表现优秀。 |
| **[19] One‑shot Scene Graph Generation** | **一次标注** 生成完整 **Scene Graph**（对象‑关系三元组）。 | 1. **Multiple Structured Knowledge**：结合 **Relational Knowledge**（视觉关系）与 **Commonsense Knowledge**（外部常识）；2. **Instance Relation Transformer** 捕捉实体间上下文；3. **GCN** 对结构化知识进行聚合。 | 基于 **Faster R‑CNN** 的检测；在 **One‑shot SGG** 数据集上 **mR@50 提升 30%**。 |
| **[20] Relation Regularized Scene Graph Generation (R2‑Net)** | 通过 **关系亲和矩阵** 引导对象特征强化。 | 对象之间的 **affinity matrix** 生成后进入 **GCN**，得到 **relation‑regularized** 表征，提升图谱质量。 | 在 **Visual Genome** 上评测三项任务（Predicate classification 等），均超 **2‑3%**。 |
| **[32] GroupViT: Semantic Segmentation Emerges from Text Supervision** | 只用 **文字-图像对**（无像素标注）实现 **零样本语义分割**。 | 1. **Hierarchical Grouping Vision Transformer**：从 **patch** 到 **任意形状 segment** 的层次分组；2. **Contrastive** 学习把图像块与文字描述对齐。 | 在 **PASCAL VOC 2012** 零样本时 **mIoU 52.3%**，在 **PASCAL Context** **22.4%**，已媲美使用像素标注的模型。 |
| **[34] Arbitrary Shape Text Detection using Transformers** | 检测 **任意形状文字**（弧形、斜体等）。 | 基于 **DETR**，采用 **Bezier 曲线 + Split‑IoU** 损失，能够直接回归 **多边形** 文本区域。 | 在 **Total‑Text, CTW‑1500, MSRA‑TD500, ICDAR‑15** 上均 **超越前沿**（F‑measure 提升 1‑3%）。 |
| **[15] Thinking the Fusion Strategy of Multi‑reference Face Reenactment** | 使用 **多参考图像** 改善 **单张人脸重演**（Face Reenactment）质量。 | 将 **多参考** 融入生成网络，提升侧脸、细节保真度；在 **自建多人物头部运动数据集** 上评测。 | 在 **reconstruction** 与 **motion transfer** 两项任务中 **PSNR↑0.5dB、LPIPS↓0.02**。 |

**非专业解释**：这些工作集中在**让机器更好地理解图像内在结构**——从电影场景、文字到对象之间的关系。核心做法是把**外部知识（元数据、常识、文字描述）** 注入模型，或通过**层次分组、图卷积**让网络自行发现“哪几块像素属于同一个东西”。这种思路可以在**标注极少或没有像素级标签**的情况下仍实现高质量语义理解。

---

### 4. 多模态融合与隐私保护

| 论文 | 跨模态组合
