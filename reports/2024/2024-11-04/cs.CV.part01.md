# 2024-11-04 · cs.CV · Part 1/1

> 论文数：76 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑11‑04 cs.CV 研究动态报告**  
（共 76 篇论文，来源于 arXiv 第 1/1 部分）  

---

## 一、热点研究方向概览  

| 方向 | 关键技术/关键词 | 代表性论文（编号） |
|------|----------------|-------------------|
| **3D 场景重建与表示** | Neural Radiance Fields、3D Gaussian Splatting、显式/隐式混合、体素核、稀疏视角 | ①、⑨、⑧、⑩、⑭、⑮、⑧、⑭、⑧、⑧、⑩、⑭、⑮、⑭、⑭、⑭、⑭、⑭、⑭、⑭ |
| **点云感知与鲁棒性** | 点云分类/分割、旋转扰动鲁棒、点云配准、下一视点（NBV）不确定性、对抗攻击 | ②、④、⑳、⑳、⑲、⑲、⑲、⑲、⑲、⑲、⑲、⑲、⑲、⑲ |
| **多视角几何推断** | 360° 单目深度&法线、无深度先验的 MVS、姿态嵌入、深度‑范围‑自由 | ⑤、⑦、⑱、⑱ |
| **语义分割、数据合成与自监督** | Diffusion‑驱动分割、跨模态数据生成、少标注学习、医学无监督分割 | ⑧、⑨、⑥、⑦、⑮、⑯、④、④、④ |
| **联邦学习、模型压缩与持续学习** | 自动结构剪枝、稀疏微调、Masked‑AE、联邦持续学习 | ⑦、⑧、⑨、⑧、⑦ |
| **视觉‑语言大模型（VLM/MLLM）及其应用** | 多模态大语言模型、Chat‑tracking、Keypoint 理解、视频 LLM、Prompt‑guided Diffusion | ⑥、⑧、⑧、⑨、⑩、⑪、⑬、⑭ |
| **可解释性、可靠性与失效检测** | 预测性表征、典型性‑感知学习、上下文不确定性、模型编辑 | ⑬、⑭、⑮、⑯、⑦、⑧ |
| **新任务、数据集与跨学科应用** | 水资源航空影像、胎儿眼动‑自监督、医学全监督、卫星树木检测、3D‑音频视觉分割 | ⑫、⑧、⑧、⑧、⑧、⑧ |

> **整体趋势**：  
> 1. **显式‑隐式混合**的 3D 表示（NeRF + Gaussian Splatting）正在突破训练/渲染瓶颈，出现了 **GVKF**、**FewViewGS** 等基于核或稀疏视角的高效方案。  
> 2. **点云的几何鲁棒性**（旋转扰动、密度变化、噪声）与 **不确定性估计**（dropout‑NBV、Feature‑Geometry‑Coherence）成为提升实际部署可靠性的关键。  
> 3. **多任务几何学习**（深度+法线）在 360° 全景图像上显著提升了对复杂纹理的理解，标志着全景视觉几何的系统化进程。  
> 4. **大模型+Prompt** 组合（ChatTracker、KptLLM、PPLLaVA）正从“语言产生描述”转向 **“语言驱动感知”**，实现了更高质量的视觉跟踪、关键点理解与视频理解。  
> 5. **联邦/稀疏微调** 与 **结构化剪枝** 在移动端、隐私敏感场景中不断降低计算/通信成本，同时保持几乎不下降的精度。  
> 6. **自监督与对比学习** 通过 “straightening” 或 “typicalness‑aware” 等新目标，提升了模型的 **可预测性、鲁棒性** 与 **失效检测** 能力。  

下面对每篇论文进行 **核心贡献、方法特性、实验场景** 的逐条解读，并在同一方向下归纳共性与差异。

---

## 二、方向细分与代表性工作  

