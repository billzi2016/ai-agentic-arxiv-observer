# 2024-04-24 · cs.CV · Part 1/1

> 论文数：69 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑04‑24 计算机视觉（cs.CV）当日研究动态报告**  
（共 69 篇论文，全文基于摘要原文撰写，未添加任何未出现的信息）

---

## Ⅰ. 热点方向概览  

| 方向 | 代表性工作 | 关键技术/创新点 | 主要任务/应用 |
|------|------------|----------------|----------------|
| **医学 3D 图像自监督与层次表征** | MiM、Adam‑v2、EquiLoPO、On‑the‑fly 3D‑SSL 系列 | Mask‑in‑Mask 预训练、层次化 token、跨层对齐、局部‑全局可分解性、SO(3) 连续等变性 | 3D CT/ MRI/ 超声分割、器官/病灶/肿瘤检测、解剖层级特征学习 |
| **多模态/视觉‑语言大模型** | ImplicitAVE、CatLIP、Multi‑MaP、SPARO、MoDE、FairDeDup、MMT‑Bench、Cantor、M‑ICL 调研 | 多模态数据集（图文+隐式属性）、CLIP‑Adapter、跨模态代理学习、选择性注意、数据专家聚类、链式思考 (CoT) | 隐式属性抽取、视觉分类/检索、视觉多聚类、鲁棒零样本推理、偏见消除 |
| **自监督 / 大规模预训练的效率提升** | CatLIP、CatLIP‑Pre‑training、Vision‑Transformer‑ADA、Mamba 调研 | 将对比学习转化为分类、弱监督适配器、ViT 即插即用、状态空间模型（Mamba） | 加速预训练、跨域适配、资源受限设备部署 |
| **图像压缩、去雾、重建、超分** | Domain Adaptation for Learned Image Compression、PriorNet、Real‑Time Compressed Sensing、DeepFeatureX Net、Editable Image Elements | 监督适配器、轻量化多维交互注意、整数‑8 编码、特征过滤、图像元素编码 | 学习式压缩、单幅去雾、HSI 实时重建、DeepFake 检测、图像编辑 |
| **点云与三维几何重建** | Building‑PCC、OMEGAS、ESR‑NeRF、3D Human Pose (BlendMimic3D)、LiDAR OOD、ActiveRIR | 城市建筑点云完成基准、Gaussian‑Splatting 引导分割、光线追踪场景逆渲染、混合姿态数据集、合成 OOD 样本、主动声学采样 | 城市三维建模、对象级网格提取、可发光体重建、姿态估计、自动驾驶感知 |
| **视频/动态场景理解与生成** | ViViDex、MotionMaster、Raformer、ODMixer、NeRF‑XL、Step Differences、Long‑form Video Prior | 视觉‑驱动多指操控、训练‑免费相机运动转移、冗余感知 Transformer、细粒度时空 MLP、跨 GPU NeRF 分布式训练、视频指令差异检测 | 机器人 dexterous manipulation、可控相机运动、视频线线体修复、地铁 OD 预测、长时序视频先验 |
| **鲁棒性、OOD 与对抗安全** | ImageNet‑ES、LiDAR OOD、Steal‑Now‑Attack‑Later、Black‑Box Latency Attack、SAM‑EIG、Vision‑Transformer‑ADA | 环境/传感器协变 shift、合成 OOD 生成、黑箱时延攻击、交互式分割信息增益评估、ViT 对抗域适配 | 真实世界分布漂移检测、自动驾驶异常检测、模型安全评估 |
| **特定场景 / 应用** | Pedestrian Risk (P‑PET)、Complex Structure Tensor、Ada‑DF、HDBN、MAS‑SAM、MAS‑SAM‑Adapter、Sign Language YOLOv5、Mammo‑CLIP、RetinaRegNet、Deep RAW SR、GAN‑HA、SRAGAN、CharacterFactory、Sketch2Human、PuLID | 预测后侵占时间、复数结构张量、标签分布自适应、混合 GCN‑Transformer、海洋动物适配器、轻量 OCR‑心电、三维高分辨率、双判别 GAN、字符恒定身份、几何‑外观可分离、快速 ID 定制 | 行人安全实时评估、细粒度生物特征、表情识别、动作识别、海洋动物分割、手语识别、乳腺癌 CAD、视网膜配准、RAW 超分、红外‑可见图像融合、风格迁移、角色生成、ID 定制等 |

---

## Ⅱ. 代表性工作深度剖析  

### 1. 医学 3D 图像自监督学习（SSL）系列  

