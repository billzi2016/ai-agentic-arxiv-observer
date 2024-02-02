# 2024-02-01 · cs.CV · Part 1/1

> 论文数：56 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑02‑01 **cs.CV** 研究动态报告  
（共 56 篇论文）

> 本报告遵循“只写摘要中出现的内容、不做臆测”的原则，力求在保持信息真实性的前提下，对每篇论文的核心贡献、技术要点、实验场景以及潜在应用进行完整、细致的梳理。为方便非专业读者理解，报告在每个技术块的开头均加入了通俗的概念解释。整体结构分为 **热点方向概览 → 代表性工作深度解读 → 新兴趋势与未来展望**，并在每个方向内部对同类工作进行共性归纳与差异亮点对比。

---

## Ⅰ. 本日热点方向概览

| 方向 | 关键技术关键词 | 代表性论文（编号） |
|------|----------------|-------------------|
| **1️⃣ Diffusion 与生成模型的大规模应用** | Diffusion Model、条件生成、光场、医学草图、伪造检测 | 1、12、13、22、24、27、39 |
| **2️⃣ 多模态大语言模型（MLLM）安全与幻觉** | Hallucination、Safety、Typographic Attack、指令调优 | 2、14、26、19 |
| **3️⃣ 可解释/可视化 + 网络理解** | Action Unit、向量空间、EmbeddingCAM、可解释 Transformer | 3、4、47、21 |
| **4️⃣ 鲁棒性、防御与对抗攻击** | PSSR、Transferable Attack Benchmark、Morph Attack、Feature Shaping、OOD 检测 | 9、16、31、44、45 |
| **5️⃣ 轻量化/高效模型** | Pixel‑Difference Convolution、Binary 网络、单图卷积、梯度层次 | 17、23、18、20、21 |
| **6️⃣ 3D / 几何建模与渲染** | 3D‑Gaussian Splatting、NeRF、光场、几何变形、全景 | 24、36、37、38、40、42、43 |
| **7️⃣ 多模态感知与嵌入记忆** | Embodied Agent、Multimodal Environment Memory、传感器融合 | 5、28、29、11 |
| **8️⃣ 新数据集 / 任务定义** | Fine‑Bio、Vehicle‑from‑Satellite、ChaosBench、Indoor Surveillance、mmWave Imaging | 6、33、34、47、53 |
| **9️⃣ 细分应用（医学、机器人、卫星等）** | 医疗图像、脊髓根、mmWave、人形姿态、自动驾驶等 | 13、15、35、52、32、41 |

> **总体趋势**：  
> - **Diffusion** 已从纯生成任务向 **视觉感知**、**去噪**、**跨模态对齐**等方向渗透。  
> - **大型多模态模型**（LVLM/MLLM）正进入安全评估、幻觉抑制、指令调优等“安全化”阶段。  
> - **轻量化** 与 **可解释性** 成为实际落地的关键需求，尤其在边缘设备、自动驾驶、医学辅助等高可靠性场景。  
> - **3D 表示** 从 “点云‑Gaussian” 向 “全景‑布局‑几何变形” 进化，兼顾渲染速度与真实感。  
> - **新数据集** 的建立（从实验室生物实验到卫星交通）为跨模态、跨任务学习提供了更具挑战性的基准。

---

## Ⅱ. 代表性工作深度解读（按方向组织）

### 1️⃣ Diffusion 与生成模型的最新进展  

