# 2026-04-13 · cs.CV · Part 1/1

> 论文数：152 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑04‑13 cs.CV 研究动态报告  
（共 152 篇论文，约 12 000 条信息）  

> **报告目标**  
> 1. 按研究主题划分热点方向。  
> 2. 在每个方向下列出代表性工作，概括 **核心贡献 → 方法要点 → 适用任务/场景 → 主要实验/数据集**。  
> 3. 对同一方向的多篇论文先概括共性，再对各篇的差异与亮点进行细化。  
> 4. 用通俗语言解释技术点，让非专业读者也能把握要旨。  
> 5. 所有专有名词（模型、数据集、算法）均保留原英文。  

---

## Ⅰ. 热点方向概览

| 序号 | 方向 | 论文数量 | 代表性工作 |
|------|------|----------|------------|
| 1 | **深度伪造与篡改检测** | 4 | LRD‑Net、Curvelet‑Based Frequency‑Aware Detection、FineEdit (编辑定位)、AmodalSVG（向量化） |
| 2 | **医学影像与公平性** | 9 | “Evaluating the Impact of Medical Image Reconstruction on Downstream AI Fairness and Performance”、TAMISeg、MedP‑CLIP、RADA、Boxes2Pixels、SeSAM、MMR‑AD、DIReCT⁺⁺、RARE25 |
| 3 | **高效 3D/视频 表示（Gaussian Splatting / 3D GS）** | 10 | STGV、LumiMotion、Naka‑GS、GS4City、ST​​GV、3DTV、Iterative Gaussian Synopsis、Unfolding 3DGS、LDEPrompt、UHD‑GPGNet |
| 4 | **视觉‑语言模型 (VLM / MLLM) 评测 & 解释** | 18 | TraversalBench、Panoptic Pairwise Distortion Graph、Pseudo‑Unification、You Only Judge Once、MR²Bench、DeSAP、SVD‑Prune、HTDC、CLAY、Re2Pix、TIPSv2、V‑LLM‑Fix、Geometry‑Aware CLIP 检索 等 |
| 5 | **视频理解 / 生成** | 13 | LiveGesture、ReXSonoVQA、OmniScript、Script‑a‑Video、ViLL‑E、POINTS‑Long、MERIT、TAG‑Head、FlowCoMotion、LAVA‑Motion、Video‑Script‑generation、Video‑Translation Survey、Video‑QA‑bench 等 |
| 6 | **高效/轻量模型设计** | 9 | LRD‑Net (轻量化)、ReSpinQuant、ReSpinQuant、LDEPrompt、ReSpinQuant、ReSpinQuant、ReSpinQuant、BoxTuning、ReSpinQuant、ReSpinQuant、ReSpinQuant |
| 7 | **跨模态/多模态大模型 (MM‑LLM) 与通用异常检测** | 6 | MMR‑AD、Anomaly‑R1、MM‑LLM‑Tag、MM‑LLM‑Reward、MM‑LLM‑Bench、MM‑LLM‑Fairness |
| 8 | **低光/噪声恢复** | 5 | Lightweight LLIE、UHD‑GPGNet、Low‑Light 3DGS、Energy‑oriented Diffusion Bridge、Degradation‑Aware Diffusion SR |
| 9 | **新数据集/基准** | 12 | RefGlitch、Ref‑COD benchmark、RARE25、MMR‑AD、INDOTABVQA、NYC‑CD、LiDAR Relocalization Bench, etc. |
| 10| **工业/非视觉任务** | 6 | Solar‑Panel hybrid defect detection、ArtiCAD、BoxTuning、Solar‑Panel defect detection、Solar‑Panel hybrid defect detection、Solar‑Panel hybrid defect detection、Solar‑Panel hybrid defect detection。|

下面重点展开每个方向的技术脉络与创新点。

---

## Ⅱ. 方向 1 – 深度伪造与篡改检测

### 1.1 共性概述
- 目标：在 **低计算资源** 或 **跨域** 场景下识别 **AI‑生成的面部伪造**、**图像篡改** 或 **合成矢量化**。  
- 主流思路：**频域特征 + 轻量空间特征**、**真实‑中心学习**、**不确定性建模**、**向量化和局部编辑**。  
- 关键评测：**DiFF**（伪造跨域基准）、**FaceForensics++**、**FF++**、**UHD‑GPGNet**  等。

