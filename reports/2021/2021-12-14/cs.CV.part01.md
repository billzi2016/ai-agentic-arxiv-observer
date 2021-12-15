# 2021-12-14 · cs.CV · Part 1/1

> 论文数：52 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑12‑14 cs.CV 研究动态报告  
（共 52 篇论文，全文基于摘要原文，未添加任何未出现的推断）

---

## 一、热点方向概览  

| 序号 | 方向 | 代表论文（标题） | 主要关注点 |
|------|------|-------------------|------------|
| 1️⃣ | **多模态基础模型 / 视觉‑语言对齐** | 1‑“Towards a Unified Foundation Model…”, 7‑“CLIP‑Lite…”, 11‑“Co‑training Transformer with Videos and Images…”, 36‑“CoCo‑BERT…”, 48‑“Dual‑Key Multimodal Backdoors for VQA” | 统一的 Transformer、轻量化的对齐、跨模态共同训练、对抗安全 |
| 2️⃣ | **无监督 / 自监督表征学习** | 2‑“DeepDiffusion…”, 3‑“ElePose…”, 10‑“On the use of Cortical Magnification…”, 24‑“Temporal Transformer Networks with Self‑Supervision…”, 32‑“Uncertainty Estimation via Response Scaling…”, 37‑“Transferrable Contrastive Learning…”, 38‑“A Style and Semantic Memory Mechanism…” | 通过扩散距离、正则化、结构化噪声、跨域对比学习提升检索、分割、动作识别等任务的特征 |
| 3️⃣ | **3D 感知（检测·跟踪·姿态）** | 6‑“Joint 3D Object Detection and Tracking…”, 16‑“Static‑Dynamic Co‑Teaching for Class‑Incremental 3D Object Detection”, 23‑“OMAD…”, 25‑“Geometry‑Contrastive Transformer for Generalized 3D Pose Transfer”, 50‑“Revisiting 3D Object Detection From an Egocentric Perspective”, 44‑“AdaViT: Adaptive Tokens for Efficient Vision Transformer” | 多传感器融合、增量学习、参数化关节模型、姿态迁移、以 ego 为中心的评价指标、推理加速 |
| 4️⃣ | **数据集与基准建设** | 5‑EMDS‑6, 8‑PP‑HumanSeg, 13‑AVOS (open‑surgery), 30‑海底气泡光学系统, 40‑PASTIS‑R (多模态作物映射), 43‑EgoBody, 45‑PHANTOM (物理异常检测) | 为微生物、人物肖像、外科手术、海底气泡、作物遥感、头戴姿态、机械异常提供规模化标注 |
| 5️⃣ | **分割 / 边界 / 语义增强** | 4‑E‑CRF, 26‑TRACER, 32‑URN, 39‑n‑CPS, 35‑CORE‑Text | 融合 CRF、注意力、噪声抑制、跨模型伪标签、对比关系来提升语义分割与文本检测 |
| 6️⃣ | **长尾 / 稀疏学习** | 14‑“Exploring Category‑correlated Feature…”, 15‑“Margin Calibration for Long‑Tailed Visual Recognition”, 46‑“Out‑of‑Distribution Detection Without Class Labels” | 类别相关特征校正、Margin 动态校准、无标签异常检测 |
| 7️⃣ | **医学影像 / 医疗 AI** | 20‑“Levels of Autonomous Radiology”, 13‑“A real‑time spatiotemporal AI model analyzes skill in open surgical videos” | 对放射科自动化层级建模、开放手术视觉行为分析 |
| 8️⃣ | **针对特定任务的创新网络结构** | 9‑B‑SDA (社交距离), 12‑DGP (弱监督衣物模型), 17‑FedGC (联邦人脸识别), 18‑GMA (VQA 跨模态图匹配), 21‑Shape‑matching embeddings, 22‑KBNet (Burst SR), 27‑PhraseHOI, 28‑HandWritten Blots & StackMix, 29‑SAEC (RL‑based I2I), 31‑MPT (音视频说话人跟踪), 34‑IMavatar, 41‑Channel‑wise Noise SR, 42‑Motion‑blurred Face, 44‑AdaViT, 47‑Adaptive Affinity, 49‑Class‑Specific Filters, 51‑Radial Distortion Compensation, 52‑PGCN (EEG 情感) | 各类任务（姿态估计、语义分割、生成、强化学习、声画跟踪、医学、EEG）推出专用结构或损失函数 |

> **总体趋势**：2021 年底的 CV 研究正向 **多模态统一模型、无需标注的表征学习、以及高效/可解释的网络结构** 聚焦，同时伴随 **大规模、真实场景数据集** 的持续发布，为下游任务提供更贴合实际的评测平台。

---

## 二、代表性工作深度剖析  

