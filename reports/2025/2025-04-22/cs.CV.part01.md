# 2025-04-22 · cs.CV · Part 1/1

> 论文数：62 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2025‑04‑22 cs.CV 日度研究动态报告  
**共计 62 篇论文，涉及图像/视频生成、跨模态大模型、轻量化检测、医学影像、三维重建、基准建设等多个热点方向。**  
以下报告遵循 **“热点 → 代表性工作 → 方法细节 → 实验与应用 → 趋势洞察”** 的结构，力求覆盖每篇论文的核心贡献，避免任何未在摘要中出现的推断。

---

### Ⅰ. 本日热点概览

| 方向 | 关键技术 | 代表论文 (编号) |
|------|----------|----------------|
| **Diffusion‑驱动的图像/视频生成与编辑** | 动态分数匹配、单步采样、阶段式潜空间注入、反射式推理、联合图像‑特征生成 | 1, 9, 15, 46, 48, 37, 49 |
| **多模态大模型（MLLM / VLM）对齐与适配** | 融合视觉/语言/音频、适配器/LoRA、偏好优化、跨域微调、自动标签 | 2, 5, 6, 12, 23, 32, 43, 45, 51 |
| **轻量化检测与特定环境感知** | 频域编码、动态卷积、分组‑Mamba、深度集合、RNN‑轻量化 | 4, 13, 17, 31, 33, 40, 57 |
| **水下/声呐、工业跟踪等特殊视觉任务** | 声学图像增强、模板融合、轨迹校正、跨视角同步 | 3, 13, 23 |
| **医学影像 & 跨域适应** | 颜色灰度增强、医学 NAS、非线性 Radon 变换、度量学习、元实体三元组 | 16, 29, 30, 35, 44, 55 |
| **少样本/零样本分割/定位** | 视觉‑语言蒸馏、SAM‑强化、跨模态蒸馏、Mamba‑相关性、全局‑局部特征融合 | 8, 11, 14, 15, 20, 24, 27 |
| **三维重建、深度估计、姿态/体形估计** | 原始‑域去马赛克、事件相机稠密体素、Mamba‑4D 相关性、姿态‑估计轻量化 | 21, 28, 31, 36, 60 |
| **基准/数据集建设** | 大规模声呐追踪基准、工业视频‑参数融合数据集、跨视角卫星‑地面数据集、口语手语连贯数据集 | 3, 2, 23, 58, 53 |
| **适配器/参数高效微调** | LoRA＋Token‑Selection、Adapter‑稀疏注意、动态控制的扩散蒸馏 | 41, 39, 42, 45 |

---

### Ⅱ. 代表性工作与技术细节  

