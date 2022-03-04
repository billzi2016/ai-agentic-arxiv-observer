# 2022-03-02 · cs.CV · Part 1/1

> 论文数：60 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑03‑02 计算机视觉 (cs.CV) 当日研究动态报告**  
（共 60 篇论文，以下内容全部基于摘要，未作任何捏造或推断）

---

## Ⅰ. 热点方向概览

| 方向 | 代表性论文 (篇号) | 关键技术 / 任务 | 主要贡献 |
|------|-------------------|----------------|----------|
| **3D 点云感知与增量学习** | 1、4、14、24、30、37、41、57 | 点云定位、分类、检测、上采样、鲁棒性 | 首次在点云定位任务上实现结构感知的增量学习（InCloud）；提出卷积‑Transformer 融合网络 3DCTN，取得 ModelNet40 最佳；Dense Voxel Fusion (DVF) 通过密集体素特征提升 LiDAR‑Camera 融合检测；DisARM 通过“representative anchor”关系模块显著提升 3D 检测；PUFA‑GAN 通过频率感知 GAN 实现高质量点云上采样。 |
| **Transformer 在视觉的深化应用** | 8、9、11、22、25、31、46、49、58 | 人体姿态、目标检测、蒸馏、表格结构、跨模态检索、统一点云理解 | MixSTE 用时空交叉 Transformer 取得 3D 人体姿态估计最高提升；D²ETR 采用 **decoder‑only** 结构并引入跨尺度注意力，大幅降低计算成本；SEA 通过语义对齐 bridge one‑/two‑stage 检测蒸馏；APVT 引入 Split‑Transform‑Merge 的层次化 Vision Transformer；TableFormer 用 Transformer‑decoder 替代 LSTM，实现表格结构识别 **TEDS** 从 91% → 98.5%；DN‑DETR 通过查询去噪加速 DETR 收敛；LILE 在组织学图文检索中加入自注意力正则化提升跨模态匹配。 |
| **单目 / 多模态深度与场景流** | 2、5、35、55、57 | 单目深度、360° 深度、雷达场景流、MVS、鲁棒数据增强 | 基于 Transformer 多头注意力的 **Instance‑aware** 自监督框架同时估计相机与动态物体位姿，显著超越前沿方法；OmniFusion 通过几何感知特征融合与自注意力实现 360° 单目深度的失真补偿；自监督雷达场景流利用三种新损失克服稀疏噪声，实现真实环境下的运动分割；DDL‑MVS 在深度估计中加入边界学习，兼顾精度与完整性；3D Common Corruptions 将几何失真纳入图像腐蚀，提供更贴近真实的鲁棒性基准。 |
| **车辆内部行为监测与安全** | 3、7、18、38、40、42、43 | 乘员系安全、车道检测后门攻击、驾驶员行为、对抗检测、容器质量感知 | 提出 **三段式** 本地‑全局‑形状建模的座带检测框架，兼容 IR 与鱼眼；首次在物理世界实现车道检测后门攻击，可被交通锥激活导致错误车道感知；TransDARC 用视觉 Transformer + 特征校准模块提升驾驶员次级行为识别；多任务感知（深度+语义分割）边缘一致性检测对抗扰动，召回率最高可达 100%；基于 RGB‑D 的容器质量估计结合音频填充信息，实现跨光照／填充的质量估计。 |
| **跨模态知识迁移 & 生成** | 6、47、50、52、53 | 3D 文字描述、DeepFake 检测、开放集分割、鲁棒性基准 | X‑Trans2Cap 通过 Transformer 进行跨模态知识蒸馏，使单模态点云生成的 3D 描述在 **CIDEr** 上提升 21/16 分；自监督音视对比学习的 Transformer 在 DeepFake 检测上达到或超越监督预训练；Identity Consistency Transformer 通过身份一致性损失实现对明星 DeepFake 的高鲁棒性；Conditional Reconstruction (CoReSeg) 用类条件重建实现开放集语义分割，提升未知类错误率。 |
| **不确定性、鲁棒性与基准** | 56、57、58、60、62 | 多不确定性、3D 失真、跨模态检索、全景分割、鲁棒评估 | MUAD 合成 10k+ 真实感天气图像，提供多任务不确定性标注；3D Common Corruptions 将几何变形引入模型评估；LILE 用双重注意力网络提升医学图文检索；Trans4PASS 通过可变形 Patch Embedding 与原型对齐实现 360° 全景语义分割的无监督域适配；两因素扰动基准提出二维统计矩阵，对比单因素显示显著提升鲁棒性。 |

