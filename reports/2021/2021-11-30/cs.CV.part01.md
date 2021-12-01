# 2021-11-30 · cs.CV · Part 1/1

> 论文数：90 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑11‑30 cs.CV 每日研究动态报告  

**报告宗旨**：根据当日 90 篇 cs.CV 论文的标题与摘要，提炼出当日的热点研究方向、代表性工作及其创新点，归纳同一方向的共性与差异，并对非专业读者进行简要科普解释。所有专有名词、模型、数据集均保持原文英文，报告严格依据摘要内容，不做任何虚构或推断。

---  

## Ⅰ 热点研究方向概览  

| 方向 | 代表性论文（编号） | 关键技术/核心贡献 |
|------|-------------------|-------------------|
| **3D 感知与深度成像** | 1、3、8、9、16、33、34、36、43、46、68、76 | 单光子 SPAD 自适应门控、基于 MAML 的相机畸变适应、3D U‑Net 骨骼管道、神经隐式人体模型、基于 NeRF 的反射建模、LiDAR‑Segmentation 的域连接、事件相机结构光、可微分刚体动力学、面向建筑轮廓的矢量化提取、全景 360° 单目深度估计 |
| **人体姿态与行为识别** | 2、12、13、18、21、22、24、29、31、40、41、44、45、48、49、50、53、55、57、58、60、66、71、73、79、84、85、88、90 | 任务导向的视频段检索、ViT 对抗训练、隐私保护的床上姿态估计、时间演化的图对象编码、CLIP‑驱动视频字幕、生成对抗网络用于图像编辑、零样本语义分割、稀疏点云形状学习、半监督点云实例分割、单样本情感识别、姿态/形状分布建模、动作识别隐私去标识、点云旋转等变网络、3D 人体姿态概率估计、快速运动去模糊、混合采样的 Mixup、面部编辑 NeRF、建筑多边形提取、事件式结构光、不可察觉对抗攻击、拓扑特征用于学习、超网络 StyleGAN 逆向、远距离目标检测的模式感知采样、稀疏点云配准、事件‑图像融合去模糊、光场隐式表示、卫星图像贫困预测 |
| **跨模态 / 多模态检索 / 任务导向交互** | 2、4、5、6、7、10、14、15、19、20、23、25、26、27、28、30、32、35、37、38、39、42、47、52、56、59、61、62、63、64、65、67、69、70、72、74、77、78、80、81、82、83、86、87、89、91、92、93、94、95、96、97、98、99、100 | 新的任务‑驱动视频段检索（AssistSR）、抗遮挡线框检测、无标签域通用 Re‑ID、无蒙版草图编辑、两阶段进化式 GAN‑NAS（EAGAN）、EfficientPose 目标尺寸估计、ViT 统一剪枝、Skeleton‑Action 隐私匿名化、MMPTRACK 多摄像头跟踪大数据集、单视角 3D 重建数据分散度量、CLIP‑驱动指代分割、Patch‑采样增强的 SR、PlantStereo 植物立体匹配基准、Shunted‑Self‑Attention 多尺度 Token、Pose‑Alignment 半监督手部 3D、AI‑Edge 口罩检测与社交距离、GAN‑生成对抗样本保护人脸、Ha‑NeRF 时间‑条件新视图合成、MATRN 多模态文本识别、EdiBERT 统一图像编辑、两阶段抑郁识别、TridentAdapt 三叉域不变特征学习、Voint Cloud 多视点点云、MbLS‑Margin‑Label‑Smoothing 量化校准、ST‑MFNet 多流帧插值、向量场相似性图像配准、NeuSample 神经采样场、低光图像分解增强、无人机塔桩自动检测、MapReader 大规模地图语义分析、GMCNet 部分‑部分点云配准、Semi‑Local Convolution LiDAR、Diffusion Autoencoders 语义可解码表示、Attentive‑Prototype 源‑自由 3D 检测、Adaptive‑Token‑Sampling 动态 Token 采样、AdaViT 自适应 Transformer、Reality‑Check UDA 基准审视、卫星图像贫困估计、Task2Sim 合成数据预训练映射、CCN 多模态事实核查、EfficientNet+pix2pixHD 对糖尿病足溃疡的增强、3D 预训练强归纳偏置、TALISMAN 子模互信息稀有类主动学习、3D 照片风格化、SpaceEdit 统一编辑空间、Light‑Field 隐式表征、CLIP Guess‑who! 游戏实现、灾害图像情感分析 |
| **生成模型 / GAN 搜索 / 生成对抗网络改进** | 7、22、23、33、38、40、43、44、45、46、47、48、49、50、51、54、55、56、57、58、59、60、61、62、63、64、65、66、67、68、69、70、71、72、73、74、75、76、77、78、79、80、81、82、83、84、85、86、87、88、89、90 | **EAGAN** 两阶段进化式 NAS；**GConv** 生成卷积；**CRIS** CLIP‑驱动指代分割；**NeRFReN** 反射‑可分离 NeRF；**EdiBERT** 双向 Transformer 视觉编辑；**HyperStyle** 超网络 StyleGAN 逆向；**Diffusion Autoencoders** 高语义可解码的扩散；**FMD‑cGAN** 移动端快速去模糊；**AirObject** 时序 3D 对象编码；**GMCNet** 部分‑部分配准；**STAR** 系列等…… |

