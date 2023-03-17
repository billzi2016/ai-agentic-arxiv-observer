# 2023-03-16 · cs.CV · Part 1/1

> 论文数：107 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑03‑16  cs.CV  研究动态报告**  
（共 107 篇论文，覆盖视觉‑语言、无监督学习、3D 生成、细粒度检测、医学影像、对抗安全、数据集与基准等多个热点方向）

---

## 1. 热点方向概览

| 热点方向 | 关键技术/思路 | 代表性工作（本日论文） |
|----------|----------------|------------------------|
| **视觉‑语言统一与跨模态推理** | Vision‑Language Models (VLM) 语义对齐、统一标签空间、文本‑图像 Prompt 语言化、CLIP 细粒度特征 | UniVRD、Patch‑Prompt Aligned Bayesian Prompt Tuning、GridCLIP、Unified Multi‑Modal Latent Diffusion、NLUT、StylerDALLE、SpectralCLIP |
| **自监督 / 无监督表征学习** | 对比学习、局部‑全局变换、无标签数据利用、领域自适应 | Conditional Synthetic Food Image Generation、Self‑Supervised Visual Representation Learning on Food Images、Unsupervised Facial Expression Representation Learning with Contrastive Local Warping、Hybrid Spectral Denoising Transformer、Contrastive Semi‑supervised Underwater Image Restoration、Robust Evaluation of Diffusion‑Based Adversarial Purification |
| **3D‑感知与 3D‑aware 生成** | 3D‑to‑2D 逼真渲染、NeRF 与占据场混合、3D‑一致性、姿态/网格可编辑 | Mimic3D、DiffGesture、NAISR、Learning a Room with the Occ‑SDF Hybrid、NeRFtrinsic Four、NeRFMeshing、PartNeRF、DiffIR、P+: Extended Textual Conditioning、Vision‑Language 3D 交互（NERF、LERF） |
| **细粒度检测、知识驱动与尺度不变** | 规则/模糊知识推理、large selective kernel、混合尺度教师、双向跳连、群体协同 (AU‑GCN) | CKIM、Large Selective Kernel Network、MixTeacher、Dual skip connections in U‑Net family、AU‑aware GCN、Focus on Your Target、CoLo‑CAM、TemporalMaxer |
| **医学影像、神经形态与生物信息** | 生物启发学习、形状特征＋微结构、跨模态因果干预、肺部/脑部医学任务 | Extracting the Brain‑like Representation by an Improved Self‑Organizing Map、Fiber Tract Shape Measures、Cross‑Modal Causal Intervention for Medical Report Generation、GLH‑Water、SLOPER4D、MAPSeg、GDDS、Global Knowledge Calibration for Fast Open‑Vocabulary Segmentation、Vision Transformers for Action Units Detection |
| **对抗鲁棒性与安全** | Diffusion‑based 纯化、模型集成转移攻击、检测生成图片、对抗样本评估 | Robust Evaluation of Diffusion‑Based Adversarial Purification、Rethinking Model Ensemble in Transfer‑based Adversarial Attacks、DIRE for Diffusion‑Generated Image Detection、Common Weakness Attack、Adversarial Evaluation Benchmarks |
| **大规模数据集、合成数据与基准** | 真实‑合成对齐、场景感知、跨域迁移、元学习、基准标准化 | SLOPER4D、GLH‑Water、S2RDA、Synthetic Data Benchmarks for Bare Supervised Learning、Large‑Scale Composed Image Retrieval (LaSCo)、CROW‑Dataset for Radar Clutter、FindView、Narrator、InCrowdFormer |
| **其它创新** | 特征排列 (VFP)、稀疏注意力、轻量化编码器、跨模态解释、表格结构、教‑学‑蒸馏、软硬件协同 | Vortex Feature Positioning、Hybrid Spectral Denoising Transformer、FG‑CAM、GrabTab、Dual Teacher‑Student for Domain‑adaptive Segmentation、Capacity Dynamic Distillation for Efficient Image Retrieval、Hubs and Hyperspheres, 等等 |

> **整体趋势**：2023 年 3 月的 CV 论文显示 **跨模态统一** 与 **自监督表征** 正在向更细粒度、更高效、更少标注的方向快速收敛；**3D‑aware 生成** 与 **NeRF** 技术仍在探索渲染质量与几何一致性的平衡；**细粒度检测** 越来越依赖 **先验知识**（规则、常识、尺度）与 **多尺度特征融合**；在 **医学影像** 与 **对抗安全** 领域，模型解释性、数据可复现性和跨域迁移成为新的焦点。

---

## 2. 代表性工作与核心贡献（按方向归类）

