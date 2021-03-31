# 2021-03-30 · cs.CV · Part 1/1

> 论文数：99 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑03‑30 cs.CV 当日研究动态报告  

> 本报告严格依据 99 篇论文的标题与摘要撰写，未经任何推断或捏造。所有模型、数据集、方法名称均保留原英文，未作中文翻译。为帮助非专业读者理解，报告在每个热点方向下都提供了背景简介、核心贡献、实验对象以及可能的行业/科研意义。  

---

## 目录

1. 【热点方向总览】  
2. 医学影像与手术辅助  
3. 视频理解与时空推理  
4. 少样本 / 零样本学习  
5. 3D 感知与点云 / 雷达  
6. 图像合成、编辑与跨模态生成  
7. 领域适应、泛化与自监督预训练  
8. 鲁棒性、对抗防御与噪声抑制  
9. Vision Transformer、网络结构搜索与轻量化  
10. 其它值得关注的创新趋势  
11. 参考文献（论文编号）

---

## 1️⃣ 【热点方向总览】

| 大类 | 涉及论文（编号） | 关键技术关键词 |
|------|-------------------|----------------|
| 医学影像 & 手术 | 1,5,48,70,72 | 实时实例分割、跨模态自监督、手术工作流识别、域间扫描差异、端到端重建 |
| 视频时空推理 | 2,6,26,59,71,81 | 组合时空推理、增强 Transformer+GCN、显式子空间、对比学习、未见视角识别、宽视角自监督 |
| 少样本/零样本 | 3,21,31,33,36,39,46,52,73,76,99等 | 特征嵌入改进、元学习、元测试时自适应、极端帧插值、少量样本姿态迁移、深度回归、单目 3D 重建、稀疏 ICLK、Gaussian Process、稀疏检测预训练 |
| 3D 检测 & 点云 | 10,11,15,34,65,68,71,84 | 多帧注意、法线估计、轮胎‑车辆关系、雷达多视图分割、深度条件消息传播、自动数据增强、视角不变卷积、可微深度传感 |
| 图像合成 & 生成 | 4,23,35,57,69,78,88 | Photo‑Sketch CycleGAN、层次内容‑风格解耦、统计特征判别、图卷积姿态估计、Mesh 对齐反馈、检索‑生成融合、无监督面部语义 |
| 领域适应 & 泛化 | 9,14,29,30,41,55,66,75,89 | 逐步域扩展、动态多轨跟踪、街景再构、微分绘图、轨迹预测、源自由语义分割、手语定位、弹性 Lottery Ticket、季节对比预训练 |
| 鲁棒性 & 噪声 | 8,24,38,40,42,44,58,62,73,77,85,97 | 噪声抵抗度量学习、类感知对抗训练、频率偏置模型、分割不确定性、定位+分割管线、跨域计数自监督、因果 HMM、堆叠场景、6DoF ICLK、动态概念学习、相似伪标签 |
| Transformer & 结构搜索 | 45,51,54,57,65,70,94,96,99等 | 空间维度池化、弹性网络适配、分布对齐、图形姿态网络、深度条件消息传播、尺度不变检测、稀疏辅助网络、动态遮挡深度、稀疏检测预训练 |

> **总体趋势**：  
> - **跨模态自监督** 正在从医学影像、遥感、视频转向文本‑图像、点云‑语言等更丰富的组合。  
> - **实时性与轻量化**（如 YOLACT++ 实例分割、视觉 Transformer 池化、弹性 Lottery Ticket）在工业级部署（手术、自动驾驶、移动端）中成为主流需求。  
> - **鲁棒性**（噪声标签、对抗攻击、图像腐蚀）与 **通用化**（未见视角、跨域） 仍是主流挑战，近几篇工作通过对抗训练、频率专家模型或显式子空间，显著提升模型在“未知”环境下的可靠性。  
> - **少样本学习** 已从单纯的度量/原型方法，转向利用 **密集分类/注意力池化**、**图匹配**、**高阶几何约束** 的更解释性方案。  

下面分块展开，逐篇概述。

---

## 2️⃣ 医学影像与手术辅助  

