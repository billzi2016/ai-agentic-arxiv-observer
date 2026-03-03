# 2026-03-02 · cs.CV · Part 1/1

> 论文数：133 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑03‑02 cs.CV 每日研究动态报告  

**报告结构**  
1. 本日报告概览  
2. 当日热点研究方向（共 10 大主题）  
   - 每个主题先给出共性总结，再按论文编号递进式列出核心贡献、技术亮点、实验场景与数据集。  
3. 代表性工作与新颖方法点评  
4. 未来值得关注的趋势  

> **阅读提示**：所有专有名词、模型/数据集名称均保留英文原文，以便检索。  
> 本报告严格依据摘要撰写，未对未出现的信息进行推断。

---

## 1️⃣ 本日报告概览  

2026‑03‑02 共有 **133 篇** 计算机视觉（cs.CV）论文被收录，涉及 **多光谱成像、3D 重建、视频生成、Vision‑Language‑Action、模型安全、医疗影像、数据集与基准、小样本学习、目标跟踪、跨模态推理** 等十余大类。  
其中 **多光谱/成像重建**、**视频生成与高效推理**、**Vision‑Language‑Action（VLA）在自动驾驶与机器人任务**、**大模型安全/伪造检测** 与 **3D 重建/新表示** 仍是最活跃的前沿；在 **医学影像**、**多模态数据集** 与 **少样本/蒸馏** 方向出现大量面向真实应用的系统级工作。

下面按照热点主题展开详细分析。

---

## 2️⃣ 当日热点研究方向

### 🔥 2.1 多光谱与成像重建  
**共性**：针对光谱或深度信息的稀疏/噪声采集，提出 **无监督/自监督 fine‑tuning**、**几何约束** 或 **物理一致性** 的新型重建框架，以提升 **空间/光谱保真度** 并降低对昂贵 GT 的依赖。  

| 编号 | 论文标题 | 关键创新 & 贡献 | 任务场景 & 数据 |
|------|-----------|----------------|-----------------|
| **1** | **Perspective‑Equivariant Fine‑tuning for Multispectral Demosaicing without Ground Truth** | a) 利用相机投影几何构建 **Perspective‑Equivariant** 组，恢复更多 null‑space 信息；b) 通过在 **1‑3 通道** 预训练的 foundation model 上进行 **无 GT fine‑tuning**。| 多光谱快照传感器的马赛克重建，实验包括外科手术与自动驾驶数据，已在商业传感器原始数据上验证。 |
| **4** | **Continuous Exposure‑Time Modeling for Realistic Atmospheric Turbulence Synthesis** | 重新推导 **ET‑MTF**（Exposure‑Time dependent Modulation Transfer Function），实现 blur 随曝光时间连续变化的精准模拟；基于此构建 **ET‑Turb** 大规模合成数据集（5083 视频）。| 用于大气湍流图像恢复与上层任务的域适应，实验显示在真实湍流场景上显著提升恢复质量。|
| **14** | **UltraStar: Semantic‑Aware Star Graph Modeling for Echocardiography Navigation** | 将历史扫描轨迹建模为 **Star Graph**（关键帧→当前视图），结合 **语义感知采样** 选取锚点，避免长序列噪声累积。| 超声心脏图像的自动探头导航，使用 1.31 M 采样验证对长序列鲁棒性。 |
| **18** | **Radiometrically Consistent Gaussian Surfels for Inverse Rendering** | 提出 **radiometric consistency**：在未观测视角上约束 Gaussian 原始辐射与物理渲染的残差；基于 2D Gaussian ray tracing 开发 **RadioGS**，并支持几分钟内的光照微调。| 逆渲染基准（材质/光照分离）上超越现有 Gaussian 方法。 |
| **38** | **YCDa: YCbCr Decoupled Attention for Real‑time Realistic Camouflaged Object Detection** | 受人眼在伪装情境下的 **色度‑亮度解耦** 启发，将图像在前层拆分为 Y、Cb、Cr 三路，采用 **动态注意力** 加权，提高对颜色噪声的鲁棒性。| 实时伪装目标检测（COD10K‑D 等），在轻量化检测器上实现 112 % mAP 提升。 |
| **39** | **Sparse View Distractor‑Free Gaussian Splatting** | 在稀疏视角下引入 **VGGT geometry foundation model** 产生密集点云、利用其 attention maps 做语义匹配、并通过大语言模型筛选大面积静态区域，提升 **Distractor‑Free 3DGS** 的鲁棒性。| 稀疏相机序列（≈5‑10 张）重建，显著降低 transient object 影响。 |
| **46** | **PromptStereo: Zero‑Shot Stereo Matching via Structure and Motion Prompts** | 将单目深度 foundation model 的 **decoder** 作为迭代细化单元，注入 **结构 Prompt（单目）** 与 **运动 Prompt（双目）**，实现 **Zero‑Shot** 立体匹配且保持或超越已有方法的速度。| 多数据集（SceneFlow、KITTI‑2015 等）零样本评估。 |
| **68** | **Affine Correspondences in Stereo Vision: Theory, Practice, and Limitations** | 详细推导 **仿射对应** 在本质矩阵/基础矩阵估计中的理论贡献，并提出 **局部仿射估计** 与 **仿射‑约束的误差传播** 分析，给出几何误差在法线恢复中的量化实验。| 通过带三倾斜平面标定板的真实实验验证仿射误差在度数级别的可接受范围。 |
| **69** | **LEAR: Learning Edge‑Aware Representations for Event‑to‑LiDAR Localization** | 双任务学习 **边缘结构** 与 **稠密事件‑深度流**，利用 **跨模态融合** 将几何先验注入运动表示，配合 **PnP** 解算实现高精度位姿恢复。| 多公开 event‑LiDAR 数据集，显著优于单模态基线。 |
| **71** | **GroupEnsemble: Efficient Uncertainty Estimation for DETR‑based Object Detection** | 在 DETR 解码器中加入 **多组 query**（互相遮挡），一次前向即产生多套检测，提供 **空间+语义** 不确定性估计，兼顾 **Deep Ensemble** 与 **MC‑Dropout** 的效率。| Cityscapes 与 COCO 上的检测不确定性评估，推断成本仅为单次前向的 1.2 倍。 |

**趋势**：  
- **几何/光谱先验** 与 **foundation model** 的结合成为主流；  
- **无 GT** 或 **少量标注** 的自适应 fine‑tuning 方法在医学、自动驾驶等场景落地；  
- **实时性** 与 **轻量化** 仍是工业化部署的关键（如 YCDa、GroupEnsemble）。

---

### 🔥 2.2 视频生成、文本‑to‑Video 与高效推理  
**共性**：在 **Diffusion/Transformer** 为核心的生成模型上，围绕 **提示/知识蒸馏、采样加速、模型压缩** 开展；多数工作在 **保持视觉/时序质量** 的前提下，将 **推理步数** 或 **参数规模** 大幅削减。  

| 编号 | 论文标题 | 创新点 | 关键实验 |
|------|-----------|--------|----------|
| **21** | **Retrieval, Refinement, and Ranking for Text‑to‑Video Generation via Prompt Optimization and Test‑Time Scaling** | 基于 RAG 的 **3R 框架**：① 通过检索增强提示；② 使用 **Diffusion Preference Optimization** 对齐人类偏好；③ **Temporal Interpolation** 保持帧间连贯。| 在公开 T2V 基准（e.g., DreamBench）上显著提升帧质量 & 连贯性，且无需对生成器
