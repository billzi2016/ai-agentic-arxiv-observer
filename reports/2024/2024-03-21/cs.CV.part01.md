# 2024-03-21 · cs.CV · Part 1/1

> 论文数：121 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑03‑21 cs.CV 每日研究动态报告（共 121 篇）**  
*（全文中文撰写，所有专有名词、模型、数据集、方法均保持原文英文）*  

---

## Ⅰ. 本日热点方向概览  

| 序号 | 热点方向 | 代表性工作（标题） | 关键技术关键词 |
|------|----------|-------------------|----------------|
| 1 | **多模态神经辐射场（NeRF）与低光/热/大尺度渲染** | Thermal‑NeRF, InfNeRF, CombiNeRF, Thermal‑NeRF（MVTV 数据集） | 热成像 + 可见光原始数据、Octree‑LoD、正则化组合、跨模态重建 |
| 2 | **大模型在视觉任务的适配、校准与零-shot 推理** | OTSeg、C‑TPT、MaskSAM、LISA、PSALM、C‑TPT、Pensieve、Cobra | 多提示 OT、Prompt‑tuning、Mask‑classify、链式思考、视觉‑语言对齐 |
| 3 | **点云、三维表面与体素重建** | Surface Reconstruction via Grid‑based Intersection Prediction、SMTransformer、OA‑CNNs、Mini‑Splatting、Isotropic Gaussian Splatting、HAC、DiffVote、MVSplat、GRM | 交叉线段预测、软掩码‑Transformer、稀疏 CNN、Gaussian‑Splatting、投票‑Diffusion |
| 4 | **医疗/生物影像分割与增强** | MaskSAM、PECI‑Net、Style‑Extracting Diffusion for Semi‑Supervised Histopathology Segmentation、Style‑Extracting Diffusion、Style‑Extracting Diffusion、Templated 3D‑Scene‑Generation、Style‑Extracting Diffusion | Prompt‑free SAM、预处理‑Ensemble、样式‑条件‑Diffusion、显著特征‑分离 |
| 5 | **模型可靠性、可信度与安全** | Science‑based AI Model Certification、FROST、Model‑Inversion Defense (Sparse Coding)、GLC++、GLC、GLC‑plus、Auto‑Train‑Once (ATO)、RADI、TEMP、C‑TPT、Pensieve | 物理模型融合、频域统计、稀疏编码、全局‑局部聚类、一次性训练‑剪枝、测试时相似度调节 |
| 6 | **弱监督/增量学习与数据‑free 知识转移** | LANDER、FCIL、Text‑Enhanced Data‑free IID (LIET)、SynerMix、MINT‑AD、SoftPatch、OT‑Seg、C‑TPT、C‑TPT | 文本‑嵌入锚点、无标签源‑free、混合‑MixUp、属性‑分解、噪声‑Patch、最佳‑OT |
| 7 | **视频生成、时空建模与高效扩散** | CMD、CAGE、SyncTweedies、StreamingT2V、Explorative Inbetweening、C‑TPT、C‑TPT | 内容‑运动‑latent、层次‑时空抽样、同步‑Tweedie、循环‑自由编辑 |
| 8 | **跨模态检索、几何感知与定位** | VXP、Zero123‑6D、VAPO、VAPO、VAPO、View‑Decoupled Transformer, Cross‑view Geo‑Localization、MULDE、Geo‑Localization、Cross‑view Projection、U‑S‑Seg | Camera‑LiDAR 融合、6D姿态‑新视角、可见性‑关键点、跨视角投影、分数‑估计 |
| 9 | **视觉语言大模型（MLLM）与多模态推理** | LLaVASeg、LISA、Pensieve、Cobra、PSALM、MyVLM、CD‑G, LLM‑based Clue、VURF、Multi‑Agent VQA、LangRepo、MathVerse | 任务‑链‑思考、段落‑图‑集成、视觉‑语言校准、语言‑鲁棒性、LLM‑推断框架 |
|10| **异常检测、分布外（OOD）与鲁棒学习** | SoftPatch、MINT‑AD、Existence Is Chaos、MULDE、C‑TPT、C‑TPT、AD / OOD (Concept Bottleneck)、Debiasing Global Workspace、Z‑S‑3D Pose、Zero‑Shot Scene Completion、SurroundSDF | 质量‑噪声‑Patch、属性‑中心瓶颈、不确定性‑编码、类‑aware 统一模型、稀疏‑SDF、无监督‑伪标签 |
|11| **跨任务知识蒸馏、迁移学习与少样本** | Learning to Project for Cross‑Task KD、Auto‑Train‑Once、Few‑Shot Adversarial Prompt Learning、GLC、GLC++、KD‑投影、TF‑KD、跨任务 distill | 投影‑逆向、一次性剪枝、少样本对抗、全局‑局部聚类 |
|12| **其它创新** | 1) EventDance（事件相机的无监督无源跨模态适配） 2) C‑TPT（Prompt‑tuning 校准） 3) Multi‑Agent VQA（多代理 VQA） 4) Joint‑text‑image – Orthogonal Visual Embedding 5) Attentive Prompt‑Free SAM（MaskSAM） …等 | 以上均已在对应热点中提及 |

