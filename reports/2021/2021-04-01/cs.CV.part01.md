# 2021-04-01 · cs.CV · Part 1/1

> 论文数：87 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑04‑01 **cs.CV** 研究动态报告  

**概览**  
本日报告收录了 87 篇最新 arXiv 论文，覆盖了 **自动驾驶感知、视频动作识别、轻量化网络、模型量化/二值化、跨模态检索与跟踪、无监督/自监督学习、域适应与扩展、三维重建与姿态估计、生成模型与可微渲染、视觉‑语言大模型** 等多个热点方向。整体趋势可以概括为：

| 热点方向 | 主要技术趋势 | 代表性创新 |
|----------|---------------|------------|
| **高效推理 / 轻量网络** | 结合 JPEG/DCT、特征压缩、分支蒸馏、anchor‑pruning 等降低算力与内存 | “Less is More: Accelerating Faster Neural Networks Straight from JPEG”(4)、“Selective Feature Compression”(3)、“Anchor Pruning”(44) |
| **量化 & 二值化统一框架** | 对称量化、可学习量化器、统一训练策略 | “UniQ”(8) |
| **图神经网络 / Transformer 在视觉中的渗透** | 空间‑时间图 Transformer、稀疏图、双向图卷积 | “TransMOT”(5)、“Mesh Graphormer”(19)、“Bipartite Graph Network”(27) |
| **跨模态（视觉‑语言、视‑声、RGB‑IR）** | 多语言 MT、跨域对齐、音视频正样本传播、双模态特征融合 | “UC2”(34)、“CUPID”(20)、“Positive Sample Propagation”(15) |
| **自监督 / 无标签学习** | 动作/视觉‑音频对比学习、伪标签迭代、运动生成（MoSI） | “MoSI”(16)、“Jigsaw Clustering”(31)、“Unsupervised Sound Localization”(28) |
| **域适应 / 扩展** | 从“适配”到“扩展”，兼顾源域保持、噪声标签处理 | “KDDE”(13)、“Divergence Optimization for Noisy UniDA”(17) |
| **三维姿态/几何重建** | 利用镜像、局部隐式函数、稀疏神经隐式、可微渲染 | “Reconstructing 3D Human Pose by Watching Humans in the Mirror”(36)、“RGB‑D Local Implicit Function”(64)、“Efficient and Differentiable Shadow Computation”(39) |
| **生成模型的结构化 & 稀疏化** | 将 GAN 生成器解释为稀疏编码、局部条件 Radiance Field | “Improved Image Generation via Sparse Modeling”(47)、“Unconstrained Scene Generation with Locally Conditioned Radiance Fields”(68) |
| **可验证鲁棒性 & 校准** | 线性 bound propagation、参数化激活、新的回归损失 | “Towards Evaluating and Training Verifiably Robust Neural Networks”(45)、“SCALoss”(46) |
| **视频‑语言统一表示** | 端到端 ViT/TimeSformer、跨域预训练、数据自适应过滤 | “Frozen in Time”(67)、“CUPID”(20) |
| **多任务/多模态集成** | 交叉注意力、跨任务协同、嵌入蒸馏 | “Online Multiple Object Tracking with Cross‑Task Synergy”(40)、“Learning to Track Instances without Video Annotations”(21) |

下面对每个细分方向进行深入梳理，先概述共性方法，再逐篇点明创新点与实验验证。

---

## 1️⃣ 高效推理与轻量化网络  

### 1.1 共同点  
- **目标**：在保持或提升精度的前提下降低 FLOPs、显存及推理时延，满足移动端/嵌入式部署需求。  
- **技术路线**：  
  - **数据域层面的优化**：直接在 JPEG/DCT 域上进行特征学习，避免完整解码（4）。  
  - **特征流压缩**：在时空维度上稀疏保留信息，而非仅削减通道或卷积核（3）。  
  - **模型结构裁剪**：针对 anchor‑based检测头进行 **anchor pruning**，去除冗余 anchor 组合（44）。  
  - **多分支蒸馏**：在保持主干不变的前提下，将多分支网络的知识蒸馏回主干，得到 **ESD‑MBENet**（9）。  
- **实验**：均在 **ImageNet / Kinetics‑400 / COCO / VOC** 等公开基准上展示 5‑10× 推理加速或 2‑5% 精度提升。

### 1.2 代表性工作  

