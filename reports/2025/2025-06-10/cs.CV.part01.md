# 2025-06-10 · cs.CV · Part 1/1

> 论文数：103 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑10 cs.CV 研究动态报告  
（共 103 篇论文）

> **报告撰写原则**  
> - 所有信息均严格依据摘要正文，未出现的内容不做推断。  
> - 论文专有名词、模型、数据集均保持原英文形式。  
> - 按研究方向分组，先概括共性，再逐篇指出创新点和实验亮点。  
> - 兼顾技术细节与科普解释，使非专业读者也能够把握核心贡献。  

---

## 1. 本日热点概览  

| 方向 | 代表性论文 (编号) | 主要趋势 |
|------|-------------------|----------|
| **高效注意力与 Mamba 结构** | 1 SEMA、24 Transformers Meet Hyperspectral Imaging、44 InceptionMamba、23 DGMR、29 ECMNet、45 RS‑MTDF 等 | 将 **Mamba / State‑Space** 模块与轻量化技巧相结合，解决 Transformer 的 **二次计算** 与 **长程依赖** 问题；同时通过 **稀疏化、权重剪枝、MLP 减少** 降低参数/算力。 |
| **视觉‑语言（V‑L）对齐 & 多模态理解** | 6 MedMoE、10 SCALE、14 MLVTG、15 Robust Visual Localization、20 Cross‑Subject EMG、22 HD‑EPIC VQA、36 ATAS、38 VReST、41 TraGraph‑GS、58 DiscoVLA、62 Hyperbolic Dual Aug、71 ORIDa、74 ALTA、79 Dispersive Loss 等 | 通过 **Mixture‑of‑Experts、跨模态对齐评估、语言模型引导、对比学习** 提升不同视觉模态（图像、视频、医学影像、遥感、三维）与文本之间的语义匹配；强调 **数据质量评估** 与 **模型公平性**。 |
| **扩散模型与生成质量/效率提升** | 5 Step AG、11 ALG、16 LiftVSR、30 RoboSwap、31 SurfR、33 TMCCL、46 MARMOT、50 Discretized‑RF、59 PoE、63 SkipVAR、71 ORIDa (生成式数据)、82 Cosmos‑Drive‑Dreams、90 Seedance 1.0、91 CREPA、83 MagCache 等 | 重点在 **降低采样步数、引入频率/低通引导、层级缓存、动‑静态融合、跨模态知识组合**，实现 **更快、更逼真** 的图像/视频生成；同时探讨 **表示正则化** 与 **多模型知识融合**。 |
| **专用数据集与基准** | 2 OpenRR‑1k、7 DCID、13 UniCaCLF、17 TrajFlow、18 SPP、24 HSI Survey、27 SAMSelect、28 Prob‑guided Sampler、42 SceneSplat++、47 Landsat‑Bench、48 HomographyAD、52 HRSino、57 StreamSplat、68 Cross‑Spectral Body Rec、71 ORIDa、80 Princeton365、86 AVA‑Bench、90 Seedance 1.0、96 ESRGAN‑Faster‑RCNN、98 Iron‑Ore Pellets 等 | 以 **真实世界、跨域、跨模态** 为目标，大幅提升 **数据稀缺场景**（反射、屏幕摩尔条纹、事件摄像、野外遥感、医学超声、NLOS 瞬变成像等）的训练与评估可靠性。 |
| **医学影像与临床 AI** | 3 STNet、6 MedMoE、55 HT、61 MIRAGE、74 ALTA、78 DIsoN、84 VidBridge‑R1、87 BakuFlow、93 UFM、99 STT、101 Hand Pose、102 ContextLoss、103 JAFAR 等 | 关注 **多尺度光谱-空间注意力、跨模态诊疗报告对齐、低资源标注、弱监督分割、异常检测、3D 场景重建**，以及 **模型可解释性与公平性**。 |
| **Robustness、Fairness 与安全** | 8 SECOND、25 ABSLD、28 Prob‑guided Sampler、31 SurfR、48 HomographyAD、50 Discretized‑RF、62 Hyperbolic Dual Aug、69 SEE、73 Adverse‑Weather LiDAR、79 Dispersive Loss、92 PatchGuard、94/95 Quantized YOLO‑Tiny、97 RefAV 等 | 通过 **选择性解码、对比学习、对齐蒸馏、可分辨率约束、对抗鲁棒**，提升模型在 **噪声、遮挡、天气、分布漂移、对抗攻击** 下的可靠性。 |
| **三维感知、渲染与重建** | 12 MARMOT、31 SurfR、32 Orientation‑Aligned 3D、41 TraGraph‑GS、42 SceneSplat++、46 MARMOT、57 StreamSplat、58 VReST (推理树搜索)、71 ORIDa、72 ADAM、84 HOMA、88 Bias Analysis、89 CAIRe、94/95 YOLO‑Tiny (航拍) 等 | 结合 **稀疏采样、时空注意力、图结构、生成式渲染、点云特征、Gaussian Splatting**，实现 **大规模场景、实时动态、姿态对齐** 的高效建模。 |

