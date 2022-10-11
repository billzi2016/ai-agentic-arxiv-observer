# 2022-10-09 · cs.CV · Part 1/1

> 论文数：40 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑10‑09 cs.CV 当日研究动态报告  

**报告说明**  
- 本报告全部基于当天 arXiv 上 40 篇论文的标题与摘要，未加入任何未出现的信息。  
- 所有专有名词、模型名称、数据集名称均保留原英文。  
- 为便于非专业读者理解，加入了适度的科普解释。  
- 结构划分为若干热点方向，每个方向先概括共性，再逐篇阐述核心贡献、方法要点、实验验证以及可能的应用场景。  

---

## 1. 热点方向总览  

| 方向 | 论文篇数 | 关键关键词 |
|------|----------|------------|
| 神经辐射场（NeRF）与可编辑场景表示 | 5 | NeRF、Neural Scene Graphs、View‑Morphing、Consistency Field、Multi‑scale |
| 视觉‑语言大模型与多模态表示学习 | 9 | Vision‑Language Pre‑training、CLIP、Stable Diffusion、Masked Modeling、Prompt Tuning、Cross‑modal Retrieval |
| 域通用/迁移/异常检测（Domain Generalization / Adaptation / OOD） | 9 | CMCL、Attention Diversification、Semi‑supervised Contrastive, Dual‑distribution, Thermal‑RGB, RGB‑Thermal UDA |
| 深度度量学习与特征编码 | 2 | Coded Residual Transform、Metric Learning |
| 视频自监督与低光视频增强 | 2 | MotionMAE、Cross‑Frame Attention |
| 3D 人体姿态与运动合成 | 2 | AMPose、Skeleton2Humanoid |
| 医疗影像生成与异常检测 | 4 | Stable Diffusion‑Medical, DDAD, RGB‑Thermal UDA, TNet |
| 目标检测 / 语义分割 / 超分辨率 | 5 | Open‑vocabulary Seg, FloodTransformer, PSSD, CAGroup3D, Light‑Field Super‑Resolution |
| 训练策略、模型公平性与鲁棒性 | 5 | Stimulative Training, Adversarial Transferability, Causality Gap, Fairness Approximation, Deep Residual Prior |
| 其他有趣应用 | 2 | MeshSmileNet (笑容真伪), Lensless Text Detection |

下面逐方向展开。

---

## 2. 神经辐射场（NeRF）与可编辑场景表示  

### 2.1 共性与趋势  
- **核心问题**：NeRF 在高质量新视角渲染上表现卓越，但**计算成本**（每帧大量光线采样）和**对稀疏视角、相机姿态误差的鲁棒性**仍是瓶颈。  
- **解决思路**：① **特征复用**（跨帧共享），② **几何先验**（视图形变、视锥体采样），③ **多模态分解**（将 NeRF 作为几何/材质的代理），④ **多尺度/相机姿态联合估计**。

### 2.2 代表性论文  

