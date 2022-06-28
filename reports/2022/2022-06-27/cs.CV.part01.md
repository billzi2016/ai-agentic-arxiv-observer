# 2022-06-27 · cs.CV · Part 1/1

> 论文数：38 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑06‑27 cs.CV 研究动态报告**  
（共计 38 篇论文，涵盖动作识别、医学影像、遥感、文档理解、点云处理、视频生成与预测、以及高效/弱标注学习等前沿方向）  

---

## Ⅰ. 热点方向概览  

| 方向 | 论文数量 | 代表性技术关键词 |
|------|----------|-------------------|
| **骨骼动作识别 & 人体运动建模** | 2 | Multi‑Scale Spatial‑Temporal Graph Convolution, Latent Motion Primitives |
| **医学图像配准、分割与质量评估** | 5 | 无监督配准 (SearchMorph, ContraReg), 语义增强配准 (SARNet), GNN‑CNN 错误检测, 脑组织分割的 Gaussian‑Process 层 |
| **遥感与多模态图像翻译** | 3 | SAR‑to‑Optical 翻译 (pix2pix 优化版), 自监督学习综述 (SSL4EO), 计算光学成像的端到端光学编码设计 |
| **视觉‑语言跨模态文档理解** | 2 | 双向视觉‑语言监督 (Bi‑VLDoc), Transformer‑基 Kernel Attention (KAT) |
| **点云语义/实例分割与城市配准** | 3 | Plant Segmentation Transformer (PST), SARNet, Multi‑Scale Network with Attentional Fusion (ACPConv‑HRNet) |
| **视频生成、编辑与预测** | 4 | Video2StyleGAN (StyleGAN 潜在空间编码), 优化框架 via Frame‑Interpolation, ST‑Adapter (图像‑视频跨模态微调), 统一的动作概念学习 (Programmatic Motion Concepts) |
| **自监督 / 对比学习在医学/遥感** | 2 | Lesion‑Aware Contrastive Learning, Self‑Supervised Learning in Remote Sensing（综述） |
| **轻量化/弱标注/联邦学习** | 4 | 动态银行 (Dynamic Bank) 联邦学习, Scaffolding Learning Regime (SLR) 弱标注海上障碍检测, 轻量级人脸检测+识别 (iExam), 基于 MobileNetV3 的 MushroomNet |
| **文档/文本检测/OCR** | 2 | TextDCT (离散余弦变换掩码), 视角无关瑜伽姿势分类 |
| **其他创新** | 4 | 解释监督框架 (RES), 解释一致性 VQA (医用), 颜色/不透明度深度估计, 细粒度部件检测 (PARTICUL) |

> **总体趋势**：  
> 1. **跨模态融合**（视觉‑语言、光学‑计算、SAR‑光学）正成为提升鲁棒性的常用手段。  
> 2. **多尺度/层次结构**在图卷积、Transformer、点云卷积等多类网络中被反复引入，以扩展感受野、捕获长程依赖。  
> 3. **自监督/对比学习**从通用视觉扩展到遥感与病理切片，解决标注稀缺问题。  
> 4. **轻量化与联邦**方案（动态银行、SLR、iExam）面向真实部署（医疗、海事、教育）显示出显著的实用价值。  
> 5. **可解释性与一致性**（RES、Consistency‑VQA）逐步从“生成解释”转向“监督解释质量”，体现对模型可信度的关注。

---

## Ⅱ. 代表性工作深度解读  

### 1. 骨骼动作识别与长时序运动建模  
| 论文 | 关键贡献 | 方法要点 | 数据集/实验 |
|------|----------|----------|--------------|
| **Multi‑Scale Spatial Temporal Graph Convolutional Network for Skeleton‑Based Action Recognition** | 提出 **MS‑GC** 与 **MT‑GC** 两个多尺度图卷积模块，显式放大空间‑时间感受野，无额外参数开销。 | 将局部图卷积分解为若干子图卷积，形成层次残差结构；MS‑GC 负责空间多尺度聚合，MT‑GC 负责时间多尺度聚合。 | 在 **NTU RGB+D**, **NTU‑120**, **Kinetics‑Skeleton** 上取得显著提升。 |
| **Representing motion as a sequence of latent primitives** | 将人体运动拆解为 **latent motion primitives** 序列，使用 seq2seq 框架实现自动时序分割与连续的运动先验。 | 1）连续的时空分段学习 2）基于连续时间的可查询表示 3）对稀疏点云完成时空补全。 | 在稀疏点云补全任务上超越现有运动先验，代码即将公开。 |

**共性**：均关注 **长程依赖** 与 **细粒度时序信息**，都采用 **层次/多尺度** 设计来扩大感受野。  
**差异**：前者针对 **骨骼图结构**，通过图卷积分解实现多尺度；后者侧重 **连续时间表示** 与 **分段先验**，适用于更广泛的稀疏运动数据。

---