#### 1. Diffusion‑驱动的图像/视频生成与编辑  
| 编号 | 题目 | 核心贡献 | 方法亮点 | 关键实验/结果 |
|------|------|----------|----------|----------------|
| **1** | **InstaRevive: One‑Step Image Enhancement via Dynamic Score Matching** | 首次将 **Score‑based Diffusion Distillation** 与 **动态控制** 结合，实现单步图像增强。 | - 动态扩散范围控制，精确学习去噪轨迹；<br>- 融入 **图像字幕** 作为文本提示，提升生成语义一致性。 | 在多种复杂图像增强任务上实现 **高质量、实时**（一次采样）效果，代码已公开。 |
| **9** | **DiTPainter: Efficient Video Inpainting with Diffusion Transformers** | 从 **Diffusion Transformer (DiT)** 直接从零训练，摆脱对大模型的依赖。 | - 端到端 **视频级** 结构，支持任意长度；<br>- 采用 **跨帧注意** 捕捉时空一致性；<br>- 无光流依赖，避免光流误差导致的模糊。 | 在视频去遮挡、去文字等任务上 **超过现有方法**，表现出更好的时空连贯性。 |
| **15** | **Structure‑Preserving Zero‑Shot Image Editing via Stage‑Wise Latent Injection** | 将 **Diffusion Inversion** 与 **分阶段潜空间注入** 融合，实现结构保持的零样本编辑。 | - **Shape Injection**（前期）+ **Attribute Injection**（后期）双阶段注入；<br>- 使用 **null‑text embeddings** 与 **参考潜空间** 做交叉注意。 | 在表达迁移、纹理转换、风格浸入三大场景均达到 **SOTA**，展示了零样本编辑的可扩展性。 |
| **46** | **Boosting Generative Image Modeling via Joint Image‑Feature Synthesis** | 首次在 **Latent‑Semantic Diffusion** 中同步生成 **图像 latent** 与 **高层语义特征**。 | - 将 **DINO** 等自监督特征嵌入为并行的生成目标；<br>- **Representation Guidance** 在推理时利用学习到的特征进行精细控制。 | 在条件与无条件生成两种设置下，都显著提升 **FID / IS** 指标，并加速收敛。 |
| **48** | **From Reflection to Perfection: Scaling Inference‑Time Optimization for Text‑to‑Image Diffusion Models via Reflection Tuning** | 提出 **ReflectionFlow**：在推理阶段通过 **三维尺度**（噪声、提示、反射）迭代改进图像。 | - **GenRef**（1 M 条 “反射‑‑‑欠佳‑‑‑改进” 三元组）支撑 **反射‑Level** 优化；<br>- 在 **FLUX.1‑dev** 上实现 **显著提升** 的细节恢复。 | 与单纯噪声‑Level 调整相比，视觉质量提升 **约 12%**（LPIPS）且计算成本几乎不变。 |
| **37** | **Reasoning Physical Video Generation with Diffusion Timestep Tokens via Reinforcement Learning** | 将 **符号推理** 与 **RL** 融入 Diffusion，约束生成视频满足 **物理规律**。 | - 引入 **Diffusion Timestep Tokenizer (DDT)** 生成离散视觉 token；<br>- **Phys‑AR** 两阶段：监督微调 + RL 通过 “物理一致性” 奖励进行优化。 | 实验显示在 **抛球、自由落体** 等场景中，生成视频的物理误差显著降低。 |
| **49** | **Survey of Video Diffusion Models** | 系统梳理 **视频扩散模型** 的技术全景，包括 **架构、优化、评价** 与 **工业落地**。 | - 对比 **GAN‑vs‑Diffusion** 的时空一致性；<br>- 分类 **解码器、条件方式、采样加速** 四大类；<br>- 指出 **伦理、计算成本** 为关键瓶颈。 | 为后续研究提供 **最新基准、评测指标** 与 **实现细节**，具有高度引用价值。 |

#### 2. 多模态大模型（MLLM / VLM）对齐与适配  

