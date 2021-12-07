# 2021-12-06 · cs.CV · Part 1/1

> 论文数：65 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑12‑06  Computer Vision（cs.CV）每日研究动态报告  
**论文总量：65 篇**  

本报告遵循“**热点‑代表性‑新方法‑趋势**”的结构，对当天所有论文的核心贡献、技术要点、任务场景以及实验设置进行系统梳理。所有专有名词、模型、数据集、损失函数等均保留原文英文形式，未出现的推断信息一律不写。

---

## 1. 热点方向概览  

| 方向 | 关键技术/关键词 | 代表性论文（数量） |
|------|----------------|-------------------|
| **文档图像质量提升** | Deep‑learning、binarization、deblurring、denoising、defading、watermark removal、shadow removal、超分辨率、曝光校正、bleed‑through removal | 1 |
| **稀疏/少样本学习** | Few‑shot / One‑shot detection、Meta‑learning、Zero‑shot、Low‑shot Object Detection、Few‑shot Fashion Landmark、Label Hallucination、Few‑shot Classification, Few‑shot Writer ID | 4, 7, 14, 60, 16 |
| **跨模态/多模态融合** | RGB‑IR fusion、Multispectral fusion、Cross‑Modality Attentive Feature Fusion、Text‑Image‑to‑Video (TI2V)、Multimodal Retrieval (SIMAT)、Vision‑Language pre‑training (FaRL) | 36, 27, 15, 45, 41 |
| **3D 感知与重建** | LiDAR range‑image, SDF reconstruction, Hand‑mesh (MobRecon), Point‑cloud tracking (PTTR), 3D‑scene 4D contrastive, NeRF with dense depth priors, Input‑level inductive biases, Self‑supervised camera calibration | 9, 6, 25, 35, 57, 54, 58 |
| **生成与风格迁移** | Talking‑face generation (AVCT)、Texture‑Reformer、Deep Retinex Fusion、Text‑2‑Mesh、DoodleFormer、Creative sketch generation、NeRF density prior、Image‑melody VAE | 5, 11, 27, 50, 56, 57, 34 |
| **可解释性 & 人机交互** | Prototype‑based classification (ProtoPool)、Human‑Centric evaluation (HIVE)、Explainability‑human evaluation (What I Cannot Predict…)、Visual‑RL causal interpretation (TSCI)、Context‑aware attack、Human‑interpretability of visual explanations | 30, 47, 64, 37, 51, 65 |
| **自监督 / 领域适应** | Contrastive learning (IR‑PV defect detection, 4DContrast)、Self‑supervised depth‑pose, Mixed‑domain ActiveStereo (ActiveZero)、Domain‑adaptation for segmentation (surveys, methods) | 33, 35, 39, 8, 53 |
| **模型压缩 / 量化** | Zero‑shot quantization (GZSQ)、Forward compatible retrieval (FCT) | 20, 13 |
| **视觉跟踪 / 视频处理** | DCF 与 Siamese tracker survey、Multi‑stage VSR (PP‑MSVSR)、Video‑object segmentation correction (RPCMVOS) | 21, 18, 24 |
| **伦理、创意 & 应用** | 伦理与创意工作坊、艺术生成、风格化粒子/创意绘画 | 42, 34 |

> 以上热点相互交叉：例如 **自监督+跨模态**（ActiveZero、4DContrast），**少样本+元学习**（MetaCloth），**生成+跨域**（HumanNeRF、Deep Retinex Fusion），以及 **可解释性 + 人机交互**（HIVE、ProtoPool）。

---

## 2. 代表性综述与调研  

### 2.1 文档图像增强综述  
- **《A Survey on Deep learning based Document Image Enhancement》**  
  - 系统梳理了深度学习在 **二值化、去模糊、去噪、去褪色、去水印、去阴影** 六大任务中的方法、数据集与评价指标。  
  - 进一步指出 **过/欠曝光校正、超分辨率、渗色去除** 等未受关注的方向，并给出 **研究空白与未来机会**。  

### 2.2 低样本目标检测综述  
- **《A Survey of Deep Learning for Low-Shot Object Detection》**  
  - 明确划分 **One‑Shot、Few‑Shot、Zero‑Shot** 检测以及 **半监督、弱监督、增量 LSOD** 四类扩展。  
  - 对比了各类方法的 **性能、优势与局限**，并给出 **挑战（定位难、类别偏移、标注稀缺）** 与 **潜在研究方向**（如更高效的特征共享、跨域迁移）。  

