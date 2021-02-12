# 2021-02-11 · cs.CV · Part 1/1

> 论文数：29 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑02‑11 cs.CV 当天研究动态报告**  
（共 29 篇论文，依据摘要原文撰写，未作任何捏造）

---

## 1. 当日热点方向概览

| 方向 | 关注的核心问题 | 代表性论文（编号） |
|------|----------------|-------------------|
| **视频内容分析与生成** | 高光检测、风格化、去抖动、跨模态学习 | 1、2、19、24 |
| **自动驾驶感知与行为识别** | 驾驶风格建模、极端天气视觉、corner‑case 检测、模型可解释性 | 3、6、7、8 |
| **3D 重建、点云完成与几何生成** | 点云补全、网格重建、姿态/形体学习、医学三维分割 | 11、12、14、22、23 |
| **医学影像诊断与分割** | 半监督恢复、细粒度分割、概率标签学习、端到端两阶段网络 | 10、16、17、14 |
| **大规模视觉‑语言表征学习** | 噪声文本监督、稀疏采样、对比学习、跨模态检索 | 8、19、25 |
| **模型鲁棒性与正则化** | 对抗鲁棒检测、无 BN 训练、对抗式分割损失 | 9、18、21 |
| **新数据集与标注资源** | 海上船舶、韩式发型、遥感 Sentinel、眼动、情感检测 | 5、26、25、28、29 |
| **自监督深度估计与其它基础任务** | 融合语义信息的单目深度、无监督语义分割、局部对齐 | 27、20、24 |

> **整体趋势**：跨模态融合（音视频、视觉‑语言、SAR‑MWR）与**弱监督/自监督**的结合愈发重要；**端到端可微分**的两阶段结构被用于医学、3D 以及视频任务；**计算效率**（如 Normalizer‑Free ResNet、Sparse Sampling）和**对抗鲁棒性**（融合预测、对抗损失）成为提升实际部署可行性的关键点。

---

## 2. 代表性工作与核心贡献

### 2.1 视频内容分析与生成  

| 编号 | 题目 | 核心贡献 |
|------|------|----------|
| **1** | *Audiovisual Highlight Detection in Videos* | - 论证有趣事件本质上是 **视听** 的；<br> - 将 **Deep Image**（对象/场景）特征、**Audiovisual Affect** 表征、**音视频同步**特征、**MFCC** 融合进模块化监督模型；<br> - 实验显示视觉特征主导信息，加入视听特征可提升摘要任务；<br> - 在少量高光标注上微调后，证明 **从视频摘要到高光检测的迁移学习** 有效。 |
| **2** | *Frame Difference‑Based Temporal Loss for Video Stylization* | - 将传统的 **光流‑based (OFB) loss** 替换为 **Frame Difference‑Based (FDB) loss**，只比较相邻帧差值（像素层 & CNN 特征层），省去光流估计；<br> - 通过 62 位受试者 25,600 票的主观实验，证明 FDB 在 **稳定性** 与 **风格质量** 上与 OFB 匹配，计算量更低。 |
| **19** | *Less is More: ClipBERT for Video‑and‑Language Learning via Sparse Sampling* | - **稀疏采样**：每次训练只用少量短片段（单或数个），而不是全长密集特征；<br> - 端到端学习视频‑语言任务（检索、问答），实现 **少量采样 > 全片段特征** 的效果；<br> - 在 6 大数据集上均取得或超过 SOTA，展示 **less‑is‑more** 原则。 |
| **24** | *Hybrid Neural Fusion for Full‑frame Video Stabilization* | - 先估计 **稠密变形场**，再通过 **学习式混合空间融合** 合成稳定帧；<br> - 融合光流误差与快速运动物体信息，避免传统方法的裁剪或失真；<br> - 在 NUS、Selfie、DeepStab 数据集上显著优于现有技术。 |

### 2.2 自动驾驶感知与行为识别  

