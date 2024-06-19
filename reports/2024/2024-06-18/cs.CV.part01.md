# 2024-06-18 · cs.CV · Part 1/1

> 论文数：70 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑06‑18 cs.CV 每日研究动态报告**  
（共 70 篇论文，按主题归类并逐篇概述核心贡献、方法亮点及实验场景。报告面向非专业读者，力求通俗易懂，保留所有专有名词、模型、数据集名称。）

---

## Ⅰ. 热点方向概览

| 方向 | 代表性趋势 | 关键技术/数据集 |
|------|------------|----------------|
| **可解释人工智能（XAI）与后验可靠性** | 从分类扩展到语义分割、视频异常检测等更复杂任务 | MiSuRe （最小充分区域）、Holmes‑VAD + VAD‑Instruct50k、概念消融 (Concept Ablation) |
| **医学影像与跨域/跨模态建模** | ① 多模态脑-功能映射（Universal Brain‑Encoder）<br>② 低标注半监督 (Location‑based SSL) <br>③ 结构化器官定位 (LOOC) | COCO‑2017、Synapse、OM​IC、SiW‑Mv2、3‑T/7‑T fMRI、Depth‑Anywhere |
| **动作计数、姿态、行为识别** | 通过首循环标注提升对未见动作的泛化 | FCA‑RAC、Mi​​SuRe、Recurrence over Video Frames (RoVF) |
| **多模态大模型（VLM/LLM）与指令调优** | 统一指令数据集、跨模态推理、低资源适配 | VLM+ 框架、RS‑GPT4V、VAD‑Instruct50k、VoCo‑LLaMA、MIRB、RS‑GPT4V、LLM‑指令微调 |
| **域泛化、长尾分布与零样本学习** | 通过对齐原型、虚拟类别、对比损失提升鲁棒性 | Candle、Candle‑loss、Dynamic‑Head、DASSF、SDNIA‑YOLO、Efficient‑Long‑Tail VLM |
| **扩散/生成模型的训练加速与压缩** | 噪声‑图像映射“不可混溶”策略、视觉压缩令牌 | Immiscible Diffusion、VoCo‑LLaMA、MixDiff、LFMamba |
| **新基准与数据集** | 为遥感、动作计数、路网BIM、动物监测等提供大规模、细粒度标注 | VRSBench、MAC、AMI、Scan‑to‑BIM、ViDSOD‑100、EPIC‑KITCHENS‑100、Agri‑Vision、Night‑Imaging、GeoBench |
| **轻量化、实时与硬件适配** | 通过结构重参数化、动态滤波、可变尺度融合提升速度/鲁棒 | RDRNet、DASSF、SDNIA‑YOLO、Super‑Resolution‑Light‑Field (LFMamba)、VRSBench、VRS‑GPT4V |
| **特定应用（农业、昆虫、金融、AR/VR）** | 用深度学习解决现实中的细分任务 | Agriculture‑Vision、AEM、Real‑time Yemeni Currency Detection、RITA、HumanSplat、GroPrompt、DRVideo、VIA、SUPER |

---

## Ⅱ. 代表性工作详解（按方向分组）

### 1. 可解释 AI 与后验可靠性

| 论文 | 核心贡献 | 方法特点 | 实验/数据 |
|------|----------|----------|-----------|
| **MiSuRe is all you need to explain your image segmentation** | 首个专注于 **图像分割** 的显著性图生成算法，提出 **Minimally Sufficient Region (MiSuRe)**，仅保留决定分割结果的区域。 | 通过优化 “最小充分子集” 目标，去除无关像素；可用于 **后置可靠性评估**。 | 在 **Triangle（人工）**、**COCO‑2017**、**Synapse 多器官** 三个数据集上验证。 |
| **Holmes‑VAD: Towards Unbiased and Explainable Video Anomaly Detection via Multi‑modal LLM** | 第一个 **大规模多模态 VAD 指令微调基准 VAD‑Instruct50k**（50k 条指令），并利用 **轻量时间采样器 + 多模态 LLM** 生成异常解释。 | 通过 **semi‑automatic labeling** 把单帧异常标注转化为自然语言描述；使用 **LLM** 产生可解释文本。 | 在多种公开 VAD 数据上取得 **更高定位准确率** 与 **文本解释质量**。 |
| **Concept Ablation for Privacy and Copyright Protection** | 复现并扩展 **概念消融** 方法，新增 **trademark ablation**，分析模型对 **品牌/版权概念** 的记忆程度。 | 将 **记忆消除** 与 **实例消除** 结合，对抗性提示评估模型泄露风险。 | 在公开文本‑图像生成模型上通过 **预设度量** 展示消融效果。 |
| **Do More Details Always Introduce More Hallucinations in LVLM‑based Image Captioning?** | 提出 **Differentiated Beam Decoding (DBD)** 与 **CLIP‑Precision/Recall/F1** 评估指标，证明 **细节并不必然导致幻觉**。 | 并行生成 **unit facts**，利用 **差分得分** 控制搜索；评价采用 **嵌入层级对齐**。 | 在 **Visual Genome** 上显著降低 **object hallucination** 同时保持描述丰富度。 |
| **Mitigating Object Hallucinations in Large Vision‑Language Models with Assembly of Global and Local Attention** | **AGLA**：在不改模型的情况下，**全局生成特征 + 局部判别特征** 共同作用，抑制对象幻觉。 | 通过 **图像‑文本匹配** 提取 **prompt‑relevant local features**，并对 logits 进行 **全局‑局部加权**。 | 在 **多个 LVLM**（如 BLIP‑2、InstructBLIP）上显著提升 **真实度** 与 **文本一致性**。 |