### 2. 医学图像配准、分割与质量检测  

| 论文 | 任务 | 核心技术 | 亮点 |
|------|------|----------|------|
| **SearchMorph** | 无监督 **Deformable Registration**（脑 MR、心脏超声） | **Correlation Pyramid** + **Deformation Field Iterator**（GRU+Search） | 同时提升大形变与细节配准精度，折叠点率最低，速度快于 SOTA。 |
| **ContraReg** | 多模态（T1‑T2）**Deformable Registration** | **Contrastive Multi‑scale Patch Embedding** → 共享跨域嵌入空间 | 对比学习提升跨模态特征对应性，取得平滑、可逆的变形。 |
| **SARNet** | **大规模城市点云配准** | 语义标签 + **语义‑基准最远点采样**、**语义增强特征提取**、**语义掩码变换估计** | 充分利用语义信息降低误匹配，实验证明在城市场景尺度上优于传统方法。 |
| **Kernel Attention Transformer (KAT)** | 病理 WSIs 分类 | **Kernel‑based Cross‑Attention** 与 **位置锚点** | 在保持低计算复杂度的同时捕获层次上下文，超过 6 种 SOTA 方法。 |
| **Lesion‑Aware Contrastive Learning (LACL)** | 病理 WSIs 表征学习 | 基于 **Memory Bank** 的 **Lesion Queue** + **Queue Refinement** | 负样本选择更具病灶感知，提升多数据集分类表现。 |
| **Distributional Gaussian Processes Layers** | **Out‑of‑Distribution Detection**（脑组织分割） | **Wasserstein‑2 GP 层** 替代卷积 GP，提供不失真的分布传播 | 在脑组织分割上逼近 U‑Net 精度，并在病灶图像上实现更佳 OOD 检测。 |
| **Automatic identification of segmentation errors** | 3D OAR 自动错误检测 | **CNN + GNN** 联合结构 + **自监督合成错误** | 无需金标准即可定位错误，precision≃85%/89%，可用于临床 QA 流程。 |

**共性**：均围绕 **无监督 / 自监督** 方式降低对标注的依赖；利用 **图/Transformer** 或 **对比学习** 提升跨模态/跨尺度对应性。  
**差异**：SearchMorph／ContraReg 侧重 **体素/体积配准**；SARNet 将 **语义信息** 注入点云配准流程；KAT 与 LACL 针对 **高分辨率 WSIs**，关注 **特征表达与分类**；Gaussian‑Process 与错误检测强调 **不确定性估计** 与 **质量控制**。

---

### 3. 遥感、SAR‑光学翻译与自监督学习  

| 论文 | 任务 | 方法 | 关键实验 |
|------|------|------|----------|
| **A Strategy Optimized Pix2pix Approach for SAR‑to‑Optical Image Translation** | SAR → Optical 翻译（MultiEarth 2022） | 1）云分类过滤高云光学图；2）pix2pix + **MSE+MAE 加权损失**；3）对 PSNR 与 SSIM 双指标评估 | 获得 **第二名**, final error 0.0412，展示 SAR‑光学跨域迁移潜力。 |
| **Self‑supervised Learning in Remote Sensing: A Review** | 综述 SSL 在遥感的最新进展 | 归纳 **SSL 预训练任务、数据增广、基准评测**；提供 **SSL4EO** 研究路线图 | 报告为遥感社区提供系统化指引，指出数据增广与跨任务迁移是关键。 |
| **Deep Optical Coding Design in Computational Imaging** | 端到端光学编码（COI）设计 | 将 **光学编码元件 (CE)** 参数化为可微分层，联合 **DNN 解码器** 端到端优化；兼顾 **谱成像**、**姿态估计**、**全光学分类** | 综述并提供参数化指南，展示“光学‑计算协同”在低延迟、隐私保护等高层任务中的优势。 |

**趋势**：遥感任务正从 **单一深度模型** 向 **跨模态**（SAR‑光学）与 **自监督** 方向转变；同时 **光学‑算法协同设计** 为硬件层面的创新提供了新思路。

---

### 4. 视觉‑语言跨模态文档理解  

| 论文 | 任务 | 创新点 | 结果 |
|------|------|-------|------|
| **Bi‑VLDoc** | Visually‑Rich Document Understanding (VrDU) | **Bidirectional Vision‑Language Supervision** + **Hybrid‑Attention**，以互相强化的方式学习跨模态表示 | 在 Form, Receipt, Document Classification、DocVQA 上均刷新 SOTA（如 Form 从 85.14%→93.44%）。 |
| **Kernel Attention Transformer (KAT)** | 病理 WSIs 分类（跨模态可视化） | **Kernel‑based Cross‑Attention** 与 **Positional Anchors**，降低计算同时捕获局部层次信息 | 在胃癌与子宫内膜癌两大数据集上优于 6 种 SOTA，证明 Kernel‑Attention 对高分辨率医学图像亦有效。 |