| 编号 | 题目 | 核心贡献 |
|------|------|----------|
| **3** | *Driving Style Representation in Convolutional Recurrent Neural Network Model of Driver Identification* | - 提出 **D‑CRNN**，CNN 捕获轨迹语义（转弯、刹车），RNN 捕获时序依赖；<br> - 通过 **轨迹抽样去除空间记忆偏差**，实现更公平的司机识别；<br> - 实验表明 **Engine RPM、Speed、Acceleration** 为最具辨别力的特征。 |
| **6** | *Explainability in CNN Models By Means of Z‑Scores* | - 将 **输出层** 类比为 **Logistic Regression**，用 **Z‑score** 解释输入特征重要性；<br> - 在 **SAR + MWR** 融合网络预测北极海冰时发现 **MWR** 更关键；<br> - 提供一种轻量的解释框架，可配合可视化方法进一步降维。 |
| **7** | *Corner Cases for Visual Perception in Automated Driving: Some Guidance on Detection Approaches* | - 对 **corner case**（未知、极端）进行层次化系统化；<br> - 扩展案例库并将检测方法划分为 **数据驱动、模型不确定性、异常检测** 等类别；<br> - 为自动驾驶安全评估与数据挑选提供 **技术路线图**。 |
| **8** | *Scaling Up Visual and Vision‑Language Representation Learning With Noisy Text Supervision* | - 使用 **1B 条 alt‑text**（噪声）数据，**无过滤**，训练 **双编码器 + 对比损失**；<br> - 噪声规模可抵消质量不足，得到 **ImageNet / VTAB** 迁移 SOTA；<br> - 零-shot 分类、Flickr30K、MSCOCO 图文检索均超越更复杂的 cross‑attention 模型。 |

### 2.3 3D 重建、点云完成与几何生成  

| 编号 | 题目 | 核心贡献 |
|------|------|----------|
| **11** | *HyperPocket: Generative Point Cloud Completion* | - 将点云补全视为 **object hallucination**，采用 **autoencoder + hypernetwork** 结构；<br> - **Latent 分离** 使得可生成 **多样化** 的完整点云（不同“口袋”填充），保持几何一致性；<br> - 在真实场景实验中与 SOTA 持平，并开启 **多变体生成** 的新应用。 |
| **12** | *Modeling 3D Surface Manifolds with a Locally Conditioned Atlas* | - 引入 **Locally Conditioned Atlas (LoCondA)**，在球面上建立 **局部一致** 的映射，保证各贴片之间的拼接连续；<br> - 通过 **球面先验 + 局部约束** 产生结构上连贯且拓扑多样的网格。 |
| **14** | *A fully automated method for 3D individual tooth identification and segmentation in dental CBCT* | - **层级多步** 深度模型：先生成 2D panoramic图 → 2D 牙齿定位 → 3D loose/tight ROI → 精细 3D 分割；<br> - 达到 **F1=93.35%**（牙齿识别）和 **Dice=94.79%**（3D 分割），实现临床可用的全自动牙齿分割流水线。 |
| **22** | *Shelf‑Supervised Mesh Prediction in the Wild* | - **Shelf‑supervision**：仅使用 **off‑the‑shelf 分割** 作为弱标注，学习 **体素 → mesh** 双阶段；<br> - 通过 **几何一致性 + 视角合成对抗** 约束，实现 **50 类** 大规模单图像 3D 重建。 |
| **23** | *A‑NeRF: Articulated Neural Radiance Fields for Learning Human Shape, Appearance, and Pose* | - 将 **NeRF** 与 **骨骼结构** 结合，实现 **可动人体** 的体素形状、外观、姿态同步学习；<br> - 通过 **空间潜变量相对姿态** 的重参数化，克服传统显式模型的逆向运动学困难；<br> - 在无标注单目视频上实现 **新视角合成** 与 **动作捕捉** 的提升。 |

### 2.4 医学影像诊断与分割  

