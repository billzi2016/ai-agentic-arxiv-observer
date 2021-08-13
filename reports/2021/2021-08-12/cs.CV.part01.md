# 2021-08-12 · cs.CV · Part 1/1

> 论文数：46 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑08‑12 cs.CV 日刊研究动态报告  
（共 46 篇论文，全文基于摘要原文撰写，未作任何杜撰或推断）

---

## 一、当日热点方向概览  

| 方向 | 代表性论文（序号） | 关键技术趋势 |
|------|-------------------|--------------|
| **Transformer 与大模型在视觉任务中的渗透** | 9、24、38、45、46、43、42、44、41、27 | 通过跨模态注意力、轻量化注意力块或全局自注意力提升**跨任务**（分割、检测、质量评估、图像生成）并兼顾效率。 |
| **少量标注 / 元学习 / 自监督** | 1、3、10、12、14、15、30、33 | 用 **MAML、对比学习、运动先验、稀疏标注**等手段在医学、遥感、动作定位等高成本标注场景实现 **“少标签/无标签”** 的高性能。 |
| **增量 / 持续学习** | 16、33、34、35、28 | 通过 **可扩展结构、经验回放、二阶ODE 视角** 或 **多模态几何约束** 抑制灾难性遗忘，提升多任务/多步骤学习的稳定性。 |
| **多模态/跨域学习*（视觉‑语言‑几何）** | 35、44、45、25、28 | 引入 **文本、3D 重建、语义浓缩** 等辅助手段，解决 **域间分布差异** 与 **特征对齐** 问题。 |
| **轻量化/极低 FLOPs 网络** | 42、43、46、44、36、13 | 采用 **稀疏连接、动态激活、可逆残差、候选增强** 等结构，在 **5–12 M FLOPs** 甚至更低的预算下仍保持竞争精度。 |
| **场景感知与深度/3D 估计** | 8、14、17、27、30、31、41 | 结合 **深度‑去噪‑去模糊、点云‑跨相关、坐标变换、时序特征融合** 等方法，使 **单目/稀疏点云** 场景的深度与 3D 估计更加精确、实时。 |
| **新颖应用与系统** | 2（综述）、11（iButter）、19（off‑road 分割）、20（COVID‑19 诊断反思） | 系统层面的 **综合分析、交互式生成、真实世界评估**，为后续工程化落地提供实践指引。 |

> **趋势提示**：  
> 1. **Transformer** 已不再是“高算力专属”，通过 **少 token、跨层注意、轻量化桥接**（Mobile‑Former、Vision‑Transformer）实现 **低 FLOPs 与高效部署**。  
> 2. **少标注学习**（MAML、对比学习、运动先验）在医学、遥感、动作定位等高标注成本领域快速成熟，精度已逼近全监督上限。  
> 3. **增量/持续学习** 正在探索 **参数扩张 + 权重保留**（DIODE、m‑RevNet）和 **隐式表达**（Continual Neural Mapping）两大路线，以应对真实世界“不断来新任务”的需求。  
> 4. **跨域/多模态** 通过 **语义浓缩、跨模态匹配、几何约束** 将自然图像模型迁移到医学、遥感、户外非结构化环境的效果显著提升。  

---

## 二、代表性工作详解  

下面按照上述热点方向对每篇论文进行 **核心贡献、方法要点、实验场景、主要实验结果** 的完整描述，确保信息密度高且通俗易懂。

### 1. 少量标注 / 元学习 / 自监督  

