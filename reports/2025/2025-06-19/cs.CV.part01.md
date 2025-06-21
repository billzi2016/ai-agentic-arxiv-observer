# 2025-06-19 · cs.CV · Part 1/1

> 论文数：54 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑06‑19 cs.CV 当日研究动态报告**  
（共 54 篇论文，约 12 000 条信息）

---

## Ⅰ. 热点方向概览

| 序号 | 热点方向 | 代表性工作（篇号） | 关键技术/关键词 |
|------|----------|-------------------|-----------------|
| 1 | **高效视觉模型（Transformer / State‑Space Model）** | 3、5、11、36 | Polyline Path Masked Attention、Locally‑Bi‑directional Mamba、PAROAttention、Prompt‑driven Adaptive Token pruning（PrATo） |
| 2 | **多模态同步 & 视频生成** | 2、7、17、18、19 | VideoSync、SignViP（多条件离散令牌）、FastInit、DeepObjectLog、GRPO‑CARE |
| 3 | **图像/视频恢复、去噪 & 超分** | 1、30、31 | MoiréXNet、MADNet、Segment‑Anything for Satellite (SAM‑field) |
| 4 | **跨模态/跨域迁移（UDA、Federated Prompt）** | 4、25、33 | Heterogeneous‑Modal UDA (HMUDA)、FOCoOp、DETA++ |
| 5 | **医学影像、组织学 & 病理学** | 6、18、39、40、41、54 | 时间序列显微镜分类、DeepObjectLog、HyperPath、OCR‑VDU对抗评估、量子化卷积网络、PD 手指敲击细粒度量化 |
| 6 | **安全、鲁棒性、对抗攻击** | 8、20、44、45、46 | VPR 对抗攻击与检测、PEAT、CNN 人脸换脸检测、3D‑LLV 综述、雪天气对 3D 检测的影响 |
| 7 | **新数据集/系统平台** | 9、24、32、37、42、47、52 | DIGMAPPER、VideoGAN‑Trajectory、RealDriveSim、AGC‑Drive、S23DR‑Winning、GLMask、P2MFDS |
| 8 | **新评测基准 & 任务设计** | 12、19、21、29、31、43、48 | OpenBench、SEED‑Bench‑R1、Co‑Speech Gesture & Facial 表情、SyncMapV2、SAM‑field、Memory‑efficient VQA、SafeTriage |
| 9 | **应用‑导向的强化学习、生成模型** | 14、15、23、35、45、46 | TD3Net、PR‑DETR、GAN 交通事故检测、MambaHash、Hunyuan3D 2.5、CADC+ |

> 以上热点在 **模型效率**、**跨模态协同**、**安全鲁棒** 与 **数据/评测创新** 四条主线交叉演进，形成了当日 cs.CV 研究的核心脉络。

---

## II. 代表性工作深度解读

### 1. 高效视觉模型：Transformer 与 State‑Space 交叉创新  

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 | 关键结果 |
|------|----------|----------|-----------|----------|
| **[3] Polyline Path Masked Attention (PPMA)** | 将 ViT 的全局自注意力与 **Mamba2** 的结构化掩码融合，提出 **2D Polyline 路径扫描** 产生的 **Polyline Path Mask**，显式建模图像 token 的空间邻接关系。 | 理论证明 mask 的 **稀疏连通性** 与 **可并行计算**；提供高效 mask 生成算法。 | 语义分割（ADE20K）、目标检测、图像分类。 | ADE20K mIoU 达 48.7 %/51.1 %/52.3 %（T/S/B），比 RMT‑T/S/B 提升 0.7–1.3 %。 |
| **[5] LBMamba / LBVim** | 针对 **Mamba** 单向扫描的感受野不足，引入 **Locally Bi‑directional Scan**：在前向 scan 中嵌入轻量局部逆向 scan，全部在寄存器内完成，无额外算力。 | **LBVim** 交替每两层切换扫描方向，实现全局感受野；在 ImageNet‑1K、ADE20K、COCO 上兼顾 **吞吐量‑精度**。 | 图像分类、语义分割、目标检测、病理 WSIs MIL。 | 在相同吞吐量下 Top‑1 ↑0.8‑1.6 %，ADE20K mIoU ↑0.6‑2.7 %，COCO AP↑0.9‑1.1 %。 |
| **[11] PAROAttention** | 观察到视觉注意模式呈 **稀疏、无规则**，传统稀疏/量化难以兼容。提出 **Pattern‑Aware ReOrdering (PARO)**：将任意注意模式统一为 **块状（block‑wise）**，随后进行硬件友好的稀疏化与 INT8/INT4 量化。 | 通过 **3‑阶段实验** 确定最优块大小、稀疏度、位宽，得到 **1.9‑2.7×** 延迟加速，且指标几乎与全精度基线持平。 | 图像/视频生成（Stable Diffusion‑style）。 | 在视频生成任务上密度 20‑30 %，位宽 INT8/INT4，保持 PSNR/SSIM 与 FP 基线几乎相同。 |
| **[36] Prompt‑driven Adaptive Token pruning (PrATo)** | 针对 **ViT** 在医学图像分割中 token 数目庞大导致算力瓶颈，利用 **视觉 prompt** 产生的空间先验对 token 进行 **重要性排序**，低重要度 token 直接降权或剔除。 | **Prompt‑to‑Token** 机制兼容多种 SOTA 分割网络；实现 **35‑55 %** token 减少，保持或提升 Dice。 | 医学图像分割（CT、MRI）。 | 在多任务基准上速度提升 1.6‑2.2×，Dice 均未下降超过 0.5 %。 |

