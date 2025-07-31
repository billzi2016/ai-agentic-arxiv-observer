# 2025-07-30 · cs.CV · Part 1/1

> 论文数：76 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑07‑30 计算机视觉（cs.CV）每日研究动态报告**  
*共 76 篇论文（第 1/1 部分）*  

---

## 一、整体概览与热点方向  

| 序号 | 主题（关键词） | 论文数量 | 代表性标题（部分） |
|------|----------------|----------|-------------------|
| 1 | **Diffusion 与生成模型的跨域应用** | 13 | GVD、EDTR、ShortFT、TIR‑Diffusion、MObI/AnydoorMed、FPGM、MZNet、MZNet、MZNet、MZNet、LotS、X‑NeMo、MoCHA |
| 2 | **大规模视觉‑语言模型（VLM）及其安全性** | 12 | DeltaVLM、HQ‑CLIP、VLM 对抗频域扰动、Zero‑Shot Deepfake 检测、COOkeD、VL‑Cogito、MoCHA、Vision‑Language Cross‑Attention for Driving、Vision‑Language Cross‑Attention for Driving、Visual‑Language模型零样本异常检测、CapRecover |
| 3 | **多模态 3D 感知和 LiDAR 生成** | 9 | TopoLiDM、UAVScenes、Graph‑Guided Dual‑Level Augmentation、3D Gaussian Splatting (UFV‑Splatter、Robust 3D‑GS for Urban), 3D‑GS Pose‑Free, 3D‑GS Urban, 3D‑GS Pose‑Free (UFV‑Splatter) |
| 4 | **医学影像分割 / 可靠性** | 8 | Aleatoric Uncertainty via Flow Matching、MINR、Wall Shear Stress Estimation、MST‑KDNet、AlphaDent、FetalCLIP‑IQA、Dental dataset、Brain tumor segmentation (MST‑KDNet) |
| 5 | **开放世界 / 零样本识别与持续学习** | 7 | FaceGCD (GFD)、RainbowPrompt、COOkeD、Visual‑Language Zero‑Shot Deepfake、Visual‑Language Model as Zero‑Shot Deepfake Detector、Bi‑Level Optimization for AI‑Generated Face Detection、Task‑Relevant Parameter & Token Selection (TR‑PTS) |
| 6 | **域适应与跨域迁移** | 5 | Collaborative Domain Adaptation for LLD (CDA)、CamFlow (Hybrid Motion Basis)、From Sharp to Blur (Event‑Camera Domain Adaptation)、Robotic View Action Recognition (ACTIVE）、Multi‑Modal UAVScenes (跨域标注) |
| 7 | **视频理解：行为识别、跟踪、轨迹预测** | 6 | Unified Spatial‑Temporal Modeling (Action+Tracking)、ACTIVE‑PC (Robotic View), GALTraj (Generative Active Learning for Trajectory), Social‑Pose (Pose‑based Trajectory), Efficient Video Distillation (GVD), Video Object Segmentation Memory (HMHI‑Net) |
| 8 | **数据集/基准发布** | 6 | Object Recognition Datasets Review、UAVScenes、AlphaDent、ACTIVE、Beta‑Classroom‑VQA (BAV‑Classroom‑VQA)、Leaf‑Wetness (Hydra‑Bench) |
| 9 | **安全与对抗** | 5 | Vision‑Language 对抗频域扰动、Deepfake 检测系列（HOLA、eKYC、Distil、CapRecover） |
| 10| **其他创新** | 13 | 3D‑GS pose‑free, Moiré Zero (MZNet), Spectral‑based Spatial Grouping (SSGformer), TIR‑Diffusion, ScanDiff (Gaze), Adaptive Time‑step Spike‑NeRF, Goal‑Based Vision‑Language Driving (NovaDrive/XYZ‑Drive), Reference‑Guided Diffusion Inpainting (MObI/AnydoorMed), Multi‑Modal Fashion Generation (LOTS), Omnimodal Referring Audio‑Visual Segmentation (OmniAVS), etc. |

**总体趋势**  
1. **Diffusion 逐步从“生成图像”演进为“跨任务通用先验”。** 2024‑2025 期间出现了 **任务驱动的图像恢复（EDTR）**、**视频蒸馏（GVD）**、**频域/光谱约束的医学/红外去噪（TIR‑Diffusion、FPGM）**、**多模态参考引导填充（MObI/AnydoorMed）** 等多样化场景。  
2. **视觉‑语言大模型的生态化**：从 **CLIP‑级对比学习数据精炼（HQ‑CLIP）** → **指令式交互（DeltaVLM）** → **多模态推理强化（VL‑Cogito、MoCHA）**，并伴随 **安全性评估（频域对抗、Deepfake 零样本检测）**。  
3. **3D 与 LiDAR 感知向 ****拓扑约束、图神经网络嵌入** 迁移，**TopoLiDM**、**Graph‑Guided Augmentation**、**Pose‑Free 3DGS** 展示了对几何一致性和大规模城市场景的可扩展性。  
4. **跨模态医疗/生物信息** 逐渐采用 **Flow‑Matching、Implicit Neural Representation、E(3)‑Equivariant 网络** 等 **可解释、低标注** 方案，以应对数据稀缺和不确定性。  
5. **开放世界识别、持续学习与自监督** 正在从 **特征前缀（FaceGCD）**、**Prompt‑Evolving（RainbowPrompt）**、**参数/Token 任务感知选择（TR‑PTS）** 等多维度进行探索。  

---

## 二、代表性工作细分  

### 1. Diffusion‑Driven 方法  

| 编号 | 论文 | 关键贡献 | 任务/实验 |
|------|------|----------|------------|
| **6** | **GVD: Guiding Video Diffusion Model for Scalable Video Distillation** | 首个基于扩散的 **视频蒸馏** 框架，联合蒸馏空间‑时间特征；在 MiniUCF 与 HMDB51 上 1.98% 与 3.30% 帧数达到 78.29% / 73.83% 原始性能 | 视频数据削减、动作识别 |
| **19** | **Exploiting Diffusion Prior for Task‑driven Image Restoration (EDTR)** | 将 **像素误差预恢复 + 少量去噪步** 融入扩散，避免冗余细节，显著提升多种低质量任务的视觉质量与上游任务表现 | 多因素图像降质恢复 |
| **33** | **ShortFT: Diffusion Model Alignment via Shortcut‑based Fine‑Tuning** | **Shortcut‑based**（少步）扩散链 + **轨迹保持** 少步模型，实现高效奖励函数对齐，显著超越全链路梯度方法 | 可控图像生成、RL‑对齐 |
| **73** | **TIR‑Diffusion: Diffusion‑based Thermal Infrared Image Denoising** | 将 **Stable Diffusion** 微调到 **潜空间 + 小波域** 损失，携带 **级联细化**，在真实红外噪声上实现零样本泛化 | 红外图像去噪 |
| **24** | **Spectral‑based Spatial Grouping Transformer (SSGformer)** | 将 **频谱分解 + 组注意力** 融合进 **All‑in‑One** 恶劣天气去噪框架，兼顾局部细节与全局频谱 | 多气象图像恢复 |
| **25** | **DACA‑Net: Degradation‑Aware Conditional Diffusion for Underwater Image Enhancement** | 通过 **双流轻量网络** 预测连续退化分数，条件扩散 **自适应噪声调度 + Swin‑UNet**；加入 **物理先验** 促进色彩恢复 | 水下图像增强 |
| **76** | **Frequency Prior Guided Matching (FPGM) for Semi‑Supervised Polyp Segmentation** | 发现 **息肉边缘频谱签名**，学习跨域 **频率先验** 并在未标记图像上执行 **幅度谱对齐**，显著提升跨设备分割鲁棒性 | 医学图像分割 |
| **57** | **TR‑PTS: Task‑Relevant Parameter & Token Selection** | 基于 **Fisher 信息矩阵** 选取细粒度可调参数，结合 **Token 合并** 实现高效微调；在 FGVC、VTAB‑1k 上超越全模型微调 | 参数高效微调 |
| **44** | **A Linear N‑Point Solver for Structure and Motion from Asynchronous Tracks** | **线性点位** 关系式处理 **任意时间戳** 的点对应，可兼容 **全局快门 / 滚动快门 / 事件相机**；提供 **速度 + 3D 点** 同时求解 | 运动估计、结构恢复 |
| **62** | **ScanDiff: Diffusion‑based Human Gaze Scanpath Prediction** | 将 **扩散模型 + Vision Transformer** 用于 **多样化注视轨迹** 生成，可文本条件驱动实现任务导向扫描 | 眼动预测 |
| **70** | **X‑NeMo: Expressive Neural Motion Reenactment via Disentangled Latent Attention** | 端到端 **1D 运动潜向量** + **跨注意力** 控制扩散生成，实现 **零样本** 人脸动画，显著降低 **身份泄漏** | 头像动画 |
| **71** | **Neural Multi‑View Self‑Calibrated Photometric Stereo** | 用 **隐式场** 同时学习 **几何、BRDF、光照**，无需光照校准或中间法线；对 **不对齐视角** 具鲁棒性 | 多光源形状恢复 |
| **53** | **Bi‑Level Optimization for Self‑Supervised AI‑Generated Face Detection** | **双层优化**：内部自监督预训练 ↔ 外部任务权重学习；后续 **GMM / 轻量感知器** 检测 AI 生成面孔，显著提升跨生成器泛化 | Deepfake 检测 |
| **51** | **DISTIL: Data‑Free Inversion of Suspicious Trojan Inputs via Latent Diffusion** | **数据无关** 的触发器逆向，利用 **扩散生成器** 在目标分类器引导下搜索触发器；在 BackdoorBench 中大幅提升恢复质量 | 后门防御 |

> **核心趋势**：  
> - **扩散模型的“任务化”**（从生成转向恢复、去噪、对齐、鲁棒性增强）正成为通用视觉先验。  
> - **少步/短链微调**（ShortFT、TR‑PTS）显著降低计算成本，适配大模型部署。  
> - **频率/光谱先验**（SSGformer、FPGM、TIR‑Diffusion）被证明是跨模态噪声/降质任务的有效约束。

---

### 2. 大规模视觉‑语言模型（VLM）与多模态推理  

| 编号 | 论文 | 创新点 | 任务/实验 |
|------|------|--------|-----------|
| **4** | **DeltaVLM: Interactive Remote Sensing Image Change Analysis** | 引入 **RSICA** 交互式多轮 **视觉‑文本对话**；采用 **Bi‑Temporal Vision Encoder** + **CSRM**（跨语义关系度量）+ **Instruction‑guided Q‑Former**；在 **ChangeChat‑105k** 上实现 **单轮+多轮** 超越现有 VLM | 遥感变化分析 |
| **16** | **HQ‑CLIP: Leveraging Large Vision‑Language Models to Create High‑Quality Image‑Text Datasets** | **LVLM‑驱动数据精炼**（正/负描述、短标签）生成 **VLM‑150M**，并在 **对比学习** 中加入 **负描述**；在 **零样本分类、跨模态检索** 上超越 10× 数据量的 CLIP | 数据提升、对比学习 |
| **10** | **On the Reliability of Vision‑Language Models Under Adversarial Frequency‑Domain Perturbations** | 通过 **频域结构扰动** 攻击 5 大 VLM（Qwen2/2.5、BLIP 等），暴露 **真实性/Caption** 任务的脆弱性；提出 **系统化评估协议** | 安全评估 |
| **21** | **Visual Language Models as Zero‑Shot Deepfake Detectors** | **零样本**
