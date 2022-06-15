# 2022-06-14 · cs.CV · Part 1/1

> 论文数：42 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑06‑14 cs.CV 每日研究动态报告**  
（共 42 篇论文，全文摘要已完整解读，未经增添或推断）

---

## 1. 本日热点方向概览

| 方向 | 涉及论文 | 关键技术/新颖点 |
|------|----------|----------------|
| **多模态视觉‑语言融合 & 视觉 grounding** | 5、23、36、41、24（视频帧间注意） | Transformer‑跨模态对应、语言条件 Vision Transformer、统一的 Masked Language Modeling、层级事件层次、跨帧自注意力 |
| **半监督 / 无监督学习与领域自适应** | 3、4、6、8、26、33（跨模态匹配） | 伪标签纠正图网络、标签分布匹配、可伸缩模型库、联合模型‑数据结构置信度、辅助数据过滤、跨模态自监督匹配 |
| **3D 重建、形状推断与点云处理** | 1、13、14、29、30、38、42 | 单目球面深度估计、半签名监督与重要性采样、图注意力特征、无 3D 超监督的形状/布局学习、度量＋语义属性回归、结构‑特化生成、正交图绘制 + PIFu |
| **Vision Transformer (ViT) 结构创新** | 17、18、20、24、31（视频 SR） | 自监督 DINO 对抗鲁棒性、外周视觉位置编码、无解码器检测、跨帧可变形注意、动画视频超分的多尺度递归 |
| **医学影像与特殊场景视觉** | 9、10、12、16、22、38、39、40 | 病理腺体弱监督分割、ISLES2022 脑卒中 MRI 数据集、基于 Granger 因果的步态可解释性、弱监督裂缝检测、红外小目标检测‑多任务、心脏 2D 分割+3D 重建、EM 细胞显微分割综述、外科手术阶段识别 |
| **安全、隐私与数据效率** | 28、35、37、41、32 | 逆向模型生成清洁样本用于后门清除、差分隐私自监督预训练、跨类别 6D 位姿元学习、事件层级抽取、检索‑共分割零样本分割 |
| **数据增强、自动标注与数据集建设** | 2、33、25、31、42 | AutoDA 自动搜索增强策略、RGB‑多光谱配准自监督学习、自动生成城市森林分割图、动画视频真实退化学习、正交投影车辆重建数据集 |
| **其他视觉任务新进展** | 7、11、14、15、19、21、27、34 | 受体场全局‑局部搜索、稀疏 RBF 特征提取、图注意力点云匹配、循环 Transformer‑VAE 动作合成、雨‑雾双解码 U‑Net、对象场景表示 Transformer、时序实例分割、Hand‑Pose 三角注意 + PixDropout |

> **总体趋势**：2022‑06‑14 的论文集中，**跨模态 Transformer** 与 **自监督/半监督** 继续占据前沿；**3D 几何理解** 趋向利用 **弱监督或无标注** 的方式突破传统需要大量 3D 标注的瓶颈；同时，**安全/隐私**、**数据效率**（AutoDA、低标注成本）以及 **医学/特殊场景** 的应用需求推动了专用数据集和任务‑专属网络的快速迭代。

---

## 2. 代表性工作细分

### 2.1 多模态视觉‑语言融合

| 编号 | 题目 | 核心贡献 |
|------|------|----------|
| **5** | **TransVG++: End-to-End Visual Grounding with Language Conditioned Vision Transformer** | ① 直接用 **Vision Transformer (ViT)** 取代独立的视觉编码器；② 提出 **Language Conditioned Vision Transformer**，在 ViT 中层级融合语言信息，摒弃外部融合模块；③ 端到端回归框定位框坐标，实验在 5 大基准上刷新 SOTA。 |
| **23** | **Comprehending and Ordering Semantics for Image Captioning** | 引入 **COS‑Net**：① 使用跨模态检索获取语义原始线索；② **Semantic Comprehender** 自动过滤与补齐视觉缺失的词；③ **Semantic Ranker** 学习语言顺序；④ 与视觉 token 融合后生成字幕，COCO 上 CIDEr 达 141.1%（新纪录）。 |
| **36** | **LAVENDER: Unifying Video‑Language Understanding as Masked Language Modeling** | 将所有 VidL 任务统一为 **Masked Language Modeling**；仅在多模态编码器上加轻量 MLM 头，无需任务特定解码器；在 14 项基准覆盖问答、检索、字幕，保持竞争性能并展示 **少量微调 / 零样本** 能力。 |
| **41** | **Beyond Grounding: Extracting Fine‑Grained Event Hierarchies Across Modalities** | 提出 **MultiHiEve** 数据集（新闻视频+文章），并定义 **事件层级抽取** 任务；通过弱监督模型对跨模态事件层级进行学习，显著超越传统跨模态 grounding。 |
| **24** | **Stand‑Alone Inter‑Frame Attention in Video Models** | 在视频模型中加入 **SIFA**（可变形帧间注意），通过帧间位移归一化实现局部自注意；实现 **SIFA‑Net**（CNN）和 **SIFA‑Transformer**（ViT）两款 backbone，在 Kinetics‑400 达 83.1% Top‑1。 |

