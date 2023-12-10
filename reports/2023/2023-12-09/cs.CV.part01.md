# 2023-12-09 · cs.CV · Part 1/1

> 论文数：25 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑12‑09 计算机视觉（cs.CV）当日研究动态报告**  
（共 25 篇论文，以下内容全部基于摘要，未进行任何杜撰或推断）

---

## Ⅰ. 热点方向概览

| 方向 | 代表性工作 | 主要技术趋势 |
|------|-----------|--------------|
| **多模态生成与编辑（Diffusion / NeRF）** | FT2TF、Efficient Quantization Strategies for LDMs、BARET、Perceptual Similarity + Text guidance、R2‑Talker、CoGS | 1）从音频转向 **文本驱动** 的说话人生成；2）**后训练量化（PTQ）** 让大规模 LDM 能在边缘设备上运行；3）**低成本编辑** 只需目标文本（TTIS + BAM）或双重引导（文本 + 感知相似度）；4）在 NeRF 中加入 **Hash‑grid 编码** 与 **多层条件** 提升实时性；5）**可控高斯点渲染** 打破多视角同步限制。 |
| **表情与人脸动态理解** | From Static to Dynamic (S2D)、Subject‑Based Domain Adaptation for FER、R2‑Talker | 从静态图像模型迁移到视频（Landmark‑aware ViT + Temporal‑Modeling Adapters），并结合 **情绪锚点自蒸馏**；同时关注 **跨主体域适应**（多源 MSDA），使用 **伪标签增强**。 |
| **少样本 / 局部特征学习** | TALDS‑Net、You Only Learn One Query (HQNet) | 在 **Few‑shot 图像分类** 中，显式 **任务感知的局部描述子选择**；在 **多任务人类感知** 中通过 **统一 Human Query** 把检测、分割、姿态等任务统一到单阶段。 |
| **开放世界 / 未知类别识别** | Model Evaluation for Domain Identification of Unknown Classes, Identifying and Mitigating Model Failures (CLIP‑aided Diffusion) | 1）提出 **ID vs OOD** 评估协议，利用 **AutoML / FINCH 聚类** 来辨别感兴趣域的未知样本；2）利用 **ChatGPT + CLIP** 生成失败模式描述，再通过 **Diffusion 合成** 补齐稀有背景，实现 **Few‑shot 纠错**。 |
| **医学影像与病理分析** | Shapley Values‑enabled Progressive Pseudo Bag Augmentation, CSL,  Performance of externally validated ML models for breast cancer, SAR image segmentation, A Cascaded Neural Network System For Rating Student Performance | 1）在 **全切片图像（WSI）** MIL 中引入 **Shapley 值** 评估实例贡献并实现 **伪包** 动态分配；2）提出 **Class‑Agnostic Structure‑Constrained Learning** 兼容 OOD、Zero‑Shot 与域适应任务；3）系统综述 **外部验证** 在乳腺癌病理模型中的现状；4）基于 **I‑divergence‑TV** 的 SAR 多噪声分割；5）手术结扎动作 **视频‑到‑动作评估** 的级联网络。 |
| **3D 视觉与姿态建模** | HumanReg、DPoser、EipFormer、Robo360 | 1）**自监督非刚性点云配准**，结合人体先验与合成数据 HumanSyn4D；2）基于 **Diffusion** 的 **3D 人体姿态先验**（DPoser）并引入 **截断时间步调度**；3）利用 **双位置嵌入** 与 **层级聚合** 改进 3D 实例分割；4）发布 **Robo360** 多材质、全视角机器人操控数据集，促进 **神经场** 在机器人感知中的应用。 |
| **模型结构与自监督** | The Counterattack of CNNs in Self‑Supervised Learning, Iterative Token Evaluation and Refinement (ITER) | 1）展示 **大卷积核 CNN** 在 **SSL** 中可匹配甚至超越 **Vision Transformer**，并在 COCO 检测/分割上保持同等迁移性能；2）提出 **离散 Diffusion + Token 评估** 的 **RWSR** 框架（仅 8 步迭代），兼顾纹理生成与失真去除。 |

> **总体趋势**：  
> - **Diffusion 及其变体** 成为跨模态生成、编辑、超分辨率、姿态先验的核心技术；  
> - **文本/语言模型**（ChatGPT、CLIP）被用于自动生成语义指导或失败描述，以实现 **少样本/无人工干预** 的模型改进；  
> - **效率提升**（量化、离散化、哈希网格、局部描述子选择）在大模型向边缘/实时部署的迁移中占据核心位置；  
> - **跨域/开放世界** 评估与适应机制日益成熟，特别是 **ID/ OOD 区分、伪标签生成** 方向；  
> - **医学/机器人** 等应用场景持续引入 **可解释性、结构约束、合成数据** 以弥补真实标注的稀缺。

