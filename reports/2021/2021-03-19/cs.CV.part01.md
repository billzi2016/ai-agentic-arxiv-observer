# 2021-03-19 · cs.CV · Part 1/1

> 论文数：39 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑03‑19 计算机视觉（cs.CV）研究动态报告**  
*基于 arXiv 当日全部 39 篇论文的标题与摘要，严格忠实原文信息，避免任何创造性推断。*

---

## 一、整体概览

本日提交的 cs.CV 论文覆盖 **视频时空推理、跨域/跨模态适应、轻量化高效模型、可解释与可解释性、传感器融合以及自监督/无监督学习** 等多个热点。  
- **视频理解** 仍是重要方向，出现了基于多跳 Transformer（Hopper）和多模态检索（MDMMT）的新方法。  
- **跨域适应** 继续深化，提出 **Dynamic Transfer**、**ConDA** 以及 **MDMMT** 等在 **无标签、多源、持续** 场景下的解决方案。  
- **模型轻量化** 与 **能源效率** 受到关注，体现在 **Fusion‑FlowNet**（融合帧/事件相机+SNN/ANN）、**DCF‑ASN**、**ConViT**、**Energy‑aware pruning** 等工作。  
- **可解释/可解释性** 在医学影像诊断（XProtoNet）和图像篡改检测（PSCC‑Net）中得到体现。  
- **跨传感器/多模态融合**（Fusion‑FlowNet、MDMMT、ClawCraneNet）展示了从硬件层面到语义层面的协同。  
- **自监督 / 无监督学习** 出现多种新范式：**UniMoCo、Self‑Classifier、Contrastive Detection、Bootstrapped Self‑Supervised Training** 等，均致力于降低标注依赖并提升迁移能力。

以下按研究方向展开，先归纳共性，再逐篇阐述核心贡献、方法要点、实验设置与主要结果。

---

## 二、热点方向与代表性工作

### 1. 视频时空推理与多模态检索
| 论文 | 核心贡献 | 方法亮点 | 任务/数据 |
|------|----------|----------|-----------|
| **Hopper: Multi‑hop Transformer for Spatiotemporal Reasoning** | 引入 **object permanence** 概念，利用 **Multi‑hop Transformer** 在关键帧上迭代跳转，实现对被遮挡/携带物体的长期定位。 | ① 对关键帧进行 **contrastive loss** 降低时空偏差；② 只需 **1 fps**，在 **CATER** 上达 **73.2 % Top‑1**；③ 构建 **CATER‑h** 数据集检验多步推理。 | 视频对象定位（CATER） |
| **MDMMT: Multidomain Multimodal Transformer for Video Retrieval** | 单模型在 **MSRVTT** 与 **LSMDC** 两大视频检索基准上实现 **全数据集无微调** 的 **SOTA**。 | 通过 **多域多模态 Transformer** 同时学习 **多个字幕数据集**，实现跨数据集互惠提升；揭示 **MSRVTT** 与 **ActivityNet** 存在显著测试‑训练重叠。 | 文本‑视频检索 |
| **ClawCraneNet: Leveraging Object‑level Relation for Text‑based Video Segmentation** | 采用 **自上而下** 的 **对象级关系**（位置、文本引导语义、时间）对 **自然语言指代物体** 进行分割。 | 先检测候选对象，再依据 **关系解析** 选择目标；在 **A2D Sentences**、**J‑HMDB Sentences** 上显著超过现有方法，且具可解释性。 | 文本驱动视频分割 |

**共性与趋势**  
- 均强调 **跨帧/跨模态语义一致性**，通过 **Transformer** 或 **关系解析** 捕获长程依赖。  
- 侧重 **少量关键帧/少量标注**（Hopper 的 1 fps、MDMMT 的无微调）来提升 **数据效率**。  
- **关系建模**（ClawCraneNet）与 **多跳推理**（Hopper）体现了从 **局部到全局** 的层次化思考。

