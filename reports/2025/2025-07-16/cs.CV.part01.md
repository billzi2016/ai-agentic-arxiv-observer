# 2025-07-16 · cs.CV · Part 1/1

> 论文数：88 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑07‑16 计算机视觉（cs.CV）每日研究动态报告**  
（共 88 篇论文，全文基于摘要原文，未进行任何捏造或推断）

---

## Ⅰ. 引言  

今天的 arXiv 计算机视觉板块呈现出高度多样化的研究热点：从 **跨域/跨场景对应、少样本开放集学习** 到 **视觉‑语言多模态对齐、生成模型安全**，再到 **语义分割与域自适应、事件相机低光重建**，以及 **3D 重建‑定位、医疗影像、自动驾驶感知与预测**。与此同时，**模型可解释性、数据所有权保护、边缘‑云协同推理** 等实用性议题也获得大量关注。以下报告按主题对所有工作进行归类、核心贡献、技术要点以及可能的研究趋势进行系统梳理，力求为非专业读者提供易懂的科普解释，亦为专业研究者呈现完整的技术细节。

---

## Ⅱ. 热点方向与代表性工作  

### 1. 跨域 / 跨场景对应与匹配  
| 论文 | 核心贡献 | 方法亮点 | 实验场景 |
|------|----------|----------|----------|
| **CorrMoE** | 提出 **CorrMoE** 框架，用于在跨场景、跨域环境下对稠密匹配进行可靠裁剪。 | - **De‑stylization Dual Branch**：对隐式/显式图特征进行风格混合，削弱域特定的视觉干扰。<br>- **Bi‑Fusion Mixture‑of‑Experts**：线性复杂度的注意力与动态专家路由，实现多视角特征的自适应融合。 | 在多套基准（如 ScanNet、HPatches 等）上实现了超越 SOTA 的对应精度与泛化能力。 |

**技术解读**：在传统对应裁剪中，模型往往假设所有图像来自同一视觉域；CorrMoE 通过“去风格化”把不同域的特征拉到共享空间，再用稀疏路由的专家网络动态挑选最合适的特征视角，从而在光照、纹理甚至不同场景结构差异大的情况下仍保持稳健。

### 2. 少样本与开放集学习  
| 论文 | 核心贡献 | 方法亮点 | 实验场景 |
|------|----------|----------|----------|
| **ProtoConNet** | 在 **Open‑Set Few‑Shot** 分类中引入原型增强与对齐，显著提升对未知类别的辨识。 | - **Clustering‑based Data Selection (CDS)**：在少量标注中挖掘多样化模式并保留核心特征。<br>- **Contextual‑enhanced Semantic Refinement (CSR)**：构建上下文字典，把背景信息注入图像特征，降低对上下文的错误关联。<br>- **Prototypical Alignment (PA)**：把图像特征对齐至类原型，放大已知/未知类间距离。 | 在两个公开 few‑shot 数据集上均实现了对比方法的显著优势。 |

**技术解读**：传统 few‑shot 只关注单张图像的视觉信息，ProtoConNet 通过把同类背景信息聚合进“原型”，形成更具判别性的特征空间，使模型在面对未知类别时不易被噪声背景所误导。

### 3. 视觉‑语言多模态对齐与安全  
| 论文 | 核心贡献 | 方法亮点 | 实验场景 |
|------|----------|----------|----------|
| **GRACE** | 通过 **Granular Representation Alignment** 实现细粒度跨模态情感特征对齐，提升动态表情识别。 | - **CATE** 生成情感‑aware 文本描述（粗到细的情感文本增强）。<br>- **Motion‑difference weighting** 对不相关面部动态降权。<br>- **Entropy‑regularized Optimal Transport** 在 token 级别对文本‑视觉特征做最优传输对齐。 | 在三个动态表情基准上取得 UAR 与 WAR 两项指标 SOTA。 |
| **LG‑CAV‑MAE** | 首次将预训练文本编码器接入 **Audio‑Visual Masked AutoEncoder**，实现跨三模态的对比学习。 | - 自动生成 **Audio‑Visual‑Text Triplets**：先用图像字幕模型产生帧级字幕，再用 CLAP 过滤音频‑文本对齐度。<br>- 将三模态共同隐藏‑重建任务转化为对比学习，提升表示质量。 | 在音视检索、音视分类上分别提升 Recall@10 +5.6% 与分类 +3.2%。 |
| **Watch, Listen, Understand, Mislead** | 构建 **SVMA** 数据集并提出 **ChimeraBreak** 攻击，实现对短视频 MLLM 的三模态安全评估。 | - 人工合成的视觉、听觉、语义三模态对抗样本。<br>- 使用 LLM‑as‑judge 对攻击成功率进行量化。 | 在多种最先进的 MLLM 上暴露出显著的安全缺陷，ASR 高达 70%+。 |
| **Hyperphantasia** | 发布首个评估 **多模态大语言模型（MLLM）** 心理可视化能力的合成基准。 | - 四类谜题、三难度层级、程序化生成，覆盖内部想象、空间推理等认知任务。<br>- 除基准评测外，还探索 RL 提升可视化能力的可能性。 | 结果显示人类与现有 MLLM 之间仍有巨大差距，凸显可视化仍是开放挑战。 |