> **说明**：上述表格仅展示了每个方向的核心代表，后文将对每一方向的共性技术、研究动机进行系统阐述，并在子章节中逐篇给出论文的核心贡献与创新点，帮助读者快速定位感兴趣的工作。

---  

## Ⅱ 方向深度分析 & 代表性工作  

### 1️⃣ 3D 感知与深度成像  
#### 1.1 共性技术与挑战  
- **高噪声/遮挡环境的深度获取**：单光子探测器 (SPAD) 受强光堆叠 (pile‑up) 影响；传统固定门控无法依据场景信息动态调整。  
- **相机畸变与标定成本**：多数 3D 姿态/深度模型在无畸变数据集上训练，实际部署时需适配各类畸变镜头。  
- **稀疏/不完整数据**：医学 CBCT、植株立体匹配、三维衣物纹理均面临稀疏点云或遮挡导致的纹理缺失。  
- **可微分物理/隐式表示**：NeRF、SDF、隐式神经场提供高质量视图合成，但对多反射、时间变化、物理约束仍不够稳健。  

#### 1.2 关键论文与创新点  

| 编号 | 题目 | 关键贡献 |
|------|------|----------|
| **1** | **Adaptive Gating for Single‑Photon 3D Imaging** | 基于 **Thompson sampling** 的自适应门控，每次采集后更新门位，以最小化深度误差；在强日光下显著降低 pile‑up 并提升采集速率。 |
| **3** | **Camera Distortion‑aware 3D Human Pose Estimation in Video with Optimization‑based Meta‑Learning** | 将 **MAML** 视为针对特定相机畸变的任务；利用 **synthetic distortion generation** 生成畸变关键点；推理阶段加入 **骨长对称约束** 免相机标定。 |
| **8** | **Automatic tracing of mandibular canal pathways using deep learning** | 端到端 **3D U‑Net** 训练中心线作为 GT；后处理修正曲线；在 CBCT 中实现高精度的解剖管道追踪。 |
| **9** | **LatentHuman: Shape‑and‑Pose Disentangled Latent Representation for Human Bodies** | 基于 **kinematic model** 的隐式表示，**形状/姿势** 潜在空间完全解耦；可直接用于 **pose animation、shape interpolation** 等任务。 |
| **16** | **Robust 3D Garment Digitization from Monocular 2D Images for 3D Virtual Try‑On Systems** | 通过 **2D 边界关键点 → Thin‑Plate‑Spline** 将纹理映射到 UV；使用 **深度纹理补全网络** 填补遮挡洞；大规模合成数据 + 少量真实标注实现跨姿态、纹理鲁棒。 |
| **33** | **NeRFReN: Neural Radiance Fields with Reflections** | 将场景分为 **transmitted** 与 **reflected** 两个 NeRF；利用几何先验与专门训练策略实现 **复杂镜面反射** 的视觉一致性与深度估计。 |
| **34** | **ConDA: Unsupervised Domain Adaptation for LiDAR Segmentation via Regularized Domain Concatenation** | 构建 **intermediate domain**（源+目标细粒交换信号），通过 **anti‑aliasing 正则** 与 **entropy aggregator** 稳定自训练；显著提升跨域 LiDAR 分割。 |
| **36** | **ARTSeg: Employing Attention for Thermal images Semantic Segmentation** | 采用 **RCNN + additive attention** 适配热成像；在低光/夜间条件下实现 **IoU** 超越同类方法。 |
| **43** | **DiffSDFSim: Differentiable Rigid‑Body Dynamics With Implicit Shapes** | 使用 **SDF** 隐式形状表示刚体接触；可对 **摩擦、质量、形状** 参数进行梯度反向传播，实现端到端物理推理。 |
| **68** | **PolyWorld: Polygonal Building Extraction with Graph Neural Networks in Satellite Images** | 直接预测 **building vertices**，用 **GNN** 学习连边强度，并通过 **可微分最优运输** 求解顶点配对；高精度矢量化建筑提取。 |
| **76** | **360MonoDepth: High‑Resolution 360° Monocular Depth Estimation** | 将 360° 全景投影到 **tangent plane**，使用最先进的 **perspective depth estimator**；随后 **可变形多尺度对齐 + 梯度域融合** 合成全景深度图。 |

