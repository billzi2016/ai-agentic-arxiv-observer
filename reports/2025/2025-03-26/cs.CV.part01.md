# 2025-03-26 · cs.CV · Part 1/1

> 论文数：108 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑03‑26 cs.CV 研究动态报告  
（共 108 篇论文，全文基于标题与摘要，未作任何无依据的推断）

---

## Ⅰ 概览与热点总结  

| 热点方向 | 代表性关键词 | 涉及篇目（序号） |
|----------|---------------|-------------------|
| **3D 场景合成与渲染** | 3D Gaussian Splatting、NeRF、Tri‑plane、体素、实时重建 | 1、14、4、58、32、84、57、45、71 |
| **多模态生成·编辑** | 长文本图像生成、视频生成、指令式编辑、跨模态微调、Diffusion‑Conditioning | 7、12、24、25、47、48、52、67、68、70、86、87、88、89、90、91 |
| **视觉语言模型（VLM）强化与评估** | CLIP、LLM、Prompt‑Learning、Reward‑Model、Preference‑Alignment、解释性 | 5、22、30、31、34、36、42、50、55、60、71、73、82、101、103 |
| **医学影像与生物信息** | 超声视频、Cryo‑EM、医疗 VLM、放射学解释、肺结节、肺部恶性预测 | 20、26、55、66、64、65、72、79、81、97 |
| **机器人与自动驾驶** | Bin‑picking、深度估计、姿态估计、车道/场景预测、光学流、目标检测 | 3、9、11、13、16、27、33、38、39、41、43、44、56、59、83、96 |
| **安全、可解释性与公平** | 解释器（TraNCE、ALBM、UniVRSE 等）、对抗攻击、偏差消除、后门防御、模型压缩 | 15、18、29、31、46、50、54、69、71、84、95、99 |
| **数据集、基准与工具箱** | 新建大规模数据集（BEAR、InsViE‑1M、CherryYield、BASKET 等）、Benchmark（ViLBench、LogicQA、ViLBench 等）| 10、24、45、52、53、61、85、94、100、105、106、107 |
| **理论与方法创新** | DP‑Tradeoff、Score‑Based Diffusion、Mask‑ed Diffusion、Transformer‑结构改进、统一时空学习 | 28、37、40、56、63、69、71、77、78、80、92、96 |

> **总体趋势**  
> 1. **实时、前馈的 3D 重建**：EVolSplat、TC‑GS 等在保持渲染质量的同时，显著降低了 per‑scene 优化成本，实现了毫秒级的实时渲染。  
> 2. **多模态文本‑视觉生成的“长文本”与“长视频”突破**：从短句生成向段落、幻灯片、完整业务文档的跨模态渲染迈进（ModelName、BizGen、Free4D）。  
> 3. **视觉语言模型的双向解释/安全闭环**：通过 CLIP + LLM 组合实现检测·解释一体化（M2F2‑Det、UniVRSE），并对偏差、后门、对抗传递进行机制层面的分析（Dissecting‑Diffusion‑Bias、PGBD）。  
> 4. **大模型的高效微调与压缩**：FPET、FPET、Skip‑Vision 等提出 **token‑冗余消除** 或 **激活稀疏** 机制，兼顾存储/算力限制与精度。  
> 5. **跨模态自监督与对比学习**：ProAlign、Contrastive‑Guided Latent Diffusion、ExCEL 等利用 **文本‑视觉对齐** 来提升无监督/弱监督学习效果。  
> 6. **从单任务向统一框架迁移**：UniSTD、MMGen、UniDisc、Feature4X 等尝试把多任务（生成、理解、编辑）统一在同一 transformer/ diffusion backbone 中，标志着 “Foundation Model for Vision‑Language‑3D‑Time” 的雏形。

---

## Ⅱ 代表性工作细分

下面按 **主题** 列出每篇论文的核心贡献、方法要点、实验场景与评测数据。为方便阅读，采用 **编号 → 标题** 的方式，保持与原始列表对应。

### 1️⃣ 3D 场景合成与渲染

