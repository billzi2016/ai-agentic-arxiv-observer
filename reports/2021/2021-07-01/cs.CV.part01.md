# 2021-07-01 · cs.CV · Part 1/1

> 论文数：42 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑07‑01 计算机视觉（cs.CV）研究动态报告  
**共计 42 篇论文**（第 1/1 部分），涵盖 **Few‑Shot 学习、跨模态预训练、三维重建、视频理解、模型效率、数据集与评测、安全与公平、机器人与无人系统等** 十余个研究方向。下面按技术热点划分主题，先概述该方向的共性趋势，再逐篇阐述每篇工作的核心贡献、方法要点、实验设置以及取得的关键成绩。报告面向 **非专业读者**，在保留所有英文专有名词的同时，尽量使用通俗语言解释技术要点。

---

## 1. 学习范式创新：Few‑Shot 与跨域适配  
### 1.1 方向概览  
Few‑Shot Learning（FSL）旨在仅凭极少标注样本就生成可靠分类器。自 2019 年起，**Meta‑Learning**（在大量 mini‑任务上学习学习规则）成为主流，但两大痛点仍未得到根本解决：  
1. **查询样本的监督不足**——在每个 meta‑task 中，只有少量 query 用来评估 classifier，难以给学习器提供强梯度信号。  
2. **shots 增加时性能下降**——传统 meta‑loss 对 “5‑shot、10‑shot” 等更丰富的样本并没有相应提升。  

为突破这些瓶颈，2021 年出现了两类思路：  
* **强教师（Strong Teacher）**：使用大量数据训练的高质量 classifier 作为 “目标”，让 few‑shot learner 学会“模仿”。  
* **任务特化适配器（Task‑specific Adapter）**：在 backbone 网络的多个层级插入轻量矩阵，使其在仅有的 support set 上直接学习任务‑specific 参数，而不是通过额外的预测网络间接获得。

### 1.2 代表性工作  

| 论文 | 主要创新 | 关键实验 & 结果 |
|------|----------|----------------|
| **[1] Few-Shot Learning with a Strong Teacher** (LastShot) | 通过在每个 meta‑task 中构造 “强 classifier”（大量标注数据训练得到）作为目标，使用 **强教师监督** 替代传统 query‑loss。提出高效的 strong classifier 构建方式，使该目标可以直接插入现有 meta‑learning 框架。 | 与多种已有 meta‑learning 方法（如 ProtoNet、RelationNet）组合后，在 **miniImageNet**、**tieredImageNet** 等基准上提升 **5‑10%** F1，且在 1‑shot、5‑shot、10‑shot 场景均超越非 meta‑learning 方法。 |
| **[11] Cross‑domain Few‑shot Learning with Task‑specific Adapters** | 将 **task‑specific adapters** 设计为 **矩阵式残差层**，直接在 support set 上从零学习权重；无需额外的 auxiliary network 预测权重。实验表明，适配器放在 backbone 的 **中间层**（而非仅输出层）可显著提升跨域 few‑shot 分类的鲁棒性。 | 在 **Meta‑Dataset**（跨域多任务）上提升 **3‑7%** 相对增益，额外参数量仅占模型 **<2%**，训练开销几乎不变。|

**趋势解读**  
* **教师‑学生框架** 正在从 “软标签” 迁移到 **强教师**（即几乎完备的全数据 classifier），让 meta‑learner 学会 “生成同等质量的分类器”。  
* **适配器式微调** 正成为跨域 few‑shot 的新标准：只需在少量支持样本上微调几百个参数，即可快速适配新域。  

---

