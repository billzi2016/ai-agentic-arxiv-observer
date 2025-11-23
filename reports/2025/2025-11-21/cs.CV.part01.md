# 2025-11-21 · cs.CV · Part 1/1

> 论文数：129 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑11‑21 cs.CV 研究动态报告**  
（共 129 篇论文，全文基于摘要，未进行任何推测）

---

## Ⅰ 热点方向概览

| 方向 | 代表性技术/模型 | 关键任务 / 场景 | 主要数据集 |
|------|----------------|----------------|------------|
| **骨骼/姿态与遮挡恢复** | Parts‑Mamba、Stable‑Invertible GCN、Label‑Efficient GCN | 人体动作识别、少标注骨骼分类 | NTU‑RGB+D 60/120 |
| **图匹配与最优传输** | Joint Gromov‑Wasserstein (JGW) | 多对象/多形状匹配 | 合成与生物分子数据集 |
| **扩散模型在逆问题、超分辨率、图像恢复中的应用** | REPA、Warm Diffusion、DGAF‑VSR、One‑step Diffusion Transformer (ODTSR) | 超分辨率、去模糊、去噪、逆问题求解 | NTU‑RGB+D、Real‑ISR、多个视频/图像基准 |
| **专用感知任务（玻璃、透明、光学）** | NFGlassNet、Refracting Reality、Parameter‑Free Neural Lens Blur | 玻璃表面检测、真实透明渲染、镜头模糊合成 | 3.3 K flash/no‑flash 对、Real‑World 镜头数据 |
| **多模态音视频推理与基准** | R‑AVST、OmniGround、FingerCap、RacketVision、VisReason | 细粒度时空推理、手部动作描述、球拍运动分析 | 5 K+视频、3 475 视频、40 K 手部视频 |
| **大语言模型／视觉‑语言模型的安全、隐私、文化与公平** | MultiPriv、Q‑REAL、ConfusedTourist、Intervene‑All‑Paths、ATAC、Q‑REAL、Vision‑Language “Hallucination” 研究 | 隐私推理、真实感与可信度评估、文化鲁棒性、幻觉抑制 | 3 088 张 AI‑生成图像、语言‑图像对等 |
| **医学/生物影像重建** | Flow‑Guided Implicit Neural Representation、ReBrain、MatPedia、SPECTRE、Radiomap 估计等 | 动态 MRI、跨模态 CT→MRI、材质合成、CT 预训练 | 动态心脏 MRI、CT 大规模公开数据 |
| **3D 场景重建、Gaussian Splatting、SLAM & 3D‑Gaussian 优化** | Gradient‑Driven Natural Selection (GNS)、SPAGS、SING3R‑SLAM、SuperQuadricOcc、PEGS、REArtGS++ 等 | 稠密 3D 重建、实时 SLAM、动态场景、柔性对象 | 3DGS 基准、KITTI‑360、合成与真实数据 |
| **模型压缩、硬件部署、边缘推理** | DMG‑YOLO、Dynamic Range‑Aware Quantization、Equivariant‑Aware Structured Pruning、FPGA‑Friendly Image Compression | 小目标检测、质量‑率压缩、实时部署 | VisDrone2019、NWPU VHR‑10、FPGA 资源 |
| **图像/视频去噪、异常、复原** | DeltaDeno、Delta‑Denoising、ReCoVAD、Delta‑Denoising、Real‑Noise Decoupling、Delta‑Deno, etc. | 零样本异常生成、稀疏推理、噪声建模 | 公共异常检测数据集、HSI 噪声数据 |
| **新数据集与基准** | OmniGround、R‑AVST、OmniPT、Q‑REAL、MultiPriv、FingerCap、VisReason、FireScope‑Bench、OmniGround、R‑AVST 等 | 多模态时空 grounding、细粒度计数、文化对齐、火灾风险 | 3 475 视频、5 K+ 视频、49 K 图像等 |
| **自监督 / 表征学习** | MuM、DSeq‑JEPA、Warm Diffusion、Flow‑Guided INR、Blob‑Loss、DReX 等 | 多视图 3D 表征、对比学习、视觉复杂度预测 | ImageNet、IC9600、Swin 等 |
| **可解释、可控生成** | FLUID、ChainV、ShowMe、Loomis‑Painter、Refracting Reality、One‑step Diffusion Transformer、Personalized Reward Modeling 等 | 脸部去标识、推理链压缩、指令式编辑 | CelebA‑HQ、COCO、Open‑World 等 |
| **跨模态检索、增强匹配** | Q‑REAL、A Little More Like This、FisheyeGaussianLift、Range‑Edit、Vision‑Language Retrieval 等 | 文本‑图像检索、LiDAR 场景编辑、全景映射 | Flickr30k、COCO、KITTI‑360 |
| **鲁棒性、对抗防御、幻觉抑制** | ATAC、Neighbor GRPO、ATAC、Gradient‑Driven Natural Selection、Intervene‑All‑Paths、ATAC、ATAC、ATAC 等 | 对抗鲁棒、生成模型对齐、幻觉削减 | ImageNet‑A、CLIP 基准 |
| **机器人感知与行为** | VLA‑4D、Planning‑with‑Sketch‑Guided‑Verification、DiffRefiner、OmniPT、R‑AVST、Video‑R4、REArtGS++、VR‑LMM 等 | 机器人操作、轨迹规划、视觉‑语言动作预测 | NAVSIM v2、Bench2Drive、REAL‑TIME 机器人数据 |

