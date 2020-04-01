# 2020-03-30 · cs.CV · Part 1/1

> 论文数：58 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2020‑03‑30 计算机视觉（cs.CV）研究动态报告  

**数据来源**：本报告基于 arXiv 当日（2020‑03‑30）公开的 58 篇论文的标题与摘要进行归纳、解读和展望，全文严格遵循摘要内容，不进行任何捏造或超出原文的推断。  

---

## 1. 当日热点研究方向概览  

| 序号 | 方向 | 涉及篇数（从 58 篇中挑选） |
|------|------|---------------------------|
| 1 | **空间‑时间视频增强与超分辨率** | 1 |
| 2 | **对抗式与无监督域适应 / 单域/多域泛化** | 2、7、12、16、30 |
| 3 | **增量学习 / 在线学习 & 隐私‑可扩展个性化** | 3、17 |
| 4 | **少样本 / Few‑Shot 学习与数据合成** | 4、23、35 |
| 5 | **半监督学习、图结构学习** | 5、15、24、40 |
| 6 | **文档对象检测跨域** | 6 |
| 7 | **异常检测、视频行为检测** | 8、31 |
| 8 | **人体姿态估计、跨视角融合** | 9、42 |
| 9 | **交互式/实时视频分割与语义分割** | 10、11、20、41 |
| 10 | **零样本 / 泛化零样本学习** | 12 |
| 11 | **移动端/轻量化网络、架构改进** | 33、37、39、40、45、46、57 |
| 12 | **三维感知：点云配准、布局、姿态、6DoF 检测** | 25、29、34、54、56 |
| 13 | **机器人感知、果实采摘、激光结构光** | 18、19、56 |
| 14 | **自监督、跨模态、跨语言学习** | 30、35、48、52 |
| 15 | **对抗攻击与网络鲁棒性** | 28 |
| 16 | **生成模型训练效率** | 58 |
| 17 | **网络可解释性、知识蒸馏** | 14、34、51 |
| 18 | **特定应用：掌纹验证、情感识别、手部姿态、口语动作等** | 13、21、44、50、52 |
| 19 | **工具链与数据集建设** | 27、29、36、58 |

> **整体趋势**：在 **降低标注成本、提升跨域/跨模态鲁棒性、实现边缘实时** 的大背景下，大量工作围绕 **自监督/元学习、图‑结构半监督、记忆‑模块、压缩域特征、轻量化卷积** 等技术展开，呈现出**方法创新+系统实现+应用落地**三位一体的格局。

---

## 2. 代表性工作（按方向细分）

### 2.1 空间‑时间视频超分辨率  
- **STARnet**（[1]）首次在同一网络中 **jointly** 完成空间分辨率提升与时间帧率插值（ST‑SR）。通过在空间‑时间互相强化的“latent low‑/high‑resolution” 表征，使得空间 SR 与时间 SR 均获得显著提升，并且其内部模块可迁移到单纯的空间或时间 SR 任务中。实验在公开数据集上验证了对 **space‑time、spatial、temporal** 三类基准的统一提升。

### 2.2 对抗式域适应 & 单域/多域泛化  
| 论文 | 核心贡献 |
|------|----------|
| **Gradually Vanishing Bridge (GVB)**（[2]） | 在生成器和判别器上加入逐渐衰减的桥接层，既降低整体迁移难度，又抑制残留的 domain‑specific 信息；在三大数据集上优于主流对抗 DA 方法。 |
| **Learning to Learn Single Domain Generalization**（[7]） | 通过 **adversarial domain augmentation** 与 **Wasserstein Auto‑Encoder** 把最坏情况转化为可学习的伪域；在元学习框架中实现快速生成挑战性样本，理论上提供 OOD 泛化保证，实验上显著超越多基准。 |
| **Domain‑aware Visual Bias Eliminating (DVBE)**（[12]） | 构建 **semantic‑free** 与 **semantic‑aligned** 两套互补视觉表征；利用二阶视觉统计和 **adaptive margin Softmax** 强化类间分离，实现对 **seen / unseen** 域的自动检测，从而显著降低 GZSL（Zero‑Shot）中的偏置。 |
| **Prototype‑based Normalized Output Conditioner (PRONOUN)**（[16]） | 对 **concatenation conditioning** 进行 **norm‑alignment**（NOUN）并进一步在 **prototype space** 而非原始输出空间进行对齐，提升 UDA 在目标域预测噪声大的情况下的鲁棒性。 |
| **Improving out‑of‑distribution generalization via multi‑task self‑supervised pretraining**（[30]） | 提出 **Gabor filter response prediction** 作为新的自监督任务，并通过 **multi‑task** 学习提升跨域泛化及物体定位能力。|