| # | 题目 | 核心贡献 | 方法亮点 | 任务/数据集 | 实验结论 |
|---|------|----------|----------|--------------|----------|
| **1** | *Learning to Segment Medical Images from Few-Shot Sparse Labels* | 首次在**医学语义分割**中把 **稀疏标注（grid / points）** 与 **MAML** 结合，实现 **Few‑Shot** 分割。 | 在 **meta‑training** 阶段使用稀疏标签，**meta‑test** 用全密集标签，使模型学会从稀疏到密集的映射。 | 四个 **Chest X‑Ray** 数据集（分别采用网格标注、点标注） | Jaccard 与全密集标注相当，仅用 **<2 %** 像素即可在目标域显著不同的情况下达到竞争分数。 |
| **3** | *Self-supervised Contrastive Learning for Irrigation Detection in Satellite Imagery* | 将 **自监督对比学习** 应用于 **光学遥感**，实现 **无标注灌溉检测**。 | 使用最新 **Self‑Supervised** 架构（如 SimCLR/MoCo）在未标注卫星图像上预训练，然后直接进行二分类。 | 未标注的全球卫星光学影像（重点发展中国家） | 与传统监督学习相比：**精度提升 9×**，**召回提升 90 %**，**泛化提升 40 %**。 |
| **10** | *LabOR: Labeling Only if Required for Domain Adaptive Semantic Segmentation* | 提出 **人机交互的主动标注** 框架，只有在 **模型不确定** 时才让标注员介入，显著降低标注成本。 | ① **自适应像素选择器** 生成不确定点的**不一致掩码**；② **Segment‑based Pixel‑Labeling (SPL)** 只标记整块区域；③ **Point‑based Pixel‑Labeling (PPL)** 再进一步只标 40 个代表性点。 | 多源→目标 **语义分割**（如 GTA5→Cityscapes） | 只需 **2.2 %** 的像素标签即可逼近全监督水平；PPL 进一步压缩至 40 点。 |
| **12** | *Deep Motion Prior for Weakly‑Supervised Temporal Action Localization* | 通过 **运动图（motion graph）** 建模 **motionness**，在 **弱标签（仅视频级）** 条件下提升时序动作定位。 | ① 基于光流构建 **局部运动载体**；② **运动图** 把局部运动聚合为全局 **motionness**；③ **motion‑guided loss** 对高 motionness 片段加权。 | 三个公开数据集：**THUMOS’14、ActivityNet v1.2、v1.3** | 在标准 MIL 框架上加入 motion‑guided loss，**新 SOTA**；该 loss 可即插即用。 |
| **14** | *DnD: Dense Depth Estimation in Crowded Dynamic Indoor Scenes* | 首个不依赖深度传感器、仅用 **RGB + 稀疏重建深度** 训练的 **密集深度估计** 方法，专注 **人群动态** 场景。 | ① 利用传统 **3D 重建** 生成稀疏深度；② 两条约束：① **非刚体人群**，② **静态背景**，均无需显式运动追踪。 | **NAVERLABS** 室内人群数据集（地铁站、商场） | 在拥挤、动态环境上相较于最新单目深度方法 **显著提升**，且无需额外深度传感器。 |
| **15** | *Trash to Treasure: Harvesting OOD Data with Cross‑Modal Matching for Open‑Set Semi‑Supervised Learning* | 逆向思路：**利用** OOD 样本提升特征学习，而不是硬性剔除。 | ① **Warm‑up** 使用全部未标记数据（ID+OOD）做预训练任务；② **跨模态匹配**（图像 ↔ 一热标签）检测 OOD；③ 只在 ID 上继续 SSL。 | 多个公开 **Open‑Set SSL** 基准 | 在所有基准上 **大幅超越** 现有方法，证明 OOD 数据可以成为 **“资源”**。 |
| **30** | *Progressive Coordinate Transforms for Monocular 3D Object Detection* | 通过 **渐进坐标变换** 与 **置信度感知损失** 解决单目 3D 检测中的 **定位不准**。 | ① **Localization boosting**：逐步细化坐标；② **语义图像特征** 补偿缺失的深度信息；③ 轻量化设计易迁移到其它基于坐标的框架。 | **KITTI** 与 **Waymo Open** 单目 3D 检测 | 在两大基准上均取得 **显著提升**，且方法可无缝嵌入其他模型。 |
| **33** | *Continual Neural Mapping: Learning An Implicit Scene Representation from Sequential Observations* | 首个 **连续学习** 场景：从 **连续深度图** 中学习 **隐式 SDF**，防止灾难性遗忘。 | 采用 **经验回放**，在每一步保留少量旧深度帧的特征；网络一次性表示整个场景的 **Signed Distance Function**。 | 连续深度图序列（室内/室外） | 单体网络在 **增量** 条件下保持 **高精度 + 低内存**，首次实现 “不忘记”。 |
| **34** | *m‑RevNet: Deep Reversible Neural Networks with Momentum* | 将 **二阶 ODE** 引入 **可逆残差网络**，加入 **动量更新** 以提升表征能力。 | 可逆性让 **反向传播无需保存激活**，显著降低显存；二阶动力学提升 **表达力**，在某些任务上 **ResNet 失效** 时仍能收敛。 | 多个 **图像分类、语义分割** 基准 | 在 **显存占用** 与 **精度** 双赢，尤其在显存受限的环境中表现突出。 |
| **44** | *A Systematic Benchmarking Analysis of Transfer Learning for Medical Image Analysis* | 首次大规模对 **自然图像预训练** 与 **医学图像** 迁移进行系统评估，涵盖 **iNat2021**、14 种 **自监督 ImageNet** 模型。 | ① 细粒度数据 (**iNat2021**) → 更适合 **医学分割** 的局部特征；② 通过 **持续预训练**（在医学数据上继续训练）缩小域差距。 | 7 种医学任务（包括肺部 X‑ray、细胞显微等） | 细粒度预训练更利于 **分割**；自监督模型学到 **全局特征** 更好；**持续预训练** 能显著提升迁移性能。 |

