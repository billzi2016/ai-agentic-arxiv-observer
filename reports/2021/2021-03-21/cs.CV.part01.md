# 2021-03-21 · cs.CV · Part 1/1

> 论文数：27 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑03‑21 cs.CV 每日研究动态报告**  
（共 27 篇论文，全部依据摘要撰写，未添加任何未出现的信息）

---

## 一、整体热点概览

| 热点方向 | 涉及篇数 | 关键技术关键词 |
|----------|----------|----------------|
| **细粒度/少样本视觉识别** | 4 | Geo‑spatiotemporal 特征、形状先验、Few‑shot metric、层次原型、部件对齐 |
| **图像/视频恢复与去噪** | 3 | 雪景去除、语义/几何先验、自然扰动训练、深度不完整聚类 |
| **视频理解与高效推理** | 5 | 异常检测模块化、长视频渐进训练、移动端视频网络、在线异常定位、跨域适应 |
| **跨数据集语义分割 & 多视图医学** | 2 | 数据集感知模块 (Dataset‑Aware Block)、跨视图 Transformer |
| **目标检测（航空、半监督）** | 3 | 通道校准‑Guidance、即时伪标签、噪声标注鲁棒学习 |
| **姿态/相机位姿回归** | 3 | Transformer‑based 多场景回归、激活图注意力、地图注意力 |
| **机器人导航与轨迹生成** | 2 | Map‑Attention‑Transformer、Conditional Speed GAN |
| **负责任 AI 与数据偏见** | 2 | 性别偏差评估、标签噪声鲁棒学习 |
| **新型表示与数据集** | 3 | 紧凑可编辑光场、葡萄牙语图像字幕数据集、UAV 动态目标检测数据集 |
| **跨模态/自监督增强** | 2 | 自对抗攻击作为数据增强、无监督图像‑句子匹配 |

> **科普小结**：本日的论文大多围绕 **“如何在有限标注、噪声或资源受限的条件下，让机器更好地看、理解并行动”** 展开。包括利用额外的时空信息、设计更轻量的网络、引入注意力与 transformer、以及通过数据‑算法双向创新提升鲁棒性与可解释性。

---

## 二、细分方向与代表性工作

### 1. 细粒度/少样本视觉识别  

| 序号 | 文章 | 核心贡献 | 方法亮点 | 任务/数据 |
|------|------|----------|----------|-----------|
| **[1]** | *Geo‑Spatiotemporal Features and Shape‑Based Prior Knowledge for Fine‑grained Imbalanced Data Classification* | 将 **地理‑时空信息** 融入细粒度分类；探讨 **不平衡数据** 处理方案。 | 通过加入额外的空间/时间特征丰富图片表达，提升野生动物识别的细微差别辨别能力。 | 野生动物细粒度分类（类别间差异极小、样本不平衡）。 |
| **[11]** | *Multi‑level Metric Learning for Few‑shot Image Recognition* | 提出 **多层次度量学习**：像素、部件、全局三层相似度；并设计 **Part‑level Embedding Adaptation with Graph (PEAG)** 产生任务特定特征。 | 同时利用局部细节和全局语义，构建更紧凑的类内特征分布。 | 多个 Few‑shot 基准（如 miniImageNet 等）。 |
| **[12]** | *Hierarchical Representation based Query‑Specific Prototypical Network for Few‑Shot Image Classification* | 为每个 **query** 动态生成 **region‑level prototype**，实现 **位置和尺度对齐**。 | 通过层次表征与查询‑特定原型，克服传统固定原型导致的度量失配。 | 五个少样本数据集，含细粒度任务。 |
| **[2]**（兼具恢复）| *Deep Dense Multi‑scale Network for Snow Removal Using Semantic and Geometric Priors* | 利用 **语义地图** 与 **几何深度信息** 引导雪景去除。 | 两阶段网络：粗去雪 → 语义/几何标注 → 细致去雪；自注意力融合语义‑几何特征。 | 合成 & 实际雪天图像。 |

**趋势**：细粒度/少样本任务正逐步超越“仅靠图像像素”，引入 **外部结构（时空、形状、部件）** 与 **层次度量**，并结合 **图/Transformer** 以捕捉跨尺度关联。

---

### 2. 图像/视频恢复与去噪  

