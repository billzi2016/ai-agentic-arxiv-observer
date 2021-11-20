# 2021-11-18 · cs.CV · Part 1/1

> 论文数：36 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑11‑18 计算机视觉（cs.CV）每日研究动态报告  

> **报告宗旨**  
> 本报告依据 arXiv 上 36 篇 cs.CV 论文的标题与摘要，客观归纳当日研究热点、代表性工作、创新方法以及值得关注的趋势。所有信息均直接取自摘要，未进行任何推断或捏造。为帮助非专业读者理解，报告在每个技术点后提供了简要的科普解释。  

---  

## Ⅰ. 本日热点方向概览  

| 序号 | 研究方向 | 涉及篇数 | 关键技术/关键词 |
|------|----------|----------|-------------------|
| 1 | **Transformer 与大规模模型** | 8（[6],[16],[25],[28],[29],[30],[31],[34]） | 动态剪枝、轻量化评估、混合注意力、Efficient Transformer、Swin‑V2、SimMIM、Restormer、可微 NAS 调整膨胀率 |
| 2 | **自监督 / 多任务学习** | 5（[17],[23],[30],[31],[32]） | Self‑distillation、Co‑training、Masked Image Modeling、CLIP‑based零样本、视频库 PyTorchVideo |
| 3 | **效率与轻量化（模型压缩、剪枝、加速）** | 6（[1],[6],[15],[16],[24],[34]） | 复合缩放、动态门控、自动 pruning、LiDAR‑先聚、稀疏卷积、实时语义分割 |
| 4 | **开放词汇/零样本检测** | 2（[2],[25]） | 伪标签生成、Mixup‑标签映射 |
| 5 | **多模态融合与跨域适应** | 5（[4],[14],[26],[27],[29]） | Transformer‑Texture、注意力融合、边缘保留 UDA、单图像 GAN 迁移、跨域大模型预训练 |
| 6 | **遥感/医学影像专用应用** | 5（[1],[4],[5],[10],[18]） | Sentinel‑2 分类、MRI 重建、γ射线检测、CT 去噪、图像去雾 |
| 7 | **3D 感知与点云处理** | 5（[8],[9],[13],[14],[24]） | BEV 注意力、隐式表面重建、3D MOT 框架、点云配准、LiDAR‑先聚后摄像头 |
| 8 | **视频质量/动作识别/运动感知** | 4（[7],[16],[35],[33]） | 360° BVQA、轻量化视频 Transformer、Motion‑Aware Attention、宽角视频畸变校正 |
| 9 | **安全/鲁棒性与对抗学习** | 2（[12],[22]） | 颜色攻击/防御、Weight‑wiggling |
| 10| **自然语言与视觉跨模态** | 2（[19],[32]） | CLIP 前缀图像标题、CLIP 在 Embodied AI 中的直接使用 |

> **整体趋势**：Transformer 已成为视觉领域的“通用骨架”，但随之而来的 **计算开销** 成为瓶颈，推动 **动态剪枝、轻量化评估、混合注意力** 等方向快速发展；与此同时 **自监督/多任务学习** 为少标注或跨域场景提供了新思路；**多模态融合**（图像‑纹理、点云‑纹理、文本‑视觉）在医学、遥感、AR 等应用中愈发重要。

---  

##Ⅱ. 代表性工作详细解读  

