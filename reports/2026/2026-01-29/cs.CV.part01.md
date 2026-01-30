# 2026-01-29 · cs.CV · Part 1/1

> 论文数：101 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑01‑29 cs.CV 每日研究动态报告**  
（共 101 篇论文，以下内容全部基于摘要，未作任何捏造）

---

## 一、整体概览

2026 年 1 月的 CV 版块呈现出 **六大热点**：

1. **大规模多模态模型的推理与微调**  
   - Vision‑Language（V‑L）模型在**推理细化、链式思考、任务适配**方面出现大量创新（如 FRISM、Thinker、PathReasoner‑R1 等）。  
   - **开放数据集驱动**的评测（GeoRC、GeoGuessr‑RC、WorldBench、VRRPI‑Bench 等）进一步暴露了模型在细粒度空间、物理常识、跨视角推理上的短板。

2. **生成式模型的效率、可控性与评估**  
   - 以 **Diffusion/Flow Matching** 为核心的工作围绕 **噪声频率调控、采样加速、语义 ID、跨模态水印**等展开（NFCDS、GRDR、BA‑solver、WMVLM、π‑Light 等）。  
   - 同时出现 **生成‑理解相互促进**的思路（UniMRG、Creative Diffusion、One‑step Pixel‑Mean‑Flow）。

3. **3D 场景构建与几何感知**  
   - 传统 **NeRF**、**Sparse Voxel Rasterization**、**3D‑Gaussian**、**SAR‑融合**等方法在**稀疏视角、几何退化**问题上提出新解决方案（IGD、SVRaster、Urban‑NSR、PLANING、HiFi‑Mesh、HD‑Map‑FlexMap）。  
   - **3D 生成/编辑**（HiFi‑Mesh、DreamActor‑M2、RefAny3D、C2R）和 **3D VAE 量化**（PTQ4ARVG）也进入主流。

4. **模型压缩、量化与轻量化**  
   - **训练后量化**（PTQ4ARVG、Bi‑Anchor Solver）以及 **注意力‑Free**（Vision KAN）为大模型在资源受限环境下的部署提供了新思路。  
   - 在移动端 **Mamba** 系列（Mam‑App、CAF‑Mamba、HMRMamba）表现出极高的参数/性能比。

5. **安全、鲁棒与可信**  
   - **对抗扰动**（LAMP、TraceRouter）、**OOD 过度自信**（OT‑IS）、**深度伪造检测**（MPF‑Net、RT‑DeepLoc）以及 **水印评估**（WMVLM）等研究凸显了对大型生成/识别模型的安全需求。  
   - **可解释性**（Similarity of Processing Steps、Positional‑Embedding Geometry、VI‑Probe）为模型内部机理提供了新的诊断手段。

6. **医学与行业应用**  
   - **早期癌症筛查**（ePAI‑Pancreatic）、**脑退化检测**（DensiThAI、Alzheimer‑MVSC）、**病理进展表征**（Pseudotime‑Pathology）等显示视觉模型在临床决策支持中的可行性。  
   - **水质监测 IoT 系统**（HydroSense）与 **航空遥感分割**（SDCI）等体现了 CV 技术在实际工程中的落地进展。

---

## 二、热点方向细分与代表性工作

下面按方向列出每篇论文的核心贡献、方法亮点、实验场景及主要数据集/基准。

