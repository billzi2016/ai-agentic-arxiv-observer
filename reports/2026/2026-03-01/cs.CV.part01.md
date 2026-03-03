# 2026-03-01 · cs.CV · Part 1/1

> 论文数：76 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑03‑01 cs.CV 当日研究动态报告  

**报告概述**  
本报告对 2026 年 3 月 1 日在 **Computer Vision (cs.CV)** 版面共计 **76 篇** 论文的核心贡献、技术亮点、实验场景以及可能的研究趋势进行系统梳理。全文严格基于摘要内容撰写，未加入任何推断或假设；所有模型、数据集、算法名称保留原英文写法，以便读者快速检索。报告结构分为四大板块：

1. **热点方向概览** —— 按技术主题划分的主流研究趋势。  
2. **代表性工作阐释** —— 对每个方向中最具创新性的论文进行深入剖析。  
3. **新颖方法与技术要点** —— 汇总各篇论文的关键技术细节（网络结构、损失函数、训练策略等）。  
4. **值得关注的趋势与潜在机会** —— 从整体视角提炼出未来可能的研究热点与应用前景。  

> **面向非专业读者的科普说明**：  
> - **UHD**、**SR**：Ultra‑High‑Definition（超高清）与 Super‑Resolution（超分辨率），指在极高像素尺度下恢复或提升图像质量。  
> - **Mamba**、**Transformer**：两大序列建模框架，前者基于线性时长的状态空间模型（State‑Space Model），后者则是自注意力机制的代表。  
> - **LLM / MLLM**：大语言模型 / 多模态大语言模型，能够同时理解文字、图像、甚至 3D 场景。  
> - **SDR / HDR**：标准动态范围 / 高动态范围，前者是传统视频，后者在亮度、色彩和位深上大幅提升。  
> - **GPU‑Free / On‑Device**：指在移动端或边缘设备进行推理，不再依赖云端高算力。  

---

## 1. 当日热点方向概览  

| 序号 | 方向 | 涉及论文（编号） | 关键技术关键词 |
|------|------|-------------------|----------------|
| **A** | **超分辨率 / 图像恢复与高效推理** | 1, 7, 30, 45, 54 | Neural Discrimination‑Prompted Transformer、ShiftLUT、Content‑Aware Frequency Encoding（CAFE）、Diffusion‑based Brushstroke Generation、Token Compression for Gigapixel Pathology |
| **B** | **点云 / 3D 重建与体积显微** | 2, 5, 8, 15, 17, 44, 61 | Mamba‑Transformer hybrid、VEMamba、Shape‑from‑Polarization、Mobile‑VTON、Velocity‑based Gaussian Splatting、HeroGS、RnG |
| **C** | **医学影像 / 临床 AI** | 4, 10, 12, 13, 20, 21, 34, 38, 50, 55, 70 | SAM3‑based Semi‑Supervised Segmentation、VGGT‑Det、DriveCode、Multimodal Weight Predictor、Anatomy‑Informed Synthetic Pre‑training、Event‑Anchored Frame Selection、Tool‑Augmented Reasoning for FAS、FlowReg, ClinCoT、ConVibNet、Multi‑Level Decoder Interaction |
| **D** | **Vision‑Language 与多模态大模型** | 6, 14, 23, 28, 31, 42, 43, 46, 47, 48, 56, 60, 62, 66, 71, 72, 73, 78 | pySpatial、HDR‑Q、Foundation Model Survey in Remote Sensing、VL‑Anomaly、V‑SONAR、DP‑RGMI、GroundedSurg、DeAR、GuiDINO、GRAD‑Former、VP‑Hype、VisNec、AgilePruner、When‑Does‑RL‑Help‑Medical‑VLM、AG‑VAS、Open‑Vocabulary vs Supervised for Disaster |
| **E** | **生成式模型、Diffusion 与流匹配** | 11, 16, 18, 19, 27, 32, 36, 37, 40, 51, 58, 68 | SOLACE、StegoNGP、PreciseCache、EraseAnything++、PDG‑FM、RepTRFD、ELF‑VLA、LLaDA‑o、MCMR、PR‑A²CL、FREE‑Edit、Cross‑Modal Guidance for CT |
| **F** | **视频理解、帧采样与生成** | 3, 22, 24, 25, 32, 33, 39, 41, 44, 49, 53, 57, 59, 63, 64, 69, 70, 75 | MMTA、Texture‑Shape Dilemma、MLRecon、FlexiMMT、Reparameterized Tensor Ring、SMR‑Net、A3Point、Aesthetic Evaluation, HeroGS, Improved MambdaBDA, ArtLLM, BeautyGRPO, TripleSumm, CoSMo3D, Monocular 3D Position, FoSS, Multi‑Level Bidirectional Decoder, GameVerse |
| **G** | **算法/理论与符号推理** | 9, 30, 32, 39, 43, 77 | Exact Tessellation Extraction、CAFE、RepTRFD、A3Point、DP‑RGMI、Algorithmic Extraction of Finite Tesselations |