### 2. 跨域/跨模态适应与持续学习
| 论文 | 核心贡献 | 方法亮点 | 实验 |
|------|----------|----------|------|
| **Dynamic Transfer for Multi‑Source Domain Adaptation** | 提出 **动态转移**：模型参数随样本自适应，等价于把 **多源** 合并为 **单源**，不需显式域标签。 | 用 **残差矩阵 + 静态卷积矩阵** 聚合，实现 **样本级对齐**；在 **DomainNet** 上提升 **>3 %**。 | 多源 DA（DomainNet） |
| **ConDA: Continual Unsupervised Domain Adaptation** | 在 **数据受限、增量** 环境下提出 **source‑free** 的 **持续 DA**，利用 **缓冲区 selective replay** 与 **混合批次** 更新模型。 | 不依赖全体目标数据，可在 **三大 DA 数据集** 上超越多数全目标集基线。 | 持续 DA（Office‑Home、DomainNet 等） |
| **Online Lifelong Generalized Zero‑Shot Learning** | 首次提出 **task‑free CZSL**：在 **GZSL** 场景下，无需任务边界信息，结合 **VAE + 经验回放 + 知识蒸馏**。 | 通过 **暗知识** 缓解灾难性遗忘；在 **5** 个基准上验证。 | ZSL / GZSL |
| **DFS: A Diverse Feature Synthesis Model for Generalized Zero‑Shot Learning** | 在 GZSL 中加入 **视觉+语义** 双向对齐，生成 **多样化特征**，提升对未见类的判别能力。 | 两阶段生成器（对齐特征 → 多样化特征），实现 **低复杂度**；在多个基准上显著提升。 | GZSL |
| **MDMMT**（见上） | 通过 **多域多模态** 数据的统一学习，实现 **跨数据集迁移**，间接体现跨域适应能力。 |  |  |

**共性**  
- **去除显式域标签**（Dynamic Transfer、ConDA）或 **任务边界**（CZSL）成为趋势，目标是 **更通用、更灵活的适应**。  
- 大多数方法采用 **生成式或对齐式** 手段（VAE、特征合成、残差聚合）来 **缓解冲突/遗忘**。  

### 3. 高效、轻量化与能源感知模型
| 论文 | 核心贡献 | 方法亮点 | 实验 |
|------|----------|----------|------|
| **Fusion‑FlowNet** | 融合 **帧相机 + 事件相机**，采用 **Spiking Neural Network + Analog NN** 双流架构，实现 **光流** 高效估计。 | **无监督** 端到端训练；在 **MVSEC** 上取得 SOTA；显著降低参数量与能耗。 | 事件+帧光流（MVSEC） |
| **DCF‑ASN** | 将 **Discriminative Correlation Filter** 与 **Attentional Siamese Network** 采用 **粗到细** 框架，保持 **实时**（DCF）+**高精度**（ASN）。 | 在线更新 DCF → 粗定位 → 离线 ASN 精细化；在 **5 大追踪基准** 上 SOTA。 | 视觉跟踪 |
| **ConViT** | 引入 **Gated Positional Self‑Attention (GPSA)**，在 ViT 中注入 **软卷积归纳偏置**，兼具 CNN 的样本效率与 Transformer 的表达力。 | GPSA 通过 **门控参数** 在局部性与全局性之间平衡；在 ImageNet 上超越 **DeiT**。 | 图像分类 |
| **Hierarchical Visual Transformer (HVT)** | 通过 **层级池化**（逐层 token 下采样）缩短序列长度，降低 FLOPs，提升 **可扩展性**。 | 平均池化 token 信息优于单一 class token；在 **ImageNet、CIFAR‑100** 上取得更好 FLOPs‑同等性能。 | 图像分类 |
| **Energy‑aware Pruning** | 使用 **核范数 (Nuclear Norm)** 量化 filter 重要性，实现 **能量感知剪枝**，在 **CIFAR‑10、ImageNet** 上保持 **94%+ Top‑1** 同时削减 **≈50% FLOPs**。 | 直接在 **判别边界** 变化上评估重要性；无需微调即可观察决策面微小变化。 | 网络剪枝 |
| **CE‑FPN** | 在 **Feature Pyramid Network** 中引入 **子像素跳跃融合**、**子像素上下文增强** 与 **通道注意力**，解决 **channel reduction** 与 **aliasing**。 | 轻量级骨干 + 逐层 **sub‑pixel** 处理，提升 **MS COCO** 检测性能。 | 目标检测 |
| **CoordiNet** | 为 **视觉再定位** 设计 **全卷积姿态回归网络**，输出 **不确定性估计**，并在测试时与 **EKF** 融合。 | 在 **Oxford RobotCar** 上实现 **8 m** 平均误差（前代 19 m），实时 (**18 fps**)。 | 车辆定位 |
| **TDIOT** | 基于 **Mask R‑CNN + FPN‑ResNet101**，在推理阶段加入 **外观相似度匹配**、**SiamFC** 短时跟踪、**尺度自适应 RPN** 与 **LBP 验证层**，实现 **长短期兼顾** 的单目标追踪。 | 无需额外训练，仅通过 **推理层** 融合检测与追踪。 | VOT 系列数据集 |

