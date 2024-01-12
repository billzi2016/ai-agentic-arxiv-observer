# 2024-01-11 · cs.CV · Part 1/1

> 论文数：58 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑01‑11 cs.CV 当日研究动态报告**  
（共 58 篇论文，全部基于摘要原文撰写，未做任何假设或捏造）

---

## Ⅰ 热点方向总览

| 方向 | 涉及篇数 | 关键技术/模型 | 主要应用/任务 |
|------|----------|---------------|---------------|
| **多模态大模型与跨模态学习** | 12 | CLIP、LLaVA、VLLM、Multimodal LLM、Prompt‑Learning、知识蒸馏 | 文本‑图像/视频检索、视觉问答、情感识别、异常检测、视觉‑语言对齐、跨模态身份识别 |
| **基于扩散模型的高效生成与编辑** | 11 | ConvFormer、Object‑Centric Diffusion、EraseDiff、HiCAST、PALP、E²GAN、TriNeRFLet、TRIPS (渲染) | 超分辨率、视频编辑、风格迁移、图像去噪、3D 对象生成、实时渲染、数字角色阴影 |
| **轻量化、可自适应与绿色 AI** | 10 | Self‑Expanding CNN、DCNv4、Large Kernel Convolutional Attention (LKCA)、ECPP、Swintormer、Efficient Vision‑Language Pre‑training (TRIPS) | 移动端部署、低算力设备、节能训练、频繁模型扩/缩 |
| **医学/数字病理与生物图像** | 9 | 虚拟 H&E ↔ MxIF、Mask‑ed Attribute Description Embedding (MADE)、Self‑Supervised Contrastive Learning (DSCL)、Surgical‑DINO、MatSAM、Surface‑Normal Transformer、WCE‑专用对比学习 | 病理细胞亚型标注、服装变化人重识别、胃肠胶囊图像分类、手术深度估计、材料微结构提取、点云表面法线估计 |
| **3D 场景表示与 NeRF 系列创新** | 8 | GO‑NeRF、HDR‑HexPlane、TRIPS (渲染)、TriNeRFLet、Gaussian Shadow Casting、Object‑Centric Diffusion for Video Editing、CoSegGaussians、Fast HDR NeRF | 虚拟现实内容创作、动态 HDR 场景、实时点云渲染、神经字符阴影、零标注 3D 语义分割 |
| **数据集/标注自动化与压缩** | 8 | MatSynth、UAVD4L、ViSual_IceD、MGARD、MatSAM、UAV‑基准、CoNIC‑扩展、Wi‑S‑Dataset (coffee leaf) | 高分辨率材质库、UAV 六自由度定位、海冰检测、科学计算压缩、微结构分割、咖啡叶病害、虚拟 H&E 标注 |
| **对比学习、强化学习与自监督** | 6 | ECPP、HiCMAE、Parrot、Hierarchical Augmentation & Distillation (HAD)、Frequency‑Time Diffusion (FourierDiff‑NCA) | 多视图正例配对、音视频情感、文本‑图像生成质量多奖励 RL、增量学习、低参数 Diffusion |
| **任务‑特定新方法** | 4 | Face‑GPS、MADE、SCTC (HOI 检测)、AGSPNet | 面部肌肉动力学、跨服装人重识别、人与物体交互检测、农业作物细粒度变化检测 |
| **其他技术突破** | 2 | Wilcoxon 非参数 CFAR、Reverse‑Attention Loss | SAR 船舶检测、全光学全息自动聚焦 |