> **总体趋势**：  
> 1. **Transformer 与卷积的深度融合** 已成为提升点云、视频、表格等结构化任务的主流手段；  
> 2. **增量学习与自监督** 正在从 2D 图像迁移到 **3D 点云 / 动态场景**（InCloud、Instance‑aware depth、雷达 Scene Flow）。  
> 3. **跨模态知识蒸馏**（X‑Trans2Cap、LILE）显著降低推理阶段的计算负担。  
> 4. **对抗安全与鲁棒基准**（Physical Backdoor、AdvPerturbation、MUAD、Two‑Factor Perturbation）得到快速发展，表明工业化视觉系统对安全可靠性的关注正日益提升。  
> 5. **多任务一致性与特征校准**（TransDARC、Detecting Adversarial Perturbations）在提升跨域泛化方面表现突出。  

---

## Ⅱ. 代表性工作详解

### 1. 3D 点云增量学习与结构感知  
- **InCloud (1)**  
  - **任务**：点云定位（Place Recognition）在新环境下的增量学习。  
  - **方法**：基于 **结构感知蒸馏**，保留网络嵌入空间的高阶结构；在 Oxford、MulRan、KITTI 等四大 LiDAR 数据集上构造新基准并展示跨网络架构的广泛提升。  
  - **创新点**：首次在点云定位任务上系统化解决灾难性遗忘问题。  

- **3DCTN (4)**  
  - **任务**：点云分类。  
  - **方法**：**层次化卷积‑Transformer** 框架，仅在下采样点集上交替使用 **局部特征聚合 (LFA) 块**（Graph Convolution）和 **全局特征学习 (GFL) 块**（Transformer）。  
  - **结果**：在 ModelNet40 上取得 **SOTA** 精度与效率的平衡。  

- **Dense Voxel Fusion (14)**  
  - **任务**：LiDAR‑Camera 融合的 3D 目标检测。  
  - **方法**：逐像素 **密集体素特征** 生成，多尺度体素特征提升稀疏点云区域的表达；直接以 3D 真实框标签进行端到端训练，避免依赖 2D 检测噪声。  
  - **成绩**：在 KITTI 3D 检测排行榜上排名第 3，且在 Waymo Open Dataset 上显著提升。  

- **DisARM (37)**  
  - **任务**：点云 3D 检测。  
  - **方法**：提出 **Displacement Aware Relation Module**，只在 **最具代表性的 anchor** 之间建模关系，并通过位移加权强化上下文信息。  
  - **效果**：在 SUN RGB‑D 与 ScanNet V2 上刷新 SOTA，且模块轻量，可直接插入现有检测器。  

- **PUFA‑GAN (17)**  
  - **任务**：点云上采样。  
  - **方法**：**频率感知 GAN**：生成器结合 **动态图层次残差聚合** 与 **动态图过滤** 的判别器，使上采样点在高频区域保持整齐且边缘清晰；加入 **Identity Distribution Loss** 确保点保持在原始表面。  
  - **评估**：在公开基准上视觉质量与定量指标均领先现有方法。  

### 2. Transformer 在多视觉任务的深化

