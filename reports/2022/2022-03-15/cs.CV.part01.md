# 2022-03-15 · cs.CV · Part 1/1

> 论文数：64 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑03‑15 计算机视觉（cs.CV）当日研究动态报告**  
（共 64 篇论文，全部基于摘要原文撰写，未增添任何未出现的信息）

---

## Ⅰ. 本日热点方向概览  

| 序号 | 研究方向 | 代表性论文（题目） | 关键技术关键词 |
|------|----------|-------------------|----------------|
| 1 | **少样本／小数据学习** | ① *Learning What Not to Segment*；② *Wave‑SAN*；③ *GCT*；④ *InsCon*；⑤ *S2F2*；⑥ *Pose‑MUM*；⑦ *GCT*；⑧ *Exact Feature Distribution Matching* | 元学习、基准/新类分割、风格增强、图卷‑图学习、实例一致性、半监督、特征分布匹配 |
| 2 | **人体姿态/动作生成** | ② *P‑STMO*；④ *Distribution‑Aware Single‑Stage*；⑦ *ActFormer*；⑧ *GPV‑Pose*；⑨ *MotionCLIP* | 2D→3D 姿态估计、时空自监督、分布感知回归、GAN + Transformer、几何引导投票 |
| 3 | **目标检测与鲁棒性** | ④ *What’s in the Black Box?*；⑮ *CODA*；⑧ *On Hyperbolic Embeddings*；⑨ *Object Detection as Probabilistic Set Prediction*；⑩ *Smoothing Matters* | 误报/漏检机理、极端/角点案例、超曲面嵌入、集合预测、低通平滑 |
| 4 | **语义/全景分割 & 持续学习** | ⑥ *SATS*；⑦ *Panoptic SwiftNet*；⑧ *InvPT*；⑨ *Smoothing Matters* (DA‑ViT) | 自注意力转移、金字塔融合、逆金字塔 Transformer、动量网络 |
| 5 | **超分辨率、图像翻译、风格迁移** | ⑧ *Enriched CNN‑Transformer Feature Aggregation*；⑨ *Multi‑Curve Translator*；⑩ *Exact Feature Distribution Matching*；⑪ *Style Transformer* | CNN‑Transformer 混合、跨尺度 Token Attention、快速直方图匹配 |
| 6 | **多模态/视频‑语言** | ⑬ *Revitalize Region Feature for Democratizing VLP*；⑭ *DialogueNeRF*；⑮ *One‑Shot Natural Language Spatial Video Grounding* | 区域‑词对齐、NeRF 对话、信息树端到端视频定位 |
| 7 | **新数据集与评估基准** | ⑭ *CODA*；⑮ *UOUC*；⑯ *MOBDrone*；⑰ *Bamboo*；⑱ *RIO‑D3D* | 角点/未见类别、跨域少样本、海上救援、持续标注、3D 结构评估 |
| 8 | **自监督、特征表示学习** | ⑲ *InsCon*；⑳ *S2F2*；⑳ *MotionCLIP*；⑳ *DeepFusion*（特征对齐） | 实例一致性、点云自监督、CLIP 对齐、跨模态注意力 |
| 9 | **架构搜索与网络设计** | ⑳ *One Network Doesn’t Rule Them All*；⑳ *Interspace Pruning*；⑳ *Depthwise Quantization* | SSL‑架构搜索、动态子空间剪枝、深度方向量化 |
| 10| **其他跨学科突破** | ⑳ *Implicit Field Supervision for Shape Matching*；⑳ *CryoAI*；⑳ *Animatable Implicit Neural Representations* | 隐式变形场、显式先验、分子体积重建 |

> 以上方向之间往往交叉（如少样本学习同时出现于跨域风格增强、图结构学习），体现了当前视觉研究的**跨模态、跨任务、跨尺度**融合趋势。

---

## Ⅱ. 少样本 / 小数据学习（Few‑Shot / Few‑Shot Segmentation / Few‑Shot Classification）

