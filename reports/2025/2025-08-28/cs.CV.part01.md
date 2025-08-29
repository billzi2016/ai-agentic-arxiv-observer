# 2025-08-28 · cs.CV · Part 1/1

> 论文数：96 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑08‑28 cs.CV 每日研究动态报告**  
（共 96 篇论文，约 14 页，约 3800 字）

---

## 1. 本日热点方向概览  

| 方向 | 涉及篇数 | 核心关键词 | 代表性模型 / 数据集 |
|------|----------|------------|-------------------|
| **医学视觉‑语言 / 安全部署** | 4 | VLM、PHI、隐私、离线部署 | MedFoundationHub、Google‑MedGemma3‑4B、Qwen2‑VL‑7B‑Instruct、LLaVA |
| **多模态/多任务密集预测** | 3 | Mamba、双向交互、跨尺度 | BIM (Bidirectional Interaction Mamba)、BI‑Scan、MS‑Scan |
| **音频/文本多模态编辑** | 2 | Diffusion、音频‑视觉对齐、噪声分支 | Audio‑Guided Visual Editing |
| **弱标签/多标签学习** | 2 | 单正标签、多标签、伪标签、AEVLP | GPR Loss、DAMP |
| **稀疏/高效推理（SNN、SPiking、低时延）** | 2 | Spiking Neural Network、tdIF、5 step | Ultra‑Low‑Latency SNNs |
| **显著目标检测 / 融合** | 2 | 不确定性图、RGB‑Depth‑Edge 融合 | DUP‑MCRNet |
| **多视角/鸟眼视图检测** | 3 | MVPD、BEV、特征金字塔 | MSMVD |
| **深度伪造检测与防御** | 6 | Real‑time Deepfake、低频扰动、图像指纹、意图‑感知 | SFMFNet、Disruptive Attacks、Veritas、HydraFake、FakeParts、Dyslexify |
| **3D 生成与重建（视频、点云、Gaussian、场景）** | 11 | Diffusion、Gaussian Splatting、Video‑to‑3D、BEV‑Fusion、Point‐Cloud压缩 | Droplet3D、G²Editor、DrivingGaussian++、FastFit、Re‑Densification、Radially‑Distorted Homographies 等 |
| **医学图像分割/诊断** | 9 | 脑/肝/胎儿 MRI、肺 CT、病灶分割、主动学习、路径学 | MedFoundationHub（评估）、Dual‑Model SKD、PathMR、Dino U‑Net、CardioMorphNet、Cerebral Corpus Callosum 随机化、Dental Caries DVCTNet、BMI‑估计、SafeSkin、RadGS‑Reg |
| **自监督 / 对抗 / 隐私攻击** | 4 | Split‑Inference、GAN‑重建、Typographic Attack、对抗扰动 | PFO、Dyslexify、Disruptive Attacks、Re‑Densification (兼隐私) |
| **跨模态语言‑视觉大模型 (LVLM / VLM) 对齐** | 5 | Self‑Judgment、Debiased、LLM‑指令、统一语音‑手势‑口语 | MedFoundationHub（GUI）、Improving Alignment in LVLMs、CogVLA、MobileCLIP2、GLaRE |
| **新型任务与数据集** | 7 | Golf Swing、空中姿态、航路‑导航、抽象概念、潜在分割、建筑‑3D、隐形水印、手写、Graffiti | CaddieSet、COMETH、S‑HArM、GENNAV、SYNBUILD‑3D、FakePartsBench、FW‑GAN |
| **高效训练 / 资源‑友好  (轻量化、蒸馏、RL、持续适配)** | 8 | 动态路由、R‑L‑RL、持续 test‑time adaptation、蒸馏、层次对齐 | Pref‑GRPO、DCFS、ADAM SLAM、DUO、MMG‑Vid、OneReward、FastFit、UR‑Densification |
| **基础模型在传统视觉任务中的迁移** | 6 | 迁移学习、Domain Adaptation、Uncertainty、基准评估 | DSAN、GPR Loss、SOTA DA、CAFG‑AS、IAENet、PointDGRWKV |
| **几何/物理感知** | 4 | 视图校准、Radial‑Distortion、Physics‑Informed 生成、逆向磁场 | Adam SLAM、Radially Distorted Homographies、PI‑GenMFI、Reverse Imaging |
| **解释性 / 可解释 AI** | 5 | Counterfactual、Concept Activation、全层一致性、CAV | CAVLI/ASAC、GCAV、Counterfactual Reasoning for Video QA、TIBET、SaferSkin |  

