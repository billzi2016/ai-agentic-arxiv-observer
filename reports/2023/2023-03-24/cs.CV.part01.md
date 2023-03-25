# 2023-03-24 · cs.CV · Part 1/1

> 论文数：102 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑03‑24 cs.CV 每日研究动态报告  
**共计 102 篇论文**（第 1/1 部分）  

> 本报告严格依据摘要所述信息撰写，避免任何未出现的推断或捏造。专有名词、模型/数据集名称均保留原英文。报告旨在为 **非专业读者提供科普式解释** 的同时，尽可能覆盖每篇工作的核心贡献、方法特点、实验任务与数据集以及行业趋势。

---

## 1️⃣ 本日热点方向总览  

| 方向 | 代表性论文 | 关键技术关键词 |
|------|------------|----------------|
| **Few‑shot / Generalized Few‑shot 视觉任务** | 1（GFSSeg）、37（FSCIL）、38（Few‑shot Medical Seg） | class‑contrastive loss、prototype update、graph neural network、cross‑masked attention |
| **恶劣天气 & 多域适应** | 2（WM‑MoE）、8（Unsupervised Weather‑Flow DA）、35（2PCNet 夜间 DA） | Mixture‑of‑Experts、Weather‑Aware Router、hierarchical motion‑boundary adaptation、NightAug |
| **NeRF / 3D 视图合成与渲染** | 3（TEGLO）、11（GM‑NeRF）、14（Progressive Local Radiance Fields）、25（ABLE‑NeRF）、31（CompoNeRF）、40（Fantasia3D）等 | conditional NeRF、class‑relationship loss、geometry‑guided attention、attention‑based rendering、分离几何/外观 |
| **高效 Vision Transformer / 稀疏注意力** | 6（Sparsifiner）、15（MKPC）、86（FastViT） | instance‑dependent sparse attention、matching key‑points crop、结构重参数化 |
| **跨模态对齐 / 多模态融合** | 19（DMD）、22（Evidence‑aware Fusion）、67（Best‑of‑Both‑Worlds） | 图蒸馏、Dempster‑Shafer evidence、对比学习、跨模态知识蒸馏 |
| **鲁棒性、对抗与安全** | 10（UnSniffer）、33（FSR）、39（Infrared Patch）、43（Handcrafted Kernel Attack）、56（LINe） | generalized object confidence、特征分离与再校准、红外热贴、手工卷积核、重要神经元 |
| **自动化标注、数据效率** | 13（场景驱动计数）、48（Self‑Supervised Reversed ISP）、63（Class‑Incremental Exemplar Compression） | 场景分类‑选择模型、动态参数选择、基于 CAM 的压缩 | 
| **生成式三维/图像任务** | 4（LFDM 视频生成）、21（PFT‑SSR）、40（Fantasia3D）、85（Make‑It‑3D）、98（DreamStone） | 潜流光流扩散、Parallax‑Fusion Transformer、BRDF、Diffusion‑Prior、两阶段对齐 |
| **专业任务（医学、工业、机器人）** | 5（EMS‑Net）、20（Re‑NeRF 透明容器）、29（Wafer Defect）、42（ARKitTrack RGB‑D）、52（AssetField） | 多时序自注意、Hybrid 渲染、变形卷积 Transformer、RGB‑D 追踪、地面特征平面 | 

上述方向相互交叉（例如 NeRF 与多模态融合、Few‑shot 与对抗鲁棒），体现了 2023 年 CV 研究正向 **跨域、跨模态、跨任务** 融合的趋势。

---

## 2️⃣ 细分方向详解 & 代表性工作  

### 2.1 Few‑Shot 与 Generalized Few‑Shot 视觉任务  

| 编号 | 题目 | 核心贡献 |
|------|------|----------|
| **[1]** | **Harmonizing Base and Novel Classes: A Class‑Contrastive Approach for Generalized Few‑Shot Segmentation** | 提出 **class‑contrastive loss** 与 **class‑relationship loss**，在原型更新时强制不同类别原型保持大距离，从而在 **PASCAL VOC / MS‑COCO** 上实现 GFSSeg 新的 SOTA。 |
| **[37]** | **Two‑level Graph Network for Few‑Shot Class‑Incremental Learning** | 采用 **Sample‑level 与 Class‑level Graph Neural Network**，先在虚拟少样本任务上预训练，再通过双层图网络缓解新旧类冲突，实现 FSCIL SOTA。 |
| **[38]** | **Few Shot Medical Image Segmentation with Cross Attention Transformer** | 引入 **cross‑masked attention Transformer** 让支撑图像的前景信息聚焦在 Query 上，并采用 **迭代细化** 机制在 **Abd‑CT/MRI、Card‑MRI** 上超越所有对比方法。 |
| **[12]** | **Exploiting Unlabelled Photos for Stronger Fine‑Grained SBIR** | 通过 **intra‑modal triplet loss** 与 **跨模态知识蒸馏**（teacher‑student）利用未标记照片提升细粒度 Sketch‑Based Image Retrieval，提升约 11%。 |

