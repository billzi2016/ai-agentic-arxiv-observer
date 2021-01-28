# 2021-01-27 · cs.CV · Part 1/1

> 论文数：35 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑01‑27 **Computer Vision（cs.CV）** 当日研究动态报告  

> **报告原则**  
> - 完全依据摘要撰写，未出现的内容不做臆测。  
> - 专有名词、模型、数据集名称保持原文（英文）不译。  
> - 兼顾技术细节与科普解释，使非专业读者也能理解核心贡献。  
> - 结构化呈现：热点概览 → 细分方向 + 代表性工作 → 新颖方法概览 → 值得关注的趋势 → 数据集与基准。

---

## 1. 当日热点概览  

| 热点方向 | 涉及篇数 | 关键技术关键词 |
|----------|----------|----------------|
| **多视角/多模态感知与校准** | 5（[1]、[2]、[12]、[18]、[34]） | 视角多样性、光学防抖（OIS）补偿、事件相机junction、主动有效编码（AEC）、红外‑可见融合 |
| **目标检测与定位（异常/稀疏场景）** | 5（[1]、[3]、[12]、[13]、[31]） | 旋转框、中心‑头点、junction检测、CAM改进、手写文档二值化 |
| **人体姿态/动作/行为识别** | 7（[6]、[8]、[24]、[25]、[28]、[29]、[30]） | 多实例姿态、图卷积网络（GCN）、细粒度关节、语义引导生成、形状‑纹理偏差、瓶颈Transformer、零样本多标签 |
| **弱监督/少标注学习** | 4（[5]、[7]、[16]、[22]） | MPEG‑7特征+Naive Bayes/Decision Tree、递归检测‑跟踪、边标签图网络、预测不确定性 |
| **视觉‑语言、跨模态预训练** | 2（[26]、[15]） | Decoupled Encoder‑Decoder、Scheduled Sampling、实例检索综述 |
| **安全与鲁棒性** | 4（[20]、[27]、[28]、[29]） | 对抗样本检测、Euler视频放大、形状‑纹理分析、Transformer提升鲁棒性 |
| **新型数据集与基准** | 6（[1]、[3]、[11]、[31]、[24]、[35]） | micro‑PCB、FGSD2021、EEG/眼动视频摘要、LS‑HDIB、NTU‑X、腾讯游戏视频 |

> **整体趋势**：① **从单一视觉信号向多视角/多模态融合** 转变（如 OIS 补偿、事件相机 junction、红外‑可见融合）。② **对稀疏或弱标注数据的利用**（少样本、少标注、对抗鲁棒性）日益受到关注。③ **图结构与 Transformer 成为主流建模工具**（GCN、瓶颈 Transformer、空间‑通道 Transformer）。④ **大规模、细粒度数据集的构建仍是提升性能的关键**。

---

## 2. 细分方向与代表性工作  

### 2.1 多视角/多模态感知与校准  

| 编号 | 论文标题 | 主要贡献 | 方法要点 | 实验/数据 |
|------|----------|----------|----------|-----------|
| **[1]** | *On the Importance of Capturing a Sufficient Diversity of Perspective for the Classification of micro‑PCBs* | 提出 **13 类 micro‑PCB** 高分辨率数据集，标注 PCB 类型、旋转、视角；系统性分析 **训练视角多样性** 对分类准确率的影响。 | - 使用 **CNN** 与 **Homogeneous Vector Capsules (HVCs)** 对比；- 研究数据增强（旋转 vs. 视角）模拟能力。 | 实验表明：**HVC+多视角训练** 达到最高准确率。 |
| **[2]** | *DeepOIS: Gyroscope‑Guided Deep Optical Image Stabilizer Compensation* | 为 **光学防抖 (OIS)** 相机恢复 **陀螺仪可用性**，实现基于陀螺仪的图像对齐。 | 1）收集同步 **视频+陀螺仪** 数据； 2）将陀螺仪读数转为 **运动场**； 3）提出 **Fundamental Mixtures** 运动模型用于滚动快门； 4）训练 **CNN** 以补偿 OIS 产生的运动。 | 与非 OIS 相机对齐误差相当，显著优于纯图像‑基对齐。 |
| **[12]** | *e‑ACJ: Accurate Junction Extraction For Event Cameras* | 将帧‑基 **a‑contrario junction detector (ACJ)** 移植到 **事件相机**，能够直接在异步事件流中检测 **junction 位置、尺度、方向**。 | 基于 **a‑contrario** 统计模型，无需合成帧；直接在事件流上作稀疏搜索。 | 在公开事件数据集上保持高定位精度，并成功输出分支尺度与方向。 |
| **[18]** | *Self‑Calibrating Active Binocular Vision via Active Efficient Coding with Deep Autoencoders* | 通过 **Active Efficient Coding (AEC)** 框架，实现双目视觉的 **视觉表示、融合视差（vergence）和追踪（pursuit）** 同步学习。 | 使用 **深度自编码器** 学习感官表征；提出新版 **内在动机信号** 引导行为学习。 | 在模拟环境中展示了对视差与追踪的自适应校准能力。 |
| **[34]** | *FIRe‑GAN: A novel Deep Learning‑based infrared‑visible fusion method for wildfire imagery* | 首次系统评估 **DL 融合模型** 在 **火灾红外‑可见图像** 上的表现，并提出 **FIRe‑GAN** 改进生成的红外与融合图像质量。 | 选取三种最新 DL 融合网络，进一步在其中一网络加入 **GAN** 对抗训练。 | 在自建的火灾融合基准上提升了视觉细节保留与误报率。 |

