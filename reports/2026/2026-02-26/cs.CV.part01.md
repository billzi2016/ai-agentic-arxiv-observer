# 2026-02-26 · cs.CV · Part 1/1

> 论文数：124 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑26 cs.CV 研究动态报告  

**文献总量：124 篇**  
本报告围绕当天的 CS.CV 预印本，按照技术方向进行系统归类，梳理每篇论文的核心贡献、方法亮点、实验对象与评测指标，并在每个主题下给出共同点、差异化创新以及后续值得关注的趋势。所有专有名词、模型、数据集均保留原英文形式，避免任何虚假推断。

---

## 1. 热点主题概览  

| 主题 | 代表性子方向 | 论文数量（≈） | 关键技术关键词 |
|------|--------------|---------------|----------------|
| **检索与编辑（Composed / Open‑Vocabulary Retrieval）** | 视觉字典、语义分解、控制引导 | 2 | `Pix2Key`, `V‑Dict‑AE`, `WISER` |
| **医学图像合成与跨模态合成** | PET 合成、MRI→PET、医学图像编辑 | 4 | `Partial Information Decomposition`, `DQ2H‑MSE‑Inf`, `Instruction‑based Image Editing`, `MoFit` |
| **3D 重建、Gaussian Splatting 与几何初始化** | 深度修正、迭代迭代、生成先验 | 7 | `SwiftNDC`, `GIFSplat`, `BetterScene`, `GSTurb`, `PackUV`, `LaGS`, `VGG‑T³` |
| **扩散模型引导与评估** | CFG、扩散引导、加速、路径规划 | 5 | `Guidance Matters`, `TDG`, `DPCache`, `Guidance‑aware Evaluation (GA‑Eval)`, `ProjFlow` |
| **视觉语言模型（VLM）与多模态理解** | 大语言模型对齐、跨语言检索、指令理解 | 12 | `SATtxt`, `ViCLIP‑OT`, `SUPERGLASSES`, `CGSA`, `Instruction‑based Image Editing`, `HulluEdit`, `Causal Motion Diffusion`, `TL‑based evaluation`, `LUT`, `WISER` |
| **多视角聚类/噪声鲁棒学习** | 质量感知、噪声估计、层次聚合 | 2 | `QARMVC`, `Quality‑Aware Robust Multi‑View Clustering` |
| **对象检测与小目标/特定环境检测** | 水下、UAV、航空、背景关联 | 6 | `SPMamba‑YOLO`, `UFO‑DETR`, `Association DETR`, `RT‑DETRv2`, `Don't let the information slip away`, `Spherical Attention` |
| **姿态/运动生成与时间序列建模** | 运动扩散、帧‑级采样、流式合成 | 5 | `CMDM`, `ProjFlow`, `Propose‑Flow`, `DyaDiT`, `Le‑NeuS` |
| **图像编辑、颜色映射与风格迁移** | LUT、二次校正、审美规划 | 4 | `LoR‑LUT`, `PhotoAgent`, `LUT‑Viewer`, `HulluEdit` |
| **隐私、成员推断与安全** | 无标签推断、模型记忆 | 3 | `MoFit`, `SubspaceAD`, `Decomposing Private Image Generation` |
| **事件摄像机、稀疏视觉** | 事件表面、适配、去噪 | 3 | `Coded‑E2LF`, `Locally Adaptive Decay Surfaces (LADS)`, `Motion‑aware Event Suppression` |
| **结构从运动（SfM）与高阶张量同步** | 四焦张量、Tucker 同步 | 2 | `QuadSync`, `QuadSync` (re‑use) |
| **其他新颖范式** | 视觉‑语言对齐、图像对齐、细粒度检索、全卷积对齐等 | 20+ | 详见后文 |

> **总体趋势**：跨模态大模型（VLM/LLM）在 **生成式合成**、**检索**、**指令编辑** 方向快速渗透；**3D 重建** 通过 **Neural Depth Correction** 与 **Gaussian Splatting** 的组合实现“**几何初始化 + 生成先验**”的双向提升；**扩散模型** 的 **引导** 与 **加速** 成为独立的评估与系统层面热点；**隐私安全** 与 **成员推断** 的训练‑无关方法开始走向实用化。

下面按主题展开详述。

---

## 2. 细分主题与代表性工作  

### 2.1 Composed / Open‑Vocabulary Image Retrieval  

