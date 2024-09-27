# 2024-09-26 · cs.CV · Part 1/1

> 论文数：104 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 📅 2024‑09‑26 cs.CV 日度研究动态报告  

**全文中文撰写**，依据每篇论文的标题与摘要进行**逐条归纳**，**不做任何捏造**。报告按照研究主题划分，并在每个主题下先给出**共性概括**，随后**逐篇列出重点贡献、方法细节、实验设置与评价**，最后给出**值得关注的趋势与未来方向**。所有专有名词、模型名称、数据集名称均保持原英文形式。

---

## 1️⃣ 热点方向概览  

| 序号 | 主要研究主题 | 代表性论文（序号） | 关键技术关键词 |
|------|----------------|-------------------|----------------|
| A | **少样本/小数据生成与自适应先验** | 1、6、21、43、54、58、32、45 | RS‑IMLE、Quantized Adaptive Conditions、Linear Adaptive Mixer (LAMNet)、Domain‑Shift SDE、MIP‑Adapter、Dark Miner、Cascade Prompt Learning |
| B | **医学影像/异常检测 & 多模态医疗大模型** | 5、7、8、22、40、41、66、81、82、96 | D2UE、Uni‑Med、SCOMatch、CleanerCLIP、Confidence‑Interval分析、UNICORN、ReliOcc、MaMA、Lotus、Wavelet‑CLIP |
| C | **3D 重建、动态场景、NeRF 与隐式表示** | 4、31、37、63、74、84、83、86、92 | TFS‑NeRF、Event‑based Stereo Survey、NeRF‑LOAM‑enhancement、Deblur e‑NeRF、DiffSSC、LLaVA‑3D、HydraViT、Omni6D |
| D | **目标检测、跟踪与多模态融合** | 11、12、13、15、16、33、36、61、71、80、99、100、101 | YOLO+SGBM、SimVG、CAMOT、Dynamic Subframe Splitting、CompressTracker、MoGenTS、AlterMOMA、BlinkTrack、LightAvatar、EdgeRunner、SSR、SearchDet、MemFusionMap |
| E | **视频理解、动作/因果推理、跨模态交互** | 9、27、57、59、79、95、103 | EAGLE、MECD、HA‑CM、Multiform Attack、E.T. Bench、FALCON、Neural Contrast |
| F | **自监督 / 低资源学习 与 数据集构建** | 31、39、48、70、78、87、90、94、98、104 | Event‑based Stereo Survey、Dual Translation Learning、ViewpointDepth、ConBias、MultimodAL、Spatial‑Augmentation Analysis、AISDiff、EfficientCrackNet、DeBaRA、3D Lung CT synthesis |
| G | **模型压缩、加速与效能提升** | 6、16、18、43、45、46、60、85、88 | Quantized Adaptive Conditions、CompressTracker、Flexiffusion、DoSSR、Cascade Prompt Learning、Ranking‑Loss‑KD、HydraViT、FlowTurbo、Visual Concept Networks |
| H | **安全、对抗与可信性** | 32、56、58、59、86、96、40 | Dark Miner、PADL、CNCA、Multiform Attack、Watermarking‑Security评估、Wavelet‑CLIP、Confidence‑Interval可信性分析 |

> **注**：同一篇论文可能跨越多个主题；表格仅展示其主要归属。

---

## 2️⃣ 代表性工作深度解读  

下面按照主题分别展开，**每篇论文均给出**：核心贡献、方法创新点、实验任务/数据集、主要实验结果（若摘要中提供）以及对比基线的优势。

### 2.1 少样本/自适应先验的生成模型  

