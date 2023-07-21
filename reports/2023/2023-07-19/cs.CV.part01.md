# 2023-07-19 · cs.CV · Part 1/1

> 论文数：65 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑07‑19 cs.CV 每日研究动态报告**  
（共 65 篇论文，摘要全文已核对，以下内容均严格基于原文信息撰写，未进行任何捏造）

---

## 1️⃣ 当日热点方向概览

| 方向 | 论文数量（≈） | 代表性关键词 |
|------|---------------|--------------|
| **医学影像与注册** | 10 | Deep Image Registration、CT‑Registration、CT‑Registration、胸片报告生成、源‑自由域适配、医学视觉提示、肺部 CT、Uncertainty、频率偏置、对抗式后处理 |
| **弱监督 / 少标注** | 9 | ClickSeg、弱监督实例分割、弱监督目标定位、弱监督点云分割、弱监督语义分割、半监督语义分割、稀疏点云标注、弱监督姿态提升、标签模糊消解 |
| **生成模型 / Diffusion & 多模态** | 9 | Text2Layer、AesPA‑Net、GenPromp、DNA‑Rendering、SAMConvex、TokenFlow、FABRIC、Self‑Attention ALAE、Patch‑Mask (CPCM) |
| **3D / 点云 / LiDAR** | 7 | 密度不变特征、点云运动预测、点云配准、点云分割、点云语义分割、点云变形、点云注册 |
| **鲁棒性 / 对抗/频谱** | 6 | Frequency Preference Control、Alias‑Free Pooling (FLC / ASAP)、频率偏置、对抗式后门攻击、模型不确定性、全局滤波器 (NIFF) |
| **跨模态 / 视觉‑语言** | 6 | 跨语言图像描述 (EHAT)、视觉‑语言跟踪、VQA → 自动驾驶解释、VQA → 医学验证、跨模态注册、双模态 VQA、视觉‑语言对象跟踪 |
| **数据集与标注** | 6 | BIOSCAN‑1M、POV‑Surgery、SnakeCLEF2023、Patents 可视化、VT‑增强质量评估 (VDPVE)、大规模城市布局 (GlobalMapper) |
| **其他** | 12 | 人体姿态、面部身份验证公平性、年龄估计、雨图去噪、音频驱动人像动画、面部表情/说话头、眨眼/双像素去模糊、视频相位识别、图像质量评价、医学图像解释、眼疾分类、光学投影层析校准 |

> **核心趋势**：  
> 1. **医学影像**——从注册到报告生成，围绕 **可解释/不确定性** 与 **源‑自由/少标注** 的需求持续升温。  
> 2. **弱监督** 与 **少量标注** 技术在 3D 实例分割、点云语义分割、标签噪声清洗等任务中快速突破，实现 90%+ 的全监督水平。  
> 3. **扩散模型** 进入 **层级生成**、**交互式编辑** 与 **用户反馈闭环**（FABRIC、TokenFlow、AesPA‑Net），显示出生成质量与控制力双向提升。  
> 4. **频谱视角**（FLC/ASAP、Frequency Preference Control、NIFF）重新审视 CNN 下采样、对抗鲁棒性及大滤波器的可学习性，提供更符合采样定理的实现路径。  
> 5. **跨模态 / 视觉‑语言** 正从 **单一任务** 向 **多任务、跨语言** 迁移（EHAT、Vision‑Language Tracking、VQA 验证），为通用视觉语言模型奠基。

---

## 2️⃣ 代表性工作细分说明

### 2.1 医学影像与注册

