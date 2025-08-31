# 2025-08-30 · cs.CV · Part 1/1

> 论文数：38 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑08‑30 cs.CV 研究动态报告  

## Ⅰ．总体概览  
本日收录 **38 篇** 计算机视觉（cs.CV）论文，涵盖 **视觉语言模型（VLM）强化与高效推理、跨模态医学/遥感应用、视频理解与交互、生成/增强技术、知识蒸馏与参数高效微调、三维/点云几何处理、隐私安全与防御** 等七大热点方向。整体趋势表现为：

1. **VLM 与少样本/单域泛化深度融合**：语言信息被显式用于信息增益、目标对齐、目标域语义注入，实现了跨域、跨任务的显著提升。  
2. **大模型推理加速成为必然**：Token‑pruning、Pyramid Token Merging、KV‑Cache Compression 等轻量化技巧在 LLaVA、InternVL、LightVLM 等模型上实现 **>2×** 加速且几乎不损失精度。  
3. **同态加密与对抗防御进入实用阶段**：首个端到端同态加密人脸识别系统（CryptoFace）与基于激活 steering + Preference Optimization 的安全防御（SPO‑VLM）展示了在保持模型功能的前提下提供 **可证明的隐私安全**。  
4. **跨模态知识蒸馏与多模态数据集建设快速增长**：从 3D LiDAR → 2D 图像、医学影像 → 文本、视频 → EEG 的跨模态蒸馏方案频出，配套公开数据集（Head‑Neck CT/​PET、BrainFM、AQFusionNet、Video2EEG）为后续研究提供了高质量基准。  
5. **生成模型的可控性与效率双驱动**：利用 Diffusion Transformer 专家混合（Face‑MoGLE）或噪声级 CutMix（NoiseCutMix）实现 **高保真、属性可控的图像生成**，并通过 **Lookup‑Table 蒸馏**（LUT‑Fuse）实现实时红外‑可见图像融合。  

以下按照研究热点对每篇工作进行**结构化阐释**，兼顾 **技术细节、实验验证、应用场景**，并在每个热点末给出**代表性工作**、**新颖方法**与**值得关注的趋势**。

---

## Ⅱ．热点方向一：视觉语言模型（VLM）强化与高效推理  

| 序号 | 论文标题 | 关键技术 | 任务/场景 | 实验/效果 |
|------|----------|----------|-----------|-----------|
| **[1]** | **Language‑Aware Information Maximization for Transductive Few‑Shot CLIP (LIMO)** | **LIMO loss**：① 视觉‑文本互信息最大化 ② KL‑约束拉回至 zero‑shot ③ 标注 shots 的交叉熵；结合 **PEFT**（Adapter / LoRA）仅微调少量参数 | **Transductive few‑shot 图像分类**（基于 CLIP） | 在 5‑shot/10‑shot 多个基准上 **领先最新 transductive 方法 10%+**，且对比 **inductive** 基线提升显著。 |
| **[6]** | **Target‑Oriented Single Domain Generalization (TO‑SDG) + STAR** | **STAR**：利用 CLIP 文本嵌入构建 **target‑anchored subspace**，光谱投影保留目标对齐方向；**Vision‑Language Distillation** 把 backbone 对齐到 CLIP 语义几何；Feature‑Mixup 促进平滑过渡 | **单源域分类/检测**，仅提供 **目标部署域的文字描述**（不含数据） | 在 **DomainBed** 系列的 8+ 数据集上，对比最强 SDG 方法提升 **4‑7%**，验证“少量文字元信息”有效提升泛化。 |
| **[3]** | **TrimTokenator: Adaptive Visual Token Pruning for Large Multimodal Models** | **互信息‑驱动 token pruning**：① 删除与文本语义不对齐的视觉 token；② 用 **期望成对距离最大化** 去除冗余视觉 token（贪心求解） | **大型 Multimodal Models（LLaVA‑1.5‑7B、LLaVA‑NEXT‑7B）推理** | 视觉 token **削减 88.9%**，推理速度提升 **56.7%**，性能下降 < 1%。 |
| **[21]** | **LightVLM: Accelerating Large Multimodal Models with Pyramid Token Merging and KV Cache Compression** | **Pyramid Token Merging**：层级递进合并 token；**KV‑Cache Compression**：删减不活跃缓存；两阶段同步加速 | **通用 VLM（InternVL2.5‑26B 等）推理**，特别是长文本生成（4096 token） | 保留 **35%** 图像 token→性能 100%；保留 **3%** token→性能 98%；**吞吐量提升 2.02×，prefill 时间 3.65×**，长生成加速 3.21×。 |
| **[12]** | **Activation Steering Meets Preference Optimization: Defense Against Jailbreaks in VLMs (SPO‑VLM)** | 两阶段防御：① **Layer‑wise steering vectors** 自动算出抑制有害激活；② **Sequence‑level Preference Optimization**（基于毒性评估 + 视觉‑一致性奖励）微调策略 | **VLM 对抗攻击（jailbreak）防御** | 在多种 jailbreak 攻击上 **安全性提升 >30%**，同时在 Image‑Captioning、VQA 上 **保持原有准确率**。 |
| **[4]** | **CryptoFace: End‑to‑End Encrypted Face Recognition** | **全同态加密（FHE）** 前向；**浅层 Patch‑CNN** 降低乘法深度；**并行 FHE 评估** 降低延迟 | **人脸特征提取 & 匹配全加密**（不泄露原始图像/特征） | 在 LFW、MegaFace 上 **准确率超 96%**，推理延迟比传统 FHE 方法 **降低 40%**，实现实用化首例。 |
| **[11]** | **Two Causes, Not One: Rethinking Omission and Fabrication Hallucinations in MLLMs** | **Visual‑Semantic Attention Potential Field**：解释 omission 与 fabrication 的根本差异；提出 **VPFC** 插件，专门抑制 omission 而不触发 fabrication | **多模态 LLM 对象幻觉抑制** | 在 **MM‑VChat、MiniGPT‑4** 等基准上 omission 降低 **≈20%**，fabrication 变化不显著。 |

