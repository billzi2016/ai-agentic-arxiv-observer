# 2021-11-24 · cs.CV · Part 1/1

> 论文数：87 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑11‑24  cs.CV 每日研究动态报告**  
（共 87 篇论文，约 12 万字）  

> 本报告严格依据摘要撰写，所有模型、数据集、方法名称均保留原英文，未出现的内容绝不臆造。为帮助非专业读者理解，每个技术点都配有简要的科普解释。结构上先概括热点方向，再在每个方向中先给出共性总结，随后逐篇列出 **核心贡献、技术要点、实验验证与应用场景**。  

---

## Ⅰ. 本日热点方向概览  

| 序号 | 热点方向（关键词） | 涉及论文数量 | 主要技术趋势 |
|------|-------------------|--------------|--------------|
| 1 | **大规模跨模态预训练 & 图文/视频语言模型** | 7 | 规模化 Transformer（参数/数据）+噪声数据学习+多任务统一框架 |
| 2 | **Transformer 在新领域的“深度化”** (点云、3D 形状、量化、轻量化) | 12 | 引入自定义 Self‑Attention、Octree 序列化、稀疏频域混合、后训练量化 |
| 3 | **源自由 / 无监督域适应** (医学影像、姿态、语义分割) | 5 | 只利用目标数据或少量标签，结合伪标签、对抗生成、因果增强 |
| 4 | **少样本 / Few‑Shot 与零样本学习** | 4 | 原型对齐、多分支原型、元学习选择预训练子集 |
| 5 | **异常检测 & 安全强化** (城市驾驶、反欺诈、隐私攻击) | 5 | 像素级能量模型、复合自监督任务、记忆+共识、有监督一致性 |
| 6 | **自监督对比学习的新技巧** | 5 | 区域交换、自动变换策略、二元信息最大化、跨模态蒸馏 |
| 7 | **新型网络结构与轻量化** (MLP、子空间聚类、图神经网络) | 6 | Wave‑MLP、MorphMLP、PMSSC、AFNO、轻量图Transformer |
| 8 | **多模态感知（雷达 / 音视频 / 3D 传感）** | 6 | 双流 Vision Transformer、时空金字塔注意、3D‑OPEN、Radar Gait |
| 9 | **3D/点云生成、配准、重建** | 7 | Octree Transformer、Hybrid 3D‑diffusion、点云匹配、快速配准 |
|10| **模型压缩 / 量化** | 4 | Sharpness‑Aware Quantization、Twin‑Uniform 量化、后训练量化、注意力稀疏化 |

> **总体趋势**：  
> 1. **规模化预训练 + 噪声数据**：从 4 M → 200 M 图文对，模型参数从 13 M → 675 M（LEMON），并针对噪声标签设计更鲁棒的训练配方。  
> 2. **“Transformer‑化”渗透**：几乎每个 3D/点云任务都出现基于自注意力的改进，无需卷积即可实现高效特征建模。  
> 3. **源自由域适应**：通过伪标签、对抗生成和因果干预，实现只使用目标域（甚至仅一例）即可匹配有标签源域的性能。  
> 4. **自监督任务多样化**：从“裁剪‑拼接”到“自动寻找缺失变换”，对比学习的正负样本构造更加细粒度、跨模态。  
> 5. **安全 / 隐私关注升温**：异常分割、反欺骗、软生物特征隐私攻击等任务被系统化为能量/记忆/一致性模型。  

下面逐方向展开，先概述共性要点，再对每篇论文进行**不遗漏**的细节说明。

---

## Ⅱ. 详细论文解析  

### 1️⃣ 大规模跨模态预训练与图文/视频语言模型  

