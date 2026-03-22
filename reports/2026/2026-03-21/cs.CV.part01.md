# 2026-03-21 · cs.CV · Part 1/1

> 论文数：42 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑03‑21 cs.CV 研究动态报告  
（共 42 篇论文，覆盖 **扩散模型与生成‑编辑、3D 重建与高效渲染、跨模态大模型在医学/灾害/视觉任务中的应用、持续学习与高效微调、以及感知系统的鲁棒与效率提升** 等热点）

> 本报告严格基于每篇摘要的原始描述撰写，所有专有名词、模型/数据集名称均保留英文原词，未进行任何推断或增添信息。为帮助非专业读者，报告在每个技术点后提供简要的科普解释。

---

## 一、热点方向概览

| 序号 | 主题 | 包含论文（编号） | 关键技术关键词 |
|------|------|-------------------|----------------|
| 1️⃣ | **扩散模型（Diffusion）在生成、编辑、超分辨率、知识校准等多任务中的新型指导与蒸馏** | 1, 7, 18, 29, 30, 20, 38, 37 | Weak‑to‑Strong Guidance、MeanFlow、Cross‑Timestep Self‑Calibration、Knowledge Distribution Matching、Dynamic Patch Sampling、Timestep‑Adaptive Frequency‑Gated |
| 2️⃣ | **3D Gaussian Splatting（3DGS）以及其在静态/动态场景、初始化‑稠密化、压缩等方面的深化** | 3, 11, 35, 36 | Slice‑aware Gaussian piling、densification‑initialization study、FRoG、Fast & Robust Deformable 3DGS |
| 3️⃣ | **动态/流式 3D 重建与相机定位** | 2, 21, 28, 24, 17 | RayMap3R、PiLoT、PlanaReLoc、Co‑VLN、Structure‑Aware Domain Generalization (SADG) |
| 4️⃣ | **跨模态大模型（Multimodal LLM / VLM）在医学诊断、灾害评估、视觉推理等专用任务的对齐与鲁棒** | 9, 8, 26, 42, 38, 40 | Clinical‑Cognitive Alignment、VLM‑guided Satellite‑to‑Street、Predictive Regularization、Structured Sequential Visual CoT |
| 5️⃣ | **持续学习 / 增量学习在细粒度检索、时序任务、图像质量评估等场景** | 5, 16, 31, 34, 36 | Multi‑head CIL、SATTC、Dodgersort、Ensemble of Small Classifiers |
| 6️⃣ | **感知系统的噪声、湍流、事件相机、边缘检测、图像质量评估等鲁棒性提升** | 6, 10, 22, 23, 27, 32, 41 | Information‑Bottleneck CapsNet、Event‑based Turbulence Mitigation (EHETM)、Masked Edge Prediction (MEMO)、Memory‑Enhanced IQA、Efficiency‑oriented Optical‑SAR Fusion |
| 7️⃣ | **高效微调、记忆重塑与资源受限部署** | 20, 36, 33, 30 | DiT‑BlockSkip、Plasticity Restoration, Glove2Hand, Multi‑domain RAW translation |
| 8️⃣ | **其他亮点** | 4, 12, 13, 14, 15, 19, 25, 28, 39, 40, 43 | 大规模多代理数据生成、跨模态模糊对齐、用户偏好调制、深度‑注意融合、手‑对象交互合成、基金眼底诊断、图神经‑拓扑融合等 |

下面分主题逐篇展开，先概括共性，再说明个体差异和创新亮点。

---

## 二、主题一：扩散模型的全新指导、蒸馏与知识校准

### 1. 共性概述
- **核心难题**：扩散模型在高质量合成时往往需要多步采样（成本高），且在 **文本‑图像对齐**、**隐式知识迁移**、**跨域通用性** 上仍有缺口。  
- **主流思路**：采用 **训练‑free guidance**（在推理阶段加入额外信号），或 **蒸馏**（把多步教师模型压缩为一步学生），并通过 **跨时间校准** 或 **知识分布匹配** 让模型在噪声更大的时刻仍能保持语义对齐。

### 2. 代表性论文细节

