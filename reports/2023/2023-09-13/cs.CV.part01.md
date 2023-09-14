# 2023-09-13 · cs.CV · Part 1/1

> 论文数：59 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑09‑13 计算机视觉（cs.CV）日度研究动态报告**  
*共收录 59 篇论文（第 1/1 部分）*  

---

## 1. 本日热点方向概览  

| 热点方向 | 关键关键词（保留英文原词） | 代表性论文（序号） |
|----------|----------------------------|-------------------|
| **文档/文稿图像增强** | shadow removal、threshold detector、cascaded fusion | ① |
| **医学全身/局部分割** | head anatomical reference models、ultrasound SAM、脑 MRI 统一诊断、皮肤病基准清洗、胃肠道息肉分割 | ②、②3、②4、②6、③9 |
| **合成/大规模合成数据** | synthetic dataset、Spatial‑Temporal Understanding of Prepositions (STUPD)、Multiplane Images (MPI)、GAN+纹理合成、event‑based vision、NeRF、Diffusion‑replication mitigation | ③、⑥、⑬、⑭、⑱、⑲、⑤1 |
| **跨模态/视觉‑语言** | vision‑language slice discovery、audio‑visual segmentation、text‑to‑image diffusion、prompt‑based VLM 调优、audio‑visual source localization | ⑤、⑩、⑬、⑮、⑧0 |
| **光流 / 运动估计** | optical flow、self‑supervised tactile flow、time‑warping、delayed streaming perception、dynamic NeRF、video deblurring | ⑦、⑧、⑨、⑫、⑱、④0 |
| **Transformer/MLP 进化** | Dynamic Spectrum Mixer、SimPool、Hydra LoRA、SE(3) equivariance、parameter‑efficient fine‑tuning | ⑧、⑭、⑮、⑲、⑳ |
| **三维重建 & 新视图合成** | dynamic NeRF、Neural implicit、NePhi、3D avatar compositional、Indoor reconstruction | ⑱、⑲、⑤6、⑤9 |
| **自动驾驶感知鲁棒性** | delayed perception、LiDAR‑Camera fusion、road damage severity control、traffic‑sign damage detection、极端天气 joint training | ⑫、④2、④4、④5、④6 |
| **少标注 / 无监督学习** | unsupervised AVS、self‑supervised flow、contrastive rPPG、weakly‑supervised JPEG、Zero‑Shot GZSL、semi‑automatic SAM adaption | ⑩、⑪、⑬1、⑭1、⑭2、⑤3 |
| **安全、隐私与鲁棒** | adversarial patch defense、diff‑JPEG、replication mitigation、feature disentanglement、adversarial robustness、drawing‑aware pooling | ④5、⑦7、⑳1、⑲7、⑭0、⑭1 |
| **数据集与基准** | 新数据集（VEATIC、STUPD、SHARM、CCTSDB‑AUG、Argoverse‑HD 等） | ③、⑬、②、④6、⑫ |

> **整体趋势**：① *合成+真实混合* 的训练数据生成（MPI‑Flow、STUPD、GAN + 纹理、Event‑camera 模拟）继续主导，以缩小现实‑合成域差距；② *跨模态基础模型*（CLIP、SAM、Foundation Models）正被用于 **无标注/少标注** 场景（CMSF、TAP、AutoSAMUS、Contrast‑Phys+）；③ *频域/频谱自适应*（DSM、DEFormer、FAIR）成为提升高频细节捕获的关键手段；④ *参数高效微调*（Hydra、LoRA、Prompt‑based）和 *自监督预训练*（SimPool、Contrast‑Phys+）在资源受限环境中表现突出；⑤ 随着 **安全/隐私** 关注升温，Diff‑JPEG、复制抑制、对抗防御等方向出现大量新方法。

---

## 2. 代表性工作（按研究主题归类）  

> 为便于阅读，下面每篇论文均列出 **核心贡献 / 方法特点 / 实验对象 / 公开资源**（若有）。

