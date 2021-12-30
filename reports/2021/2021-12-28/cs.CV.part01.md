# 2021-12-28 · cs.CV · Part 1/1

> 论文数：25 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑12‑28 cs.CV 每日研究动态报告**  
（共 25 篇论文，全部基于提供的摘要撰写，未加入任何推断或捏造）

---

## 一、引言  

2021 年底，计算机视觉（Computer Vision）仍呈现出 **四大主流趋势**：  
1. **Transformer 体系结构的持续渗透**——从图像分类到视频理解、从隐私安全到高效推理，ViT‑family 正在驱动模型结构与计算方式的根本变革。  
2. **低标注 / 半监督学习的深化**——面对标注成本高昂的现实，研究者通过伪标签、跨域标签不确定性、标签迁移等手段，显著提升少量标注数据的利用效率。  
3. **多模态感知与跨域生成**——视觉、音频、触觉等感官信息的融合成为机器人、智能交互、合成数据生成等任务的关键突破口。  
4. **任务‑特化的高效算子**——在资源受限的海底机器人、精准农业、嵌入式视频识别等场景，模型压缩、特征分离、动态计算等技术不断出现，展示了 **“从实验室到实际系统”** 的落地潜力。

下面按照上述热点方向，分别对本日 25 篇论文进行**主题聚类**、**核心贡献**梳理，随后给出**新颖方法**和**值得关注的趋势**。

---

## 二、热点方向概览  

| 方向 | 包含的论文编号 | 关键技术关键词 |
|------|----------------|----------------|
| **1) Vision Transformer 与高效计算** | 8, 16, 20, 17, 18 | Pale‑Shaped Attention、隐私泄露（APRIL）、可微分补丁选择、Fractional Positional Encoding |
| **2) 半监督 / 少标签学习** | 9, 11, 13, 23 | GuidedMix‑Net、Conditional Energy‑based Model、概率不确定性 P²LR、生成特征 Replay |
| **3) 多模态感知与跨域生成** | 5, 15, 22, 21 | LatteGAN、Embodied RL‑agent、视觉‑触觉跨模态翻译、Target‑Aware Synthetic ReID |
| **4) 低资源场景的任务专用模型** | 1, 4, 6, 10, 20, 25 | 两阶段 WHT、Siamese‑Transformer、MobileNetV2‑Weed、递归最小二乘、AdaFocusV2、一体化切线图像光流 |
| **5) 3D 与几何感知** | 12, 14, 25 | DFR‑Net (外观‑定位特征反射)、DetarNet (翻译‑旋转解耦), 360° 光流 |
| **6) 对抗鲁棒性与隐私** | 7, 16 | 关联注意力的选择性攻击、Attention‑Privacy Leakage (APRIL) |
| **7) 细粒度伪造检测** | 2 | 细粒度频域‑RGB 多模态增强 |
| **8) 背景建模与颜色保持** | 3 | 四元数‑DMD (Q‑DMD) |

> **科普说明**：  
> - *Transformer* 是一种基于自注意力（self‑attention）的深度网络，能够捕获全局上下文。  
> - *半监督* 指仅有少量标注数据时，利用大量未标注数据提升模型性能的技术。  
> - *多模态* 表示同时处理视觉、声音、触觉等不同感官信息。  

---

## 三、代表性工作（按主题细分）

### 1）Vision Transformer 与高效计算  

