# 2023-12-15 · cs.CV · Part 1/1

> 论文数：89 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑12‑15 cs.CV 每日研究动态报告**  
（共 89 篇论文，全文基于摘要，未进行任何推断或捏造）

---

## 一、当日热点主题概览

| 主题 | 核心趋势 | 代表性工作 |
|------|----------|-----------|
| **视觉–语言/多模态 foundation 模型** | CLIP、SAM、LLM 等大模型被用于工业缺陷、跨域适配、文本‑视频检索、医药影像等多场景；**Prompt / Knowledge Distillation** 成为桥接视觉与语言的关键手段。 | TAB (1)、Prompt‑based Distribution Alignment (15)、WAVER (6)、CLOUDS (42)、Osprey (57) |
| **鲁棒与持续防御** | 对抗攻击的 **持续学习**、**延迟攻击**、**激光非接触攻击** 以及 **目标导向 3D 对抗样本** 正在从一次性防御向 **在线、可适应、少样本** 方向演进。 | Continual Adversarial Defense (2)、SlowTrack (9)、Embodied Laser Attack (16)、TT3D (17) |
| **测试时适配（Test‑Time Adaptation / Domain Adaptation）** | 通过 **BN 统计、EMA、元学习** 以及 **Prompt** 进行跨域/实时适配，强调 **无后训练、零/少样本** 需求。 | Unraveling Batch Normalization (3)、Test‑Time Domain Adaptation by Learning Domain‑Aware BN (75)、Prompt‑based Distribution Alignment (15) |
| **生成式模型在图像/视频/3D 重建** | Diffusion、GAN、NeRF 与 **快速采样**、**多尺度**、**稀疏潜空间** 结合，提高质量并显著降低计算成本。 | Image Deblurring using GAN (4)、Fast Sampling generative model for Ultrasound (7)、Fast Sampling via shortcut (8)、Faster Diffusion (24)、SLS4D (38)、SlimmeRF (58) |
| **运动/轨迹/关键点预测** | 通过 **anchor 演化、图网络、混合视觉‑语言** 提升多模态运动预测与轨迹估计的精度和鲁棒性。 | EDA (5)、DriveTrack (10)、Hierarchical Graph Pattern Understanding (11)、nuScenes Knowledge Graph (32) |
| **细粒度/弱监督/少样本学习** | **少标签/弱标注**、**自监督**、**混合 MLP / Prompt** 成为提升跨域少样本分类与分割的利器。 | Improving Cross‑domain Few‑shot Classification (21)、Density‑aware Core‑set (22)、CLAF (23)、Gradient‑based Parameter Selection (73) |
| **视觉分割 & 检测的结构化改进** | 引入 **语义注意、动态特征采样、跨模态提示** 等模块改进检测、分割、关键点定位的精度与效率。 | Semantic‑Aware RoI Align (25)、AEGIS‑Net (14)、MobileSAMv2 (19)、Semantic‑Aware Transformation‑Invariant RoI Align (25) |
| **特定任务（医学、工业、体育等）** | 各类任务均出现 **专用大模型、结构化先验、跨域配对数据** 的创新方式。 | TIFace (12)（人脸渲染），WeatherProof (13)（恶劣天气分割），Plasticine3D (65)（3D 非刚性编辑），etc. |

> **总体趋势**：视觉社区正快速向 **大模型+多模态**、**在线适配**、**高效生成** 迁移，且对 **安全性/可解释性** 的关注同步上升。

---

## 二、主题细分与论文逐篇概述

> 为保证信息密度与可读性，以下按照主题划分，每篇论文均给出 **核心贡献 / 方法亮点 / 适用任务 / 实验数据集 / 关键结果**（若摘要未涉及某项则省略）。

---

### 1️⃣ 视觉‑语言 / Foundation Model 与 Prompt/Distillation