| 编号 | 题目 | 贡献要点 | 方法创新 | 实验亮点 |
|------|------|----------|----------|----------|
| **2** | **Multi‑Modal Fusion of In‑Situ Video Data and Process Parameters for Online Forecasting of Cookie Drying Readiness** | 首个 **视频 + 过程参数** 端到端预测框架，针对 **食品干燥** 场景。 | - **模态专属 Encoder + Transformer Decoder**；<br>- 实时 **15 s 误差**，优于 SOTA 65.69%。 | 兼顾 **模型体积 / 推理速率**，可推广至其他工业现场。 |
| **5** | **AdaViP: Aligning Multi‑modal LLMs via Adaptive Vision‑enhanced Preference Optimization** | 在 **Direct Preference Optimization (DPO)** 基础上加入 **视觉‑偏好对** 与 **自适应权重**。 | - 通过 **多视觉基模型** 去除图像关键元素构造偏好对；<br>- 动态平衡 **视觉 / 语言** 偏好梯度。 | 在 **Object HalBench** 上 **降低 hallucination** 超过 **90%**，显著超越前沿。 |
| **6** | **FaceInsight: A Multimodal Large Language Model for Face Perception** | 专为 **面部感知** 设计的 MLLM，加入 **面部分割图** 作为辅助模态。 | - **视觉‑文本对齐** 捕获不确定与确定依赖；<br>- 跨模型 **训练‑Free** 与 **微调** 两种评价。 | 在三项面部任务上 **统一领先** 于 9 种比较模型。 |
| **12** | **Vidi: Large Multimodal Models for Video Understanding and Editing** | 推出 **Vidi** 系列 LMM，首聚焦 **长视频时间检索**（hour‑scale）。 | - 支持 **多模态（视、音、文）**；<br>- 伴随 **VUE‑TR** 基准，涵盖 **更长时长、音频查询** 等五大改进。 | 对标 **GPT‑4o、Gemini**，在 **Temporal Retrieval** 上显著领先。 |
| **23** | **Satellite to GroundScape – Large‑scale Consistent Ground View Generation from Satellite Views** | 解决 **跨视角** 生成一致性问题的 **固定 Latent Diffusion** 框架。 | - **Satellite‑guided denoising** 与 **Satellite‑temporal denoising** 两大条件模块；<br>- 发布 **100k+** 对齐数据集。 | 在 **感知 / 时序一致性** 指标上超越所有对手，生成的街景逼真且连贯。 |
| **32** | **Ask2Loc: Learning to Locate Instructional Visual Answers by Asking Questions** | 提出 **In‑VAL** 新任务，模拟 **人机交互** 的多轮提问定位。 | - **聊天 + 重写 + 检索** 三模块；<br>- 通过 **问题细化** 逐步收敛用户意图。 | 在三套 In‑VAL 数据集上 **提升 mIoU 达 14.91**，展现交互式定位潜力。 |
| **43** | **LiveCC: Learning Video LLM with Streaming Speech Transcription at Scale** | 利用 **ASR 流式转录** 生成大规模 **视频‑LLM** 训练数据（Live‑CC‑5M）。 | - **时间对齐** 的 **词‑帧交叉**；<br>- 采用 **LLM‑as‑judge** 评估实时解说质量。 | 在 **7B** 规模下超越 **72B** 商业模型（如 Qwen2.5‑VL‑72B）的视频评论质量。 |
| **45** | **Vision language models are unreliable at trivial spatial cognition** | 构建 **TableTest** 基准，评估 VLM 在 **基本空间关系**（左‑右）上的可靠性。 | - 发现 **Prompt 细微变换** 能导致显著性能波动；<br>- 揭示 **空间认知** 仍是 VLM 的薄弱环节。 | 为后续 **空间推理** 数据集与模型改进提供指向。 |
| **51** | **MMInference: Accelerating Pre‑filling for Long‑Context VLMs via Modality‑Aware Permutation Sparse Attention** | 通过 **Grid‑Pattern** 稀疏注意和 **Permutation‑Based 动态搜索** 加速 **1M‑token** 预填充。 | - **Modality‑aware** 稀疏布局；<br>- 无需模型结构改动即可 **提升 8.3×** 推理速度。 | 在 **Video QA、Captioning、Vision‑NIAH** 等多模态基准上保持精度。 |

#### 3. 轻量化检测 / 特殊环境感知  

| 编号 | 题目 | 亮点 | 主要技术 |
|------|------|------|----------|
| **4** | **HS‑Mamba: Full‑Field Interaction Multi‑Groups Mamba for Hyperspectral Image Classification** | 将 **Mamba（S6）** 与 **全局‑局部双分支** 结合，处理高维光谱数据。 | - **DCSS‑encoder**（多组 Mamba）处理局部 patch；<br>- **LGI‑A**（轻量全局注意）提升全局语义。 |
| **13** | **You Sense Only Once Beneath (YSOOB)** | 超轻量 **1.2 M 参数** 实时水下检测，融合 **多谱波段小波编码** 与 **奇偶卷积自适应**。 | - **MSWE** 频域编码降低颜色失真；<br>- **RLKC**（通道压缩 + 大核卷积）削减冗余。<br>- 在 **URPC2020** 与 **DUO** 上 **mAP@50 ≈ 83%**, 推理 **781 FPS**（T4） |
| **17** | **GADS: A Super Lightweight Model for Head Pose Estimation** | 基于 **Deep Set** 与 **分组注意**，模型体积仅 **0.001×** 于最强模型。 | - **Grouped Attention Deep Sets** 将关键点分组后进行小规模 Deep Set 处理；<br>- **Hybrid‑GADS** 融合 RGB 特征，兼容多模态。 |
| **31** | **MS‑Occ: Multi‑Stage LiDAR‑Camera Fusion for 3D Semantic Occupancy Prediction** | 首创 **中间‑与后期‑两阶段融合**，在 **nuScenes‑OpenOccupancy** 与 **SemanticKITTI** 上刷新 **