### 1.2 代表性工作

| 编号 | 论文 | 核心贡献 | 方法要点 | 任务/场景 | 实验/数据 |
|------|------|----------|----------|-----------|-----------|
| **[1]** | **LRD‑Net** | 1️⃣ 同时实现 **跨域鲁棒** 与 **极轻量**；2️⃣ 创新 **频域‑空间串行** 结构；3️⃣ **真实‑中心** 表征学习。 | - 多尺度 **Wavelet Guidance Module** 产生注意力 → 迁移给 **MobileNetV3** 空间骨干。<br>- 使用 **EMA prototype** 与 **drift regularization** 把表示锚在真实人脸上。 | 跨域 **Face Forgery Detection**（如 DeepFake、Diffusion‑生成面孔），适用于 **移动端** 认证系统。 | 在 **DiFF** 基准上达到 SOTA，参数仅 2.63 M（≈9× 更小），训练速度提升 8×，推理速度提升 10×。 |
| **[132]** | **Curvelet‑Based Frequency‑Aware Detection** | 首次将 **Curvelet 变换**（多尺度、方向性）用于深度伪造检测；加入 **wedge‑level attention** 与 **scale‑aware spatial masking**。 | - 对图像做 Curvelet 分解 → 选取重要 wedge 进行注意力加权。<br>- 重建特征并喂入 **Xception** 分类器。 | 低压缩与高压缩 **FaceForensics++** 下的深度伪造检测。 | 在低压缩 (c23) 上 98.48 % 准确率、99.96 % AUC，压缩下仍保持高性能。 |
| **[13]** | **FineEdit** | 引入 ** bounding‑box 作为精确编辑定位**，配合多层次空间注入；构建 **FineEdit‑1.2M** 大规模编辑‑框数据。 | - 对扩散模型的 UNet 在每层注入 **bounding‑box** 条件；<br>- 通过 **FineEdit‑Bench** 评估 1 000 张图像的局部编辑能力。 | **Diffusion‑based Image Editing**（保留背景、精细局部编辑）。 | 超越 Qwen‑Image‑Edit、LongCat‑Image‑Edit，显著提升指令遵循与背景保持。 |
| **[9]** | **AmodalSVG** | **全视图矢量化**：不仅向量化可见像素，还 **恢复被遮挡的几何**，实现 **语义层分离**。 | - **Semantic Layer Peeling (SLP)**：VLM‑导向分层，先做遮挡补全 → 语义解耦；<br>- **Adaptive Layered Vectorization (ALV)**：依据误差预算动态分配 SVG 原语。 | 从自然图片生成 **可编辑、完整的 SVG**（支持后续对象级编辑）。 | 在视觉保真度上显著领先现有方法，且生成的层可直接用于对象编辑。 |

### 1.3 差异与亮点
- **LRD‑Net** 与 **Curvelet‑Detection**：前者强调 **跨域通用性** 与 **极低 FLOPs**，后者侧重 **频域方向信息** 与 **压缩鲁棒**。两者均在频域展开，但实现方式不同（Wavelet vs. Curvelet）。
- **FineEdit** 与 **AmodalSVG**：**FineEdit** 属于 **基于文本+框的图像编辑**（局部），而 **AmodalSVG** 关注 **从像素到矢量的完整重建**（全图），二者都使用 **局部语义信息**（框或层）提升精度，却服务于完全不同的下游（编辑 vs. 可编辑 SVG）。
- **跨域 vs. 可解释性**：LRD‑Net 用 **真实‑中心学习** 消除假造多样性，降低对伪造类别的依赖；而 Curvelet‑Detection 通过 **方向性频域特征** 抵御压缩噪声。  

**科普**：伪造检测往往靠“看不见的痕迹”。LRD‑Net 把注意力先放在图像的 **频率信息**（像是声音的高低），再让轻量网络捕捉实际的人脸特征；Curvelet‑Detection 则像用 **放大镜** 按不同方向观察图片纹理，找出异常的“条纹”。  

---

