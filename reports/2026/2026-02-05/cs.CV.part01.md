# 2026-02-05 · cs.CV · Part 1/1

> 论文数：118 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑02‑05 计算机视觉（cs.CV）每日研究动态报告**  
*共计 118 篇论文（第 1/1 部分）*  

---

## Ⅰ. 本日热点方向概览  

| 序号 | 研究主题 | 核心技术关键词 | 代表性任务/应用 |
|------|----------|----------------|-------------------|
| 1、2、4、5、53 | **三维人形/全身姿态捕捉、Novel‑View 合成** | Gaussian Splatting、Pose‑Guided流、Shape‑Guided Purification、Vision Prior、Diffusion Flow Matching | 高保真 3D 人体重建、实时渲染、姿态驱动新视角合成 |
| 6、26、38、48、93、94 | **扩散模型对齐、加速与评估** | 能量‑基奖励模型、Self‑Amplified 迭代学习、Stable Velocity、Scaled Spatial Guidance、Long‑Context Teaching、Splat‑and‑Distill | 生成式视频/图像的质量提升、推理加速、对齐人类偏好 |
| 7、14、15、19、20、42、54、63、71、92 | **大模型轻量化、跨模态/多模态特征融合** | Gated Linear Attention、Prototype‑Fine‑Tuning、Camera‑Model Conditioning、双流桥接、Memory‑Execute‑Review、Implicit Geometry Transformer、State‑Space Fusion、Biosystem Reservoir Computing | 高分辨率视觉、跨域迁移、嵌入压缩、全景/360°理解、实时 SLAM |
| 9、10、41、45、58、68、84、95、99 | **少样本/跨域分割、姿态估计与持续学习** | Multi‑view Progressive Adaptation、Conditional Point Sparsification、Attention‑Retention、Motion‑Aware Submap、Geometric Observability Index、Temporal Consistency Tasks | 医学/工业少样本分割、跨域 FSS、持续学习防忘、SLAM 轨迹一致性 |
| 11、12、30、31、33、34、36、39、44、57、61、73、78、80、81、90、96、101、108 | **异常检测、鲁棒性、可解释性、数据高效学习** | Flow‑Based Anomaly, Active Label Cleaning, Statistical Flow Matching, Manifold‑Aware Diffusion, Virtual Outlier Synthesis, Graph‑Coloring Seg, Multi‑AD, Synthetic Defect Modeling, Feature‑Points Benchmark, Open‑Vocabulary Seg, Channel‑Aware ViT, LocateEdit‑Bench, Multi‑Task SSL, Test‑Time Correction, Visual Diff‑to‑Code, Human‑Object Interaction Prior, Egocentric Audio‑Visual, Debiased DPO | 工业检测、医学标注噪声清理、数据蒸馏、语义分割、跨域异常、代码生成对齐等 |
| 13、22、24、43、44、55、60、64、71、77、89、101、110、112、117 | **姿态/位姿估计、几何感知、机器人/导航** | Reinforcement‑Guided Flow Matching, Adaptive Prototype Manifolds, D‑KNN Decoupling, SAR‑Optical Alignment, Fisheye Feature Benchmark, Multi‑Modal Classification, Egocentric Full‑Body Pose, Surgical Video Foundation, Biological Reservoir Computing, Sparse‑Video Navigation, Reasoning Benchmark, Drone 3D Pose, Geometry of VL Embedding, Continuum Displacement | 6‑DoF 类别级姿态、OOD 检测、遥感配准、全景视觉、机器人抓取、手部姿态、手术视频、无人机姿态、几何表征分析 |
| 16、23、25、32、43、46、49、50、56、58、71、84、92、103、115、117、118 | **生成式 3D/城市/场景、模拟、数据集** | Multi‑Modal Embedding, Hierarchical Visual Cue Injection, Procedural 城市生成, 多天气监控数据集, SAR‑Optical Multi‑Resolution, Mapper‑GIN, 3D点云鲁棒分类, Video Motion Transfer, Image‑Editing Localization, Geometry‑Guided Observability, Neuro‑Inspired RC, Cardiac Shape from Sparse CT, Video Fusion SSM, Driving‑with‑DINO, Scrap‑Metal Vision, Continuum Displacement, Bidirectional Reward‑Guided SR | 城市生成、交通监控、遥感配准、点云鲁棒、医学心脏重建、视频融合、自动驾驶、废料检测、结构位移估计、超分辨率 |