| 编号 | 论文标题 | 任务/应用 | 核心方法 | 实验/数据集 | 主要贡献 |
|------|-----------|-----------|----------|--------------|-----------|
| 1 | **Assessing YOLACT++ for real‑time and robust instance segmentation of medical instruments in endoscopic procedures** | 实时内镜手术器械实例分割 | 在 **YOLACT++** 上加入 **Attention** 机制 | ROBUST‑MIS 挑战赛数据（MI_DSC、MI_NSD） | 在保持 37 fps 实时性的同时，取得 0.313/0.338 的鲁棒分数，接近 2019 赛冠军。 |
| 5 | **Self‑supervised Image‑text Pre‑training With Mixed Data In Chest X‑rays** | 胸片图像‑报告联合预训练 | Transformer‑based 双路 (Masked Language Modeling + Multi‑scale Masked Vision Modeling)；支持 **paired/单独** 图文数据 | MIMIC‑CXR / NIH14‑CXR / OpenI‑CXR；三个下游任务（分类、检索、图像重建） | 在混合（配对+非配对）数据上成功预训练，显著提升 3 项任务的性能。 |
| 48 | **Temporal Memory Relation Network for Workflow Recognition from Surgical Video** | 手术工作流自动识别 | 长时记忆库 + 时间变分层卷积 + 非局部记忆操作 | M2CAI Challenge & Cholec80 数据集 | 通过记忆长程跨尺度信息，在手术工作流标签上提升至 78.9% Jaccard（较前沿提升约 12%）。 |
| 70 | **Quantifying the Scanner‑Induced Domain Gap in Mitosis Detection** | 病理切片有丝分裂检测 | 对比单一扫描仪训练 vs 多扫描仪训练 | MICCAI‑MIDOG 2021 四台扫描仪 | 发现扫描仪差异导致 F1 从 0.683 降至 0.325，强调硬件引入的域偏移需被显式建模。 |
| 72 | **Endo‑Depth‑and‑Motion: Reconstruction and Tracking in Endoscopic Videos using Depth Networks and Photometric Constraints** | 单目内镜场景重建 + 相机位姿跟踪 | 利用自监督深度网络生成伪‑RGBD，光度残差优化 Pose，体素融合 | Hamlyn 数据集 | 在无纹理、柔性变形的内镜视频中实现高质量 6‑DoF 位姿和稠密重建。 |

**趋势解读**  
- **实时需求**（YOLACT++）与 **跨模态弱监督**（图文混合预训练）正并行发展，说明临床部署必须兼顾 **速度** 与 **标注成本**。  
- 手术工作流识别通过 **记忆池** 引入长时信息，突破了仅靠短帧特征的瓶颈。  
- **硬件域差异**（扫描仪）被系统量化，提示未来需要 **扫描仪无关的特征学习** 或 **域适应** 方法。  

---

## 3️⃣ 视频理解与时空推理  

| 编号 | 论文标题 | 任务 | 创新点 | 数据/评测 | 亮点 |
|------|-----------|------|--------|-----------|------|
| 2 | **AGQA: A Benchmark for Compositional Spatio‑Temporal Reasoning** | 视频问答（spatio‑temporal 组合推理） | 192M QA 对，提供 **平衡子集**（3.9M）以削弱偏见 | 9.6K 视频 | 人类标注正确率 86%，最佳模型仅 48% 准确率，展示了现有模型的严重欠缺。 |
| 6 | **Augmented Transformer with Adaptive Graph for Temporal Action Proposal Generation** | 动作提案生成（TAPG） | **增强 Transformer**（snippet actionness loss + 前块）+ **自适应 GCN** 捕获局部时间信息 | THUMOS14 / ActivityNet1.3 | 在两数据集上超过所有 SOTA，证明长、短时上下文协同重要。 |
| 26 | **Weakly Supervised Temporal Action Localization Through Learning Explicit Subspaces for Action and Context** | WS‑TAL（仅视频标签） | 学习 **动作子空间 / 背景子空间**，并通过 **Snippet‑Group** 方式强化；加入 **无监督** 时间学习任务 | THUMOS14 / ActivityNet v1.2 / v1.3 | 对抗 “动作‑上下文混淆”，实现新 SOTA。 |
| 59 | **CoLA: Weakly‑Supervised Temporal Action Localization with Snippet Contrastive Learning** | WS‑TAL | **Snippet Contrast (SniCo) Loss** 通过对比学习提升硬片段表征；**Hard Snippet Mining** 自动找出难样本 | THUMOS14 / ActivityNet v1.2 | 在两个基准上达到 SOTA，验证了对比学习在时序定位的有效性。 |
| 71 | **Recognizing Actions in Videos from Unseen Viewpoints** | 未见视角动作识别 | 3D 表示 + **几何卷积层** 学习视角不变特征；提供 **未见视角数据集** | 自建数据集 | 直接对比视角不变卷积 vs 传统 3D CNN，展示了显著提升。 |
| 81 | **Broaden Your Views for Self‑Supervised Video Learning** (BraVe) | 视频自监督表示学习 | **窄视角 vs 广视角** 双视图设计；不同 backbone 可处理 **光流、音频** 等模态 | UCF101 / HMDB51 / Kinetics / ESC‑50 / AudioSet | 在多模态、跨视图任务上刷新 SOTA，凸显时间维度在自监督中的关键性。 |

