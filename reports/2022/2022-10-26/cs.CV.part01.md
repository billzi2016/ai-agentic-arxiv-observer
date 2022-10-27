# 2022-10-26 · cs.CV · Part 1/1

> 论文数：47 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑10‑26 计算机视觉（cs.CV）每日研究动态报告**  
（共 47 篇论文，全部基于标题与摘要进行归纳，未做任何捏造）

---

## 一、热点方向概览

| 序号 | 方向 | 关键技术/关键词 |
|------|------|----------------|
| 1️⃣ | **Transformer / 自注意力在感知任务中的深化** | 检测/跟踪不确定性、端到端多目标跟踪、弱监督语义分割、跨模态视频对话、早期意图预测 |
| 2️⃣ | **模型鲁棒性与安全** | 对抗训练、注意力增强、多个“弃用”类、硬样本对重新加权、深度伪造（DeepFake）检测与生成模型的对抗性、身份泄露 |
| 3️⃣ | **高效/轻量化与无数据/少样本学习** | 零样本 CGAN 量化、极少样本 NAS（PredNAS）、模型压缩+去偏（VLP → VQA）、简单域泛化（SimpleDG）、Decoupled‑Mixup、MoE‑ViT 多任务、流式辐射场、深度可解释的土壤特征预测 |
| 4️⃣ | **多模态对齐与跨模态检索** | IMU‑2‑CLIP、RGB‑T 融合（LASNet）、时空多模态 Transformer（TAMFormer）、视觉‑语言预训练去偏（FairCLIP、FaD‑VLP）、视觉‑语言跨模态答案定位 |
| 5️⃣ | **高光谱 / 低维表示** | 三变量互信息、联合互信息、信息增益等三种不同的波段选择/降维方法 |
| 6️⃣ | **3D 点云与深度感知** | LiDAR 表示分类与效率分析、稀疏‑密集点对应、深度‑仅补全（CU‑Net）、任务专属描述子（EDFNet）、开放表面重建（IPVNet） |
| 7️⃣ | **新数据集与基准** | DiffusionDB（文本‑图像生成 Prompt）、SeaDroneSim（海上 UAV 检测）、RapidAI4EO（多时序土地覆盖） |

> **总体趋势**：Transformer 已从单一视觉任务向多模态、跨任务、解释性方向拓展；同时，模型安全（对抗鲁棒、深伪造检测）和 **“无数据/少数据”** 技术（零样本量化、极少样本 NAS）成为提升工业化部署可行性的关键。

---

## 二、代表性工作与共性分析

### 1. Transformer / 自注意力在感知任务中的深化  
| 论文 | 任务 | 创新点 | 数据/实验 |
|------|------|--------|-----------|
| **[1] Can Transformer Attention Spread Give Insights Into Uncertainty of Detected and Tracked Objects?** | 自动驾驶目标检测 & 跟踪 | 通过对每个对象在每层 decoder 的 **attention 矩阵** 分析，探讨注意力随层数、轨迹生命周期的演化，尝试把注意力分布映射为 **检测不确定性** 指标。 | 关注非结构化/未见环境，实验重点在注意力分布可视化与不确定性估计的相关性。 |
| **[16] End-to-end Tracking with a Multi-query Transformer** | 多目标跟踪（Class‑agnostic） | 引入 **semantic detector queries**（位置/外观/两者结合），使用 **deformable attention** 实现端到端追踪 + re‑ID；实现 **MQT** 在 TAO、MOT‑17 等基准上超过所有已有方法。 | 通过自回归查询生成顺序，验证跨类、跨场景的鲁棒性。 |
| **[20] SemFormer: Semantic Guided Activation Transformer for Weakly Supervised Semantic Segmentation** | 弱监督语义分割 | 采用 **Class‑Aware AutoEncoder** 生成类嵌入，四种损失（前景、背景、抑制、补全）共同引导 **CAM** 生成，取得 **74.3 % mIoU**（PASCAL VOC）。 | 只使用图像级标签，显著提升 WSSS 基准。 |
| **[11] End-to-End Multimodal Representation Learning for Video Dialog** | 视频对话（AVSD） | 将 **3D‑CNN** 与 **Transformer** 融合成统一视觉编码器，端到端联合学习视频、文本、音频；显著提升生成与检索两项指标。 | 使用 AVSD 数据集，提出视觉特征强化的消融实验。 |
| **[25] TAMFormer: Multi-Modal Transformer with Learned Attention Mask for Early Intent Prediction** | 行人早期意图预测 | 引入 **Temporal Adaptive Mask Transformer**，在多模态（视觉+运动）特征上学习注意力遮罩，以区分不同时间尺度的依赖；在多个基准提升不同提前时间的准确率。 | 采用基准（PIE、JAAD）进行时间‑提前性能评估。 |
| **[38] Fast and Efficient Scene Categorization for Autonomous Driving using VAEs** | 场景分类（Rural/Urban/Suburban） | 采用 **Variational Auto‑Encoder** 学习全局低维 **latent 向量**（128 维），直接用作紧凑描述符；在季节/光照变化下仍保持高精度。 | 通过公开城市驾驶数据集验证鲁棒性。 |

