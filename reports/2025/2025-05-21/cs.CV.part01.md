# 2025-05-21 · cs.CV · Part 1/1

> 论文数：117 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑05‑21   cs.CV（计算机视觉）每日研究动态报告**  
（共 117 篇论文，以下内容全部基于官方摘要，未进行任何推测或捏造。专有名词、模型及数据集名称均保持原始英文形式。）  

---

## Ⅰ 总体概览  

本日的 CV 论文呈现出 **四大研究热点**：

1. **遥感与多模态感知**——涵盖低分辨率图像增强、红外/多光谱融合、全景三维重建及大模型在遥感语义分割中的演进。  
2. **自动驾驶与跨模态语言模型**——端到端（E2E）规划、提案‑centric 结构、语言‑驱动对齐以及轻量化视觉‑语言推理。  
3. **生成模型安全、检测与防御**——合成视频、深度伪造、多模态深伪检测、对抗迁移以及知识蒸馏/模型压缩的新范式。  
4. **新型网络结构与高效推理**——Vision‑Transformer 轻量化、Token 合并、稀疏/高阶图神经网络、Gaussian Splatting 及其在 3D 重建/渲染中的突破。  

在每一热点下，我们先概括该方向的共性技术趋势，再对每篇论文进行**核心贡献、方法要点、实验对象与主要结果**的逐条说明。  

---

## Ⅱ 遥感与多模态感知  

### 2.1 共同技术趋势  

| 关键点 | 说明 |
|--------|------|
| **分辨率提升 + 合成数据** | 通过 **GAN / Diffusion**（pix2pix、Real‑ESRGAN、Stable Diffusion）对低分辨率遥感影像进行语义保持的超分辨，生成跨域统一尺度的合成样本，以缓解标注稀缺。 |
| **多光谱 / 红外特征融合** | 采用 **IC‑Fusion、MSFD、CCSG/CLKG**等轻量化模块，把高频 IR 信息与 RGB 语义互补，提升目标检测鲁棒性。 |
| **结构化分割层次** | 从 **pixel → patch → tile → image** 的层次化框架，逐步引入 Vision Foundation Model（VFM）进行端到端、跨尺度分割。 |
| **辅助元信息利用** | 将传感器元数据（波段、平台、分辨率）作为显式条件，辅以 MLP‑fusion 进行场景感知。 |
| **跨域适配** | 使用 **Manifold‑Aware 对齐、Geometry‑Aware 结构化扰动** 来缓解不同传感平台的域偏移。 |

### 2.2 论文逐条解读  