> **趋势洞察**：从 **纯全局自注意** 向 **结构化稀疏+局部双向** 迁移；模型设计更强调 **硬件友好的稀疏/量化**，并通过 **prompt 或 mask** 将先验信息显式编码进注意机制，显著提升 **算力‑精度** 的平衡。

---

### 2. 多模态同步、视频生成与生成式对抗

| 论文 | 核心贡献 | 方法特点 | 任务/数据 | 关键指标 |
|------|----------|-----------|-----------|----------|
| **[2] VideoSync** | 首次提出 **不依赖音频/姿态** 的通用同步框架。系统化 **同步偏移预测**，并提供 **可复现的全流程数据构建**（单/多人体、非人体）。 | 通过 **CNN** 直接回归时间偏移；纠正了 **SeSyn‑Net** 评估偏差，实现公平对比。 | 多模态同步基准（自行构建 3 类 6 k 视频） | 在所有子集上超越 SeSyn‑Net 5‑10 %，偏差 < 2 帧。 |
| **[7] SignViP** | 为 **Sign Language Video Generation** 引入 **多细粒度条件（细粒姿势 + 3D 手）**，并使用 **离散令牌化（Finite Scalar Quantization, FSQ）** 将连续嵌入压缩为离散 token，提升生成效率与质量。 | 1）多条件编码器 2）FSQ 自动压缩 3）多条件令牌翻译器实现文本→离散 token。 | 手语文本 → 视频生成（RWTH‑PHOENIX、WLASL） | 在视频质量、时间连贯性、语义保真度三大指标上均创 SOTA（LPIPS ↓0.12、FID ↓7.3）。 |
| **[17] FastInit** | 为 **文本到视频 diffusion** 设计 **一次前向的噪声初始化网络（VNPNet）**，抛弃迭代 Refinement（FreeInit），直接输出已 “预热” 的噪声。 | 使用 **大规模 (text, raw‑noise, refined‑noise) 对** 训练；在 **30 M** 对中学习噪声分布。 | 多种 Text‑to‑Video（Imagen‑style、Stable Diffusion‑Video） | 生成质量提升 0.3‑0.5 dB PSNR，帧间一致性提升 12 %，推理时延降低 70 %。 |
| **[18] DeepObjectLog** | 将 **Slot‑based 物体感知** 与 **概率逻辑** 结合，实现 **远程监督（distant supervision）**：仅用全局标签学习对象‑层的存在与类别。 | 编码器输出 **objectness + class logits**；逻辑层对所有可能对象集求 **边缘化** 计算任务标签似然。 | 多视觉推理任务（CLEVR‑ER、CoG） | 在 OOD（组合、计数、规则）上超越纯神经与传统 neurosymbolic 基线 6‑10 % 绝对提升。 |
| **[19] GRPO‑CARE** | 对 **多模态大模型**（视频+语言）进行 **一致性感知强化学习**。在 **SEED‑Bench‑R1** 中发现普通 GRPO 只提升答案正确率，却削弱推理连贯性。 | 双层奖励：① 答案正确奖励；② **一致性奖励**（依据慢演化参考模型的推理‑答案联合 likelihood 与同伴模型的比较）。 | 视频问答、链式推理（真实世界长视频） | 在最难跨环境任务上整体提升 6.7 %，一致性从 57.9 % → 82.4 %。 |