> **综述**：本日的 103 篇论文延伸了 **“效率‑可扩展‑跨模态”** 三大主线。从 **Mamba‑State‑Space** 到 **Mixture‑of‑Experts** 再到 **Diffusion‑Low‑Pass/Adaptive Guidance**，学术界正不断探索在 **算力受限、数据稀缺、任务多样** 环境下保持 **视觉理解** 或 **生成质量** 的方法；与此同时，**数据集建设** 与 **基准体系**（OpenRR‑1k、Landsat‑Bench、AVA‑Bench 等）提供了评估新技术的根基。

下面分主题详细阐述每篇论文的核心贡献、方法要点与实验亮点。

---

## 2. 高效注意力与 Mamba 系列（Transformer 的算力瓶颈）

| 编号 | 论文 | 核心贡献 | 方法亮点 | 任务/数据 | 实验结果 |
|------|------|----------|----------|-----------|----------|
| **1** | **SEMA: a Scalable and Efficient Mamba like Attention via Token Localization and Averaging** | 通过 **token localization** 避免注意力的 “分散（dispersion）” 现象；用 **算术平均** 捕捉全局信息，实现 **Mamba‑style** 的线性注意力可扩展性。 | 提出 **generalized attention** 框架并证明随 key 增多权重趋同；在 **Imagenet‑1k** 上对比 Vision‑Mamba 系列，**在相同参数规模下** 在更大分辨率图像上取得 **更高准确率**。 |
| **23** | **Diversity‑Guided MLP Reduction (DGMR)** | 针对大型 Vision‑Transformer 中 **MLP 参数占比** 极高的问题，提出 **Gram‑Schmidt 剪枝** + **多样性保留**；只用 **0.06 %** 的 LAION‑2B 数据即可恢复性能。 | 在 **EVA‑CLIP‑E (4.4 B)** 上实现 **71.5 %** 参数/ FLOPs 减少，**无性能下降**；展示了 **模型压缩 + 少量数据** 的强大恢复能力。 |
| **24** | **Transformers Meet Hyperspectral Imaging: A Comprehensive Study** | 首次系统梳理 **300+** 论文，归纳 HSI‑Transformer 管道（预处理、Tokenization、Positional Encoding、Spatial‑Spectral Attention 等）。 | 通过 **星图**（Survey）指出 **标注稀缺、光谱维度高、计算代价** 为主要瓶颈；提出 **轻量化、跨域、解释性** 为未来方向。 |
| **44** | **InceptionMamba** | 将 **InceptionNeXt** 中的 **1‑D 条纹卷积** 替换为 **orthogonal band convolutions**，并在主干加入 **Bottleneck Mamba** 以提升全局建模。 | 在 **ImageNet** 与下游任务（检测、分割）上取得 **SOTA 参数/ FLOPs 效率**，验证了 **卷积+State‑Space** 的协同增益。 |
| **29** | **ECMNet: Lightweight Semantic Segmentation with Efficient CNN‑Mamba Network** | 将 **CNN** 与 **Mamba** 通过 **Capsule‑based** 框架融合，提出 **Enhanced Dual‑Attention Block (EDAB)**、**Multi‑Scale Attention Unit (MSAU)** 与 **Mamba‑enhanced Feature Fusion Module (FFM)**。 | 在 **Cityscapes** 上得到 **70.6 % mIoU**（仅 0.87 M 参数），展示 **超轻量化 + 长程依赖** 的平衡。 |
| **45** | **RS‑MTDF: Multi‑Teacher Distillation and Fusion for Remote Sensing Semi‑Supervised Semantic Segmentation** | 利用 **DINOv2** 与 **CLIP** 两个 **Vision Foundation Models** 作为 **多教师**，在 **Remote Sensing** 半监督分割中提供 **强语义先验**。 | 在 **LoveDA** 等数据集上，在 **低标注比例** （5 %）下实现 **SOTA** IoU，证实了 **跨模型知识蒸馏** 对遥感分割的价值。 |
| **57** | **StreamSplat: Towards Online Dynamic 3D Reconstruction from Uncalibrated Video Streams** | **全前向**（feed‑forward）框架，将 **动态 3D Gaussian Splatting** 与 **双向形变场**、**自适应 Gaussian 融合** 结合，实现 **任意长度视频流** 的 **实时** 重建（相较于优化‑based 方法 **1200×** 加速）。 | 在 **Dynamic (e.g., Dyna3DP)** 和 **Static** 数据集上保持 **SOTA 渲染质量**，证明了 **在线 3D 重建** 的可行性。 |
| **62** | **Hyperbolic Dual Feature Augmentation for Open‑Environment** | 在 **双曲空间** 中为 **Seen/Unseen 类** 同时生成增强特征；采用 **Neural ODE + Meta‑learning** 估计类别分布，并加入 **层级结构正则化**。 | 在 **类增量学习、Few‑shot Open‑Set**, **Zero‑Shot** 等 5 项任务上显著提升，展示 **开放环境** 中的 **特征增强** 潜力。 |
| **71** | **ORIDa: Object‑centric Real‑world Image Composition Dataset** | 规模 **30 k** 张真实拍摄图像，提供 **事实‑反事实** 组合（对象位置变化）与 **单独背景**；首次在 **真实世界** 场景下提供 **大规模对象合成** 基准。 | 通过 **GAN/Diffusion** 进行对象合成实验表明 **真实性、光照、几何一致性** 是当前模型的主要瓶颈。 |
| **78** | **DIsoN: Decentralized Isolation Networks for Out‑of‑Distribution Detection in Medical Imaging** | **不共享原始训练数据**，仅通过 **模型参数交换** 实现 **跨机构 OOD 检测**；加入 **类条件化** 进一步提升针对性。 | 在 **皮肤、胸片、乳腺、组织病理** 4 大医学影像上 12 项 OOD 任务均优于现有方法，兼顾 **隐私** 与 **检测效果**。 |