> **科普解释**：Few‑shot 任务相当于让模型只“看一两张图片”就能学会新东西。这里的创新点在于让模型更好地区分“旧的熟悉类别”和“全新的陌生类别”，通过让不同类别的特征向量在特征空间里保持更远距离，防止混淆。

---

### 2.2 恶劣天气处理 & 多域自适应  

| 编号 | 题目 | 方法亮点 |
|------|------|----------|
| **[2]** | **WM‑MoE: Weather‑aware Multi‑scale Mixture‑of‑Experts for Blind Adverse Weather Removal** | 设计 **WEAR** 路由器依据“内容特征+天气特征”分配专家；**MSE** 多尺度专家捕捉不同天气的感受野；并通过 **Weather Guidance Fine‑grained Contrastive Learning** 利用天气聚类信息强化对比学习。取得两大公开数据集 + 自建数据集 SOTA。 |
| **[8]** | **Unsupervised Hierarchical Domain Adaptation for Adverse Weather Optical Flow** | 首次用 **warp‑error inconsistency** 作为跨域边界约束，层次化对 **motion** 与 **boundary** 进行对比适配；利用图像翻译生成干/湿配对，实现在未标注实测雨雾视频上的强鲁棒性。 |
| **[35]** | **2PCNet: Two‑Phase Consistency Training for Day‑to‑Night Unsupervised Domain Adaptive Object Detection** | 将老师模型的高置信框与学生的低置信框交叉使用，构造 **high/low 伪标签混合**；同时加入 **NightAug**（光晕、模糊、噪声）模拟夜间特有的光学退化，提升夜间检测 20% 以上。 |
| **[73]** | **Principles of Forgetting in Domain‑Incremental Semantic Segmentation in Adverse Weather Conditions** | 分析 **低层特征漂移** 是灾难性遗忘的根源，提出 **预训练 + 强化数据增强** 可显著降低遗忘率，为持续学习提供理论依据。 |

> **科普解释**：在实际自动驾驶中，雨、雪、雾往往会同时出现且强度难以预估。传统做法是训练三个独立模型，成本高且难以应对“未知组合”。这些工作通过 **Mixture‑of‑Experts** 或 **层次对齐**，让单一网络自动识别并处理任意天气组合。

---

### 2.3 Neural Radiance Fields (NeRF) 与 3D 重建  

| 编号 | 题目 | 创新点 |
|------|------|--------|
| **[3]** | **TEGLO: High Fidelity Canonical Texture Mapping from Single‑View Images** | 条件 NeRF **无显式 3D 监督**，生成 **2D canonical texture space** 对应的稠密映射，实现 **≥74 dB PSNR**，支持纹理迁移与编辑。 |
| **[11]** | **GM‑NeRF: Learning Generalizable Model‑based Neural Radiance Fields from Multi‑view Images** | 引入 **geometry‑guided attention** 将多视图外观码对齐至几何代理；通过 **partial gradient back‑propagation** 加速感知监督。 |
| **[14]** | **Progressively Optimized Local Radiance Fields for Robust View Synthesis** | **逐帧优化** 联合相机姿态与局部 Radiance Field，适配 **未知/漂移姿势**；使用 **动态局部字段** 实现大尺度、无边界场景。 |
| **[25]** | **ABLE‑NeRF: Attention‑Based Rendering with Learnable Embeddings for Neural Radiance Field** | 在体渲染路径上加入 **self‑attention** 与 **Learnable Embeddings**（模拟 Light Probe），显著改善金属/透明表面的渲染模糊。 |
| **[31]** | **CompoNeRF: Text‑guided Multi‑object Compositional NeRF with Editable 3D Scene Layout** | 通过 **可编辑 3D 布局 + 双层文本引导**（对象子提示 + 场景全局提示）解决多对象文本到 3D 的 “guidance collapse”。CLIP 多视角分数提升 54%。 |
| **[40]** | **Fantasia3D: Disentangling Geometry and Appearance for High‑quality Text‑to‑3D Content Creation** | **几何‑外观解耦**：使用混合场景表示 + **空间可变 BRDF**，支持光照编辑、真实感渲染。 |
| **[57]** | **Grid‑guided Neural Radiance Fields for Large Urban Scenes** | 将 **多分辨率 ground feature plane** 与 **NeRF branch** 结合，兼顾大场景的 **grid 记忆** 与 **MLP 表示**，在 **Tanks & Temples** 与自建 **Static Hikes** 上实现高质量渲染。 |
| **[100]** | **Perceptual Quality Assessment of NeRF and Neural View Synthesis Methods for Front‑Facing Views** | 首次对 NeRF 系列进行 **主观视频质量评估**，提供了评测基准与选取合适指标的建议。 |

> **科普解释**：NeRF 属于“让电脑从几张照片中学会‘想象’完整 3D 场景”。这些工作要么提升 **渲染细节**（如光泽/透明），要么解决 **大规模城市**、**多对象**、**单视图** 的训练难点，或是让 **文本** 直接驱动 3D 创建。

---

### 2.4 高效/稀