| 编号 | 论文 | 关键贡献 | 方法要点 | 实验与结果 |
|------|------|----------|----------|------------|
| **[1]** | *Towards Efficient Neural Scene Graphs by Learning Consistency Fields* | 引入 **Consistency Field** 解决 Neural Scene Graph（NSG）在视频帧之间的冗余计算。 | - 将 NeRF 重构为 **radiance + consistency** 两个场； <br> - 通过 **feature‑reusing** 框架，仅对“跨帧不变”特征复用； <br> - 区分 **object‑intrinsic** 与 **transient** 信息。 | 在视频场景上减少 **85%** 的查询次数，渲染质量几乎不降。代码已公开。 |
| **[14]** | *VM‑NeRF: Tackling Sparsity in NeRF with View Morphing* | 利用 **View Morphing** 产生几何一致的中间视图，以缓解 **视角稀疏** 的过拟合问题。 | - 无需场景先验，仅基于投影几何； <br> - 在 NeRF 训练中 **动态生成** 额外视图； <br> - 与标准 NeRF 兼容。 | 当仅有 **4 / 8** 条视角时，PSNR 提升 **+1.0 dB / +1.8 dB**。 |
| **[16]** | *Estimating Neural Reflectance Field from Radiance Field using Tree Structures* | 通过 **NeRF → NReF** 的两阶段分解，将 **几何** 与 **材质** 分离，实现自由视角光照重渲染。 | - 重新设计 **ray‑casting** 提取高质量表面点； <br> - 将先验转化为 **KD‑tree / Octree** 上的滤波器； <br> - 多阶段优化：先粗分解再细化。 | 在多种数据集上超越现有方法，实现高质量 **自由视角再照明** 与 **材质编辑**。 |
| **[19]** | *Robustifying the Multi‑Scale Representation of Neural Radiance Fields* | 同时解决 **多尺度图像** 与 **相机姿态误差** 两大现实问题。 | - 引入 **Mip‑NeRF** 的锥形体采样避免别名； <br> - 使用 **图神经网络** 进行 **多运动平均** 来稳健估计相机姿态； <br> - 两者在渲染管线中协同优化。 | 在标注的真实多视图基准上显著优于 BARF 与 Mip‑NeRF 的组合。 |
| **[4]**（虽主攻语义分割，但利用 **CLIP** 对掩码图像的适配，展示了 **预训练大模型在被遮挡/稀疏信息情形下的可改进性**，间接提示 NeRF 等渲染任务也可通过 **mask‑prompt tuning** 进行特化。 | — | — | — | 在 ADE20K‑150 上实现 **29.6 % mIoU**（+8.5%），首次在开放词汇分割上匹配 2017 年的专用模型水平。 |

**趋势解读**  
- **特征复用 + 准确的几何约束** 成为降低渲染开销的主要手段。  
- **多尺度/多视角生成** 与 **姿态联合优化** 是提升真实世界部署鲁棒性的关键。  
- 未来可能出现 **统一框架**：在 NeRF 训练时自动生成 **view‑morph**、**mask‑prompt**、**multi‑scale** 三重数据增强，以实现“一键”高效、稀疏‑姿态鲁棒的可编辑场景表示。

---

## 3. 视觉‑语言大模型与多模态表示学习  

### 3.1 方向概览  
- **核心挑战**：在 **标注稀缺**（仅 image‑caption）或 **细粒度需求**（区域对齐）情况下，仍要学习强大的跨模态表征。  
- **主流思路**：① **弱监督** 局部对齐（VoLTA），② **大模型微调**（mask‑adapted CLIP、DeFo），③ **联合掩码建模**（MAMO），④ **跨模态检索强化**（ConTra），⑤ **医学图像生成**（Stable Diffusion‑Medical）。  

### 3.2 代表性工作  