### 2. 医学影像与跨模态脑‑图像映射

| 论文 | 核心贡献 | 方法亮点 | 数据/实验 |
|------|----------|----------|------------|
| **Location‑based Radiology Report‑Guided Semi‑supervised Learning for Prostate Cancer Detection** | 首次利用 **放射报告中的病灶位置** 作为弱标签，进行 **半监督学习**，大幅降低全标注需求。 | 通过 **位置引导的伪标签 refinement** 把未标注 MRI 融入训练；比例越大收益越显著。 | 在前列腺 MRI 上，使用 **未标注图像 2×‑3×** 提升检测 recall。 |
| **The Wisdom of a Crowd of Brains: A Universal Brain Encoder** | 采用 **voxel‑centric encoder**，在 **多受试者/多机器**（3 T & 7 T）数据上联合训练，实现 **跨受试者/跨数据集迁移**。 | **Voxel‑embedding + 跨层图像特征 cross‑attention**，自动学习每个体素的功能角色。 | 在 **COCO‑2017**（图像特征） 与 多个 fMRI 数据集上，提高 **预测相关系数**；实现 **快速少样本迁移**。 |
| **LOOC: Localizing Organs using Occupancy Networks and Body Surface Depth Images** | 只用 **单张外部深度图** 即可定位 **67** 种内部器官，首次将 **occupancy network** 用于 **遮挡器官定位**。 | 采用 **多类 occupancy 网络** + **姿势增强 CT**，并设 **稠密采样策略** 处理器官密集分布。 | 在 **CT‑augmented depth** 数据上超越 **模板匹配** 基线，定位误差 < 2 mm。 |
| **Advancing Cross‑Domain Generalizability in Face Anti‑Spoofing** | 提出 **帧‑到‑视频** 预测聚合指标，量化 **bias/variance**，并用 **贝叶斯集成 backbone** 提升跨域稳健性。 | **全局‑局部不确定性估计** + **虚拟样本采样**；不依赖更大 backbone。 | 在 **OMIC、CelebA‑Spoof、SiW‑Mv2** 三大数据集上刷新 **HTER、AUC** 等指标。 |
| **Encoding Matching Criteria for Cross‑domain Deformable Image Registration** | 引入 **Encoder‑G**（全特征）和 **Encoder‑S**（结构自相似）两路编码，使用 **one‑shot 学习** 快速适配新域。 | 通过 **匹配准则显式建模**，提升跨模态（CT↔MRI↔Ultrasound）配准精度。 | 在 **3 种医学影像域** 上显著降低 **TRE**（目标定位误差）。 |
| **Deep self‑supervised learning with visualisation for automatic gesture recognition** | 比较 **监督‑、自监督‑、可视化‑** 三种学习方式在 **3D 骨架手势** 上的表现，展示 **Grad‑CAM** 定位有效关节。 | **自监督 CNN/LSTM** 在无标签模拟环境下提升 **准确率**；可视化验证模型关注区域。 | 在 **合成与真实数据** 上，监督 93% → 自监督 85%（无标签）并保持 **关节聚焦**。 |

### 3. 动作计数、姿态、行为分析