**共性**：  
- **查询/提示机制**（如 semantic detector queries、attention mask）成为提升跨任务适应性的核心。  
- **解释性**（注意力分布、latent 语义）被用于 **不确定性评估** 与 **早期决策**。  
- **多模态融合** 趋向统一端到端训练，而非单独的特征拼接。

---

### 2. 模型鲁棒性与安全（对抗、DeepFake）

| 论文 | 任务 | 关键技术 | 实验结果 |
|------|------|----------|----------|
| **[4] Adversarially Robust Medical Classification via Attentive Convolutional Neural Networks** | 医学图像分类 | 在 CNN 中加入 **注意力模块** 作为防御；对常见攻击（FGSM、PGD）提升 **鲁棒精度** 最多 **+16 %**，极端情况下 **+2700 %**。 | 在公开医学数据集（如 CheXpert）上评测。 |
| **[5] Improving Adversarial Robustness via Joint Classification and Multiple Explicit Detection Classes** | 证式鲁棒分类 | 将 **多显式 abstain 类** 引入鲁棒框架；提出 **正则化 + 训练策略** 防止 **模型退化**；在多个 abstain 类数目下均超越 SOTA。 | 在 CIFAR‑10‑C、ImageNet‑A 上对比。 |
| **[44] Improving Adversarial Robustness with Self‑Paced Hard‑Class Pair Reweighting** | 对抗训练 | 通过 **硬类对（hard‑class pair）** 重新加权，实现 **自适应难度提升**；加入 **hard‑class consistency** 项后在多数攻击上领先。 | 在 CIFAR‑10、CIFAR‑100 上的白盒/黑盒攻击实验。 |
| **[6] Implicit Identity Leakage: The Stumbling Block to Improving Deepfake Detection Generalization** | DeepFake 检测 | 发现 **身份信息泄露**（模型隐式学习人脸 ID）导致跨数据集泛化差；提出 **ID‑unaware Deepfake Detection Model (CADDM)**，去除身份特征，显著提升 **跨数据集** 表现。 | 在 FaceForensics++、Celeb-DF 等基准上取得 SOTA。 |
| **[33] Anisotropic multiresolution analyses for deepfake detection** | DeepFake 检测 | 使用 **全分离小波** 与 **多波小波**（anisotropic）提取频域特征，喂入普通 CNN，提升检测精度；对比传统 isotropic DCT/WT 方法。 | 在 DeepFakeDetection 数据集上取得最高准确率。 |
| **[15] Towards the Detection of Diffusion Model Deepfakes** | Diffusion‑generated 伪造检测 | 实验证明 **GAN 检测器** 对 Diffusion 生成图像失效；重新训练后几乎 **完美检测**，且能迁移到 GAN。指出 **缺少网格状频率伪影** 与 **高频低估** 为主要区别。 | 在 Stable Diffusion、DDPM 生成数据上进行实验。 |

**共性**：  
- **注意力/结构化输出**（如注意力模块、多个 abstain 类）被系统性用于提升对抗鲁棒性。  
- 对 **深伪造** 的防御不仅依赖模型本身，还深挖 **频域特征** 与 **身份信息泄露** 两类根本原因。  
- 多数工作提供 **公开代码**，表明该方向已进入可复现的实用阶段。

---

### 3. 高效/轻量化与无数据/少样本学习

