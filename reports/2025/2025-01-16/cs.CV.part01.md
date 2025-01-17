# 2025-01-16 · cs.CV · Part 1/1

> 论文数：67 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑01‑16 计算机视觉（cs.CV）每日研究动态报告  

## Ⅰ. 当日热点方向概览  

| 热点方向 | 关键驱动力 | 代表性论文（编号） |
|---|---|---|
| **手术与医学视觉的基础模型化** | 大规模手术视频获取、跨机构数据共享、对高精度临床辅助的迫切需求 | ① SurgVU 数据集、② SurgeNetXL 手术基础模型、④ Surg‑FTDA 文本驱动少样本适配 |
| **Vision Transformer（ViT）可解释性与概念对齐** | 安全/法规场景下的决策可审计性、概念层次解释提升模型调试效率 | ② ASCENT‑ViT、14 Prompt‑CAM、47 PartCATSeg |
| **多模态 3D 重建与隐式神经表示** | 机器人/AR/数字孪生对高质量、姿态无关的三维模型需求增长 | 3 OpticFusion、6 ActINR、10 3DGS、16 UVRM、30 Normal‑NeRF、32 DEFOM‑Stereo、33 MonoSOWA |
| **合成数据与跨模态增强** | 真实标注成本高、领域稀缺（手术、3D、体育等）导致数据瓶颈 | 7 TeGA、8 SoccerSynth‑Detection、24 NegBench、25 AugRefer、43 Sequential PatchCore、53 ComplexVAD |
| **视频因果推理 / 复杂异常检测** | 监控、自动驾驶、内容管理对根因分析的需求提升 | 11 CARVE、53 ComplexVAD |
| **视觉‑语言模型（VLM）鲁棒性与评估** | 对抗攻击、否定理解、幻觉等安全隐患日益突显 | 24 NegBench、28 Double Visual Defense、39 AdaFV、48 OPA‑DPO、49 Continual Forgetting |
| **高效推理与资源受限部署** | 边缘计算、移动机器人、隐私合规要求 | 31 RE‑POSE、34 Image‑to‑LiDAR、50 FLOL、52 Inference‑time Scaling、61 DiffC 图像压缩、65 CrossModalityDiffusion |

> **总体趋势**：从“更大模型、更大数据”向“更高效、更可解释、更跨模态”迁移；合成与自监督数据的利用成为突破标注瓶颈的核心手段；对模型安全、隐私与可审计性的关注迅速升温。

---

## Ⅱ. 代表性工作细分与核心贡献  

### 1️⃣ 手术与医学视觉的基础模型化  

| 编号 | 题目 | 核心贡献 | 方法特点 | 任务/数据 | 关键实验/结果 |
|---|---|---|---|---|---|
| **[1]** | **Surgical Visual Understanding (SurgVU) Dataset** | 首个面向手术机器人的大规模视频‑标签数据集（>4.7M 帧）并提供工具检测、手术步骤 Q&A 等多任务基准 | 完整采集管线、统一标注协议；提供公开下载链接；配套 validation set（工具检测）与 VQA 子集 | 手术视频分析、工具检测、手术 Q&A | 为后续基础模型（如 SurgeNetXL）提供统一评测平台；已被多篇工作引用 |
| **[27]** | **Scaling up self‑supervised learning for improved surgical foundation models** | 提出 **SurgeNetXL**：在 4.7M 手术帧上自监督预训练的 ViT‑类基础模型；在 6 数据集、4 手术流程、3 任务上实现 **+2.4% / +9.0% / +12.6%** 的平均提升 | 大规模自监督 + 多任务微调，对比 ImageNet‑预训练模型显示显著优势 | 语义分割、手术阶段识别、关键视图（CVS）分类 | 代码 & 2M 帧子集公开；为手术计算机视觉树立“Foundation‑Model”范式 |
| **[41]** | **Text‑driven Adaptation of Foundation Models for Few‑shot Surgical Workflow Analysis** | 首创 **Surg‑FTDA**：仅使用 **极少量图‑文本对**（few‑shot）即可适配多种手术工作流任务；核心包括（1）few‑shot 选取的模态对齐、（2）纯文本驱动的解码器微调 | 避免大规模手术标注；解码器只用文本训练，降低标注成本 | 手术阶段识别、手术操作匹配、图像描述生成 | 在两大公开手术数据集上超过传统 few‑shot 基线 4‑7%；展示了 **文本即适配器** 的潜力 |

> **趋势解读**：手术领域正从“单任务小模型”向“跨任务大模型+少量专用适配”转变；公开大规模手术视频成为推动该方向的关键基础设施。

---

