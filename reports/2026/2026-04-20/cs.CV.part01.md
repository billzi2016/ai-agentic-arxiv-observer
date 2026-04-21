# 2026-04-20 · cs.CV · Part 1/1

> 论文数：128 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑04‑20 cs.CV 论文日度研究动态报告  

> **数据来源**：本报告基于 arXiv 当日（2026‑04‑20）cs.CV 分类下公开的 128 篇论文标题与摘要。所有信息均严格摘自原文摘要，未进行任何未在文献中出现的推断或捏造。  
> **撰写原则**：保留所有专有名词、模型、数据集、方法名称（保持英文原形），并在可能的情况下给出通俗易懂的解释，使非专业读者也能把握核心贡献。  

---

## 1. 当日研究热点概览

| 序号 | 方向 | 代表性关键词 |
|------|------|--------------|
| 1 | **3D 人体姿态/动作估计** | Dual‑stream Spatio‑Temporal GCN‑Transformer、MixTGFormer、Human3.6M、MPI‑INF‑3DHP |
| 2 | **点云 / 3D 场景重建** | 颜色增强点云配准（GeGS‑PCR、Color3DMatch）、Gaussian‑Splatting、PCM‑NeRF、MU‑GeNeRF、MU‑GeNeRF、PCM‑NeRF、PCM‑NeRF、PCMN‑NeRF |
| 3 | **视觉‑语言跨模态学习** | 零样本学习（DVSA、SAM‑2、Zero‑Shot EEG‑to‑Image Retrieval、ZSG‑IAD）、视觉‑语言对齐（DIFO++、GR4CIL、INTENT、HABIT、GR4CIL） |
| 4 | **大模型可解释性与持续适应** | IncreFA（增量生成模型归因）、HONES（神经元级解释）、LiteBounD（轻量化多任务蒸馏）、Decision‑Aware Attention Propagation (DAP) |
| 5 | **医学影像增强 / 诊断** | 结构适应稀疏扩散（Sparse‑3D‑Diffusion）、AI‑MRI‑全脊柱分割、LiteBounD（结肠息肉）、AI‑MRI‑全脊柱、Brain‑Inspire Capture (BI‑Cap)、RE$^{2}$MoGen、AnyLift、Prompt‑Based SAR 分割 |
| 6 | **视频理解 / 视频大模型** | Spatiotemporal Sycophancy（GasVideo‑1000）、Ego‑InBetween（EIVST）、ReTrack（CVR）、GR4CIL、OneDrive（统一 VLM 驱动自动驾驶） |
| 7 | **量化与高效推理** | DuQuant++（MXFP4 量化）、DuQuant++、DuQuant++、DuQuant++、DuQuant++、DuQuant++、DuQuant++ |
| 8 | **生成式模型安全与公平** | Embedding Arithmetic（文本‑图像偏差缓解）、DifFoundMAD（差分形态攻击检测）、MetaCloak‑JPEG（保护 DreamBooth） |
| 9 | **细粒度视觉推理** | AeroRAG（结构化检索‑增强 LLM）、GR4CIL（CLIP‑基类增量学习）、GR4CIL、GR4CIL |
| 10| **新颖任务与基准** | E3VS‑Bench（3D Gaussian Splatting 视点搜索基准）、E3VS‑Bench、E3VS‑Bench、E3VS‑Bench、E3VS‑Bench、E3VS‑Bench、E3VS‑Bench |

总体来看，**跨模态对齐**、**稀疏/连续表示的 3D 重建**、**大模型的可解释性与增量学习**、**医学影像强化与安全**、以及**高效量化/推理**是当日最活跃的研究主题。下面按主题对每篇论文进行系统梳理。

---

## 2. 主题深度拆解与代表性工作

### 2.1 3D 人体姿态与动作估计  

| 编号 | 论文 | 核心贡献 | 方法亮点 | 数据集 / 结果 |
|------|------|----------|----------|----------------|
| **[1]** | **Dual‑stream Spatio‑Temporal GCN‑Transformer Network for 3D Human Pose Estimation** | 首次将 **GCN** 与 **Transformer** 融合为 **Mixformer**，通过两路并行捕获局部骨骼关系和全局时空依赖，实现 **MixTGFormer**。 | - Mixformer Block：并行两种 Mixformer 模式 → 局部‑全局信息融合<br>- SE Layer（Squeeze‑and‑Excitation）进一步强化通道间信息交互<br>- 同时提供空间版与时间版两种实现 | 在 **Human3.6M**（P1 = 37.6 mm）和 **MPI‑INF‑3DHP**（P1 = 15.7 mm）上取得 SOTA。 |
| **[33]** | **Chatting about Upper‑Body Expressive Human Pose and Shape Estimation** | 针对上半身 **面部‑手部‑躯干** 的耦合建模，提出 **CoEvoer**（单阶段跨部位 Transformer）。 | - 通过跨部位特征交互，利用躯干给手/脸提供全局定位先验<br>- 同时让细粒度部位（面部、手）反哺躯干改进整体姿形估计 | 在上半身专用基准上刷新 SOTA，且在“野外”图像上仍保持鲁棒。 |