### 2.3 视觉目标跟踪综述  
- **《Visual Object Tracking with Discriminative Filters and Siamese Networks: A Survey and Outlook》**  
  - 回顾了 **DCF** 与 **Siamese** 两大流派的 **核心公式、实现细节** 以及 **9 大公开基准** 的评测结果。  
  **展望** 部分提到 **轻量化、跨模态、端到端学习** 仍是热点。  

### 2.4 语义分割领域适应综述  
- **《Unsupervised Domain Adaptation for Semantic Image Segmentation: a Comprehensive Survey》**  
  - 综述了 **自监督、对抗、生成式、伪标签** 四大类适应技术，并系统列出 **公开数据集、评测协议**。  
  - 强调 **多源域、源‑free、测试时适应** 逐步成为下一代趋势。  

### 2.5 视觉解释的人因评估  
- **《HIVE: Evaluating the Human Interpretability of Visual Explanations》** 与 **《What I Cannot Predict, I Do Not Understand: A Human‑Centered Evaluation Framework for Explainability Methods》**  
  - 两篇工作分别提出 **大规模实验平台 (HIVE)** 与 **心理物理学实验框架**，评测 **GradCAM、BagNet、ProtoPNet、ProtoTree** 等方法对 **人类信任、任务理解** 的影响。  
  - 结果显示 **解释能够提升信任**，但 **难以帮助人区分正确/错误预测**，呼吁 **从单纯定量评价转向更丰富的人机交互评价**。  

---

## 3. 新颖方法逐任务拆解  

### 3.1 图像/文档增强  

| 论文 | 任务 | 方法亮点 | 数据/实验 |
|------|------|----------|----------|
| **[1] Survey** | 文档图像六大子任务 | 系统梳理，指出未受关注任务（曝光校正、超分辨率、渗色） | 多公开文档数据集 |
| **[10] Adjusting Ground‑Truth Annotations** | 3D 结构描绘的注释修正 | 将标注视为 **active contour (snake)**，可在训练时自适应变形纠正拓扑错误 | 采用公开 3D 结构数据 |
| **[11] Texture Reformer** | 交互式纹理迁移 | **三阶段** (全局结构对齐 → 局部纹理细化 → 整体效果增强) + **学习‑free VSTR**；速度提升 **2–5 量级** | 多纹理迁移基准 |
| **[27] Deep Retinex Fusion** | 红外‑可见融合 & 超分辨率 | **自监督、无数据**：生成 **ZipperNet、LightingNet、AdjustingNet** 先学习先验，再用 **Retinex** 损失实现自适应融合 | 与有数据的 SOTA 方法对比 |

### 3.2 目标检测与分割  

| 论文 | 任务 | 创新点 | 数据/评测 |
|------|------|--------|-----------|
| **[14] LSOD Survey** | 低样本目标检测 | 把 **检测** 与 **分类** 的少样本学习统一，提出 **扩展子任务** (semi‑, weak‑, incremental) | 各类少样本检测基准 |
| **[15] MAGE (TI2V)** | 文本驱动图像‑视频生成 | **Motion Anchor** 结构存储 **appearance‑motion 对齐** 表征；使用 **3‑D axial transformer** 实现递归帧生成 | 新建 **MNIST‑CATER** 文本‑视频对 |
| **[24] RPCMVOS** | 视频对象分割 (半监督) | **Propagation / Correction** 双调制器，分离 **可靠参考** 与 **时空相关性**；加入 **可靠特征补丁池** 与 **可靠性过滤器** | YouTube‑VOS18/19、DAVIS17 |
| **[38] Fusion Detection (Distance‑Decay IoU + Dempster‑Shafer)** | 多源遥感目标检测 | **距离衰减 IoU** 实现尺度不变配对；**加权 D‑S 证据理论** 融合光学与 SAR 检测，无需大量配对数据 | 自建舰船数据集 |
| **[31] ALIKE** | 关键点检测 & 描述 | **部分可导** 检测模块 + **reprojection loss** + **dispersity peak loss** 直接优化亚像素关键点；轻量化网络 **95 FPS** | Homography、姿态、重定位基准 |
| **[46] CIR** | 可控解耦表示学习 | **Controllable Interpolation Regularization**：在 latent 空间做受控插值；利用编码器实现 **完全解耦+凸性** 正则化 | 与 **ELEGANT、I2I‑Dis、GZS‑Net** 结合评测 |
| **[53] Domain‑Adapt Seg Survey** | 语义分割无监督适应 | 综述 5 年进展，覆盖 **对抗、伪标签、跨域生成、源‑free、测试时适应** 等 | 多公开分割数据集 |
| **[48] Semantic Segmentation In‑the‑Wild Without Seeing Any Segmentation Examples** | 零标注分割 | 采用 **CLIP** + 可解释性生成 **伪分割图** + **test‑time augmentation** → 高质量像素标签；随后单图分割 | 评价稀有类别图像 |
| **[43] Label‑Efficient Segmentation with Diffusion Models** | 少量标注分割 | 直接利用 **预训练扩散模型的中间激活** 作为像素级特征，搭配极少标注实现 **显著提升** | 多数据集实验 |
| **[44] Diffusion for Implicit Segmentation Ensembles** | 医疗图像分割 | 通过 **条件化采样** 与 **D‑S 证据理论** 产生 **分割 mask 分布** 与 **不确定性图**；在 **BRATS2020** 上验证 | - |