| 编号 | 论文标题 | 核心贡献 | 实验亮点 |
|------|----------|----------|----------|
| **3** | **Selective Feature Compression for Efficient Activity Recognition Inference** | 在不改变 backbone 参数的情况下，对时空特征流进行稀疏化（SFC），实现 6‑7× 推理加速、5‑6× 内存省；甚至轻微提升 Top‑1 Accuracy。 | Kinetics‑400、UCF101、ActivityNet 上对比 30‑crop dense‑sampling 基线。 |
| **4** | **Less is More: Accelerating Faster Neural Networks Straight from JPEG** | 直接在 **DCT** 系数上训练 CNN，利用学习策略自动融合所有频带，配合层数削减实现更低计算成本且不牺牲 ImageNet 精度。 | 在 ImageNet 上与传统 RGB 输入的同等网络对比，参数量下降 30% 以上。 |
| **9** | **Embedded Self‑Distillation in Compact Multi‑Branch Ensemble Network for Remote Sensing Scene Classification** | 通过 **Self‑Distillation (SD)** 将多分支特征蒸馏至主干，推理时仅保留单支，显著降低复杂度。 | AID、NWPU‑RESISC45、UC‑Merced 三大遥感数据集上均优于 SOTA 复杂模型。 |
| **44** | **Anchor Pruning for Object Detection** | **Anchor Pruning**：系统性删减检测头中冗余 anchor，配合轻度再训练甚至提升精度；在 SSD、RetinaNet、MS‑COCO 上可提升至 **44%** 检测头效率。 | 实验显示在 COCO 上 mAP 微升 0.2% 并加速 30%。 |
| **24** | **Students are the Best Teacher: Exit‑Ensemble Distillation with Multi‑Exits** | 在 **multi‑exit** 网络中，将所有 exit 的 logits 组成蒸馏目标，使主干网络学到更丰富的中间表征，提升 VGG、ResNet、WideResNet 等多种架构的分类性能。 | CIFAR‑10/100、ImageNet 上均取得 1‑2% 绝对提升。 |

**趋势点评**：从 **数据层面**（JPEG/DCT）到 **特征层面**（时空稀疏、anchor 剪枝）再到 **模型层面**（多分支蒸馏、exit‑ensemble），研究者正从“算子‑级别”向“全链路‑优化”迈进，未来预计会出现 **自动化搜索‑驱动的轻量化管线**（如 EfficientNetV2 部分已展示）。

---

## 2️⃣ 统一量化 / 二值化框架（UniQ）  

### 2.1 共性  
- **挑战**：二值化网络往往难收敛，需要专门的结构和训练技巧；多比特量化与二值化长期分离。  
- **思路**：在统一的 **对称量化器** 之下，仅通过 **良好初始化 + 超参数调度** 即可同时支撑 **2‑bit、4‑bit、8‑bit** 以及 **1‑bit（二值）** 的权重/激活。  

### 2.2 代表性工作  

| 编号 | 论文标题 | 创新点 | 实验结果 |
|------|----------|--------|----------|
| **8** | **Training Multi‑bit Quantized and Binarized Networks with A Learnable Symmetric Quantizer** | 提出 **UniQ**：可学习的对称量化器，统一处理多比特量化与二值化；通过 **good init** 与 **适应性学习率** 克服梯度消失；在 ResNet‑18/34、MobileNetV2 上 ImageNet 取得 SOTA 多比特精度；二值化精度接近现有 SOTA，无需改动网络结构。 | 在 ImageNet Top‑1 上，4‑bit 量化 ResNet‑34 达 73.3%（SOTA），二值化 ResNet‑18 达 62.1%（接近 62.5%）。 |

**趋势点评**：此类“一体化”量化框架为 **边缘 AI** 提供了统一的 **量化库**，预计会在 **模型压缩工具链** 中快速落地，尤其是对 **自动驾驶** 端侧部署的需求。

---

## 3️⃣ 图神经网络 & Transformer 在视觉任务中的深化  

### 3.1 共同技术  
- **空间‑时间图 (ST‑Graph)**：将目标轨迹建模为稀疏加权图，交替使用 **Spatial Graph Transformer Encoder/Decoder** 与 **Temporal Transformer Encoder**（5）。  
- **局部‑全局混合**：**Mesh Graphormer** 将 **GCN**（局部邻接）与 **Transformer Self‑Attention**（全局）相结合，用于单张图像的 3D 人体网格恢复（19）。  
- **双向图卷积**：**Bipartite Graph Network** 引入自适应消息传递，用于 **Scene Graph Generation** 的类别偏斜矫正（27）。  

### 3.2 代表性工作  

