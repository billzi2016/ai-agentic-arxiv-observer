# 2025-03-20 · cs.CV · Part 1/1

> 论文数：119 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑03‑20 cs.CV 领域每日研究动态报告  
（共 119 篇论文，全部摘要已完整解读，以下内容严格依据摘要撰写，未出现的内容坚决不加入）

---

## Ⅰ. 本日热点方向概览  

| 序号 | 方向 | 代表性论文（标题） | 关键技术关键词 |
|------|------|-------------------|----------------|
| 1 | **图像合成 / 对象摆放** | GraPLUS: Graph‑based Placement Using Semantics for Image Composition | scene graph、GPT‑2、语义嵌入、边‑感知 GNN |
| 2 | **显式/隐式 3D 重建与动态场景** | OffsetOPT、BARD‑GS、VideoRFSplat、Dynamic Point Maps、3D Gaussian Splatting 相关系列、Dynamic‑Point‑Maps、4D Gaussian Splatting SLAM | 无法使用法线、显式三角面、图像去模糊、相机姿态联合建模、时空图、4D GS |
| 3 | **视频帧插值、时序生成** | EDEN、MiLA、MagicMotion、PoseTraj、STOP、MASH‑VLM、VideoLLM DSGG、Agentic Keyframe Search | 扩散‑Transformer、时序注意、姿态‑感知、动态提示、跨模态视频理解 |
| 4 | **医学影像生成、诊断与增强** | RL4Med‑DDPO、UMIT、CausalCLIPSeg、UniCoRN、Jasmine、RL4Med‑DDPO、Endo3DAC、RL4Med‑DDPO（重复） | Vision‑Language Foundation Model、强化学习、语义对齐、统一多任务 VLM、Stable Diffusion、Self‑supervised 深度估计 |
| 5 | **Vision‑Language 大模型评估 & 基准** | AutoDrive‑QA、A Vision Centric Remote Sensing Benchmark、TruthLens、REVAL、OpenMIBOOD、DocVideoQA、RSMMVP、PromptHash、OSLoPrompt、REVAL、跨模态大模型安全评估 | 多选题基准、遥感图像、DeepFake 解释、可靠性/价值评估、OOD 检测、文档视频问答 |
| 6 | **图像去噪 / 超分 / 重建（传统/深度）** | DFENet（Frequency Enhancement for Image Demosaicking）、DnLUT、SaMam、SGGLC‑Net、Binarized Mamba‑Transformer、Single‑Image‑Iterative Subject‑driven Generation、Haze/Blur‑鲁棒 | 频域增强、查找表、状态空间模型、分层注意、二值化 Transformer、伪标签 |
| 7 | **隐私保护、鲁棒性及安全** | Computation‑Efficient and Recognition‑Friendly 3D Point Cloud Privacy Protection、No Thing, Nothing、TruthLens、Don’t Fight Hallucinations、Do Visual Imaginations Improve VLN Agents、RL4Med‑DDPO（安全性） | Flow‑GMM、角度相似 loss、对抗评估、深度伪造可解释性 |
| 8 | **扩散模型加速、压缩、专家路由** | BlockDance / BlockDance‑Ada、Acc3D、Expert Race、Race‑DiT、SwD、EDiT、MiLA、Expert Race、Race‑DiT、AV‑Quant (VidKV) | 结构相似特征重用、边‑一致性、Mixture‑of‑Experts、尺度‑蒸馏、KV 缓存量化 |
| 9 | **多模态检索、跨模态对齐** | PromptHash、Cross‑Modal Attention Fusion (DIMAF)、GAIR、DynamicVis、MapGlue、Cross‑modal Sparse Video LLM Encoding、Hybrid‑Level Instruction Injection (HICom) | Affinity‑Prompt、空间‑时间注意、地理对齐、稀疏 Token、视频压缩 |
| 10 | **数据集 / 基准新构建** | LineSet37、MetaRestore、DocVideoQA、M2N2V2、M2N2V2、MarkushGrapher、M2N2V2、M2N2V2、ChartCoF、NuiScene、DeepSalmon、OpenMIBOOD、U‑MS‑CLIP、Llama3‑MS‑CLIP、MANGA‑VA，等 | 高频/细粒度、开放‑词汇、伪标签、合成 → 真实跨模态评测 |

