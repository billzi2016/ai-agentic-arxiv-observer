# 2023-06-29 · cs.CV · Part 1/1

> 论文数：62 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑06‑29   cs.CV（计算机视觉）当日研究动态报告**  
（共 62 篇论文，依据摘要逐条提炼核心贡献，兼顾非专业读者的理解）

---

## Ⅰ. 当日热点研究方向概览  

| 序号 | 热点方向 | 代表性论文（标题） | 主要任务 / 场景 |
|------|----------|--------------------|-----------------|
| 1 | **Egocentric 视角的 3D 定位与动作预测** | EgoCOL、Streaming egocentric action anticipation、The Drunkard’s Odometry | 手持/头戴摄像头的相机位姿估计、未来动作预测、可形变场景的视觉里程计 |
| 2 | **多模态融合与大模型的迁移 / 适应** | Deep Equilibrium Multimodal Fusion、Prompt Ensemble Self‑training (PEST)、Alternative Telescopic Displacement、Cross‑Inferential Networks、Endo‑FM、MIS‑FM、MotionTrack、M3Act | 融合视觉、语言、LiDAR、医学视频等多源信号，实现跨域、跨任务的统一学习 |
| 3 | **自监督 / 无标签学习与数据增强** | GuidedMixup、Vertex Heatmap Autoencoder (VHA)、Rapid‑INR、SaaFormer、NCL++、Spectral Batch Normalization、Unsupervised 3D registration (cyclical self‑training) | 通过混合、掩码、频域正则等方式提升模型在缺标签或噪声数据下的鲁棒性 |
| 4 | **扩散模型在非传统视觉任务中的落地** | DiffusionSTR、DiffusionPose、DreamDiffusion、Filter‑Guided Diffusion、Generate Anything Anywhere、Michelangelo | 场景文字识别、2D/3D 人体姿态、脑电图‑图像跨模态生成、可控图像编辑、条件 3D 形状生成 |
| 5 | **3D 人体/动作重建与合成** | VHA（3D 人体网格）、GraMMaR、BEDLAM、One‑2‑3‑45、ID‑Pose、MPM、ZeroDepth、FarSight | 从多视图、稀疏视角或单图像恢复人体网格、姿态、全身动作，或在远端实现度量尺度恢复 |
| 6 | **遥感、农业与特殊场景的分割/检测** | SAM for Remote Sensing、Low‑Light Enhancement in Frequency Domain、R2‑MWCNN、Oriented Object Detection (MAS + CFS)、Leaf disease detection、RPW detection、Robust Roadside Perception | 航空/卫星图像分割、低光图像增强、目标定位、作物病害、红棕象甲 (RPW) 检测、道路基础设施感知 |
| 7 | **公平性、鲁棒性与安全防御** | Improving Fairness in Deepfake Detection、Detect Any Deepfakes (SAM + DADF)、Post‑train Black‑box Defense via Bayesian Boundary Correction、Adversarial Robustness via CLIP‑AG | 通过新损失、模型融合或后处理提升深伪检测的种族/性别公平，或提升对抗攻击抵抗力 |
| 8 | **模型轻量化与高效压缩** | BinaryViT、End‑to‑End Multi‑Scale Feature Compression for VCM、Spectral Batch Normalization、Rapid‑INR、BinaryViT、BinaryViT（上文已列） | 二值化、特征压缩、频谱 BN、INR‑式存储压缩，目标是边缘/嵌入式部署 |
| 9 | **合成数据与程序化内容生成** | Joint Level Generation and Translation Using Gameplay Videos、M3Act、BEDLAM、Robust Roadside Perception (AR‑based synthesis) | 利用游戏/仿真/AR 自动生成标注数据，缓解真实标注稀缺问题 |
| 10| **评估体系创新** | Streaming egocentric action anticipation (新评估方案)、The Drunkard’s Dataset (可形变场景 benchmark)、Metric‑aligned Sample Selection (MAS) for oriented detection、ReMaX (Panoptic segmentation relaxed training) | 引入运行时约束、形变数据、度量对齐的标签分配、训练松弛等新评估/训练打法 |

> **总体趋势**：2023 年 6 月的 CV 研究呈现出 **“大模型 + 跨模态 + 自监督 + 轻量化”** 的复合动力。一方面，Meta、OpenAI 等发布的通用视觉‑语言模型（如 CLIP、SAM）被快速迁移到遥感、医学、深伪检测等细分领域；另一方面，**无需大规模标注** 的自监督技术（掩码、混合、频谱正则）与 **高效压缩**（二值化、特征压缩、INR 存储）共同驱动了模型在 **边缘设备**（Jetson、移动端）上的实时部署。与此同时，**合成数据管线** 与 **新评估协议**（Streaming、Drunkard’s Dataset）进一步降低了实际场景中数据收集的门槛。

---

## Ⅱ. 代表性工作深度剖析  

### 1️⃣ EgoCOL：Egocentric Camera Pose Estimation for Open‑world 3D Object Localization  
- **任务**：在 Ego4D 挑战中，从佩戴者视角视频估计相机位姿，用于3D目标定位。  
- **核心思路**：同时利用 **稀疏相机姿态重建** 的两条支路（视频与扫描），独立生成位姿候选并融合，提高召回率与精度。  
- **实验**：在 Visual Query（VQ）3D 本地化基准上，估计的相机位姿比基线提升 **62%（val） / 59%（test）**。代码已开源。  