| # | 标题 | 核心贡献 | 方法特点 | 任务/实验 |
|---|------|----------|----------|-----------|
| **1** | **EVolSplat: Efficient Volume‑based Gaussian Splatting for Urban View Synthesis** | 首个 **前馈式** 3DGS 系统，直接预测体积内的 3D Gaussian，摆脱 per‑scene 优化。 | - 3D 卷积网络在统一体积中预测噪声深度 → 初始化 Gaussian<br>- 采用 2D 纹理驱动颜色预测<br>- 采用半球背景模型处理天空与远景 | 在 **KITTI‑360**、**Waymo** 上实现实时渲染，质量超越现有 feed‑forward 3DGS 与 NeRF。 |
| **14** | **TC‑GS: Tri‑plane based compression for 3D Gaussian Splatting** | 将原本 **无序的 Gaussian 属性** 映射到结构化的 **Tri‑plane**，实现高效压缩。 | - KNN 解码邻近 Gaussians 的分布<br>- 位置先验用于位置敏感解码器<br>- 自适应小波损失强调高频细节 | 在多数据集上压缩率与渲染质量均超过 SOTA 3DGS 压缩。 |
| **4** | **Spectrum from Defocus: Fast Spectral Imaging with Chromatic Focal Stack** | 仅用两枚商业镜头 + 单色传感器，实现 **亚秒级** 超高光子效率的光谱成像。 | - 捕获色差焦栈保存几乎全部光子<br>- 物理驱动迭代重建（<1 s） | 对比传统压缩感知光谱相机，显示更高的空间‑光谱‑时间分辨率。 |
| **58** | **GAIA‑2: A Controllable Multi‑View Generative World Model for Autonomous Driving** | 将 **多代理交互、细粒度控制、跨摄像机一致性** 融入统一的 **latent diffusion** 框架。 | - 结构化输入：ego 动力学、agent 配置、路面语义等<br>- 与外部驾驶模型嵌入的 latent 进行条件融合 | 在 **UK、US、Germany** 多城道路上生成高分辨率、多视角视频，提升仿真多样性。 |
| **32** | **Wan: Open and Advanced Large‑Scale Video Generative Models** | 开源全套 **视频基础模型**（1.3 B/14 B），覆盖 **图像‑到‑视频、指令编辑、个人化生成**。 | - 创新 VAE、可扩展预训练、自动评估<br>- 1.3 B 只需 **8.19 GB VRAM** | 在内部/外部基准上均领先商业闭源方案。 |
| **84** | **Feature4X: Bridging Any Monocular Video to 4D Agentic AI with Versatile Gaussian Feature Fields** | 仅凭 **单目视频** 将 2D Foundation Model 的特征 **蒸馏并提升至 4D Gaussian Splatting**，实现 **跨时空** 的任意任务（如 4D 分割、VQA）。 | - 动态优化统一 4D 特征场<br>- 兼容 SAM2、InternVideo2等前置模型 | 演示了 **novel view “segment‑anything”**、几何编辑、时空 VQA。 |
| **57** | **MAR‑3D: Progressive Masked Auto‑regressor for High‑Resolution 3D Generation** | 解决 3D 生成的 **无序、压缩、分辨率扩展** 三大难题。 | - Pyramid VAE + Cascaded Masked Auto‑regressive Transformer<br>- 随机遮挡训练、随机顺序解码 | 在 3D 网格生成基准上超越 Diffusion‑Transformer、Joint‑Distribution 方法。 |
| **13** | **DINeMo: Learning Neural Mesh Models with no 3D Annotations** | 利用 **大规模视觉 foundation model** 生成的 **双向伪对应**，在不使用真实 3D 标注的前提下训练 Neural Mesh。 | - 伪对应结合局部外观与全局上下文<br>- 零/少样本 Car 数据集上缩小 67.3% 与全监督差距 | 对 3D/6D pose 估计提供更可扩展的方案。 |
| **71** | **GLRD: Global‑Local Collaborative Reason and Debate with PSL for 3D Open‑Vocabulary Detection** | 首个结合 **LLM 推理 + 点云 PSL** 的 **3D OVD** 框架，兼顾局部目标与全局场景信息。 | - LLM 基于对象/场景做 commonsense 推理<br>- 软逻辑求解器 (OV‑PSL) + debate 机制消歧 | 在 **ScanNet、SUN RGB‑D** 全/部分 OVD 设置上显著提升 mAP。 |
| **107** | **Omnidirectional Depth‑Aided Occupancy Prediction based on Cylindrical Voxel for Autonomous Driving** | 引入 **全视角深度** 作为几何先验，使用 **圆柱体素** 对全景相机的径向特性建模。 | - Sketch‑Coloring 先验网络 + 虚拟 fisheye 数据集（两倍 SemanticKITTI） | 在多视角 3D 占用预测上显著提升。 |

