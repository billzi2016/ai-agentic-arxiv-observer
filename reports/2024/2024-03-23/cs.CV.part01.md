# 2024-03-23 · cs.CV · Part 1/1

> 论文数：36 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑03‑23 计算机视觉（cs.CV）研究动态报告  

> **报告说明**  
> - 本报告全部依据摘要原文撰写，未对内容进行臆测或补充。  
> - 为方便阅读，依据研究主题对 36 篇论文进行归类，并在每一类下先给出共性概括，再逐篇说明核心贡献、技术要点、实验设置及主要结果。  
> - 章节标题采用 **中文**，专有名词、模型名称、数据集名称等均保留原英文形式。  
> - 兼顾学术深度与科普可读性，力求让非专业读者也能把握每项工作的创新点与实际意义。  

---

## 一、热点方向总览  

| 方向 | 代表性论文 | 研究动因 | 主要技术趋势 |
|------|-----------|----------|---------------|
| **1. 驾驶/车载视觉感知** | [1] IVGaze、[9] SUP‑NeRF、[11] PNAS‑MOT、[16] Radar‑Image Fusion Depth、[18] STMD‑Tracker、[32] MapTracker | 自动驾驶对 **高精度、实时** 的感知需求日益提升，尤其在 **低光、雾天、稀疏传感** 等恶劣环境下。 | • 多模态融合（图像+雷达）<br>• 统一姿态估计 & NeRF 重建<br>• 轻量化 Neural Architecture Search (NAS)<br>• 记忆‑图结构捕获时空信息 |
| **2. 多模态/视觉‑语言交叉** | [5] VLN（Temporal‑Spatial Object Relations）、[14] Few‑shot VRD Relational Learning、[21] VLM‑CPL、[33] IllusionVQA、[22] Centered Masking (GLIP) | 大语言模型与视觉模型的融合正在改变 **检索、问答、导航、医学解释** 等任务的范式。 | • 通过 **图卷积 / Cross‑Attention** 建模对象关系<br>• 结合 **视觉空间先验** 与 **语言提示** 生成高质量伪标签<br>• 任务‑特定遮蔽或中心化掩码提升预训练效率 |
| **3. 隐式神经表示 & 生成式模型** | [3] DS‑NeRV、[8] Gaussian‑in‑the‑Wild (GS‑W)、[9] SUP‑NeRF、[25] Diffusion QR、[28] X‑Portrait、[17] In‑Context Matting | 传统像素‑wise 编码已难以满足 **高分辨率、长时序** 的重建与编辑需求。 | • 将 **静态/动态码分离**（DS‑NeRV）<br>• 使用 **3D Gaussian 点云** 进行稀疏、可编辑的渲染（GS‑W）<br>• 结合 **Diffusion + ControlNet** 实现可控生成 |
| **4. 人体/动物运动建模** | [6] SSTFormer (Zebrafish)、[10] CATMO (Contact‑aware Text‑to‑Motion)、[26] LDP (Perturbation Prediction) | 从 **行为科学** 到 **交互动画**，对 **时空关联** 与 **物理约束** 的建模日益重要。 | • **Transformer‑CNN** 融合捕获关节时空相关性<br>• **双 VQ‑VAE** 解耦动作与接触信息<br>• 引入 **显式微分物理** 提升对突发外力的预测 |
| **5. 轻量化/增量学习与自监督** | [12] iDAT、[13] F‑OAL、[27] SSL‑Backdoor Mitigation、[20] OFB (Vision‑Transformer Compression) | 受限算力的边缘设备需要 **高效微调**、**低内存** 与 **鲁棒安全** 的学习方案。 | • **Adapter‑Distillation** 双向知识注入<br>• **前向递归最小二乘** 替代反向传播<br>• **一次性重要性‑稀疏搜索** (OFB) 大幅降低搜索代价 |
| **6. 数据标注、主动学习与可解释性** | [2] Active Learning for Animal Species, [4] Saliency‑Map Inconsistencies, [34] WaterMark Detection, [31] Deep Domain Adaptation for Eye‑Tracking | 大规模标注成本高，模型可信度受限，需要 **主动标注、无监督检测与解释** 手段。 | • **主动学习循环** 缓解跨域标注瓶颈<br>• 通过 **可视化不一致性分析** 揭示 XAI 局限<br>• **黑盒水印检测** 通过偏移学习实现无标注检测 |

