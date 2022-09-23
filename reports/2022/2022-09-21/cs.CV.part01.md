# 2022-09-21 · cs.CV · Part 1/1

> 论文数：54 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑09‑21 cs.CV 每日研究动态报告  
**共计 54 篇论文**（约 11 KB 文本），涵盖 **图像/视频修复、姿态与动作识别、跨模态感知、低资源学习、3D 场景理解、医学/遥感/安全应用等**多个前沿方向。以下报告严格依据摘要撰写，**不加入任何未出现的推断**，并保留所有专有名词、模型、数据集名称。

---

## Ⅰ. 热点方向概览  

| 热点方向 | 代表性论文（序号） | 关键技术趋势 |
|----------|-------------------|--------------|
| **Transformer 及其变体在视觉任务中的再度渗透** | 3、5、10、20、33、45、50 | ① 将 **Swin Transformer**、**MDETR**、**Vision Transformer** 等用于分割、检测、零样本分类、SAR 检测等；② 探索 **多模态**（图文、图文‑问答）对齐；③ 关注 **高维条件**（attention‑vs‑concat）以及 **注意力层的速度/精度改进**。 |
| **低资源 / Few‑Shot / 跨域学习** | 2、18、19、20、34、35、38、44、48、54 | ① 通过 **局部图卷积**、**查询引导**强化细粒度特征；② **Domain Generalization**（AirFi）和 **无标签合成‑迁移**（影子生物特征）实现跨场景泛化；③ **跨域GAN‑逆向**、**标签分布学习**提升跨数据集鲁棒性。 |
| **三维感知与道路/道路网络/自动驾驶** | 7、17、29、31、32、36、37、46、47、49、56 | ① **Transformer + 实例分割**（RNGDet++）提升道路网络图检测；② **动态立体视觉**（BEVStereo）解决深度歧义；③ **安全约束**（USC）为 3D 检测引入几何安全度量；④ **事件相机关键点**、**光流 SNN**展示高帧率稀疏传感的潜力。 |
| **特定场景的感知与应用** | 1、4、6、8、11、13、14、15、21、22、23、24、25、26、27、28、30、40、41、42、43、45、52、53 | 包括 **图像修复/涂抹**、**影子生物识别**、**作物燃烧遥感**、**水下目标检测综述**、**低分辨率注视估计**、**姿态‑跨域生成**、**动态环境室内定位**、**核方法求平均**、**盲超分辨率模型驱动网络**、**医学分割技巧汇总**、**点云层次结构**、**持续 VQA**、**文本‑VQA 3D 空间推理**、**深度注意力多尺度**、**面部动画体积渲染**、**数据‑自由蒸馏**、**鲁棒网络结构搜索**、**热图像超分辨率**、**静态图像动画**、**人像再光照**、**3D 人体姿态基准**、**神经场注意力对比**、**机器视觉压缩率‑失真**、**摄像头对齐优化**。  

> **总体趋势**：  
> 1. **Transformer 逐步成为跨模态/多尺度特征提取的通用骨干**，但围绕 **计算开销** 与 **稀疏/高维条件** 的改进仍是热点。  
> 2. **低资源学习（few‑shot、zero‑shot、domain‑generalization）** 与 **合成↔真实迁移** 并行发展，体现出从“大数据”向“少样本+合成”转向。  
> 3. **3D 场景理解** 正从“单目/多视图+深度估计”向 **动态/安全约束、事件流、神经场**等更真实环境扩展。  
> 4. **应用导向**（道路网络、作物燃烧、医学分割、航空遥感、智能药车等）继续催生 **专用数据集** 与 **任务驱动的模型创新**。  

下面分模块对 **每篇论文的核心贡献、方法特点、实验对象或应用场景** 进行细致梳理。

---

## Ⅱ. 细分技术模块与代表性工作  

### 1. 图像/视频修复与生成  

| # | 题目 | 关键贡献 |
|---|------|----------|
| **1** | *Progressive with Purpose: Guiding Progressive Inpainting DNNs through Context and Structure* | 提出 **GLE（Gaussian‑Laplacian Extraction）模块**，受金字塔思想启发，分别抽取高频（结构）与低频（上下文）特征；通过 **层层堆叠** 实现 **渐进式填充**，在多个 SOTA 基准上实现显著提升。 |
| **41** | *Animating Still Images* | 将 **图像分割 + in‑painting + 三角网格动画** 结合，实现对单张 2D 静态图的动态化，突出 **全流程深度学习驱动的局部运动生成**。 |

