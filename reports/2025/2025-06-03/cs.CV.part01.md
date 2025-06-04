# 2025-06-03 · cs.CV · Part 1/1

> 论文数：142 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑03 计算机视觉（cs.CV）研究动态报告  

**报告概述**  
本报告基于 arXiv 2025‑06‑03 当日公开的 142 篇计算机视觉论文（cs.CV），按照研究主题对工作进行聚类、概括核心贡献、技术要点、实验设置与结果，力求为研究者、产业界及跨领域读者提供完整、可读的全景式概览。  

---

## Ⅰ. 当日研究热点梳理  

| 主题 | 相关文章数 | 关键技术趋势 |
|------|------------|--------------|
| **开放世界 / 泛化类发现（Generalized Category Discovery, GCD）** | 2 | 递归学习 + 类别分布正则化、神经场分类头、局部‑全局特征融合 |
| **视觉‑语言模型（VLM）在多任务中的扩展** | 15 | 零‑Shot 导航、视觉问答、跨模态检索、语言驱动微调、对齐强化、在医学/手术/遥感等细分领域的垂直化训练 |
| **扩散模型（Diffusion）与生成式 AI** | 22 | 训练‑自由 NAS、单步/快速逆向、视觉感知蒸馏、动力学‑感知控制、文本‑动作／文本‑视频同步生成、模型蒸馏 + 语义约束 |
| **自监督 / 基座模型（Foundation Model）在专业领域的迁移** | 13 | 手术视频、功能神经影像、遥感、航空、糖尿病/癌症诊断、空间碎片追踪、牙科形状、碳排放估计 |
| **3D 与点云感知** | 12 | LiDAR‑语义分割、几何‑反射协作、Plane‑Zero‑Shot 检测、BEV‑校准、SLAM‑Gaussian、非流形重建、跨域少样本分割 |
| **视频理解与生成** | 14 | 长时行为预测、动作提前、事件脚本、异常检测、长视频生成、运动‑导向插值、时序跨模态表示 |
| **鲁棒性、适应与测试时学习** | 10 | CTTA‑稀疏剪枝、角度保持分解、对齐增强、模型忘记、噪声标签学习、对抗训练调度、时序方向感知 |
| **新数据集与基准** | 15 | VidEvent、InterRVOS‑127K、ZeroPlane、SpaceDebris‑SDTD、MicroG‑4M、MVTD、NTIRE‑2025 XGC、DFBench、OmniSpatial、VisuRiddles、MERIT、Open‑PMC‑18M、KoreaGEO、KRONOS、HIT‑B‑Dataset 等 |
| **高效网络结构 / 参数压缩** | 12 | 稀疏注意力、动态列‑稀疏、Fusion‑Adapter、轻量化 Transformer、双头 ViT‑Split、Sparse‑vDiT、Fast‑Trajectory Embedding、Efficient‑CTTA 等 |

> **整体趋势**：  
> 1. **跨模态统一建模** 越来越普遍，尤其是将 Vision‑Language、Vision‑Diffusion 与 3D‑Geometry 融合。  
> 2. **推理效率与资源友好** 日益受到关注：从 NAS 优化到稀疏注意力、从训练‑免费加速到单步 SR，均体现了“高质量 + 低算力”需求。  
> 3. **数据驱动的垂直化**：大规模专业数据集（医学、手术、遥感、空间碎片等）催生了领域专属 Foundation Model。  
> 4. **鲁棒/适应与安全**（CTTA、模型忘记、O​OD 检测、对抗训练调度）继续成为提升模型部署可行性的关键。  

以下章节将围绕上述主题展开，逐一阐述代表性工作并列出全部论文的核心信息，供读者快速定位感兴趣方向。

---

## Ⅱ. 主题一：开放世界 & 泛化类发现（Generalized Category Discovery）

| 编号 | 论文 | 核心贡献 | 方法要点 | 任务/数据 | 主要结果 |
|------|------|----------|----------|-----------|----------|
| **[1]** | *Generalized Category Discovery via Reciprocal Learning and Class‑Wise Distribution Regularization* | 提出 Reciprocal Learning Framework (RLF) 与 Class‑wise Distribution Regularization (CDR)，显著提升 GCD 中对已知类的判别能力，且不增加推理开销。 | RLF：主分支筛选伪基类样本供辅助分支学习；辅助分支输出软标签回馈主分支，实现“相互学习”。 CDR：提升未标记样本置信度，缓解对基类的偏倚。 | 7 个 GCD 数据集（包括 CIFAR‑100、ImageNet‑100 等）。 | 在所有数据集上均取得 **SOTA**，对新类准确率提升约 5‑8%。 |
| **[8]** | *ViTNF: Leveraging Neural Fields to Boost Vision Transformers in Generalized Category Discovery* | 用 **Neural Field (NF) 分类头** 替代 ViT 的 MLP 头，解耦特征提取与少样本分类，显著提升新类识别能力。 | 两个静态神经场：底层存储支持样本特征，顶层存储已知类原型，跨场交叉关联实现类间映射。 训练拆分为：① 大规模预训练特征提取器；② 元学习阶段仅训练 NF 分类头。 | CIFAR‑100、ImageNet‑100、CUB‑200、Standard Cars 上的 GCD 任务。 | 新类准确率提升 **19%**，全类提升 **16%**（相对），显示 NF 头在开放类发现中的强大潜力。 |

