# 2025-03-14 · cs.CV · Part 1/1

> 论文数：119 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025 年 3 月 14日 计算机视觉 (cs.CV) 当日研究动态报告  

**数据来源**：本报告基于 arXiv 当日全部 119 篇 cs.CV 论文的标题与摘要，严格按原文信息撰写，未进行任何虚构或推断。所有专有名词、模型名称、数据集名称、方法名称均保持原英文形式。

---

## 1️⃣ 研究热点概览  

| 序号 | 热点方向 | 关键关键词 | 主要进展 |
|------|----------|------------|----------|
| 🔹 | **无监督 / 零样本视觉模型** | CLIP‑free, label‑free, unsupervised CBM, cyclic contrastive knowledge transfer, zero‑shot captioning, diffusion‑based image tokenization, diffusion auto‑encoders, flat minima, RL‑guided diffusion alignment | ① **U‑F²‑CBM** 通过对齐冻结分类器分布实现 CLIP‑free、无标注概念瓶颈模型；② CCKT‑Det 在不添加额外监督的情况下提升开放词汇目标检测；③ Flow‑to‑the‑Mode、B‑B²‑DiffuRL 等方法在生成模型训练中引入新型无监督/强化学习策略；④ 对生成模型平坦极小点的系统性研究，揭示其对鲁棒性和量化的益处。 |
| 🔹 | **多视角 / 多模态协同感知** | Multi‑view pedestrian detection, probabilistic occupancy volume, multiviewX, Wildtrack, epipolar‑constrained cross‑view fusion, multimodal visual tracking, QuadTrack600, QuadFusion, multimodal LLM agents for annotation, M‑MA‑MA, RGBT tracking, TPF | ① 通过 **Probabilistic Occupancy Volume** 融合传统 3D 重建与深度特征，实现行人检测极高 MODA (97.3%)；② **Epipolar Geometry‑constrained attention** 促进工业异常检测跨视角信息聚合；③ **QuadTrack600** 与 **QuadFusion** 打通四模态（RGB、热、事件、语言）跟踪的统一基准与高效融合方案；④ **BannerAgency** 让多模态大语言模型直接输出可编辑的广告素材。 |
| 🔹 | **视觉‑语言导航 & 任务‑导向交互** | Vision‑and‑Language Navigation, fine‑grained instruction‑guided graph reasoning, aerial VLN, grid‑based view selection, R2R, RxR, OIKG, EgoSplat, 4D editing, PSF‑4D, V‑STaR, EXPloration‑aware EQA | 多篇工作在 **VLN** 场景下引入图结构推理、细粒度指令抽取、网格化视角选择或四维编辑，以提升跨模态对齐与空间推理能力。 |
| 🔹 | **高效、轻量化与硬件‑友好模型** | Mamba‑like linear attention, frequency‑assisted attention, 3‑D Gaussian Splatting, dynamic density pruning, similarity‑aware token pruning, APLA, FastVID, V‑MLP, SAINT, Feature‑Perturbed Quantization, Quantization‑Aware Training, Dynamic Resolution VLM | 通过 **Frequency‑Assisted Mamba‑Like Linear Attention**、**Mamba‑based pixel‑fusion**、**Similarity‑Aware Token Pruning** 等手段显著降低算力/显存消耗，同时保持或提升精度。 |
| 🔹 | **3D 重建 / 场景感知 & 模型生成** | 3D Gaussian Splatting, 3D‑human generation, GaussianIP, 3D‑Splatting editing, 3D‑GS, UNG‑GS, DriveGEN, DriveGEN, 3D‑GS, EgoSplat, PBR3DGen, SpaceSeg, SpaceSeg, UNG‑GS, GaussianIP | 从 **3D Gaussian Splatting** 及其改进（UNG‑GS、Complementary‑Consensus）到 **TEXT‑to‑IMAGE diffusion‑driven 3D detection (DriveGEN)** 再到 **VLM‑guided 3D mesh + PBR**，形成多层次的 3D 场景感知与生成体系。 |
| 🔹 | **医学/生物视觉** | Lesion segmentation, fuzzy regions, DALE, EMO‑Diffusion, 3D‑BEF, Emotional 3D facial animation, 3D‑talking face, Cafe‑Talk, CyclePose, COIN, R‑PL, rPPG, 3D‑human generation, GFP, 3‑D‑Gaussian Splatting, Multi‑Stage Generative Upscaler, Real‑World ISR | **EmoDiffusion** 将情感与语音解耦生成 3D 表情；**DALE** 通过交叉对比与分布对齐提升模糊病灶分割稳健性；**COIN**、**CyclePose** 等提出无标注或弱监督的细粒度细胞/核分割方案。 |
| 🔹 | **安全、隐私与伦理** | CoprGuard (frequency watermarking), Provenance detection (DinoHash), Unsafe Weights Manipulation, SafeGround, PR‑\* (safe grounding), AI‑generated image provenance, jailbreak (HKVE), adversarial training (WSCAT) | **CoprGuard** 利用频谱特征在扩散模型训练前植入水印；**Unsafe Weights Manipulation** 通过参数负向操作实现安全模型而不再微调；**HKVE** 改进视觉‑语言模型 jail‑break 效率。 |
| 🔹 | **自动驾驶感知 & 场景理解** | Autonomous driving perception, DynRsl‑VLM, SEAD (active learning from scene embeddings), 3D detection robustness (DriveGEN), Road rage reasoning, LLM for autonomous driving, V‑STaR, EMBEDDING modules, ViT‑based VLM, DDR‑GS, Multi‑modal sensor simulation (Gaussian Splatting) | **DynRsl‑VLM** 引入动态分辨率输入保持细粒度目标；**SEAD** 通过 BEV 特征主动挑选价值最高的 30% 数据；**Road Rage Reasoning** 创建专门评估 VLM 在道路怒气情境下的推理能力。 |
| 🔹 | **大模型基础设施 & 多模态对齐** | Remote Sensing Foundation Model (Falcon), Copernicus‑FM, Federated Mutual‑guidance Learning (FedSense), DecAlign, MMT‑L, Vision‑Language Foundation Models, LLM Planner, Multi‑modal LLM agents (BannerAgency, RASA), Semantic‑Clipping, VERiFy, LLaVA‑MLB, FASTVID | ① **Falcon** 在 0.7 B 参数下覆盖 14 种遥感任务；② **FedSense** 通过 **Server‑to‑Clients Guidance** / **Clients‑to‑Server Guidance** 实现跨机构联邦学习；③ **DecAlign** 采用层次化跨模态对齐提升多模态表征。 |
| 🔹 | **评测基准 & 数据集** | OmniDiff, Open3D‑VQA, EXP​RESS‑Bench, Multi‑View Anomaly, Multi‑View Industrial Anomaly, LV‑STaR, VERIFY, Road‑Rage VLM dataset, R2R / RxR benchmark, MEET (1M remote‑sensing scenes), OmniDiff, Open3D‑VQA, V‑STaR, RM‑IDEAN (plankton), etc. | 新增 **OmniDiff** (细粒度图像差异描述) 与 **Open3D‑VQA** (空中空间推理)； **EXP​RESS‑Bench** 为探索‑导向 EQA 提供大规模轨迹/问题对； **MEET** 为遥感细粒度场景分类提供 1M 规模数据。 |

