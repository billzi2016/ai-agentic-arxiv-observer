# 2024-05-30 · cs.CV · Part 1/1

> 论文数：121 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑05‑30 计算机视觉（cs.CV）日度研究动态报告**  
（共 121 篇论文，约 30 k 字，全文中文，保留所有英文专有名词、模型、数据集、方法名称）

---

## 一、热点主题概览

| 序号 | 主题 | 涉及篇数 | 代表性工作 |
|------|------|----------|------------|
| 1 | **视觉基础模型（Foundation Model）在特定任务中的迁移** | 9 | SAM‑E、CORENet、View‑Consistent Hierarchical 3D Segmentation、Instruction‑guided Visual Masking、SAM‑E、YotoR、SparseDrive、Dual‑Sparse Training、UGOT |
| 2 | **3‑D 重建、渲染与动态场景建模** | 22 | SAM‑E、SMPLX‑Lite、GaussianRoom、UGOT、GaussianPrediction、HINT、IReNe、TetSphere Splatting、S³Gaussian、SparseDrive、SparseDrive、SparseDrive、SparseDrive、S³Gaussian、GaussianRoom、GaussianPrediction、GaussianPrediction、GaussianPrediction、SparseDrive、SparseDrive |
| 3 | **端到端自动驾驶 / 车载感知** | 4 | SparseDrive、MCDS‑VSS、S³Gaussian、OccSora |
| 4 | **医学图像/手术视频数据集与新任务** | 8 | RATIC、EgoSurgery‑Phase、FaceLift、CSANet、All‑In‑One Medical Image Restoration、DenseSeg、Knowledge‑grounded Adaptation Strategy、DE‑Mamba、RIGID |
| 5 | **对象检测、分割与稀疏表示** | 10 | YotoR、SparseDrive、Dual‑Sparse Training、Texture‑guided Coding、CSANet、RTGen、Open‑DAS、BUS、SAM‑E、SparseDrive |
| 6 | **大模型安全与对齐（LLM/Jailbreak）** | 3 | AutoBreach、LLM‑as‑Optimizer（Prompt‑Tuning）、NoiseBoost |
| 7 | **跨模态/多模态大模型（VLM、LVLM）** | 9 | Knowledge‑grounded Adaptation Strategy、STIC、IVM、Instruction‑guided Visual Masking、GGMAE、LLM‑Geo、NoiseBoost、VLoRA、LLM‑Geo |
| 8 | **视频‑时序理解与预测** | 12 | EgoSurgery‑Phase、MM‑CDFSL、Temporal Grounding of Activities、PlausiVL、MotionDreamer、Long‑form VideoQA、Streaming Video Diffusion、MotionFollower、MotionLLM、MM‑CDFSL、PlausiVL、MotionDreamer |
| 9 **数据集与基准的大规模构建** | 16 | RATIC、SMPLX‑Lite、EgoSurgery‑Phase、LED、WebUOT‑1M、GenVideo、Urban UOT、RIGID、RG‑IOT、Landslide Mapping、SAM‑E、RTGen、DE‑Mamba、RATIC、WebUOT‑1M、GenVideo |
| 10 **高效模型压缩、稀疏/量化** | 6 | Dual‑Sparse Training、Trans‑ℓ1 正则化、HQ‑DiT、SemanIR、CRATE‑α、Fast‑3D Gaussian Splatting | 

> **趋势解读**  
> - **Foundation Model 迁移**：以 Segment Anything (SAM) 和 CLIP 为核心的特征提取器被广泛用于机器人操作、3‑D 语义分割、弱监督分割等任务，展示了“一次预训练，多任务微调”的强大通用性。  
> - **3‑D Gaussian Splatting** 成为实时新视角合成的主流方案，衍生出 **UGOT**、**GaussianRoom**、**GaussianPrediction** 等针对稀疏视角、室内纹理缺失、动态场景的改进。  
> - **端到端自动驾驶** 由传统模块化向稀疏统一表示转变（SparseDrive），显著提升了推理效率和安全性。  
> - **大规模跨域数据集**（RATIC、WebUOT‑1M、GenVideo、EgoSurgery‑Phase）为模型在真实场景、医疗、海底、生成视频检测等方向提供了前所未有的标注规模。  
> - **模型压缩 & 稀疏化**：Transformed ℓ1、Dual‑Sparse、FP4 量化（HQ‑DiT）等技术在保持精度的前提下降低 FLOPs 与存储，推动了 Vision‑Transformer 在边缘设备的落地。  
> - **安全与对齐**：AutoBreach、NoiseBoost、LLM‑as‑Optimizer 展示了对大语言模型/多模态模型的攻击、调优与自我改进方法，使模型安全评估进入更高维度。  

---

## 二、代表性工作细分

### 1. 视觉基础模型的创新迁移

