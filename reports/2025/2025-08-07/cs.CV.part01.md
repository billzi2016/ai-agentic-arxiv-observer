# 2025-08-07 · cs.CV · Part 1/1

> 论文数：112 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑08‑07 cs.CV 日度研究动态报告**  
（共112篇论文，按技术主题归类，分别给出核心贡献、方法亮点、实验任务与评测概况，并在每个方向进行共性概述与差异化分析）

---

## Ⅰ 整体概览

本日的 cs.CV 章节呈现了 **四大热点**：

| 热点 | 主要技术趋势 | 代表性方向 |
|------|---------------|------------|
| **1️⃣ Vision‑Language 与 Prompt/Adapter 进化** | Masked‑image‑modeling、Modality‑separation、Region‑aware对齐、LoRA / LoRA‑style adapters 赋能跨模态零/少样本适配 | ProMIM、Unified Modality Separation、RegionMed‑CLIP、MCDRL、AdaFusion、AdaFusion、Textual‑Guided Task Adaptation、Prompt‑Guided Inference等 |
| **2️⃣ 3D/点云渲染与稀疏视角** | 不确定性‑导向权重、可微分 dropout、稀疏视图高效 Gaussian Splatting、紧凑特征场、频域 Gabor 结构 | UGOD、CF3、3DGabSplat、UGOD、CF3、GAP、GAP 等 |
| **3️⃣ 少样本 / 增量 / 连续学习** | 前向兼容、Margin‑Penalty、Adapter‑merge、双阶段蒸馏、记忆重构、图谱对齐 | SMP、DecoupleCSS、CRAM、AHDMIL、Sculpting Margin Penalty、Continual Video CL (CRAM) 等 |
| **4️⃣ 多模态大模型在** **医学/遥感/安全/生成** **的细分应用** | 领域对抗、因果介入、结构化 Prompt、跨模态检索、对抗遮挡、防御、快速压缩 | AdvDINO、MCDRL、RegionMed‑CLIP、AU‑IQA、SCSSIM、PhysPatch、Physical Adversarial Camouflage、SODEC、SGDFuse、UNCAGE、WeTok、Flu‑Makeup、AdaFusion 等 |

这些方向相互交叉（如 **医学图像** 同时使用 **VLM‑prompt**、**自监督** 与 **因果推理**；**3D Gaussian Splatting** 与 **稀疏视图** 结合实现 **低成本高质量渲染**），说明当前 CV 研究正向 **跨模态、跨任务、跨域** 的统一化、轻量化与实用化方向聚拢。

---

## Ⅱ Vision‑Language 模型（VLM）与 Prompt/Adapter 系列进展

### 2.1 共性技术脉络

| 核心技术 | 目的 | 典型实现 | 关键创新点 |
|----------|------|----------|------------|
| **Mask‑based条件 Prompt 生成** | 通过局部视觉遮挡获得更鲁棒的条件向量，缓解传统 CoOp/CoCoOp 对已知类的过拟合 | **ProMIM**（论文 1） | 只遮挡 **可见** Patch，保持几乎 **零额外计算**；可即插即用于任意 VLM‑Prompt 框架 |
| **Modality‑separation + Ensemble** | 明确分离“模态特有” 与 “模态共享” 表征，提升 UDA/跨域零样本效果 | **Unified Modality Separation**（论文 9） | ① 模态分离网络 + ② 任务期间 **自适应权重**；提出 **Modality Discrepancy metric** 对样本进行三类划分 |
| **Region‑aware对齐** | 传统 VLM 用全局嵌入忽略局部病灶，导致医学/遥感任务泛化差 | **RegionMed‑CLIP**（论文 43） | ROI‑Processor + **Progressive hierarchical contrastive training**；构建 **MedRegion‑500k** 大规模 *区域* 文本配对 |
| **因果驱动的域适应** | 通过显式建模 **confounder**（成像设备、工艺等）实现医学分割跨域鲁棒 | **MCDRL**（论文 13） | 使用 CLIP 文本 Prompt 构造 **confounder dictionary**；引入 **Causal Intervention Net** 对抗 domain‑specific 变异 |
| **Prompt‑guided Test‑time Adaptation** | 无需重新训练，只在 **测试时** 通过可学习的 prompt 或 adapter 动态调节 | **Textual & Visual Guided Task Adaptation**（论文 38） | 引入 **Task‑Specific Attention Adapters (TSAA)** + 双向对齐 **VVEA / TVEA**；在 1‑shot、5‑shot CD‑FSS 均取得显著提升 |
| **LoRA/Adapter‑based Fast Adaptation** | 以 **低秩增量** 方式对大模型进行快速微调，兼顾 **不忘记** 与 **新类学习** | **SMP**（论文 25） / **AG‑ReID**（论文 11） / **PoseGen**（论文 24） | **Margin‑aware Adapter Merge (MIAM)**、双指导机制、在生成式视频中使用 **In‑Context LoRA** 注入外观 |

