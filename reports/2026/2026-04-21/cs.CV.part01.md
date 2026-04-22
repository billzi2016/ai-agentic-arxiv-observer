# 2026-04-21 · cs.CV · Part 1/1

> 论文数：114 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑04‑21 cs.CV 当日研究动态报告  

> **报告撰写原则**  
> 1. 完全基于论文摘要，禁止捏造信息。  
> 2. 保留所有专有名词、模型、数据集、方法名称（不翻译）。  
> 3. 每篇论文均给出核心贡献、技术要点、任务场景、使用的数据集或实验设置。  
> 4. 同一研究方向的论文先给出整体趋势概括，再逐篇指出差异与亮点。  
> 5. 结构化呈现：热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势。  
> 6. 兼顾学术性与科普性，力求非专业读者亦能把握核心要义。  

---

## Ⅰ. 热点方向概览  

| 方向 | 主要研究议题 | 关键技术趋势 |
|------|--------------|--------------|
| **自动驾驶感知与几何增强** | 稀疏/碎片化场景下的 BEV 感知、恶劣天气、同步定位 | **几何先验＋在线拓扑重建**（LG‑FA、AutoAWG、GOLD‑BEV） |
| **3D Gaussian Splatting (3D‑GS) 及渲染加速** | 高效渲染、视角自适应、编辑与跨域迁移 | **Gaussian‑Tile 减少**（AdaGScale）、**视角自适应尺度**（AdaGScale）、**语言驱动编辑**（TransSplat、FluSplat） |
| **多模态/跨域视觉语言模型 (VLM) 与基础模型融合** | 医学图像度量、细粒度推理、跨域鲁棒、少样本学习 | **应用层适配**（Cellpose‑SAM+ASTM、InHabit、PLaMo 2.1‑VL）、**多模态测试时适配**（AdaPGC） |
| **生成式图像/视频编辑与控制** | 高质量编辑、实时交互、可解释奖励、难样本采样 | **结构化奖励分配**（OTCA、HP‑Edit、AE‑Slides） 、**难度感知自适应采样**（Patch Forcing） |
| **稀疏/小目标检测与高分辨率推理** | 小目标检测、切片策略、记忆稀疏、计算/功耗约束 | **自适应切片**（ASAHI）、**训练‑免费 token 剪枝**（ST‑Prune） |
| **安全、可信与可解释** | 伪造/攻击检测、解释性可信度、后验校准 | **解释基可靠性指标**（IoU‑差异）、**视觉对抗检测**（VCE）、**后置校准**（VLM‑ Arbiters） |
| **基准、挑战与评测** | 低功耗视觉、跨域 3D 重建、医学异常检测、图像失真、面部活体 | **标准化 benchmark**（LPCVC 2025、BALTIC、DistortBench、LoViF 2026、PC2Model） |

---

## Ⅱ. 代表性工作与核心贡献  

### 1. 自动驾驶感知与几何增强  

| 编号 | 论文 | 贡献要点 | 任务/数据集 | 亮点 |
|------|------|----------|--------------|------|
| **[1]** | *Localization‑Guided Foreground Augmentation in Autonomous Driving* | 提出 **LG‑FA** 插件式模块：① 逐帧 BEV 预测累计成稀疏全局向量层；② 通过类约束几何对齐同时改进定位与拓扑补全；③ 将增强前景重投影回全局帧，实现几何完整性和时间稳定性提升。| nuScenes 挑战序列（雨、夜、雪）| 与现有 BEV 骨干无缝集成，显著降低定位误差并提升拓扑一致性。|
| **[6]** | *AutoAWG: Adverse Weather Generation with Adaptive Multi‑Controls for Automotive Videos* | 可控的恶劣天气视频生成框架：语义引导的自适应多控制融合、基于消失点的时序合成、Mask‑training 增强长序列稳定性。| nuScenes 验证集 | 在无首帧条件下 FID/FVD 分别下降 50% / 16.1%，并保持安全关键目标的结构完整。|
| **[48]** | *GOLD‑BEV: Ground and Aerial Data for Dense Semantic BEV Mapping of Dynamic Scenes* | 利用同步空中影像进行 **密集 BEV 语义映射**：空中俯视图提供全局稠密标签，使用 pseudo‑aerial teacher 生成伪标签并可自行合成伪空中 BEV 供弱监督。| 自行收集的车载 + 空中同步数据 | 通过空中‑地同步解决移动物体的标注稀疏，提升动态场景语义一致性。|
| **[7]** | *Explore Like Humans: Autonomous Exploration with Online SG‑Memo Construction for Embodied Agents* | **ABot‑Explorer**：把 **Large Vision‑Language Models (VLMs)** 用于 **Semantic Navigational Affordances (SNA)** 提取，在线构建层次化 SG‑Memo，实现人类式探索效率与语义覆盖。| InteriorGS 扩展数据（带 SNA、SG‑Memo 注释） | 首次在纯 RGB、在线记忆构建与探索之间实现闭环，显著提升覆盖率与效率。|

