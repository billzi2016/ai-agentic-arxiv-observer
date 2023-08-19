# 2023-08-18 · cs.CV · Part 1/1

> 论文数：85 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑08‑18 cs.CV 日度研究动态报告**  
（共 85 篇论文，全文依据摘要撰写，未出现的信息均未推断）

---

## Ⅰ 热点主题概览

| 序号 | 主题 | 关键技术/模型 | 主要应用场景 | 代表性论文（标题） |
|------|------|--------------|--------------|-------------------|
| 1 | **语义分割 & 语义理解** | CNN / RNN / GAN / Transformer；自适应池化、跨模态融合、稀疏/稠密注意力 | 遥感影像、全景球面图、医学影像、海上障碍检测 | ① *A review of technical factors…* ； 33 *Single Frame Semantic Segmentation Using Multi‑Modal Spherical Images* ； 29 *Multi‑scale Target‑Aware Framework for Constrained Image Splicing Detection and Localization* |
| 2 | **度量学习 / 特征聚合** | 可学习的 Generalized Sum Pooling（GSP） | 图片检索、相似度学习 | 2 *Generalized Sum Pooling for Metric Learning* |
| 3 | **低分辨率人脸/小样本识别** | 分类一致性蒸馏、样本级加权、AdaBoost‑式多模型融合 | TinyFace、SCFace、CFP‑FP、IJB‑系列 | 3 *CCFace* ； 4 *Deep Boosting Multi‑Modal Ensemble Face Recognition with Sample‑Level Weighting* |
| 4 | **目标检测的稀疏/轻量化趋势** | Adaptive Sparse Anchor Generator (ASAG)、SparseBEV、Sparse 3D 检测、单帧稀疏检测、基于稀疏查询的 3D 检测 | 交通场景、BEV 3D 检测、航拍、嵌入式系统 | 6 *ASAG* ； 7 *SparseBEV* ； 50 *Small Object Detection via Coarse‑to‑fine Proposal Generation and Imitation Learning* |
| 5 | **点云视频的自监督学习** | 隐式点‑tube 掩码+结构预测、语义聚类、时间基数差预测 | 动作识别、手势、点云视频压缩 | 8 *Masked Spatio‑Temporal Structure Prediction* ； 9 *Point Contrastive Prediction with Semantic Clustering* |
| 6 | **时序动作检测与进度建模** | Action Progression Network（APN）对 101 阶段化进度进行学习 | THUMOS14、DFMAD70 长时动作检测 | 10 *Progression‑Guided Temporal Action Detection* |
| 7 | **文本‑to‑3D 与材质生成** | 潜在 BRDF 自动编码器、材质网络 | 3D 内容创作、重光照、材质编辑 | 11 *MATLABER* |
| 8 | **低光图像增强（无监督）** | Diffusion‑guided 降解校准（DDC）、细粒度目标域蒸馏（FTD） | 夜间摄影、野外场景 | 12 *DiffLLE* |
| 9 | **半监督/少标注分割** | 多样共训、输入/网络/增强多样性、分类相似性、跨模态自校准 | Pascal、Cityscapes、医学（CBCT） | 13 *Diverse Cotraining Makes Strong Semi‑Supervised Segmentor* ； 15 *Self‑Calibrated Cross Attention Network for Few‑Shot Segmentation* ； 17 *Inferior Alveolar Nerve Segmentation in CBCT…* |
| 10 | **伪造检测与安全** | 指纹纹线流、FFT 频谱、生成伪造特征、软对比学习 + 聚类 | GAN 生成指纹、通用图像篡改 | 14 *RFDforFin* ； 22 *FOCAL* |
| 11 | **跨模态生成 & 音频合成** | CLIP → CLAP 映射、AudioLDM、V2A‑Mapper、StableVideo、Diff2Lip | 视觉‑音频生成、视频编辑、唇形同步 | 18 *V2A‑Mapper* ； 56 *StableVideo* ； 75 *Diff2Lip* |
| 12 | **Continual / Incremental Learning** | 原型增强‑向量量化（NAPA‑VQ）、Mask & Visual Prompt Tuning、LayerNorm‑Tuning | CIFAR‑100、ImageNet‑Subset、JPG‑in‑the‑wild | 16 *NAPA‑VQ* ； 19 *Online Class Incremental Learning…* ； 59 *On the Effectiveness of LayerNorm Tuning…* |
| 13 | **Vision‑Language 预训练 & 关系推理** | RLIPv2（异构语言‑图像融合）、VETO + MEET、MEDIC、VL‑PET、DiffDis | 人‑物交互、场景图生成、开放域检索 | 28 *RLIPv2* ； 43 *Vision Relation Transformer* ； 38 *Generalizable Decision Boundaries* |
| 14 | **大模型评估/效率基准** | Vision Transformer 效率对标（ViT、Hybrid‑CNN、Pareto 前沿） | 图像分类、资源受限部署 | 34 *Which Transformer to Favor* |
| 15 | **其他新颖方向**（摘要已列出） | 如 3D 重建(O²‑Recon)、神经辐射场注册(DReg‑NeRF)、自动化制造（Buoy detection、Digital Twins）、医学/显微镜分割、纹理/服装层次生成等 | 详见后文章节 |

