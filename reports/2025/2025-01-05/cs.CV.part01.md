# 2025-01-05 · cs.CV · Part 1/1

> 论文数：33 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑01‑05 cs.CV 研究动态报告**  
（共计 33 篇论文，涵盖道路感知、视频隐式表示、跨模态大语言模型、医学影像公平、协同感知安全、遥感联邦学习、深度估计、生成‑编辑、视觉推理等热点方向）

---

## Ⅰ. 当日热点主题概览  

| 主题 | 主要关注点 | 代表性论文（序号） |
|------|------------|-------------------|
| **道路与基础设施智能评估** | 基于图像的路面纹理提取、滑移阻力（MTD）预测 | 1 |
| **视频隐式表示与压缩** | NeRV‑style INR、元学习加速、4D/伪4D 高效生成 | 2、31 |
| **多模态大语言模型（MLLM）效率提升** | 视觉 Token 大幅裁剪、信息保持、训练/推理加速 | 3、25 |
| **医学影像公平与高效分割** | 数据集种族偏差、噪声容忍原型、扩散＋NCA 轻量分割 | 4、5、7、13 |
| **协同感知与对抗安全** | 空间‑时间恶意车体检测、Benjamini‑Hochberg 统计检验 | 6 |
| **遥感联邦学习 & 少样本检测** | CLIP‑Prompt 联邦学习、跨尺度特征融合、少样本检测的泛化增强 | 9、12、29 |
| **通用零‑Shot深度估计** | 统一 ERP 表示、跨视场（fisheye/360）零样本迁移 | 10 |
| **Diffusion‑Driven图像生成/编辑** | 指令驱动生成、跨模态 Prompt、面部化妆图像、3D 场景布局 | 14、18、17 |
| **视觉‑语言模型压缩与 Prompt 学习** | 大规模 VLM（CLIP）在联邦场景的 Prompt‑Only 训练 | 9 |
| **视觉推理与模态失衡** | SIMPLE→HARD 迁移、图‑文本对齐、链式思考（CoT） | 30 |
| **边缘检测与像素级特征选择** | Extractor‑Selector 像素自适应融合 | 20 |
| **骨骼动作识别与运动动态** | Taylor‑enhanced 骨架、ST‑GCN 与 Hyperformer 对比 | 26 |
| **手术器械实时检测** | YOLOV9 改进、PGI 与 Go‑ELAN 结构 | 27 |
| **多光谱行人检测（稀疏标注）** | 伪标签质量提升、跨模态权重自适应 | 28 |
| **历史彩色摄影恢复** | 基于染料光谱/色度数据的 Dufaycolor 颜色重建 | 33 |
| **其他** | 视听记忆/语言解码（23）、多视图聚类平衡（22）等 | 23、22 |

> **总体趋势**：  
> 1. **Diffusion 与扩散模型**正从图像生成渗透到医学分割、单目深度、3 D 场景合成等高效轻量化方向。  
> 2. **元学习 / Prompt‑Only 训练**成为应对大模型高计算/通信成本的主流手段（MetaNeRV、FedRSCLIP、Prompt‑Learning）。  
> 3. **公平性与数据偏差**在医学影像和跨地域遥感中被系统化地量化与缓解（种族偏差搜索、噪声容忍原型）。  
> 4. **协同感知与安全**在自动驾驶场景中加入空间‑时间异常检测，以对抗新型盲区混淆攻击。  
> 5. **跨模态大语言模型**继续向 “视觉‑文本‑视频” 多模态统一演进，重点在于 **token 精简、prompt 对齐、轻量迁移**。

---

## Ⅱ. 主题细分与代表性工作深入解读  

### 1. 道路与基础设施智能评估  
**[1] Journey into Automation: Image‑Derived Pavement Texture Extraction and Evaluation**  
- **任务**：从道路图像中自动提取纹理特征并预测 **Mean Texture Depth (MTD)**，用于评估沥青路面防滑性能。  
- **核心贡献**  
  1. 提出低成本获取 **3 D 路面纹理** 的图像采集方案。  
  2. 设计多层次 3 D 图像处理管线，构造能刻画纹理深浅、粗糙度等多维特征。  
  3. 基于 **Gradient Boosting Tree (GBT)** 搭建多变量回归模型，R² 达 **0.9858**，现场相对误差 < 10%。  
