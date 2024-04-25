# 2024-04-23 · cs.CV · Part 1/1

> 论文数：94 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑04‑23 cs.CV 日科研动态报告  

**数据来源**：本报告基于 arXiv 当日（2024‑04‑23）全部 94 篇 cs.CV 论文的标题与摘要。所有信息均直接摘自摘要，未作任何推断或增添。  

---

## 一、当日热点方向概览  

| 方向 | 核心议题 | 代表性论文（篇号） |
|------|----------|-------------------|
| **多视角/3D 人体姿态与场景感知** | 免 3D 标注的跨视角姿态估计、跨域姿态迁移、基于时空约束的 3D 重建 | ①、②⁶、²⁹、³⁶、⁴⁰、⁴⁶、⁵⁶、⁶⁰、⁶⁴、⁷³ |
| **Transformer 与自注意力的效率改进** | Token 长度渐进缩减、可自适应层深、跨模态稀疏图学习 | ③、⁶⁶、⁶⁷、⁶⁸、⁷⁰、⁷⁴、⁸⁰ |
| **多模态大语言模型（MLLM / VLM）** | 视觉‑语言预训练、文本‑驱动材料生成、跨模态推理、图形设计与视觉问答 | ⁸、⁹、¹⁰、¹⁴、¹⁶、⁴⁰、⁴⁴、⁴⁸、⁵⁰、⁵⁴、⁶³、⁶⁶、⁸³、⁸⁸ |
| **自监督 / 半监督学习与域适应** | 标签稀缺下的关键点、深度估计、车道检测、医疗影像分割、土地覆盖映射 | ⁶、¹¹、²⁰、²²、²⁴、³⁰、³³、³⁸、⁴¹、⁴⁴、⁴⁸、⁴⁹、⁵⁴、⁶⁰ |
| **生成式扩散模型与材质/图像编辑** | 文本‑驱动 SVBRDF、无训练控制、视频/图像质量提升、噪声‑到‑占据预测 | ⁷、¹⁹、⁴⁴、⁴⁸、⁵⁹、⁶⁶、⁸¹、⁸³、⁸⁷、⁸⁹ |
| **医学影像及跨学科应用** | 病灶分割、MRI 组织概率映射、胸片视觉‑语言预训练、显微镜体积配准、骨质疏松分析 | ¹⁴、¹⁷、²²、²⁴、³⁶、⁴⁰、⁴⁶、⁴⁸、⁶⁹、⁷³ |
| **解释性与可解释 AI（XAI）** | 基于梯度/注意力的解释、概念原型、局部‑全局特征融合 | ⁴⁰、⁴⁵、⁶⁴、⁶⁹、⁷⁴、⁸⁰、⁸⁴ |
| **新型基准/数据集** | 3D 任务基准（3DBench、DesignProbe、Universal USOD）、数学表达识别、工业异常检测 | ⁸、²¹、³²、⁶⁸、⁷²、⁸²、⁸⁹ |

这些方向互有交叉，例如 **多视角 3D 感知** 与 **跨模态大语言模型** 常在同一篇工作中结合（如 ⁴⁰、⁴⁶ 的视觉‑语言对齐），而 **高效 Transformer** 为 **自监督/域适应**、**医学影像**、**生成式模型** 提供底层算力支撑。

---

## 二、代表性工作及其核心贡献  

下面按照主题分组，对每篇论文的 **任务场景、技术创新、实验验证** 进行概述，确保覆盖所有 94 篇。

### 1️⃣ 多视角 / 3D 人体姿态与场景感知  