### 1. 多模态统一基础模型  
| 论文 | 创新点 | 方法细节 | 评估 |
|------|--------|----------|------|
| **[1] Towards a Unified Foundation Model** | 将 **BERT**（文本） 与 **ViT**（图像） 统一进同一 Transformer；通过 **知识蒸馏**（teacher‑student）与 **梯度屏蔽** 两大技巧在 **非配对** 图文上联合预训练。 | - 模态专属 Tokenizer → 共享 Encoder → 任务专属 Head。<br>- 蒸馏：分别用已有的 BERT、ViT 产生软标签。<br>- 梯度屏蔽：根据图文损失的相对大小对参数梯度进行加权，防止一方主导训练。 | 在 ImageNet‑1K 分类与 GLUE（自然语言理解）上微调后均能接近单模态预训练模型的水平，证明统一模型的可行性。 |
| **[7] CLIP‑Lite** | 通过 **信息有效的下界**，在 **每个正样本只能配一个负样本** 的对比学习设置下，大幅降低所需数据与批大小。 | - 计算 Mutual Information 的下界，使得只要一个负样本即可得到足够的对比信号。<br>- 在 COCO‑Captions 上预训练后，在 Pascal VOC、ImageNet、检索、Zero‑Shot、视觉定位等任务上均超过原始 CLIP 同等规模的表现。 | +14.0% mAP（Pascal VOC），+22.1% Top‑1（ImageNet），且在 bias‑free 表征方面有显著优势。 |
| **[11] CoVeR** | **视频‑图像共同训练**（Co‑training Videos and Images for Action Recognition）提升视频 Transformer 的时空特征。 | - 在 Kinetics、Something‑Something 等出现 **“外观‑导向”** 与 **“运动‑导向”** 的数据集上共同预训练。<br>- 将图像视为 **单帧视频**，加入图像标签空间进行训练。 | 使用 TimeSFormer 结构，预训练后在 Kinetics‑400/600/700、SS‑V2、Moments‑in‑Time 上均提升约 2.3%~2.4% Top‑1，创下当时最优。 |
| **[36] CoCo‑BERT** | 为 **视频‑语言** 预训练提出 **Contrastive Cross‑modal matching & Denoising**（CoCo）目标，消除遮罩噪声对跨模态匹配的负面影响。 | - 将遮罩产生的 **噪声视作弱增强**，在对比学习中同时进行 **跨模态匹配** 与 **同模态去噪**。<br>- 可直接嵌入任意 BERT‑type 编码器。 | 在 TV 数据集与自建 ACTION（GIF）上预训练后，在视频检索、视频问答、视频字幕生成等任务均取得 SOTA。 |
| **[48] Dual‑Key Multimodal Backdoors** | 首次在 **VQA** 场景展示 **双钥匙**（视觉 + 语言）后门攻击，突破了传统单模态触发器的局限。 | - 为视觉模态设计 **对象检测器感知的触发器**，并通过 **跨模态对齐** 使两把钥匙必须同时出现才激活恶意行为。<br>- 只需要 1% 的训练数据被污染，即可达到 >98% 的攻击成功率。 | 提供 **TrojVQA** 基准，促进后门防御研究。 |

**解读**：这些工作表明 CV 社区正从“单模态‑预训练‑微调”转向 **跨模态统一模型** 与 **高效低成本对齐**，并且对安全性（后门）有更细致的认知。

---

### 2. 无监督/自监督特征学习  

| 论文 | 核心思想 | 关键技术 | 结果 |
|------|----------|----------|------|
| **[2] DeepDiffusion** | 将 **扩散距离** 与 **深度特征学习** 融合，使特征直接对检索友好。 | - 同时优化 **深度网络嵌入** 与 **在潜在流形上扩散的度量**。<br>- 与编码器结构无关，可适配 3D 形状或 2D 图像。 | 在 ShapeNet 3D‑shape 检索与 MNIST‑like 2D 图像检索任务中均显著超越纯监督/对比学习基线。 |
| **[3] ElePose** | **仅使用 2D 关键点**（大量公开）进行 **无监督 3D 人体姿态估计**，通过 **相机仰角预测 + 正规化流（Normalizing Flow）** 建模 3D‑2D 投影的概率。 | - 学习 **相机仰角分布**（不再需要强先验）。<br>- 先在 2D 关键点上做 **线性子空间投影**，再在高维 3D 关键点上训练 Normalizing Flow，提升数值稳定性。 | 在 Human3.6M、MPI‑INF‑3DHP 上多数指标超过现有无监督方法。 |
| **[10] Cortical Magnification & Saccades** | 用 **视皮层放大（cortical magnification）** 替代随机裁剪，用 **类扫视（saccade‑like）采样** 替代颜色抖动，探索更 **生物感知** 的自监督变换。 | - 将图像投射到视网膜的 **非均匀采样**（中心高分辨率、边缘低分辨率）。<br>- 通过 **随机视线跳跃** 实现空间自适应变换。 | 在 ImageNet 线性评估中，与传统随机裁剪的对比学习方法相当，暗示生物学启发的 augment 可替代人工设计的噪声。 |
| **[24] Temporal Transformer Networks with Self‑Supervision (TTSN)** | 在 **动作识别** 中加入 **非线性时间 Transformer** 与 **随机批次随机通道** 的 **序列反转自监督**，帮助模型捕获正向/逆向运动信息。 | - **Temporal Transformer** 建模跨帧非局部依赖。<br>- **Self‑supervision**：随机逆转视频帧顺序，要求模型辨别正向/逆向，从而学习更强的运动特征。 | 在 HMDB51、UCF101、Something‑Something V1 上均获得 SOTA，特别是对逆向运动敏感度提升。 |
| **[32] URN** | 对 **弱监督语义分割** 中的 **伪掩码噪声** 进行 **不确定性加权**，通过 **多次响应缩放** 估计噪声强度。 | - 将预测图多次放缩得到不同 “noise level” 视图，计算 **不确定性**（方差）并据此对 loss 加权。 | 在 PASCAL VOC 2012、MS COCO 2014 上分别提升至 71.2% 与 41.5%，无需额外显著模型。 |
| **[37] Transferrable Contrastive Learning (TCL)** | 将 **对比学习** 与 **跨域类级不变性** 直接绑定，采用 **记忆库 + 伪标签** 产生跨域正负对。 | - 在 target 域上使用 **移动平均键编码器** 生成 **时序伪标签**，避免伪标签错误累积。<br>- 对比损失同时约束源、目标域的 **类别内相似** 与 **类别间分离**。 | 在 Office‑Home、VisDA‑2017、Digits‑five、PACS、DomainNet 上均刷新 SOTA。 |
| **[38] STEAM** | 在