### 2. 跨模态 / 多模态感知  

| # | 题目 | 方法亮点 |
|---|------|----------|
| **3** | *PicT: A Slim Weakly Supervised Vision Transformer for Pavement Distress Classification* | 基于 **Swin Transformer**，提出 **Patch Labeling Teacher**（迭代生成伪标签）和 **Patch Refiner**（聚类挑选高危 Patch），在 CQU‑BPDD 上提升 +2.4% P@R、+3.9% F1，并实现 7× 训练加速。 |
| **5** | *Exploring Modulated Detection Transformer as a Tool for Action Recognition in Videos* | 将 **MDETR**（多模态检测 Transformer） **零样本** 应用于 **Atomic Visual Actions**，证明 **跨任务泛化** 的可能性，虽未夺冠但提供重要实验基线。 |
| **10** | *Position‑Aware Relation Learning for RGB‑Thermal Salient Object Detection* | 基于 **Swin**，设计 **Signed Distance Map Auxiliary Module (SDMAM)** 与 **Feature Refinement with Directional Field (FRDF)**，显式建模 **像素间距离/方向关系**，提升 RGB‑Thermal SOD 边界清晰度。 |
| **19** | *AirFi: Empowering WiFi‑based Passive Human Gesture Recognition to Unseen Environment via Domain Generalization* | **Domain‑generalization框架**，从多个环境抽取 **共性特征** 并最小化分布差异，无需目标环境数据即可实现鲁棒手势识别。 |
| **20** | *I2DFormer: Learning Image to Document Attention for Zero‑Shot Image Classification* | 通过 **跨模态注意力** 将 **图像块 ↔ 文档词** 对齐，利用 **Wikipedia 文档** 作为 **无监督语义嵌入**，在 ZSL 与 GZSL 上显著超越传统词向量基准。 |
| **38** | *Show, Interpret and Tell: Entity‑aware Contextualised Image Captioning in Wikipedia* | 引入 **Masked Named Entity Modeling (MNEM)** 预训练任务，使模型在 **Wikipedia** 场景下对 **实体** 与 **上下文** 进行联合推理，提升跨文档图像说明的适应性。 |
| **42** | *Learning to Relight Portrait Images via a Virtual Light Stage and Synthetic‑to‑Real Adaptation* | 采用 **虚拟光场渲染** 生成的合成数据训练，再通过 **synthetic‑to‑real 适配** 达到与光场捕获技术相当的 **人像再光照** 效果，且具备 **光晕、时序一致性** 控制。 |
| **47** | *Stochastic Future Prediction in Real World Driving Scenarios* | 提出 **随机运动建模 + 潜在时序学习**，针对自动驾驶的 **多模态不确定性** 进行未来轨迹预测。 |
| **53** | *Dynamic camera alignment optimization problem based on Fractal Decomposition based Algorithm* | 将 **Fractal Decomposition Algorithm** 用于 CCTV 动态姿态校准，确保 **隧道监控** 的相机视角稳定。 |

### 3. 人体姿态、动作与行为识别  

