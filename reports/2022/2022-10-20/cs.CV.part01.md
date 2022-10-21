# 2022-10-20 · cs.CV · Part 1/1

> 论文数：65 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑10‑20 计算机视觉（cs.CV）每日研究动态报告**  
**共 65 篇论文**（第 1/1 部分），以下报告严格依据论文摘要撰写，力求覆盖每篇工作的核心贡献、方法特点、实验任务与数据集，并在可能的情况下对相近方向进行归类、共性概括与差异阐释。报告同时加入科普性解释，让非专业读者也能把握技术要点。

---

## 1. 今日热点概览

| 方向 | 代表性论文 | 关键技术亮点 |
|------|------------|----------------|
| **医疗图像分割 & 自监督学习** | [1] PacingPseudo、[4] SSiT、[5] MGTUNet、[42] Swin‑Transformer + SimMIM/UM‑MAE、[35] CSS、[45] Activity‑Prioritized Cell Tracking | ① **非迭代、伪标签驱动**的稀疏标注学习（scribble、少量标记）。<br>② **显著性引导的自监督**（saliency‑guided contrastive），提升医学诊断特征。<br>③ **多任务统一网络**（分割+分类+回归）。<br>④ **自监督预训练在数据稀缺医学场景的迁移**。 |
| **3D 姿态、几何重建 & 立体感知** | [2] Geo6D、[12] DeepRING、[27] CoCo‑INR、[34] TANGO、[31] PalGAN、[44] DiffEdit | ① **显式几何约束**（相对位移、旋转不变特征）提升姿态鲁棒性。<br>② **频域或码本先验**（sinogram、codebook attention）缓解少视图问题。<br>③ **跨模态 CLIP 引导的 3D 风格迁移**。 |
| **交互式分割 & 标注工具** | [7] RAIS、[9] SimpleClick、[21] Iris SR、[20] PAAM、[55] ConfMix | ① **持续学习**让交互系统在测试时自适应新域。<br>② **纯 ViT 骨干 + 小改动**实现交互分割的极简化。<br>③ **基于注意力的结构化剪枝**（PAAM）在训练阶段即完成模型压缩，适用于实时标注。 |
| **少样本 / 零样本学习 & 通用表征** | [8] Visual‑Semantic Contrastive Alignment、[17]/[18] RobustCaps/ICR、[28] MSABN、[48] MEC、[51] i‑MAE、[58] CAPE、[50] G2NetPL、[46] MixMask | ① **多模态对齐**（视觉 + 文本）帮助少样本分类。<br>② **等变卷积 + 胶囊路由**实现对旋转、平移的鲁棒分类。<br>③ **信息最大熵编码**提供更少偏差的自监督目标。 |
| **大规模训练、效率与可持续性** | [16] AGVM、[10] TEC、[41] TTTFlow、[54] Ensembles‑by‑Consensus、[57] H4VDM、[32] YOWO‑Plus/‑Nano | ① **梯度方差调控（AGVM）**使 1 B 参数检测器在 3.5 h 完成训练。<br>② **基于已有 SSL 模型的目标增强**实现“模型再利用”。<br>③ **测试时自适应（TTTFlow）**通过正态流捕捉域漂移。 |
| **扩散模型与生成式控制** | [3] Asyrp、[14] LRDM、[44] DiffEdit、[31] PalGAN | ① 发现 **语义潜空间 (h‑space)**，实现线性、稳健的图像编辑。<br>② **联合生成‑重建**学习能直接用于下游任务的语义表征。<br>③ **自动掩码生成**让语义编辑无需人工提供遮罩。 |
| **跨模态视觉‑语言 & 检索** | [15] MovieCLIP、[24] GUIE、[37] BCLS、[41] TTTFlow（亦用于视觉‑语言）、[34] TANGO（利用 CLIP） | ① **弱标签+CLIP** 规模化电影场景标注；<br>② **多域通用图像嵌入**（ViT‑CLIP）在检索中的“Bag‑of‑Tricks”。 |
| **新数据集与应用** | [47] Breaking Bad、[25] VideoPipe、[36] CV in Agriculture、[64] JRDB‑Pose、[60] DELC、[56] UAV‑Crop/Weed Seg、[62] 360‑Head Avatar | 为 **几何破碎重组**、**城市管道检测**、**智慧农业**、**多人姿态追踪**、**医学新标记**等提供了量级突破的基准。 |

