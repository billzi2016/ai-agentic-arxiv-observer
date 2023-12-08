# 2023-12-07 · cs.CV · Part 1/1

> 论文数：105 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑12‑07 cs.CV 科研动态报告  
（共 105 篇论文，约 3.5 万字的中文概述）  

> **报告框架**  
> 1️⃣ 热点方向概览  
> 2️⃣ 代表性工作（按照技术范式划分）  
> 3️⃣ 新颖方法细节（每篇核心贡献、方法要点、实验设置）  
> 4️⃣ 值得关注的趋势与潜在研究机遇  

> **阅读提醒**：本文所有技术名称、模型名、数据集名均保留原英文，未出现的内容严禁捏造。为方便非专业读者，已在每一小节加入通俗解释。  

---

## 1️⃣ 热点方向概览（本日 105 篇的核心技术脉络）

| 方向 | 关键词（英文） | 主要研究目标 |
|------|----------------|--------------|
| **① 生成式 Diffusion 大模型** | Stable Diffusion, DiffusionPhase, KOALA, Smooth Diffusion, Approximate‑Caching, RAVE, MEVG, DreamVideo, NewMove, PrimDiffusion, Free3D, Cascade‑Zero123, Gen2Det, GenDeF, GenTron, etc. | ① 文本‑图像/文本‑视频生成 ② 多模态生成（图像↔3D、图像↔点云） ③ 生成图像的 **数据增强** 与 **模型压缩** ④ 潜空间平滑、缓存复用、速度提升 |
| **② 视觉‑语言大模型 & Prompt 学习** | BLIP‑2, CLIP, LLaMP, GPT‑4V, VRPTEST, Prompt‑Highlighter, Vision‑Language models (VLM), Zero‑shot, UDA, Strong‑Weak Guidance, etc. | ① 将大语言模型（LLM）与视觉模型耦合作 **低样本分类 / 报告生成** ② **适配器调优（Adapter / LoRA）** ③ **自然语言驱动的仿真**（L2I）④ **跨模态对齐** 与 **无标签自适应** |
| **③ 3D 形状 / 人脸 / 身体建模** | PartDistill, ImFace++, FitDiff, MonoGaussianAvatar, PrimDiffusion, HyperDreamer, VOODOO‑3D, etc. | ① 将 2D VLM 知识迁移至 3D 部件分割 ② **隐式神经表示** 与 **非线性 3DMM** ③ 低姿态、少视角的 **3D 生成** 与 **可编辑 3D 内容** |
| **④ 自动驾驶感知 & 多模态注册** | BEVFusion, Residual Graph Convolution (RGC), VoxelPoint‑to‑Pixel, FRNet, Radar‑self‑supervised (Radical), GSGFormer, Multi‑View Lidar Seg, etc. | ① **鸟瞰视角(BEV) 语义分割** ② **图像‑LiDAR、图像‑雷达跨模态对齐** ③ **稀疏视角下的点云/雷达感知** ④ **交互式轨迹预测** |
| **⑤ 医疗图像 & 病理** | ImageCLEFmedical 2023, Post‑mortem Iris Synthesis, ZePT, Forensic Iris, etc. | ① 医学报告自动生成 ② 病灶（孔洞、肿瘤）分割的 **零样本 / 多模态** 方法 ③ 隐私‑保护 3D 头部重建 |
| **⑥ 评估基准 & 任务数据集** | L2I, VRPTEST, SingingHead, MAVREC, Multi‑Modal Laser Additive Manufacturing (LAM) Segmentation, etc. | 为新任务提供 **大规模、细粒度标注**，推动标准化评测 |
| **⑦ 可信性、可解释性、效率** | Trustworthy V‑L Transformers Survey, Visual Grounding Self‑Consistent Explanations, Efficient‑Accelerated 3D Gaussians (EAGLES), Approximate‑Caching (Nirvana), etc. | 对 **模型安全、鲁棒、解释** 进行系统分析，以及 **资源‑受限部署** 的实现方案 |

