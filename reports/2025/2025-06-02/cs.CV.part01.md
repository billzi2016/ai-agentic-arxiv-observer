# 2025-06-02 · cs.CV · Part 1/1

> 论文数：93 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑02 cs.CV 研究动态报告  
（共 93 篇论文，全文基于摘要，未加入任何猜测）

---

## 1. 本日热点方向概览  

| 方向 | 代表性主题 | 核心技术/模型 |
|------|------------|----------------|
| **数据质量与安全** | Poison‑label 检测、Histogram‑matching、样本剪枝、合成/蒸馏数据 | GAN discriminator、可微分 HM、InfoMax、MDW、Synthetic Diffusion |
| **多模态大语言模型（MLLM）与视频理解** | 帧选择强化学习、Reward‑driven 多智能体、结构化知识评估、空间推理、指令跟随 | ReFoCUS、ReAgent‑V、M3STR、SVQA‑R1、RAIF、VideoCap‑R1 |
| **生成模型（Diffusion / GAN）** | 超高分辨率合成、低成本视频分割、30 FPS 生成、训练‑free 高帧率生成 | Diffusion‑4K、SAM‑I2V、Next‑Frame Diffusion、DiffuseSlide、OmniV2V |
| **视觉分割与细粒度控制** | Promptable 视频分割、Mask‑type 选择、颜色传播、Inexact Segmentation | SAM‑I2V、R2SM、Semantic Palette‑Guided、G4Seg |
| **3D 重建与传感器融合** | Radar Gaussian Splatting、主动立体、Rig‑aware 重建、Gaussian Splat 压缩 | RadarSplat、NeuralSDF + volumetric diff‑rendering、Rig3R、GSCodec Studio |
| **特殊视觉任务** | 多光谱卫星压缩、红外小目标检测、雨滴去除、声纳分类、医学编辑可靠性 | ImpliSat、TDA Loss、CLIP‑RPN、A Novel Context‑Adaptive Fusion、MedEBench |
| **公平、偏差与可解释性** | 连续族群标签、视觉解释、结构化颜色、特征稀疏化可视化 | Continuous Demographic Labels、SFAM、VS2、DNAEdit |
| **基准与评测** | 结构化知识评估、极限‑长视频异常检索、视觉评级、跨模态检索、3D GFMs 评测 | M3STR、SVTA、STORM、E3D‑Bench、Entity Image & Mixed‑Modal Retrieval |

以上七大方向相互交叉：大多数工作同时涉及 **模型效率**（低成本训练、轻量推理）与 **任务扩展**（从单模态走向多模态/跨传感器），并在 **数据层面**（合成/蒸馏/调度）提供新的解决方案。

---

## 2. 代表性工作与详细贡献

### 2.1 数据质量、噪声与安全  

| 序号 | 题目 | 关键贡献 |
|------|------|----------|
| **[1] Dirty and Clean‑Label attack detection using GAN discriminators** | 训练仅针对单一类的 GAN 判别器，可在不重新训练主分类器的情况下，用判别器置信度阈值检测 **dirty‑label** 与 **clean‑label** 攻击，扰动幅度 ≥ 0.20 时实现 100 % 检出率。 |
| **[10] Rethinking Image Histogram Matching for Image Classification** | 将 **可微分、参数化的直方图匹配** 直接嵌入下游分类网络的前处理阶段，利用分类损失学习最优目标像素分布，显著提升在低对比度天气图像上的分类鲁棒性。 |
| **[49] Data Pruning by Information Maximization (InfoMax)** | 将样本重要性分数与两两相似度构建 **离散二次规划**，并通过梯度求解与稀疏化实现对 **上百万样本** 的高效子集选取，实验覆盖图像分类、V‑L预训练、LLM指令调优。 |
| **[42] Multi‑Modal Dataset Distillation in the Wild (MDW)** | 通过 **可学习细粒度对应关系** 与 **双轨协同学习**，在噪声（错配）多模态数据上蒸馏出高信息密度的紧凑数据集，压缩比 ≥ 15 % 且保持或提升下游性能。 |
| **[50] Active Learning via Vision‑Language Model Adaptation with Open Data (ALOR)** | 利用 VLM 公开预训练数据检索任务相关样本，配合 **Contrastive Tuning** 与 **Tail‑First Sampling**（优先标注罕见类），在多个 AL 场景下显著降低标注成本。 |
| **[54] Many‑for‑Many: Unify the Training of Multiple Video and Image Generation and Manipulation Tasks** | 通过 **轻量适配器** 统一多任务条件，联合图像‑视频学习，从 **0** 开始训练一个可完成 10+ 视觉生成/编辑任务的统一扩散模型（2 B / 8 B），并引入深度图作为额外条件提升 3D 感知。 |

