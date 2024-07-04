# 2024-07-03 · cs.CV · Part 1/1

> 论文数：79 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑07‑03 计算机视觉（cs.CV）每日研究动态报告**  
（共 79 篇论文，按研究主题划分，力求完整、客观、可读）

---

## 一、热点主题概览

| 主题 | 关键趋势 | 代表性工作（篇号） |
|------|----------|-------------------|
| **大模型在医学/专用领域的可靠性** | 评估和抑制**幻觉（hallucination）**、提升鲁棒推理 | MedVH (1) |
| **零监督/少样本技能评估** | 用 **统一基础模型（Foundation Model）** 进行零样本工具分割并量化手术技能 | ZEAL (2) |
| **模型压缩、后训练量化（PTQ）** | 针对 **Vision Transformer** 的激活分布特性，提出 per‑patch 及 shift‑log2 量化器 | ADFQ‑ViT (3) |
| **弱/半监督语义分割** | 引入跨图像擦除、知识迁移、交互式标注等手段提升激活覆盖率、降低标注成本 | KTSE (4)、SED (6)、ADClick (39) |
| **多模态/跨模态特征融合** | **Modality‑Agnostic Adapter** (5)、**跨模态点云补全** (15) 等探索无先验的模态重要性学习 | 5、15 |
| **3D 重建、点云处理** | 免 SfM 的 **3D Gaussian Splatting**、光学噪声去除、视觉‑几何融合 | Free‑SurGS (19)、VEGS (22)、TLS 反射噪声 (9) |
| **视频理解与视觉问答** | 动态观察、风格对齐、视频‑运动提示、答案聚合等提升时序推理和可解释性 | SA‑DOM (10)、VA³ (28)、Motion‑Prompt (47) |
| **异常检测与工业质检** | 统一多类模型、量化部署、域泛化、交互式标注 | Unif‑AD (24)、SEM‑LP / Labeled PatchCore (18)、ADClick‑Seg (39) |
| **生成式扩散模型** | **频域控制**、**滚动快门去除**、**噪声调度**、**混合生成‑判别** | FCDiffusion (27)、RS‑Diffusion (17)、Improved Noise Schedule (60)、HiDiff (76) |
| **大模型微调与 OOD 泛化** | 稀疏适配、知识蒸馏、提示学习、域感知微调 | SAFT (33)、KDPL (35)、Domino (70) |
| **面向真实系统的效率优化** | 动态网络、编译协同、边缘部署、量化感知等 | Dy‑DCA (8)、PosMLP‑Video (21)、Dynamic Feature Aggregation (48) |
| **其他新颖方向** | 视觉‑语言结构化文档解析、医学图像配准、皮肤病分类、人体姿态、视觉‑语言交互等 | MindBench (12)、3D Multimodal Image Registration (23)、DACB‑Net (66) 等 |

---

## 二、详细论文解读  

> 为避免信息过载，每篇论文均在**核心贡献、方法要点、实验验证、应用场景**四个维度进行概括。若同一方向有多篇论文，先给出共性概述，再逐篇指出差异与亮点。

### 1️⃣ 医学大模型与可靠性评估  
| 论文 | 核心贡献 | 方法特点 | 任务/实验 | 亮点 |
|------|----------|----------|-----------|------|
| **[1] MedVH** | 首次系统化评估 **LVLM**（Large Vision‑Language Model）在医学场景下的**幻觉**问题。 | 构建 **Medical Visual Hallucination Test (MedVH)**，包括 5 项任务：视觉‑文本综合理解、长文本生成等。 | 在通用 LVLM 与专用医学 LVLM 上做对比，发现医学模型虽然在标准任务上表现好，却更易产生幻觉。 | 为后续医学 LVLM 的安全化、可信化提供基准；提醒社区“高精度 ≠ 高可靠”。 |
| **[63] InternLM‑XComposer‑2.5** | 以 7B LLM 为语言核心，支持 **超长视觉‑语言上下文**（最大 96K token）。 | 采用 **RoPE** 外推、24K 图文交叉训练，加入 **高分辨率理解、细粒度视频理解、多轮多图对话**。 | 在 28 项多模态基准上超过 16 项 SOTA，接近 GPT‑4V。 | 示意大模型不只要规模，更要 **长时上下文+多模态协同**，对医学报告生成等高细粒度任务有潜在价值。 |

