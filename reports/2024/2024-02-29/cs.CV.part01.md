# 2024-02-29 · cs.CV · Part 1/1

> 论文数：84 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑02‑29 cs.CV 每日研究动态报告  

**概览**  
本日共收录 84 篇 cs.CV 预印本，覆盖了 **3D 感知与重建、跨模态表示与隐私保护、可解释/鲁棒视觉模型、视觉‑语言与大模型、以及特殊任务（医学/遥感/安防/人机交互）** 四大热点。多数工作围绕 **Transformer 或混合架构**（如 Vision Transformer、Hybrid CNN‑Transformer、Graph‑Diffusion）展开，**自监督/对比学习、模态不确定性、以及多任务/多数据协同** 成为共性技术趋势。以下按主题进行细分，先给出该方向的共性亮点，再对每篇论文的核心贡献、方法细节、实验验证及潜在影响作逐项展开。  

---

## 1. 主流热点方向及共性技术  

| 方向 | 关键技术/趋势 | 代表性任务/数据集 |
|------|---------------|-------------------|
| **主动/连续 3D 重建** | 哈希‑grid 神经表示、预测不确定性、主动路径规划、混合 CNN‑Transformer | Replica、MP3D、Indoor‑Simulator |
| **跨模态生成与评估** | Score Distillation Sampling (SDS)、文本‑3D、图‑扩散、跨视图一致性、文本‑图像对齐 | 3DDream、Text‑to‑3D、Diffusion‑based novel‑view synthesis |
| **隐私‑保护视觉分析** | 可学习光学透镜、联邦学习＋MPC、去标识化图像、模态‑不确定性掩码 | CelebA、AVEC、MPIIGaze、MPIIFaceGaze |
| **可解释/鲁棒视觉模型** | 神经概念解释 (WWW)、原型‑部件 (ProtoP‑OD)、梯度‑对齐、平坦最小化、对抗/局部统计正则化 | COCO、ImageNet、ADBench、OOD‑US |
| **视觉‑语言大模型 (LVLM/VLM) 与知识迁移** | 多模态知识适配 (PCA)、视觉‑语言对齐 (DoCo)、大型视觉模型 (BigGait)、知识图谱‑视觉对齐 (AKGVP) | AI2‑THOR、VQA、Open‑World Video、Clip‑based SID |
| **特殊应用场景** | 医疗影像配准、放疗剂量回归、遥感分割、工业缺陷生成、道路/自由空间检测、姿态/行人轨迹预测 | DOTA、DIOR、KITTI‑Road、MP‑3D、JAAD、PIE、MVTec‑AD 等 |

**共性技术**  

1. **Transformer / Hybrid CNN‑Transformer**：BFRFormer、VideoMAC、HyHyenaPixel、CricaVPR、SwitchLight 等均在长程依赖建模或大尺度特征聚合上探索更高效的注意力/卷积组合。  
2. **不确定性/可解释性**：NARUTO、GAC‑FAS、U‑Adapter、WWW、AKGVP 通过显式学习不确定度或概念激活，实现主动决策或提升鲁棒性。  
3. **自监督/对比学习**：OpticalDR、PCDepth、Modality‑Agnostic DSIR、DoCo、MaskFi、Contrastive Fine‑Tuning (COFT‑AD) 等利用跨模态对齐或伪标签加强特征表达。  
4. **多任务/多数据协同**：WHU‑Synthetic、FusionVision、One‑model‑to‑use‑them‑all、RSAM‑Seg、PEM、T3DNet 通过统一数据结构或共享编码器，让同一模型兼顾数个子任务。  
5. **轻量化/边缘部署**：Edge‑Computing Video Analysis、VideoMAC、STLM、T3DNet、PEM 等聚焦参数‑计算量压缩，满足实时/移动端需求。  

---

## 2. 细分主题与代表性工作  

### 2.1 主动 3D 重建与不确定性驱动感知  

