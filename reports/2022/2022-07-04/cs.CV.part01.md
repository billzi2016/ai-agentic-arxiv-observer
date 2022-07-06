# 2022-07-04 · cs.CV · Part 1/1

> 论文数：75 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑07‑04 cs.CV 每日研究动态报告  

**数据源**：本报告基于 arXiv cs.CV 类别在 2022‑07‑04 当天公开的 75 篇论文标题与摘要，严格按原文信息撰写，未进行任何推断或捏造。  

---

## Ⅰ. 当日热点研究方向概览

| 序号 | 热点方向（中文） | 关键技术 / 代表模型 | 涉及论文（序号） |
|------|----------------|-------------------|------------------|
| 1 | **自监督 / 对比学习在视觉任务中的深化** | PASCL、Contrastive‑based OOD、Mask Autoencoders、GameCLR、Partial/Asymmetric Supervised Contrastive Learning、Contrastive‐unsupervised noise clustering 等 | 3、13、52、23、34、57 |
| 2 | **3D 场景理解与 NeRF / 点云几何增强** | Aug‑NeRF、LaTeRF、Laplacian Unit (LU)、Diffusion‑enhanced local features、Mask‑MAE3D、NeRF‑augmentation、点云特征解耦卷积 | 4、9、8、59、52、54 |
| 3 | **跨模态 & 视频‑语言、视觉‑语言大模型** | EgoVLP、EGOVLP‑MIR、R‑VOS（Robust Referring Video Object Segmentation）、Text‑4‑Vis (Vis‑Language Transfer)、Dual‑modal grounding (DUET)、Panoptic Visual Odometry (PVO)、CRFormer、InterFormer、TM2T | 30、63、13、25、28、61、60、64、66 |
| 4 | **模型鲁棒性、对抗安全与分布偏移** | Recursive Adversarial Attack (RAF)、Long‑tailed OOD detection (PASCL)、Robust R‑VOS、Robustness Benchmark for Action Recognition、Camera‑Imbalance ReID (APRA) | 2、3、13、41、14 |
| 5 | **医学影像、临床报告与生物监测** | ATAG‑based X‑Ray report generation、S⁵Mars (Mars‑SSL)、PC‑MRI physics‑informed CS, Lung‑cancer Swin‑Transformer, HDR‑Deghosting, Cataract‑surgery segmentation (DeepPyramid) | 15、12、50、51、19、48 |
| 6 | **资源受限、高效模型与硬件友好量化** | Aug‑NeRF (Triple‑level augmentations), Fast fisheye vehicle detection, BusiNet (light OCR), I‑ViT (integer‑only ViT), Dynamic Spatial Sparsification, BiTAT (binary network), Progressive Latent Replay, MLP‑based motion prediction (siMLPe) | 4、10、17、42、58、39、54、56 |
| 7 | **细粒度 / 长尾分类与少样本学习** | SnakeCLEF‑2022 solution (logit‑adjust + SSL), Fine‑grained few‑shot (TDM), Adaptive FG‑SBIR, Knowledge‑factorized Action Recognition (DARK), Multi‑modal snake species, Attribute‑level contrastive ZSL (DUET) | 16、35、69、68、28 |
| 8 | **新颖任务定义与跨域/开放世界学习** | Visual Relation discovery without supervision (ViRel), Target‑absent Human Attention, Open‑world Lidar segmentation (REAL), Camera‑performance imbalance ReID, Robust R‑VOS, 3D object extraction from scene (LaTeRF) | 1、5、47、14、13、59 |
| 9 | **数据增广、噪声处理与生成模型多样性提升** | Dual‑image‑adaptive learnable filters (DIAL‑Filters) for nighttime segmentation, GAN‑diversity regularization, Saliency‑map ensemble (Bayesian‑opt), Contrastive‑guided anomaly detection (BGAD) | 29、53、55、49 |
|10| **应用与行业案例** | Portuguese‑Man‑of‑War Instagram classification, Granite block traceability, Business‑doc OCR, Parasite‑egg detection, Game state learning (GameCLR), Vehicle trajectory prediction, Crime‑scene classification from skeletal trajectories | 6、27、17、46、23、43、65 |

