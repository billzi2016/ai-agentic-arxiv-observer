# 2025-06-05 · cs.CV · Part 1/1

> 论文数：141 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑05 cs.CV 科研动态报告  

**文献来源**：本日 arXiv cs.CV 栏目共 141 篇论文（第 1/1 部分）。  
**报告原则**：全部信息来源于摘要；不进行猜测或臆造；专有名词、模型、数据集、方法名均保留原英文写法；力求信息密度高、结构清晰、面向非专业读者的科普说明。

---

## Ⅰ 总体概览  

本日的 141 篇论文呈现出 **四大研究热点**：

| 热点 | 主要方向 | 代表性工作（论文序号） |
|------|----------|----------------------|
| **A. 多模态大语言模型（MLLM / VLM）** | 视觉‑语言统一、推理、对齐、安全、知识迁移 | 3 (RAPID)、17 (HoliSafe)、24 (SRD)、71 (Vision‑based mmWave reflector) |
| **B. 扩散模型驱动的图像/视频生成、编辑与超分** | Diffusion‑based SR、Inpainting、视频生成、逆向渲染、单步恢复 | 5 (Follow‑Your‑Creation)、11 (TADiSR)、12 (FPSAttention)、57 (FlowDirector)、59 (SeedEdit 3.0)、91 (SeedVR2) |
| **C. 轻量化、能耗与硬件适配（稀疏、量化、低功耗）** | Spiking‑NN、FP8 / FP4 量化、稀疏注意力、混合CNN‑Transformer、结构化加速 | 1 (EECD‑Net)、4 (LGM‑Pose)、13 (Feature‑Based Lie Group Transformer)、31 (SupertRANSAC)、62 (Astraea)、141 (EfficientQuant) |
| **D. 3D 重建/场景建模 与新数据集** | Gaussian Splatting、点云/雷达融合、跨模态 3D 表示、场景生成 | 29 (Object‑X)、41 (3DGS‑based Stereo), 55 (UAV4D), 74 (OGGSplat), 77 (DSG‑World) |
| 其余方向**（深度增强、道路裂缝检测、动作/姿态估计、医学图像评估、对抗鲁棒性、数据标注与合成、主动学习等）** 也在本日论文中频繁出现，形成了跨领域交叉的技术生态。

下面按热点展开，先概述 **共性趋势**，再对每篇论文进行 **关键贡献、方法要点、实验验证** 的精炼说明。

---

## Ⅱ 热点 A：多模态大语言模型（MLLM / VLM）

### 2.1 共性趋势  

| 关键趋势 | 说明 |
|----------|------|
| **感知‑推理解耦**：将视觉感知模块仅负责生成细粒度文本描述，后续交由强大的纯文本 LLM 进行推理（RAPID, VPO） | 解决升级内部 LLM 的高成本、避免全模型重新对齐。 |
| **安全‑可信强化**：从完整的安全基准（HoliSafe‑Bench）到“视觉守护模块”（VGM）再到针对后门的 **SRD**（基于强化学习） | 将安全视作模型结构层面的先验，而非单纯数据微调。 |
| **高效适配与少量标注**：LoRA / MoLE 族（如 **Task‑aware MoILE**、**MokA**）实现参数高效增量学习，兼顾跨模态、跨语言的适配需求。 | 参数高效、训练成本低，适配新任务或新模态时不必完整微调。 |
| **跨模态记忆与时序推理**：利用视觉记忆（VGG‑style），或在长视频中加入 **Adaptive Pivot Retrieval**（APVR），实现小时级视频理解。 | 解决长序列记忆瓶颈，开启 MLLM 在视频、AR、机器人等场景的实用化。 |
| **数据价值筛选**：**RAP**（Reasoning Activation Potential）只挑选“认知样本”进行训练，显著降低训练数据需求。 | 说明大模型并非越大越好，关键是“高价值”样本。 |

### 2.2 代表性工作细节  