## 2. 多模态与跨媒体理解  
### 2.1 方向概览  
跨模态学习致力于 **统一视觉、语言、音频** 等不同感知渠道的表征，支撑 **检索**、**生成**、**多任务推理**。2021 年的亮点在于：  
* **统一 Encoder‑Decoder 框架**（如 OPT）通过 **多粒度（token／modality／sample）** 预训练，使模型能够同时 **对齐** 与 **翻译** 多模态信息。  
* **多模态医学/临床风险预测**（DOF）首次把 **影像、病理、基因、临床** 四类数据端到端融合，用 **正交化损失** 强化各模态互补。  
* **语言驱动的 3D 点云分割**（SeCondPoint）首次将 **自然语言语义** 注入几何特征学习，实现 **zero‑shot** 类别扩展。  

### 2.2 代表性工作  

| 论文 | 任务 & 数据 | 创新点 | 实验亮点 |
|------|--------------|--------|----------|
| **[5] OPT: Omni‑Perception Pre‑Trainer** | 大规模 **image‑text‑audio** 三元组（Open Images） | **三模态 Encoder + Cross‑modal Encoder + 双 Decoder**，并设计 **token‑/modality‑/sample‑level** 三层次预任务。 | 在 **Image‑Text Retrieval**、**Audio‑Captioning** 等 7 项跨模态基准上均超 **3‑6%**，验证了跨模态对齐的统一学习效果。 |
| **[33] Deep Orthogonal Fusion (DOF)** | 多模态（MRI、病理切片、基因、临床）+ Glioma 生存预测 | **注意力门控张量融合** + **多模态正交化（MMO）损失**，强制不同模态的嵌入互补而非冗余。 | 在 TCGA‑Glioma 数据集上 **C‑index = 0.788**，显著优于单模态（最高 0.718）和传统多模态融合（≈0.75）。 |
| **[20] SeCondPoint** | 3D 点云分割（ShapeNet、ScanNet） | **语言‑conditioned** 的点特征分布建模 + **feature‑geometry mixup**，实现 **Zero‑Shot** 类别分割。 | 在标准分割基准上提升 **mIoU 4‑6%**，在新设的 **zero‑shot** 评测中保持 **>70%** 的准确率。 |
| **[35] CLIP‑It!** | 视频摘要（TVSum、SumMe、QFVS） | **语言‑引导多模态 Transformer** 同时学习 **frame‑importance** 与 **query‑relevance**，兼容 **有监督** 与 **无监督** 两种训练模式。 | 在 **TVSum**、**SumMe** 上提升 **F1 10‑12%**，在 **QFVS**（查询式摘要）上取得 **SOTA**，且在迁移到未见数据集时仍保持优势。 |

**趋势解读**  
* **多粒度预训练** 已成为跨模态统一建模的主流策略；从单 token 层面到样本层面，模型被迫学会 **跨域对齐** 与 **多模态生成**。  
* **正交化/语言条件** 的思路显示出 **提升模态互补性** 与 **零样本扩展** 的潜力，预示未来会有更多 **语言‑驱动的几何任务**（如点云、CAD）出现。  

---

## 3. 三维感知、重建与地图构建  
### 3.1 方向概览  
在手术机器人、自动驾驶、航空测绘等场景，**真实六自由度（6‑DoF）姿态** 与 **稠密三维重建** 是核心需求。2021 年的技术热点在于：  

* **Transformer‑驱动的深度估计**（E‑DSSR）结合 **轻量工具分割**，实现 **28 fps** 的实时手术场景重建。  
* **多注意力 LiDAR 语义分割**（MASS）首次在 **稠密鸟瞰图**（dense top‑view）上进行 **360°** 全景分割，显著提升自动驾驶感知。  
* **语义扫描上下文（SSC）** 将 **语义标签** 注入点云全局描述子并通过 **两步全局 ICP** 消除平移误差，提升 **大规模地点识别**。  
* **基于多视图卫星影像的树冠检测**（ITDD）与 **Bundle‑Adjustment+特征匹配统一框架**，使高分辨率遥感测绘精度进一步提高。  

### 3.2 代表性工作  

