# 2025-10-01 · cs.CV · Part 1/1

> 论文数：94 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑10‑01 **Computer Vision (cs.CV)** 研究动态报告  
**总览**：本日共收录 94 篇论文，涵盖 **扩散模型与潜空间改进、视觉‑语言/多模态大模型、医学影像专用任务、目标检测与异常检测、轨迹预测与机器人导航、交互式分割与放疗、GUI 自动化长程记忆、评估基准与数据集建设、结构化概念推理、训练效率与新学习范式、以及若干前沿技术**。以下按主题组织，先给出热点概览，再对每篇论文的核心贡献、方法要点、实验设定与结果作细致梳理，力求信息密度高、结构清晰，兼具科普性。

---

## Ⅰ. 热点方向概览  

| 方向 | 关键技术/模型 | 代表性论文（序号） | 研究动机 |
|------|----------------|-------------------|----------|
| **1. 扩散/流动模型在图像/视频生成中的潜空间强化** | Latent Diffusion Model (LDM)、Diffusion Transformer、Flow Matching、Manifold‑Probabilistic Projection Model (MPPM) | 1, 6, 15, 35, 43, 53, 55, 62, 72 | 逐步降低像素空间扩散成本、提升时空一致性、实现“生成‑推理”一体化。 |
| **2. 视觉‑语言大模型（VLM/LLM）的大规模零样本/通用能力** | BiomedCLIP, Grounding DINO, YOLO‑World, Qwen2.5‑VL, FLUX, CLIP, MLLM‑DiT, etc. | 3, 8, 14, 18, 24, 28, 29, 30, 40, 45, 56, 62, 71, 84, 85 | 通过跨模态对齐、prompt‑engineering 或知识蒸馏，实现 **zero‑shot**、**open‑vocabulary**、**跨域迁移**。 |
| **3. 医学影像专用模型与诊断基准** | BiomedCLIP, CardioBench, Interactive‑MEN‑RT, AI‑CNet3D, Affordance‑guided diffusion, etc. | 3, 14, 15, 34, 41, 57, 58 (survey), 70 (HSI), 71 (隐私保护), 84 (地理定位)等 | 对肺部X光、心脏超声、脑血管、手部姿态、胶质瘤等临床任务进行 **高效表示、跨域泛化、可解释性** 探索。 |
| **4. 目标检测、异常检测与自适应测试时适配（TTA）** | VLOD‑TTA, Forestpest‑YOLO, NAGL, VLA‑TTA, VarifocalLoss, etc. | 8, 16, 10, 24, 31, 32, 36, 61, 68, 71 | 解决 **分布漂移**、**细小目标**、**异常样本利用** 等现实难题。 |
| **5. 轨迹预测与机器人/自动驾驶导航** | BiFlow, EgoTraj‑Bench, TrajVLM‑Gen, COFA, RE‑Flux, etc. | 2, 50, 23, 28, 41, 62, 70, 71 | 将 **噪声/感知不确定性** 融入 **多模态** 轨迹预测，提升 **鲁棒性** 与 **物理一致性**。 |
| **6. GUI 自动化、长程规划与记忆召回** | PAL‑UI, Qwen2.5‑VL, 双层摘要‑检索框架 | 4 | 通过 **主动回溯（Active Look‑back）**，让视觉‑语言代理在长序列任务中有效利用历史视觉信息。 |
| **7. 交互式分割与放射治疗专用工具** | Interactive‑MEN‑RT, U‑CD, SSR‑module, etc. | 5, 7, 33, 44, 77, 84 | 融合 **AI 辅助交互** 与 **领域特化**（如脑膜瘤、血流、陶瓷害虫），显著提升精度与临床可用性。 |
| **8. 新基准/数据集建设** | MathSticks, CardioBench, PhraseStereo, OTTER, etc. | 9, 14, 52, 30, 68, 71, 78, 85, 93 | 为 **符号推理、医学、立体语言对齐、开放标签** 等提供大规模、难度可控的测试平台，推动评估从“单维指标”向 **多维、跨模态** 转变。 |
| **9. 结构化概念推理与解释** | MoE‑SGT, LAKAN, ADPT, TextCAM, etc. | 22, 27, 39, 47, 67 | 引入 **图结构、概念瓶颈、跨模态解释**，提升模型可解释性与细粒度决策把控。 |
| **10. 训练效率、知识蒸馏与轻量化** | EPIC, Progressive Consistency Distillation, ASE‑LoRA, AYT, etc. | 13, 18, 32, 55, 56, 66, 71 | 通过 **渐进蒸馏、低秩适配、切向对齐** 等手段，降低算力需求并保持或提升性能。 |
| **11. 其余创新技术** | 频谱控制 (SCNet)、自监督分裂 (Equivariant Splitting)、光谱偏置控制、Prompt‑Conditioned Information Bottleneck、Zero‑Query Black‑Box Attack 等 | 7, 11, 12, 20, 29, 46, 51, 63, 70, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 86, 87, 88, 89, 90, 91, 92, 93, 94 | 包括 **自监督、对抗安全、跨域迁移、可逆加密**、**动态图像推理**等前沿方向。 |