| 论文 (编号) | 任务 | 关键技术点 | 实验亮点 |
|-------------|------|-----------|-----------|
| **① UPose3D** | 多视角 3D 人体姿态估计（仅 2D 监督） | - Pose compiler‑module 融合时间/跨视角信息<br>- 可扩展的跨视角融合策略（任意摄像头数量）<br>- 合成数据生成提升泛化<br>- 通过 2D 关键点与编译器的**预测不确定性**进行鲁棒加权 | - 在 OOD（Out‑of‑Distribution）场景下实现 SOTA；在 In‑distribution 场景下与使用 3D 标注的方法相媲美 |
| **⁶ Semi‑supervised 2D Human Pose Estimation via Adaptive Keypoint Masking** | 半监督 2D 关键点检测 | - 自适应关键点遮掩，根据样本差异动态决定遮掩区域<br>- 双分支数据增强（Mixup on samples & features） | - COCO/MPII 上分别提升 5.2% 与 0.3% 超越已有半监督 SOTA |
| **²⁹ Domain Adaptive Pose Estimation via Multi‑level Alignment** | 跨域姿态估计（合成 → 真实） | - 三层对齐：图像风格迁移 → 特征对抗 → 姿态层自监督 | - 人体姿态提升 2.4%，动物姿态（狗 3.1%，羊 1.4%）均有显著提升 |
| **⁴⁰ CoARF: Controllable 3D Artistic Style Transfer for Radiance Fields**（虽聚焦艺术风格，但使用 3D Radiance Field） | 3D 场景艺术风格迁移 | - 用分割掩码对不同对象施加标签依赖的损失<br>- 语义‑最近邻匹配提升风格与对象对应 | - 在用户可控的 3D 风格转移上实现显著质量提升 |
| **⁴⁶ CT‑GLIP** | 3D 医学视觉‑语言（CT‑报告）跨模态对齐 | - 将 3D CT 切成细粒度 organ‑level 对齐对（grounded CLIP）<br>- 44 011 对 organ‑report 对进行对比学习 | - 零样本异常检测、器官识别、肿瘤检测/分割分别提升 F1、AUC、DSC 达 15.1%、1.9%、3.2% |
| **⁴⁸ OccGen** | 3D 语义占据预测（自动驾驶） | - “噪声‑到‑占据”扩散生成框架<br>- 多模态条件编码 + 逐步去噪解码 | - 在 nuScenes‑Occupancy 上多模态提升 mIoU +9.5%（单模态更高） |
| **⁴⁹ Unified Unsupervised Salient Object Detection via Knowledge Transfer** | 无监督显著目标检测（跨任务） | - Progressive Curriculum Learning‑based Saliency Distilling（从易到难）<br>- Self‑rectify Pseudo‑label Refinement<br>- 适配器微调实现任务迁移 | - 在五大 SOD 任务上均取得 SOTA，展示通用 USOD 框架的可迁移性 |
| **⁶⁴ Think‑Program‑reCtify (LLM‑TPC)** | 3D 环境下的多步骤推理 | - LLM 生成计划 → 程序化调用 3D 感知模块 → 失败后 Rectify 循环 | - 在 SQA3D 基准上实现更高可解释性、更稳健的推理结果 |

### 2️⃣ Transformer / 自注意力的效率与自适应创新  

| 论文 | 任务 | 创新点 | 实验 |
|------|------|--------|------|
| **③ PRO‑SCALE** | Universal Segmentation (Mask2Former) 中的 Encoder 计算削减 | - 渐进式 token‑length 缩放：随层深度逐层压缩 token 序列长度<br>- 使 Encoder 计算降低 52%，整体 GFLOPs 降 27% 且无精度损失（COCO） | - ✅ 在 COCO 上保持 0% AP 下降 |
| **⁶⁶ Image‑Specific Adaptation of Transformer Encoders for Compute‑Efficient Segmentation** | 动态调节 Transformer Encoder 层数 | - 预训练 + Early‑exit 机制<br>- 通过门控网络预测每张图像需要的层数 | - 在 VTM‑11.0‑NNVC RA 配置上实现 Y/U/V 码流分别节省 5.29%/12.42%/13.09% |
| **⁷⁰ Multi‑Session SLAM with Differentiable Wide‑Baseline Pose Optimization** | 多段视频全局 SLAM | - 可微分两视图位姿求解层与光流预测网络端到端训练 | - 对抗灾难性失效，展示显著定位鲁棒性 |
| **⁷⁴ Mamba3D** | Point‑cloud 处理（分类、分割、检测） | - State‑Space Model（SSM）取代自注意力，实现线性复杂度<br>- Local Norm Pooling + 双向 SSM | - ScanObjectNN 92.6%（从零训练）/ ModelNet40 95.1%（预训练），显著优于 Transformer 类 |
| **⁸⁰ Wiki‑LLaVA** | 多模态 LLM 的外部知识检索 | - 分层检索管线：文档 → 章节 → 句子 → 融入 LLM 上下文 | - 在外部知识驱动的 Visual QA 上显著提升，尤其对稀有概念的回答准确率 ↑12% |
| **⁸⁸ Deep multi‑prototype capsule networks** | 卷积胶囊网络的多原型学习 | - 同类胶囊共享权重形成 co‑group，提升表达多样性且减少参数 | - 在 MNIST、SVHN、CEDAR 等六个数据集上均超越传统胶囊网络 |

### 3️⃣ 多模态大语言模型 / 视觉‑语言（VLM）  