### 1️⃣ 训练‑Free 与少量标注的遥感/医学语义分割  
| 编号 | 题目 | 核心贡献/方法 | 任务/数据集 |
|------|------|----------------|--------------|
| **[1]** | **Spatial‑Regularization‑Aware Dual‑Branch Collaborative Inference for Training‑Free OVSS in Remote Sensing Imagery** | ① **Cross‑Model Attention Fusion (CAF)**：将 CLIP 与 VFMs 的自注意力图相互注入，实现双分支协同推理。② **Bidirectional Cross‑Graph Diffusion Refinement (BCDR)**：基于随机游走的双向扩散提升分割分数可靠性。③ **Convex‑Optimization‑based Superpixel Collaborative Prediction (CSCP)**：利用超像素结构进行边界细化。 | 高分辨率遥感语义分割（DIOR、LoveDA 等），全无监督训练。 |
| **[42]** | **RSGround‑R1: Rethinking Remote Sensing Visual Grounding through Spatial Reasoning** | ① **Chain‑of‑Thought Supervised Fine‑Tuning (CoT‑SFT)**：利用合成 RSVG 推理数据构建显式位置意识。② **Positional Reward‑Guided Reinforcement Fine‑Tuning**：距离感知奖励引导定位。③ **Spatial‑Consistency Guided Optimization**：动态调节策略保证空间一致性。 | RS‑VG 基准（RSVG‑RC，RSVG‑C10 等），显著提升定位准确率。 |
| **[14]** | **Gaussian Belief Propagation Network for Depth Completion** | 将 **Markov Random Field** 动态构造（GMCN）与 **Gaussian Belief Propagation** 结合；引入自适应非局部边缘预测，实现稀疏深度下的长距信息传播。 | NYUv2、KITTI 深度完成基准，兼顾不同稀疏度。 |
| **[25]** | **MP​²‑Net: Exposing High‑Fidelity AI‑Generated Video Forgeries via Hierarchical Manifold Deviation and Micro‑Temporal Fluctuations** | 双路径框架：① **Static Manifold Deviation Branch** 用大模型感知空间异常；② **Micro‑Temporal Fluctuation Branch** 捕获细微时序波动。 | 对抗高保真视频伪造（Veo、Wan），实现 0.5% 误检率。 |
| **[69]** | **Urban Neural Surface Reconstruction from Constrained Sparse Aerial Imagery with 3D SAR Fusion** | 将 **3D SAR 点云** 作为几何先验，引导 SDF‑based NSR 中的 ray 采样与结构约束；首次提供 **SAR‑Aerial 联合基准**。 | 城市稀疏航拍 + SAR，RMSE、Completeness 提升 12%。 |
| **[70]** | **PLANING: A Loosely Coupled Triangle‑Gaussian Framework for Streaming 3D Reconstruction** | **Triangle‑Gaussian** 双表示：显式网格 + Neural Gaussian；通过 **Adaptive Computation Graph Reconfiguration (AdaGraph)** 实现在线几何‑外观解耦，显著加速 (>5×)。 | ScanNetV2 流式重建，Chamfer‑L2 提升 18.5%。 |
| **[71]** | **MetricAnything: Scaling Metric Depth Pretraining with Noisy Heterogeneous Sources** | **Sparse Metric Prompt**（随机遮挡深度图）解耦传感器噪声；利用 20 M 图‑深度对（含重建、LiDAR、渲染）实现 **深度感知规模效应**。 | 单目深度、完成、Radar‑Camera 融合任务，所有指标刷新 SOTA。 |
| **[96]** | **SDCM: Simulated Densifying and Compensatory Modeling Fusion for Radar‑Vision 3‑D Object Detection in IoV** | ① **SimDen**：基于 3‑D KDE 与曲率模拟的高斯点云 densify。② **RCM**：雷达主导的视觉补偿映射。③ **MMIF (Mamba Modeling Interactive Fusion)**：跨模态特征差值建模。 | VoD、TJ4DRadSet、Astyx 高精度 3‑D 检测，AP 提升 4.3%。 |

