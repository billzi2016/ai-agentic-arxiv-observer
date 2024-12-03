# 2024-12-01 · cs.CV · Part 1/1

> 论文数：59 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑12‑01 计算机视觉（cs.CV）研究动态报告  

**本文仅依据各篇论文的标题与摘要进行归纳，未进行任何捏造或推断。**  
所有模型、数据集、方法名称均保留原英文，未作翻译。  

---

## 1. 引言  

2024 年底的 CV 领域呈现出 **“多模态‑扩散‑高效‑自监督”** 四大技术主线交叉叠加的格局。  
- **视觉语言（Vision‑Language）模型** 已从传统的检测与分类向 **跨模态、跨感官（红外、深度）** 适配迈进。  
- **扩散模型（Diffusion）** 不再是单纯的图像生成器，而被用于 **3D 重建、深度估计、去模糊、图像检测、隐私防护** 等任务。  
- **大规模视频‑语言模型** 开始尝试 **自监督、无人工标注** 的训练方式，实现了更高的时空推理能力。  
- **状态空间模型（State‑Space Model, SSM）**——尤其是 **Mamba 系列**——突破了 Transformer 的二次复杂度，成为 **大规模、低算力视觉任务** 的新底层网络。  
- **医学影像、动物生态、建筑平面等跨学科** 场景正通过 **多模态（基因表达、事件相机、语言）** 融合获得更强的表达能力。  

下面分别对这些热点方向进行系统化梳理，并在每个方向中列出涉及的论文、核心贡献、方法特点以及实验验证。

---

## 2. 热点方向概览  

### 2.1 视觉语言检测的模态适配  

| 论文 | 核心贡献 | 方法亮点 | 实验/数据集 |
|------|----------|----------|--------------|
| **[1] ModPrompt** | 首个 **视觉语言检测器**（YOLO‑World、Grounding DINO）跨红外 & 深度模态的 **视觉 Prompt** 方案，保持零样本能力。 | – 编码‑解码式视觉 Prompt<br>– 引入 **modality‑prompt decoupled residual**，推理友好<br>– 与全量微调性能相当但不破坏 zero‑shot | 红外数据集 **LLVIP、FLIR**、深度数据 **NYUv2** |
| **[8] Explaining Object Detectors via Collective Contribution of Pixels** | 依据 **Shapley 值** 与交互效应，解释目标检测器中 **像素的集合贡献**（而非单像素），覆盖定位与类别判定。 | – 游戏论视角<br>– 兼顾 **bounding‑box** 与 **class** 解释 | 多个主流检测器，多数据集对比 SOTA 解释方法 |
| **[57] BAFPN**（虽主旨为特征金字塔） | 通过 **双向特征对齐**（SPAM 与 SEAM）提升定位精度，间接帮助检测解释的可视化。 | – 全局空间对齐 + 细粒度语义对齐 | COCO‑style 检测 **DOTAv1.5** |

**共性**：这些工作都在 **提升检测模型** 的 **可解释性、跨感官适配或定位精度**，但分别从 **Prompt、游戏论解释、特征对齐** 三个角度展开。  

**值得关注的趋势**：  
- **视觉语言模型** 正被视为“统一感知后端”，其 **Prompt** 技术有望进一步推广到 **视频、3D 检测**。  
- **解释性方法** 正向 **集合贡献** 迁移，未来可能结合 **Shapley‑based attribution** 与 **大语言模型** 进行交互式解释。  

---

### 2.2 基于扩散模型的 3D 生成与重建  