> **整体趋势**：从“**冻结大模型只调 Prompt**” → “**轻量 Adapter / LoRA + 局部特征增强**”，并逐步加入 **不确定性估计、因果干预、跨模态组合**，实现 **zero‑shot→few‑shot→task‑specific** 的平滑迁移。

### 2.2 代表性工作逐篇速评

| 编号 | 论文 | 任务/场景 | 方法亮点 | 实验关键 |
|------|------|-----------|----------|-----------|
| 1 | **ProMIM** | VLM 零/少样本分类 | 将 **Masked Image Modeling** 融入 CoOp/CoCoOp，生成 **instance‑conditioned prompts**；仅对可见 patch 进行 masking，几乎不增加 FLOPs | 在 ImageNet‑R、CIFAR‑100 等多 dataset 上显著提升 zero‑shot/5‑shot 表现 |
| 9 | **Unified Modality Separation** | Unsupervised Domain Adaptation (UDA) | 通过 **modality‑specific / invariant 分支** 解耦；**Modality Discrepancy metric** 自动划分样本；**Prompt‑tuning**实现 9% 性能提升、9× 运算加速 | 在 Office‑Home、DomainNet 等 benchmark 验证 |
| 11 | **AG‑ReID** | Occluded Person Re‑ID | 利用 **VLM 天然属性抽取** 生成 **属性伪标签**；双重引导（全局+属性）融合 | 在 MSMT‑17、Occluded‑Duke 等数据集取得 SOTA |
| 13 | **MCDRL** | 医学图像分割的域泛化 | ① CLIP + 文本 Prompt 构建 **confounder dictionary** ② **Causal Intervention Net** 抑制 domain‑specific 噪声 | 在 MSD‑Lung、LiTS 等多源数据集均显著优于基线 |
| 43 | **RegionMed‑CLIP** | 医学图像检索/分类/VQA | **ROI‑Processor** 融合局部与全局；大规模 **MedRegion‑500k** 供跨模态对齐训练 | 在 MIMIC‑CheXpert、RadImageNet 上实现显著提升 |
| 35 | **SPEX** | 光谱遥感土地覆盖提取 | 构建 **SPIE** instruction‑following dataset，将 **spectral indices** 以文本方式注入 LLM；多尺度特征聚合 + token condensation | 在 5 大多光谱公开 dataset 中均领先 2‑4% |
| 38 | **Textual & Visual Guided Task Adaptation** | Source‑Free Cross‑Domain Few‑Shot Segmentation | **TSAA** + **VVEA/TVEA** 双对齐，无需源数据；使用 CLIP 预训练特征 | 在 4 个跨域 FSS benchmark 上 1‑shot +2.18%、5‑shot +4.11% 改进 |
| 57 | **CT‑GRAPH** | CT 报告生成 | **Hierarchical Graph Attention** 将器官级、系统级、全局患者上下文结构化 | 在 CT‑RATE 上 F1 提升 7.9% |
| 55 | **PriorRG** | 胸片报告生成 | **Prior‑guided Contrastive Pre‑training** + **Prior‑aware Coarse‑to‑Fine Decoding** 捕捉病史与前一张片的时序信息 | 在 MIMIC‑CXR、MIMIC‑ABN 中分别提升 BLEU‑4 3.6% / BLEU‑1 5.9% |
| 59 | **UNCAGE** | Masked Generative Transformer 文本‑图像对齐 | **对比注意力引导** 先解码最具对象语义的Token，提升属性绑定 | 在 COCO‑Captions、MS‑COCO Retrieval 中显著提升 |
| 63 | **FIxLIP** | Vision‑Language 相似度可解释性 | 采用 **Weighted Banzhaf Interaction** 计算二阶交互，超越传统 Shapley；提供 **Interaction‑based指向性评估** | 在 MS‑COCO、ImageNet‑1K 上解释质量更高 |

