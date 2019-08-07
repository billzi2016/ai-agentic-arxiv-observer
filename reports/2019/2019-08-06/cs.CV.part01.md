# 2019-08-06 · cs.CV · Part 1/1

> 论文数：37 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2019‑08‑06 cs.CV 每日研究动态报告**  
（共 37 篇论文，全文基于原始摘要撰写，未加入任何推测或杜撰内容）

---

## 一、当日热点方向概览

| 方向 | 代表性主题 | 关键技术 / 数据集 | 主要贡献 |
|------|------------|-------------------|----------|
| **开放集 / 零/少样本学习** | Open‑Set Domain Adaptation、Few‑Shot Object Detection、Generalised Zero‑Shot Learning、Meta‑Learning 检测对抗攻击 | Office‑31、Digit 数据集、ModelNet、CUB、AWA、自建 Few‑Shot 检测数据集 | 通过语义结构、attention‑RPN、分类器集成、元学习实现对未知/新类别的鲁棒识别 |
| **多模态 / 视觉‑语言** | ViLBERT、图像–文本对齐、图像说明中的语义‑几何图、Sketch‑Rendering GAN | Conceptual Captions、MS‑COCO、医学影像（Retina、CT、MRI） | 双流 Transformer 预训练、GCN‑驱动的语义–几何图、结构化草图约束提升跨模态生成质量 |
| **低层视觉与图像恢复** | 水下非刚性畸变恢复、盲去卷积、全局光照分解、边界感知显著分割、实时光照层分解 | Digit/Office‑31、ModelNet、NYUD‑v2、Make3D、TITAN X GPU | 将压缩感知、局部多项式光流、对比映射、稀疏先验等引入恢复管线，显著提升视觉质量与实时性 |
| **结构化特征学习 & 多视图/集合** | 多视图 3D 检索、图像集合 Riemannian 描述子、Multi‑View Deep Subspace Clustering | ModelNet10/40、ShapeNetCore55、多个图像集合基准 | 多几何模型融合、n‑gram 视图编码、HSIC 多样性正则，实现更强的跨视角辨别力 |
| **高效轻量模型 / 边缘部署** | Full‑Stack Filters、Fast Multi‑Object Tracking Ensemble、ARCF UAV 跟踪、Fast CNN‑Based Building Defect Detection | Mobile/Edge 场景、UAV123、UAVDT、DTB70、VGG‑16/ResNet‑50/ Inception | 通过全栈滤波、二进制掩码、模型集成等手段在保持精度的前提下降低计算/存储需求 |
| **鲁棒学习（噪声、偏差、半监督）** | 噪声标签自学习、半监督皮肤检测、半监督深度估计、对抗攻击的元学习检测、数据偏差的 X‑ray 报告生成 | Clothing1M、Food101‑N、NYUD‑v2、Make3D、CIFAR‑10/MNIST/Fashion‑MNIST | 采用自监督、互指导、对比训练、校准集成等策略，有效缓解标签噪声和数据偏差问题 |
| **解释性 & 可视化** | Softmax‑Gradient LRP、AttentionBoost、Teacher‑Student 半监督关键点、RAPD 自动检测 | 经典图像分类、腺体分割、面部关键点、瞳孔反射 | 通过自适应加权、梯度‑层归因、老师‑学生交互，提高模型可解释性与难点像素学习效率 |
| **几何/定位任务** | 相机重定位、道路网络提取、相机姿态图、点集配准、目标检测‑GCN 加强 | 7‑Scenes、Oxford RobotCar、SpaceNet、OpenStreetMap、COCO | 融合局部序列信息、图卷积、全局姿态图优化，实现更准确的定位与路网构建 |

---

## 二、代表性工作详细拆解