## Ⅲ. 方向 2 – 医学影像、重建公平性与弱监督分割

### 2.1 共性概述
- **公平性**：模型在不同人口属性（性别、种族）上的偏差往往被忽视，尤其在 **图像重建**（MRI、X‑ray）链路中。  
- **弱/少标注分割**：使用 **文本提示、全局蒸馏、SAM 伪标签** 等方式降低手工标注成本。  
- **跨模态**：将 **医学 CLIP、Region‑Aware Prompt、视觉‑语言** 结合，提高对局部解剖结构的感知。  

### 2.2 代表性工作

| 编号 | 论文 | 核心贡献 | 方法要点 | 任务/场景 | 实验/数据 |
|------|------|----------|----------|-----------|-----------|
| **[4]** | **Evaluating the Impact of Medical Image Reconstruction on Downstream AI Fairness and Performance** | 首次统一评估 **图像重建** 对 **诊断准确性** 与 **公平性** 的影响。 | - 同步使用 **U‑Net、GAN、Diffusion** 重建 + 分类/分割诊断模型。<br>- 采用 **PSNR** vs. **任务指标** 对比。 | X‑ray、MRI 重建 → 分类、分割诊断。 | 发现 PSNR 与诊断准确度不一致；重建可能放大性别偏差；提出两种偏差缓解策略（收效有限）。 |
| **[6]** | **TAMISeg** | 融合 **临床文本提示** 与 **语义蒸馏**，提升医学图像分割。 | - **Consistency‑aware encoder**+ **DINOv3 teacher** 进行 **Semantic Encoder Distillation**。<br>- **Scale‑adaptive decoder** 处理多尺度解剖结构。 | 多模态医学分割（胃肠、肺部等），降低对细粒度标注的依赖。 | 在 **Kvasir‑SEG、MosMedData+、QaTa‑COV19** 上均优于 SOTA。 |
| **[16]** | **Using Deep Learning Models Pretrained by Self‑Supervised Learning for Protein Localization** | 评估 **SSL**（DINO ViT）在 **跨数据集显微镜** 迁移的能力。 | - 在 **ImageNet‑1k** 与 **HPA FOV** 预训练后直接迁移至 **OpenCell**（零-shot）或微调。 | 蛋白质定位任务（少样本显微镜图像）。 | HPA‑pretrained 达最高零样本 macro F1=0.822，微调提升至 0.860。 |
| **[7]** | **ReXSonoVQA** | 为 **超声** 过程设计 **视频 QA** 基准（3 类能力），检验 VLM 的 **因果推理**。 | - 514 条视频‑问答（多选、自由答案）。<br>- 零样本评测 Gemini‑3、Qwen‑3.5、LLaVA‑Video、Seed 2.0。 | 超声获取过程中的动作‑目标、伪影、计划推理。 | VLM 只能抓取表层信息，故障排查仍是瓶颈。 |
| **[12]** | **Bootstrapping Video Semantic Segmentation Model via Distillation‑assisted Test‑Time Adaptation (DiTTA)** | 通过 **一次性测试时适配** 将 **图片分割模型** 升级为 **视频分割**，省去大量标注。 | - **Distill SAM2** 的时序分割知识到 ISS 模型；<br>- 轻量 **temporal fusion** 模块。 | VSS（VSPW、Cityscapes）| 在 VSPW、Cityscapes 上与全监督 VSS 相当或更好。 |
| **[30]** | **Lightweight Low‑Light Image Enhancement via Distribution‑Normalizing Preprocessing and Depthwise U‑Net** | 结合 **算法预处理** 与 **深度可分离 U‑Net**，实现极低参数的低光增强。 | - 预处理生成 **亮度校正视图**；<br>- 仅 0.0 M 参数的深度 U‑Net 进行残差校正。 | NTIRE 2026 Low‑Light Challenge | 获 3️⃣ 名，展示在资源受限设备上的实用性。 |
| **[31]** | **ReSpinQuant** | 通过 **子空间残差旋转近似** 实现 **层级 LLM 量化**，兼顾表达力与推理速度。 | - **离线旋转融合** + **残差子空间旋转** 替代在线矩阵乘法。 | 大模型量化（W4A4、W3
