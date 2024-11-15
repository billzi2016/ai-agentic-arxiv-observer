# 2024-11-14 · cs.CV · Part 1/1

> 论文数：52 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑11‑14 cs.CV 领域每日研究动态报告  
**共计 52 篇论文**（标题＋摘要已完整呈现，报告全部基于原文信息撰写，未添加任何未出现的推断或捏造内容）。

---

## Ⅰ. 当日研究热点概览  

| 热点方向 | 关键技术/关键词 | 代表性论文（篇号） |
|----------|----------------|-------------------|
| **① Vision Transformer 与 CNN 在遥感语义分割中的比较** | ViT、MaskFormer、UNet、加权融合损失 | [1] |
| **② 视频‑语言模型认知能力评估** | LVLM、可控合成视频、抽象概念、任务难度 | [2] |
| **③ 对比学习的数据效率提升** | 动态数据修剪、bootstrapping、CLIP、MoCo、coreset | [3] |
| **④ 半监督医学/遥感分割** | 教师‑学生、域对抗、uncertainty weighted、AACL、Vessel‑Unveiling | [4],[21] |
| **⑤ 自监督 4D 场景重建（Egocentric）** | EgoMono4D、单目深度、相机位姿自监督 | [5] |
| **⑥ 单目‑到‑双目知识迁移** | Mono2Stereo、Edge‑Aware inpainting、Sparse‑to‑Dense KD | [6] |
| **⑦ 视频扩散模型在机器人操控中的应用** | VidMan、双过程理论、Open X‑Embodiment、CALVIN | [7] |
| **⑧ 3D Gaussian Splatting 与网格重建** | DyGASR、Generalized Exponential Splatting、Surface Alignment、动态分辨率 | [8] |
| **⑨ Diffusion 生成模型的理论增强** | Alias‑Free Resampling、Rotational Equivariance、UNet‑less 参数 | [9] |
| **⑩ 域通用航拍目标检测（Prompt‑based）** | LEAP:D、可学习提示、单步训练 | [10] |
| **⑪ 音频驱动的肖像/动物动画** | JoyVASA、扩散 Transformer、解耦面部表情表示 | [11] |
| **⑫ 训练‑Free 开放词汇分割** | CLIP + DINO、SAM、Trident、splice‑then‑segment | [12] |
| **⑬ Few‑Shot 类增量学习** | SAAN、Angle‑Norm 联合分类器、子空间分配 | [13] |
| **⑭ 多模态生成模型的安全（Jailbreak）调查** | 攻击/防御四层框架、Any‑to‑Text/Any‑to‑Vision/Any‑to‑Any | [14] |
| **⑮ 数据蒸馏的对抗鲁棒性基准** | BEARD、Robustness Ratio、Attack Efficiency Ratio、CREI | [15] |
| **⑯ LLM（ChatGPT）在音视频深度伪造检测中的表现** | 多模态提示、空间‑时空伪造特征 | [16] |
| **⑰ 细粒度情感编辑的说话头生成** | LES‑Talker、Linear Emotion Space、CDAN | [17] |
| **⑱ 大语言‑视觉先验用于人脸超分辨** | LLV‑FSR、Vision‑Language 复合先验、MMCelebA‑HQ | [18] |
| **⑲ 远程感知大语言模型** | LHRS‑Bot‑Nova、视觉编码器‑桥接层、RS‑caption 大规模数据集 | [19] |
| **⑳ 零‑Shot 医学异常检测（CLIP）** | BraTS‑MET、脑肿瘤、零标注 | [20] |
| **㉑ 时间‑到‑事件预训练用于 3D 医学影像** | EHR‑驱动、CT 大规模、AUROC、Harrell C‑index提升 | [22] |
| **㉒ 裂纹分割的混合 CNN‑Transformer** | DSCformer、Dynamic Snake Conv、WCAM | [23] |
| **㉓ 红外‑可见图像融合的任务导向调节** | T‑OAR、T‑DPI、动态图 Prompt 注入 | [24] |
| **㉔ 基于阴影长度的建筑高度估计** | YOLOv7、ResNet18、光测量公式 | [25] |
| **㉕ 脚本‑中心行为理解用于 ASD 检测** | 零‑Shot LLM、情感文本化、Prompt 工程 | [26] |
| **㉖ Scale‑Aware Graph‑Attention ViT** | SAG‑ViT、EfficientNetV2、GAT、Patch 图结构 | [27] |
| **㉗ Any‑to‑Many 多模态 LLM** | Spider、AMMG 框架、TMM 数据集 | [28] |
| **㉘ 图像再生成评估 T2I** | ImageRegenerator、GPT‑4V 文字桥接、Iterative Revise | [29] |
| **㉙ 长尾目标检测的预训练** | 2DRCL、动态重平衡、双重重建 | [30] |
| **㉚ 单细胞跟踪模拟器** | SINETRA、可控背景、3D‑2D 合成 | [31] |
| **㉛ 肾细胞癌亚型分子诊断** | 多分辨率自监督、Whole‑Slide‑Imaging | [32] |
| **㉜ 基于平面聚类的匹配过滤** | RANSAC‑plane、交叉相关细化 | [33] |
| **㉝ 标记‑自由步态分析** | 多摄像头、边缘传感、Siamese‑Triplet | [34] |
| **㉞ 基于 Prompt 的模型后门检测** | BProm、类子空间不一致 | [35] |
| **㉟ 多流追踪质量估计** | MFTIQ、独立匹配质量模块、Plug‑and‑Play | [36] |
| **㉠ OOD‑SEG：正‑负学习 + OOD 检测** | PU‑learning、正类稀疏标注 | [37] |
| **㉡ 基于相位的运动放大** | Phase‑Based MM、Fourier‑Shift | [38] |
| **㉢ 自适应偏差学习的异常检测** | Deviation Learning、数据污染权重 | [39] |
| **㉣ Vessel‑Pattern‑Based 半监督蒸馏** | VPBSD、代码本、教师‑学生 | [40] |
| **㉤ 手‑物交互的力感知重建** | ViTaM‑D、DF‑Field、HOT 数据集 | [41] |
| **㉥ Local‑Global Attention** | 多尺度卷积 + 位置编码、可学习系数 | [42] |
| **㉦ 多模态细粒度视觉对齐** | TinyGroundingGPT、300K 合成数据 | [43] |
| **㉧ 作物 3D 结构完整重建** | 参数化形态逆向、NeRF‑depth、真实田间数据 | [44] |
| **㉨ MagicQuill 交互式图像编辑** | MLLM 实时意图捕获、双分支 Diffusion 插件 | [45] |
| **㉩ 脑神经-视觉对齐基础模型** | EEG/MEG/fMRI 对齐、对比学习、解码/编码/模态转换 | [46] |
| **㉪ 部分多视角聚类** | 对比特征对齐、Meta‑Learning、ViT + KNN | [47] |
| **㉫ NACNet：乳腺癌新辅助化疗响应预测** | WSIs、空间 TME 图、Transformer GCN、GIN | [48] |
| **㉬ 荧光引导手术视频去噪** | LLL 噪声模拟、3 种深度学习基线 | [49] |
| **㉭ 多模态基石模型助力中风风险预测** | 3D MRI + 临床表格、对比语言‑图像预训练、UK‑Biobank | [50] |
| **㉮ Architect：层次化 2D Inpainting 生成 3D 场景** | 2D 扩散、深度提升、迭代物体放置 | [51] |
| **㉯ Monocular Food Portion Estimation** | 3D Point Cloud 重建、特征融合、MetaFood3D | [52] |