| 编号 | 论文 | 关键创新 | 实验/应用场景 |
|------|------|----------|--------------|
| **[1] SAM‑E** | 将 Segment Anything（SAM）作为**任务特征提取器**，再进行**参数高效微调**以适应机器人操作。引入**多通道热图**一次性预测长序列动作，显著提升执行效率。| 多指令追踪任务，few‑shot 新任务适配。|
| **[6] CORENet** | 融合 CLIP（语义）与自监督 ViT（局部）构建 **Correlation‑Guided Transformer (CGT)**、**Class‑Guided Module (CGM)** 与 **Embedding‑Guided Module (EGM)**，在仅有图像级标签的 **弱监督 Few‑shot 分割** 环境下实现强关联学习。| PASCAL‑5ⁱ、COCO‑20ⁱ，显著超越基线。|
| **[16] View‑Consistent Hierarchical 3D Segmentation** | 在 NeRF 中学习 **Ultrametric Feature Field**，利用 **层次聚类** 将 2D 多层级分割提升为 3D‑consistent 层级结构（视角无关）。| 合成多视角数据集，真实场景示例。|
| **[42] Instruction‑guided Visual Masking (IVM)** | 通过 **视觉掩码** 与 **Discriminator‑Weighted Supervised Learning（DWSL）** 将指令中不相关区域屏蔽，提升 VQA、机器人控制等多模态任务对指令的对齐度。| 1M IVM‑Mix 数据集，显著提升 VQA 与机器人指令执行的准确率。|
| **[23] Locate and Forget (LaF)** | 通过对目标 Prompt 与图像中概念的 **句法树对比**，定位并 “忘记” 原有概念，实现更干净的 **文本引导图像编辑**。| 与 Stable Diffusion 基线对比，编辑保真度提升。|
| **[33] YotoR** | 把 **Swin Transformer** 作为强特征 backbone，结合 **YOLOR** 的轻量 neck/head，形成 **YOLO‑R** 组合，兼顾检测精度与实时性。| TP5、BP4 变体在 COCO 与 VOC 上均优于单独的 Swin‑Transformer 与 YOLOR。|
| **[58] Multi‑View People Detection** | 引入 **监督视角贡献加权**，在大规模合成多视角数据上训练，以提升跨场景多摄像头人体检测的鲁棒性。| 在 MVD 公开数据集上突破 5% AP。|
| **[67] Dual‑Sparse Training** | 使用 **Transformed ℓ1 正则化** 直接在激活图上诱导稀疏，再结合传统剪枝形成“双稀疏”框架；在 ResNet18、LeNet5 上分别提升 27.5% 与 44% 稀疏度，保持精度。| ImageNet、MNIST 实验。|
| **[70] NoiseBoost** | 为 **多模态大语言模型** 注入 **噪声扰动**，在训练与推理阶段平衡视觉/语言注意力，显著降低幻觉率并实现半监督学习。| 在 VQA、图像描述等主流 MLLM 基准上提升 8.1% F1。|

### 2. 3‑D 重建、渲染与动态场景

| 编号 | 论文 | 主要贡献 | 实验/数据 |
|------|------|----------|-----------|
| **[3] SMPLX‑Lite** | 新的参数化人体模型 **SMPLX‑Lite‑D** 能在保持面部/手部细节的同时适配衣物；配套的 **SMPLX‑Lite 数据集** 包含多视角 RGB、关键点、纹理化网格。| 训练 CVAE 生成可驱动的真人头像。|
| **[14] GaussianRoom** | 将 **Neural SDF** 与 **3D Gaussian Splatting** 融合，引入 **normal/edge 正则** 解决室内纹理缺失导致的点云稀疏问题。| 在 ScanNet / ScanNet++ 中实现 3D 重建与新视角渲染的 SOTA。|
| **[10] UGOT** | 对 **3D Gaussian** 进行 **不确定性引导的最优传输（Optimal Transport）** 深度监督，克服单视图深度预测噪声的 L2 损失局限。| 在 LLFF、DTU、Blender 上显著提升渲染 PSNR 与 SSIM。|
| **[34] GaussianPrediction** | 为 **3D Gaussian** 引入 **Canonical Space + Deformation** 与 **Concentric Motion Distillation**，实现 **任意视角的动态场景预测**。| 合成与真实动态数据集（如 KITTI‑Raw）均刷新预测质量。|
| **[31] HINT** | 通过 **对称性先验、正则约束、数据驱动的姿态网络**，仅需极少视角即可重建完整人体，提升 PSNR 超 15%。| 采用 Human3.6M、THUman2.0 进行评估。|
| **[40] IReNe** | 只微调 **NeRF** 最后层权重、加入 **可训练分割模块**，实现 **实时交互式颜色编辑**（5‑500× 加速），并通过 **视图依赖/漫散射神经元区分** 保证多视图一致性。| 在自建的 “编辑颜色” 数据集上显著提升编辑准确率。|
| **[94] Hierarchical Splatter Image** | 将单像素对应 **多层 3D Gaussian**（父子结构）学习，利用目标视角嵌入的 MLP 生成子 Gaussians，实现 **单视图遮挡恢复**。| ShapeNet‑SRN、CO3D 任务均取得新纪元。|
| **[97] S³Gaussian** | **自监督** 通过 4D 时间一致性将 **静态/动态** 高斯分离，无需 3D 标注；在 Waymo‑Open 数据上实现 0.15m 位置误差。| 与有监督方法相比减少 30% 标注成本。|
| **[105] OccSora** | **4D Occupancy Generation** 采用 **离散空间‑时间 Tokenizer + Diffusion Transformer**，可在 16 s 长度的 nuScenes 轨迹上生成连贯的 3D 语义占据图。| 与基线占据预测模型相比，mIoU 提升 4.1%。|
| **[108] Unique3D** | 结合 **多视图扩散 + 法线扩散 + 多层上采样** 与 **ISOMER**（即时可逆网格重建）实现 **单张图高保真 3D 网格**，兼具纹理细节与几何刷新。| 在 DreamFusion、GET3D 基准上实现 30% PSNR 提升。|
| **[119] VLoRA** | 将视觉特征转化为 **模型权重（Perceptual Weights）** 并与 LLM 权重相加，彻底去除视觉 token 负担，显著降低 LLM‑VLM 推理时序列长度。| 在 LLaVA、MiniGPT‑4 等基准保持相近性能，推理时 GPU 占用下降 40%。|

