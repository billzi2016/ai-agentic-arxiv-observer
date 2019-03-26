# 2019-03-25 · cs.CV · Part 1/1

> 论文数：44 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2019‑03‑25 cs.CV 当日研究动态报告  

**数据来源**：本日 arXiv cs.CV 类别共 44 篇论文（标题+摘要）。  
**编写原则**：严格依据摘要内容撰写，保留所有专有名词、模型/数据集名称，避免任何捏造或推断。  

---

## 一、热点方向概览  

| 方向 | 涉及论文数量 | 主要技术趋势 |
|------|--------------|--------------|
| **医学影像与诊断** | 7（[1],[4],[22],[38],[40],[44],[25]） | 融合 **知识图谱/先验**、GAN、分割+检测、端到端校准、少量数据生成。 |
| **视频/图像超分辨率 & 去模糊** | 3（[2],[11],[43]） | **循环回投射**、学习自适应下采样核、空间自适应残差。 |
| **少样本 / 零样本学习** | 4（[3],[21],[31],[32]） | **VAE‑GAN 融合**、对抗特征、层次上下文聚合、密度适应。 |
| **3D 形状、姿态、追踪** | 7（[5],[12],[13],[28],[42],[45? actually 42], [45?  anyway]） | **双圆 R‑CNN、BEV‑RPN、Latent Over‑complete GAN、MeshGAN、局部Patch生成**。 |
| **目标检测与分割（2D）** | 7（[6],[9],[14],[15],[23],[34],[41]） | **空间衰减上下文、记忆‑导向轻量检测、全局‑局部约束、Meta‑Pruning、Batch‑Channel归一化**。 |
| **姿态估计 & 3D 人体** | 2（[10],[18]） | 直接回归 **3D 网格**、极坐标特征对齐。 |
| **域自适应 / Transfer Learning** | 4（[8],[20],[39],[41? actually 39], [20]) | **分类层迁移、局部生成差异、统一无监督+零样本框架**。 |
| **特征表示 & 通用网络结构** | 5（[16],[24],[27],[30],[31]） | **Deep Image Prior+RED、适应式共分割、2D 结构化表示、SAND特征、元学习剪枝**。 |
| **跨模态/多媒体推理** | 2（[35],[37]） | **音乐‑舞蹈语义关联、时空能量图关系推理**。 |
| **其它** | 3（[17],[36],[45? actually 36], [33]等） | **异构人脸生成、几何感知 Curriculum Learning、Centerline提取**。  

> **总体趋势**：  
> 1. **把先验知识（医学图谱、物理模型）与深度学习融合**，提升可解释性与鲁棒性。  
> 2. **对抗生成与变分自编码器的混合**在少样本学习、形状转换、异构人脸等场景表现突出。  
> 3. **轻量化与自适应机制**（记忆‑导向检测、Batch‑Channel Normalization、Meta‑Pruning）成为移动端与小批量训练的关键。  
> 4. **多尺度与自适应卷积**（如学习式下采样核、空间自适应残差）在去模糊、超分辨率等低层视觉任务中取得显著提升。  

---

## 二、代表性工作详解  

### 1. 医学影像报告生成与自动配准  
- **KERP (Knowledge‑driven Encode‑Retrieve‑Paraphrase) – [1]**  
  - 将 **医学异常图** 与自然语言生成相结合。  
  - **Encode**：使用 **Graph Transformer (GTR)** 将 CNN 提取的视觉特征映射为结构化异常图，融合医学知识库。  
  - **Retrieve**：基于异常图检索文本模板。  
  - **Paraphrase**：对模板做细粒度改写，使报告更贴合具体病例。  
  - 实验在两大医学报告基准上达到 **SOTA**，在异常/疾病分类准确率、人工评估均领先。  

- **基于 GAN 的跨域图像配准 – [4]**  
  - 传统配准方法受限于训练数据分布，本文通过 **GAN+分割信息+迁移学习** 实现 **训练数据无关** 的配准。  
  - 在 **胸片** 与 **脑 MR** 上均超越传统配准算法。  

- **肺部呼吸相检测 – [22]**  
  - 将 **卷积网络 + 频谱图** 用于肺音记录的吸气‑呼气相检测。  
  - 在大样本评估中，吸气相准确率 **97%**、呼气相 **84%**，达到**人工水平**。  

- **支气管定位（Bronchoscope Localization） – [38]**  
  - 两套 **深度学习定位器** 实时将支气管镜位姿映射到术前 CT 上。  
  - 在模拟与真实尸体肺部实验中，**精度 3‑6 mm**，**召回/精确度 77‑94%**。  