> **总体趋势**：  
> - **多模态融合**（视觉‑语言‑表格、视觉‑脑电等）在医学、遥感、机器人等领域愈发重要。  
> - **自监督 / 半监督** 方案成为标签稀缺任务（Egocentric 4D 重建、遥感分割、医学异常检测）的主流。  
> - **数据效率**（动态核心集、Bootstrapping、Dynamic Resolution）与 **模型鲁棒性**（对抗攻击、数据污染、后门检测）并行成为研究热点。  
> - **Prompt / Instruction** 驱动的 **Domain‑Generalization**（LEAP:D、T‑OAR、BProm）正快速渗透传统 CV 任务。  
> - **生成模型** 的理论改进（Alias‑Free、Rotational Equivariance）与 **评估新基准**（VideoCogQA、Image Regeneration）展示了对生成质量与可解释性的更高要求。

---

## Ⅱ. 代表性工作细分（按照研究方向组织）

### 1. 视觉 Transformers 与 CNN 的对比及改进  
- **[1]** 对 **iSAID** 数据集上的遥感语义分割进行 **Heuristical Comparison**。三大评估目标：① 加权融合损失（提升 mIoU、Dice、抑制熵/类表示损失）；② **Meta’s MaskFormer**（ViT‑based）与 **UNet**（CNN）在 **mIoU、Dice、训练效率、推理时长** 上的对比；③ 与 SOTA 分割模型的权衡分析。实验显示，**加权损失函数** 能显著提升 **CNN** 的表现，甚至超越 ViT‑transfer learning。  
- **关联趋势**：在遥感等大分辨率场景，**加权损失 + 轻量 CNN** 仍具性价比；ViT 的优势仍在大规模数据与注意力机制上。