### 2️⃣ 多模态文本‑图像/视频生成与编辑

| # | 标题 | 核心贡献 | 方法亮点 | 实验/数据 |
|---|------|----------|----------|-----------|
| **7** | **Beyond Words: Advancing Long‑Text Image Generation via Multimodal Autoregressive Models** | 首个专注 **段落/文档级** 文本的图像生成系统 **ModelName**。 | - 针对 **Image Tokenizer** 的二值化设计，捕捉细粒度场景文字<br>- 多模态自回归结构，支持 **字体、颜色、对齐** 可控性 | 超越 **SD3.5 Large**、**GPT‑4o**、**DALL‑E 3** 在长文本准确性与一致性上的表现。 |
| **12** | **Video Motion Graphs** | 通过 **检索 + 插值** 的两阶段管线生成高质量 **人类动作视频**（支持音乐或标签条件）。 | - **HMInterp**：双分支（Skeleton Motion Diffusion + 视频帧 Diffusion）<br>- 条件渐进训练提升强/弱条件下的表现 | 在多模态条件下优于现有生成/检索方法。 |
| **24** | **InsViE‑1M: Effective Instruction‑based Video Editing with Elaborate Dataset Construction** | 构建 **1M** 条高质量指令编辑三元组（源视频‑编辑视频‑指令），为指令式视频编辑提供大规模训练基座。 | - 多强度 classifier‑free guidance 采样 + GPT‑4o 自动过滤<br>- 多阶段学习提升指令跟随与编辑质量 | 超越 SOTA 在多项指令编辑基准上的表现。 |
| **25** | **HierRelTriple: Guiding Indoor Layout Generation with Hierarchical Relationship Triplet Losses** | 通过 **三层空间关系（O2R、O2O、C2C）** 以及 **Delaunay 三角剖分** 捕获真实室内布局的几何约束。 | - 细粒度几何三元组 → IoU 损失嵌入 Diffusion 去噪<br>- 同时优化距离、角度、碰撞等 | 在无约束、Floorplan‑条件、场景重排三种任务上提升 15%+ 空间关系指标。 |
| **47** | **Latent Beam Diffusion Models for Generating Visual Sequences** | 将 **Beam Search** 引入 **离散潜空间**，实现全局一致的图像序列生成。 | - 动态采样过去潜向量，跨帧搜索路径<br>- 交叉注意力评分统一文本‑视觉一致性 | 人工与自动评测均显示更好 **连贯性、视觉连续性、文本对齐**。 |
| **48** | **Siformer: Feature‑isolated Transformer for Efficient Skeleton‑based Sign Language Recognition** | 提出 **手势约束**、**局部特征孤立** 与 **输入自适应推理** 的三项改进。 | - Kinematic hand pose rectification<br>- Feature‑isolated 机制提升缺失数据鲁棒性<br>- 输入自适应推理降低计算 | 在 **WLASL‑100**、**LSA64** 上分别取得 **86.5%**、**99.84%**，刷新 SOTA。 |
| **52** | **VPO: Aligning Text‑to‑Video Generation Models with Prompt Optimization** | 通过 **安全‑准确‑有益** 三原则对 **Prompt** 进行两阶段优化，提升生成视频的安全性与质量。 | - SFT 数据集构建 + 文本/视频层级偏好学习<br>- 可与 **RLHF** 结合 | 在 **Zero‑Shot** 车道、光照、动作描述等多任务上显著提升对齐度与视觉质量。 |
| **68** | **BizGen: Advancing Article‑level Visual Text Rendering for Infographics Generation** | 首次在 **业务内容**（infographics、slides）层面实现 **超密布局** 文本渲染。 | - 构建 **Infographics‑650K** 超密布局数据集<br>- 布局‑引导交叉注意力 + 条件 CFG | 在自建 **BizEval** 基准上大幅超越 **Flux、SD3**。 |
| **70** | **Vision as LoRA** | 将 **Vision LoRA 层** 嵌入大型语言模型 (LLM)，实现 **LLM ⇢ MLLM** 的结构无额外视觉模块。 | - Block‑wise 蒸馏 ViT 视觉先验至 LoRA<br>- 双向注意力掩码支持任意分辨率 | 在 LLaVA、LLaVA
