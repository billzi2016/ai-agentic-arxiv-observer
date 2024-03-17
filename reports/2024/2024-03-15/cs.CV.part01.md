# 2024-03-15 · cs.CV · Part 1/1

> 论文数：123 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑03‑15 计算机视觉（cs.CV）每日研究动态报告**  
*共计 123 篇论文（第 1/1 部分）*  

---

## 一、热点方向概览  

| 方向 | 关键技术/关键词 | 代表性论文（标题） |
|------|----------------|-------------------|
| **1️⃣ 视觉‑语言基础模型 & 多模态融合** | CLIP、Vision‑Language Pre‑training（VLP）、跨模态对齐、文本嵌入合成、Prompt‑Learning | RadCLIP、GET、eCLIP、VFMSeg、CoLeCLIP、GenerateU、CMiMC、GET、RAD‑CLIP、GET、eCLIP |
| **2️⃣ Diffusion 与生成模型的控制与编辑** | 文字‑驱动 3D/图像生成、控制网（ControlNet）、多视图条件、混合表示、去噪过程 Curriculum、光照/雨滴可控合成 | MVControl / Surface‑Aligned Gaussian Splatting、ST‑LDM、E4C、BlindDiff、LightIt、TRG‑Net、SphereDiffusion、Lodge、Isotropic3D、DiffFinger |
| **3️⃣ 轻量化与高效网络** | State‑Space模型（Mamba）、Atrous‑Selective Scan、二值化 Transformer、Token‑Fusion、动态稀疏融合、Hybrid SNN‑ANN、NAS‑强化 | EfficientVMamba、FBPT、MCTF、SparseFusion、Group‑Mix SAM、HyCTAS、Approx‑Nullspace ViT、ViNTK |
| **4️⃣ 3D 重建、NeRF 与 Gaussian Splatting 系列** | 动态 NeRF、光谱‑NeRF、姿态‑自由 Gaussian Splatting、稀疏视图、点云配准/检索、密集光场数据集 | RadCLIP（3D slice‑pooling）、Den‑SOFT、RangeLDM、DyBluRF、GGRt、UR‑NeRF、VRHCF、KP‑RED、VRHCF、AR‑NeRF、ViiNeuS、GS‑Pose、SemanticHuman‑HD |
| **5️⃣ 医学影像与健康诊断** | 骨骼动作识别、放射学 VLP、肿瘤/心脏/脑 MRI 诊断、标注噪声抑制、专家热图对齐 | RadCLIP、eCLIP、MEDPNet、Skeleton‑Based Action (NoiseEraSAR)、CoReEcho、DISCN、MONKEYPOX‑Inception、Medical‑VLP (MeDSLIP) |
| **6️⃣ 鲁棒性、域适应与去噪** | 对抗训练、长尾分布、标签不确定性、OOD 检测、主动学习、校正块、半监督 & 伪标签 | AT‑BSL、CDMAD、DACAC/QDMR、Bi‑Level Active Finetuning、Energy‑Correction OOD、PER‑UNet (Motion‑Boundary), … |
| **7️⃣ 数据合成与合成数据增益** | 大规模合成数据集、Synthetic‑to‑Real 桥接、NeRF 生成伪数据、自动标注、混合自监督 | Den‑SOFT、Synthetic Data Survey、CoPA、PAME、Den‑SOFT、RCooper、P‑MapNet、Open‑Stamped Parts、Synthetic AU (Paper 120) |
| **8️⃣ 任务特化与高层推理** | 视觉推理（Raven RPM）、多任务协同学习、可解释性 CAM 解释、可控雨生成、动态姿态预测、视频‑LLM、交互式搜索 | ViTCN、ViTCN‑CoPiNet、ST‑LDM、TRG‑Net、T4P、HawkEye、VideoAgent、V‑HOI‑MLCR、GenerateU、CMiMC |

> **总览**：本日的论文呈现出三大宏观趋势：① **视觉‑语言大模型的跨模态潜能被系统性挖掘**（从 CLIP 框架到专门的医学/工业任务）；② **扩散模型在多模态控制、可解释编辑、以及从 2D→3D 的跨域迁移上取得突破**；③ **轻量化与高效推理（Mamba、二值 Transformer、稀疏融合）在资源受限设备和实时应用中快速成熟**。与此同时，**3D 重建与 NeRF 系列的姿态‑自由、稀疏视图、光场密集化**以及**医学影像的跨模态对齐与噪声鲁棒化**也形成了鲜明的研究热点。

---

## 二、代表性工作深度解读  

### 1️⃣ 视觉‑语言基础模型（CLIP 系列）  

| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **RadCLIP** | 首个面向 2D/3D 放射学的 **Contrastive Language‑Image Pre‑training**，加入 **Slice Pooling** 适配体积 CT/MRI；构建大规模放射学文字‑图像对数据集。 | 切片‑池化适配层 + 多视角对齐；在放射学分类 & 文本‑图像检索上显著优于 CLIP。 | 多中心放射学数据集，分类 Top‑1↑4.2%，检索 Recall↑6%。 |
| **GET** | 将 **CLIP** 的视觉‑语言对齐能力引入 **Generalized Category Discovery (GCD)**，首次利用 **Text Embedding Synthesizer (TES)** 为未标记样本生成伪文本特征。 | 通过 CLIP 文本编码器逆映射生成伪文本；双支路联合学习提升视觉与语义互补。 | 在 CUB‑GCD、ImageNet‑GCD 基准上 SOTA，提升 12%–18% 准确率。 |
| **eCLIP** | 将 **放射科医师的眼动热图** 作为专家标注注入 CLIP，解决医学跨模态 “模态鸿沟”。 | 热图处理 + Mixup 增强；兼容所有 CLIP 变体，无结构改动。 | 零样本诊断、跨模态检索任务均提升 3%–5% 的对齐指标。 |
| **VFMSeg** | 利用 **VFMs（大规模视觉基础模型）** 为 3D 点云跨域 **Unsupervised Domain Adaptation (UDA)** 生成更可靠伪标签。 | 多模态 VFM‑PL 生成图像+点云伪标签 → FrustumMixing 融合；跨模态标签融合提升 9% mIoU。 | 在 Waymo、Argoverse2 长距 3D 分割上达到 SOTA。 |
| **CoLeCLIP** | 开创 **开放域持续学习**，在 **CLIP** 上联学 **任务 Prompt** 与 **跨域类词表**，兼顾 **忘记抑制** 与 **新类适应**。 | Prompt‑based task adapters + 动态词表扩展；兼容零样本与增量学习。 | 11 个公开域数据集，LP 与 VP 两种迁移方案均超过基线 4%–7%。 |
| **GenerateU** | 将目标检测重新定义为 **生成式任务**，采用 **Deformable DETR** + LLM（语言模型）完成 **开放式对象名称生成**，实现 **无类别先验**。 | 生成式检测框架 + 多视角评估指标；对 LVIS 零样本表现接近 GLIP。 | LVIS 零样本 AP 达 42.1（GLIP 43.0），无需类别词表。 |

> **价值**：这些工作把 CLIP 从 “图像‑文本配对” 拓展到 **医学、工业、长尾分类、增量学习、生成式检测** 等多维度任务，展示了 **多模态对齐 + Prompt/文本合成** 的强大通用性。

### 2️⃣ Diffusion 与可控生成  

| 论文 | 贡献概述 | 创新点 | 关键实验 |
|------|----------|--------|----------|
| **MVControl + Surface‑Aligned Gaussian Splatting** | 提出 **Multi‑view ControlNet (MVControl)**，在预训练多视角扩散模型上加入 **边缘/深度/法线/涂鸦** 条件；配合 **SuGaR** 把 3D Gaussians 绑定至网格三角面，实现细粒度几何雕刻。 | 条件模块‑局部+全局嵌入；Hybrid‑diffusion 引导 + SuGaR 解决 Gaussian 几何粗糙。 | 在多视角 3D 生成基准上几何误差 ↓30%，PSNR ↑2.1dB。 |
| **ST‑LDM** | 为 **Text‑grounded Object Generation (TOG)** 设计 **Swin‑Transformer**‑驱动的 **可训练‑无后处理** 框架，支持 **区域‑级引导**（Deformable Feature Alignment）。 | 全局感知自编码器 + 可变压缩比例；层次化视觉‑语言对齐提升定位准确率。 | 在 COCO‑TOG 任务上定位 IoU ↑0.15，生成质量 comparable to Diffusion‑LDM。 |
| **E4C** | Zero‑shot **图像编辑**，通过 **Efficient CLIP Guidance** 与 **随机‑门控优化** 同时提升 **编辑可行性** 与 **文本对齐**。 | 双分支特征共享（保持结构 vs 语义适配）；随机门控搜索快速收敛。 | 在 Imagenet‑Edit、DreamEditBench 上编辑成功率 ↑12%，保持结构相似度 ≥0.85。 |
| **BlindDiff** | 将 **盲图像超分辨** 表述为 **MAP‑based 逆扩散**，引入 **Kernel‑aware 梯度** 与 **MCFormer** 同时估计 HR 图像与退化核。 | 先验‑解耦的噪声+核约束；交替优化实现核与图像相互强化。 | Real‑world SR 数据集上 PSNR ↑1.8dB，模型 FLOPs 降 35%。 |
| **SphereDiffusion** | 针对 **全景球面图像** 设计 **Spherical Geometry‑aware Diffusion**，使用 **文本‑对象对应** 与 **可形变卷积** 抵抗球面畸变。 | 文本‑对象对应建模 + 旋转不变数据增强；提升 FID ↓35%。 | Structured3D 球面生成任务上 FID 0.46（原 0.71）。 |
| **Lodge** | 两阶段 **长舞蹈生成**：全局 Diffusion 生成 **舞蹈原语**，局部 Diffusion 在原语约束下细化动作；加入 **Foot Refine Block** 防止脚部穿透。 | 原语‑驱动层次化扩散 + 足部接触约束。 | 与 DanceDiff 相比，动作流畅度提升 18%，踢脚穿透率下降 90%。 |
| **Isotropic3D** | 只使用 **单个 CLIP 图像嵌入** 进行 **Image‑to‑3D**，通过 **两阶段 Diffusion 微调**（文本→图像→多视图注意力）实现 **各视角一致** 的 3D 内容。 | 替换 CLIP 文本编码器 → 图像编码器；EMA 多视图注意力替代硬 L2 约束。 | 与 DreamFusion 对比，几何对称性 ↑30%，纹理细节 ↑2.3dB。 |
| **DiffFinger** | 将 **DDPM** 应用于 **指纹合成**，克服 GAN 训练不稳定性，实现高保真、强多样性的指纹数据。 | 多阶段噪声去除 + 细粒度指纹特征约束。 | 与真实指纹库特征分布匹配度（KLD）下降 27
