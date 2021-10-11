# 2021-10-10 · cs.CV · Part 1/1

> 论文数：27 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑10‑10 cs.CV 研究动态报告  

## Ⅰ. 当日热点方向概览  

| 序号 | 方向 | 涉及论文（标题） |
|------|------|------------------|
| 1 | **遥感地图更新** | 1 《Beyond Road Extraction: A Dataset for Map Update using Aerial Images》 |
| 2 | **点云与 3D 感知** | 2 《3D Object Detection Combining Semantic and Geometric Features from Point Clouds》、12 《6D‑ViT: Category‑Level 6D Object Pose Estimation via Transformer‑based Instance Representation Learning》 |
| 3 | **人脸/身份相关技术** | 3、8、13、17、19（细粒度人脸再现、无监督纹理生成、条件式 3D 重建、姿势/凝视估计、身份引导的多模态轮廓生成） |
| 4 | **从草图到视频的合成** | 4 《Sketch Me A Video》 |
| 5 | **多标签图像识别与关系建模** | 5 《Transformer‑based Dual Relation Graph for Multi‑label Image Recognition》 |
| 6 | **密集人群定位、计数** | 6 《LDC‑Net: A Unified Framework for Localization, Detection and Counting in Dense Crowds》 |
| 7 | **神经架构搜索（NAS）新方法** | 7 《ZARTS: On Zero‑order Optimization for Neural Architecture Search》 |
| 8 | **自监督 / 弱监督特征学习** | 10 《Weakly Supervised Contrastive Learning》、11 《Digging Into Self‑Supervised Learning of Feature Descriptors》 |
| 9 | **Person Re‑Identification 综合综述** | 9 《Deep learning‑based person re‑identification methods: A survey and outlook of recent works》 |
|10| **图神经网络压缩** | 16 《Haar Wavelet Feature Compression for Quantized Graph Convolutional Networks》 |
|11| **跨域/半监督通用学习** | 15 《Better Pseudo‑label: Joint Domain‑aware Label and Dual‑classifier for Semi‑supervised Domain Generalization》 |
|12| **Vision Transformer 结构裁剪** | 20 《Global Vision Transformer Pruning with Hessian‑Aware Saliency》 |
|13| **医学/结构检测与合成** | 14、21、22、23、26（UAV 结构损伤、细胞检测、合成生理信号、RGB‑D 显著目标、重叠显微成像） |
|14| **安全/安防检测** | 24、25（X‑射线违禁品检测、需求驱动的目标检测） |
|15| **矢量化与漫画数字化** | 18 《MARVEL: Raster Manga Vectorization via Primitive‑wise Deep Reinforcement Learning》 |
|16| **公共卫生视觉感知** | 27 《BEV‑Net: Assessing Social Distancing Compliance by Joint People Localization and Geometric Reasoning》 |

> **总体趋势**：  
> 1. **从“检测”向“更新、解释、交互”迁移**——遥感地图更新、需求驱动检测、跨域伪标签等把模型从一次性预测扩展到持续迭代的系统。  
> 2. **多模态、跨域特征融合**成为主流：点云 + voxel、RGB + Depth + Shape Prior、Sketch + Motion、Contour + Identity 等多路信息共同提升鲁棒性。  
> 3. **Transformer 与自监督的深度渗透**：从图像多标签识别到 6D‑pose 再到 Vision Transformer 剪枝，Transformer 已不再是“新奇”而是主流结构；同时弱监督/自监督对标签稀缺场景提供了强有力的替代方案。  
> 4. **资源受限场景的高效化**：Haar 小波压缩、全局结构剪枝、半监督 NAS、重叠显微成像等，均针对算力、带宽或数据获取成本进行系统性优化。

下面对每一篇论文进行**核心贡献、技术要点、实验验证及潜在应用**的详细梳理，并在相同方向内部进行**共性与差异**的比较。

---

## Ⅱ. 代表性工作详解  

### 1️⃣ 遥感地图更新 — 《Beyond Road Extraction: A Dataset for Map Update using Aerial Images》  