> **总体趋势**：  
> - **从大模型向基础模型迁移**：在遥感、医学、工业等垂直领域推出专属 Foundation Model（Falcon、Copernicus‑FM、SpaceSeg、EgoSplat 等），并通过轻量化、少量参数实现跨任务统一。  
> - **无监督/少监督学习加速**：去除 CLIP 依赖、去标签、利用循环对比或对齐视觉‑语言空间的方式广泛出现（U‑F²‑CBM、CCKT‑Det、WSCAT）。  
> - **多模态协同与跨视角融合**：从四模态追踪、视觉‑语言导航、到跨视角异常检测，出现大量 **几何/光学约束 + 注意力机制** 的混合方案。  
> - **模型效率与硬件友好**：频域、线性化注意力、Mamba、Token‑Pruning、APLA 等技术显著降低算力、显存，同时保持或提升精度。  
> - **安全、版权与伦理**：针对扩散模型的频谱水印、参数负向调节、对抗训练的完整体系正在快速成形。  

---

## 2️⃣ 代表性工作细分（按研究方向组织）

下面对 **每篇论文** 的核心贡献、方法要点、实验设置与结果进行概括，帮助读者快速把握技术细节。

### 2.1 🔧  **无监督/CLIP‑Free 与概念瓶颈模型**  

| # | 论文 | 核心贡献 | 方法亮点 | 任务/数据 |
|---|------|----------|----------|-----------|
| 1 | **CLIP‑Free, Label‑Free, Unsupervised Concept Bottleneck Models** | 首次在 **CBM** 中同时去除 CLIP 与标注依赖，实现完全无监督概念瓶颈模型 (U‑F²‑CBM)。 | 把冻结视觉分类器的离散类别分布对齐至其文本描述的分布；通过分布匹配保持分类性能；无需任何图‑概念标记。 | 在 40+ 视觉分类器上评估，超越有 CLIP 的监督 CBM；同样可用于 **zero‑shot image captioning**。 |
| 5 | **Cyclic Contrastive Knowledge Transfer for Open‑Vocabulary Object Detection** | 提出 **CCKT‑Det**，不使用任何额外监督（如 pseudo‑labels）即可提升 OVD 表现。 | 循环、动态的语言查询 ↔视觉区域特征对齐；预筛选语义先验 + 区域对比损失；随 VLM 规模扩展性能提升。 | COCO 基准上 +2.9% / +10.2% AP₅₀（有/无更强 teacher）。 |
|
