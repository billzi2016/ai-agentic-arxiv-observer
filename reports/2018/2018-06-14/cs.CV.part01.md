# 2018-06-14 · cs.CV · Part 1/1

> 论文数：28 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2018‑06‑14 计算机视觉（cs.CV）研究动态报告**  
（共 28 篇最新预印本）

---

## 一、核心热点概览

| 热点方向 | 代表性工作（论文编号） | 主要技术亮点 |
|---|---|---|
| **模型压缩与高效推理** | 1、5、14 | Spectral‑Clustering Filter Pruning (SCSP)；Fire‑SSD（基于 Fire 模块的轻量化 SSD）；全新平衡评价指标 NetScore |
| **医学影像智能分析** | 8、10、17、18、19、20、26 | 深度生成模型用于异常检测、基于 cGAN 的主动学习、非局部网络的心脏运动评分、Cascade Amplifier 回归测量脊柱、弱监督手术工具定位、Tract Orientation Mapping、深度 Q‑learning 的点云器官分割 |
| **三维感知与重建** | 4、12、20 | View‑Volume Network (VVNet) 融合 2D‑3D 特征进行场景完成；残差网络实现稀疏光场到密集光场的重建；基于 fODF 的 Tract Orientation Mapping (TOM) |
| **视频与时序理解** | 2、13、25、28 | 先用预告片学习视觉特征、电影学习时间结构；ReConvNet 通过特征调制实现视频目标分割；专为人体设计的光流网络；GAN‑驱动的视频超分辨 (VSRResFeatGAN) |
| **注意力、度量学习与细粒度识别** | 3、6、9、15 | 在 SPD 流形上构造凸类模型；多注意力多类约束 (MAMC)；单侧分类处理异常光谱数据；EL‑GAN 用 embedding loss 改进车道检测 |
| **机器人感知与跟踪/SLAM** | 16、22、23 | 基于区域提议的鲁棒相关滤波跟踪；DynaSLAM 在动态场景中实现检测 + 背景修复；两阶段 HGR‑Net 手势分割+识别 |
| **安全、模型复制与可解释性** | 11、24、21 | Copycat CNN 通过随机未标记数据“逼迫”黑盒模型泄漏知识；交互式浏览器端可视化分类鲁棒性；Self‑ception 概念用自近似图像重建自身表征 |
| **其它创新** | 7、27 | 单图像反射分离加入感知与排除损失；从耳廓图像进行软生物特征（年龄/性别）分类 |

---

## 二、详细工作解读

### 1. 模型压缩、边缘部署与性能评价

| 编号 | 方法名称 | 关键技术 | 实验/结果 |
|---|---|---|---|
| **1** | **SCSP: Spectral Clustering Filter Pruning with Soft Self‑adaptation** | - 对每层卷积的 filter 进行 **spectral clustering**，得到内在关联的 filter 组<br>- **软自适应** 机制在少数 epochs 内让网络逐步淘汰无效组<br>- 同时提供一种解释模型压缩的 “组” 视角 | 在保持精度的前提下实现显著参数削减，且压缩过程可视化解释 |
| **5** | **Fire SSD** | - 采用 **Fire Module**（源自 SqueezeNet）构建轻量化 backbone<br>- 保持 SSD 检测框架，整体网络约 **4×** 小于 SSD300<br>- 在 **Pascal VOC2007** 上取得 **70.7 mAP**，CPU 端 **30.6 FPS**，GPU 端 **22.2 FPS** | 明显提升边缘设备（低功耗 CPU）上的实时检测能力 |
| **14** | **NetScore: Towards Universal Metrics for Large‑scale Performance Analysis** | - 提出兼顾 **accuracy、computational complexity、model complexity** 的综合指标 **NetScore**<br>- 在 **ImageNet** 上对 **60** 种网络做大规模对标，提供 Top‑1、Info‑Density、NetScore 三维对比 | 为模型选择提供更全面的量化依据，推动从“仅看精度”向“精度‑效率‑体积”平衡的趋势转变 |

**趋势解读**  
- **压缩方法从单纯剪枝向结构化、可解释化演进**（SCSP 对 filter 组的聚类解释）。  
- **边缘AI已从“快速但不准”向“轻量且高准”迁移**（Fire SSD 显示轻量模块仍能保持竞争精度）。  
- **统一评价体系的需求上升**，NetScore 的出现预示后续会有更多兼顾硬件约束的指标出现。

