# 2024-03-19 · cs.CV · Part 1/1

> 论文数：120 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# **2024‑03‑19 计算机视觉（cs.CV）每日研究动态报告**  
**共计 120 篇论文**  

> **报告撰写原则**  
> - 仅依据摘要内容，严禁捏造。  
> - 所有模型、数据集、方法名均保留原英文。  
> - 兼顾技术细节与科普阐释，使非专业读者亦能了解核心贡献。  
> - 按主题归类、先概括共性，再逐篇指出差异与亮点。  

---

## 1️⃣ 热点方向一：**大规模真实世界数据集与评测基准**  

| 编号 | 论文题目 | 核心贡献 | 任务/场景 | 主要实验/基准 |
|------|----------|----------|-----------|---------------|
| **[1]** | **Entity6K: A Large Open‑Domain Evaluation Dataset for Real‑World Entity Recognition** | 构建 **Entity6K**（5,700 个实体、26 类、每类 5 张人工验证图像+标注），填补真实世界实体识别数据稀缺。 | 图像标题生成、目标检测、零样本分类、密集描述等多任务实体识别评估。 | 在 Image Captioning、Object Detection、Zero‑Shot Classification、Dense Captioning 上进行基准，展示数据集对模型实体识别能力的区分度。 |
| **[45]** | **Real‑IAD: A Real‑World Multi‑View Dataset for Benchmarking Versatile Industrial Anomaly Detection** | 推出 **Real‑IAD**（150 K 高分辨率图像、30 类、10‑倍于 MVTec），提供多视角、缺陷面积/比例更广的工业缺陷场景。 | Ⅰ. 常规无监督异常检测 Ⅱ. 新设 **Fully Unsupervised IAD (FUIAD)**（假设产量 > 60%） | 在 MVTec‑AD、VisA 基准上对多种 SOTA 方法进行评测，显著拉开性能差距，验证数据集的挑战性。 |
| **[6]** | **Benchmarking Badminton Action Recognition with a New Fine‑Grained Dataset** | 发布 **VideoBadminton**，细粒度羽毛球动作视频，覆盖多种微小动作差异。 | 动作识别、细粒度视频分类 | 对 CNN、C3D、Transformer、时空特征融合等主流方法进行系统评估，提供细粒度基准。 |
| **[7]** | **OV9D: Open‑Vocabulary Category‑Level 9D Object Pose and Size Estimation** | 提出 **OO3D‑9D**（基于 OmniObject3D 的大规模合成数据），并利用 **DinoV2**+Stable‑Diffusion 推断 NOCS（Normalized Object Coordinate Space）实现 **open‑vocabulary** 类别姿态+尺寸估计。 | 目标姿态、尺寸、零样本文本描述 | 在合成数据上实现显著提升，并在真实图像上展示跨类别泛化。 |
| **[2]** | **DMAD: Dual Memory Bank for Real‑World Anomaly Detection** | 搭建 **Dual Memory Bank** 记录 normal / abnormal 特征距离与注意力，统一 **无监督 + 半监督** 多类异常检测。 | 工业检测、真实世界异常场景 | 在 MVTec‑AD、VisA 上超越 SOTA，证明对少量标注异常的有效利用。 |
| **[45]**（已列）| **Real‑IAD** | 同上 | 同上 | 同上 |

**共性概述**  
- **数据规模显著提升**：从千级（MVTec）到十万级（Real‑IAD），从单视角到多视角（Real‑IAD、Entity6K），从细粒度动作（VideoBadminton）到跨类别姿态（OV9D）。  
- **开放词汇/零样本能力**：OV9D、Entity6K、Real‑IAD 均强调 **open‑vocabulary** 或 **few‑shot** 场景，推动模型从“特定类别”向“任意类别”迁移。  
- **评测多任务化**：同一数据集支持图像标题、检测、姿态估计、异常检测等多任务评估，鼓励通用视觉特征学习。  

---

## 2️⃣ 热点方向二：**异常检测与安全感知（Anomaly Detection & Safe Navigation）**  

