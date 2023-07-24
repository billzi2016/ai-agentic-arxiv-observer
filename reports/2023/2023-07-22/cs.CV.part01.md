# 2023-07-22 · cs.CV · Part 1/1

> 论文数：35 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑07‑22 cs.CV 当日研究动态报告  

**总体概览**  
本日 arXiv cs.CV 版块共收录 35 篇论文，涵盖 **医学影像多模态分析、医学/遥感图像分割、视觉‑语言模型、Transformer 与稀疏/剪枝、生成模型（GAN / Diffusion）在艺术与环境监测中的应用、点云/3D 生成与处理、视频理解与导航、以及算法可解释性与学习效率提升** 等多个热点。  
从整体上看，**“大模型+自监督/合成数据”**、**“跨模态/跨任务迁移学习”**、**“高效推理（稀疏、剪枝、网格化）”** 以及 **“生成模型在实际场景（医疗、遥感、艺术）中的落地”** 是本日最为突出的发展趋势。

---

## 1. 热点方向概述

| 方向 | 关注点 | 代表性技术/模型 | 主要任务/应用 |
|------|--------|------------------|---------------|
| **多模态医学预测 & 跨模态医学视觉‑语言** | 将组织学切片、基因组学、3D 结构等多源信息融为统一表征 | **PathOmics**（多模态 Transformer），**MIMIC‑Diff‑VQA**（图像差异图谱 + 知识图），**SCOL**（监督对比序回归） | 生存风险预测、医学 VQA、动脉钙化评分 |
| **医学图像分割与标注效率** | 数据稀缺、标注成本高、冷启动活跃学习 | **CCFV**（转移性评估框架），**COLosSAL**（冷启动 AL 基准），**Morphology‑inspired Gland Seg**（形态约束无监督），**Pl‑CUT‑Seg / Pl‑CUT‑Seg+**（合成+自监督），**FSDiffReg**（扩散引导配准） | 病灶分割、器官配准、活跃学习策略 |
| **视觉‑语言模型的鲁棒性与迁移** | Prompt‑tuning 对噪声标签的鲁棒性、Few‑shot 适配 | **Prompt Tuning for VL Models (CLIP)**，**YouTube‑VLN**（从 YouTube 家居视频学习导航） | 分类、导航、零样本提示 |
| **Transformer 与高效推理** | 参数量大、计算成本高、稀疏/剪枝技术探索 | **Sparse‑then‑Prune ViT**、**Learned Gridification**、**Patch‑wise Point Cloud Generation**（点云 Transformer） | 图像分类、点云生成、加速推理 |
| **生成模型在艺术、环境监测中的落地** | 通过合成数据或扩散‑GAN 提升质量、降低成本 | **GEM**（Stable Diffusion + SAM 检测玻璃），**StyleGAN2‑Ada + Diffusion**（Batik 图案），**InFusion**（零样本视频编辑），**Hyperspectral Macro‑Plastic Detection** | 玻璃检测、纹样生成、视频编辑、河流塑料监测 |
| **视频理解与时空推理** | 长时视频中的关键时刻/对象抽取、跨模态交互 | **STR / TranSTR**（时空合理化），**YouTube‑VLN**（路径‑指令对），**Continual Surgical VQLA**（知识蒸馏） | VideoQA、导航、手术辅助手段 |
| **点云/3D 场景建模** | 局部‑全局信息融合、可扩展生成 | **Patch‑wise Point Cloud Generation**、**Learned Gridification**、**Two‑stream Multi‑level Dynamic Point Transformer** | 两人互动识别、点云生成、点云处理加速 |
| **其他应用驱动** | 交通事故检测、红外温度估计、手写体颜色影响、ALS 诊断、跑者表现评估 | **Accident Detection Framework**, **Low‑cost IR Temperature Estimation**, **Color Modality Handwriting Study**, **Facial Point Graphs for ALS**, **X3D for Runner Performance** | 城市安全、热成像、文档识别、疾病早筛、体育评估 |

---

## 2. 代表性工作与细分解读

### 2.1 多模态医学预测与视觉‑语言