### 2. 视频‑语言模型（LVLM）认知基准  
- **[2] VideoCogQA**：构建 **可控合成视频**（800 条）与 **3280** 问答对，聚焦 **抽象概念、符号元素、跨模态整合**。实验表明 **GPT‑4o** 在抽象概念任务上仅 **48.8%** 正确率，且随难度提升下降 **15%**，凸显 LVLM 仍缺乏高层认知能力。  
- **价值**：提供了一个可调难度、可控内容的 **诊断基准**，帮助后续模型定位认知瓶颈。

### 3. 对比学习的数据效率提升（动态核心集）  
- **[3] SCAN**：提出 **Bootstrapping Contrastive Pre‑training**，包括 **动态数据修剪** 与 **数据变异** 两个迭代过程。分别在 **CLIP**（图文）与 **MoCo**（视觉）两套框架上实验，**30‑35%** 数据被裁剪后，仅 **<1%** 性能下降，且核心集在下游任务上表现优于传统静态核心集。  
- **创新点**：数据重要性随训练进程动态更新，兼顾 **效率** 与 **性能**，对大规模预训练成本降低具有重要意义。

### 4. 半监督医学/遥感分割系列  
| 论文 | 关键技术 | 实验数据 | 成效 |
|------|----------|----------|------|
| **[4]** Adversarial Vessel‑Unveiling | teacher‑student、uncertainty weighted vessel unveiling、域对抗 | CHASEDB、STARE、内部 ROP 数据集 | 在血管分割上显著提升；提取的血管掩码用于 **ROP 多阶段分类**，提高诊断准确率 |
| **[21]** AACL | Uniform Strength Augmentation + Adaptive Cut‑Mix | 多种遥感数据集（未具体列出） | 在标注稀缺情况下提升 **20%** 类别上限、整体 **2%** 性能 |
| **[12]** Trident | CLIP + DINO 特征拼接 → SAM 全局聚合 | 8 大开放分割基准 | **mIoU** 从 **44.4%** 提升至 **48.6%**（训练‑free） |
| **[37]** OOD‑SEG | 正‑负学习 + OOD 检测 | 多光谱和手术 RGB 数据集 | 在稀疏正类标注下，显著抑制 OOD 噪声，提升分割稳健性 |
| **[39]** Adaptive Deviation Learning | 统计偏差学习 + 实例权重优化 | MVTec、VisA | 在有噪声数据情况下，保持 **SOTA** 以上的异常检测分数 |

### 5. 自监督 4D 场景重建（Egocentric）  
- **[5] EgoMono4D**：在单目 **Eg