**科普解释**：这些工作共同关注“**在真实世界中摄像头并不完美**”。无论是摄像头旋转、光学防抖、事件相机的稀疏事件，还是双目视差调节，研究者们都在**让机器更好地理解“从不同角度、不同传感器看同一场景”的信息**，并用深度网络或统计模型“补偿”那些导致图像失真的因素。

---

### 2.2 目标检测与定位（旋转/稀疏特征）  

| 编号 | 论文标题 | 主要贡献 | 方法要点 | 实验/数据 |
|------|----------|----------|----------|-----------|
| **[3]** | *Arbitrary‑Oriented Ship Detection through Center‑Head Point Extraction* | 提出 **CHPDet**：无需预设旋转 Anchor，直接利用 **中心‑头点** 表征船只方向，加入 **Rotated Gaussian kernel** 生成热图。 | - 使用 **Orientation‑Invariant Model (OIM)** 生成方向不变特征； - 利用目标尺寸先验进行后处理。 | 在新建 **FGSD2021** 数据集以及 **HRSC2016、UCAS‑AOD** 上取得 SOTA，能够区分船首尾。 |
| **[13]** | *Puzzle‑CAM: Improved localization via matching partial and full features* | 为 **弱监督语义分割** 提出 **Puzzle‑CAM**，通过 **拼图模块** 让局部 patch 与完整图像特征保持一致，提升 **CAM** 覆盖范围。 | 采用两个正则项约束 patch 与全图特征相似度，无额外参数。 | 在 **PASCAL VOC 2012** 上超过所有同类方法。 |
| **[31]** | *LS‑HDIB: A Large Scale Handwritten Document Image Binarization Dataset* | 构建 **超过 100 万** 手写文档二值化样本的大规模数据集，提供 **自适应阈值 + seamless cloning** 生成高质量 GT。 | - 通过两步技术自动生成二值化标注； - 对 8 种主流二值化网络进行大规模实验。 | 所有网络在 LS‑HDIB 上训练后，对未见数据的二值化性能显著提升。 |
| **[12]**（同上） | *e‑ACJ* | 直接在事件流中定位 **junction**，为后续 **图像匹配、运动分析** 提供几何信息。 | 同上 | 同上 |
| **[1]**（同上） | *micro‑PCB* | 通过 **HVC** 捕获子组件的等变性，提升细粒度 **PCB 类型** 分类。 | 同上 | 同上 |

**科普解释**：传统目标检测往往假设目标“正立”，而真实场景中的船只、电子元件甚至手写文字往往 **被旋转或只呈现局部特征**。这些工作通过 **中心点 + 方向点**、**热图生成**、**局部‑全局特征对齐** 等新方式，让模型能够 **在任意姿态下精准定位**，并在大型数据集上验证了有效性。

---

### 2.3 人体姿态 / 动作 / 行为识别  

