# 2025-11-09 · cs.CV · Part 1/1

> 论文数：45 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑11‑09 cs.CV 每日研究动态报告**  
（共 45 篇论文，约 9 900 词）

---

## 一、热点方向概览  

| 方向 | 核心主题 | 代表性创新点 | 关键数据/实验 |
|------|----------|--------------|---------------|
| **时空视频超分与重建** | 视频超分辨率、事件相机、动态场景重建 | 多尺度全局运动建模（MambaOVSR）、时序注意力与物理先验（TGVFM、Physics‑Informed Deformable Gaussian Splatting、SSViT） | 新建 **COVC**（中国戏曲）视频数据集、**Real‑world event**数据、**Modulo**视频基准 |
| **多模态视觉语言模型（VLM/LLM）** | 跨模态检索、语言驱动交互、视觉‑语言推理 | 全局低秩适配（MoRA）、视觉‑语言大模型迁移至事件相机（TGVFM）、人‑机城市设计（Scene‑Aware Urban Design） | **COVC**, **ADE20K‑sub**, **partABC**, **CulTi/TimeTravel** 等 |
| **生成模型与扩散技术的跨域迁移** | Diffusion在视觉、图形、几何、视频编辑中的应用 | 事件‑时序融合（TGVFM）、中心线图生成（LaneDiffusion）、姿态‑纹理混合（CoD²）、去噪‑时序双时钟（TTM） | 在 **nuScenes / Argoverse2**, **SUTech1K/CCPG/GREW**, **COCO/VideoDiffusion** 上显著提升 |
| **医学与病理图像分析** | 病理生存预测、超声 O‑RADS、可信 MIL、AI‑辅助诊断 | Log‑Logistic Mixture of Experts（WSI‑Survival）、多分辨率不确定性校准（UFC‑MIL） | TCGA‑LUAD/KIRC/BRCA、512 例 O‑RADS、多中心手术视频（PhaKIR） |
| **三维重建、几何建模与 CAD 生成** | NURBS‑驱动文本‑to‑CAD、基于物理的 3D Gaussian Splatting、扩散先验的点云重建 | LLM‑驱动 NURBS 参数生成（NURBGen）、PIDG 通过光流约束材料场、FCM 动态步长更新 | **partABC**、**BuildingWorld**、**ShapeNet/CO3D** |
| **新数据集/基准** | 大规模结构化 3D、灾后图像、漫画、体育、信息图等 | **BuildingWorld**（5M LOD2 建筑），**EIDSeg**（震后像素标注），**SportR**（多体育推理），**InfoAffect**（信息图情感），**NOAH**（视频 LLM叙事偏差） | 各基准均提供公开代码/数据，推动跨模态评估 |

---

## 二、代表性工作与技术细节

### 1. 时空视频超分与动态场景重建  

| 论文 | 任务 | 方法核心 | 关键创新 | 实验评估 |
|------|------|----------|----------|----------|
| **MambaOVSR** (1) | Chinese Opera Video Super‑Resolution (STVSR) | 基于 **Mamba** 的多尺度融合网络；三大模块：Global Fusion Module (GFM)‑多尺度交替扫描、Multiscale Synergistic Mamba Module (MSMM)‑跨序列长度对齐、MambaVR‑特征对齐过程中的位置/伪影恢复 | 首个大规模 **COVC**（Chinese Opera Video Clip）数据集；全局运动建模解决戏曲大幅位移的瓶颈 | PSNR 提升 1.86 dB，显著超过 SOTA STVSR；代码/数据即将公开 |
| **Temporal‑Guided VFM (TGVFM)** (5) | 事件相机视觉任务（分割、深度估计、检测） | 将预训练 **Visual Foundation Models**（基于 ImageNet）与 **Temporal Context Fusion Block** 结合；三大子模块：Long‑Range Temporal Attention、Dual Spatiotemporal Attention、Deep Feature Guidance | 首次在事件流上利用大规模图像 VFM，克服异步、稀疏的时序特性 | 在真实事件数据上分别提升 16 %/21 %/16 % (Seg/Depth/Det)；代码已开源 |
| **LaneDiffusion** (14) | 中心线图（Lane Centerline）生成（BEV） | **Diffusion** 在 BEV 特征层面生成 lane prior；包含 Lane Prior Injection Module (LPIM) 与 Lane Prior Diffusion Module (LPDM) | 将生成式扩散模型用于道路拓扑先验而非直接矢量化；解决遮挡/隐蔽中心线的推断 | 在 nuScenes & Argoverse2 上取得 4.2‑6.4 %（点层）和 2.1‑6.8 %（段层）改进，刷新 SOTA |
| **Physics‑Informed Deformable Gaussian Splatting (PIDG)** (21) | 动态新视角合成（动态图场） | 将 **3D Gaussian Splatting** 与 **Cauchy momentum残差** 约束结合；使用 4D 哈希编码实现静态‑动态解耦；光流投影提供监督 | 首次在显式 3DGS 中引入材料本构律，实现物理一致的运动 | 在自建物理驱动数据集及标准合成/真实数据上提升物理一致性及渲染质量 |
| **SSViT** (43) | Modulo 摄像机视频恢复（高动态范围折叠） | **Selective Spatiotemporal Vision Transformer**：基于 token 重要性筛选的时空注意力；仅对关键区域进行高分辨率建模，降低计算 | 首个针对 **Modulo** 视频的 Transformer 方案，区别于传统 HDR 方法 | 对 8‑bit 折叠视频恢复实现 SOTA，视觉质量显著提升 |
| **Time‑to‑Move (TTM)** (45) | 训练‑无关的运动‑可控视频生成 | **Dual‑Clock Denoising**：在采样阶段对“运动区域”采用强约束时钟，对其余区域采用弱约束；使用用户提供的粗糙动画（cut‑and‑drag、深度重投影）作为运动提示 | 完全免微调，兼容任意 I2V Diffusion 骨干；实现像素级外观控制 | 与现有微调基线在运动真实感上持平或更好，未增加额外推理成本 |