| 论文 | 任务 | 关键模块 | 亮点 |
|------|------|----------|------|
| **MixSTE (8)** | 视频 3D 姿态估计 | **Temporal Transformer**（每关节独立时间建模）+ **Spatial Transformer**（关节间关联） | 两块交替使用，提升 **P‑MPJPE** 10.9% 与 **MPJPE** 7.6%。 |
| **D²ETR (9)** | 检测（DETR 变体） | **Decoder‑Only** + **Cross‑Scale Attention** | 去除 Encoder，显著降低 FLOPs，COCO 上 AP 超越原始 DETR。 |
| **SEA (11)** | 检测蒸馏 | **Category Anchor** + **Topological Distance Regularization** | 统一一/二阶段检测蒸馏，2×ResNet101‑FPN 教师的 RetinaNet/FCOS 在 COCO 上分别达 **40.64 / 43.06 AP**。 |
| **APVT (22)** | 纯 Transformer 图像识别 | **Split‑Transform‑Merge** 组编码器、金字塔结构 | 在 CIFAR‑10 与 COCO 上保持 SOTA 同时降低计算量。 |
| **TableFormer (25)** | 表格结构识别 | **Transformer Decoder** 替代 LSTM + **Cell Detection Decoder** | **TEDS** 分别从 91% → 98.5%（简单表）与 88.7% → 95%（复杂表）。 |
| **DN‑DETR (49)** | 加速 DETR 训练 | **Query De‑Noising**：在 decoder 中加入噪声框并让模型恢复原框 | 在 ResNet‑50 上 +1.9 AP，50% 训练 epoch 可达到相同水平。 |
| **LILE (58)** | 医学图文检索 | **双注意力网络** + **自注意力正则化损失** | 在 MS‑COCO 与 ARCH 两套医学检索基准上均显著提升。 |
| **EQ‑Paradigm (46)** | 点云统一框架 | **Embedding‑Query** 两阶段 + **Q‑Net** 作为查询网络 | 支持任意 3D 主干与任务头组合，在检测/分割/分类三任务上均提升 SOTA。 |

### 3. 单目深度与多模态几何感知

- **Instance‑aware multi‑object self‑supervision (2)**  
  - **任务**：单目深度 + 动态物体位姿。  
  - **创新**：利用 **Transformer 多头注意力** 在视频序列中匹配移动实例，并统一 **光度重投影** 损失；显著提升在动态场景基准上的表现。  

- **OmniFusion (5)**  
  - **任务**：360° 单目深度。  
  - **流程**：将全景图切割为 **tangent patches**（透视图），每块使用 CNN 预测深度；通过 **几何感知特征融合** + **Transformer 全局聚合** + **迭代深度细化** 解决 patch 之间不一致。  

- **Self‑supervised Scene Flow with 4‑D Radar (35)**  
  - **任务**：雷达点云场景流。  
  - **方法**：自监督框架结合 **三种新颖损失**（点一致性、速度正则化、稀疏性）以克服雷达低分辨率与噪声；在真实 4‑D 雷达数据上实现稳健场景流并支撑运动分割。  

- **DDL‑MVS (55)**  
  - **任务**：多视图立体深度。  
  - **思路**：在 MVS 网络中同时估计 **深度图 + 边界图**，利用边界图对深度进行后处理；在多个数据集上提升重建精度且保持完整性。  

### 4. 车辆内部行为监测与安全防护

- **Robust Seatbelt Detection (3)**  
  - **场景**：红外/鱼眼摄像头下的座带监测。  
  - **框架**：**局部预测器 + 全局装配器 + 形状建模** 三层结构，可用于驾驶员监控系统 (DMS) 与乘员监控系统 (OMS)。  

- **Physical Backdoor Attacks to Lane Detection (7)**  
  - **威胁**：在真实世界通过 **traffic cones** 激活后门，使车道检测误判。  
  - **实现**：两种数据投毒策略（poison‑annotation、clean‑annotation）生成带后门的训练样本；在公开数据集与实车实验中均表现出**隐蔽且鲁棒**的攻击效果。  

- **TransDARC (18)**  
  - **任务**：驾驶员次级行为识别。  
  - **技术**：视觉 Transformer + **潜在空间特征校准**（Feature Distribution Calibration），在 Drive&Act 基准上所有粒度均刷新记录。  

- **Detecting Adversarial Perturbations in Multi‑Task Perception (38)**  
  - **思路**：利用 **深度 + 语义分割 + 边缘一致性** 检测对抗扰动；并提出 **edge consistency loss** 提升模型原始一致性。  
  - **结果**：在 Cityscapes 与 KITTI 上，5% 假阳率下检测率最高可达 100%。  

- **