**技术共性**：均围绕 **Transformer** 的跨模态信息交互展开，强调 **统一结构**（TransVG++、LAVENDER）或 **显式语义建模**（COS‑Net、MultiHiEve）。**区别**在于：  
- TransVG++ 关注 **视觉‑语言融合层级**，直接用 ViT 进行跨模态特征合成；  
- COS‑Net 把 **语义检索+顺序学习** 融入 caption 生成 pipeline；  
- LAVENDER 把 **MLM** 变成所有 VidL 任务的统一目标；  
- MultiHiEve 扩展任务从 “是否对应” 到 **层级关系**，开辟新的评估维度；  
- SIFA 则是 **跨帧** 的注意力机制，侧重时序信息的细粒度对齐。

**值得关注的趋势**：语言条件的视觉 Transformer 正在从 **“融合”** 向 **“共同表示”** 迁移；统一的预训练目标（如 MLM）被证实可以兼容多任务，降低模型维护成本。

---

### 2.2 半监督 / 无监督学习与领域自适应

| 编号 | 题目 | 核心贡献 |
|------|------|----------|
| **3** | **Plug‑and‑Play Pseudo Label Correction Network for Unsupervised Person Re‑identification** | 提出 **GLC**（基于 k‑NN 图的伪标签纠正网络），在自训练每轮通过 **early‑stop** 防止噪声标签记忆；兼容任何聚类生成器，显著提升 Market‑1501、MSMT17 上的 USL / UDA 性能。 |
| **4** | **Label Matching Semi‑Supervised Object Detection** | 两层式 **LabelMatch**：① **分布级** 再分配均衡伪标签阈值（Monte Carlo 估计类分布）；② **实例级** **proposal self‑assignment** 将学生提案注入教师，实现标签匹配；在 COCO、VOC 上显著超越 SOTA。 |
| **6** | **Slimmable Domain Adaptation** | 构建 **weight‑sharing model bank**（不同容量模型共享权重），使用 **Stochastic Ensemble Distillation** 与 **Tri‑Classifier** 结构同时提升所有子模型的 DA 能力；提出 **Unsupervised Performance Evaluation Metric** 选取最优子模型，计算复杂度可降低至 $1/64$ 仍优于源模型。 |
| **8** | **Confidence Score for Source‑Free Unsupervised Domain Adaptation** | 设计 **Joint Model‑Data Structure (JMDS)** 置信分数，融合源模型与目标数据结构信息；基于 JMDS 构建 **CoWA‑JMDS**，并提出 **weight Mixup**（Mixup 的权重版），在 SF‑UDA 的闭集、开放集、部分集三种场景均刷新 SOTA。 |
| **26** | **AuxMix: Semi‑Supervised Learning with Unconstrained Unlabeled Data** | 关注 **Aux‑SSL**（auxiliary data 分布可能不同）问题，利用 **self‑supervised pre‑tasks** 过滤不相似样本并对其 **entropy maximization** 进行正则；在 CIFAR‑10 + Tiny‑ImageNet 组合上提升约 5%。 |
| **33** | **RGB‑Multispectral Matching: Dataset, Learning Methodology, Evaluation** | 提供 **RGB‑MS** 配准数据集（13 场景 34 对图），提出 **自监督三摄像头框架**：利用额外 RGB 摄像头在训练时蒸馏 RGB‑RGB 匹配知识，从而在缺少标注的 RGB‑MS 对上实现 1.16 px 平均误差。 |

