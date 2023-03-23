# 2023-03-21 · cs.CV · Part 1/1

> 论文数：123 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑03‑21 cs.CV 研究动态报告  
（共 123 篇论文，约 30 GB 文献）

> **报告结构**  
> 1️⃣ 热点方向概览（共七大主题）  
> 2️⃣ 代表性工作与共性分析  
> 3️⃣ 细分方向的创新亮点（逐篇核心贡献）  
> 4️⃣ 值得关注的趋势与潜在研究机会  

> **阅读提示**：为方便非专业读者，报告在每篇摘要后均提供通俗解释，保留所有模型、数据集、方法的原始英文名称。  

---

## 1️⃣ 热点方向概览

| 编号 | 主题（中文） | 关键技术/关键词 |
|------|--------------|----------------|
| **A** | **多模态视觉语言模型与提示（VLM / Prompt）** | CLIP、ModEFormer、MAGVLT、CoopInit、Prompt‑MIL、Parameter‑Efficient Transfer、TIFA、Positive‑Augmented Contrastive (PAC‑S) |
| **B** | **3D 视觉、姿态与 NeRF** | 6D Pose, Diffusion‑based 3D Pose (D3DP), Neural Radiance Fields (NeRF) 交互编辑, ExtremeNeRF, Virtual Markers, Text2Room, Pre‑NeRF‑360, SALAD, NeAT |
| **C** | **域通用、鲁棒与安全** | TLDR (Texture Learning Domain Randomization), ALOFT, Linear‑Covariance Loss, Boosting Verified Training (ABSCERT), Boundary Unlearning, Data‑Free Adversarial Robustness Distillation (DFARD), OTJR, Quantization for Noisy Labels, Backdoor Defense (ZIP) |
| **D** | **高效分割 / 检测 / 标注** | Active Coarse‑to‑Fine Segmentation, BoxSnake, One‑to‑Few Label Assignment (o2f), CAFS (Class Adaptive Framework), PRISE (Deep Lucas‑Kade), TSRFormer, DQ‑DETR, Segmentation with Weak / Box Supervision, Multi‑Task Physiological Measurement (BigSmall) |
| **E** | **医学影像与健康应用** | Cardiac MRI pipeline (FORCE), CLADE (Unpaired MR Super‑Resolution), 3D‑Morphable Face Reflectance, Vertebral Fracture Grading (DAE), Medical Image‑Text Representation (LIMITR), Low‑Light Image Enhancement (NeRCo), 7 T Post‑mortem MRI segmentation |
| **F** | **远程感知、卫星 / 串流 / 异构数据** | Agave Crop Segmentation (VH‑RI), Brick‑Kiln detection (Sentinel‑2 + YOLOv3), Open‑World Object Detection (VL‑Brain), Table Structure Recognition (TSRFormer), 360° Depth Estimation (HRDFuse), 360 BEV mapping, Satellite Anomaly Detection (AED‑RS), Geo‑Localization (Sample4Geo) |
| **G** | **新评测、算法与理论** | Algebraic Reasoning for RPM, Attention‑based Attribution Evaluation, TIFA (faithfulness metric), NLOS‑Track (Passive NLOS Tracking), OTJR (Optimal Transport + Jacobian), OTJR, Theoretical PTQ Oscillation, Boundary Unlearning, Model‑Guidance with Explanations, Uncertainty‑aware Edge Detection (UAED) |

> **总览**：本日的 cs.CV 论文显示出 **“多模态大模型 + 3D 重建 + 领域通用化”** 三条主线交叉渗透；同时，**医学/健康**、**遥感/环境监测** 与 **安全/鲁棒** 的实际落地需求持续驱动创新。

---

## 2️⃣ 代表性工作与共性分析

### 2.1 多模态视觉语言模型（A）

| 代表性论文 | 核心贡献 | 共同点 |
|------------|----------|--------|
| **ModEFormer** (2023) | 使用两套专属 Transformer 分别抽取音频、视频特征，保持模态 “pure”，实现 94.5% (LRS2) / 90.9% (LRS3) 的同步检测 | **保持模态分离**、大批负样本对比学习 |
| **MAGVLT** (2023) | 首次提出 **非自回归掩码预测** 的 Vision‑Language 生成器，支持图像/文本双向填空、快速并行解码 | **掩码‑预测 + 双向生成** |
| **CoopInit** (2023) | GAN 训练的 **协作初始化**：判别器视作能量模型，用 MLE 预训练再进入对抗阶段，缓解模式坍塌 | **预训练‑对抗平滑** |
| **Prompt‑MIL** (2023) | 将 **prompt‑tuning** 引入医学 WSI 多实例学习，仅调 <0.3% 参数即可提升 1‑13% 精度 | **小参数高效微调** |
| **TIFA** (2023) | 通过自动生成 QA 对，利用 VQA 检查文字‑图像一致性，提供 **参考‑自由** 的 Faithfulness 指标 | **自动化评价**、与人类评分高度相关 |
| **Positive‑Augmented Contrastive (PAC‑S)** (2023) | 对图像‑视频 Caption 评价加入“正样本增强”，显著提升与人类评价的相关性 | **对比学习在评估中的新用法** |
| **Parameter‑Efficient V‑L Alignment** (2023) | 只更新 <7% 参数即可达到全模型训练同等性能，尤其在低资源语言上表现突出 | **高效迁移、节能训练** |

**共性**：围绕 **大规模对比学习**（CLIP、InfoNCE）展开，**保持模态分离**、**高效微调** 与 **可解释评估** 成为研究焦点；对比学习的负样本采样、掩码预测、prompt‑tuning 等技巧不断细化。