### 2️⃣ Vision Transformer 可解释性与概念对齐  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 评估任务 | 关键结果 |
|---|---|---|---|---|---|
| **[2]** | **ASCENT‑ViT** | 在 **ViT** 上加入 **尺度感知概念学习**：多尺度特征金字塔 + Patch 表示 → 通过注意力矩阵对齐概念标签 | 兼顾 **全局概念** 与 **局部位置**，提升解释的空间精度 | 5 大数据集（CUB、Pascal‑APY、Concept‑MNIST、AWA2、KITS） | 预测精度提升 1.2%‑3.4%，概念解释更稳健 |
| **[14]** | **Prompt‑CAM** | 在预训练 ViT（如 DINO）上 **仅改预测头**，学习 **类特定 Prompt**，让真正类别的多头注意力聚焦唯一 **traits**（细粒度特征） | “Free‑lunch” 可解释方案，无需重新训练主干网络 | 12+ 细粒度数据集（鸟类、鱼类、昆虫等） | 与 Grad‑CAM、Score‑CAM 等比较，定位误差降低 30% 以上 |
| **[47]** | **Fine‑Grained Image‑Text Correspondence with Cost Aggregation for Open‑Vocabulary Part Segmentation** | 首次在 **Open‑Vocabulary Part Segmentation** 中引入 **对象‑层级代价聚合** 与 **DINO 结构引导**，解决部件‑文本对齐困难 | 通过 **Part‑level cost** 与 **Compositional loss** 提升对未知部件的泛化 | Pascal‑Part‑116、ADE20K‑Part‑234、PartImageNet | 在所有基准上超越前沿方法 3‑6%（mIoU） |
| **[39]** | **AdaFV** | 通过 **跨模态注意力混合**（视觉显著性 + 文本‑图相似度）在 **预训练阶段** 直接筛选视觉 Token，达到 **无需再训练即可加速 VLM** 的目标 | 解决现有 Token 削减方案的 “视觉偏置” 与 “文本盲点” 双重问题 | 多模态检索、VQA 等零样本任务 | 在 80% Token 削减率下仍保持 > 90% 原性能；训练成本几乎为 0 |
| **[24]** | **Vision‑Language Models Do Not Understand Negation** | 系统评估 CLIP、BLIP 等 8 大 VLM 在 **否定** 场景的表现，提出 **NegBench**（79 k 示例，18 项任务） | 实验显示大多数 VLM 在否定检索/多选题上 **接近随机** | 图像/视频/医学检索 | 通过 10M 规模的“否定合成”微调提升 10%‑28% |
| **[48]** | **Mitigating Hallucinations in Large Vision‑Language Models via DPO** | 提出 **OPA‑DPO**：仅 4.8k **on‑policy** 数据即可显著降低 LLaVA‑1.5‑7B 的幻觉率（13%‑5%） | 从理论上阐释 **KL‑散度** 对离线 DPO 的负面影响 | 图像说明、VQA | 超越使用 16k 离线数据的 SOTA 方法 1.5‑2× |

> **趋势解读**：解释性与概念对齐正从 “后置解释器” 向 **模型内在概念学习** 演进；同时 **安全/可靠性评估（NegBench、OPA‑DPO）** 成为 VLM 研发的必备环节。

---

### 3️⃣ 多模态 3D 重建与隐式神经表示  

| 编号 | 题目 | 核心贡献 | 方法核心 | 数据/任务 | 关键成果 |
|---|---|---|---|---|---|
| **[3]** | **OpticFusion** | 首次 **多模态神经隐式** 融合 **White Light Interferometry (WLI)** 与 **光学显微镜 (OM)**，实现 **微观 3D + 自然色纹理** | 两步姿态配准 + 神经隐式体 + 颜色分解 | 微观结构数据集（多种微尺度样本） | 颜色保真度 > 90%，几何误差 < 1 µm |
| **[6]** | **Bias for Action: Video Implicit Neural Representations with Bias Modulation** | 将 **INR** 视作“可学习字典”，通过 **帧‑独立 bias** 捕捉运动，bias 本身由时间‑条件 INR 生成 | 共享权重 + 动态 bias → 支持 **10×慢动作、4×超分、去噪、inpainting** | 多种视频处理基准 | 视觉质量提升 6 dB+，推理速度保持非实时水平 |
| **[10]** | **Creating Virtual Environments with 3D Gaussian Splatting: A Comparative Study** | 对 **3DGS** 在虚拟场景生成中的 **效率‑质量** 进行系统对比，提出 **三种实现路径**（基于纹理、光照、层次） | 评估指标包括渲染帧率、细节保