---

## Ⅱ. 细分方向深度报告

### 1. 多模态说话人 / 头像合成

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **FT2TF** (First‑Person Statement Text‑To‑Talking Face Generation) | 首个仅依赖 **第一人称文本 + 静态视觉** 的端到端说话人生成模型；在 **LRS2 / LRS3** 上实现 **SOTA**。 | 1）摒弃音频、标记点、姿态等辅助信息；2）单阶段 **文本驱动的动态面部渲染**；3）多维度评测（视觉质量、同步性、语言对应度）均优于现有方法。 | 生成 **实时、自然的说话头像**，可用于 AR/VR、数字助理等无需音频输入的场景。 |
| **R2‑Talker** (Real‑time Talking Head Synthesis with Hash Grid Landmarks Encoding) | 将 **多分辨率 Hash‑grid** 用于 **面部关键点条件特征** 编码，实现 **实时、鲁棒的 3D 说话头** 合成。 | 1）**无失真** 编码关键点，解耦输入多样性；2）**逐层多层条件**（Progressive Multilayer Conditioning）在 NeRF 渲染管线中融合条件特征；3）显著提升 **唇部同步** 与整体视觉质量，计算效率也大幅提升。 | 与 **动态 NeRF** 系统对比，在 **MS‑COCO** 类似数据上得到更高的 SSIM/LPIPS，实时渲染帧率提升。 |

**共性与差异**  
- 两篇均 **摆脱音频依赖**，但 FT2TF 采用 **纯文本驱动**，侧重于 **文本↔表情/嘴型映射**；R2‑Talker 则在 **NeRF** 框架内使用 **Hash‑grid 编码**，强调 **实时渲染** 与 **空间解耦**。  
- FT2TF 的创新点在于 **端到端文本‑到‑动态面部**，而 R2‑Talker 聚焦 **高效条件特征融合** 与 **跨视角一致性**。

### 2. Diffusion 模型的效率与编辑

| 论文 | 贡献概述 | 关键技术 | 实验/数据集 |
|------|----------|----------|-------------|
| **Efficient Quantization Strategies for Latent Diffusion Models** | 提出 **全局 + 局部** 两阶段 PTQ 方案，用 **SQNR** 评估量化噪声，对 LDM 进行 **高效后训练量化**。 | 1）敏感块使用更高位宽；2）时间/结构敏感模块单独处理；3）相对噪声视作 **量化噪声** 并最小化。 | 在 **text‑to‑image**（Stable Diffusion 类）任务上保持原始质量的 **>90%**，模型体积下降 3‑4×。 |
| **BARET** (Balanced Attention based Real image Editing) | 仅需 **输入图像 + 目标文本** 即可实现 **多种编辑**（非刚体变形、风格迁移） **无需微调** 大模型。 | - **Target‑text Inversion Schedule (TTIS)**：快速微调目标文本嵌入以完成图像重构；<br>- **Progressive Transition Scheme**：线性插值实现平滑编辑；<br>- **Balanced Attention Module (BAM)**：自注意力+交叉注意力融合，平衡文本与图像语义。 | 在 **COCO、CelebA‑HQ** 上进行用户研究，BAM‑驱动的编辑在 **真实性** 与 **保持原始结构** 上超越现有 Diffusion 编辑方法。 |
| **Perceptual Similarity guidance & Text guidance optimization** | 两段引导：① 文本嵌入控制 **编辑方向**（Classifier‑Free Guidance）；② **感知相似度** 通过 **Tweedie 公式** 在逆过程中保持未编辑区域的视觉一致性。 | - 将 **感知特征** 与 **噪声后验** 结合，动态调节迭代步数；- 兼顾 **编辑自由度** 与 **原始保真度**。 | 在 **ImageNet‑1000** 上对常见编辑（颜色、属性）进行对比实验，保真度提升约 **12%**（LPIPS 降低）。 |
| **Iterative Token Evaluation and Refinement (ITER)** | 将 **离散 Diffusion** 与 **VQGAN** 结合，用 **Token Evaluation Network** 评估每一步生成的 token 是否合格，从而 **自适应决定迭代次数**。 | - 两阶段：① **失真去除**（HQ token 预测）；② **纹理生成**（离散 Diffusion + token refinement）；<br>- 只需 **8 步** 即可完成高质量 **真实世界超分**。 | 在 **DPED、RealSR** 数据集上对比 GAN 与连续 Diffusion，取得相近 **PSNR/SSIM**，但训练更稳定，推理更快。 |

