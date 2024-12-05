# 2024-12-03 · cs.CV · Part 1/1

> 论文数：108 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑12‑03 计算机视觉（cs.CV）每日研究动态报告**  
（共 108 篇论文，全文基于摘要撰写，未出现的内容绝不推测）

---

## 一、热点方向概览

| 序号 | 主题 | 关键技术 / 代表模型 | 研究动机 |
|------|------|--------------------|----------|
| 1 | **3D 视觉‑查询/稀疏化 & 重建** | Gradually Pruning Queries (GPQ)、Gaussian Object Carver (GOC)、SparseLGS、GSOT3D、GSGTrack、RelayGS、PROT3D、GSGTrack、LayoutVLM、GSGTrack、Dual‑Exposure Stereo、3D Gaussian Splatting 系列 | ① 3D 检测/追踪模型中查询冗余导致计算/显存浪费；② 需要可编辑、稀疏、低视角输入的三维重建与分割；③ 实时 6‑DoF 物体姿态跟踪对硬件友好。 |
| 2 | **多模态大语言模型（MLLM）在专业领域的落地** | WSI‑LLaVA、Agri‑LLaVA、Personalized MLLMs 调研、CC‑OCR、Multimodal Remote‑Sensing Scene Classification、WSI‑Bench、VLM‑RAG、AV‑Odyssey Bench、Remote‑Sensing Copy‑Move QA、MERGE、VC‑RAG | 将文本‑图像对齐能力迁移到病理切片、农业病虫、文档 OCR、遥感时序等专业场景，评估模型的细粒度理解与鲁棒性。 |
| 3 | **Diffusion / 文本‑图像生成的可控性与编辑** | AccDiffusion v2、Generative Photography、ShadowHack、MetaShadow、NASA、Supercharged One‑step Diffusion (NASA)、Controlling Cross‑Attention Heads、CAD‑Erase/Amplify、Sharp‑It、GenMix、ShapeWords、HunyuanVideo | ① 解决高分辨率推理时的重复、局部失真；② 实现相机内参、光照、阴影等真实‑物理控制；③ 兼顾高效与细粒度编辑（如影子去除、局部风格、形状约束）。 |
| 4 | **自监督学习（SSL）与特征解耦** | CLERF、Direct Coloring、Rethinking SSL with PID、MAGMA、LoRA Recycle、LoRA‑Recycle、Partial Information Decomposition、Mag‑MAE、LoRA‑Recycle | ① 用对比学习提升头部姿态估计；② 探索特征‑上色、贝叶斯先验以避免维度崩塌；③ 将信息分解理论引入 SSL，提出 **Joint Mutual Information**；④ 通过层级正则化提升 MAE 表达。 |
| 5 | **拓扑感知/低对比学习的分割** | Spatial‑Aware Persistent Feature Matching (SATLoss)、Low‑Contrast‑Enhanced Contrastive Learning (LoCo)、Topology‑Preserving Segmentation、Pixel‑wise Channel Isolation Mixing (PCIM) | 在血管、内镜、医学切片等细丝结构分割中加入拓扑、低对比或像素解释机制，提高结构完整性与可解释性。 |
| 6 | **视频理解 & 跨模态推理** | Progress‑Aware Video Frame Captioning (ProgressCaptioner)、VideoICL、VideoGen‑of‑Thought (VGoT)、Motion Prompting、EgoCast、VISCO、TCDSG、VideoICL、VGoT、VideoGen‑of‑Thought、UT‑Vision‑LLM 等 | ① 细粒度帧级描述（ProgressCaptioner）+ 时间进度捕捉；② 通过相似度检索实现 OOD 视频 In‑Context Learning（VideoICL）；③ 通过动作轨迹、跨镜头一致性实现多‑shot 视频生成。 |
| 7 | **轻量化 / 边缘部署** | UniForm (Reuse Attention)、CubeFormer、UniForm‑l、Cascaded Multi‑Scale Attention (CMSA)、Cant‑Slow‑Me‑Down (硬件自适应检测器)、PC‑IM、LoRA‑Recycle、R2Flow、Fast LiDAR Data Generation、Savable LoRA、RNN‑Sparse、R2Flow、Accelerated LiDAR 生成、Meta‑Shadow、Low‑Contrast‑Enhanced Learning、UniForm、UniForm‑l、UniForm‑Attention、UniForm‑optim、UniForm‑l | 通过新型注意力、稀疏查询、模型剪枝、蒸馏或物理先验等手段，显著降低 FLOPs、显存和推理时延，满足移动/边缘设备需求。 |
| 8 | **可解释性、对抗鲁棒与安全** | Adversarial Masked Gradient (GPQ)‑类鲁棒检测、Gradient‑based Latency Attack 防御、Adversarial Self‑Evolution Training (SSEAT)、M‑IFGSM (3D Gaussian Splatting 对抗)、BATCLIP、ShadowHack、CAD‑Erase/Amplify、Active‑Negative Loss、Active‑Negative Loss (ANL) | 探索对抗噪声、计算瓶颈攻击、模型解释（Cross‑Attention Head 匹配）以及自适应防御的整体框架。 |
| 9 | **Tokenizers 与离散表征** | Variational Tokenizer (VAT)、Scaling Image Tokenizers (GSQ、IBQ)、Grouped Spherical Quantization、Index Backpropagation Quantization、VQ‑GAN‑like 大规模 codebook、Variational 3D Tokenizer | 为高效 3D / 2D 生成建模提供超压缩、层次化离散表示，实现 2000×压缩、250×压缩等极限。 |
| 10| **其他新颖方向** | ① **医‑影像**：Anatomically‑Grounded Fact‑Checking of Chest X‑ray Reports、HumanRig (自动装配)；② **生物‑计数**：Vision Transformers for Weakly‑Supervised Microorganism Enumeration；③ **行人轨迹**：GPCC、Resonance；④ **金融/文档**：CC‑OCR、OCR‑Hinders‑RAG、PatchFinder、Active Learning for Retrieval‑Based Image Retrieval；⑤ **机器人/仿真**：SurgiSim、MedTet、Prithvi‑EO‑2.0（EO‑Foundation）等。 |