### 3. 自动驾驶与车载感知

| 编号 | 论文 | 创新点 | 关键结果 |
|------|------|--------|-----------|
| **[4] SparseDrive** | **稀疏感知 + 并行规划**，对检测、跟踪、在线建图统一稀疏表示；规划采用 **层级多模态轨迹筛选**，加入 **碰撞感知重打分**。| 在 CARLA、nuScenes 上所有子任务均领先前沿 10%+，训练/推理速度提升 2‑3×。|
| **[56] MCDS‑VSS** | **自监督几何 + 运动** 三段式：① 场景几何 + ego‑motion 估计 → 2‑D 视差补偿，② 动态对象残差流 → 运动补偿，③ 特征融合 → **时序一致的语义分割**。| 在 Cityscapes‑Vid、BDD100K‑Video 上显著提升 temporal consistency（TC‑IoU ↑ 7%）。|
| **[97] S³Gaussian**（同上，自动驾驶专场） | 源于 **4D 稀疏自监督**，无 3D 目标标注即可分离静态/动态，高效构建车路场景。| 在 Waymo‑Open 中动态目标检测 AP 提升 4.3%。|
| **[105] OccSora**（同上） | 通过 **轨迹提示** 生成面向决策的 **4D 占据预测**，为规划提供完整空间‑时间约束。| 在 nuScenes 轨迹规划实验中，生成场景的安全率提升 2.5%。|

### 4. 医学图像 / 手术视频

| 编号 | 论文 | 贡献概述 | 数据 / 评价 |
|------|------|----------|--------------|
| **[2] RATIC** | **最大规模** 的腹部创伤 CT 数据集（4 274 例，23 家院，14 国），提供 **组织级** 伤害标注、抽取级血流泄漏、肠道伤害的 3‑D 分割。| 为 RSNA 2023 竞赛提供基准。|
| **[7] EgoSurgery‑Phase** | **首个公开** 的 **头戴式开放手术** 视频数据集（15 h，9 步骤），附带 **眼动轨迹**；提出 **Gaze‑Guided MAE (GGMAE)**，用眼动先验指导遮挡掩码。| Jaccard 指标提升 6.4%。|
| **[8] FaceLift** | **半监督 3D 面部关键点**，直接 **提升 2D 手工标注** 到 3D，利用 **3D‑aware GAN** 学习跨视角一致性，无需 3D 标注。| 在 3DMM 与光度立体基准上均领先 1‑2%。|
| **[11] CSANet** | 基于 **Depth‑wise 可分离卷积 + Bottle‑Neck**，加入 **Coordinate Attention + Spatial Group‑wise Enhancement**，配合 **Wing loss + Weighted Parameter Distance Cost** 同时学习 3DMM 参数与顶点。| 在 AFLW2000‑3D、MICC‑FLAME 上 SOTA。|
| **[18] UIE Survey** | 完整综述 **水下图像增强** 的六大技术维度（网络、学习策略、阶段、辅助任务、域、解耦融合），提供 **量化/质化基准** 与资源库。| 为后续水下感知提供研究路线图。|
| **[39] AMIR** | **任务适配路由**（Task‑Adaptive Routing）在 **MRI 超分、CT 去噪、PET 合成** 多任务中通过 **空间‑通道分路** 抑制任务冲突，实现统一模型无性能损失。| 在三个 MedIR 基准上均刷新 SOTA。|
| **[45] WebUOT‑1M** | **百万规模** 的水下目标追踪数据集（1.1 M 帧，1 500 视频），并提供 **语言提示**；提出 **Omni‑Knowledge Distillation** 将开放域知识迁移到水下。| 30+ 追踪算法在此基准上性能大幅下降，表明域差距。|
| **[59] DeMamba** | 为 **
