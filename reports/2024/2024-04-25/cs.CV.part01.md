# 2024-04-25 · cs.CV · Part 1/1

> 论文数：86 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑04‑25  cs.CV  当日研究动态报告**  
（共 86 篇论文，全文基于摘要原文撰写，未加入任何臆测）

---

## Ⅰ. 总体概览  

本日 cs.CV 版块呈现出**四大交叉趋势**：

| 趋势 | 关键技术关键词 | 代表论文（编号） |
|------|----------------|-------------------|
| **硬件感知的多目标优化 & 实时分割基准** | HW‑NAS、Multi‑objective Evolutionary Algorithms、CitySeg/MOP | ① |
| **跨模态融合、鲁棒检测与新型特征聚合** | 可见‑红外、Transformer‑Fusion、跨域风格迁移、Lacunarity Pooling | ②、⑤、⑭、⑦、④ |
| **自监督 / 生成式模型在视觉任务中的扩散化与零样本学习** | Diffusion、Zero‑shot、Few‑shot、Prompt‑free、可微分物理 | ⑦、⑧、⑬、⑭、⑧、∶ 27、40、41、57、58 |
| **医学/工业少标注、模型蒸馏与高效微调** | Med‑VLM、LayerNorm‑PEFT、Prompt‑learning、知识蒸馏、弱标签生成 | ⑨、③、⑩、⑪、⑭、⑥、⑭、⑭、⑭、⑳等 |

下面分别从 **热点方向**、**代表性工作**、**新颖方法** 与 **值得关注的趋势** 四个层面展开，系统梳理每篇论文的核心贡献、方法特点、实验设置与应用场景。

---

## Ⅱ. 热点方向（按主题聚类）

### 1️⃣ 硬件感知多目标优化与实时语义分割基准  
- **① A Multi‑object‑objective Optimization Benchmark Test Suite for Real‑time Semantic Segmentation**  
  - 将 HW‑NAS（硬件感知神经结构搜索）正式建模为 **标准多目标优化问题（MOP）**，并基于 Cityscapes 构造 **CitySeg/MOP**（15 个 MOP 实例）。  
  - 与 EvoXBench 深度集成，提供 Python / MATLAB 接口，实现即插即用的适配度评估。  
  - 在若干主流多目标进化算法上完成基准实验，展示了平台的通用性与可复现性。  
  - **意义**：为实时分割的硬件‑准确度‑速度三维权衡提供了第一个公开、可扩展的评测基准。

### 2️⃣ 新型池化／卷积算子提升特征表达  
- **② Lacunarity Pooling Layers for Plant Image Classification**  
  - 通过评估 **局部窗口内的空洞度（lacunarity）** 捕捉空间异质性，替代传统 max / average pooling。  
  - 多尺度实现，可无缝插入任意 CNN/Transformer 结构，显著提升农业图像纹理分类精度。  

- **⑧ LeanGaussian: Breaking Pixel or Point Cloud Correspondence in Modeling 3D Gaussians**  
  - 将 **Deformable Transformer** 的 query 直接映射为 3D 高斯椭球体，抛弃了像素 / 点云‑对应约束。  
  - 通过层层解码迭代细化 Gaussian，兼顾速度（7.2 FPS 重建、500 FPS 渲染）与质量（PSNR ↑≈6.1 %）。  

- **⑬ An Improved Graph Pooling Network for Skeleton‑Based Action Recognition**  
  - 引入 **Region‑Aware 聚合** 与 **Cross‑Fusion / 信息补充模块**，在 NTU‑RGB‑D 60 上 **Flops ↓≈70 %** 同时提升准确率。  

- **⑯ Efficient Higher‑order Convolution for Small Kernels**  
  - 将 **Volterra 高阶卷积** 通过分解和共享计算实现内存/计算成本的显著压缩，随后基于此设计 **Higher‑order Local Attention Block (HLA)**，在 CIFAR‑100 上取得竞争优势。  

- **⑮ Multi‑Scale Representations by Varying Window Attention (VWFormer)**  
  - 在局部窗口注意力内部把 **Query Window** 与 **Context Window** 解耦，并通过 **再缩放策略** 把大尺度上下文的额外开销压到零，保持与原始 LWA 相同 FLOPs。  
  - 与 UPerNet 相比，仅用 **≈½ 计算量** 便提升 1‑2.5 % mIoU（ADE20K），并可无缝嵌入 FPN / Mask2Former 之中。

