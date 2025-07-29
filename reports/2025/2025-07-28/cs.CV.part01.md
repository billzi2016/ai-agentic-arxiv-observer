# 2025-07-28 · cs.CV · Part 1/1

> 论文数：89 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑07‑28 cs.CV 日度研究动态报告  

**文献总览**：本日共收录 **89** 篇计算机视觉（cs.CV）论文，涉及 3D 重建与动画、超分辨率图像合成、视觉‑语言模型（VLM）以及跨模态推理、医学影像分割、遥感/无人机图像注册、视频理解、深伪检测与隐私保护、农业智能感知、轻量化目标检测等多个热点方向。  
以下报告按 **主题聚类** 展开，先概述每一大方向的共同趋势与技术亮点，再对每篇论文的核心贡献、方法要点、实验对象与主要结果逐一阐述，力求让非专业读者也能快速把握前沿进展。

---

## 1. 热点方向概览  

| 主题 | 代表性技术趋势 | 关键创新点 |
|------|----------------|-----------|
| **3D 面部/场景重建 & 动画** | 端到端联合学习、Blendshape + 3DMM、音频驱动的个性化动画、无标记姿态捕获 | JOLT3D †、MemoryTalker、Learning Phonetic Context‑Dependent Viseme、GaRe、$S^3$LAM |
| **高分辨率图像合成 & 加速** | 稀疏自适应推理、Diffusion → GAN 混合、预训练Diffusion模型的逆向初始化 | SparseVAR、HYPIR、HDR Environment Map Estimation、AIComposer |
| **视觉‑语言模型（VLM）与跨模态推理** | 多编码器协同、Token Pruning、LLM 辅助属性挖掘、跨模态安全张量、少样本/少标注基准 | AgroBench、T2VParser、BCT‑CLIP、TransPrune、METEOR、Security Tensors |
| **医学影像分割 & 重建** | “时序”切片建模、全局连通性保持、跨尺度注意、基于分子/遗传信息的多模态诊断 | M‑Net、GLCP、Style‑Aware Blending、OmniBrain、GTAD、Enhancing DeepFake Detection |
| **遥感/无人机图像注册 & 融合** | 自动‑Skeleton 对齐、跨谱段融合、结构化多模态对齐、轻量化算子 | Automated 3D‑GS Registration, LSFDNet, ATR‑UMMIM, $S^3$LAM |
| **视频理解与异常/检索** | 对象‑中心时序学习、双分支多尺度时空特征、部分对齐的检索框架 | DAMS、T2VParser、Compositional Video Synthesis、Dual‑Guidance SSL Action Detection |
| **深伪/隐私‑安全** | 大规模音视频伪造基准、联邦学习保密、跨模态频域特征、可解释安全张量 | AV‑Deepfake1M++, FED‑PsyAU, HAMLET‑FFD, Security Tensors |
| **农业/小目标检测** | 小目标专用检测头、无标注数据集、Plant‑专用 VLM 基准 | 改进 YOLOv8 小目标检测、AgroBench、Rice Spikelet Detection |
| **轻量化/边缘推理** | 知识蒸馏+早退出、Token 裁剪、适配低功耗硬件 | Lightweight Remote‑Sensing Classification, TransPrune, METEOR, LSFDNet |
| **新基准与数据集** | 真实场景多模态、医‑证据对齐、历史文档检索、ID‑伪造、4D 空间智能 | AgroBench、FantasyID、AV‑Deepfake1M++, JWB‑DH‑V1、RingMo‑Agent、Reconstructing 4D Spatial Intelligence |

> **整体趋势**：  
> 1. **端到端多任务联合**（如 3D MM ↔ Talking‑Head、MRI 切片 ↔ 序列建模）成为提升质量的关键。  
> 2. **稀疏/自适应推理** 在高分辨率生成（SparseVAR）和大模型加速（TransPrune、METEOR）中广泛落地。  
> 3. **跨模态安全与隐私**（FED‑PsyAU、Security Tensors）开始与传统视觉任务同台竞技。  
> 4. **专用基准**（AgroBench、FantasyID、ATR‑UMMIM）推动细分场景从“实验室”走向“真实部署”。  
> 5. **LLM 与视觉模型的深度融合**（LLM‑guided 属性挖掘、LLM‑安全张量）显示出在少样本推理、可解释性和安全管控方面的潜力。

---

## 2. 3D 面部/场景重建与动画  

