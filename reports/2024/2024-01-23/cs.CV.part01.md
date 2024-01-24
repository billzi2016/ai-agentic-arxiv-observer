# 2024-01-23 · cs.CV · Part 1/1

> 论文数：53 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑01‑23 计算机视觉（cs.CV）研究动态报告**  
*共计 53 篇论文（第 1/1 部分）*  

---

## Ⅰ. 当日热点方向概览  

| 热点方向 | 关键技术/模型 | 主要应用场景 | 代表性论文（编号） |
|---|---|---|---|
| **3D 感知与重建** | NeRF、3D Gaussian Splatting、投影矩阵‑BEV、逆矩阵‑VT3D、逆渲染、深度‑RGB 融合 | 行星探测、自动驾驶、手术内镜、虚拟人像、场景编辑 | 1、4、10、20、21、30 |
| **多模态视频/新闻理解** | 视频‑语言大模型、长时空 Transformer、训练‑free 框架、跨模态对齐 | 新闻自动摘要、手术视频分析、动作预测、动作识别 | 2、7、12、40 |
| **视觉‑语言模型（VLM）偏差与提升** | 长尾概念统计、检索增强学习、REAL、REAL‑aug、CLIP‑SAM 协作 | 零‑shot分类、图像生成、异常检测 | 5、25、46 |
| **轻量化/高效网络结构** | 小卷积核‑ShiftwiseConv、卷积初始化‑ViT、深度可分离卷积‑Projected GAN、Swin‑SIAF 交互分割 | 边缘设备、实时渲染、交互式分割 | 28、17、52、14 |
| **自监督 / 少样本 / 半监督域适应** | AdaEmbed、NCLR、TD²‑Net、DatUS²、FA‑Unmix、Self‑Supervised ViT Segmentation | 领域迁移、跨传感器对齐、稀疏标签分割、光谱解混 | 3、10、13、32、24、19 |
| **生成模型安全与可控** | RAW 水印框架、Faster Projected GAN、CCA 多代理生成、ClipSAM 零‑shot异常分割 | AI 生成内容版权保护、少样本图像合成、可解释生成 | 53、52、45、25 |
| **协同感知与通信效率** | PragComm、Pragmatic 消息选择、Pragmatic 传输、PragComm、Pragmatic Collaboration | 自动驾驶车间协同、V2X、嵌入式感知 | 26、35 |
| **特定任务新方法** | 3D 占用预测‑InverseMatrixVT3D、Garment Transfer‑Distillation、视频息肉分割‑MAST、交互式 VOS‑IDPro、视频目标追踪‑SBT、Skeletonization‑Coverage Axis++ | 自动驾驶、虚拟试衣、胃肠内镜、视频编辑、目标跟踪、几何骨架 | 4、6、7、18、29、39 |

> **趋势观察**  
1. **NeRF 与显式几何的融合**：从纯隐式体渲染向“几何‑先验 + 隐式细化”转变（如 PSDF、NeRF‑AD、EndoGaussian）。  
2. **跨模态大模型的任务适配**：利用大型语言模型（LLM）提供的上下文，提升视频目标理解、动作预测以及异常检测的零样本性能。  
3. **轻量化与实时**：ShiftwiseConv、卷积初始化的 ViT、3D‑Gaussian 实时渲染等技术表明，实时需求仍是推动模型结构简化的核心动力。  
4. **数据稀缺下的自监督/半监督**：AdaEmbed、NCLR、TD²‑Net、DatUS² 等通过伪标签、跨模态对齐或自监督预训练，显著提升少标签或无标签任务的表现。  
5. **模型安全与版权保护**：RAW 与 ClipSAM 展示了在生成模型快速迭代的同时，保证可追溯性与异常检测的必要性。  

---

## Ⅱ. 代表性工作详解  