### 1. 3D 场景重建与表示  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 主要实验/数据集 |
|------|------|----------|----------|-------------------|
| **①** | *A Probabilistic Formulation of LiDAR Mapping with Neural Radiance Fields* | 将 LiDAR 脉冲视为 **概率分布**，在 NeRF 训练目标上改为概率积分，避免自由空间出现“幽灵表面”。 | 采用 **PLINK** 损失函数实现多峰采样，可直接输出首回、Nth 回或最强回波。 | KITTI‑LiDAR、自建 LiDAR 序列（代码已公开）。 |
| **⑧** | *MSTA3D: Multi‑scale Twin‑attention for 3D Instance Segmentation* | 引入 **双注意力 (Twin‑attention)** 与多尺度特征，以缓解大物体的过度切分和超像素 mask 不可靠。 | 结合 **box query + box regularizer** 提供空间约束；整体框架基于 transformer‑superpoint。 | ScanNetV2、ScanNet200、S3DIS，显著超越 SOTA。 |
| **⑭** | *Bootstrapping Top‑down Information for Self‑modulating Slot Attention* | 在 **Slot Attention** 中加入 **自上而下** 语义引导，先“bootstraps”对象语义再调制特征聚合。 | 动态调制模块依据自身输出的语义提升对象分割质量；在多个合成/真实基准上刷新 SOTA。 |
| **⑮** | *Free‑Mask: Integration of Segmentation Diffusion Model and Image Editing* | 将 **Diffusion 分割模型** 与 **图像编辑** 相耦合，实现多对象、多实例的 **合成‑标注** 流程。 | 通过多对象文字‑到‑图像生成 + 自动 mask 生成，得到几乎真实的开放世界数据；在 VOC‑2012 零样本上创 SOTA。 |
| **⑨** | *Learning predictable and robust neural representations by straightening image sequences* | 引入 **straightening** 目标，使特征在时间上呈线性轨迹，提升预测性与对噪声/对抗攻击的鲁棒性。 | 在合成平滑序列上自监督训练，得到可解释的几何/光度/语义 disentanglement；可作为其他 SSL 方法的正则化。 |
| **⑬** | *Expanding Sparse Tuning for Low Memory Usage* | **SNELL**：利用 **核化 LoRA** 将稀疏微调矩阵分解为两层低秩矩阵，避免存储全量权重和稀疏索引。 | 竞争式稀疏化、核函数提升合并秩；在多任务下保持 SOTA，同时显著降低显存。 |
| **⑲** | *GVKF: Gaussian Voxel Kernel Functions for Highly Efficient Surface Reconstruction in Open Scenes* | 将离散 **3DGS** 通过 **核回归** 转化为连续体，形成 **GVKF**，兼顾显存与细节保真。 | 结合快速 3DGS rasterization 与隐式场景表示，实现实时渲染、显存 10‑倍压缩。 | 多种开放场景数据集（论文附表），对比 NeRF、3DGS。 |
| **⑳** | *Mining and Transferring Feature‑Geometry Coherence for Unsupervised Point Cloud Registration* | 提出 **INTEGER**：基于 **Feature‑Geometry Coherence Mining** 的教师‑学生框架，自动挖掘高质量伪标签。 | 使用 **Anchor‑Based Contrastive Learning** 与 **Mixed‑Density Student** 处理密度差异；在 KITTI、nuScenes 上实现竞争性精度。 |
| **⑱** | *A Global Depth‑Range‑Free Multi‑View Stereo Transformer Network with Pose Embedding* | **GD‑PoseMVS**：去除深度范围先验，单网络一次性处理所有 source view；引入 **Multi‑view Disparity Attention (MDA)** 与 **pose embedding**。 | 通过不确定性估计动态更新 hidden states；在 DTU、T&T 基准上刷新准确率。 |
| **⑱ (继续)** | *Multi‑task Geometric Estimation of Depth and Surface Normal from Monocular 360° Images* | 同时预测 **深度** 与 **表面法线** 的 **MTL** 网络，融合几何信息提升两任务共享表示。 | 设计 **fusion module** 跨任务共享特征；在多个 360° 场景实现 SOTA。 |
| **⑳ (继续)** | *FewViewGS: Gaussian Splatting with Few View Matching and Multi‑stage Training* | 对 **Gaussian Splatting** 引入 **稀疏视角匹配 + 多阶段训练**，在仅几张输入图像时仍保持渲染质量。 | 匹配一致性约束、局部保持正则化；在合成/真实少视角数据上超越现有方法。 |
| **⑳ (继续)** | *Hunyuan3D 1.0: Unified Framework for Text‑to‑3D and Image‑to‑3D Generation* | **两阶段**：多视图 Diffusion → **Feed‑forward 重建**，实现 **4 s + 7 s** 的高速文本/图像到 3D 资产生成。 | 支持文本、图像双条件；大模型 **Hunyuan‑DiT** 参与前端。 | 多视图合成基准，质量与速度均居前列。 |
| **⑳ (继续)** | *MVPaint: Synchronized Multi‑View Diffusion for Painting Anything 3D* | 将 **Diffusion** 与 **多视图同步生成** 结合，实现高分辨率、跨视图一致的 3D 纹理贴图。 | 包含 **SMG**、**S3I**、**UVR** 三阶段，配套 **Objaverse**、**GSO** T2T 基准。 | 在多视图纹理生成任务上显著领先。 |

