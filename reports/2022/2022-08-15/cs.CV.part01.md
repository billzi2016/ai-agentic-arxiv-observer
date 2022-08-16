# 2022-08-15 · cs.CV · Part 1/1

> 论文数：39 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑08‑15 **Computer Vision (cs.CV)** 研究动态报告  

> 本报告基于 arXiv 当日 39 篇 cs.CV 论文的标题与摘要，全面梳理热点方向、共性技术、各篇核心贡献以及潜在趋势。文中所有专有名词、模型、数据集均保留原英文形式，力求信息完整、可读且面向非专业读者。

---

## Ⅰ. 当日热点方向概览

| 序号 | 主要研究方向 | 代表性论文（标题） |
|------|--------------|-------------------|
| 1 | **6‑DoF 位姿估计 & 噪声消除** | Uni6Dv2: Noise Elimination for 6D Pose Estimation |
| 2 | **隐私保护与对抗攻击** | InvisibiliTee: Angle‑agnostic Cloaking …、A Multi‑objective Memetic Algorithm …、HEFT: Homomorphically Encrypted Fusion of Biometric Templates |
| 3 | **视频/时序表示与检索** | STAR‑GNN: Spatial‑Temporal Video Representation …、Unsupervised Video Domain Adaptation …、Action Recognition based on Cross‑Situational Action‑object Statistics |
| 4 | **稀疏标注与伪标签学习** | Learning Semantic Correspondence with Sparse Annotations、An Empirical Study of Pseudo‑Labeling for Image‑based 3D Object Detection |
| 5 | **轻量化/边缘模型** | Faster Attention Is What You Need … (AttendNeXt)、Conv‑Adapter: Exploring Parameter Efficient Transfer Learning for ConvNets |
| 6 | **3D 重建、几何感知与新视角渲染** | Adaptive Joint Optimization for 3D Reconstruction …、HoW‑3D: Holistic 3D Wireframe Perception …、UPST‑NeRF: Universal Photorealistic Style Transfer …、DM‑NeRF: 3D Scene Geometry Decomposition … |
| 7 | **医学影像与生物特征** | Automatic Landmark Detection … (Brain Cortex)、Where is VALDO? …、HEFT (生物特征同态加密) |
| 8 | **工业/安全应用** | Automatic Controlling Fish Feeding Machine …、Elderly Fall Detection …、WatchPed: Pedestrian Crossing Intention Prediction … |
| 9 | **生成模型与跨模态** | Memory‑Driven Text‑to‑Image Generation、Deepfake Detection using ImageNet models … |
| 10| **结构化视觉任务 (场景图、点云配准、SLAM 等)** | Context‑aware Mixture‑of‑Experts for Unbiased Scene Graph Generation、Global Consistent Point Cloud Registration …、BoW3D: Bag of Words for Real‑Time Loop Closing in 3D LiDAR SLAM |
| 11| **小样本学习 & 元学习** | Hierarchical Attention Network for Few‑Shot Object Detection …、Cross‑scale Attention Guided Multi‑instance Learning for Crohn’s Disease Diagnosis |
| 12| **数据压缩与预处理** | Crowd Counting on Heavily Compressed Images …、A Unified Image Preprocessing Framework For Image Compression |
| 13| **安全评测与竞赛** | SYN‑MAD 2022: Competition on Face Morphing Attack Detection … |

> 从整体上看，**噪声抑制、对抗隐私、端侧轻量模型、可微渲染、跨域适应**是本日最为集中的技术路线；而**医学/生物特征、工业自动化、SLAM**等应用层面的论文数量也在持续增长，表明 CV 技术正向多模态、真实场景迁移的方向深化。

---

## Ⅱ. 代表性工作细分解读

### 1. 6‑DoF 位姿估计 – **Uni6Dv2**
- **问题**：原始 Uni6D 采用统一 backbone 同时处理 RGB 与深度图，但在特征提取阶段会产生两类噪声（Instance‑Outside 来自背景像素、Instance‑Inside 来自深度传感器误差），导致姿态回归不稳。
- **方案**：两步消噪  
  1. **实例分割网络**先对 RGB 图进行实例级裁剪与遮罩，抑制 Instance‑Outside 噪声。  
  2. **轻量深度去噪模块**对裁剪后深度特征进行校准，降低 Instance‑Inside 噪声。  
- **结果**：在保持几乎相同推理速度的前提下，显著提升 6‑DoF 位姿精度，且对真实标注需求下降，减轻标注成本。  
- **意义**：展示了**统一特征 backbone+任务特定噪声处理**的有效组合，为后续多模态感知模型提供了降噪思路。

