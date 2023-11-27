# 2023-11-26 · cs.CV · Part 1/1

> 论文数：40 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑11‑26 cs.CV 每日研究动态报告**  
（共 40 篇论文）  

---

## 1. 热点方向概览  

| 方向 | 代表性论文（数量） | 关键技术关键词 | 主要应用场景 |
|------|-------------------|----------------|--------------|
| **跨模态/大模型驱动的通用视觉学习** | 1, 14, 36, 38 | CLIP、Prompt Learning、Contrastive Predictive、Large‑Vision‑Language Models (VLM) | 域泛化、OOD 检测、后门防御、HOI 检测 |
| **自监督 / 基础模型在特定感知域的拓展** | 2, 9, 15, 31, 35 | Joint‑Embedding Predictive Architecture、Patch‑wise Relevant Attention、NeRF、Functional Diffusion | SAR 自动目标识别、昆虫视觉、生动渲染、医学异常检测 |
| **Vision Transformer 结构创新** | 3, 17 | Group‑Mix Attention、Channel‑Adaptive Attention | 图像分类、检测、分割、异构显微镜图像 |
| **几何约束与物理先验的神经重建** | 5, 13, 37, 20 | 深度/法线约束、LiDAR‑Camera 融合、3D Gaussian Splatting、Segment Anything (SAM) | 动态人体、传感器标定、逆渲染、对象级 NeRF |
| **数据增强 / 采样策略** | 7, 21, 30, 33 | SpliceMix、跨尺度混合、Bézier 曲线、Simplex 编码 | 多标签分类、视频草图、线框艺术、图形原语加速 |
| **自监督或蒸馏式正则化** | 8, 12, 24, 41 | 双流对比、Self‑Knowledge Distillation、信息屏蔽、批归一化异常检测 | SAR 船舶、对抗防御、视频异常 |
| **轻量化与高效推理** | 23, 25, 32, 34, 40 | MobileFaceNet、Top‑down 证书、ProtoArgNet、FLAIR、Point‑E | 移动端人脸、模型鲁棒性、可解释分类、面部视频恢复、室内点云生成 |
| **生成式渲染与编辑** | 11, 20, 28, 29, 36, 41 | 大模型零样本 Avatar、对象级 NeRF、视觉编程、GAN‑LiDAR、Backdoor Prompt | 虚拟人脸、3D 对象编辑、3D 语义定位、LiDAR 仿真、后门攻击 |
| **多模态感知（Radar / LiDAR / Video）** | 2, 8, 15, 27, 31 | SAR‑JEPA、双流对比、NeuRAD、Flow‑Guided Diffusion、Functional Diffusion | 目标识别、船舶分类、自动驾驶、视频修复、跨域生成 |
| **医学/生物影像专用模型** | 16, 17, 18, 22, 35 | 自监督图卷积、Channel‑Adaptive ViT、手写数学检测、深度伪造、Diffusion‑Inspired Anomaly | 脑层划分、显微镜、数学表达、伪造检测、脑 MRI 异常 |

> **总体趋势**：  
> 1. **大模型+跨模态**（CLIP、VLM、LLM）正从通用视觉迁移到细分任务（域泛化、OOD、HOI、3DVG）。  
> 2. **自监督与基础模型**在 Radar、SAR、昆虫、医学等传统感知数据上逐步形成 “foundation model”。  
> 3. **几何/物理先验**与 **神经渲染** 的融合（NeRF、Gaussian Splatting、LiDAR‑Camera 标定）在自动驾驶与数字孪生中的实用性提升。  
> 4. **轻量化 + 可解释** 仍是移动/嵌入式场景的核心需求，ProtoArgNet 与 MobileFaceNet 系列提供了新思路。  
> 5. **数据增强与生成式采样**（SpliceMix、DreamWire、Functional Diffusion）在提升多标签学习、视频编辑、稀疏维度建模方面发挥显著效果。  

---

## 2. 代表性工作详解  

### 2.1 跨模态 / 大模型驱动的通用视觉学习  