| 编号 | 论文 | 关键贡献 | 方法要点 | 实验与结果 |
|------|------|----------|----------|------------|
| **[2]** | *Adapting Pretrained Vision‑Language Foundational Models to Medical Imaging Domains* | 将 **Stable Diffusion** 迁移到医学影像，解决 **数据匮乏** 与 **临床语义对齐**。 | - 逐层微调 VAE、U‑Net、text‑encoder； <br> - 用 **定量图像质量指标** + 放射科医生主观评估； <br> - 在异常插入任务上保持 **95%** 分类器检测准确率。 | 超越原始 Stable Diffusion 基线，实现可控的医学异常合成。 |
| **[3]** | *VoLTA: Vision‑Language Transformer with Weakly‑Supervised Local‑Feature Alignment* | 仅使用 **image‑caption**，实现 **细粒度区域对齐**，摆脱昂贵的 **box 注释**。 | - 基于 **图最优传输 (GOT)** 对图像局部 patch 与文本 token 进行弱监督匹配； <br> - 将 **跨模态融合** 深度推入 uni‑modal 背景网络，省去专用融合层； <br> - 自正则化的 **self‑normalized** 对齐度量。 | 在目标检测、分割、指代理解等细粒度任务上，性能超越使用大量标注的同类方法。 |
| **[4]** | *Open‑Vocabulary Semantic Segmentation with Mask‑adapted CLIP* | 通过 **mask‑prompt tuning** 与 **噪声标签采集**，让 CLIP 在遮挡图像上表现更好，从而提升 **open‑vocab 分割**。 | - 用 CLIP 自动匹配 **COCO‑Captions** 中的名词与 **掩码区域**，生成大规模噪声标签； <br> - **全模型微调**+**mask‑prompt**（在空白区域加入特殊 token）。 | 在 **ADE20K‑150** 上 **29.6 % mIoU**，领先前沿 **+8.5%**，首次突破 2017 年监督模型的门槛。 |
| **[9]** | *MAMO: Masked Multimodal Modeling for Fine‑Grained Vision‑Language Representation Learning* | 通过 **联合遮挡** 与 **显式/隐式恢复目标**，学习细粒度 **image‑text** 交互。 | - 同时遮挡图像 patch 与对应文本 token； <br> - **隐式目标**：预测未遮挡的 **multimodal 表征**； <br> - **显式目标**：恢复 **动量视觉特征** 与 **词概念**。 | 在检索、VQA、视觉推理、弱监督定位等任务上刷新 SOTA，显示细粒度对齐的强大效用。 |
| **[28]** | *Learning to Decompose Visual Features with Latent Textual Prompts*（DeFo） | 引入可学习 **文本 Prompt** 来 **分解视觉特征**，改善 CLIP 在 **零样本** 与 **线性探测** 场景下的表现。 | - 多个 **可学习嵌入** 充当文本输入； <br> - 通过 **特征层级 Prompt** 引导视觉网络学习 **分解特征**； <br> - 额外线性层用于最终分类。 | 在 ImageNet 上 **73.2 %**（ResNet‑50）零调优，超过 CLIP **15%**，也领先同类 Prompt‑Tuning **7.6%**。 |
| **[34]** | *ConTra: (Con)text (Tra)nsformer for Cross‑Modal Video Retrieval* | 在 **视频‑文本检索** 中加入 **局部时间上下文**，解决短/模糊 clip 检索困难。 | - **Context Transformer** 同时编码 clip 与其前后 ** temporal context**； <br> - 用 **跨模态对比损失** 约束； <br> - 对视频、文本两端均可使用。 | 在 YouCook2、EPIC‑KITCHENS、ActivityNet‑Captions 上均显著提升检索精度。 |
| **[13]** | *Towards Understanding and Boosting Adversarial Transferability from a Distribution Perspective* | 从 **数据分布** 视角解释对抗样本的可迁移性，并提出 **分布操控** 生成更易迁移的攻击。 | - 将 **图像推离原分布**（提升无目标攻击）或 **拉入目标分布**（提升有目标攻击）视作攻击手段； <br> - 通过 **分布扰动** 实现更高的转移成功率（最高提升 40%）。 | 在多模型、多数据集上验证，显著超越之前的转移攻击方法。 |
| **[32]** | *Are All Vision Models Created Equal? A Study of the Open‑Loop to Closed‑Loop Causality Gap* | 系统评估 **离线训练‑在线部署**（闭环）时的 **因果差距**，提出统一的 **训练指南** 使各种视觉模型在 **in‑distribution** 闭环表现持平。 | - 对比 CNN、ViT、Hybrid 等架构在 **闭环** 与 **离线** 的表现； <br> - 归因分析显示差距主要源于 **数据分布** 而非网络结构。 | 证明在遵循推荐的 **数据增强、正则化** 策略后，所有模型的闭环误差可降至同一水平。 |
| **[33]** | *Students taught by multimodal teachers are superior action recognizers* | 使用 **多模态教师 → 单模态学生** 的知识蒸馏，让仅用 **RGB** 的学生在 **egocentric 动作识别** 上超越直接多模态模型。 | - 教师使用 **RGB + 流光 + 目标检测**； <br> - 学生在仅 RGB 输入下接受 **跨模态蒸馏**； <br> - 在标准与组合动作基准上均显著提升。 | 实验证明学生模型在 **Zero‑Shot** 与 **Compositional** 任务中均优于基线和全模
