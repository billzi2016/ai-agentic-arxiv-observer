# 2024-04-15 · cs.CV · Part 1/1

> 论文数：111 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑04‑15 cs.CV 当日研究动态报告  
（共 111 篇论文，按主题归类并逐篇概述核心贡献、方法要点、实验场景与值得关注的趋势）

---

## Ⅰ. 热点方向概览

| 方向 | 代表性论文 | 主要议题 |
|------|------------|----------|
| **视觉‑语言（V‑L）预训练与跨模态对齐** | RankCLIP、kNN‑CLIP、VLAP、UNIAA、AesExpert、CREST | 从一对一对齐走向多‑多、列表式 ranking、训练‑无增量分割、语言‑视觉空间映射、审美/属性的大模型 |
| **自监督/盲点去噪** | MASH、WiTUnet、Masked‑Blind Spot Denoising、MASH、Masked‑Blind Spot Denoising、Self‑Supervised SSL 破除强 augment | 通过遮挡/随机化、跨模态特征、结构化噪声建模，实现真实噪声下的单图去噪 |
| **生成式模型、版权保护与安全** | Watermark‑embedded adversarial examples、TMPQ‑DM、Diffscaler、Ctrl‑Adapter、MaxFusion、ALFA | 在 Diffusion、GAN 等生成模型里嵌入水印、时间步与量化联合优化、低计算代价的多模态控制 |
| **高效 3D 表示与可编辑渲染** | Gaussian Splatting 系列（DeferredGS、CompGS、Oblique‑MERF、3D‑Gaussian‑MCMC）<br>ViFu、VFMM3D、LetsGo、PhyScene、Video2Game、Magic Clothing | 用高斯或 SDF + deferred shading 解耦纹理/光照、压缩存储、从单视图到伪‑LiDAR、交互式场景/对象合成 |
| **大规模、多任务与挑战赛** | AI City Challenge、RanLayNet、MMInA、AI‑KD、TC‑CLIP、SparseOcc、Adaptive Patching、Tactical “One‑Click Upgrade” | 车流监控、文档布局、跨域自适应、公共数据基准、稀疏三维占用预测 |
| **细粒度检索、跨模态对齐与公平** | Clothes‑Changing Re‑ID、Face‑Voice Association、Utility‑Fairness Trade‑offs、kNN‑CLIP、CREST、Evolving Interpretable Classifiers | 通过中介匹配、二元分类融合、开放词汇扩展、属性‑不确定性融合、可解释属性搜索 |
| **弱/半监督、伪标签与对比学习** | Contrastive Mean‑Shift (CMS)、Pseudo‑label Learning with Energy‑based Model、Iterative Knowledge Completion (KCL)、Contrastive Pretraining for Socio‑Economic Concepts、Self‑Supervised SSL‑break‑augmentations | 引入均值漂移、能量模型校准、无标签扩充、对比约束、降低对强 augment 的依赖 |
| **鲁棒性、可验证性与安全** | Dual Randomized Smoothing (DRS)、Ti‑Patch、Energy‑Based PL、Dual‑Mode Certified Robustness、Adversarial Erasing + Pseudo‑Label、Mamba‑Freq for Deraining | 通过双尺度平滑、物理对抗补丁、能量‑驱动伪标签、频域‑Mamba 组合提升鲁棒性 |
| **医学影像、视觉任务可解释性** | Q2A、SN‑U‑Net Revisited、SegFormer3D、nnU‑Net Revisited、AesExpert、Vision‑Foundation‑Model for FIQA、Proto‑Caps Explainability Study | 使用隐式网络、全卷积+Transformer、轻量化 Transformer、分割基础模型、知识蒸馏、属性‑原型解释 |

> **整体趋势**：  
> 1. **从“硬匹配”到“软对齐”**——RankCLIP、DeferredGS、Oblique‑MERF 等通过列表／延迟 shading 实现跨模态、跨视角的柔性对齐。  
> 2. **高效可编辑的 3D 表示**——Gaussian Splatting 系列把渲染速度提升至实时，同时通过压缩（CompGS）或 MCMC（3D‑Gaussian‑MCMC）降低存储成本。  
> 3. **跨模态大模型的“任务化”**——VLAP、UNIAA、AesExpert 等把大型视觉‑语言模型直接用于特定细分任务（审美、属性、布局），并通过轻量化微调或 Prompt‑Learning 取得 SOTA。  
> 4. **自监督与少增强的复兴**——通过分析 SSL 对 augmentations 的依赖（Can We Break Free…），提出结合先验知识的 SSL 方式，显著降低对强数据增强的需求。  
> 5. **AI 生成模型安全**——在 Diffusion、GAN 中加入水印/时序量化、对抗扰动或空间约束，既提升生成质量，也提供版权/安全防护。  