### 小结  
- **Mamba／State‑Space** 已从 **纯视觉分类** 向 **语义分割、点云、遥感** 迁移，凭借 **线性时序建模** 与 **低计算量** 成为 **大模型轻量化** 的主流结构。  
- **MLP 削减**、**权重多样性保留** 以及 **跨模型蒸馏** 正在解决 **参数膨胀** 与 **算力瓶颈**。  
- 这些技术为 **Vision‑Language、生成模型** 提供了 **高效特征骨干**，后续章节将看到它们的直接落地。

---

## 3. 视觉‑语言（Vision‑Language）与跨模态对齐

| 编号 | 论文 | 任务定位 | 创新点 | 数据/基准 | 关键实验 |
|------|------|----------|--------|-----------|----------|
| **6** | **MedMoE: Modality‑Specialized Mixture of Experts for Medical Vision‑Language Understanding** | 医学图文检索 | **MoE** 根据报告类型动态路由 **Swin‑Transformer** 特征金字塔的 **模态专家**；无需 **模态特定标注** 即可实现 **局部对齐**。 | 多模态医学基准（XRay, CT, 超声） | 在 **检索/对齐** 指标上显著优于统一特征提取器。 |
| **10** | **SCALE (Single modality data quality and Cross modality Alignment Evaluation)** | VLM 指令调优数据筛选 | 多模态任务归类 + **自动生成通用/任务特定 caption**；评估 **对齐、清晰、稀缺性、文本连贯性、图像清晰度**。 | 多模态指令数据（共 7 M 条） | 实证显示 **只用 0.06 % 数据** 即可恢复原有模型性能，强调 **数据质量评估** 重要性。 |
| **14** | **MLVTG: Mamba‑Based Feature Alignment and LLM‑Driven Purification for Multi‑Modal Video Temporal Grounding** | 视频时间定位 | **MambaAligner** 替代 Transformer 捕获时序；**LLMRefiner** 使用冻结 LLM 层传递语义先验，无需微调。 | QVHighlights、Charades‑STA、TVSum | 取得 **SOTA**，说明 **结构化时序 + 语言先验** 的协同效应。 |
| **15** | **Robust Visual Localization via Semantic‑Guided Multi‑Scale Transformer** | 绝对姿态回归 | **层次化 Transformer** 跨尺度融合几何 + 语义；使用 **神经场景表示** 进行语义监督。 | TartanAir（动态天气） | 在 **光照/遮挡/动态对象** 场景中显著超越传统视觉里程计。 |
| **20** | **Towards Cross‑Subject EMG Pattern Recognition via Dual‑Branch Adversarial Feature Disentanglement** | EMG 模式识别跨受试者 | **双支路对抗网络** 同时学习 **模式特征** 与 **受试者特征**；实现 **零校准** 识别。 | 多中心 EMG 数据 | 在未见受试者上优于所有基线，证明 **特征解耦** 的可迁移性。 |
| **36** | **ATAS: Any‑to‑Any Self‑Distillation for Enhanced Open‑Vocabulary Dense Prediction** | 开放词汇检测/分割 | 仅用 **未标注图像** 进行 **自蒸馏**，同时保持 **语义连贯** 与 **细粒度对齐**。 | COCO‑Stuff、ADE20K | 在 **open‑vocab detection** 与 **segmentation** 上显著提升，验证 **无监督细粒度对齐** 的可行性。 |
| **38** | **V