> **总体趋势**：  
> 1️⃣ **稀疏 / 轻量化检测** 正在快速替代传统密集 BEV/卷积管线，尤其在实时自动驾驶与嵌入式场景。  
> 2️⃣ **跨模态（视觉‑语言‑音频）** 成为生成与理解的热点，CLIP／CLAP 与 diffusion 的组合表现出强大的零‑shot 与编辑能力。  
> 3️⃣ **自监督点云视频** 通过结构预测与语义聚类，提高在缺乏标注的大规模 3D 动态数据上的表现。  
> 4️⃣ **持续学习与增量学习** 通过原型增强、掩码+Prompt、层归一化等轻量改动，在不保存旧样本的情况下显著降低灾难性遗忘。  
> 5️⃣ **低光/低分辨率/小样本** 场景继续涌现专用蒸馏、迁移学习与自适应增强方案，提升在极端条件下的鲁棒性。

---

## Ⅱ 细分方向深度分析 & 代表性工作

### 1️⃣ 语义分割 & 多模态融合
| 论文编号 | 方法核心 | 任务/数据 | 创新点 |
|---|---|---|---|
| **1** | 综合回顾 CNN、RNN、GAN、Transformer 在遥感语义分割中的设计模式；提供预处理（归一化、切块、数据不平衡、增广、迁移学习、域适应）完整指南 | Earth Observation 图像的像素级分类 | 首次系统化列举技术要点，为遥感分割提供“全栈”参考 |
| **33** | Transformer‑based 跨模态融合（RGB、HHA、Depth、NIR 等）+ 扭曲感知模块处理 equirectangular 全景畸变；多模态交互后进行特征融合 | 室内 360° 全景图的单帧语义分割（Stanford2D3DS、Structured3D、Matterport3D） | 首次在全景球面图上实现四模态（RGB‑HHA‑Depth‑N）跨模态融合，显著提升 mIoU |
| **29** | 多尺度目标感知注意力将特征抽取与相似度匹配统一管线；目标感知 attention 共享跨尺度 token；处理尺度变换 | 两张图像间的受约束拼接（CISDL） | 通过统一特征‑匹配 pipeline，首次在跨尺度变形下保持鲁棒性 |
| **13** | 系统化提升 co‑training 多样性：输入域、增强策略、网络结构；理论上证明模型间预测相似度会降低泛化能力 | Pascal、Cityscapes 少标注分割 | 在仅 92–366 张标注图片的极低标注比例下，mIoU 均提升 ≥5% |
| **15** | Self‑Calibrated Cross Attention (SCCA)：查询‑patch 与支持‑patch 对齐；使用 scaled‑cosine 相似度；解决前景‑背景特征混淆 | PASCAL‑5ⁱ、COCO‑20ⁱ 少样本分割 | 在 5‑shot COCO‑20ⁱ 中 mIoU 提升 5.6%（显著） |
| **17** | 基于 IAN 连通性的选择性再训练（SSL‑IAn）；将稀疏/局部标签转化为半监督任务 | CBCT 中下牙槽神经分割（ToothFairy2023） | 在 Challenge 评测中 DSC=0.7956、HD95=4.49，夺冠 |

> **趋势**：从单模态 CNN 向多模态、跨尺度、跨域统一学习迁移；少标注、弱监督技术与自监督结构预测相辅相成。

### 2️⃣ 度量学习与特征聚合
| 编号 | 方法概述 | 关键贡献 |
|---|---|---|
| **2** | 将 GAP 视为对所有语义实体的凸组合，提出可学习的 **Generalized Sum Pooling (GSP)**，通过 entropy‑smoothed optimal transport 学习实体子集与权重；提供零样本 loss 促进学习 | 在 四 大度量学习基准上全面超越 GAP，代码公开（GSP‑DML） |

### 3️⃣ 低分辨率 / 小样本人脸识别
| 编号 | 方法要点 | 实验与提升 |
|---|---|---|
| **3** (CCFace) | 分类一致性蒸馏将高分辨率分类器迁移至 low‑res 网络；自适应角度惩罚 loss 抑制 over‑fit；采用非对称跨分辨率学习防止低分辨率特征聚类 | TinyFace 上提升 3%（相对），高分辨率基准保持不变 |
| **4** | 受 AdaBoost 启发的多模型 boosting；样本级权重直接注入 FR loss；理论上分析 sample mining 对 margin/scale 的影响 | 在 CFP‑FP、LFW、CPLFW、CALFW、AgeDB、TinyFace、IJB‑B/C 上均超越 SOTA |

