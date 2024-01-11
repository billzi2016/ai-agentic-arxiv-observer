# 2024-01-10 · cs.CV · Part 1/1

> 论文数：51 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑01‑10 cs.CV 每日研究动态报告  

**数据来源**：本日 arXiv cs.CV 板块共收录 51 篇论文（标题+摘要），以下报告全部基于原文摘要撰写，未进行任何杜撰或推断。  

---

## Ⅰ. 本日热点研究方向概览  

| 方向 | 涉及论文数 | 关键技术/关键词 |
|------|------------|-------------------|
| **跨模态检索 & 动态视觉渲染（NeRF / 动态视图合成）** | 6 | Zero‑shot Sketch‑Image Retrieval、CTNeRF、Diffusion Priors、FPRF、InseRF、Structure‑from‑Duplicates |
| **图结构学习 / 多图 / 知识蒸馏** | 9 | Graph Transformer、MGNet、DPKE、TGMB/TGKT、CLIP‑Guided SFOD、Domain‑Adaptation、Open‑Set Detection、Consensus‑Focus、Active Domain Adaptation |
| **高效视频理解（压缩、摘要、令牌压缩）** | 7 | SnapCap、HaltingVT、Motion‑Guided Token Compression、LMSKE、MGTC、SPIRL for RL、Video‑Captioning |
| **3D 人体姿态与运动预测** | 2 | DRPose（Diffusion‑Refinement）、AdvMT（Adversarial Motion Transformer） |
| **医学影像检测与诊断** | 6 | ECC‑PolypDet、肌肉/脂肪分割、Derm‑T2IM（合成皮肤病数据）、MISS（Med‑VQA）、Siamese‑Soft‑Label、CLIP‑Guided Aerial Detection |
| **自监督 / 对比学习在遥感与多模态** | 5 | SwiMDiff、CrossDiff、CLIP‑Guided Source‑Free, Privacy‑Preserving ViT、Distortion‑aware CD |
| **生成式模型与扩散模型改进** | 4 | PIXART‑δ、Score Distillation Sampling（SDS）改进、Diffusion Priors、Fine‑tuning Diffusion for 文化遗产 |
| **视觉‑语言在自动驾驶 / 交互** | 3 | VLP（Vision‑Language Planning）、REACT 2024（面部反应生成）、Do Vision‑Language Encoders Represent the World Similarly? |
| **硬件/系统实现与数据集** | 4 | Latency‑aware Road Anomaly 视频集、Event‑based GCN 硬件实现、FourCastNeXt（天气预测）、Reverse Projection（实时纹理映射） |
| **其他新颖应用** | 4 | Eye‑Movement Mix‑Transformer、乳牛跛行检测、Watermark Text Spotting、SAR 主动轮廓分割等 |

> **趋势洞察**  
> 1. **跨模态对齐正向迁移**：从 Zero‑shot SBIR（[1]）到跨时空的 NeRF（[2][45]），研究者倾向于通过 **文本/语言桥接** 消除视觉模态间的鸿沟。  
> 2. **图结构的多视角融合**：单一图 GNN 已难以捕获稀疏对应或领域差异，MGNet（[11]）提出**多图融合**，DPKE（[14]）则在 **数据‑与特征‑两层** 进行知识增强，形成新的“多图‑双视角”范式。  
> 3. **高效视频令牌选择**：HaltingVT（[10]）与 MGTC（[51]）把 **自适应令牌削减** 与 **运动引导的冗余过滤** 结合，显著降低 GFLOPs 同时保持或提升精度，成为视频 Transformer 优化的主流思路。  
> 4. **扩散模型的实用化**：PIXART‑δ（[33]）和 SDS‑Fix（[34]）把 **少步推理** 与 **噪声校正** 结合，使大规模文本‑到‑图生成进入 **秒级** 推理窗口；同类技术也被搬到 **view‑synthesis**（[45]）和 **cultural‑heritage fine‑tuning**（[41]）中。  
> 5. **隐私‑安全与源‑自由迁移**：基于 CLIP 的自监督伪标签（[27]）与 **Task‑Irrelevant 数据桥接**（[15]）展示了在 **无源数据** 条件下维持甚至提升性能的可行路径。  