> **总体趋势**：  
> 1. **统一模型/多任务统一**（如 UniModel、UniModel、MatPedia、Uni‑Model）在视觉‑语言、材质、图像‑文本生成之间进行跨模态统一，强调 **“一模型多任务”** 的可推广性。  
> 2. **扩散模型向多模态、逆问题、低步数方向渗透**，出现 **REPA、Warm Diffusion、One‑step Diffusion Transformer** 等“高效‑高质量”方案。  
> 3. **基于几何约束的 3D 再现**（Implicit Neural Representation、Gaussian Splatting、SuperQuadric、Sparse Voxel）逐步取代传统多视图 MVS，强调 **可微分几何、显式物理先验**。  
> 4. **隐私与伦理评估数据集**（MultiPriv、Q‑REAL、ConfusedTourist、Vision‑Language “Hallucination” 研究）快速涌现，表明社区对模型安全、文化公平的关注已进入主流。  
> 5. **硬件‑感知压缩**（FPGA Image Compression、Equivariant‑Aware Pruning、Dynamic Range‑Aware Quantization）继续深化，目标是 **边缘实时部署**。  
> 6. **新基准与大规模标注**（OmniGround、R‑AVST、VisReason、FireScope‑Bench）提供更贴近真实世界的复杂查询，为评估模型的 **时空推理、语言对齐、跨域泛化** 提供平台。

---

## Ⅱ 细分主题与代表性工作

### 1. 骨骼与姿态识别、遮挡恢复  
- **Parts‑Mamba**（[1]）提出 **GCN‑Mamba** 混合网络，利用 **part‑level scanning** 与 **parts‑body fusion** 机制，在 NTU‑RGB+D 60/120 各类遮挡设置下提升 **12.9 %** 准确率。  
- **Stable‑Invertible GCN**（[77]）通过学习 **信息表征的获取函数** 以及 **可逆 GCN** 将数据映射至更易捕获的潜在空间，实现 **标签高效** 的骨骼动作分类。  
- **Label‑Efficient Skeleton‑based Recognition**（[77]）利用 **可逆 GCN** 进行最信息子集的主动标注，显著降低标注成本。

> **共性**：都针对 **骨骼序列的稀疏/遮挡问题**，引入 **全局上下文捕获**（Mamba、可逆映射）或 **主动学习**（信息获取）来提升鲁棒性。  

### 2. 多对象匹配与 Gromov‑Wasserstein  
- **Joint Gromov‑Wasserstein (JGW)**（[2]）扩展传统 GW 到 **多对多** 匹配，提供 **非负差异度** 并在 **点云** 上使用 **熵正则化** 进行高效求解，在形状匹配与生物分子对齐中表现优于已有变体。

### 3. 扩散模型在逆问题、超分辨率、图像恢复  
| 论文 | 创新点 | 任务 |
|------|--------|------|
| **Align & Invert**（[3]）| 将 **Diffusion / Flow** 与 **DINOv2** 表征对齐（REPA）做为正则，提升超分辨率、去模糊、框内填充等逆问题的感知质量并降低扩散步数。 |
| **Warm Diffusion**（[6]）| 引入 **Blur‑Noise Mixture Diffusion (BNMD)**，通过 **频谱分离** 同时利用模糊与噪声，提出 **Blur‑to‑Noise Ratio** 进行理论分析，显著改善生成质量。 |
| **DGAF‑VSR**（[10]）| 在 **Video SR** 中加入 **Optical Guided Warping** 与 **Feature‑wise Temporal Condition**，在特征域做稠密对齐，取得 **35.82 % DISTS** 降低、+0.20 dB PSNR。 |
| **One‑step Diffusion Transformer (ODTSR)**（[47]）| 采用 **Noise‑Hybrid Visual Stream** 与 **Fidelity‑aware Adversarial Training**，实现 **单步** 推断且支持 **中文场景文字 SR** 的可控生成。 |
| **DeltaDeno**（[9]）| 零样本异常生成，通过 **双分支 Diffusion** 计算 **去噪差分** 形成缺陷掩码，再进行局部 inpainting，实现异常合成与下游检测提升。 |
| **REArtGS++**（[36]）| 在 **Planar Gaussian Splatting** 上加入 **Temporal Geometry Constraint**，重建可变形对象的表面与关节参数，兼顾 **类别无关** 与 **时空一致**。 |
| **REArtGS++**（[36]）| 引入 **时间连续几何约束** 通过 **Taylor 展开** 保持平面 Gaussians 与深度的一致性。|