| 编号 | 论文 | 核心贡献 | 方法亮点 | 数据来源 & 实验 |
|------|------|----------|----------|----------------|
| 【1】 | **Pathology‑and‑genomics Multimodal Transformer for Survival Outcome Prediction** | 首次在结直肠癌生存预测中将 gigapixel 病理切片 (WSI) 与多种基因组特征（mRNA、拷贝数、甲基化）统一建模。 | - 基于 **Transformer** 的跨模态预训练捕获组织微环境与基因表达的内在交互。<br>- 预训练后支持 **单模态**（仅图像或仅基因）微调，实现数据高效利用。 | TCGA Colon & Rectum Cancer cohort；与最新多模态基线对比显示显著提升。 |
| 【7】 | **Expert Knowledge‑Aware Image Difference Graph Representation Learning for Difference‑Aware Medical VQA** | 提出全新 **胸片差异 VQA** 任务，要求模型比较当前与参考 X‑ray 并回答疾病与差异相关问句。 | - 构建 **多关系专家知识图**（解剖结构、语义、空间）以编码两张图像的差异；<br>- 基于图神经网络的答案生成。 | 新建 **MIMIC‑Diff‑VQA**（700k QA 对、164k 图像对）并在该数据集上显著超越同类方法。 |
| 【12】 | **SCOL: Supervised Contrastive Ordinal Loss for Abdominal Aortic Calcification Scoring** | 将 **AAC**（腹主动脉钙化）评分视为序回归，引入 **监督对比序损失** 来强化类别间的有序距离。 | - **DCOL** 框架在全局/局部双层对比学习中加入标签依赖的距离度量；<br>- 兼顾类间可分离性与类内一致性。 | 两个 VFA‑DXA 数据集；在高危 AAC 预测上的灵敏度/准确率均提升。 |

**共性**：均围绕 **跨模态/跨任务迁移**，利用大规模预训练模型的通用表征（Transformer、对比学习）并结合 **医学专有知识**（基因组、解剖结构、序列关系）实现更可靠的诊断/预测。  
**差异**：PathOmics 强调 **大尺度 WSIs 与基因组的联合预训练**，侧重 **生存预测**；MIMIC‑Diff‑VQA 关注 **图像差异的语义推理** 并构建 **大规模差异式 VQA 数据集**；SCOL 则在 **序列回归任务** 中创新对比损失，突出 **医学计量学** 需求。

---

### 2.2 医学图像分割、配准与标注效率

| 编号 | 论文 | 任务 | 方法核心 |
|------|------|------|----------|
| 【2】 | **Pick the Best Pre‑trained Model: Towards Transferability Estimation for Medical Image Segmentation** | 估计已有分割模型在新任务上的 **转移性**，指导模型选取 | **源‑无关 TE 框架**，综合 **类一致性** 与 **特征多样性**；对比多种 TE 基线显著更准。 |
| 【4】 | **Two‑stream Multi‑level Dynamic Point Transformer for Two‑person Interaction Recognition** | 通过 **点云** 表达两人交互 | **Interval Frame Sampling (IFS)** 快速抽帧；两流（局部空间 + 全局运动）Transformer；在 NTU‑RGB‑D‑60/120 子集上超越 SOTA。 |
| 【9】 | **Morphology‑inspired Unsupervised Gland Segmentation via Selective Semantic Grouping** | **无监督** 乳腺腺体分割 | 引入 **形态学先验** 自动生成子区域 proposals；**语义分组模块** 聚合子区域语义，显著提升 mIOU（+10.56%）。 |
| 【11】 | **COLosSAL: A Benchmark for Cold‑start Active Learning for 3D Medical Image Segmentation** | **冷启动** 主动学习基准 | 评估 6 种策略在 5 项 3D 分割任务（Medical Segmentation Decathlon）上的表现；发现预算对策略影响显著，仍未得到满意解。 |
| 【16】 | **Self‑Supervised and Semi‑Supervised Polyp Segmentation using Synthetic Data** | 基于 **合成** 数据的自/半监督息肉分割 | **Pl‑CUT‑Seg** 将合成图像经 Image‑to‑Image 翻译后与真实图像共同训练；**Pl‑CUT‑Seg+** 加入正则化缩小域差距；在公开基准上实现 SOTA。 |
| 【17】 | **FSDiffReg: Feature‑wise and Score‑wise Diffusion‑guided Unsupervised Deformable Image Registration for Cardiac Images** | 心脏 MRI **无监督配准** | 两大模块：<br>1. **FDG**：利用扩散模型多尺度特征引导位移场生成；<br>2. **SDG**：利用 **diffusion score** 保持拓扑；在 3D 心脏配准任务上获得细粒度变形。 |
| 【24】 | **Spatial Self‑Distillation for Object Detection with Inaccurate Bounding Boxes** | **噪标框** 条件下的目标检测 | **SPSD** 与 **SISD** 两级空间自蒸馏模块，利用空间位置信息提升 proposal 质量；在 COCO / VOC 噪标实验中刷新 SOTA。 |