---

## Ⅱ. 详细论文逐篇解读（按主题归类）

> **说明**：每篇均保留原文中的专有名词、模型、数据集等英文原词，避免任何信息捏造。为便于阅读，本文将同一方向下的多篇工作先概括共性，再分别列出亮点与差异。

---

### 1️⃣ 扩散/流动模型与潜空间改进  

| # | 论文 | 贡献要点 |
|---|------|----------|
| **1** | *Discrete Wavelet Transform as a Facilitator for Expressive Latent Space Representation in Variational Autoencoders in Satellite Imagery* | - 将 **Discrete Wavelet Transform (DWT)** 与 **VAE** 双路并行，空间分支 + 2‑D Haar 小波频域分支；<br>- 合并后经卷积 + 对角高斯映射得到更具表达力的 latent；<br>- 在 **TerraFly** 卫星图像数据集上验证，指标提升（如 PSNR、SSIM）表明 latent 表示更稳健。 |
| **6** | *BindWeave: Subject‑Consistent Video Generation via Cross‑Modal Integration* | - 引入 **MLLM‑DiT** 框架：预训练 **Multimodal Large Language Model** 对 prompt 进行深层跨模态推理，产生 **subject‑aware hidden states**；<br>- 这些 hidden states 与 **Diffusion Transformer** 联合，引导多主体、复杂交互场景的视频生成；<br>- 在 **OpenS2V** 基准上取得显著提升（subject consistency、自然度、文本相关性）。 |
| **15** | *Cascaded Diffusion Framework for Probabilistic Coarse‑to‑Fine Hand Pose Estimation* | - 两阶段：① **Joint Diffusion Model** 采样 3D 手指关节分布；② **Mesh Latent Diffusion Model (Mesh LDM)** 在 learned latent 中重建手部网格；<br>- 通过级联实现 **概率建模 + 细化**，在 **FreiHAND** 与 **HO3Dv2** 上取得 SOTA，且能输出姿态不确定度。 |
| **35** | *A Geometric Unification of Generative AI with Manifold‑Probabilistic Projection Models* | - 重新解释 **Diffusion Model** 为 **Manifold‑Probabilistic Projection (MPP)**；<br>- 引入显式几何假设（低维流形 + 距离函数），在 latent 端实现 **Manifold‑Probabilistic Projection Model (MPPM)**；<br>- 在 **LDM** 基准上，**Latent MPPM** 在图像恢复、生成任务上表现更好。 |
| **43** | *Extreme Blind Image Restoration via Prompt‑Conditioned Information Bottleneck* | - 将极端降质 (ELQ) → 中等降质 (LQ) 过程视为 **Information Bottleneck**；<br>- 训练 **projector** 将 ELQ 投射到中间 LQ 流形，再使用已有 BIR 模型恢复至 HQ；<br>- 引入 **Look Forward Once (LFO)** 在推理时进行 Prompt 调整，实现 **plug‑and‑play** 强化。 |
| **53** | *NSARM: Next‑Scale Autoregressive Modeling for Robust Real‑World Image Super‑Resolution* | - 结合 **Next‑Scale AR** 思路，先用 **Transformation Network** 产生多尺度预估，再全模型微调；<br>- 对真实退化（噪声、模糊、压缩）表现出更高鲁棒性，速度快于 ControlNet/LoRA 方法。 |
| **55** | *Can World Models Benefit VLMs for World Dynamics?* | - 将 **Video Diffusion Model** 作为 **generative encoder**，仅一次去噪即可得到视觉嵌入；<br>- 在 **DyVA**（Dynamic Vision Aligner）中加入 **world‑model priors**，显著提升 VLM 在空间推理、跨帧任务上的表现。 |
| **62** | *InfVSR: Toward Consistency‑Driven Streaming Generative Video Super‑Resolution* | - 将 **DiT** 改造成因果结构，使用 **KV‑Cache** 与 **rolling guidance**；<br>- 通过 **单步蒸馏** 将多步扩散压缩为一次前向，配合 **patch‑wise像素监督 + 跨块分布匹配**；<br>- 在 **长序列 VSR** 基准上实现 **58×** 加速，且显著提升语义一致性。 |
| **72** | *In‑Situ Tweedie Discrete Diffusion Models* | - 直接在 **one‑hot 离散空间** 上执行高斯噪声腐蚀，使用 **cross‑entropy** 做 timestep‑conditioned 重建；<br>- 通过 **argmax → one‑hot** 循环实现离散生成，兼顾分类与生成。<br>- 在图像分类与文本生成任务上表现优于传统连续‑to‑离散方法。 |
| **80** | *Image Generation Based on Image Style Extraction* | - 三阶段：① **Style Encoder** 提取单张参考图的细粒度风格向量；② **Style Projection Layer** 将风格映射到 Text‑CLIP 空间；③ 将映射后向量注入已有 **Text‑to‑Image** 生成器，实现 **风格‑控制** 而无需改动原模型结构。 |