> **总体趋势**  
> 1. **视觉‑几何深度耦合**：从 Gaussian Splatting、NeRF‑Driven NVS、Implicit Geometry Transformer 到 Flow‑Matching 与 Flow‑Based OOD，几何建模正向生成式模型渗透。  
> 2. **小样本/跨域适应**：大量工作围绕 Few‑Shot、Cross‑Domain、Prototype‑Fine‑Tuning、Conditional Point Sparsification 进行数据高效学习，显示“少标注、少数据”已成主流研究线路。  
> 3. **多模态大模型压缩与高效推理**：ReGLA、Dual‑Representation Compression、Magic‑MM‑Embedding、Fast‑SAM3D、FlashBlock、Focus‑Scan‑Refine 等方法通过分层注意力/缓存/稀疏化实现大模型在移动/嵌入式平台的实用化。  
> 4. **对齐与安全**：从公平属性识别（SHaSaM）到概念擦除（PAIR）再到去偏 DPO（DeDPO），模型对齐、偏见消除与安全控制显著升温。  
> 5. **新基准与数据集**：TSBOW、SOMA‑1M、NVS‑HO、DroneKey++、IndustryShapes 等大规模、真实‑场景数据集不断推出，为跨域、鲁棒与可解释研究提供了硬核基石。  

---

## Ⅱ. 代表性工作深度剖析（按主题归类）

### 1️⃣ 手部/全身姿态捕捉与 3D 重建  

| 编号 | 题目 | 方法亮点 | 任务/实验 |
|------|------|----------|-----------|
| **[1] AirGlove** | 首次系统评估视觉‑基手套追踪的零样本与微调表现。 | 通过“手套感知表示迁移”利用已有手套数据，克服裸手模型外观差异。 | 多种感知手套上实现显著性能提升（对比基线）。 |
| **[5] PoseGaussian** | Pose‑驱动的 Gaussian Splatting，姿态信息同时作用于几何（深度）与时间一致性。 | 端到端可微、实时（100 FPS）且在 ZJU‑MoCap、THuman2.0 上达 PSNR 30.86、SSIM 0.979。 | 解决动态人类自遮挡与大幅度动作的重建难题。 |
| **[53] ShapeGaussian** | 无模板的 4D 人体重建，先学习粗糙可变形几何，再经神经形变细化。 | 通过 2D 视觉先验规避 SMPL 依赖，提升姿态错误鲁棒性。 | 在多种单目视频上超越模板方法的结构误差与视觉质量。 |
| **[60] EgoPoseVR** | 融合 HMD 动作信息与 RGB‑D 视角，跨模态时空编码 + 动力学约束。 | 采用双模态交叉注意力与运动学优化，实时（≈30 FPS）全身姿态。 | 超过现有 egocentric 方法的稳定性与下半身精度，用户研究验证主观满意度。 |
| **[72] FMPose3D** | 基于 Flow Matching 的单目 3D 姿态生成，仅需少数 ODE 步骤。 | 通过 Reprojection‑Based Posterior Expectation Aggregation 将多假设聚合为单一预测。 | 在 Human3.6M、MPI‑INF‑3DHP 以及动物 3D 数据集上刷新 SOTA。 |
| **[13] RFM‑Pose** | 采用 Flow‑Matching 结合强化学习（PPO）提升类目级 6‑DoF 采样效率。 | 将 flow field 视作可学习策略，联合估计器评价假设。 | 在 REAL275 上显著降低采样时间的同时保持竞争精度。 |
| **[31] Dual‑Representation Image Compression** | 将显式语义（结构）与隐式纹理（扩散）统一编码，实现超低比特率压缩。 | 通过逆通道编码和可插拔的控制器实现语义‑纹理权衡。 | 在 Kodak、DIV2K、CLIC2020 上 BD‑Rate 提升 20‑30%。 |
| **[19] Wid3R** | 支持 360°/鱼眼相机的前馈多视图几何重建，利用相机模型 token 进行畸变感知。 | 首个对宽视角相机直接建模的 feed‑forward 3D 重建网络。 | 在 Zip‑NeRF (fisheye) 与 Stanford2D3D (360) 上 AUC 提升 +33% / +77%。 |

**趋势解读**  
- **姿态信息从“条件”转向“结构嵌入”**：PoseGaussian、ShapeGaussian 把姿态视作几何与时序的双重先验，显著提升对自遮挡与高速动作的鲁棒性。  
- **Flow‑Matching 与 ODE 取代迭代扩散**：FMPose3D、RFM‑Pose 展示了利用确定性速度场实现高质量多假设采样的可能，推理速度提升 5‑10×。  
- **跨模态融合**：EgoPoseVR 与 AirGlove 把 IMU/头显运动信息与视觉特征统一，用于实时 VR/AR 交互。  

---

### 2️⃣ 少样本/跨域分割与泛化  

