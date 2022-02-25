# 2022-02-23 · cs.CV · Part 1/1

> 论文数：35 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑02‑23 cs.CV 当日研究动态报告  

**报告撰写原则**  
- 完全依据论文摘要，未出现的内容不做推断。  
- 所有模型、数据集、方法名称均保留原英文，避免译名歧义。  
- 兼顾专业深度与科普可读性，力求每句话都有实质信息。  

---

## Ⅰ 热点方向概览  

1. **3D 点云安全与鲁棒性**：围绕对抗攻击防御、配准可靠性以及异常检测展开，涉及 **LPF‑Defense**、**Reliable Inlier Evaluation**、**Anomaly Detection in 3D Point Clouds** 三篇。  
2. **小样本 / 零样本学习**：在数据稀缺或无标注条件下提升模型性能，包含 **Absolute Zero‑Shot Learning**、**Multi‑Teacher Knowledge Distillation for Incremental Implicitly‑Refined Classification**、**Deep Metric Learning‑Based Semi‑Supervised Regression**、**Reconstruction Task Finds Universal Winning Tickets**、**ChimeraMix**。  
3. **多模态/跨域感知融合**：通过感知上下文或跨模态特征提升系统整体效能，代表 **EcoFusion**、**Skeleton Sequence and RGB Frame Based Multi‑Modality Feature Fusion Network**、**A Novel Self‑Supervised Cross‑Modal Image Retrieval Method In Remote Sensing**、**Think Global, Act Local: Dual‑scale Graph Transformer for Vision‑and‑Language Navigation**。  
4. **生成式模型与图像合成**：聚焦 GAN 逆向、风格合成以及认知属性操控，涉及 **Near Perfect GAN Inversion**、**SLOGAN**、**Art Creation with Multi‑Conditional StyleGANs**、**Discovering Multiple and Diverse Directions for Cognitive Image Properties**、**Paying U‑Attention to Textures**。  
5. **特定场景视觉任务**：包括 **视频质量评估**（FUNQUE）、**雨天目标检测**、**水果小目标定位**（Localizing Small Apples）、**医学影像阴影填补**（OCT Shadow Inpainting）、**深度伪造检测（带口罩）**等。  
6. **生物特征与行为分析**：热成像手部识别、手写情感数据库 EMOTHAW、在线签名的智能入库、手写轨迹距离分析等。  

> **总体趋势**：在数据受限和安全隐私日益受关注的背景下，**“少数据 / 零数据学习”** 与 **“跨模态/跨任务融合”** 成为两大主流；同时间，**自监督、图结构与频域分析** 为提升模型鲁棒性和可解释性提供了新思路；生成式模型从“生成”转向“可逆编辑”，显示出对真实图像高保真复制的强烈需求。

---

## Ⅱ 详细论文分区与核心贡献  

### 1. 视频与图像质量评估  
| 编号 | 论文 | 关键创新 | 任务/数据 | 实验亮点 |
|------|------|----------|------------|----------|
| **[1]** | **FUNQUE: Fusion of Unified Quality Evaluators** | 将所有 “atom” 质量模型统一到 **Human Visual System** 共享的变换域，随后在该域上**共享计算**并进行加权融合 | 视频质量预测（与 **VMAF**、**SSIM** 对比） | 在主观评分相关系数上显著提升，同时计算成本下降（共享特征） |

> **科普解读**：传统视频质量评估往往把多个不同的模型逐个跑完，计算量大且冗余。FUNQUE 通过把所有模型搬到同一个“视网膜感知”空间，省掉了重复的计算，使得评估既更快，又更贴近人眼感受。

### 2. 雨天图像恢复 + 高层目标检测  
| 编号 | 论文 | 关键创新 | 数据集 | 成果 |
|------|------|----------|--------|------|
| **[2]** | **An End-to-End Cascaded Image Deraining and Object Detection Neural Network** | 两段级联网络：① 改进的去雨网络；② 目标检测网络；并在 **loss** 中分别对低层与高层任务加权；自行构建 **KITTI‑Rain**（在 KITTI 基础上加雨）数据集 | KITTI‑Rain、真实自动驾驶雨天视频 | 在目标检测指标上显著超过现有去雨+检测两步法，证明去雨对检测有直接帮助 |