> **共性**：这些工作均围绕 **扩散模型的效率‑质量平衡**、**跨模态对齐**（视觉编码器、语言模型）以及 **时空一致性约束**（视频、3D 重建）展开。

### 4. 玻璃、透明、光学特效检测  
- **NFGlassNet**（[4]）利用 **Flash/No‑flash** 反射对比，提出 **Reflection Contrast Mining** 与 **Reflection Guided Attention** 模块，在自建 3.3 K 对图像数据上超越现有边界方法。  
- **Refracting Reality**（[75]）在生成图像时显式执行 **Snell 定律** 的像素映射与融合，使用 **第二幅全景图** 补全不可见折射线，实现 **光学可解释的透明对象** 合成。  
- **Parameter‑Free Neural Lens Blur Rendering**（[30]）直接从 RGB 图像估计 **Circle‑of‑Confusion (CoC)**，无需深度或相机参数，即可实现 **高保真相机散焦** 效果。

### 5. 多模态音视频推理、时空 grounding 与新基准  
| 论文 | 关键贡献 | 数据/任务 |
|------|----------|-----------|
| **R‑AVST**（[5]）| 建立 **R‑AVST** 数据集（5 K 未剪辑视频、27 K 目标、100 类事件），并提出 **AVST‑Zero** 基于强化学习的无中间监督模型，推动 **细粒度音视频时空推理**。 |
| **OmniGround**（[12]）| 提供 **3 475 视频、81 类** 的复杂 STVG 标注，创新 **Forward‑Backward‑Refinement** 注释流程与 **DeepSTG** 评价框架，发现实际场景下 **m_tIoU、m_vIoU** 均下降约 **10 %**。 |
| **FingerCap**（[15]）| 采集 **FingerCap‑40K** 手部细粒度动作视频，推出 **FiGOP**（关键帧 + 手部关键点）提升时间稀疏性，显著改善 Video‑MLLM 对 **指尖动作** 的理解。 |
| **VisReason**（[109]）| 发布 **VisReason** 489 K 视觉 CoT 示例，包含四大领域的 **多轮推理过程**，并提供细化版 **VisReason‑Pro**，在 Qwen2.5‑VL 微调后显著提升 **多步视觉推理** 能力。 |
| **FireScope‑Bench**（[52]）| 将卫星影像、气候数据与 **专家标注火险栅格** 结合，提出 **FireScope** VLM‑驱动的 **推理‑生成** 框架，实现跨洲 (USA → Europe) 的火灾风险预测。 |
| **OmniPT**（[21]）| 在 **Open‑Set Domain Generalization** 中加入 **细粒度语义增强**，通过 **双重对比学习** 与 **语义‑驱动扩散** 生成 **hard‑negative**，提升未知类区分能力。 |

> **共性**：均通过 **大规模标注+多任务评估** 推动 **细粒度时空推理**（音‑视、手部、运动）以及 **跨模态/跨域** 能力，强调 **数据层面** 的复杂度与 **模型层面** 的对齐、强化学习或 RL‑based 优化。

### 6. 隐私、伦理、文化与模型幻觉  
- **MultiPriv**（[13]）首次提供 **个人层级隐私推理** 基准，定义 **PPR 框架**，在 50+ VLM 上发现 **60 %** 可实现 **80 %** 的隐私推理准确率。  
- **Q‑REAL**（[7]）构建 ** realism / plausibility** 双维度评估数据 (3 088 张 AI‑图像) 与 **Q‑Real Bench** 两任务（判断、定位），并通过微调提升 MLLM 在细粒度评估上的表现。  
- **ConfusedTourist**（[28]）提出 **文化对抗鲁棒性** 测试，显示在 **图像堆叠** 与 **生成扰动** 下模型注意力显著偏移，导致性能大幅下降。  
- **Intervene‑All‑Paths**（[66]）系统解析 LVLM
