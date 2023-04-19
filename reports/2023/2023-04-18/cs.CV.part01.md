# 2023-04-18 · cs.CV · Part 1/1

> 论文数：55 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑04‑18 cs.CV 研究动态报告  
（共 55 篇论文）

> 本报告基于当天 arXiv 提交的所有标题与摘要，严格遵循原文信息，未进行任何杜撰。为方便非专业读者理解，加入了必要的科普说明；所有模型、数据集、方法名称均保留原英文。结构分为 **热点方向** → **代表性工作** → **新颖方法** → **值得关注的趋势**，每篇论文都给出核心贡献、方法特点、实验对象与应用场景。

---

## 1. 热点方向概览  

| 方向 | 涉及论文（序号） | 主要研究目标 |
|------|------------------|----------------|
| **多模态/视频理解** | 2、12、13、14、18、36 | 通过图结构、稀疏注意力或跨模态融合，提升视频问答、检索、分割、动态重定位的时空推理能力。 |
| **3D 重建·点云/几何表示** | 4、24、31、37、44、45、49、50、55 | 采用隐式神经表示（SDF、NeRF、Surfel），或变分/自监督方式，实现高质量表面重建、点云配准、几何完成、医学/物流等特定场景。 |
| **视觉 Transformer 与 NAS** | 7、12、13、32、42、46、47 | 自动化搜索/设计高效的 Transformer、稀疏注意力或超曲面网络，以适应资源受限或特定几何约束（如双曲空间、等变卷积）。 |
| **自监督/表示学习** | 10、21、22、36、40、43 | 通过学生之间协同蒸馏、姿态约束、跨模态蒸馏、无监督场景流等，减轻标注成本并提升鲁棒性。 |
| **文档/手写体数字化** | 1、9、35 | 端到端交互标注系统、无约束文档图片矫正、迭代标签细化，重点提升标注效率、纠正“碎片化”文档。 |
| **生成式模型（Diffusion/GAN）** | 13、15、19、39、45、48 | 将扩散模型迁移至高分辨率视频、文本‑图‑姿态联合、GAN 与扩散的混合训练、利用生成数据提升公平性。 |
| **医学影像 & 公平性** | 45、46、48、51、52、54 | 适配大模型（SAM）到特殊医学/隐蔽目标、超曲面图像‑文本、利用生成式数据减小分布偏移、联邦学习与跨域特征交互。 |
| **SLAM／机器人感知** | 33、43、44 | 视觉‑LiDAR 融合、实时场景流、基于关系的点云完成用于感知。 |
| **新数据集/基准** | 17、25、49、55 | 开放式道路检查基准、教材图像增强数据、侧扫声纳标准化、患者特定骨骼模型。 |

> **整体趋势**：  
> 1) **隐式神经表示**（NeRF、SDF、Surfel）正从离线渲染转向在线、交互式、跨模态应用。  
> 2) **稀疏/交叉注意力** 变为处理长时序视频的重要手段，显著降低计算成本。  
> 3) **自监督 + 多模态蒸馏** 共同对抗标签稀缺，尤其在动作、深度、点云等任务上表现突出。  
> 4) **生成式扩散模型** 与 **大语言/视觉预训练模型** 的结合，开启了文本‑姿态‑图像统一生成的可能。  

---

## 2. 代表性工作（按方向细分）

### 2.1 多模态视频理解  