---

## 二、代表性方向深度剖析  

### 1. 车载/自动驾驶感知  

#### 1.1 统一姿态估计与 NeRF 重建 —— **SUP‑NeRF**   
- **问题**：单目 3D 重建常受**尺度‑深度歧义**影响，且依赖外部 3D 检测器，导致跨域泛化差。  
- **创新**：  
  - **Decoupled Dimension & Pose**：先估计目标尺寸（解决尺度歧义），再在 **Camera‑Invariant Projected‑Box** 表示上进行姿态细化。  
  - **统一框架**：Pose 估计器嵌入对象‑centric NeRF，省去外部检测器。  
- **实验**：在 **nuScenes** 上实现 SOTA 重建与姿态精度；在 **KITTI**、**Waymo** 上跨数据集误差下降 **≈50%**。  
- **意义**：为单目 3D 感知提供 **跨域、端到端** 的解决方案，降低感知堆叠的系统复杂度。

#### 1.2 多模态目标跟踪的轻量化搜索 —— **PNAS‑MOT**  
- **问题**：多模态（摄像头+雷达等）跟踪模型往往“深且慢”，难以部署在车载 Edge 端。  
- **创新**：  
  - 使用 **Pareto Neural Architecture Search** 同时优化 **精度 ↔ 延迟**。  
  - 引入 **多模态特征融合**（图像 + 雷达）提升鲁棒性。  
- **结果**：在 Edge 设备上实现 **低于 30 ms** 的端到端延迟，且保持竞争的 MOTA／IDF1。  
- **趋势**：NAS 与多模态融合正在成为 **实时车载感知** 的主流路径。

#### 1.3 点云单目标跟踪的时空记忆 —— **STMD‑Tracker**  
- **技术要点**：  
  - **4D 多帧图卷积**：空间 KNN 与时间 1D 卷积分离，捕获短期运动变化。  
  - **双向跨帧记忆**：融合 **未来帧** 与 **合成过去帧** 信息，防止漂移。  
  - **高斯可靠性遮罩** + **对象感知抽样**：降低相似物体或遮挡产生的干扰。  
- **性能**：在 **KITTI**, **NuScenes**, **Waymo** 上显著超越现有基准，尤其在遮挡场景下漂移率下降 **>30%**。  
- **应用**：适用于自动驾驶中对 **动态障碍物** 的连续追踪。

#### 1.4 车载深度估计的 Radar‑Image 融合 —— **Depth Estimation fusing Image and Radar**  
- **挑战**：雷达稀疏测距的 **垂直方向不确定性** 使得卷积特征被错误传播。  
- **解决方案**：  
  - **像素级条件**：仅用图像特征进行卷积，随后在每像素处用雷达深度 **调制**（conditioning）特征。  
  - **方向筛选**：利用训练阶段的 LiDAR 可靠标注，仅学习 **可能正确的雷达方向**，抛弃噪声方向。  
- **效果**：在公开数据集上定量提升 **RMSE/MAE**，并在视觉上显著减少 “雷达噪点” 产生的伪影。  

#### 1.5 高分辨率向量 HD‑Mapping —— **MapTracker**  
- **思路**：将 **持续映射** 视为 **跟踪** 任务，维护 **Raster 与 Vector 两类潜在记忆**（BEV 栅格与道路要素向量）。  
- **关键**：  
  - **Stride‑Memory Fusion**：按距离步长挑选记忆子集，提升时空一致性。  
  - **查询传播**：通过跟踪历史要素实现跨帧 geometry 解码。  
