# 2025-04-19 · cs.CV · Part 1/1

> 论文数：43 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2025‑04‑19 cs.CV 每日研究动态报告  
（共 43 篇论文，全文基于摘要原文，未进行任何捏造或推断）

---

### 一、热点概览  

| 主流方向 | 代表性主题 | 关键技术/模型 | 实验亮点 |
|---|---|---|---|
| **轻量级语义分割 & 场景理解** | 道路、云、裂纹、文档高光 | Vector‑Quantization 与 MobileUNETR、SCAM‑模块 (SCANet)、Normalization‑Only Fine‑tuning (SAM) | Cityscapes‑mIoU 77.0%，SCANet‑lite 1390 fps，SAC‑F1 61.22% |
| **多模态视觉‑语言模型 (VLM) 与安全** | Deepfake 归属、零样本开放集、医学视频学习、跨模态攻击防御 | PVLM、VLM‑OpenXpert、CrossInject、Hydra、Visual Consensus Prompt (VCP) | ZS‑DFA 基准显著提升，VLM‑OpenXpert 在 9 个 OSDA 任务上匹配/超越重训练方法 |
| **3D 点云自监督 / 旋转不变 / 压缩** | MAE、Handcrafted 特征、Spiking Mamba、ROI‑Guided 压缩 | HFBRI‑MAE、HFBRI‑MAE、SPM、RPCGC | ModelNet40/ScanObjectNN 上分类、分割、few‑shot 均领先，压缩后检测 mAP 提升 10% |
| **红外/热跟踪与小目标检测** | 小目标检测 (ISTD‑YOLO)、热跟踪 (RAMCT、FGSGT、DCFG) | 轻量化 YOLOv7、VoV‑GSCSP、GSVD‑Tikhonov、跨通道细粒度学习 | ISTD‑YOLO 在 NWD‑IoU 上显著提升；RAMCT 在 LSOTB‑TIR 上最高精度 |
| **全能图像恢复 / 生成** | “Any‑in‑one” 恢复 (AnyIR)、图像完成 (ConFill)、视频编辑 (Visual Prompting)、文本‑图像安全 (T2I‑SPO) | Spatial‑Frequency Parallel Fusion、CAD、CCS、T2I‑SPO | AnyIR 参数削减 84% 同时 SOTA，ConFill 设定新标杆 |
| **数据集与基准** | 工业异常 (Real‑IAD D3)、文档高光 (DocHR14K)、3D 参照定位 (LOCATE 3D) 等 | 多模态 RGB+3D+Pseudo‑3D、Location‑Aware Laplacian Pyramid、3D‑JEPA | Real‑IAD D3‑4K 分辨率、DocHR14K‑5% PSNR 增益、LOCATE 3D‑mIoU 提升 6.5 |
| **个性化 / 隐私 / 可解释** | 可撤销静脉、图像匿名化、可解释假图检测、个性化文字‑图像生成 | ColorVein、Penalty‑Driven Anonymization、MLLM‑Defake、LLM‑Enabled Style/Content Regularization | ColorVein 在不可逆性/可撤销性上达业界水平，KeCO 在 ICL 上提升 20%+ |
| **跨模态生成与评测** | 360°全景 (SphereDiff)、多语言再标注 (Multimodal Recaption), 生成式医学 VLM (OpenBiomedVi) | Spherical Latent Representation、跨语言提示注入、Mamba‑based SNN | SphereDiff 生成失真最小，OpenBiomedVi 在视频任务上提升 99% |

> **总体趋势**：① 轻量化、离线‑Fine‑tuning（如只调 Norm）成为部署的主流；② 视觉‑语言模型的安全/开放集能力从“单模态”扩展到多模态、零样本和训练‑Free；③ 自监督 3D 点云方法加入 **旋转不变**、**手工特征** 与 **Spiking** 机制，兼顾硬件友好；④ “全能”恢复/生成模型通过 **空间‑频率耦合** 和 **动态采样** 实现 **单模型多任务**，显著压缩算力；⑤ 数据集层面向 **真实工业**、**文档**、**3D 参照** 等细分场景深化，促进方法评估的真实度提升。

---

### 二、代表性工作详解  

