# 2025-09-29 · cs.CV · Part 1/1

> 论文数：178 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑09‑29 计算机视觉（cs.CV）每日研究动态报告**  
*共计 178 篇论文（第 1/1 部分）*  

---

## Ⅰ. 热点方向概览

| 方向 | 核心技术/方法 | 代表性工作 | 主要应用/任务 |
|------|----------------|------------|----------------|
| 多模态视觉‑语言模型（VLM / MLLM） | 视觉‑语言协同编码、层级语言拆解、视觉功能层定位、统一跨模态适配 | **GMS**、**TaSe**、**EVLF‑FM**、**UI‑UG**、**UI2V‑Bench**、**FreeRet**、**TokenSwap**、**SCPO**、**VISTA‑R1**、**Vision‑Function‑Layer (VFL)** | GUI 元素定位、细粒度目标检测、医学诊断+解释、UI 理解与生成、检索、后门攻击、视觉幻觉抑制 |
| 医学影像分析与合成 | 辅助诊断 CNN、VAE / Diffusion、Radiomics 条件生成、跨模态合成、知识蒸馏、全局/局部解释 | **EYE‑DEX**、**BrainFusion**、**LatXGen**、**T1C‑RFlow**、**Tumor Synthesis**、**Simulating Post‑NAC MRI**、**EVLF‑FM**、**M‑S‑GAN**、**R²M**、**M‑S‑GAN**、**Causal‑Adapter** | 眼底疾病筛查、脑肿瘤分割及定位、无辐射脊柱评估、MRI 对比剂合成、肿瘤可视化、跨模态解释 |
| 视频生成 / 扩散模型（Diffusion & Flow） | 单步/多步视频超分辨、隐式神经表示、轻量化注意力、分层采样、训练‑自由推理、混合流/扩散 | **FastVSR**、**NeRV‑Diffusion**、**SANA‑Video**、**Attention Surgery**、**Rolling Forcing**、**FreeAction**、**FreeRet**、**CoTAM**、**Re‑MAP**、**NeMo**、**Cascaded Diffusion Bridge / Flow Matching**、**SphereAR**、**CMT**、**CLQ** | 超高帧率视频超分辨、长视频生成、跨模态对齐、低时延合成、算法加速 |
| 三维重建与 Gaussian‑Splatting | 3DGS、显式 Mesh‑Gaussian 联合优化、稀疏视图重建、稠密局部细化、Occlusion‑aware、局部高分辨率放大 | **Forge4D**、**OMeGa**、**HBSplat**、**Proxy‑GS**、**GaussianLens**、**Tri‑Splatting+**、**LVT**、**ExGS**、**OMeGa**、**GUI‑GS**、**UNILAT3D** | 动态人物 4D 重建、室内/室外场景渲染、稀疏视图 NVS、实时渲染、局部细节提升 |
| 点云配准与 3D 语义对应 | 语义‑几何混合特征、骨架‑驱动、全局上下文置信、跨模态特征融合 | **Skeleton‑based Robust Registration Framework**、**CEGC**、**DINOReg**、 **MambaMatcher**、**CORE‑3D**、**M‑MIPS** | 多视点点云对齐、鲁棒配准、语义对应、跨域点云匹配 |
| 模型压缩、量化与高效推理 | 子位 SNN、低秩适配、交叉层量化、训练‑免费 token 剪枝、混合比特压缩、局部注意力 | **S²NN**、**BALR‑SAM**、**CLQ**、**ZOO‑Prune**、**LAMA‑SAM**、**Sub‑Bit SNN**、**CLQ**、**SANA‑Video**、**AVF‑MAE++**、**CLQ** | 低功耗硬件部署、内存/带宽节约、边缘推理 |
| 安全、鲁棒性、解释性 | 对抗防御、梯度分歧、显式后门、幻觉抑制、视觉‑语言安全评测 | **DRIFT**、**R²M**、**TokenSwap**、**SCPO**、**GHOST**、**SCPO**、**Visual Jigsaw**、**M‑S‑GAN**、**VFA** | 对抗样本抵御、模型融合安全、幻觉评估、后门检测 |
| 新基准与评测 | GUI‑Grounding、UI‑Video、医学时间推理、长视频推理、视觉幻觉、视觉‑语言评测 | **ScreenSpot‑Pro**（配合 GMS）<br>**UI2V‑Bench**、**TemMed‑Bench**、**OIG‑Bench**、**SpinBench**、**VQA‑AR**、**MMS‑BENCH**、**C‑M**、**PanoWorld‑X**、**SPLICE** | 数据集/基准创新，推动特定任务评测标准化 |