### 2.1 文档影像增强  
| # | 题目 | 核心贡献 |
|---|------|----------|
| ① | **ShaDocFormer: A Shadow‑Attentive Threshold Detector With Cascaded Fusion Refiner for Document Shadow Removal** | - 将传统阈值分割与 Transformer 注意力结合的 **Shadow‑attentive Threshold Detector (STD)**；<br>- **Cascaded Fusion Refiner (CFR)** 实现 coarse‑to‑fine 影子与光照恢复；<br>- 在公开文档阴影数据集上定量/定性突破 SOTA。 |

### 2.2 医学全身/局部分割与诊断  
| # | 题目 | 贡献/数据 |
|---|------|-----------|
| ② | **SHARM: Segmented Head Anatomical Reference Models** | - 公开 196 例全头 15 类组织分割模型（基于 IXI MRI、ForkNet+），提供统计一致性验证；<br>- 为电磁剂量、脑刺激、EEG 等多模态研究提供基准。 |
| ③ | **Beyond Adapting SAM: Towards End‑to‑End Ultrasound Image Segmentation via Auto Prompting** | - SAMUS 在 SAM 基础上加入 **CNN 并行分支 + Feature/Position Adapter**，适配超声域；<br>- **AutoSAMUS** 用自动提示生成器 (APG) 替代人工提示，实现全自动分割；<br>- 30k 超声图像、69k 掩码数据集验证，显著优于 SOTA。 |
| ④ | **UniBrain: Universal Brain MRI Diagnosis with Hierarchical Knowledge‑enhanced Pre‑training** | - 采用 24,770 对影像‑报告对进行 **层次化对齐**（报告粒度从词到句），提升多任务诊断；<br>- 在三大真实临床数据集＋BraTS2019 上超越所有 SOTA，接近放射科专家水平。 |
| ⑤ | **Bayesian uncertainty‑weighted loss for improved generalisability on polyp segmentation task** | - 将 **Bayesian 预测不确定性** 融入损失，以强化对少数中心/低质量样本的关注；<br>- 在多中心 PolypGen 数据集上保持 SOTA 同时显著提升跨中心泛化。 |
| ⑥ | **Towards Reliable Dermatology Evaluation Benchmarks** | - 提出 **多轮皮肤图像基准清洗协议**（算法＋专家复核），剔除冗余/错误标签；<br>- 公布清洗后 6 套 ISIC/其他公开数据集文件列表，提高后续评估可信度。 |
| ⑦ | **Deep Nonparametric Convexified Filtering for Computational Photography, Image Synthesis and Adversarial Defense** | - 设计 **非参数深层网络**（DNCF），逼近真实图像形成方程；<br>- 参数无关训练数据，实现 **10× 速度** 相比 Deep Image Prior；<br>- 在对抗攻击防御实验中实现实时鲁棒。 |

