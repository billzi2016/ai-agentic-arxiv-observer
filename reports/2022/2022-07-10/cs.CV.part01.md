# 2022-07-10 · cs.CV · Part 1/1

> 论文数：21 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑07‑10 cs.CV 每日研究动态报告**  
（共 21 篇论文，按照研究主题进行聚类、归纳与分析，力求完整、客观、易懂）

---

## 一、热点方向概览

| 方向 | 涉及篇数 | 关键技术 / 关键词 |
|------|----------|--------------------|
| **基于 Transformer 的医学/农业图像分析** | 3（#1、#15、#17） | Radiomics‑Guided Transformer、Vision Transformer、Longitudinal Whole‑Brain Segmentation |
| **多模态（2D‑3D）或多任务视觉感知** | 5（#2、#7、#10、#16、#19） | 2D Priors、Semantic Flow、Mix‑Teaching、EMSANet、Depth Perspective‑aware MOT |
| **Transformer 结构创新与自监督学习** | 4（#3、#4、#5、#18） | Local Contrastive loss、Horizontal/Vertical Attention、Multi‑Shifted Windows、Depthformer、Transbins |
| **域适应 / 噪声鲁棒学习** | 2（#8、#13） | Dual‑Correction Adaptation、Adaptive Unknown Authentication |
| **特殊任务的 Transformer 应用** | 4（#6、#12、#20、#21） | Coverage Modeling、Dynamic Points、Probabilistic Interaction Dynamics、Action Anticipation |
| **3D 重建与视图合成** | 2（#11、#14） | Progressive Light Field、Monocular 3D Bird Reconstruction（Survey） |
| **其余独立创新** | 1（#9） | Search Region Regulation Tracking |

整体来看，**Transformer** 仍是跨任务、跨模态的核心驱动力；**弱标注/自监督** 与 **多模态蒸馏** 成为降低标注成本的主流策略；**医学/农业图像** 的应用继续渗透，强调将临床/生产先验知识嵌入模型；**实时/轻量化** 需求推动了 **高效特征对齐**（Semantic Flow、Depth‑aware MOT）等新型模块的出现。

---

## 二、细分方向及代表性工作

### 1. 基于 Transformer 的医学/农业图像分析
| 论文 | 任务 | 方法亮点 | 数据集 / 实验 | 关键结果 |
|------|------|----------|----------------|----------|
| **#1 Radiomics‑Guided Global‑Local Transformer (RGT)** | 胸部 X‑光弱监督病灶定位与分类 | 两条并行 Transformer 分支（图像 & Radiomics），通过 **cross‑attention** 实现全局‑局部信息互馈；利用自注意力自动产生 Bounding Box 并计算 radiomic 特征，形成 **端到端反馈回路**，不需要任何框标注。 | NIH ChestXRay | 在 IoU 多阈值下定位提升 **3.6 %**，分类 AUC 提升 **1.1 %**（显著超越已有弱监督基线）。 |
| **#15 Facilitated machine learning for image‑based fruit quality assessment** | 苹果缺陷检测、香蕉成熟度评估 | 直接使用 **预训练 Vision Transformer** 进行迁移学习，无需从头训练CNN；利用少量样本即可达到高精度。 | 两个自建水果数据集 | 与最佳 CNN 相比精度相差 ≤ 1 %，但仅需 **1/3** 的训练样本即可达到 90 % 准确率。 |
| **#17 An Open‑Source Tool for Longitudinal Whole‑Brain and White Matter Lesion Segmentation** | 长期 MRI 脑结构与白质病灶分割 | 在已有多模态 Whole‑Brain 分割框架上加入 **subject‑specific latent variables**，强制时序数据分割结果保持一致性。 | 多个 AD 与 MS 数据集 | 与原跨截面模型及两种基准长期方法相比，**test‑retest 可靠性更高**，对疾病进展的差异更敏感。代码已集成至 **FreeSurfer**。 |

**共性**：均围绕 **降低标注成本 / 强化医学先验**；通过 **Transformer 的全局感受野** 捕获细粒度结构信息，同时引入 **领域特有特征（radiomics、先验几何、医学标签）** 进行融合。  
**差异**：#1 将 radiomics 直接作为子分支输入，实现 **端到端定位**；#15 侧重 **少样本迁移**，提出了“**易部署**”的方案；#17 关注 **时间一致性**，在模型中显式加入潜在变量进行时序正则化。

