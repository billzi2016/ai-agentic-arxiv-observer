# 2022-10-11 · cs.CV · Part 1/1

> 论文数：86 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑10‑11 cs.CV 研究动态报告  

## 1️⃣ 本日热点研究方向概览  

| 方向 | 论文数量 (≈) | 关键技术关键词 |
|------|----------------|----------------|
| **多模态感知 & 音视事件定位** | 3 | AudioCLIP、视频‑层次注意力、跨模态一致性 |
| **自监督 / 对比学习** | 5 | DenseCL++、MAM2、ViFiCon、OPERA、DeepMend |
| **Transformer 与全局建模** | 7 | Vision Transformer、FourierUp、Memory Transformer、FINE、SaiT、Curved Representation、UNet‑类融合 |
| **三维/几何感知 (姿态、重建、分割)** | 9 | 3D Human Pose、NeRF、Implicit Occupancy、点云 VoteNet、Shape Deformation、TetGAN |
| **医学影像 & 临床分析** | 6 | UGformer、Left‑Atrium Seg、医学‑姿态、跨域变形、细粒度放射、交叉模态不确定性 |
| **少样本 / 跨域适应** | 5 | CD‑FSL、SFUDA FER、Cluster‑pseudo‑label、TGDM、ME‑D2N |
| **目标检测 / 实例分割 (弱标注 & 集成)** | 5 | BoxTeacher、EnsembleMOT、TriangleNet、DCL‑Net、CLIS |
| **高效/低功耗视觉** | 4 | ISP‑less CV、Fast‑VQA、Deep Fourier Up‑Sampling、Sparse Token Pruning |
| **生成式 / 图像编辑** | 4 | X‑NeRF、FreGAN、Controllable Radiance Field、Style‑Guided Inference |
| **数据偏差 / 伦理评估** | 3 | 细粒度表情偏见、组织学标注变异、面部反欺骗偏差 |
| **新数据集与基准** | 6 | HM3DSEM、ViLPAct、MedVidCQA、X‑NeRF 多场景、Synthetic Power Analyses、Distance‑Map Landmark TRUS |

> **总体趋势**：  
> 1) **跨模态对齐**（音视、视觉‑语言、视觉‑无线）成为提升鲁棒性的核心手段；  
> 2) **神经隐式表示**（NeRF、Implicit Occupancy、Semantic Finder）在 3D 场景感知与导航中快速崛起；  
> 3) **全局频谱/空间建模**（FourierUp、Spectral Filter、Memory Transformer）被用于突破 CNN 本地感受野的瓶颈；  
> 4) **自监督视频预训练**通过显式运动预测（MAM2）显著压缩训练成本；  
> 5) **少样本/跨域学习**继续围绕 **伪标签、动态 Mixup、专家蒸馏** 进行创新；  
> 6) **医学影像**逐渐引入 **Transformer‑GCN‑Deformable‑卷积混合** 与 **不确定性建模**，提升跨扫描仪泛化；  
> 7) **数据偏差与标注质量**受到更多关注，尤其在组织学、表情识别与人脸反欺骗任务中。

---

## 2️⃣ 代表性工作及核心贡献  

### 2.1 多模态感知与音视事件定位  
| 论文 | 核心创新 | 任务与实验 |
|------|----------|------------|
| **AVE‑CLIP** (1) | 将 **AudioCLIP** 与 **多窗口 Temporal Transformer** 融合；提出 **多域注意力**（时间+特征）及 **事件引导注意力** 的后处理；采用三阶段对比微调、均值特征抽取与多尺度训练。 | Audio‑Visual Event (AVE) 定位；在公开 AVE 数据集上提升 **5.9 %** 平均准确率，创下新 SOTA。 |
| **Leveraging the Video‑level Semantic Consistency** (18) | 引入 **视频级语义一致性指导网络**：跨模态事件表示提取器 (CERE) 与 **视频级语义一致性增强器 (ISCE)**；新设计 **负对配对过滤损失** 与 **平滑损失** 用于弱监督。 | 同样在 AVE 数据集上实现 **全监督/弱监督双向突破**，提升 SOTA。 |
| **Audio‑Visual Event（通用）**  (暂无) | — | — |

> **解读**：这两篇工作显示，**从局部片段到全局视频级语义建模**能够显著补足对时间连续性的理解，是当前音视定位的主流趋势。