**趋势解读**：  
- 传统基于聚类的 GCD 方法在推理阶段代价高，**参数化**（如 RLF、NF）方案正成为主流。  
- **软标签交互**（RLF）与 **特征分布正则化**（CDR）提供了更稳健的基类‑新类平衡。  
- **神经场** 通过显式建模类间关系，将少样本学习的 “心智” 迁移至大规模特征提取器，显著降低对标注样本的依赖。

---

## Ⅲ. 主题二：视觉‑语言模型（VLM）在跨模态任务的深化

### 1. 零‑Shot 与 Prompt‑Driven 应用

| 编号 | 论文 | 任务 | 创新点 | 关键实验 |
|------|------|------|--------|----------|
| **[2]** | *RATE‑Nav* | 零‑Shot 目标导航（ObjectNav） | **Region‑Aware 终止估计**：几何预测分割 + 探索率估算 + VLM（VQA）驱动的终止决策 | 在 HM3D（成功率 67.8%）和 MP3D（提升约 10%）上超越此前零‑Shot 方法 |
| **[11]** | *DiffND* | 夜间去雾 + 明亮度映射 | 亮度一致化的合成管线 + 预训练 Diffusion + 亮度感知网络 进行亮度‑条件化逆扩散 | 在自建夜间-白天对齐数据集上实现显著 PSNR / SSIM 改进 |
| **[15]** | *Guiding Registration with Emergent Similarity from Pre‑Trained Diffusion Models* | 医学图像配准 | 用 Diffusion 模型特征作为 **语义相似度度量** 替代传统强度相似度 | 在 DXA→X‑Ray (2D) 与 Brain (3D) 配准上均获得更高的 Target Registration Error (TRE) |
| **[17]** | *VLD* (Video‑level Language‑Driven VVI‑ReID) | 可见‑红外行人再识别 | **CLIP** 生成视频级文本 Prompt → **Invariant‑Modality Language Prompting (IMLP)** + **Spatial‑Temporal Prompting (STP)** | 在两大 VVI‑ReID 基准上取得 SOTA，显著提升跨模态特征对齐 |
| **[23]** | *Efficient Test‑time Adaptive Object Detection via Sensitivity‑Guided Pruning* | CTTA‑OD | 基于 **domain‑sensitivity** 的通道剪枝 + 随机通道重激活 | 在 3 大 CTTA‑OD 基准上兼顾 **12% FLOPs** 节省与精度提升 |
| **[31]** | *RelationAdapter* | 基于 Diffusion Transformer 的视觉编辑迁移 | **轻量级 RelationAdapter** 捕获 source‑target 视觉变换；提供 **Relation252K** 大规模编辑数据集 | 在 218 种编辑任务上实现 **显著** 质量提升，尤其在非刚性变形场景 |
| **[38]** | *Kernel‑based Unsupervised Embedding Alignment* | CLIP 与 DINOv2 对齐 | 基于核函数的 **跨模态对齐**，在保持 CLIP 文本兼容性的前提下提升细粒度视觉感知 | 在 zero‑shot 分类、空间推理、定位任务上提升 3‑10% |
| **[41]** | *BEVCALIB* | LiDAR‑Camera 校准 | 使用 **鸟瞰视图 (BEV)** 特征进行端到端校准，加入 **特征选择器** 降低记忆占用 | 在 KITTI、NuScenes 上分别提升平移精度 **47%/78%**、旋转精度 **82%/68%** |
| **[43]** | *Application of CNNs in Image Super‑Resolution* | SR 方法综述 | 系统化对比 **bicubic / nearest / bilinear / transposed / sub‑pixel / meta‑up‑sampling** 各种 CNN 结构 | 为不同算力/设备选型提供明确指引 |
| **[44]** | *One‑Step Diffusion‑based Real‑World Image Super‑Resolution with Visual Perception Distillation* | SR（单步） | **VPD‑SR**：显式语义监督 (CLIP) + 高频感知 (HFP) 损失 + 对抗蒸馏，实现单步生成 | 在合成与真实 SR 基准上 **超越** 传统多步 Diffusion 及教师模型 |
| **[55]** | *LayoutRAG* | 条件布局生成 | 通过 **检索** 先获取匹配模板，再 **条件‑调制注意力** 融合检索信息 | 在多个图形设计布局任务上实现更高的布局一致性与视觉质量 |
| **[57]** | *ToothForge* | 牙科 3D 形体生成 | **同步频谱嵌入** + 统一谱基准对齐，克服网格不一致问题 | 在真实牙冠数据集上生成质量显著超越基于固定拓扑的网络 |
| **[61]** | *Open‑PMC‑18M* | 医学多模态 V‑L 预训练 | 大规模子图检测 + 子标题抽取 + 语境扩充，构建 18M 图文对 | 在 6×检索、19×零‑shot 分类任务上均创 **SOTA** |
| **[66]