| 编号 | 题目 | 核心贡献 |
|------|------|----------|
| **10** | *L‑SNet: from Region Localization to Scale Invariant Medical Image Segmentation* | - **可微分两阶段**：L‑Net 负责 **ROI 定位**（检测式），S‑Net 对校准 ROI 做细分；<br> - 引入 **ROI Recalibration Module** 消除两阶段训练的非同步性；<br> - 在公开数据集上优于传统 coarse‑to‑fine 方法，且计算开销几乎不变。 |
| **16** | *Deep Photo Scan: Semi‑Supervised Learning for dealing with the real‑world degradation in Smartphone Photo Scanning* | - 首次构建真实退化数据集 **DIV2K‑SCAN**；<br> - 通过 **Local Alignment** 降低微小错位；<br> - **多样化低层退化模拟 + Degradation Network** 生成伪扫描图，实现 **半监督** 学习，显著超越基线和工业产品。 |
| **17** | *Sample Efficient Learning of Image‑Based Diagnostic Classifiers Using Probabilistic Labels* | - 用 **概率标签**（专家先验）代替硬标签，提升小样本医学分类的 **准确率（+22%）** 与 **校准度**；<br> - 实验覆盖 **髋关节发育不良、脂肪肝、青光眼** 三个任务。 |
| **14**（同上） |（已在 3D 重建章节出现） | 同上，兼具医学分割意义。 |

### 2.5 大规模视觉‑语言表征学习  

| 编号 | 题目 | 核心贡献 |
|------|------|----------|
| **8** | *Scaling Up Visual and Vision‑Language Representation Learning With Noisy Text Supervision* | 同上（噪声 alt‑text、双编码器、对比学习），展示 **规模化** 能弥补 **噪声**，产生 SOTA 零样本检索与分类能力。 |
| **19** | *Less is More: ClipBERT …* | 同上（稀疏采样、端到端 Video‑Language），证明 **少量片段** 可替代 **全视频特征**。 |
| **25** | *Towards DeepSentinel: … Sentinel‑1 &‑2 …* | - 构建 **DeepSentinel**：多模态 SAR+光学 数据库，提供 **有标签/无标签** 数据；<br> - 用 **Tile2vec + self‑attention ResNet** 在 **土地覆盖分类** 上超过更深的 ResNet 与 VAE‑Contrastive 方案；<br> - 代码/数据公开，促进遥感 **传感器融合** 研究。 |

### 2.6 模型鲁棒性、对抗与正则化  

| 编号 | 题目 | 核心贡献 |
|------|------|----------|
| **9** | *Adversarially robust deepfake media detection using fused convolutional neural network predictions* | - 三种 CNN（VGG16、InceptionV3、XceptionNet） **融合预测**；<br> - 在 DFDC、DeepFake‑TIMIT（低/高质量）上分别达到 **96.5%、99%、91.88%**；<br> - 融合策略在 **对抗攻击** 下仍保持鲁棒。 |
| **18** | *High‑Performance Large‑Scale Image Recognition Without Normalization* | - 提出 **Adaptive Gradient Clipping**，训练 **Normalizer‑Free ResNet (NF‑ResNet)**；<br> - 小模型匹配 **EfficientNet‑B7**，大模型实现 **86.5% top‑1**（ImageNet），预训练 3·10⁸ 图像后 fine‑tune 达 **89.2%**；<br> - 训练速度提升至 **8.7×**，展示 **无需 BN** 亦可高效。 |
| **21** | *Adversarial Segmentation Loss for Sketch Colorization* | - 将 **panoptic segmentation** 产生的语义图引入 **对抗式分割损失**，兼容 **无配对**（unpaired）训练；<br> - 在 4 大数据集上 FID 提升 **最高 35 分**。 |
| **6**（可解释性） | 同上 | 提供 **Z‑score** 解释框架，帮助理解模型决策，间接提升模型可信度。 |

### 2.7 新数据集与标注资源  

| 编号 | 数据集 | 规模 / 特色 | 研究价值 |
|------|--------|--------------|----------|
| **5** | *ABOShips* | 含 9 类船舶、灯塔、漂浮物，标注精准；使用 **CSRT** 跟踪纠错；对四大检测器（Faster‑RCNN、R‑FCN、SSD、EfficientDet）进行迁移评估。 | 为 **海上/近海** 目标检测提供真实、多变环境基准。 |
| **26** | *K‑Hairstyle* | 50 万张高分辨率韩式发型图，附 **发型属性** 与 **分割掩码**； | 支持 **虚拟染发、发型迁移、风格分类** 等商业/科研应用。 |
| **
