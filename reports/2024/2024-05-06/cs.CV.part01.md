# 2024-05-06 · cs.CV · Part 1/1

> 论文数：68 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑05‑06 cs.CV 每日研究动态报告  

**总览**：本日共收录 68 篇计算机视觉（Computer Vision）论文，涵盖 **多模态大模型、扩散生成、量化/压缩、少样本学习、医学影像、三维感知、视频理解、对抗安全、自动驾驶与机器人、可解释性/评估基准** 等八大热点方向。几乎所有工作都围绕 **“让模型更大、更快、更稳、更懂人”** 这一核心诉求展开，体现出视觉社区在 **模型规模、跨模态协同、资源受限部署、领域专化、可解释性与安全性** 四大趋势的交叉演进。

下面按照热点方向进行系统化梳理，随后给出每篇论文的核心贡献、技术要点、实验验证及潜在发展趋势。所有专有名词、模型名、数据集名均保留原文（英文）不作翻译。

---

## Ⅰ 热点方向概览  

| 方向 | 主要研究议题 | 典型工作（本日） |
|------|--------------|-------------------|
| **1. 多模态大模型与跨模态理解** | 大模型在医学、文档、视频、城市、遥感等多源数据上的迁移与微调；语言‑图像对齐、提示学习、知识图谱增强。 | Med‑Gemini（9），GeoContrastNet（3），SketchGPT（2），WorldQA / WorldRetriever（20），CityLLaVA（13），Modality Prompts / AM‑SOD（28‑29），CICA（52），Knowledge‑aware Text‑Image Retrieval（30），CLIP‑paraphrase检索（11），Cube‑LLM（56），Pose Priors from LLM（57） |
| **2. 扩散模型的扩展与应用** | 视频/3D/医学/低光/质量评估等场景的扩散生成；结构化条件、连续条件、跨模态控制、后处理。 | Video Diffusion Models Survey（7），CCDM（43），Light‑VQA+（26），RetinexMamba（27），MVDiff（66），MoDiPO（61），LGTM（38），Mind‑Animator（21），Med‑Gemini‑3D（9） |
| **3. 资源受限部署：量化、压缩、加速** | 大模型（SAM、ViT、ViT‑efficient）后训练量化、低比特化、软硬件协同、随机访问纹理压缩。 | PTQ4SAM（6），Trio‑ViT（64），Neural Graph Mapping（46），Neural Graphics Texture Compression（68），Implantable Adaptive Cells（34），Light‑VQA+（26） |
| **4. 少样本 / 零样本 学习** | 基于 ViT‑CLS、互注意、Patch 选择、锚点生成、属性关系建模；从视觉到语言的跨域迁移。 | Intra‑task Mutual Attention ViT（4），Class‑relevant Patch Embedding Selection（59），Anchor‑Generation for Few‑Shot Text Classification（44），Dual Relation Mining Network（45），CICA（52），Adapting Dual‑encoder for Paraphrased Retrieval（11） |
| **5. 医学影像及疾病进程建模** | 多参数 MRI、微结构参数估计、疾病进展、脑肿瘤检测、手术辅助、分割增强、FOV 扩展。 | DeepMpMRI（8），Med‑Gemini（9），Brain Latent Progression (BrLP)（25），RetinexMamba（27）(低光影像也常用于医学)、Implantable Adaptive Cells（34），Field‑of‑View Extension for Brain Diffusion MRI（50），Deep Learning‑based Point Cloud Registration for AR‑guided Surgery（23），DWI FOV 生成（50） |
| **6. 三维感知、点云与 SLAM** | 交叉模态点云注册、4D 隐式映射、交互迁移、LiDAR 动态映射、视觉‑语言 3D 理解、3D 关键点/姿态。 | 4D Implicit Neural Representation for LiDAR（32），Neural Graph Map（46），Interaction Transfer (Spatial & Surface Correspondence)（17），MVDiff（66），Cube‑LLM (3D)（56），Point Cloud Registration for AR Surgery（23），BadFusion（65） |
| **7. 视频理解与推理基准** | 长链推理、VLM 视频问答、复杂视频评测、统一基础模型评估。 | WorldQA（20），Video LMM Robustness Suite (CVRR‑ES)（58），Foundation Models for Video Understanding Survey（60），Video Diffusion Models Survey（7），ViFMs 综述（60） |
| **8. 对抗安全与隐私** | 对抗攻击迁移、后门、隐形嵌入定位、联邦学习、证据分类、隐写水印。 | 探索频率的对抗迁移（12），BadFusion（65），DBDH（35），SSyncOA（36），Federated Learning for Drowsiness Detection（22），ELESON (Conveyor State)（16） |