---

## Ⅱ. 代表性工作深度解读  

### 1. 跨模态检索 & 动态 NeRF 系列  

| 论文 | 核心贡献 | 方法亮点 | 任务/数据 |
|------|----------|----------|-----------|
| **[1] Modality‑Aware Representation Learning for Zero‑shot Sketch‑based Image Retrieval** | 提出 **文本桥接** 的间接对齐机制，摆脱对 **sketch‑photo 配对** 的依赖；显式学习 **modality encoding**，在 **joint latent space** 中分离模态无关语义与模态特有信息。 | **对比学习 + 文本对齐**，并兼容 **generalized / fine‑grained** ZS‑SBIR 场景。 | 大规模 Sketch‑Image 数据集（实验细节未列出），验证零样本检索效果。 |
| **[2] CTNeRF: Cross‑Time Transformer for Dynamic Neural Radiance Field from Monocular Video** | 引入 **时‑频双域特征聚合模块**，在 **单目视频** 中捕捉复杂物体运动，显著提升动态场景的 **细节渲染** 与 **几何准确性**。 | 基于 **Cross‑Time Transformer**，在时间轴和频率轴上做特征融合；对比 **DynamicNeRF** 有明显提升。 | 动态场景视频数据集（如 Blender 动态场景）。 |
| **[45] Diffusion Priors for Dynamic View Synthesis from Monocular Videos** | 先 **微调预训练 RGB‑D diffusion model** 再 **蒸馏** 成 4D 动态+静态 NeRF 表示，实现 **几何一致性** 与 **场景身份保留**。 | **Diffusion‑to‑NeRF** 双阶段管线；利用 **扩散模型的强生成能力** 解决视角缺失、遮挡问题。 | 单目动态视频，尤其是摄像机姿态未知或受限的场景。 |
| **[40] FPRF: Feed‑Forward Photorealistic Style Transfer of Large‑Scale 3D Neural Radiance Fields** | 将 **AdaIN** 风格迁移机制搬入 **3D NeRF**，实现 **无需优化** 的大规模场景风格化，可支持 **多参考图** 与 **语义对应**。 | **Style‑decomposed NeRF** + **局部 AdaIN + 语义匹配**，保持多视角一致性。 | 大规模室外/室内 3D 场景（Cityscapes‑style）。 |
| **[37] InseRF: Text‑Driven Generative Object Insertion in Neural 3D Scenes** | 根据 **文本+2D 框** 生成 3D 对象并 **无显式 3D 输入** 融入已有 NeRF 场景；通过 **单视图重建** 与 **深度先验** 实现 **3D‑一致** 插入。 | **文本驱动 + 2D‑to‑3D** 管线，利用 **diffusion** 与 **单目深度估计** 约束。 | 各类室内/室外 NeRF 场景。 |
| **[32] Structure from Duplicates (SfD)** | 利用同一图像中出现的 **多实例相同物体** 作为 **多视角** 先验，联合估计 **6DoF** 位姿并逆向渲染 **形状/材质/光照**。 | **对象重复** 驱动的 **SfM‑style** 估计，兼容 **旋转不变** SfM。 | 单张包含多重复物体的图片（如罐装饮料、车队）。 |

> **综合点评**  
> - 传统 NeRF 只能处理静态场景，**CTNeRF**、**Diffusion Priors**、**InseRF** 在**时域**与**语义**层面突破，使得 **动态** 与 **可编辑** 成为主流需求。  
> - **文本、语言模型** 成为跨模态桥梁（[1]、[37]），尤其是 **CLIP** 或 **扩散模型的条件生成**，为 **Zero‑shot** 与 **交互式编辑** 提供了统一的语义接口。  

### 2. 图结构学习的多视角/双视角进化  