### 1. Transformer 与大规模模型  
| 论文 | 创新点 | 适用任务 | 关键实验/成果 |
|------|--------|----------|----------------|
| **[6] Dynamically pruning SegFormer** | 提出 **动态门控线性层**，依据输入实例实时剔除不重要神经元；结合 **两阶段蒸馏** 把教师网络知识迁移到剪枝后学生网络。 | 语义分割（ADE20K） | 仅 3.3 G FLOPs 仍保持 36.9 % mIoU，计算下降 60 %，mIoU 只损失 0.5%。 |
| **[16] Evaluating Transformers for Lightweight Action Recognition** | 对 13 种视频 Transformer 在 3 大数据集与 10 种硬件上统一评测；把模型划分为 **复合Transformer**（卷积 + 注意力）与 **纯注意力** 两类。 | 视频动作识别 | 复合Transformer 在轻量化场景下仍优于纯注意力模型，后者仍存在显著延迟。 |
| **[25] TransMix** | 通过 **ViT 注意力图** 来加权 Mixup 标签，解决传统 Mixup “标签比例与图像比例不匹配” 的问题；实现 **零额外参数、零 FLOPs** 增益。 | 图像分类（ImageNet） | 在多种 ViT 规模上均提升 Top‑1 精度，且迁移至语义分割、目标检测、实例分割时表现更好；在 4 项鲁棒性基准上也更稳。 |
| **[28] Restormer** | 设计 **高效 Transformer**（改进 multi‑head attention 与前馈网络），使其在 **高分辨率** 图像恢复任务中保持低计算成本。 | 图像去雨、去模糊、去聚焦、去噪 | 在多项恢复基准上刷新 SOTA，证明大型 Transformer 也可用于高分辨率像素级任务。 |
| **[29] Swin Transformer V2** | 解决 **训练不稳定、分辨率差距、标签饥渴** 三大难题：① residual‑post‑norm + cosine attention；② log‑spaced continuous position bias；③ SimMIM 自监督预训练。 | 多任务视觉（分类、检测、分割、动作识别） | 训练出 **30 亿参数**、支持 1536×1536 输入的模型，在 ImageNet‑V2、COCO、ADE20K、Kinetics‑400 均创记录；数据/算力需求仅为同量级模型的 1/40。 |
| **[30] SimMIM** | 极简 **Masked Image Modeling** 框架：随机大块遮挡、直接回归 RGB、线性预测头。 | 表征学习（ImageNet） | ViT‑B 预训练后 fine‑tune 获 83.8 % Top‑1（+0.6%），在 650 M 参数 SwinV2‑H 上达 87.1 %。 |
| **[31] PyTorchVideo** | 开源 **视频理解库**，提供统一的数据加载、变换、模型组件，兼容 PyTorchLightning、SlowFast 等。 | 视频分类、检测、自监督等 | 支持硬件加速并实现实时移动端推理，降低了视频研究的工程门槛。 |
| **[34] Rethinking Dilated Convolution for Real‑time Semantic Segmentation** | 将 **大膨胀率的空洞卷积** 贯穿主干网络；提出 **上界约束** 防止空洞导致感受野遗漏；使用 **可微 NAS** 自动搜索膨胀率；轻量解码器提高局部恢复。 | 实时语义分割（Cityscapes、CamVid） | RegSeg 在 Cityscapes 上 78.3 % mIoU、37 FPS，CamVid 上 80.9 % mIoU、112 FPS，未使用 ImageNet 预训练。 |

**共性总结**  
- **效率驱动**：从动态剪枝到轻量化注意力（TransMix、Restormer），所有工作都围绕 **在保证或提升精度的前提下降低 FLOPs、显存或延迟**。  
- **大模型的可训练性**：Swin‑V2、SimMIM 展示了 **对抗训练不稳定、分辨率差距的系统性方案**，为后续千亿级视觉模型提供了可复制的技术路径。  
- **模块化与开源**：PyTorchVideo 的出现进一步降低了 **从数据到模型的端到端研发成本**，推动了 Transformer 与卷积混合的快速实验。  

### 2. 自监督与多任务学习  

| 论文 | 方法概述 | 任务与优势 |
|------|----------|------------|
| **[17] SUB‑Depth** | 在标准自监督单目深度框架中加入 **self‑distillation**（教师‑学生）和 **heteroscedastic uncertainty** 权重，对教师噪声或 SDE 假设违背的区域进行惩罚。 | 单目深度估计（KITTI）实现 SOTA，并能输出深度不确定性。 |
| **[23] Boosting Supervised Learning Performance with Co‑training** | 将 **轻量自监督子任务**（目标检测、全景分割）嵌入任意监督任务的训练流水线，几乎不增加计算与参数。 | 在各种感知模型上提升监督任务精度，同时展示了 **跨域适应** 能力。 |
| **[30] SimMIM**（已在 Transformer 部分列出） | 通过 **大块随机遮挡 + 像素回归** 实现极简自监督，证明 **简单设计亦可学习强表征**。 |
| **[31] PyTorchVideo**（同上） | 提供 **视频自监督**（如时间顺序预测）以及常规监督的统一实现接口。 | 降低视频自监督实验的工程门槛。 |
| **[32] Simple but Effective: CLIP Embeddings for Embodied AI** | 直接使用 **冻结的 CLIP 图像编码**（不加任何任务特定网络），配合简单的策略（如 EmbCLIP）完成 **Embodied AI** 任务。 | 在 RoboTHOR、iTHOR、Habitat 等平台上，同等或更好于使用深度特征、深度图、额外辅助任务的强基线。 |