**共性**  
- **粗到细/层级化**（HVT、DCF‑ASN、Fusion‑FlowNet）是提升 **效率** 与 **精度** 的关键策略。  
- **跨模态/跨硬件**（Fusion‑FlowNet 的事件+帧、SNN+ANN）展现了 **能源感知** 的新思路。  
- 多数工作在 **真实大规模数据集**（ImageNet、COCO、MS‑COCO、RobotCar）上做了 **完整对标**，验证了 **实用性**。

### 4. 可解释性与医学/安全应用
| 论文 | 核心贡献 | 方法亮点 | 任务/数据 |
|------|----------|----------|-----------|
| **XProtoNet** | 在 **胸片诊断** 中引入 **原型（prototype）** 学习，提供 **全局**（疾病原型）与 **局部**（对单张影像的解释）双重解释。 | 通过 **原型匹配** 解释预测；在 **NIH Chest X‑ray** 上实现 SOTA 分类。 | 医学图像诊断 |
| **PSCC‑Net** | 设计 **Progressive Spatio‑Channel Correlation Network**，在 **两路径**（自上而下特征提取 + 自下而上掩码生成）中捕获 **空间‑通道相关性** 来检测/定位篡改。 | **SCCM** 捕获全局线索；轻量骨干实现 **1080P @ 50+ FPS**。 | 图像篡改检测与定位 |
| **GLOWin** | 基于 **flow‑based invertible** 生成模型实现 **可解释的医学图像特征解耦**（脑肿瘤 MR）。 | 将潜空间 **因子化** 为独立生成因子，实现 **可控合成**；通过 **逆向映射** 获得可解释特征。 | 医学图像生成 |
| **LSDAT** | 通过 **低秩+稀疏分解** 在 **决策式黑盒攻击** 中降低查询次数，提高 **查询效率** 与 **成功率**。 | 在 **像素域** 直接操作稀疏分量，提供 **ℓ₀、ℓ₂、ℓ∞** 约束攻击；理论证明稀疏路径是最短决策边界。 | 对抗攻击 |
| **Boosting Adversarial Transferability** | 在 **momentum‑based** 攻击上加入 **平均梯度累计**，显著提升在 **ImageNet** 上的 **跨模型转移成功率**（平均提升 **11.1 %**）。 | 结合 **输入变换** 可进一步提升；对 **ensemble 防御模型** 仍保持 7.8 %+提升。 | 对抗样本转移 |
| **Paint by Word** | 首次提出 **零样本语义图像绘画**：依据完整自然语言描述在指定位置生成任意语义概念（如 “rustic”），使用 **GAN** + **text‑image 相似度网络**。 | **非梯度** 探索 latent 空间；局部约束保证改动局部化；通过用户实验验证效果。 | 生成模型、文本‑图像交互 |

**共性**  
- **原型/因子化** 方式被用于 **医学解释**（XProtoNet、GLOWin），帮助 **可解释 AI**。  
- **安全/对抗** 方向通过 **优化策略**（LSDAT、Boosting Transferability）和 **新型任务**（Paint by Word）展示了 **攻击/防御的前沿**。

### 5. 跨传感器/多模态融合
| 论文 | 融合对象 | 方法核心 |
|------|----------|----------|
| **Fusion‑FlowNet** | 帧相机 + 事件相机；SNN 处理事件流、ANN 处理