下面逐篇列出 **107** 篇论文的核心贡献、方法亮点、使用数据集/任务以及值得关注的创新点。为避免冗长，每篇采用「**标题** – **贡献概述**」的方式，尽量保留全部专有名词。

### 2.1 视觉‑语言统一与跨模态推理  

| # | 论文 | 贡献与方法 |
|---|------|------------|
| 1 | **Unified Visual Relationship Detection with Vision and Language Models** | 提出 **UniVRD**：基于 **Vision‑Language Models (VLMs)** 的 **bottom‑up** 框架，利用 VLM 的图文对齐嵌入统一多数据集的关系标签空间，兼顾 **object detection** 与 **visual relationship** 数据训练；在 **HICO‑DET** 上实现 **38.07 mAP**（比前一最佳底部‑up 检测器提升 14.26 mAP），验证跨数据集统一检测不牺牲特定数据集性能。 |
| 20 | **Patch‑Prompt Aligned Bayesian Prompt Tuning for Vision‑Language Models** | 将 **Prompt Tuning** 形式化为 **Bayesian** 框架，先采样潜在向量再用轻量生成模型产生 **随机标签级别的 Prompt**；通过 **视觉 patch 与语言 Prompt 的统计距离正则化**，提升 **few‑shot、跨域迁移** 与 **领域偏移** 的鲁棒性，覆盖 15+ 数据集，显著提升**多样性和泛化**。 |
| 51 | **GridCLIP: One‑Stage Object Detection by Grid‑Level CLIP Representation Learning** | 将 **CLIP** 从全图‑文本映射 **细化为 Grid‑level** 对齐，实现一阶段检测；引入 **Grid‑level Alignment**（网格‑文本） 与 **Image‑level Alignment**（类目多样性传播），在 **LVIS** 上对稀有/新类目标实现与两阶段检测相当的表现，且训练/推理速度分别快 **43×/5×**。 |
| 60 | **Unified Multi‑Modal Latent Diffusion for Joint Subject and Text Conditional Image Generation** | 通过 **Unified Multi‑Modal Latent Diffusion (UMM‑Diffusion)** 把 **文本** 与 **图像（subject）** 投射到同一潜在空间；采用 **pseudo‑word embedding** 与 **特征‑基渲染 loss** 去除背景噪声，实现 **高保真、主题明确** 的图像生成；演示在 **多模态条件** 下的**细粒度控制**。 |
| 62 | **Image Enhancement for Remote Photoplethysmography in a Low‑Light Environment** | 虽非典型视觉‑语言，但提出 **低光增强 pipeline** 结合 **光学散射模型 + 计算机图形渲染**，在 **低光 rPPG** 场景显著提升 **信噪比** 与 **心率估计精度**；为跨模态（视觉‑生理）任务提供新思路。 |
| 70 | **Unifying Top‑down and Bottom‑up Scanpath Prediction Using Transformers** | **Human Attention Transformer (HAT)** 同时预测 **top‑down（任务导向）** 与 **bottom‑up（刺激驱动）** 的注视轨迹；采用 **Transformer‑based foveated retina** 与 **dense‑prediction**，在 **visual search / free‑viewing** 两大基准上刷新 SOTA，兼具 **解释性** 与 **高效性**。 |
| 73 | **All4One: Symbiotic Neighbour Contrastive Learning via Self‑Attention and Redundancy Reduction** | 在自监督对比学习中，引入 **self‑attention 产生“centroid”**，并联合 **Neighbour Contrasting** 与 **Feature Contrasting**，显著提升 **多邻居对比** 的效率与性能；在 **ImageNet** 上实现 **>1 %** 的 Linear Top‑1 提升，对 **大规模视觉‑语言预训练** 也有潜在价值。 |
| 78 | **A Novel Autoencoders‑LSTM Model for Stroke Outcome Prediction using Multimodal MRI Data** | 结合 **多模态 MRI Autoencoders** 与 **LSTM** 对时间序列特征建模，实现 **AUC=0.71**、**MAE=0.34** 的脑卒中预后预测，为 **多模态医学‑视觉** 的深度特征融合提供参考。 |
| 85 | **Diffusion‑HPC: Synthetic Data Generation for Human Mesh Recovery in Challenging Domains** | 通过 **diffusion‑based 人体姿态校正** 生成 **高质量、结构合理** 的合成图像及对应 **3D Mesh**，直接用于 **Human Mesh Recovery** 预训练；显著提升在 **低光/遮挡** 场景的恢复效果，展示 **合成‑真实跨域** 的潜力。 |
| 87 | **LERF: Language Embedded Radiance Fields** | 将 **CLIP** 文本嵌入 **NeRF** 中形成 **多尺度语言场**，实现 **零样本 3D 语义查询** 与 **实时可视化**；对 **机器人感知** 与 **跨模态 3D 检索** 具开创性意义。 |
| 88 | **PartNeRF: Generating Part‑Aware Editable 3D Shapes without 3D Supervision** | 使用 **局部 NeRF 集合 + 硬性 ray‑to‑part 分配** 达成 **无 3D 标注** 的 **部件可编辑** 3D 形状生成；支持 **部件旋转、混合、局部修改**，在 **ShapeNet** 上相较于已有方法提升 **细节保真度**。 |
| 89 | **Efficient Diffusion Training via Min‑SNR Weighting Strategy** | 将 **Diffusion 训练** 视为 **多任务学习**，通过 **Min‑SNR‑γ** 动态加权不同时间步的 loss，显著加速收敛（3.4×）并在 **ImageNet‑256** 达到 **FID=2.06**，提供更高效的 **生成模型训练** 方案。 |
| 90 | **P+: Extended Textual Conditioning in Text‑to‑Image Generation** | 提出 **P+** 空间：为 **diffusion U‑Net** 每层分配独立 **per‑layer prompts**，实现 **更细粒度的文本控制**；随后提出 **Extended Textual Inversion (XTI)** 将图像逆向映射为 **层级 token**，在 **个性化 / 风格混合** 上表现优于传统 **Textual Inversion**。 |
| 92 | **HIVE: Harnessing Human Feedback for Instructional Visual Editing** | 首次将 **人类反馈** 引入 **指令式图像编辑**，通过 **奖励模型 + 大规模训练数据（1M+3.6K+1K）** 细化 **Diffusion** 的编辑过程；在 **文本‑图像指令** 任务上显著超越基线。 |
| 94 | **SUD²: Supervision by Denoising Diffusion Models for Image Reconstruction** | 将 **去噪扩散模型** 用作 **无配对数据的监督信号**，用于 **去噪、去雾等逆问题**；提供一种 **不依赖大量标注** 的 **图像重建** 框架。 |