| 论文 | 核心贡献 | 方法要点 | 任务与数据 | 关键实验 |
|------|----------|----------|------------|----------|
| **[1] SCMD** | 首次在 DG 场景下利用 **CLIP** 进行 **选择性跨模态蒸馏**，通过挑选“难学样本”提升学生网络泛化。 | ① 采样策略基于样本梯度/相似度选 hard 样本；② Cross‑modality 模块把学生的视觉特征和 CLIP 文本嵌入拼接，使相似度分布对齐。 | 多域图像分类（DomainBed 等基准）。 | ResNet‑50 在所有 DG 基准上刷新 SOTA；提供理论上对选择策略的误差界定。 |
| **[14] ID‑like Prompt Learning** | 通过 **CLIP** 搜索“ID‑like” OOD 样本并用 **少量 ID** 训练 **prompt**，实现 **few‑shot OOD 检测**。 | 在 CLIP 文本空间中生成与 ID 近邻的负样本；使用可微 prompt 进行端到端微调；无需额外外部 OOD 数据。 | ImageNet‑1K、CIFAR‑10/100 等常用 OOD 基准。 | 4‑shot 条件下 FPR95 降 12.16%，AUROC 提升 2.76%。 |
| **[36] BadCLIP** | 将 **后门攻击** 迁移到 **prompt‑learning** 阶段，仅需极少数据即可在 CLIP 上植入高效后门。 | 学习可触发的图像噪声 + “trigger‑aware” 文本 Prompt，使图像和文本编码都受触发影响。 | 11 个公开图像分类数据集。 | 在保持原始精度的前提下，攻击成功率 > 99%；跨域、跨类泛化强。 |
| **[38] ConCue** | 利用 **大 VLM** 生成 **上下文线索**，并通过 **多塔 Transformer** 融合到 HOI 检测的实例/交互特征中。 | ① 设计专用 Prompt 让 VLM 输出场景级语义；② 将这些线索注入双流 HOI 检测网络。 | HICO‑Det、V‑COCO。 | 与最先进的 HOI 检测器对比，mAP 提升 3%~6%。 |

> **为何重要**：上述工作展示了 **将大模型的语义/跨模态能力直接注入下游视觉任务** 的多种路径：蒸馏、Prompt、特征对齐或上下文注入。对 **域泛化**、**安全防护**、**稀缺 OOD 样本学习** 均提供了新思路。

---

### 2.2 自监督 / 基础模型在特定感知域的拓展  

| 论文 | 核心贡献 | 方法要点 | 任务/数据 | 关键实验 |
|------|----------|----------|-----------|----------|
| **[2] SAR‑JEPA** | 面向 SAR 自动目标识别的 **Joint‑Embedding Predictive Architecture**，通过 **局部 mask + 多尺度梯度预测** 产生高质量自监督信号。 | - 采用局部掩码 + 多尺度梯度 (SAR‑gradient) 作为预测目标；<br>- 融入 SAR 专属特征（斑点噪声模型）提升信号质量。 | SAR‑ATR (车辆、舰船、飞机) 数据集；预训练使用 4 份未标注 SAR 数据。 | 在 3+4 个数据集上优于 MoCoV2、SimCLR 等基线，尤其随 SAR 数据规模增大效果显著。 |
| **[9] Insect‑Foundation** | 构建 **1M** 规模的昆虫图像数据集（Insect‑1M）并提出 **Patch‑wise Relevant Attention** 的自监督学习框架，使模型捕捉细微种类差异。 | - 微特征自监督 + 描述一致性损失 (Description Consistency) 结合文本描述；<br>- 细粒度注意力在 Patch 级别聚焦。 | 标准昆虫分类/检测基准（如 iNat‑2021） | 在细粒度昆虫任务上刷新 SOTA，显著提升 F1 与 Top‑5 准确率。 |
| **[15] NeuRAD** | 为 **自动驾驶** 场景提供 **鲁棒的 NeRF** 视图合成，加入 **传感器模型**（滚动快门、光束发散、光线丢失）并兼容多模态（相机+LiDAR）。 | - 简化网络结构；<br>- 通过物理渲染模型对每帧进行校正；<br>- 可直接迁移到 5 大 AD 数据集。 | KITTI、nuScenes、Argoverse 等。 | 在所有数据集上均实现 SOTA 合成视图质量，且训练时长显著低于 prior NeRF‑AD 方法。 |
| **[31] Functional Diffusion** | 将 **扩散模型** 推广到 **函数空间**（无限维），实现对 **SDF、变形函数等非欧几里得数据** 的统一生成。 | - 基于 Transformer 的函数编码/解码；<br>- 设计连续域噪声注入与恢复流程。 | 3D 曲面 SDF、变形函数等合成任务 | 生成的复杂 SDF 与基准（grid‑based）相比在细节保留和渲染速度上有 2×‑3× 提升。 |
| **[35] DISYRE** | 将 **扩散模型** 训练目标从高斯噪声改为 **合成异常**，得到对 **医学异常** 更敏感的分数函数，实现 **无监督异常检测**。 | - 逐步引入合成异常（如局部遮挡、亮度扰动）；<br>- 学习的 score function 直接用于像素级异常得分。 | Brain MRI UAD 基准（ADNI、MNI 等） | 在 3/3 基准上超越传统自编码/GAN‑based 方法，尤其在检测细微病灶时提升 12%–18%。 |