- **实验**：在真实路段进行现场测试，显著优于传统基于光学/激光的测量方法。  
- **意义**：实现了从原始图像到 **MTD 预测** 的端到端自动化，为道路维护提供快速、经济的质量评估工具。

### 2. 视频隐式表示与压缩  
**[2] MetaNeRV: Meta Neural Representations for Videos with Spatial‑Temporal Guidance**  
- **任务**：提升 NeRV（隐式视频表示）在 **大量多样视频** 上的适配速度与质量。  
- **核心思路**  
  - 采用 **元学习** 框架学习参数初始化，使新视频只需少量迭代即可收敛。  
  - 引入 **空间‑时间引导**：  
    * **Spatial guidance**：多尺度损失捕获不同分辨率信息。  
    * **Temporal guidance**：渐进式学习逐步增加拟合帧数，提升时序一致性。  
- **结果**：在多数据集上实现更快的表示学习与压缩效果，显著超越原始 NeRV。  

**[31] GS‑DiT: Advancing Video Generation with Pseudo 4D Gaussian Fields through Efficient Dense 3D Point Tracking**  
- **任务**：在视频生成中加入 **4D（空间‑时间）控制**（相机姿态、镜头运动），解决现有方法缺乏多视角、变焦等摄像机运动控制的问题。  
- **技术路线**  
  - 通过 **Dense 3D Point Tracking (D3D‑PT)** 构建 **伪 4D 高斯场**，对每帧进行渲染。  
  - 在渲染结果上 **微调预训练的 DiT**（Diffusion Transformer），实现视频内容在不同相机参数下保持一致。  
  - D3D‑PT 在精度上超过 SOTA 稀疏追踪（SpatialTracker），推理加速两位数。  
- **贡献**：首次将 **伪 4D 高斯场** 与 video‑DiT 结合，实现 **camera‑centric 4D 控制**，对电影级特效具有实际价值。

### 3. 多模态大语言模型（MLLM）加速与轻量化  

**[3] FOLDER: Accelerating Multi‑modal Large Language Models with Enhanced Performance**  
- **背景**：视觉 Token 序列往往非常长，导致 MLLM 推理/训练成本高。  
- **方法**：提出 **FOLDER**（Plug‑and‑play）模块，在视觉 backbone 前端进行 **Token Reduction**。  
  - 通过系统性信息损失分析，挑选 **保留关键视觉信息** 的降维策略（如 salient‑region pooling、层次抽样）。  
  - 可直接嵌入多种 MLLM（如 Flamingo、LLaVA），在 **去除至多 70%** Token 的情况下仍保持或提升原有性能。  
- **实验**：在多个跨模态基准上验证，训练加速、显存占用显著下降，且在 Zero‑Shot 与 Fine‑Tuned 场景均表现领先。  

**[25] Efficient Architectures for High Resolution Vision‑Language Models**  
- **目标**：提升 VLM 在 **高分辨率图像** 中的细粒度识别能力，同时保持参数规模不增。  
- **创新**：提出 **Pheye** 架构，采用 **分层卷积‑注意力混合** 与 **稀疏 Patch Sampling**，专为 **scene‑text、细节识别** 设计。  
- **结果**：在高分辨率基准（如 TextVQA‑HR）上实现显著提升，且参数量低于同等规模传统 VLM。  

### 4. 医学影像公平、分割与噪声容忍  

**[4] Unsupervised Search for Ethnic Minorities’ Medical Segmentation Training Set**  
- **问题**：医学分割数据集在种族分布上高度偏向白人，导致模型在少数族裔上表现下降。  
- **方案**：利用 **贪心搜索** 在已有数据集中挑选 **最接近目标族裔分布** 的子集进行训练。  
- **实验**：在 SLO fundus 数据上针对 **Black** 族裔进行验证，显著提升分割准确率，展示了低成本的偏差缓解路径。  

**[5] MedSegDiffNCA: Diffusion Models With Neural Cellular Automata for Skin Lesion Segmentation**  
- **任务**：使用 **Diffusion** 进行皮肤病灶分割，同时降低模型参数。  
- **三种改进**：  
  1. **Multi‑MedSegDiffNCA**：多层次 NCA 框架，逐层细化噪声估计。  
  2. **CBAM‑MedSegDiffNCA**：加入 **通道‑空间注意力**（CBAM）提升特征表达。  
  3. **MultiCBAM‑MedSegDiffNCA**：结合上述并加入 **RGB 通道损失** 提供语义引导。  