| 编号 | 论文 | 创新点 | 场景/任务 | 关键实验 |
|------|------|--------|-----------|----------|
| **[2]** | **DMAD**（上文已概述） | 双记忆库 + feature‑attention 统一无监督/半监督多类检测 | 工业缺陷、真实世界异常 | MVTec‑AD、VisA |
| **[10]** | **VisionGPT: LLM‑Assisted Real‑Time Anomaly Detection for Safe Visual Navigation** | 将 **LLM**（ChatGPT‑like）与 **Yolo‑World**（实时 open‑world 检测）结合，通过 **专用 Prompt** 生成语音化异常说明，实现 **zero‑shot** 异常识别与描述。 | 机器人/自动驾驶视觉导航 | 对比传统导航系统，展示 Prompt 贡献与多模态融合优势。 |
| **[45]** | **Real‑IAD** | 见上，提供多视角工业缺陷基准，促进真实场景异常检测方法的研发。 | 工业监控 | 同上 |
| **[54]** | **Selective Domain‑Invariant Feature for Generalizable Deepfake Detection** | 使用 **FPS** 采样构造风格样本空间 + 动态特征提取 + 域分离策略，提升 Deepfake 检测跨域鲁棒性。 | 视频/图像造假检测 | 在多个 Deepfake 数据集上显著提升 AUC。 |
| **[51]** | **As Firm As Their Foundations: Can open‑sourced foundation models be used to create adversarial examples for downstream tasks?** | 基于公开的 **CLIP** 视觉编码器，提出 **Patch Representation Misalignment (PRM)**，一次攻击即可误导 20+ 下游模型（分割、检测、Caption、VQA）。 | 安全评估、对抗攻击 | 攻击成功率、转移性实验。 |
| **[18]** | **Boosting Transferability in Vision‑Language Attacks via Diversification along the Intersection Region of Adversarial Trajectory** | 在 **VLP**（Vision‑Language Pre‑training）模型上，引入 **Intersection‑Region Diversification** 与 **text‑guided AE selection**，提升跨模型对抗样本的转移性。 | 多模态攻击 | 对 CLIP、ALIGN 等 VLP 模型的转移攻击实验。 |

**趋势与亮点**  
- **多模态+语言模型**（VisionGPT）正在被用于 **实时** 异常感知，利用语言生成的解释提升人机协作安全性。  
- **记忆库/特征注意力**（DMAD）显示了对 **少量标注异常** 的高效利用路径，抛开单纯基于正常样本的传统思路。  
- **对抗安全**（PRM、Boosting Transferability）表明开源大模型的 **共享漏洞** 成为新风险，需要更系统的防御策略。  
- **跨域与深伪检测**（Selective Domain‑Invariant Feature）强调 **域不变特征** 与 **样式对齐** 对于安全任务的重要性。  

---

## 3️⃣ 热点方向三：**可解释性与姿态/人体网格估计**  

| 编号 | 论文 | 关键技术 | 任务 | 实验/结果 |
|------|------|----------|------|-----------|
| **[5]** | **XPose: eXplainable Human Pose Estimation** | 引入 **Group Shapley Value (GSV)** 计算关键点贡献；提出 **Group‑based Keypoint Removal (GKR)** 数据增强。 | 单张图像 2D/3D 人体关键点估计 | 在多个主流 Pose 网络上验证 GKR 提升不可见关键点预测准确性。 |
| **[24]** | **PostoMETRO: Pose Token Enhanced Mesh Transformer for Robust 3D Human Mesh Recovery** | 使用 **Pose Tokenizer** 将 2D 关键点压缩为 **pose token**，与图像 token 通过 transformer 融合，提升遮挡场景下的网格恢复。 | 单张图像 3D 人体 Mesh（SMPL） | 在标准与遮挡专用基准上取得 SOTA，展示对 2D‑3D 融合的有效性。 |
| **[15]** | **Human Mesh Recovery from Arbitrary Multi‑view Images** (U‑HMR) | **Camera & Body Decoupling (CBD)** + **Camera Pose Estimation (CPE)** + **Arbitrary View Fusion (AVF)**（transformer decoder + SMPL query）实现任意视角、任意数量相机下的统一 Mesh 恢复。 | 多视图 3D 人体网格 | 在 Human3.6M、MPI‑INF‑3DHP、TotalCapture 上显著提升灵活性与精度。 |
| **[17]** | **Self‑learning Canonical Space for Multi‑view 3D Human Pose Estimation** (CMANet) | **双阶段学习**：IRV 提取视角姿态、IEV 跨视图融合；定义 **canonical 参数空间** (相机姿态 + SMPL θ/β) 自动学习。 | 多视图 3D 人体姿态 | 在多视图数据集上超越 SOTA，展示自监督跨视图聚合能力。 |
| **[31]** | **Dynamic Spatial‑Temporal Aggregation for Skeleton‑Aware Sign Language Recognition** | 两分支空间结构 + 多尺度时间模块，捕获关节关系与动态变化。 | 手语骨骼序列识别 | 在四大手语基准上 SOTA，且比 RGB‑based 方法更轻量。 |
| **[19]** | **Intention Action Anticipation Model with Guide‑Feedback Loop Mechanism** | **Hierarchical Complete‑Recent (HCR)** 融合完整序列特征与近期特征，**Guide‑Feedback Loop (GFL)** 建模两者关系。 | Egocentric 意图预测 | 在 EPIC‑Kitchens、EGTEA‑Gaze+ 上显著提升。 |

