# 2023-12-12 · cs.CV · Part 1/1

> 论文数：114 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑12‑12 cs.CV 研究动态报告  
**来源**：arXiv（第 1 页 / 共 114 篇）  

> **报告原则**  
> - 完全基于摘要，严格不捏造任何信息。  
> - 专有名词、模型、数据集、方法名称均保留原英文（不翻译）。  
> - 每篇论文均列出 **核心贡献 / 方法亮点 / 主要任务 / 所用数据或应用场景**。  
> - 同一技术方向的论文先概括共性，再逐篇指出区别与创新点。  
> - 报告结构：热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势 → 数据/评测资源概览。  
> - 为非专业读者加入简要科普解释，力求信息密度高、语言通顺。  

---

## 1．总体趋势概览  

| 方向 | 论文数量 | 主要技术突破 | 关键应用 | 明显趋势 |
|------|----------|--------------|----------|-----------|
| **Diffusion / Generative Modeling** | 20+ | LoRA‑enhanced蒸馏、控制网络（ControlNet/Consistency Models）、流匹配、Deep Equilibrium、混合多模型、基于SSL的条件生成、显著降低推理时间与显存 | 高分辨率图像/视频合成、3D场景/点云、海量文本‑图像跨模态 | 1）**参数高效**（LoRA、稀疏蒸馏） 2）**跨模态控制**（ControlNet‑to‑CM、FreeControl） 3）**大尺度“混合”生成**（Diffusion Cocktail、WaterHE‑NeRF） |
| **Vision‑Language / 多模态大模型** | 18+ | 新数据集（RTM、Remote‑Sensing RTM、SeasFire）、对齐策略（跨模态对齐、对比学习、部分视频‑语言对齐）、零样本/开放词汇检测、跨域CLIP迁移、Hallucination抑制 | 文本伪造检测、遥感图像检索、医学报告‑图像对齐、图文检索、视频‑语言任务 | 1）**无标注自监督**（Ground Remote Alignment、ViT‑Pre‑training） 2）**跨域知识迁移**（CLIP → point cloud、CLIP RNN） 3）**安全/可靠性关注**（Hallucination Contrastive、编辑检测） |
| **3D/NeRF 与点云生成** | 15+ | Water‑ray Tracing NeRF、SDF‑based 3D portrait editing、Procedural Interaction Generation、点云扩散 Transformers、Fast DiT‑3D、Pose‑free Novel‑View Synthesis、4D SceneFormer、SMERF、Colmap‑Free 3D‑Gaussian | 水下场景重建、3D人像编辑、交互式3D对象生成、实时渲染、跨模态 4D 场景理解 | 1）**光学物理建模**加强（WaterHE‑NeRF） 2）**数据稀缺补齐**（Procedural Generation） 3）**显存/计算节约**（PatchMorph、FastDiT‑3D、SMERF） |
| **低算力 / 参数高效** | 12+ | LoRA + Distillation、ANN‑to‑SNN 超低时延、MaxQ‑N:M 稀疏、READ Adapter、轻量化 SOD 网络、可调节 ARTran 、SNN 能耗优化 | 移动端推理、Neuromorphic 硬件、实时姿态估计、边缘计算 | 逐步从 **模型压缩**（LoRA、N:M）转向 **算法层面压缩**（SNN、READ）以及 **可调节/自适应**（ARTran、SaTQA） |
| **医学图像 / 痛感 / 病理** | 9+ | 痛感强度回归（AHDI）、自监督–对比学习的组织染色分离（CLASS‑M）、高屈光不正 OCT 筛查（ARTran）、大语言模型辅助的医学图像少样本学习（TransMed）、医学 CLIP 调研（CLIP Survey） | 疼痛评估、组织病理分类、眼底疾病筛查、跨模态医学检索 | **少标注学习**（对比学习、LLM 提示） 与 **跨模态对齐**（CLIP→医学）同步上升 |
| **自动驾驶 / 远程感知** | 8+ | SAR ATR 基准（五模型、三数据集）、MWSIS 弱监督实例分割、光流加速（Context‑Aware Iteration Policy）、N:M 稀疏（MaxQ）在检测/分割上提升、3D LiDAR Open‑Vocabulary（OpenSight） | SAR 目标识别、车道/行人检测、光流估计、点云检测、跨域 3D 检测 | **多模态融合**（视觉‑LiDAR）和 **轻量化压缩**（稀疏、适配器）是主流趋势 |
| **安全 / 对抗 / 鲁棒性** | 6+ | 图‑基 Loop‑Closure 对抗攻击（Adversarial‑LCD）、Salient Spatial Transform Attack（SSTA）、Distribution‑Transform Attack（DTA）、对比学习提升 MLLM 幻觉抑制、对抗训练在检索（CA‑TRIDE） | SLAM 安全、文本伪造检测、跨模态攻击、图像检索鲁棒性 | **从图像层面到图结构层面的攻击**多样化；**对抗训练 + 对比学习** 成为提升鲁棒性的主流思路 |
| **新数据集 / 基准** | 9+ | RTM（真实文本篡改）、CatMask‑HQ（猫脸标注）、CholecTrack20（外科工具追踪）、SeasFire（野火多变量数据立方）、Surgical Tracking、UNBC/BioVid 痛感、MVTec AD / VisA / Uni‑Medical 等 | 文本伪造、外科手术、环境监测、痛感评估、异常检测 | **真实、跨域、标注成本低**的多模态数据集在各子领域迅速出现，推动无标注/弱监督方法的发展。 |