### 3.3 3D 感知与重建  

| 论文 | 任务 | 关键技术 | 数据/实验 |
|------|------|----------|-----------|
| **[9] Revisiting LiDAR Registration & Reconstruction** | LiDAR 注册 & SDF 重建 | **圆柱范围图** (range image) + **多尺度注册 + 密集 SDF**；实现 **100 Hz 注册** 与实时 SDF | KITTI + 自建室内外数据集 |
| **[6] MobRecon** | 单目手部 Mesh 重建 | **轻量化 2D 编码** + **Depth‑separable spiral convolution**；创新 **MapReg** 融合热图与回归；**Pose‑pooling -> 顶点提升** | FreiHAND, RHD, HO3Dv2 |
| **[25] PTTR** | 点云目标跟踪 | **Relation‑Aware Sampling** + **Point Relation Transformer** (self‑/cross‑attention)；**两阶段粗‑细预测**；Waymo 开源跟踪基准 | Waymo Open Dataset |
| **[35] 4DContrast** | 3D 场景理解 (预训练) | 利用 **动态 4D 对应** 进行 **对比学习**；合成 3D 形体运动数据做 **augmentation**；提升 **语义分割、目标检测、实例分割** | 多 3D 语义基准 |
| **[57] Dense Depth Priors for NeRF** | 稀疏视角下的 NeRF 重建 | 先做 **SfM 稀疏深度** → **深度补全** → 生成 **密集深度 & 不确定度** 供 NeRF 优化；**18 张图**即可渲染完整房间 | 室内数据集 |
| **[54] Input‑level Inductive Biases for 3D Reconstruction** | 多视点深度估计 | 将 **相机、射线、极线** 编码为 **模型输入**，使用 **Perceiver** 统一处理；不改网络结构仍保持 **数据效率** | 多视点深度基准 |
| **[58] Self‑Supervised Camera Self‑Calibration** | 相机标定 | 通过 **视频自监督** 推断 **每序列标定参数**，支持 **透视、鱼眼、全景** 多种模型；在 **EuRoC** 上取得 SOTA | - |
| **[59] Learning Connectivity with GCNs** | 骨架动作识别 | 同时学习 **卷积参数 + 变换基**，优化 **拓扑变换目标**；在 **NTU RGB‑D** 等骨架数据上优于手工图结构 | - |
| **[39] 3D Hierarchical Refinement & Augmentation for Depth & Pose** | 单目深度 & 位姿 | **分层协同**：粗姿态 → 视图合成 → 残差姿态 → 细化；引入 **3D 图像增强**（在 3D 空间合成新视图） | KITTI |
| **[55] CSG0: Continual Urban Scene Generation with Zero Forgetting** | 城市场景 GAN 续训 | **无遗忘** 的 **知识转移 + 小额记忆**；在 **低数据** 环境下优于逐域训练的 **多模型** 方案 | 城市场景数据集 |

### 3.4 生成模型与跨模态  

| 论文 | 任务 | 创新点 | 数据/实验 |
|------|------|--------|-----------|
| **[5] One‑shot Talking Face (AVCT)** | 单人说话视频生成 | **Audio‑Visual Correlation Transformer** 通过 **phoneme** 编码跨说话人泛化；**motion‑field transfer** 解决 **人脸形状差异** | 多说话人视频 |
| **[12] HumanNeRF** | 动态人类自由视角渲染 | **像素对