- **结果**：在 **nuScenes** 与 **Agroverse2** 上分别提升 **8%**（传统 mAP）和 **19%**（一致性指标）以上。  

> **小结**：车载感知正从单一视觉向 **多模态、时空记忆、轻量化搜索** 迁移，核心技术围绕 **Transformer/Graph‑Conv**、**跨域姿态统一** 与 **稀疏传感融合** 展开。

---

### 2. 视觉‑语言（Vision‑Language）跨模态智能  

#### 2.1 语言驱动导航 —— **Temporal‑Spatial Object Relations for VLN**  
- **核心**：在 **Vision‑Language Navigation (VLN)** 中显式建模 **Temporal Object Relations (TOR)** 与 **Spatial Object Relations (SOR)**。  
- **实现**：  
  - **跨时注意力**（Cross‑Attention）捕获沿轨迹的对象关联，克服传统 GCN 的浅层限制。  
  - **全视角对象图**（基于全部视角观测）解决外部数据集与实际导航环境的分布差异。  
  - **Turning Back Penalty (TBP)**：惩罚重复访问，显著降低了导航路径长度。  
- **实验**：在 **REVERIE**, **SOON**, **R2R** 上均取得 **显著的 SPL/SR 提升**。  

#### 2.2 少样本文档关系抽取 —— **Towards Human‑Like Machine Comprehension**  
- **任务**：从 **Visually‑Rich Documents (VRDs)** 中抽取 **Key‑Value** 关系，且只提供 **few‑shot** 示例。  
- **创新**：  
  - **Tri‑plane 投影**（在 3D 中定义三平面并把 gaze 投影）用于空间先验。  
  - **变分框架 + 2‑D 空间先验**：在潜在空间中引入 **空间上下文**，使模型对未见关系具备更好泛化。  
- **数据**：构建 **两套 few‑shot 基准**（基于已有监督数据集）供社区使用。  
- **结果**：在所有基准上均超过现有少样本方法，尤其在 **5‑shot** 场景下提升 **≈8%** 的 F1。  

#### 2.3 零标签病理图像分类 —— **VLM‑CPL**  
- **动因**：病理图像标注成本高，亟需 **无需人工标注** 的分类方案。  
- **方法概览**：  
  - **Zero‑shot 生成 pseudo‑labels**：利用预训练 **Vision‑Language Models (VLM)** 的提示式推断（多视角增强）得到 **Prompt‑Based** 伪标签并估计不确定性。  
  - **特征‑Based 聚类**：在 VLM 特征空间做 **样本聚类**，得到 **Feature‑Based** 伪标签。  
  - **Prompt‑Feature 共识**：仅保留两类伪标签**一致**的样本进行 **High‑confidence Cross Supervision**。  
  - **开放式提示**：过滤 Whole‑Slide 中的无关补丁，提高训练样本质量。  
- **实验**：在 **5** 个公开病理数据集上，Patch‑level 与 Slide‑level 分类均比单纯 zero‑shot 提升 **≈12%**，并超过多数噪声标签学习基线。  

#### 2.4 视觉语言模型的极限 —— **IllusionVQA**  
- **贡献**：构建 **IllusionVQA** 数据集，收录光学错觉与难以解释的图像，提供 **Comprehension** 与 **Soft‑Localization** 两类多选 VQA 任务。  
- **测试**：使用 **GPT‑4V**、**Gemini‑Pro** 等先进 VLM 进行 4‑shot 与 Chain‑of‑Thought 推理。  
- **发现**：  
  - GPT‑4V 在理解任务上仅 **62.99%** 正确，远低于人类 **91%**。  
  - ICL 与 CoT 在定位任务上表现尤差，Gemini‑Pro 在已提供示例的情况下仍难定位幻觉关键点。  
- **意义**：展示了当前 VLM 在 **非自然、违背常识的视觉输入** 前的认知缺陷，为进一步提升 VLM 的“常识推理”指明方向。  

#### 2.5