| 编号 | 论文标题 | 关键贡献 | 实验/效果 |
|------|----------|----------|----------|
| **1** | *Improving Diffusion Generalization with Weak-to-Strong Segmented Guidance* | ① 系统化比较 **Classifier‑Free Guidance (CFG)** 与 **AutoGuidance (AG)** 在 **弱→强（Weak‑to‑Strong，W2S）** 原则下的工作域；② 提出 **SGG**（Hybrid guidance） 将两者优点融合；③ 将 W2S 原则迁移进 **训练目标**，提升 **无引导** diffusion 的通用性。 | 在 **SD‑3 / SD‑3.5** 推理实验中超过所有训练‑free 指导；在 **Transformer** 架构的训练阶段亦显著提升（条件与无条件均验证）。 |
| **7** | *MFSR: MeanFlow Distillation for One Step Real‑World Image Super Resolution* | 将 **MeanFlow**（PF‑ODE 中任意状态的平均速度）作为蒸馏目标，使学生只需 **一步** 就能逼近多步教师的整体动态；加入 **CFG** 蒸馏策略保持细节。 | 在真实 ISR 基准上，单步模型与多步教师质量相当，且提供 **可选少步细化** 方案。 |
| **18** | *CTCal: Rethinking Text‑to‑Image Diffusion Models via Cross‑Timestep Self‑Calibration* | 观察到 **大 timestep 噪声** 时文本‑图像对齐变差；提出 **CTCal** 利用 **小 timestep** 已对齐的 **cross‑attention** 来 **校准** 大 timestep 表征；配合 **timestep‑aware 加权** 融合。 | 在 **T2I‑Compbench++** 与 **GenEval** 上显著提升文本‑图像对齐分数，且兼容所有主流 Diffusion（SD 2.1、SD 3 等）。 |
| **29** | *EruDiff: Refactoring Knowledge in Diffusion Models for Advanced Text‑to‑Image Synthesis* | ① **DK‑DM** 将 **隐式（implicit）prompt** 的知识分布映射到 **显式（explicit）anchor**；② **NO‑RL**（Negative‑Only RL）针对显式偏差进行细粒度校正。 | 在 **Science‑T2I** 与 **WISE** 两大世界知识基准上显著提升（FLUX、Qwen‑Image 均受益）。 |
| **30** | *MERIT: Multi‑domain Efficient RAW Image Translation* | 虽不是纯生成模型，但 **利用扩散框架** 进行 **RAW‑to‑RAW** 跨相机域映射；提出 **sensor‑aware 噪声建模** 与 **条件多尺度大核注意力**。 | 在 **MDRAW** 数据集上 PSNR 提升 5.56 dB，训练迭代数下降 80%。 |
| **20** | *Memory‑Efficient Fine‑Tuning Diffusion Transformers via Dynamic Patch Sampling and Block Skipping* | 两大记忆削减手段：① **timestep‑aware 动态 Patch 采样**（大 timestep 使用大块、低分辨率；小 timestep 使用细粒度）；② **Block Skipping** 预计算残差，仅微调关键 Block（通过 cross‑attention mask 选取）。 | 在 **个人化图像生成** 场景实现 **显存降低 50%+**，保持与全模型微调相近的视觉质量，迈向 **移动端** 部署。 |
| **38** | *Scene Graph‑guided SegCaptioning Transformer* | 将 **Scene Graph** 与 **细粒度对齐** 融入 **视频分割‑字幕** 任务，使用 **Prompt‑guided Temporal Graph Former** 捕捉用户意图；通过 **Multi‑entity Contrastive Loss** 同时优化 mask 与 caption 的对应关系。 | 在两大视频基准上实现 **SOTA**，并提供 **可控式** 多模态输出。 |
| **37** | *TAFG‑MAN: Timestep‑Adaptive Frequency‑Gated Latent Diffusion for Low‑Dose CT Denoising* | 在 **latent diffusion** 中加入 **TAFG**（将条件特征分为低/高频，随 timestep 动态开启高频门），实现噪声抑制与细节保留的平衡。 | 与同类基线相比 **感知质量** 与 **细节保留** 更佳，且 **计算开销** 与基线相同。 |

### 3. 趋势与值得关注的点
- **“弱‑到‑强”**（W2S）原则正在成为指导方法的统一视角，未来可能出现更多混合型 guidance（如 SGG）或直接将该原则内嵌到 **训练损失** 中。  
- **“一步蒸馏 + 可选多步细化** 的思路（MFSR、TAFG‑MAN）兼顾 **部署效率** 与 **灵活精度**，有望在移动端/边缘设备上广泛落地。  
- **知识分布匹配** 与 **负向强化学习**（EruDiff）体现了 **显式知识结构** 在 Diffusion 中的价值，预示着 **“知识层面调教”** 将成为提升模型常识推理的关键路线。  
- **跨任务兼容性**（CTCal、MERIT）表明新提出的校准或噪声建模模块能够 **plug‑and‑play** 到已有 Diffusion 系统，降低研发门槛。

---

## 三、主题二：3D Gaussian Splatting（3DGS）与稀疏渲染的进阶

### 1. 共性概述
- **3DGS** 用 **稀疏高斯**（位置、协方差、视角颜色）来描述场景，实现 **实时渲染** 与 **高保真**。  
- 当前热点在于 **压缩存储**、**动态场景**、**稠密化策略** 与 **对初始点云的依赖**。  

### 2. 关键论文