| 论文 | 任务 | 方法要点 | 成果 |
|------|------|----------|------|
| **⁸ 3DBench** | MLLM（点云+语言）评估 | - 规模化 3D Benchmark + 23 万 QA 对（10 种任务）<br>- 自动化指令微调数据构建 pipeline | - 超越现有点云‑文本基准，揭示模型在空间理解、规划中的不足 |
| **⁹ APNE‑CLIP** | Uni‑MDA（多源域适应）中的文本‑图像对齐 | - CLIP 适配 **自适应 prompts** + **负向文本语义** 进行全局实例对齐<br>- 能量‑based 不确定性建模扩大已知‑未知间距 | - 在多个跨域数据集上显著提升未知类检测 |
| **¹⁴ BMapEst** | 基于可微分 MRI 模拟器的组织概率图估计 | - 通过物理模型（MRI 信号模拟）直接反向求解 GM/WM/CSF 概率图<br>- **无需任何标注数据** | - 在 BrainWeb 20 张图上实现 R²≈0.9 级别重建 |
| **¹⁷ GK‑MVLP** | 胸片（X‑Ray）视觉‑语言预训练 | - 基于 Transformer 的 **grounded knowledge‑enhanced module** 将医学知识对齐至解剖区域 | - 在疾病分类、定位、报告生成、VQA 等四大任务中全线超越或匹配 SOTA |
| **²⁹ Domain Adaptive Pose Estimation**（同上） | 通过多层对齐实现姿态跨域迁移 | - 视觉层、特征层、姿态层三层自监督/对抗 | - 人体、动物姿态跨域提升显著 |
| **³⁰ DENOISER** | OVAR（开放词汇动作识别）对噪声标签的鲁棒性 | - 生成器噪声去噪（文本候选投票）+ 判别器循环迭代 | - 在三大 OVAR 数据集上对多层噪声的鲁棒性提升 10%+ |
| **³⁶ PRISM** | 交互式 3D 医学分割 | - 多种视觉 Prompt（点、框、笔画、掩码）<br>- 迭代学习 + 置信度学习 + 校正网络 | - 四大器官肿瘤分割数据集上接近人类水平 |
| **⁴⁰ DesignProbe** | 评估 MLLM 在平面设计任务中的能力 | - 八子任务：细粒度要素属性、语义理解、整体风格 & 隐喻<br>- 采用 GPT‑4 评估模型输出 | - 发现 Prompt 精炼与图像示例可显著提升 MLLM 在设计任务上的表现 |
| **⁴⁴ CA‑Stream** | 解释性 attention‑pool 替代 GAP | - 交叉注意力流 (Cross‑Attention Stream) 替代全局平均池化 | - 在保持分类精度的同时提供更直观的注意力可视化 |
| **⁴⁸ Adaptive Prompt Learning on Blind Image Quality Assessment** | 视觉‑语言融合提升 IQA | - 多层视觉 Prompt + 双向文本 Prompt（区分类别、失真） | - 在 CSIQ、KADID 两大数据集上分别达到 SRCC 0.961、0.941，显著超越基线 |
| **⁵⁷ GSCo – Generalist‑Specialist Collaboration** | 医学领域的通用‑专精模型合作 | - 构建开放源代码 GFM **MedDr**（大规模医学指令微调）<br>- 轻量专才模型 + Mixture‑of‑Expert / Retrieval‑Augmented 推理 | - 在 28 项医学数据集上整体超越纯 GFM 与专精模型，对 OOD 疾病诊断提升 6%+ |
| **⁶³ SMPLer** | 单目 3D 人体形体与姿态（SMPL） | - Decoupled attention + 多尺度 + joint‑aware attention 降低二次方复杂度<br>- SMPL 表示做为目标 | - Human3.6M MPJPE 45.2 mm，参数仅为 MeshGraphormer 的 1/3 |
| **⁶⁸ UniMERNet** | 实际场景数学表达式识别（MER） | - 1M 训练实例（UniMER‑1M）+ 细粒度局部‑上下文编码器<br>- 高效解码器 + 大规模预训练 | - 在 UniMER‑Test 上达最高准确率、最快推理速度 |
| **⁶⁹ FlowMap** | 端到端可微分相机位姿、内参、稠密深度求解 | - 基于光流匹配的最小二乘目标 + 可微分 reparameterization<br>- 支持 360° 视角的 Gaussian Splatting 重建 | - 在 novel‑view synthesis 上与 COLMAP 差距仅 1% 以内 |
| **⁷³ Automatic Layout Planning for Visually‑Rich Documents** | 使用指令‑跟随模型自动排