> **总体趋势**：  
> 1. **自监督与对比学习**已从单一图像任务扩展到 **长尾 OOD、噪声清洗、视频‑语言、点云** 等多模态场景。  
> 2. **NeRF 与 3D 表示**正通过 **物理层面的数据增广**、**语言驱动的对象提取** 与 **几何解耦卷积** 提升对 **噪声、遮挡和少标注数据** 的鲁棒性。  
> 3. **跨模态大模型**（Vision‑Language、Vision‑Language → Video）出现 **统一预训练‑微调范式**（如 EgoVLP、Text4Vis），并在 **检索、零/少样本、强鲁棒性** 上取得突破。  
> 4. **硬件友好的加速与量化**（I‑ViT、Dynamic Spatial Sparsification、Binary‑net）与 **轻量 OCR / 目标检测**（BusiNet、Fast fisheye tracking）并行发展，凸显**边缘部署**需求。  
> 5. 在 **医学、生态监测、工业追溯** 等垂直领域，**半监督**、**知识图谱** 与 **物理模型融合** 成为提升数据稀缺情形下性能的主要手段。  

---

## Ⅱ. 代表性工作与核心贡献（按方向分类）

### 1. 自监督 / 对比学习系列
| 论文 | 主要创新 | 任务场景 | 数据集 / 实验 |
|------|----------|----------|---------------|
| **[3] PASCL** | 提出 **Partial and Asymmetric Supervised Contrastive Learning**，专为 **长尾 OOD 检测** 设计；加入 **Auxiliary Branch Finetuning** 将异常检测与类别分类分支分离 | OOD 检测 + 长尾分类 | CIFAR10‑LT / CIFAR100‑LT / ImageNet‑LT，FPR 与 ACC 均取得 **1–7 %** 改善 |
| **[52] MAE3D** | 将 **Masked Autoencoder** 思想迁移至 **3D 点云**：随机遮盖点云 patch，使用 **Patch‑wise Transformer** 恢复并重建点云 | 点云自监督预训练 → 分类、分割 | ShapeNet55 预训练 → ModelNet40、ScanObjectNN（PB_T50_RS）分类，准确率 **93.4 % / 86.2 %** |
| **[23] GameCLR** | 利用 **游戏引擎** 生成高度受控的 **Game Scene Augmentation**，提升 **Contrastive Learning** 在游戏状态推断上的表现 | Self‑supervised game state learning (CARLA) | 与 SimCLR 对比，GameCLR 在状态推断上显著提升 |
| **[57] 对比无监督特征用于噪声聚类** | 先用 **对比学习** 产生均匀特征，随后在 **单位球面** 上线性分离 **ID** 与 **OOD** 噪声；再通过 **谱嵌入 + 聚类** 检测噪声 | Web‑爬取图像噪声清洗 | 合成噪声数据集 + Real‑world Web‑crawled 数据，显著提升清洗质量 |
| **[34] GraphVid** | 将视频降维为 **超像素图**，使用 **GCN** 处理，参数量下降 **10×**，仍保持 Kinetics‑400、Charades 上的 SOTA 水平 | 视频分类 | Kinetics‑400、Charades |
| **[45] PNE loss** | 在 **监督语义分割** 中引入 **Positive‑Negative Equal contrastive loss**，正负样本同等权重，提升 Cityscapes、COCO‑Stuff、ADE20K 上的指标 | 语义分割 | DeepLabV3、HRNetV2、OCRNet、UperNet 组合实验 |

> **共性**：这些工作均围绕 **特征空间结构化**（对比、遮盖、图表示）展开，以 **无标签或弱标签** 为监督信号，兼顾 **长尾 / 噪声** 场景的鲁棒性。