**技术解读**：这几篇工作共同呈现了 **多模态对齐** 趋势：从细粒度情感文本‑视觉匹配（GRACE），到三模态隐藏‑重建协同学习（LG‑CAV‑MAE），再到对抗安全评估（SVMA）以及对模型内部可视化能力的全新测评（Hyperphantasia）。它们表明模型不仅要在单模态上表现好，更需要 **跨模态、跨任务、跨安全** 的全方位鲁棒性。

### 4. 语义分割、域自适应与测试时适配  
| 论文 | 核心贡献 | 方法亮点 | 实验场景 |
|------|----------|----------|----------|
| **Spatial Frequency Modulation (SFM)** | 引入 **Spatial Frequency Modulation** 对高频特征进行调制‑解调，消除下采样导致的失真。 | - **Adaptive Resampling (ARS)** 把高频信号首次上采样降频再下采样。<br>- **Multi‑Scale Adaptive Upsampling (MSAU)** 在上采样阶段非均匀恢复细节。 | 在多种分割、检测、分类任务上均验证了细节保留与别的框架兼容性。 |
| **PPAR**（Prototypical Progressive Alignment and Reweighting） | 用 **CLIP** 生成文本‑视觉原型并进行 **渐进对齐 + 重加权**，提升跨域分割泛化。 | - **Original Text Prototype (OTP)** 与 **Visual Text Prototype (VTP)** 双原型。<br>- **Progressive Alignment** 按难度逐层对齐，避免一次性跨域冲击。<br>- **Prototypical Reweighting** 根据源样本可靠性调节贡献，抑制负迁移。 | 在 GTA5 → Cityscapes、SYNTHIA → Cityscapes 等多组基准中实现 SOTA。 |
| **MaskTwins** | 将 **Mask‑based Complementary Masks** 视为稀疏信号重构，理论证明其提取域不变特征的优势。 | - 在 UDA 训练中直接加入 **双向掩码一致性**，不需要独立预训练。<br>- 自动估计掩码互补性，实现端到端跨域分割。 | 在自然图像与生物显微图像两类领域中均超越已有 UDA 方法。 |
| **GS‑Bias** | 为 Vision‑Language Model 的 **单图测试时适配（TTA）** 设计 **全局‑空间偏置学习器**。 | - **全局 bias** 学习多视图一致的语义向量；<br>- **空间 bias** 学习局部区域的语义一致性。<br>- 只在 logits 上加偏置，无需完整反向传播，显著降低显存占用。 | 在 15 个零样本/跨域基准上仅用 6.5% 的 TPT 显存即可获得更高准确率。 |
| **FDAM**（Frequency‑Dynamic Attention Modulation） | 从电路理论出发，对 Vision Transformer 的频率响应进行可插拔调制。 | - **Attention Inversion (AttInv)** 产生高通滤波并与低通注意力融合。<br>- **Frequency Dynamic Scaling (FreqScale)** 动态加权不同频段特征。 | 在 SegFormer、DeiT、MaskDINO 等多模型上均提升语义分割、目标检测、实例分割等任务；在遥感检测上实现单尺度 SOTA。 |
| **SS‑DC**（Spatial‑Spectral Decoupling & Coupling） | 对 **RGB→IR** 跨模态目标检测做 **频谱解耦‑耦合** 处理。 | - **SAID** 在频谱层面把域不变（DI）和域特定（DS）特征解耦。<br>- **Filter‑bank** 以及 **自蒸馏解耦损失** 提高频谱分离度。<br>- **Spatial‑Spectral Coupling** 把 DI 特征金字塔化并注入 DS 信息。 | 在 FLIR‑ADAS 及其他 RGB‑IR 数据集上显著提升检测精度。 |
| **Dual form Complementary Masking**（MaskTwins 已覆盖） | 同上，补充说明其 **稀疏信号重构** 理论基础。 |

**技术解读**：这些工作共同围绕 **“如何在保持高分辨率细节的同时提升跨域、跨场景的鲁棒性”** 展开。  
- **SFM** 在采样层面直接对高频做调制，防止信息别丢失。  
- **PPAR**、**MaskTwins**、**GS‑Bias**、**FDAM** 则在 **特征空间层面** 引入 **原型、混合掩码、偏置、频率调制** 等机制