### 1. 开放集域适应 & 零/少样本学习
| 论文 | 任务场景 | 方法亮点 | 评估数据 |
|------|----------|----------|----------|
| **[1] Attract or Distract: Exploit the Margin of Open Set** | Open‑Set Domain Adaptation（部分共享类 + 未知类） | 两大模块：① **Semantic Categorical Alignment** 将目标已知类质心与源对齐；② **Semantic Contrastive Mapping** 将未知类推离决策边界 | Digit 数据集、Office‑31 |
| **[12] Few‑Shot Object Detection with Attention‑RPN and Multi‑Relation Detector** | 少样本目标检测（仅几张标注） | **Attention‑RPN** 引入支持集‑查询相似性；**Multi‑Relation Detector** 融合多种关系特征；**Contrastive Training** 抑制背景误检；提供 1000 类专属少样本检测数据集 | 新建 Few‑Shot 检测数据集 |
| **[13] Generalised Zero‑Shot Learning with a Classifier Ensemble over Multi‑Modal Embedding Spaces** | GZSL（同时分类已见/未见类） | 同时使用 **visual、semantic、joint** 三个嵌入空间进行 **分类器集成**；加入 **校准（calibration）** 过程缓解模型选择偏差 | CUB、AWA1/2、SUN |
| **[24] MetaAdvDet: Towards Robust Detection of Evolving Adversarial Attacks** | 对抗样本检测（少样本新攻击） | **元学习双网络框架**：任务专用网络 + 主网络交替学习；少样本协议下在 CIFAR‑10、MNIST、Fashion‑MNIST 上实现领先 | CIFAR‑10、MNIST、Fashion‑MNIST |
| **[14] Consensus Maximization Tree Search Revisited** | 鲁棒模型拟合（RANSAC‑类） | ① 去除 **非相邻层冗余路径**；② 新的 **维度‑不敏感分支剪枝**；提升 **A\*** 搜索效率，使更大规模问题可解 | 典型几何拟合基准 |

> **共性**：都围绕 **“如何在缺乏完整标注或面对未知类别时保持判别能力”** 设计新型对齐、注意力或集成策略；**区别**在于 **目标层次**（分类 vs 检测）、**使用的先验**（语义结构、元学习）以及 **实验规模**（小数据集 vs 大规模公开基准）。

### 2. 多模态与视觉‑语言
| 论文 | 任务 | 创新点 | 关键实验 |
|------|------|--------|----------|
| **[26] ViLBERT** | 视觉‑语言预训练 & 多任务迁移（VQA、VRR、Referring Expression、图像检索） | **双流 Transformer**（视觉、文本分支）并通过 **co‑attentional** 层交互；在 **Conceptual Captions** 上大规模自监督预训练 | 在四个下游任务上全部获 **SOTA** |
| **[21] Aligning Linguistic Words and Visual Semantic Units for Image Captioning** | 图像描述 | 构建 **语义图** 与 **几何图**（节点为对象、属性、交互）并用 **GCN** 编码；**层级注意力** 先决定词类别，再定位对应视觉单元 | MS‑COCO 章节指标均优 |
| **[30] SkrGAN: Sketching‑rendering Unconditional GAN for Medical Image Synthesis** | 医学图像合成（Retina、X‑Ray、CT、MRI） | 引入 **Sketch Guidance Module** 生成结构草图 → **Color Render Mapping** 融入纹理；模拟人类 **描线‑着色** 过程 | 各模态合成质量均超前，且提升下游分割表现 |

> **趋势**：从“任务特定模型”转向 **跨任务、跨模态的共享表征**（ViLBERT、GCN‑图结构），并在医学合成中加入 **结构先验**（草图），体现 **先语义后纹理** 的生成思路。

### 3. 低层视觉恢复与光照分解
| 论文 | 目标 | 方法核心 | 实验结果 |
|------|------|----------|----------|
| **[3] Restoration of Non‑rigidly Distorted Underwater Images** | 水下非刚性畸变视频恢复 | ① 利用 **稀疏 3D DFT** 表示水面流动 → **压缩感知** 求解未追踪点的运动场；② **PEOF**（局部多项式光流）快速估计；③ **两阶段 CS + PEOF** 兼顾结构与视觉质量 | 在多个水下基准上优于现有算法；PEOF 单独已可超越多数方法 |
| **[7] Real‑Time Global Illumination Decomposition of Videos** | 视频直接/间接光照层分离（实时） | 采用 **稀疏先验** + **非线性方程组**；通过 **交替数据并行优化** 求解 **直接光、间接光、基底反射色**；实现 **实时帧率** 并提供编辑功能 | 与最先进方法在质量与速度上均有提升 |
| **[9] Contour Loss: Boundary‑Aware Learning for Salient Object Segmentation** | 显著目标分割 | 新损失 **Contour Loss** 直接使用 **对象轮廓** 引导网络；**HGAM**（层次全局注意力模块）捕捉全局显著性 | 在 6 大基准上跑出 **SOTA**，实时 26 fps（Titan X） |
| **[23] Neural Blind Deconvolution Using Deep Priors** | 盲去卷积（图像 + 模糊核） | 两个 **生成网络**：① **非对称 AutoEncoder** 产生清晰图像；② **FCN + SoftMax** 输出非负归一化模糊核；通过 **零样本自监督** 优化实现 **SelfDeblur** | 在 Benchmark 与真实模糊图像上均显著超越传统 MAP 与深度去模糊方法 |