| # | 论文 | 关键贡献 & 方法 |
|---|------|-----------------|
| **1** | **Rejection Sampling IMLE (RS‑IMLE)** | - 通过 **理论分析** 指出 IMLE 在少量样本训练时 latent 代码分布与推理时不匹配的根本原因。<br>- 提出 **改进的先验分布**（使用 Rejection Sampling）以在训练阶段更好地匹配推理时的 latent 采样，从而显著提升 **Few‑Shot Image Synthesis** 的视觉质量。<br>- 在 **9 个少样本图像数据集**（如 **AnimalFace、Omniglot‑Image** 等）上对比 **GAN、Diffusion** 方法，取得 **更高的 FID / IS** 分数。 |
| **6** | **Learning Quantized Adaptive Conditions for Diffusion Models** | - 观察到 **ODE 轨迹曲率** 是高质量少步采样的瓶颈。<br>- 引入 **轻量量化编码器**（仅增加 1% 参数）生成 **自适应条件**，在 **6 NFE** 下实现 CIFAR‑10 **FID=5.14**、FFHQ‑64 **FID=6.91**、AFHQv2 **FID=3.10**，显著优于原始 **DDIM / DPM‑solvers**。 |
| **21** | **Unifying Dimensions: Linear Adaptive Image Super‑Resolution (LAMNet)** | - 将 **Transformer SA** 的 **自适应空间聚合** 与 **卷积的线性复杂度** 融合，提出 **Focal Separable Attention (FSA)** 与 **信息交换模块 (IEM)**，实现 **3× 推理加速** 同时在 **DIV2K、Set5** 等基准上超过所有 **SA‑Transformer**。 |
| **43** | **DoSSR: Domain‑Shift Diffusion‑based SR with SDEs** | - 使用 **Domain‑Shift equation** 将低分辨率 (LR) 直接作为 diffusion 起点，避免随机噪声初始化。<br>- 将离散转为 **连续 DoS‑SDE**，配合 **fast customized solvers**，在 **5 步采样** 内实现 **5‑7× 加速**，并在 **RealSR、DIV2K** 上取得 **SOTA**。 |
| **45** | **Cascade Prompt Learning (CasPL)** | - 将 **Prompt** 分为 **Boosting Prompt**（从大模型抽取通用知识）和 **Adapting Prompt**（针对下游任务微调）两阶段，显著缓解单阶段 **over‑fitting**。<br>- 在 **11 个图像分类数据集** 上对比 **PromptSRC**，在 **Base / Novel / HM** 三类上分别提升 **1.85% / 3.44% / 2.72%**。 |
| **54** | **Resolving Multi‑Condition Confusion for Finetuning‑Free Personalized Image Generation** | - 对 **DreamBooth / MIP‑Adapter** 在多参考图像场景下出现的 **对象混淆** 问题进行分析，提出 **Weighted‑Merge** 将不同参考图的特征映射到对应对象位置。<br>- 新建 **Multi‑Object 数据集（基于 SA‑1B）**，并引入 **Object Quality Score** 过滤低质量样本。<br>- 在 **Concept101 / DreamBooth‑Multi** 上实现 **显著性能提升**（相对 FID 降低约 15%）。 |
| **58** | **Dark Miner** | - 针对 **text‑to‑image diffusion** 中的 **不良概念生成**（色情、版权），提出 **三阶段循环**（Mining → Verifying → Circumventing）来 **最大化目标概念概率的嵌入挖掘**，并通过 **梯度削减** 实现对 **未知对抗文本** 的稳健防御。<br>- 在 **Inappropriate、Object、Style** 三类 benchmark 上均取得 **显著的 erasure 效果**，且不牺牲 **原始生成质量**。 |
| **32** | **Dark Miner**（同上，已列） | 同上。 |
| **59** | **Cross‑Modality Attack Boosted by Gradient‑Evolutionary Multiform Optimization** | - 对 **红外、热成像、RGB** 等异构模态之间的 **对抗迁移** 进行系统性探索，提出 **双层优化**：① 在每个模态内部学习 **通用扰动**（梯度），② 通过 **进化算法** 在跨模态空间搜索 **共享扰动**。<br>- 在 **FLIR‑Thermal、KAIST‑Multispectral** 等数据集上，攻击成功率提升 **>10%**，显示 **跨模态对抗的可行性**。 |
| **60** | **HydraViT** | - 通过 **Head Stacking**（在同一层中堆叠不同数目的 attention heads）实现 **可伸缩的 ViT**，训练期间动态调节 **embed_dim 与 head 数**，从而一次训练得到 **10 条子网络**，覆盖从 **移动端** 到 **服务器** 的全部算力配置。<br>- 在 **ImageNet‑1K** 上保持 **5%‑7%** 的 **精度提升**（相同 FLOPs / throughput）。 |
| **85** | **FlowTurbo** | - 观察 **flow‑based生成模型** 的 **velocity predictor** 在采样过程趋于 **稳定**，提出 **Velocity Refiner** 轻量化预测，加上 **Pseudo‑Corrector** 与 **Sample‑aware Compilation**，实现 **类‑Flow** 采样 **≈30%‑38%** 加速，且 **FID=2.12（ImageNet‑100）**。 |

> **创新要点**：从 **先验设计**（RS‑IMLE、DoSSR）到 **条件自适应**（Quantized Adaptive Conditions）再到 **多阶段 Prompt**（CasPL），研究者正围绕**少样本/低计算**场景探索 **更高效、更可靠的生成管线**。

---

### 2.2 医学影像、异常检测与多模态医学大模型  

| # | 论文 | 关键贡献与实验 |
|---|------|----------------|
| **5** | **Revisiting Deep Ensemble Uncertainty for Enhanced Medical Anomaly Detection (D2UE)** | - 提出 **Redundancy‑Aware Repulsion (RAR)**：在特征空间使用 *scale/rotation‑invariant* 相似度核，显式鼓励 **ensemble 成员多样化**。<br>- 设计 **Dual‑Space Uncertainty (DSU)**：在 **输入空间** 通过 **重建误差梯度** 与 **输出空间** 的不一致度共同衡量异常