> **总体趋势**：  
> 1️⃣ **跨模态大模型 + 精细语义约束**（RL + VLM、语义‑一致 loss、跨模态注意）正从“仅仅把视觉特征投射到语言空间”向 “语言指导视觉细粒度生成/对齐”。  
> 2️⃣ **显式几何与扩散模型深度融合**（OffsetOPT、Gaussian Atlas、Gaussian‑Graph）让 2D‑扩散模型能够直接生成或重建 3D 内容。  
> 3️⃣ **安全、可解释、可靠性评估**（AutoDrive‑QA、多项选择基准、TruthLens、REVAL、OpenMIBOOD）正在成为 VLM/VLM‑Video 研发的必备环节。  
> 4️⃣ **轻量化与推理加速**（BlockDance、VidKV、EDiT、DnLUT、Binarized Mamba‑Transformer）在边缘、移动端部署上取得突破。  
> 5️⃣ **大规模、多样化基准驱动**（LineSet37、MetaRestore、DocVideoQA、RSMMVP、MapData、ChartCoF）为算法改进提供了更细致的评测信号。

---

## II. 代表性工作深度解析（逐篇）

> 为方便阅读，本文把 **相近技术路线** 划分为若干子主题，对每篇论文给出 **核心贡献、技术亮点、实验任务/数据集以及关键实验结果**，并在同一子主题下标出 **创新点的差异**。

### 1️⃣ 图像合成与语义‑驱动对象摆放  

| 编号 | 核心贡献 | 方法细节 | 实验与结果 |
|------|----------|----------|------------|
| **[1] GraPLUS** | 首次将 **scene graph** 与 **大语言模型（GPT‑2）** 融合，实现 **语义‑感知的对象放置**。 | - 使用预训练 scene‑graph 模型抽取节点/边标签<br>- 通过 GPT‑2 将标签转成丰富语义嵌入<br>- 边‑感知 GNN 捕获结构化关系<br>- 跨模态注意对齐语义嵌入与图像特征<br>- 多目标一致性约束的多目标训练 | 在 **OPA** 数据集上 **placement accuracy 92.1%**，**FID 28.83**，相较 SOTA 提升 **8.1%**；人类调研 964 条样本中偏好率 **52.1%**（显著领先）|

**趋势**：从单纯的视觉特征到 **图结构 + 语言模型** 的联合表示；未来可能向 **图‑语言‑视觉三模态统一学习** 方向演进。

---

### 2️⃣ 显式/隐式 3D 重建与动态场景建模  