**共性**：都尝试 **突破传统 Transformer 的局部注意力瓶颈**，通过 **跨模态或跨尺度的注意力机制** 加强视觉与语言/位置的交互。  

---

### 5. 点云语义/实例分割与城市配准  

| 论文 | 目标 | 方法细节 | 性能 |
|------|------|-----------|------|
| **PST** | 3D 点云 **植物分割**（油菜） | **Dynamic Voxel Feature Encoder**（保留原始分辨率） + **Dual‑Window Attention** + **Dense Feature Propagation** | Semantic IoU 93.96%（比 PAConv 提升 7.62%），实例分割 mCov 89.51%（提升 2.93%）。 |
| **Multi‑scale Network with Attentional Multi‑resolution Fusion** | 点云 **语义分割**（通用） | **Angle Correlation Point Conv (ACPConv)** + **Multi‑scale Split (MSS)** + **HRNet‑style 全局多尺度** + **点级注意力融合** | 在多个基准上获得 SOTA，证明局部角度相关卷积与 HRNet 思路的有效结合。 |
| **SARNet**（已在医学章节出现） | 城市大规模点云配准 | 语义标签引导的 **Farthest Point Sampling**、**语义增强特征提取**、**语义 refined 变换估计** | 在真实城市大范围数据集上显著降低配准误差，展示语义信息在点云配准中的价值。 |

**共性**：**多尺度特征聚合** 与 **语义信息融合** 成为提升点云细粒度分割和配准的主流手段。  

---

### 6. 视频生成、编辑与预测  

| 论文 | 任务 | 方法亮点 | 实验/速度 |
|------|------|----------|-----------|
| **Video2StyleGAN** | 面部视频编辑（StyleGAN 潜在空间） | 基于 **Vision Transformer** 编码高分辨率潜向量，**稀疏 landmarks + 3D face mesh** 损失确保细腻运动捕获；**双向交叉注意力** 维持时间一致性 | 真实时间 **66 fps**，在姿态/表情控制上超越单图方法。 |
| **Optimizing Video Prediction via Video Frame Interpolation** | 视频未来帧预测 | 将 **可微分帧插值模型** 作为优化目标，无需额外训练数据；直接在插值网络上求解外推问题 | 在 Cityscapes、KITTI、DAVIS 等数据集上超越需大规模训练的预测模型。 |
| **ST‑Adapter** | **图像 → 视频** 跨模态微调（参数高效） | **Spatio‑Temporal Adapter** 插入预训练图像模型，仅更新约 8% 参数，实现时空推理 | 在动作识别上匹配甚至超越全量微调，参数效率提升约 20 倍。 |
| **Programmatic Motion Concepts** | 人体动作描述、编辑、合成 | 将 **层次运动概念** 与 **程序化结构** 结合，半监督学习，支持低资源训练 | 在小数据集上显著优于基线，展示概念化表示的可解释性与数据效率。 |

**共性**：**跨模态/跨域迁移**（图像 → 视频、GAN → 视频）和 **时序一致性**（插值优化、Transformer）是提升视频任务的核心方向。  

---

### 7. 自监督、对比学习在医学与遥感中的应用  

| 论文 | 场景 | 方法 | 关键结果 |
|------|------|------|----------|
| **Lesion‑Aware Contrastive Learning (LACL)** | 病理 WSIs 表征学习 | **Lesion Queue**（记忆库）+ **Queue Refinement** 只将同类病灶作为负样本 | 在多个 WSI 分类基准上超过所有 SOTA，验证对比学习在医学无标签数据中的优势。 |
| **Self‑supervised Learning in Remote Sensing: A Review** | 遥感图像 | 系统综述 **SSL 预训练任务、数据增广、基准评估**，并提供 **SSL4EO** 路线图 | 强调 SSL 已在遥感数据上展现潜力，但仍需更适配的增广与任务对齐。 |

**趋势**：从 **全监督** 向 **自监督 / 对比学习** 迁移，以缓解医学与遥感的大规模标注瓶颈。

---

### 8. 轻量化、弱标注与联邦学习  

| 论文 | 任务 | 方法要点 | 影响 |
|------|------|----------|------|
| **Dynamic Bank Learning for Semi‑supervised Federated Image Diagnosis** | 联邦半监督医学诊断（类不平衡） | **Dynamic Bank** 捕获各客户端类比例 → **子银行分类** 引导本地学习 | 在 intracranial hemorrhage CT 与皮肤病变数据上分别提升 7.61% 与 4.69% 准确率。 |
| **Learning with Weak Annotations for Robust Maritime Obstacle Detection** | 海上障碍检测（弱标注） | **Scaffolding Learning Regime**：先用水面边缘、地平线、框标注训练 → 循环生成伪标签 | 只用 1/20 标注成本即可匹配/超越全像素标注，提升跨域泛化。 |
| **Effective Online Exam Proctoring (iExam)** | 在线考试监控 |
