# 2024-04-30 · cs.CV · Part 1/1

> 论文数：81 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑04‑30 cs.CV 每日研究动态报告  

**总览**  
本日共收录 81 篇计算机视觉（Computer Vision）论文，涵盖 3D 视觉、跨模态检测、轻量特征、NeRF 编辑、文档与表格理解、机器人语言交互、生成模型安全、量化训练、去偏学习、合成数据管线、无人机检测、手语/手语生成、姿态估计、提示学习、对抗鲁棒、SSL 效率、深度估计、行人检测、异构图像匹配、手写识别、长时序视频分割、信息抽取、轨迹预测、病理图谱、可解释性、专利检索、交通语义图、攻击可转移性、细粒度动作识别、3D 目标检测 UDA、Mamba‑CLIP、Few‑shot 实例感知、物理后门、Multi‑ID 图像生成、异常合成、全景生成、事件驱动 GNN 加速、视频人脸恢复、农业营养监测、3D 生成加速、运动预测、夜间炫光去除、惯性姿态捕获、开放词汇动作检测、可信图像质量评估、低运动视频流优化、水体污染监测、MOS 校准、云遮挡填补、声源定位、稀疏点云零样本、Few‑shot 偏置基准、视频/图像文字检测、无监督目标发现、数据集开发、主观质量分数预处理、3D 视觉定位、3D 高斯点云重建、实时 SLAM、行人动画、线虫计数、合成图像检验、合成面孔数据、注意力引导自动驾驶、HDR 视频重建、向量地图生成、视频异常因果、半监督表格检测、Synthetic‑AI 时代的图像鉴别、面孔合成、量子转移学习、RGB‑T 跟踪、视频异常因果基准、跨模态异常合成、MotionLCM、Lightplane、视网膜基础模型、量子胸片分类、RGB‑T 融合基准、视频因果理解、表格检测、合成图像检测、面孔合成、驾驶注意力、HDR 重建、向量地图、视频填补、标题多样化、OOD 检测**等十余大热点**。

以下按主题进行细分，分别列出每篇论文的核心贡献、方法亮点、所针对的任务与实验对象，并在每个主题下给出**共性概括**、**代表性工作**和**趋势分析**，辅以面向非专业读者的科普解释。

---

## 1️⃣ 3D 视觉、形状识别与 NeRF 编辑  

| # | 论文 | 关键贡献 & 方法 | 任务/实验 |
|---|------|------------------|-----------|
| 1 | **PEVA‑Net** | 将 CLIP 大规模视觉‑语言模型引入多视图 3D 形状识别；提出 Prompt‑Enhanced View Aggregation；零样本阶段使用类别 Prompt 加强特征聚合；少样本阶段采用 transformer 编码器并以零样本描述作自蒸馏指导。 | 零/少样本 3D 形状分类（ModelNet40、ShapeNet） |
| 4 | **NeRF‑Insert** | 将 NeRF 局部编辑建模为多视角 in‑painting；支持文本、图像、CAD、二值掩码等多模态控制；基于通用图像生成模型在多个视角上填充后再恢复 3D‑一致性 NeRF。 | 高质量局部编辑（家具添加、颜色修改） |
| 42 | **MicroDreamer** | 通过 **Score‑based Iterative Reconstruction (SIR)** 将多视图扩散的分数采样转化为像素空间的迭代 3D 重建；显著降低 NFEs，生成速度 5–20× 于 SDS，适用于 NeRF、3D Gaussian、点云等多种表示。 | 零样本 3D 生成（NeRF、Gaussian splatting） |
| 60 | **GS‑LRM** | 基于 transformer 的 **Large Reconstruction Model**，直接从 2–4 张已定位图像预测每像素的 3D Gaussian 参数，0.23 s 完成全景/场景重建；兼容对象和场景两类数据。 | 大规模 3D 场景、对象重建 |
| 61 | **RTG‑SLAM** | 将 **Gaussian Splatting** 引入实时 RGB‑D SLAM；通过透明/不透明 Gaussian 区分表面与残余；仅优化“不稳定” Gaussians，显著降低计算与内存，实时重建大尺度场景。 | 实时 3D 重建、相机跟踪 |
| 68 | **Lightplane** | 两个高可扩展组件 **Lightplane‑Render** 与 **Splatter**，在 2D‑3D 映射阶段极大降低显存占用，使单场景优化与大规模生成能够使用更高分辨率图像。 | 神经 3D 场 / 物体重建、生成 |
| 66 | **Invisible Stitch** | 首次用 **深度补全**（teacher‑distillation + self‑training）代替 monoc式深度估计，以实现 3D 场景几何一致性；提供基于真实几何的评估基准。 | 3D 场景生成质量评估 |
| 55 | **VimTS** | 将文字检测/识别统一至 **Video‑Image Text Spotter**，利用 **Prompt Queries Generation** 与 **Task‑aware Adapter** 实现跨域、跨模态的多任务学习，仅用图像数据即可完成视频文字定位。 | 视频/图像文字检测跨域 |