**共性**：这些工作均围绕 **“稀疏几何信息+语义先验”** 的思路，对抗恶劣天气、稀疏标注或定位漂移。  
**差异**：LG‑FA 着重 **几何对齐与局部拓扑恢复**；AutoAWG 强调 **视频层面的天气纹理与安全目标保持**；GOLD‑BEV 引入 **空中图像作为全局几何监督**；ABot‑Explorer 则把 **大模型的语义认知** 注入到探索记忆。  

### 2. 3D Gaussian Splatting（3D‑GS）渲染加速与编辑  

| 编号 | 论文 | 贡献要点 | 关键实验 | 亮点 |
|------|------|----------|----------|------|
| **[4]** | *AdaGScale: Viewpoint‑Adaptive Gaussian Scaling in 3D Gaussian Splatting to Reduce Gaussian‑Tile Pairs* | 根据 **外周颜色贡献** 估计对每个 Gaussian 的有效 Tile 数，动态缩放可视范围，使低重要性 Gaussian 参与的 Tile 更少。| 城市规模场景，GPU 实验 | 13.8× 渲染加速，仅 0.5 dB PSNR 损失。|
| **[60]** | *TransSplat: Unbalanced Semantic Transport for Language‑Driven 3DGS Editing* | 将 **语言编辑** 映射为 **视图‑不平衡语义传输**：构建可见 Gaussian ↔ 编辑原型对应，利用 transport residual 抑制泄漏，实现局部语义编辑精准控制。| 多视角编辑基准 | 超越仅视图一致性的编辑基线，提升局部编辑准确性与结构一致性。|
| **[105]** | *FluSplat: Sparse‑View 3D Editing without Test‑Time Optimization* | 通过 **跨视图正则化** 在训练阶段强制多视角编辑一致，随后 **一次前向** 将编辑视图提升为 3DGS，无需测试时迭代优化。| 稀疏视角数据集 | 大幅降低编辑推理时间，保持编辑质量。|
| **[107]** | *Gaussians on a Diet: High‑Quality Memory‑Bounded 3D Gaussian Splatting Training* | 训练期间交替 **增删 Gaussian**，在保持渲染质量的同时把峰值显存降低至原来的 20%。| 多真实场景，Jetson AGX Xavier | 首次实现 **边缘设备上端到端 3DGS 训练**。|

**共性**：针对 3DGS 的 **计算/显存瓶颈** 进行 **结构化稀疏**（AdaGScale、Gaussians on a Diet）或 **编辑一致性**（TransSplat、FluSplat）优化。  
**差异**：AdaGScale 通过 **几何‑颜色贡献** 动态缩放；TransSplat 强调 **语言‑语义对应**；FluSplat 用 **跨视图损失** 直接在训练中约束；Gaussians on a Diet 关注 **训练显存** 的动态管理。  

### 3. 多模态 / Vision‑Language 基础模型的跨域适配  