### 2. 多模态/多任务视觉感知（2D‑3D 融合、实时分割、深度感知、跟踪）
| 论文 | 任务 | 方法核心 | 代表数据集 | 亮点 |
|------|------|----------|-----------|------|
| **#2 2DPASS** | LiDAR 点云语义分割（仅使用点云推理） | **Auxiliary multi‑modal fusion + Multi‑Scale Fusion‑to‑Single Knowledge Distillation (MSFSKD)**，在训练阶段利用图像提升点云特征，随后 **在线蒸馏** 到纯 3D 网络。 | SemanticKITTI、NuScenes | 在两大基准上获得 **单/多扫描** 最高成绩，且推理仅需点云。 |
| **#7 SFNet / SFNet‑Lite** | 实时语义分割（自动驾驶） | **Flow Alignment Module (FAM)** 学习 **Semantic Flow** 在不同分辨率特征图间对齐；推出 **Gated Dual Flow Alignment** 进一步直接对齐高低分辨率特征。 | Cityscapes、统一驾驶分割（UDS） | SFNet‑Lite 在 RTX‑3090 上 **60 FPS (ResNet‑18)** 达 **80.1 % mIoU**；在多域 UDS 上保持 **速度‑精度最佳**。 |
| **#10 Mix‑Teaching** | 单目 3D 目标检测（自动驾驶） | **伪标签 + 蒸馏混合**：将多帧高质量伪标签通过 **instance‑level patch‑mixing** 融入同一图像；引入 **不确定性过滤** 挑选可靠框。 | KITTI（10 % 标注 + 48 k 未标注） | 在 10 % 标注条件下提升 **+6.34 % AP@0.7**；全数据集 + 48 k 额外图像后 **AP@0.7=18.54 %**，位居 **KITTI 测试榜首**。 |
| **#16 Efficient Multi‑Task RGB‑D Scene Analysis (EMSANet)** | 同时完成语义+实例分割、姿态估计、场景分类 | 单网络 **共享编码器 + 多头解码器**，在 **NYUv2、SUNRGB‑D** 上扩展标注，首次提供 **全任务** 实时（移动端）实现。 | NYUv2、SUNRGB‑D | 实时运行，且多任务间出现 **正向互惠**（单任务性能不降）。 |
| **#19 Depth Perspective‑aware MOT (DP‑MOT)** | 多目标跟踪（实时） | **Subject‑Ordered Depth Estimation (SODE)** 对 2D 检测结果进行深度排序；基于 **Active pseudo‑3D Kalman filter** 与 **高阶关联**（一阶+二阶关系）实现遮挡处理。 | 标准 MOT Benchmark（MOT17、DanceTrack） | 在多项基准上实现 **SOTA**，且保持 **实时**（>30 FPS）。 |

**共性**：  
- **利用额外信号（图像、深度、时序）提升 3D/多任务感知**，但在 **推理阶段** 均实现 **单一模态**（仅点云、仅点云、仅点云、仅 RGB‑D、仅 2D）以满足实际部署需求。  
- **知识蒸馏 / 特征对齐** 成为跨模态学习的主要手段（2DPASS、SFNet、Mix‑Teaching）。

**差异**：  
- 2DPASS 侧重 **训练阶段** 的多模态蒸馏，目标是提升 **点云网络的表现**；SFNet 通过 **语义流** 实现 **高分辨率特征的高效传播**；Mix‑Teaching 进一步突破 **图像层面的伪标签混合**，解决单帧伪标签稀疏问题；EMSANet 将 **四任务统一** 于移动端；DP‑MOT 采用 **深度感知** 直接解决遮挡，不依赖外部深度摄像头。

### 3. Transformer 结构创新与自监督学习
| 论文 | 任务 | 方法要点 | 数据集 | 结果 |
|------|------|----------|--------|------|
| **#3 Self‑supervised Learning with Local Contrastive Loss** | 检测 & 语义分割（下游） | 在 **像素层面** 设计 **Local Contrastive (LC) loss**，保证不同视图下相同位置特征的一致性；可与任意 SSL 框架结合。 | COCO、PASCAL VOC、Cityscapes | 在 COCO 检测上提升 **+1.9 %**, VOC **+1.4 %**, Cityscapes 分割 **+0.6 %**。 |
| **#4 Horizontal and Vertical Attention** | 通用 Transformer（分类/检测等） | **Horizontal Attention** 重新加权多头注意力的输出；**Vertical Attention** 对通道间依赖进行自适应校准。模块极轻量，可插拔。 | 多任务（未给出具体） | 在多种监督任务上皆表现出 **更好泛化**，计算开销几乎不变。 |
| **#5 Self‑attention on Multi‑Shifted Windows** | 场景分割 | 基于 **Swin Transformer**，在 **多尺度窗口** 中进行自注意力；提出三种 **特征聚合** 方案用于解码。 | PASCAL VOC2012、COCO‑Stuff 10K、ADE20K、Cityscapes | 在四大分割基准上达到 **竞争性**（具体分数未列）。 |
| **#18 Depthformer** | 单目深度估计 | 将 **多尺度自注意力** 编码器与 **Transbins**（自适应深度区间）解码器结合；Transbins 用 Transformer 编码的全局感受野估计每帧深度区间中心。 | NYUV2、KITTI | RMSE 分别下降 **3.3 %**，刷新 **深度估计 SOTA**。 |

