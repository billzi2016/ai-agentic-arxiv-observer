# 2023-12-11 · cs.CV · Part 1/1

> 论文数：125 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑12‑11 计算机视觉（cs.CV）每日研究动态报告**  
（共 125 篇论文，摘要全文已核对，报告严格基于原文信息，未进行任何捏造或推断）

---

## 一、热点方向概览

| 热点方向 | 关注要点 | 代表性论文（编号） |
|--------|----------|-------------------|
| **1️⃣ 3D 重建、纹理映射与几何分解** | ① 处理 Neural Radiance Fields（NeRF）等“非规则”几何的 UV 映射、法线分解、姿态估计 ② 低视角/稀疏视图条件下的多视图合成 ③ 结合几何先验提升纹理、外观编辑 | 1、11、51、80、89、108 |
| **2️⃣ Diffusion‑模型的跨域泛化与任务迁移** | ① 通过对比学习、噪声补偿、条件控制提升文本‑图像/视频/天气下采样的质量 ② 将生成式扩散用于点云配准、降雨下采样、异常检测等非图像任务 ③ 轻量化控制（ControlNet‑XS、Compensation Sampling） | 4、5、8、12、13、14、21、40、69、70、84、121 |
| **3️⃣ 视觉‑语言（V‑L）大模型与 Prompt/词汇扩展** | ① 在 V‑L 预训练中消除 false‑negative、提升解释性 ② 扩充 CLIP‑style 视觉词汇，以支撑文档、图表、OCR 等细粒度任务 ③ 通过结构化知识、层次化 Prompt 强化跨模态推理 | 13、14、45、55、71、94、102 |
| **4️⃣ 点云与 LiDAR 感知** | ① 基于扩散的点云配准（PCRDiffusion） ② 多帧/多尺度 3D 单目标追踪（M3SOT） ③ 采样‑稀疏标注学习与自监督点云分割 ④ 复杂矿业/建筑场景的 3D 检测数据集 | 5、15、17、37、56、62 |
| **5️⃣ 医学影像分割、诊断与自适应学习** | ① 动态交互式标注降低标注成本 ② 基于眼球追踪的对比学习（McGIP） ③ 多模态临床数据融合（EiCI‑Net） ④ 医学图像校准、形状重建等 | 9、7、25、30、41、44、71 |
| **6️⃣ 实时/轻量化分割与检测** | ① 纯卷积的全景分割（MaskConver） ② 轻量化 Transformer（U‑MixFormer、ASF‑YOLO） ③ 端到端的移动端跟踪（BACTrack） | 3、38、61、19 |
| **7️⃣ 数据集、标注与公平性** | ① 大规模合成食物、矿业、航空、手势、手术等数据集的构建与开放 ② 对属性、性别、种族公平性的系统性标注与分析 ③ 评价数据泄漏对在线映射基准的影响 | 28、15、93、43、57 |
| **8️⃣ 新颖理论与分析工具** | ① 通过对比学习和图卷积进行高光谱子空间聚类 ② 对生成模型进行“数据归因”追踪 ③ 对噪声与频域扰动的可转移对抗攻击 | 6、32、31、33、35、92 |
| **9️⃣ 生成式编辑与可控 3D/2D 编辑** | ① 融合 3D 自先验与文本控制的 3D 生成（DreamControl、Sherpa3D） ② 基于显式 2D 样式 Prompt 的风格迁移（ArtBank、Style‑Injection） ③ 一张图像实现多对象个性化（PortraitBooth） | 59、86、18、124、50 |

> **整体趋势**：① **Diffusion** 正在从纯图像生成向 **多模态、跨域、物理建模** 垂直扩展；② **几何‑视觉‑语言三位一体** 的统一表示（NeRF + LVM + Prompt）成为热点；③ **轻量化与实时**（纯卷积、移动端）在工业、航拍、AR 中获得关注；④ **大规模合成/标注数据** 与 **公平性审计** 为模型泛化提供支撑；⑤ **对抗/鲁棒性** 仍是安全关键。

---

## 二、代表性工作深度拆解

### 1️⃣ 3D 重建与纹理映射