| 编号 | 论文标题（中文译名） | 核心贡献 & 方法 | 任务/数据集 | 实验亮点 |
|------|-------------------|----------------|------------|----------|
| **3** | **Reasoning‑Aligned Perception Decoupling for Scalable Multi‑modal Reasoning** (RAPID) | 将 MLLM 的感知层与推理层解耦；提出 **Visual Perception Optimization (VPO)** 强化学习奖励，依据外部文本‑only LLM 的答案正确率对感知输出进行优化。 | 多模态推理基准（多种公开的推理数据集） | 在所有基准上取得显著提升；支持推理时随意替换 LLM，无需再训练。 |
| **17** | **HoliSafe: Holistic Safety Benchmarking and Modeling for Vision‑Language Model** | 构建全套 **HoliSafe‑Bench**（覆盖 5 类安全/不安全的图文组合）；提出 **Visual Guard Module (VGM)**，作为可插拔安全判别器；在安全微调后实现 **State‑of‑the‑Art** 安全表现。 | 多模态安全评估基准 | 在 4 大 VLM 基准上均显著降低违规率；模块化设计可迁移到任意 VLM。 |
| **24** | **SRD: Reinforcement‑Learned Semantic Perturbation for Backdoor Defense in VLMs** | 通过 **Deep Q‑Network** 学习对关键视觉区域的离散扰动，最大化 **Semantic Fidelity Score**（兼顾语义一致性与语言流畅度），实现触发器‑无关防御。 | VLM 背景下的两类后门（TrojVLM、Shadowcast） | 攻击成功率降至 3.6%/5.6%，对干净样本的 CIDEr 下降 < 15%。 |
| **71** | **Vision‑Based Autonomous mmWave Reflector Using ArUco‑Driven Angle‑of‑Arrival Estimation** | 视觉‑驱动的 mmWave 反射器系统：单目摄像头检测 ArUco 标记 → 估计 AoA → 自动对齐金属反射板。 | 室内 60 GHz mmWave 实验 | 信号强度提升 23 dB，保持接收阈值的概率 0.89。 |
| **70** | **MokA: Multimodal Low‑Rank Adaptation for MLLMs** | 将 **Unimodal Adaptation**（每模态单独 LoRA）与 **Cross‑Modal Adaptation**（交叉注意力增强）相结合；在 **audio‑visual‑text、visual‑text、speech‑text** 三大场景上验证。 | LLaMA2/3、Qwen2、Qwen2.5‑VL 等 | 所有基准上实现 1‑3% 参数量下降的同时提升 1‑4% 效能。 |
| **73** | **DEGround: An Effective Baseline for Ego‑centric 3D Visual Grounding** | 采用 **统一 Query‑Transformer** 同时完成检测与 3D 定位；加入 **Regional Activation Grounding** 与 **Query‑wise Modulation** 两个插件提升细粒度指令对齐。 | EmbodiedScan、其他 3D grounding 数据集 | 整体精度提升 7.52%（相对），“一次前向”实现检测+定位共享特征。 |
| **75** | **Follow‑Your‑Motion: Video Motion Transfer via Efficient Spatial‑Temporal Decoupled Finetuning** | 在视频扩散 Transformer 中引入 **Spatial‑Temporal Decoupled LoRA**，在第二阶段使用 **Sparse Motion Sampling + Adaptive RoPE** 加速微调。 | 新建 **MotionBench**（多种运动类型） | 在 4 类运动上均超出最强基线 5‑12%，并显著降低微调时间。 |
| **81** | **Lean Preference Optimization for Likelihood Alignment in Video‑LLMs** | 重新定义 DPO 的奖励为 **平均似然度**，并加入 **trustworthiness‑aware 自生成偏好数据** 与 **动态标签平滑**，抑制训练中 “likelihood displacement”。 | 多模态视频生成模型（Video‑LLM） | 在 3 大视频‑LLM 基线上提升 3‑6% 人类偏好匹配度，训练开销 1/3。 |
| **83** | **MORSE‑500: A Programmatically Controllable Video Benchmark to Stress‑Test Multimodal Reasoning** | 通过 Python 脚本自动生成 500 条包含 **抽象、规划、物理、空间、时间** 五大推理维度的短视频；提供 **可扩展** 的难度调节机制。 | 自制视频推理基准 | 主流 MLLM 在抽象、规划任务上准确率仅 12‑20%，展示显著瓶颈。 |
| **84** | **Coherent Long‑Term Spatial Memory for Video World Models** | 为视频世界模型加入 **几何‑Grounded 长期空间记忆**，实现跨帧场景一致性；配套 **Long‑Term Memory 数据集**。 | 新建 VWM‑LongBench | 与基线相比，在 8‑12% PSNR、SSIM 提升的同时显著降低遗忘现象。 |

