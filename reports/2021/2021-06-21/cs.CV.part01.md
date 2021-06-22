# 2021-06-21 · cs.CV · Part 1/1

> 论文数：61 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑06‑21 cs.CV 研究动态报告**

> 本报告基于该日期所有 61 篇论文的标题与摘要，严格遵循原文信息，力求在保证真实性的前提下提供尽可能完整、易懂的中文解读。为方便非专业读者理解，文中会对关键概念和技术思路进行适当科普说明。所有专有名词、模型、数据集、方法名称均保留原英文形式。  

---

## 一、热点方向概览

| 方向 | 涉及篇数 | 代表性问题 |
|------|----------|------------|
| **大规模 3D/点云感知与几何处理** | 1, 5, 29, 34, 38, 48, 55, 56, 59, 9, 1 | 如何在 **亿级、万级点云** 上实现高效分割、配准、目标检测与运动估计；如何在算力受限的环境下保持鲁棒性。 |
| **自监督 / 无监督学习** | 9, 14, 18, 20, 21, 30, 31, 43, 45, 46, 49, 50 | 通过 **无标签或弱标签** 挖掘结构信息（如特征聚类、视觉语言对齐、视频时序预测），并在下游任务上取得与有监督同等表现。 |
| **域适应 & 鲁棒性** | 3, 26, 27, 10, 28 | 解决 **源/目标域分布差异**（尤其是无标签目标）以及 **对抗攻击 / 噪声** 对模型可靠性的影响。 |
| **生成模型与跨模态转换** | 13, 31, 43, 45, 46, 57, 51 | 以 **GAN、VAE、Transformer** 为核心，探索 **图像‑视频‑文本** 之间的相互生成、风格迁移、细粒度控制等。 |
| **医学影像与健康监测** | 24, 33, 16, 57, 61 | 提高 **低质量/噪声标注** 下的分割、报告生成以及定量映射的准确性。 |
| **少样本 / 少量标签学习** | 8, 41, 44 | 在 **原型学习、离散/连续潜变量** 中引入可训练的结构，以降低对大量标注数据的依赖。 |
| **视频理解与时序预测** | 6, 28, 31, 36, 40, 49, 55, 56, 43 | 关注 **瞬时动作定位、长时段情境建模、实时检测** 等任务，对 **时空特征交互** 给出新的架构设计。 |
| **数据集与基准** | 5（综述）、29、34、52、54、58、55 | 大规模公开数据的发布（ONCE、SODA10M、Photozilla、Slum‑Mapping 等）为新方法提供了实验土壤。 |
| **解释性 & 可解释 AI** | 7、30、16 | 通过 **特征白化、探针任务、置信度估计** 让模型决策过程更加透明。 |

> **总体趋势**：2021 年 6 月的 CV 研究继续向 **“大规模+低标签+跨模态”** 方向聚拢，既有针对海量数据的 **分布式/高效算法**（如分块层次聚类、点集对齐），也有在 **标签稀缺或噪声严重** 环境下的 **自监督、域适应** 方案；与此同时，**生成式模型** 与 **多模态对齐** 成为提升视觉系统灵活性的主要手段。

---

## 二、代表性工作深度解读

### 1. 大规模 3D 图像/点云处理