**共性与热点**  
- **跨模态控制**：从文本、图像、CAD、掩码等多模态输入驱动 3D 场景编辑（NeRF‑Insert）。  
- **零/少样本 3D 生成**：利用 CLIP（PEVA‑Net）或扩散模型（MicroDreamer、GS‑LRM）实现无需大规模标注的 3D 重建。  
- **效率突破**：MicroDreamer、GS‑LRM、Lightplane 通过算法结构（单步迭代、Transformer‑轻量化）把原本数十秒/分钟的渲染压至 0.2 s – 20 s。  
- **实时 SLAM 与稀疏表示**：RTG‑SLAM 展示基于 Gaussian 的稀疏表示能够实现 **毫秒级** 更新，凸显事件驱动、稀疏图结构的潜力。  

**趋势**  
1. **大模型+几何感知融合**：CLIP、扩散模型与 NeRF 正在跨模态对齐，向“一站式” 3D 内容创作迈进。  
2. **极致加速**：从 **显存‑友好**（Lightplane）到 **少 NFE**（MicroDreamer）再到 **实时 SLAM**（RTG‑SLAM），效率已成为新竞争焦点。  
3. **评估基准化**：Invisible Stitch 提出的基于真实几何的评估，为后续 3D 生成提供客观度量标准。

---

## 2️⃣ 跨模态深伪造与防护  

| # | 论文 | 关键贡献 & 方法 | 任务/实验 |
|---|------|------------------|-----------|
| 2 | **Explicit Correlation Learning** | 引入 **Correlation Distillation** 来学习音‑视频潜在关联，防止模型仅依赖同步特征；并提供跨模态 deepfake 数据集 **CMDFD**（4 种生成方法）。 | 跨模态 deepfake 检测（CMDFD、FakeAVCeleb） |
| 7 | **Espresso** | 基于 CLIP 的 **Contrastive Distance** 判别不良概念；通过把生成图像嵌入与“可接受/不可接受”概念的文本嵌入距离比较，实现 **鲁棒概念过滤**，并在对抗 Prompt 下仍保持高效。 | 文本‑图像生成概念过滤 |
| 17 | **Revisiting Adversarial Robustness of VLMs** | 首次系统化 **多模态对抗训练 (MMCoA)**，在 CLIP 上同时对图像、文本、跨模态攻击进行对齐蒸馏；实验覆盖 15 数据集、2 项任务。 | VLM 对抗鲁棒性提升 |
| 30 | **Probing Unlearned Diffusion Models** | 将黑盒 **对抗迁移攻击** 用于检测 diffusion 模型的 **概念未彻底擦除**；利用 Stable Diffusion 作为代理搜索通用对抗嵌入，实现跨模型概念恢复。 | Diffusion 模型未学习消除评估 |
| 31 | **Cross‑Block Fine‑Grained Semantic Cascade** | 在 GCN 动作识别中引入 **跨块细粒度级联**，把浅层局部特征逐层注入高层语义，以捕捉运动细微变化，提升体育动作细分效果。 | 细粒度体育动作识别（FSD‑10、FD‑7） |
| 45 | **Physical Backdoor** | 首次在 **热红外目标检测**（TIOD）中定义 **温度‑基准后门**，提出对象‑影响与范围‑影响两类攻击；系统性分析触发因素（温度、尺寸、材料、隐蔽性），在数字与实体实验中分别达到 98%+ 攻击成功率。 | TIOD 后门攻击（数字、真实场景） |
| 38 | **TwinDiffusion** | 对全景图像生成提出 **Crop Fusion** 与 **Cross Sampling** 两大优化，实现 **无缝、连贯** 的全景拼接，提升分辨率与采样效率。 | 高分辨率全景图像生成 |
| 37 | **AnomalyXFusion** | 通过 **Multi‑modal In‑Fusion (MIF)** 与 **Dynamic Dif‑Fusion (DDF)** 融合图像、文本、掩码，实现更真实的异常样本合成；并发布 **MVTec Caption**（2.2k 图‑文‑掩码标注）用于异常解释。 | 异常样本合成（MVTec AD、LOCO） |
| 74 | **Synthetic Image Verification** | 对生成图像鉴别技术进行系统性综述，剖析现有 **检测/归因** 方法的优势与局限，指明未来 **可解释、跨模态、对抗鲁棒** 的研究方向。 | 综述（Synthetic‑AI 图像鉴别） |
| 75 | **Synthetic Face Datasets Generation** | 提出 **Brownian Identity Diffusion**（Langevin、Dispersion、DisCo）在潜在空间中模拟随机粒子运动，生成大规模 **高质量合成人脸**；对比 GAN 与 Diffusion，证明无泄漏且在多地区数据集上表现更佳。 | 合成人脸数据（人脸识别） |
| 71 | **Revisiting RGBT Tracking Benchmarks** | 创建 **MV‑RGBT**，在极端光照/热截断情形下对 RGB‑T 融合进行有效性评估；提出 **MoETrack**（专家混合）自动决定何时融合。 | RGBT 跟踪（极端场景） |
| 72 | **CUVA** | 首次提供 **因果视频异常（what/why/how）** 标注及 **MMEval** 评估指标，推动异常理解从检测向 **解释** 迁移；并提供基于提示的基线。 | 视频异常因果理解 |