| 论文 | 核心创新 | 实验/性能亮点 | 应用场景 |
|------|----------|----------------|----------|
| **[8] Pale Transformer** | 提出 **Pale‑Shaped Self‑Attention (PS‑Attention)**：在“淡淡的”长条形局部区域内做自注意力，显著降低二次方计算量，同时保持较大感受野。基于此构建层级化 Transformer，模型规模 22M/48M/85M，在 ImageNet‑1K 上分别达到 **83.4% / 84.3% / 84.9%** Top‑1，超过同类 ViT。 | 在 ADE20K 语义分割、COCO 检测/实例分割上均优于 CSWin Transformer。 | 通用视觉 Backbone，可用于所有需要高效全局特征的任务。 |
| **[16] APRIL** | 系统性分析 **Vision Transformer 中自注意力梯度泄漏风险**，并提出 **Attention PRIvacy Leakage (APRIL)** 攻击方法，展示 ViT 在联邦学习场景下的严重隐私漏洞。 | 实验表明在标准 ViT 上可恢复原始训练图像，提示必须设计防泄漏机制。 | 为 **隐私保护的联邦学习** 与 **模型安全** 提供警示。 |
| **[20] AdaFocus V2** | 将原 AdaFocus 的三阶段强化学习训练改写为 **单阶段可微分插值式补丁选择**，并加入 **conditional‑exit** 进行时序自适应计算。 | 在 ActivityNet、FCVID、Mini‑Kinetics、Something‑Something V1/V2、Jester 上显著超越原 AdaFocus，同时训练速度提升。 | 针对 **视频识别的高效推理**，尤其在算力受限的边缘设备上。 |
| **[17] Fractional Positional Encoding (FPE)** | 为 **音视频同步** 提出 **分数位置编码**，使音频帧特征在 Transformer 中与视频帧特征实现细粒度对齐。 | 在 VATEX、MSR‑VTT、MSVD 三大 VTT 数据集上分别提升 CIDEr **+37.13/8.6%**、BLEU‑4 **+12.83**，刷新 SOTA。 | **视频‑文字生成**（Video‑to‑Text）系统的关键技术。 |
| **[18] MMCUniAugsburg – VTT** | 对比实验表明 **纯 Image‑Captioning pipeline** 在视频描述任务上表现极差，转而使用 **Transformer** 明显提升；尝试 X‑Linear Attention 网络未带来明显增益。 | 通过 **self‑critical sequence training** 进一步提升验证集表现。 | 为 **VTT 研究社区** 提供了重要基线与经验。 |

> **趋势提示**：  
> - **局部‑全局混合注意力**（如 PS‑Attention、FPE）正成为降低计算成本、保持上下文感受野的主流方向。  
> - **隐私安全** 与 **高效训练**（单阶段可微）在实际部署中日益受到关注。

---

### 2）半监督 / 少标签学习  

| 论文 | 核心创新 | 实验/性能亮点 | 应用场景 |
|------|----------|----------------|----------|
| **[9] GuidedMix‑Net** | 通过 **“相似标记‑未标记图像混合”**、**相互信息转移**、**伪掩码生成** 三步骤，使标记数据的特征直接指导未标记数据的学习。 | 在 PASCAL VOC 2012 与 Cityscapes 上 **mIoU 提升 +7%**，显著超越前沿半监督分割方法。 | 语义分割任务中**标注成本高**的场景（如自动驾驶地图标注）。 |
| **[11] Semi‑supervised Salient Object Detection** | 引入 **Conditional Energy‑based Model** 产生 **像素级不确定性图**，依据不确定性对伪标签进行加权，抑制错误伪标签的负面影响。 | 仅使用 **1/16** 的标注数据即可与全监督方法相近。 | 对 **显著目标检测** 的低标注需求（如快速原型系统）。 |
| **[13] P²LR (Probabilistic Uncertainty‑Guided Progressive Label Refinery)** | 将 **伪标签不确定性** 用 **概率距离** 量化，并采用 **渐进式标签精炼** 与 **不确定性驱动的交替优化**。 | 在 Duke→Market 任务上 **mAP 提升 6.5%**，在 Market→MSMT 上 **+2.5%**，刷新多项 UDA ReID 基准。 | 跨域 **行人再识别**（Person Re‑ID）及其他 **无监督域适应** 场景。 |
| **[23] FRIDA** | 首次提出 **增量无监督域适应**（IDA）框架，利用 **DGAC‑GAN** 生成 **域特定特征** 并结合 **DANN‑IB** 实现 **领域‑任务双重对齐**。 | 在 Office‑Home、Office‑CalTech、DomainNet 上保持 **稳定‑塑性平衡**，显著优于已有增量适应方法。 | 多阶段**业务部署**中需不断适配新域但不能保存旧数据的工业应用。 |

> **趋势提示**：  
> - **不确定性建模**（能量模型、概率距离）正成为提升伪标签质量的关键手段。  
> - **增量适应** 与 **生成式特征重放** 为 **持续学习** 场景提供新思路。

---

### 3）多模态感知与跨域生成  