> **总体趋势**：  
> 1. **安全‑合规** 成为医学 VLM 与跨模态部署的核心议题（MedFoundationHub、PFO、Dyslexify）。  
> 2. **多模态融合**（音频‑视觉、RGB‑Depth‑Edge、LiDAR‑Camera、热‑事件）正向更细粒度、跨尺度交互迈进。  
> 3. **低时延/高效推理**（SNN tdIF、Mamba‑Bidirectional、Video‑LLM token pruning）在实时嵌入式和移动端获得显著突破。  
> 4. **生成模型从“单模态”转向 **“跨模态‑跨视角‑跨尺度”**（Droplet3D、DrivingGaussian++、FastFit）。  
> 5. **数据稀缺** 的领域（医学、3D、深伪）通过 **合成、域随机化、视频‑生成基准** 的创新得到缓解。  
> 6. **对齐与自评**（Self‑Judgment、Debiased Self‑Judgment、Self‑Knowledge Distillation）为 LLM/VLM 提供更稳健的内置校准手段。  

---

## 2. 代表性工作与细分主题

下面按主题逐一介绍每篇论文的核心贡献、技术亮点、实验设置及可复现资源。

### 2.1 医学视觉‑语言模型的安全部署  

| # | 论文 | 核心贡献 | 方法亮点 | 实验/数据 | 代码 |
|---|------|----------|----------|-----------|------|
| **1** | **MedFoundationHub** | 首个针对 **Medical VLM** 的 **GUI‑Toolkit**，实现离线、Docker‑orchestrated、单 GPU 部署。 | (1) 模型即插即用，兼容 Hugging Face；(2) 隐私‑preserving 推理（全局离线、无网络）；(3) 医生‑友好的评分界面。 | 5 种最新 VLM（Google‑MedGemma3‑4B、Qwen2‑VL‑7B‑Instruct、LLaVA‑1.5‑7/13B）在 **1015** 次病理学评分（结肠、肾）上评估。揭示 “off‑target”、 “vague reasoning”、 “terminology inconsistency”。 | ✅ 公开 GitHub (链接文中) |
| **9** | **Dual‑Model Weight Selection + SKD** | 通过 **双模型权重选择** + **自知识蒸馏（Self‑Knowledge Distillation）**，使轻量模型在 **胸片、CT、MRI** 三大医学影像上接近大模型性能。 | - 大模型权重初始化 → 两个轻模型；- SKD 让模型在同一数据上自行生成软标签，减少标注需求。 | 在公开数据集（ChestX‑Ray14、Lung‑CT、Brain‑MRI）上取得 **SOTA**（相较同类方法提升 2%~4%）。 | ✅ 代码公开 |

### 2.2 多任务密集预测（Mamba‑系列）  

| # | 论文 | 核心贡献 | 方法亮点 | 实验 |
|---|------|----------|----------|------|
| **2** | **Enhancing Mamba Decoder with Bidirectional Interaction** | 引入 **Bidirectional Interaction Scan (BI‑Scan)** 与 **Multi‑Scale Scan (MS‑Scan)**，在保持 **线性复杂度** 的同时实现 **跨任务信息完整保留**。 | - 同时实现 **task‑first** 与 **position‑first** 双向序列扫描；- 通过 MS‑Scan 支持不同尺度任务（如深度、语义、边缘）。 | 在 **NYUD‑V2** 与 **PASCAL‑Context** 两大基准上超过所有 SOTA（mIoU 提升 2.7%）。 |

### 2.3 音频驱动的视觉编辑  

| # | 论文 | 核心贡献 | 方法亮点 | 实验 |
|---|------|----------|----------|------|
| **3** | **Audio‑Guided Visual Editing with Complex Multi‑Modal Prompts** | 首次实现 **音频+多文本** 联合编辑 **无需额外训练** 的 diffusion 框架。 | - 采用零-shot 多模态编码器对齐音频空间与 diffusion 提示空间；- **Separate Noise Branching** 与 **Adaptive Patch Selection** 处理多模态、多编辑点。 | 在多场景编辑基准（文本+音频）上显著超越仅文本编辑（Recall@5 提升 14%）。 |

### 2.4 单正标签多标签学习  