| 序号 | 文章 | 核心贡献 | 方法亮点 | 数据/实验 |
|------|------|----------|----------|-----------|
| **[2]** | 同上（雪景去除） | 语义‑几何先验提升雪天图像可视性。 | DDMSNet 用自注意力学习**语义‑几何感知表示**。 | 合成与真实雪景基准。 |
| **[9]** | *Natural Perturbed Training for General Robustness of Neural Network Classifiers* | **自然扰动**（弹性形变、遮挡、饱和、噪声）作为训练增强，带来 **比对抗训练更快且更广的鲁棒性**。 | 在 6️⃣ 数据集上实验，提升干净、对抗、未见扰动下的准确率；在 CIFAR‑10/SL‑10 达到 SOTA。 | 多尺度自然扰动；无额外对抗生成成本。 |
| **[17]** | *Deep Distribution‑preserving Incomplete Clustering with Optimal Transport* | 通过 **Optimal Transport** 评估重建误差，以 **分布距离** 替代像素误差，提升缺失特征场景下的聚类与插值。 | 同时融合 **聚类损失** 与 **样本插补**，实现对缺失特征的强鲁棒。 | 多种缺失比例实验，广泛优于已有不完整聚类方法。 |

**趋势**：从单纯的像素‑层面去噪，转向 **利用语义/几何上下文**（雪景）或 **自然扰动** 进行 **数据增强**，并借助 **Optimal Transport** 等更精细的度量来提升模型在缺失或噪声数据上的鲁棒性。

---

### 3. 视频理解与高效推理  

| 序号 | 文章 | 核心贡献 | 方法亮点 | 数据/实验 |
|------|------|----------|----------|-----------|
| **[3]** | *A Modular and Unified Framework for Detecting and Localizing Video Anomalies* (MOVAD) | 首次提出 **模块化、可迁移、可解释、实时** 的异常检测框架；提出 **序列异常检测器** 与 **阈值选择数学框架**；并提供 **实时评估指标**。 | 插件式 Transfer‑Learning 结构，统一检测+定位；阈值理论化。 | 多个基准异常检测数据集，显著超越 SOTA。 |
| **[4]** | *PGT: A Progressive Method for Training Models on Long Videos* | 受 **自然语言长句子** 启发，将视频视作 **满足马尔可夫性质的序列片段**，采用 **渐进信息传播** 训练整段视频。 | 仅需少量额外参数/计算，即可端到端训练长视频；在 **SlowOnly** 上提升 Charades mAP +3.7 与 Kinetics top‑1 +1.9。 | Charades、Kinetics。 |
| **[25]** | *MoViNets: Mobile Video Networks for Efficient Video Recognition* | 通过 **NAS**、**Stream Buffer**（将内存与片段长度解耦）以及 **轻量级集成**，实现移动端在线视频识别。 | 同时降低 FLOPs（比 X3D‑XL 80%）与显存（65%），保持或提升 Kinetics/Charades 精度。 | Kinetics‑600、Moments in Time、Charades。 |
| **[26]** | *Unsupervised and self‑adaptative techniques for cross‑domain person re‑identification* | 在 **无标签目标域** 上使用 **单一超参数的简洁损失**，并通过 **相机多样性 triplet 采样** 与 **自‑ensemble** 防止过拟合。 | 兼容 3 种主流 ReID 网络；不需要 re‑ranking，显著超越现有 UDA 方法。 | Market→Duke、Market→MSMT17、Duke→MSMT17。 |
| **[21]** | *Learning Multi‑Scene Absolute Pose Regression with Transformers* | 将 **Transformer** 用于 **多场景相机位姿回归**；编码器自注意力聚合激活图，解码器输出多个场景的位姿。 | 同时学习通用特征与场景特有向量，显著提升单/多场景回归基准。 | 多个室内外位姿数据集。 |

**趋势**：**效率与可扩展性** 成为主流——从 **长视频渐进训练**、**移动端结构搜索** 到 **模块化异常检测**，均在 **计算/内存约束** 下保持或提升性能；同时 **Transformer** 正渗透到视频、姿态等时序任务，提供更强的全局信息聚合能力。

---

### 4. 跨数据集语义分割 & 多视图医学  