### 3️⃣ 跨模态融合、恶劣天气下的检测与域适应  
- **⑤ CFMW: Cross‑modality Fusion Mamba for Robust Object Detection under Adverse Weather**  
  - 基于 **Perturbation‑Adaptive Diffusion Model (PADM)** 与 **Cross‑modality Fusion Mamba (CFM)**，在 **SWVI**（64 k 对可见‑红外）以及公开 M3FD、LLVIP 数据上实现 **3×** 推理加速、SOTA 检测精度。  

- **⑭ Multimodal Information Interaction for Medical Image Segmentation (MicFormer)**  
  - 双流 **Cross‑Transformer** 在 CT 与 MRI 之间进行跨模态查询/响应，配合 **Deformable Transformer** 扩大搜索空间。  
  - 在 MM‑WHS 上提升全心分割 **Dice ↑2.83 %**、**mIoU ↑4.23 %**。  

- **⑧ OpenDlign: Open‑World Point Cloud Understanding with Depth‑Aligned Images**  
  - 用 **Diffusion‑生成的 depth‑aligned 图像** 替代 CAD 渲染，提高纹理多样性；仅微调 **6 M 参数** 即在 ModelNet40、OmniObject3D 上分别 **+8 % / +16 %** 零样本性能。  

- **⑧ Cross‑Domain Spatial Matching (CDSM) for Camera‑Radar Fusion**  
  - 将相机 2D 特征经 **CDSM** 转换到 3D 空间，再与雷达特征互补融合，实现 NuScenes 上 **领先于单传感器与其他融合方案的检测**。  

- **④ Style Adaptation for Domain‑adaptive Semantic Segmentation**  
  - 通过在 **潜在特征空间** 将 *目标域* 的风格迁移至 *源域*，实现 **GTA→Cityscapes** 上 **mIoU 76.93 % (+1.03 %）**，且无需额外参数。  

### 4️⃣ 自监督 / 生成式模型在视觉任务的扩散化与零样本学习  

| 编号 | 任务 | 关键点 |
|------|------|--------|
| **⑦** | Text‑to‑Video (TI2V‑Zero) | **Zero‑shot**、“repeat‑and‑slide” 逆扩散引导、无需微调，可直接使用预训练 T2V Diffusion；支持视频填充、预测、长视频。 |
| **⑧** | 3D Gaussian Splatting (LeanGaussian) | 通过 **Deformable Transformer** 消除像素/点云对应，显著提升渲染速度与质量。 |
| **⑨** | 超声语义分割 Refiner (Zero‑shot foundation) | **Prompt‑less** 零样本微调，使用 **生成式分割基础模型** 与 **Prompt Point Generation** 自动产生点提示，显著提升小样本超声分割。 |
| **⑪** | Training‑Free Unsupervised Prompt (TFUP) for VLMs | 完全不训练、不标记的 **Feature Cache + Multi‑level Similarity**，在多数据集上已经超越基于伪标签的训练方法。 |
| **⑬** | PriMaPs for Unsupervised Semantic Segmentation | **Principal Mask Proposals** + EM 进行类原型匹配，能跨 backbone（DINO/DINOv2）提升分割精度，并可叠加到现有管线。 |
| **⑭** | 360SFUDA++（源‑自由全景分割） | 采用 **Tangent Projection + Fixed FoV patches** + **RP²AM**（可靠全景原型适配）实现 **pin‑hole→全景** 的无源域适配，显著提升全景语义分割。 |
| **⑮** | Adaptive Contrastive Learning (ACL) + Multi‑scale Temporal Learning (MTL) | 在 **半监督动作识别** 中自适应挑选高置信度样本与多尺度时间建模，提高 UCF101、HMDB51、Kinetics400 上的表现。 |
| **⑯** | Point‑JEPA (Self‑supervised for Point Clouds) | 序列化点云 patch、共享近邻计算，摆脱输入空间重建与多模态需求，保持 SOTA 效果。 |
| **⑰** | Conditional Distribution Modelling (CDM) for Few‑Shot Image Synthesis | 通过 **Latent 分布建模 + 逆向优化** 让 Diffusion 在少样本情形下得到更接近真实类分布的生成。 |
| **⑱** | Verbose Samples (Energy‑Latency Manipulation) | 通过 **延长 EOS** 与 **多样性损失** 制造“冗长”输入，迫使 MLLM 消耗更多算力，暴露高能耗安全风险。 |
| **⑲** | DiffSeg (Diffusion‑based Skin Lesion Segmentation) | 利用 **Diffusion Difference** 抽取噪声特征，多输出 + GED 量化不确定性，在 ISIC2018 上压倒性超越 U‑Net 系列。 |
| **⑳**
