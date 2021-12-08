# 2021-12-07 · cs.CV · Part 1/1

> 论文数：52 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑12‑07 计算机视觉（cs.CV）研究动态报告  
**文献总量：52 篇**（按照主题划分、共性概括，再逐篇阐释核心贡献、方法要点、实验与应用方向），力求让非专业读者也能把握本日的技术前沿。

---

## Ⅰ. 热点方向概览  

| 方向 | 代表性技术关键词 | 主要研究意义 |
|------|-------------------|--------------|
| **多视角几何与高效求解** | Homotopy Continuation (HC)、GPU 并行、4‑view 三角化、Trifocal pose、Voxelized 3D Feature Aggregation (VFA) | 解决传统代数消元在复杂多视图问题上的效率/数值不稳定，利用并行 GPU 与体素化投影提升精度与速度。 |
| **弱标注/自监督标注** | Box‑supervised level set、Self‑labeling (Gram‑SLD)、Activation‑to‑Saliency (A2S)、Feedback‑saliency (SalFBNet)、Gaussian map | 通过几何模型、能量函数或合成伪标签降低对像素级标注的依赖，推动大规模高分辨率遥感 / 医学 / 3D 扫描的自动标注。 |
| **3D 表示、点云生成与压缩** | Point Diffusion‑Refinement (PDR)、Conditional Point Diffusion, StyleGAN‑guided synthetic faces (SymFace)、TP‑Net、Variance‑aware weight init、Low‑rank tensor decomposition | 从噪声扩散、可控的潜空间编辑、对称结构到张量分解，覆盖点云完整化、实时物体动力学预测、模型压缩三大需求。 |
| **NeRF 与 3D‑aware 生成** | CG‑NeRF、Ref‑NeRF、Differentiable Gaussianization Layers | 将条件（文本/图像）或反射光照引入 Neural Radiance Fields，提升可控性、对金属光泽建模以及逆问题求解的鲁棒性。 |
| **Vision Transformer（ViT）及其安全性** | Patch‑wise Adversarial Removal (PAR)、Bootstrapping ViTs、GLIP、Grounded‑language‑image pre‑training | ① 通过局部噪声压缩提升 ViT 在黑盒攻击下的评估；② 通过 CNN‑inductive‑bias 让 ViT 免除大规模预训练；③ 把检测/短语对齐统一进 ViT 框架，增强跨模态语义理解。 |
| **Few‑Shot / 零样本学习** | 动态卷积核 (Dynamic Kernels)、K‑Prop (Sparse Graph Propagation) | 通过任务‑感知的参数生成或稀疏图结构的标签传播，实现在极少样本情况下的快速适应。 |
| **自监督视频表征** | Temporal Contrastive Graph (TCGL)、AimCLR (Skeleton), Time‑Equivariant Contrastive Learning, Suppressing Static Visual Cues (SSVC), ViewCLR, Cross‑Modal Manifold Cutmix (CMMC), auxSKD | 关注时间信息保留、极端数据增强、跨模态混合等手段，提升在无标签大规模视频上学习到的时空特征质量。 |
| **动作/行为检测与时序建模** | Dual Context Aggregation (DCAN)、MS‑TCT (Multi‑Scale Temporal ConvTransformer) | 在长时序、密集标签的场景中引入多尺度图结构或特征混合，以捕获细粒度的动作起止与交叉行为。 |
| **跨模态/多源融合** | CMA‑CLIP、Vision‑Cloud Fusion for ADAS、Polarimetric Pose, Multi‑modal NeRF, Multi‑view 3D detection | 将图像、文本、深度、RGB‑ToF、极化信息等多源信号统一建模，提升复杂场景下的定位、检测与感知能力。 |
| **安全/鲁棒性检测** | ADD (low‑quality deepfake detection)、Saliency‑Diversified Deep Ensemble、Vehicle Trajectory Attack, DeepFace‑EMD、Fundamental Classifier Sensitivity | 从频域蒸馏到对抗样本、从集合多样性到基于 Earth Mover’s Distance 的细粒度比对，针对压缩、遮挡、OOD 等真实威胁提出新防御。 |
| **综述/基础理论** | Intrinsic Images Survey、Presentation Attack Survey、Fundamental Sensitivity Proof | 为后续工作提供系统化的概念框架与理论上限认识。 |

---

## Ⅱ. 代表性工作细分（按方向展开）

### 1. 多视角几何求解与 GPU 加速  
- **[1] GPU‑Based Homotopy Continuation for Minimal Problems**  
  - 传统多视图几何（5‑point 位姿、消元模板）在高阶或多视角情况下会出现数值不稳、求解慢的问题。作者把 **Homotopy Continuation (HC)** 迁移到 **GPU 并行**，在多项式基准上实现最高 26× 加速。GPU‑HC 能直接求解 **4‑view 三角化** 与 **未知焦距的三视图姿态估计**，这些问题在消元模板中难以构建。  
  - **意义**：为复杂几何问题提供一种“即插即用”的求解器，降低手工代数推导门槛。

- **[3] Voxelized 3D Feature Aggregation for Multiview Detection (VFA)**  
  - 传统多视角检测把 2D 特征直接 homography 投影到地面平面，忽略物体高度导致 **投影失真**。VFA 先对 **3D 空间做体素化**，再把体素投影到每个相机视图并关联相应的 2D 特征，实现 **同一垂直线的特征聚合**。加入 **Oriented Gaussian Encoding** 以匹配不同对象的地面形状（人 vs. 牛）。  
  - **实验**：在四个数据集（包括新建的 MultiviewC）上，VFA 在 2D 与 3D 多视角检测任务上均接近或超过最先进方法。  