| 论文 | 关键贡献 | 方法细节 | 数据/实验 |
|------|----------|----------|-----------|
| **MiM: Mask in Mask Self‑Supervised Pre‑Training for 3D Medical Image Analysis** | 首创 **Mask‑in‑Mask (MiM)** 框架，在 3D MAE 基础上引入多层次掩码（粗细粒度）实现层次化视觉 token 学习；跨层对齐机制强制解剖结构相似性；结合 **Hybrid Backbone** 兼顾效率与层次特征。 | 1) 对体积数据进行多尺度切块掩码；2) 同时重建细粒度与粗粒度体素；3) 相邻尺度之间加 **Cross‑Level Alignment** 损失；4) 在大规模 CT（>10k）上预训练。 | 在 13 个公开器官/病灶/肿瘤分割与疾病分类数据集上，MiM 超越所有现有 SSL（MAE、MoCo‑v2 等）并在规模化预训练后进一步提升。 |
| **Adam‑v2: Representing Part‑Whole Hierarchies in Foundation Models** | 将解剖层级关系显式编码为三大自监督任务：**Localizability**、**Composability**、**Decomposability**。通过 **Adam‑v2**（基于 Adam 系列）提升 10 项医学下游任务（Zero‑Shot / Few‑Shot / Full‑Fine‑Tune）。 | 1) 局部化分支学习不同解剖模式的区分特征；2) 组合分支在 Parts→Whole 方向学习；3) 分解分支在 Whole→Parts 方向学习；整体采用统一 SSL 优化。 | 与 11 种基线（包括大型医学模型）对比，在 10 项任务上取得显著提升，证明层级学习带来更通用且语义丰富的嵌入。 |
| **EquiLoPO: Equivariant Network on SO(3) with Unconstrained Filters** | 首个 **连续 SO(3) 等变卷积** 方案，使用不可约表示（Fourier 基）实现真正的旋转等变性；引入局部激活函数保持等变性。 | 1) 组卷积采用 Irreducible Representations；2) 在 ResNet 风格网络中堆叠此层；3) 对医学 3D 体积（MedMNIST3D）进行评测。 | 在 10+ 任务上均优于离散旋转卷积和可导卷积，验证连续等变性对医学体积数据的优势。 |

**趋势**：从 **单尺度 MAE** 向 **层次化、跨尺度对齐** 迁移；自监督目标逐步渗透 **解剖层级结构**、**连续等变性**，并通过大规模（>10k）体积预训练提升 **基础模型** 的通用性。

---

### 2. 多模态 / 视觉‑语言大模型（LLM/CLIP）创新  

| 论文 | 数据/任务 | 方法亮点 |
|------|-----------|----------|
| **ImplicitAVE** | 首个公开 **68k** 训练、**1.6k** 测试的 **隐式属性值抽取** 多模态数据集（含商品图像）。 | 基于 **MLLM**（6 种最新模型）进行系统评测，发现隐式价值抽取仍是难点；提供完整代码、数据开源。 |
| **CatLIP** | 将 **Web‑scale 图文对齐** 预训练从 **对比学习** 迁移到 **分类任务**，省去成对相似度计算。 | 训练速度提升 **2.7×**，在检测、分割等多任务上保持高质量表征。 |
| **Multi‑MaP** | 通过 **CLIP** 编码的图文嵌入 + **GPT‑4** 生成用户关键词对应的文本上下文，实现 **视觉多聚类** 的个性化选择。 | 引入 **Reference Word Constraint** 与 **Concept‑level Constraint** 学习最优文本代理；在所有基准多聚类任务上领先。 |
| **SPARO** | 对 **CLIP / DINO** 编码加入 **Slot‑wise 选择性注意**（每个 attention head 对应单独概念），形成 **可解释、组合性强** 的表示。 | 在 ImageNet、SugarCrepe 等鲁棒性、组合性基准上分别提升 **+14% / +4%**；提供概念插拔实验与可视化。 |
| **MoDE** | 通过 **语义聚类** 将大规模 Web 图文数据划分为 **数据专家**（每个专家训练在同一簇上），在推理时依据任务元数据加权组合。 | 4 个 ViT‑B/16 专家在 **Zero‑Shot 分类** 上跑赢 OpenAI ViT‑L/14，且训练成本降低 **<35%**。 |
| **FairDeDup** | 在 **SemDeDup** 去重框架上加入 **公平约束**，在去重同时削弱种族/性别偏差。 | 在 CLIP‑style 模型上对 **FairFace / FACET** 改善显著，Zero‑Shot 性能保持不变。 |
| **MMT‑Bench** | 建立 **31,325** 题、**32** 元任务、**162** 子任务的 **多模态大模型评测基准**，涵盖视觉问答、导航、规划等。 | 评测 30+ LVLM（GPT‑4V、Gemini‑ProVision、InternVL‑Chat 等），揭示当前模型在高阶推理、跨域任务上的显著差距。 |
| **Cantor** | 将 **Chain‑of‑Thought** 融入 **MLLM**，提出 **感知‑决策** 双阶段框架；感知阶段先生成视觉上下文摘要，决策阶段使用 MLLM 进行多模态 CoT 推理。 | 在两大型视觉推理数据集上显著提升，且无需微调或真值 CoT 标注。 |
| **What Makes Multimodal In‑Context Learning Work?** | 对 **IDEFICS、OpenFlamingo** 等开源多模态模型进行 **M‑ICL** 系统评估。 | 关键发现：M‑ICL 主要依赖 **文本**，图像贡献极小；简单多数投票几乎等价于复杂 RICES 策略。 |