| 编号 | 题目 | 关键贡献 |
|------|------|----------|
| **[1] TAB** | **Text‑Align Anomaly Backbone** | 将 **CLIP** 的视觉‑语言对齐空间用于工业异常检测。训练出领域专用 backbone，**在 MVTec‑AD、BTAD、KSDD2 上提升异常定位**，且在 **few‑shot** 场景显著提升已有方法。 |
| **[6] WAVER** | **Writing‑style Agnostic Text‑Video Retrieval** | 通过 **跨域知识蒸馏** 把预训练 Vision‑Language Model 的开放词汇能力迁移到学生模型，解决 **写作风格差异**，在 4 大基准上达到 SOTA。 |
| **[15] Prompt‑based Distribution Alignment (PDA)** | 将 **大规模 VLM**（如 CLIP）用于 **无监督域适配**，提出 **双分支 Prompt‑tuning**（基线+对齐），并利用 **Feature‑Bank + Image‑guided Feature Tuning** 消除源‑目标分布差距。 |
| **[42] CLOUDS** | **CoLlaborative FOUndation models for Domain Generalized Segmentation** | 组合 **CLIP backbone、生成模型、SAM** 三类 FM，实现跨域 (合成→真实、不同天气) 语义分割，miou 提升 5.6%~6.7%。 |
| **[57] Osprey** | **Pixel Understanding with Visual Instruction Tuning** | 首个 **mask‑text instruction** 训练集 (724K) + **CLIP‑style视觉编码器**，实现像素级指令理解；可与 **SAM** 无缝结合，开启细粒度 VLM 应用。 |
| **[61] Lever LM** | **配置大规模 LVLM 的 In‑Context Demonstrations** | 训练 67M 参数的 **Lever‑LM** 捕获有效 **ICD 序列模式**，自动为 LVLM（9B）生成高质量演示，提高 VQA/图像描述的 ICL 性能。 |
| **[63] Privacy‑Aware DocVQA** | 首次探讨 **文档 VQA 隐私**，构建 **发票问答** 数据集并使用 **联邦学习 + 差分隐私** 进行演示；分析记忆泄露攻击并提供防护基线。 |
| **[64] Enlighten‑Your‑Voice** | **多模态低光增强**：引入 **语音/文本交互** + **双协同注意力** 与 **语义特征融合**，实现 **zero‑shot** 低光增强，展示跨模态交互的潜力。 |

---

### 2️⃣ 对抗鲁棒性 & 持续防御

| 编号 | 题目 | 关键贡献 |
|------|------|----------|
| **[2] Continual Adversarial Defense (CAD)** | 首次提出 **持续防御框架**：在线收集对抗样本、遵循 **四大原则**（连续适应、few‑shot、内存高效、干净/对抗准确度均衡），融合 **continual learning、few‑shot、ensemble**，在 **多阶段攻击** 上显著超越基线。 |
| **[9] SlowTrack** | **相机感知延迟攻击**：两阶段攻击 + 三种新 loss，针对 **完整感知流水线**，在 **Baidu Apollo** 与 **LGSVL** 上实现 **≈95%** 的车辆碰撞率，显著高于传统仅攻击检测的 30%。 |
| **[16] Embodied Laser Attack (ELA)** | 利用 **感知‑决策‑控制** 框架，对 **非接触激光攻击** 进行 **局部视角变换网络** 与 **强化学习决策**，实现动态交通场景下的鲁棒激光攻击。 |
| **[17] TT3D** | **Transferable Targeted 3D Adversarial Attack**：在 **NeRF 网格 + MLP** 空间双重优化，实现 **跨模型、跨渲染、跨任务** 的目标导向 3D 对抗样本，且可 3D 打印实物验证。 |
| **[55] LogoStyleFool** | **Logo 样式迁移攻击**：通过 **区域 Logo** 加样式迁移，结合 **RL + 优化**，在 **视频识别** 场景保持自然感并对抗 **Patch‑based 防御**。 |
| **[72] Query‑Based Attack Trade‑off** | 提出 **低置信度激活防御**（仅在低置信度时开启随机噪声/变换），在不改变模型结构的前提下，实现 **鲁棒性 与 准确度** 的更佳平衡。 |

---

### 3️⃣ 测试时适配（Test‑Time Adaptation） & 域自适应

| 编号 | 题目 | 方法亮点 |
|------|------|----------|
| **[3] Unraveling Batch Normalization** | 发现 **小批次类多样性不足** 导致目标统计误差，提出 **Test‑time EMA (TEMA)** 跨批次累计统计，配合 **层级校正**，无需额外训练/调参，即可在多种 batchsize 下实现 SOTA。 |
| **[75] Test‑Time Domain Adaptation via BN** | 仅调节 **BN 仿射参数**（保持源统计），并加入 **self‑supervised auxiliary branch** + **元学习双层优化**，在 5 大 WILDS 数据集上显著提升。 |
| **[15] PDA** （同上） | 通过 **Prompt‑tuning** 与 **Feature‑Bank 对齐** 实现 **无监督** 域适配，兼容少样本场景。 |
| **[21] MLP for Cross‑Domain Few‑Shot** | 利用 **MLP** 在 10 种基线 + 12 数据集上提升 **跨域少样本分类**，显示 MLP 的强泛化潜力。 |
| **[73] Gradient‑based Parameter Selection (GPS)** | **梯度指引的参数选择**：只调 0.36% 参数即可在 24 项分类、医学分割任务上超过全局微调，降低存储/调参成本。 |

---

### 4️⃣ 生成式模型（GAN / Diffusion / NeRF）在图像/视频/3D 重建中的加速与质量提升