| # | 论文 | 核心贡献 | 方法要点 | 关键实验 |
|---|------|----------|----------|----------|
| 1 | **NARUTO**: Neural Active Reconstruction from Uncertain Target Observations | 将 **多分辨率 hash‑grid 神经表示** 与 **不确定性学习** 融合，实现主动采样并高保真表面重建。 | - 采用 hash‑grid 作为映射骨干（快速收敛、捕获高频）<br>- 不确定性模块输出像素级方差，用于 **不确定性聚合** 决策目标点<br>- 基于不确定性进行 **主动路径规划 / 主动射线采样**，并在 SLAM 中加入主动 Ray Sampling | - 在室内模拟器（Replica、MP3D）上超越所有 SOTA 主动重建方法<br>- 完整性、表面细节、收敛速度均有显著提升 |
| 2 | **A Quantitative Evaluation of Score Distillation Sampling Based Text‑to‑3D** | 首次提出 **客观量化指标**（与人类评分交叉验证）评估 SDS 产生的 3D 内容，引出 **Janus、对齐、形状误差** 多维度缺陷。 | - 设计 3 类新指标：几何一致性、文本对齐度、结构完整性<br>- 基于这些指标构建**高效 baseline**（兼顾速度与质量），在所有指标上领先 | - 在公开 Text‑to‑3D 基准上**完整解决** Janus 与对齐问题，提供可复用评估框架 |

**趋势解读**：主动感知正从“被动重建”转向**基于不确定性**的探索式采样；同时，为了推动 Text‑to‑3D 商用，**标准化评价**已成为迫切需求。  

### 2.2 隐私保护与去标识化视觉分析  

| # | 论文 | 核心贡献 | 方法要点 | 关键实验 |
|---|------|----------|----------|----------|
| 3 | **OpticalDR** | **学习型透镜** 在光学层面直接去除身份信息，且保留抑郁相关特征，提供 **不可逆** 隐私保护。 | - 可学习的光学透镜与后端 Depression Recognition (DR) 网络端到端训练<br>- 辅助任务 (表情/姿态) 保持任务相关特征 | - 在 CelebA、AVEC2013/2014 上 AUC≈0.51（对抗人脸识别），MAE/RMSE 与最新 DR 方法持平 |
| 26 | **PrivatEyes** | 首个结合 **联邦学习 (FL)** 与 **安全多方计算 (MPC)** 的 **外观式视线估计** 框架，确保数据所有者隐私即使在“多数恶意服务器”场景下仍安全。 | - 本地模型更新 → 加密聚合（MPC）<br>- 引入 **DualView 攻击** 检测潜在泄漏 | - 在 MPIIGaze、MPIIFaceGaze、GazeCapture、NVGaze 四大数据集上，精度几乎无损，计算开销与非安全基线相当 |
| 30 | **GoalNet**（虽非隐私直接相关，但关注目标点规划） | 通过 **目标区域预测** 限制行人轨迹的不确定性，提升自动驾驶安全性。 | - 先预测 **目标点 (Goal Areas)** 再基于目标点生成轨迹<br>- 同时输出 Bounding Box 以兼容检测/跟踪系统 | - 在 JAAD、PIE 数据集上误差降低 48.7% / 40.8%（相对提升） |

**趋势解读**：从 **模型层面的去标识化**（OpticalDR）到 **系统层面的安全协同**（PrivatEyes），隐私保护正跨越感知、学习、部署全链路。  

### 2.3 跨模态生成、文本‑3D 与多视图一致性  

| # | 论文 | 核心贡献 | 方法要点 | 关键实验 |
|---|------|----------|----------|---------- |
| 7 | **ViewFusion** | **训练‑无关** 的多视图一致性方法，利用已有 **单视图 Diffusion** 通过 **插值去噪** 实现跨视图约束。 | - 自回归生成：生成第 i 视图时条件化已生成的 i‑1 视图<br>- 通过 **Interpolated Denoising** 将已知视图信息注入噪声过程 | - 在多视点合成基准上实现显著的视图一致性提升，无需额外微调 |
| 47 | **Trajectory Consistency Distillation (TCD)** | 为 **Latent Consistency Model** 引入 **轨迹映射** 与 **半线性一致性函数**，提升低步数 (NFE) 时的图像质量，并在高 NFE 时超越教师模型。 | - 通过 **Trajectory Consistency Function** 扩大自一致边界<br>- **Strategic Stochastic Sampling** 控制噪声路径 | - 在多种文本‑2D 合成任务中，以更少采样步数得到更高细节 |
| 61 | **DiffAssemble** | 首个 **图‑扩散** 框架统一 2D 与 3D **拼图/装配** 任务，处理平移+旋转。 | - 将每个拼块视作图节点，噪声加入位置/姿态<br>- 通过 **扩散去噪** 预测整体布局 | - 在 2D 与 3D 拼图基准上刷新 SOTA，运行时 11×快于最优优化方案 |