> **科普说明**：  
> - **LLM**（大语言模型）擅长文字推理，“视觉守护模块”或“感知优化”则把视觉信息转化为文字描述后再交给 LLM，省去每次升级 LLM 时重新训练视觉对齐的成本。  
> - **LoRA**、**MoLE** 等低秩适配方法可以在保持大模型参数不变的前提下，仅微调几千个参数，实现快速跨任务迁移。  

---

## Ⅲ 热点 B：扩散模型驱动的图像/视频生成、编辑与超分辨

### 3.1 共性趋势  

| 趋势 | 说明 |
|------|------|
| **将扩散模型视为生成 “先验”**：在 **视频/图像修复、4D 内容生成** 中，把已有的 **foundation diffusion** 当作强先验，使用 **inpainting**、**self‑iterative fine‑tuning** 或 **流体引导** 完成新任务。 | 如 Follow‑Your‑Creation、FlowDirector。 |
| **“插件化”增强**：在扩散采样阶段插入 **FP8+稀疏**、**LoRA**、**Astraea** 等硬件友好模块，实现 **数倍加速**（FPSAttention、Astraea）。 | 解决扩散模型推理成本高的问题。 |
| **单步/一阶段恢复**：通过 **对抗后训练**（SeedVR2）或 **直接偏好优化**（SeedEdit 3.0）把多步扩散压缩到一步，极大提升实时性。 | 适用于实时视频修复、交互式编辑。 |
| **跨模态贴近**：在 **文本‑驱动视频编辑**（FlowDirector、Follow‑Your‑Creation）或 **文本‑图像对齐**（FocusDiff）中加入 **视觉‑语言对齐** 的强化学习或 RL，使模型在细粒度语义层面保持一致。 | 提升“按指令生成”质量。 |

### 3.2 代表性工作细节  

| 编号 | 论文标题（中文译名） | 核心方法 | 任务/数据集 | 关键实验 |
|------|-------------------|----------|-------------|----------|
| **5** | **Follow‑Your‑Creation: Empowering 4D Creation through Video Inpainting** | 将 **视频 inpainting** 视为 4D 内容生成任务；通过 **深度点云渲染 + 隐形掩码 + 编辑掩码** 生成复合掩码；自迭代训练扩大视角范围；加入 **Temporal Packaging** 保证时序一致性。 | 单目视频 → 4D 内容生成、编辑 | 在多项 4D 生成/编辑基准上 **显著超越**（质量、灵活性） |
| **11** | **Text‑Aware Real‑World Image Super‑Resolution via Diffusion Model with Joint Segmentation Decoders (TADiSR)** | 在 **Diffusion SR** 中加入 **文本感知注意力** 与 **联合分割解码器**，专门恢复图像中的文字结构；另构建 **文本掩码合成管线**。 | 实际退化的真实图像 SR | 在文字清晰度指标上领先 SOTA，兼具真实场景鲁棒性 |
| **12** | **FPSAttention: Training‑Aware FP8 and Sparsity Co‑Design for Fast Video Diffusion** | 联合 **FP8 量化 + 稀疏注意力**，针对 3D 双向注意力块；实现 **Tile‑wise** 统一粒度；硬件实现基于 **FlashAttention + Hopper**。 | 720p 视频生成 (Wan2.1 1.3B/14B) | 注意力算子 7.09× 加速，端到端 4.96× 加速，质量不下降 |
| **57** | **FlowDirector: Training‑Free Flow Steering for Precise Text‑to‑Video Editing** | 通过 **ODE 引导** 直接在像素空间沿 “流” 迁移，避免逆向编码；提出 **方向感知流校正**、**运动‑外观解耦**、**差分平均引导** 三大校正策略。 | 多种文本驱动视频编辑任务 | 在 **指令遵循、时序一致性、背景保留** 上均创 **SOTA** |
| **59** | **SeedEdit 3.0: Fast and High‑Quality Generative Image Editing** | 采用 **Meta‑Info 嵌入** 与 **奖励‑损失共同学习**；大幅提升 **指令遵循** 与 **ID/IP 保持**；在真实/合成编辑基准上 **56.1%** 的可用率远超前代。 | 文本驱动图像编辑 | 与 GPT‑4o、Gemini‑2.0 等对比，显著提升可用性 |
| **91** | **SeedVR2: One‑Step Video Restoration via Diffusion Adversarial Post‑Training** | 基于 **自适应窗口注意力** 与 **对抗后训练**，在 **单步** 完成视频超分/去噪