> **共性**：以上工作均围绕 **“如何在没有目标域标签的情况下让模型学到对抗 domain shift 的特征”** 进行创新，分别从 **桥接结构、元学习、双视图表征、原型对齐、跨任务自监督** 四条路径展开。  

### 2.3 增量学习 & 在线学习  
- **Incremental Learning In Online Scenario**（[3]）提出 **modified cross‑distillation loss** 与 **two‑step learning** 兼顾 **catastrophic forgetting** 与 **concept drift**，在 CIFAR‑100、ImageNet‑1000 上的在线实验超越离线增量基线，并展示了 **Food‑101** 在线食物分类案例。  
- **Unsupervised Model Personalization while Preserving Privacy and Scalability**（[17]）构建 **Dual User‑Adaptation (DUA)** 框架：服务器端采用 **incremental expert aggregation** 与 **unsupervised user prior**，端侧通过 **BN 参数微调** 实现轻量化 domain adaptation，兼顾 **隐私、可扩展性**。

### 2.4 少样本学习 & 数据合成  
- **Adversarial Feature Hallucination Networks (AFHN)**（[4]）基于 **conditional Wasserstein GAN (cWGAN)** 生成 **多样且判别性强** 的特征；引入 **classification regularizer** 与 **anti‑collapse regularizer** 分别强化特征的可分性和多样性；在三大 FSL 基准上优于现有 data‑augmentation 方法。  
- **Deja‑Vu**（[23]）提出 **weakly supervised** 的季节/光照不变特征学习，仅需 **是否同一地点的粗标签**，不依赖像素级对应；通过对比学习使得同地点的 dense feature map 在不同季节间保持相似。  
- **Speech2Action**（[35]）利用 **电影剧本**（文本）与 **BERT** 预训练模型，学习 **speech → action** 的跨模态映射，生成 800k 带有弱标签的动作视频片段，进而在标准动作识别基准实现 **无需手工标注** 的最先进性能。

### 2.5 半监督学习与图结构  
- **Density‑aware Graph for Deep Semi‑Supervised Visual Recognition**（[5]）创新 **Density‑aware Neighborhood Aggregation (DNA)** 与 **Density‑ascending Path Label Propagation (DPLP)** 两大模块，实现 **端到端** 的特征学习 + 伪标签传播；显著提升公开 SSL 基准的准确率。  
- **Multi‑Objective Matrix Normalization (MOMN)**（[15]）在 **双线性池化** 基础上同时引入 **square‑root、低秩、稀疏** 正则，采用 **augmented Lagrange + auxiliary variables** 交替优化，实现 **高效 GPU 兼容** 的二阶特征归一化，在 5 大 FGVC 基准上兼具 **精度与效率**。  
- **Differentiable Meta Pruning via HyperNetworks (DHP)**（[40]）通过 **超网络** 生成权重，利用 **ℓ₁ 稀疏正则** 对潜在向量进行稀疏化，实现 **一阶段可微分** 的网络剪枝，实验覆盖分类、超分辨率与去噪三个任务。

### 2.6 文档对象检测跨域  
- **Cross‑Domain Document Object Detection (cDDOD)**（[6]）构建 **PDF‑rendering‑layer** 基准，并提出 **Feature Pyramid Alignment (FPA)**、**Region Alignment (RA)**、**Rendering Layer Alignment (RLA)** 三大对齐模块，有效缓解布局、语言、体裁差异；在多个跨域 DOD 数据集上显著领先基线。

