# 2023-08-12 · cs.CV · Part 1/1

> 论文数：20 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑08‑12 cs.CV 每日研究动态报告  
**数据来源**：当日 arXiv cs.CV 类别共 20 篇论文（标题+摘要）  

---

## 1. 当日热点方向概览  

| 方向 | 关键技术关键词 | 代表性论文（编号） |
|------|----------------|-------------------|
| **模型公平性 / 鲁棒性** | Distributionally Robust Optimization、Invariant Representation、Self‑Supervised Pre‑training、Adversarial Padding、Shortcut‑learning augmentation | 1、11、17、18 |
| **大规模预训练模型的零样本迁移** | SAM、Zero‑Shot、Text‑to‑Video、Stable Diffusion、VQGAN、UNet、DeepLabv3+ | 2、5、14、16 |
| **轻量化与高效低层视觉** | Edge Detection、Tiny CNN、YOLOv8、Fast Training | 4、6 |
| **跨模态与领域泛化** | Bird’s‑Eye‑View、Cross‑Modal Fusion、Open‑World Segmentation、Domain Contrastive Learning | 9、10、12、20 |
| **三维姿态估计、轨迹预测与多模态 odometry** | Egocentric Pose、3D Human Mesh、Radar‑Visual Odometry、Future Bounding Box Prediction | 7、13、15、19 |
| **变压器创新视角** | Path Ensemble、Graph Transformer | 12、20 |
| **卫星遥感 / 语义分割** | Seed Feature Map、SineFM、Semantic Segmentation | 8 |
| **数据增强与正则化** | Mixup、Semantic‑Equivariant Mixup | 3 |

> **主导趋势**：① **利用大模型的零样本能力**（SAM、Stable Diffusion、VQGAN）降低对任务特定标注的依赖；② **在公平性与鲁棒性上加入结构化优化或自监督机制**，对抗数据偏差与攻击；③ **轻量化网络仍是工业落地的热点**（边缘检测、安检检测），兼顾精度与推理速度；④ **跨模态融合与域通用（Domain Generalization）** 成为提升跨场景适应性的关键手段。

---

## 2. 方向细分与代表性工作  

### 2.1 模型公平性与鲁棒性  

| 编号 | 论文标题 | 核心贡献 | 方法特点 | 任务场景 / 数据集 | 实验亮点 |
|------|----------|----------|----------|-------------------|----------|
| **1** | Distributionally Robust Optimization and Invariant Representation Learning for Addressing Subgroup Underrepresentation | 第一次系统性分析 **分布鲁棒优化 (DRO)** 与 **不变表征学习** 在医学图像分类中对“子群欠代表”导致的偏差的作用与局限 | ① 通过 **上权重不佳样本** 实现 DRO；② 发现单纯上权重在非偏差因素导致的错误上会适得其反；③ 提出 **将 DRO 融入不变表征学习** 的新框架，使表征在存在 spurious correlation 时仍保持不变 | 医学图像多子群分类任务（如不同种族、器官或疾病阶段的子集） | 在保持整体与最差子群性能的同时，显著降低子群间性能差距 |
| **11** | Self‑Supervised Pre‑Training with Contrastive and Masked Autoencoder Methods for Dealing with Small Datasets in Deep Learning for Medical Imaging | 对比 **对比学习** 与 **Masked Autoencoder (SparK)** 在 **小样本 CT 分类** 场景下的迁移效果 | 大规模无标签 CT 数据进行预训练 → 在若干下游 CT 分类任务上微调；系统性调节训练集规模来评估鲁棒性 | 多个公开 CT 分类数据集（任务细节未在摘要中给出） | 在训练集规模被极度削减时，**SparK** 的性能衰减最慢，推荐用于标注稀缺的医学任务 |
| **17** | On the Interplay of Convolutional Padding and Adversarial Robustness | 揭示 **填充 (padding)** 方式在 **对抗攻击** 中产生边缘异常的根源 | 分析不同 padding（zero、reflect、replicate、无 padding）对对抗鲁棒性的影响，提供实验性评估框架 | 标准 CNN 对抗防御基准（如 CIFAR‑10/100、ImageNet） | 发现 **zero‑padding** 往往是攻击扰动的聚集区，对策建议在模型设计时慎重选择 padding 类型 |
| **18** | DFM‑X: Augmentation by Leveraging Prior Knowledge of Shortcut Learning | 首次利用 **Dominant Frequency Maps (DFM)** 作为 **shortcut 知识** 来驱动数据增强 | 对选定比例的训练图像保留其他类别的频谱信息，使模型必须学习更广泛的频率特征；可与传统 augmentation 叠加使用 | 标准图像分类基准（CIFAR‑10/100、ImageNet） | 在常见的 **图像腐蚀** 与 **对抗攻击** 场景下显著提升鲁棒性 |