> **总体趋势**：  
> 1️⃣ **跨模态大模型从“黑盒”向可解释、可定制化方向转变**（如 GroundingGPT、Parrot、Erasediff）。  
> 2️⃣ **资源受限环境下的高效模型**（自扩张 CNN、DCNv4、LKCA、ECPP）得到大量关注，兼顾 **绿色 AI** 与 **部署可行性**。  
> 3️⃣ **自动标注/零标注** 方法在医学、材料、3D 场景中快速普及，降低人工标注成本（MatSAM、CoNIC 扩展、CoSegGaussians）。  
> 4️⃣ **扩散模型进入“细粒度”编辑与高效推理**（Object‑Centric Diffusion、HiCAST、Fast HDR‑NeRF），实现 **时空一致性** 与 **显著加速**。  
> 5️⃣ **自监督/对比学习继续深化**（HiCMAE、ECPP、HAD），尤其在 **跨模态音视频** 与 **增量学习** 场景表现突出。  

下面逐篇展开，先按主题归类，再在每个主题内说明共性、差异与亮点。

---

## Ⅱ 主题细分与代表性工作

### 1️⃣ 多模态大模型与跨模态学习  

| # | 论文标题 | 核心贡献 & 方法 | 任务场景 | 亮点 / 差异 |
|---|----------|----------------|----------|------------|
| 2 | **Face‑GPS** | 将 **微分几何 + 核平滑 + 谱分析** 结合，用可解释的几何特征量化视频中面部肌肉活动。 | 手机视频 → 面部表情、情绪、医学诊断（卒中、贝尔麻痹等） | 免侵入、可解释性胜过深度学习；提供对 fEMG 的非侵入式替代。 |
| 6 | **Parrot** | **Pareto‑optimal 多奖励强化学习** 框架；使用 **batch‑wise Pareto 选择** 自动平衡美学、人类偏好、文本‑图像对齐等多个指标；加入 **prompt‑centered guidance** 在推理时控制权衡。 | 文本‑图像生成 (T2I) | 首次把多目标 RL 与文本提示结合，实现可控的质量/情感权衡。 |
| 7 | **SCTC** (Self‑ and Cross‑Triplet Correlations) | 将每个 HOI 提案视作 **图结构**（Human / Object 节点，Action 边），分别建模 **自‑triplet** 与 **跨‑triplet**（实例、语义、布局）关联；利用 **CLIP 知识蒸馏** 获得交互感知特征。 | 人‑物体交互检测 (HOI) | 首次系统性引入跨 triplet 依赖，显著提升动作歧义消解。 |
| 10 | **Video Anomaly Detection and Explanation via Large Language Models** | 将 **视频‑LLM** 与 **Long‑Term Context (LTC)** 模块结合，实现 **阈值‑自由** 异常检测并生成自然语言解释；三阶段微调降低标注成本。 | 监控视频异常定位 + 解释 | 开创 LLM 在 VAD 中的解释能力，提升可解释性。 |
| 20 | **CLIP‑Driven Semantic Discovery Network (CSDN)** | 构建 **Modality‑specific Prompt Learner** + **Semantic Information Integration (SII)** + **High‑level Semantic Embedding (HSE)**，把 CLIP 的高层语义注入 **可见‑红外 ReID**。 | 跨模态（可见‑红外）人物再识别 | 通过 **双模态可学习文字 token** 捕获模态私有语义，显著提升跨模态一致性。 |
| 41 | **GroundingGPT** | 设计 **多模态‑多粒度数据集**；模型在 **文本‑图像/视频定位** 任务中兼顾 **全局信息** 与 **细粒度局部对齐**。 | 细粒度多模态 grounding | 第一次在大语言模型中加入细粒度局部感知，提升定位精度。 |
| 46 | **Distilling Vision‑Language Models on Millions of Videos** | 先用 **视频‑Instruction‑Tuning (VIIT)** 生成 **高质量自动标签**，再对 **dual‑encoder** 进行对比学习；产生 **最大规模视频‑caption 数据集**。 | 视频‑文本检索、问答等 | 通过合成指令数据实现大规模视频‑语言蒸馏，显著提升零样本检索。 |
| 49 | **Eyes Wide Shut?** | 揭示 **CLIP‑blind pairs**（视觉上不同却在 CLIP 嵌入里相似）对 **多模态 LLM** 的负面影响；提出 **Mixture of Features (MoF)** 融合自监督视觉特征提升。 | 多模态 LLM 视觉评估 | 首次系统性分析跨模态 LLM 视觉漏洞并提供改进方案。 |
| 57 | **Efficient Vision‑Language Pre‑training with Text‑Relevant Image Patch Selection** | 在 ViT 视觉 backbone 中加入 **文本驱动的 Patch‑Selection 层**，动态削减不相关 token， **不增参数**，提升 40% 训练/推理速度。 | 大规模 VLP 预训练 | 为 ViT‑based VLP 提供轻量化加速方案，适配多种主流 VLP 架构。 |