> **为何重要**：这些工作把 **自监督** 从自然图像迁移到 **SAR、昆虫、医学、自动驾驶** 等“非典型”视觉域，表明 **基础模型** 的概念正在跨模态、跨传感器扩散。

---

### 2.3 Vision Transformer 结构创新  

| 论文 | 核心贡献 | 方法要点 | 实验任务 | 结果亮点 |
|------|----------|----------|----------|----------|
| **[3] Group‑Mix Attention (GMA)** | 将 **Token‑to‑Group / Group‑to‑Group** 关联纳入注意力，显著提升 **多尺度关联建模** 能力。 | - 将 Q/K/V 均匀切分为多个 segment；<br>- 对每段做不同规模的 **group aggregation**；<br>- 混合 token 与组 proxy 计算 attention。 | ImageNet‑1K 分类、COCO 检测、ADE20K 分割 | GroupMixFormer‑L (70.3 M) 在 ImageNet 达 86.2% Top‑1；GroupMixFormer‑B 在 ADE20K 达 51.2% mIoU，参数更少。 |
| **[17] ChAda‑ViT** | 针对 **显微镜异构通道**（1‑10 通道，类型多样）设计 **Channel‑Adaptive Attention**，实现 **跨实验统一表征**。 | - **Inter‑Channel Attention** 自适应加权不同通道；<br>- 采用 **自监督** 预训练；<br>- 新数据集 **IDRCell100k** 包含 79 种实验、7 种显微镜。 | 多通道显微镜图像分类、细胞分割 | 在多个下游任务（细胞类型分类、药物响应预测）上均超越 ResNet/ViT 基线 3%‑7%。 |

> **为何重要**：ViT 在视觉任务的成功离不开 **注意力机制的灵活性**，GMA 与 ChAda‑ViT 分别从 **空间组块** 与 **通道层次** 两个维度突破传统 **全局token‑token** 限制，提升了 **多尺度/多模态** 视觉建模能力。

---

### 2.4 几何约束、物理先验与神经渲染  

| 论文 | 核心贡献 | 方法要点 | 场景/数据 | 主要结果 |
|------|----------|----------|-----------|----------|
| **[5] HumanRecon** | 在 **动态人物** 隐式网格重建中加入 **深度 / 法线约束** 与 **噪声视角、密度最大化** 物理先验，缓解彩色监督的几何歧义。 | - 通过单目深度、法线网络提供显式几何监督；<br>- 对视角加入噪声、对密度做表面最大化正则。 | 多视角稀疏数据集（Human3.6M、Zhou等） | 与仅 RGB 监督的基线相比，PSNR 提升 0.6 dB，几何误差降低约 15%。 |
| **[13] CalibFormer** | 首个 **Transformer‑based** LiDAR‑Camera 自动标定网络，利用 **多层特征聚合 + 多头相关模块** 直接回归高精度外参。 | - 同时提取相机 RGB 和 LiDAR 投影的特征图；<br>- 用 **Transformer** 解码特征相关性并预测平移/旋转。 | KITTI 标定子集 | 平移误差 0.875 cm，旋转误差 0.056°，显著优于传统基于特征匹配的方法。 |
| **[20] Obj‑NeRF** | 结合 **Segment Anything Model (SAM)** 与 **NeRF**，实现 **单提示对象级 NeRF** 自动提取。 | - 用 SAM 进行多视图分割；<br>- 将分割掩码作为 NeRF 的监督；<br>- 构建大规模对象级 NeRF 数据库。 | 自建对象级 NeRF 数据集（多种日常物体） | 在对象编辑（删除、旋转、换色）任务中保持高质量渲染，且无需手工掩码。 |
| **[37] GS‑IR** | 将 **3D Gaussian Splatting (GS)** 扩展到 **逆向渲染**，实现 **快速几何、材质、光照** 估计。 | - 通过 **深度导数正则** 生成法线；<br>- 采用 **烘焙式遮挡** 处理间接光。 | 多视角未知光照场景 | 与 NeRF‑IR 相比，几何重建时间缩短约 60%，渲染质量相近。 |
| **[41] Context‑Aware Indoor Point Cloud Generation** | 基于 **Point‑E** 的 **指令驱动点云生成**，加入 **量化位置预测** 与 **Top‑K 采样**，实现 **文本→点云对象** 的端到端生成。 | - 采用多模态编解码；<br>- 通过文本指令对位置进行离散化预测；<br>- Top‑K 过滤降低误检。 | 室内场景指令集（家具、
