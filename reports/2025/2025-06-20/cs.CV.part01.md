# 2025-06-20 · cs.CV · Part 1/1

> 论文数：66 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑20 cs.CV 研究动态报告  

> **数据来源**：当天 arXiv cs.CV 板块共 66 篇论文（标题+摘要）。  
> **撰写原则**  
> - 全文中文，专有名词、模型、数据集、方法名称均保留原英文。  
> - 仅依据摘要内容，不进行任何未出现的推断。  
> - 按技术主题划分，先概述共性，再逐篇指出创新点、实验场景和主要实验结果。  
> - 为非专业读者提供简要科普解释，帮助理解核心贡献。  

---

## Ⅰ 热点方向概览  

| 方向 | 涉及篇数 | 关键技术关键词 | 代表性工作 |
|------|----------|----------------|------------|
| 多模态大模型 & 视觉‑语言模型（LVLM） | 10 | CLIP、Learngene、内部特征调制、跨模态对齐、专家模型聚合 | **MM‑LG**、**LaVi**、**FOCUS**、**MEXA**、**UniFork** |
| 合成数据、文本/噪声设计 & 生成模型安全 | 7 | 合成 caption、噪声‑注意力、跨模型检测、Forensic‑augmentation | **How to Train your Text‑to‑Image Model**、**NASA‑Swin**、**Seeing What Matters** |
| 图像/视频生成、编辑与合成 | 7 | Diffusion、Anchor‑point diffusion、Hybrid history conditioning、视频头部置换 | **Assembler**、**Hunyuan‑GameCraft**、**Controllable One‑Shot Video Head Swapping** |
| 图像恢复/超分辨率（统一恢复） | 6 | Degradation diffusion、连续流、量化蒸馏、实时 SR | **Defusion**、**ResFlow**、**PQCAD‑DM**、**RealSR‑R1** |
| 红外‑可见图像融合 & 深度‑估计对抗 | 5 | 文本语义引导、隐式神经表示、间隔结构、弱对齐 | **TeSG**、**INRFuse**、**DepthVanish**、**CoDAF** |
| 表征、特征对齐与检索 | 6 | PCA vs SVD、实例级描述符、共视推理、结构化对齐 | **A Comparative Analysis of PCA and SVD**、**Class‑Agnostic Instance‑level Descriptor**、**Co‑VisiON** |
| 医疗影像多模态 & 可解释 AI | 7 | Learngene、概念‑不确定性、文本驱动分割、医学 CoT | **Uncertainty‑Aware Information Pursuit**、**TextBraTS**、**Chiron‑o1** |
| 新基准与数据集 | 6 | OOD‐benchmark、月球定位、协同 3D 占用、土壤颗粒、胚胎可行性 | **LAION‑C**、**LunarLoc**、**AQUA20** |
| 机器人感知、定位与导航 | 5 | Transformer‑parking、深度‑无 6D 位姿、视觉‑语言导航 | **ParkFormer**、**RGBTrack**、**VLN‑R1** |
| 其他应用（体育、RF、草坪、工程图等） | 7 | LLM‑动作检测、RF 指纹、水印、工程图解析、挥杆识别 | **Do We Need Large VLMs for Spotting Soccer Actions**、**Dynamic Watermark Generation**、**Learning golf swing signatures** |

---

## Ⅱ 代表性工作深度解读  

### 1️⃣ 多模态大模型与 LVLM  