**共性**  
- **数据稀缺** 是驱动：多篇工作通过 **无监督、合成、主动学习** 来降低标注需求。  
- **自监督/对比/扩散** 成为提升特征表达的关键手段（如【9】的形态约束、【17】的扩散引导、【16】的合成‑自监督）。  

**差异**  
- 【2】关注 **模型选型**（源模型转移ability），大多数分割工作仍依赖 **单一模型** 训练。  
- 【9】与【16】均为 **无标注** 方法，但前者依赖 **形态先验**，后者侧重 **合成‑域适应**。  
- 【17】独辟 **扩散模型** 作为配准引导，开启了“扩散‑几何”新思路。  

---

### 2.3 视觉‑语言模型的鲁棒性、少样本适配与导航

| 编号 | 论文 | 任务 | 关键发现/方法 |
|------|------|------|----------------|
| 【5】 | **Why Is Prompt Tuning for Vision‑Language Models Robust to Noisy Labels?** | 探索 **CLIP** Prompt‑tuning 对噪声标签的 **鲁棒性** | 两大因素：① 固定类别词提供强正则化；② 大规模预训练的映射空间提供强先验。还提出利用 **噪声零样本预测** 自调 Prompt，提升无监督精度。 |
| 【6】 | **Learning Vision‑and‑Language Navigation from YouTube Videos** | 从 **YouTube 家居视频** 构建 **VLN** 大规模路径‑指令对 | ① 基于熵的节点抽取形成路径；② **动作感知生成器** 自动产指令；③ 轨迹判别预任务挖掘布局知识。对 R2R、REVERIE 两基准实现 SOTA。 |
| 【18】 | **Revisiting Distillation for Continual Learning on Visual Question Localized‑Answering in Robotic Surgery** | 手术场景 **VQLA** 持续学习 | 引入 **RP‑Dist**（刚柔平衡蒸馏）与 **SH‑Dist**（自校准异构蒸馏）以及 **Weight Aligning**；在三公开手术数据集上显著缓解灾难性遗忘。 |
| 【20】 | **Discovering Spatio‑Temporal Rationales for Video Question Answering** | 复杂 **VideoQA** 中的 **时空关键线索** 挖掘 | **STR**（可微分时空合理化）通过跨模态交互选取关键帧/关键对象；基于此的 **TranSTR** 用 Transformer 完成答案解码，NExT‑QA / Causal‑VidQA 上领先 5–6%。 |

**共性**  
- **跨模态对齐**（视觉‑语言）与 **少样本/无标注** 场景是主流：Prompt‑tuning、YouTube‑VLN、VideoQA 都在探索 **如何在数据匮乏或噪声环境下仍保持性能**。  
- **蒸馏/自监督** 机制被用于 **防止遗忘**（手术 VQLA）或 **强化时空推理**（VideoQA）。  

**差异**  
- 【5】侧重 **理论解释**（为何鲁棒），提供 **噪声零样本调优** 方法；  
- 【6】则构造 **全新大规模数据集**（YouTube‑VLN），重点在 **数据生成管线** 而非模型本身；  
- 【18】聚焦 **持续学习蒸馏技巧**，针对 **多任务、跨时间** 的手术场景；  
- 【20】推出 **时空合理化模块**，为 **答案推理** 提供可解释的“依据”。  

---

### 2.4 Transformer 与高效推理（稀疏、剪枝、网格化）

| 编号 | 论文 | 目标任务 | 方法要点 |
|------|------|----------|----------|
| 【8】 | **Sparse then Prune: Toward Efficient Vision Transformers** | 在 CIFAR‑10/100、ImageNet‑100 上提升 ViT 计算/参数效率 | 1）在预训练阶段加入 **稀疏正则化**；2）随后 **剪枝**（有或无稀疏）得到更轻模型；实验显示稀疏+剪枝组合可提升 0.5‑1.8% 准确率。 |
| 【19】 | **Patch‑Wise Point Cloud Generation: A Divide‑and‑Conquer Approach** | 高保真 **点云生成**（ShapeNet） | 将整体生成拆分为若干 **Patch 生成器**（基于可学习先验），并通过 **点‑Patch Transformer** 实现局部‑全局交互；显著优于现有点云生成 SOTA。 |
| 【34】 | **Learned Gridification for Efficient Point Cloud Processing** | 将 **点云** 转化为 **规则网格** 以利用 Conv3D 等高效卷积 | 1）**Learn