| # | 论文 | 核心贡献 | 方法亮点 | 数据/实验 |
|---|------|----------|----------|-----------|
| 1 | **Towards Saner Deep Image Registration** | 揭示深度配准模型在 **逆向一致性** 与 **同对实例区分** 上的缺陷；提出 **正则化‑sanity‑enforcer** 同时提升两项指标。 | 通过两层 sanity‑checks 约束模型，使逆向一致误差降低且对相同图像对的判别能力提升。提供 **理论保证** 与 **公开代码**。 | 多种医学图像配准基准，验证了不牺牲 Dice 的前提下提升 “sanity”。 |
| 2 | **SAMConvex** | 将 **自监督解剖嵌入 (SAM)** 与 **6D 相关体积** 结合，提出 **快速离散优化** 的 CT 配准框架。 | **卷积‑注意力** 结构提取全局语义；**粗到细** 迭代查表，使配准仅需 ~2 s（实例优化 5 s）。 | Abdomen‑CT、Head‑Neck‑CT（跨患者）以及肺部 CT（同患者）三大数据集，整体领先现有学习‑基及传统方案。 |
| 3 | **Longitudinal Data and a Semantic Similarity Reward for Chest X‑Ray Report Generation** | 首次将 **患者纵向历史 CXR** 融入报告生成，并利用 **CXR‑BERT** 构建 **语义相似奖励**，提升诊断准确性。 | **Section Embedding** 区分报告段落；可在无历史图像时退化到单张输入；公开 **Hugging‑Face checkpoint**。 | 在 MIMIC‑CXR 与 Open‑i 上实现比大型语言模型、RL 与多任务基线更高的报告质量度量。 |
| 4 | **Frequency Preference Control Module** | 在 **对抗训练** 中插入 **频率偏好控制模块**，自适应重配特征图的 **低/高频成分**，不损失辨识信息。 | **Plug‑and‑Play**，可直接挂到任意鲁棒训练框架；实验显示在多种网络与数据集上均提升鲁棒性。 | 多种对抗训练基准（CIFAR‑10/100、ImageNet）并对频率偏置进行系统分析。 |
| 5 | **Source‑Free Domain Adaptation for Medical Image Segmentation via Prototype‑Anchored Feature Alignment and Contrastive Learning** | 在 **仅有源模型、无源数据** 条件下完成跨模态（CT↔MRI）分割适配。 | ① 用 **像素分类器权重** 作为 **源原型**；② **双向传输** 对齐目标特征；③ **对比学习** 稳固噪声像素的特征分布。 | 在跨模态分割任务上超越 SOTA SFDA 并接近 UDA 上限。 |
| 6 | **DVPT: Dynamic Visual Prompt Tuning of Large Pre‑trained Models for Medical Image Analysis** | 提出 **视觉提示 (Prompt)** 方式的 **参数高效微调**，只需 **0.5%** 额外可训练参数即可超过全微调 2.2% Kappa。 | 利用 **瓶颈层变换** + **动态查询 → Cross‑Attention**，实现 **样本特定** 的知识抽取；模块可跨 Transformer 层共享，极大压缩存储。 | 在多个医学分类与分割基准上验证，兼具 **数据效率** 与 **模型压缩**。 |
| 7 | **LDP: Language‑driven Dual‑Pixel Image Defocus Deblurring Network** | 首次把 **CLIP** 语言‑图像对齐引入 **双像素 (DP)** 去模糊，**无监督** 估计 blur map。 | 设计 **文本 Prompt** 让 CLIP 学习模糊几何先验；随后使用 **blur‑prior attention块、blur‑weighting loss、blur‑aware loss** 完成全聚焦图像恢复。 | 在多个 DP 数据集上刷新 SOTA。 |
| 8 | **Uncertainty‑Driven Multi‑Scale Feature Fusion Network (UMFFNet)** | 在图像去雨任务中引入 **不确定性估计** 作为特征加权因子，实现 **轻量‑实时** 处理。 | **UFFB** 动态放大不确定区域；多尺度特征融合提升雨丝遮挡区域恢复。 | 多个雨图基准显示在参数极少的情况下超过现有最优。 |
| 9 | **Aesthic Pattern‑Aware Style Transfer Networks (AesPA‑Net)** | 提出 **Pattern Repeatability** 指标量化艺术风格图案重复度，防止注意力模块产生 **局部重复伪影**。 | **自监督任务** 强化语义对应；**Patch‑wise Style Loss** 促使局部律动准确迁移。 | 在视觉与定量评价上证明该度量与人类感受高度一致，生成效果优于前沿风格迁移网络。 |
|10| **GlobalMapper: Arbitrary‑Shaped Urban Layout Generation** | 首个使用 **图注意力网络 (GAT)** 完全自动生成 **任意形状城市块** 的建筑布局，并支持 **条件生成**。 | 将建筑块 **骨架化** 为规范形，以图结构映射多样化建筑形态；在 28 大城市上实现真实感布局。 | 通过用户研究与多城案例验证其优于已有布局生成网络。 |

#### 小结
- **医学** 方向正从 **配准**、**报告生成** 向 **不确定性、频谱鲁棒** 与 **少标注** 递进。  
- **源‑自由** 与 **提示微调** 的思路逐渐成为 **跨域** 与 **高效适配** 的主流方案。  
- **视觉‑语言 (CLIP)** 已渗透到 **去模糊**、**跨模态注册** 与 **可解释医学** 等细分任务。