| 序号 | 文章 | 核心贡献 | 方法亮点 | 实验结果 |
|------|------|----------|----------|----------|
| **[7]** | *Cross‑Dataset Collaborative Learning for Semantic Segmentation in Autonomous Driving* | **跨数据集协同学习**（CDCL）：引入 **Dataset‑Aware Block** 捕获同质卷积与异质统计；提出 **Dataset Alternation Training** 交替优化。 | 在不增加 FLOPs 的前提下，同一模型在 Cityscapes、BDD100K、CamVid 上分别提升 5.65%、6.57%、5.79% mIoU。 | 同时在点云 3D 分割上验证通用性。 |
| **[13]** | *Multi‑view analysis of unregistered medical images using cross‑view transformers* | 首次在 **未配准** 的多视图医学图像上使用 **Cross‑view Transformer** 在空间特征层面传递信息。 | 对乳腺全幅摄片和胸片等数据集实现 >基线的效果，证明空间级别的跨视图融合优于全局特征拼接。 | 两个医学多视图数据集实验。 |

**趋势**：**跨域/跨视图协同学习** 正在突破 “单数据集/单视角” 的局限，引入 **Dataset‑/View‑aware 模块** 与 **Transformer** 来统一不同分布或未配准的输入，实现更通用的分割与诊断能力。

---

### 5. 目标检测（航空、半监督、噪声标签）  

| 序号 | 文章 | 核心贡献 | 方法亮点 | 数据/实验 |
|------|------|----------|----------|-----------|
| **[15]** | *Learning Calibrated‑Guidance for Object Detection in Aerial Images* | 提出 **Calibrated‑Guidance (CG)**，在 **通道维度** 上进行自适应加权，提升特征通信。 | CG‑Net 可无缝嵌入任意检测网络；在 DOTA 与 HRSC2016 上取得新 SOTA，且计算开销适中。 | 航拍目标检测基准。 |
| **[16]** | *Instant‑Teaching: An End‑to‑End Semi‑Supervised Object Detection Framework* | **即时伪标签** + **强化弱‑强数据增强** 的 SSOD 框架；推出 **Co‑rectify** 版 Instant‑Teaching* 对抗确认偏差。 | 与全监督 2 % 标注数据下，提升 COCO 4.2 mAP；全监督 100 % 仍领先约 1 mAP。 | MS‑COCO、PASCAL VOC。 |
| **[14]** | *ScanMix: Learning from Severe Label Noise via Semantic Clustering and Semi‑Supervised Learning* | 结合 **语义聚类** 与 **SSL** 的 Expectation‑Maximisation 方案，针对 **严重标签噪声**。 | 通过 E‑step 聚类、M‑step SSL，理论上保证收敛；在 CIFAR‑10/100、Red‑Mini‑ImageNet、Clothing1M、WebVision 上全部取得或接近 SOTA。 | 大规模噪声标签数据集。 |

**趋势**：针对 **标注成本高**（航空、真实世界场景）或 **标签噪声**，研究倾向于 **利用无标签/弱标签** 进行自监督或半监督提升，同时关注 **计算效率**（通道校准、即时伪标签）并提供 **理论收敛保证**。

---

### 6. 姿态/相机位姿回归  

| 序号 | 文章 | 核心贡献 | 方法亮点 | 实验 |
|------|------|----------|----------|------|
| **[24]** | *Paying Attention to Activation Maps in Camera Pose Regression* | 用 **激活图序列** 代替单一嵌入向量，分别对 **位置** 与 **方向** 使用 **两个 Transformer heads** 做注意力加权。 | 首个在公开户外基准实现 **亚米级** 平均误差的回归方法。 | 多个室内外基准。 |
| **[21]** | 同上（多场景 Pose Transformer） | 用 **Transformer 编码器** 聚合卷积激活图，解码器生成 **多场景位姿**。 | 可并行学习多个场景；较单场景/多场景 SOTA 有明显提升。 | 标准室内外位姿数据集。 |
| **[19]** | *Traffic Camera Calibration via Vehicle Vanishing Point Detection* | 通过 **车辆消失点** 检测得到相机焦距与路平面姿态，实现 **交通摄像头校准**。 | 使用 CNN 输出 **diamond space** 参数化的热图，可从无限投影空间检测消失点；需求更少，竞争结果。 | BrnoCarPark 数据集。 |

**趋势**：**Transformer** 在 **位姿回归** 中的使用日趋成熟，能够实现 **空间特征的细粒度注意**；与此同时，**几何先验**（如消失点）仍是低成本、可解释校准的重要手段。

---

### 7. 机器人导航与轨迹生成  

| 序号 | 文章 | 核心贡献 | 方法亮点 | 实验 |
|------|------|----------|----------|------|
| **[10]** | *MaAST: Map Attention with Semantic Transformers for Efficient Visual Navigation* | 将 **语义地图**（可通行路径、未探索区域、物体）与 **原始视觉流** 融合，使用 **2‑D Map Attention Transformer** 进行高效决