> **热点提炼**：  
> - **效率‑可解释性双驱动**：如 **UHDPromer**（1）和 **ShiftLUT**（7）在保持最高图像质量的同时实现显著算力削减；**PreciseCache**（18）以“精确冗余检测”提升视频生成速度 2.6×。  
> - **Mamba‑Transformer 融合**：多个工作（2、5、60）将 **Mamba** 的线性时长特性与 **Transformer** 的细粒度关系建模相结合，成为点云、体积显微和高光谱分类的主流选择。  
> - **大模型+物理/几何先验**：**SMART**（4）使用 SAM3 进行概念分割；**UD‑SfPNet**（8）通过偏振信息实现水下去散射+形状推断；**VGGT‑Det**（10）和 **HeroGS**（44）将内部几何先验直接注入检测/渲染网络。  
> - **交叉模态推理 + 工具调用**：**pySpatial**（6）让 MLLM 通过 Python 代码调用 3D 重建、相机姿态恢复等工具；**TAR‑FAS**（34）引入 “工具增强的链式思考” 以提升防欺骗能力；**AG‑VAS**（72）通过学习语义锚点，实现零样本异常分割。  
> - **自监督 / 半监督新范式**：**SMART**（4）与 **SMART**（4）中的 Motion‑Aware consistency、**DR‑Occ**（26）通过深度‑区域导向的 3D 占据预测、**A3Point**（39）自适应增强的潜在学习，都在尝试突破标注稀缺的瓶颈。  

---

## 2. 代表性工作阐释（按方向逐篇）

### A. 超分辨率与高效图像恢复  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验场景与数据 |
|------|------|----------|----------|----------------|
| **1** | **Neural Discrimination‑Prompted Transformers for Efficient UHD Image Restoration and Enhancement** | 首次提出 **Neural Discrimination Priors (NDP)** 用于度量高低分辨率特征差异，进而在 **Neural Discrimination‑Prompted Attention (NDPA)** 与 **Neural Discrimination‑Prompted Network (NDPN)** 中显式引导特征选择。 | - 将 NDP 融入注意力矩阵，实现全局判别信息感知。<br>- 连续门控机制在 NDPN 中仅让有益特征通过。<br>- 超分辨率‑引导的重建策略：先对低分辨率特征做 SR，再恢复 UHD。 | 在 **低光增强**、**图像去雾**、**图像去模糊** 三大 UHD 任务上实现最优算力‑性能比。 |
| **7** | **ShiftLUT: Spatial Shift Enhanced Look‑Up Tables for Efficient Image Restoration** | 在 **LUT** 体系中引入 **Learnable Spatial Shift (LSS)**，实现感受野最大化；采用 **双支路非对称结构** 与 **Error‑bounded Adaptive Sampling (EAS)** 进行存储压缩。 | - 3.8× 更大的感受野；<br>- 通过 LSS 进行通道‑级空间偏移，兼顾大尺度上下文；<br>- EAS 基于误差上界动态抽样，显著降低 LUT 大小。 | 对 **TinyLUT** 基准在 PSNR 上提升 0.21 dB，保持极低推理时间与存储需求。 |
| **30** | **Content‑Aware Frequency Encoding for Implicit Neural Representations with Fourier‑Chebyshev Features** | 将 **Fourier** 与 **Chebyshev** 频域特征并行线性层后 **Hadamard** 融合，形成 **CAFE**；进一步扩展为 **CAFE+** 兼容 Chebyshev 基。 | - 并行线性层可显式合成更宽频谱；<br>- 加权选频实现任务‑感知的频率分配；<br>- 相比传统 Fourier 特征，训练收敛更快，精度更高。 | 在多项 INR 基准（图像、体绘、点云）上稳定领先，代码已公开。 |
| **45** | **Data‑Efficient Brushstroke Generation with Diffusion Models for Oil Painting** | 只用 **470** 张手绘笔触数据，提出 **StrokeDiff**，通过 **Smooth Regularization (SmR)** 为稀疏监督注入随机视觉先验，提升扩散模型的稳定性。 | - Bèzier‑条件模块实现笔触可控生成；<br>- SmR 让生成过程无需改变推理，直接在训练阶段抑制噪声。 | 与手绘基准对比，生成的笔触更具多样性且结构连贯，支持完整绘画流水线。 |
| **54** | **TC‑SSA: Token Compression via Semantic Slot Aggregation for Gigapixel Pathology Reasoning** | 将 **Top‑2 Sparse Routing** 与 **Gated Routing** 结合，学习 **语义 slot** 将上百万 WSIs 片块压缩至 **1.7%** 原始 token 数。 | - 语义 slot 通过加权聚合保留诊断信息；<br>- 与传统采样相比，在等价 token 预算下提升 3‑5% 准确率。 | 在 SlideBench(TCGA) 上 78.34% 总体准确率，显著提升病理大图的推理效率。 |