**趋势**：从 **对抗防御** → **可微分预处理** → **信息最大化子集选取** → **多模态蒸馏**，数据层面的 **自监督/轻量化** 正逐步取代传统大规模标注依赖。

---

### 2.2 多模态大语言模型（MLLM）与视频理解  

| 序号 | 题目 | 关键贡献 |
|------|------|----------|
| **[4] ReFoCUS** | 将 **强化学习** 用于帧级选择策略，以 **参考 LMM 的内部奖励** 为信号学会挑选最能支撑问题回答的帧，避免手工启发式或外部检索，显著提升多模态视频 QA 基准。 |
| **[5] Abstractive Visual Understanding of Multi‑modal Structured Knowledge (M3STR)** | 首次构建 **多模态知识图谱子图图像**，要求 MLLM 同时识别实体与抽象关系；对 26 种最先进 MLLM 进行系统评估，暴露出结构化视觉推理的普遍不足。 |
| **[6] ReAgent‑V** | **Reward‑driven 多智能体框架**，在推理阶段实时生成奖励并驱动 **多视角反思**（保守/中立/激进）来迭代改进答案；同时自动筛选高质量样本用于 SFT / DPO / GRPO 微调。 |
| **[15] SVQA‑R1** | 将 **R1‑style RL**（基于规则的奖励）迁移到 **空间视觉问答**，通过 **Spatial‑GRPO** 在镜像翻转等空间扰动上构造 view‑consistent reward，显著提升空间推理准确率。 |
| **[22] Incentivizing Reasoning for Advanced Instruction‑Following (RAIF)** | 通过 **规则化奖励** 与 **行为克隆** 引入 **Chain‑of‑Thought** 强化学习，使 LLM 在并行/链式/分支约束的复杂指令下产生更深层次推理，1.5 B 模型在 7 % 左右的提升上接近 8 B 基线。 |
| **[30] SemiVT‑Surge** | 采用 **伪标签 + 时序一致性正则 + 类原型对比学习** 的半监督框架，实现外科手术阶段识别在 **仅 ¼ 标注** 数据下接近全监督水平。 |
| **[31] Janus‑Pro‑R1** | 两阶段训练：① SFT 教授 **CoT 生成** 能力；② 基于 **RL（探索‑利用）** 的强化学习，使视觉理解与图像生成实现 **协同进化**，在文本‑图像生成与图像评估两端均取得 SOTA。 |
| **[39] EvolveNav** | 两阶段自我改进：① 使用 **formalized CoT** 进行监督微调激活导航推理；② **自我反思后训练** 用模型自己的 CoT 生成新标签，显著提升 VLN 在 R2R、REVERIE 等基准上的表现。 |
| **[45] Zoom‑Refine** | 训练‑free 方法：先让 MLLM 生成粗略答案并定位最相关图像区域（Bounding Box），随后在该局部区域进行 **自我细化**，提升高分辨率多模态推理的细节捕获。 |
| **[46] EarthMind** | 引入 **层级跨模态注意力（HCA）** 融合光学与 SAR，配套 **FusionEO** 与 **EarthMind‑Bench** 两套数据，实现跨传感器的统一多模态问答与推理。 |
| **[47] MotionSight** | **Zero‑shot** 通过 **object‑centric visual spotlight** 与 **motion blur** 两种视觉提示来提升 MLLM 对细粒度视频运动的感知能力，配套 **MotionVid‑QA** 大规模数据集。 |
| **[51] VideoCap‑R1** | 首例在 **视频字幕** 任务上使用 **GRPO‑based RL**，模型先进行 **结构化思考（主体‑属性‑动作）** 再生成完整字幕，1.5 k 训练样本即可在四大基准上实现显著提升。 |
| **[52] STORM** | 为 **视觉评级（Ordinal Regression）** 任务推出统一基准，覆盖 14 种数据集（共 655 k 对图文），并提出 **粗细分两阶段处理** 让 MLLM 能以可解释的方式输出等级推理。 |
| **[66] Reinforcement Learning Tuning for VideoLLMs** | 在 **GRPO** 基础上设计 **双奖励**（语义 + 时间）并使用 **方差感知数据挑选**，在 8 项视频任务上实现更高的性能/更少的训练数据需求。 |
| **[75] 3DRS** | 使用 **预训练 3D 基础模型** 的特征作为监督，显式对齐 MLLM 的视觉特征与 **3D 知识**，在视觉定位/问答等任务上带来统一的 3D 感知提升。 |
| **[80] Implicit Deformable Medical Image Registration** | 将 **稀疏关键点对应** 学习为 **可学习核函数**，实现对 **零样本** 医学图像的高质量配准，兼容交互式微调。 |