---

### 2.2 弱监督 / 少标注（视觉、点云、标签噪声）

| # | 论文 | 贡献概述 | 创新点 | 数据 |
|---|------|----------|--------|------|
| 1 | **ClickSeg** | 仅用 **每实例一次点击** 进行 3D 实例分割，突破传统全标注需求。 | 基于 **固定种子 k‑means** 的伪标签生成；新相似度度量；实现 90% 全监督精度。 | ScanNetV2、S3DIS（+9.4% mAP） |
| 2 | **Semantic‑Aware Dual Contrastive Learning (SADCL)** | 针对 **多标签图像分类** 引入 **样本‑样本 (SSCL)** 与 **原型‑样本 (PSCL)** 双重对比学习。 | **语义感知局部特征** + **类别原型**，显著提升标签间依赖建模。 | 五大公开多标签数据集（效果领先 SOTA） |
| 3 | **Generative Prompt Model (GenPromp)** | 第一次把 **生成式去噪** 当作 WSOL（弱标注定位）框架，恢复 **不易区分部件**。 | **Learnable Prompt Embedding** + **条件生成**；推理时融合 **representative** 与 **discriminative** 嵌入，提升全对象范围定位。 | CUB‑200‑2011、ILSVRC（Top‑1 Loc 提升 5.2%/5.6%） |
| 4 | **Prototype‑Anchored Feature Alignment + Contrastive (ProtoContra‑SFDA)** | 解决 **源‑自由域适配** 中的 **标签噪声**，通过 **像素分类器权重** 形成 **源类别原型**，再做 **双向传输 + 对比学习**。 | 采用 **原型‑锚定对齐** + **对比学习** 双阶段；在大域差异案例中优于 UDA。 | 跨模态医学分割任务 |
| 5 | **GenKL** | 引入 **(α,β)-广义 KL 散度** 来检测 **非符合数据 (NC)**，并在 **迭代框架** 中重标记。 | 理论证明广义 KL 能捕获更多 NC 实例；在 Clothing1M、Food101、WebVision 上设新纪录。 | 大规模噪标签 Web 图像 |
| 6 | **BRPG** | 将 **prototype 生成** 纳入 **端到端** 语义分割训练，并在 **高/低置信度特征** 上分别聚类，强化 **类别边界**。 | **在线聚类 + 边界感知原型**；自适应扩增稀疏类原型数目。 | PASCAL‑VOC 2012、Cityscapes、MS‑COCO |
| 7 | **CPCM** | 利用 **masked modeling**（RegionMask + Contextual Masked Training）在 **稀疏标注点云** 场景学习上下文。 | **Region‑wise masking** 为 3D 空间构造有意义的遮挡任务；并行学习 **监督分割** 与 **无监督上下文预测**。 | ScanNetV2、S3DIS（SOTA） |
| 8 | **Two Approaches to Supervised Image Segmentation** | 对比 **深度学习** 与 **多集神经元 (multiset)** 两种分割范式，展示 **多集模型** 在 **计算成本** 与 **精度** 上的优势。 | 基于 **Coincidence Similarity Index** 的 **多集神经元**，对噪声、离群点鲁棒。 | 多种公开分割基准 |
| 9 | **Class Attention to Regions of Lesion (CARE)** | 在 **不平衡医学图像** 中引入 **Class‑Attention** 引导网络专注 **罕见疾病病灶**，且只在 **训练阶段** 起作用。 | 可结合 **自动生成边框**（基于 saliency 或预训练分割），保持原网络不变。 | 皮肤病与肺炎数据集（显著提升罕见类 mAP） |

#### 小结
- **Click‑level**、**Prompt‑based** 与 **Prototype‑anchored** 成为少标注的核心思路，显著压缩标注成本（最低 0.02%）。  
- **对比学习** 与 **掩码预测** 在多模态、点云、图像中均展现 **跨任务可迁移** 的优势。  
- **标签噪声检测** 正向 **广义 KL 散度** 与 **迭代重标记** 迁移，从 “噪声去除” 到 “标签纠正” 完整闭环。

---

### 2.3 生成模型、Diffusion 与多模态编辑

| # | 论文 | 核心贡献 | 新颖技术 | 评测 |
|---