> **共性**：均通过 **显式物理先验**（稀疏/光流/稀疏光照方程）与 **深度生成模型** 的结合，突破了单纯数据驱动的局限，实现 **实时或近实时** 的高质量恢复。

### 4. 多视角/集合特征学习
| 论文 | 场景 | 方法 | 数据集 |
|------|------|------|--------|
| **[4] Multiple Riemannian Manifold‑valued Descriptors …** | 视频图像集合分类（人脸、物体、情感、动态场景） | 同时提取 **协方差矩阵、线性子空间、Gaussian 分布**；用 **Riemannian kernel** 映射至 Hilbert 空间 → **多核度量学习** 融合并降维 | 四大公开集合数据 |
| **[6] View N‑gram Network for 3D Object Retrieval** | 多视图 3D 检索 | 引入 **视图 n‑gram**（重叠子序列）捕获视图间空间关系；避免单纯池化或 RNN 的效率/信息缺失 | ModelNet10/40、ShapeNetCore55 |
| **[11] Multi‑view Deep Subspace Clustering Networks** | 多视图子空间聚类 | 两层网络：**Dnet** 学习视图特有自表示，**Unet** 学习通用自表示；加入 **HSIC** 多样性正则 + **Universality** 对齐 | 多视图聚类基准（未指明） |

> **趋势**：从单一几何模型转向 **多模态几何融合**（Riemannian 多核）与 **序列化视图建模**（n‑gram），提升跨视角辨识度，且在大规模 3D 检索上保持高效。

### 5. 边缘与实时模型压缩
| 论文 | 目标 | 创新点 | 性能 |
|------|------|--------|------|
| **[15] Full‑Stack Filters to Build Minimum Viable CNNs** | 极轻量 CNN（边缘） | 设计 **Full‑Stack Filter** + **二进制掩码**（正交约束）生成大量子滤波器；仅保存少量全栈滤波器即可维持同等特征图体积 | 各基准显示 **可比精度** 且显著降低存储/计算 |
| **[31] A fast multi‑object tracking system using an object detector ensemble** | 多目标跟踪（实时） | 多检测器 **轮流每 f 帧** 运行形成 **ensemble**，显著降低单帧检测开销 | MOT16 上速度最高，精度仍保持可接受 |
| **[25] Learning Aberrance Repressed Correlation Filters for Real‑Time UAV Tracking** | UAV 视角目标跟踪 | 引入 **Aberrance‑Repressed Correlation Filter (ARCF)**，通过限制响应图变化速率抑制异常 | 在 UAV123/UAVDT/DTB70 上超越 20 种 SOTA 追踪器，实时运行 |

> **共性**：通过 **结构化稀疏/掩码** 或 **模型集成**，在保证精度的前提下极大压缩计算量，满足 **移动端/无人机** 场景的实时需求。

### 6. 鲁棒学习（噪声、偏差、半监督）
| 论文 | 任务 | 方法要点 | 数据 & 成果 |
|------|------|----------|--------------|
| **[22] Deep Self‑Learning From Noisy Labels** | 分类（噪声标签） | **自学习循环**：网络自行产生可信标签并迭代优化；不依赖噪声分布假设或额外干净数据 | 在 **Clothing1M**、**Food101‑N** 上各超越同类方法 |
| **[10] Semi‑supervised Skin Detection by Network with Mutual Guidance** | 皮肤检测（半监督） | **双任务网络**：共用编码器 + 两个解码器（皮肤/身体）；互为输出的 **相互指导** 提升弱标注效果 | 超越现有皮肤检测 SOTA |
| **[20] Semi‑Supervised Adversarial Monocular Depth Estimation** | 单目深度（少标注） | **生成器 + 双判别器**（图‑深度对、仅深度）形成 **对抗学习**；利用大量无标注单目图像 | 在 NYUD‑v2、Make3D 上提升 SOTA，且能跨域迁移 |
| **[24] MetaAdvDet** | 对抗攻击检测（少样本） | **双网络元学习**：任务专用网络学习已有攻击，主网络快速适应新攻击 | 少量新攻击样本即可实现高检测率 |
| **[19] Addressing Data Bias Problems for Chest X‑ray Image Report Generation** | 医学报告生成（正常/异常偏差） | **双 LSTM** 分别生成 **异常句** 与 **正常句**（层次结构），提升报告多样性并降低 BLEU 下降 | 分析显示更高句子独特性，有助指标改进 |

> **核心思路**：通过 **自监督、互指导、对抗或元学习**，让模型在 **噪声/偏差/标注不足** 环境下仍能学习可靠特征。

### 7. 解释性、注意力与交互学习
| 论文 | 任务 | 方法概述 | 亮点 |
|------|------|----------
