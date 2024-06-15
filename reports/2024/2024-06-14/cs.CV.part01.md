# 2024-06-14 · cs.CV · Part 1/1

> 论文数：90 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑06‑14 计算机视觉（cs.CV）研究动态报告  
**数据来源**：本日 arXiv cs.CV 类别共 90 篇论文（标题+摘要）。  

## Ⅰ、整体热点概览

| 方向 | 关键技术/概念 | 代表性论文（篇码） | 主要趋势 |
|------|----------------|-------------------|----------|
| **Vision Foundation Models (VFM) 与自监督迁移** | CLIP、Contrastive‑Language‑Image Pre‑training、Retinex、低秩适配器、无标签大规模数据集 | 1、4、5、33 | ① 利用大规模 Web‑爬取或自监督数据快速生成行业专用数据集（ILID、ILID 的无标注流水线） ② 通过轻量适配层（低秩 Adapter、Retinex‑Squeeze‑Excitation）在特定域实现高效微调 ③ 结合 VFM 与无监督领域适配（UDA）可显著提升跨域鲁棒性并大幅加速推理 |
| **多模态视觉‑语言（VLM）与跨模态推理** | CLIP、GroundingDINO、ViTPose、SAM、GPT‑4o、LLaVA、Vision‑LLM、跨模态检索、视觉‑语言交互 | 2、9、10、28、31、32、40、42、55、58、62、78、85、86、88、91等 | ① 数据集层面的系统化调研（视频事件数据、跨视角检索、VLM 视觉认知缺口） ② 通过大模型（GPT‑4o、LLaVA、ChatGPT‑4V）评估跨模态理解、图像‑文本对齐与推理能力 ③ 引入任务‑特化的结构（适配器、Prompt‑engineered 数据）提升特定场景（畜牧、道路标线、气象热图）的表现 |
| **3D/点云/几何重建** | NeRF、3D Gaussian Splatting、SDF、Transformer、稀疏点云、稠密匹配、光流、点云质量评价 | 6、11、17、27、34、41、44、50、54、57、60、63、70、71、73、75、81、90 等 | ① “点云‑→‑高质量 3D 表示”成为主流：从稀疏点云到 3D Gaussian、从 SDF 到 3D‑GS 再到机器学习驱动的自适应压缩 / 细粒度重建。 ② 引入跨视图、时间一致性的学习（Temporal‑GS、Dynamic Neural Point Cloud）以及高效推理（ALGM、PUP‑3D‑GS） ③ 通过融合 2D Diffusion Priors（GaussianSR、SatDiffMoE）实现跨模态超分辨率 |
| **视频理解、事件定位与压缩** | 视频帧对齐、组内/组间特征融合、事件抽取、码流强化、视觉‑语言视频模型、时空自监督 | 7、14、15、16、21、31、36、51、52、53、56、66、73、82、84、90、92、94、99 等 | ① **压缩视频质量提升**：基于时间组对齐与特征融合的 RSEND、Temporal‑Group Alignment 等方案在 PSNR/复杂度上取得领先。 ② **事件级视频检索/定位**：提出多模态查询（ICQ）和事件抽取基准，填补了仅使用文本查询的局限。 ③ **大规模视频帧插值（LAVIB）**与**视频‑LLM**（如 VANE‑Bench）提供更细粒度的时序评估与推理基准。 |
| **新数据集与标注** | 动物足迹、工业语言‑图像、跨视角 GIS、动物行为、道路标线、气象热图、Egocentric Motion、跨模态 GUI、儿童视角等 | 1、2、3、8、9、13、14、17、19、20、23、24、25、27、29、30、34、38、39、40、43、44、45、46、49、53、57、60、61、64、66、68、70、74、75、77、79、81、84、87、89、90 等 | ① **跨域大规模数据**（ILID、OpenAnimalTracks、LAVIB、SemanticSpray++、Nymeria、BabyView）持续涌现，提供行业/生态/医学等细分场景的标注基准。 ② **针对特定任务的细粒度标注**（动物足迹、跨路口、气象热图）推动了专用模型的快速落地。 |
| **轻量化、高效与部署** | 视觉 Transformer、稀疏表示、轻量残差网络、Token Merging、压缩后处理、边缘检测、CNN‑Transformer 混合、二值化、参数共享 | 4、15、20、21、38、41、56、58、62、68、71、73、83、85、90 等 | ① 通过 **Squeeze‑and‑Excitation、Token Merging、Dynamic Adapter** 等模块在保持或提升精度的同时显著降低 FLOPs 与显存占用。 ② **仅凭单摄像头/单 RGB‑D**的姿态捕获、上肢肌肉力学分析、实时深度完成等方法展示了边缘设备上的可行性。 |
| **医学与生物** | 医学图像分类、深度伪造检测、血流/血管分割、图像质量评估、肺部/脑部重建、姿态计量、手部/上肢分析 | 22、31、34、45、46、49、64、66、71、77、89 等 | ① **深度伪造检测**通过语义解耦（DFS‑GDD）提升跨数据集泛化； ② **医学图像质量评估**（SLIQUE）结合 Vision‑Language **自监督+对比学习**； ③ **低成本医学 3D 重建**（DiffusionBlend、1‑Lipschitz Distance Field）在 CT、MRI 等高维数据上取得实用效果。 |
| **生成式模型、文本‑到‑3D/图像** | Diffusion、Stable Diffusion、Score Distillation Sampling、多视角 Diffusion、几何约束、局部控制 | 30、42、44、47、48、50、55、57、69、70、73、77、80、84、90、92、94 等 | ① 通过 **多视图 Diffusion、Gaussian Splats、显式姿态控制** 实现高质量、快速的 Text‑to‑3D（GradeADreamer、OrientDream、L4GM）。 ② **交互式编辑**（InstructRL4Pix、CountGen、PartComposer）让自然语言直接驱动精细图像编辑与计数控制。 |
| **算法可靠性、校准与可解释** | 交叉熵校准、角度调节、可解释原型、稳健稀疏学习、异常检测、O​OD 检测、对抗性评估 | 44、45、46、48、55、61、68、70、71、76、84、85、86、87、90、93 等 | ① **后验校准（Tilt & Average）**通过几何变换直接校正全连接层权重； ② **原型解释（ProtoS‑ViT）**在保持高性能的同时提供稀疏可解释性。 ③ **O​OD 检测新评估（IS‑O​OD）** 通过语言对齐特征分解（LAID）细化语义/协方差偏移。 |
| **跨视角/地理定位** | 视角不匹配、遥感、LiDAR、地图‑无‑地图驾驶、道路标线、跨模态定位 | 10、13、20、33、36、39、49、52、59、61、65、69、71、73、82、84、88、90、92 等 | ① **跨视角 Geo‑Localization** 将 CNN 与 Transformer 进行对比分析，阐述特征不变性挑战。 ② **道路标线/交叉口变化检测**通过高分辨率航拍配合 AI 检索实现城市基建自动更新。 ③ **多传感器融合（LiDAR、Radar、Audio）**提升恶劣环境中道路表面感知。 |