### 4️⃣ 目标检测的稀疏化与轻量化
| 编号 | 方法核心 | 亮点 |
|---|---|---|
| **6** (ASAG) | 动态稀疏 anchor 生成器在 patch 级选取特征图与位置，配合 Query Weighting 稳定训练；显著缓解稠密‑稀疏特征冲突 | 单层解码器性能接近 6‑层稠密基线，保持高帧率 |
| **7** (SparseBEV) | 三大适配器：Scale‑adaptive self‑attention、Adaptive spatio‑temporal sampling、Adaptive mixing；完全稀疏的 BEV 检测框架 | nuScenes test NDS=67.5（SOTA），推理 23.5 FPS |
| **50** (CFINet) | 采用 Coarse‑to‑fine RPN (CRPN) + Feature Imitation 学习小目标特征；引入对比学习驱动的 imitation loss | 在 SODA‑D/A 小目标检测基准实现 SOTA |
| **53** (DEQDet) | 深度平衡（Deep Equilibrium）解码器把无限步 query refinement 视为隐式层；结合 Refinement‑aware Perturbation 稳定训练 | COCO 上 mAP=49.5，显存占用显著下降 |
| **57** (Gaze) | 细致实验显示 ResNet stride、分辨率、双眼/多区结构对外观式注视估计的决定性作用；在 ETH‑XGaze (3.64°)、MPIIFaceGaze (4.50°)、Gaze360 (9.13°) 上刷新 SOTA | 证明“架构调参”在特定任务中的强大效应 |

### 5️⃣ 点云视频自监督学习
| 编号 | 任务 | 方法 |
|---|---|---|
| **8** | **Masked Spatio‑Temporal Structure Prediction (MaST‑Pre)**：随机遮盖 point‑tube → 重建；额外 **Temporal Cardinality Difference** 预测变化点数 | 在 MSRAction‑3D、NTU‑RGBD、NvGesture、SHREC′17 上超越监督基线 |
| **9** | **Point Contrastive Prediction with Semantic Clustering**：点级对比学习 + 语义聚类（superpoint 对齐）+ 负样本筛选 + 正样本补充 | 在多任务（分类、检索）上超越监督模型，展示强迁移性 |
| **31** | **Overlap Bias Matching (OBMNet)**：引入 Overlap Sampling 与 Bias Prediction 模块；与 Neighbor Map Matching 融合 | 在低重叠点云注册任务上显著领先 SOTA |

### 6️⃣ 时序动作检测与进度建模
| 编号 | 核心思路 | 成果 |
|---|---|---|
| **10** | **Action Progression Network (APN)** 将完整动作拆成 101 个进度阶段（0%~100%），网络直接预测进度序列；仅使用动作帧训练，可迁移到无动作背景的视频 | THUMOS14 mAP@0.5=58.3%，DFMAD70 达 98.9%（长时动作检测极限） |

### 7️⃣ 文本‑to‑3D 与材质生成
| 编号 | 方法 | 关键技术 |
|---|---|---|
| **11** (MATLABER) | **Latent BRDF Auto‑Encoder**：在大规模真实 BRDF 数据上训练，使潜在空间平滑；使用 **Material Network** 预测 latent BRDF embedding 而非显式参数；可直接用于重光照、材质编辑 | 在文本‑to‑3D 场景中材质真实度显著提升，代码即将开源 |
| **69** (Guide3D) | 零‑shot文本+图像引导 3D 头像生成：先用扩散模型生成稀疏视角图像，再优化 **Differentiable Marching Tetrahedral Grid**；创新 **Similarity‑aware Feature Fusion** 与两种新型训练目标取代 SDS | 在几何、纹理两方面均领先现有 3D 生成基准 |

### 8️⃣ 低光/暗视频增强（无监督）
| 编号 | 方法 | 亮点 |
|---|---|---|
| **12** (DiffLLE) | **Diffusion‑guided Degradation Calibration (DDC)**：利用大规模预训练 diffusion 模型对真实低光图像进行降解校准；**Fine‑grained Target Domain Distillation (FTD)**：生成伪参考图像把粗糙恢复拉向高质量域 | 在多组低光 benchmark 上超过部分监督方法，代码已公开 |
| **26** (UKD) | **Unlimited Knowledge Distillation**：在暗视频上不受显存限制地集成多个教师模型；采用高效蒸馏框架让单流学生网络性能超越两流基线 | 在 ARID 数据集上显著提升暗场动作识别 |

### 9️⃣ 跨模态生成（视觉‑音频、视觉‑文本‑视频）
| 编号 | 任务 | 方法要点 |
|---|---|---|
| **18** (V2A‑Mapper) | **Vision‑to‑Audio** 生成；利用 CLIP 与 CLAP 的潜在空间差距，设计轻量 **mapper** 将 CLIP embedding 映射至 CL