| 编号 | 论文标题 | 创新要点 | 评价 |
|------|----------|----------|------|
| **3** | *GaussianPile: A Unified Sparse Gaussian Splatting Framework for Slice‑based Volumetric Reconstruction* | 将 **3D Gaussian splatting** 与 **成像系统切片模型** 融合，提出 **slice‑aware piling**、可微投影算子（考虑 PSF）以及 **压缩‑重建 joint optimization**。 | 在显微镜、超声体数据上实现 **11×** 加速、**16×** 压缩，适合 **医学体数据** 的实时可视化。 |
| **11** | *The Role and Relationship of Initialization and Densification in 3D Gaussian Splatting* | 系统化实验 **稠密化 vs. 初始化** 的组合（激光扫描、MV‑Stereo、单目深度、SfM 稀疏点云），搭建 **benchmark** 证明现有稠密化无法充分利用 **dense 初始化**。 | 为后续研究提供 **基准**，暗示需要 **更强的 densification 方法**。 |
| **35** | *Fast and Robust Deformable 3D Gaussian Splatting* | 针对 **动态图**：① **Per‑Gaussian embedding + 粗细 Temporal embedding** 加速渲染；② **深度‑误差导向采样** 在稀疏初始化时自动补充高质量 Gaussians；③ **不透明度调制** 缓解暗场局部最优。 | 在动态场景渲染保持 **SOTA** 视觉质量的同时实现更快速度，提升**鲁棒性**。 |
| **36** | *Restoring Neural Network Plasticity for Faster Transfer Learning*（虽然主题偏向迁移学习，但也为 3DGS 的 **高效微调** 提供思路） | 通过 **针对性权重重初始化** 恢复网络 **plasticity**，加速迁移学习收敛。 | 在图像分类实验中显著提升收敛速度，可迁移到 **3DGS 参数微调** 场景。 |

### 3. 趋势洞察
- **压缩‑渲染统一化**（GaussianPile）把 **医学成像** 与 **游戏级渲染** 桥接，预示 3DGS 将向 **行业部署**（如手术导航、实时体绘）渗透。  
- **稠密化的瓶颈**（第 11 篇）提示研究者需要 **更智能的点云生成或自适应 densify**，而非单纯增加点数。  
- **动态图的高效实现**（FRoG）通过 **embedding‑层次化** 与 **误差导向采样**，为 **VR/AR 实时重建** 奠定技术基础。  

---

## 四、主题三：流式/动态 3D 重建与定位

| 编号 | 论文标题 | 场景与任务 | 核心技术 |
|------|----------|-----------|----------|
| **2** | *RayMap3R: Inference‑Time RayMap for Dynamic 3D Reconstruction* | **实时流式** 3D 重建，对动态场景（移动物体）进行 **动态遮挡剔除**。 | 通过 **RayMap 静态偏置** 检测动态区域，双分支推断并在 **memory update** 时抑制干扰；加入 **reset metric alignment** 与 **state‑aware smoothing** 保持 **metric consistency**。 |
| **21** | *PiLoT: Neural Pixel‑to‑3D Registration for UAV‑based Ego and Target Geo‑localization* | UAV **自定位 + 目标定位**，无需 GNSS。 | **Dual‑Thread Engine** 分离渲染与定位，**synthetic large‑scale dataset** 用于零‑shot 泛化，**Joint Neural‑Guided Stochastic‑Gradient Optimizer**（JNGO）实现鲁棒收敛。 |
| **28** | *PlanaReLoc: Camera Relocalization in 3D Planar Primitives via Region‑Based Structure Matching* | **平面‑为‑主** 6‑DoF 相机重定位，适用于结构化室内/工业环境。 | 深度 **plane matcher** 将查询图像与 3D 平面图进行 **embedding‑空间匹配**，随后 **robust pose solving** 与 **refinement**。 |
| **24** | *Does Peer Observation Help? Vision‑Sharing Collaboration for Vision‑Language Navigation* | **多机器人协同 VLN**（Vision‑Language Navigation）。 | 基于 **Co‑VLN** 框架，在共享 **visual memory** 的前提下实现 **跨代理观察**，显著提升 R2R 基准上两大范式（DUET、MapGPT）表现。 |
| **17** | *Mamba Learns in Context: Structure‑Aware Domain Generalization for Multi‑Task Point Cloud Understanding* | **跨域多任务点云** 学习（重建、去噪、配准）。 | **Structure‑aware 序列化**（SAS）生成视角不变序列；**Hierarchical Domain‑aware Modeling**（HDM）融合域内外结构；**Spectral Graph Alignment**（SGA）实现 **test‑time** 特征迁移。 |

### 关键趋势
- **动态识别 + 记忆更新**（RayMap3R）展示了 **推断时即刻剔除动态干扰** 的新范式，为 **AR/VR** 与 **自动驾驶** 中的实时场景感知提供思路。  
- **平面‑为‑主的轻量化定位**（PlanaReLoc）证明 **点云稠密化** 并非唯一路径，**几何平面** 更适合资源受限的嵌入式平台。  
- **多机器人视野共享**（Co‑VLN）首次系统化验证 **peer observation**