| # | 论文 | 核心贡献 | 方法要点 | 任务/实验 |
|---|------|----------|----------|----------|
| **1** | **JOLT3D: Joint Learning of Talking Heads and 3DMM Parameters with Application to Lip‑Sync** | 首次将 **3D MM** 重建与 **Talking‑Head** 合成**端到端联合**学习，得到基于 **FACS** 的 blendshape 表达，专为口型同步设计。 | - 同时优化 3D 脸部重建网络 + 说话头合成网络<br>- 采用 FACS‑驱动的 blendshape 表示<br>- **Lip‑Sync** 流程中解耦原始下巴轮廓与同步后轮廓，降低嘴部抖动 | 生成高质量说话头，定量提升视觉逼真度；在口型同步任务上显著降低抖动和下巴失真 |
| **16** | **MemoryTalker: Personalized Speech‑Driven 3D Facial Animation via Audio‑Guided Stylization** | 仅凭 **音频** 实现个性化 3D 脸部动画，无需身份标签或 3D 网格先验。 | 1️⃣ 记忆库（Memorizing）存储通用动作；2️⃣ 动画阶段（Animating）从记忆库检索并通过 **Audio‑Style** 特征调节；可自行学习说话人风格 | 在 LRS2、HDTF 数据集上比 SOTA 方法提升主观/客观评分，证明音频即可驱动个人风格 |
| **17** | **Learning Phonetic Context‑Dependent Viseme for Enhancing Speech‑Driven 3D Facial Animation** | 引入 **音素上下文** 进行 **Viseme** 过渡建模，显式处理共音现象，解决帧‑级重建导致的抖动。 | - **Viseme‑Coarticulation Weight** 依据音素前后上下文动态加权<br>- 替换传统 MSE 损失为 **上下文感知** 损失 | 在同样的说话数据集上实现更平滑、更自然的面部运动，量化指标（如 LVD）改善 |
| **8** | **GaRe: Relightable 3D Gaussian Splatting for Outdoor Scenes from Unconstrained Photo Collections** | 将 **3D Gaussian Splatting** 拓展至室外 **可重光**，通过 **光照分解** 实现多光源、阴影动态。 | - 残差‑基太阳可见度提取<br>- 区域监督 + 结构一致性损失保证光照分解物理性<br>- 基于光线追踪的阴影模拟 | 在室外真实照片集合上生成新视角 + 多光照渲染，视觉质量媲美专用重光模型 |
| **46** | **$S^3$LAM: Surfel Splatting SLAM for Geometrically Accurate Tracking and Mapping** | 将 **2D surfel splatting** 引入 **RGB‑D SLAM**，实现高几何精度的实时建图与定位。 | - 采用 2D 高斯 surfel 代替 3D Gaussian ellipsoid，降低计算复杂度<br>- 直接对 **surfels** 求摄像头位姿雅可比，提高收敛性<br>- 自适应表面渲染策略兼顾实时性 | 在合成与真实数据集上 BEV 误差显著低于基于 3D‑GS 的 SLAM，成功演示桌面级摄像头的 3D 会话 |
| **4** | **Automated 3D‑GS Registration and Fusion via Skeleton Alignment and Gaussian‑Adaptive Features** | 首个 **全自动** 多子图 **3D‑GS** 对齐与融合框架，摆脱手工选取参考子图的依赖。 | - 提取 **几何骨架**，使用 **Ellipsoid‑aware Convolution** 捕获 GS 属性<br>- 多因素 **Gaussian Fusion**，避免硬阈值过滤导致的信息损失 | 在 ScanNet‑GSReg 与自建 Coord 数据集上，姿态误差 ↓41.9 %（RRE），融合后 PSNR ↑10.11 dB，提升后续机器人感知可靠性 |
| **30** | **AIComposer: Any Style and Content Image Composition via Feature Integration** | 首个 **跨域图像拼接** 方法 **无需文字提示**，仅凭 **CLIP** 特征融合实现风格匹配与无缝合成。 | - 轻量 MLP 将前景/背景 CLIP 特征进行 **局部交叉注意** 融合<br>- 只做一次 **逆向插值** + 前向去噪，保持 Diffusion 先验 | 在自建跨域合成基准上 LPIPS ↓30.5 %，CSD ↓18.1 %；对比 SOTA 方法，质量提升显著且无需额外前置网络 |
| **47** | **Compositional Video Synthesis by Temporal Object‑Centric Learning** | 将 **SlotAdapt** 的对象‑中心表示扩展到 **视频**，实现 **时序一致** 的对象级生成与编辑。 | - 学习 **Pose‑Invariant** 对象槽，使用 **Diffusion** 条件化<br>- 支持对象增删改，保持跨帧身份不变 | 在多个视频生成基准（如 Kinetics‑Video‑Gen）上取得 **时序一致性** 与 **视觉质量** 双领跑的分数 |
| **48** | **Ensemble Foreground Management for Unsupervised Object Discovery** | 通过 **Min‑Cut + Ensemble** 产生 **前景 Union**，为无监督对象发现提供可靠的停止信号和前景判别。 | - 设计 **UnionCut**（基于图割的前景估计）<br>- 将其蒸馏为 **UnionSeg**（轻量 Transformer）<br>- 与现有 UOD 方法结合提升单目标发现、显著图与实例分割 | 在 VOC、COCO‑UOD 等基准上 **mIoU**、**AP** 均有显著提升 |
| **49** | **Not Only Grey Matter: OmniBrain for Robust Multimodal Classification of Alzheimer's Disease** | 融合 **MRI、Radiomics、基因表达、临床数据** 的 **跨模态** 框架，采用 **Cross‑Attention** 与 **Modality Dropout** 提升鲁棒性。 | - 统一模型的 **Cross‑Attention** 处理异构特征<br>- **Modality Dropout** 在训练时随机遮挡模态，提升跨域泛化 | 在 ANMerge（多模态）上 92.2 % 准确率；在仅 MRI 的 ADNI 上仍保持 70.4 % 以上，显示强泛化能力 |
| **50** | **DriveAgent‑R1: Advancing VLM‑based Autonomous Driving with Active Perception and Hybrid Thinking** | 将 **VLM** 引入自动驾驶，首次加入 **主动感知**（工具调用）与 **混合思考**（文本‑驱动 ↔ 视觉‑驱动）机制。 | - 三阶段 **Cascaded RL** 训练：基础语言规划 → 视觉工具触发 → 端到端微调<br>- 在复杂长尾场景中主动请求视觉证据 | 在内部 **Drive‑Internal** 与公开 **nuScenes** 数据集上，3B 参数模型的性能已接近闭源 GPT‑5 系统，同时保持部署友好 |
| **54** | **SCORPION: Addressing Scanner‑Induced Variability in Histopathology** | 首个 **扫描仪配对** 数据集，提供同一组织在五台扫描仪下的像素对齐图，用于评估 **跨扫描仪一致性**。 | - 2 400 张对齐补丁 + **SimCons**（增强数据增强 + 一致性损失）框架 | 在多个组织分类基准上提升跨扫描仪一致性，且不牺牲任务准确率 |
| **60** | **GTAD: Global Temporal Aggregation Denoising Learning for 3D Semantic Occupancy Prediction** | 提出 **全局时间聚合** 结构，利用 **历史帧** 的全局信息预测 **3D Occupancy**（可用于自动驾驶）。 | - **Latent Denoising** 网络聚合局部+全局时间特征<br>- 对每个时间步进行 **噪声抑制**，提升时序一致性 | 在 nuScenes 与 Occ3D‑nuScenes 上显著提升 mIoU 与 Occupancy‑AP，证明全局时间信息的价值 |
| **68** | **GPT‑IMAGE‑EDIT‑1.5M: A Million‑Scale, GPT‑Generated Image Dataset** | 通过 **GPT‑4o** 生成 150 万对 (指令, 原图, 编辑后图) 训练集，填补开源 **指令式图像编辑** 数据空白。 | - 统一三大公开编辑数据集 (OmniEdit, HQ‑Edit, UltraEdit) 并用 GPT‑4o 重生成提升质量<br>- 提炼指令、重新渲染提升语义对齐 | 在多项编辑基准（GEdit‑EN, ImgEdit‑Full, Complex‑Edit）上，Fine‑tuned Flux‑Context 超越所有公开模型，显著缩小与闭源模型差距 |
| **71** | **On Explaining Visual Captioning with Hybrid Markov Logic Networks** | 引入 **Hybrid Markov Logic Networks (HMLNs)** 为图像字幕生成提供 **可解释** 推理路径。 | - 学习 HMLN 分布以捕获训练实例对生成句子的贡献<br>- 条件化后通过 **示例影响度** 解释