| 论文 | 核心贡献 | 创新点 | 实验 |
|------|----------|--------|------|
| **FCA‑RAC: First Cycle Annotated Repetitive Action Counting** | 通过 **首循环标注**（首个动作的起止与总计数）搭配 **MTGC**（多时序尺度卷积）和 **TKA**（训练知识增强），显著提升对 **未见动作** 的计数精度。 | 1) **自适应采样** 按首循环速率调节；2) **多尺度卷积核** 利用首循环特征；3) **跨数据集知识共享**。 | 在 **RepCount‑A** 与其他计数数据集上超越 **SOTA**（MAE 降低 15%）。 |
| **Recurrence over Video Frames (RoVF) for the Re‑identification of Meerkats** | 基于 **Perceiver‑style recurrent head**，在 **无标签 ID** 的情况下，用 **triplet loss** 通过视频共现学习个体表征。 | 利用 **视频连贯性** 替代人工标注；对比 **DINOv2** 效果更好。 | 在 **Wellington Zoo** 的野生狐獴视频上 Top‑1 49%（显著优于 42% 基线）。 |
| **LiCAF: LiDAR‑Camera Asymmetric Fusion for Gait Recognition** | 首次将 **LiDAR‑camera** 融合用于步态辨认，提出 **ACCA**（不对称跨模态通道注意）与 **ICTM**（交错跨模态时间建模）。 | **模态不对称** 让稀疏 LiDAR 与高分辨率图像互补；细粒度时间建模提升鲁棒性。 | 在 **SUSTech1K** 上 **Rank‑1 93.9% / Rank‑5 98.8%** 超越所有已公开方法。 |
| **HumanSplat: Generalizable Single‑Image Human Gaussian Splatting with Structure Priors** | 从单张图片预测 **3D Gaussian splatting** 参数，使用 **多视角 diffusion** 与 **结构先验 Transformer**，实现 **一次性高保真新视图合成**。 | **层次损失** 融合 **语义 + 几何** 信息；无需实例化优化。 | 在 **标准人形数据集** 与 **野外照片** 上超过 **NeRF‑based** 方法的 PSNR/SSIM。 |

### 4. 多模态大模型（VLM/LLM）与指令调优

| 论文 | 核心贡献 | 方法要点 | 实验/数据 |
|------|----------|----------|-----------|
| **The Solution for CVPR2024 Foundational Few‑Shot Object Detection Challenge** | 将 **VLM** 与 **MM‑LLM** 融合，利用 **referential expressions** 生成更精准的 **伪标签**，提升 **FSOD** 表现。 | 1) MM‑LLM 产生 **参考表达**；2) 通过 **IoU 匹配** 选取最佳表达；3) **迭代伪标签** 细化。 | 最终 **mAP 32.56**，位列挑战赛首位。 |
| **VLM+ framework** (同上) | 详见上表。 |
| **VoCo‑LLaMA: Towards Vision Compression with Large Language Models** | 首次利用 **LLM** 本身的 **注意力蒸馏** 学习 **Vision Compression tokens**，实现 **576×** 压缩，FLOPs 降 94.8%，推理加速 69.6%。 | 在 **Vision Instruction Tuning** 阶段加入 **压缩令牌**，并通过 **attention distillation** 把 LLM 的理解迁移到压缩空间。 | 在 **ImageNet、CelebA、视频 QA** 上保持 **<1%** 性能损失。 |
| **RS‑GPT4V: A Unified Multimodal Instruction‑Following Dataset for Remote Sensing Image Understanding** | 用 **GPT‑4V** 生成 **跨任务指令对**（captioning、定位、推理），构建 **统一遥感多模态指令集**。 | 1) **层次指令**（局部属性 + 全局语义）<br>2) **多轮 QA** 促进推理 | 在 **遥感 VLM** 上微调后显著提升 **细粒度描述** 与 **空间关系推理** 能力。 |
| **MIRB: Multi‑Image Relational Benchmark** | 首个评估 **多图像理解**（感知、知识、推理、多跳推理）的基准，包含 **4 类任务**。 | 与 **GPT‑4V** 对比发现 **单图像优势** 明显，且 **开源 VLM** 仍远落后。 | 为 **下一代多模态模型** 提供调研方向。 |
| **AGLA**（已列） | 同上，展示 **全局‑局部注意力组合** 的解释与去幻觉能力。 |
| **VQA‑style Multi‑Modal LLM for Video Anomaly Detection** (Holmes‑VAD) | 同上，说明 **LLM** 可直接生成异常解释，推动 **视频分析 → 语言解释** 的闭环。 |
| **VOCO‑LLaMA** | 同上，展示 **LLM 驱动的视觉