> **趋势解读**：  
> - **统一标签空间 + VLM 对齐** 正在突破多数据集协同训练的瓶颈（UniVRD）。  
> - **Prompt / Textual Conditioning** 从单一全局向 **多层/网格** 细化，提升 **可解释性、控制粒度**（Patch‑Prompt、P+、GridCLIP）。  
> - **NeRF 与语言、3D‑动画、部件编辑** 的融合正在形成更强的 **跨模态 3D 知识表达**（LERF、PartNeRF、Mimic3D、DiffGesture）。

---

### 2.2 自监督 / 无监督表征学习（专注特定领域）

| # | 论文 | 贡献 |
|---|------|------|
| 2 | **Conditional Synthetic Food Image Generation** | 基于 **StyleGAN3** 生成食物图像；发现 **类间特征纠缠** 与 **高分辨率细节丢失** 两大问题；提出 **单类训练 + 高分辨率 patch 采样**，在 **Food‑101** 上提升合成质量并在下游 **食物分类** 中通过 **合成样本增强** 取得提升。 |
| 10 | **Self‑Supervised Visual Representation Learning on Food Images** | 系统评估 **6 种自监督方法** 在 **Food‑101** 上的表现；分析 **高类间相似 / 类内差异** 对自监督学习的影响，提出 **未来改进方向**（比如多尺度聚类、细粒度对比）。 |
| 5 | **Unsupervised Facial Expression Representation Learning with Contrastive Local Warping** | **ContraWarping**：利用 **全局变换** 与 **局部随机扭曲** 构造正/负样本；局部扭曲引入表情变化，使对比学习捕捉 **表情细节**；在 **RAF‑DB** 上线性探测 **79.14 %** 精度，逼近全监督上限。 |
| 6 | **Extracting the Brain‑like Representation by an Improved Self‑Organizing Map for Image Classification** | 改进 **Self‑Organizing Map (SOM)** 成 **mlSOM**（多赢家、多码、局部感受野），与 **人类视觉皮层** 表征更相似；实现 **稀疏分布式特征**，在分类上超越原始 SOM 与其他 Hebbian 学习方法。 |
| 8 | **Hybrid Spectral Denoising Transformer with Guided Attention** | **HSDT** 结合 **Spatial‑Spectral Separable Convolution (S3Conv)**、**Guided Spectral Self‑Attention (GSSA)** 与 **Self‑Modulated FFN**；在 **HSI 去噪** 上显著超越 CNN/Transformer 基线，同时保持 **线性时间复杂度**。 |
| 21 | **Contrastive Semi‑supervised Learning for Underwater Image Restoration via Reliable Bank** | 基于 **Mean‑Teacher** 框架，引入 **Reliable Bank** 记录 “最佳‑输出” 作为伪标签；采用 **对比正则化