### 2.2 对比学习与自监督  
| 论文 | 创新点 | 实验表现 |
|------|--------|----------|
| **DenseCL++** (2) | 在 **DenseCL** 基础上引入 **密集负样本对**、跨视图正负配对及 **辅助重建任务**；系统性消融证明负样本构造对空间定位意义重大。 | COCO 多标签分类 **mAP 提升 3.5 % / 4 %**；COCO、VOC 分割 **mIoU 提升 1.8 % / 0.7 %**。 |
| **MAM2** (16) | **Masked Appearance‑Motion Modeling**：外观预测使用 **VQGAN 代码**，运动预测使用 **RGB‑difference**；采用 **Encoder‑Regressor‑Decoder** 三段式；训练 epoch 仅为 VideoMAE 一半。 | 在 Kinetics‑400、SS‑V2、UCF101、HMDB51 上分别得到 **82.3 % / 71.3 % / 91.5 % / 62.5 %**，表现领先。 |
| **ViFiCon** (44) | **视觉‑无线跨模态自监督**：把 RGB‑D 深度序列与 Wi‑Fi FTM 数据堆叠成图像；设计 **场景级同步预任务**；无需标注即可实现 **92.63 %** 的人与设备匹配。 | 真实环境中 25 帧窗口内实现高精度关联。 |
| **OPERA** (50) | **Omni‑Supervised Representation Learning**：统一 **全监督 + 自监督**，通过 **层次代理表征** 对每张图像生成多层次特征，分别施加不同监督；兼容 CNN 与 ViT。 | 在 ImageNet、ADE20K、COCO 等任务上均超过同类基线。 |
| **FreGAN** (38) | 将 **频率信息** 融入 GAN 生成，使用 **感知损失** 与 **频谱自监督约束**，特别强调 **高频细节** 在少数据情形下的保真。 | 在 <100 张训练图像的场景中显著提升生成质量，可直接叠加到已有正则化/注意力 GAN 中。 |

> **共性**：均通过 **额外的辅助任务或新颖的负样本构造** 来提升特征的空间/时间辨识能力，且 **训练成本显著降低**（如 MAM2 只需半 epoch）。

### 2.3 Transformer 及全局频谱建模  
| 论文 | 关键技术 | 亮点 |
|------|----------|------|
| **Deep Fourier Up‑Sampling** (10) | 在 **傅里叶域** 实现上采样：2‑D DFT → **维度增长规则** → 逆 DFT；可直接嵌入任意网络。 | 在检测、分割、去雨、去雾、超分辨等 5 项任务上均带来 **一致性提升**。 |
| **Global Spectral Filter Memory (GSFM)** (54) | 基于 **2‑D (逆)离散傅里叶变换** 的 **频谱记忆网络**；低频强化 Encoder，高频强化 Decoder；引入 **全局频谱过滤**。 | 在 DAVIS / YouTube‑VOS 上取得 SOTA，尤其在干扰目标多的帧中保持鲁棒。 |
| **Memory Transformers for full‑context 3D Medical Segmentation (FINE)** (25) | **双层 Memory Token**：局部 Patch‑Level 与全局 Volume‑Level；实现 **512×512×256** 体素级全注意力。 | 在 BCV 数据集上超越 CoTr、nnFormer，验证高分辨率 3D 分割的可行性。 |
| **SaiT** (81) | **稀疏自适应 Token Pruning**：训练时统一 dense/sparse，推理时依据输入自适应裁剪；配合 **知识蒸馏** 提升 token 选择。 | FLOPs 下降 **39‑43 %**、吞吐提升 **67‑91 %**，几乎无精度损失。 |
| **Curved Representation Space of Vision Transformers** (72) | 通过 **线性输入扰动** 研究 **penultimate 层表征轨迹**，揭示 Transformer 在小扰动下呈 **非线性/弯曲**，解释其 **鲁棒性 & 低置信度**。 | 为后续 **对抗防御** 与 **不确定性建模** 提供理论依据。 |
| **X‑NeRF** (7) | **显式 NeRF**：将稀疏 RGB‑D 视图转化为稀疏点云张量 → 3‑D 稀疏生成 CNN 完成 **显式辐射场**；不需运行网络进行渲染。 | 在极少、非重叠视角的多场景 360° 重建中显著优于隐式方法。 |

> **趋势解读**：**频谱/全局记忆机制** 正在突破传统卷积局部感受野的限制，尤其在 **高分辨率 3D 医疗**、**少视角重建** 与 **轻量化推理** 中显示出强大潜力。