---

## Ⅱ. 代表性工作深度解读

### 1. 多模态视觉‑语言模型的“细粒度”突破
| 论文 | 核心创新 | 关键实验/结果 |
|------|----------|----------------|
| **GMS: Generalist Scanner Meets Specialist Locator** | 引入 **Coarse‑to‑Fine** 框架：通用 VLM 负责区域扫描，专用 GUI‑Grounding 模型负责精确坐标定位。通过层级搜索与跨模态通信实现 10× 精度提升（整体准确率 35.7%）。 | 在 **ScreenSpot‑Pro** 上显著超越所有强基线，验证了大型 VLM 与小任务模型协同的可行性。 |
| **TaSe**（Talk in Pieces, See in Whole） | 通过 **三要素拆解 + 层级聚合** 将语言映射为 “对象‑属性‑关系” 三个子空间，再统一到句子层级表示；配套 **层次化合成标题数据集**。 | 在 **OmniLabel** 基准上提升 24% 召回，显著改善对复杂查询（属性、关系）的定位鲁棒性。 |
| **EVLF‑FM**（Explainable Vision Language Foundation Model for Medicine） | 统一 11 种医学影像模态，基于 **23 组合数据集** 进行大规模预训练并加入 **像素级可视化推理**（视觉 grounding）。 | 在内部多模态诊断任务上平均 Accuracy=0.858，mIoU=0.743；外部零‑/少‑样本评估亦保持竞争力。 |
| **UI‑UG** | 同时学习 **UI 理解** 与 **UI 生成**，采用 **Domain‑Specific Language (DSL)** 以及 **GRPO + DPO** 双阶段微调。 | 在 UI 理解任务上超越更大通用 MLLM，在 UI 生成上仅用 1/3 参数实现同等质量。 |
| **FreeRet** | 将任意 MLLM 直接转化为 **两阶段检索系统**（向量搜索 + 推理重排），无需额外微调。 | 在 46 项检索基准上超过数百万对齐训练的对比模型，证明检索能力已内嵌于 LLM 权重。 |
| **TokenSwap** | 基于 **视觉触发器 + 语义 token 交换** 的后门攻击，针对 “组合理解” 进行隐蔽干扰。 | 在 7 大 LVLM 上实现 >80% 攻击成功率，且保持极低可检测性。 |
| **SCPO**（Semantic Curriculum Preference Optimization） | 通过 **层级语义课程** 与 **双向对称目标** 对 MLLM 进行偏好学习，显著降低视觉幻觉（最高降低 62.9%）。 | 在 LLaVA 系列模型上验证，保持原有任务性能的同时显著提升事实一致性。 |

> **趋势解读**：当前研究从“单一大模型”向 **模块化协同**（通用+专用）和 **层级语言理解** 迁移，强调 **可解释性**（visual grounding、reasoning trace）与 **多任务统一**（诊疗、UI、检索）。  

