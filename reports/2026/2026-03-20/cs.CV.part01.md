# 2026-03-20 · cs.CV · Part 1/1

> 论文数：126 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑20 计算机视觉（cs.CV）当日研究动态报告**  
（共 126 篇论文，按主题聚类、共性归纳、单篇亮点展开）

---

## 一、热点方向概览  

| 方向 | 代表性子方向 | 关键技术趋势 | 主要应用场景 |
|------|--------------|--------------|--------------|
| **自动驾驶感知与决策** | 行人意图预测、单目 3D 检测、动态图场景重建、姿态/路径估计、相机标定、激光点云去雪 | 轻量化 Transformer、跨模态不确定性估计、无标定单目几何、全局‑局部解耦、流体‑动力学世界模型 | 城市交叉口安全、实时 3D 检测、离线仿真、稀疏传感器融合 |
| **三维视觉与新视点合成** | 3D 高斯 Splatting、Fourier Splatting、基于视频扩散的 NVS、基于深度学习的点云流、场景几何约束 | 参数高效的显式几何体、可伸缩原始体素表示、图像‑平面几何评估（PAG）、多尺度采样+蒸馏、模型‑无关几何先验 | 虚拟现实/AR、数字孪生、游戏与影视渲染、机器人姿态恢复 |
| **多模态/跨模态学习** | 视觉‑语言对齐、事件相机‑RGB 融合、音频‑视觉导航、跨模态配准、动态记忆管理、无监督异常检测 | 多流特征融合、记忆‑增广、动态噪声估计、跨域自监督、强化学习式记忆调度、优势的“前馈‑注意力” | 智能驾驶、机器人交互、视频检索、安防监控、医学多源诊断 |
| **生成模型与扩散模型加速** | 扩散解码器加速、计数控制、视频‑LLM 规格化、微调‑无改动的图像编辑评估、姿势‑驱动的微调 | 多尺度采样、单步蒸馏、并行投机解码、测试时自适应 steering、交叉模态蒸馏 | 文本‑到‑视频/图像、交互式内容创作、实时渲染、工业仿真 |
| **医学影像与生物信号** | 牙齿分割、心率无接触检测、心电图稀有异常、牙科 3D 重建、组织病理图像分割、显微镜费米分类 | 几何‑先验融合、双分支结构注意、前馈‑自监督、混合特征解耦、跨模态对齐 | 口腔数字化、移动健康监测、手术导航、病理诊断 |
| **遥感/变更检测** | 物理‑导向深度展开、线性‑时间 RWKV 变更检测、双域几何搜索 | 物理先验（奇异值熵、几何先验）、CNN‑Transformer 混合、跨域知识蒸馏 | 城市监测、灾害评估、土地利用变化 |
| **大模型结构搜索与压缩** | EvoNAS、ConvNeur、IsoCLIP、SIMPLER、Hyper‑Connections | 多目标进化搜索、全局‑局部解耦、投影分解改善 intra‑modal 对齐、层‑相似度剪枝、可学习的超参数 | 资源受限边缘部署、跨任务迁移、跨模态大模型加速 |

> **总体趋势**：  
> 1. **轻量化+解释性**——在安全关键的自动驾驶与医疗场景中，模型必须提供不确定性度量（如变分瓶颈、Mahalanobis 检测）并保持极低算力。  
> 2. **几何先验深度融合**——从“Pi‑3D‑Box”到“Self‑Constrained Prior”，显式几何体（Gaussian、Fourier、TSDF）被用来约束生成与重建，显著提升了高分辨率下的细节保真度。  
> 3. **多流/多模态记忆管理**——在长视频、流式 VLM、音频‑视觉导航等任务里，**Curvature‑Aware、Dynamic‑Mask、Unbiased Dynamic Fusion** 等方案通过动态分配 token 预算、噪声‑感知的不确定性估计，实现了高效且鲁棒的跨模态推理。  
> 4. **跨任务统一大模型**——如 **UniPR、UniBioTransfer、TATAR、PEARL**，通过统一的表示空间与任务‑条件化的微调，突破了传统单任务专用网络的壁垒。  
> 5. **标准化评估体系**——出现了多个大规模基准（**Physion‑Eval、TIEdit、HUGE‑Bench、MedSPOT、CoVR‑Reason**），为生成、对齐、物理合理性、视频推理等提供了更细粒度的度量。