### 2️⃣ 零样本/少样本手术技能评估  
| 论文 | 核心贡献 | 方法要点 | 实验与数据 | 亮点 |
|------|----------|----------|------------|------|
| **[2] ZEAL** | 将 **统一基础模型** 用于 **零样本手术工具分割**，进而做手术技能评分。 | - 通过文本提示实现 **zero‑shot** 工具分割；<br>- 使用 **稀疏卷积** 提取前景/背景特征；<br>- LSTM 捕获时序动态，输出综合技能分数。 | 在公开手术视频数据集上与传统监督方式对比，表现更佳。 | 打通 **大模型 → 零标签 → 手术质量评估** 的闭环，为实际手术培训提供低成本客观指标。 |

### 3️⃣ Vision Transformer 量化（Post‑Training Quantization, PTQ）  
| 论文 | 关键创新 | 量化机制 | 实验覆盖 | 结果 |
|------|----------|----------|----------|------|
| **[3] ADFQ‑ViT** | 关注 **ViT** 中 **LayerNorm** 与 **GELU** 激活的非均匀分布，提出 **激活分布友好** 量化。 | 1. **Per‑Patch Outlier‑aware Quantizer**：按 patch 细化阈值，保留极端值；<br>2. **Shift‑Log2 Quantizer**：将 GELU 输出整体平移至正区后做 Log2 量化；<br>3. **Attention‑Score‑enhanced Module‑wise Optimization**：基于注意力分数对每层量化参数进行误差重建。 | ImageNet 分类、COCO 目标检测、COCO 实例分割。 | ViT‑B 4‑bit 量化 Top‑1 提升 **10.23%**，误差显著削减；为资源受限设备部署 ViT 奠定基础。 |

### 4️⃣ 弱监督/半监督语义分割 & 交互式标注  

#### 4.1 跨图像擦除与知识迁移  
| 论文 | 贡献 | 方法 | 实验 |
|------|------|------|------|
| **[4] KTSE** | 提出 **Simulated Inter‑Image Erasing**，在擦除过程中 **引入额外目标信息**，实现激活增强而非仅去除。 | - **Bidirectional Alignment**：锚图 ↔ 目标图的相互约束；<br>- **Self‑Supervised Regularization** 防止锚图激活过度削弱；<br>- 结合 **Intra‑Image Erasing** 与 **多粒度对齐**。 | 在 PASCAL VOC 2012、COCO 上显著提升 mIoU，代码已开源。 |
| **[5] Fine‑Grained Scene Classification with Modality‑Agnostic Adapter** | 多模态特征融合不设先验，使用 **Modality‑Agnostic Transformer** 自动学习不同模态的重要性。 | 1. 消除模态分布差异；2. 统一 Transformer 编码；3. 可随时加入新模态。 | 在细粒度场景分类基准上取得 SOTA，且可扩展。 |

#### 4.2 噪声标签学习  
| 论文 | 贡献 | 方法 | 实验 |
|------|------|------|------|
| **[6] SED** | **Self‑adaptive & class‑balanced** 过滤噪声标签的整体框架。 | - **样本选择**：自适应阈值 + 类别平衡；<br>- **Mean‑Teacher** 纠正噪声标签；<br>- **样本重加权** 与 **一致性正则**。 | 在合成/真实噪声数据集上均超越现有方法。 |
| **[39] ADClick** | 交互式图像分割（IIS）用于 **工业异常像素标注**，仅需 3‑5 次点击即可生成高质量标签。 | - **残差特征 + 语言提示** 引导点击；<br>- **ADClick‑Seg** 通过弱标签微调，实现异常检测与定位。 | 在 MVTec AD 上 AP=94.1%（标注），AP=86.4%（检测）—接近 fully‑supervised。 |

#### 4.3 端到端弱监督目标检测  
| 论文 | 贡献 | 方法 | 实验 |
|------|------|------|------|
| **[29] Model Guidance via Explanations** | 将 **可解释热图** 直接用于 **弱监督分割**；通过对热图施加损失实现“right‑for‑the‑right‑reasons”。 | - 解析 **Grad‑CAM / LRP** 为可微分热图模块；<br>- 用标准分割损失（交叉熵、Dice）训练；<br>- 支持 **少量像素标注 + 图像级标签**。 | 在常用分割基准上接近全监督 Encoder‑Decoder。 |

### 5️⃣ 3D 重建、点云与几何处理  

