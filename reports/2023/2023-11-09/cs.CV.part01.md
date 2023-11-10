# 2023-11-09 · cs.CV · Part 1/1

> 论文数：60 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑11‑09 **Computer Vision (cs.CV) 当日研究动态报告**  
**共 60 篇论文**（第 1/1 部分）  

> **报告结构**  
> 1️⃣ 热点方向概览  
> 2️⃣ 代表性工作（每个方向挑选 2–3 篇）  
> 3️⃣ 关键创新方法细析（方法要点、技术亮点、实验设置）  
> 4️⃣ 趋势与展望（数据、模型、评价）  
> 5️⃣ 全文论文清单（题目、核心贡献、任务场景、主要数据集、实验结论）  

> **撰写原则**  
> - 完全依据摘要，不做臆测或补充。  
> - 所有专有名词、模型、数据集名称均保留英文原词。  
> - 兼顾学术严谨与科普可读，使非专业读者也能把握要点。  
> - 信息密度高，每句话均含实质信息。  

---

## 1️⃣ 热点方向概览

| 序号 | 热点方向 | 关注子任务 | 代表性论文 |
|------|----------|------------|------------|
| ① | **遮挡下的人体/姿态估计与轮廓提取** | 人体轮廓（silhouette）恢复、关节点预测、姿态引导 | POISE、SADI‑NET、TransReg、POISE、SCAAT（可解释性） |
| ② | **医学影像分割、检测与分析** | 病灶分割（息肉、肺部、骨骼、血管等）、多视角检测、姿态估计、血管方向估计 | ScribblePolyp、SCAAT、OW‑SLR、TransReg、DeepDeWedge、SIRE、GIPCOL、PolyMaX、BrainNetDiff、Intelligent Cervical Spine Fracture Detection、Whole‑body detection at range、CT‑PA肺栓检测 |
| ③ | **低算力/量化/加速技术** | 4‑bit/3‑bit 量化、边缘部署、加速模块、LoRA‑加速、GAN 指纹 | Reducing the Side‑Effects of Oscillations in Training of Quantized YOLO Networks、LCM‑LoRA、Robust Retraining‑free GAN Fingerprinting、DONUT‑hole |
| ④ | **弱监督、少标注、跨模态自监督** | scribble、伪标签、对比学习、物理先验、跨模态蒸馏 | ScribblePolyp、Self‑Similarity Prior Distillation (SSPD)、FireMatch、Active Mining Sample Pair Semantics (AMSPS)、Object‑centric Cross‑modal Feature Distillation、Window Attention is Bugged、SCAAT、SAMVG |
| ⑤ | **多模态/视觉‑语言/音视频融合** | 音频‑视觉显著性、音视频火焰检测、视觉‑语言推理、音频‑视频同步、时序多模态自动回归、跨视角乳腺影像 | Audio‑visual Saliency for Omnidirectional Videos、FireMatch、Multi‑Modal Gaze Following、Mirasol3B、AVS‑ODV、L‑WaveBlock、Vision‑Encoder‑Decoder for AI Coaching |
| ⑥ | **大模型、扩散、控制、可解释性** | 控制‑Net、工具使用、文本‑驱动 3D/2D 生成、Diffusion 加速、解释性强化训练 | Control3D、ControlStyle、3DStyle‑Diffusion、u‑LLaVA、L‑WaveBlock、SCAAT、L‑WaveBlock、L‑WaveBlock、LCM‑LoRA |
| ⑦ | **数据集、评测基准与新任务** | 长时序动物再识别、空间姿态、事件相机、舆情评估、船体姿态估计 | SeaTurtleID2022、SPADES、VoxNeRF、GIPCOL、PolyMaX、HierNet、AD‑2023（Face PAD） |
| ⑧ | **解释性、可解释 AI 与安全** | Saliency‑map 噪声消除、GAN‑指纹、跨视角对齐、模型意图分析 | SCAAT、Robust Retraining‑free GAN Fingerprinting、TransReg (auto‑registration)、Window Attention is Bugged、Are “Hierarchical” Visual Representations Hierarchical? |

> **总体印象**：当日的论文聚焦在**“弱标注/自监督 + 多模态融合”**的组合趋势，尤其在医学影像、人体姿态与遮挡恢复、低算力部署三个方向交叉出现大量创新。与此同时，**大模型的加速、控制和工具化**（如 LCM‑LoRA、Control3D、u‑LLaVA）以及**事件相机、光场/NeRF 的几何提升**也呈现活跃。

---