> **总体趋势**：  
> - **Diffusion** 已从“单纯图像生成”拓展到 **视频、3D、跨模态、数据增强、模型压缩** 等全链路。  
> - **视觉‑语言大模型** 正向 **Adapter / LoRA** 等参数高效微调、**LLM‑Prompt‑Learner**、**Zero‑shot/UDA** 方向快速渗透。  
> - **3D 重建** 越来越多地借助 **VLM 迁移、隐式神经场** 与 **双向扩散**，实现 “**从 2D 到 3D**” 的无缝衔接。  
> - **自动驾驶** 侧重 **多模态对齐**（图像‑LiDAR‑雷达）与 **高效 BEV 语义分割**，为边缘算力设备提供 **轻量化、实时** 方案。  
> - **评测平台**（L2I、VRPTEST、SingingHead 等）逐渐标准化，推动 **自然语言‑驱动** 与 **多模态交互** 的统一评测。

---

## 2️⃣ 代表性工作（按技术范式归类）

下面列出每一大类中的 **核心代表**（每篇均在后文详细展开），帮助读者快速把握该方向的最新进展。

| 类别 | 代表论文 | 核心创新点 |
|------|----------|------------|
| **① Diffusion 生成 & 加速** | KOALA‑Turbo/Lightning (4)；Smooth Diffusion (53)；Approximate‑Caching (Nirvana) (55)；RAVE (65) | ① 通过 **知识蒸馏 + 步数蒸馏** 实现 4× 推理加速；② **Step‑wise Variation Regularization** 让潜空间平滑；③ **缓存复用** 通过相似提示共享噪声；④ **噪声洗牌** 提升视频编辑时的时序一致性 |
| **② 文本‑图像/视频 Prompt学习** | LLaMP (15)；VRPTEST (17)；Prompt Highlighter (42)；Large‑Language‑Model‑Prompt (LLaMP) (15) | ① LLM 为 CLIP 生成 **自适应提示**，提升低样本分类；② 系统化 **视觉指代 Prompt** 基准，展示 Prompt 选取对 LMM 性能的影响；③ 在推理阶段 **高亮 Prompt 子句** 类似 classifier‑free guidance，实现交互式控制 |
| **③ 视觉‑语言跨模态 UDA** | Strong‑Weak Guidance (14)；Combining inherent knowledge of VLMs + UDA (14) | 引入 **强/弱指导**：零‑shot预测帮助 source‑target 对齐，结合 **知识蒸馏** 与 **软标签**，在 OfficeHome / VisDA / DomainNet 上取得 SOTA |
| **④ 3D 形状与面部建模** | PartDistill (6)；ImFace++ (7)；FitDiff (58)；MonoGaussianAvatar (79)；VOODOO‑3D (88) | ① **跨模态蒸馏** 把 2D VLM 的分割能力迁移到 3D 部件分割；② **隐式神经表示 + 双场变形** 捕获细微面部细节；③ **Diffusion + 识别嵌入** 同时生成形状、反射率、法线；④ **高斯点 + Gaussian Deformation Field** 实现高效单目头部 Avatar；⑤ **体素化三平面** 进行 3D 头部重演 |
| **⑤ 自动驾驶感知** | Residual Graph Conv (11)；Differentiable Registration VP2P‑Match (12)；FRNet (62)；Rein (38)；GSGFormer (60) | ① **图‑卷积** 在 BEV 上捕获全局语义关系；② **Voxel‑Point‑to‑Pixel** 跨模态特征对齐，实现端到端可微 PnP；③ **Frustum‑Range** 通过点‑视锥特征恢复上下文；④ **少量可训练 token** 实现 **Domain‑Generalized** BEV 语义分割；⑤ **图神经网络＋CVAE‑Residual‑GMM** 支持多模态行人轨迹生成 |
| **⑥ 医疗 & 安全** | Medical Report Generation with Adapter (1)；Forensic Iris Synthesis (24)；ZePT (98)；Do Not DeepFake Me (19) | ① **Adapter + Knowledge‑enhancement loss** 在 BLIP‑2 上显著提升医学报告生成 ROUGE/CIDEr；② **StyleGAN** 合成后‑mortem 虹膜，提供标注稀缺的合成数据；③ **Zero‑shot pan‑tumor segmentation** 基于 query‑disentangling 进行未知肿瘤分割；④ **几何‑隐私重建** 使用后脑图像 + 去敏感梯度，防止 DeepFake |
| **⑦ 多模态交互与仿真** | L2I / SimCopilot (5)；PhysHOI (50);  MEVG (16);  NewMove (100) | ① **自然语言驱动的交互仿真**，把一句话转化为可执行的渲染代码；② **物理‑基础 HOI 模仿**，通过 **Contact Graph** 与 **无任务奖励** 直接学习；③ **多事件视频生成**（MEVG）通过 **last‑frame aware diffusion** 保持跨事件一致性；④ **自定义动作** 在文本‑视频模型上学习新运动 |
| **⑧ 评测 & 基准** | L2I (5)；VRPTEST (17)；SingingHead (49)；MAVREC (73)；Open‑Vocabulary Segmentation (18) | 建立 **自然语言‑到‑交互/对象** 基准，提供 **大规模多模态标注**，并在对应任务上验证新模型的有效性 |
| **⑨ 资源‑受限与高效推理** | Approximate‑Caching (55)；Smooth Diffusion (53)；EAGLES (84)；KOALA (4)；KOALA‑Turbo (4) | 通过 **模型蒸馏、低秩适配、缓存复用、稀疏注意力** 等技术，使大模型在 **8 GB GPU** 或 **CPU** 上可用，降低部署门槛 |
| **⑩ 可信性与可解释性** | Trustworthy V‑L Transformers Survey (34); SelfEQ (77); Visual Grounding Self‑Consistent (77) | 系统化审视 **偏差 / 鲁棒 / 可解释性**，并提出 **自洽解释** 训练策略提升视觉定位的准确性 |