### 2️⃣ Vision‑Language 与多模态推理强化  
| 编号 | 题目 | 核心贡献/方法 | 任务/数据集 |
|------|------|----------------|--------------|
| **[3]** | **FRISM: Fine‑Grained Reasoning Injection via Subspace‑Level Model Merging for Vision‑Language Models** | 通过 **SVD 子空间分解** 将 Large Reasoning Model (LRM) 任务向量投射至不同子空间，并自适应调标尺度，实现细粒度推理注入；配合 **Label‑Free Self‑Distillation** 保持视觉能力。 | 多模态推理基准（VCR、NLVR2），推理准确率提升 3%+。 |
| **[4]** | **Generative Recall, Dense Reranking: Learning Multi‑View Semantic IDs for Efficient Text‑to‑Video Retrieval** | 引入 **多视角 Tokenizer** 为每段视频分配多个 **Semantic ID**；共享码本实现生成‑检索桥梁；在检索阶段使用 **Trie‑Constrained Decoding** 加速。 | TVR（MSR‑VTT、YouCook2），存储 ↓10×，检索速度 ↑300×。 |
| **[5]** | **Thinker: A Vision‑Language Foundation Model for Embodied Intelligence** | ① 大规模 **机器人感知‑推理** 数据集（Ego‑view、视觉 grounding、空间理解、CoT）。② **关键帧 + 全视频并行输入** 方案显著提升时序推理。 | 机器人任务规划基准（RoboTHOR、ALFRED），State‑of‑the‑Art。 |
| **[8]** | **NFCDS: A Plug‑and‑Play Noise Frequency‑Controlled Diffusion Sampling Strategy for Image Restoration** | 在逆扩散阶段使用 **Fourier‑Domain 低频抑制 + 高频保留** 滤波，将 **数据保真度** 与 **感知质量** 直接耦合，无需额外训练。 | 零Shot 图像恢复（去噪、去模糊），PSNR ↑0.8 dB，LPIPS ↓0.03。 |
| **[11]** | **GeoRC: A Benchmark for Geolocation Reasoning Chains** | 首个来源于 **GeoGuessr** 世界级玩家的 800 条**推理链**；提供 **LLM‑as‑Judge / VLM‑as‑Judge** 评估框架。 | 地理定位解释任务，评测显示闭源 VLM 在链式推理上仍落后于人类。 |
| **[13]** | **WorldBench: Disambiguating Physics for Diagnostic Evaluation of World Models** | 通过 **概念‑分离** 的视频基准（物体永久性、尺度、摩擦系数、黏度等），对 **视频世界模型** 的物理一致性进行细粒度诊断。 | 评测 VideoGPT、MAGE‑3D 等，普遍在低层物理概念上失效。 |
| **[18]** | **Do Pathology Foundation Models Encode Disease Progression? A Pseudotime Analysis of Visual Representations** | 将 **扩散伪时间** 应用于病理模型特征，证实多模型在 **疾病进展轨迹** 上的潜在时序结构；轨迹保真度与 few‑shot 分类性能呈强相关 (ρ=0.92)。 | 四种癌症进程（CRC、肺癌等），显著提升迁移学习解释性。 |
| **[24]** | **Generation Enhances Understanding in Unified Multimodal Models via Multi‑Representation Generation** | 将 **像素、深度、分割** 三种生成目标加入统一多模态模型的辅助任务，提升细粒度感知并抑制幻觉。 | 多模态模型（Flamingo‑2、LLaVA），细粒度定位 mAP ↑4.5%。 |
| **[31]** | **Hypernetwork‑Based Adaptive Aggregation for Multimodal Multiple‑Instance Learning in Predicting Coronary Calcium Debulking** | 通过 **HyperAdAgFormer** 根据患者表格特征动态调节 Transformer 中的特征聚合权重，实现个体化 CAD 去钙化决策。 | CT 多实例学习基准，AUC 提升 2.3%。 |
| **[34]** | **Vision KAN: Towards an Attention‑Free Backbone for Vision with Kolmogorov‑Arnold Networks** | 设计 **MultiPatch‑RBF‑KAN**：局部非线性 → 轴向分离 → 低秩全局映射；在 ImageNet‑1K 上实现 **线性复杂度** 与竞争性精度。 | ImageNet‑1K，Top‑1 81.2