> **核心趋势**  
> 1. **“大模型 + 高效压缩”**：LoRA、N:M 稀疏、Deep Equilibrium（GET）等技术在保持质量的前提下显著降低显存/算力。  
> 2. **“生成模型即控制平台”**：ControlNet、FreeControl、Turbo、Consistency Models 等让扩散模型能够接受多种空间/结构条件，实现交互式内容创作。  
> 3. **“跨模态自监督”**：从 CLIP‑to‑point‑cloud、Ground Remote Alignment、VLM 零样本检索到 “Hallucination‑aware 对比学习”，跨域对齐已从小样本转向大规模无标注训练。  
> 4. **“3D 生成走向物理感知”**：光线追踪、SDF、一致性损失、散射模型等被引入 NeRF 与点云生成，以适应水下、医学、机器人等真实光学环境。  
> 5. **“安全与鲁棒并重”**：对抗攻击从图像层面拓展到图结构（LCD）和多模态（MLLM 幻觉），并出现针对大模型的专门防御（CA‑TRIDE、DTA）。  
> 6. **“数据与评测驱动”**：大量真实场景数据集（RTM、SeasFire、CholecTrack20、CatMask‑HQ）同步出现，为弱监督、跨域迁移提供实验平台。  

---

## 2．热点方向深度拆解  

### 2.1 Diffusion / 生成模型的高效化与可控化  

| 编号 | 核心贡献 | 关键技术细节 | 任务/数据 |
|------|----------|--------------|-----------|
| **[1]** LoRA‑Enhanced Distillation on Guided Diffusion Models | 将 **Low‑Rank Adaptation (LoRA)** 与 **模型蒸馏** 结合，实现 **推理时间 + 50 %显存** 的双重压缩。 | 在蒸馏前先对 Stable Diffusion 进行 LoRA 参数化，蒸馏阶段不增加显存，且保留文本‑图像对齐。 | 高分辨率图像合成（Stable Diffusion） |
| **[13]** CCM: Adding Conditional Controls to Consistency Models | 探索 **ControlNet** 在 **Consistency Models (CM)** 上的迁移，提出 **轻量 Adapter** 训练方式，实现 **edge / depth / pose** 等低层控制。 | 三种迁移策略：直接迁移、重新训练 CM + ControlNet、Adapter 共享训练（Consistency Training）。 | 文本‑图像统一生成，增强细节与真实感控制 |
| **[58]** Boosting Latent Diffusion with Flow Matching | 用 **Flow Matching** 为 **Latent Diffusion** 加速：小型扩散模型提供多样性，Flow Matching 将其映射到高分辨率。 | 冻结扩散网络，训练卷积解码器匹配噪声流；实现 1024²、2048² 高分辨率生成，计算成本几乎不变。 | 大分辨率图像合成（艺术、摄影） |
| **[69]** DiffMorpher | 首个 **LoRA‑插值 + 噪声插值** 的 Diffusion‑based 图像渐变（morphing）方法。 | 为两张源图分别学习 LoRA，线性插值 LoRA 参数 + 噪声，实现语义平滑转移；额外 **attention‑interpolation** 与新采样表。 | 跨域图像变形、视觉艺术 |
| **[71]** Holoported Characters | 真实时间 4K **Free‑viewpoint** 渲染，利用 **稀疏 4 台摄像** + 3‑stage 神经管线（Skeleton‑driven Mesh、视图‑依赖纹理、图像‑refinement）。 | 只在训练阶段使用密集多视图；推理阶段纯粹四摄像头输入，实现 4K/实时。 | 交互式远程呈现、虚拟主持人 |
| **[83]** COLMAP‑Free 3D Gaussian Splatting | **无需 SfM**，直接以视频流顺序 **增量** 构造 **3D Gaussian**，实现姿态估计 & 新视点合成。 | 采用显式点云 + 连续帧对应，用 **特征对齐** 与 **姿态优化** 同步进行。 | 真实视频→即时3D重建（AR/VR） |
| **[94]** SMERF | **层次化分块 + 蒸馏** 的 **Streamable Memory‑Efficient Radiance Fields**，在大场景（>300 m²）实现 **实时 6‑DOF** 浏览。 | 采用 **层次模型划分** 限制显存，使用 **双向蒸馏** 保证细节一致性。 | 大规模室内/室外场景实时渲染（移动端） |
| **[105]** Diffusion Cocktail (Ditail) | **训练‑free** 的 **多模型混合**：在多个微调的领域‑特定 diffusion 模型之间 **转移风格/内容**。 | 通过 **偏置采样** 与 **梯度混合** 在生成时实现 **style‑content** 融合，支持细粒度控制。 | 多领域图像生成、风格迁移 |
| **[114]** One‑Step Diffusion Distillation via Deep Equilibrium Models | **GET（Generative Equilibrium Transformer）**：基于 **DEQ** 的单步蒸馏网络，直接从噪声到图像，训练仅需
