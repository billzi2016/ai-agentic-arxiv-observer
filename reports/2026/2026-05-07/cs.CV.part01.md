# 2026-05-07 · cs.CV · Part 1/1

> 论文数：131 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑07 cs.CV 当日研究动态报告  

**总览**  
本日共收录 **131 篇** cs.CV 方向的最新 pre‑print，内容覆盖 **遥感/环境监测、医学影像、跨模态检索与理解、三维重建与生成、效率‑边缘 AI、数据合成、基准构建与评价、情感/情绪理解、以及大模型适配与提示学习** 等多个热点。  

从整体上看，**跨模态大模型** 与 **高效/低资源学习** 继续主导论文数量；在遥感与医学影像领域，**自监督 / 弱监督** 与 **合成数据驱动** 正在成为突破口；在生成模型方面，**视觉‑语言统一模型、扩散模型的结构化控制以及 token‑层面的效率提升** 成为主要技术趋势。下面按主题对每一篇论文的核心贡献、方法亮点、实验任务与数据集进行归类、概括，并给出本日研究的热点、趋势及值得关注的方向。

---

## 1. 环境遥感与地球观测 (Remote Sensing & Earth Observation)

| 论文编号 | 题目 | 核心贡献 | 方法关键点 | 任务/数据集 |
|---|---|---|---|---|
| **[1]** | **Characterizing Brazilian Atlantic Forest Restoration Outcomes with Geospatial AlphaEarth Embeddings** | 首次使用 **AlphaEarth Foundation** 的卫星嵌入对 1,729 处巴西森林恢复点进行早期恢复效果评估；提出 **Reference Trajectory Embedding**（基于余弦相似度的成熟次生林参考轨迹） | 1) 利用大规模卫星嵌入代替 NDVI 等饱和指数；2) 在嵌入空间发现不同 LULC 类型的聚类并捕获变化向量 | 目的在于大尺度、早期恢复监测；实验表明嵌入对 LULC 有辨识能力，但对细粒度元信息仍需微调 |
| **[2]** | **A Novel Graph‑Regulated Disentangling Mamba Model with Sparse Tokens for Enhanced Tree Species Classification from MODIS Time Series** | 在 **MODIS** 时序数据上实现 93.94%（Alberta）和 80.19%（跨省）整体准确率；提出 **GDS‑Mamba** | 1) Mini‑batch **graph‑regulated** 机制捕获图拓扑关联；2) **Disentangling Mamba** 结构分离空间、光谱、时间特征；3) **Sparse Token** 动态挑选子集缓解信息衰减 | 使用 **MOD13Q1** 年度产品，覆盖加拿大阿尔伯塔和萨斯喀彻温两省 |
| **[5]** | **Uncertainty‑Guided Edge Learning for Deep Image Regression in Remote Sensing** | 在卫星平台上实现 **on‑board** 图像回归（如云覆盖率）时的快速收敛；提出 **UGEL** 通过 **deep β‑regression** 直接在单次前向计算不确定度 | 与传统基于 Monte‑Carlo 或高斯假设的 uncertainty 估计相比，计算轻量、分布更灵活 | 目标是边缘设备（卫星）上实时回归标量 $y$；实验显示比主动学习 / 半监督学习更快收敛 |
| **[7]** | **Leveraging Image Generators to Address Training Data Scarcity: The Gen4Regen Dataset for Forest Regeneration Mapping** | 用 **Nano Banana Pro** 文本‑到‑图生成器配合 **prompt‑to‑mask** 产生 2,101 对合成图像‑语义掩码；证明合成数据能显著提升细粒度再生树种分割（F1 ↑ 15 %pt） | 1) 将真实 UAV 高分辨率图像与 AI‑生成图像混合训练；2) **Sparse token** 与 **prompt‑to‑mask** 统一学习 | 数据来源：13,977 未标注 + 50 标注真实图像；实验在两省数据上均显著提升 |
| **[27]** | **Na‑IRSTD: Enhancing Infrared Small Target Detection via Native‑Resolution Feature Selection and Fusion** | 直接在 **原始分辨率** 上提取特征，避免下采样导致的细微目标丢失；提出 **token‑reduction & selection** 机制，仅保留高置信度目标 Patch | 对 4 大公开 IR 小目标基准实现 **SOTA**（包括低分辨率） | 目标场景：夜间、远距离红外监视 |
| **[31]** | **VideoRouter: Query‑Adaptive Dual Routing for Efficient Long‑Video Understanding** | 针对 **InternVL**，设计 **Semantic Router** 与 **Image Router** 两级决策，实现对不相关帧的激进压缩（token ↓ 67.9%） | 构建 **Video‑QTR‑10K**（策略标注）和 **Video‑FLR‑200K**（帧相关性）两大数据集支撑训练 | 长视频检索/理解任务（VideoMME、MLVU、LongVideoBench） |
| **[33]** | **InkDiffuser: High‑Fidelity One‑shot Chinese Calligraphy via Differentiable Morphological Optimization** | 虽不属于遥感，但在 **diffusion‑based 生成** 中引入 **Differentiable Ink Structure (DIS) loss** 与高频增强，实现单参考书法的细致笔画渲染 | 关键在于将 **形态学算子** 融入扩散过程，实现笔画结构的可微分约束 | 公开数据集：多种书法风格，单张参考即可生成完整字体 |
| **[70]** | **AI‑Generated Images: What Humans and Machines See When They Look at the Same Image** | 通过 **16 种 XAI** 手段评估 AI‑生成图像检测模型的可解释性；对 **AIText2Image** 大规模假图数据集进行训练与评估 | 强调 **人机感知差异** 与解释结果对齐 | 任务：鉴别 AI 生成图像、提供人类可理解的解释 |
| **[83]** | **On‑Orbit Real‑Time Wildfire Detection Under On‑Board Constraints** | 在 **9 颗商业热红外卫星** 上实现 **sub‑1 MB**、**≤ 150 ms** 的火点检测模型；对比 **DenseMAE** 与 **DenseMAE+EMA** 两种预训练方式 | 通过 **稀疏掩码自监督** 学习高效特征；线性探针评估表明在极端类不平衡下仍保持 **AP ≈ 0.64** | 目标：从 200 m GSD MWIR 单波段图像中实时检测火点 |
| **[84]** | **Eulerian Motion Guidance: Robust Image Animation via Bidirectional Geometric Consistency** | 将 **相邻帧的 Eulerian motion** 用作扩散的局部运动引导；加入 **双向几何一致性** 检测遮挡并掩码 | 与基于全局 Lagrangian flow 的方法相比，提高并行训练效率、降低漂移 | 任务：单图像动画合成（video‑to‑video） |
| **[95]** | **GeoStack: A Framework for Quasi‑Abelian Knowledge Composition in VLMs** | 将 **多个 domain‑expert adapter** 通过 **几何约束** 与 **结构约束** 融合，实现 **常数时间推理**（$O(1)$）而不产生灾难性遗忘 | 通过 **adapter manifold** 的刚性约束，实现长期知识叠加 | 评估任务：多域适配、增量学习 |
| **[99]** | **DCR: Counterfactual Attractor Guidance for Rare Compositional Generation** | 在扩散采样时显式构建 **默认完成吸引子**（模型偏向常见组合），通过 **投影‑repulsion** 抑制其影响，从而提升稀有组合的生成质量 | 该方法为 **training‑free**、无需额外网络或重新训练 | 实验在稀有组合 prompts（如“雪夜海滩”）上表现显著提升 |
| **[103]** | **DINORANKCLIP: DINOv3 Distillation and Injection for Vision‑Language Pretraining with High‑Order Ranking Consistency** | 将 **冻结 DINOv3** 教师特征注入 CLIP 对比学习，同时引入 **高阶 Plackett‑Luice** 排序一致性（$R=3$） | 通过 **dual‑branch student + multi‑scale fusion** 兼顾局部细节与全局语义 | 在 **Conceptual Captions 3M** 预训练，斩获多项 fine‑grained 与 OOD 评测的 SOTA |
| **[117]** | **Not All Tokens Need 40 Steps: Heterogeneous Step Allocation in Diffusion Transformers for Efficient Video Generation** | 在 **DiT** 中为不同 **spatio‑temporal token** 分配不同的扩散步数，结合 **KV‑cache 同步** 与 **欧拉更新** 实现高效推理 | 实验在 **Wan‑2 / LTX‑2** 模型上，显著降低计算预算（运行时间 ↓ 50%）且保持图像‑视频质量 | 目标：文本‑to‑视频与图像‑to‑视频的加速 |
| **[124]** | **OneViewAll: Semantic Prior Guided One‑View 6D Pose Estimation for Novel Objects** | 只使用 **单张 RGB‑D** 参考视图，无需 CAD；三层语义先验（类/场景、对称、Patch）驱动 **Project‑and‑Compare** 直接在 **投影等变空间** 对齐 | 在 **LINEMOD** 上实现 **92.5 % ADD‑0.1**，显著超越仅使用单视图的基线 | 适用于工业机器人缺少模型的快速姿态估计 |
| **[128]** | **Smart Railway Obstruction Detection System using IoT and Computer Vision** | 将 **PIR + 超声波** 传感器融合后触发边缘 AI（MobileNet‑SSD / YOLOv5）进行 **大动物/障碍物** 检测；使用 **LoRa** 实时上报 | 在 **Raspberry Pi Zero‑W** 上实现 95 % 检测率、零误报，部署成本降低 75% | 场景：印度铁路象道 / 轨道阻塞监测 |
| **[130]** | **Why Do DiT Editors Drift? Plug‑and‑Play Low Frequency Alignment in VAE Latent Space** | 在 **VAE** 潜空间中对 **低频漂移** 进行对齐（Low‑Frequency Alignment, LFA），抑制多轮编辑中的语义漂移 | 方法 **training‑free**，可对 **白盒** 与 **黑盒** DiT 编辑器均生效 | 实验验证在多轮图像编辑中显著提升一致性与细节保留 |

> **小结**  
> - **大模型嵌入 + 图结构**（AlphaEarth、GDS‑Mamba）正在替代传统 NDVI、像素‑级分类，提供更丰富的时空语义。  
> - **合成数据 + 大语言/视觉模型**（Gen4Regen、InkDiffuser）被证明能在标注极端稀缺的细粒度任务上产生 **>15 %pt** 的性能提升。  
> - **效率‑边缘**（UGEL、On‑Orbit Fire Detection、VideoRouter）强调 **一次前向** 计算不确定度、**查询自适应压缩** 以及 **轻量化自监督**，是遥感/卫星平台的主要趋势。  
> - 在 **生成与编辑** 方向，**低频对齐**、**实体‑驱动的稀有组合抑