| 论文 | 任务 & 数据 | 方法亮点 | 关键结果 |
|------|-------------|----------|----------|
| **[3] E‑DSSR** | 机器人手术内镜（Hamlyn、DaVinci） | **Transformer‑based 双目深度估计** + **轻量级工具分割器** + **动态重建（组织形变 + 相机运动）** | 28 fps 实时率；在两套手术视频上可恢复被手术器械遮挡的解剖结构，误差比传统静态重建降低 **≈30%**。 |
| **[10] MASS** | LiDAR（SemanticKITTI、nuScenes‑LidarSeg） | **三层次注意力**：关键点图‑GAT、空间 LSTM、柱体注意力；输出 **dense 360°** 语义鸟瞰图。 | 在 SemanticKITTI 上 **mIoU 提升 19%**，在 nuScenes‑LidarSeg 达 **30.4%**；在 KITTI‑3D 目标检测中同样提升 **≈2%** AP。 |
| **[15] SSC** | 点云地点识别（KITTI） | **语义 Scan Context**：高层语义描述子 + **两步全局语义 ICP** 消除平移；兼容 **未配准点云**。 | F1/Recall 超过 **90%**，在同类方法上提升 **≈10%**；代码已开源。 |
| **[27] ITDD** | 多视图卫星影像（orthophoto + DSM） | **Top‑hat** 提取 DSM 局部极大值 → **改进超像素** 融合 2D/3D；结合 **全局树冠allometric 方程** 剔除异常。 | 在 3 个地区的人工标注树冠集上 **检测精度 89%**，显著优于仅 2D 方法（≈70%）。 |
| **[28] Bundle‑Adjustment + Feature Matching** | 高分辨率卫星多视图 | 将 **BA** 与 **特征匹配** 融为 **全局能量函数**，分两步增量求解避免退化。 | 在公开多视图数据集上 **相对姿态误差降低 15%**，匹配率提升 12%。 |
| **[24] HTA (Hybrid Track Association)** | 在线多目标跟踪（MOT） | **增量高斯混合模型 (IGMM)** 记录历史外观距离，增强检测‑轨迹关联成本。 | 在 **MOT17**、**DanceTrack** 等基准上 **IDF1 提升 2‑4%**，帧率仅下降 <0.5 FPS。 |

**趋势解读**  
* **Transformer** 已从 2D 图像扩展到 **立体深度** 与 **稠密点云**，显著提升 **全局上下文捕获** 能力。  
* **语义信息** 与 **几何模型** 结合（如 SSC、MASS）成为 **大规模地点/场景识别** 的关键突破口。  
* **实时性** 与 **高精度** 并重：E‑DSSR 在手术场景实现 **实时 28 fps**，显示计算图形加速（GPU/TPU）在专业医学视觉中的成熟。  

---

## 4. 视频与时序理解：事件边界、动作识别、摘要  
### 4.1 方向概览  
视频理解的难点在于 **长时序依赖** 与 **细粒度事件判别**。2021 年出现了三类创新：  

1. **Temporal Attention & Cascaded结构**（CASTANET）专注于 **Generic Event Boundary Detection (GEBD)**，通过 **通道分离卷积** + **时间注意力** 强化边界特征。  
2. **轻量化 Transformer**（VideoLightFormer）在保持 **全时空结构** 的同时，将 Transformer 模块压缩至 **<10 M 参数**，实现高效动作识别。  
3. **纯自注意力短时姿势动作网络**（Action Transformer）使用 **2D Pose** 序列而非原始像素，极大降低计算开销并实现 **实时**。  

### 4.2 代表性工作  

| 论文 | 任务 & 数据 | 方法要点 | 实验表现 |
|------|-------------|----------|----------|
| **[4] CASTANET (GEBD)** | Kinetics‑GEBD | **CSN** 骨干 + **Temporal Attention Module** + **级联分类**；多模型 Ensemble 提升鲁棒性。 | **F1 = 83.30%**（比基线提升 20.5%）。 |
| **[23] VideoLightFormer** | EPIC‑KITCHENS‑100、SSV2 | **Factor化** 2D Conv (Temporal Segment Network) + **小型 Transformer**，保持 **全时空