| 论文 | 核心贡献 | 方法亮点 | 场景/数据集 | 实验结论 |
|------|----------|----------|--------------|----------|
| **Extracting Multimodal Learngene in CLIP (MM‑LG)** | 通过 **multimodal block** 抽取 CLIP 中的 **Learngene**，实现跨尺度、跨模态的高效迁移。 | 将 **multimodal** 与 **unimodal** 块加权求和，生成通用组件；仅保存 25% 参数、预训练成本降低 2.8 倍。 | Oxford‑IIIT PET、Flickr30k 等下游视觉‑语言任务。 | 在上述数据集上比传统 Learngene 提升 +3.1%~+4.13%，接近或超越完整预训练‑微调基线。 |
| **LaVi: Efficient Large Vision‑Language Models via Internal Feature Modulation** | 通过在 LLM **LayerNorm** 参数中注入视觉‑条件 **δ**，实现 **vision‑language 融合**，不扩张 token 序列。 | **Vision‑conditioned deltas** 直接调制语言隐藏状态；显著降低 FLOPs（+94%）和显存（‑50%）。 | 15 个图像/视频基准（包括 VQ‑A、VQA、视频问答）。 | 与 LLaVA‑OV‑7B 比，推理速度提升 3.1×，保持或提升 SOTA 多模态表现。 |
| **Language‑driven Description Generation and Common Sense Reasoning for Video Action Recognition** | 将语言模型的 **common‑sense** 先验引入视频动作识别，用 **描述生成** 与 **概念推理** 辅助视觉判别。 | 三阶段：① **上下文摘要**（候选物体、活动）；② **描述生成**（基于 auxiliary prompts）；③ **多模态识别头** 融合视觉与文本。 | Action Genome、Charades（单目、遮挡严重）。 | 在两数据集上显著提升，证明语言‑驱动的常识推理对遮挡视频识别的价值。 |
| **FOCUS: Unified Vision‑Language Modeling for Interactive Editing Driven by Referential Segmentation** | 将 **分割感知** 与 **对象级编辑** 端到端统一，使用 **MoVQGAN** 视觉 tokenizer 生成离散视觉 token。 | **双分支视觉编码器** + **渐进多阶段训练**，分割掩码同时参与生成解码器的空间条件。 | 3 项核心任务：多模态理解、referring 分割、可控图像编辑。 | 通过联合优化，显著提升分割精度与编辑质量，超越分离模型的组合基线。 |
| **MEXA: Towards General Multimodal Reasoning with Dynamic Multi‑Expert Aggregation** | **训练‑free** 框架，依据输入模态与任务自动挑选并聚合 **专家模型**（每个专家负责特定模态‑任务对），再用 **Large Reasoning Model** 做最终推理。 | 动态 **expert selection + aggregation**，保持解释性且无需额外微调。 | 视频推理、音频推理、3D 理解、医学 QA 等多模态基准。 | 在所有基准上均超越强基线，展示专家驱动的多模态推理可行性。 |
| **UniFork: Exploring Modality Alignment for Unified Multimodal Understanding and Generation** | 揭示 **理解任务** 与 **生成任务** 在 **模态对齐趋势** 上的根本冲突：前者深层对齐逐层增强，后者前层对齐、深层去对齐。提出 **Y‑shape** 结构，浅层共享、深层分支。 | **浅层共享 + 深层分支** 抑制任务干扰，实现统一模型兼顾两类任务。 | 视觉‑语言理解与图像生成的多任务基准。 | 通过系统消融验证，UniFork 在两类任务上均达到或超越单任务专用模型。 |
| **Chiron‑o1: Igniting Multimodal Large Language Models towards Generalizable Medical Reasoning via Mentor‑Intern Collaborative Search** | **Mentor‑Intern Collaborative Search (MICS)**：教师模型提供初始推理，若干实习模型继续生成，最终用 **MICS‑Score** 选取最佳路径，形成 **MMRP** 医疗 CoT 数据集。 | 基于 **mentor‑intern** 双层搜索，实现高质量医学链式思考数据；随后用 **curriculum learning** 训练 **Chiron‑o1**。 | 多任务医学 VQA、医学推理基准。 | 在全部医学推理基准上取得 SOTA，验证 CoT 数据质量对医学 MLLM 的关键作用。 |
| **With Limited Data for Multimodal Alignment, Let the STRUCTURE Guide You** | 在 **仅十几万配对样本**（<1% 常规规模）条件下，对齐 **预训练单模态** 编码器；提出 **STRUCTURE** 正则保持潜空间邻域几何；对齐 **相似层**（而非最后一层）。 | 两大技巧：① **结构保持正则**，② **最高相似层对齐**，显著提升少样本对齐效果。 | 24 个 zero‑shot 图像分类 & 检索基准。 | 平均提升 51.6%（分类）和 91.8%（检索），证明少样本多模态对齐的可行性。 |
| **TextBraTS: Text‑Guided Volumetric Brain Tumor Segmentation** | 第一个公开 **体积级**（3D）医学图像‑文本配对数据集 **TextBraTS**，并提出 **跨模态注意力** 基线。 | 通过 **sequential cross‑attention** 将自然语言提示融合到 3D 分割网络；系统评估多种融合策略。 | 基于 BraTS2020 的 3D MRI + 文本报告。 | 融合文本后分割准确率显著提升，证明文本信息对医学分割的增益。 |
| **Uncertainty‑Aware Information Pursuit for Interpretable and Reliable Medical Image Analysis** | 在 **Variational Information Pursuit (V‑IP)** 上加入 **概念层不确定性**，分别提出 **EUAV‑IP**（遮蔽不确定概念）与 **IUAV‑IP**（将不确定性融入查询策略）。 | 通过 **概念不确定性掩码** 或 **隐式不确定性加权**，实现更紧凑、更可靠的解释。 | 5 大医学影像数据集（皮肤镜、X‑ray、超声、血细胞）。 | IUAV‑IP 在 4/5 数据集上取得 SOTA，解释更简洁（概念数更少），提升临床可信度。 |