### 2.2 3D 视觉与 NeRF（B）

| 代表性论文 | 核心贡献 | 共性 |
|------------|----------|------|
| **ExtremeNeRF** (2023) | 只用极少视图、光照不均的 **极端环境**，通过**多视图 Albedo 一致性**实现新视图合成 | **光照不变特征 + 少样本** |
| **Interactive Geometry Editing of NeRF** (2023) | 用内外 **两层笼子** 直接对隐式 NeRF 进行平移/旋转/缩放，免显式几何 | **交互编辑 + 隐式表示** |
| **Virtual Markers** (2023) | 通过 **64 关键点（虚拟标记）** 代替骨架，直接从野外图像恢复高质量人体网格 | **中间表示**、**无标记姿态** |
| **Pose as Compositional Tokens (PCT)** (2023) | 将姿态离散化为 **M 令牌**，并用分类网络预测，天然处理遮挡 | **离散化 + 分类** |
| **D3DP** (2023) | **Diffusion‑based** 多假设 3D 人体姿态生成 + Joint‑wise Re‑Projection Aggregation (JPMA) | **概率生成 + 2D 先验融合** |
| **Text2Room** (2023) | 仅使用 **2D 文本‑图像扩散模型** 生成完整的 **房间级 3D 网格**，配合深度估计 + inpainting | **跨模态 3D 合成** |
| **Pre‑NeRF‑360** (2023) | 解决 **无界场景** NeRF 的雾化、像素化、关键帧选取等难题，提出 N5k360 数据集 | **大范围场景 NeRF** |
| **SALAD** (2023) | **部件水平隐式表示 + 级联 Diffusion**，实现 **零-shot 部件编辑** | **局部可控生成** |

**共性**：**从稀疏/不完整输入恢复完整 3D 场景**是主线，**隐式表示 + 可微分编辑**、**离散化/令牌化**、以及 **diffusion** 的结合是本年度最活跃的技术趋势。

### 2.3 域通用、鲁棒与安全（C）

| 代表性论文 | 核心贡献 | 共性 |
|------------|----------|------|
| **TLDR** (2023) | 通过两种 **纹理正则化** 与 **随机样式** Loss 强化 **纹理学习**，在 GTA→Cityscapes 上提升 1.9 mIoU | **纹理+结构平衡** |
| **ALOFT** (2023) | MLP‑like 网络 + **低频扰动** 促使模型聚焦全局结构，显著提升 DG 表现，参数极少 | **全局结构学习** |
| **Linear‑Covariance Loss** (2023) | 在 PnP 前线性化并使用 **协方差对角** 监督 6D 位姿，兼容稠密/稀疏对应 | **避免 PnP 平均冲突** |
| **ABSCERT** (2023) | 抽象化训练所有扰动图像为 **区间**，实现 **95%+** 验证错误下降、602× 加速 | **抽象 + 认证** |
| **Boundary Unlearning** (2023) | 直接 **移动决策边界**（Shrink/Expand），实现 17‑19× 快速忘记 | **从参数到决策空间** |
| **DFARD** (2023) | **无数据** 对抗鲁棒蒸馏，提出 **交互温度调整** 与 **自适应生成器平衡** | **数据隐私 + 高效蒸馏** |
| **OTJR** (2023) | 将 **最优传输** 与 **Jacobian 正则** 融合，提升 CIFAR‑10/100 对抗鲁棒性 | **理论‑实践桥接** |
| **Quantization for Noisy Labels** (2023) | 量化感知训练充当正则化，提升噪声标签下的鲁棒性 | **压缩 ➜ 正则化** |
| **Backdoor Defense (ZIP)** (2023) | 先模糊再用 **扩散模型** 零-shot 恢复，实现对黑盒模型的快速清洗 | **图像净化 + 零-shot** |

**共性**：**利用额外的正则、抽象或对抗手段在训练或推理阶段提升模型对噪声/对抗攻击的鲁棒性**；**从“全局结构”或“决策边界”视角入手，往往比单纯参数剪枝更有效。

### 2.4 高效分割/检测/标注（D）

| 代表性论文 | 核心贡献 | 共性 |
|------------|----------|------|
| **Active Coarse‑to‑Fine Segmentation** (2023) | 首个 **主动学习** 框架对可移动部件进行实例分割，仅标注 **11.45%** 图像，实现 60% 标注时间缩减 | **主动学习 + 变形金刚** |
| **BoxSnake** (2023) | 仅用 **框标注** 通过点‑基 Unary 与 Distance‑Aware Pairwise 损失得到 **多边形实例**，显著提升 Cityscapes | **弱监督 → 多边形** |
| **One‑to‑Few (o2f) Label Assignment** (2023) | 通过 **软锚点** 同时兼顾正负样本，提升稠密检测的特征学习效率 | **软锚点 / 动态权重** |
| **PRISE** (2023) | 在深度 LK 中加入 **强星凸约束**，使得网络学习 **星凸损失曲面**，在小像素误差上实现 SOTA | **优化几何约束** |
| **TSRFormer / DQ‑DETR** (2023) | 将表格线回归建模为 **二阶段动态 Query DETR**，显著提升复杂表格结构的检测 | **动态 Query + 线回归** |
| **SVCNet** (2023) | **scribble‑based 视频上色**，两阶段子网络实现 **颜色鲜艳·时序一致·避免泄露** | **交互式 + 低分辨率先处理** |
| **CAFS** (2023) | **类自适应阈值 + 过采样** 解决半监督分割中高置信度伪标签稀缺问题 | **校准驱动** |
| **BigSmall** (2023) | **双分支** 架构兼顾空间‑时间生理信号，统一心率、呼吸、面部