| 论文 | 关键创新 | 实验/数据集 |
|------|----------|--------------|
| **[2] Learning Situation Hyper‑Graphs for Video Question Answering** | 将 **Situation Hyper‑Graph**（帧子图 + 超边）作为中间表示；解码器在图与问题嵌入上做交叉注意力，端到端训练并使用 **Hungarian matching loss** 强化图预测。 | 在 **AGQA** 与 **STAR** 两大 VQA 基准上显著提升。 |
| **[12] SViTT: Temporal Learning of Sparse Video‑Text Transformers** | 双层稀疏化：① **edge sparsity** 限制自注意力查询‑键对；② **node sparsity** 删除无信息视觉 token；并以 **curriculum** 随片段长度逐渐加稀。 | 在多个视频‑文本检索 & QA 基准（如 **MSR‑VTT**、**YouCook2**）上以 **≈1/3** 计算量超越密集 Transformer。 |
| **[13] Align your Latents: High‑Resolution Video Synthesis with Latent Diffusion Models** | 先在图像上预训练 **LDM**，再在 **latent 时间维** 上微调；同一时序对齐模块用于 **视频超分辨**；实现 **512×1024** 驾驶视频、以及 1280×2048 文本‑到‑视频生成。 | 在真实驾驶数据集上取得 **SOTA** PSNR；将 **Stable Diffusion** 直接转化为 **text‑to‑video**。 |
| **[14] Motion‑state Alignment for Video Semantic Segmentation** | 两条并行分支：① **motion alignment**（解耦 Transformer）捕获区域级时序一致性；② **state alignment**（stage Transformer）提升像素级静态语义；通过 **semantic assignment** 把两者关联。 | 在 **Cityscapes**、**CamVid** 上超越现有方法，且计算开销低。 |
| **[18] Saliency‑aware Stereoscopic Video Retargeting** | 第一次提出 **无监督** 立体视频重定向网络：利用 **1D 卷积** 移动显著目标，配 **Stereo‑Video Transformer** 进行跨视差融合；通过 **Parallax Attention** 与 **逆向重建** 形成自监督信号。 | 在 **KITTI Stereo 2012/2015** 上实现更好视差连贯性与畸变控制。 |
| **[36] Learning to Fuse Monocular and Multi‑view Cues for Multi‑frame Depth Estimation in Dynamic Scenes** | 提出 **Cross‑Cue Fusion (CCF)** 模块，其中 **Cross‑Cue Attention (CCA)** 在多视图体积与单目深度体积间进行空间非局部关联；无需手工遮挡 mask。 | 在真实动态驾驶数据（如 **Waymo**、**Argoverse**）上显著降低深度误差。 |

**共性**：这些工作都把 **时序 / 跨模态信息** 视为稀疏图或注意力结构，力图在 **计算效率** 与 **时空一致性** 之间取得平衡。  
**差异**：  
- [2] 侧重 **结构化图表示（超图）**，适用于复杂关系问答。  
- [12] 与 [13] 主攻 **稀疏 Transformer / diffusion**，关注 **大规模预训练迁移**。  
- [14] 引入 **双分支对齐**，兼顾 **运动** 与 **静态** 语义。  
- [18] 专注 **立体视差** 与 **显著性**，采用 **无监督** 重建。  
- [36] 通过 **跨模态体积融合** 解决动态场景中的遮挡问题。

### 2.2 3D 重建、点云与几何表示  

| 论文 | 创新点 | 评测 |
|------|--------|------|
| **[4] Looking Through the Glass: Neural Surface Reconstruction Against High Specular Reflections** | 将 **NeuS** 与 **auxiliary plane module** 相结合，把渲染图像分解为目标物体与玻璃平面两层，减弱高光导致的视图不一致。 | 在合成与真实含玻璃场景上超越 **NeuS**、**VolSDF** 等基准。 |
| **[24] SDFReg: Learning Signed Distance Functions for Point Cloud Registration** | 用 **神经隐式 SDF** 替代刚性变换；交替优化 SDF 与点云‑SDF 对齐，实现 **粗‑细** 两阶段配准，避免显式点对应。 | 对噪声、缺失、密度变化的点云表现出强鲁棒性（模型在 **ModelNet40**、**KITTI** 上实验）。 |
| **[31] SurfelNeRF: Neural Surfel Radiance Fields for Online Photorealistic Reconstruction of Indoor Scenes** | 将 **surfel**（带属性的点）与 **NeRF** 融合，提供可增量更新的 **神经 surfel**；配备 **可微 rasterization** 进行实时训练/推理。 | 在 **ScanNet** 上实现 **10×** 训练/推理加速，达到 **23.82/29.58 PSNR**（feed‑forward / per‑scene）。 |
| **[37] Parcel3D: Shape Reconstruction from Single RGB Images for Applications in Transportation Logistics** | 公开 **13k+** 包裹图像+3D 注释的合成数据集；提出 **CubeRefine R‑CNN**：先估 3D 包围盒再迭代细化网格，实现变形检测。 | 在 **Parcel3D** 与真实物流数据集上取得 **竞争的 Mesh AP**，首次支持 **损伤检测**。 |
| **[44] Variational Relational Point Completion Network for Robust 3D Classification** | 双路 **VAE** 结构实现 **概率** 完成；自注意力 **Point Self‑Attention Kernel** 与 **Selective Kernel** 捕获局部关系，提升细节。 | 在 **MVP / MVP‑40**（自建部分点云）及标准 **ShapeNet‑Part** 上均领先 SOTA。 |
| **[45] SAM‑Adapter** | 在大型 **Segment Anything Model (SAM)** 基础上加入 **Adapter**（轻量模块）和任务特定 **视觉提示**，解决 **伪装、阴影、医学** 等难场景。 | 在 **CAMO、COD10K、Shadow、Polyp** 数据集上均超越专用网络，展示了 **foundation‑model + adapter** 的高效迁移。 |

