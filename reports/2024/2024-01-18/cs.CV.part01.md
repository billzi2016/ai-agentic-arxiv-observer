# 2024-01-18 · cs.CV · Part 1/1

> 论文数：68 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑01‑18 计算机视觉（cs.CV）每日研究动态报告  

## Ⅰ 热点方向概览  

| 方向 | 主要研究热点 | 代表性论文（标题） |
|------|--------------|-------------------|
| **多模态大模型与视觉‑语言** | 大语言模型 (LLM) 与视觉特征的统一、指令微调、跨模态推理、可解释性 | *SkyEyeGPT*、*SPARC*、*Veagle*、*DiffusionAgent*、*MM‑Interleaved*、*GPT‑4Ego*、*Temporal Insight* |
| **三维重建、几何度量与可视化** | 3D 高效表征（Gaussian Splatting、方向距离场）、纹理/光照逆渲染、姿态驱动变形、跨域特征分离 | *GaussianBody*、*DDM*、*SHINOBI*、*HCVP*、*VMamba*、*WorldDreamer* |
| **分割与检测的弱监督/少标记** | 点级/像素级弱标注、实例‑语义互蒸、结构编码、场景图自训练、实时高效去噪 | *P2Seg*、*SEINE*、*Adaptive Self‑training SGG*、*Fast graph‑based denoising*、*BPDO*、*RMIPM*、*RMP‑SAM*、*OMG‑Seg* |
| **视频理解与生成** | 开放词汇视频实例分割、跨时空动态建模、零‑shot运动控制、统一世界模型 | *BriVIS*、*Motion‑Zero*、*CustomVideo*、*WorldDreamer*、*MAMBA*、*Inflation with Diffusion* |
| **数据集、评估与公平性** | 新型多模态/多任务基准、医学/手术评估、偏差诊断、跨模态攻击 | *SlideAVSR*、*The Manga Whisperer*、*Depth Over RGB*、*Explainable AI for Edge Camera*、*Cross‑Modality Perturbation Attack*、*Bias Mitigation for Vulnerable Classes* |
| **模型压缩、效率与新网络结构** | 轻量化卷积、低秩训练、视觉状态空间、局部聚焦层、快速小目标编码 | *Fast&Focused‑Net*、*ELRT*、*VMamba*、*Neural Echos*、*Fast graph‑based denoising* |
| **生成与编辑的可控性** | Diffusion 程序化、颜色攻击、文本到图像/视频的交互式编辑、批量编辑 | *Locally Adaptive Adversarial Color Attack (LAACA)*、*Diffusion Visual Programmer (DVP)*、*Wavelet‑Guided Text Inversion*、*Edit One for All*、*DiffusionAgent* |

> **总体趋势**：  
> 1. **跨模态统一** 正在从“视觉‑语言特征对齐”向“指令驱动、可解释的多模态生成”跃迁。  
> 2. **弱监督/少标记** 越来越依赖互蒸、结构约束以及自动生成的语言提示来弥补标注缺口。  
> 3. **高效 3D/视频生成** 受益于 **Gaussian Splatting**、**Diffusion** 与 **State‑Space** 结构的结合，实现了更快的训练与更好的细节保留。  
> 4. **公平性、鲁棒性、安全** 成为实际部署的关键考量，出现了针对跨模态 ReID、边缘摄像头偏差以及医学/手术评估的专门工作。  

---

## Ⅱ 代表性工作细分（按方向）

### 1. 多模态大模型与视觉‑语言  