---

## Ⅱ. 代表性工作详述（按主题分组）

### 1. 视觉‑语言预训练、跨模态对齐与开放词汇

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验任务 |
|------|----------|----------|----------|----------|
| **1** | **RankCLIP: Ranking‑Consistent Language‑Image Pretraining** | 将传统 CLIP 的 **一对一** 对齐扩展为 **列表式 ranking**，同时在 **模态内部** 与 **跨模态** 维度保持排序一致性。 | 把 pair‑wise contrastive loss 改为 list‑wise，加入 **in‑modal ranking consistency** 与 **cross‑modal ranking consistency**。 | 零样本分类、跨模态检索；显著提升 Zero‑Shot 精度。 |
| **10** | **kNN‑CLIP: Retrieval Enables Training‑Free Segmentation on Continuously Expanding Large Vocabularies** | **检索驱动** 的训练‑免费分割框架，使用 **k‑NN 数据库** 存储实例嵌入，避免灾难性遗忘。 | 只存储紧凑嵌入，支持 **大词汇量** 动态扩张；零微调即可实现语义/全景分割。 | 大词汇量语义分割、全景分割，state‑of‑the‑art。 |
| **45** | **Bridging Vision and Language Spaces with Assignment Prediction (VLAP)** | 用 **最优传输** 把 **视觉嵌入** 映射到 **LLM 词向量**，实现 **冻结 LLM** 的视觉感知。 | 同时对两模态做 assignment，保持语义 taxonomy；在图像字幕、VQA、检索上显著提升。 | 图像描述、VQA、跨模态检索。 |
| **43** | **UNIAA: A Unified Multi‑modal Image Aesthetic Assessment Baseline and Benchmark** | 将 **多模态大语言模型** (LLM) 用于 **图像美学评估**，并构建 **UNIAA‑Bench** 多层次评价集。 | 统一视觉‑语言多模态大模型 + 大规模指令微调；在感知‑描述‑评估三层上均接近人类水平。 | 图像美学感知、描述、评估。 |
| **44** | **AesExpert: Towards Multi‑modality Foundation Model for Image Aesthetics Perception** | 建立 **Aesthetic Multi‑Modality Instruction Tuning** 数据库（21,904 图像 + 88k 文本），微调开放模型得到 **AesExpert**。 | 通过 GPT‑生成的细粒度审美 critique + 多模态指令微调，显著超越 GPT‑4V、Gemini‑Pro‑Vision。 | 图像审美判定、跨模态对齐。 |
| **58** | **Contrastive Pretraining for Visual Concept Explanations of Socioeconomic Outcomes** | 对卫星图像做 **对比预训练**，使潜在空间 **连续排序** 与 **社会经济指标** 对齐，从而实现 **概念解释**。 | 任务‑专用对比损失 + 解释性概念分析；在多地区经济预测上提升解释可视化。 | 卫星图 → 经济指标解释。 |
| **71** | **Conditional Prototype Rectification Prompt Learning (CPR)** | 通过 **视觉/文本原型** 与 **条件化 Prompt**，缓解 **基类偏差**，提升少样本分类与 **base‑to‑new** 泛化。 | 结合未标记数据进行原型修正；显著提升 11 项基准的 few‑shot 与新类表现。 | Few‑shot 分类、跨域泛化。 |
| **74** | **EdgeRelight360: Text‑Conditioned 360‑Degree HDR Image Generation for Real‑Time On‑Device Video Portrait Relighting** | 用 **文本‑到‑HDRI** 生成 360° 环境光，支持 **移动端实时人像重光**。 | 基于 **Diffusion‑text‑to‑360HDRI**，利用 HDR10；实现端侧闭环光照控制。 | 视频人像重光（移动端）。 |

**趋势解读**  
- **从嵌入相似度到结构映射**：VLAP 采用最优传输直接把视觉特征映射到 LLM 词向量空间，提升语义一致性。  
- **训练‑免费/增量式学习**：kNN‑CLIP 与 RankCLIP 展示了不需重新训练即可扩展词表或提升检索的潜力。  
- **审美/属性大模型**：UNIAA、AesExpert 通过指令微调让通用 LLM 能够直接评估美学，打开了视觉‑语言模型在高层次主观评估中的应用。  