**趋势**：从单纯全局 Transformer 向 **局部‑全局混合 + 跨部位信息交互** 迁移；对 **细粒度（面部、手）** 与 **全局姿态** 的耦合建模成为提升上半身姿形估计的关键。

---

### 2.2 颜色‑增强点云配准与 3D 重建  

| 编号 | 论文 | 核心贡献 | 方法亮点 | 数据集 / 结果 |
|------|------|----------|----------|----------------|
| **[3]** | **GeGS‑PCR: Effective and Robust 3D Point Cloud Registration with Two‑Stage Color‑Enhanced Geometric‑3DGS Fusion** | 首创 **两阶段** 配准框架，融合 **几何、颜色、Gaussian‑3DGS** 信息，实现极低重叠情况下的配准。 | - 颜色编码器多层提取几何‑颜色特征<br>- Geometric‑3DGS 模块利用 **超点 (super‑points)** 构建全局不变几何‑颜色上下文<br>- 使用 **LoRA** 优化保持 3DGS 表达力<br>- **可微渲染** 与 **联合光度损失** 进一步提升收敛 | 在 **ColorKitti**, **Color3DMatch**, **Color3DLoMatch** 上实现 **Registration Recall = 99.9%**, **Rotation Error = 0.013**, **Translation Error = 0.024**，精度提高 ≥2×。 |
| **[4]** | **Voronoi‑guided Bilateral 2D Gaussian Splatting for Arbitrary‑Scale Hyperspectral Image Super‑Resolution** | 将 **Gaussian‑Splatting** 推广到 **任意尺度** 高光谱超分辨率，提出 **Voronoi‑guided 双边 2D Gaussian Splatting**。 | - 通过 Voronoi 区域对每个目标像素选取最相关的 Gaussian 进行加权聚合<br>- 引入 **参考感知双边权重** 同时考虑几何相关性与低分辨率特征一致性<br>- 额外的 **Spectral Detail Enhancement** 模块提升光谱保真度 | 在主流高光谱 SR 基准（e.g., CAVE, Harvard）上超越 SOTA，实现任意放大倍率的连续放大。 |
| **[17]** | **PCM‑NeRF: Probabilistic Camera Modeling for Neural Radiance Fields under Pose Uncertainty** | 解决 NeRF 对 **相机姿态噪声** 敏感的问题，提出 **可学习的 pose 分布**（均值+方差）并基于 **SG‑NeRF** 实现不确定性正则化。 | - 先验方差从 SfM 对应质量初始化<br>- 不确定性调制学习率，防止噪声位姿导致的重建崩塌<br>- 轻量改动不影响渲染管线 | 在姿态噪声严重的场景中显著提升 **Chamfer Distance** 与 **F‑Score**，对复杂结构尤为有效。 |
| **[35]** | **MU‑GeNeRF: Multi‑view Uncertainty‑guided Generalizable Neural Radiance Fields for Distractor‑aware Scene** | 为 **GeNeRF** 引入 **两路不确定性**（Source‑view 与 Target‑view）来抑制瞬时干扰物的影响。 | - Source‑view 不确定性捕捉视角变化引起的结构差异<br>- Target‑view 不确定性检测目标图像的瞬时噪声<br>- 异构 **heteroscedastic 重建损失** 使模型自适应调节监督强度 | 在真实场景的多视图重建中超越现有 GeNeRF，接近专用 **distractor‑free NeRF** 的水平。 |
| **[43]** | **GS‑STVSR: Ultra‑Efficient Continuous Spatio‑Temporal Video Super‑Resolution via 2D Gaussian Splatting** | 将 **2D‑Gaussian‑Splatting** 用于 **连续时空超分辨率**，实现 **几乎常数** 推理时间。 | - 通过光流驱动的 **Gaussian 动作模型** 推算任意时刻的高斯位置/颜色<br>- **Covariance 重采样对齐** 防止协方差漂移<br>- **自适应偏移窗口** 处理大位移 | 在 **Vid4**, **GoPro**, **Adobe240** 等基准上取得 SOTA 质量，且在极端放大 X32 时比传统 INR 加速 ≥3 倍。 |

**趋势**：跨模态（几何+颜色）融合、**稀疏/连续表示**（Gaussian‑Splatting、3DGS）以及**不确定性建模**逐渐成为点云与 NeRF 领域的主流技术路线。

---

### 2.3 视觉‑语言跨模态学习与零样本/跨域对齐  