**共性**：隐式函数（SDF、NeRF）与显式几何结构（surfel、cube）相结合，目标是 **在线/实时**、**高质量**、**鲁棒抗噪** 的三维感知。  
**差异**：  
- [4] 针对 **高光反射** 场景，加入物理‑驱动的平面分解。  
- [24] 把 **配准** 任务重新定义为 **隐式 SDF 对齐**，强调无点对应。  
- [31] 引入 **增量 rasterization**，专注 **在线 AR/VR** 场景。  
- [37] 面向 **物流** 应用，提供 **单图像到完整网格** 的端到端流水线。  
- [44] 强调 **概率完成** 与 **关系强化**，兼顾 **分类** 与 **完成** 双任务。  
- [45] 将 **通用分割模型** 通过 **轻量适配器** 拓展至 **特殊细粒度** 场景，体现“大模型+微调”的通用思路。

### 2.3 Vision Transformer 与 Neural Architecture Search  

| 论文 | 方法概述 | 数据集/实验 |
|------|----------|------------|
| **[7] AutoTaskFormer: Searching Vision Transformers for Multi‑task Learning** | **一次性 NAS** 框架，搜索 **权重共享** 方式并生成 **千级** 参数尺度的 ViT（头数、深度）供不同算力部署；在 **Cityscapes / NYUv2 / Taskonomy** 上均超越手工多任务 ViT。 |
| **[12] SViTT**（同上） | 通过 **edge** / **node** 稀疏化实现 **轻量多帧视频‑文本** 推理。 |
| **[32] AutoPatch: Neural Architecture Search for Visual Anomaly Segmentation** | 以 **pre‑trained 超网络** 为搜索空间，使用 **黑盒优化** 直接在少量异常样本上最小化 **计算成本 / rwAP**（新提出的区域加权 AP）。 | 在 **MVTec** 上仅用 **1 张** 异常样本即可超越现有 SOTA。 |
| **[46] MERU: Hyperbolic Image‑Text Representations** | 将 CLIP‑style 对比学习搬到 **双曲空间**，天然捕获 **层级（树形）** 语义结构，提升 **图像‑文本检索** 与 **分类** 的解释性。 |
| **[47] Bessel‑CNN (SO(2)/O(2) Equivariance)** | 基于 **Bessel** 函数的卷积核实现 **连续旋转 + 反射** 等变性；加入 **多尺度** 与 **可学习的反射** 机制。 | 在 **Rotated MNIST / CIFAR‑10‑Rot** 等基准上显著优于传统 CNN、Group‑CNN。 |

**共性**：**自动化搜索**（NAS）和 **结构等变性** 成为提升 **多任务** 与 **资源受限** 场景的关键手段。  
**差异**：  
- [7] 关注 **多任务共享** 与 **可部署** 的 ViT 家族。  
- [32] 关注 **异常分割** 的 **零样本/少样本** 场景，直接优化 **算法复杂度**。  
- [46] 从 **几何空间** 出发，让图文层级关系显式化。  
- [47] 提供 **理论完整** 的 **连续等变卷积**，适用于对 **旋转/镜像** 稳健的视觉任务。

### 2.4 自监督、蒸馏与知识协同  

| 论文 | 方法要点 | 实验结果 |
|------|----------|----------|
| **[
