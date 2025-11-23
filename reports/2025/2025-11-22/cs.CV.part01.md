# 2025-11-22 · cs.CV · Part 1/1

> 论文数：68 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑11‑22 cs.CV 每日研究动态报告  

## Ⅰ 总体概览  

2025 年 11 月 22 日的 **Computer Vision (cs.CV)** 区块共收录 **68 篇** 论文，研究热点集中在以下八大方向：

| 序号 | 热点方向 | 涉及篇数（≈） | 关键技术关键词 |
|------|----------|---------------|----------------|
| A | 多模态视觉‑语言模型（VLM/MLLM）的高效推理与可解释性 | 12 | Mixture‑of‑Experts、Token‑Pruning、Adaptive Width/Depth、Bias Subspace、Prompt‑MoE |
| B | 文档视觉问答（DocVQA）与可解释推理 | 2 | Graph‑Augmented Reasoning、Memory‑Guided Protection、Agentic Tool‑Orchestration |
| C | 3D 场景表示与新视角合成（Gaussian Splatting、NeRF、城市‑规模生成） | 6 | Gaussian Splatting、Frequency‑Adaptive Sharpness、Spatial Graph、Agentic Framework |
| D | 跨模态生成与个性化（Articulated 3D、Text‑to‑Image、视频规划） | 6 | Flow‑Matching、Negative‑Attention、Semantic Planner、Data‑Model Co‑Design |
| E | 数据蒸馏 / 小样本学习（Dataset Distillation、长尾软标签） | 3 | Decoupled Audio‑Visual Distillation、Soft‑Label Alignment、Distribution Matching |
| F | 多模态检测与跟踪（Re‑ID、RGB‑T、Object Re‑ID） | 7 | Prototype Collaboration、Selective Interaction、Deformable Alignment、Global‑Local Alignment |
| G | 医学与科学图像分析（分割、域适应、天文、癌症诊断） | 9 | Hierarchical CNN‑Mamba, SFUDA, Unfold‑LDM, Wavelet‑Mamba, Self‑Supervised MRI |
| H | 视频伪造检测、评估与合成基准 | 4 | Multimodal Forgery Learning, Diffusion Video Generation, Synthetic Benchmark (Pistachio) |
| I | 其它创新（Spherical Front‑end、MLIR Transform、可解释医学分类等） | 5 | Rotation‑Equivariant Convolution, SConvTransform, Explainable Malaria, Large‑Scale 4K Diffusion |

下面对每个方向进行**细致的论文梳理**，在每篇论文中列出：

1. **核心贡献**（创新点）  
2. **技术要点**（模型/方法、关键模块）  
3. **任务场景 / 应用**  
4. **实验结果概述**（数据集、指标提升）  

> 为了保证信息真实性，所有阐述均严格依据摘要原文。若摘要未提供定量数值，则仅描述相对改进或“显著提升”。  

---

## Ⅱ 热点方向 A：多模态视觉‑语言模型的高效推理与可解释性  

### 1. **FastMMoE** – *Accelerating Multimodal Large Language Models through Dynamic Expert Activation and Routing‑Aware Token Pruning*  

| 内容 | 说明 |
|------|------|
| **创新** | ① **专家激活削减**：针对视觉 token，动态关闭不必要的 MoE expert；② **路由感知 token 剪枝**：利用相似的路由概率分布发现并剔除冗余视觉 token。 |
| **方法** | 训练‑免费的 **FastMMoE** 框架，对已有 MoE‑MLLM（如 **DeepSeek‑VL2、InternVL3.5**）进行后处理。 |
| **任务** | 多模态大模型的推理加速，尤其在高分辨率视觉输入下的 FLOPs 与延迟瓶颈。 |
| **实验** | 在上述两大 MoE‑MLLM 上实现 **FLOPs 下降至 45 %**（最高 55 %）的同时，仅损失 **≈ 4.5 %** 的原始性能； consistently 超过 **FastV**、**SparseVLM** 等稠密模型裁剪基线。 |

---

### 2. **Test‑Time Temporal Sampling (T3S)** – *Training‑free inference wrapper for efficient long‑video understanding*  

| 内容 | 说明 |
|------|------|
| **创新** | 在推理阶段生成 **多段短子序列**（每段长度比例 α<sub>i</sub>），一次前向即可并行处理全部子序列，显著降低自注意力的二次复杂度 **O(∑α<sub>i</sub>² L²)**。 |
| **方法** | **Plug‑and‑play**，无需模型结构改动或微调；可直接封装在任意预训练 MLLM（如 **InternVL3.5**）上。 |
| **任务** | 长视频问答、视频摘要等需要 **全局视觉覆盖** 的下游任务。 |
| **实验** | 在长视频基准上提升 **准确率最高 +3.1 %**，首 token 延迟缩短 **2.04×**，对算力友好。 |

---

### 3. **AdaPerceiver** – *Transformers with Adaptive Width, Depth, and Tokens*  

| 内容 | 说明 |
|------|------|
| **创新** | 同时支持 **深度、宽度、Token 数** 三维自适应；通过 **联合训练策略** 保证在任意子配置下性能不降。 |
| **实验** | 在 ImageNet‑1K 上 **85.4 %** 的 Top‑1 精度，吞吐量提升 **36 %**（相较 FlexiViT‑L）；在语义分割和深度估计上使用 **~26×** 更少的 encoder FLOPs 仍可匹配 **ViT‑H/14**。 |
| **意义** | 为在资源受限设备上动态调度算力提供“一体化”方案。 |

---