> **共性**：这些工作均关注 **“模型在非理想数据分布下的行为”**，从不同角度（优化目标、预训练任务、网络结构、数据增强）提升 **公平性** 与 **对抗/噪声鲁棒性**。  
> **创新差异**：① 1 号将 **分布鲁棒优化** 与 **不变特征学习** 结合，提供一种“**两手抓**”的去偏方案；② 11 号则在 **自监督预训练** 与 **小样本微调** 之间寻找最稳健的桥梁；③ 17 号聚焦 **低层卷积操作** 对攻击的影响，是少有的理论 + 实证分析；④ 18 号通过 **频域信息** 直接攻击模型的 “shortcut”，提供一种全新视角的增强方式。

---

### 2.2 大规模预训练模型的零样本迁移  

| 编号 | 论文标题 | 核心贡献 | 方法特点 | 任务 / 数据集 | 实验亮点 |
|------|----------|----------|----------|----------------|----------|
| **2** | TongueSAM: An Universal Tongue Segmentation Model Based on SAM with Zero‑Shot | 首次将 **Segment Anything Model (SAM)** 用于中医舌象分割，实现 **零样本** 泛化 | 在 SAM 之上加入 **基于目标检测的 Prompt Generator**，实现全自动端到端分割 | 多个舌象分割数据集，尤其是背景复杂、拍摄角度变化大的图像 | 零样本 mIoU 达 **95.23%**，显著超越所有传统分割方法 |
| **5** | Text‑to‑Video: a Two‑stage Framework for Zero‑shot Identity‑agnostic Talking‑head Generation | 为 **文本到视频**（TTV）任务提供 **身份无关** 的两阶段框架 | ① 零样本 **Text‑to‑Speech (TTS)** 预训练模型；② **Audio‑driven Talking‑Head** 生成（基于现有音频驱动模型） | 多语言文本 → 语音 → 说话人无关的虚拟头像视频 | 对比多种 TTS 与说话头生成方法后，选出最具潜力的组合，提供公开代码与样例 |
| **14** | ModelScope Text‑to‑Video Technical Report | 从 **Stable Diffusion**（文本到图像）扩展至 **文本到视频**（T2V）的大模型 **ModelScopeT2V** | 融合 **VQGAN、文本编码器、时序 UNet**（共 1.7 B 参数，0.5 B 为时序模块）；支持可变帧数的训练/推理 | 大规模 **Image‑Text** 与 **Video‑Text** 数据集（细节未列） | 在三个公开评价指标上全部超越 SOTA，代码与在线 Demo 已开源 |
| **16** | LadleNet: A Two‑Stage UNet for Infrared Image to Visible Image Translation Guided by Semantic Segmentation | 通过 **语义分割先行** 的两阶段 UNet 实现 **热红外 → 可见光** 翻译，提高真实感和跨场景适应性 | ① **Handle** 模块构建抽象语义空间；② **Bowl** 解码生成 VI；③ **LadleNet+** 用预训练 **DeepLabv3+** 替换 Handle，进一步提升语义建模 | KAIST 红外/可见光配对数据集 | SSIM 提升 **12.4%**（LadleNet）/ **15.2%**（LadleNet+），MS‑SSIM 提升 **37.9%/50.6%**，显著超过已有方法 |

> **共性**：上述工作均利用 **大规模预训练**（SAM、Stable Diffusion、VQGAN、DeepLabv3+）的 **通用特征**，通过 **轻量级 Prompt/解码** 或 **两阶段流水线** 实现 **任务零样本或少样本迁移**。  
> **创新点**：① 2 号把 **交互式分割** 的 Prompt 机制自动化用于医学舌象；② 5 号把 **文本→语音** 与 **语音驱动头像** 组合，解决以往 TTV 中的身份依赖；③ 14 号在 **Transformer‑UNet** 中加入显式时序模块，实现 **帧数可变**；④ 16 号将 **语义分割** 视作中间表示，提升 **跨光谱翻译** 的结构化解释性。