### 2. 隐私保护与对抗攻击
| 论文 | 目标 | 创新点 | 实验 |
|------|------|--------|------|
| **InvisibiliTee** | 通过可打印图案让穿戴者在多人追踪系统中“隐形”。 | ① **角度无关学习**：利用时尚数据集分割+几何扭曲，生成在任意相机角度下均有效的对抗图案；② **黑箱攻击**：无需访问检测模型内部，即可训练通用图案。 | 在数字与实体实验中，穿戴该 T‑shirt 后检测率显著下降。 |
| **A Multi‑object‑objective Memetic Algorithm for Auto Adversarial Attack Optimization Design** | 自动搜索针对防御模型的高效对抗攻击。 | ① 将攻击空间扩展为 **攻击算子、幅度、迭代次数、损失函数、攻击组合方式**；② 采用 **NSGA‑II + 局部搜索** 的多目标遗传算法；③ **代表数据筛选**（基于交叉熵排序）降低搜索成本。 | 在 CIFAR‑10/100、ImageNet 上实现更低的鲁棒性准确率，计算开销显著低于手工搜索。 |
| **HEFT** | 在 **全同态加密 (FHE)** 环境下完成生物特征模板的安全融合与匹配。 | ① 设计 **加密下的特征拼接、线性投影、归一化、匹配** 四步运算；② **数据打包与多项式近似** 解决 FHE 对非算术操作的缺陷；③ **FHE‑aware 投影学习** 抑制近似误差。 | 人脸+语音双模态在加密状态下匹配准确率提升 9–11% AUROC，特征维度压缩 16 倍，匹配一次耗时 884 ms（库 1024 大小）。 |

> 这三篇工作分别从 **物理世界对抗 (InvisibiliTee)**、**自动化攻击搜索 (Memetic)**、**加密安全融合 (HEFT)** 三个层面推动了视觉隐私与安全的前沿。值得关注的是：  
> - 对抗图案的**角度无关**学习思路可以迁移至其他可穿戴防护（如帽子、口罩）。  
> - 多目标进化搜索在 **攻击/防御共进化** 场景下具备天然的可扩展性。  
> - 同态加密实现端到端的 **生物特征隐私保护**，为法规合规的身份认证提供技术路径。

### 3. 视频/时序特征学习
- **STAR‑GNN**：在视频检索任务中，在多尺度 **格子特征图** 上插入可插拔的 **图神经网络 (GNN)**，节点对应不同粒度的区域，边权重捕获空间‑时间关联；使用 **检索三元组损失** 训练，形成一种 **动态注意力**，对动态/语义丰富的帧自动加权；在多项基准上实现 SOTA。  
- **Unsupervised Video Domain Adaptation for Action Recognition (TranSVAE)**：首次从 **解耦** 视角出发，将跨域视频差异拆分为 **静态（空间）** 与 **动态（时间）** 两部分，用 **Transfer Sequential VAE** 生成跨域视频，分别约束两类潜在因子；利用 **对抗学习** 消除时间域差异。实验在 UCF‑HMDB、Jester、Epic‑Kitchens 上均优于已有方法。  
- **Action Recognition based on Cross‑Situational Action‑object Statistics**：借鉴 **跨情境学习**（人类认知）概念，系统性分析 **动作‑对象共现** 的统计属性对模型泛化的影响，提出若干 **数据构造原则**（如多场景共现、多对象组合），并在控制实验中验证其能显著提升跨场景动作识别能力。  

> 共同点：**显式建模时间维度的结构信息**（图神经网络、VAE 解耦、统计共现）是提升视频检索与跨域迁移的关键；而 **无监督/自监督** 方式正逐步替代传统大规模标注。

### 4. 稀疏标注与伪标签学习
- **Learning Semantic Correspondence with Sparse Annotations**  
  - **目标**：在缺乏密集对应标注的情况下，提升语义对应 (dense semantic correspondence) 的质量。  
  - **核心**：教师‑学生框架生成密集伪标签；两种 **噪声抑制策略**：① 基于稀疏关键点的空间先验；② **损失驱动的动态标签选择**。  
  - **变体**：离线单教师 vs. 在线互教师。  
  - **结果**：在三个公开基准上刷新 SOTA。  

- **An Empirical Study of Pseudo‑Labeling for Image‑based 3D Object Detection**  
  - **目标**：评估 **伪标签** 在单目/多视图 3D 检测中的有效性，缓解标注成本。  
  - **实验**：在 KITTI‑3D 上，仅使用伪标签即可将 AP 提升 6.03，甚至在同等训练数据下超越直接使用真实标签的模型。  

> 这两篇工作表明 **稀疏/伪标签** 通过 **教师生成 → 噪声过滤 → 任务驱动选择** 的闭环，可显著降低标注依赖，尤其是对 **几何密集任务**（语义对应、3D 检测）具有实际价值。