> **创新点对比**：  
> - **ProMIM** 侧重 **视觉自监督**（MIM）提升 Prompt 鲁棒性；  
> - **Unified Modality Separation** 与 **RegionMed‑CLIP** 均从 **模态差异** 入手，但前者聚焦 **表征分离与融合权重**，后者聚焦 **局部 ROI 对齐**；  
> - **MCDRL** 将 **因果推断** 与 VLM 融合，首次在医学分割中使用 **因果干预** 消除成像 confounder。  

---

## Ⅲ 动态图像与视频理解（场景图、跟踪、姿态、动作生成）

| 方向 | 关键论文 | 任务 | 方法创新 | 实验亮点 |
|------|----------|------|----------|----------|
| 动态场景图（DSGG） | **TRKT**（论文 2） | 弱监督视频场景图生成 | **Relation‑aware knowledge mining** + **Inter‑frame attention augmentation** 利用光流；**Dual‑stream Fusion** 融合外部检测 | 在 **Action‑Genome** 上刷新 SOTA |
| 视频追踪 + 语言 | **ReasoningTrack**（论文 39） | 长时序视觉‑语言追踪 | 基于 **Qwen2.5‑VL** 的 **Chain‑of‑Thought 生成** + 强化学习 **GRPO** 进行语言迭代 | 在新 **TNLLT** 长时序基准上显著超越 20 传统追踪器 |
| 姿态驱动长视频生成 | **PoseGen**（论文 24） | 单张参考 + 驱动视频 → 长时段人物视频 | **In‑Context LoRA** 注入外观；**Segment‑interleaved** 生成+KV‑cache 共享背景 | 33 h 小数据集上在身份保真、姿态准确度上领先 |
| 跨物种运动生成 | **X‑MoGen**（论文 31） | 文本驱动 **人/动物** 动作生成 | 双阶段 **canonical T‑pose priors** + **Morphology‑consistency**；构建 **UniMo4D** 115 类 119k 动作数据 | 在 Seen/Unseen 物种上均优于 SOTA |
| 视频连续学习（记忆压缩） | **CRAM**（论文 12） | 视频 CL（rehearsal） | **压缩视觉代码** + **滚动缓冲**；在线压缩/刷新机制 | 在 **EpicKitchens‑100 / Kinetics‑700** 2 GB 内存下超越所有基准 |
| 视频生成/编辑 | **FLUX‑Makeup**（论文 22） | 化妆迁移 | 基于 **FLUX‑Kontext** 的 **RefLoRAInjector**，无额外人脸控制模块 | 新生成数据集质量领先，实验验证在多样场景下保持 identity |
| 跨模态大模型安全 | **PhysPatch**（论文 32） | MLLM‑基 Autonomous Driving 对抗贴片 | **语义 mask 初始化** + **SVD‑local alignment** + **Potential‑field refinement** | 对多种开源/商业 MLLM 可实现 20%+ 目标导向攻击提升 |
| 视频目标分割（开放世界） | **HOW‑Seg**（论文 4） | 开放世界点云分割 | **Human‑in‑loop prototype** 直接在查询上构造；**层次原型消歧** + CRF 优化 | 1‑click / 5‑shot 设定下匹配/超越 GFS‑Seg |
| 多视角相机视图生成（自动驾驶） | **ArbiViewGen**（论文 41） | 任意视角道路图像生成 | **Feature‑Aware Adaptive View Stitching** + **Cross‑View Consistency SSL** | 只需多摄像头＋位姿，无额外深度信息，生成质量保持几何一致 |
| 多域姿态跟踪 | **Head Anchor**（论文 73） | 密集行人跟踪 | 融合检测回归/分类分支特征 + **头部关键点** 作为 anchor；**迭代卡尔曼滤波** | 在 MOT17、CrowdHuman 中提升 ID‑Switch ~30% |

> **技术演化**：从 **弱监督关系挖掘**（TRKT） → **语言推理循环**（ReasoningTrack） → **LoRA‑in‑Context 动态调优**（PoseGen） → **跨种类统一运动表示**（X‑MoGen），显示了 **多模态、时序推理与轻量可调的深