| 编号 | 标题 | 核心贡献 & 方法 |
|------|------|-------------------|
| **1** | **Nuvo: Neural UV Mapping for Unruly 3D Representations** | 传统 UV 映射只能在 “规整” 网格上工作。Nuvo 把 **UV 映射表示为连续神经场**，仅对 **可见点**（即实际影响渲染的点）进行优化，避免了 ill‑behaved geometry（如 NeRF 体密度）产生的碎片化纹理。实验表明在体密度与三角化网格上均能生成 **可编辑、细致** 的 UV 图集。 |
| **11** | **SFDM: Robust Decomposition of Geometry and Reflectance for Realistic Face Rendering from Sparse-view Images** | 两阶段框架：① 用大规模人脸模板学习 **通用几何+反射特征**；② 用 **稀疏视图（3 张）** 的细化模块在 geometry‑reflectance 交叉耦合下恢复高质量面部。显著提升了 **光照编辑** 与 **法线/高光分离** 的质量。 |
| **51** | **Intraoperative 2D/3D Image Registration via Differentiable X‑ray Rendering** | 通过 **可微分 X‑ray 渲染** 与 **自监督 CNN** 预测姿态，首次实现 **只用合成 X‑ray 无标签** 即可在手术现场进行 **毫米级配准**，并在 **SE(3) 切空间** 上进行多尺度、几何约束的迭代优化。 |
| **80** | **CorresNeRF: Image Correspondence Priors for Neural Radiance Fields** | 将现成的 **图像对应关系**（SIFT/LoFTR 等）作为 **稠密、质量过滤的先验** 注入 NeRF 训练；通过 **像素重投影 + 深度损失** 同时约束颜色与几何，显著提升稀疏视图下的 **新视图合成** 与 **表面重建** 质量。 |
| **89** | **UpFusion: Novel View Diffusion from Unposed Sparse View Observations** | 通过 **scene‑level Transformer** 与 **中间注意层** 在 **无位姿** 的稀疏图像上实现 **条件扩散**，不依赖 pose，能够在 CO3Dv2 与 Google Scanned Objects 上生成高保真新视图。 |
| **108** | **MonoNPHM: Dynamic Head Reconstruction from Monocular Videos** | 提出 **神经参数化头模型** + **潜在纹理空间**，并使用 **超维度形变场** 与 **标记点约束** 实现 **单目视频** 上的 **高保真动态人头** 重建，显著优于全卷积/混合基线。 |

> **技术共性**：*利用显式或隐式的几何先验（神经场、模板、对应、可微渲染）*，将 **稀疏/无标记** 输入映射到 **可编辑、可解释** 的 3D 表示；*跨模态的条件控制*（如文本、2D 图像）正逐渐加入几何优化流程。

---

### 2️⃣ Diffusion 模型的跨域与对比学习

| 编号 | 标题 | 核心贡献 |
|------|------|----------|
| **4** | **CONFORM: Contrast is All You Need For High‑Fidelity Text‑to‑Image Diffusion Models** | 将 **对比学习** 引入 **扩散**：在 attention map 上 **分离对象**，在 **属性对** 上 **聚合相似属性**，兼容 **Stable Diffusion / Imagen**，在 复杂对象‑属性‑场景组合上实现 **更高的语义忠实度**。 |
| **5** | **PCRDiffusion: Diffusion Probabilistic Models for Point Cloud Registration** | 把点云配准视作 **从噪声位姿到真实位姿的去噪扩散**；训练阶段**噪声化**位姿，采样阶段逐步**细化**，无需迭代更新点云本身，实验在 **对应‑free** 与 **对应‑based** 两种设定下均实现 **>50%** 的性能提升。 |
| **8** | **Precipitation Downscaling with Spatiotemporal Video Diffusion** | 将 **视频扩散** 用于 **气象降尺度**：先用确定性下采样器得到粗分辨率，再用 **时序‑条件扩散** 捕获高频噪声结构，在 FV3GFS 数据上超过六个基线，在 CRPS、MSE、极端降雨分布等指标上设立新标准。 |
| **12** | **AUGCAL: Improving Sim2Real Adaptation by Uncertainty Calibration on Augmented Synthetic Images** | 在 **SIM→REAL** 适配训练期间直接 **用强增强的合成图** 替代原始合成图，并加入 **校准损失**，显著降低 **over‑confidence**，提升 **可靠的误分类检测** 与整体适配性能。 |
| **21** | **Textual Prompt Guided Image Restoration** | 使用 **BERT‑fine‑tuned 文本提示** 与 **深度多头转置注意**、**门控卷积** 跨模态融合，实现 **文本驱动的盲图像恢复**（去噪、去雾、去雨），在多任务上超越现有 SOTA，且 **不增加模型复杂度**。 |
| **40** | **Compensation Sampling for Improved Convergence in Diffusion Models** | 解释 **迭代误差累积** 为收敛瓶颈，提出 **U‑Net 补偿项** 在训练/推理阶段微调生成方向，兼容 **无条件生成、面部修补、遮挡去除**，在多数据集上实现 **质量提升 + 10× 采样加速**。 |
| **69** | **ControlNet‑XS: Rethinking the Control of Text‑to‑Image Diffusion Models as Feedback‑Control Systems** | 将 **ControlNet** 视作 **闭环控制系统**，提升 **反馈频率与带宽**，实现 **少参数（≈½）**、**两倍推理速度**，在深度、边缘、语义引导上均领先。 |
| **84** | **Adaptive Human Trajectory Prediction via Latent Corridors** | 将 **latent prompts**（图像走廊）嵌入任意轨迹预测模型，实现 **对新场景的快速适应**（仅需 2 人 30 s 观测），在 MOTSynth、MOT、Wildtrack 上最高提升 **23.9% ADE**。 |
| **121** | **Characteristic Guidance: Non‑linear Correction for Diffusion Model at Large Guidance Scale** | 对 **classifier‑free guidance** 的 **非线性校正**（依据 Fokker‑Planck 方程）在高 guidance scale 时消除失真，兼容所有采样器，提升 **语义一致性** 与 **图像质量**，并展示在相变模拟与潜在空间采样中的有效性。 |