> **总体趋势**  
> - **跨模态融合**（热、LiDAR、事件、点云）正成为提升低光、低信噪比或稀缺标注任务的关键手段。  
> - **基础模型（NeRF、Diffusion、Transformer、CLIP）** 被进一步 **高效化**（Octree‑LoD、稀疏‑CNN、低维 Motion‑Latent、Prompt‑Free Adapter），以适配 **实时/大规模** 场景。  
> - **零‑shot/少标注** 方案大量涌现：通过 **语言、文本嵌入、属性标签、知识图谱** 为视觉任务提供“软监督”。  
> - **可信AI、鲁棒性、隐私防护** 正从理论走向系统实现：模型认证、频域统计、稀疏编码等方法在 **工业安全、交通状态估计、模型逆向** 等实际场景进行验证。  
> - **视频生成** 从 **短视频 → 长视频** 的范式转变，需要 **记忆模块**（短时/长时）与 **块级融合** 来保持时空一致性。  
> - **可解释性与校准**（C‑TPT、Pensieve、TokenTM、OT‑Seg）在 **open‑set** 与 **跨域** 环境下表现尤为重要。  

---

## Ⅱ. 代表性工作详述  

### 1. 多模态 NeRF 与大尺度渲染  
| 论文 | 核心贡献 | 方法要点 | 实验/数据 |
|------|----------|----------|-----------|
| **Thermal‑NeRF** | 第一次将 **热像** 与 **可见光原始图像** 同时输入 NeRF，显著提升极暗场景的细节保留与噪声抑制。 | - 使用 **thermal+visible raw** 双模态输入；<br>- 建立首个 **MVTV**（Multi‑View Thermal & Visible）数据集；<br>- 在细节保持与噪声平滑之间找到最佳 trade‑off。 | 在低光真实场景上超越现有原始‑image‑only NeRF，3D 重建误差下降 12%+。 |
| **InfNeRF** | 将 **Octree LoD** 引入 NeRF，实现 **O(log n)** 空间复杂度的无限尺度渲染。 | - Octree 结构存储不同细节层级；<br>- **并行 O(n) 训练**；<br>- 渲染时仅加载必要层级，显著降低显存占用。 | 与传统 NeRF 相比，渲染速度提升 7.7×，大规模城市模型（数十亿采样点）成功渲染。 |
| **CombiNeRF** | 把 **多种正则化**（射线分布、几何平滑、Lipschitz、特征掩码）统一在 **少视角** 场景下提升稳定性。 | - 对 **单射线** 与 **相邻射线** 分布进行 KL 正则化；<br>- 对 **密度/颜色网络** 加 **Lipschitz** 限制；<br>- **编码掩码** 过滤输入特征噪声。 | 在 LLFF、NeRF‑Synthetic 少视角基准上取得 SOTA，几何错误降低 30%。 |
| **Mini‑Splatting** | 通过 **blur‑split、depth‑reinit、交叉保留、采样简化** 实现 **Gaussians 数量受限** 的高效场景表示。 | - 对原始 3D‑Gaussian 位置进行 **密度重排**；<br>- 采用 **intersection‑preserving** 简化；<br>- 与原始 rasterization pipeline 完全兼容。 | 渲染质量保持（PSNR>30）且 **模型体积下降 > 75×**，存储压缩率显著。 |
| **Isotropic Gaussian Splatting** | 将 **anisotropic Gaussian** 替换为 **isotropic**，实现 **≈ 100×** 计算加速且几何误差基本不变。 | - 采用统一半径的 **等方核**；<br>- 避免 split/merge 过程的复杂性。 | 在 3D‑GS 基准（Tanks & Temples）中 100× 加速且保持同等几何精度。 |
| **HAC (Hash‑grid Assisted Context)** | 为 **3D‑Gaussian Splatting** 提供 **上下文感知压缩**，使用 **hash‑grid** 建模空间关联并进行 **概率编码**。 | - 二进制 hash‑grid 产生 **连续空间一致性**；<br>- 高斯属性采用 **自适应量化 + 高斯分布熵编码**；<br>- 结合 **掩码‑剔除** 去除无效 Gaussian。 | 与 Scaffold‑GS 相比，压缩率 **> 75×**，同时 PSNR 提升 ~0.6 dB。 |