---

### 2. 自监督/盲点去噪 与图像恢复

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验任务 |
|------|----------|----------|----------|----------|
| **2** | **Masked and Shuffled Blind Spot Denoising (MASH)** | 通过 **Blind Spot** 原理处理 **相关噪声**，加入 **随机 shuffle** 打破噪声相关性，实现自监督去噪。 | 结合 **masking level** 与 **噪声相关度** 分析，新增 **shuffling** 步骤。 | 实际噪声图像去噪；与 SOTA 自监督方法持平或超越。 |
| **34** | **WiTUnet: A U‑Shaped Architecture Integrating CNN and Transformer for Improved Feature Alignment and Local Information Fusion** | 对 LDCT 去噪的 **U‑Net** 结构进行 **嵌套密集跳跃** 与 **窗口 Transformer**，并在 Encoder/Decoder 加入 **LiPe** 局部感知模块。 | 用 **windowed Transformer + LiPe** 替换传统 MLP，显著提升 LDCT 的 PSNR/SSIM。 | 低剂量 CT 去噪。 |
| **53** | **Photo‑Realistic Image Restoration in the Wild with Controlled Vision‑Language Models** | 将 **CLIP** 与 **合成退化流水线** 结合，强化 **degradation‑aware** 表征，配合 **IR‑SDE** 扩展到 **wild IR**（任意降解）。 | 采用 **后验采样** 加速无噪声生成；在真实/合成退化集上均获 SOTA。 | 多任务图像恢复（去噪、去模糊、去压缩等）。 |
| **54** | **Equipping Diffusion Models with Differentiable Spatial Entropy for Low‑Light Image Enhancement** | 引入 **空间熵** 作为统计损失，替代 L1，帮助 Diffusion 学习 **分布而非像素**；使用 KDE 近似可微。 | 对低光增强的 **统计‑熵 loss**；在 NTIRE‑2024 低光赛中显著提升。 | 低光图像增强。 |
| **57** | **Can We Break Free from Strong Data Augmentations in Self‑Supervised Learning?** | 系统分析 **SSL 对强 augment 的依赖**，提出 **先验知识融合**（如纹理抑制）来削弱 augment 需求。 | 证明 **先验‑SSL** 更耐自然/对抗扰动；为轻量化 SSL 开辟新路。 | 多数据集的 SSL 表征学习。 |
| **55** | **FSRT: Facial Scene Representation Transformer for Face Reenactment** | 用 **Transformer 编码** 捕获 **外观、姿态、表情** 三要素的 factorized 表征，实现 **跨人重演** 与多源图像融合。 | 引入 **自监督 factorization** 与 **多源融合**；在用户研究中表现最佳。 | 跨人物面部重演。 |
| **70** | **Table tennis ball spin estimation with an event camera** | 首次利用 **事件相机** 通过 **ordinal time surfaces** 与 **光流** 估计乒乓球旋转。 | 事件流克服高速运动的运动模糊；实时估算自旋速率与轴向。 | 运动捕捉、体育分析。 |

**趋势解读**  
- **盲点去噪 + 随机打乱**：MASH 通过打破噪声局部相关性，实现更强的自监督能力。  
- **视觉‑语言控制的恢复**：CLIP‑guided 退化感知在多场景图像恢复中展现广泛适配性。  
- **统计‑熵损失**：在低光等极端退化下，用 **分布匹配** 替代像素损失显著提升感知质量。  
- **降低对强增广的依赖**：SSL 越来越聚焦于 **先验/知识注入**，让模型可在小数据、低计算环境中训练。

---

### 3. 生成模型的版权保护、效率与安全

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验任务 |
|------|----------|----------|----------|----------|
| **3** | **Watermark‑embedded Adversarial Examples for Copyright Protection against Diffusion Models** | 为 **Diffusion** 生成的图像嵌入 **可见水印**（personal watermark），通过 **对抗样本** 使模型生成带水印的图像，防止盗版。 | 只需 5‑10 张样本，3 s 训练；**对抗 loss + GAN loss + perturbation loss** 共同驱动。 | 条件图像生成的水印防伪，跨模型迁移性好。 |
| **33** | **TMPQ‑DM: Joint Timestep Reduction and Quantization Precision Selection for Efficient Diffusion Models** | 同时 **减小时间步长** 与 **层级量化**，在保持生成质量的前提下极大加速 Diffusion。 | **非均匀分组** + **层‑级位宽搜索**；使用 **超网络** + **进化搜索** 找最优组合。