### 5. 轻量化与参数高效迁移
- **AttendNeXt (Faster Attention Is What You Need)**  
  - 引入 **双重压缩注意力汇聚器 (Double‑Condensing Attention Condensers)**，在 **机器驱动的架构搜索** 框架下生成 **宏‑微结构**，实现 **>10×** 推理加速（相较于 FB‑Net C、MobileOne‑S1），模型体积 **≈1.4×** 小于 MobileNetV3‑L，且在 ImageNet 上 Top‑1 提升 1.1%。  
- **Conv‑Adapter**  
  - 针对 **ConvNet**（以及 Transformer）提出 **轻量参数适配层**，冻结预训练权重，仅学习 **3.5%** 参数即可在 23 项分类、检测、分割任务上匹配或超越全量微调；在少样本分类上平均提升 **3.39%**。  

> 两者的共通点在于 **保持主干网络不变，增加极少量可学习模块**，为 **边缘设备、快速迭代** 提供了可行路径。

### 6. 3D 重建、几何感知与新视角渲染
| 论文 | 任务 | 关键技术 | 成果 |
|------|------|----------|------|
| **Adaptive Joint Optimization for 3D Reconstruction with Differentiable Rendering** | 同时优化相机位姿、几何、纹理 | 基于 **可微分渲染**，统一误差函数；加入 **图像级对抗损失**；自适应交叉迭代策略提升收敛 | 在合成/真实 RGB‑D 数据上恢复细粒度几何与高保真纹理 |
| **HoW‑3D: Holistic 3D Wireframe Perception from a Single Image** | 单视图全局 3D 线框感知（包括不可见部分） | **ABC‑HoW** 基准 (12k 图像 + 3D 线框)；提出 **Deep Spatial Gestalt (DSG)**，先学习可见交点/线段，再依据 **Gestalt 原则** 推断 NLOS 结构 | 超越现有线框检测器，显著提升隐藏线段恢复，接近使用点云的模型 |
| **UPST‑NeRF: Universal Photorealistic Style Transfer of Neural Radiance Fields** | 将任意 2D 风格图像迁移到 3D 场景 | 两阶段：① 预训练 2D **Photorealistic Style Transfer**；② 用 **Voxel Feature 优化 + Hyper‑Network** 对 NeRF 进行风格迁移；渲染时使用 2D 风格网络约束 | 能对任意风格实现 3D 场景的全视角一致性风格化，视觉质量与一致性均优于现有 NeRF‑style 方法 |
| **DM‑NeRF: 3D Scene Geometry Decomposition and Manipulation from 2D Images** | 3D 场景几何分解、可编辑 | 在 **NeRF** 基础上加入 **Object Field**，为每个物体学习独立编码；设计 **逆查询** 以实现平移、旋转、形变等操作；无需 3D 标注 | 在三个数据集上实现 **重建 + 分解 + 操作** 的一体化 pipeline，首次展示了 **对象级编辑** 与 **碰撞/遮挡** 处理能力 |
| **Global Consistent Point Cloud Registration Based on Lie‑algebraic Cohomology** | 多视角点云全局配准 | 将误差消除转化为 **Poisson 方程** 求解；理论依据 **Hodge‑Helmholtz 分解**；基于常规 pairwise 注册 (ICP) 进行全局优化 | 在真实 RGB‑D 场景上实现快速、精确的全局一致配准 |

> 这些工作共同展现了 **可微渲染 + 隐式表示 (NeRF)** 作为统一框架的强大潜力，尤其在 **单视图推断不可见几何**、**跨视角风格一致**、**对象级编辑** 等新任务上取得突破。

### 7. 医学影像与生物特征
- **Automatic Landmark Detection and Registration of Brain Cortical Surfaces**  
  - 使用 **LD‑Net** 自动在皮层表面生成 **曲线型标记**，随后通过 **CP‑Net** 预测 **Beltrami 系数**，最后利用 **DBS‑Net**（Disk Beltrami Solver）生成 **准共形映射**，保证映射双射性。实现全自动、低时延的脑表面配准，为形态学分析提供新工具。  
- **Where is VALDO?**  
  - MICCAI 2021 赛题，聚焦 **小血管病变**（ENLARGED PERIVASCULAR SPACES、CEREBRAL MICROBLEEDS、LACUNES）检测与分割。12 支团队在多中心数据上竞争，结果显示 **EPVS 与 Microbleeds** 已取得可用水平，而 **Lacunes** 仍待突破。报告揭示了 **弱/噪声标签** 对小目标任务的影响。  
- **HEFT**（已在隐私章节提及）则将 **同态加密** 引入 **人脸、语
