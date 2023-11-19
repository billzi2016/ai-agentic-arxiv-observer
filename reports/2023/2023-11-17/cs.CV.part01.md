# 2023-11-17 · cs.CV · Part 1/1

> 论文数：61 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑11‑17 cs.CV 每日研究动态报告  

**来源**：arXiv 第 1 部分（共 61 篇）  

---

## 一、当日热点方向概览  

| 方向 | 关键技术/模型关键词 | 代表性论文（本文数） | 主要研究动机 |
|------|-------------------|----------------------|----------------|
| **医学影像分割‑自监督/半监督** | Segment Anything (SAM) → DefectSAM、UR‑SAM、MSE‑Nets、S4MI、Versatile Medical Seg, SSASS | 7篇 | ① 标注成本极高 → 采用零样本、半监督或自监督学习；② 多源、多注释冲突导致分割边界模糊；③ 需要在资源受限设备上保持精度。 |
| **多模态传感融合‑自动驾驶** | mmWave Radar、RF‑Tensor、CRUW3D、DSD‑DA、Domain‑Generalization 3D‑OD、A2XP | 5篇 | ① 仅依赖摄像头/激光雷达的感知易受光照、天气影响；② Radar RF tensor 可提供时空语义信息；③ 域偏差（不同城市、天气）严重，亟需通用化。 |
| **轻量化/二值化网络** | Binary‑HRNet (BiHRNet)、Archtree、AR‑Tree‑pruning、IR‑Bottleneck、MS‑Block | 3篇 | ① 边缘/嵌入式设备算力受限；② 二值化、结构化剪枝在保持性能的同时极大降低 FLOPs 与存储。 |
| **生成模型‑图‐文‑视频融合** | Diffusion、Face‑diffuser、Emu Video、Text‑to‑Sticker、SelfEval、MV‑Former | 6篇 | ① 生成式模型在高质量图像/视频生成、跨模态理解上取得突破；② 需要解决 **训练不平衡**、**时序一致性**、**评估难题**。 |
| **安全‑对抗/身份认证** | Universal Adversarial Perturbation (UAP)、BTC‑UAP、DeepFake Detection (MV), PUPGUARD, 2‑Factor Behaviour | 5篇 | ① 视觉系统易受对抗扰动；② 生物特征认证面临 **Puppet Attack**；③ 实时检测成本是部署瓶颈。 |
| **遥感‑多源融合与特征抽象** | Transformer‑based Heterogeneously Salient Graph (THSGR)、Landsat‑8 Band Selection UMDA、3D‑TexSeg | 3篇 | ① 多源（HSI、SAR、LiDAR）数据互补性未被充分利用；② 高维特征导致计算瓶颈；③ 需要少标注、低成本的地表监测方案。 |
| **其他工业/农业/空间应用** | DefectSAM (红外缺陷)、Date‑Fruit Disease, 3D‑Gaussian‑Splatting, etc. | 13篇 | ① 传统视觉在工业/农业/空间领域仍面临噪声、低分辨率、标注缺失等挑战。 |

> **总体趋势**：  
> 1. **从大模型到“可用大模型”**——基于 SAM、Diffusion 等基础模型，加入**自动 Prompt**、**不确定性校正**、**轻量化二值化**实现实际产品化。  
> 2. **自监督/半监督的复兴**：在标注稀缺或跨域任务（医学、遥感、3D OD）中，利用 **伪标签、对比学习、生成式自监督** 已成为主流。  
> 3. **多模态融合向低成本传感**（雷达、RF tensor、Wi‑Fi）倾斜，推动 **更鲁棒、全天候** 的感知体系。  
> 4. **安全威胁从图像扩展到视频、协议层**（Motion Vectors），并出现 **行为‑+‑特征双因素**的防护思路。  

---

## 二、代表性工作与核心贡献

### 1. 医学影像分割‑自监督/半监督

| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|------|----------|----------|----------|
| **[1]** | *Segment Anything in Defect Detection* | 将 **Segment Anything Model (SAM)** 迁移到**红外热成像缺陷检测**（DefectSAM），利用实验室高质量数据与专家 Prompt，实现对微小、弱缺陷的高召回率。 | 1) 基于**SAM**的通用分割框架；2) 通过**专家 Prompt**构造稀疏标注；3) 在噪声强、分辨率低的热图上超越 SOTA。 | 在多种金属材料上验证，缺陷尺寸估计误差显著下降。 |
| **[4]** | *SSASS: Semi‑Supervised Approach for Stenosis Segmentation* | 提出**伪标签+结构化数据增强**的半监督冠状动脉狭窄分割，仅用单一模型在 **ARCADE** 挑战中夺冠。 | ① 依据血管结构做专属 **数据增强**；② **伪标签** 迭代精炼；③ 省去模型集成，提高推理效率。 | 在 ARCADE Stenosis Detection 赛道上取得最高分。 |
| **[6]** | *Shifting to Machine Supervision…* (S4MI) | 系统化评估 **自监督** 与 **半监督** 在医学图像 **分类/分割** 上的效能。揭示 **自监督** 在分类任务中可超越全监督；**半监督** 在分割任务中能以 **50%** 标注量匹配全监督表现。 | ① 构建统一 **S4MI** 流水线；② 开源代码促进复现；③ 引入 **成本‑效益** 评价指标。 | 三个公开医学数据集（肺部 CT、眼底、皮肤）上验证。 |
| **[26]** | *Enhancing the Reliability of SAM for Auto‑Prompting Medical Image Segmentation* (UR‑SAM) | 通过 **不确定性估计 + Prompt Augmentation** 将 SAM 的全自动分割可靠性提升 **10.7%–13.8% Dice**，且**无需微调**。 | ① **定位框** 自动生成 + 多 Prompt 采样；② **不确定性矩阵** 引导后处理；③ 端到端 **3D 多器官** 分割实验。 | 两个公开 3D 数据集（35 器官）验证。 |
| **[15]** | *MSE‑Nets: Multi‑annotated Semi‑supervised Ensemble Networks* | 解决 **医学标注多专家冲突** 与 **标注稀缺** 的双难题：① **NPCE** 区分像素级一致/不一致标注；② **MNPS** 通过一致伪标签扩充无标注数据。 | ① 多网络集成降低单模型偏差；② 通过 **Jaccard + 4%** 接近完全标注上限；③ 只需 **2.25%** 多注释数据。 | 在 **ISIC**（皮肤）与 **RIGA**（眼底）两个数据集上实现 SOTA。 |
| **[36]** | *Versatile Medical Image Segmentation Learned from Multi‑Source Datasets via Model Self‑Disambiguation* | 利用 **Partial / Sparse 标注** 的多源数据，提出 **Self‑Disambiguation**、**Prior‑Knowledge 注入**与 **Imbalance Mitigation**，实现跨设备、跨协议的统一分割模型。 | ① **自纠错网络** 自动判别噪声标注；② 融合 **模态/数据/类别** 不平衡的专用正则。 | 在 8 种来源的腹部 CT/MRI 数据上超越 SOTA。 |

> **共性**：  
> - **零样本/少样本**：利用 SAM、Prompt、伪标签或自监督特征；  
> - **不确定性或多标注处理**：NPCE、UR‑SAM、MSE‑Nets 明确把 “标注冲突” 当作信息而非噪声。  
> - **跨域/跨模态**：S4MI、Versatile Medical Seg 在不同成像模态之间共享特征。

### 2. 多模态传感融合‑自动驾驶

| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|----------|
| **[2]** | *Vision meets mmWave Radar: 3D Object Perception Benchmark* | 发布 **CRUW3D**（66 K 同步摄像头‑雷达‑LiDAR）数据集，首次提供 **RF Tensor**（含时空语义）雷达格式，促进 **Camera+Radar** 融合。 | ① **RF tensor** 包含 3D 位置 + 动态光谱；② 标准化 **同步/标定** 流程；③ 为 **深度学习** 直接利用雷达时序特征打开新入口。 | 多种天气、光照场景下验证，提升 3D 检测鲁棒性。 |
| **[20]** | *DSD‑DA: Distillation‑based Source Debiasing for Domain Adaptive Object Detection* | 引入 **Distillation‑based Source Debiasing (DSD)** 消除 **源域偏差**，并配合 **Target‑Relevant Object Localization Network (TROLN)** 与 **Domain‑aware Consistency Enhancing (DCE)**，实现目标 **分类‑定位同步**。 | ① 通过教师模型 **蒸馏** 提取域不可知特征；② **混合源‑目标** 数据强化定位；③ **分类‑定位协同** 改善 DAOD。 | 在 **Cityscapes → Foggy Cityscapes**、**Sim10k → Cityscapes** 上显著超越 SOTA。 |
| **[46]** | *Domain Generalization of 3D Object Detection by Density‑Resampling* | 提出 **PDDA**（Physical‑aware Density‑based Data Augmentation）与 **多任务学习**（检测+自监督 3D 场景恢复），并首次实现 **Test‑time Adaptation** 对未见目标域进行快速参数调节。 | ① **密度感知** 扩充点云稀疏度差异；② **自监督场景重建** 帮助编码器捕捉细粒度特征；③ **在线适配** 在测试时微调 Encoder。 | 跨 **KITTI**, **Waymo**, **nuScenes** 多数据集验证，领先现有 SDG 方法。 |
| **[45]** | *A Language Agent for Autonomous Driving* (Agent‑Driver) | 将 **大型语言模型 (LLM)** 作为认知层，搭配 **工具库**、**记忆** 与 **链式思考** 完成从感知到决策的端到端管线。 | ① LLM 驱动 **交叉模态推理**；② 支持 **Few‑shot** 与 **可解释** 决策；③ 在 **nuScenes** 上实现显著性能提升。 | 实验展示在复杂城市场景中规避错误规划的能力。 |
| **[9]** | *A2XP: Towards Private Domain Generalization* | 提出 **Attend to eXpert Prompts (A2XP)**，在 **隐私保护** 前提下通过 **Expert Prompt** 优化源域方向，再用两路 **Embedder** 融合，实现 **无模型泄露** 的域泛化。 | ① 两阶段 **Prompt‑Guided** 学习；② **私有化**：不泄露网络结构；③ 在多源视觉任务上取得 SOTA。 | 在 **Office‑Home**, **DomainNet** 等标准 DG 基准测试。 |