### 2️⃣ Deep Equilibrium Multimodal Fusion (DEQ‑Fusion)  
- **任务**：通用的多模态融合框架，适用于视觉、语言、音频等多源特征。  
- **创新**：将多模态融合过程视为 **求固定点** 的深度平衡（DEQ）系统，递归建模跨模态内部/外部的动态关联。  
- **结果**：在 BRCA、MM‑IMDB、CMU‑MOSI、SUN RGB‑D、VQA‑v2 等 5 大基准上均实现 **SOTA**，且模块可直接嵌入现有多模态网络。  

### 3️⃣ Prompt Ensemble Self‑training (PEST) for Open‑Vocabulary Domain Adaptation  
- **任务**：在无标签目标域上通过已有的视觉‑语言模型（VLM）实现 **开放词汇** 的域适配。  
- **关键点**：构造 **多 Prompt（视觉+语言）** 的集合，利用它们的互补信息进行自训练；加入 **时间 Prompt Ensemble** 记忆历史目标信息。  
- **表现**：在 10 组图像识别任务上，一致超越最先进的无监督域适配方法。  

### 4️⃣ SAM for Remote Sensing Applications  
- **任务**：将 Meta 的 **Segment Anything Model (SAM)** 应用于航空/卫星遥感图像的分割。  
- **方法**：探索 **零/少样本**（zero‑shot、one‑shot）使用方式，提出 **文本 Prompt + 一轮微调** 的自动化提升策略。  
- **结论**：在多尺度遥感数据上显著提升分割精度，尤其在中高分辨率下表现良好；低分辨率仍是挑战。  

### 5️⃣ GuidedMixup: Saliency‑aware Mixup  
- **任务**：高效的图像混合数据增强，兼顾 **显著区域** 的保留。  
- **技术**：利用 **显著图** 引导配对，最小化配对图像显著区域冲突；在像素层面动态控制 Mixup 比例，实现 **低计算开销** 的高质量混合。  
- **实验**：在多个分类数据集（含噪声、子集）上，提供 **增强/泛化** 的良好折中，显著提升鲁棒性。  

### 6️⃣ BinaryViT：二值化 Vision Transformer  
- **任务**：在保持 **Edge‑device** 推理速度的前提下，压缩 Vision Transformer（ViT）模型。  
- **思路**：将 **CNN 的关键结构**（平均池化、残差仿射变换、金字塔）引入纯 ViT 中，提升二值 ViT 的表征能力，而不直接加入卷积。  
- **结果**：在 ImageNet‑1k 上，二值化 ViT 达到与 **SOTA 二值化 CNN** 相当的精度，展示了二值化 Transformer 的可行性。  

### 7️⃣ Rapid‑INR：基于 Implicit Neural Representation 的存储‑高效训练  
- **任务**：在 **GPU‑内部** 直接保存完整数据集的 INR 表示，减轻 CPU‑GPU 数据传输瓶颈。  
- **实现**：将图像压缩为 INR（连续函数），并配合 **迭代/动态剪枝、层级量化**；在 ResNet‑18 上对 CIFAR/ ImageNet 等数据集进行分类训练。  
- **收益**：内存占用仅 **5%** 原始 RGB，训练速度提升最高 **6×**（相较于 PyTorch pipeline），且精度下降极小。  

### 8️⃣ DiffusionSTR：基于扩散模型的场景文字识别  
- **任务**：在自然场景图像中识别文字（Scene Text Recognition）。  
- **思路**：把文本识别视为 **text‑to‑text** 的扩散过程，而不是传统的 **image‑to‑text**；借助扩散模型的噪声去除能力进行字符生成。  
- **表现**：在公开的场景文字数据集上，取得 **与 SOTA 相当** 的识别准确率，证明扩散模型在文字识别任务的可行性。  

### 9️⃣ DreamDiffusion：从 EEG 直接生成图像  
- **任务**：利用 **脑电 (EEG) 信号** 生成高质量图片，实现 “thought‑to‑image”。  
- **技术**：对 EEG 编码器进行 **时间遮蔽信号建模**，并结合 **CLIP 图像编码器** 进行跨模态对齐，利用少量 EEG‑image 对进行微调。  
- **结果**：在定量与定性评估上，显著超过此前的 EEG‑to‑image 方法，展示了 EEG 与扩散模型结合的潜在应用（神经交互、脑机接口）。  

### 10️⃣ GraMMaR：Ground‑aware Motion Model for 3D Human Motion Reconstruction  
- **任务**：从 RGB 视频中恢复 **与地面互动** 的 3D 人体运动。  
- **创新**：在 **姿态 + 与地面距离** 两个维度上学习 **密集连续的运动分布**，并在后期通过 **双先验（dual‑prior）** 正则化优化。  
- **实验**：在 AMASS、AIST++ 两大数据集上，显著提升在噪声、地面不确定情况下的重建质量。  

### 11️⃣ BEDLAM：大规模合成 3D 人体数据集  
- **任务**：提供 **仅使用合成数据** 训练即可在真实图像上实现 SOTA 人体姿态与形状估计的基准。  
- **特征**：使用 **SMPL‑X**、真实的衣物物理模拟、丰富的身体形态、光照、相机运动；提供完整的 **RGB‑3D** 对齐数据。  
- **贡献**：证明 **高保真合成数据** 可彻底替代真实标注，且对模型设计（如 HMR）有重要洞察。  

### 12️⃣ One‑2‑3‑45：单图像 → 3D Mesh（45 秒）  
- **任务**：在 **