## 2️⃣ 代表性工作（每个热点挑选 2–3 篇）

### 2.1 遮挡下的人体轮廓与姿态（①）

| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **POISE** (Rohit et al.) | 首个**自监督融合框架**，将 2D 姿态预测与分割轮廓相结合，显著提升遮挡情况下的人体 silhouette 提取。 | 1) 先用常规分割模型得到初始轮廓；2) 用 2D pose 网络提供关节点坐标；3) 通过自监督的交叉校正实现两者互补；4) 完全不依赖像素级标注。 | 在公开遮挡数据集上对比多种基线，提升 silhouette IoU；在下游 **gait recognition** 中也得到性能提升。 |
| **SADI‑NET** (Sun et al.) | 引入 **空间注意力‑分布集成** 的三模块（RFM、SFM、DLM）提升人体关键点定位，尤其在遮挡、光照、交叠场景。 | 1) RFM 融合膨胀残差块+注意力扩大感受野；2) SFM 融合全局与局部注意力；3) DLM 基于残差对数似然（RLE）学习 heatmap 的分布权重。 | 在 MPII、LSP 两大基准上取得 **92.10%**（MPII）最高记录，突破现有 Hourglass 系列。 |
| **TransReg** (Zhang et al.) | **跨视图 Transformer** 用于双视角乳腺 X‑ray（CC 与 MLO）自动配准并提升肿块检测。 | 1) 采用 Siamese Faster‑RCNN 提取 RoI；2) **Cross‑Transformer**（跨视图注意力）直接建模两视角 RoI 的对应关系，兼作自动配准模块；3) 采用 Swin‑Transformer 作为特征 backbone。 | 在 DDSM 与 VinDr‑Mammo 两大公开乳腺数据集上，FAIR‑FPR=0.5 时 **Recall 83.3% / 79.7%**，显著高于已有 CAD 系统。 |

### 2.2 医学影像分割、检测与分析（②）

| 论文 | 核心贡献 | 方法亮点 | 主要数据集 & 实验 |
|------|----------|----------|-------------------|
| **ScribblePolyp** | **scribble‑监督**（仅两条线标注）实现结肠息肉分割，降低标注成本。 | 双分支一致性：① 变换一致性对齐 → 缩小不同几何变换下的预测差；② 亲和传播 → 软标签扩展到未标注像素；无需 teacher‑模型或移动平均伪标签。 | SUN‑SEG 数据集上 Dice **0.8155**，经自训练可提升 1.8%。 |
| **OW‑SLR** | 将 **半局部重叠窗口** 引入隐式神经表示（INR），实现任意分辨率 OCT‑A 图像上采样。 | 通过坐标点的**半局部区域**信息预测 RGB，克服传统仅四点采样导致的细节丢失；在 OCT500 上超越最新 SOTA；对糖尿病视网膜疾病分类同样有提升。 | OCT‑A 图像（OCT500），对健康/疾病分类均有提升。 |
| **DeepDeWedge** | **自监督** 同时去噪 + 重建 **缺失楔**（missing wedge）在 Cryo‑ET 体积。 | 仅对 2D 投影使用自监督重建损失，无需任何 ground‑truth 3D；训练过程中直接拟合投影。 | 在 Cryo‑ET 数据上对比传统 FBP，提升对比度且噪声更低。 |
| **Intelligent Cervical Spine Fracture Detection** | 两阶段框架：① 用 Global Context Vision Transformer 检测是否有颈椎；② 用 YOLOv8 精确定位骨折。 | 融合 **图像 + 元数据**（slice 位置信息）；YOLOv8 在检测准确率上优于 YOLOv5。 | 实验显示比单一分类模型提升显著，帮助放射科医生减负。 |
| **BrainNetDiff** | 首个 **多模态扩散‑生成** 框架，用 **条件潜在扩散模型** 从 fMRI 时间序列生成结构/功能脑网络。 | 多头 Transformer 编码 fMRI → 条件 latent diffusion 生成图结构；使用 **fusion attention** 融合结构与功能信息。 | 在公开健康/疾病数据集上，在下游疾病分类任务中显著提升准确率。 |
| **SIRE** | **尺度不变、旋转等价** 的血管方向估计模型。 | 基于 **GEM‑CNN** 在多尺度球面网格上并行处理；使用 **SO(3) 等价** 与 **近似尺度共享**；通过最大化函数实现跨尺度融合。 | 在 VMR、ASOCA、AAA 三套血管数据集上均取得更高方向估计精度，且可迁移至未见尺度的血管。 |
| **Whole‑body Detection, Recognition and Identification at Altitude and Range** | 端到端系统实现 **500 m、50°俯仰** 下人体全身检测、识别、ID。 | 1) 在大规模通用数据上预训练检测器；2) 迁移至 BRIAR 数据集；3) 采用高分辨率特征 + 深度特征提取进行识别。 | F1 **98.29% (IoU=0.7)**；Rank‑20 识别 **75.13%**，在长距离/大俯仰场景创下新纪录。 |