- **自适应自动威胁识别（AATR） – [40]**  
  - 针对 **3D CT 行李扫描**，提出 **多尺度 3D 分割 + 多分类 SVM**，具备 **快速适应新威胁材料** 的能力。  
  - 检测概率约 **90%**，误报率 **<20%**。  

- **基于 ROI 的苹果叶病检测 – [25]**  
  - 两阶段网络：**Encoder‑Decoder** 负责 **ROI（叶片/病斑）分割**，**VGG** 负责 **病害分类**。  
  - 通过 **ROI 特征图融合** 提升整体识别率，优于常规迁移学习、双线性模型等。  

- **单图像像素平均数据生成 – [44]**  
  - 通过 **像素‑平均** 方式从单幅医学图像逆向生成训练样本，供 **决策树回归** 用于图像放大。  
  - 在缺乏大规模数据的情境下仍能得到可接受的放大效果。  

### 2. 视频超分辨率与去模糊  
- **Recurrent Back‑Projection Network (RBPN) – [2]**  
  - 采用 **循环编码‑解码** 与 **Back‑Projection** 迭代细化，将每帧视为独立信息源，而非直接堆叠或光流对齐。  
  - 引入 **新视频超分测评基准**，在多个数据集上显著优于已有方法。  

- **学习式下采样核用于非均匀单图去模糊 – [11]**  
  - 传统 **双三次下采样** 会削弱关键边缘信息，本文使用 **CNN 学习的多通道下采样核**，在 **RCAN** 骨干上实现 **+2.59 dB PSNR** 提升。  

- **Motion Deblurring with Adaptive Network – [43]**  
  - **空间自适应残差模块** 自动捕获非均匀运动模糊的位移场；**自注意力** 扩展感受野；**时空递归** 支持视频去模糊。  
  - 与现有方法比模型体积更小、推理更快，接近 **实时**。  

### 3. 少样本 & 零样本学习（Any‑Shot）  
- **f‑VAEGAN‑D2 – [3]**  
  - 将 **VAE** 与 **GAN** 结合，外加 **无条件鉴别器** 学习 **未标记图像的特征边际分布**。  
  - 在 **CUB、SUN、AWA、ImageNet** 上统一提升 **zero‑/few‑shot** 分类，且生成特征可逆回像素空间、可解释。  

- **Adversarial Feature Learning for Few‑Shot – [21]**  
  - 通过 **熵梯度导出的对抗区域注意力** 生成“对抗特征”，迫使分类器在更广阔的特征空间中学习。  
  - 在 **miniImageNet**、**tieredImageNet** 上实现 **SOTA**。  

- **SAND Features – [31]**  
  - 基于 **稀疏相对标签**（相似 / 不相似）学习层次化上下文特征。  
  - 通过负样本选择可调节特征属性，成功迁移到 **视差、语义分割、SLAM、定位** 等多任务，性能提升或持平基线。  

- **CODA – Counting Objects via scale‑aware Adversarial Density Adaptation – [32]**  
  - 采用 **金字塔多尺度 adversarial training** 与 **跨尺度计数一致性约束**，实现对 **未见场景** 的人群计数自适应。  
  - 与完全监督模型相近，且可直接迁移到其他对象计数任务。  

### 4. 3D 形状、姿态、追踪  
- **Iris R‑CNN – [5]**  
  - 基于 **Mask R‑CNN**，创新 **Double‑Circle RPN / CRN** 以及 **双圆 RoI 池化**，专为 **虹膜/瞳孔** 圆形结构设计。  
  - 在 **UBIRIS.v2**、**MICHE** 上显著领先。  

- **Efficient BEV Proposals for 3D Siamese Tracking – [12]**  
  - 将 **Bird‑Eye‑View (BEV)** 投影作为稠密结构化输入，使用轻量 **RPN** 生成少量 3D 提案，随后 **3D Siamese 网络 + 形状补全正则** 进行精细匹配。  
  - 在 **KITTI** 类数据上成功提升 **Success/Precision** 12%/18%。  

- **LOGAN – Latent Overcomplete GAN – [13]**  
  - 使用 **自编码器** 将两域形状映射到 **过完备（overcomplete）潜空间**，在该空间通过 **GAN** 学习跨域转换，配合 **特征保持损失**。  
  - 能自动捕捉 **局部/全局**、**内容/风格** 特征在未配对数据间的保留，实现 **桌子↔椅子** 等形状转换。  