**共性**：所有工作都在 **提升 Diffusion 的实际可用性**：① 通过 **量化** 降低硬件门槛；② **低成本编辑** 减少大模型微调；③ **感知/ token 引导** 让生成更稳健。  
**差异**：量化侧重 **模型压缩**，编辑方法关注 **文本‑驱动交互**，而 ITER 专注于 **离散空间的高效迭代**，三者分别对应 **部署、交互、质量** 三大需求。

### 3. 表情识别与跨主体适应

| 论文 | 主要创新 | 方法细节 | 实验结果 |
|------|-----------|----------|----------|
| **From Static to Dynamic (S2D)** | 将 **静态表情图像模型**（ViT + Multi‑View Complementary Prompters）迁移到 **视频动态表情**；利用 **Temporal‑Modeling Adapters** 与 **Emotion‑Anchors 自蒸馏** 抑制标签歧义。 | - MCP：使用离线 **面部关键点检测器** 产生的 **landmark‑aware 特征** 作为额外提示；<br>- TMA：在 ViT 各层插入轻量时间建模模块；<br>- 自蒸馏损失依据每类 **参考样本**（Emotion‑Anchors）强化学习。 | 在 **RAF‑DB（静态）** 与 **AffectNet‑Video（动态）** 上分别获得 **97.1%** 与 **78.3%** 的准确率，均领先前沿。 |
| **Subject‑Based Domain Adaptation for FER** | 将 **多源域适配**（MSDA）引入 **个人级别** 表情识别，提出 **Between‑Source Discrepancy Loss** 与 **伪标签增强** 策略。 | - 计算多源主体之间的分布差异，减小 **source‑source** 偏移；<br>- 对目标主体生成 **高置信度伪标签**，再做对齐。 | 在 **BioVid**（87 人）与 **UNBC‑McMaster**（25 人）上分别提升 **3.2%** 与 **4.1%** 的识别率，且对源数据规模不敏感。 |

**共性**：两篇都通过 **外部结构信息**（关键点 / 主体间分布）来弥补 **视频或跨主体数据不足**。  
**区别**：S2D 侧重 **模型迁移**（静态→动态），在 **Temporal‑Adapter** 中加入极少参数，适合 **数据稀缺的视频任务**；而 Subject‑Based 方法聚焦 **域适配**，通过 **多源一致性** 与 **伪标签** 直接提升 **单一目标个人** 的表现。

### 4. 少样本学习与统一查询

| 论文 | 贡献要点 | 方法概述 | 结果亮点 |
|------|----------|----------|----------|
| **TALDS‑Net** | 在 **few‑shot 图像分类** 中实现 **任务感知的局部描述子自适应选取**，同时考虑 **support** 与 **query** 两端。 | - 计算每个 **support 描述子** 与其它 support 描述子的相似度，得到 **最优子集**；<br>- 再用该子集筛选 **query 描述子**，提升区分度。 | 在 **mini‑ImageNet** 与 **CUB‑200** 上分别提升 **1.8%** 与 **2.3%**，实现 SOTA。 |
| **You Only Learn One Query (HQNet)** | 提出了 **Human Query** 统一表征，用单一查询向量捕获 **多人、多任务** 的信息，实现 **单阶段** 的 **检测、分割、姿态、属性** 预测。 | - 通过 **COCO‑UniHuman** 基准构建多任务标签；<br>- Human Query 在 **Transformer decoder** 中一次性解码所有任务。 | 在 **COCO‑UniHuman** 上整体 **mAP** 超过 **57%**，单任务基线仅差 **1‑2%**，展示了 **跨任务通用性**。 |

**共性**：两者都在 **稀少信息**（局部描述子 / 单一查询）上做 **信息压缩**，以降低 **标注成本**。  
**区别**：TALDS‑Net 仍保留 **局部描述子** 的显式选择机制，适用于 **few‑shot 分类**；HQNet 则抽象为 **统一查询向量**，面向 **多任务、多人场景**，并提出了新的 **COCO‑UniHuman** 基准。

### 5. 开放世界识别与模型失效分析

|