**共同点**：均针对 **多视角信息融合** 的根本误差（几何误差或投影失真）提出了更“物理感知”的解法；都在 **GPU/并行** 环境下实现了实用速度。  

**技术亮点**：  
- HC‑GPU：把数值求根问题变为高并行度的路径追踪；  
- VFA：从 **2D → 3D → 2D** 的闭环，显式考虑 **高度维度**，并用 **方向高斯** 编码提升形状匹配。

---

### 2. 弱标注、自动生成与自监督标签  

| 论文 | 关键思路 | 适用任务 | 实验亮点 |
|------|----------|----------|----------|
| **[2] Deep Level Set for Box‑supervised Instance Segmentation** | 将 **水平集能量函数** 直接嵌入网络，使用 **仅盒子标注** 驱动曲线进化；避免对像素‑级对偶关联的噪声 | 航拍高分辨率遥感图像的实例分割 | 在高分辨率航拍数据上显著超越最先进的 box‑supervised 方法。 |
| **[24] Gram‑SLD (Self‑Labeling Detection)** | 用 **Gram loss** 构造两条独立视图，结合 **关键样本挑选 + 自动标注**，实现 **5% 有标注** 条件下仅 **<2% mAP 损失** | 通用目标检测（厨房、室内、数据集） | 在 GMU Kitchen、Active Vision、BHID‑ITEM 数据集均验证。 |
| **[26] Activation‑to‑Saliency (A2S)** | 两阶段：① 将 **无监督网络的激活** 转为单一激活图并用 **Adaptive Decision Boundary** 生成高质量伪标签；② **自我矫正学习** 用轻量 Res‑Attention 结构训练检测器 | 完全无监督显著目标检测 | 训练仅 3000 张图像 1 小时即可达到 SOTA 水平，速度提高 30×。 |
| **[29] SalFBNet (Feedback‑based Saliency)** | 引入 **递归反馈路径**（高层特征回流低层），并利用 **伪显著数据** 预训练，再在真实眼动数据上微调；提出 **sFNE loss** 区分 Fixation / Non‑Fixation | 显著目标检测 | 参数更少且在公共基准上竞争力强。 |
| **[30] Gaussian Map Predictions for 3D Surface Feature Localization** | 用 **Gaussian map** 替代 **density map** 直接从关键点生成概率热图；结合 **GNet（改进 UNet）** 对 3D 球形物体（草莓）表面特征计数 | 3D 表面计数（农业表型） | 相比密度估计提升计数精度，验证在公开草莓 3D 扫描数据集上优于 SOTA。 |
| **[31] Dilated Convolution with Learnable Spacings (DCLS)** | 在 **空洞卷积** 中把 **间距参数** 设为可学习（通过插值求梯度），保持参数量不变却显著扩张感受野；在 **ResNet‑50** 与 **ConvNeXt** 中验证 | 图像分类、鲁棒性任务 | 在 ImageNet‑1k 上同等参数量提升准确率，且对 ConvNeXt 采用 depthwise 版本时几乎不影响吞吐。 |

**共性**：**以更少的标注或合成的伪标签** 为驱动，配合 **几何/能量约束** 或 **反馈机制** 获得高质量训练信号。**趋势**：从“手工密集标注→几何约束的自标注→深度反馈”逐层升级，显著降低标注成本的同时提升模型细粒度表现。

---

### 3. 3D 点云、姿态与模型压缩  

| 论文 | 贡献要点 | 数据集 / 应用 |
|------|----------|---------------|
| **[8] A Conditional Point Diffusion‑Refinement (PDR)** | ① 用 **DDPM** 生成 **均匀稠密** 的粗糙点云（通过 MSE 直接对齐），② **RFNet** 细化；提出 **双通路** 结构提升特征提取与空间操作；加速 DDPM 迭代 **50×** | ModelNet、ShapeNet 等点云完备基准 |
| **[23] Generation of Non‑Deterministic Synthetic Face Datasets** | 基于 **StyleGAN** 潜空间的 **PCA 方向** 生成 **同一身份的多样化样本**；用 pre‑trained 人脸识别模型控制相似度；构建 **SymFace**（77k 张、26k ID） | 生物特征测试、隐私合规 |
| **[28] Flexible Networks for Learning Physical Dynamics of Deformable Objects** | **TP‑Net**：使用 **全局特征** 而非局部，直接对 **无序点集序列** 进行学习，解决真实传感器点云顺序不一致的问题；实现 **实时预测** | 合成与真实柔体数据集 |
| **[33] Variance‑Aware Weight Initialization for Point Conv Nets** | 为 **点卷积网络** 提出 **方差感知初始化**，可在 **无 BatchNorm** 情况下保持收敛，克服小批量训练的难题 | 在 PointNet++/DGCNN 系列上验证 |
| **[27] Low‑rank Tensor Decomposition with Funnel Regularization** | 使用 **Funnel 正则** 引导低秩分解，整体优化 **全网络** 而非逐层；在 ResNet‑18 上实现 **>2×** 计算加速，Top‑1 下降 <0.7% | ImageNet‑2012、CIFAR‑10/100 |

**共性**：针对 **3D/点云稀疏、顺序不确定** 与 **模型体积/计算瓶颈** 两大痛点，分别从 **生成/合成**、**结构设计** 与 **压缩/初始化** 方向提供解决方案。**新趋势**：  
- **噪声扩散+细化**（PDR）已经在点云完备中取得显著加速；  
-