**共性与热点**  
- **多模态关联学习**：显式建模音视频、图像‑文本、热‑可见光等跨模态关系，以提升检测的通用性（Explicit Correlation Learning、Espresso、MMCoA）。  
- **对抗/安全评估**：从 **对抗蒸馏**（MMCoA）到 **概念擦除可迁移攻击**（Probing Unlearned Diffusion），以及 **物理后门**（Physical Backdoor），安全性成为跨模态生成模型的关键考量。  
- **异常/因果合成**：AnomalyXFusion 与 CUVA 表明社区正从“异常是否存在”转向“异常的**生成**与**解释**”。  
- **新基准推动**：CMDFD、MV‑RGBT、CUVA、MVTec Caption、Synthetic‑Face 等基准提供了更为真实且多样的评估环境。

**趋势**  
1. **跨模态协同防护**：从单一视觉/音频转向 **全模态联合**（文本、热、深度）进行攻击检测与防御。  
2. **概念层面过滤**：Espresso 代表的 **概念过滤** 将在未来文本‑图像生成平台（如 DALL·E、Stable Diffusion）中成为合规、版权保护的核心模块。  
3. **因果解释的标准化**：CUVA 与随后提出的评估指标预示因果解释将成为异常检测的必备能力。

---

## 3️⃣ 轻量特征匹配、异构图像与自监督  

| # | 论文 | 关键贡献 & 方法 | 任务/实验 |
|---|------|------------------|-----------|
| 3 | **XFeat** | 重新审视 CNN 设计，保持高分辨率、极少通道；提供稀疏与半稠密两种匹配模式；首创 **半稠密匹配** 通过粗局部描述子增强；在 CPU 上实现 5× 速度提升且保持或超越精度。 | 本地特征匹配、姿态估计、视觉定位 |
| 21 | **LTFormer** | **轻量 Transformer** 生成跨光谱（可见‑近红外）关键点描述子；自监督 **Triplet‑LT Loss**；在缺乏标注的遥感匹配任务中优于手工特征与部分深度学习基线。 | 遥感 NIR‑可见图像匹配 |
| 18 | **On Improving the Algorithm‑, Model‑, and Data‑ Efficiency of SSL** | 单支路 **非参数实例辨别** SSL；改进 memory bank 更新规则；提出 **Self‑Distillation KL** 损失；在小模型小数据上显著加速收敛并提升效果。 | 自监督图像特征学习（ResNet‑50、ViT‑S） |
| 19 | **Masked Spatial Propagation Network (MSPN)** | 针对深度补全的 **稀疏‑自适应** 框架，利用掩码空间传播实现 **可变稀疏度** 的深度细化；在
