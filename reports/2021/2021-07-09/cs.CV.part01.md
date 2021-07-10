# 2021-07-09 · cs.CV · Part 1/1

> 论文数：45 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑07‑09 计算机视觉（cs.CV）每日研究动态报告**  
*共 45 篇论文（第 1/1 部分）*  

---

## 一、整体概览与热点方向

| 方向 | 代表性主题 | 关键技术/模型 | 主要应用或数据集 |
|------|-----------|--------------|-----------------|
| **情感/行为分析** | 多模态多任务、半监督学习、标签不完整 | Visual + Audio 融合、Mean‑Teacher、Graph Conv、ResNet‑50、JAA | AffWild2 / Aff‑Wild2 / ABAW2021、7 基本情绪、Action Units (AUs) |
| **生成模型与图像合成** | 直观输入到高质量合成、颜色化、卡通化、视频多样性、StyleGAN 扩展、ViT‑GAN | GAN、VAE、Flow、Score‑based（wavelet）、Gaussian Process、Normalizing Flows、Vision Transformer | Sketch / Text / Layout / 灰度 → 彩色、卡通、视频帧、Face、城市夜景等 |
| **训练技巧与网络结构改进** | 梯度激活、NAS、矩阵分解、ViT‑GAN 正则化、Edge‑friendly 结构 | Gradient‑Activation Function (GAF)、Differentiable Gumbel‑TopK,  Joint Matrix Decomposition, STARE, Scaled‑Time‑Attention | CIFAR‑10 / ImageNet / PASCAL VOC / 多任务检测 |
| **合成数据与仿真平台** | 高质量标注、域随机化、城市三维场景 | Unity Perception、Unreal Engine + AirSim、Randomization 框架 | 2D 目标检测、城市三维重建、无人机/汽车仿真 |
| **医学/安全鲁棒性** | 对抗攻击防护、开放世界识别、医学分割鲁棒性 | AutoAttack‑扩展、ROG Lattice、Gradient‑based epistemic uncertainty、Domain‑shift benchmark | Medical Segmentation Decathlon (MSD)、肺结节、CT/MRI、hateful memes |
| **三维重建与点云处理** | 头部模型、点云采样/分解、姿态追踪、连续时间特征跟踪 | 隐式 SDF + priors、Task‑aware Sampler、ABD‑Net、Sliding‑window B‑spline, Cross‑modal Attention | 多视角人头、点云分类/分割、视频目标分割、MRI‑US 配准 |
| **多模态文档/ UI / Meme 识别** | 文本+视觉、表单结构、图标注释、恶意 meme 检测 | 双模态 BiLSTM + CNN, Graph Neural Net, OCR‑噪声处理, 多模态检测头 | Forms 数据集、Rico UI、Pinterest meme |
| **目标检测/追踪/不确定性** | 分数细化、3D 多目标跟踪、对象不确定性、实时分割 | Score‑refinement, AMOTA/MOTA 改进、Gradient‑based uncertainty, NPMCA‑net | nuScenes、DAVIS、COCO、Cityscapes |
| **边缘/实时推理** | 多 UAV 协同推理、低功耗时序网络 | DistInference 调度、STARE FPGA 实现、轻量化 Swarm Inference | 实时图像分类、UAS 目标检测、RF 调制识别 |

> **趋势解读**  
> 1. **多模态+多任务已成主流**：情感分析、表单抽取、UI 图标等任务纷纷采用视觉+文本/音频联合学习，利用任务间关联提升标签稀缺情形下的性能。  
> 2. **半监督/自监督技术继续渗透**：Mean‑Teacher、梯度‑激活、滑动窗口 B‑spline 等方法在缺标签或连贯性要求高的任务上展现显著收益。  
> 3. **生成模型从“生成”向“可控、可解释”转型**：通过波束、流、Normalizing Flow、StyleGAN‑Modulation 等手段实现对颜色、形状、结构的细粒度控制。  
> 4. **合成数据、数字孪生平台的生态化**：Unity Perception 与 UrbanScene3D 为跨域训练提供大规模、精准标注的合成资源，已在目标检测、三维重建等任务中证明优于仅使用真实数据的基线。  
> 5. **鲁棒性/安全性被系统化评估**：从自然图像的 AutoAttack 扩展到体积医学分割，再到开放世界识别的域迁移，形成完整的攻击‑防御基准，推动实际部署的可信度提升。  
> 6. **轻量化 & 边缘计算关注度提升**：STARE、DistInference、ViT‑GAN 正则化等在保持精度的同时显著降低计算/存储成本，适配 UAV、IoT、FPGA 等资源受限平台。