> **总体印象**：2024‑06‑14 的论文集中体现了“**大模型 + 细分行业**”的双驱动趋势：一方面，Vision‑Language 与 Vision‑Foundation 模型继续扩展到工业、气象、畜牧等垂直场景；另一方面，**数据集建设**仍是推动技术落地的关键（尤其是动物足迹、工业图文、Egocentric Motion、儿童视角等）。 生成式模型在 **多视角/多模态控制**、**时空一致性** 上的创新，配合 **轻量化/自监督迁移**，让这些大模型更易部署到资源受限的边缘或工业现场。

---

## Ⅱ、细分方向及论文详解

> 以下按照上述热点方向逐一列出，每篇 **核心贡献、技术要点、实验/应用** 均有说明，专有名词均保留原文。

### 1. Vision Foundation Models / 自监督迁移（1、4、5、33）

| 篇码 | 题目 | 核心贡献 |
|------|------|----------|
| **1** | **Industrial Language‑Image Dataset (ILID): Adapting Vision Foundation Models for Industrial Settings** | ① 构建 **ILID**：基于网络爬虫的工业图文对，无需人工标注。 ② 提出 **自监督迁移学习** 流程，直接在 ILID 上微调 CLIP‑类 VFM，实现工业场景的下游任务（如缺陷检测、分类）提升。 |
| **4** | **RSEND: Retinex‑based Squeeze and Excitation Network with Dark Region Detection** | ① 单阶段 Retinex 框架 **RSEND**，先分离 illumination & reflectance，后用 **Squeeze‑and‑Excitation** 捕获光照细节； ② 在 **LOL‑v2** 上 PSNR 提升 0.44–4.2 dB，超越部分 Transformer 模型。 |
| **5** | **Exploring Training on Heterogeneous Data with Mixture of Low‑rank Adapters (MoLA)** | ① 提出 **Mixture of Low‑rank Adapters**，通过 **MoLA‑Grad**（任务标识）和 **MoLA‑Router**（Task‑wise Decorrelation）两种方式解决多任务数据冲突。 ② 在多任务基准上显著优于 SOTA。 |
| **33** | **Exploring the Benefits of Vision Foundation Models for Unsupervised Domain Adaptation** | ① 将 **VFM**（如 CLIP‑ViT）与 **UDA** 结合，**VFM‑UDA** 在 **Cityscapes→BDD100K** 等场景实现 **+1.2 mIoU**（UDA）和 **+6.1 mIoU**（OOD）提升，且 **8.4×** 推理加速。 |