> **总体趋势**：  
> 1. **一次性训练 → 轻量化、可剪枝、硬件自适应**（GPQ, UniForm, CubeFormer, R2Flow）。  
> 2. **通用大模型 → 专业领域多模态微调**（WSI‑LLaVA、Agri‑LLaVA、MERGE、Remote‑Sensing ST‑VLM）。  
> 3. **生成模型从“生成”向“编辑/控制”迁移**（AccDiffusion v2、Generative Photography、NASA、ShadowHack、MetaShadow）。  
> 4. **对抗/安全与解释性同步提升**（M‑IFGSM、CAD‑Erase/Amplify、Cross‑Attention Head Attribution）。  
> 5. **大尺度离散化、变分 Tokenizer 成为 3D/4D 生成新基石**（VAT、GSQ、IBQ）。  

---

## 二、代表性工作详解（按方向归类）

### 1️⃣ 3D 视觉‑查询稀疏化 & 重建

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **Redundant Queries in DETR‑Based 3D Detection Methods: Unnecessary and Prunable** | 揭示 DETR‑类 3D 检测器中查询数量远大于实际目标数，导致算力浪费；提出 **Gradually Pruning Queries (GPQ)**，仅依据分类分数递增剪枝，无额外参数。 | 完全兼容任意已有 3D 检测 checkpoint；可在 fine‑tune 阶段生成多种查询数模型。 | 在多种前沿 3D 检测器上验证，桌面 GPU 推理加速 1.35×，边缘设备 FLOPs 降 67.86%，推理时延降 65.16%。 |
| **Gaussian Object Carver (GOC)** | 首次将 **3D Gaussian Splatting** 与单目几何先验、 多视几何正则相结合，实现 **对象级可编辑、可组合** 的 3D 场景重建。 | 零‑shot **Object Surface Completion (OSC)** 通过 3D 先验填补遮挡区域；整体框架高效、可伸缩。 | 在多种数据集上提升重建效率与几何保真，面向数字孪生、AR/VR、交互仿真。 |
| **SparseLGS** | 解决 **稀疏视角 + 无姿态** 输入下的 3D 语义场构建，结合学习型密集立体模型和三阶段区域匹配。 | 只提取低维 CLIP 特征并建双射，显著降低学习/存储成本；加入 **重建 loss** 提升几何一致性。 | 使用 3‑4 张稀疏视图可得到与密集输入 SOTA 相当的语义场，推理速度提升 5×。 |
| **GSOT3D** | 构建规模最大的 **通用 3D 单目标跟踪** 基准（620 序列、123K 帧、54 类），提供点云、RGB、深度三模态。 | 评估 8 种点云跟踪模型，发现现有方法在通用场景严重退化；提出 **PROT3D**（渐进时空网络）显著领先。 | Benchmark 将推动 3D SOT 在实景自动驾驶、机器人等方向的研究。 |
| **GSGTrack** | 在 **单目 RGB** 视频中实现 6DoF 目标姿态跟踪，使用 **3D Gaussian Splatting** + **图结构几何优化**，并引入 **object silhouette loss** 缓解像素 loss 对姿态噪声的敏感。 | **Geometry‑consistent image pair selection** 过滤低置信度对，提高稳健性。 | 在 OnePose / HO3D 数据集上实现同类最优的姿态跟踪与对象重建。 |
| **RelayGS** | 针对大幅动态场景（如篮球比赛）提出 **Relay Gaussians**：在 3DGS 基础上分段复制前景 Gaussians 并通过伪视图优化，实现 4D 动态重建。 | 通过 **mask‑guided前景分离** + **段式 Relay Gaussians** 将大幅运动拆解为局部子轨迹，显著提升 PSNR（+1 dB）与完整性。 | 在两套动态场景数据集上大幅超越现有方法，重建真实篮球比赛。 |
| **LayoutVLM** | 通过 **Vision‑Language Model** 为 3D 布局提供语义指导，使用 **可微分布局表示** 与 VLM 交叉生成、约束，确保物体放置物理可行。 | **双向解码** 与 **规则‑指导弱监督** 让布局更符合语言指令。 | 在 ScanRefer 等基准上显著提升 mIoU（+5.1%），可通过微调进一步强化。 |
| **Dual‑Exposure Stereo** | 提出动态 **双曝光** 控制以扩展相机动态范围，结合 **motion‑aware 双曝光网络** 估计深度。 | 自动调节曝光差异、融合宽范围信息，同步构建机器人视觉系统。 | 在自建机器人视觉数据集上超越其它曝光控制方法。 |
| **Fast LiDAR Data Generation with Rectified Flows** (R2Flow) | 用 **Rectified Flow** 取代多步扩散，实现 LiDAR 生成 **极少采样步**（一次前向）且保持高质量。 | 采用 Transformer 处理 LiDAR 范围‑反射率图像表示；在 KITTI‑360 上证明效率‑质量“双赢”。 |
| **UniForm / Reuse Attention** | 通过 **Reuse Attention** 合并多头注意力矩阵，显著降低显存与计算，保持或提升 ImageNet‑1K Top‑1（76.7%）与边缘设备实时推理（Jetson AGX Orin 21.8 ms）。 | 与 Linear、Flash Attention 对比，提供 5× 加速。 | 大规模视觉 Transformer（UniForm‑l）实现前沿准确率，同时适配 GPU 与 Edge。 |
| **CubeFormer** | 为轻量化超分辨率引入 **Cube Attention**（2D → 3D 信息交互），配合 **block‑grid 采样** 构建 **Intra‑CTB / Inter‑CTB**。 | **信息全局‑局部** 双向建模，提升特征多样性，显著提升 SR 性能。 | 在常用 SR 基准上创下 SOTA，代码即将公开。 |