| 序号 | 题目 | 核心贡献 & 方法 | 任务 / 数据集 | 关键实验/结果 |
|------|------|----------------|----------------|---------------|
| **[1]** | *Data Augmentation and Resolution Enhancement using GANs and Diffusion Models for Tree Segmentation* | 将 **pix2pix、Real‑ESRGAN、Latent Diffusion、Stable Diffusion** 融合进 **domain‑adaptation pipeline**，对低分辨率航拍图像进行语义保持的超分辨并生成结构一致的合成训练样本。 | 城市树木分割（低分辨率 UAV / 卫星图像） | IoU 提升 **>50 %**，显著优于传统 pipeline。 |
| **[5]** | *Multispectral Detection Transformer with Infrared‑Centric Feature Fusion* | 提出 **IC‑Fusion**：轻量的 **RGB backbone + Multi‑Scale Feature Distillation (MSFD)** + **三阶段融合块（CCSG、CLKG、CSP）**，强调 IR 高频信息在目标检测中的主导作用。 | FLIR、LLVIP（RGB+IR）目标检测基准 | 在 **精度+效率** 双指标上领先多数多模态检测方法。 |
| **[8]** | *From Pixels to Images: A Structural Survey of Deep Learning Paradigms in Remote Sensing Image Semantic Segmentation* | 综述从 **pixel‑level、patch‑based、tile‑based** 到 **image‑level/Vision Foundation Model** 的演化，并提供 **code‑pool** 以促进复现。 | 包括 **ISPRS、DeepGlobe** 等常用遥感语义分割数据集 | 为后续研究提供统一的 **层次化划分** 与 **挑战议题**（数据规模、模型效率、域鲁棒性）。 |
| **[41]** | *Parameter‑Efficient Fine‑Tuning of Multispectral Foundation Models for Hyperspectral Image Classification* | 对 **SpectralGPT**（多光谱 foundation model）在 **HSI** 任务上进行 **PEFT**（LoRA、KronA、LoKr、LoRA+, KronA+）实验，展示 **0.056 %** 参数量即可达到 SOTA。 | 5 大 HSI 数据集（不同传感器） | **FFT** 超越专门 HSI 模型，且 **KronA+** 只增 **≈0.2 MB** 存储。 |
| **[46]** | *The P³ dataset: Pixels, Points and Polygons for Multimodal Building Vectorization* | 构建 **10 B** LiDAR 点云 + 高分辨 RGB + 2D 矢量建筑轮廓的跨模态大规模数据集。展示 **LiDAR‑only** 与 **LiDAR+RGB 融合** 在建筑多边形预测上的优势。 | 全球 3 大洲城市航拍（25 cm GSD） | 公开 **代码 & 预训练模型**；提供 **跨模态** 基准。 |
| **[62]** | *Spectral‑Aware Global Fusion for RGB‑Thermal Semantic Segmentation* | 将特征分为 **低频（全局）** 与 **高频（模态特有）**，通过 **SGFNet** 中的 **频谱感知全局融合** 强化高频交叉信息。 | MFNet、PST900（RGB+Thermal） | 在两套基准上 **显著超越** 现有多模态分割方法。 |
| **[70]** | *Multi‑View Projection for Unsupervised Domain Adaptation in 3D Semantic Segmentation* | 将 **LiDAR 点云** 渲染成多视角 2D 图像，训练 **2D 语义分割 ensemble**，再通过 **深度感知投票** 生成伪标签用于 3D 模型微调。 | nuScenes → SemanticKITTI（Real‑to‑Real） & SynLidar（Sim‑to‑Real） | 实现 **SOTA** 跨域 3D 语义分割，且可用于 **稀有类别** 的标签生成。 |
| **[84]** | *Spectral‑Aware Global Fusion…* （已列） | – | – | – |
| **[94]** | *InstructSAM: A Training‑Free Framework for Instruction‑Oriented Remote Sensing Object Recognition* | **InstructSAM** 结合 **LLM‑driven 指令理解**、**SAM2** mask 生成与 **二进制整数规划** 进行 **open‑vocabulary** 检测，无需任何标注训练。 | EarthInstruct 基准（20 类，跨平台） | 在 **计数、检测、分割** 三任务上 **匹配或超过** 专用模型，推理时间保持恒定。 |
| **[98]** | *Satellites Reveal Mobility: A Commuting Origin‑destination Flow Generator for Global Cities* | 利用 **Vision‑Language Geo‑Foundation Model** 从卫星图像提取城市语义，再与 **人口数据** 融合，使用 **图扩散模型** 生成 **OD 流**。 | 6 城市（四大洲） | 生成的 OD 流与真实流 **>98 %** 相关性，展示遥感在城市移动建模的潜力。 |
| **[105]** | *Super‑Resolution with Structured Motion* | 揭示 **伪随机运动模糊** 可作为 **信息编码**；通过 **稀疏先验 + 凸优化** 在单帧低分辨率图像上实现 **大倍率** 超分辨。 | 合成数据 + 实际 **单张相机‑stage** 捕获 | 在 **稀疏信号** 下实现 **完美重建**，并在真实实验中验证。 |
| **[108]** | *Analyzing Hierarchical Structure in Vision Models with Sparse Autoencoders* | 使用 **Sparse Autoencoders (SAE)** 在 **DINOv2** 上挖掘 **ImageNet taxonomy** 隐式编码，展示层级信息随层深递增。 | ImageNet | 为理解大模型内部层级组织提供 **SAE‑probe** 方法论。 |

> **趋势解读**：遥感领域正从 **单一光谱** 向 **多光谱/红外 + 元数据** 融合演进；**生成式增强**（GAN/Diffusion）已成为 **标签稀缺** 场景的标准解决方案；同时 **跨域对齐**（Manifold‑aware、Geometry‑aware）与 **层次化分割** 成为提升大尺度遥感系统鲁棒性的关键技术。