#### 1.3 趋势观察  
- **自适应策略**（如 Thompson sampling、Meta‑learning）正逐渐取代传统固定参数；能够在**高噪声、强光、畸变**等极端环境中保持稳健。  
- **隐式神经场 + 物理约束** 正在融合（NeRFReN、DiffSDFSim），未来可能在 **可解释渲染** 与 **真实感交互** 中发挥更大作用。  
- **多模态融合**（CMMPNet、PolyWorld、ConDA）表明仅凭单一视觉信号已难以满足复杂场景需求，**图像+轨迹/激光点云** 的共同学习是趋势。  

---

### 2️⃣ 人体姿态、行为与情感识别  

| 编号 | 题目 | 亮点 |
|------|------|------|
| **2** | **AssistSR: Task‑oriented Video Segment Retrieval for Personal AI Assistant** | 新任务 **TQVSR**（图像‑盒‑文本检索），构建 **AssistSR** 数据集（3.2k 多模态问答），提出 **Dual Multimodal Encoders (DME)**。 |
| **12** | **Pyramid Adversarial Training Improves ViT Performance** | **PyramidAT** 采用 **matched dropout & stochastic depth** ，在 **ViT‑B** 上提升 1.82% 准确率，同时提升 7 项 OOD 鲁棒性指标。 |
| **13** | **In‑Bed Human Pose Estimation from Unseen and Privacy‑Preserving Image Domains** | 使用 **Multi‑modal Conditional VAE** 与 **HRNet**，仅凭单模（热红外或深度）即可实现与多模态同等姿态估计。 |
| **18** | **AirObject: A Temporally Evolving Graph Embedding for Object Identification** | 将 **时序卷积 + 图注意力编码** 生成 **全局关键点图嵌入**，在 **视频对象识别** 中对 **遮挡、视角、形变** 均表现出色。 |
| **21** | **CLIP Meets Video Captioning: Concept‑Aware Representation Learning Does Matter** | 对比 **CLIP** 与 **ImageNet‑Pretrain**，发现 **概念感知** 更关键；提出 **Dual Concept Detection (DCD)** 辅助学习概念-视频对应关系。 |
| **24** | **Zero‑Shot Semantic Segmentation via Spatial and Multi‑Scale Aware Visual Class Embedding** | **SM‑VCENet** 在无语言模型情况下，以 **多尺度 + 空间注意** 丰富视觉类嵌入，显著提升 **PASCAL‑5i** 与新建 **PASCAL2COCO** 基准。 |
| **31** | **Two‑stage Temporal Modelling Framework for Video‑based Depression Recognition using Graph Representation