> **趋势解读**：自监督大模型的 **轻量适配层**（低秩 Adapter、SE）与 **多任务路由** 成为跨域微调的核心手段，显著降低标注成本并提升工业/城市等专业领域的性能。

### 2. 多模态视觉‑语言（2、9、10、28、31、32、40、42、55、58、62、78、85、86、88）

| 篇码 | 题目 | 关键创新 |
|------|------|----------|
| **2** | **A Survey of Video Datasets for Grounded Event Understanding** | 系统梳理 **105** 个围绕 **事件理解** 的视频数据集，指出现有任务缺失统一的 “视频事件抽取” 定义，并给出未来数据集策划建议。 |
| **9** | **AnimalFormer: Multimodal Vision Framework for Behavior‑based Precision Livestock Farming** | 组合 **GroundingDINO + HQSAM + ViTPose**，实现 **非侵入式** 牲畜行为分析（姿态、计数、交互）。 |
| **10** | **Cross‑view Geo‑localization: a survey** | 回顾 **特征‑based** 与 **深度学习（CNN/Transformer）** 两大类跨视角定位方法，系统化挑战（视角/光照/遮挡）与评测基准。 |
| **28** | **Open‑vocabulary Semantic Segmentation with Image Embedding Balancing (EBSeg)** | 引入 **AdaB Decoder** 与 **Semantic Structure Consistency (SSC) Loss**，让 **CLIP** + **SAM** 兼顾训练类和新类分割；在多 benchmark 上超越 SOTA。 |
| **31** | **Vision Language Modeling of Content, Distortion and Appearance for Image Quality Assessment (SLIQUE)** | 构建 **TADAC**（1.6 M 图像 + 三类文本标注）并采用 **视觉‑语言对比学习**，在 **NR‑IQA** 上取得显著提升。 |
| **32** | **Rethinking the Evaluation of Out‑of‑Distribution Detection: A Sorites Paradox** | 搭建 **IS‑O​OD** 基准，使用 **LAID** 对测试样本进行 **语义/协方差偏移分层**，揭示多数 OOD 方法在 **语义偏移** 增大时性能提升显著。 |
| **40** | **BiVLC: Extending Vision‑Language Compositionality Evaluation with Text‑to‑Image Retrieval** | 通过 **hard‑negative image** 让检索任务双向（图→文、文→图），发现当前模型在 **text‑to‑image** 方向表现弱。 |
| **42** | **OrientDream: Streamlining Text‑to‑3D Generation with Explicit Orientation Control** | 将 **相机姿态** 条件化注入 **MVDream**（Multi‑view Diffusion），并采用 **Decoupled Back‑propagation** 加速 NeRF 优化，提升多视角一致性。 |
| **55** | **Task‑aligned Part‑aware Panoptic Segmentation (TAPPS)** | 共享查询 **jointly** 预测 **object** 与 **part**，实现 **part‑level** 与 **parent object** 的一体化关联，大幅提升 PPS 指标。 |
| **58** | **Training‑free Camera Control for Video Generation (CamTrol)** | 通过 **layout‑prior** 在噪声潜空间进行 **像素重排**，实现 **Plug‑and‑Play** 的相机轨迹控制，无需额外微调。 |
| **62** | **CarLLaVA: Vision language models for camera‑only closed‑loop driving** | 将 **LLaVA** 的视觉编码器与 **LLaMA** 解码器结合，使用 **semi‑disentangled** 的路径/轨迹输出，取得 **+458%** 的闭环驾驶得分。 |
| **78** | **VEGA: Learning Interleaved Image‑Text Comprehension in Vision‑Language Large Models** | 构建 **IITC**（Interleaved Image‑Text Comprehension）任务与 **VEGA** 数据集，验证即使是 **Gemini‑1.5‑pro** 也只能达到 **~85%** 的关联准确率。 |
| **85** | **What is the Visual Cognition Gap between Humans and Multimodal LLMs?** | 通过 **MaRs‑VQA** 评估 **矩阵推理** 能力，展示 **MLLM** 与人类在视觉工作记忆、推理上的显著差距，并开源 **Qwen2‑VCog**。 |
| **86** | **Consistency‑diversity‑realism Pareto fronts of conditional image generative models** | 利用 **Diffusion knobs** 绘制 **一致性‑多样性‑真实感** 三维帕累托前沿，量化新旧模型在 **质量 vs. 多样性** 的权衡。 |
| **88** | **FlowCE: First Multi‑Dimensional Evaluation of
