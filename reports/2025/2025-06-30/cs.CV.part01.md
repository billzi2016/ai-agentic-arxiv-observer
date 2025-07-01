# 2025-06-30 · cs.CV · Part 1/1

> 论文数：114 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑30 cs.CV 研究动态报告  
（共 114 篇论文，全部基于标题+摘要撰写，未作任何推断或捏造）

---

## Ⅰ. 热点方向概览  

| 方向 | 代表性工作 | 关键技术/创新 | 应用场景 |
|------|-----------|---------------|----------|
| **1️⃣ LiDAR 与 3D 视觉** | “Towards foundational LiDAR world models…”, “SG‑LDM: Semantic‑Guided LiDAR Generation…”, “GeoCD: A Differential Local Approximation for Geodesic Chamfer Distance”, “OcRFDet: Object‑Centric Radiance Fields…”, “Graph‑Based Deep Learning for Component Segmentation of Maize Plants” | **条件流匹配 (CFM)**、**语义‑LiDAR 扩散**、**地理 Chamfer**、**对象‑中心辐射场**、**图神经网络对点云** | 自动驾驶、移动机器人、农业遥感、工业检测 |
| **2️⃣ Diffusion 与生成模型（图像/视频/医学）** | “PathDiff”、 “MTADiffusion”、 “ViewPoint”、 “TurboVSR”、 “FreeLong++”、 “SynMotion”、 “IT‑Blender”、 “Blending Concepts with Text‑to‑Image Diffusion” 等 | **联合文本‑掩码条件**、**Mask‑Text 对齐**、**全局‑局部融合**、**多频段频谱融合**、**双流 Motion‑Adapter**、**Blended Attention** | 医学影像合成、图像修复、全景视频、长时视频生成、跨模态概念融合 |
| **3️⃣ Vision‑Language（VL）模型强化** | “AdFair‑CLIP”、 “ZonUI‑3B”、 “LLM‑enhanced Action‑aware Multi‑modal Prompt Tuning”、 “StackCLIP”、 “MADCLIP”、 “CAI”、 “CS‑VLM”、 “CS‑VLM”、 “VAP‑Diffusion”、 “Prompt‑Tuning 进阶”等 | **对抗公平学习**、**轻量化 GUI 定位**、**动作三元组 Prompt**、**堆叠 Prompt 与聚类**、**概念‑级对齐**、**压缩感知注意力**、**多模态属性补全** | 医疗诊断、图形用户界面、图文检索、零样本异常检测、跨域鲁棒性 |
| **4️⃣ 数据质量、标签清洗与数据蒸馏** | “Vision‑Language Sanitizing …”, “Dataset Distillation via Vision‑Language Category Prototype”、 “Partial Forward Blocking”、 “Pruning by Block Benefit”、 “FADRM”、 “VAP‑Diffusion”、 “Synthetic Lecture Slide Generation (SynLecSlideGen)” | **CLIP 共享语义空间清洗**、**文本原型蒸馏**、**前向阻塞加速**、**块级重要性剪枝**、**残差匹配加速蒸馏**、**LLM 辅助合成** | 工业制造、医学数据、模型训练加速、教学资源生成 |
| **5️⃣ 自动驾驶 / 机器人导航** | “NavMorph”、 “Epona”、 “Mamba‑FETrack V2”、 “Lightweight Temporal Transformer Decomposition”、 “StyleDrive”、 “COCA”、 “VAP‑Diffusion”、 “Epona”、 “Epona”、 “Epona” 等 | **自演化世界模型**、**自回归扩散世界模型**、**线性复杂度 Vision‑Mamba**、**时间‑Transformer 分解**、**个性化驾驶偏好**、**跨模型协同 TTA** | 连续导航、规划、长时序预测、个性化驾驶、跨模型鲁棒适配 |
| **6️⃣ 高效/轻量 Transformer 与模型剪枝** | “Low‑latency vision transformers via large‑scale multi‑head attention”、 “Low‑latency vision transformers via large‑scale multi‑head attention”、 “Pruning by Block Benefit”、 “PBCAT”、 “Lightweight Temporal Transformer Decomposition”、 “CS‑VLM”、 “Fast‑LSTM”等 | **大规模 MHA 结构分解**、**块级贡献度剪枝**、**视觉‑语言对齐稀疏化** | 移动端部署、边缘计算、资源受限环境 |
| **7️⃣ 隐私与安全** | “Evaluation of Geolocation Capabilities of Multimodal LLMs”、 “AdFair‑CLIP”、 “StackCLIP”、 “CAI”、 “PBCAT”、 “A Unified Framework for Stealthy Adversarial Generation”、 “Concept‑based Adversarial Attack”、 “RGC‑VQA”、 “Robotic‑Generated Content Quality”等 | **地理定位威胁评估**、**公平性约束**、**堆叠 Prompt 对抗**、**注意力干预减幻觉**、**对抗训练**、**跨模型对抗生成** | 医疗图像隐私、工业安全、机器人媒体、对抗攻击防御 |
| **8️⃣ 其他创新** | “Instant GaussianImage”、 “GViT”、 “AttentionGS”、 “MILo”、 “PointSSIM”、 “Puzzles”、 “SCORP”、 “TextMesh4D”、 “SynthLab”、 “Oneta”、 “ZonUI‑3B”、 “TAMP‑related (InDiTE‑Diff)”、 “WAVE”、 “WAVE”、 “WAVE”、 “WAVE” 等 | **2‑D Gaussian Splatting 自适应**、**Gauss‑VIT 直接输入**、**结构注意力去除点云依赖**、**Mesh‑In‑the‑Loop**、**低维相似度度量**、**大规模数据增强**、**代理生成 3‑D 目标**、**文本‑到‑4‑D Mesh**、**交互式数据合成平台**、**多风格图像增强**、**时变图像修复**、**视图一致生成**、**跨模态 3‑D 重建** | 渲染、三维建模、语义分割、图像增强、跨域迁移、多人交互、视频摘要、医学诊断等 |

