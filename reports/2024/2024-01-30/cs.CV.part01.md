# 2024-01-30 · cs.CV · Part 1/1

> 论文数：55 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑01‑30 计算机视觉（cs.CV）日度研究动态报告**  
*共 55 篇论文（第 1/1 部分）*  

---

## Ⅰ. 本日热点方向概览  

| 热点方向 | 代表性论文数量 | 关键技术关键词 |
|---|---|---|
| **3D 感知与重建** | 9 | 3D 目标检测、姿态估计、面部 Morph、点云运动分割、跨视差超分辨、通过 Wi‑Fi 成像、基于 Epipolar 几何的 MISR、可嵌入的 IUVD 隐式表示、可扩展的 3D 场景生成 |
| **视觉‑语言 / 多模态大模型** | 11 | 长时视频‑文本对齐、遥感多模态大模型（EarthGPT）、模态缺失场景分割、开放词汇检测（YOLO‑World）、持续语言学习（CLL‑CLIP）、多专家 VLM（MouSi）、EEG‑对齐视觉模型、基于扩散的文本‑图像/3D 生成、视频问答可答性数据集（YTCommentQA） |
| **异常检测 & 医学/工业分割** | 7 | 零‑shot工业异常分类/分割（MuSc）、肝肿瘤分割（CAFCT‑Net）、木材纤维/血管分割（YOLOv8）、多标签部分标注细化（CPR++）、建筑损毁检测基线、解释型人脸验证、实时表情识别硬件对比 |
| **模型学习策略（主动学习、长尾、零样本等）** | 6 | Entropy 主动学习（3D 检测）、平衡欠采样（长尾）、超维计算零样本分类、基于噪声的最佳传输（Norton）对齐、损失函数进化（NeuroLoss*）、卷积权重的 GMM 后验学习 |
| **特征匹配 / 配准** | 4 | 区域匹配+SAM（MESA）、B‑spline 与 Mesh 多目标变形配准、基于多层图的深度子空间聚类、基于自适应共识图的多视图子空间聚类 |
| **生成式 AI 与评估** | 5 | 文本‑图像个性化（Pick‑and‑Draw）、文本‑3D 高质量细化（BoostDream）、向量图谱生成（StrokeNUWA）、单步扩散 SR（YONOS‑SR）、视频生成评估（STREAM） |
| **安全与鲁棒** | 4 | Face Morph 攻击（Optimal‑Landmark‑Guided）、SAR‑ATR 对抗迁移（S2M‑TEA）、AdvGPS 多智能体感知攻击、VerifIoU 目标检测鲁棒性验证 |
| **其它新颖方向** | 4 | Light‑Field 显著目标检测（LF‑Tracy）、磁性迷宫缺陷检测（TM‑CNN）、合成签名生成、视觉句法理解（Visual Syntax） |

> **总体趋势**：① 3D 感知正从单一视角向多视角、多模态、跨域（Wi‑Fi、遥感）扩展；② 大模型与多模态指令调优继续渗透细分视觉任务（从遥感到开放词汇检测）；③ 零样本/少样本学习与主动学习在降低标注成本方面取得实证突破；④ 生成式扩散模型正向“一步/少步”高质量生成迈进，同时出现更系统的视频生成评估工具；⑤ 对抗安全与可解释性成为实际部署的瓶颈，出现针对 GPS、SAR、面部Morph等专门攻击与防御方法。

---

## Ⅱ. 代表性工作深度解读  

### 1. 3D 感知与重建  