#### 1. 轻量化分割与场景理解  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 任务与数据 |
|---|---|---|---|---|
| **[1]** | *Lightweight Road Environment Segmentation using Vector Quantization* | 首次把 **Vector Quantization (VQ)** 融入轻量分割网络 MobileUNETR，实现离散特征压缩噪声、结构化潜空间。 | - 连续特征 → 码本离散向量 <br> - 通过 VQ 形成粗糙聚类，提升解码结构化程度 | Cityscapes；mIoU 77.0%（比基线 +2.9%），模型大小不增 |
| **[9]** | *Segregation and Context Aggregation Network for Real-time Cloud Segmentation* | 提出 **SCAM** 模块把粗分割图进一步分离为 **sky / cloud** 两路特征，极大提升参数/速度比。 | - SCANet‑large 4.29 M 参数，性能几乎持平 SOTA，参数减少 70.9% <br> - SCANet‑lite 仅 90 K 参数，FP16 1390 fps | 基于地面摄像的云/天分割，实时气象监测 |
| **[6]** | *Segment Any Crack: Deep Semantic Segmentation Adaptation for Crack Detection* | 对 **Segment Anything Model (SAM)** 进行 **Normalization‑Only Fine‑tuning**，实现跨数据集零样本裂纹检测。 | - 只调节归一化层，显著降低计算量 <br> - 在 OmniCrack30k 上 F1 61.22%，IoU 44.13%；在三个 zero‑shot 数据集均居首 | 基础设施裂纹监测，强调适配效率 |
| **[15]** | *Single Document Image Highlight Removal via A Large-Scale Real-World Dataset and A Location-Aware Network* | 构建 **DocHR14K**（14.9 k 对高分辨率文档），并提出 **Highlight Location Prior (HLP)** + **L2HRNet**，实现端到端高质量高光去除。 | - HLP 自动估计高光掩码，无需人工标注 <br> - L2HRNet 结合 Laplacian 金字塔与 Diffusion 细节恢复 | 文档图像增强，提升 OCR 可读性 |
| **[19]** | *ColorVein: Colorful Cancelable Vein Biometrics* | 第一次为 **静脉** 生物特征提供 **可撤销、可彩色化** 的模板生成方案。 | - 交互式彩色化（颜色点位置/数量/颜色） <br> - 新的 **Secure Center Loss** 提升类间距离 | 静脉识别系统的隐私保护，保持识别精度 |

**共性**：都围绕 **“轻量+高效”** 展开，采用 **新型离散/分离/只调归一化** 的方式在保持或提升精度的同时，大幅压缩参数或计算量，适配真实边缘设备（车载、气象站、工业相机）。

**差异化亮点**：  
- **[1]** 使用离散码本实现噪声压缩，首次在道路分割中验证 VQ 价值。  
- **[9]** 引入 **Segregation‑Context** 双路并行，创新性地把粗分割视作 **可加权特征**。  
- **[6]** 将 **SAM** 迁移到完全不同的任务（裂纹）且只调 BN/GN，展示大型通用分割模型的 **参数经济适配** 潜力。  
- **[15]** 通过 **大规模真实文档** 数据集，解决了过去的合成‑数据偏差问题。  

#### 2. 多模态视觉‑语言模型（VLM）与安全  