> **科普**：雨滴会模糊摄像头图像，导致自动驾驶的行人/车辆检测失效。作者把去雨和检测放在同一网络里，让两者相互“喂养”，从而在真实雨天视频中也能保持检测准确性。

### 3. 3D 点云对抗防御与配准  
| 编号 | 论文 | 创新点 | 对抗攻击 / 配准技术 | 实验 |
|------|------|--------|-------------------|------|
| **[3]** | **LPF‑Defense: 3D Adversarial Defense based on Frequency Analysis** | 频域分析发现 **中高频** 成为对抗扰动主要来源，训练时 **抑制高频**，提升鲁棒性 | PointNet / PointNet++ / DGCNN；6 种攻击（Drop100/Drop200 等） | 对 Drop100 攻击分类准确率提升 **3.8 %**，对 Drop200 **4.26 %**；原始数据集上亦有提升 |
| **[4]** | **Reliable Inlier Evaluation for Unsupervised Point Cloud Registration** | **邻域一致性** 用图结构捕捉源点与伪目标点的几何差异，设计 **匹配图‑Refinement** 与 **Inlier‑Evaluation** 两模块；采用 **加权 SVD** 估计变换 | 多个公开点云数据集（含部分重叠） | 在全无监督设置下实现与有监督配准相当的精度 |
| **[21]** | **Anomaly Detection in 3D Point Clouds using Deep Geometric Descriptors** | 将 **Student‑Teacher** 框架搬到 3D，教师通过自监督 **局部重建** 学到密集几何描述子；学生在异常点上产生高误差用于定位 | MVTec‑3D Anomaly Detection | 超过第二名 **显著**（未给出具体数值）且满足实时、低内存需求 |

> **科普**：点云是激光雷达捕获的空间点集合，常用于自动驾驶、机器人定位。对抗攻击相当于在点云里偷偷加噪声，导致模型误判。LPF‑Defense 通过在“频率”层面过滤噪声，让模型更稳。配准（把两套点云对齐）则需要判断哪些点是真配对，Reliable Inlier 通过比较局部邻域的相似度来挑出可靠点，提高配准成功率。异常检测则是教模型学会“正常形状”，一旦出现不符合的局部结构就会被标记。

### 4. 零样本 / 少样本学习  
| 编号 | 论文 | 任务 | 关键机制 | 结果 |
|------|------|------|----------|------|
| **[5]** | **Absolute Zero‑Shot Learning** | 在 **无任何真实数据** 条件下训练分类器 | 引入 **teacher model** 作为 “数据护盾”，使用 **generator** 合成特征，学生网络在 **黑盒/白盒** 两种安全级别下学习 | 在 **white‑box** 场景下保留 SOTA ZSL 与 GZSL 性能；黑盒下也有可接受表现 |
| **[11]** | **Multi‑Teacher Knowledge Distillation for Incremental Implicitly‑Refined Classification** | **IIRC**：增量学习中出现 **超类‑子类** 两层标签 | 两位老师：① 上一模型（泛化子类） ② 初始模型（保留超类） → **MTKD**；后处理 **Top‑k 限制** 消除冗余预测 | 在 IIRC‑ImageNet120、IIRC‑CIFAR100 上超过所有已有方法 |
| **[12]** | **Deep Metric Learning‑Based Semi‑Supervised Regression With Alternate Learning (DML‑S2R)** | 参数回归的 **半监督** 学习 | 两阶段交替：① 使用 **Siamese NN** 建模标记样本的 **pairwise 差值**；② 基于此构造 **triplet**，利用未标记样本做度量学习 | 在多个回归基准上超越现有半监督方法 |
| **[17]** | **Reconstruction Task Finds Universal Winning Tickets** | **网络剪枝** 的通用性研究 | 在剪枝过程中加入 **自编码器重建损失**（像素级）  → 同时保留 **分类** 与 **重建** 目标 | 在下游任务（目标检测等）上显著优于仅分类导向的剪枝 |
| **[20]** | **ChimeraMix: Image Classification on Small Datasets via Masked Feature Mixing** | 小规模分类 | **特征混合生成**：两张图像经编码后按 **mask** 合成新特征 → 解码得到混合图像；从头训练，无外部数据 | 在 ciFAIR‑10/100、STL‑10 上均显著超过已有小数据方法 |