**趋势**：  
- **强化学习 + 结构化奖励** 成为提升 MLLM 推理（尤其是空间/时间、指令复杂度）的主流手段。  
- **跨模态与跨传感器融合**（EarthMind、M3STR、3DRS）继续向 **结构化知识图谱** 迁移。  
- **Zero‑shot / 训练‑free** 方案（Zoom‑Refine、MotionSight）在资源受限环境中显示出可观的潜力。

---

### 2.3 生成模型（Diffusion / GAN）  

| 序号 | 题目 | 关键贡献 |
|------|------|----------|
| **[8] Ultra‑High‑Resolution Image Synthesis** | 构建 **Aesthetic‑4K** 数据集（4K 图像 + GPT‑4o 生成描述），提出 **Diffusion‑4K** 框架：SC‑VAE 负责视觉 token 压缩，WLF 用 Wavelet‑层细化，配合 **GLCM Score / Compression Ratio** 评估超高分辨率纹理细节。 |
| **[7] SAM‑I2V** | 仅使用 **0.2 %** 的 SAM 2 训练成本，通过 **图像‑→‑视频特征升级器、记忆过滤、记忆‑as‑Prompt** 让 SAM 支持 **Promptable 视频分割**，保持 90 % 以上 SAM 2 性能。 |
| **[18] Playing with Transformer at 30+ FPS via Next‑Frame Diffusion (NFD)** | 引入 **一致性蒸馏** 与 **投机采样**（在相同动作输入下并行生成多帧），实现 **300 ms / 30 FPS** 的自回归视频生成（310 M 参数）。 |
| **[27] DiffuseSlide** | 完全 **training‑free**，利用预训练扩散模型的关键帧噪声再注入 + 滑动窗口潜在去噪，提升低帧率视频到 **高帧率**（无额外微调）且显著降低抖动。 |
| **[33] Efficiency without Compromise: CLIP‑aided Text‑to‑Image GANs** | 采用 **双判别器 + Slicing Adversarial Networks**，在保持 **Per‑Prompt Diversity** 的同时，以 **两阶 magnitude** 的训练成本匹配最新大型 GAN（FID、零样本）表现。 |
| **[34] Enhancing Diffusion‑based Unrestricted Adversarial Attacks via Adversary Preferences Alignment (APA)** | 将 **对抗偏好对齐** 视为 **双阶段优化**（先 LoRA 微调视觉一致性，再在 latent / prompt 上依据 substitute classifier 进行攻击）；实现更高黑盒转移率且保持视觉质量。 |
| **[38] LongDWM** | 通过 **跨粒度蒸馏**（细粒度流 → 粗粒度流）并 **层次解耦运动学习**，在 **NuScenes** 上实现 110 帧以上的长时段驾驶场景生成，推理时间下降 85 %，FVD 提升 27 %。 |
| **[59] OmniV2V** | 统一 **视频生成 + 多任务编辑**（对象移动、遮挡、掩码编辑、换装、inpainting 等），通过 **动态内容操控注入模块** 与 **LLaVA‑based 视觉‑文本指令**，在 10+ 任务上与最强商业模型竞争。 |
| **[58] WorldExplorer** | 基于 **自回归视频轨迹生成** + **场景记忆** + **碰撞检测**，将 360°全景图像扩展为 **可自由导航的 3D 场景**，并通过 **3D Gaussian Splatting** 融合多视角。 |
| **[61] RadarSplat** | 将 **Gaussian Splatting** 与 **雷达噪声建模** 结合，可在噪声丰富的自动驾驶雷达数据上实现 **+3.4 dB PSNR / 2.6× SSIM** 的合成，并提升几何重建精度 40 %。 |
| **[84] Diff2Flow** | 将 **Diffusion** 与 **Flow‑Matching** 对齐（时间步重新标度、插值对齐），实现 **零额外开销** 的 FM 微调，兼顾高效推理与生成质量。 |

**趋势**：  
- **高分辨率