- **结果**：Dice = 87.84%，参数仅为 Unet 的 **1/60‑1/110**，展示了在 **资源受限医疗环境**中的可行性。  

**[7] Enhancing Contrastive Learning for Retinal Imaging via Adjusted Augmentation Scales**  
- **发现**：传统对比学习在医学影像上因 **正负样本密度高** 导致学习效果不佳。  
- **措施**：系统比较 **弱增强 vs. 强增强** 的影响，实验表明 **弱增强** 更适合医学图像，提升 MESSIDOR2 上 AUROC 从 0.838 → 0.848，AUPR 从 0.523 → 0.597。  

**[13] Noise‑Tolerant Hybrid Prototypical Learning with Noisy Web Data**  
- **任务**：在仅有 **少量干净标注**、海量噪声网页图像的情形下学习稳健分类器。  
- **核心**：提出 **SimNoiPro** 损失，生成 **噪声容忍混合原型**（clean + noise‑tolerant），并通过相似度最大化将两类原型拉近，实现对噪声的显式建模。  
- **实验**：在两套扩展 Few‑Shot 分类基准上均取得 **SOTA**，证明对噪声多样性的有效利用。  

### 5. 协同感知与对抗安全  

**[6] GCP: Guarded Collaborative Perception with Spatial‑Temporal Aware Malicious Agent Detection**  
- **背景**：车联网协同感知通过共享 BEV（鸟瞰图）信息提升安全，但易受 **恶意信息注入** 攻击。  
- **攻击**：提出 **Blind Area Confusion (BAC)** 攻击，利用单帧异常难以检测。  
- **防御**：  
  - **空间一致性**：Confidence‑scaled **Spatial Concordance Loss**。  
  - **时间异常**：在低置信区域重建历史 motion flow。  
  - **双域 Benjamini‑Hochberg 检验** 融合空间‑时间异常得分。  
- **效果**：在多种攻击场景下 AP@0.5 提升 **5‑34%**，显著超过现有 CP 防御方法。  

### 6. 遥感联邦学习、少样本检测与跨模态预测  

**[9] FedRSClip: Federated Learning for Remote Sensing Scene Classification Using Vision‑Language Models**  
- **难点**：VLM（如 CLIP）参数量巨大，传统联邦学习的通信成本不可接受。  
- **解决方案**：仅对 **Prompt** 进行学习，提出 **双 Prompt 机制**：  
  - **Shared Prompt**：全局知识共享。  
  - **Private Prompt**：本地适应。  
- **约束**：  
  - **Dual Prompt Alignment**：保持全局一致性。  
  - **Cross‑Modal Feature Alignment**：对齐文本‑图像特征。  
- **实验**：构建 **Fed‑RSIC** 数据集（三源遥感分类），在数据异构、通信受限下显著超越传统联邦基线。  

**[12] Generalization‑Enhanced Few‑Shot Object Detection in Remote Sensing (GE‑FSOD)**  
- **任务**：在遥感高分辨率影像中实现 **few‑shot** 目标检测。  
- **创新**  
  1. **CFPAN**：跨层金字塔注意力网络提升多尺度特征表达。  
  2. **MRRPN**：多阶段 Region Proposal Network 改进候选框质量。  
  3. **GCL**：广义分类损失缓解少样本分类偏差。  
- **结果**：在 DIOR 与 NWPU VHR‑10 上达到 **SOTA** few‑shot 检测性能。  

**[29] Tighnari: Multi‑modal Plant Species Prediction Based on Hierarchical Cross‑Attention Using Graph‑Based and Vision Backbone‑Extracted Features**  
- **场景**：利用 88 k 条欧洲植物调查记录及对应卫星影像、气候、土壤等多模态数据，预测 4 712 种植物分布。  
- **方法**：  
  - **图结构特征构建 + 结果校正**（Graph‑based 特征融合）。  
  - **双模态 Backbone**：Swin‑Transformer 负责时序立方体特征，视觉 backbone 负责图像特征。  
  - **层次交叉注意力**实现多模态信息的深度融合。  
- **训练技巧**：10‑fold cross‑fusion fine‑tuning + Threshold Top‑K 后处理。  
- **表现**：在大规模跨时空预测任务中显著优于单模态基线。  

### 7. 零‑Shot深度估计与RF射线追踪  

**[10] Depth Any Camera (DAC): Zero‑Shot Metric Depth Estimation from Any Camera**