### 2.3 合成数据与跨域学习  
| # | 题目 | 亮点 |
|---|------|------|
| ③ | **STUPD: A Synthetic Dataset for Spatial and Temporal Relation Reasoning** | - 150K 视频/图像，30 种空间前置词、10 种时间关系；<br>- Unity3D 合成，提供 3D 坐标、对象描述；<br>- 在 ImageNet‑VidVRD、Spatial Senses 上预训练后显著提升。 |
| ⑥ | **MPI‑Flow: Learning Realistic Optical Flow with Multiplane Images** | - 通过 **Multiplane Image (MPI)** 从单视图生成新视图＋光流；<br>- 引入 **独立对象运动模块** 与 **深度感知填充** 解决仅相机运动的局限；<br>- 在真实光流基准（Sintel、KITTI）上实现 SOTA（监督/无监督均佳）。 |
| ⑭ | **Integrating GAN and Texture Synthesis for Enhanced Road Damage Detection** | - GAN 生成多形状损伤；<br>- **纹理合成** 调节损伤 **severity**，通过 Poisson blending 融入原图；<br>- 自动化样本选择（结构相似性），提升 mAP +4.1%、F1 +4.5%。 |
| ⑮ | **MFL‑YOLO: An Object Detection Model for Damaged Traffic Signs** | - 基于 YOLOv5s，加入 **跨层 Mutual Feature Levels Loss** 与轻量化 **GSConv / VoVGSCSP**，不增 FLOPs；<br>- 在 CCTSDB2021、TT100K 上 F1 +5.1% / mAP +4.3%。 |
| ⑱ | **Dynamic NeRFs for Soccer Scenes** | - 构建 **synthetic 动态足球数据集**，评估 **Dynamic NeRF** 在大尺度、快速运动场景的潜力；<br>- 代码/数据公开，为体育广播新视角合成提供基准。 |
| ⑳ | **TAP: Targeted Prompting for Task Adaptive Generation of Textual Training Instances for Visual Classification** | - 从 LLM 生成 **任务‑特化文本**（考虑 domain、细粒度），配合 CLIP 进行 **zero‑shot** 与 **few‑shot** 微调；<br>- 与 SOTA 文本‑only 方法相比，分类精度提升 3–8%。 |
| ②2 | **Text‑Guided Generation and Editing of Compositional 3D Avatars** (TECA) | - **分层表示**：头/面/上半身 用 Mesh，发型/服饰 用 NeRF；<br>- 支持 **文本驱动编辑** 与跨 Avatar 组件迁移；<br>- 在用户主观评估与几何/纹理度量上优于纯 Mesh 或纯 NeRF 基线。 |

### 2.4 跨模态 / 音视 / 视觉‑语言  
| # | 题目 | 方法要点 |
|---|------|----------|
| ⑤ | **VLSlice: Interactive Vision‑and‑Language Slice Discovery** | - 交互式系统，让用户在 **无标注图像集** 中通过 **representation‑level clustering** 自动发现视觉‑语言子群（slice）；<br>- 用户实验 (n=22) 表明快速生成高一致性子集。 |
| ⑩ | **Leveraging Foundation models for Unsupervised Audio‑Visual Segmentation** | - **Cross‑Modality Semantic Filtering (CMSF)**，利用检测模型、Open‑World Segmentation (SAM)、多模态对齐模型，无需音‑图配对标注；<br>- 两种 **training‑free** 变体：AT‑GDINO‑SAM、OWOD‑BIND；在 AVS‑Bench 上接近监督上限。 |
| ⑬ | **VEATIC: Video‑based Emotion and Affect Tracking in Context Dataset** | - 124 条电影/纪录片片段，提供 **每帧连续 valence‑arousal** 标注；<br>- 提出 **context‑aware affect inference** 任务，基准模型表明与单‑帧面部表情任务相比显著提升泛化。 |
| ⑰ | **Prompting Segmentation with Sound Is Generalizable Audio‑Visual Source Localizer** | - **Encoder‑Prompt‑Decoder** 结构，构造 **Semantic‑aware Audio Prompt (SAP)** 与 **Correlation Adapter (ColA)**，极少微调即可在 **zero‑shot / few‑shot** 场景定位发声物体；<br>- 在未见类别与跨数据集上均优于传统 encoder‑fusion 方法。 |
| ⑳ | **Contrast‑Phys+: Unsupervised and Weakly‑supervised Video‑based Remote Physiological Measurement via Spatiotemporal Contrast** | - 3D‑CNN 产生多路 rPPG 信号，**对比学习** 将同视频信号聚类、不同视频信号分离；<br>- 支持 **无标签**、**部分对齐标签** 情形，超越全监督基准。 |

### 2.5 光流、时间扭曲、延迟感知  
| # | 题目 | 核心创新 |
|---|------|----------|
| ⑦ | **Deep Attentive Time Warping** | - **双向注意力**（bipartite attention）显式预测两序列的对应关系，替代不可学习的 DTW；<br>- 通过 **metric‑learning** 端到端训练，提升在线签名验证等任务。 |
| ⑧ | **Dynamic Spectrum Mixer for Visual Recognition** | - 在 **DCT** 频域中进行 token