### 4. **Bias Is a Subspace, Not a Coordinate** – *Geometric Rethinking of Post‑hoc Debiasing in Vision‑Language Models*  

| 内容 | 说明 |
|------|------|
| **创新** | 将偏差视作 **线性子空间** 而非单点坐标；提出 **Subspace Projection Debiasing (SPD)**，在保持语义的同时剔除整条可解码的偏差子空间。 |
| **实验** | 在零样本分类、文本‑图像检索、图像生成四个任务中，实现 **18.5 %** 的公平性指标提升，且 **性能损失极小**（相较最优基线）。 |
| **影响** | 为 VLM 的伦理治理提供了更稳健、跨数据集的去偏方法。 |

---

### 5. **PromptMoE** – *Generalizable Zero‑Shot Anomaly Detection via Visually‑Guided Prompt Mixtures*  

| 内容 | 说明 |
|------|------|
| **创新** | 将 **Prompt** 视为 **Mixture‑of‑Experts**：学习一组 **专家 Prompt**（语义原语），并通过 **视觉引导的稀疏门控** 动态组合生成实例专属 Prompt。 |
| **优势** | 兼顾 **多样性**（不同异常类型）与 **泛化**（跨 15 条工业/医学数据集），克服单一 Prompt 的表达瓶颈。 |
| **实验** | 在所有基准上均刷新 SOTA，尤其在 **异常定位 IoU** 上提升 **≈ 7 %**。 |

---

### 6. **Multi‑speaker Attention Alignment** – *Improving MLLM Social Interaction via Dynamic Cross‑modal Attention Bias*  

| 内容 | 说明 |
|------|------|
| **问题** | 多说话人场景中视觉‑语言 token 的跨模态注意力极弱，导致社交推理不佳。 |
| **方案** | (i) **动态 Head 选取** 找出最负责 grounding 的注意力头；(ii) **自适应社交注意力偏置** 基于说话人位置信息注入到注意力得分中。 |
| **实验** | 在 **LLaVA‑NeXT‑Video、Qwen2.5‑VL、InternVL3** 上的 TVQA+、MMSI、OnlineMMSI 四项社交任务均取得 **SOTA**；可视化证明注意力被显著聚焦在说话人对应区域。 |

---

### 7. **VITAL** – *Vision‑Encoder‑centered Pre‑training for Visual Quality Assessment LMMs*  

| 内容 | 说明 |
|------|------|
| **创新** | ① 构建 **4.5 M+ VL 对**（最大至今的 VQualA 数据集）；② **多任务预训练** 同时提升 **量化评分** 与 **质量解释** 能力；③ **解码器轻量 warm‑up**（< 1/1000 预训练数据）即可匹配完整微调。 |
| **实验** | 在多个 VQA / VQC 基准上实现 **显著的 zero‑shot** 性能，证明 **视觉编码器** 的中心化预训练能够高效迁移。 |

---

### 8. **Versatile Recompression‑Aware Perceptual SR (VRPSR)**  

| 内容 | 说明 |
|------|------|
| **创新** | 将 **压缩** 视作 **条件文本‑to‑image 生成**，使用 **预训练扩散模型** 作为通用 **codec‑simulator**；从感知 SR 角度出发，直接在 **压缩后** 优化 SR，避免后处理失真。 |
| **实验** | 在 H.264/H.265/H.266 单图压缩场景下实现 **10 %‑40 %** 的比特率节省；兼容 **Real‑ESRGAN** 与 **S3Diff**。 |

---

### 9. **UltraFlux** – *Data‑Model Co‑Design for Native 4K Text‑to‑Image Generation*  

| 内容 | 说明 |
|------|------|
| **创新** | (i) **Resonance 2D RoPE + YaRN**‑式位置编码适配 4K 超大窗口；(ii) **非对抗 VAE** 后训练提升 4K 重构；(iii) **SNR‑Aware Huber Wavelet** 损失平衡时序/频率梯度；(iv) **阶段式美学 Curriculum** 把高美学监督聚焦在高噪声步。 |
| **数据** | **MultiAspect‑4K‑1M**（100 万张 4K 多纵横比图像 + 双语描述 + 质量元信息）。 |
| **实验** | 在 **Aesthetic‑Eval@4096** 与多纵横比 4K 生成基准上，全面超越现有开源 DiT 系列，在 **细节保真度、审美分数、文本对齐** 上均有 **+8 %~+15 %** 提升。 |

---

### 10. **FeRA** – *Frequency‑Energy Constrained Routing for Effective Diffusion Adaptation Fine‑Tuning*  

| 内容 | 说明 |
|------|------|
| **创新** | 将 **扩散模型的去噪过程** 视为 **频率能量递进**；提出 **频率能量指示器**、**软频率路由**（多专家适配器）以及 **能量一致性正则**，在 **训练 / 推理** 两端都依据 **潜在频段能量** 动态路由。 |
| **优势** | 与常规 LoRA / Prompt‑tuning 相比，适配过程更 **平稳**、对 **高分辨率/多尺度** 任务更友好。 |

---

## Ⅲ 热点方向 B：文档视觉问答（DocVQA）与可解释推理  

### 1. **MGA‑VQA** – *Secure and Interpretable Graph‑Augmented Visual Question Answering*  

| 内容 | 说明 |
|------|------|
| **创新** | (i) **Token‑level 编码** + **空间图推理** ⇒ 明确捕获文档的 **空间关系**；(ii) **Memory‑augmented inference** 为多跳推理提供结构化记忆；(iii) **Question‑guided compression** 降低高分辨率文档的计算开销。