| 论文 | 核心贡献 | 方法亮点 | 实验/数据集 |
|------|----------|----------|--------------|
| **[2] A Lesson in Splats** | 首次实现 **仅用 2D 监督** 训练 **3D Gaussian Splat (3DGS)** 扩散模型，使用 **teacher‑guided noisy 3D inputs**。 | – 将噪声 3D 样本与 2D 监督 **解耦**<br>– 利用 **deterministic teacher**（两种 3DGS）生成“次优”预测 | 物体级与场景级 3DGS 数据 |
| **[12] FlashSLAM** | 将 **3D Gaussian Splatting** 与快速视觉跟踪结合，实现 **实时 SLAM**，显著降低姿态估计时间。 | – 预训练特征匹配 + 点云配准（< 80 ms）<br>– 免迭代渲染，鲁棒于稀疏视角、深度噪声 | 合成与真实数据集，评估追踪精度 |
| **[41] DynSUP** | 仅凭 **两张未标定图片** 与 **无姿态信息** 完成 **动态场景的 3DGS** 重建。 | – **两视图 Bundle Adjustment** + **SE(3) 场域** 驱动的高斯训练<br>– 动态对象分块刚性化 | 合成 + 真实动态场景，超越传统静态/多视图方法 |
| **[23] ChatSplat** | 为 **3D 场景** 构建 **语言交互字段**，支持 **对象‑视角‑全局** 三层对话。 | – 视图特征令牌 + LLM 对话<br>– **Patch‑wise** 语言嵌入解耦 mask/feature<br>– **Learnable normalization** 统一语言嵌入尺度 | 多视角 3DGS 场景，交互质量评估 |
| **[24] SyncVIS** | 虽聚焦视频实例分割，但采用 **同步视频‑帧查询**，对 **时空一致性** 的建模与 3DGS 的 **视角一致** 类似。 | – 视频‑帧 query 同步<br>– 切分视频为小片段优化 | YouTube‑VIS、OVIS 数据集 |
| **[50] Ref‑GS** | 引入 **方向因子分解** 与 **球面 Mip‑grid**，实现 **2D Gaussian Splat** 的视角依赖渲染与几何恢复。 | – 方向编码 + 几何‑光照外积 | 开放场景渲染基准 |
| **[40] SAGA** | 通过 **Surface‑Aligned Gaussian** 与 **两阶段对齐**（Adhered → Detached），提升 **单目动态人物 Avatar** 的几何一致性。 | – 高效 **Walking‑on‑Mesh** 动态更新 | 动态人物 Avatar 基准 |
| **[52] FIction**（4D 交互预测） | 将 **3D 场景重建** 与 **交互意图** 融合，预测人‑物 3D 交互的 **位置与方式**。 | – 融合过去视频与 3D 场景<br>– 预测 “where & how” | EgoExo4D 数据集，30%+ 提升 |
| **[53] ESCAPE** | 采用 **anchor‑point 编码** 实现 **旋转等变形** 的 **形状补全**，适用于 **任意姿态** 3D 重建。 | – 距离‑anchor 结构 + Transformer | 多姿态 ShapeNet 等 |

**共性**：  
- **Gaussian Splatting** 成为 3D 表示的主流工具，配合 **扩散模型**、**SLAM**、**语言交互** 形成多样化生态。  
- **教师‑引导**、**噪声‑解耦**、**两视图 Bundle** 等技巧解决了 **缺少 3D 真值** 的 “数据稀缺” 问题。  

**趋势**：  
- **“2D → 3D”** 的 *跨模态扩散* 将成为 **大规模 3D 场景合成** 与 **实时重建** 的核心。  
- **语言层面的 3D 交互**（ChatSplat、FIction）预示着 **虚拟助手** 与 **沉浸式 AR/VR** 的深度结合。  

---

### 2.3 自监督/无监督视频大语言模型（Video‑LLM）  