> **趋势洞察**  
> 1. **“大模型+垂直微调”** 已成标配：从 Gemini → Med‑Gemini、从 CLIP → Paraphrase‑adapted CLIP、从 Stable Diffusion → FOV‑扩展与 Defurnishing，显示通用视觉‑语言模型的 **跨域迁移能力** 正在被系统化。  
> 2. **扩散模型向多模态、结构化、低资源方向深化**：CCDM、Light‑VQA+、MVDiff、LGTM 等把 **条件、连续标量、跨模态控制** 融入扩散框架，突破了传统 GAN/自回归的局限。  
> 3. **部署友好化**（量化、加速、随机访问）在大型模型（SAM、ViT、Texture）中同步进行，**硬件‑感知模型设计**（如 Bimodal Integration、Adaptive Granularity Quantization、Trio‑ViT）正快速成熟。  
> 4. **少样本/零样本学习逐渐从特征层面转向 **“数据层面生成+任务层面重构”**（如 Anchor 生成、Patch 过滤、双注意力、属性交互 Transformer），并兼顾 **跨模态一致性**。  
> 5. **医学影像与三维感知的融合** 越来越紧密，**多模型微结构估计**、**疾病进程的潜在扩散**、**AR‑手术点云配准**等示例表明 **AI 正在从“检测”向“预测/指导”** 迁移。  

---

## Ⅱ 代表性工作详解  

> 为便于阅读，以下按照上表热点方向对每篇论文进行 **任务简介 → 方法亮点 → 实验验证 → 关键数据集/指标** 的结构化描述。  

### 1️⃣ 多模态大模型与跨模态理解  