**共性总结**  
- **轻量化自监督**：通过在 **已有监督流** 中插入少量自监督任务即可带来显著增益，符合资源受限环境需求。  
- **不依赖标注**：SUB‑Depth 与 CLIP‑Embodied AI 证明 **完全无需人工标注**（或只需极少）也能得到可竞争的模型。  

### 3. 效率与轻量化（模型压缩、加速）  

| 论文 | 关键技术 | 主要实验/指标 |
|------|----------|----------------|
| **[1] Benchmarking and scaling of deep learning models for land cover image classification** | 对 **BigEarthNet** 进行统一基准；提出 **Efficient Channel Attention** 加持的 **WRN‑EfficientNet 复合缩放**；模型参数量下降 10 倍，F‑Score 提升 4.5%。 | 在 Sentinel‑2 LULC 19 类上 F‑Score 71.1%（SEN12MS），并展示迁移学习能力。 |
| **[15] Automatic Neural Network Pruning that Efficiently Preserves the Model Accuracy** | 引入 **可训练瓶颈层**，一次 epoch（仅 25.6% CIFAR‑10 或 7.49% ImageNet）即可学习要剪枝的滤波器；剪枝后 FLOPs 降 52 %（ResNet‑50），Top‑1 下降至 47.5%（仅 fine‑tune 后恢复至 76.63%）。 | 在 ImageNet 上实现 **SOTA 剪枝** 效果。 |
| **[24] LiDAR Cluster First and Camera Inference Later** | **两阶段检测**：先用 LiDAR 聚类筛选高危目标，再用摄像头网络细化；显著提升安全关键目标的检测速度与优先级。 | 与纯相机流水线相比，平均推理速度提升 25 %，精度无明显下降。 |
| **[34] Rethinking Dilated Convolution for Real‑time Semantic Segmentation**（已在 Transformer 部分列出） | 通过 **可微 NAS 调整膨胀率** 与 **轻量解码器** 达到实时分割。 |
| **[6] Dynamically pruning SegFormer**（已在 Transformer 部分列出） | 动态门控 + 蒸馏，计算降 60 % 仅 0.5% mIoU 损失。 |
| **[16] Evaluating Transformers for Lightweight Action Recognition**（已在 Transformer 部分列出） | 对比 13 种轻量 Transformer，指出 **复合 Transformer** 更适合资源受限场景。 |

**共性**：这些工作围绕 **“在保持或提升精度的同时，显著削减计算/参数”** 进行创新，采用 **结构化剪枝、动态网络、两阶段检测、复合缩放** 等手段，展示了 **从实验基准到真实系统（如遥感、自动驾驶）** 的完整落地潜力。  

### 4. 开放词汇 / 零样本检测  

| 论文 | 方法 | 关键实验结果 |
|------|------|----------------|
| **[2] Open Vocabulary Object Detection with Pseudo Bounding-Box Labels** | 利用 **预训练视觉‑语言模型（如 CLIP）定位能力** 自动生成 **伪边框**，直接用于目标检测训练，扩大 base 类别。 | 在 COCO novel 类别提升 8 % AP，PASCAL VOC +6.3 %AP，Objects365 +2.3 %AP，LVIS +2.8 %AP。 |
| **[25] TransMix**（已在 Transformer 部分列出） | 通过 ViT 注意力自适应混合标签，提升 **开放词汇** 场景下的分类鲁棒性。 | 在 ImageNet 上提升 Top‑1，并在多项鲁棒性基准更稳。 |

**共性**：两篇工作均尝试 **摆脱人工框标束缚**：一种通过 **跨模态语言模型** 生成伪标注，另一种通过 **注意力驱动的标签混合** 消除标签与图像比例不匹配。体现了 **利用大模型的通用知识** 来拓宽检测类别的趋势。  

### 5. 多模态融合与跨域适应  

| 论文 | 融合/适应策略 | 主要实验 |
|------|----------------|-----------|
| **[4] Reference‑based Magnetic Resonance Image Reconstruction Using Texture Transformer** | 把 **under‑sampled MR** 当作 **query**，**fully‑sampled参考** 当作 **key**，在 Transformer 中通过注意力共享纹理信息。 | 在多个主流 MRI 重建基线上显著提升 PSNR/SSIM。 |
| **[14]