### 2. 医学影像分析与生成的跨模态融合
| 论文 | 方法概览 | 数据/实验 |
|------|----------|-----------|
| **EYE‑DEX** | 基于 VGG16/19、ResNet50 的 10 类眼底疾病分类 + **Grad‑CAM** 可视化解释。 | 在 **Retinal Disease Dataset** (21 577 张) 上实现 92.36% 整体准确率。 |
| **BrainFusion** | 融合 **CNN 分类**（VGG16、ResNet50、Xception）+ **YOLOv8** 检测，实现 99.86% 脑肿瘤分类最高精度。 | 在 **Brain Tumor MRI Dataset** 上验证，提供边界框 + 解释性热图。 |
| **LatXGen** | 双阶段网络从 **RGB‑D** 背面采集生成 **侧位脊柱放射图**，使用 **Fast Fourier Convolution (FFC)** 与 **Spatial Deformation Network (SDN)**。 | 构建 3 264 对 RGB‑D/放射图数据集，视觉/定量指标均优于 GAN 基线。 |
| **T1C‑RFlow** | 在 **3D latent flow** 空间中使用 **Rectified Flow Diffusion** 生成对比增强 T1‑MRI，显著加速 6.9 s/体积。 | 在 BraTS 2024 多模态肿瘤数据上 NMSE≈0.045、SSIM≈0.93。 |
| **Tumor Synthesis**（radiomics 条件） | 使用 **Radiomics** 语义特征驱动 **GAN**（mask）+ **Diffusion**（纹理）生成多部位肿瘤。 | 四种器官（肾、肺、乳、脑）均得到医师认可的高质量合成图。 |
| **Simulating Post‑NAC MRI** | 引入 **Prompt Tuning** 控制临床因素，生成 NAC 后 3/12 周 DCE‑MRI。 | 与其它生成模型对比，在肿瘤尺寸变化捕捉上表现最佳。 |
| **Causal‑Adapter** | 将 **结构因果模型** 注入文本‑图像 Diffusion，实现 **属性级因果编辑**，在 MRI/CT 上属性控制误差下降 80% 以上。 | 在 ADNI、Pendulum 两数据集上实验。 |
| **EVLF‑FM**（同上）| 统一多模态医学诊断与 VQA，提供像素级 grounding 与逐步推理。 | 在 23 个数据集上实现 0.858 平均准确率，mIoU=0.743。 |
| **R²M**（Real‑aware Residual Model Merging） | 通过 **Low‑rank 任务向量** 合并多个 DeepFake 检测模型，保持 Real 表征不变，显著提升跨生成器鲁棒性。 | 在多数据集 (In‑dist / Cross‑dist / Unseen) 上领先 2‑5% 绝对点。 |

> **趋势解读**：医学影像方向正快速向 **跨模态、可解释、生成‑诊断闭环** 发展。Radiomics 语义特征、Diffusion‑GAN 联合、以及大规模多模态预训练（EVLF‑FM）成为提升诊断可信度与数据共享的关键技术。  

### 3. 视频生成、扩散与流动模型的效率革命
| 论文 | 关键技术 | 实际收益 |
|------|----------|----------|
| **FastVSR** | **High‑compression VAE (f16)** + **lower‑bound‑guided training** | 111.9× 相比多步 VSR、3.92× 超单步基线；显著降低显存。 |
| **NeRV‑Diffusion** | **Hyper‑network tokenizer → INR weight** + **Implicit diffusion transformer** | 达到与非‑implicit SOTA 相当的画质，且省去帧间注意力。 |
| **SANA‑Video** | **线性注意力 + 常数‑存 KV‑Cache** | 仅 2.4× 加速 (RTX 5090) 生成 5 s 720p 视频，成本仅 1% MovieGen。 |
| **Attention Surgery** | **Hybrid Softmax/Linear attention** + **轻量蒸馏** | 将 1.3B VDM 速度提升 2‑3×，保持 VBench‑Long 最高分。 |
| **Rolling Forcing** | **多帧同步去噪** + **Attention Sink** + **少步蒸馏** | 实现 **实时** 多分钟长视频生成，误差累积 < 5% vs 10‑step 基线。 |
| **FreeAction** | **Action‑scaled classifier‑free guidance** + **Noise truncation** | 在机器人操作视频上提升动作一致性 12%‑18%。 |
| **CoTAM** | **CLIP‑侧注意力位图** + **多层损失** 适配 MLLM 传输 | 在比特率下降 35.99% 的情况下，LLM downstream 任务精度不降。 |
| **CMT (Consistency Mid‑Training)** | **中间阶段预训练** → 稳定 **Consistency Model** 迁移 | 在 CIFAR‑10/Imagenet 上实现 1‑step FID 1.32‑1.84，训练成本 ↓98%。 |
| **SphereAR** | **Hyperspherical VAE** + **恒模长约束** 消除方差崩塌 | AR 生成器在 ImageNet 上 FID 1.34，首次超越同参数 Diffusion/Masked 模型。 |
| **Diffusion Bridge vs Flow Matching** | 统一 **Stochastic Optimal Control** 框架，提出 **latent Transformer Bridge** | 通过系统实验确认 Bridge 在小数据/长轨迹上更稳，Flow Matching 在大数据/短轨迹优。 |

> **趋势解读**：视频生成正从 **渲染‑密集** 向 **表示‑高效** 迁移，**单步/少步生成