> **科普小结**：这些工作共同聚焦 **如何让大模型在视觉‑语言、跨模态、跨任务之间高效协同**。核心思路大多围绕 **“在不破坏原有模型结构的情况下，实现信息的紧凑、精准、可解释的融合”**（如内部特征调制、跨层对齐、专家聚合），并在真实数据集上展示了 **参数/算力显著下降** 的同时保持或提升性能。

---

### 2️⃣ 合成数据、噪声设计 & 生成模型安全  

| 论文 | 主要创新 | 关键实验/结果 |
|------|----------|----------------|
| **How to Train your Text‑to‑Image Model** | 系统评估 **synthetic caption** 设计对文本‑图像生成质量的影响；对 **密集 vs 随机** 长度、分布偏差进行消融。 | 密集高质量 caption 提升文本对齐但牺牲美学/多样性；随机长度则在美学/多样性上取得平衡；不同 caption 分布显著改变模型输出偏差。 |
| **Noise‑Informed Diffusion‑Generated Image Detection with Anomaly Attention** | 观察到 **噪声模式** 在不同 diffusion 生成图像间保持相似，提出 **NASA**（Noise‑Aware Self‑Attention）捕捉异常噪声；将噪声与 RGB 融合形成 **cross‑modality embedding**。 | 将 NASA 融入 **Swin‑Transformer**（NASA‑Swin）后，对未见 diffusion 模型的检测达到 SOTA，证明噪声特征的强泛化。 |
| **Seeing What Matters: Generalizable AI‑generated Video Detection** | 引入 **forensic‑oriented wavelet augmentation**，用低频/高频替换诱导模型学习 **低层次伪造特征**；只使用单一生成模型训练集即可泛化到多种未见模型（如 NOVA、FLUX）。 | 在仅用单一生成模型训练的情况下，对全新模型的检测精度提升显著，显著优于现有检测器。 |
| **Loupe: A Generalizable and Adaptive Framework for Image Forgery Detection** | **Patch‑aware分类器 + 条件查询分割** 双头结构；利用 **伪标签‑驱动的测试时自适应**（patch‑level 监督）提升跨分布鲁棒性。 | 在 DDL 数据集上夺得 IJCAI‑2025 Deepfake 检测与定位挑战第一名（整体得分 0.846）。 |
| **Do We Need Large VLMs for Spotting Soccer Actions?** | 彻底摒弃视觉输入，仅使用 **LLM** 处理 **专家解说文本**（三位 LLM 分别负责 outcome、excitement、tactics）进行足球事件定位。 | 在不使用任何视频计算的前提下，性能逼近最先进的视频基线，验证文本信息在体育动作检测中的潜力。 |
| **Few‑Shot, Now for Real: Medical VLMs Adaptation without Balanced Sets or Validation** | 设定 **不平衡、无验证** 的现实适配情境；提出 **线性探针自适应**（视觉+文本加权）作为训练‑免费基线。 | 在多模态医学任务上，新基线经常优于传统 few‑shot