| 论文 | 核心贡献 | 方法细节 | 任务场景 & 数据 |
|------|----------|----------|-----------------|
| **Pix2Key** (1) | 将查询/候选统一映射到 **open‑vocabulary visual dictionary**，实现意图感知的约束匹配与多样性‑aware 重排；通过 **self‑supervised V‑Dict‑AE**（仅图像，无 CIR 监督）提升细粒度属性理解。| ① 视觉字典通过聚类/编码得到稀疏词表；② 检索时在同一嵌入空间进行 **constraint matching**（意图约束）和 **diversity‑aware reranking**；③ V‑Dict‑AE 采用自编码器结构对字典进行自监督精炼，强化属性区分度。| 目标是 **Composed Image Retrieval (CIR)**：给定参考图+自然语言编辑，检索满足编辑后的图像。实验使用 **DFMM‑Compose** 基准，Recall@10 提升 3.2%（+2.3% 来自 V‑Dict‑AE），并在意图一致性与列表多样性上保持优势。 |
| **WISER** (63) | **Zero‑Shot** CIR 的训练‑自由框架，结合 **T2I** 与 **I2I** 双路径的 **retrieve‑verify‑refine** 流程，显式建模 **intent‑awareness** 与 **uncertainty‑awareness**，实现 45%~57% 相对提升，已超越多种 **training‑dependent** 方法。| ① 通过大语言模型生成编辑后的 **caption** 与 **image** 两种检索入口（Wider Search）；② 使用 **Verifier** 对两路候选进行自适应融合；③ 对不确定检索触发 **Refine**，通过结构化自我反思产生新检索指令。| 同样在 CIRCO、CIRR 等公开数据集评测，强调 **无标注三元组** 条件下的 **多样化意图捕获**。 |

**共性**：均聚焦 **无监督/训练‑自由** 的检索管线，强调 **跨模态意图一致** 与 **候选多样性**；都采用 **大型语言模型** 或 **自监督视觉编码** 为检索提供语义支撑。  

**差异**：Pix2Key 通过 **视觉字典** 与 **自监督字典学习** 渲染细粒度属性，属于 **特征层面** 的改进；WISER 则在 **检索流程**（双路、验证、重构）上创新，强调 **意图‑不确定性交互**。  
**趋势**：未来可能出现 **视觉‑语言‑字典联合学习**（即在大模型中嵌入可解释的视觉词表），并在 **多模态交互** 中持续强化 **意图一致性评估**。

---

### 2.2 医学图像合成 & 跨模态诊断  

| 论文 | 核心贡献 | 方法亮点 | 数据集 & 评估 |
|------|----------|----------|----------------|
| **Interpretable Tau‑PET Synthesis** (2) | 将 **Multimodal T1 + FLAIR MRI** 合成为 **Tau‑PET**，首次引入 **Partial Information Decomposition (PID)** 导向的 **vector‑quantized encoder** 与 **Half‑UNet** 解码，分离冗余、唯一、互补信息并保持结构。| ① PID 把潜在空间拆解为 **冗余/唯一/互补** 三类；② Half‑UNet 用 **edge‑conditioned pseudo‑skip connections** 替代直接跳跃，提升细节保持。| 605/83（ADNI‑3 & OASIS‑3）对比 VAE、VQ‑VAE、UNet、SPADE‑UNet，指标覆盖 **raw PET fidelity**, **SUVR**, **Braak‑stage**，提报 DQ2H‑MSE‑Inf 在原始 PET 重建及 Braak‑stage 追踪上均领先。 |
| **Instruction‑based Image Editing** (15) | 将 **Chain‑of‑Thought (CoT) Planning**、**Region Reasoning** 与 **Hint‑guided Diffusion** 三步结合，实现复杂指令下的交互式编辑；通过 **多模态 CoT** 框架在大型语言模型中生成子‑prompt，显著提升编辑质量。|   ① LLM 负责 “规划” 子指令；② 专门的编辑区域生成网络基于 **multi‑modal LLM** 进行区域定位；③ 采用 **Stable Diffusion** 的大小提示 (hint) 引导生成。| 在真实世界复杂图像上对比前置流水线（LLM+分割+编辑）显示 **编辑成功率** 与 **视觉质量** 均有显著提升。|
| **MoFit** (27) | **Caption‑Free** 成员推断框架，通过 **模型拟合的伪条件** (surrogate) 强化对未公开 caption 的攻击力度；两阶段：① 在未标注图像上优化噪声扰动得到 **模型‑拟合嵌入**，② 通过该嵌入生成不匹配的条件，放大成员图像的 conditional loss。| 关键在 **surrogate‑driven embedding extraction**，不依赖任何外部 VLM 生成的 caption，解决 “无标签” 场景的隐私审计。| 在 **Diffusion**（多模型）与 **多个公开数据集** 上实验，攻击成功率显著高于 VLM‑caption 基线，接近使用真实 caption 的上限。 |
| **SubspaceAD** (61) | 完全 **training‑free** 的少样本异常检测；利用 **DINOv2** 冻结特征，构建 **PCA 子空间** 捕获正常变异，残差即异常分数。| 两步：① 从少量正常图像中抽取 patch‑level 特征；② 通过 **Principal Component Analysis** 建立低维子空间；③ 重建残差直接用于像素/图像级 AUROC。| 在 **MVTec‑AD** 与 **VisA** 上实现 **1‑shot** AUROC 超过 97%，超越所有已有少样本/记忆库方法。|
| **Decomposing Private Image Generation** (98) | 将 **DP** 约束聚焦在 **低频波段（Wavelet）** 上，通过两阶段：① 对低频系数使用 **DP‑SGD** 微调；② 高频部分使用公开 **超分辨率** 模型后处理，利用 DP 的后处理属性保留隐私。| 通过 **wavelet‑domain分层** 将隐私预算主要用于全局结构，减轻高频噪声对感官质量的影响。| 在 **COCO** 与 **MM‑CelebA‑HQ** 上对比 DP‑SGD、DP‑GAN，视觉质量与 FID 均大幅提升。|