| 论文 | 核心创新 | 实验/性能亮点 | 应用场景 |
|------|----------|----------------|----------|
| **[5] LatteGAN** | 在 **多轮图像编辑** 中引入 **Visually Guided Language Attention (Latte)** 模块，实现细粒度文本‑图像对应；判别器采用 **Text‑Conditioned U‑Net** 同时评估全局与局部真实性。 | 在 CoDraw、i‑CLEVR 两大 MTIM 数据集上 **实现 SOTA**。 | **交互式图像生成**、虚拟/增强现实创作。 |
| **[15] Embodied Learning for Lifelong Visual Perception** | 通过 **深度强化学习** 同时学习 **导航** 与 **主动学习**（何时请求标注），并利用 **全局规划器 + 点目标导航** 促进系统化探索。 | 在 Matterport3D 上展示 **更少的探索与标注** 即可获得相似甚至更高的语义分割性能。 | **机器人长期自主学习**、智能家居场景的 **持续感知**。 |
| **[22] Multimodal perception for dexterous manipulation** | 提出 **跨模态感知数据生成框架**（视觉↔触觉）实现 **伪触觉数据生成**，并在 **时空注意力模型** 中同时捕获空间特征与时间相关性，用于 **触觉纹理识别**。 | 通过注意力机制显著提升抓取与识别精度。 | **机器人灵巧操作**、人机协作中的 **多感官感知**。 |
| **[21] TAGPerson** | 基于 **可参数化渲染** 的 **Target‑Aware Generation**，从目标场景中提取统计信息并动态控制渲染参数，生成更接近目标域的合成 ReID 数据。 | 在 MSMT17 上 **Rank‑1 由 40.9% 提升至 47.5%**。 | 解决 **ReID 隐私与标注成本** 的生成式数据方案。 |

> **趋势提示**：  
> - **跨模态生成**（视觉↔触觉）与 **多轮语言控制** 正在推动 **机器人感知** 与 **交互式创作** 向更自然、更高效方向演进。  
> - **目标感知的合成数据** 通过 **场景自适应渲染** 有望大幅缩小 **合成‑真实域差距**。

---

### 4）低资源场景的任务专用模型  

| 论文 | 核心创新 | 实验/性能亮点 | 应用场景 |
|------|----------|----------------|----------|
| **[1] Source Feature Compression for Underwater Robotics** | 采用 **两阶段 Walsh‑Hadamard Transform (WHT)** 对原始特征进行压缩；提出 **固定/自适应分区** 两种矩阵划分方式，显著降低 CNN 训练时间并提升分类精度。 | 在新采集的 Raritan River 水下数据集上验证 **训练加速 + 精度提升**。 | 水下机器人 **实时环境感知** 与 **自主导航**。 |
| **[4] SITVOS (Siamese‑Interactive Transformer)** | 设计 **交互式 Transformer**：编码器处理历史帧，解码器把当前帧特征作为查询检索目标；配合 **Feature Interaction Module (FIM)** 提升信息流；采用 **Siamese** 骨干实现特征复用。 | 在 three VOS benchmark（DAVIS‑2017、YouTube‑VOS、等）上领先 SOTA。 | 半监督 **视频目标分割**（VOS）中的 **时空特征传递**。 |
| **[6] Deep‑CNN based Robotic Multi‑Class Under‑Canopy Weed Control** | 构建 **AIWeeds** 大规模实地数据集（≈10k 张），并对 **MobileNetV2** 进行 TensorRT 优化，实现 **90%** 准确率的实时多类除草检测，部署于 **SAMBot** 小型机器人。 | 在多地点、光照、遮挡等复杂环境下保持高精度。 | 精准农业 **现场除草**、资源受限的嵌入式平台。 |
| **[10] Recursive Least‑Squares Estimator‑Aided Online Learning** | 将 **递归最小二乘 (RLS)** 与深度跟踪网络（RT‑MDNet、DiMP）相结合，实现 **无离线元学习** 的在线适配，保留历史记忆、避免灾难性遗忘。 | 在多个追踪基准上实现 **一致性提升**，且计算成本仍可接受。 | 需要 **一击即追**（one‑shot）且 **持续在线学习** 的跟踪系统。 |
| **[20] AdaFocus V2**（已在 Transformer 章节出现） | 通过 **可微分补丁插值** 与 **conditional‑exit** 完成 **视频帧空间动态聚焦**，一次训练即可得到高效模型。 | 在六大视频识别基准上超越原 AdaFocus。 | **视频分类**、**实时监控** 中的 **算力约束** 场景。 |
| **[25] 360° Optical Flow using Tangent Images** | 利用 **gnomonic 投影** 将全景 ERP 图像转为局部视角图（tangent images），并在 **立方体映射 + 正二十面体采样** 上迭代细化流场，克