| 编号 | 题目 | 方法核心 | 实验与优势 |
|------|------|----------|------------|
| **[9] Multi‑view Progressive Adaptation (MPA)** | 通过 **Hybrid Progressive Augmentation** 与 **Dual‑chain Multi‑view Prediction** 渐进式提升跨域 Few‑Shot 分割能力。 | 逐步生成更复杂视图并在双链路上做一致性约束。 | 在多个目标域上提升 +7.0% mIoU，显著缩小源‑目标差距。 |
| **[10] Conditional Point Sparsification (CPS)** | 为 SAM 在跨域 Few‑Shot 场景（医学、遥感）上自适应稀疏点提示。 | 基于真实掩码的稀疏化策略，提升点‑图交互鲁棒性。 | 在多域 CD‑FSS 数据集上超过所有训练‑Free SAM 基线。 |
| **[15] Prototype Fine‑Tuning for FSCIL** | 冻结特征提取器，仅对 **原型** 进行双校准（类‑特定+任务‑感知偏移）微调。 | 将类别决策空间优化视为原型学习而非特征学习。 | 在多套 FSCIL 基准上取得最高精度，参数增长极低。 |
| **[41] Attention Retention** | 通过 **注意力漂移约束** 防止 Vision Transformer 在增量学习中遗忘旧任务。 | 生成旧任务注意力 mask 并在新任务训练时屏蔽对应梯度。 | 在多任务 CL 场景实现 SOTA，显著降低遗忘率。 |
| **[68] Temporal Consistency for Point‑Level PTAL** | 在点级弱监督动作定位中加入 **动作完成 / 顺序 / 规则** 三个自监督时间任务。 | 利用点标注生成一致性监督，提升全局时间感知。 | 四大 PTAL 基准均实现可观提升，尤其在长时段动作上表现突出。 |
| **[73] ReText** | 将文本描述与单摄像机数据混合，利用文本提升 Person Re‑ID 泛化。 | 三任务联合训练：Re‑ID、图文匹配、图像‑文本重建。 | 在跨域 Re‑ID 基准上显著超越 SOTA，首次使用文本作“伪多视”。 |

**趋势解读**  
- **跨域少样本的双向适配**：MPA 与 CPS 均通过 **数据视图的渐进复杂化** 或 **点提示稀疏化** 直接在目标域上提升表示，显示出“少量标注 + 目标域自适应”已成为主流。  
- **原型/提示层面的轻量微调**：FSCIL 与 ReText 所示的“仅调原型/提示”策略，能在保持模型规模不变的情况下显著提升新类别/新域的表现，预示着 **参数‑Efficient Fine‑Tuning** 将继续流行。  
- **持续学习与注意力稳固**：Attention Retention 用梯度掩码直接约束注意力漂移，为 CL 场景提供了 **可解释、物理意义明确** 的防忘机制。  

---

### 3️⃣ 生成式模型对齐、加速与评估  

| 编号 | 题目 | 创新点 | 关键实验 |
|------|------|--------|----------|
| **[6] GT‑SVJ** | 将 **视频生成模型** 重新解释为 **能量‑基奖励模型（EBM）**，用于视频奖励建模。 | 合成负样本（时序切片、特征置换、帧洗牌）逼真，避免表面差异学习。 | 在 GenAI‑Bench 与 MonteBench 上仅用 30 K 标注，性能比 VLM‑based 方法高 6‑65×。 |
| **[26] SAIL** | **Self‑Amplified Iterative Learning**：最少人工偏好对扩散模型进行自我迭代对齐。 | 通过 **Ranked Preference Mixup** 与闭环生成‑自标注，显著降低标注成本至 6%。 | 在多项基准上均刷新 SOTA，证明扩散模型具自我提升潜能。 |
| **[38] Stable Velocity** | 解析 **Flow Matching** 速度场的方差，提出 **StableVM**（方差‑降低目标）与 **StableVS**（低方差区间采样加速）。 | 在 ImageNet‑256、SD3.5、Flux 等大型模型上，实现 2× 以上采样加速且无质量损失。 |
| **[48] Scaled Spatial Guidance (SSG)** | 在视觉自回归（VAR）模型上引入 **语义残差** 指导，训练‑Free 的推理时频率增强。 | 对多种 VAR 体系均提升 Fidelity 与 Diversity，推理延迟不增。 |
| **[93] Context Forcing** | 通过 **长上下文教师（Long‑Context Teacher）** 消除学生‑教师上下文不匹配，实现 20‑40 s 长视频生成。 | 在 LongLive、Infinite‑RoPE 上显著提升一致性，生成长度提升 2‑10 倍。 |
|