| 编号 | 论文标题 | 主要贡献 | 方法要点 | 实验/数据 |
|------|----------|----------|----------|-----------|
| **[6]** | *Multi‑Instance Pose Networks: Rethinking Top‑Down Pose Estimation* | 解决 **单人‑假设** 的局限，提出 **MIPNet** 能在同一检测框内输出 **多个人体姿态**。 | - **Multi‑Instance Modulation Block (MIMB)** 自适应调节通道特征； - 参数高效。 | 在 **COCO**、**CrowdPose**、**OCHuman** 上分别提升 0.7‑9.1 AP，尤其在拥挤场景表现显著。 |
| **[8]** | *GaitGraph: Graph Convolutional Network for Skeleton‑Based Gait Recognition* | 首次将 **姿态骨架** 与 **GCN** 结合用于 **步态识别**（远距离生物识别），摆脱传统 **silhouette** 方法的细节丢失。 | - 采用 **姿态估计** 获得骨架； - 用 **GCN** 捕捉时空关系。 | 在 **CASIA‑B** 上达到模型‑基 SOTA。 |
| **[24]** | *NTU‑X: An Enhanced Large‑scale Dataset for Improving Pose‑based Recognition of Subtle Human Actions* | 在原有 **NTU‑RGBD** 基础上加入 **手指、面部关节**，形成 **NTU60‑X / NTU120‑X**，显著提升细粒度动作识别。 | - 对现有 SOTA 骨架网络进行改造以使用细粒度关节。 | 在新数据集上提升整体以及先前表现差的类别的准确率。 |
| **[25]** | *Syntactically Guided Generative Embeddings for Zero‑Shot Skeleton Action Recognition* | 提出 **SynSE**：利用语言 **词性（PoS）** 信息约束跨模态生成嵌入，实现 **零样本** 骨架动作识别。 | - 端到端生成视觉-语言联合嵌入； - 通过 **confidence‑based gating** 处理 GZSL。 | 在 **NTU‑60/120** 的 ZSL 与 GZSL 任务上超越所有基线。 |
| **[28]** | *Shape or Texture: Understanding Discriminative Features in CNNs* | 通过细粒度实验揭示 **CNN** 在 **形状 vs. 纹理** 的判别偏好，发现 **形状信息** 主要在 **前几轮训练** 中学习并集中在 **后层特征**。 | - 设计像素层级、特征层级的评估方法； - 区分形状与纹理贡献。 | 为后续网络设计（如提升形状感知）提供依据。 |
| **[29]** | *Bottleneck Transformers for Visual Recognition* | 将 **全局自注意力** 引入 ResNet **瓶颈块** 的后期三个阶段，形成 **BoTNet**，在 **目标检测、实例分割、图像分类** 均取得显著提升。 | - 只替换 **spatial convolution** 为 **self‑attention**； - 通过 **Engine‑/Transit‑cell** 思路实现高效计算。 | COCO Mask R‑CNN 取得 **44.4% Mask AP**；ImageNet Top‑1 84.7%（比 EfficientNet 快 1.64×）。 |
| **[30]** | *Generative Multi‑Label Zero‑Shot Learning* | 首次在 **多标签** 零样本学习场景下进行 **特征合成**，提出 **属性‑层、特征‑层、跨层** 融合策略。 | - 采用 GAN 合成多标签特征； - 通过 **cross‑level fusion** 提升 unseen 类别的辨识。 | 在 **NUS‑WIDE、Open Images、MS‑COCO** 上超过所有已公布方法；同样适用于 **零样本检测**。 |

**科普解释**：  
- **姿态估计**（pose）往往假设“一张图片里只出现一个人”，但 **拥挤、多人** 场景导致这种假设失效。**MIPNet** 用 “调制块” 能在同一框里同时输出多个人的关节坐标。  
- **步态识别** 过去依赖 **轮廓（silhouette）**，却会把背景噪声带入。**GaitGraph** 先把人转化为 **骨架点**（关节坐标），再用 **图卷积网络** 捕捉每个关节随时间的运动，得到更“纯净”的步态特征。  
- 细粒度动作（如手指动作）需要 **更多关节信息**，于是 **NTU‑X** 加入手指、面部关节，让模型能够辨别 **“弹吉他” vs. “打拳”** 这类细微差别。  
- **零样本学习** 想让模型识别从未见过的类别。**SynSE** 把动作的文字描述（动词/名词）拆成 **词性**，让模型学会 “动词+名词” 组合的语义，从而在没有视觉样本的情况下仍能推断动作。  
- **形状 vs. 纹理** 的实验告诉我们，**CNN** 更倾向于纹理，只有在早期训练时短暂学习形状，这对 **