**共性**：这些工作均围绕 **时空信息的全局建模**（全局运动、长期依赖或物理约束）展开，突破了传统卷积/局部注意力的感受野限制。  
**差异**：  
- **MambaOVSR** 与 **TGVFM** 侧重 **多模态（视频+文本/光流）** 与 **大模型迁移**；  
- **LaneDiffusion** 与 **PIDG** 探索 **生成式先验** 与 **物理一致性** 的融合；  
- **SSViT** 与 **TTM** 聚焦 **采样阶段的高效调度**（选择性 token、双时钟）而非网络结构改动。  

### 2. 多模态视觉语言模型（VLM/LLM）与跨模态检索  

| 论文 | 任务 | 方法 | 创新点 | 数据/实验 |
|------|------|------|------|----------|
| **MoRA** (4) | 缺失模态视觉识别（文本＋视觉） | **Low‑Rank Adaptation** + 模态共用参数 + 模态专用参数；双向知识转移 | 只需 0.11 % 可训练参数，推理时间仅 25.9 % SOTA | 多模态基准（VLM‑based）缺失模态情形下提升 5.24 % |
| **Scene‑Aware Urban Design** (3) | 人机交互式城市微尺度设计建议 | 基于 **Grounding‑DINO** 检测，构建 **Co‑occurrence Embedding**，结合 **Vision‑Language Model** 进行三对象策略生成 | 将生成式 AI 从宏观规划下沉至**微观、局部**决策层；保留用户可控选择 | ADE20K‑子集 + 人工交互实验，展示 5 条统计互补建议 |
| **VLDrive** (9) | 轻量化语言‑驱动自动驾驶 | **Vision‑Augmented MLLM**：循环一致视觉剪枝 + 记忆增强特征聚合 + Distance‑Decoupled Instruction Attention | 参数缩减 81 %（7B→1.3B）且在 CARLA 中小/中/远距离闭环评估分别提升 15.4 %/16.8 %/7.6 % | 对比 **AdaDrive**、传统 LLM‑Planner |
| **AdaDrive** (8) | 自适应 LLM 在自动驾驶中的调用时机与方式 | **Adaptive Activation Loss**（动态决定是否调用 LLM）+ **Adaptive Fusion**（连续、加权融合 LLM 输出） | 兼顾 **高层推理** 与 **实时性**；解决频繁激活导致的计算瓶颈 | 在语言驱动自动驾驶基准实现 SOTA 准确率与效率 |
| **C³** (12) | 文化遗产跨模态检索的文本完整性与一致性提升 | **Completeness Evaluation**（视觉‑语言覆盖度）+ 基于 **MDP** 的 **Chain‑of‑Thought** 监督 | 通过 LLM 生成的描述进行 **自适应查询控制**，降低幻觉 | 在 CulTi / TimeTravel 以及 MSCOCO / Flickr30K 上实现 SOTA |
| **RETSIMD** (18) | 多模态误信息检测（文本 & 图像） | 将文本分段 → 图像生成 → **图像‑文本互信息** 与 **图像‑标签互信息** 进行约束；构建三种图像关系图 | 通过“**重播** 整个故事”从图像视角捕获信息缺失 | 在多模态假新闻数据集上显著提升检测准确率 |
| **CINEMAE** (24) | AI‑生成图像检测 | **Masked AutoEncoder** 生成 **per‑patch 重建误差** + 编码器全局特征；双流融合检测 | 通过 **上下文兼容性估计** 替代传统辨别式特征 | 在 GenImage 与 AIGCDetectBenchmark 上分别取得 96.63 % / 93.96 % 精度，JPEG 压缩鲁棒 |

**共性**：所有工作均关注 **跨模态信息对齐** 与 **模态不完整/噪声** 的鲁棒性，利用 **LLM/Transformer** 强大的语义建模能力来补足视觉缺陷或提升推理层次。  
**差异**：  
- **MoRA**、**Scarf‑DETR**（见 5）侧重 **结构化模型参数适配**，在 **视觉‑语言** 双流中保持交互；  
- **Scene‑Aware Urban Design** 与 **AdaDrive/VLDrive** 面向 **交互式人‑机合作**，强调 **实时激活策略**。  
- **C³**、**RETSIMD**、**CINEMAE** 则通过 **生成式/重建式辅助** 提升 **文本完整性** 与 **图像真实性** 检测。

### 3. 生成模型与扩散技术的跨域迁移  

| 论文 | 应用场景 | 核心技术 | 亮点 |
|------|----------|----------|------|
| **CoD²** (7) | 步态识别 | **Diffusion** 生成身份一致的步态序列 + **判别式特征提取** 双向协作 | Multi‑level Conditional Control（高层身份语义 + 低层视觉细节）提升 SOTA 在 SUSTech1K/CCPG/GREW/Gait3D |
| **LaneDiffusion** (14) | 自动驾驶中心线图学习 | **Diffusion** 在 BEV 特征上生成 lane prior；LPIM + LPDM | 将生成式先验注入传统检测管线，实现重要的点、拓扑指标提升 |
| **TGVFM** (5) | 事件相机视觉 | **VFMs** + **Temporal Fusion Block**（长程、双尺度注意力） | 直接迁移图像预训练模型至异步事件流，实现多任务 SoTA |
| **Time‑to‑Move (TTM)** (45) | 运动‑可控视频生成 | **Dual‑Clock Denoising** + 粗糙动画作为运动提示 | **训练‑免费**，兼容任意 I2V Diffusion，提供像素级外观控制 |
| **