### 1. 共性与技术趋势  
- **“学习不该分割的区域”**（[1]）提出在 Few‑Shot 分割(FSS) 中加入 **base learner**（显式标记基类的“非目标”区域），并用 **场景差异自适应因子** 对 meta‑learner 与 base‑learner 的结果进行加权融合，显著提升 PASCAL‑5ⁱ 与 COCO‑20ⁱ 上的 mIoU。  
- **跨域 Few‑Shot（CD‑FSL）**（[3]）通过 **小波变换** 将视觉特征拆分为低频（形状+风格）与高频（纹理），在低频上进行 **StyleAug**（风格交换）并辅以 **自监督一致性**，缓解源域与目标域之间的风格鸿沟。  
- **半监督 Few‑Shot（SSFSL）**（[18]）针对 **特征提取器不适配（FEM）** 问题，提出 **Isolated Graph Learning (IGL)** 把特征映射到图空间进行标签预测；随后 **Graph Co‑Training (GCT)** 用两个模态的未标记样本相互强化，显著降低噪声特征对新类的负面影响。  
- **实例一致性自监督（InsCon）**（[9]）在对比学习框架中加入 **cell‑instance pull‑push**，即在同一图像内部强制不同实例保持空间一致性，提升 COCO 检测与实例分割的 AP。  
- **Self‑Supervised High‑Fidelity Face Reconstruction (S2F2)**（[17]）通过 **自监督的高保真面部重建**，在全监督缺失的情况下仍能捕获细粒度几何‑反射信息。  
- **Meta Ordinal Regression Forest (MORF)**（[16]）专注医学图像的 **序列标签**，使用 **树级加权网络（TWW‑Net）** 与 **分组特征选择（GFS）** 在元学习框架中对 CNN 与差分森林共同优化，提升 LIDC‑IDRI 与乳腺超声数据集的分类精度。  
- **Exact Feature Distribution Matching (EFDM)**（[19]）首次在 **任意风格迁移** 与 **域泛化** 中直接匹配 **经验累计分布函数（eCDF）**，通过 **Sort‑Matching** 实现高速、无近似的完整分布对齐。

### 2. 代表性工作细节  

| 论文 | 关键创新点 | 实验验证 |
|------|------------|----------|
| **Learning What Not to Segment** | ① 额外 base‑learner 标记 “不需分割” 区域；② 场景差异调节因子实现动态 ensemble；③ 将框架推广至 **generalized FSS**（同时预测基类与新类） | 在 **PASCAL‑5ⁱ**、**COCO‑20ⁱ** 上取得 SOTA，且仅使用两颗普通学习器即可刷新记录 |
| **Wave‑SAN** | ① 两阶段 pre‑train / fine‑tune；② **Masked Pose Modeling** 跨时空随机遮挡；③ **MLP 作为空间特征提取器** 效率更高；④ **Temporal down‑sampling** 减少冗余 | 在 **Human3.6M** 上使用 CPN 2D 输入取得 **42.1 mm MPJPE**，并实现 **1.5‑7.1×** 推理加速 |
| **Wave‑SAN**（跨域 FSL） | ① 小波分解 + 低频风格交换；② **StyleAug** 实现风格增强；③ **SSL** 保证语义不漂移 | 在两个 CD‑FSL 基准上超过已有方法（具体数值未给出） |
| **GCT** | ① **IGL** 用 Laplacian 图学习降低特征噪声；② **GCT** 将两模态（如 RGB 与深度）特征在图空间共同训练 | 在标准 SSFSL 基准上显著提升（具体指标略） |
| **InsCon** | ① **Cell‑instance 拉‑推** 通过像素层面对齐提升边界定位；② 端到端对比学习兼顾检测/分割 | 在 **COCO** 检测提升 **+1.1 % AP⁽bb⁾**，实例分割提升 **+1.0 % AP⁽mk⁾** |
| **MORF** | ① **树‑级加权网络** 根据每棵树的分类损失自适应加权；② **分组特征选择** 动态扰动特征 | 在 **LIDC‑IDRI** 与 **Breast Ultrasound** 上均取得 SOTA（数值未列出） |
| **EFDM** | ① 直接匹配 **eCDF** 而非仅均值/方差；② **Sort‑Matching** 近似原始直方图匹配，成本极低 | 在 **Arbitrary Style Transfer** 与 **Domain Generalization** 多任务上刷新纪录（数值未列出） |

> **趋势**：少样本/小数据学习正从“仅学习正样本”向**显式建模负样本与风格分布**、**图结构自监督**、以及**完整概率分布匹配**转变。  

---

## Ⅲ. 人体姿态估计、动作生成与运动建模  