| 编号 | 论文 | 核心贡献 | 方法亮点 | 任务/场景 |
|------|------|----------|----------|-----------|
| 4 | **SkyEyeGPT** | 首个面向遥感 (Remote Sensing) 的统一多模态大语言模型，构建 968k 条高质量 RS 指令数据并采用两阶段指令微调。 | 只用**对齐层**将 RS 视觉特征投射到语言空间，无需额外视觉编码器；采用 **LLM‑based RS Decoder** 直接生成答案。 | RS 图片级/区域级任务（图像描述、视觉定位） |
| 22 | **SPARC** | 提出 **Sparse Fine‑grained Contrastive Alignment**：对每个文本 token 学习对应的图像 patch 组，使用稀疏相似度实现**局部‑全局双重对齐**。 | 仅需 **单样本** 负例，计算开销低；兼顾全局 CLIP 对齐与细粒度对齐。 | 图像‑文本检索、检测、分割、视觉问答等 |
| 68 | **Veagle** | 将视觉特征 **动态投射** 到语言模型内部，提升 VLM 对细节的捕捉能力。 | 引入 **动态机制** 替代静态投射，显著提升 VQA 与图像理解 5‑6% 性能。 | VQA、图像问答、跨模态推理 |
| 41 | **DiffusionAgent** | 将 **语言模型驱动的代理** 与多个专门 Diffusion 模型进行 **零样本路由**，使用树形思考 (Tree‑of‑Thought) 完成语义解析与模型匹配。 | 零训练、基于人类反馈的 **优势数据库**、全程可解释的 **专家导航**。 | 开放域图像生成、跨模态创意指令 |
| 33 | **Advancing Large Multi‑modal Models with Explicit Chain‑of‑Reasoning** | 通过 **LLM 生成的 chain‑of‑thought** 数据集，训练 VLM **主动提问**（Question‑asking）以获取外部知识，提升推理可解释性。 | 结合 **显式推理链** 与 **视觉提问**，在 VLM 中实现主动学习。 | 多任务视觉语言推理 |
| 21 | **Temporal Insight Enhancement** | 解决 MLLM 在视频输入下的 **事件层级幻觉**：将查询/视频分解为 **iconic actions**，用 CLIP、BLIP‑2 预测时间戳，再做对齐。 | 两步 **事件‑时间抽取** 与 **对齐**，显著降低 Charades‑STA 上的时间幻觉。 | 视频问答、事件定位 |
| 55 | **Supervised Fine‑tuning (ViSFT)** | 将 **SFT（指令微调）** 思路引入视觉基础模型，先在若干 **In‑domain** 任务上微调，再在 **Out‑of‑Domain** 基准上验证提升。 | 2 天训练即可对 4.4B 参数 ViT 产生 **跨域** 性能提升。 | Vision‑Language 任务、跨域适应 |

### 2. 三维重建、几何度量与可视化  

| 编号 | 论文 | 核心贡献 | 方法亮点 | 任务/场景 |
|------|------|----------|----------|-----------|
| 6 | **GaussianBody** | 首次将 **3D Gaussian Splatting** 用于 **动态穿戴人体** 重建，提出姿态驱动的显式变形与 **姿态细化**。 | **显式物理先验** + **分辨率分裂**，实现高保真渲染与几何恢复。 | 动态人体渲染、虚拟现实 |
| 9 | **DDM** | 基于 **方向距离场 (DDF)** 定义 **Directional Distance Metric**，实现高效、可微分的 3D 形状相似度度量。 | **相同域的 DDF** 自动对应，无需显式点对点匹配。 | 3D 配准、姿态优化、场景流 |
| 5 | **HCVP** | 引入 **Hierarchical Contrastive Visual Prompt**，在视觉 Transformer 前端生成 **实例依赖的层级 Prompt**，并通过 **Prompt Contrastive Learning** 强化域、任务特征分离。 | **生成式 Prompt** + **层级调制网络**，提升 Domain Generalization。 | 跨域目标识别 |
| 48 | **VMamba** | 将 **Mamba** (状态空间模型) 迁移至视觉，提出 **Visual State‑Space (VSS) 块** 与 **2D Selective Scan (SS2D)**，实现线性时间复杂度的视觉 Backbone。 | **四方向扫描** 融合 2D 结构；多尺度 VSS 设计。 | 多任务视觉感知 |
| 49 | **SHINOBI** | **端到端** 重建**形状‑材质‑光照**，使用 **多分辨率 Hash 编码** 与 **BRDF 优化**，实现 “in‑the‑wild” 对象的可重光渲染。 | **联合相机‑姿态‑BRDF 优化**，类别无关。 | AR/VR、影视资产生成 |
| 31 | **WorldDreamer** | 首个 **通用世界模型**，使用 **离散视觉 Token** 与 **跨模态 Prompt** 进行 **Masked Token Prediction**，实现 **文本‑到‑视频**、**图像‑to‑视频**、**视频编辑**。 | **大语言模型‑式无监督序列建模** + **多模态交互**。 | 通用视频生成、编辑 |
| 47 | **Motion‑Zero** | 零‑shot **运动轨迹控制** 框架，利用 **噪声先验** 与 **U‑Net 注意力空间约束**，实现 **Bounding‑Box Trajectory** 在任意视频 Diffusion 模型上的精准控制。 | **Shift Temporal Attention** 保证时序一致；无额外训练。 | 文本到视频、动画控制 |
| 66 | **Inflation with Diffusion** | 将 **图像超分辨率 Diffusion** 权重 **inflate** 到视频模型，并加入 **Temporal Adapter**，实现 **文本到视频超分辨率**。 | 高效 **权重膨胀** + **时序适配**，兼顾质量与计算。 | 视频超分辨率 |

