# 2025-07-01 · cs.CV · Part 1/1

> 论文数：85 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑07‑01 计算机视觉（cs.CV）每日研究动态报告**  

**总览**：本日共收录 **85** 篇论文，涵盖了 **视频生成与交互、跨视角/跨模态 3D 重建、遥感与医学大模型、跨域自适应与自监督、跨模态检索与压缩、模型安全与检测** 等六大热点方向。下面按照主题将论文进行归类、概括核心贡献、技术特点与实验场景，并在每一主题下给出代表性工作与创新点，最后总结值得持续关注的趋势。

---

## 1. 视频生成、交互与理解  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|------|-----------|----------|-----------|
| **[1]** | *Populate‑A‑Scene: Affordance‑Aware Human Video Generation* | 首次在 **text‑to‑video** 模型中显式建模 **人‑环境可及性（affordance）**，在单张场景图上自动决定人出现位置、姿态与行为。 | 通过 **cross‑attention heatmap** 分析，发现预训练模型已经隐含可及性知识；在无边框、无姿态标注的条件下进行 **fine‑tune**。 | 在人类行为描述的文本提示下生成逼真视频，评估包括行为连贯性、外观协调与场景可及性。 |
| **[19]** | *ARIG: Autoregressive Interactive Head Generation for Real‑time Conversations* | 采用 **非向量量化的自回归（AR）** 过程实现 **帧级实时头部动作生成**，并融合 **双轨双模（音频+动作）交互行为理解（IBU）** 与 **对话状态理解（CSU）**。 | 用 **扩散过程** 替代离散代码本，实现连续空间运动分布建模；细粒度对话状态通过语音活动信号决定。 | 实时交互对话生成实验显示在自然对话中的听说行为切换平滑且延迟低。 |
| **[33]** | *AI‑Generated Video Detection via Perceptual Straightening* | 提出 **ReStraV**：利用 **self‑supervised ViT (DINOv2)** 表征空间的 **“感知直线化”** 假设，量化视频帧序列在特征空间的曲率与步距差异，实现 AI 生成视频检测。 | 通过 **k‑NN Mean‑Shift** 对每帧特征进行平滑，统计 **曲率 / 距离**，轻量分类器即能区分真／伪视频。 | 在 **VidProM** 基准上取得 97.17% 准确率、98.63% AUROC，显著超越传统帧‑图像检测方法。 |
| **[45]** | *TopoStreamer: Temporal Lane Segment Topology Reasoning in Autonomous Driving* | 对 **车道段拓扑** 进行时序推理，首次在 **OpenLane‑V2** 端到端模型中加入 **流式属性约束**、**动态边界位置编码** 与 **车道段去噪**。 | 通过 **Streaming Attribute Constraints** 保证跨帧中心线与边界的一致性；使用 **Dynamic Positional Encoding** 提升时空关系建模。 | 在车道段感知任务上提升 +3.0% mAP（车道段）和 +1.7% OLS（中心线）。 |
| **[59]** | *Do Echo Top Heights Improve Deep Learning Nowcasts?* | 将气象 **Echo Top Height (ETH)** 作为额外通道，引入 **3D U‑Net** 同时处理雷达反射率与 ETH，实现短时降雨预报。 | 通过 **双通道输入** 捕获垂直结构信息；实验发现 ETH 在低雨强阈值上有帮助，但在高强度时易引入偏差。 | 对比多组雷达案例，提供对 3D 气象特征在 DL 预报中价值的基线评估。 |
| **[75]** | *Geometry‑aware 4D Video Generation for Robot Manipulation* | 引入 **跨视角点云对齐 (point‑map alignment)** 监督，为 **4D 视频生成** 提供 **多视角 3D 一致性**，无需显式相机位姿。 | 训练时强制模型学习共享 **3D 场景表示**，推理阶段可从单张 RGB‑D 图像生成多视角未来视频；结合 **6DoF 轨迹追踪** 实现机器人操作。 | 在模拟与真实机器人数据集上显著提升跨视角视频稳定性与轨迹恢复精度。 |
| **[68]** | *Surgical Neural Radiance Fields from One Image* | 仅用 **单张手术显微镜图像** + **术前 MRI** 通过 **神经风格迁移** 生成手术场景的 **NeRF**，实现 **单图像 NeRF** 训练。 | 通过 **WTC2+STROTSS** 控制风格转移，避免过度风格化；利用 MRI 预生成视点集合。 | 四例神经外科手术验证，重建图像在结构相似度（SSIM）上逼近真实多视图 NeRF。 |
| **[70]** | *Evaluating Robustness of Monocular Depth Estimation with Procedural Scene Perturbations* | 提出 **Procedural Depth Evaluation (PDE)** 基准，系统化评估深度网络对 **对象、相机、材质、光照** 四类可控扰动的鲁棒性。 | 通过 **程序化 3D 场景生成** 创建大规模、精准标注的扰动数据集；对多种 SOTA 深度模型进行细粒度失效分析。 | 为后续深度网络的安全评估与鲁棒性提升提供统一评测平台。 |
| **[71]** | *UniGlyph: Unified Segmentation‑Conditioned Diffusion for Precise Visual Text Synthesis* | 将 **像素级文字掩码（mask）** 作为统一条件，提升 **文本‑图像生成** 中的文字清晰度、风格保真度。 | 训练 **双语分割模型** 提取高质量文字掩码；在 Diffusion 解码阶段引入 **自适应字形条件** 与 **区域特定损失**。 | 在 **AnyText** 基准上显著提升中英文小字渲染质量，并推出 **GlyphMM** 与 **MiniText** 两套更具挑战性的评测集。 |
| **[78]** | *Rapid Salient Object Detection with Difference Convolutional Neural Networks* | 通过 **Pixel Difference Convolutions (PDC)** 捕获特征对比，实现 **轻量级显著目标检测**；并提出 **差分卷积重参数化 (DCR)** 让推理时恢复标准卷积。 | 为视频显著目标检测专门设计 **SpatioTemporal Difference Convolution (STDC)**，兼顾时空对比信息。 | 在 Jetson Orin 上实现 <1M 参数、图像 46 FPS、视频 150 FPS，显著领先同类轻量模型。 |
| **[79]** | *Ascending the Infinite Ladder: Benchmarking Spatial Deformation Reasoning in Vision‑Language Models* | 构建 **无限步数空间变形推理** 基准，评估 VLM 在 **2D→3D 变形** 前向 / 逆向推理能力。 | 通过自动生成 **无限链式变形任务**（正向找终态，逆向找操作序列）进行 “梯子竞赛”。 | 实验表明当前 VLM（包括针对变形的微调）几乎不具备实质性的空间变形推理能力。 |