**共性**：均围绕 **伪标签质量提升** 或 **跨域特征对齐** 进行方法创新，采用 **图结构、分布估计、模型蒸馏** 等手段对噪声或分布差异进行缓冲。  
**差异**：  
- GLC 用 **图卷积式纠错**，强调 **邻域关系**；  
- LabelMatch 通过 **类分布再分配** 与 **提案自匹配** 双向解决标签偏差；  
- SlimDA 关注 **可伸缩模型**，通过 **多模型蒸馏** 同时提升不同资源设备的适配能力；  
- CoWA‑JMDS 把 **源模型结构** 与 **目标结构** 合在一起计算置信度，兼顾 **样本权重**；  
- AuxMix 直接面对 **分布不匹配** 的 unlabeled 辅助数据，加入 **entropy 正则**；  
- RGB‑MS 则是 **跨模态匹配** 的自监督方案，重点在 **数据获取便利性**（只需额外 RGB 相机）。

**趋势观察**：从单一模型向 **模型库/可伸缩架构** 迁移，且 **图‑式、分布‑式、蒸馏‑式** 三大技术路线并行发展，说明现实部署对 **资源弹性** 与 **跨域鲁棒** 的需求日益迫切。

---

### 2.3 3D 重建、形状推断与点云处理

| 编号 | 题目 | 核心贡献 |
|------|------|----------|
| **1** | **3D scene reconstruction from monocular spherical video with motion parallax** | 仅用**单目 360° 视频**两帧实现 **球面深度估计**（利用运动视差），覆盖 97% 球面、30 km/h 车速下可估 30 m 远目标；深度转点云后可用于电影预可视化、CG 合成、动作捕捉。 |
| **13** | **Semi‑signed prioritized neural fitting for surface reconstruction from unoriented point clouds** | 将 **“半签名监督”**（外部已知的外部区域）与 **重要性采样 + 逐步位置编码** 结合，显著降低 “ghost surface” 现象，在 ABC subset 等数据集上取得 SOTA。 |
| **14** | **Learning Dense Features for Point Cloud Registration Using a Graph Attention Network** | **DFGAT**：利用 **GAT** 在关键点邻域上学习稠密特征，并通过 **Sinkhorn OT** 求解匹配；在 KITTI 上实现 99.88% 注册成功率，胜过现有方法。 |
| **29** | **Learning 3D Object Shape and Layout without 3D Supervision** | 只使用 **多视角 2D 监督**（不需 3D 标注）学习 **形状 + 布局**；在 3D‑Warehouse、Hypersim、ScanNet 上与使用 3D 真值的模型相比表现更佳。 |
| **30** | **Accurate 3D Body Shape Regression using Metric and Semantic Attributes** | **SHAPY**：结合 **网络抓取的网络度量**、**语言形状属性** 与 **少量人体测量**，实现对真实世界 “HBW” 数据集（带 3D 扫描）的人体形状回归，显著优于现有方法。 |
| **38** | **DeepRecon: Joint 2D Cardiac Segmentation and 3D Volume Reconstruction via a Structure‑Specific Generative Method** | 端到端 **latent‑space** 框架，同步输出 2D 心脏分割、合成高分辨率 3D 体积以及 3D 形状；在多项心脏 MRI 基准上提升分割与体积重建精度。 |
| **42** | **Reconstructing vehicles from orthographic drawings using deep neural networks** | 两套 **PIFu**‑基模型：① 采样生成 SDF，② 深度图回归；使用 **Assetto Corsa** 高质量正交绘图数据集，证明对真实车辆图像的良好泛化。 |

**共性**：**弱/无监督** 成为 3D 重建的核心突破口，**图网络**、**Transformer**、**隐式函数**（PIFu）等深度结构被大量引入。  
**细分技术差异**：  
- **球面深度** (Paper 1) 利用 **运动视差**，突出 **无需额外标注**，对全景视频友好；  
- **半签名监督** (Paper 13) 引入 **sign‑known / sign‑uncertain** 区域划分，实现更稳健的隐式 SDF 拟合；  
- **图注意力** (Paper 14) 强调 **稠密匹配** 与 **优化传输** 的效率；  
- **纯2D多视图监督** (Paper 29) 直接废除 3D 标注需求，依赖 **视角一致性约束**；  
- **度量+语言属性** (Paper 30) 将 **语言描述** 与 **度