| 编号 | 论文标题 | 核心创新 | 关键实验/数据 | 适用场景 | 科普解释 |
|------|-----------|----------|----------------|----------|----------|
| **4** | **Scaling Up Vision‑Language Pre‑training for Image Captioning** | 构建 **LEMON**（LargE‑scale iMage captiONer），系统性研究模型规模（13 M‑675 M 参数）与训练数据规模（最高 200 M alt‑text 对）对图像描述的影响。 | 在 COCO、nocaps、Conceptual Captions 三大基准上刷新 SOTA；在零样本条件下成功生成长尾概念的描述。 | 大规模通用图像字幕系统、跨域零样本描述。 | **为什么要“大规模”**：类似于人类阅读更多书籍后词汇更丰富，模型在更多图片‑文字配对上学习到更细致的概念对应关系，从而在未知概念上也能“猜”出合理描述。 |
| **31** | **One to Transfer All: A Universal Transfer Framework for Vision Foundation Model with Few Data** | 提出 **OTA**（One to Transfer All）框架：① **Image Re‑representation Fine‑tuning (IRF)** 把任意 VFM 再映射到任务‑特定空间；② **Downstream Image‑Guided Generation (DIGG)** 生成合成数据并进行 **knowledge distillation**。无需任何上游数据即可迁移。 | 在 1000+ 下游任务（分类、检测、分割）上均显著超过传统微调，尤其在 **few‑shot**（≤ 10 样本）情形下。 | 任何视觉基础模型（如 CLIP、Dino、ViT）向实际业务任务快速迁移。 | **为什么不直接微调**：直接微调需要目标任务大量标注，OTA 通过生成“伪”数据桥接源‑目标分布，使得模型在极少真实标注时仍保持高性能。 |
| **64** | **VIOLET : End‑to‑End Video‑Language Transformers with Masked Visual‑token Modeling** | 首次在 **Video Transformer** 中加入 **Masked Visual‑token Modeling (MVM)**：把帧块离散化为视觉 token，随机遮盖后让模型复原，强化时序建模。 | 在 5 项 Video‑QA 与 4 项 文本‑到‑视频检索任务上取得新 SOTA；对比实验显示 MVM 比传统帧‑级遮挡更有效。 | 视频理解、视频问答、跨模态检索。 | **把视频当作句子**：每帧的视觉 token 类似文字 token，遮盖后让模型“猜词”，从而学到帧与帧之间的关联。 |
| **73** | **PeCo: Perceptual Codebook for BERT Pre‑training of Vision Transformers** | 设计 **感知码本 (Perceptual Codebook)**：在 dVAE 训练阶段引入感知相似度约束，使离散视觉 token 更符合人类感知的语义距离。 | 使用 ViT‑B、ViT‑H 在 ImageNet‑1K 上分别提升至 84.5 %、88.3 % Top‑1，显著超越 BEiT。对 COCO 检测、ADE20K 分割也有提升。 | Vision‑Transformer 预训练、下游迁移。 | **为什么要码本**：和文字的词向量一样，视觉 token 也需要一个“词典”。PeCo 让这个词典的距离更贴合人眼感知的相似度，模型学习时更自然。 |
| **68** | **Unleashing Transformers: Parallel Token Prediction with Discrete Absorbing Diffusion for Fast High‑Resolution Image Generation** | 将 **离散扩散模型** 与 Transformer 结合，实现 **并行预测** 1000 × 更快的 VQ‑code 生成（不再逐像素自回归），并支持 **任意高分辨率** 采样。 | 在 LSUN‑Bedroom、Churches、FFHQ 上分别达 1.51、1.12、1.20 Density 与 0.83、0.73、0.80 Coverage，且 FID 与 SOTA 相当。 | 高分辨率图像合成、图像编辑、生成式 AI。 | **扩散模型的瓶颈**：传统扩散在每一步都要遍历全部像素，计算量巨大；本方法把“采样”过程改为一次性预测所有离散码，极大提升效率。 |
| **74** | **Generating More Pertinent Captions by Leveraging Semantics and Style on Multi‑Source Datasets** | 在混合数据源（CC3M + 人工标注）上 **分离语义 + 风格**：引入 **style token** 与 **keyword retrieval**，在统一语言模型中完成风格控制。 | 在 COCO、nocaps 上均超过基线 1‑2 % 以上的 CIDEr/BLEU；可生成与人类风格相近的描述。 | 多源图文数据的 Captioning、定制化生成。 | **风格与内容分离**：就像写段子时先定主题再决定口吻，模型先通过关键词捕捉语义，再加上 style token 调整表达风格。 |
| **57** | **Cerberus Transformer: Joint Semantic, Affordance and Attribute Parsing** | 同时输出 **语义分割 / 交互 affordance / 物体属性**，通过共享 **Vision‑Transformer** 编码器和 **多任务注意力头**；使用 **极少标注 (0.1%‑1%)** 仍能达到 SOTA。 | 在 ScanNet‑200、Matterport3D 等室内数据集上三任务均刷新记录。 | 室内机器人感知、AR/VR 场景理解。 | **多任务共学习**：把室内物体的“是什么”、 “能干什么”、 “有什么特性” 三个维度一起学习，模型内部的注意力自然跨任务共享，提升整体表现。 |