| 论文 | 核心贡献 | 方法亮点 | 任务/数据 |
|------|----------|----------|-----------|
| **[3] Knowledge‑aware Graph Transformer for Pedestrian Trajectory Prediction** | 将 **图 Transformer** 与 **Domain Adaptation** 相结合，引入 **self‑attention + domain‑adaption模块**，提升跨数据集（ETH、UCY）的行人轨迹预测鲁棒性。 | **自监督跨域度量** 与 **跨数据集度量** 作为训练指标。 |
| **[11] MGNet: Learning Correspondences via Multiple Graphs** | **多图融合**（显式/隐式局部图）+ **Graph Soft Degree Attention (GSDA)**，在稀疏匹配任务中提升特征判别力。 | **多图‑全局‑注意力** 机制；显式利用稀疏对应的互补信息。 |
| **[12] Optimising Graph Representation for Hardware Implementation of GCN for Event‑based Vision** | 针对 **FPGA** 限制，提出 **图简化 + 量化**，并支持 **有向/无向图** 与 **PointNet卷积**；硬件实现仅牺牲 **0.08% mAP**。 | **硬件‑友好图表征**；实时事件流处理。 |
| **[14] Dual‑Perspective Knowledge Enrichment for Semi‑Supervised 3D Object Detection** | **数据‑视角**（类概率增强数据增强）+ **特征‑视角**（几何感知特征匹配）双重增强，提升 **少标注 3D 检测** 效果。 | **类概率数据增强** 与 **几何‑aware 匹配正则**。 |
| **[15] Source‑Free Cross‑Modal Knowledge Transfer by Unleashing the Potential of Task‑Irrelevant Data** | 使用 **Task‑irrelevant 对**（TI）来 **估计源数据分布**（TGMB）并 **生成伪标签**（TGKT），实现 **RGB→Depth/Infrared** 的 **源‑自由迁移**。 | **TI 数据桥接 + 自监督伪标签**；不需要 TR 源数据。 |
| **[27] CLIP‑Guided Source‑Free Object Detection in Aerial Images** | 在 **SFOD** 框架中加入 **CLIP** 零样本分类能力进行 **伪标签聚合（CGA）**，显著提升航空图像检测。 | **CLIP‑零样本 + 伪标签加权**；自建 DIOR‑C、DIOR‑Cloudy 数据集。 |
| **[39] D3GU: Multi‑Target Active Domain Adaptation via Enhancing Domain Alignment** | 首创 **多目标 ADA**，通过 **Decomposed Domain Discrimination (D3)** 实现 **源‑目标 + 目标‑目标** 对齐；采用 **Gradient Utility (GU)** 与 **KMeans** 进行 **多域样本采样**。 | **MT‑ADA** + **GU‑KMeans** 主动标注。 |
| **[48] OpenDet‑CWA: Wasserstein Distance‑based Expansion of Low‑Density Latent Regions for Unknown Class Detection** | 在 **Open‑Det** 框架中加入 **Class Wasserstein Anchor (CWA)** 与 **Spectral Normalisation**，扩大 **未知类别低密度空间**，提升 **OSOD** 检测率。 | **Wasserstein‑anchor** + **对抗特征学习**。 |
| **[42] Consensus Focus for Object Detection and minority classes** | 基于 **投票 + 源置信度** 的 **Consensus‑Focus**，在 **半监督/长尾检测** 中放宽对少数类的抑制，提升小类检测质量。 | **类别感知投票** + **可调权重**。 |

> **统一视角**  
> - **单图 GNN 已难以捕获稀疏、跨域或长尾信息**。从 **MGNet** 的 **多图融合** 到 **DPKE/DPKE** 的 **数据‑特征双视角**，再到 **源‑自由** 与 **跨模态**（[15]、[27]）的 **任务‑无关数据桥接**，形成 **“图‑+‑多视角‑+‑跨模态‑+‑源‑自由”** 的技术链。  
> - 这些方法普遍采用 **自监督/对比学习**、**伪标签** 和 **领域对齐** 作为核心手段，表明 **图结构学习正与自监督、跨域迁移深度融合**。  

### 3. 高效视频理解：压缩、摘要与令牌削减  

| 论文 | 核心贡献 | 方法亮点 | 数据/任务 |
|------|----------|----------|-----------|
| **[4] SnapCap: Efficient Snapshot Compressive Video Captioning** | 首次**直接从压缩测量**（snapshot compressive sensing camera）生成字幕，省去解压与重建环节；使用 **CLIP 知识蒸馏** 引导视觉特征提取。 | **测量‑到‑语言** 端到端；比 “