> **趋势洞察**：  
- **多条件、离散化** 正在替代单一粗糙条件；离散令牌化让高维动作(姿势、手部)更易于扩散模型学习。  
- **同步与生成** 越来越倾向 **一次性、低延迟**（FastInit、VideoSync），凸显工业部署需求。  
- **强化学习** 正向 **推理连贯性** 跨模态迁移转移，反映社区对 “解释性” 与 “鲁棒性” 的共同关注。

---

### 3. 图像/视频恢复、去噪与超分

| 论文 | 核心贡献 | 方法要点 | 实验/数据 |
|------|----------|----------|-----------|
| **[1] MoiréXNet** | 将 **MAP 估计** 与 **线性注意 Test‑Time Training (TTT)** 结合，后接 **Truncated Flow Matching Prior (TFMP)**，实现 **RAW→sRGB 去莫尔** 的两阶段自适应重建。 | TTT 在推理时微调线性注意以捕捉拍摄设备特性；TFMP 通过 **流匹配** 对输出做分布对齐，恢复高频细节。 | 多种真实相机 Moiré 数据集（Samsung、Sony） | PSNR ↑2.5 dB，Moiré 残余率 ↓45 %，视觉平滑性提升 28 %。 |
| **[30] MADNet** | 首创 **双域自适应网络**：在 **图像金字塔** 上做多尺度 UNet，加入 **Adaptive Spatial‑Frequency Learning Unit (ASFU)** 用可学习 mask 将特征拆分为高/低频并分别处理。 | Skip‑link 引入 **全局特征融合块**，实现跨尺度信息融合。 | Synthetic/Real 噪声数据（SIDD、DND） | 与 SOTA（NAFNet、Restormer）相比，PSNR 提升 0.4‑0.7 dB，运行时延仅略增 8 %。 |
| **[31] SAM‑field** | 将 **Segment Anything Model (SAM)** 迁移到 **高分辨率卫星影像** 的农田划界任务，提出 **区域微调策略** 与 **ERAS 区域数据集**，填补公开卫星分割数据的缺口。 | 只需 **轻量微调**（LoRA），即实现跨域适应；ERAS 包含 12 k 张 0.5 m/pixel 影像。 | 农田边界分割（DeepGlobe、ERAS） | mIoU 提升 4.3 %（从 71.6 %→75.9 %），跨地区泛化率达 88 %。 |

> **趋势洞察**：  
- **先验驱动的 MAP** 与 **生成式流匹配** 正在突破 **非线性降解**（如 Moiré、RAW 到 sRGB） 的传统瓶颈。  
- **空间‑频率分离** 与 **金字塔协同** 成为处理 **高频噪声** 与 **低频结构** 的标准做法。  
- 大模型 **SAM** 的 **可微适配** 为 **遥感/卫星** 等大尺度分割场景打开了快速部署的大门。

---

### 4. 跨模态/跨域迁移（Unsupervised Domain Adaptation、Federated Learning）

| 论文 | 核心贡献 | 方法细节 | 实验 |
|------|----------|----------|------|
| **[4] HMUDA & LSB** | 提出 **异构模态 UDA（HMUDA）**：在 **桥接域**（同含两模态未标记样本）上学习，针对 **语义分割** 设计 **Latent Space Bridging (LSB)** 双分支网络。 | 1）特征一致性 loss 对齐跨模态特征；2）类中心对齐 loss 缩小域间分布差异。 | 六大基准（RGB↔Depth、光学↔SAR 等） | mIoU 超过 SOTA 2‑4 %（例如 GTA→Cityscapes‑Depth 为 58.3 %）。 |
| **[25] FOCoOp** | 在 **联邦提示学习** 中引入 **OOD‑aware Context Optimization**：同时维护 **全局 prompt、局部 prompt、OOD prompt**，通过 **双层分布鲁棒优化** 与 **半不平衡 Optimal Transport** 实现跨客户端分布一致。 | 采用 **Bi‑level DRO** 兼顾 ID 与 OOD；OT 使 global‑local‑OOD prompt 关系可量化校准。 | 多任务 VL 基准（CLIP‑Zero‑Shot、CoOp） | 在 ImageNet‑A、ImageNet‑R 上 OOD 准确率提升 5‑7 %，通信开销仅 ↑12 %。 |
| **[33