---

## 二、代表性工作细分（按方向逐篇解读）

### 1. 情感/行为分析（AU 与表情识别）

| 论文号 | 核心贡献 | 方法亮点 | 任务/数据 |
|-------|----------|----------|-----------|
| **[1]** | 首次在 ABAW2021 中融合视觉‑音频并做多任务（AU + 表情）训练，加入序列模型捕捉帧间关联。 | 多模态特征融合 + 统一序列网络；在验证集上 AU = 0.712、表情 = 0.477。 | AffWild2 视频、AU + 表情标注 |
| **[2]** | 利用情绪与 AU 之间的先验关联，在 ResNet‑50 基础上实现 **不完整标签** 的多任务学习。 | 通过修改的多任务学习技术对缺失标注进行自适应权重共享，显著提升两任务的表现。 | AffWild2 七基情绪 + 12 AU |
| **[3]** | 提出 **Mean‑Teacher** 框架进行半监督学习，使用未标记数据生成伪标签，三任务（AU、表情、姿态）同步学习。 | 学生‑教师双网络，伪标签引导；在 ABAW 赛道 1‑3 中分别位列第 4/4/6。 | AffWild2，缺标签场景 |
| **[23]** | 采用 **JAA** 预训练特征抽取器，融合全局、对齐、局部特征并通过图卷积建模 AU 之间的关系。 | 使用图卷积捕捉 AU 依赖，融合多尺度信息；在 Aff‑Wild2 上得到 0.674（accuracy + F1 加权）。 | AU 检测 |
| **[35]** | 将 **ResNet‑18** 在 FER+ 预训练后用于七基情绪分类，采用类别重采样、类权重与 L2 正则化对抗不平衡。 | 简单高效的 baseline；在 ABAW2 中取得 0.4 分，超越官方基线。 | 七基情绪分类 |

> **共性**：均围绕 **AffWild2 / ABAW2021** 基准，利用 **多任务关联**（情绪↔AU）来缓解标签稀缺。  
> **差异**：  
> - **[1]** 强调 **音频** 融合与 **序列建模**；  
> - **[2]** 在 **ResNet‑50** 上实现 **不完整标签的自适应加权**；  
> - **[3]** 引入 **Mean‑Teacher** 半监督框架，利用大量未标记视频；  
> - **[23]** 采用 **图卷积** 明显提升 AU 之间的结构建模；  
> - **[35]** 侧重 **轻量化网络** 与 **数据平衡** 的工程实现。

---

### 2. 生成模型与图像合成

| 论文号 | 核心贡献 | 方法亮点 | 任务/数据 |
|-------|----------|----------|-----------|
| **[5]** | 系统性 **综述** 直观输入（文本、草图、布局等）到 **真实感图像** 的生成进展，归纳输入多样性、生成方法、基准与评价指标。 | 对 GAN、VAE、Flow 三大范式进行对比；提出跨范式交叉融合与交互式评估的研究视角。 | 图像合成（多种直观输入） |
| **[7]** | 在 **小波域** 上构建 **score‑based 生成模型**，用于图像颜色化，降低维度并提升采样效率。 | 多尺度小波系数 → 统一的 denoising score matching；引入 **data‑consistency** 与 **structure‑consistency** 双约束。 | 颜色化 + 生成质量提升 |
| **[18]** | 基于 **StyleGAN** 的 **Caricature** 生成框架（StyleCariGAN），实现 **形状夸张** 与 **颜色风格** 双可控。 | **Shape Exaggeration Blocks** 调制粗层特征；层混合 StyleGAN 实现外观保留；可扩展至表情控制。 | 人像卡通化 |
| **[34]** | 提出 **白盒 GAN** 框架，实现 **可控卡通化**（表面、结构、纹理三层表征拆分），兼顾透明度与可解释性。 | 通过分支学习不同表征，实现 **高保真、可调** 的卡通化结果。 | 卡通化（图片/视频） |
| **[36]** | 首次将 **Vision Transformer (ViT)** 融入 GAN，针对生成过程的 **正则化冲突** 设计新型正则化技巧，使训练稳定。 | ViT‑Discriminator 与 ViT‑Generator；自研 Regularization（如 Patch‑Norm 等）。 | 与 CNN‑GAN 同等水平的生成质量（CIFAR‑10、CelebA、LSUN‑Bedroom） |
| **[38]** | 使用 **Gaussian Process (GP)** 为视频生成提供 **多模态未来先验**，实现多样化且连续的帧预测。 | GP 先验 + 方差触发机制控制序列结束；在多样性与重建质量上刷新 SOTA。 | 多模态视频生成 |
| **[29]** | 通过 **Normalizing Flow** 学习 **Proxy Latent Space**，纠正 StyleGAN 潜在空间的欧氏距离与感知距离不匹配问题，提升编辑效果。 | 学习新潜在分布，提升属性线性分离度；对 Face 编辑更高效。 | GAN 潜在空间编辑 |