**共性**：所有工作均致力于 **提升 Transformer 的表达与效率**：  
- **局部 vs 全局**（#3 通过局部对比、#5 多窗口、#18 多尺度），  
- **通道/头的细粒度调节**（#4），  
- **自监督信号**（#3）提供 **标注稀缺情境** 的解决方案。  

**差异**：#3 侧重 **学习目标**（对比损失），可无缝叠加到其他 backbone；#4 是 **模块层面的改进**，可在任意 Transformer 中直接插入；#5 与 #18 则将 **Transformer 直接用于密集预测**，分别对应 **语义分割** 与 **深度估计** 两大不同任务。

### 4. 域适应 / 噪声鲁棒学习
| 论文 | 任务 | 方法核心 | 数据集 | 贡献 |
|------|------|----------|--------|------|
| **#8 Dual‑Correction Adaptation Network (DualCAN)** | 无监督域适应（标签噪声） | **双向知识转移**（源→目标 + 目标→源）；加入 **Noise Identification and Correction (NIC)** 模块，对两域的伪标签进行噪声辨识与校正。 | Office‑Home（Pw→Pr、Pr→Rw等极端噪声任务） | 在极端噪声设置下提升 **≈ 15 %**，首次系统化 **双向适配**。 |
| **#13 Adaptive Unknown Authentication by Classifier Paradox (UACP)** | 通用/开放集域适应 | 设计 **双预测器**：多类（MC）与一对全（OVA），若 OVA 验证失败即视为 **未知类**；不在特征空间对齐而是在 **输出空间** 强制共享决策边界。 | 多个通用域适应基准（未列明） | 在 ** open‑set 与 universal UDA** 场景中均取得 **SOTA**，实现 **自适应未知检测**。 |

**共性**：两篇均关注 **噪声/未知样本的错误传播**，通过 **额外校正模块** 或 **悖论预测** 防止错误伪标签破坏学习。  
**差异**：DualCAN 强调 **双向传输** 与 **噪声识别**，适用于 **标签噪声严重** 的跨域；UACP 则侧重 **未知类别辨别**，通过 **输出层一致性** 取代传统特征对齐。

### 5. 特殊任务的 Transformer 应用
| 论文 | 任务 | 方法亮点 | 数据集 / 评测 | 成果 |
|------|------|----------|---------------|------|
| **#6 CoMER** | 手写数学表达式识别 | 在 Transformer 解码器引入 **Coverage 信息**（Attention Refinement Module）并提出 **self‑coverage / cross‑coverage**，保留并强化过去对齐信息。 | CROHME 2014/2016/2019 | 在三个测试集上分别提升 **0.61 % / 2.09 % / 1.59 %**，ExpRate 达 **≈ 60 %**。 |
| **#12 DPText‑DETR** | 场景文本检测 | 使用 **Dynamic Point** 直接作位置查询，配合 **Enhanced Factorized Self‑Attention** 提供圆形先验；提出 **Inverse‑Text** 测试集检验标签形式对鲁棒性的影响。 | 多个场景文字基准 + Inverse‑Text | 训练效率更高，鲁棒性提升，取得 **SOTA**。 |
| **#20 Probabilistic Model of Interaction Dynamics** | 双人面对面交互（表情、动作） | 基于 **FLAME** 特征学习 **同步表达的概率模型**，可在已观测一方的动态条件下预测另一方的未来动作；验证了对婴儿‑父母交互的区分能力。 | 自建自然对话视频、Parent‑Infant 数据集 | 量化与质化指标均显示模型能捕捉 **交互同步性**。 |
| **#21 EPIC‑Kitchens Action Anticipation (1st Place)** | 视频动作预测 | 两大模块：**Anticipation Time Knowledge Distillation**（教师软标签引导学生学习时间信息）和 **Verb‑Noun Relation Module**（建模动