> **整体趋势**：  
> 1. **多模态生成**（Diffusion/Flow）继续渗透到医学影像、视频长时序与跨模态概念混合；  
> 2. **视觉‑语言模型**从单一对齐向 **公平、鲁棒、可解释** 方向深化，尤其在医疗和工业安全领域；  
> 3. **LiDAR / 3D 点云**研究聚焦 **压缩、语义条件、跨域迁移**，并与 **神经辐射场**、**图神经网络**结合提升检测与重建质量；  
> 4. **高效模型**（轻量 Transformer、块级剪枝、前向阻塞、稀疏注意力）成为实现边缘部署的核心技术；  
> 5. **数据质量**（标签清洗、蒸馏、合成数据）被系统化为降低标注成本、提升模型泛化的关键手段；  
> 6. **隐私安全**在 MLLM、地理定位与对抗生成方面得到首次系统化评估。

---

## Ⅱ. 代表性工作深度解读  

### 1️⃣ 基础 LiDAR 世界模型 & 3D 点云度量  
| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/性能 |
|------|----------|----------|----------|-----------|
| **[1]** | Towards foundational LiDAR world models with efficient latent flow matching | 首次系统评估 LiDAR 世界模型在 **室外→室内**、**稀疏↔密束**、**非语义→语义** 三大迁移情境的可转移性。提出 **latent Conditional Flow Matching (CFM)** 框架，实现 6×压缩率、仅用半量训练数据即可得到 SOTA 重建精度。 | - 使用 **CFM** 进行高效潜在流匹配<br>- 通过 **预训练 + 微调** 在 30/36 对比中胜过从头训练<br>- 语义占用预测仅需 5% 标注数据 | - 语义占用预测 23× 计算加速、28× FPS 提升<br>- 在未来轨迹条件预测上 SOTA，计算效率提升 2× |
| **[36]** | SG‑LDM: Semantic‑Guided LiDAR Generation via Latent‑Aligned Diffusion | 首个 **语义‑条件 LiDAR 扩散** 模型，直接在原始 LiDAR 空间做 **latent alignment**，实现高保真点云生成并可用于 **跨域翻译（域适配）** 以提升下游分割。 | - 语义标签作为条件的 **latent alignment**<br>- 生成‑翻译两阶段框架 | - 在多个点云生成基准上超越已有 LiDAR 扩散模型<br>- 翻译后提升分割 mIoU |
| **[9]** | GeoCD: A Differential Local Approximation for Geodesic Chamfer Distance | 针对 Chamfer Distance 只考虑欧氏距离的缺陷，提出 **可微分的地理 Chamfer**（GeoCD），对 3D 点云学习提供拓扑感知的距离度量。 | - **局部微分** 近似实现可微分<br>- 与标准 CD 兼容，可直接 **微调** 使用 | - 单轮微调即可在多模型上显著提升重建质量（Chamfer、F-score 等） |
| **[28]** | OcRFDet: Object‑Centric Radiance Fields for Multi‑View 3D Object Detection in Autonomous Driving | 将 **radiance fields** 应用于 3D 检测，提出 **对象‑中心辐射场（OcRF）**，只渲染前景避免背景干扰，并使用 **Opacity‑based Attention (HOA)** 融合 2D BEV 特征。 | - 前景聚焦的 **OcRF**<br>- **高度感知不透明度注意力** | - nuScenes 上 57.2% mAP、64.8% NDS，刷新 SOTA |
| **[99]** | Graph‑Based Deep Learning for Component Segmentation of Maize Plants | 用 **图神经网络**（Edge‑Conv + GAT）对 **LiDAR 点云** 进行作物部件分割，克服 3D 点云大规模处理的瓶颈。 | - 点 → 顶点→ KNN 构图<br>- **Edge‑Conv** 增强局部特征<br>- **GAT** 进行类间注意 | - IoU > 80% ，显著优于传统点云分割方法 |