| 编号 | 任务 | 方法概览 | 关键创新 | 实验验证 |
|------|------|----------|----------|----------|
| **[2] OffsetOPT** | **无法使用法线的显式表面重建**（点云→三角网） | 两阶段：① 训练网络直接预测局部三角面；② 对新点云进行 **per‑point offset** 优化 | - 摒弃传统 implicit‑→‑marching‑cubes 流程<br>- 通过 **offset 优化** 保持局部几何一致性<br>- 尤其保留尖锐特征 | 在小型形状及大尺度开放表面基准上超过 SOTA，细节保持显著提升 |
| **[9] BARD‑GS** | **动态场景 Gaussian Splatting**（处理相机+对象运动导致的 blur） | ① 相机运动去模糊模块 ② 对象运动去模糊模块 | - 将 blur 分解为 **camera‑blur** 与 **object‑blur**，分别建模<br>- 收集真实 motion‑blur 动态数据集 | 与前沿动态 3D‑GS 方法相比显著提升渲染质量，尤其在高 blur 区域 |
| **[12] VideoRFSplat** | **文本 → 3D‑Gaussian Splatting**（支持任意相机姿态） | 双流架构：<br>1) **pose generation** ；2) **video generation**；采用 **asynchronous sampling**（先 denoise pose） | - 解耦 pose 与图像模态，降低训练不稳定性<br>- 多大型真实数据集 (RealEstate10K, MVImgNet, DL3DV‑10K, ACID) 进行微调 | 超越依赖后期 **score‑distillation** 的方法，直接生成高质量 3DGS |
| **[18] Dynamic Point Maps (DPM)** | 将 **点图** 扩展到 **4D**（动态） | 归纳 4 种时空参考（static‑view, dynamic‑view, …）并在网络中统一预测 | - 通过 **最小子集** 实现动态点云、场流、对象追踪等任务<br>- 统一 **单网络** 多任务 | 在视频深度、动态点云、3D scene‑flow、目标追踪基准上实现 SOTA |
| **[98] 4DGS‑1K** | **1000+ FPS 动态 Gaussian 渲染** | 两大冗余：① 短寿命 Gaussians → **Spatio‑Temporal Variation Score** 剪枝；② 渲染时只保留 **活跃 Gaussians** | - 存储压缩 41×，渲染加速 9×，视觉质量几乎不降 | 对比 vanilla 4DGS，保持相似 PSNR/SSIM，显著提升实时性 |
| **[116] 4D Gaussian Splatting SLAM** | **RGB‑D 序列下的 4D‑GS 同时定位 + 建图** | ① 自动生成运动 mask 划分 static/dynamic<br>② 静态与动态 Gaussian 集分离，动态使用稀疏控制点 + MLP 学习变换<br>③ 2D 光流重建辅助动态约束 | - 兼顾 **SLAM** 与 **动态场景渲染**，首次全局一致 4D‑GS | 在真实动态室内序列上实现鲁棒相机追踪 + 高质量视图合成 |
| **[33] Learning 3D Scene Analogies** | **跨场景关系映射**（类比） | 神经上下文场景图 (Neural Contextual Scene Maps) 生成 **描述子场**，粗‑细两阶段对齐得到 **scene‑level map** | - 目标为 **smooth scene‑level maps**，非单点对应<br>- 支持轨迹迁移、对象重排等机器人/AR 应用 | 在室内场景中成功迁移轨迹和物体布局，展示可迁移性 |
| **[23] Reconstructing In‑the‑Wild Open‑Vocabulary Human‑Object Interactions** | 从单图重建 **3D HOI**，开放词汇 | 建立 **Open3DHOI** 数据集（2.5k+ 3D HOI），提出 **Gaussian‑HOI optimizer** 完成接触区学习 | - 兼容开源 2D HOI 数据集的 3D 重建<br>- 引入新任务 (3D HOI 细化) | 将 2D HOI 迁移至 3D，提供未来 3D HOI 基准 |
| **[22] Repurposing 2D Diffusion Models with Gaussian Atlas** | 将 **2D Diffusion** 用于 **3D 生成** | **Gaussian Atlas**：在 2D 网格上装配稠密 2D‑Gaussian，微调 2D diffusion 生成 3D‑Gaussian<br>- 建立 **GaussianVerse**（205k 3D‑Gaussian 对象）| - 通过 **2D → 3D flatten** 的方式实现跨域迁移 | 证明 2D diffusion 能生成质量可比的 3D 内容，极大降低 3D 数据需求 |
| **[84] UniSync** | **音视频同步评估**（非视觉核心但与多模态时序关联） | 统一多种音/视表示（Mel、HuBERT、RGB、3DMM）<br>对比学习 + margin‑based loss | - 在多模态对齐上实现 **跨域**、**跨模态** 优化 | 在标准同步数据集上显著提升同步准确率 |

**共性**：  
- **场景/运动的显式建模**（Gaussian、Point Maps、Mesh）逐渐取代单一隐式表示。  
- **时空一致性** 通过 **跨模态注意**、**多任务约束**（如光流、运动 mask）得到强化。  
- **从 2D→3D 跨模态迁移**（Gaussian Atlas、VideoRFSplat）是当前最活跃的技术路线，借助大规模 2D 数据弥补 3D 标注稀缺。

---

### 3️⃣ 视频帧插值、时序生成与大运动处理  

| 编号 | 任务 | 创新点 | 实验数据/指标 |
|------|------|--------|--------------|
| **[8] EDEN** | 大运动 **Video Frame Interpolation** | - Transformer‑based tokenizer 产生 **latent of intermediate frames**<br>- Diffusion‑Transformer 增加 **temporal attention**<br>- **Start‑end frame difference embedding** 引导运动 | 在 **DAVIS**、**S