### 2.7 异常检测 & 时序建模  
- **Learning Memory‑guided Normality for Anomaly Detection**（[8]）使用 **记忆模块** 记录 **原型 normal patterns**，并加入 **feature compactness / separateness** 损失，提升对异常帧的区分度。  
- **SiTGRU**（[31]）提出 **Single‑Tunnelled GRU**：去除 reset gate、改用 sigmoid 替代 tanh，显著提升在 **CUHK Avenue、UCSD** 长序列异常检测上的精度与效率。

### 2.8 人体姿态估计 & 多视角融合  
- **MetaFuse**（[9]）通过 **模型因子化** 将融合网络拆为 **通用 fusion** + **轻量相机依赖变换**，并在 **Panoptic** 大规模相机对上进行 **元学习**，实现 **few‑shot** 跨相机适应，实验上显著超过 SOTA。  
- **Combining detection and tracking for human pose estimation in videos**（[42]）提出 **Clip Tracking Network** + **Video Tracking Pipeline** + **Spatial‑Temporal Merging** 三段式框架，克服传统 top‑down 方法对检测器的依赖，在 **PoseTrack 2017/2018** 上实现 **检测+追踪双项 SOTA**。

### 2.9 交互式 / 实时语义分割  
- **Memory Aggregation Networks (MA‑Net)**（[10]）将 **交互** 与 **时序传播** 融合为单网络，并引入 **记忆聚合** 机制记录前轮交互信息，提升 iVOS 的效率（J@60 = 76.1%）。  
- **TapLab**（[11]）首创 **压缩域特征利用**：使用 **motion vector** 进行特征 warping，配合 **residual‑guided correction / frame selection**，在 **Cityscapes** 上实现 **≈100 FPS** 且仅有轻微精度下降。  
- **Strip Pooling**（[20]）提出 **长条形 1×N / N×1** 池化核，构建 **Strip Pooling Module** 与 **多样化空间池化块**，在 **ADE20K、Cityscapes** 上刷新 SOTA，说明 **非正方形感受野** 更适合捕获长距离上下文。

### 2.10 零样本 & 通用零样本学习  
- **DVBE**（[12]）通过 **semantic‑free** 表征实现 **domain detection**，随后自动搜索 **semantic‑visual alignment** 结构，显著提升在 **分类 & segmentation** 的 GZSL 表现（提升 5.7%）。

### 2.11 轻量化网络与架构改进  
| 论文 | 创新点 |
|------|--------|
| **BSConv**（[33]） | 从 **intra‑kernel correlation** 出发，提出 **Blueprint Separable Convolution**，在 MobileNet、ResNet 等 DSC‑based 网络上无额外复杂度提升下显著提升精度（Fine‑grained 数据集提升至 13.7%）。 |
| **TResNet**（[37]） | 通过 **GPU‑friendly** 改进（如改进的激活、卷积排布），在保持 **ResNet‑50** 级别吞吐的前提下实现 **80.8% Top‑1**，并在多任务迁移上同样领先。 |
| **RegNet**（[39]） | 将网络设计提升到 **design space** 级别，提出 **量化线性宽深函数** 来描述优秀网络结构，得到 **高效且易搜索的 RegNet 系列**，在 FLOPs‑相同情况下超越 EfficientNet 并提升 5× GPU 速度。 |
| **DHP**（[40]） | 用 **hypernet** 直接生成权重并通过 **ℓ₁** 正则稀疏化潜向量，实现 **一次性可微分剪枝**，在分类、超分辨率、去噪三大任务上均取得显著压缩与精度保持。 |
| **Streaming Networks**（[57]） | 在每条 **intensity slice** 上独立训练流，结合 **hard‑wired** 与 **input‑induced** 稀疏性，显著提升对 **噪声图像** 的鲁棒性，同时增加 filter 多样性。 |
| **Squeezed Deep 6DoF Object Detection**（[34]） | 通过 **Knowledge Distillation** 将复杂的 6DoF 检测网络蒸馏到轻量模型，仅用 **RGB** 实现实时检测，内存下降 99%（精度略降）。 |

### 2.12 三维感知与点云处理  
- **RPM‑Net**（[25]）使用 **可微 Sinkhorn 层 + annealing** 学习 **软匹配**，结合空间坐标与局部几何特征，实现对 **噪声/部分可见** 点云的
