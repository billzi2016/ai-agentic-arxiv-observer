# 2026-01-21 · cs.CV · Part 1/1

> 论文数：89 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑01‑21 cs.CV 当日研究动态报告  

**报告原则**  
- 全部信息均取自摘要，未出现的推断严格禁止。  
- 专有名词（模型、数据集、方法）均保留原英文。  
- 报告结构分层清晰：先概览热点方向 → 汇总共性 → 逐篇阐释核心贡献、方法亮点、实验场景。  
- 兼顾学术深度与科普可读性，让非专业读者也能抓住技术要点。  

---

## 1️⃣ 今日热点方向概览  

| 序号 | 热点方向 | 代表性子任务 / 应用 | 关键技术趋势 |
|------|----------|-------------------|--------------|
| 1 | **医学影像弱监督与多模态分割** | Scribble‑supervised、跨机构/跨模态联合训练、3D Patch‑based 分割 | 双教师学习 (SDT‑Net)、动态教师切换、层级一致性 (HiCo)；通用调和 (U‑Harmony)；位置感知注意力 (LocBAM) |
| 2 | **视频推理、实时增强与连续理解** | 视频推理增强、视频字幕、流媒体记忆、交互式直播分析 | 模糊控制自适应模型切换、可学习帧选择 (LFS)、层级 KV‑Cache 记忆 (HERMES)、交互式森林分析 (Forest‑Chat) |
| 3 | **扩散模型在生成、进化建模与检测中的突破** | 医学进程模拟、空间推理、图像生成质量提升、生成图像检测 | 解剖引导潜在扩散 (AG‑LDM)、3D Scratchpad、Diffusion Epistemic Uncertainty (DEU)、Mirai‑Foresight、VoidFace 防御 |
| 4 | **大规模视觉‑语言模型 (VLM) 与多模态大模型** | 税onomic 分类、远程感知森林变化、医学 VLM 表征分析、跨模态检索 | 层级推理 (VL‑Taxon)、多模态对象检测 (M2I2HA)、跨模态对齐 (UniRoute)、LLM‑驱动交互 (Forest‑Chat) |
| 5 | **自监督、对比学习与数据高效学习** | 2D‑VoCo 体积对比、稀疏帧语义反馈、弱监督语义分割、伪标签过滤 | Slice‑level 对比学习、稀疏帧语义反馈 (FeedbackSTS‑Det)、Pick Reliable Pixels (PRP) |
| 6 | **三维重建、场景理解与渲染** | 4D 重建驱动视频重渲染、3D Gauss‑Splatting 压缩、光照分解与混合、3D‑to‑2D 场景完成 | 3D‑GS 压缩 (POTR)、RayRoPE 多视角编码、LaVR 融合 4D 重建潜在、LuxRemix 光照分解 |
| 7 | **生成式模型安全与隐私防护** | Diffusion‑generated 图像检测、面部换脸防御、深度泄露攻击 | DEUA、VoidFace、Deep Leakage with Generative Flow Matching Denoiser、DP‑DP (Differential Privacy) |
| 8 | **行业细分应用** | 无人机检测、时尚检索、牙科植入规划、自动皮肤癌检测、交通感知、古陶瓷分类、手势估计等 | SimD3 合成数据、LookBench 基准、RegFreeNet、READ‑Net、DrivIng、Synthetic Data Augmentation for Porcelain、DeltaDorsal 等 |

---

## 2️⃣ 方向一：医学影像弱监督与多模态分割  

### 2.1 共性技术脉络  
1. **弱标签稀疏化**：Scribble、标记点或仅图像级标签导致伪标签噪声。  
2. **教师‑学生双网络**：通过可靠教师生成高置信度伪标签，再指导学生学习。  
3. **动态教师切换**：在 SDT‑Net 中通过 **Dynamic Teacher Switching (DTS)** 自动挑选更可信的教师。  
4. **层级一致性**：在特征层面强制 **Hierarchical Consistency (HiCo)**，从低层到高层对齐。  
5. **跨模态/跨机构统一学习**：U‑Harmony 引入 **Universal Harmonization** 与 **domain‑gated head**，在一次训练中兼容多源数据。  
6. **位置/空间感知**：LocBAM 用显式位置编码显著提升 3D Patch‑based 分割的全局感知。  

### 2.2 代表性工作详解  