> **共性**：  
> - **传感层面的新数据格式**（Radar RF Tensor）推动算法从 **2D‑CNN** 向 **时空‑3D‑Transformer** 迁移。  
> - **源域偏差/密度差异** 是跨域 3D 检测的关键瓶颈，**蒸馏 + 自监督** 成为主要突破口。  
> - **语言模型** 开始承担高层决策，形成 **感知‑推理‑规划** 的统一框架。

### 3. 轻量化与二值化网络

| 编号 | 论文 | 核心贡献 | 方法亮点 |
|------|------|----------|----------|
| **[5]** | *BiHRNet: A Binary high‑resolution network for Human Pose Estimation* | 将 **HRNet** 关键点提取能力与 **Binary Neural Network (BNN)** 结合，提出 **IR‑Bottleneck** 与 **MS‑Block** 结构，显著降低算力且 **PCKh 87.9**（MPII） / **mAP 70.8**（COCO）超越所有二值姿态估计模型。 |
| **[28]** | *Archtree: on‑the‑fly tree‑structured exploration for latency‑aware pruning* | 在结构化剪枝中引入 **树形并行搜索** 与 **实时硬件延迟估计**，实现在给定 **Wall‑Clock** 预算下更高保真度的模型压缩。 |
| **[43]** | *SENetV2: Aggregated dense layer for channelwise and global representations* | 在 **Squeeze‑Excitation** 模块中加入 **多分支 Dense Layer**，提升全局/通道特征捕获能力，保持参数增幅几乎为零的情况下取得 **Classification Accuracy** 显著提升。 |

> **趋势**：在边缘/移动端的 **实时** 应用需求驱动 **二值化**、**结构化剪枝** 与 **高效全局注意力** 的快速迭代。  

### 4. 生成模型‑图‑文‑视频融合

| 编号 | 论文 | 核心贡献 | 方法亮点 |
|------|------|----------|----------|
| **[8]** | *High‑fidelity Person‑centric Subject‑to‑Image Synthesis* (Face‑diffuser) | 使用 **两路专用 Diffusion**（Scene‑TDM 与 Subject‑SDM）并通过 **Saliency‑adaptive Noise Fusion (SNF)** 在每一步自动完成 **噪声空间的空间混合**，实现人物‑场景共同高保真生成。 |
| **[39]** | *Emu Video: Factorizing Text‑to‑Video Generation by Explicit Image Conditioning* | 将文本‑视频生成分解为 **文本→图像** + **图像→视频** 两阶段，并提出 **调整噪声调度** 与 **多阶段训练**，在 **1080p** 质量下超越 Imagen Video、PYOCO、Make‑A‑Video。 |
| **[38]** | *SelfEval: Leveraging the discriminative nature of generative models for evaluation* | 首次利用生成模型自身的 **likelihood** 对真实图像进行 **文本‑图像匹配**（CLIP‑free），在 **Winoground**、**COCO‑Captions** 等基准上实现人与人类评估高度一致的自动度量。 |
| **[48]** | *Multi‑entity Video Transformers