| # | 题目 | 创新点 |
|---|------|--------|
| **2** | *Adaptive Local‑Component‑aware Graph Convolutional Network for One‑shot Skeleton‑based Action Recognition* | 替换全局相似度度量为 **局部关键部位对齐的相似度求和**，在 **NTU‑RGB+D 120** 上实现 O‑shot SOTA。 |
| **9** | *FT‑HID: A Large Scale RGB‑D Dataset for First and Third Person Human Interaction Analysis* | 提供 **首视角 + 第三视角** 对齐的 **90K+** 样本，配套 **多视图交互机制** 与 **骨架序列联合学习框架**。 |
| **13** | *LatentGaze: Cross‑Domain Gaze Estimation through Gaze‑Aware Analytic Latent Code Manipulation* | 采用 **GAN‑inversion** 与 **latent‑code 操作** 实现 **跨域视线估计**，并加入 **gaze distortion loss** 防止视线信息扭曲。 |
| **25** | *Toward 3D Spatial Reasoning for Human‑like Text‑based Visual Question Answering* | 在 **TextVQA** 中加入 **3D 几何信息** 与 **深度感知注意力校准**，显著提升对空间关系的推理能力（+5.7% / +12.1%）。 |
| **30** | *DARTSRepair: Core‑failure‑set Guided DARTS for Network Robustness to Common Corruptions* | 引入 **核心失效集 (core‑failure‑set)** 与 **K‑center‑greedy** 采样，实现 **NAS** 在 **噪声/模糊等 15 种真实腐蚀** 下的鲁棒提升，最高提升 45% 绝对精度。 |
| **31** | *Long‑Lived Accurate Keypoints in Event Streams* | 生成 **稳定关键点标签** 并用 **循环网络** 预测 **关键点轨迹热图**，在事件相机数据上实现 **轨迹长度 3×、定位精度 2×** 的提升。 |
| **34** | *A Few Shot Multi‑Representation Approach for N‑gram Spotting in Historical Manuscripts* | 将 **Few‑Shot 学习** 与 **多表征融合** 用于 **古手稿 N‑gram** 检索，显著提升对 **OOV** 单词的探测能力。 |
| **35** | *Uncertainty‑aware Label Distribution Learning for Facial Expression Recognition* | 利用 **valence‑arousal 空间邻域** 生成情感分布，并引入 **标签不确定性** 加权，提升在噪声/歧义标注下的 FER 精度。 |
| **50** | *3DGTN: 3D Dual‑Attention GLocal Transformer Network for Point Cloud Classification and Segmentation* | 设计 **Point‑Patch Self‑Attention (PPSA)** 与 **通道注意力** 双重自注意力，配合 **多尺度图卷积**，在点云分类/分割上超越多数 SOTA。 |
| **57** | *GNPM: Geometric‑Aware Neural Parametric Models* | 在 **点云 4D 动态** 中引入 **几何感知结构** 与 **循环一致性**，实现 **姿态/形状分离** 且无需密集对应点。 |
| **58** | *Attention Beats Concatenation for Conditioning Neural Fields* | 对比 **concat、hyper‑network、attention** 三种条件化方式，实验表明 **attention‑based conditioning** 在高维条件下对 **神经场** 生成质量提升显著。 |
| **59** | *PREF: Predictability Regularized Neural Motion Fields* | 为 **多视角动态场景** 引入 **可预测性正则化**（基于嵌入预测网络），在无先验的情况下实现与 SOTA 相当的运动场估计。 |

### 4. 3D 场景感知与自动驾驶  

| # | 题目 | 亮点 |
|---|------|------|
| **7** | *RNGDet++: Road Network Graph Detection by Transformer with Instance Segmentation and Multi‑scale Features Enhancement* | 在 **RNGDet** 基础上加入 **实例分割头** 与 **多尺度特征增强**，在两大公开路网图数据集上几乎全部指标刷新。 |
| **17** | *BEVStereo: Enhancing Depth Estimation in Multi‑view 3D Object Detection with Dynamic Temporal Stereo* | **动态候选尺度选择** 与 **迭代候选更新** 大幅降低传统 MVS 计算开销，在 **nuScenes (camera‑only)** 上取得 **52.5% mAP / 61.0% NDS** 新纪录。 |
| **29** | *USC: Uncompromising Spatial Constraints for Safety‑Oriented 3D Object Detectors in Autonomous Driving* | 提出 **安全空间约束（USC）**，从 **透视 & 鸟瞰视角** 量化目标完整覆盖率，兼作损失函数提升安全性与精度。 |
| **32** | *IoU‑Enhanced Attention for End‑to‑End Task Specific Object Detection* | 将 **IoU 矩阵** 作为注意力值路由先验，抑制密集场景中无关特征；附加 **动态通道掩码** 支持分类与回归双任务。 |
| **36** | *Learning from Mixed Datasets: A Monotonic Image Quality Assessment Model* | 将 **共享质量回归器** 与 **数据集特定单调变换** 融合，实现 **跨数据集 IQA**，兼顾不同评分尺度的单调性。 |
| **37** | *Sample, Crop, Track: Self‑Supervised Mobile 3D Object Detection for Urban Driving LiDAR* | **自监督** 利用 **运动线索 + 期望尺寸** 产生稠密 3D 边界框，达到 **TCR** 的 30% 余性能差距以内（IoU≤0.5）。 |
| **46** | *PREF: Predictability Regularized Neural Motion Fields* | 同上，重点在 **可预测性正则化** 对 **多视角运动场** 的约束，免除场景先验。 |
| **53** | *Dynamic camera alignment optimization problem based on Fractal Decomposition based Algorithm* | 采用 **Fractal Decomposition Algorithm** 对 **CCTV 隧道摄像头** 实时对齐，解决因风/维护导致的视角漂移。 |
| **54** | *Adaptive‑SpikeNet: Event‑based Optical Flow Estimation using Spiking Neural Networks with Learnable Neuronal Dynamics*