### 2.4 三维姿态估计、点云与形状生成  
| 论文 | 方法 | 实验 & 贡献 |
|------|------|------------|
| **ACRNet** (6) | **Attention Cube Regression**：在每个视角构建三维注意力立方体，聚合表面注意点坐标进行 **实时 3D 姿态回归**。 | 在 ITOP 与自建 UBM 数据集上超越 SOTA，满足远程康复的 **高精度 & 低延迟** 需求。 |
| **CASAPose** (26) | 单阶段 **Class‑Adaptive‑Semantic‑Aware** 网络：利用语义分割解码器控制关键点识别；实现 **多物体、共享网络**，仅增加极少参数。 | 在多对象 occlusion 场景中击败现有方法；实现 **实时** 多对象 6D Pose。 |
| **DCL‑Net** (15) | 引入 **Feature Disengagement & Alignment (FDA)** 两模块实现 **部分‑到‑完整** 对应；配合 **confidence‑based pose refinement**。 | 在 YCB‑Video、LineMOD、Occlusion‑LineMOD 上均取得新 SOTA。 |
| **Prototypical VoteNet** (57) | **类原型** + **原型投票** 模块：利用基类几何原型帮助少样本新类检测；采用 **episodic training**。 | 两个新基准 FS‑ScanNet、FS‑SUNRGBD 上显著提升。 |
| **Neural Shape Deformation Priors** (58) | **Transformer‑based 局部潜码** + **连续空间变形函数**；从大规模非刚性变形数据学习隐式形状先验。 | 在 DeformingThing4D 上优于传统 ARAP 与最新神经方法。 |
| **TetGAN** (70) | 基于 **不规则四面体卷积**、池化、上采样的 **tetrahedral mesh 生成网络**；实现 **显式拓扑可变** 生成。 | 支持 **形状编辑、跨拓扑** 生成，展示潜在 CAD 应用。 |

> **共性**：强调 **跨视角/多模态融合**（ACRNet、CASAPose）以及 **类别原型/特征解耦**（Prototypical VoteNet、DCL‑Net）来缓解 **数据稀缺** 与 **复杂几何** 的挑战。

### 2.5 医学影像分割、临床分析与不确定性建模  
| 论文 | 创新 | 应用 & 结果 |
|------|------|--------------|
| **UGformer** (8) | 将 **Deformable Transformer** 与 **GCN Bridge** 融合进入 U‑Net 解码器；提升对 **不规则左心房与疤痕形状** 的捕获，同时实现跨 MRI 扫描仪的 **域适应**。 | 在 LAScarQS 2022 数据集上显著超越多项 SOTA。 |
| **Memory Transformer (FINE)** (25) | 双层 **Memory Token** 为 3D 医学体素提供全局交互；在 BCV 分割上突破 2D/3D 传统限制。 | 512³ 体积的全注意力成为可能。 |
| **Semantic Guided Human Matting (SGHM)** (14) | 先用 **轻量语义分割** 提供粗掩码，随后 **小型 matting 模块** 仅在 200 张标注下即可高质量抠图。 | 在多个基准上击败近期方法，成本极低。 |
| **Variability Matters** (12) | 大规模 **120 位病理学家** 标注对比实验，提出 **变异度度量**；发现 **高标注一致性**（即使样本少）可提升检测模型性能。 | 为组织学标注预算提供量化指导。 |
| **MAP: Multimodal Uncertainty‑Aware Vision‑Language Pre‑training** (28) | 将 **概率分布编码器 (PDE)** 投射所有模态为 **分布**，设计 **分布对比、分布掩码语言、分布图文匹配** 任务。 | 在检索、VQA、视觉推理等多模态任务上实现 SOTA。 |
| **Robust Human Matting via Semantic Guidance** (14) | 同上，已在报告中列出。 |

> **趋势**：**跨模态不确定性建模** 与 **图‑卷‑GCN 多域融合** 正成为医学影像分割提升跨设备、跨机构泛化的关键手段。

### 2.6 少样本 / 跨域适应  
| 论文 | 方法 | 关键实验 |
|------|------|----------|
| **ME‑D2N** (21) | 两个 **教师**（源域、目标域）→ **学生** 通过 **知识蒸馏**；加入 **Domain‑Specific Gate** 实现过滤每个 filter 属于哪一域。 | 在多域 Few‑Shot 场景中显著优于已有 CD‑FSL 方法。 |
| **TGDM** (32) | **Target‑Guided Dynamic Mixup**：利用 **DRGN** 动态生成源‑目标混合比例；三分支 **Mixup‑3T** 共同学习。 | 在 4 大跨域 Few‑Shot 数据集上均创下新纪录。 |
| **Cluster‑level pseudo‑labelling for SFUDA FER** (19) | **源自由**（Source‑Free）UDA：自监督