### 2. 3D 场景理解 & NeRF 增强
| 论文 | 创新点 | 场景/任务 | 关键实验 |
|------|--------|-----------|----------|
| **[4] Aug‑NeRF** | 首次在 **NeRF** 训练管线引入 **三层物理‑根植的扰动**：相机坐标、特征层、渲染前输出；显著提升 novel‑view PSNR **+1.5 dB**，可重建受损图像 | Novel view synthesis、几何重建 | Grid‑world、Abstract Reasoning Corpus、真实数据集 |
| **[59] LaTeRF** | 在 **NeRF** 中加入 **objectness probability**，并结合 **CLIP** 潜在空间实现 **语言‑驱动的对象抽取** 与 **遮挡补全** | 2D‑3D 对象提取 | 合成 & 真实场景实验 |
| **[9] Laplacian Unit (LU)** | 将 **局部 + 全局卷积** 进行显式 **解耦**，通过 **LU** 强化局部几何学习，理论上对应 **均值曲率流**，提供自适应平滑/锐化 | 点云分类、分割 | 多项点云基准，性能 **竞争或领先** |
| **[8] Diffusion‑enhanced local features** | 通过 **扩散过程** 学习 **自动增强/抑制** 边缘信息，提供可解释的几何增强机制 | 点云分类、分割 | 与已有 Edge‑aware 方法对比，性能提升 |
| **[52] MAE3D**（同上） | 通过 **patch‑mask‑reconstruction** 学习局部与全局上下文 | 点云自监督 | 同上 |

> **共性**：围绕 **几何信息的显式建模**（边缘、曲率、物体概率）并结合 **物理/语言先验**，从 **噪声恢复** 到 **跨模态抽取** 展现出更强的泛化。

### 3. 跨模态 & 视频‑语言 大模型
| 论文 | 关键技术 | 任务 & 场景 | 亮点 |
|------|----------|-----------|------|
| **[30] Egocentric VLP (MIR)** | 预训练使用 **Ego4D** 大规模数据，提出 **adaptive multi‑instance max‑margin loss**、**dual‑softmax** 推理 | EPIC‑KITCHENS‑100 多实例检索 | mAP **47.39 %**，nDCG **61.44 %** |
| **[63] EgoVLP (Ego4D Challenge)** | 同上，针对 NLQ、MQ、OSCC、PNR 四任务统一 **VLP** 框架 | 视频检索、时刻定位、状态分类、PnR 定位 | NLQ R@1 = 10.46，MQ mAP = 10.33 |
| **[25] Revisiting Classifier** | 将 **预训练语言模型** 生成的语义向量直接作为 **线性分类器权重**，实现 **zero‑/few‑shot** 视频分类提升 | 视频分类 (Kinetics‑400 等) | Top‑1 **87.8 %**，zero‑shot/ few‑shot 提升 **20–50 %** |
| **[28] DUET** | 跨模态 **Transformer** + **属性‑层对比学习**，利用 **PLM**（如 BERT）进行 **语义 grounding**，并通过 **多任务学习** 提升 ZSL | 零样本图像分类 | 在 3 大 ZSL 基准上达到 SOTA |
| **[68] DARK** | 在 **知识图谱** 中显式建模 **动词‑名词** 关系，**因子化** 预测权重，提升对 **未见动词/名词** 的泛化 | 组合动作识别 (Charades, Epic‑Kitchen) | 更好可扩展性、SOTA 成绩 |
| **[61] PVO** | **Panoptic Visual Odometry**：把 **VO** 与 **视频全景分割 (VPS)** 融合，双向迭代提升姿态估计与分割 | 实时 SLAM / 车载摄像头 | 同时在 VO 与 VPS 上超过 SOTA |
| **[60] CRFormer** | **Cross‑Region Transformer** 只让 **非阴影** 区向 **阴影** 区传递信息，避免传统 patchify，提升阴影去除 | 阴影去除 (ISTD、AISTD 等) | 与 SOTA 方法对比显著提升 |

> **共性**：**统一的跨模态预训练** + **任务特定的对齐/约束**（如结构化循环、属性对比）是当前