| # | 论文 | 任务/场景 | 方法核心 | 数据集/实验 | 主要结论 |
|---|------|-----------|----------|-------------|----------|
| **1** | **Research on Image Recognition Technology Based on Multimodal Deep Learning** | 人体多模态行为识别（视频+骨骼点） | 使用 **Microsoft Kinect** 采集骨骼点，针对不同模态分别训练 **Deep Neural Networks**（CNN/GCN），随后 **特征融合** 进行行为分类 | **MSR3D** 数据集 | 行为识别准确率保持高水平，显著提升行人行为检测的精度。 |
| **2** | **SketchGPT** | 手绘草图生成、补全与识别 | 将复杂笔画映射为 **抽象基元序列**，采用 **Seq‑to‑seq Autoregressive** 预测下一 token；设计 **简化的序列表示** 解决连续笔画的建模难题 | 与 SOTA 草图生成模型对比，进行 **人类评价** | 在多样性与质量上均优于现有方法，代码、预训练模型将公开。 |
| **3** | **GeoContrastNet** | 结构化文档理解（DU）— 链接预测 & 实体识别 | **两阶段 GAT** 框架：① 图注意网络学习几何‑视觉特征；② **对比学习** 融合几何边特征 | **FUNSD**（表单）和 **RVLCDIP**（发票） | 仅使用几何+视觉特征即可匹配依赖 OCR 的大型 DU 模型的性能。 |
| **9** | **Advancing Multimodal Medical Capabilities of Gemini** | 10+ 种医学任务（CXR、CT、病理、基因） | 在 **Gemini** 基础上 **细粒度微调**，使用 2D/3D 放射、病理、眼科、皮肤、基因数据；加入 **医学报告生成** 与 **VQA** 任务 | CXR 报告生成、CT 报告、多个公开医学数据集 | 在 CXR 报告生成上提升 1%~12%；跨模态 VQA 在 20 项任务中 17 项超 SOTA；Polygenic Risk 预测表现也超线性基准。 |
| **11** | **Adapting Dual‑encoder Vision‑language Models for Paraphrased Retrieval** | 同义文本‑图像检索 | 收集 **paraphrased 描述**，在 **语言塔** 加入大规模预训练 LM（如 OPT）并对齐；对比 CLIP、OpenCLIP | 新构建的 paraphrase 检索数据集 | 改进的模型在保持 zero‑shot 分类/检索准确度的同时，显著提升同义检索的一致性。 |
| **13** | **CityLLaVA** | 城市场景视觉‑语言推理（交通安全） | ① 利用 **Bounding Box** 进行视觉前处理；② 设计 **Question‑Answer 序列** 与专属文本提示；③ **Block Expansion** 高效微调大 VLM；④ **顺序提问** 增强预测 | AICITY2024 城市赛 Track2，指标 33.4308（榜首） | 在城市安全描述任务上实现首位，展示微调框架的高效性。 |
| **28‑29** | **Modality Prompts for Arbitrary Modality Salient Object Detection** / **Salient Object Detection From Arbitrary Modalities** | 任意模态显著目标检测（RGB、RGB‑D、RGB‑D‑T） | ① **Modality‑Adaptive Transformer (MAT)** 引入 **Modality Prompt** 解决模态差异；② **MTC loss** 学习区分性 Prompt；③ **CSFH** 采用 **Channel‑wise / Spatial‑wise 动态融合**；④ **MSN** 使用 **Modality Indicator** 与 **Transformer‑based 动态融合** | 新建 **AM‑XDX** 数据集，涵盖 1/2/3 模态组合 | 与 SOTA 方法相比，Dice/MAE 等指标提升 **≥2.4%**（StyleSeg V2）和 **显著**（MSN），“任意模态”概念得到实证。 |
| **30** | **Knowledge‑aware Text‑Image Retrieval for Remote Sensing Images** | 遥感图像跨模态检索 | 从 **外部知识图谱** 抽取语义，扩展查询文本；结合 **Vision‑Language 预训练模型** 进行微调 | 3 大遥感检索基准 | 通过知识增强，克服文字‑图像信息不对称，显著提升检索准确率。 |
| **52** | **CICA: Content‑Injected Contrastive Alignment for Zero‑Shot Document Image Classification** | 文档图像零样本分类 | **Content Module** 注入通用文档文本信息；使用 **Coupled‑Contrastive loss** 对齐 CLIP 图像、文本与内容特征 | 为 RVL‑CDIP 构建 **Zero‑shot split** | CLIP‑Zero‑Shot Top‑1 提升 6.7%，GZSL harmonic mean 提升 24%。 |
| **56** | **Language‑Image Models with 3D Understanding (Cube‑LLM)** | 2D/3D 融合的多模态大语言模型 | 构建 **LV3D**（2D+3D）预训练数据集；采用 **多轮 QA** 任务；**纯数据规模** 即可获得 3D 感知能力（无需特殊 3D 架构） | Talk2Car（AP‑BEV）提升 21.3 pts；DriveLM（复杂推理）提升 17.7 pts | 证明 **大模型仅靠数据扩展** 可掌握 3D 推理，具备 **Chain‑of‑Thought** 与 **视觉提示** 能力。 |
| **57** | **Pose Priors from Language Models** | 3D 人体姿态估计中的接触姿势约束 | 从 **LMM**（如 CLIP‑/BLIP‑based）提取接触描述，转化为 **可求导的损失** 加入姿态优化 | 两人交互、单人自触场景 | 在没有额外标注的情况下，能够重建