> **科普**：传统深度学习需要大量标注图像，而数据版权、隐私或采集成本常常受限。Absolute Zero‑Shot 直接把 **老师模型** 当成“黑盒子”，只让学生看到老师输出的特征，不泄露原始图像；MTKD 用两位老师分别保留不同层次的知识；DML‑S2R 用 **度量学习** 把少量标记样本的相似性传播到大量未标记样本；Reconstruction‑剪枝 通过让模型同时学习 **像素重建** 与 **分类**，得到更通用的“剪枝票”。ChimeraMix 则在特征层面“混合”两张图片，产生新样本，缓解“小数据”瓶颈。

### 5. 多模态感知与跨域检索  
| 编号 | 论文 | 任务 | 关键技术 | 数据集/实验 |
|------|------|------|----------|-------------|
| **[6]** | **EcoFusion: Energy‑Aware Adaptive Sensor Fusion for Efficient Autonomous Vehicle Perception** | 动态选择 **传感器融合策略** 以降低能耗 | 基于 **上下文识别**（场景判断）自适应切换融合方式；在 **Nvidia Drive PX2** 上实现 **≈60 % 能耗降低**、**≈58 % 延迟降低**，且检测 mAP 提升 **9.5 %** | KITTI‑style 场景 |
| **[9]** | **Skeleton Sequence and RGB Frame Based Multi‑Modality Feature Fusion Network for Action Recognition** | 动作识别 | 用 **单帧 RGB** 取代整段视频，配合 **Skeleton**；两阶段融合：① **Skeleton‑Attention** 将骨架投影到 RGB 帧上；② **Cross‑Attention** 跨模态特征融合 | NTU‑RGB+D、SYSU 数据集；保持 SOTA 性能同时显著降低计算成本 |
| **[14]** | **A Novel Self‑Supervised Cross‑Modal Image Retrieval Method In Remote Sensing** | 跨模态遥感图像检索（光学 ↔ SAR 等） | **自监督** 最大化 **Mutual Information**，最小化 **Angular Distance**，提升 **Intra‑modal Cosine Similarity**；不依赖任何标注 | 多模态遥感公共数据集，优于现有无监督检索 |
| **[24]** | **Think Global, Act Local: Dual‑scale Graph Transformer for Vision‑and‑Language Navigation** | 语言指令导航 | **DUET**：实时构建 **拓扑图**（全局），在局部观测上做 **细粒度编码**，两层 **Graph Transformer** 动态融合 | REVERIE、SOON、R2R 基准，显著提升成功率与 SPL（路径长度） |

> **科普**：在自动驾驶或机器人系统里，往往装有摄像头、雷达、激光雷达等多种传感器。EcoFusion 根据当前路况决定是否开启所有传感器，以免无谓耗电。动作识别中，完整视频计算量大，作者用单张 RGB 帧配合人体骨架信息，既保留关键动作线索，又省去视频特征提取。遥感检索常常需要把光学影像与 SAR（雷达）图像匹配，但标注昂贵，作者用 **自监督互信息** 让模型自己学到跨模态相似度。语言导航则需要在**全局规划**和**局部细节**之间切换，DUET 通过双尺度图 Transformer 实现了这一点。

### 6. 生成式模型、图像合成与编辑  

| 编号 | 论文 | 目标 | 方法亮点 | 评估 |
|------|------|------|----------|------|
| **[29]** | **Near Perfect GAN Inversion** | **逆向**：给定真实照片，找到能够几乎完美重建的 latent z | **局部微调生成器 G(·)** 而非仅在固定 G上搜索；通过 **局部线性化** 让误差 < ε；保留 **可编辑** 性 | 在人脸、动物、汽车等多数据集上实现“肉眼可辨别”的复制 |
| **[15]** | **SLOGAN: Handwriting Style Synthesis for Arbitrary‑Length and Out‑of‑Vocabulary Text** | 合成不同手写风格、任意长度文字 | **Style‑Bank** 为每种笔迹学到 latent 向量；内容由 **印刷体图像** 提供；双判别器分别关注 **字符独立** 与 **连笔流畅** | 能生成词汇表外文字，显著提升 OCR 训练集多样性 |
| **[26]** | **Art Creation with Multi‑Conditional StyleGANs** | 生成符合 **多条件**（情感