### B. 点云、体积显微与 3D 重建  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验与数据 |
|------|------|----------|----------|------------|
| **2** | **PPC‑MT: Parallel Point Cloud Completion with Mamba‑Transformer Hybrid Architecture** | 通过 **PCA‑guided 并行完成策略** 把无序点云转为有序子集，使用 **Mamba** 实现线性复杂度特征提取， **Transformer** 解码细粒度跨序列关系。 | - 多头重建器并行恢复子集，提高点分布均匀性；<br>- 兼顾速度与细节保真度。 | 在 **PCN、ShapeNet‑55/34、KITTI** 上综合指标均超过 SOTA。 |
| **5** | **VEMamba: Efficient Isotropic Reconstruction of Volume Electron Microscopy with Axial‑Lateral Consistent Mamba** | 创新 **3D Dependency Reordering**：<br>① **Axial‑Lateral Chunking Selective Scan Module (ALCSSM)** 将 3D 空间依赖映射为 1D 序列；② **Dynamic Weights Aggregation Module (DWAM)** 自适应聚合。 | - 引入 **Momentum Contrast (MoCo)** 进行退化感知知识迁移；<br>- 保持 **轴‑横向一致性**，有效提升非均匀体积 EM 的等向重建。 | 在模拟与真实 VEM 数据集上实现竞争性性能，算力占用更低。 |
| **8** | **UD‑SfPNet: Underwater Descattering Shape‑from‑Polarization Network** | 将 **去散射** 与 **Shape‑from‑Polarization (SfP)** 融为统一管线，避免误差累积；加入 **颜色嵌入模块** 与 **细节增强卷积**。 | - 利用 **极化信息** 同时提升颜色保真与法线估计；<br>- 端到端全局优化。 | 在 **MuS‑Polar3D** 数据集上法线角度误差 15.12°，领先同类方法。 |
| **17** | **Decoupling Motion and Geometry in 4D Gaussian Splatting** | 提出 **VeGaS**：通过 **Galilean shearing matrix** 将时间‑速度显式解耦，同时加入 **Geometric Deformation Network** 细化 Gaussians。 | - 分离运动与几何，解决 4DGS 中的视觉伪影；<br>- 同时保留实时渲染特性。 | 在公开动态场景数据集上刷新 SOTA。 |
| **44** | **HeroGS: Hierarchical Guidance for Robust 3D Gaussian Splatting under Sparse Views** | 分层指导 **图像‑层‑参数层**：① **Pseudo‑dense image guidance**；② **Feature‑Adaptive Densification & Pruning (FADP)**；③ **Co‑Pruned Geometry Consistency (CPG)**。 | - 通过三层级约束缓解视角稀疏导致的 Gaussian 分布不均；<br>- 自动稠密化背景、剔除不一致 splats。 | 在稀疏视角设置下显著优于现有 3DGS 方法。 |
| **61** | **RnG: A Unified Transformer for Complete 3D Modeling from Partial Observations** | 使用 **Reconstruction‑Guided Causal Attention** 将 **KV‑Cache** 视作隐式 3D 表征，支撑 **可查询的完整 3D** 生成。 | - 同时完成可见几何重建与未见几何生成；<br>- 实时交互渲染能力。 | 在通用 3D 重建与新视角生成基准上达到 SOTA，实时可用。 |

### C. 医学影像、临床 AI 与多模态融合  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 场景/数据 |
|------|------|----------|----------|----------|
| **4** | **Uncertainty‑Aware Concept and Motion Segmentation for Semi‑Supervised Angiography Videos (SMART)** | 基于 **SAM3‑teacher‑student** 框架，引入 **Motion‑Aware consistency** 与 **Progressive Confidence Regularization**，实现极少标注下的血管分割。 | - 使用 **血管掩码 warping** 捕捉时序动态；<br>- 逐层提升信心阈值，抑制模糊边界误差。 | 三家机构 XCA 数据集