### 2. 大模型适配、零‑shot与校准  
| 论文 | 核心贡献 | 方法要点 | 关键实验 |
|------|----------|----------|----------|
| **OTSeg** | 首次将 **Optimal Transport (Sinkhorn)** 与 **多文本提示** 结合，实现 **Zero‑Shot 语义分割** 的 **MPS‑Attention**。 | - **Multi‑Prompts Sinkhorn (MPS)** 生成文本‑像素匹配矩阵；<br>- **MPSA** 替代 Transformer 的 cross‑attention；<br>- 端到端微调 CLIP 视觉编码。 | 在 Pascal‑VOC、ADE20K、COCO‑Stuff 上均刷新 SOTA，mIoU 提升 4.6%。 |
| **C‑TPT** | 在 **Test‑time Prompt Tuning** 中加入 **Average Text Feature Dispersion (ATFD)** 作为校准指标，实现 **无标签** 的 **Prompt 可靠性提升**。 | - 通过 ATFD 估计 Prompt 产生的 **文本特征散度**；<br>- 采用梯度上升优化 Prompt 使 ATFD 最大化；<br>- 只在推理阶段进行。 | 在 CLIP‑ViT‑B/16、ViT‑L/14 上提升 **ECE** 约 15% 并保持准确率不下降。 |
| **MaskSAM** | 设计 **Prompt‑Free、Mask‑Classification** 的 SAM 适配层，加入 **3D depth‑conv / depth‑MLP** Adapter，实现 **体积医学分割**。 | - **Prompt Generator** 自动生成 **auxiliary tokens、mask、bbox**；<br>- **全局 classifier token** 与 **auxiliary token** 融合预测语义；<br>- 3D‑depth‑conv＋MLP 适配 3D 卷积结构。 | 在 AMOS2022、ACDC、Synapse 上 Dice 分别 90.52%、88.2%、81.3%，较 nnUNet 提升 1.7%‑2.7%。 |
| **LLaVASeg** | 采用 **Chain‑of‑Thought Prompt** 让 MLLM 先生成 **目标区域文字描述** 再抽取属性，最终驱动下游 **Segment‑Anything**。 | - 两阶段 Prompt：① 文本推理目标描述；② 依据颜色、位置等属性生成 **visual prompts**；<br>- 保持原有 LLM 对话能力。 | 在 GQA‑Seg、VQA‑Seg 上保持对话质量（BLEU/ROUGE）不降，分割 IoU 提升 4.3%。 |
| **Pensieve** | “回顾‑比较” 机制：在推理时检索 **视觉相似图像**，并对 **相似度得分** 做 **负向校正**，显著降低 **