### 2.3 低算力/量化/加速（③）

| 论文 | 核心贡献 | 方法亮点 | 实验结果 |
|------|----------|----------|----------|
| **Quantized YOLO Oscillation Reduction** | 揭示 **Straight‑Through Estimator (STE)** 在 YOLO 系列低位（3/4‑bit）量化训练中产生**振荡**，导致性能不佳。 | ① 引入 **EMA** 更新权重；② **QC（Quantization Correction）**：在标准 QAT 后进行单 epoch 纠正，消除振荡误差。 | 在 COCO 上对 YOLO5/YOLO7 的 3‑bit、4‑bit 量化均提升约 2‑4% mAP，兼容检测与分割任务。 |
| **LCM‑LoRA** | 将 **Latent Consistency Model (LCM)** 与 **LoRA** 结合，实现 **Stable‑Diffusion** 系列（SD‑V1.5、SSD‑1B、SDXL）**即插即用** 加速。 | 只需在 LoRA 参数上进行 LCM 蒸馏，形成 **LCM‑LoRA** 插件；无需重新训练原始模型即可加速。 | 与 DDIM、DPM‑Solver 相比，显著降低采样步数且保持或提升图像质量；可直接在任意 Fine‑tuned SD 模型上使用。 |
| **Robust Retraining‑free GAN Fingerprinting** | 提出 **Personalized Normalization (PN)** 层，使生成式对抗网络在 **不重新训练** 的前提下嵌入不同指纹。 | PN 参数由轻量 **ParamGen Net** 根据指纹生成；同步训练 **watermark decoder** 解码；实现 **feed‑forward** 即可切换指纹。 | 在多种模型攻击（模型剪枝、参数扰动、图像压缩）下保持高指纹检测率，优于现有水印方案。 |
| **DONUT‑hole** | 通过 **知识蒸馏 + 剪枝** 将原始 **DONUT** OCR‑free 文档理解模型稀疏化 54%。 | 采用 **centered kernel alignment (CKA)** 评估表示相似度（0.79），保证功能几乎不变。 | 在 KIE（关键信息提取）任务上保持原始精度，显著降低显存/计算需求。 |

### 2.4 弱监督、跨模态自监督（④）

| 论文 | 核心贡献 | 方法亮点 | 数据/实验 |
|------|----------|----------|----------|
| **SSPD** | 首个利用 **心率自相似性先验** 的 **无监督 rPPG** 框架。 | 1) 物理先验增强的 Augmentation；2) **Self‑Similarity‑aware Network** 捕获心率时间序列的自相似模式；3) **层次自蒸馏** 将自相似特征从粗到细逐层传递。 | 在公开 rPPG 基准上，未使用任何标签即可匹配甚至超越监督 SOTA，且推理时 **计算最轻**。 |
| **FireMatch** | **半监督视频火焰检测**，结合 **一致性正则** 与 **对抗分布对齐**。 | - 对未标数据做弱/强增强，使用伪标签；- 通过跨集对抗生成跨域增强样本；- 引入 **fairness loss** 防止非火焰类别过度自信。 | 在两真实火灾视频数据集上分别达 **76.92%** 与 **91.81%** 准确率，优于目前所有半监督基线。 |
| **AMSPS** | **主动采样 + 层次强化学习 Loss**，改进 **图文匹配** 中负样本挖掘与语义探索。 | - **Adaptive Hierarchical Reinforcement Loss (AHRL)**：多模态主动学习模式，聚焦难负样本；- 挖掘未标注的潜在语义。 | 在 Flickr30K、MSCOCO 上刷新 SOTA，显著提升召回率与泛化。 |
| **Object‑centric Cross‑modal Feature Distillation** | 通过 **Slot‑Attention** 将事件相机特征分解为 **对象‑中心特征**，对齐 RGB‑teacher 与 Event‑student。 | 对象‑中心 **slot** 关注目标区域，降低稀疏事件的噪声影响；实现显著的性能提升（≈ 半差距）。 | 在合成 / 实际 Event‑camera 数据集上，学生模型 mAP 提升