| 编号 | 题目 | 核心贡献与技术亮点 |
|------|------|-------------------|
| **[1] Large‑scale image segmentation based on distributed clustering algorithms** | - 通过 **递归分块**（chunk）在多机器上并行层次聚类 **135 billion 超像素**（supervoxels），并证明最终分割与整体一次性聚类等价。<br>- 关键技巧：**延迟跨块合并**，保证在块边界的区域合并只在块完整覆盖后执行，从而避免局部信息丢失。 |
| **[5] 3D Object Detection for Autonomous Driving: A Survey** | - 汇总 **感知堆栈** 中的 **传感器、数据集、评价指标**，并对 **15 种主流检测方法** 进行 **运行时、误差、鲁棒性** 细致对比。<br>- 为后续 **ONCE、SODA10M** 等大规模数据集的使用提供了统一参考框架。 |
| **[29] One Million Scenes for Autonomous Driving: ONCE Dataset** | - 首个 **1 M LiDAR 场景 + 7 M 图像** 的公开数据集，采自 **144 h** 驾驶记录，涵盖多城市、多天气。<br>- 除了提供原始数据，还 **实现基准**（self‑/semi‑supervised 方法）并给出 **规模‑性能关系** 分析。 |
| **[34] SODA10M: A Large‑Scale 2D Self/Semi‑Supervised Object Detection Dataset** | - 10 M 未标注图像 + 20 k 带标注图像，覆盖 **32 城市**、多种天气、昼夜变化。<br>- 通过 **大量无标签数据 + 少量标注** 验证 **自监督/半监督检测** 的有效性，提供 **基准实验报告**。 |
| **[38] 3D Shape Registration Using Spectral Graph Embedding and Probabilistic Matching** | - 将 **谱图匹配** 与 **拉普拉斯特征嵌入** 结合，实现对 **百万级点云图** 的 **高效配准**。<br>- 引入 **commute‑time embedding 正规化** 与 **eigen‑signature** 判别，提升 **刚体/非刚体** 对齐的鲁棒性。 |
| **[48] Fast Simultaneous Gravitational Alignment of Multiple Point Sets** | - 把 **多体引力模型** 视为 **粒子群** 在相互作用的力场中运动，利用 **2ⁿ树** 加速 **O(N²)** 的相互作用。<br>- 支持 **10⁵+** 点的多点集对齐，显著优于传统 ICP 系列的 **噪声、缺失** 适应性。 |
| **[55] Spatio‑Temporal Multi‑Task Learning Transformer for Joint Moving Object Detection and Segmentation** | - 在 **Transformer** 框架下共享 **时空特征编码器**，通过 **任务专用查询解码器** 同时输出 **边界框** 与 **像素分割**。<br>- 在 **KITTI MOD** 上分别提升 **1.5 % mAP**（检测）和 **2 % IoU**（分割），证明 **多任务共享** 的优势。 |
| **[56] MODETR: Moving Object Detection with Transformers** | - 采用 **双流（RGB + Optical Flow）** Transformer 编码器 + **DETR‑式** 解码器，加入 **Temporal Positional Encoding (TPE)** 用于时间信息的显式建模。<br>- 在 **KITTI MOD** 上实现 **5 % mAP** 超越传统卷积基线，展示 **纯 Transformer** 对运动目标检测的潜力。 |
| **[59] EPMF: Efficient Perception‑aware Multi‑sensor Fusion for 3D Semantic Segmentation** | - 采用 **双流投影 + 残差融合模块**，在 **2D 投影空间** 同时处理 **LiDAR 点云** 与 **RGB 图像**，并通过 **感知感失** 损失衡量两模态差异。<br>- 在 **nuScenes** 上 mIoU 提升 **0.9 %**，验证 **感知感 aware 融合** 的实效。 |

> **技术共性**：这些工作大多围绕 **“分布式/并行、层次结构、跨模态融合、Transformer/图结构”** 三大关键词展开；在算法层面，**递归块划分**、**谱图嵌入**、**引力模拟**、**注意力共享** 成为提升规模与鲁棒性的关键手段。

### 2. 自监督 / 无监督学习与跨模态对齐