---

### 2. 医学影像智能分析

| 编号 | 任务 | 方法核心 | 数据/评价 |
|---|---|---|---|
| **8** | **异常检测 (脑部疾病)** | - 使用 **Variational / Adversarial Auto‑Encoders** 学习健康脑影像分布<br>- 将异常视作 **out‑of‑distribution** 进行检测 | 在公开的 **脑卒中、脑肿瘤** 数据集上，显示深度生成模型仍难以超越传统方法，需进一步提升分布学习能力 |
| **10** | **主动学习 (胸片分类/分割)** | - **Conditional GAN** 生成带病变的胸片（依据真实样本条件）<br>- **Bayesian Neural Network** 评估样本信息量，挑选最具价值的样本加入训练 | 仅使用 **35 %** 全量数据即可达到 SOTA 性能，显著降低标注成本 |
| **17** | **Cardiac Motion Scoring** | - 基于 **Non‑Local Neural Networks**，在 **segment‑level** 与 **subject‑level** 双层建模远距离特征关联<br>- 时间维度上通过 **插值卷积核** 适配不同序列长度 | 在 90 例 MR 序列（1440 段）上实现 **Corr=0.926**、**Accuracy=77.4 %**，首次完成细粒度四类运动评分 |
| **18** | **Spine Quantitative Measurement** | - **Cascade Amplifier Regression Network (CARN)**：Cascade Amplifier Units 促进特征选择与抑制冗余<br>- **Local Shape‑Constrained Manifold Regularization (LSCMR)** 防止过拟合并保持解的几何合理性 | 在 195 例 MR 上对 30 项脊柱指标的 **MAE≈1.3 mm**，展示端到端直接回归的可行性 |
| **19** | **弱监督手术工具定位** | - 仅使用 **图像级标签**（工具是否出现）训练 **全卷积网络**，实现工具 **presence detection + localization**<br>- 通过类激活图 (CAM) 把握空间位置 | 在 **Cholec80** 上即使缺少框标注也能实现可观的定位效果，突破全监督的标注瓶颈 |
| **20** | **Tract Orientation Mapping (TOM)** | - **Encoder‑Decoder FCN** 将 **fODF** 峰映射为每条已知束的 **单向量图**（每体素仅一向量）<br>- 直接作为 **tractography** 的先验或输入 | 在 HCP 105 例的 20 条束上实现 **Dice** 最高、运行时间最短，省去传统的全脑追踪‑聚类步骤 |
| **26** | **3D Point‑Cloud Organ Segmentation (Action Learning)** | - **Deep Q‑Learning** 让智能体预测每个顶点的 **piece‑wise linear 变换**<br>- 使用 **统计形状模型** 约束变形；引入 **aperture features** 捕捉局部体素灰度 | 在多种器官、模态、协议上均表现鲁棒，单器官分割 **0.3–2.7 s**，且无需迁移学习 |

**趋势解读**  
- **生成模型＋主动学习** 正在成为降低医学标注成本的主流思路（10）。  
- **非局部特征建模** 与 **多尺度/多分辨率** 设计帮助解决医学序列的细粒度判别（17、26）。  
- **端到端回归**（18）和 **弱监督定位**（19）表明医学视觉正向减小对像素级标注的依赖。  

---

### 3. 三维感知、光场与束流重建

| 编号 | 任务 | 方法概述 | 关键贡献 |
|---|---|---|---|
| **4** | **单幅深度图的语义场景完成** | - **View‑Volume Network (VVNet)**：先用 2D view‑CNN 提取深度特征 → **可微投影层** 将特征映射到 3D voxel → 3D volume‑CNN 学习全局上下文 | 兼顾 2D 高分辨特征与 3D 空间上下文，显著降低计算量，在 **SUNCG / NYU** 上取得更高精度 |
| **12** | **稀疏光场重建** | - 用 **残差网络** 直接预测 **EPI**（epipolar plane image）像素残差<br>- 依据 **角度‑空间相关约束**（depth‑related）避免显式解方程 | 在两输入光场之间成功生成 **2–4 条新光场**，结构相似度和遮挡关系优于多种对比方法 |
| **20** | **Tract Orientation Mapping** | - 端到端 **FCN** 将 **fODF** 峰映射为 **bundle‑specific orientation map**（每体素单向量）<br>- 直接作为 **tractography** 输入，省去 3D 全脑追踪‑聚类 | 在 **Human Connectome Project** 105 例上实现低角度误差、极快运行时间、最高 Dice | 