**共性分析**  
- **解释性工具（Shapley、Group Shapley）** 正被引入姿态估计，以 **定量化关键点贡献** 并指导数据增强，这对 **提高不可见关键点的鲁棒性** 极为关键。  
- **Token‑化姿态信息**（PostoMETRO、U‑HMR）通过 transformer 的 **自注意力** 融合 2D 关键点与视觉特征，显著提升遮挡/多视角情境。  
- **自监督多视图聚合**（CMANet）与 **canonical space** 的概念，为 **无标注** 条件下的跨视图 3D 姿态提供了新的学习范式。  

---

## 4️⃣ 热点方向四：**4D 动态内容生成与高效神经渲染**  

| 编号 | 论文 | 创新点 | 任务 | 结果 |
|------|------|--------|------|------|
| **[4]** | **GaussianFlow: Splatting Gaussian Dynamics for 4D Content Creation** | 将 **Gaussian Flow** 引入 3D Gaussian Splatting，利用 **optical flow** 直接监督 Gaussian 位置、颜色随时间变化；解决 4D 生成中的颜色漂移与动态不连续。 | 4D 动态场景创建、4D novel view synthesis | 在多个动态场景上实现 SOTA，视觉质量大幅提升。 |
| **[38]** | **RGBD GS‑ICP SLAM** | 将 **3D Gaussian Splatting** 与 **Generalized ICP** 融合，使用单一 Gaussian Map 同时完成 **tracking** 与 **mapping**，并加入 **Camera Dropout / BEV Feature Dropout** 加强鲁棒性。 | 实时 SLAM（RGB‑D） | 最高 107 FPS，映射质量优于传统点云 SLAM。 |
| **[57]** | **HUGS: Holistic Urban 3D Scene Understanding via Gaussian Splatting** | 统一 **几何、外观、语义、运动** 的 3D Gaussian 体系，使用 **static & dynamic Gaussians** + 物理约束。 | 城市场景全景渲染、语义分割、运动追踪 | 在 KITTI、KITTI‑360、Virtual KITTI2 上实现实时渲染 + 高质量语义/动力学。 |
| **[76]** | **Global‑guided Focal Neural Radiance Field (GF‑NeRF)** | 两阶段 **Global + Focal** 结构，先学习全局连续表示，再在局部块上细化子‑encoder；全局信息指引局部细化，提升大场景一致性。 | 大规模 NeRF 场景渲染 | 在街景、航拍大场景上呈现高保真、无块间不一致。 |
| **[53]** | **AnimateDiff‑Lightning: Cross‑Model Diffusion Distillation** | **Progressive adversarial diffusion distillation**，一次蒸馏产生 **单步视频生成**；同时蒸馏多基模型得到更广风格兼容的运动模块。 | 高速视频生成 | 在少步（1‑2 step）下实现 SOTA，显著提升生成速度。 |
| **[78]** | **PoNQ: a Neural QEM‑based Mesh Representation** | 使用 **点 + 法向 + Quadric Error Metric (QEM)** 直接构造可学习的网格表示，保证体积闭合与无自交。 | 从 SDF 网格学习网格 | 在表面/边缘指标上超越最新方法。 |
| **[92]** | **GVGEN: Text‑to‑3D Generation with Volumetric Representation** | 将 **Gaussian Volume**（结构化 3D Gaussian）作为 **体素化表示**，并通过 **Candidate Pool Strategy** + **Coarse‑to‑Fine** 生成管线，实现 **7 s** 端到端文本到 3D 生成。 | Text‑to‑3D | 在质量与速度上分别优于 SOTA 3D 生成模型。 |

**共性与趋势**  
- **Gaussian Splatting** 体系正从 **静态渲染**