**趋势解读**  
- **组合时空推理**（AGQA）已提出大规模、低偏差的评估基准，推动模型从单纯动作分类向 **因果‑组合推理** 转型。  
- **图结构增强的 Transformer**（ATAG）表明仅靠自注意力捕获长程信息仍不足，需要 **显式局部图卷积** 来建模噪声片段。  
- **弱监督** 通过 **子空间分离**（动作/上下文）或 **对比学习**（CoLA）实现对细粒度时间边界的更精细定位。  

---

## 4️⃣ 少样本 / 零样本学习  

### 4.1 Few‑Shot 分类 & 视觉嵌入  

| 编号 | 论文标题 | 方法概述 | 关键技术 | 实验结果 |
|------|-----------|----------|----------|----------|
| 3 | **Revisiting Local Descriptor for Improved Few‑Shot Classification (DCAP)** | 通过 **Dense Classification** + **Attentive Pooling** 改进特征嵌入；在基类上进行密集分类，再元学习少样本任务 | Attentive pooling 重新加权局部描述子 | 在两个 few‑shot 基准上超越多数 SOTA，且更易解释。 |
| 21 | **Self‑Guided and Cross‑Guided Learning for Few‑Shot Segmentation** | **自导向** (先预测支撑图像，分别编码已覆盖/未覆盖前景) 与 **交叉导向** (多样本投票) | 基于 Masked GAP 与辅助向量 | 在 PASCAL‑5i、COCO‑20i 上创造新 SOTA。 |
| 31 | **MT3: Meta Test‑Time Training for Self‑Supervised Test‑Time Adaptation** | 在 **Meta‑Learning + Self‑Supervision** 框架下，测试时只用单张无标签图像即可微调模型 | 通过自监督 loss（如旋转、颜色）进行快速适应 | 在 CIFAR‑10‑Corrupted 上明显提升。 |
| 33 | **XVFI: eXtreme Video Frame Interpolation** (极端 VFI) | 递归多尺度结构 + 双向光流学习 + **Complementary Flow Reversal** | 处理 4K‑1000fps 极端运动 | 在自建 X4K1000FPS 数据集上捕获大位移，显著优于现有方法。 |
| 36 | **Head2HeadFS: Video‑based Head Reenactment with Few‑shot Learning** | 使用 **3D 面部形状** 条件生成目标头部姿态/表情；**少量样本微调** 个人化生成器 | 基于 Video‑to‑Video 网络 + 只用少量帧快速适配 | 在多人物数据集上实现高质量头部换脸。 |
| 63 | **Bilevel Online Adaptation for Out‑of‑Domain Human Mesh Reconstruction** | 在线双层优化，使 **SMPL** 模型在流媒体中自适应新域（相机、骨长、遮挡） | 通过 **Temporal Constraints** 与 **Weight Probe / Update** 双阶段优化 | 在两大人体网格基准上获得 SOTA。 |
| 69 | **PyMAF: 3D Human Pose and Shape Regression with Pyramidal Mesh Alignment Feedback Loop** | 通过 **金字塔特征** + **Mesh‑Image 对齐反馈** 纠正参数误差 | 额外像素级监督提升对齐 | 在 Human3.6M、3DPW、COCO 等上提升显著。 |
| 74 | **Visual Room Rearrangement** (RoomR) | 交互式 Embodied AI 场景重排任务；提供 **6k** 场景与 **72** 物体 | 基于探索‑记忆‑恢复三阶段管线 | 现有 SOTA 在该任务上表现仍远不足，表明任务难度极大。 |
| 99 | **Dense Relation Distillation with Context‑aware Aggregation for Few‑Shot Object Detection** | **Dense Relation Distillation**：将支持特征与查询特征全局匹配；**Context‑aware Aggregation** 处理多尺度 | 基于 meta‑learning 框架 | 在 PASCAL‑VOC 与 MS‑COCO Few‑Shot 检测上设新纪录。 |

### 4.2 Generalized Zero‑Shot & 长尾  

| 编号 | 论文标题 | 方法 | 数据集 | 贡献 |
|------|-----------|------|--------|------|
| 27 | **Contrastive Embedding for Generalized Zero‑Shot Learning (CE‑GZSL)** | 将 **生成模型** 与 **对比嵌入** 融合，利用类级 & 实例级监督 | 5 大 GZSL 基准 | 在 3 项上显著领先 SOTA。 |
| 54 | **Distribution