---

## 二、代表性工作细分

### 1. 自动驾驶感知与决策  

| 编号 | 论文 | 核心贡献 | 方法亮点 | 任务与实验 |
|------|------|----------|----------|-------------|
| **[1]** | **Pedestrian Crossing Intent Prediction via Psychological Features and Transformer Fusion** | 首个仅使用结构化心理特征（注意力、位置、情境、交互）而非原始像素实现的行人意图预测。 | 4‑token Transformer + highway encoder + 变分瓶颈（KL 捕捉 epistemic 不确定性）+ Mahalanobis 检测分布漂移；可与 Vision‑Language pipeline 平滑集成。 | 在 **PSI‑1.0** 达 0.9 F1、0.94 AUC，**PSI‑2.0**（首次基准）得到 0.78 F1。选择性预测提升 0.4% 准确率，适用于资源受限平台。 |
| **[2]** | **MoCA3D: Monocular 3D Bounding Box Prediction in the Image Plane** | 首次在预测 **图像平面几何**（投影 3D 盒子角点）时不依赖相机内参。 | 角点热图 + 深度图 → 像素‑空间密集预测；引入 **Pixel‑Aligned Geometry (PAG)** 指标直接评估图像平面几何一致性。 | 在 KITTI/Waymo 上提升 PAG 22.8%，参数量下降 57×，展示在未知内参条件下的实际部署潜力。 |
| **[4]** | **StreetForward: Perceiving Dynamic Street with Feedforward Causal Attention** | **Pose‑free、tracker‑free** 的前馈街景重建框架，可在大规模数据上实现实时新视点合成。 | 继承 **VGGT** 的交替注意力，新增 **Temporal Mask Attention** 捕获动态信息；统一使用 **3D Gaussian Splatting** 表示静态与动态实例，跨帧渲染实现时空一致性。 | 在 Waymo Open Dataset 上新视点合成与深度估计均优于现有方法，零样本迁移至 CARLA、其他数据集表现良好。 |
| **[5]** | **Dual‑Domain Representation Alignment: Bridging 2D and 3D Vision via Geometry‑Aware Architecture Search** | **EvoNAS**：分布式多目标进化 NAS + **Cross‑Architecture Dual‑Domain Knowledge Distillation (CA‑DDKD)**，实现 2D‑3D 视觉模型的高效搜索。 | 超大 **VSS‑ViT** 超类混合超网，利用 **dual‑domain KD** 提升子网特征表达，**DMMPE** 通过 GPU 资源池并行评估提升 70% 效率。 | 在 COCO、ADE20K、KITTI、NYU‑Depth v2 上搜索得到 **EvoNets**，在相同算力预算下推理延迟更低、吞吐量更高，且在新视点合成任务中保持强泛化。 |
| **[6]** | **PFM‑VEPAR: Prompting Foundation Models for RGB‑Event Camera based Pedestrian Attribute Recognition** | 首次在 **RGB‑Event** 双模态上省去繁重的辅助 backbone，仅用 **DCT/IDCT** 频域变换提取事件特征。 | 轻量化离散余弦变换 + **外部记忆库 + Hopfield 网络** 实现关联记忆增强；跨模态 **Cross‑Attention** 融合后端进行属性预测。 | 在多个行人属性数据集上显著提升精度，代码即将开源。 |
| **[22]** | **IUP‑Pose: Decoupled Iterative Uncertainty Propagation for Real‑time Relative Pose Regression via Implicit Dense Alignment** | 将 **rotation‑translation** 解耦并通过 **Implicit Dense Alignment** 消除 RANSAC 不可微问题，实现 **70 FPS** 实时相对姿态回归。 | **Multi‑Head Bi‑Cross Attention (MHBC)** 完全端到端对齐特征；两阶段旋转迭代 + **H∞ 旋转同构** 再对齐，提升 AUC@20° 到 73.3%。 | 在 MegaDepth1500 上验证，参数仅 37 M，适配边缘设备。 |
| **[26]** | **GravCal: Single‑Image Calibration of IMU Gravity Priors with Per‑Sample Confidence** | 解决 **IMU‑gravity** 噪声在单幅图像下的校正问题，输出 **置信度分数** 供后端使用。 | 双头输出：① 基于 residual 的先验修正；② 完全独立的图像预测；自适应门控融合。 | 在自建 148k 数据集上把均角误差从 22.02° 降至 14.24°；门控评分与先验质量高度相关。 |
| **[31]** | **DynFlowDrive: Flow‑Based Dynamic World Modeling for Autonomous Driving** | 引入 **Flow‑Based 动力学**（RectifiedFlow）预测不同驾驶动作下的场景演变，搭配 **Stability‑aware 多模态轨迹选择**。 | 学习场景状态的速度场；在 nuScenes、NavSim 上无额外推理开销提升规划可靠性。 | 显著提升多个规划基准的安全性与成功率。 |
| **[49]** | **Template‑based Object Detection Using a Foundation Model** | 通过 **Segmentation Foundation Model** 的分割输出 + 传统特征分类，实现 **无训练**、**无数据** 的目标检测，面向软件 UI 测试。 | 将分割掩码直接用于模板匹配，无需再训练检测器。 | 在汽车行业的导航图标检测任务中接近 YOLO 性能，极大降低部署成本。 |
| **[70]** | **LIORNet: Self‑Supervised LiDAR Snow Removal Framework** | 融合 **range‑intensity、雪反射率、点稀疏度** 生成伪标签，实现无标注的激光雪点去除。 | 基于 **U‑Net++**，多源物理/统计噪声 cue 生成伪标签进行自监督学习。 | 在 WADS、CADC 数据集上超越传统过滤与有监督方法，实时兼容自动驾驶。 |
| **[73]** | **Cov2Pose: Leveraging Spatial Covariance for Direct Manifold‑aware 6‑DoF Object Pose Estimation** | 使用 **SPD** 二阶统计（协方差）和 **Cholesky** 表示，将姿态回归置于黎曼流形上，提升鲁棒性。 | 直接对卷积特征做协方差池化，编码空间的不变性；通过 **Manifold‑aware 网络头** 回归连续姿态。 | 在 Occluded LINEMOD、YCB‑Video 等数据集上显著提升精度，特别在遮挡情况下表现更稳。 |
| **[81]** | **Detached Skip‑Links and R‑Probe: Decoupling Feature Aggregation from Gradient Propagation for MLLM OCR** | 通过 **Detach** 只在前向使用浅层特征，在反向阻断梯度，缓解高层语义目标对低层视觉信号的“覆盖”。 | 引入 **R‑Probe** 来评估浅层视觉 token 的可恢复性。 | 在多任务 OCR 基准提升 2‑3% 绝对准确率，兼容多种 ViT 背景。 |
| **[93]** | **VideoSeek: Long‑Horizon Video Agent with Tool‑Guided Seeking** | **Think‑Act‑Observe** 循环 + **Tool‑guided** 证据获取，使模型在长视频推理时只采样关键帧。 | 采用 **Video Logic Flow** 与动态工具箱（帧筛选、关键证据抽取）实现 93% 帧节省的同时提升 10.2% 绝对准确率。 | 在 LVBench、Charades‑Ego 等四个长视频理解基准上表现最优。 |
| **[102]** | **NCSTR: Node‑Centric Decoupled Spatio‑Temporal Reasoning for Video‑based Human Pose Est