> **共性**：均聚焦 **控制性** 与 **可解释性**（从输入到输出的对应关系），并尝试跨模型（GAN ↔ VAE ↔ Flow ↔ Transformer）融合。  
> **亮点**：  
> - **[7]** 将 **小波变换** 与 **score‑based 生成** 结合，显著降低维度并提升颜色化鲁棒性；  
> - **[18]** 引入 **形状夸张块** 实现对 **几何变形** 的可控；  
> - **[36]** 解决 **ViT 与 GAN 正则化冲突**，为 Transformer 生成模型打开新路径；  
> - **[38]** 通过 **GP 方差触发** 实现明确的多模态采样控制，提升未来帧多样性。

---

### 3. 训练技巧、网络结构改进与 NAS

| 论文号 | 核心贡献 | 方法亮点 | 适用任务 |
|-------|----------|----------|----------|
| **[4]** | 提出 **Gradient‑Activation Function (GAF)**，在梯度上做非线性放大/抑制，缓解梯度消失/爆炸与鞍点问题。 | 证明 GAF 满足 **单调性 & 有界性** 条件，可提升 SGD 收敛速率；在 CIFAR、ImageNet、PASCAL 上验证。 | 任意深度网络的训练加速 |
| **[15]** | 设计 **Mutually‑aware Sub‑Graphs DAS (MSG‑DAS)**，在可微分 NAS 中使用 **Gumbel‑TopK** 采样生成互斥单路径子图，配合 **Dropblock‑Identity** 稳定化。 | 兼顾 **memory‑efficiency** 与 **search quality**；通过 **超网络蒸馏** 提升性能。 | ImageNet、CIFAR‑10 结构搜索 |
| **[21]** | **Joint Matrix Decomposition** 对 CNN 中 **重复模块** 进行联合压缩，提升压缩率且损失更小。 | 三种 **Joint SVD** 方案；一次性压缩同结构层，提升 ResNet‑34 压缩至 22×。 | 模型压缩与部署 |
| **[41]** | 提出 **Scaled‑Time‑Attention Robust Edge (STARE)** 网络，基于 **delay‑loop reservoir** 与 **Attention/Context**，实现低乘加、浅层结构，适用于 Edge/IoT。 | 在 **drone vs bird** 识别、RF 调制分类、Mackey‑Glass 预测上接近 SOTA；FPGA/ASIC 实现验证低功耗高吞吐。 | 边缘时间序列与视觉任务 |
| **[36]**（已在生成模型章节） | ViT‑GAN 的 **正则化** 设计，解决自注意力与 GAN 训练的不兼容。 | 关键在于 **Patch‑Norm、Spectral‑Norm 兼容** 的正则项。 | 生成式模型 |

> **趋势**：梯度层面的 **激活**（GAF）与 **注意力**（STARE）正成为提升训练稳定性与硬件友好性的两大方向；NAS 继续向 **memory‑friendly** 与 **模块化压缩**（MSG‑DAS、Joint Matrix Decomposition）迈进。

---

### 4. 合成数据、仿真平台与大规模城市三维感知

| 论文号 | 核心贡献 | 方法亮点 | 数据/任务 |
|-------|----------|----------|-----------|
| **[6]** | **Unity Perception** 开源包，实现 **可视化随机化** 与 **自动标注**，支持多任务（检测、分割等）合成数据。 | 高度可定制的 Randomization 框架；在 2D 检测实验中，只用合成数据即可超越仅用真实数据的模型。 | 2D 目标