| 论文 | 任务 | 方法亮点 |
|------|------|----------|
| **P‑STMO** | 2D→3D 单人姿态估计 | **Masked Pose Modeling**（自监督） + **Many‑to‑One 帧聚合**，使用 **MLP** 取代复杂 Transformer，参数更少、速度更快 |
| **Distribution‑Aware Single‑Stage (DAS)** | 多人 3D 姿态（单帧） | 端到端 **单阶段卷积网络**，学习 **真实关节分布**（非高斯假设）并使用 **递归更新** 提升回归稳定性，CMU Panoptic、MuPoTS‑3D 上实现 **1.5×** 加速、SOTA 精度 |
| **ActFormer** | 通用 **动作‑条件 3D 人体运动生成**（单/多人人交互） | **Transformer + GAN** 框架 + **Gaussian Process** 潜在先验；支持 **多人人交互**，并提供 **Combat** 合成多人体战斗数据集 |
| **GPV‑Pose** | **类别级 6D 目标姿态 + 大小**（未见实例） | **几何引导点投票** 与 **Decoupled Confidence‑driven Rotation**，并加入 **几何一致性约束**；在公开基准上超越 SOTA，接近实时（20 FPS） |
| **MotionCLIP** | 3D 人体动作 **文本‑空间对齐** | 将 **CLIP** 文本嵌入对齐至 **动作自动编码器** 潜在空间，提供 **语义驱动的文本‑to‑motion** 能力（如 “Spiderman” → 动作） |
| **Pose‑MUM** | 半监督人体姿态（SSHPE） | **Mix/UnMix (MUM) Augmentation** 在中间层混合关键点；使用 **EMAN Teacher**（指数移动平均归一化）提升伪标签质量；在 **COCO** 上实现持续提升 |

> **趋势**：从 **单人 2D→3D** 向 **多人体交互、动作生成、文本驱动** 迁移，**自监督预训练**（Mask Pose）和 **分布感知回归** 成为提升鲁棒性的关键。

---

## Ⅳ. 目标检测与鲁棒性分析  

### 1. 误检/漏检机理研究  
- **What’s in the Black Box?**（[4]）系统化归纳 **5 种 False Negative 机制**，使用 **两阶段（Faster RCNN）与单阶段（RetinaNet）锚框** 网络进行定量分析，发现同一模型在 **公共基准** 与 **机器人部署** 场景下的漏检根因截然不同，对真实机器人系统的迁移提出警示。  

### 2. 极端/角点案例数据集  
- **CODA**（[15]）收集 **1500** 场真实驾驶图像（平均 4 角点对象，>30 类），揭示现有 **自动驾驶检测** 在角点/罕见对象上 **mAR ≤ 12.8 %**，即使最先进的 **open‑world 检测器** 也难以应对。  
- **MOBDrone**（[36]）提供 **125K** 海上无人机图像、**180K** 标注框（约 **113K** 为落水人），用以评估 **海上救援** 目标检测的极端场景。  

### 3. 方法创新  
- **On Hyperbolic Embeddings**（[45]）在 **Two‑stage、Keypoint、Transformer** 检测框架中嵌入 **双曲空间分类器**，在 **长尾、零样本** 检测基准上显著降低分类错误。  
- **Object Detection as Probabilistic Set Prediction**（[39]）将检测视作 **随机有限集合预测**，采用 **负对数似然（NLL）** 作为训练/评估指标，摆脱阈值依赖，提供公平的 **不确定性评估**。  
- **Smoothing Matters**（[40]）针对 **局部 ViT** 在 **域自适应分割** 中产生的 **高频噪声**，引入 **动量网络低通** 与 **动态样本权重**，显著提升 **Sim2Real** 迁移性能。  

---

## Ⅴ. 语义/全景分割与持续学习  

| 论文 | 任务 | 关键技术 |
|------|------|----------|
| **SATS** | **持续语义分割**（防遗忘） | 使用 **Transformer‑style 自注意力图** 传递 **像素/局部区域关系**； **类专属区域池化** 提高关系信息效率；与多种蒸馏策略结合后刷新 SOTA |
| **Panoptic SwiftNet** | **实时全景分割**（大分辨率） | **金字塔融合** 与 **尺度等变特征提取**； **边界感知像素‑实例分配**；在 **BSB‑Aerial** 上实现 **>100 张 1MP 图像/秒**（RTX 3090 FP16） |
| **InvPT** | **多任务密集场景理解** | **逆金字塔 Transformer**（UP‑Transformer）在 **逐层提升分辨率** 的同时进行 **多任务交互注意力**；在 **NYUD‑v2**、**PASCAL‑Context** 上均超越 SOTA |
| **Smoothing Matters**（ViT‑DA） | **域自适应语义分割** | **动量网络** 低通平滑目标域特征与伪标签； **