### 1. 3D 感知与重建系列  
| 编号 | 题目 | 核心贡献 | 方法特点 | 任务/场景 | 数据集/实验 |
|---|---|---|---|---|---|
| **[1]** | *Icy Moon Surface Simulation and Stereo Depth Estimation for Sampling Autonomy* | 提出 **GUISS** 框架生成多光谱、物理真实的冰月表面立体数据；系统性评估传统与深度学习立体匹配算法在冰月假设下的表现 | 程序化地形生成 + 真实光照模型；可调光谱属性 | 冰月采样任务的视觉感知（Enceladus / Europa） | 代码公开；无公开数据集，提供合成数据 |
| **[4]** | *InverseMatrixVT3D* | 利用 **两层稀疏投影矩阵** 将多视图图像特征直接映射为 3D 占用体，摆脱深度估计/Transformer 查询的依赖 | 矩阵乘法 + 稀疏矩阵存储；全局‑局部注意力融合 | 自动驾驶 3D 语义占用预测，重点检测脆弱道路使用者（VRU） | nuScenes、SemanticKITTI，达到 SOTA |
| **[10]** | *Self-supervised Learning of LiDAR 3D Point Clouds via 2D‑3D Neural Calibration (NCLR)* | **2D‑3D 神经校准** 预任务：学习相机‑LiDAR 刚体对齐，生成密集 2D‑3D 对应，从而自监督学习点云特征 | 可学习的坐标变换 + 融合特征匹配；利用图像‑点云重叠区域 | 自动驾驶 LiDAR 语义分割、目标检测、全景分割 | 多数据集实验展示显著提升 |
| **[20]** | *EndoGaussian: Real-time Gaussian Splatting for Dynamic Endoscopic Scene Reconstruction* | 将 **3D Gaussian Splatting** 迁移至内镜视频，提出 **Holistic Gaussian Initialization (HGI)** 与 **Spatio‑temporal Gaussian Tracking (SGT)**，实现 **195 FPS** 实时渲染 | 深度估计驱动的全局初始化 + 体素‑轻量变形场 | 手术内镜的实时组织重建 | 公共内镜数据集，超越前 SOTA 的速度与质量 |
| **[21]** | *NeRF‑AD: Neural Radiance Field with Attention‑based Disentanglement for Talking Face Synthesis* | 引入 **Attention‑based Disentanglement** 将人脸分为 **Audio‑face** 与 **Identity‑face**，仅把音频特征注入 Audio‑face，提高唇形同步 | 使用 AU（动作单元）进行监督与融合；解耦音频‑几何 | 音频驱动的 3D 说话人生成 | 多数据集实验，显著提升图像质量与口型同步 |
| **[30]** | *PSDF: Prior‑Driven Neural Implicit Surface Learning for Multi‑view Reconstruction* | 融合外部 **MVS** 先验与内部 **NeRF** 隐式先验，引入 **可见性感知特征一致性 loss** 与 **深度先验采样**，提升真实场景下的细节恢复 | 双向几何约束 + 重要性渲染 | 复杂真实场景的多视图重建 | Tanks and Temples，SOTA 结果 |
| **[33]** | *SGTR+: End‑to‑end Scene Graph Generation with Transformer* | 将 **实体‑感知谓词提议** 视作 **二部图构造**，通过 Transformer 实现端到端场景图生成，显著提升推理效率 | 直接预测实体‑实体关联，无需两阶段 | 场景图生成、关系检测 | 三大基准 SGG，达到或接近 SOTA |
| **[31]** | *MUSES: The Multi‑Sensor Semantic Perception Dataset for Driving under Uncertainty* | 首个 **多传感器（相机、LiDAR、雷达、事件相机、IMU）** 语义标注数据集，提供 **不确定性感知** 标注，提出 **不确定性感知全景分割** 任务 | 双阶段全景标注协议捕获类/实例层级的不确定性 | 自动驾驶在恶劣天气/光照下的感知 | 2500 张图像，公开数据 + benchmark |

**综合评价**  
- 从 **纯几何投影**（InverseMatrixVT3D）到 **神经隐式 + 先验融合**（PSDF）形成了从“几何‑显式”到“几何‑隐式”双向发展。  
- **实时需求**（EndoGaussian、Faster Projected GAN）推动了 **轻量化表示**（稀疏矩阵、深度可分离卷积）的应用。  
- 多模态校准（NCLR）和跨传感器数据集（MUSES）表明 **跨域对齐** 是提升 3D 感知的关键。

---

### 2. 多模态视频/新闻理解  
| 编号 | 题目 | 核心贡献 | 方法亮点 | 评测任务 | 数据集 |
|---|---|---|---|---|---|
| **[2]** | *Multi‑modal News Understanding with Professionally Labelled Videos (ReutersViLNews)* | 构建 **ReutersViLNews**：长时新闻视频、专业标注的多层次文字（标题、字幕、关键字、位置） | 对比四大视频‑语言任务的 SOTA，揭示新闻视频对现有模型的挑战 | 视频检索、标题生成、事件描述等 | 规模比前数据集大 2‑3 倍 |
| **[7]** | *MAST: Video Polyp Segmentation with a Mixture‑Attention Siamese Transformer* | 首个专用于 **结肠镜视频** 的 **Mixture‑Attention Siamese Transformer**，显式建模帧间‑帧内关联 | Siamese 编码 + 混合注意力 → 两路解码器 | 视频结肠息肉分割（SUN‑SEG） | SUN‑SEG，大幅领先竞争对手 |
| **[12]** | *Training‑Free Action Recognition and Goal Inference with Dynamic Frame Selection (VidTFS)* | **VidTFS**：冻结视觉基础模型 + LLM + 动态帧选择，**零训练** 实现开放词汇动作识别/目标推断 | 动态帧选择显著提升效果；在 CrossTask、COIN、UCF101、ActivityNet 上全方位超越基线 | 动作识别、目标推断（开放词汇） | 四大公开视频数据集 |
| **[40]** | *On the Efficacy of Text‑Based Input Modalities for Action Anticipation* | 提出 **M‑CAT**：多模态对比预测 Transformer，融合 **动作/物体文本描述** 与视频特征 | 两阶段训练（视频‑文本对齐 → 动作预测），展示文本描述对提前预测的重要性 | 动作提前识别（EpicKitchens） | EpicKitchens |
| **[38]** | *Lumiere: A Space‑Time Diffusion Model for Video Generation* | **Space‑Time U‑Net** 一次性生成完整视频帧序列，摆脱关键帧‑时序放大流水线 | 预训练文本‑图像 Diffusion + 空间‑时间下采样/上采样 | 文本到视频、视频编辑、图像到视频 | 多基准（MS‑VD, etc.）展示 SOTA |