| 论文 | 核心贡献 | 方法亮点 | 实验/数据集 |
|------|----------|----------|--------------|
| **[3] VideoSAVi** | 通过 **Self‑Critiquing → Preference Pair → DPO** 完成 **无需人工标注** 的视频‑语言对齐。 | – 生成 **self‑generated preference pairs**<br>– **Direct Preference Optimization** 迭代训练 | MVBench (+4.2%), PerceptionTest (+3.9%), EgoSchema (+6.8%) |
| **[45] Dynamic‑LLaVA** | 对 **多模态大语言模型** 引入 **Vision‑Language Context Sparsification**，在 **prefill 与 decoding** 两阶段动态裁剪视觉上下文，提升推理效率。 | – 预填阶段 75% 计算削减<br>– 解码阶段 ~50% 计算 & GPU 内存削减 | 多任务 LLM 基准，性能几乎不降 |
| **[33] Vid‑Morp** | 用 **50K+ 未标注视频** 与 **200K 伪标注** 预训练，辅以 **ReCorrect**（语义指导 + memory‑consensus）进行标签修正。 | – 两阶段伪标注优化<br>– 零‑shot 75%‑80% 接近全监督 | 视频瞬间检索基准 |
| **[51] VISTA** | 通过 **视频时空增强**（拼接、超分）生成 **长时/高分辨率** 合成指令数据 **VISTA‑400K**，提升 LMM 对长视频的理解。 | – 7 种时空合成策略<br>– 新 benchmark **HRVideoBench** | 四大长视频基准，平均 +3.3%（+6.5% on HRVideoBench） |
| **[42] Coherent Video Inpainting Using Optical Flow‑Guided Efficient Diffusion (FloED)** | 将 **光流** 融入 **Diffusion**，实现 **视频去除/填充** 的时序一致性与高效推理。 | – 双支路 flow‑恢复 + multi‑scale flow adapters<br>– 训练‑免费 latent interpolation | 视频去噪/对象移除基准，速度 & 质量双提升 |
| **[29] DIVD** | 首次把 **Video Diffusion** 用于 **去模糊**，结合 **帧间信息** 与 **时间对齐**，提升感知质量。 | – 关注 **感知指标** 超越 PSNR<br>– 细节保留更好 | 多视频去模糊数据集，SOTA 感知指标 |

**共性**：  
- **自监督/无标注** 成为 **视频‑语言模型** 的主流训练范式，使用 **模型自身输出** 生成 **preference* 或 **伪标签**。  
- **计算效率** 与 **长时序** 是突破瓶颈的关键点，**动态稀疏化**、**光流引导**、**时空增强** 等方法相继出现。  

**趋势**：  
- **“模型自评”**（Self‑Critique）与 **“伪标签自校正”** 将在 **大规模视频理解** 中占据更大比重。  
- **实时/边缘部署** 需要 **低算力大模型**（如 Dynamic‑LLaVA）与 **高效光流‑Diffusion** 的协同。  

---

### 2.4 高效视觉特征建模：Mamba 与 2D‑SSM  

| 论文 | 核心贡献 | 方法亮点 | 实验/数据集 |
|------|----------|----------|--------------|
| **[4] MambaNUT** | 使用 **Mamba（线性复杂度的 SSM）** 建立 **夜间 UAV 跟踪** 框架，辅以 **Adaptive Curriculum Learning (ACL)**。 | – 单流 Vision‑Mamba + template‑search耦合<br>– 两层 curriculum：采样 scheduler + loss scheduler | 多个夜间 UAV 跟踪基准，SOTA 且计算成本更低 |
| **[10] 2DMamba** | 将 **Mamba** 拓展至 **二维图像**，提出 **2D‑selective SSM** 与 **硬件感知算子**，在 **WSI** 与 **自然图像** 上均提升。 | – 兼顾 **空间连续性** 与 **线性复杂度**<br>– 与 **VMamba** 结合提升语义分割、分类 | 10+ WSI 与 ADE20K、ImageNet，AUC/IoU/Acc 均提升 |
| **[37] AlignMamba** | 为 **多模态融合** 引入 **局部 token‑level 对齐（Optimal Transport）** 与 **全局分布对齐（MMD）**，再送入 Mamba 主干。 | – **Local‑Cross‑Modal Alignment** + **Global‑Cross‑Modal Loss**<br>– 兼容 **完整 / 缺失** 模态 | 多模态融合基准，显著提升 |
| **[38] Particle‑based 6D Object Pose Estimation** | 使用 **point‑cloud Diffusion**（非图像）与 **SE(3)‑equivariant latent**，在 **LinEMOD** 上实现高效多假设采样。 | – 仅点云，无需图像后处理<br>– 两种粒子选择策略（无需额外训练） | LinEMOD，竞争性表现 |
| **[55] Token Cropr** | 通过 **auxiliary prediction heads** 学习 **任务相关 token 重要性**，训练后可直接删除，获得 1.5‑4× 加速。 | – End‑to‑end token 选择<br>– 多任务（分类、分割、检测、实例分割）通用 | ADE20k 语义分割 2× 速，同等性能 |
| **[31] Memories of Forgotten Concepts** | 虽聚焦概念擦除，但发现 **latent 种子** 能重建被删除概念，暗示 **扩散潜在空间**