| 编号 | 题目 | 创新点 |
|------|------|--------|
| **[9] Robust Pooling through the Data Mode** | - 引入 **基于 RANSAC 与直方图的 “模式/簇” 检测** 作为 **鲁棒池化层**，显著提升点云网络对噪声/离群点的容忍度，且 **计算效率** 高于现有稳健方法。 |
| **[14] Affect‑driven Ordinal Engagement Measurement from Video** | - 将 **情感维度（valence、arousal）** 与 **隐式情感特征向量** 结合，用 **序列模型** 预测 **视频中的学习者参与度（ordinal 分类）**，在 **DAiSEE** 上达到 **67.4 %** 的新记录。 |
| **[18] Self‑Supervised Tracking via Target‑Aware Data Synthesis** | - 通过 **Crop‑Transform‑Paste** 在无标签视频上合成目标变形与背景干扰，生成 **已知目标状态** 的训练样本，直接用于现有 **SiamRPN++、DiMP、TransT** 等跟踪器的自监督微调。 |
| **[20] Unsupervised Deep Learning by Injecting Low‑Rank and Sparse Priors** | - 将 **低秩+稀疏** 正则的 **近端映射** 嵌入自动微分框架，实现 **U‑Net** 在 **背景减除** 任务上的 **纯无标签** 学习。 |
| **[21] TCIC: Theme Concepts Learning Cross Language and Vision for Image Captioning** | - 使用 **主题概念（Theme Concepts）** 记忆向量，配合 **Transformer with Theme Nodes (TTN)**，在 **MS‑COCO** 上实现 **跨语言‑跨视觉** 的高质量标题生成。 |
| **[30] Visual Probing: Cognitive Framework for Explaining Self‑Supervised Image Representations** | - 将 **NLP 的 probing tasks** 思想迁移到视觉，构建 **视觉词、上下文、层级结构**，系统评估 **自监督模型（如 MoCo、SimCLR）** 对不同视觉概念的捕获程度。 |
| **[31] CLIP2Video: Mastering Video‑Text Retrieval via Image CLIP** | - 将 **CLIP**（Contrastive Language‑Image Pre‑training）迁移至 **视频检索**，通过 **Temporal Difference Block** 捕获细粒度运动、**Temporal Alignment Block** 对齐帧‑词序列，实现 **MSR‑VTT、MSVD、VATEX** 上的最新纪录。 |
| **[43] VIMPAC: Video Pre‑Training via Masked Token Prediction and Contrastive Learning** | - 对离散化的视频 **VQ‑VAE** 码流执行 **块状遮挡（block‑wise masking）** 并结合 **无增强对比学习**，显著提升 **SSV2、Diving48** 等细粒度动作识别任务的表现。 |
| **[45] TokenLearner: What Can 8 Learned Tokens Do for Images and Videos?** | - 通过 **自适应学习的 8 个 token** 替代密集 patch 划分，完成 **图像/视频的注意力建模**，在 **ImageNet、Kinetics、Charades** 等基准上达到与 SOTA 竞争的精度且 **计算量显著降低**。 |
| **[46] Understanding Object Dynamics for Interactive Image‑to‑Video Synthesis** | - 只需 **单张静态图像 + 像素级“poke”**，模型学习 **全局姿态变化**，可对未见对象进行 **交互式变形预测**，突破传统视频预测只能“被动”生成的局限。 |
| **[49] Towards Long‑Form Video Understanding** | - 提出 **对象中心 Transformer** 来捕获 **长时段（分钟级）** 视频的全局结构，证明 **短时序模型** 在长视频任务上表现不佳，并在 **7 项任务** 上实现显著提升。 |
| **[50] GAIA: A Transfer Learning System of Object Detection that Fits Your Needs** | - 自动化 **预训练权重筛选、模型延迟匹配、少样本数据收集** 流程，能在 **COCO** 上产生 **16‑53 ms** 延迟范围、**AP 38.2‑46.5** 的多样化检测模型。 |

> **共性趋势**：这些工作统一在 **“更少标注、更强跨模态关联、更高计算效率”** 上发力：通过 **掩码预测、时序对齐、主题记忆、目标合成** 等手段，让模型在**缺少标签**或**数据噪声**的情况下仍能学习到 **丰富的视觉语义**。

### 3. 域适应、鲁棒性与安全

| 编号 | 题目 | 关键技术 |
|------|------|----------|
| **[3] ToAlign: Task‑oriented Alignment for Unsupervised Domain Adaptation** | - 在特征层面 **显式分解** 为 **任务相关（可对齐）** 与 **任务无关（避开）** 两部分，利用 **分类元知识** 指导跨域对齐；在 **Office‑Home、VisDA‑2017、DomainNet** 上刷新 SOTA。 |
| **[10] CUDA‑GHR: Controllable Unsupervised Domain Adaptation for Gaze and Head Redirection** | - 同时实现 **姿态/视线的细粒度控制** 与 **跨域适