> **共性**：均围绕 **降低扩散计算成本、提升跨模态/跨尺度一致性、引入显式几何或概念约束**。不同点在于（1）**潜空间的构造手段**（DWT、跨模态推理、离散化、信息瓶颈），（2）**任务定位**（手势、视频、超分、恢复、医学、通用生成）以及（3）**训练策略**（级联、单步蒸馏、AR、离散‑to‑连续混合）。

---

### 2️⃣ 视觉‑语言大模型（VLM/LLM）与多模态理解  

| # | 论文 | 核心创新 |
|---|------|----------|
| **3** | *Does Bigger Mean Better? Comparative Analysis of CNNs and Biomedical Vision Language Models in Medical Diagnosis* | - 对 **Supervised lightweight CNN** 与 **zero‑shot BiomedCLIP** 进行系统对比；<br>- **Decision‑threshold calibration** 让 BiomedCLIP 在肺炎、结核任务上 F1 超过 CNN，展示 **校准策略** 的关键性。 |
| **8** | *VLOD‑TTA: Test‑Time Adaptation of Vision‑Language Object Detectors* | - 通过 **IoU‑weighted entropy** 与 **image‑conditioned prompt selection** 实现低延迟的 TTA；<br>- 在 **YOLO‑World / Grounding DINO** 上显著提升艺术、低光、驾驶等分布漂移场景的检测效果。 |
| **13** | *Efficient Multi‑modal Large Language Models via Progressive Consistency Distillation* | - **Token‑wise** & **layer‑wise** 两层一致性蒸馏，逐层引导学生模型追随教师的特征空间；<br>- 在 **Qwen2** 等 MLLM 上实现 **更快收敛、鲁棒性提升**。 |
| **14** | *CardioBench: Do Echocardiography Foundation Models Generalize Beyond the Lab?* | - 整合 **8** 公开数据集，统一 **4** 回归 + **5** 分类任务评估；<br>- 基准显示 **通用编码器** 在细粒度视图分类、微小病理上仍落后，指向 **时序建模** 与 **检索‑式** 方法的潜力。 |
| **18** | *Adaptive Shared Experts with LoRA‑Based Mixture of Experts for Multi‑Task Learning* | - 将 **LoRA** 与 **Mixture‑of‑Experts** 结合，设计 **Adaptive Shared Experts (ASE)**，在 **PASCAL‑Context** 上实现 **跨任务协同提升**。 |
| **24** | *Robust Context‑Aware Object Recognition* | - **RCOR** 将定位（foreground）与上下文（background）分离，后通过 **非参数融合** 达到 **鲁棒+上下文感知** 双赢；<br>- 在 **ImageNet‑1k** 与 **OOD** 数据集上提升准确率且无需微调。 |
| **28** | *Erased, But Not Forgotten: Erased Rectified Flow Transformers Still Remain Unsafe Under Concept Attack* | - 针对 **Flux**（Rectified Flow Transformer）