- **核心贡献**：首次提出 **MUNO21** 数据集，专注于 **地图更新（Map Update）** 而非传统的从零提取道路。数据集中每幅航空图像都配有 **add / remove / shift** 三类标注，要求模型在保留已有正确道路的前提下，仅对变化区域进行修改。  
- **技术要点**：通过对现有 **road extraction** 基线（DeepLabV3+, UNet 等）进行直接评估，揭示这些方法在 **误删、误增** 方面仍有显著缺陷。  
- **实验结果**：在 MUNO21 上所有 SOTA 方法的 mIoU 均低于 70%，尤其在细小道路和道路位移（shift）上表现不佳，说明 **精细化、局部化的更新策略** 仍是未解决的挑战。  
- **应用前景**：可直接用于自动化的 **导航地图维护**、灾后道路恢复、无人驾驶地图持续更新等实际工程场景。  

> **与传统道路提取的差异**：传统数据集（如 DeepGlobe、SpaceNet）假设地图全为未知，而 MUNO21 需要 **增量学习** 与 **误差约束**，推动研究者探索 **对比学习 / 变更检测** 等新范式。

---

### 2️⃣ 点云 3D 检测 & 6D Pose — 《3D Object Detection Combining Semantic and Geometric Features from Point Clouds》 & 《6D‑ViT: Category‑Level 6D Object Pose Estimation via Transformer‑based Instance Representation Learning》  

| 论文 | 关键创新 | 结构与模块 | 评测数据 | 主要成绩 |
|------|----------|-----------|----------|----------|
| **SGNet** (2) | **Voxel‑to‑Point Module (VTPM)** 把 voxel 语义特征投回点云空间，实现 **anchor‑free** 检测；**Confidence Adjustment Module (CAM)** 引入 **center‑boundary‑aware** 注意力，校正 RoI 置信度。 | 两阶段：第一阶段基于 voxel‑CNN 提取粗特征；第二阶段 VTPM + 点层 MLP 完成细粒度定位。 | KITTI（car, pedestrian, cyclist） | 在 **cyclist** 类别上 3D Easy 1st、Moderate 2nd，显著优于 PV‑RCNN、SECOND。 |
| **6D‑ViT** (12) | **双流 Transformer**：Pixelformer（RGB）+ Pointformer（点云）+ **全 MLP 解码器**；引入 **形状先验（categorical shape priors）** 进行密集实例表示（对应矩阵 + 形变场）。 | Encoder‑Decoder 结构，跨模态特征通过 **Multi‑Source Aggregation Network** 融合，最终通过 **对应关系求解 6D pose**。 | NOCS‑REAL275、CAMERA25 (synthetic + real) | 在 **Category‑Level 6D Pose** 任务上超越 PoseCNN、PV‑Nets，尤其在遮挡与形变场景保持鲁棒。 |

- **共性**：均采用 **点云 + 语义特征融合**，但 **SGNet** 侧重 **检测（Bounding Box）**，通过 **anchor‑free** 解决小目标（cyclist）难检；**6D‑ViT** 则把 **Transformer** 用于 **实例级稠密表示**，实现 **姿态估计**。  
- **技术趋势**：**Voxel‑point 双流**、**Transformer‑based 稠密特征** 以及 **先验形状引入** 成为提升 **几何精度** 的关键手段。  

---

### 3️⃣ 人脸与身份保真技术  