> **说明**：上述表格仅列出每个子方向的“标志性”论文。实际报告在**第 3 节**会对 **所有 105 篇** 逐一给出核心贡献、方法要点与实验数据。

---

## 3️⃣ 新颖方法细节（逐篇归类解读）

> 为了避免冗长，每个子方向内部采用 **小标题 + 关键要点** 的方式呈现。阅读时可直接跳到感兴趣的领域。

### 3.1 Diffusion 系列（图像/视频/3D 生成 & 加速）

| 编号 | 题目 | 方法概览 | 任务/场景 | 实验/数据 |
|------|------|----------|-----------|-----------|
| **[2]** | *Style Transfer to Calvin and Hobbes comics using Stable Diffusion* | 使用 **LoRA** 微调 `stable‑diffusion‑v1.5`，只需极少参数即可捕捉 Calvin & Hobbes 的笔触。 | **风格迁移**（任意输入 → 卡通风格） | 视觉上“质量与训练时间的最佳平衡”。 |
| **[3]** | *Stable Diffusion for Data Augmentation in COCO and Weed Datasets* | 通过 **Image‑to‑Image**, **DreamBooth**, **ControlNet** 三种 Stable Diffusion 变体生成合成图像，随后在 **分类** 与 **目标检测** 上做增量训练。 | 小样本、类别稀疏的 **COCO** 子集 / **杂草** 物种 | 对 7 类图片 + 3 种杂草实验显示 **部分类别** 的 AP 提升明显，证明 Diffusion 可做 **高质量数据增强**。 |
| **[4]** | *KOALA: Memory‑Efficient and Fast Diffusion Models for Text‑to‑Image Synthesis* | ① **知识蒸馏**：自注意力层最关键；② **高分辨率‑短标题** 数据更重要；③ **Step‑distilled Teacher** 降低噪声步数。构建 **KOALA‑Turbo（1 B）** 与 **KOALA‑Lightning（700 M）** 两个紧凑 U‑Net。 | T2I 生成（1024 px），在 **RTX 3060Ti (8 GB)** 上即可运行 | 相比 **SDXL**，KOALA‑Lightning 速度提升 **4×**，mIoU（生成质量）仅略逊，且在 **8 GB** 显存下可以完成 1024 px 生成。 |
| **[9]** | *DiffusionPhase: Motion Diffusion in Frequency Domain* | 将人体动作 **Fourier‑Phase** 进行压缩表征，构建 **条件扩散** 在频域预测周期性运动参数。 | 文本 → 任意长度 **人类动作序列**（“walk forward”） | 在 **HumanML3D** 与 **KIT** 数据集上比最新方法产生更丰富、多样、平滑的动作，并实现长序列自然过渡。 |
| **[13]** | *An unsupervised approach towards promptable defect segmentation in laser‑based additive manufacturing by Segment Anything* | 采用 **Segment Anything Model (SAM)** + **多点无监督聚类** 生成 **Prompt**，实现 **激光熔融（L‑PBF）** 中孔洞（Porosity）