> **共性**：多数工作聚焦 **查询/特征稀疏化**、**可编辑/可组合的 3D 表示** 以及 **多模态/多视角融合**，并通过 **无额外参数/轻量化** 的方式实现 **显著的算力/内存节省** 与 **场景可编辑性**。

---

### 2️⃣ 多模态大语言模型（MLLM）在专业领域的落地

| 论文 | 目标任务 | 创新点 | 关键实验 |
|------|----------|--------|----------|
| **WSI‑LLaVA** | 全景切片（WSI）理解、VQA、诊断报告 | 1) **WSI‑Bench**：180k VQA 对，30 类癌症；2) 三阶段 **WSI‑text 对齐 → 特征空间对齐 → 指令微调**；3) 新评价指标 **WSI‑Precision / WSI‑Relevance**。 | 在所有能力维度显著优于现有模型，尤其形态学分析提升，验证形态特征与诊断准确性的强关联。 |
| **Personalized Multimodal Large Language Models: A Survey** | MLLM 个性化方法综述 | 提出 **直观 Taxonomy** 对 **个人化体系结构、训练方式、任务** 进行归类；系统化列出 **评估指标、数据集、挑战**。 | 为后续研究提供完整路线图，帮助科研者快速定位技术空白。 |
| **Agri‑LLaVA** | 农业害虫/病害对话助理 | 首个农业指令‑遵循数据集（400k 条，221 类虫病），并使用 **knowledge‑infused** 训练方式；推出 **OmniBench‑Agri** 评估基准。 | 在农业多模态对话和视觉理解上显著领先，代码、数据均已开源。 |
| **CC‑OCR** | 大规模 OCR 能力评估 | 4 大 OCR 任务（多场景读取、多语言、文档解析、关键信息抽取），39 个子集、7 058 张全标注图像，真实场景占 41%。 | 评测 9 款 LMM，揭示 **文本定位、方向、多样性** 的强