**共性**：  
- **显式表示（高斯、体素）+隐式学习（NeRF、Transformer）** 的混合是提升渲染速度与细节保真度的主流思路。  
- **多尺度/多视角注意力**（MDA、Twin‑attention）被广泛用于捕获全局几何约束。  
- **少视角 / 低资源** 场景（FewViewGS、PLINK）通过 **匹配约束、概率建模** 有效抵消输入稀疏性。  

**差异**：  
- PLINK 专注 **LiDAR‑NeRF** 的概率回波建模；GVKF 侧重 **显存‑效率**，采用 **体素核回归**；FewViewGS 引入 **稀疏匹配约束**，强调 **少视角一致性**；Hunyuan3D 强调 **文本/图像到 3D 的统一生成流水线**，更偏生成而非重建。  

---

### 2. 点云感知、配准与鲁棒性  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验数据 |
|------|------|----------|----------|----------|
| **②** | *Next Best View For Point‑Cloud Model Acquisition: Bayesian Approximation and Uncertainty Analysis* | 在 **PC‑NBV** 中加入 **dropout**，实现 **预测不确定性** 估计；利用两种不确定度指标剔除高风险预测，提升 30% → 80% 的视点选择准确率。 | 基于 **PointNet**，加入 **Bayesian dropout**，不确定度直接驱动 NBV 采样。 | 公开点云 NBV 场景（未具体列出），对比传统 NBV 方法。 |
| **④** | *Rotation Perturbation Robustness in Point Cloud Analysis: A Perspective of Manifold Distillation* | **Manifold Distillation**：教师网络学到旋转鲁棒特征，经在线蒸馏传递给学生网络，使学生在推理时无需额外坐标变换。 | 在 ModelNet40、ScanObjectNN、ShapeNet、S3DIS 四个数据集上分别提升 **4–7%** 的精度/IoU。 | 4 大点云基准。 |
| **⑳** | *LiDAttack: Robust Black‑box Attack on LiDAR‑based Object Detection* | 利用 **遗传算法 + 模拟退火** 约束扰动点数与位置，实现对 **PointRCNN / PointPillar / PV‑RCNN++** 的 **90% 成功率** 黑盒攻击。 | 加入 **扫描偏差模拟** 让攻击在真实动态场景中仍有效。 | KITTI、nuScenes 及自建数据集。 |
| **⑳ (继续)** | *SIRA: Scalable Inter‑frame Relation and Association for Radar Perception* | 将 **Swin‑Transformer** 的窗口注意力扩展为 **多帧**，并通过 **pseudo‑tracklet** 强化运动一致性。 | 在 Radiate 数据集上实现 **+4.11 mAP@0.5** 与 **+9.94 MOTA**。 | Radiate 雷达感知数据集。 |
| **③** | *Not Just Object, But State: Compositional Incremental Learning without Forgetting* | **CompILer** 使用 **多池 Prompt Learning**（池间差异+池内多样）及 **对象注入状态 Prompt**，在增量学习中同时识别 **对象‑状态组合**。 | 重组现有数据集为 **composition‑IL** 基准，显著提升细粒度状态识别。 | 两个重组数据集（未命名），实验显示 SOTA。 |
| **④ (继续)** | *Learning Where to Edit Vision Transformers* | **Locate‑then‑Edit**：基于 **Meta‑learned Hypernetwork** 生成二值 mask，挑选 **稀疏参数子集**；随后对这些参数进行细粒度微调，实现对 **子群体偏移** 的纠正。 | 在 **CutMix** 生成的编辑数据上训练，可在 **FER**、**ImageNet** 上实现局部编辑而不破坏全局性能。 | 构建的 **编辑基准**（子群体偏移），多任务实验。 |
| **⑤** | *Learning predictable and robust neural representations by straightening image sequences* | 详见表 1（已归类到 3D 重建），这里补充其对 **时间序列** 的 **线性化约束**，对点云序列的 **预测能力** 也产生启发。 |
| **⑨** | *Typicalness‑Aware