| 论文 | 目标 | 创新方法 | 关键成果 |
|------|------|----------|----------|
| **[2] Zero-Shot Learning of a Conditional Generative Adversarial Network for Data‑Free Network Quantization** | 数据无关量化 | **ZS‑CGAN**：仅利用**预训练分类模型的 BN 统计**生成标记合成样本；实现 **ResNet / MobileNet** 在 ImageNet 上的 **无数据** 量化，精度损失极小。 | 达到 SOTA data‑free 量化。 |
| **[7] PredNAS: A Universal and Sample Efficient Neural Architecture Search Framework** | NAS | 将 **性能预测器** 直接梯度上升；仅 **<100** 训练样本即可在 NAS‑Bench‑201/301 上夺冠；在 ImageNet 上以 **RegNet** 为基线，发现 **YOLOX‑like** 架构在 FLOPs 限制下竞争。 | 证明 **预测式 NAS** 的通用性与样本效率。 |
| **[13] Compressing And Debiasing Vision‑Language Pre‑Trained Models for Visual Question Answering** | VLP 压缩 + 去偏 | 同时搜索 **稀疏子网络**（压缩）与 **去偏**（对抗偏置学习），对不同模态模块分配稀疏度；在 VQA‑CP v2、VQA‑VS 上保持 **OOD** 性能且参数大幅下降。 | 把 **压缩** 与 **去偏** 合二为一的首例。 |
| **[10] SimpleDG: Simple Domain Generalization Baseline without Bells and Whistles** | 域泛化 | 基于 **ERM** 的 **SimpleDG**，加入 **数据增强 + BN 统计调节** 等轻量技巧，夺得 **NICO Challenge 2022** 双赛道第二。 | 证实 **简单基线** 仍具竞争力。 |
| **[28] Decoupled Mixup for Generalized Visual Recognition** | OOD 视觉识别 | 将图像 **分为判别区域 & 噪声区域**，在 Mixup 时**异构组合**两类区域；在 **频域 / 上下文** 两层实现解耦，显著提升 NICO OOD 基准。 | 在 NICO Challenge 赛道 1/2 中分别取得 **85.76 % / 79.92 %**。 |
| **[29] M³ViT: Mixture‑of‑Experts Vision Transformer for Efficient Multi‑task Learning with Model‑Accelerator Co‑design** | 多任务学习 & 硬件协同 | 在 ViT 中植入 **MoE** 层，仅激活 **任务专属专家**；硬件层面提出 **计算重排**，实现 **0 % 额外切换开销**，在 FPGA 上 FLOPs 降 88 %，能效提升 9.23 ×。 | 开创 **模型‑加速器协同** 的多任务部署范式。 |
| **[31] Streaming Radiance Fields for 3D Video Synthesis** | 动态新视图合成 | **显式网格 + 按帧增量差分模型**，每帧仅训练 **细粒度差分**，并使用 **模型差分压缩**；训练速率 **15 s/帧**，渲染质量媲美隐式 NeRF。 | 解决 **实时 3D 视频** 的训练瓶颈。 |
| **[38] Fast and Efficient Scene Categorization for Autonomous Driving using VAEs** | 场景分类 | **VAE** 生成 128‑维全局描述符，几乎即时（ms 级）计算，抗季节/光照变化。 | 为 **边缘/嵌入式** 场景感知提供轻量方案。 |
| **[47] A deep scalable neural architecture for soil properties estimation from spectral information** | 高光谱土壤属性回归 | **自适应深层网络** 同时预测多变量、自动 **谱段重要性追踪**；在 LUCAS 与 PRISMA 模拟数据上超越 SOTA。 | 展示 **多任务+解释性** 的高光谱回归新框架。 |

**共性**：  
- **零/少样本** 仍是突破硬件限制的关键手段（ZS‑CGAN、PredNAS）。  
- **稀疏化 + 多任务**（M³ViT、Compress‑Robust‑VQA）把模型容量与应用场景紧耦合，兼顾 **压缩** 与 **功能**。  
- **数据增强** 与 **Mixup 解耦** 被证明是 **域泛化** 与 **OOD** 能力的强效提升器。

---

### 4. 多模态对齐与跨模态检索

| 论文 | 多模态类型 | 方法亮点 | 评测 |
|------|------------|----------|