**趋势**：  
- **数据层面**：公开 **ImplicitAVE**、**MoDE** 之类的大规模、多模态、带有显式语义划分的数据集。  
- **模型层面**：从 **对比学习** 向 **分类/伪标签**、**Adapter‑Prompt**、**Slot‑wise 注意** 迁移，实现 **加速** 与 **可解释**；利用 **LLM**（GPT‑4）为视觉聚类、CoT 生成提供语言上下文。  
- **公平/去重**：在大规模去重过程中加入 **公平约束**，兼顾效率与伦理。

---

### 3. 图像压缩、去雾、重建、超分  

| 论文 | 场景 | 核心技术 |
|------|------|-----------|
| **Domain Adaptation for Learned Image Compression with Supervised Adapters** | 将已有 **LIC** 编码器适配到多个 **目标域**（如医学、艺术） | 为每个域在 **解码器** 旁插入 **Adapter**，使用 **Gate Network** 加权融合；无遗忘、提升目标域 **Rate‑Distortion (R‑D)** 效率。 |
| **PriorNet** | 轻量化 **图像去雾**，模型仅 **18 KB** | 引入 **Multi‑Dimensional Interactive Attention (MIA)** 捕捉不同尺度雾特征；统一卷积核、skip 结构，保持细节与颜色保真。 |
| **Real‑Time Compressed Sensing for Joint Hyperspectral Image Transmission and Restoration for CubeSat** | 低算力 **CubeSat** 上的 **HSI** 传输与恢复 | **整数‑8 线性投影** + 双流解码器，实现 **实时压缩感知**；对抗 stripe 效应、噪声鲁棒。 |
| **DeepFeatureX Net** | **DeepFake / 合成图像** 检测，重点提升 **跨架构泛化** | 三路 **Base Model**（Diffusion、GAN、真实）分别提取特征后拼接；利用 **不平衡数据** 强化每类判别；在 JPEG 压缩与跨架构测试中领先。 |
| **Editable Image Elements** | 通过 **Diffusion** 实现 **局部图像编辑**（resize、rearrange、de‑occlusion 等） | 学习 **Image Elements**（可编辑的离散表示），解码时由 Diffusion 生成逼真图像；提供“编辑‑即‑渲染”工作流。 |
| **PuLID** | **ID 定制**（在文本‑‑图像生成中保留特定人物身份） | 同时训练 **Lightning T2I** 与 **普通 Diffusion**，使用 **Contrastive Alignment** 与 **Accurate ID Loss**；保持背景、光照一致性。 |
| **Deep RAW Image Super‑Resolution (NTIRE‑2024)** | 2× **RAW Bayer** 超分，考虑未知噪声/模糊 | 赛题汇总 45 份方案，展示 **空间‑频域、Transformer、CNN‑GAN** 等混合技术在 RAW 域的最新进展。 |

**趋势**：轻量化、跨域适配、**整数运算** 成为边缘设备（移动端、卫星、车载）部署的关键；同时 **Diffusion** 逐渐从 **生成** 向 **编辑**、**ID 定制** 方向扩展。

---

### 4. 点云、三维重建与几何生成  

| 论文 | 任务 | 创新点 |
|------|------|--------|
| **Building‑PCC** | 城市建筑点云 **完成**（补全）基准 | 首个真实城市建筑点云完整度评测数据集；系统评估多种深度学习完成方法，分析遮挡、吸收、反射等关键挑战。 |
| **OMEGAS** | 大场景 **对象