### 代表性工作  
- **LIMO**（[1]）展示了 **信息论 + PEFT** 在 transductive few‑shot CLIP 中的强大潜力。  
- **LightVLM**（[21]）提供了 **训练‑free、统一的 token‑&‑KV 加速框架**，已在 26B 大模型上实现“更快的巨型模型”。  
- **SPO‑VLM**（[12]）首次将 **激活 steering 与序列级偏好优化** 结合，构建可扩展的安全防御体系。

### 新颖方法与概念  
- **Language‑aware Mutual Information Maximization**（LIMO）  
- **Target‑Anchored Spectral Alignment**（STAR）  
- **Mutual‑Information‑based Visual Token Pruning**（TrimTokenator）  
- **Pyramid Token Merging + KV‑Cache Compression**（LightVLM）  
- **Visual‑Semantic Attention Potential Field**（VPFC）  

### 值得关注的趋势  
1. **语言信息被系统化用于提升视觉模型的少样本、跨域能力**；未来可能出现 **“语言‑驱动的自适应微调”** 方案。  
2. **推理加速与安全防御同步发展**：轻量化 token 处理与同态加密/激活 steering 成为工业落地的关键技术。  
3. **PEFT 与信息‑约束损失的结合**（如 LIMO）有望成为 **Transductive 与 Semi‑Supervised** 场景的标准工具。  

---

## Ⅲ．热点方向二：多模态模型在专业领域的鲁棒应用  

| 序号 | 论文标题 | 关键技术 | 任务/场景 | 实验/效果 |
|------|----------|----------|-----------|-----------|
| **[2]** | **MorphGen: Morphology‑Guided Representation Learning for Robust Single‑Domain Generalization in Histopathological Cancer Classification** | **监督式对比学习 + 核心‑mask 对齐**；加入 **Stochastic Weight Averaging** 追求平坦最小；利用 **核形分割掩码** 对齐特征 | **全切片图像（WSI）癌症分类**，单域跨机构 | 在 **Panda、Camelyon** 多机构数据上，OODS accuracy 提升 **~12%**，对抗噪声/攻击鲁棒性显著提升。 |
| **[10]** | **A Multimodal and Multi‑centric Head and Neck Cancer Dataset for Segmentation, Diagnosis and Outcome Prediction** | **1123 例 PET/CT 多中心配套数据**；提供 **分割、HPV 状态、复发预测** 基准 | **放疗 & 预后建模** | 基准 UNet、SegResNet 在 **GTVp segmentation Dice 0.78**；HPV 分类 AUC 0.85；提供首个公开多中心 head‑neck 数据。 |
| **[32]** | **BrainFM: A Modality‑agnostic Multi‑task Foundation Model for Human Brain Imaging** | **“mild‑to‑severe” intra‑subject 生成 + “real‑synth” mix‑up**；统一 **5 大任务**（合成、分割、距离、bias、配准） | **全模态脑影像（CT/MR）**通用模型 | 在 **11** 个公开数据集上，所有任务 **≥3%** 超前最强专用模型；对未见对比度、分辨率均保持稳健。 |
| **[18]** | **Double‑Constraint Diffusion Model with Nuclear Regularization for Ultra‑low‑dose PET Reconstruction** | **冻结预训练 Diffusion + 两层约束（Nuclear Transformer Constraint + Encoding Nexus Constraint）**；核范数低秩正则 | **超低剂量 PET 重建**（≤1% 原剂量） | 在 UDPET 与临床数据上，**PSNR 提升 2.1 dB**，对未知剂量因子 **泛化保持 0.95**。 |
| **[34]** | **DGL‑RSIS: Decoupling Global Spatial Context and Local Class Semantics for Training‑Free Remote Sensing Image Segmentation** | **GLD**：文本 token→局部+全局；**LVTA / GVTA** 双向视觉‑语言对齐；**Zero‑training** 利用 CLIP 自然语言能力 | **RS 场景的开放词汇分割 & 参考表达分割** | 在 **iSAID (OVSS)**、**RRSIS‑D (RES)** 上分别超 **4% / 5%**，且不需任何 RS‑Domain 训练。 |
| **[29]** | **TRUST: Token‑driven Ultrasound Style Transfer for Cross‑Device Adaptation** | **Token‑driven dual‑stream**：数据视角‑模型视角选取最优 target tokens；**行为镜像损失** + **Aux‑Prompt** | **跨设备超声图像风格迁移**（提升下游任务） | 在 3 种设备的超声数据集上，后续分类准确率提升 **6‑9%**，视觉质量指标（SSIM）提升 **0.12**。 |
| **[35]** | **Towards Methane Detection Onboard Satellites** | **Unorthorectified Data‑Oriented Supervision (UnorthoDOS)**；直接在未纠正几何的高光谱上训练 | **卫星甲烷 plume 检测** | 在 EMIT 数据上，未校正模型 **F1 0.81** 与 正交化基线 **0.80** 持平，且推理成本降低 **≈30%**。 |
| **[7]** | **AQFusionNet: Multimodal Deep Learning for Air Quality Index Prediction with Imagery and Sensor Data** | **轻量 CNN（MobileNetV2/ResNet18/EfficientNet‑B0）** 与传感器特征融合 | **边缘设备 AQI 预测**（印度、尼泊尔 8k+ 样本） | **分类准确率 92.02%，RMSE 7.70**；相较单模态提升 **18.5%**，模型体积 < 15 MB，