---

### 2.3 轻量化与高效低层视觉任务  

| 编号 | 论文标题 | 核心贡献 | 方法特点 | 数据集 / 场景 | 实验亮点 |
|------|----------|----------|----------|---------------|----------|
| **4** | Improved YOLOv8 Detection Algorithm in Security Inspection Image | 针对 **X‑ray 行李安检** 中目标重叠、误检与漏检问题，对 **YOLOv8s** 进行结构改进，提出 **CSS‑YOLO** | 通过改进锚框、特征融合与后处理，专为 **高密度、低对比度 X‑ray** 场景设计 | X‑ray 行李安全检查数据（未公开） | 误检率和漏检率均有显著下降，满足行业实时性要求 |
| **6** | Tiny and Efficient Model for the Edge Detection Generalization | 研发仅 **58 K 参数**（<0.2% SOTA） 的 **轻量化边缘检测** 网络 **TEED**，兼顾 **速度、精度、跨数据集泛化** | 采用极简卷积结构，训练仅 30 min（每 epoch <5 min），快速收敛；额外提供 **通用性测试集** 评估跨数据集表现 | BIPED 训练集 + 新建通用性测试集（含常用边缘/分割图像） | 在保持 crisp 边缘的前提下，大幅降低 FLOPs 与参数；跨数据集实验显示优于多数 SOTA |
| **20** | 3DMOTFormer: Graph Transformer for Online 3D Multi‑Object Tracking | 将 **Transformer** 与 **图结构** 结合，实现 **在线 3D 多目标跟踪**，克服传统卡尔曼滤波需要手工调参的局限 | **Edge‑Augmented Graph Transformer** 对检测‑轨迹二分图进行 **边分类**；提供 **自回归+循环** 在线训练策略，降低训练‑推理分布差异 | 使用 **CenterPoint** 检测器，评估在 nuScenes（验证 71.2% AMOTA，测试 68.2%） | 对不同检测器具备良好迁移性，首次在 **在线** 场景下展示 Transformer‑based 3D MOT 的可行性 |

> **共性**：目标检测/边缘检测领域依旧强调 **模型轻量化** 与 **实时性**，尤其在 **安检、嵌入式视觉** 场景。  
> **差异**：4 号专注于 **特定行业任务**（X‑ray），采用 **改进的 YOLOv8**；6 号则从 **通用低层视觉**（edge）出发，追求极端参数压缩并构建跨数据集评估基准；20 号虽是 **3D MOT**，但同样采用 **轻量图 Transformer** 以实现在线、无人工调参的目标。

---

### 2.4 跨模态与领域泛化  

| 编号 | 论文标题 | 核心贡献 | 方法特点 | 跨模态/域场景 | 关键实验 |
|------|----------|----------|----------|----------------|----------|
| **9** | BEV‑DG: Cross‑Modal Learning under Bird’s‑Eye View for Domain Generalization of 3D Semantic Segmentation | 首创 **鸟瞰视角 (BEV)** 跨模态学习用于 **Domain Generalization (DG)**，在不访问目标域的情况下提升 3D 分割 | ① **BEV‑based Area‑to‑area Fusion (BAF)** 增强点‑到‑点投影容错；② **BEV‑driven Domain Contrastive Learning (BDCL)** 强化域无关特征 | 3D 语义分割（SemanticKITTI、nuScenes等）跨域设置 | 在三种 DG 场景下均大幅超越 SOTA，验证 BEV 视角的鲁棒性 |
| **10** | SegPrompt: Boosting Open‑world Segmentation via Category‑level Prompt Learning | 通过 **类别级 Prompt** 在 **开放世界实例分割 (OWIS)** 中兼顾 **已知** 与 **未知** 类别，提升新类发现能力 | 引入 **SegPrompt** 机制在训练时保留类别信息；构建 **Known‑Seen‑Unseen** 三分 benchmark，避免信息泄漏 | 开放世界实例分割（COCO、LVIS 等） | 在新 benchmark 上 AR 提升 **