| # | 论文 | 核心贡献 | 方法亮点 | 实验 |
|---|------|----------|----------|------|
| **4** | **More Reliable Pseudo‑labels, Better Performance** | 提出 **Generalized Pseudo‑Label Robust Loss (GPR Loss)** + **Dynamic Augmented Multi‑focus Pseudo‑labeling (DAMP)**，解决 SPML 伪标签噪声。 | - GPR Loss 在多来源伪标签下保持鲁棒；- DAMP 通过自适应聚焦提升标签质量。 | 在 **VOC‑2007、Pascal‑VOC、COCO‑ML, PASCAL‑2007‑ML** 四个数据集上实现 **SOTA**（mAP 提升 3.2%）。 |

### 2.5 超低时延 Spiking Neural Networks  

| # | 论文 | 核心贡献 | 方法亮点 | 实验 |
|---|------|----------|----------|------|
| **5** | **Ultra‑Low‑Latency SNNs with tdIF** | 设计 **Temporal‑Dependent Integrate‑and‑Fire (tdIF)** 神经元，使 **Spike** 具备 **时间顺序敏感性**，兼顾 **能耗不变**。 | - **Delay‑spike** 消除残余膜电位；- tdIF 在每个时间步动态调节累积与发放。 | 在 **COCO‑Object‑Detection** 与 **Lane‑Line‑Detection** 上 5 step 以内实现 **SOTA**（AP 提升 2.5%），显著降低推理时延。 |

### 2.6 显著目标检测（SOD）  

| # | 论文 | 核心贡献 | 方法亮点 | 实验 |
|---|------|----------|----------|------|
| **6** | **Graph‑Based Uncertainty Modeling for SOD** | **DUP‑MCRNet** 通过 **动态不确定性图卷积 (DUGC)** 与 **多模态协同融合 (MCF)** 提升细结构与边缘检测。 | - 稀疏图基于 **空间语义距离** 传播不确定性；- **可学习模态门** 加权 RGB、Depth、Edge。 | 在 **DUT‑S、ECSSD、HKU‑IS** 等常用 SOD 基准上取得 **Edge Precision** 提升 5%~9%。 |

### 2.7 多视角行人检测（MVPD）  

| # | 论文 | 核心贡献 | 方法亮点 | 实验 |
|---|------|----------|----------|------|
| **7** | **MSMVD** | 引入 **Multi‑Scale BEV Features**，将每个视角的多尺度图像特征投射到 **BEV**，再通过 **FPN** 融合。 | - **Scale‑by‑Scale 投影** 保留局部尺度信息；- 多视角特征金字塔提升 **大/小尺度一致性**。 | 在 **GMVD** 数据集上 **MODA** 提升 **4.5** 点，显著超越前 SOTA。 |

### 2.8 实时深伪检测  

| # | 论文 | 核心贡献 | 方法亮点 | 实验 |
|---|------|----------|----------|------|
| **8** | **SFMFNet** | 基于 **Spatial‑Frequency Hybrid Aware Module** + **Token‑Selective Cross Attention** + **Residual‑Enhanced Blur Pooling**，实现 **轻量化实时** 检测。 | - 同时捕获空间纹理与频域伪造痕迹；- 动态跨层注意力提升多尺度协同。 | 在 **FaceForensics++、Celeb‑DF、DeeperFake** 三大实时基准上 **FPS > 30**，误报率 < 2%。 |
| **27** | **Dyslexify** | 通过 **attention‑head 剪枝**（Typographic Circuit）在 **CLIP** 中实现 **无需微调** 的 **Typographic Attack** 防御。 | - 定位 CLIP 后半层注意头负责文字捕获；- 直接 ablate 提升抗攻击准确率 22.06%（ImageNet‑100‑typographic）。 | 开源 **Dyslexic CLIP** 系列模型。 |
| **31** | **Disruptive Attacks on Face Swapping** | 使用 **低频感知扰动**（基于 DWT）破坏 **Face‑Swapping** 生成过程，保持视觉自然度。 | - 生成 **频域‑空间** 双通道扰动；- **Encoder‑Perturb‑Generator‑Decoder** 联合训练。 | 在 **CelebA‑HQ、LFW** 上显著降低换脸成功率（↓ 58%），视觉质量几乎不变。 |
| **78** | **Veritas** | 将 **MLLM** 与 **Pattern‑Aware Reasoning**（计划、Self‑Reflection）相结合，提升 **真实场景深伪** 检测的 **泛化**。| - 两阶段训练：先学习通用模式，再注入推理链；- 使用 **HydraFake** 多域评估。| 在 **HydraFake** OOD 场景中 **F1** 提升 12% 以上。 |
| **79** | **FakePartsBench** | 发布 **81K** 视频数据集，聚