| 论文 | 方向 | 方法要点 | 数据/实验 | 关键结果 |
|------|------|----------|-----------|----------|
| **[9] TLS 反射噪声去除** | TLS 点云的 **反射噪声** 清除 | - 基于几何‑光学模型检测反射平面；<br>- 采用 **LSFH** 进行特征描述；<br>- **Hausdorff 距离** 纠正对称结构误检。 | 3DRN 基准，精度提升 **5.65%**，召回 **31.80%**。 |
| **[19] Free‑SurGS** | **SfM‑free 3D Gaussian Splatting** 用于手术场景 | - 通过 **光流先验** 引导 3D‑Gaussians 投影流；<br>- 采用 **Flow‑loss + 约束检查** 替代光度损失；<br>- 随机抽帧渐进式优化。 | 在 SCARED 数据集上姿态/新视图质量均显著优于 SfM‑based 方法。 |
| **[22] VEGS** | 城市场景 **视角外推**（Extrapolated View Synthesis） | - 用 **稠密 LiDAR** 初始化；<br>- 融合 **表面法线估计 + 大规模 Diffusion** 先验。 | 在 University‑1652 等数据上实现首次视角外推基准。 |
| **[23] 3D Multimodal Image Registration for Plant Phenotyping** | 多相机 **深度驱动配准** | - 将 **ToF 深度** 融入配准优化；<br>- 自动识别/抑制遮挡。 | 对 6 种植物均实现像素级对齐，无需手工特征。 |

### 6️⃣ 视频理解、动作检测与时序建模  

| 论文 | 任务 | 方法 | 实验/指标 |
|------|------|------|-----------|
| **[10] SA‑DOM** | UAV‑view 地理定位 | - **Style Alignment** 将无人机视图风格映射至卫星风格；<br>- **Dynamic Observation**（HAB‑双环）抑制噪声；<br>- **Deconstruction loss** 强化标签区分。 | University‑1652 上参数仅 0.5× 仍超 FSRA。 |
| **[21] PosMLP‑Video** | 高效视频识别 | - **相对位置编码 (RPE)** 替代密集 Self‑Attention；<br>- 三种 **PoTGU / PoSGU / PoSTGU** 时空门控；<br>- **通道分组** 丰富位置关系。 | Something‑Something V1/V2、Kinetics‑400 上取得 **SOTA‑兼顾速度/精度**。 |
| **[28] VA³** | 视频问答（VideoQA）组合可解释性 | - **Video Aligner** 层次选取相关片段；<br>- **Answer Aggregator** 通过**分解图**与对比学习保证组合一致性。 | 在 AGQA‑Decomp 上提升 **准确率+一致性**，可迁移至 MSVD / NExT‑QA。 |
| **[47] Motion‑Prompt** | 用 **运动提示** 改进动作识别 | - 学习 **可调 Sigmoid** 关注帧差运动图；<br>- **时序平滑正则** 抑制噪声；<br>- 与 SlowFast、X3D、TimeSformer **plug‑and‑play**。 | 在 FineGym、MPII Cooking 2 上显著提升 Top‑1。 |
| **[48] DyFADet** | **Temporal Action Detection** | - **Dynamic Feature Aggregation (DFA)** 动态卷积核 & 感受野；<br>- **DyHead** 自适应多尺度聚合。 | 在 HACS‑Segment、THUMOS14 等数据集上创 **SOTA**，且模型轻量。 |

### 7️⃣ 异常检测、工业质检 & 边缘部署  

| 论文 | 场景 | 创新点 | 性能 |
|------|------|-------|------|
| **[18] Domain‑independent detection of known anomalies** | **MVTec AD** 变体，提出 **SEM‑LP** 与 **Labeled PatchCore** | - 融合 **空间嵌入 MLP** 与 **标记 PatchCore**；<br>- 兼顾 **稀疏类** 与 **域泛化**。 | AUROC 87.2% > MIRO 80.4%。 |
| **[24] Unified Anomaly Detection on Edge** | **多类统一模型** + **量化**（QAT/PTQ） | - 在 **Jetson Xavier NX** 上部署 3 种轻量网络，比较 **PTQ vs QAT**；<br>- 量化后性能几乎无损。 | 低延迟、低内存；验证 **统一模型** 与 **单类模型** 性能相当。 |
| **[41] Venomancer** | 联邦学习（FL）后门攻击 | - **视觉损失** 使毒化样本不可视；<br>- **条件对抗训练** 实现 **target‑on‑demand**。 | 对抗 **Norm‑Clipping、Weak‑DP、Krum、Multi‑Krum、RLR、FedRAD、Deepsight、RFLBAT** 均稳健。 |
| **[39] ADClick‑Seg** | 异常标注 → 异常检测 | 已在上文交互式标注章节说明。 |

### 8️⃣ 生成式模型与扩散技术  

| 论文 | 方向 | 创新 | 评估 |
|------|------|------|------|
| **[27] FCDiffusion** | **文本引导的图‑图翻译** | - 在 **DCT** 频域对潜在特征做 **Band‑wise 过滤**，实现风格/结构/布局等多关联控制。 | 在多任务 I2I 基准上实现 **统一框架**