> **科普说明**：  
> - **Few‑Shot / Meta‑Learning**：模型在少量样本上快速适应新任务，就像人类只要看到几张示例就能学会识别新事物。  
> - **Self‑Supervised / Contrastive**：不需要标注，模型自己从“相似/不同”对比中学特征，类似于儿童通过游戏学习世界。  

---

### 2. Transformer 与大模型在视觉任务的渗透  

| # | 题目 | 关键创新 | 实验亮点 |
|---|------|----------|----------|
| **9** | *Vision‑Language Transformer and Query Generation for Referring Segmentation* | 将 **Transformer** 与 **多头注意力** 融合，用 **Query Generation Module** 产生多套语言查询，再通过 **Query Balance Module** 自适应挑选最优特征。 | 在 **RefCOCO、RefCOCO+、G‑Ref** 三大指代分割数据集上 **新 SOTA**，且模型轻量无需额外技巧。 |
| **24** | *Oriented R‑CNN for Object Detection* | 引入 **Oriented RPN** 直接生成 **高质量倾斜框**，省去耗时的后处理；随后 **Oriented R‑CNN Head** 完成精细化。 | 使用 **ResNet‑50** 在 **DOTA、HRSC2016** 上达到 **75.87 % / 96.50 % mAP**，速度 15.1 FPS（1024×1024），成为倾斜目标检测的新基准。 |
| **38** | *Billion‑Scale Pretraining with Vision Transformers for Multi‑Task Visual Representations* | 1️⃣ 采用 **Vision Transformer (ViT)** 替代 Conv，2️⃣ 构建 **10⁹ 图像** 的弱监督数据集，3️⃣ 使用 **聚类‑标签** 处理长尾标签。 | 在内部 **视觉检索** 系统中 **Top‑1 提升 36 %**，**CTR 提升 23 %**；展示 **超大规模 ViT** 在工业生产环境的可行性。 |
| **45** | *TVT: Transferable Vision Transformer for Unsupervised Domain Adaptation* | 设计 **Transferability Adaptation Module (TAM)** 将 **可迁移性信息注入 ViT 的注意力块**，并配合 **判别性聚类** 增强特征多样性。 | 在四个 UDA 基准上均显著超越 SOTA，验证 **ViT 在跨域迁移** 有天生优势。 |
| **46** | *MUSIQ: Multi