---

## Ⅲ 自动驾驶与跨模态语言模型  

### 3.1 共同技术趋势  

| 趋势 | 说明 |
|------|------|
| **提案‑centric BEV 编码** | 将 **proposal**（候选轨迹）放在特征提取核心（如 **ProFormer**）进行迭代注意力，提升规划效率。 |
| **语言‑驱动对齐** | **ALN‑P3**、**PromptMargin** 等框架在 **感知‑预测‑规划** 三阶段引入 **跨模态对齐**（视觉 token ↔ 语言 token），仅在训练阶段使用，推理不增量算力。 |
| **轻量化多视角 VQA** | **TinyDrive** 与 **Clapper** 通过 **token routing / 视觉‑语言分层注意** 实现资源受限车载推理。 |
| **多模态行为推理** | **ViaRL** 使用 **规则 RL** 优化帧选择，实现基于意图的 **temporal grounding**。 |
| **大模型安全/解释** | **AvatarShield**、**CAD**、**BadSR** 等关注 **合成视频/超分辨后门** 的检测与防御。 |

### 3.2 论文逐条解读  

| 序号 | 题目 | 核心贡献 & 方法 | 任务 / 数据集 | 关键实验/结果 |
|------|------|----------------|----------------|---------------|
| **[2]** | *iPad: Iterative Proposal‑centric End‑to‑End Autonomous Driving* | **iPad** 引入 **ProFormer**（BEV encoder），通过 **proposal‑anchored attention** 迭代细化候选轨迹，同时加入 **mapping / prediction** 两个轻量辅助任务提升规划感知。 | NAVSIM、CARLA Bench2Drive | 达到 **SOTA** 且 **显著更高** 推理效率。 |
| **[9]** | *ALN‑P3: Unified Language Alignment for Perception, Prediction, and Planning in Autonomous Driving* | **三阶段对齐**（P1A、P2A、P3A）在训练时统一 **视觉 token ↔ 语言 token**；推理阶段 **零额外开销**。 | nuScenes、Nu‑X、TOD3Cap、nuScenes‑QA | 在 **感知、预测、规划** 全面提升，取得 **SOTA**。 |
| **[71]** | *TinyDrive: Multiscale Visual Question Answering with Selective Token Routing for Autonomous Driving* | **多尺度视觉编码 + 双层 token/sequence 优先级**，动态路由最有价值的 token，降低计算。 | 自建 VQA 数据集 + DriveLM 基准 | 在 BLEU‑4、METEOR 上分别提升 **11.1 % / 35.4 %**，参数量大幅削减。 |
| **[102]** | *Challenger: Affordable Adversarial Driving Video Generation* | 两阶段 **physics‑aware trajectory refinement** + **trajectory scoring**，在 **nuScenes** 场景中生成 **真实感对抗视频**；评估对 **UniAD、VAD、SparseDrive、DiffusionDrive** 的冲击。 | nuScenes | 对抗视频提升 **碰撞率**（显著）且 **跨模型迁移** 可靠。 |
| **[57]** | *Octic Vision Transformers* | 引入 **8‑方向等变性 (octic group)** 线性层，实现 **5.33× FLOPs 降低**、 **8× memory 降低**，在 **DeiT‑III、DINOv2** 上保持基准精度。 | ImageNet‑1K | 把等变性嵌入 ViT，显著提升 **效率**。 |
| **[58]** | *ViaRL: Adaptive Temporal Grounding via Visual Iterated Amplification Reinforcement Learning* | **Rule‑based RL** 通过 **Iterated Amplification** 循环训练视频 CoT 系统，使用 **answer accuracy** 作为奖励，实现 **Temporal Grounding** 与 **意图驱动** 的端到端优化。 | VideoMME、LVBench、MLVU | 在 Needle‑QA 上提高 **≈15 %**。 |
| **[67]** | *PlantDreamer: Achieving Realistic 3D Plant Models with Diffusion‑Guided Gaussian Splatting* | **Depth ControlNet + LoRA** + **Gaussian Culling**，利用 **Diffusion** 引导**Gaussian Splatting** 生成逼真植物；支持 **文本→3D** 与 **真实点云提升**。 | 多种植物数据集（L