- **MeshGAN – [28]**  
  - 第一次将 **GAN** 直接作用于 **3D 网格**（非体素），实现高保真 **3D 人脸** 生成，展示了 **网格‑级别** 的细节控制能力。  

- **Learning Quadrangulated Patches – [42]**  
  - 将 **局部高程图** 与 **网格四分割** 相结合，学习 **线性字典** 与 **卷积去噪自编码器** 用于 **3D 表面补洞**。  

- **DenseBody – 直接回归 3D 人体网格 – [10]**  
  - 使用 **Encoder‑Decoder CNN** 直接预测 **SMPL‑like** 体网格的 **shape & pose** 参数，舍弃中间关键点/轮廓等子任务。  
  - 在 **Human3.6M、SURREAL、UP‑3D** 上取得 **SOTA** 且运行更快。  

- **Accurate Global Trajectory Alignment – [18]**  
  - 使用 **极柱（pole）与路标** 提取特征，RANSAC‑滑窗匹配后在 **几何代价函数** 中最小化误差，实现 **城市道路** 上的高精度轨迹对齐。  

### 5. 目标检测、姿态与分割（2D）  
- **SAC‑Net – Spatial Attenuation Context – [9]**  
  - 引入 **空间衰减上下文 (SAC)** 模块，动态调节上下文信息的传播衰减系数并通过注意力加权融合，实现对显著目标的全局‑局部感知。  
  - 在 6 大显著目标数据集上显著超过 29 种 SOTA 方法。  

- **Memory‑Guided Mobile Video Object Detection – [14]**  
  - 通过 **轻量记忆模块** 交替使用 **全特征提取器** 与 **“gist” 轻量提取器**，在 **Imagenet VID 2015** 上保持 **70+ FPS**（Pixel 3）且精度领先移动端。  

- **Absolute Pose with Pairwise Constraints – [15]**  
  - 将 **对偶约束** 用于旋转/平移的分离，分别用 **Branch‑and‑Bound** 求解，得到 **线性 O(N)** 的全局最优求解方案。  

- **MetaPruning – [23]**  
  - 训练 **PruningNet**（元网络）直接生成任意剪枝结构的权重，配合 **进化搜索** 高效寻找满足算力约束的子网络，省去搜索期间的微调。  
  - 在 **MobileNet V1/V2、ResNet** 上取得比现有剪枝方法更佳的准确率‑效率平衡。  

- **Micro‑Batch Training with Weight Standardization & Batch‑Channel Norm – [34]**  
  - 提出 **Weight Standardization (WS)** 与 **Batch‑Channel Normalization (BCN)**，在 **1‑2 图/批** 的极小批量场景下实现 **BN** 的平滑与消除奇异性效果。  
  - 在 **分类、检测、分割、视频识别** 多任务上显著提升，且可匹配甚至超越大批量 BN。  

- **Generalized Feedback Loop for Joint Hand‑Object Pose – [41]**  
  - 采用 **CNN 预测 + 反馈回路（深度网络）** 迭代纠正 3D 手部及其交互物体的姿态，纯深度实现 **实时**（单GPU）且在 **hand‑object** 任务上优于现有方法。  

- **Learning Quadrangulated Patches** (already covered)  

### 6. 域自适应、迁移学习 & 统一框架  
- **Enhanced Transfer Learning with ImageNet Classification Layer – [8]**  
  - 探索 **保留 ImageNet 分类层** 的细粒度 fine‑tuning 方案，通过 **层级冻结** 与 **归一化/尺度校准** 提升迁移效果，验证 **分类层携带全局信息** 的假设。  

- **Manifold Criterion Guided Transfer Learning (MCTL) – [20]**  
  - 将 **局部生成差异度量 (LGDM)** 与 **全局生成差异度量 (GGDM)** 融合，引入 **Manifold Criterion (MC)** 评估跨域匹配，生成与目标域更接近的 **中间域**。  
  - 在多项视觉迁移基准上优于 MMD‑类方法。  

- **Unifying Unsupervised DA & Zero‑Shot Visual Recognition – [39]**  
  - 通过 **监督局部保持投影 (SLPP)** 学习 **共用子空间**，兼容 **无标签目标数据**（DA）与 **已知/未知类**（ZSL）两种情形，统一处理 **Office‑Caltech / Office31 / Office‑Home** 等数据集。  

- **Learning from Adversarial Features – [21]**（已在少样本章节）  

### 7. 形状/几何表征、通用特征  
- **DeepRED – Deep Image Prior + RED – [16]**  
  - 将 **Deep Image Prior (DIP)** 与 **Regularization by Denoising (RED)** 融合，在