| 编号 | 论文 | 任务 | 方法亮点 | 使用的基础模型/数据 |
|------|------|------|----------|-------------------|
| **[2]** | *Bridging Foundation Models and ASTM Metallurgical Standards for Automated Grain Size Estimation* | 微观金属晶粒尺寸自动化评估 | 把 **Cellpose‑SAM** 迁移到微观图像，加入 **ASTM Jeffries 计划** 的拓扑梯度追踪；展示 **2‑样本 few‑shot** 预测误差仅 1.5% MAPE。| Cellpose‑SAM、Qwen2.5‑VL‑7B、U‑Net |
| **[3]** | *CXRMate‑2: Structured Multimodal Temporal Embeddings …* | 胸片放射报告自动生成 | **结构化多模态时序嵌入** + **高分辨率视觉特征压缩**，实现 **可扩展的强化学习**（GRPO）优化报文语义与放射医生报告对齐。| MIMIC‑CXR、CheXpert Plus、ReXgradient，基于 LLM 解码器 |
| **[11]** | *Multi‑modal Test‑time Adaptation via Adaptive Probabilistic Gaussian Calibration* | 多模态 TTA（分布迁移） | **自适应高斯校准** + **对称性消除**（对抗模态不平衡），显著提升跨域鲁棒性。| 无特定模型，仅提出概率高斯框架 |
| **[14]** | *BALTIC: Benchmark for 3D Reconstruction Across Air/Underwater Domains* | 空/水两介质下 3D 重建评估 | 统一 **COLMAP → NeRF / 3D‑GS** 流水线，并展示 **白平衡预处理** 在 Gaussian Splatting 上可媲美专用水下方法。| 多媒体水池实验、13 个子数据集 |
| **[21]** | *Benchmarking Vision Foundation Models for Domain‑Generalizable Face Anti‑Spoofing* | 跨域活体检测 | 对 **15 种视觉基模型**（包括 DINOv2）系统评测；基于 **FAS‑Aug、PDA、APL** 提出新 SOTA。| MICO 与 LSD 协议 |
| **[34]** | *PLaMo 2.1‑VL Technical Report* | 日语 VLM（工厂工具识别、基础设施异常） | 轻量化 VLM（8B/2B）+ **大规模合成日语数据管线**，在 **JA‑VG‑VQA‑500** 与 **Japanese Ref‑L4** 上 SOTA。| 自研 VLM，面向边缘部署 |
| **[44]** | *Air‑Know: Arbiter‑Calibrated Knowledge‑Internalizing Robust Network* | 组合图像检索（CIR）噪声三元组问题 | **外部先验仲裁（MLLM）** → **轻量代理内部化** → **双流对齐**，突破 NTC 场景下的噪声传播。| 多模态大语言模型（MLLM）用于构造高精度锚点 |
| **[45]** | *HarmoniDiff‑RS: Training‑Free Diffusion Harmonization for Satellite Image Composition* | 卫星图像合成光谱调和 | **Latent Mean Shift** + **时步潜在融合**，无需训练直接在 **fMoW** 上实现风格一致。| 预训练 Diffusion, Latent‑level操作 |
| **[84]** | *Environmental Understanding Vision‑Language Model for Embodied Agent* | VLM 在 embodied 环境中的**环境理解** | 四大技能微调（感知、规划、动作评估、目标识别）+ **GRPO** 细化；在 **ALFRED** 上提升 8.86% 成功率。| 主流 VLM（未指明） |
| **[85]** | *If you're waiting for a sign…* | VLM 对 **视觉注入**（可信边界） 的鲁棒性评估与防御 | 构建 **dual‑intent dataset**，提出 **多代理防御**（感知‑决策分离）来检测恶意视觉注入。| 7 种 LLM/VLM 代理 |
| **[96]** | *Lucky High Dynamic Range Smartphone Imaging* | 手机 HDR 增强 | **线性原始像素的凸组合** 方式，避免 GAN 产生的幻影；仅需 **合成数据** 训练即可实现 0‑shot 泛化。| 轻量网络，适配移动端 |
| **[98]** | *A Computational Model of Message Sensation Value in Short Video…* | 短视频**感官刺激价值** 与观看行为模型 | 基于 **MSV** 理论构建多模态特征 → 行为预测，发现感官刺激对 **行为** 呈倒U型关系。| 1.2k 短视频、14k 行为数据 |
| **[101]** | *EmbodiedMidtrain: Bridging the Gap between Vision‑Language Models and Vision‑Language‑Action Models* | VLM → VLA 中的 **分布对齐** 与 **中训练** | 轻量 **近邻估计器** 挑选 VLA‑aligned 样本进行 **mid‑training**，提升 3 项机器人操作基准。| 多种 VLM（未指明） |

**共性趋势**：  
1. **跨域/少样本**：从金属显微镜到卫星图像，都在 **利用已有大模型的通用特征 + 任务特定微调/校准** 达到 **few‑shot** 或 **零样本** 表现。  
2. **结构化先验**：金属粒度使用 **ASTM 计划**、CIR 使用 **MLLM 仲裁**、环境理解使用 **四技能微调**，体现“把领域标准/规则编码进模型”。  
3. **可解释/安全**：Air‑Know、Air‑Know、VCE 等聚焦 **噪声/欺骗检测**，为生成式系统提供 **后置可信度控制**。  

### 4. 生成式图像/视频编辑、控制与自适应采样  

| 编号 | 论文 | 核心技术 | 任务 | 关键实验/指标 |
|------|------|----------|------|----------------|
| **[8]** | *Generative Texture Filtering* | 预训练生成模型两阶段微调（监督 + 强化） + **纹理去除奖励** | 纹理过滤（噪声‑纹理分离） | 超越所有已有纹理过滤方法，兼容极端纹理场景 |
| **[16]** | *Denoising, Fast and Slow: Difficulty‑Aware Adaptive Sampling for Image Generation* | **Patch‑level时间步采样**（Patch Forcing）+难度预测头 | Diffusion/flow 图像生成 | 在 ImageNet 条件下 PSNR/SSIM 均显著提升；兼容文本生成 |
| **[27]** | *