| # | 题目 | 核心贡献 | 方法亮点 | 任务/数据 | 实验结果 / 评价 |
|---|---|---|---|---|---|
| 1 | **The Why, When, and How to Use Active Learning in Large-Data-Driven 3D Object Detection for Safe Autonomous Driving** | 首次系统性评估 **entropy‑query** 主动学习在 nuScenes 上的 3D 检测，证明在数据不平衡、冗余情况下能显著降低标注成本并提升少数类性能。 | 通过**信息熵**挑选样本；与随机采样对比；类特定分析展示了资源分配的有效性。 | 3D 目标检测（BEVFusion）+ nuScenes | Entropy 查询在多数情形下优于随机抽样，显著削减多数/少数类性能差距。 |
| 3 | **Towards Precise 3D Human Pose Estimation with Multi-Perspective Spatial‑Temporal Relational Transformers** | 推出 **多视角空间‑时间关系 Transformer**，在 Human3.6M 上实现 **SOTA**。 | 两级模块：空间 intra‑image 特征、帧间‑视角关系特征；自注意力抑制非人体干扰；多阶段 seq2seq 框架。 | 多视角 3D 人体姿态估计 | 在 Human3.6M 上取得最新指标，代码已公开。 |
| 6 | **Optimal‑Landmark‑Guided Image Blending for Face Morphing Attacks** | 将 **图卷积网络 (GCN)** 融入 **双向图** 的 **最优标记** 优化，实现视觉上更真实且对 FRS 更具欺骗性的 **面部 Morph**。 | 通过在双向完整图上学习标记与外观特征的空间结构；优化混合过程。 | 两大公开数据集（未指明） | 在生成质量与 FRS 绕过成功率上兼具 landmark‑based 与 generation‑based 方法的优点。 |
| 10 | **BoostDream: Efficient Refining for High-Quality Text‑to‑3D Generation from Multi‑View Diffusion** | 提出 **plug‑and‑play** 3D 细化模块，结合 **3D 模型蒸馏** 与 **多视图 SDS** 损失，克服 Janus 问题并显著加速。 | ① 通过 feed‑forward 资产拟合可微分表示；② 多视图感知的 2D diffusion 引导；③ 使用 **一致法线图** 作为几何约束。 | 多种可微分 3D 表示，实验覆盖室内/室外场景 | 在保持或提升细节质量的同时，细化时间远低于传统 SDS（数十倍加速）。 |
| 11 | **An Embeddable Implicit IUVD Representation for Part‑based 3D Human Surface Reconstruction** | 引入 **IUVD‑Feedback** 隐式表示，用 **SMPL UV** 替代 3D SDF 计算，提升查询效率 3×，并保留身体先验。 | 线性 IUVD 变换 + 反馈查询机制，兼容任意已有隐式重建管线。 | THuman2.0 数据集 | 结果显示更稳健、查询速度提升 3 倍，具备生成式潜力。 |
| 20 | **Deep 3D World Models for Multi‑Image Super‑Resolution Beyond Optical Flow** | **EpiMISR** 使用 **极线几何** + **Transformer‑based 辐射特征字段**，突破光流在大视差场景下的限制。 | 不依赖光流；基于极线约束对任意相机姿态进行对齐；特征场 Transformer 进行融合。 | 任意视角多图像 SR（未给出数据集） | 在大视差下显著超越现有 MISR 方法。 |
| 27 | **BlockFusion: Expandable 3D Scene Generation using Latent Tri‑plane Extrapolation** | 首个 **块式** 3D 场景生成框架，利用 **latent tri‑plane** 进行扩展，可在已生成场景上增添新块并保持几何一致性。 | ① 训练时把 3D 块转为混合神经场（tri‑plane + MLP） ② VAE 压缩至潜在 tri‑plane ③ 在去噪 diffusion 中实现 **空白块** 条件化生成。 | 室内/室外大规模 3D 场景（未指明） | 生成的场景在几何一致性与多样性上领先现有方法。 |
| 45 | **Through‑Wall Imaging based on WiFi Channel State Information** | 将 **WiFi CSI** 通过 **多模态 VAE** 转换为可视化图像，实现穿墙成像与后续视觉任务（如活动识别）。 | 采用 VAE 捕获 CSI‑图像映射；大量消融实验验证结构与重建质量。 | 室内穿墙监控（无公开数据集） | 实验证明可生成可用于下游视觉任务的图像，展示成本低、光照不敏感的优势。 |
| 36 | **Self‑Supervised Representation Learning for Nerve Fiber Distribution Patterns in 3D‑PLI** | 使用 **3D‑Context Contrastive Learning (CL‑3D)** 在 3D‑PLI 切片上学习纤维组织的自监督特征，支持聚类、少标注分类与检索。 | 正样本来自同一体积相邻切片的空间邻域；特定增强增强对 3D‑PLI 参数图的鲁棒性。 | Vervet 猴子大脑 3D‑PLI 数据 | 特征对纤维形态高度敏感，能够实现高质量聚类与检索。 |

**共性与趋势**  
- **多视角 / 多模态信息的显式建模**（如极线、SMPL UV、WiFi CSI、光场） 正在取代传统的光流或单视角假设，提升大视差、跨域任务的鲁棒性。  
- **可插拔的细化/后处理模块**（BoostDream、BlockFusion） 让快速粗生成与高质量细化实现解耦，符合工业化流水线需求。  
- **标注成本压缩**（主动学习、IUVD、WiFi 成像） 仍是研究重点，尤其在安全关键的自动驾驶、医学重建场景。

---

### 2. 视觉‑语言 & 多模态大模型  

| # | 题目 | 核心贡献 | 方法亮点 | 数据/任务 | 实验亮点 |
|---|---|---|---|---|---|
| 4 | **Multi‑granularity Correspondence Learning from Long‑term Noisy Videos** | **Norton** 用 **统一 OT 框架** 同时纠正 **粗粒度（剪辑‑字幕）** 与 **细粒度（帧‑词）** 对齐噪声，实现长视频‑文本对齐。 | 视频‑段落、剪辑‑字幕对比损失 + **可对齐提示桶**、软最大词/帧挑选、OT 负样本矫正。 | 视频检索、VideoQA、动作分割（未指明数据集） | 在三项任务上均取得显著提升。 |
| 13 | **EarthGPT: A Universal Multi‑modal Large Language Model for Multi‑sensor Image Comprehension in Remote Sensing Domain** | 首个面向遥感的 **多传感器 MLLM**（光学、SAR、红外），通过 **视觉增强感知**、**跨模态互相理解** 与 **统一指令调优** 实现统一解释。 | 构建 **MMRS‑1M**（1M 条多传感器图文指令）; 视觉增强感知模块提升 RS 专业知识捕获。 | 多传感器遥感图像理解（分类、检测、分割等） | 在多个 RS 任务上优于专用模型与通用 MLLM。 |
| 18 | **Fourier Prompt Tuning for Modality‑Incomplete Scene Segmentation** | 引入 **Missing‑aware Modal Switch (MMS)** 与 **Fourier Prompt Tuning (FPT)**，在 **Modality‑Incomplete Scene Segmentation (MISS)** 场景下保持高鲁棒性。 | 用 **位级批采样** 模拟缺失模态；FPT 将频谱信息压入极少量可学习提示（参数占比 1.1%）。 | 多模态城市场景分割（含缺失） | 在 mIoU 上提升 5.84%，显著超越同类参数高效方法。 |
| 41 | **YOLO‑World: Real‑Time Open‑Vocabulary Object Detection** | 将 **YOLO** 与 **视觉‑语言模型** 结合，实现 **零样本开放词汇检测**，并保持 52 FPS 的实时性。 | **RepVL‑PAN**（可重参数化视觉‑语言路径聚合网络）+ **region‑text 对比损失**。 | LVIS（开放词汇）