| 论文 | 任务 | 创新点 | 数据集 | 主要成果 |
|------|------|--------|--------|----------|
| **3** 《Fine‑grained Identity Preserving Landmark Synthesis for Face Reenactment》 | 人脸复现（Face Reenactment） | **Landmark Synthesis Network** 生成 **细粒度、平滑的 landmark 序列**；引入 **ID‑preserving loss、前背景掩码 loss、边界 loss**。 | 自建 **BeautySelfie** + **VoxCeleb1** | 生成的人脸在 **身份保持** 与 **边界清晰度** 上优于 FOMM、Face2Face。 |
| **8** 《Unsupervised High‑Fidelity Facial Texture Generation and Reconstruction》 | 3D 人脸纹理生成 & 重建 | **无监督** 从自然图像学习纹理；融合 **预训练 2D 生成器** 与 **深度特征操作**；利用 **3DMM** 精确对齐，实现 **纹理/几何统一生成**。 | 多个公开 3D 人脸数据集（FFHQ、AFLW2000‑3D） | 在 **纹理细节、逼真度** 上跑到 **SOTA**（LPIPS、FID）并且不依赖 **扫描纹理**。 |
| **13** 《Self‑Supervised 3D Face Reconstruction via Conditional Estimation》 | 单张图像到 3D 参数的自监督重建 | **Conditional Estimation (CEST)**：每个参数（形状、反射、姿态、光照）在 **估计时相互条件化**；加入 **反射对称性** 与 **跨帧一致性**。 | In‑the‑wild 视频（YouTube‑Faces） | 在 **Euler 角、形状误差** 上超越基准（PRNet、DECA），且无需任何标注 3D 参数。 |
| **17** 《FLAME: Facial Landmark Heatmap Activated Multimodal Gaze Estimation》 | 3D 注视点估计 | **眼部 landmark heatmap** 作为 **多模态输入** 进入主干网络，实现 **无个人校准**；显著提升 **ColumbiaGaze、EYEDIAP** 的误差。 | ColumbiaGaze、EYEDIAP | 相比 SOTA 提升约 **10%**（MAE). |
| **19** 《Identity‑guided Face Generation with Multi‑modal Contour Conditions》 | 基于轮廓的身份保真人脸生成 | **双编码器**：身份编码器 + 主轮廓编码器 → 融合后循环喂入 **预训练 StyleGAN**；支持 **低分辨率图、草图、语义标签** 多模态。 | 多模态轮廓数据集（自建） | 生成 **1024×1024** 高分辨率、身份一致的照片；首次实现 **identity‑guided + multi‑modal contour**。 |

- **共性分析**：所有工作都围绕 **“保持身份信息”** 这一核心目标展开，但切入点不同：  
  - **3** 与 **19** 均采用 **landmark / contour** 作为结构线索；前者侧重 **动态序列（视频）**，后者聚焦 **高分辨率静态生成**。  
  - **8** 与 **13** 处理 **纹理/几何** 的 **逆向问题**，前者强调 **无监督纹理学习**，后者通过 **条件估计** 实现 **自监督 3D 参数回归**。  
  - **FLAME** 则把 **生理结构（眼部 landmarks）** 引入 **姿态/凝视** 估计，展示了 **结构先验** 在细粒度任务中的价值。  

- **技术趋势**：**结构先验 + 强身份特征融合** 成为提升 **跨模态、跨任务** 人脸系统的关键；同时 **自监督** 与 **无标注数据** 的利用正在快速成熟，降低了对高质量 3D/ID 标注的依赖。

---

### 4️⃣ 草图到视频合成 — 《Sketch Me A Video》  

- **任务定义**：仅凭 **两张粗糙手绘草图**（起始帧 / 结束帧）生成 **逼真的人物肖像视频**，完全摆脱了对 **指导视频** 或 **时间序列** 的需求。  
- **关键模块**  
  1. **Feature Retrieve and Projection (FRP)**：将输入草图划分为局部部件，分别检索对应的 **语义特征**，并投射生成 **起始/结束帧**，缓解草图风格多样带来的 **out‑of‑domain** 问题。  
  2. **Motion Projection + Feature Blending**：在训练阶段使用真实视频，学习 **motion space（正态分布）**；测试时将采样的运动向量与 FRP 输出的语义特征进行融合，实现 **时序补全**。  
- **数据与实验**：组合 **CelebAMask‑HQ**（高质量人像分割） 与 **VoxCeleb2**（大规模人声/视频）进行训练；在 **LPIPS、FVD** 等指标上显著优于基线（如 vid2vid、first‑order‑model）。  
- **意义**：打开了 **低成本内容创作** 的新路径，对动画、游戏原画、教育培训等行业具有直接商业价值。

---

### 5️⃣ 多标签图像识别 — 《Transformer‑based Dual Relation Graph for Multi‑label Image Recognition》  

- **核心思想**：构建 **结构关系图（Structural Relation Graph）** 与 **语义关系图（Semantic Relation Graph）** 两条互补的关系链路，实现对 **长距离上下文** 与 **语言层次** 的双重建模。  
- **技术细节**  
  - **结构图**：跨尺度 **Transformer** 编码器捕获 **空间上下文**，帮助识别尺度差异大的目标。  
  - **语义图**：利用 **预训练词向量（word2vec / GloVe）** 以及 **显式语义约束**，动态建模标签之间的