### 3. 分割、检测与弱/少标注  

| 编号 | 论文 | 核心贡献 | 方法亮点 | 任务/场景 |
|------|------|----------|----------|-----------|
| 3 | **P2Seg** | **点级监督实例分割**，通过 **Mutual Distillation Module (MDM)** 融合 **Semantic→Instance** 与 **Instance→Semantic** 信息。 | 兼顾位置与语义，取得 **PASCAL VOC 55.7 mAP₅₀**、**COCO 17.6 mAP**。 | 实例分割、低成本标注 |
| 13 | **SEINE** | 采用 **结构编码 + 结构‑导向注意力**，对核形核 (chromophobe) 细胞核分割提供 **结构相似性** 引导。 | **Contour‑Based Structure Encoding**、**Position‑guided Attention**。 | 病理图像核实例分割 |
| 14 | **Adaptive Self‑training for Fine‑grained SGG** | 通过 **Class‑specific Adaptive Thresholding with Momentum (CATM)** 为未标注三元组生成伪标签；加入 **Graph Structure Learner** 强化信息流。 | **伪标签自适应阈值** + **MPNN‑兼容**。 | 场景图生成、长尾谓词 |
| 7 | **Fast graph‑based denoising (FGBD)** | 针对 **大规模点云**，提出 **扫描线邻域搜索** + **特征值噪声估计**，实现 **30 fps**、≈1 M 点实时去噪。 | **低成本滤波器选择** 补偿加速误差。 | 点云流媒体、XR |
| 32 | **BPDO** | 基于 **Deformable Attention** 的 **Boundary Points Dynamic Optimization**，逐步优化任意形状文字边界。 | **Text‑Aware Module** 提取中心区域，**动态优化** 提升定位精度。 | 任意形状场景文字检测 |
| 35 | **RMIPM** | **Region Multiple Information Perception Module** 为分割型文字检测提供 **前景、距离、方向** 多模态特征。 | **Plug‑and‑play**，兼容任意分割框架。 | 场景文字检测 |
| 40 | **ContextMix** | 面向工业视觉检测的 **上下文‑混合** 数据增强：将整个图像 **缩放并混入** 批内其他图像，实现 **尺寸多样** 与 **遮挡特征** 学习。 | **极低计算开销**，显著提升不平衡工业数据集。 | 工业缺陷检测 |
| 43 | **SVIPTR** | 采用 **Vision Permutable Extractor** 将 **局部‑全局自注意力** 与 **金字塔结构** 结合，实现 **超轻量**、**输入长度不敏感** 的文字识别。 | **SVIPTR‑T / SVIPTR‑L** 两种规模，兼顾速度与精度。 | 场景文字识别 |
| 28 | **MAMBA** | 视频目标检测记忆结构 **Memory Bank**：轻量 **Key‑Set Construction** + **Fine‑grained Feature‑wise Updating**，并通过 **Generalized Enhancement Operation (GEO)** 融合特征层级。 | **显著提升 FPS**（9.1‑12.6）与 mAP（≈84%）。 | 视频目标检测 |
| 59 | **RMP‑SAM** | 将 **Dynamic Convolution** 与 **Decoupled