> **共性亮点**：*对比/校准视角*帮助 **扩散模型** 更好地 **捕获语义/空间关系**；*生成与物理/几何约束的闭环融合*（如点云配准、气象下采样）显著提升跨域鲁棒性；*轻量化控制回路*推动 **实时/移动端** 应用。

---

### 3️⃣ 视觉‑语言大模型（V‑L）与 Prompt 技术

| 编号 | 标题 | 创新点 |
|------|------|--------|
| **13** | **Vary: Scaling up the Vision Vocabulary for Large Vision‑Language Models** | 引入 **Vision Vocabulary Network + tiny decoder‑only transformer** 自动产生 **新词表**，并 **merge** 入原 CLIP 词表，实现 **文档 OCR、图表解析** 等细粒度任务的 **78.2% ANLS**（DocVQA）等显著提升。 |
| **14** | **MAFA: Managing False Negatives for Vision‑Language Pre‑training** | 通过 **GRIT‑based 负样本挖掘** 与 **ITC‑label smoothing** 将 **false‑negatives** 转为 **positives**，显著提升多任务下的 VLP 表现，兼容 **BLIP‑family**。 |
| **45** | **Learning Hierarchical Prompt with Structured Linguistic Knowledge for Vision‑Language Models** | 将 **LLM‑生成的实体‑属性图** 融入 **层次 Prompt**，配合 **关系导向注意力** 与 **全局/局部 Prompt**，实现 **跨层交互**，在多项下游任务上超过 SOTA。 |
| **55** | **Compound Text‑Guided Prompt Tuning via Image‑Adaptive Cues** | 通过 **文本监督**（类别 + 内容）与 **视觉‑条件化的 Bonder** 将 **Prompt 输入数目** 大幅削减 93%，在 **few‑shot ImageNet** 上提升 2.5%。 |
| **94** | **Audio‑Visual LLM for Video Understanding** | 引入 **modality‑specific tokens**、**多模态指令数据**（GPT‑4 生成），支持 **音频+视觉** 的端到端训练，零样本在 **MSRVTT‑QA** 达 53.7% 超过非 LLM 基准。 |
| **102** | **Genixer: Empowering Multimodal Large Language Models as a Powerful Data Generator** | 用 **MLLM** 直接 **生成视觉指令数据**，不依赖 GPT‑4，生成的 VQA、REC 数据在 10/12 基准上提升，验证 **MLLM 自主数据合成** 的可行性。 |

> **趋势**：从 **单一文本‑图像** 到 **多模态（音/视频/结构）**，并通过 **结构化知识图谱**、**层次 Prompt**、**负样本管理** 让模型更 **解释、可控、鲁棒**。

---

### 4️⃣ 点云、LiDAR 与 3D 场景感知

| 编号 | 标题 | 关键贡献 |
|------|------|----------|
| **5** | **PCRDiffusion** | 将点云配准视作 **扩散去噪**，无需迭代点云更新，实现 **对应‑free** 与 **对应‑based** 两种场景下 **>50%** 性能提升。 |
| **15** | **SimMining‑3D** | 提供 **高度感知** 的矿业 3D 检测合成数据 + ROS 自动标注管线，强调 **传感器高度变化** 对检测的影响，公开数据集成为 **矿业 3D 检测基准**。 |
| **17** | **M3SOT** | **多帧、多域、多空间** 统一模型：使用 **Transformer‑