| 编号 | 题目 | 主要技术 |
|------|------|----------|
| **[4] Image Deblurring using GAN** | 基于 **GoPro** 数据，搭建 **GAN**（生成器直接去模糊），实现 **PSNR 29.3、SSIM 0.72**，验证 GAN 在复杂 motion‑blur 场景的优势。 |
| **[7] Fast Sampling for Ultrasound Reconstruction** | 将 **扩散模型** 与 **数据一致性** 融合，提出 **单平面波 + 快速采样**，在体内数据上优于 **75‑plane‑wave DAS**。 |
| **[8] Single PW shortcut to PW compounding** | 通过 **从单平面波直接跳到复合轨迹**（省去噪声初始化），将 **采样步数降低 60%**，保持同等质量。 |
| **[24] Faster Diffusion** | 观察 **UNet 编码器特征变化小**，在相邻 timestep 复用编码器特征并并行解码，提升 **Stable Diffusion 41%、DeepFloyd‑IF 24%、DiT 34%** 推理速度。 |
| **[38] SLS4D** | 构建 **稀疏潜在空间 + 时间 slot MLP**，仅用 **6% 参数** 达到最新 4D 新视点合成 SOTA。 |
| **[58] SlimmeRF** | **Tensor Rank Incrementation (TRaIn)** 实现 **模型可随时收缩/膨胀**，在稀疏视图下甚至瘦身后精度提升；支持低‑/高‑资源设备同一模型。 |
| **[59] Point Transformer V3** | 通过 **KNN→序列化邻域映射** 的简化，实现 **3×速度、10×内存** 优化，保持或提升精度，在 20+ downstream 任务上刷新记录。 |
| **[71] MVHuman** | 直接在 **预训练 Stable Diffusion** 上进行 **多视角采样**（无需微调），生成一致的 3D 人体 radiance fields，后接几何精化。 |
| **[88] FastSR‑NeRF** | 将 **Super‑Resolution** 与 **NeRF** 简单拼接，配合 **随机 Patch 采样**，在 **Apple M1 Pro** 上实现 12.8× 推理加速，训练速度提升 23×。 |
| **[52] LAENeRF** | 利用 **体素网格 + 可学习映射 + 风格损失** 实现 **局部编辑**（光照、颜色、风格），保持低显存且交互式。 |
| **[41] RANRAC** | 将 **RANSAC‑类随机射线共识** 应用于 **NeRF / Light‑field**，自动剔除有噪姿态 / occlusion 数据，提升新视角合成鲁棒性。 |
| **[57] Osprey**（同上） | 将 **像素级 mask‑text 指令** 注入 **LLaMA‑style LLM**，实现细粒度视觉指令遵循。 |
| **[66] NM‑FlowGAN** | **Normalizing Flow + GAN** 双模态噪声建模，使用 **相机/ISO 参数** 进行无配对噪声合成，显著提升后验去噪网络的性能。 |
| **[67] FoI** | 在 **InstructPix2Pix** 的 cross‑attention 中自动抽取 **ROI mask**，并通过 **cross‑attention modulation + mask‑guided disentangled sampling** 实现多指令编辑，避免不相关区域的改动。 |
| **[69] SkySense** | 21.5M 时间序列的 **多模态遥感**（光学+SAR）大模型，采用 **多粒度对比学习 + 地理上下文原型学习**，在 16 数据集 7 任务上全线领先。 |
| **[70] From‑Ground‑To‑Objects** | 引入 **Ground‑contact prior** 对移动目标的自监督深度估计进行 **粗‑细两阶段** 优化，显著提升 Cityscapes / KITTI 上动态物体的深度预测。 |
| **[74] Survey** | 综述 **生成式 vs 判别式视觉 foundation model** 的发展脉络，强调 **统一框架**（生成供判别、判别提升生成）为未来研究重点。 |

---

### 5️⃣ 运动预测、轨迹 & 关键点追踪

| 编号 | 题目 | 任务 & 数据集 |
|------|------|---------------|
| **[5] EDA** | **Evolving and Distinct Anchors**：基于 mixture‑model 重新定义正/负锚点，锚点随场景演化，显著下降 **Miss Rate 13.5%**，在 **Waymo Open Motion** 上达到 SOTA。 |
| **[10] DriveTrack** | 新建 **1 B 点轨** (24 h 视频) 自动标注框架，提升真实场景关键点跟踪 **+7%**，并分析视觉属性对追踪的影响。 |
| **[11] HGPU** | **Hierarchical Graph Pattern Understanding** 用 **图神经网络** 融合 **光流 + 高阶邻域**，实现 zero‑shot 视频分割在 4 大基准上 SOTA。 |
| **[32] nuScenes Knowledge Graph** | 将 **交通场景实体/道路拓扑** 构造成 **知识图**，提供 PyG 接口，促进 **轨迹预测** 中的多源语义信息融合。 |
| **[30] Ins‑HOI