### 2️⃣ Diffusion‑Driven 图像/视频生成与修复  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/性能 |
|------|----------|----------|-----------|-----------|
| **[2]** | PathDiff: Histopathology Image Synthesis with Unpaired Text and Mask Conditions | 解决医学图像合成中 **文本‑掩码未配对** 的瓶颈，将二者映射到统一 **条件空间**，实现细粒度结构&语义控制。 | - **统一条件空间** 融合非配对 mask、text<br>- 高质量、语义对齐图像 | - 在核分割、分类等下游任务上数据增广效果明显，优于已有方法 |
| **[3]** | Contrastive Learning with Diffusion Features for Weakly Supervised Medical Image Segmentation | 将 **条件扩散模型（CDM）** 产生的噪声图像特征通过 **对比学习** 投射到低维像素嵌入，实现弱标签分割。 | - **梯度图 + CAM** 产生前景/背景像素<br>- 对比学习降低假阳性/假阴性 | - 四个医学分割任务均显著超越基线 |
| **[4]** | Time‑variant Image Inpainting via Interactive Distribution Transition Estimation | 第一次定义 **Time‑variant Image Inpainting (TAMP)**，使用 **Interactive Distribution Transition Estimation (InDiTE)** 与 **Diffusion** 跨图像进行 **语义自适应补全**。 | - **InDiTE** 动态语义交互补全<br>- **InDiTE‑Diff** 将 InDiTE 融入扩散采样 | - 在自建 **TAMP‑Street** 数据集上持续领先参考‑inpainting 方法 |
| **[12]** | MTADiffusion: Mask Text Alignment Diffusion Model for Object Inpainting | 通过 **Mask‑Text Alignment** 与 **多任务（inpainting + edge prediction）** 训练，提出 **MTAPipeline** 自动标注 5M 图像 25M mask‑text 对。 | - **Style‑Consistency loss**（VGG+Gram）<br>- 大规模 **MTADataset** | - 在 BrushBench 与 EditBench 上刷新 SOTA |
| **[16]** | ViewPoint: Panoramic Video Generation with Pretrained Diffusion Models | 首次利用 **预训练的透视视频 Diffusion** 生成 360° 全景视频，提出 **ViewPoint map** 与 **Pano‑Perspective attention**。 | - 统一 **全景‑透视** 表征<br>- 充分利用透视先验 | - 生成的全景视频在视觉连贯性与动态细节上均优于前沿方法 |
| **[17]** | WAVE: Warp‑Based View Guidance for Consistent Novel View Synthesis Using a Single Image | 在 **单图新视角合成** 中加入 **view‑guided warping** 与 **噪声重初始化**，无需额外模块即可提升视图一致性。 | - **训练‑free** 注意力操控<br>- 统一 **噪声‑warp** 机制 | - 多种 Diffusion 基新视角模型均实现视图一致性提升 |
| **[34]** | CAI: Caption‑Sensitive Attention Intervention for Mitigating Object Hallucination in Large Vision‑Language Models | 观察到 **Caption 查询** 时 LVLM 的视觉注意力显著增强，提出 **Caption‑sensitive Attention Intervention (CAI)**，**无需额外训练**，即可抑制幻觉。 | - **训练‑free、plug‑and‑play**<br>- 基于注意力激活模式的干预 | - 在 4 项基准上显著降低幻觉率，几乎无额外推理开销 |
| **[38]** | AttentionGS: Towards Initialization‑Free 3D Gaussian Splatting via Structural Attention | **去除对高质量 SfM 点云的依赖**，采用 **结构注意力** 从随机初始化直接学习 3D Gaussians。 | - **几何注意力** 早期恢复全局结构<br>- **纹理注意力** 后期细化<br>- **opacity‑weighted gradient** 引导稠密化 | - 在点云稀疏或纹理缺失的场景下显著优于现有 3DGS |
| **[39]** | TurboVSR: Fantastic Video Upscalers and Where to Find Them | 极度加速 **Diffusion‑based 视频超分辨（VSR）**，通过 **高压缩 AutoEncoder**、**分阶段条件** 与 **Shortcut Diffusion** 实现 100× 推理提升。 | - **32×××32×8** 编码压缩<br>- **先帧‑后帧** 条件学习<br>- **Shortcut** 采样 | - 2‑秒 1080p 视频 7 s 完成，质量与 SOTA 旗鼓相当 |
| **[42]** | Blending Concepts with Text‑to‑Image Diffusion Models | 系统性评估 **概念混合**（prompt scheduling、embedding interpolation、layer‑wise conditioning）在 **零样本** 条件下的表现。 | - 四种混合策略对比实验<br>- 用户研究揭示不同情景的最佳方案 | - 证明现有 Diffusion 已具备一定创意混合能力 |
| **[43]** | Unified Multimodal Understanding via Byte‑Pair Visual Encoding | 通过 **Byte‑Pair 编码** 将视觉特征映射为类似文本的 token，统一跨模态学习。 | - **优先级引导** 编码 scheme（频率+空间）<br>- **Curriculum‑driven** 多阶段训练 | - 多任务视觉‑语言基准上显著提升 |
| **[45]** | MReg: A Novel Regression Model with MoE‑based Video Feature Mining for Mit