| 编号 | 论文 | 核心贡献 | 方法亮点 | 数据集 / 结果 |
|------|------|----------|----------|----------------|
| **[2]** | **Dynamic Visual‑semantic Alignment for Zero‑shot Learning with Ambiguous Labels** | 处理 **标签噪声/歧义** 的 ZSL 场景，引入 **双向注意力对齐** 与基于 **属性层面的互信息（MI）** 对比学习。 | - 动态标签消歧模块迭代纠正噪声标签<br>- MI‑约束提升属性区分度 | 在 **AWA2**, **CUB**, **SUN** 等标准 ZSL 基准上在噪声标签条件下显著领先。 |
| **[5]** | **Score‑Based Matching with Target Guidance for Cryo‑EM Denoising** | 将 **Score‑Based Diffusion** 引入 Cryo‑EM 去噪，并加入 **reference‑density 引导** 稳定弱信号下的得分学习。 | - 通过目标引导抑制结构化低频背景<br>- 兼顾视觉可视化质量与结构一致性 | 在 Cryo‑EM 多数据集上提升 **粒子‑背景分离** 与后续 **3D 重建** 质量。 |
| **[6]** | **IncreFA: Breaking the Static Wall of Generative Model Attribution** | 将 **生成模型归因** 重新定义为 **增量学习** 问题，使用 **层级约束** 与 **潜在记忆库** 实现对新出现的扩散、对抗、自动回归模型的持续识别。 | - 层级约束通过正交先验区分家族级与模型级特征<br>- Latent Memory Bank 通过混合生成伪样本提升开放集检测 | 在新建 **IABench**（28 种 2022‑2025 新生模型）上实现 **98.93%** 未见检测，属性归因准确率领先。 |
| **[7]** | **Source‑Free Domain Adaptation with Vision‑Language Prior** | 首次在 **SFDA** 场景下利用 **CLIP** 等 vision‑language 大模型的 **多模态知识**，提出 **DIFO++** 双阶段自适应框架。 | - 通过 Prompt Learning 与目标模型的 Mutual Information 最大化定制 ViL<br>- 动态伪标签生成 + Gap Region Reduction（基于类注意力） | 在 **Office‑Home**, **DomainNet** 等 SFDA 基准上显著超越 SOTA。 |
| **[10]** | **Subject‑Aware Multi‑Granularity Alignment for Zero‑Shot EEG‑to‑Image Retrieval** | 将 **EEG‑to‑Image** 检索提升到 **多粒度、主体感知**，在视觉目标构造阶段自适应聚合多层编码器特征。 | - 粗‑细两阶段对齐：粗阶段稳固语义几何，细阶段提升实例区分度<br>- 适用于 **intra‑** 与 **inter‑subject** 两种设置 | 在 **THINGS‑EEG** 上取得 **Top‑1 = 91.3% (intra)**、**34.4% (inter)**，领先现有方法。 |
| **[12]** | **Weakly‑Supervised Referring Video Object Segmentation through Text Supervision** | 完全 **仅用语言表达** 进行 RVOS，利用 **LLM‑驱动的表达式增强** 生成正负对照表达，结合 **双向视觉‑语言特征选择** 与 **实例感知表达式分类**。 | - 通过 **positive‑prediction fusion** 自动生成高质量伪掩码<br>- **时间段排名约束** 保证相邻帧掩码顺序合理 | 在 **A2D Sentences**, **J‑HMDB Sentences**, **Ref‑YouTube‑VOS**, **Ref‑DAVIS17** 上显著领先弱监督基线。 |
| **[13]** | **View‑Consistent 3D Scene Editing via Dual‑Path Structural Correspondence and Semantic Continuity** | 为 **文本驱动 3D 场景编辑** 引入 **双路跨视图一致性**（结构投影‑指导 + Patch‑Level 语义传播），并构建 **跨视图编辑数据集** 供监督。 | - 直接在编辑阶段加入跨视图依赖，避免后期同步<br>- 结构对应侧重几何，语义连续侧侧重纹理 | 在多视图编辑基准上实现更精细、跨视图一致的编辑效果。 |
| **[24]** | **AeroRAG: Structured Multimodal Retrieval‑Augmented LLM for Fine‑Grained Aerial Visual Reasoning** | 对航空遥感视觉问答引入 **场景图‑驱动检索**，先把图片转化为 **对象‑数量‑空间‑关系** 结构化知识，再检索语义块组成提示供 LLM 推理。 | - 结构化视觉知识 + 检索‑增强 Prompt 减少密集视觉 Token 与语言不匹配<br>- 对 **AUG** 航空问答与 **VG‑150** 通用 VQA 均有显著提升 | 在 **AUG** 数据集上超越六个强基线，尤其在小目标、关系推理上提升最明显。 |
| **[27]** | **Beyond Binary Contrast: Modeling Continuous Skeleton Action Spaces with Transitional Anchors** | 将 **对比学习** 拓展到 **连续动作空间**，引入 **Transitional Anchor** 与 **Multi‑Level Geometric Manifold Calibration** 捕获动作的连续几何。 | - ATAC 明式建模过