**共性**：所有工作都围绕 **大型生成模型**（Diffusion、VAE、Transformer）与 **医学成像** 的跨模态映射或隐私安全；强调 **解释性**（PID、CoT、模型‑拟合）与 **低标注**（无 caption、无标注检索）策略。  

**差异**：  
- 2 与 15 偏向 **跨模态合成 / 编辑**（图→PET、指令编辑），关注 **医学可解释性** 与 **交互性**；  
- 27、61、98 面向 **安全隐私**，注重 **无监督/无训练** 攻击或检测。  

**趋势**：  
1. **跨模态解释性生成**：将 **信息分解** 或 **链式思考** 融入医学合成，可提升临床可解释性。  
2. **训练‑free 隐私审计**：模型‑拟合、子空间、波段 DP 将成为监管机构审计的标准工具。  

---

### 2.3 3D 重建、Gaussian Splatting 与几何初始化  

| 论文 | 核心贡献 | 方法要点 | 数据集 & 关键指标 |
|------|----------|----------|-------------------|
| **SwiftNDC** (4) | **Neural Depth Correction (NDC)** 生成跨视图一致的深度图，随后用于 **3D Gaussian Splatting (3DGS)** 加速高质量网格重建；显著减少 3DGS 的优化迭代次数。| ① NDC 通过神经网络纠正粗深度，保证多视图一致性；② 生成稠密点云 → 重投影过滤 → 初始化 3DGS；③ 兼容新视图渲染，提升渲染 fidelity。| 5 项数据集（2 供网格，3 供新视图），在 Mesh 重建与 Novel‑view synthesis 上分别实现 **运行时间 30%‑40%** 缩短、质量提升。 |
| **GIFSplat** (7) | **Iterative residual‑only feed‑forward** 框架，融合 **diffusion prior** 在每轮渲染中对 3D Gaussian 进行细化，保持 **秒级** 推理且无需显式相机位姿。| ① 小规模残差网络执行 **前向** 更新；② 通过 **Distillation** 将冻结的 diffusion prior 注入 **Gaussian‑level** 线索；③ 支持稀疏无姿态输入。| 在 **DL3DV**, **RealEstate10K**, **DTU** 上 PSNR 提升 **+2.1 dB**，渲染时间保持 **1‑2 秒**。 |
| **BetterScene** (10) | 将 **Stable Video Diffusion (SVD)** 的 **VAE** 端进行 **Temporal Equivariance** 与 **Vision Foundation Model (VFM) 对齐**，改进 3DGS 的特征输入，实现 **稀疏/无约束** 照片的高质量 NVS。| ① 正则化 VAE 时空等变性；② 通过 **VFM 对齐表示**（如 CLIP）调优 VAE；③ 3DGS 负责几何，SVD 提升细节一致性。| 在 **DL3DV‑10K** 数据集上超越 SOTA，尤其在细节保真度与视角一致性方面。 |
| **GSTurb** (41) | 用 **光流‑指导** 的 **tilt‑correction** 与 **Gaussian splatting** 统一建模 **非等向模糊 (non‑isoplanatic blur)**，实现大气湍流图像恢复。| ① 用 Gaussian 参数表示 **tilt** 与 **blur**，在多帧上联合优化；② 融合光流纠正得到更准确的 tilt；③ 兼容 3DGS 渲染管线。| 在 **ATSyn‑static**, **TSRWGAN Real‑World**, **CLEAR** 上 PSNR +1.3 dB（~4.5%），SSIM +0.048（~5.8%）。 |
| **PackUV** (65) | 将 **Gaussian 属性** 打包至 **多尺度 UV Atlas**，实现 **4D volumetric video** 的 **视频标准编解码** 兼容存储；并通过 **flow‑guided Gaussian 标记** 与 **关键帧** 保证时空一致性。| ① 将所有 Gaussian 属性映射至 UV 纹理；② 直接在 UV 域优化 Gaussians（PackUV‑GS）；③ 使用流‑引导标记保证动态 Gaussians 稳定。| 在自建 **PackUV‑2B**（>2 B 帧）后，实现 **30 分钟** 长序列的渲染质量领先且可使用 **FFV1** 编码。 |
| **LaGS** (82) | **Latent Gaussian Splatting** 结合 **panoptic occupancy** 与