> **共性总结**  
> - **规模化**（模型/数据）直接推动性能提升；但随之出现噪声标签、计算成本等问题，研究者通过 **噪声鲁棒训练配方**、**离散扩散并行化** 来缓解。  
> - **任务统一化**（Vision‑Transformer 统一编码多模态）已成为主流趋势，少量额外 **task‑specific heads** 即可实现多任务。  
> - **跨模态 token 表示**（VQ‑code、视觉码本）被进一步**感知对齐**，提升下游迁移能力。  

---

### 2️⃣ Transformer 在新领域的“深度化”

| 编号 | 论文标题 | 创新点 | 实验/数据 | 备注 |
|------|-----------|--------|-----------|------|
| **5** | **PU‑Transformer: Point Cloud Upsampling Transformer** | 设计 **多头自注意力 + 位置融合块**，增强点‑点与通道间关系；首次将 Transformer 用于 **点云上采样**。 | 在 PU‑Git、PU‑ShapeNet 等基准上显著优于 CNN 方法（PSNR/Chamfer）| 解决稀疏点云难以直接卷积的问题。 |
| **14** | **PTQ4ViT: Post‑training Quantization for Vision Transformers with Twin Uniform Quantization** | 观察到 ViT 中 Softmax、GELU 后激活分布非高斯，提出 **Twin‑Uniform** 量化 + **Hessian‑guided scaling**，实现 8‑bit 量化仅 <0.5 % 精度下降。 | 在 ImageNet 上对 ViT‑B、DeiT‑S 等均几乎无损。 | 量化是部署在移动端的关键技术。 |
| **59** | **Self‑slimmed Vision Transformer** | **Token Slimming Module (TSM)** 动态聚合冗余 token；配合 **Feature Recalibration Distillation (FRD)** 软回归教师 token，保持信息。 | 在 ImageNet 上 1.7× 加速、3.6× 加速（保持 97 % 以上性能）| 解决 ViT 计算随 token² 爆炸的问题。 |
| **85** | **Adaptive Fourier Neural Operators: Efficient Token Mixers for Transformers** | 将 **Fourier Neural Operator (FNO)** 融入 ViT 作为 **全局卷积**（在频域混合），采用 **块对角权重、频率软阈值**，实现 **近线性** 复杂度。 | 在 Cityscapes 少样本分割中跑 65k token，显著快于自注意力且精度更高。 | 把 **数学 PDE 求解器** 当作 token mixer，突破自注意力的 O(N²) 限制。 |
| **42** | **Octree Transformer: Autoregressive 3D Shape Generation on Hierarchically Structured Sequences** | 使用 **Octree** 结构将 3D 网格序列化；提出 **自适应压缩** 减少序列长度，使 Transformer 能有效 **自回归** 生成。 | 超越 ShapeGFN、TreeGAN 在 ShapeNet 上的 FID/CoM。 | 解决 3D 生成序列