> **科普解释**：  
> - **稀疏标注**（scribble、少量关键点）相当于医生只在图像上划几条线，让机器“自行补全”。<br>
> - **显式几何约束**像在给网络提供“公式”，告诉它“若把物体旋转 10°，对应的特征应该怎么变”。<br>
> - **自监督/SSL**是让模型先在大量未标记图片上学“通用特征”，再搬到具体任务上“微调”。<br>
> - **大批量训练**可以把原本需要几天的训练压缩到几小时，但要细致平衡每个子模块的梯度波动，避免“谁跑太快导致别人掉队”。<br>
> - **扩散模型**通过逐步加入噪声再去噪来生成图像，发现它内部也藏有可编辑的语义空间（h‑space），就好比在噪声里藏了一个“调色板”。  

下面分别对每个研究方向展开，**每篇论文均保留其专有名词、模型/数据集名称**，并指出实验场景与取得的关键结果。

---

## 2. 医疗影像分割、标注稀疏化与自监督

| 编号 | 题目 | 核心贡献 | 方法特点 | 实验任务 / 数据集 | 关键结果 |
|------|------|----------|----------|-------------------|----------|
| **[1]** | *Non‑Iterative Scribble‑Supervised Learning with Pacing Pseudo‑Masks for Medical Image Segmentation* | 第一次提出 **非迭代** 的 scribble‑supervised 分割框架 **PacingPseudo**，通过 **伪掩码流** 与网络预测流同步一致性训练。 | ① Siamese 结构自然对齐伪掩码与预测掩码<br>② **熵正则化**提升伪掩码置信度<br>③ **扭曲增强**制造两流差异用于一致性正则化<br>④ **记忆库**提供额外特征集合 | 3 大公开医学数据集：腹部多器官、心脏结构、心肌 | 超出基线数十个百分点；在部分任务上与全监督同等表现。 |
| **[4]** | *SSiT: Saliency‑guided Self‑supervised Image Transformer for Diabetic Retinopathy Grading* | 将 **显著图** 融入 **自监督对比学习**，专注于视网膜图像的关键区域。 | ① **Saliency‑guided contrastive learning**：在 Momentum Contrast 中剔除不重要的 patch<br>② **显著图预测任务**保留细粒度信息<br>③ 基于 **ViT** 预训练 | 4 公开视网膜数据集（1 用于预训练，3 用于下游 DR 评级） | 在 DDR 数据集 Fine‑tune 上 Kappa = 81.88%，比其他 ViT‑SSL 方法高 ≥ 9.48%。 |
| **[5]** | *MGTUNet: An new UNet for colon nuclei instance segmentation and quantification* | 在 UNet 基础上加入 **Mish 激活、GroupNorm、转置卷积**，并使用 **Ranger 优化器 + SmoothL1Loss**，实现 **实例分割 + 分类 + 核心部件回归** 三任务统一。 | 分支共享特征，针对不同核类型使用专门通道 | 8 公开结直肠组织分割模型对比 | PQ = 0.6254、mPQ = 0.6359、R² = 0.8695，称为 **state‑of‑the‑art**。 |
| **[42]** | *Self‑Supervised Learning with Masked Image Modeling for Teeth Numbering, Detection of Dental Restorations, and Instance Segmentation in Dental Panoramic Radiographs* | 首次把 **SimMIM / UM‑MAE**（mask‑image‑modeling SSL）与 **Swin‑Transformer** 结合，用于牙科全景片的 **牙齿编号、修复体检测、实例分割**。 | - 采用 **mask‑reconstruction** 预训练<br>- 仅用少量标注数据进行微调 | 常规牙科全景放射数据（自行扩增 & 校正） | SimMIM 达到 90.4% / 88.9% 检测/分割准确率，比随机初始化提升 13.4 / 12.8%。 |
| **[35]** | *Cyclical Self‑Supervision for Semi‑Supervised Ejection Fraction Prediction from Echocardiogram Videos* | 首个 **半监督** LVEF 预测框架，利用 **LV 分割的循环自监督** 为回归提供空间上下文。 | - **Cyclical Self‑Supervision (CSS)**：基于心跳周期的时间重复性进行掩码预测<br>- **教师‑学生蒸馏**把分割信息迁移至仅使用原始视频的回归模型 | 超声心动图 10 030 带标签视频（半监督使用 ½ 标签） | MAE = 4.17（与完全监督 4.10 相近），外部数据集同样表现更好。 |
| **[45]** | *Cell tracking for live‑cell microscopy using an activity‑prioritized assignment strategy* | 通过 **高斯活动