| 编号 | 论文标题 | 主要贡献 & 方法 | 任务场景 / 实验数据 | 亮点与创新点 |
|------|----------|----------------|-------------------|-------------|
| **1** | **LRDif: Diffusion Models for Under‑Display Camera Emotion Recognition** | - 将 **Diffusion Model** 的分布映射能力与 **Transformer** 的空间依赖建模相结合。<br>- 两阶段训练：**FPEN**（轻量前置特征提取）+ **UDCformer**（专为 Under‑Display Camera（UDC）设计的 Transformer）。 | 针对 UDC 拍摄的面部图像进行 **FER**；在 **RAF‑DB、KDEF、FERPlus** 三大公开表情数据集上评测。 | - 首次系统性解决 **UDC** 导致的噪声、模糊问题。<br>- 在噪声极大的 UDC 场景中实现 **SOTA** 表情识别。 |
| **12** | **Recasting Regional Lighting for Shadow Removal** | - **Shadow‑aware 分解网络** 将图像拆解为 **illumination** 与 **reflectance** 两层。<br>- **双向校正网络**：① 局部光照校正模块 (LLCM)；② 基于校正后光照的 **纹理恢复模块** (IGTR)。 | 采用 **SRD**、**ISTD**、**UCF** 三大阴影去除基准；额外在 **SRD** 上标注像素级阴影蒙版。 | - 明确将 **光照** 与 **纹理** 解耦，首次在 **光照层** 条件下恢复弱化纹理。<br>- 在所有基准上领先现有 SOTA。 |
| **13** | **High‑Quality Medical Image Generation from Free‑hand Sketch** | - **Sketch2MedI**：利用 **StyleGAN** 潜空间把手绘草图映射为医学图像。<br>- 只用 **合成草图**（如边缘图）进行训练，因而成本低。 | 生成 **咽喉**（pharyngeal）医学图像；与 **pix2pix、CycleGAN、UNIT、U‑GAT‑IT** 做对比。 | - 通过 **latent‑space编码** 实现对真实手绘草图的强鲁棒性，显著提升质量与真实感。 |
| **22** | **Masked Conditional Diffusion Model for Enhancing Deepfake Detection** | - 用 **Diffusion** 生成多样化 **伪造人脸**：对 **masked** 的原始脸进行条件扩散。<br>- 生成的伪造样本用于 **深度伪造检测器** 的训练，以防止 **过拟合特定伪造特征**。 | 在 **FaceForensics++、DeepFakeDetection** 等公开数据上评测检测模型。 | - 首次把 **Diffusion** 当作 **数据增强** 手段，提升检测模型的 “跨数据集泛化”。 |
| **24** | **Diffusion‑based Light Field Synthesis** | - **LFdiff**：仅使用一张 RGB 图像生成 **全光场**（多视角）数据，核心是 **位置感知的 warping 条件** + **DistgUnet**（解耦噪声估计网络）。<br>- 利用 **单目深度估计** 先获得视差信息，再进行光场合成。 | 在 **Stanford Light Field**、**Synthetic LF** 数据集上评测；下游任务包括 **光场超分辨率** 与 **再聚焦**。 | - 只需单张图像即可合成 **可控视差** 的光场，展示了 **Diffusion** 在几何建模上的潜力。 |
| **27** | **CapHuman: Capture Your Moments in Parallel Universes** | - “**Encode‑then‑Align**” 框架：先用 **预训练文本‑‑图像 Diffusion** 的 **Encode** 部分抽取 **identity embedding**，再 **对齐** 到潜空间。<br>- 引入 **3D 人脸先验**（3DMM）实现 **姿态/表情一致的 3D‑consistent 生成**。 | 给定单张人脸照片，生成 **多姿态、表情、光照** 的高质量头像；与 **DreamBooth、Textual‑Inversion** 等基准对比。 | - 在 **不微调**（zero‑shot）情况下即可保持 **身份** 与 **高保真**，解决了大模型对新人物的快速适配难题。 |
| **39** | **AnimateLCM: Computation‑Efficient Personalized Style Video Generation without Personalized Video Data** | - **双层解耦学习**：① 将 **视频风格学习** 与 **视频生成加速** 分离；② 将 **图像生成加速** 与 **视频运动生成加速** 分离。<br>- 通过 **latent‑space 再利用**，将 25 s 生成时间压至 **≈1 s**。 | 生成 **个性化风格短视频**；在 **Zero‑Shot** 条件下与原始 LCM 对比。 | - 彻底摆脱 **个人视频数据** 依赖，实现 **几乎实时** 的风格迁移。 |
| **15** | **InfMAE: A Foundation Model in the Infrared Modality** | - 构建 **Inf30**（30 K 红外图像）大规模自监督数据集。<br>- **信息感知掩码**：依据红外图像的 **信息密度** 区域进行 Mask，聚焦重要区域学习。<br>- 多尺度编码器 + 专用 **红外解码器** 以弥补细节不足。 | 在 **目标检测、分割、图像检索** 三个下游任务上评测，均超越 **监督 & 其它自监督** 基线。 | - 首个针对 **红外视觉** 设计的 **MAE‑style** 基础模型，填补了红外领域的大模型空白。 |
| **36** | **DRSM: efficient neural 4D decomposition for dynamic reconstruction in stationary monocular cameras** | - 将 **静态‑动态特征平面** 分解为 **4D (x,y,t,feature)**；利用 **密集光线投射** 强化动态区域学习。<br>- 引入 **深度监督优化** 与 **光线投射策略** 解决单视角的深度缺失与遮挡。 | 多种 **单视角动态场景** 视频（如舞蹈、运动）；与 **Neural Radiance Fields (NeRF)**、**D-NeRF** 等对比。 | - 在 **单镜头** 条件下实现 **高保真 4D 重建**，并显著提高动态细节表现。 |
| **37** | **On the Error Analysis of 3D Gaussian Splatting and an Optimal Projection Strategy** | - 从 **Taylor 展开** 角度分析 **Gaussian Splatting** 的投影误差，给出 **误差函数** 与 **均值位置** 的关系。<br>- 通过 **函数最小化** 推导 **Optimal Gaussian Splatting** 投影策略，可适配多种相机模型。 | 在 **real‑world** 与 **synthetic** 场景上验证，显著降低 **漂浮点** 与 **纹理失真**。 | - 为 **实时渲染** 提供了理论层面的“误差控制”，促成更稳健的 **3D‑GS** 实践。 |
| **38** | **360‑GS: Layout‑guided Panoramic Gaussian Splatting For Indoor Roaming** | - 将 **3D Gaussian** 投影到 **球面切平面** 再映射到全景，解决 **360°** 投影的 2D‑Gaussian 难题。<br>- 引入 **布局先验**（室内