| 论文 | 核心贡献 | 方法亮点 | 任务与数据 |
|------|----------|----------|------------|
| **[1] SDT‑Net** | 第一次在 scribble‑supervised 医学分割中引入“双教师‑单学生”结构，实现对稀疏标注的高效利用。 | - **Dynamic Teacher Switching (DTS)**：依据教师的置信度动态切换。<br>- **Pick Reliable Pixels (PRP)**：在伪标签中只保留高置信像素。<br>- **Hierarchical Consistency (HiCo)**：多层特征对齐。 | 心脏 MRI (ACDC) & 心血管 MR (MSCMRseg) |
| **[4] 2D‑VoCo** | 将原本耗显存的 3D 对比学习 **VoCo** 迁移到 2D 切片，显著降低计算成本。 | - Slice‑level 对比学习捕获空间‑语义特征。<br>- 预训练后与 CNN‑LSTM 结合，实现多器官损伤分类。 | RSNA 2023 Abdominal Trauma CT |
| **[7] U‑Harmony** | 提出 **Universal Harmonization**，实现一次性联合训练多机构、跨模态医学分割模型。 | - **Domain‑gated head**：在同一网络中保留各数据集特有分布。<br>- 顺序 **Normal‑ then‑Denormalize** 消除域差异。 | 跨机构脑病灶 3D 分割（多源） |
| **[19] CPF‑CTE** | 通过 **Context Patch Fusion** 与 **Class Token Enhancement** 改善弱监督语义分割。 | - **CF‑BiLSTM** 捕获补丁间双向空间依赖。<br>- 可学习 **class tokens** 动态编码类别语义。 | PASCAL VOC 2012、MS COCO 2014（图像级标签） |
| **[34] LocBAM** | 为 3D Patch‑based 分割注入显式位置上下文，解决低覆盖率下的全局信息丢失。 | - **Location‑aware Attention Module (LocBAM)** 通过坐标注意力强化位置感知。 | BTCV、AMOS22、KiTS23（器官分割） |
| **[41] EroSeg‑AT** | 结合 **Erosion Attack** 的像素级置信度选择进行对抗训练，提高分割鲁棒性。 | - 逐层 **敏感像素挑选 → 传播扰动**，破坏语义一致性来强化模型。 | 标准语义分割基准（未指明） |
| **[45] LiViBench**（虽然是视频基准，但与**交互式直播**密切相关） | 首个覆盖 **交互式直播** 场景的 **omnimodal** 基准，带有实时弹幕、语音、视频三模态。 | - 半自动标注工作流融合多 LLM。<br>- 两阶段指令微调 + Video‑to‑Comment Retrieval (VCR)。 | 24 项直播任务，覆盖感知、推理、评论检索 |
| **[46] SpatialV2A** | 构建 **BinauralVGGSound** 数据集并提出端‑边协同 SR 框架，实现空间音频生成。 | - 前端边缘生成低分辨率，后端区分前景/背景采用 **diffusion‑SR** 与 **轻量 SR** 混合。 | 视频‑音频同步生成（VGGSound 扩展） |

---

## 3️⃣ 方向二：视频推理、实时增强与连续理解  

### 3.1 共性技术趋势  
- **资源自适应**：通过模糊控制器或实时资源监测，在不同算力/带宽条件下切换模型规模（如 **FC‑r**、**HERMES**）。  
- **帧选择与多样性**：学习式帧采样 (LFS) 兼顾 **事件相关性** 与 **时间多样性**，避免均匀采样导致的信息冗余。  
- **记忆层级化**：HERMES 把 KV‑Cache 视作 **层级记忆**，实现低延迟的流式视频理解。  
- **多模态交互**：Forest‑Chat 将 LLM 与 VLM 融合，实现 **自然语言驱动的森林变化分析**。  

### 3.2 代表性工作  