**共性**：均围绕 **大模型（CLIP、LLM、VLLM）** 与 **特定视觉任务** 的适配或提升展开，重点在 **跨模态对齐、可解释性、自动化标注**。  

**差异**：  
- **Face‑GPS** 把几何分析直接用于可解释的面部肌肉量化，定位医学应用。  
- **Parrot** 与 **Erasediff** 类似的使用 **多目标优化**，但前者针对 T2I，后者针对 **忘记不良信息**。  
- **SCTC** 与 **CSDN** 均使用 **CLIP**，但前者为 **knowledge distillation for HOI**，后者为 **prompt‑driven semantic injection**。  
- **GroundingGPT**、**Eyes Wide Shut?** 关注 **细粒度视觉定位** 与 **视觉盲点**，为未来多模态 LLM 提供方向。

---

### 2️⃣ 基于扩散模型的高效生成与编辑  

| # | 论文标题 | 核心创新 | 应用场景 | 关键实验/指标 |
|---|----------|----------|----------|---------------|
| 3 | **Transforming Image Super‑Resolution: A ConvFormer‑based Efficient Approach** | **ConvFormer**：用 **大卷积核** 替代 Self‑Attention；加入 **Edge‑preserving Feed‑forward Network (EFN)**。 | 轻量级单图像超分（x2） | Urban100 +0.39 dB；参数/ FLOPs 分别下降 26% / 31%。 |
| 12 | **Object‑Centric Diffusion for Efficient Video Editing** | **Object‑Centric Sampling** 与 **Token Merging**：把计算重点放在前景对象，显著降低跨帧注意力开销。 | 文本驱动视频风格/结构编辑 | 推理延迟最高 10× 加速，质量保持。 |
| 19 | **Erasing Undesirable Influence in Diffusion Models** | **EraseDiff**：把 “忘记” 任务形式化为 **约束优化**，在保持生成质量的前提下 **删除特定数据** 的影响。 | 安全/合规生成（去除 NSFW） | 与 SOTA 比较展示更好的效用‑保持‑效率平衡。 |
| 22 | **HiCAST: Highly Customized Arbitrary Style Transfer with Adapter‑Enhanced Diffusion Models** | 基于 **Latent Diffusion Model (LDM)** 的 **Style Adapter**，支持 **多层次风格对齐** 并扩展到 **视频 AST**（跨帧一致性） | 任意图像/视频风格迁移 | 人类用户研究显示质量领先 SoTA。 |
| 45 | **E²GAN: Efficient Training of Efficient GANs for Image‑to‑Image Translation** | **LoRA‑based low‑rank adaptation** + **少量数据 fine‑tuning**，在 **Distilled GAN** 上实现 **实时移动端编辑**。 | 低成本图像‑to‑image 翻译 | 训练时间 / 存储大幅下降，仍保持高保真度。 |
| 47 | **TriNeRFLet: A Wavelet Based Triplane NeRF Representation** | 将 **2‑D 小波多尺度** 引入 **Triplane**，并用 **Diffusion‑driven SR** 提升 NeRF 解析度。 | 高质量 3D 场景恢复 | 与传统 Triplane 比 3D 重建误差降低约10%。 |
| 48 | **Efficient Deformable ConvNets (DCNv4)** | 去除 **softmax** 归一化，优化内存访问；在 **U‑Net** (latent diffusion) 中