**趋势解读**  
- **2D‑3D 融合**（VVNet）与 **残差‑驱动的稀疏→稠密重建**（光场）显示，**可微投影/残差学习** 正成为高效三维感知的核心手段。  
- **任务特化的映射表示**（TOM）提供了比传统体素或流线更直接、低维度的先验，可能在神经影像与机器人路径规划等领域快速推广。

---

### 4. 视频、时序与光流

| 编号 | 任务 | 方法创新 | 实验亮点 |
|---|---|---|---|
| **2** | **从预告片学习电影视觉模型** | - **视觉模块** 用 **预告片** 学习短时局部特征<br>- **时序分析模块** 用全片 **电影** 学习长时结构<br>- 两阶段数据来源降低了对整部电影的计算成本 | 在自建的大规模 **Movie‑Trailer** 数据集上，实现 **显著的训练时间缩减** 与 **强时序特征** |
| **13** | **ReConvNet: 视频目标分割** | - 引入 **特征调制 (conditional affine transformation)** 在 **RNN‑CNN** 中实现 **在线自适应**，无需额外离线 fine‑tune<br>- 完全端到端训练 | 在 **DAVIS‑2016/2017** 上与需要在线微调的 SOTA 方法持平或超越，DAVIS‑Challenge‑2018 获第 10 名 |
| **25** | **Learning Human Optical Flow** | - 基于 **SpyNet** 改进，加入 **人体专属的深度学习训练库**（真实姿态+ motion‑capture 合成）<br>- 训练数据覆盖多种动作、视角 | 在合成测试集上优于多种通用光流方法，且在实际视频中表现出良好的 **泛化** 与 **实时**（移动端） |
| **28** | **Video Super‑Resolution (VSRResFeatGAN)** | - **VSRResNet** 生成器 + 专为 VSR 设计的 **判别器**<br>- 结合 **特征空间距离损失** 与 **像素空间距离** 的 **VSRResFeatGAN**<br>- 采用 **PercepDist** 指标评估感知质量 | 在公开 VSR 基准上 **PSNR/SSIM** 与 **感知指标** 双双领先，展示 GAN+感知损失在时序重建中的潜力 |

**趋势解读**  
- **数据划分策略**（预告片 vs. 完整电影）表明在大规模视频学习中 **分层采样** 能显著降低成本。  
- **特征调制** 与 **非局部建模** 成为提升视频分割/运动估计鲁棒性的关键。  
- **GAN 结合感知/特征损失** 已从图像超分扩展到 **视频**，并带来更自然的时序细节。

---

### 5. 注意力、度量学习与几何特征

| 编号 | 任务 | 方法要点 | 结果/优势 |
|---|---|---|---|
| **3** | **SPD 流形上的凸类模型** | - 在 **Symmetric Positive Definite (SPD)** 流形上构造 **Convex Class Model**<br>- 提供 **三种基于不同度量** 的最近点到凸模型的优化方案 | 在合成数据及 **Object / Texture / Re‑ID / Traffic** 四大任务上证明有效，尤其在 **少样本** 场景 |
| **6** | **Multi‑Attention Multi‑Class Constraint (MAMC)** | - **OSME** (One‑Squeeze Multi‑Excitation) 产生多个注意力区域<br>- **MAMC** 在度量学习框架内把**同注意力‑同类别** 拉近，**不同注意力/不同类别** 拉远 | 在 **四大细粒度基准**（含新建 **Dogs‑in‑the‑Wild**）上显著提升，且只需单阶段训练 |
| **9** | **意外异常对光谱分类的影响** | - 引入 **One‑Sided k‑NN** 只对目标类建模<br>- 与传统二分类（SVM、普通 k‑NN）比较 | 对 **未知/意外的外来光谱** 更为鲁棒，适用于难以收集