**趋势解读**： **Diffusion** 正从单模态图片生成迁移到 **结构化组合（拼装、视图）**，并通过 **插值/轨迹一致性** 实现跨视图或跨步骤的全局一致。  

### 2.4 医疗/生物图像的跨模态配准与疾病预测  

| # | 论文 | 核心贡献 | 方法要点 | 关键实验 |
|---|------|----------|----------|----------|
| 11 | **Dose Prediction Driven Radiotherapy Parameters Regression** | 两阶段框架：先 **Transformer + CNN** 预测剂量图，后 **Intra‑RM / Inter‑RM** 捕获器官特定与共享特征直接回归放疗参数。 | - Transformer 捕获全局剂量模式<br>- CNN 捕获局部细节<br>- 两个关系模块（Intra‑RM, Inter‑RM）实现参数映射 | - 在直肠癌数据集上显著提升参数回归准确性 |
| 12 | **Aligning Knowledge Graph with Visual Perception (AKGVP)** | 将 **层次化连续 KG** 与 **视觉‑语言预训练** 对齐，提升 **Object‑Goal Navigation** 的零样本能力。 | - 连续 KG 表示取代离散 one‑hot<br>- 使用 CLIP‑style 视觉‑语言模型对齐 | - AI2‑THOR 环境中实现显著的导航成功率提升 |
| 20 | **Modality‑Agnostic Structural Image Representation Learning** | 通过 **Deep Neighbourhood Self‑similarity (DNS)** 与 **Anatomy‑aware Contrastive Learning** 学得 **跨模态 (CT/MR) 结构特征**，无需配准或标注。 | - DNS 捕获局部自相似度<br>- 对比学习强制跨模态相似 | - 在多相 CT、腹部 MR‑CT、脑 MR‑T1/T2 对齐任务上优于传统统计/局部特征方法 |
| 31 | **RSAM‑Seg** | 对 SAM 进行 **Adapter‑Scale/Feature** 改造，注入 **高频+图像嵌入 Prompt**，实现 **遥感图像分割** 的全自动化。 | - 在 SAM ViT 编码器的多头注意力层插入轻量 Adapter<br>- 融合高频信息以生成 “自生成 prompt” | - 在云检测、建筑、田地、道路四大遥感任务中均显著领先原始 SAM 与 U‑Net |
| 38 | **Leveraging Representations from Intermediate Encoder‑blocks for Synthetic Image Detection** | 使用 CLIP **中层 Transformer 块** 特征并学习 **Forgery‑aware 向量空间**，实现 20 数据集上 **+10.6%** 绝对准确提升。 | - 轻量网络映射每层特征至统一空间<br>- 学习层重要性权重 | - 在 20 种合成图像检测基准上实现 SOTA，训练仅 1 epoch（≈8 min） |
| 45 | **A SAM‑guided Two‑stream Lightweight Model for Anomaly Detection** | 将 SAM 的 **通用定位能力** 融入 **双流轻量网络**，实现 **20 ms** 推理、参数仅 16 M，像素‑AUC = 98.26%。 | - 两流：特征提取流 + 重建流<br>- 共享 mask decoder + 特征聚合模块 | - 在 MVTec‑AD、VisA、DAGM 上媲美或超越 SOTA，兼具轻量化 |

**趋势解读**：在 **医疗/遥感/工业** 场景，**多模态对齐** 与 **大模型微调（SAM、CLIP）** 成为提升 **高精度配准与异常检测** 的核心手段，且 **轻量化** 和 **自监督**（如对比学习）日益重要。  

### 2.5 人脸、姿态、身份相关任务的鲁棒与解释  

| # | 论文 | 核心贡献 | 方法要点 | 关键实验 |
|---|------|----------|----------|----------|
| 4 | **BFRFormer** | **Transformer‑based blind face restoration**，通过 **wavelet discriminator** 与 **aggregated attention** 改进高频细节恢复。 | - Wavelet 判别器抑制块效应<br>- 采用 Spectral Normalization + Balanced Consistency | - 在合成与四个真实数据集上均领先 SOTA |
| 5 | **Gradient Alignment for Cross‑Domain Face Anti‑Spoofing (GAC‑FAS)** | 提出 **平坦最小化** + **梯度对齐** 目标，使模型在跨域 FAS 中既收敛到平坦点，又保持梯度一致性。 | - 对每域求上升