**综合评价**  
- **跨模态对齐**（M‑CAT、VidTFS）和 **大模型协同**（LLM+VFM）是提升高层次视频理解的关键趋势。  
- 对 **医疗视频**（MAST）和 **新闻视频**（ReutersViLNews）的专用数据集释放了新的细分任务需求，推动模型向 **长时序** 与 **语义层级** 迁移。  

---

### 3. 视觉‑语言模型（VLM）偏差与提升  
| 编号 | 题目 | 核心贡献 | 方法要点 | 实验/结果 |
|---|---|---|---|---|
| **[5]** | *The Neglected Tails in Vision‑Language Models* | 首次利用 **LLM** 统计 CLIP 等 VLM 预训练文本中的概念频次，揭示 **长尾分布** 导致的零样本性能不均衡；提出 **REAL**（Retrieval‑Augmented Learning）两阶段提升 | 1）用最常出现的同义词替换 prompt；2）检索同义词对应的平衡预训练子集训练线性分类器 | 9 个零样本基准上 **显著超越 SOTA**，仅使用 400× 更少存储、10,000× 更少训练时间 |
| **[25]** | *ClipSAM: CLIP and SAM Collaboration for Zero‑Shot Anomaly Segmentation* | 将 **CLIP** 的全局语义定位与 **SAM** 的精细分割相结合，提出 **UMCI**（多尺度跨模态交互）与 **MMR**（多层掩码细化） | CLIP 生成粗糙异常位置 → SAM 细化掩码 | MVTec‑AD、VisA 数据集上取得 **最佳** 分割分数 |
| **[46]** | *PA‑SAM: Prompt Adapter SAM for High‑Quality Image Segmentation* | 为 **SAM** 加入 **Prompt Adapter**，只微调适配层，强化稀疏/密集 prompt 信息，显著提升零样本及开放集分割质量 | 仅训练轻量适配器，保持 SAM 大模型不变 | 多种分割基准（COCO‑Stuff, etc.）表现领先 |
| **[15]** | *Small Language Model Meets with Reinforced Vision Vocabulary* | **Vary‑toy**：在 **Qwen‑1.8B** 基础上构建小体积 VLM，改进 **vision vocabulary**（正样本来自目标检测） | 利用检测生成的正负样本更好编码视觉信息 | DocVQA、ChartQA、RefCOCO、MMVet 等均有可观表现 |

**综合评价**  
- **概念长尾** 是当前 VLM 零样本瓶颈，**检索增强**（REAL）以及 **多模态协作**（ClipSAM）是有效的缓解手段。  
- **轻量化 VLM**（Vary‑toy）展示即使在显存受限的硬件上也能保持良好跨模态能力，符合边缘部署趋势。  

---

### 4. 轻量化、高效模型与实时渲染  
| 编号 | 题目 | 核心贡献 | 关键技术 | 目标/场景 |
|---|---|---|---|---|
| **[28]** | *ShiftwiseConv: Small Convolutional Kernel with Large Kernel Effect* | 将 **3×3** 小卷积通过 **多路径稀疏依赖** 替代大卷积，实现 **大核等价** 效果 | SW‑卷积 + 多路径长距离稀疏连接 | 分类、分割、检测等通用视觉任务 |
| **[17]** | *Convolutional Initialization for Data‑Efficient Vision Transformers* | 将 **CNN 随机冲激滤波** 的初始化偏置迁移至 ViT，提升小数据集训练性能 | 仅改变初始化方式，保持 Transformer 架构 | 小数据集（e.g., CIFAR‑10/100）训练 |
| **[52]** | *Faster Projected GAN: Towards Faster Few‑Shot Image Generation* | 在 **Projected GAN** 中引入 **Depth‑wise Separable Convolution**，实现 **20%** 训练加速、**15%** 内存削减 | 只改进生成器，保持 FID 不降 | 少样本图像生成（ffhq‑1k、艺术绘画等） |
| **[14]** | *IDPro: Flexible Interactive Video Object Segmentation by ID‑queried Concurrent Propagation* | 允许 **多帧同步交互**（Across‑Frame Interaction），并