| 论文 | 核心贡献 | 方法亮点 | 任务/数据 |
|------|----------|----------|-----------|
| **[2] Adaptive Video Inference Enhancement** | 通过 **Fuzzy Controller (FC‑r)** 动态选模型，实现资源利用与推理性能的平衡。 | - 利用目标设备实时资源信息进行 **模型尺度切换**。<br>- 融合相邻帧的时空相关性提升推理质量。 | 视频推理（未指明数据集） |
| **[5] LFS** | 首个 **Learnable Frame Selector**，显式建模 **时间重要性** 与 **事件关联**，并通过 LLM 反馈进行学习。 | - **Stratified** 采样保证覆盖；<br>- 通过冻结的视频‑LLM 获得 **caption‑driven** 监督。 | 两大公共视频字幕基准 + 新建 ICH‑CC |
| **[20] HERMES** | **KV‑Cache** 作为层级记忆，实现 **流式视频** 的实时、低显存理解。 | - 仅复用 Compact KV‑Cache，无需额外计算。<br>- 相比 Uniform Sampling **降低 68%** 视频 Token，仍保持或提升精度。 | 多项流式视频基准 |
| **[45] LiViBench**（同上） | 首套 **交互式直播** 基准，覆盖 24 项任务（感知、推理、弹幕检索）。 | - 多模态（视频、语音、实时弹幕）统一标注；<br>- **两阶段指令微调** + **VCR** 模块提升评论利用。 | 交互直播视频 |
| **[46] SpatialV2A**（同上） | 用 **BinauralVGGSound** 训练 **视觉引导空间音频** 生成框架。 | - 前景采用 **diffusion‑SR**，背景使用 **轻量 SR**，实现细节恢复与计算平衡。 | 视频‑音频对齐 |
| **[43] LDF‑VFI** | **Local Diffusion Forcing**，一次性对整段视频采用 **auto‑regressive diffusion transformer**，解决帧间不一致。 | - **Skip‑concatenate** 采样保持长程时间一致性。<br>- 稀疏局部注意 + tiled VAE 兼容 4K。 | 视频帧插值（VFI） |
| **[66] StableWorld** | **Dynamic Frame Eviction** 机制，实时剔除质量下降帧，防止交互式视频的漂移。 | - 只保留 **几何一致** 帧，显著提升长期交互视频的稳定性。 | 多个交互式视频生成模型（Matrix‑Game、Open‑Oasis、Hunyuan‑GameCraft） |

---

## 4️⃣ 方向三：扩散模型的生成、进化建模与检测  

### 4.1 共性技术脉络  
1. **解剖/结构约束**：在医学/三维场景生成中直接注入 **解剖或几何先验**（AG‑LDM、3D Scratchpad）。  
2. **不确定性衡量**：将 **Epistemic Uncertainty** 与 **Aleatoric Uncertainty** 区分，提升生成图像检测鲁棒性（DEUA）。  
3. **前瞻/未来信息注入**：Mirai 通过 **foresight**（未来 token 信号）加速 AR 视觉生成收敛。  
4. **防御层面**：VoidFace 通过 **路径级扰动** 抑制 diffusion‑based 换脸的身份泄露。  

### 4.2 代表性工作  

| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|----------|
| **[3] AG‑LDM** | 首个 **Anatomically Guided Latent Diffusion**，在脑 MRI 进程建模中实现解剖一致性。 | - 将基线解剖、噪声后态、临床变量直接融合到 **latent diffusion** 输入层。<br>- 轻量 **WarpSeg** 为 3D 组织分割提供解剖监督。 | ADNI 31 713 对比对，零-shot OASIS‑3 |
| **[6] 3D Scratchpad** | 引入 **3D spatial scratchpad**，在 VLM 生成前先进行 3D 物体布局推理。 | - 可编辑 3D Mesh 作为中介；<br>- 通过 **agentic scene planning** 完成放置、朝向、视角选取。 | GenAI‑Bench 文本对齐提升 32% |
| **[9] DEUA** | 把 **Diffusion Epistemic Uncertainty (DEU)** 与 **asymmetric loss** 结合，提高生成图像检测的泛化。 | - 使用 **Laplace Approximation** 估计模型不确定性。<br>- 不对称损失增大分类间距。 | 大规模生成图像检测基准 |
| **[12] Mirai** | 在 AR 视觉生成中加入 **foresight**，显著加速收敛并提升质量。 | - **Mirai‑E**：显式注入未来 token 信息。<br>- **Mirai‑I**：隐式双向表征对齐。 | LlamaGen‑B ImageNet 条件生成 FID 从 5.34 → 4.34 |
| **[13] LaVR** | 使用 **大型 4D 重建模型的潜在空间** 作为几何条件，实现高质量 **视频再渲染**。 | - 隐式几何潜在避免显式深度估计错误。<br>- 融合 **source camera poses** 与潜在，实现 SOTA。 | 视频再渲