| 编号 | 论文标题 | 关键任务 | 创新点 |
|---|---|---|---|
| **[2]** | *PVLM: Parsing-Aware Vision Language Model with Dynamic Contrastive Learning for Zero-Shot Deepfake Attribution* | **Zero‑shot Deepfake Attribution (ZSDFA)** | - 引入 **Face Parsing Encoder** 捕获 **属性保留差异** <br> - 动态对比中心损失 (Contrastive Center Loss) 使同生成器特征聚簇 |
| **[13]** | *Beyond Retraining: Training-Free Unknown Class Filtering for Source-Free Open Set Domain Adaptation of VLMs* | **Open‑Set Domain Adaptation (OSDA)** | - **SUFF**：SVD‑提取低秩 “未知子空间”，软投影抑制未知特征 <br> - **BGAT**：Box‑Cox + 双峰 Gaussian 自动阈值 |
| **[14]** | *Exploring Modality Guidance to Enhance VFM‑based Feature Fusion for UDA in 3D Semantic Segmentation* | **LiDAR 3D 语义分割 UDA** | - 双模态 (2D‑图像+3D‑点云) 融合网络，依据目标域动态调节贡献比例 |
| **[24]** | *CLIP‑Powered Domain Generalization and Domain Adaptation: A Comprehensive Survey* | **DG/DA** 综合综述 | - 梳理 **Prompt Learning**、**CLIP Backbone** 两大方向 <br> - 评估 **Source‑Free** 与 **Source‑Available** 方案的瓶颈 |
| **[26]** | *The Path to Reconciling Quality and Safety in Text‑to‑Image Generation* | **Text‑to‑Image 安全对齐** | - 新数据集 **LibraAlign‑100K**（安全+质量双标注） <br> - **Synergistic Preference Optimization (T2I‑SPO)** 将安全、质量复合奖励加入 DPO 框架 |
| **[30]** | *Visual Consensus Prompting for Co‑Salient Object Detection* | **Co‑Salient Object Detection** | - **Visual Consensus Prompt (VCP)** 通过 **Prompt‑Tuning** 把共识信息写入冻结的基础模型 |
| **[34]** | *Manipulating Multimodal Agents via Cross‑Modal Prompt Injection* | **跨模态 Prompt 注入攻击** | - **Visual Latent Alignment** + **Textual Guidance Enhancement** 两阶段协同，对抗大型多模态代理 |
| **[35]** | *A Multimodal Recaptioning Framework to Account for Perceptual Diversity Across Languages* | **跨语言多模态再标注** | - 用少量母语数据 + LLM 推理生成更具本土感的字幕，提升 CLIP 多语言检索 |
| **[38]** | *How Well Can General Vision‑Language Models Learn Medicine By Watching Public Educational Videos?* | **医学视频指令微调** | - 1 031 h **OpenBiomedVi** 公开教程视频 + Q/A，微调 **Qwen‑2‑VL** ，显著提升视频/图像任务 |
| **[39]** | *Hydra: An Agentic Reasoning Approach for Enhancing Adversarial Robustness and Mitigating Hallucinations in VLMs* | **VLM 对抗/幻觉双防** | - **Action‑Critique Loop** + **Chain‑of‑Thought** 迭代推理，无需再训练即提升鲁棒性 |
| **[41]** | *Adversarial Attack for RGB‑Event based Visual Object Tracking* | **跨模态对抗攻击** | - 对 RGB‑Event 2‑模态跟踪分别设计 **Voxel** 与 **Frame** 攻击策略，证明多模态系统同样易受侵害 |

**共性**：  
- **安全/未知类检测** 正从 “后处理” 向 **训练‑Free**、**自适应投影** 迁移（如 **SUFF/BGAT**）。  
- **属性/解析信息**（如 **Parsing‑Encoder**、**FaceCLIP**）被用于增强 **跨模态对齐** 与 **零样本归属**。  
- **Prompt‑Based**（VCP、跨语言 Recaption、Hydra）成为 **参数高效微调** 的主要手段。

**亮点对比**：  
- **PVLM** 利用 **面部属性保留差异** 获得细粒度伪造追踪，是首个把 **Parsing** 融入 VLM 的深度伪造归属模型。  
- **VLM‑OpenXpert** 完全 **training‑free**，在 9 个基准上匹配/超越需要大规模微调的 SOTA，展示 **特征空间投影** 的强大潜能。  
- **Hydra** 将 **推理层面的自检**（Chain‑of‑Thought）与 **跨模型检验** 结合，突破了传统 “防御‑后处理” 的局限。  
- **CrossInject** 揭示了 **跨模态 Prompt 注入** 的安全漏洞，为 **多模态代理安全** 提供了警示。

#### 3. 3D 点云自监督、旋转不变与压缩  

| 编号 | 论文标题 | 主要贡献 | 关键技术 |
|---|---|---|---|
| **[4]** | *HFBRI‑MAE: Handcrafted Feature Based Rotation‑Invariant Masked Autoencoder for 3D Point Cloud Analysis* | 引入 **手工旋转不变特征** 与 **MAE** 结合，实现对任意姿态点云的稳健自监督学习。 | - 局部/全局手工特征作 token、position embedding <br> - 重建目标对齐到 **canonical** 形式 |
| **[16]** | *ROI‑Guided Point Cloud Geometry Compression Towards Human and Machine Vision* | 首次将 **Region‑of‑Interest (ROI) 引导** 同时用于 **人类感知** 与 **下游机器任务** 的几何压缩。 | - 双支路基准/增强层 + ROI 预测 mask 监督 <br> - RD‑优化中每点加权，兼顾视觉失真与检测精度 |
| **[36]** | *Efficient Spiking Point Mamba for Point Cloud Analysis*