| 编号 | 论文标题 | 核心创新 | 应用场景/实验 |
|------|----------|-----------|--------------|
| **5** | **TransMOT: Spatial‑Temporal Graph Transformer for Multiple Object Tracking** | 将多目标轨迹组织成稀疏图，使用 **Spatial‑Graph‑Transformer Encoder → Temporal‑Transformer Encoder → Spatial‑Graph‑Transformer Decoder**；并提出 **cascade association** 处理低分检测与长时遮挡。 | 在 MOT15/16/17/20 上均刷新 SOTA，且计算量比传统 Transformer 更低。 |
| **19** | **Mesh Graphormer** | 结合 **GCN**（局部）与 **Transformer**（全局）进行 3D 人体网格与姿态恢复；在 Human3.6M、3DPW、FreiHAND 上显著超越 SOTA。 | 开源代码/模型已发布，便于后续再训练。 |
| **27** | **Bipartite Graph Network with Adaptive Message Passing for Unbiased Scene Graph Generation** | **confidence‑aware bipartite GNN** + **双层数据重采样** 解决长尾分布；在 Visual Genome、Open Images V4/V6 上取得竞争或领先成绩。 | 强化了稀疏关系推理的鲁棒性。 |
| **72** | **Group‑Free 3D Object Detection via Transformers** | 抛弃点分组，直接使用 **Transformer Attention** 对整个点云进行特征聚合，实现端到端 3D 检测；在 ScanNet V2、SUN RGB‑D 上刷新 SOTA。 | 代码已公开，省去手工分组步骤。 |

**趋势点评**：从 **稀疏图结构** 到 **全局自注意力** 的融合已经成为 **视觉感知** 的新范式。**可解释的图结构**（如目标轨迹图）与 **高效的 Transformer**（稀疏/分层）正逐步取代传统的卷积+RNN 组合。

---

## 4️⃣ 跨模态（视觉‑语言、视‑声、RGB‑IR）与多语言预训练  

### 4.1 共性挑战  
- **模态不匹配**：不同模态的特征分布差异大；跨语言缺少标注。  
- **数据规模与噪声**：大规模视频‑文本或音视配对往往噪声严重，需要 **数据筛选**、**鲁棒对齐**。  

### 4.2 创新手段  
| 方法 | 核心思路 |
|------|----------|
| **CUPID** (20) | 通过 **domain‑focused filtering** 只保留与目标域相似的预训练数据；对比 **对比式 vs 重构式** 目标函数对域差异的敏感性。 |
| **UC2** (34) | 使用 **机器翻译** 为英文图文数据生成多语言 captions；提出 **Masked Region‑to‑Token Modeling (MRTM)** 与 **Visual Translation Language Modeling (VTLM)** 在图像‑语言对齐上引入跨语言共享视觉锚点。 |
| **Positive Sample Propagation** (15) | 构建 **全对全相似图**，仅聚合高相似度的音‑视对，配合 **Audio‑Visual Pair Similarity Loss** 与 **weakly‑supervised weighting**，实现 AVE 局部化 SOTA。 |
| **Dual‑level Feature Fusion (DF^2AM)** (10) | 同时学习 **局部注意 (self‑transform)** 与 **全局注意**，并在 **Affinity Modeling** 中利用 **类内紧凑‑类间分离** 监督跨模态匹配。 |
| **Frozen in Time** (67) | 将 **ViT** 与 **TimeSformer** 合并，采用 **curriculum learning** 先把图像视为“冻结”帧，再逐步加入时序信息；并推出 **WebVid‑2M** 大规模弱标注视频‑文本数据集。 |

### 4.3 代表性工作

| 编号 | 论文标题 | 贡献点 | 评测 |
|------|----------|--------|------|
| **20** | **CUPID: Adaptive Curation of Pre‑training Data for Video‑and‑Language Representation Learning** | 通过 **domain‑focused pre‑training** 只用小子集即可消除源‑目标域差距；在 **text‑to‑video retrieval、video QA、video captioning** 全面刷新 SOTA。 | 使用对比式与重构式目标对比，表现提升 10‑15%。 |
| **34** | **UC2: Universal Cross‑lingual Cross‑modal Vision‑and‑Language Pre‑training** | 首次在 **机器翻译** 加持下实现 **跨语言‑跨模态** 统一预训练；额外任务 **MRTM、VTLM** 明显提升多语言检索/问答性能。 | 在 multilingual image‑text retrieval 与 VQA 基准上均超过 3% 的 R@1。 |
| **15** | **Positive Sample Propagation along the Audio‑Visual Event Line** | **全对全相似图** + **Audio‑Visual Pair Similarity Loss**；支持全监督与弱监督两种训练模式。 | 在 AVE 数据集上实现 **全监督 78%**，**弱监督 70%**（均为 SOTA）。 |
| **10** | **DF^2AM: Dual‑level Feature Fusion and Affinity Modeling for RGB‑Infrared Cross‑mod