> **小结**：本主题呈现出 **从“生成”到“评估”再到“安全检测”** 的完整链路。**可及性感知**、**时序/拓扑推理**、**跨视角 3D 一致性** 与 **轻量实时推断** 成为推动下一代交互式视频系统的关键技术。

---

## 2. 跨视角 / 跨模态 3D 重建、渲染与理解  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|------|-----------|----------|-----------|
| **[4]** | *GDGS: 3D Gaussian Splatting Via Geometry‑Guided Initialization And Dynamic Density Control* | 通过 **几何引导初始化**、**表面对齐优化** 与 **动态密度控制** 改进 **3D Gaussian Splatting (3DGS)** 的收敛速度与渲染质量。 | 采用 **表面法线对齐** 进行高斯参数微调；密度根据局部复杂度自适应调节。 | 与 SOTA 3DGS、NeRF 等对比，在复杂场景实时渲染中实现更高 PSNR 与视觉质量。 |
| **[30]** | *LOD‑GS: Level‑of‑Detail‑Sensitive 3D Gaussian Splatting for Detail Conserved Anti‑Aliasing* | 解决 3DGS **别名（aliasing）** 问题，提出 **采样率感知的基函数** 为每个高斯分配适当过滤强度。 | 将 **焦距 & 相机距离** 作为 LOD 参数，端到端学习 **基函数系数**；并提供 **CRS（Continual Repeated Shifts）** 合成数据集。 | 在公开 3DGS 基准及新数据集上显著降低 aliasing，保持实时渲染。 |
| **[31]** | *Zero‑Shot Skeleton‑Based Action Recognition With Prototype‑Guided Feature Alignment* | 在 **零样本骨骼动作识别** 中引入 **原型引导特征对齐**，提升骨骼特征判别与文本对齐。 | 端到端 **跨模态对比学习** + **原型引导文本对齐**；在 NTU、PKU‑MMD 三大骨骼数据集上突破 10%+ 绝对精度。 | 关注 **跨模态 (Skeleton‑Text)** 对齐与 **零样本** 推理。 |
| **[41]** | *A Unified Transformer‑Based Framework with Pretraining For Whole Body Grasping Motion Generation* | 三阶段 **全身抓取** 生成框架：姿态生成 → 运动填充 → 高分辨率提升；使用 **大规模预训练** 缓解抓取数据匮乏。 | 引入 **LiftUp Transformer** 将低分辨率关节恢复至高分辨率；在 **GRAB** 数据集上在连贯性与稳定性上领先。 | 适用于机器人交互、虚拟人物抓取等全身运动生成任务。 |
| **[44]** | *BEV‑VAE: Multi‑view Image Generation with Spatial Consistency for Autonomous Driving* | 将 **多视角图像生成** 统一映射到 **BEV (Bird’s Eye View) 潜空间**，使用 **潜扩散 Transformer** 进行跨视角一致的图像合成。 | 先训练 **多视图 VAE** 学习统一 BEV 编码；再在该潜空间上进行 **扩散生成**，支持任意相机配置。 | 在 **nuScenes / Argoverse‑2** 上实现高质量、跨视角一致的图像合成。 |
| **[46]** | *UPRE: Zero‑Shot Domain Adaptation for Object Detection via Unified Prompt and Representation Enhancement* | 通过 **多视图领域 Prompt** 与 **视觉表征增强** 同时对齐语言与视觉，实现 **零样本目标检测跨域适配**。 | Prompt 融合 **语言领域先验** 与 **检测任务知识**；视觉增强生成 **Domain Style Variations**；多层次增强 (相对距离 & 正负分离) 对齐图像 & 实例。 | 在 9 大检测基准上显著提升 ZSDA 能力，尤其在远距离小目标上。 |
| **[48]** | *Improving the Reasoning of Multi‑Image Grounding in MLLMs via Reinforcement Learning* | 为 **多图像 grounding** 引入 **RL‑后训练**，利用 **Chain‑of‑Thought** 合成数据进行 **拒采样** 与 **规则 RL**，提升跨图推理。 | 先进行 **LoRA SFT**，再通过 **RL 数据筛选** 强化推理路径；在 **MIG‑Bench** 等七个 OOD 基准上提升 9%+。 | 侧重 **多模态大模型** 在跨图像、跨步骤的推理鲁棒性。 |
| **[53]** | *LD‑RPS: Zero‑Shot Unified Image Restoration via Latent Diffusion Recurrent Posterior Sampling* | 使用 **预训练潜在扩散模型** 通过 **循环后验采样** 实现 **统一图像恢复**（去噪、去模糊、去雨等），无需任务特定数据。 | 融入 **多模态理解模型** 提供语义先验；轻量对齐模块将退化输入映射到扩散偏好；循环采样提升收敛。 | 在 5 大恢复任务上超越专门设计的 SOTA 方法，展示“一模型多任务”潜力。 |
| **[55]** | *TRACE: Temporally Reliable Anatomically‑Conditioned 3D CT Generation with Enhanced Efficiency* | 将 3D CT 生成建模为 **2D 视频帧对**，结合 **分割先验 + 放射学报告** 与 **光流** 保持时空一致性。 | 重叠帧策略将 2D 扩散结果拼接成长体；在 **解剖对齐** 与 **时序连贯** 上实现高效、低资源生成。 | 在多中心 CT 数据上验证，兼顾 **计算效率** 与 **解剖保真**。 |
| **[64]** | *GaussianVLM: Scene‑centric 3D Vision‑Language Models using Language‑aligned Gaussian Splats* | 首个 **基于
