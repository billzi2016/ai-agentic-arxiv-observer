# 2023-08-25 · cs.CV · Part 1/1

> 论文数：61 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑08‑25 cs.CV (第 1/1 部分，共 61 篇) 研究动态报告**  
（所有信息均严格依据摘要，未作任何外推或捏造；文中专有名词、模型、数据集等均保留原英文）

---

## Ⅰ. 当日热点研究方向概览

| 方向 | 代表性关键词 | 涉及篇数 |
|------|--------------|----------|
| **① 长时域光流与运动估计** | AccFlow、Backward Accumulation、CVO 数据集 | 1 |
| **② Diffusion 及其在生成/恢复中的统一化** | Diff‑Retinex、Residual Denoising Diffusion Models、Unified Concept Editing、EfficientDreamer、Human Mesh Diffusion、Survey of Diffusion Image Generation | 7 |
| **③ 自监督 / 半监督学习的跨域/开放集拓展** | IOMatch、BiMem、Self‑supervised hotspot detection、Self‑supervised scene‑text segmentation、Cross‑Context Learning (CGH) | 5 |
| **④ 类别不平衡、增量学习与长尾问题** | Dual Compensation Residual Networks、Dynamic Residual Classifier、Residual Balanced Multi‑Proxies Classifier、Dual Feature Compensation Module | 3 |
| **⑤ 大规模视觉语言模型 (VLM) 与多模态指令微调** | MultiCapCLIP、DFER‑CLIP、PVIT、Position‑enhanced Visual Instruction Tuning、Prompt‑based multilingual captioning | 4 |
| **⑥ 开放词汇检测与评估** | OVDEval、NMS‑AP、Open‑set SSL (IOMatch) | 2 |
| **⑦ 3D 重建、形状先验与点云学习** | GridPull、DPF‑Net、3D Facial Attribute Translation、Unpaired Multi‑domain Attribute Translation、Textureless Deformable Surface Reconstruction (UV markers) | 5 |
| **⑧ 视频/时序模型的高效与鲁棒** | ReST (spatial‑temporal graph for MC‑MOT)、JointFormer (VOS)、Eventful Transformers、DTNet (video demoireing)、EventTransAct、EfficientDreamer (orthogonal‑view diffusion) | 6 |
| **⑨ 医学影像与诊疗辅助** | GEMTrans (echocardiography), SC‑GAN (virtual IHC staining), SAH mortality prediction, Glaucoma SSL (Harvard‑GDP), HMDiff (human mesh), Relighting NeRF, Wavelet‑Transformer for medical segmentation, RestNet (cross‑domain few‑shot seg) | 9 |
| **⑩ 远程感知与地球观测** | Interactive segmentation for remote sensing, DISGO OCR evaluation, Burnt‑area extraction (VQ‑VAE), Demographic prediction from satellite, HYPSO‑1 hyperspectral dataset, Multi‑modal sentiment analysis (MuSe) | 6 |
| **⑪ 轻量化、极端环境诊断** | Fast‑MpoxNet, ACC‑UNet, Squeeze aggregated excitation network (SaEnet) | 3 |
| **⑫ 其他创新** | Bundle‑adjustment RL (Game of BA), Animation sketch inbetweening (SAIN), 3D hand reconstruction (HiFiHR), PCNN nearest‑neighbor explanations, Vision‑Transformer landmark detection, Infra‑Vis fusion (AMFusionNet) | 6 |

从整体来看，**Diffusion** 正在从“生成”向“恢复、推理、跨模态编辑”全方位渗透；**自监督/开放集学习** 继续突破标签稀缺的瓶颈；**大模型与多语言/多模态指令调优** 成为提升跨语言通用性的核心手段；**3D 重建** 与 **点云隐式表示** 通过结构化先验和离线网格加速实现大规模实用化；在**医学影像**方向，**解释性 Transformer** 与 **跨域少样本** 成为提升临床可信度的关键。

---

## Ⅱ. 代表性工作及核心贡献（按方向细分）

### 1. 长时域光流 – AccFlow  

- **贡献**：提出 **AccFlow**，一种递归式 **Backward Accumulation** 框架，用 **AccPlus**（可变形模块）在逆向累加局部光流的同时通过 **Adaptive Blending** 缓解遮挡与累积误差。  
- **创新点**：首次系统性对比 **Backward** 与 **Forward** 累加的优劣，证明后者在长距离流估计上更具鲁棒性。  
- **数据**：构建大规模高质量 **CVO** 数据集，提供相邻与遥远帧的真实光流标注。  
- **实验**：在 CVO 上显著优于现有长程光流方法。  

### 2. Diffusion 系列（7 篇）  

| 论文 | 任务 | 方法亮点 |
|------|------|----------|
| **Survey of Diffusion Based Image Generation Models** | 全景综述 | 梳理 **Stable Diffusion**、**Imagen**、**DALL‑E 2** 等大模型的未解决问题与解决方案，提供研究路线图。 |
| **Diff‑Retinex** | 低光图像增强 | 将 **Retinex 分解** 与 **Transformer‑Attention** 融合，随后使用 **多路径生成式 Diffusion** 重建正常光照的概率分布，能够恢复暗照、噪声、颜色偏差等多种退化。 |
| **Residual Denoising Diffusion Models (RDDM)** | 统一生成 & 恢复 | 将传统单一噪声扩散拆分为 **Residual Diffusion**（指导从降质到目标）和 **Noise Diffusion**（保持多样性），实现仅用 **L1** 损失的 UNet 即可在图像生成、去噪等任务上竞争 SOTA。 |
| **Unified Concept Editing (UCE)** | 文本‑图像安全编辑 | 基于闭式解的 **概念编辑**，一次性实现 **去偏差 / 样式抹除 / 内容审查** 多任务编辑，且无需重新训练扩散模型。 |
| **EfficientDreamer** | 文本‑驱动 3D 内容创建 | 首创 **Orthogonal‑view Diffusion Prior**：一次性生成四视角子图，提供强几何先验，成功缓解 **Janus** 问题并提升 3D 细节。 |
| **Human Mesh Diffusion (HMDiff)** | 单张图像 3D 人体网格恢复 | 将 **Diffusion** 视作逆向采样过程，配合 **Distribution Alignment Technique (DAT)** 把人体先验分布注入扩散路径，实现多数据集 SOTA。 |
| **Residual Denoising Diffusion Models**（已列） | — | — |

**总体趋势**：Diffusion 已从纯粹的 **图像合成** 拓展到 **逆向推断、结构恢复、跨模态编辑**，并通过 **多视角先验、残差引导、概念编辑** 等技巧克服原有的几何失真与安全隐患。

### 3. 自监督 / 开放集学习（5 篇）

| 论文 | 任务 | 关键技术 |
|------|------|----------|
| **IOMatch** | Open‑set SSL | 同时利用 **inliers** 与 **outliers**，多二分类 + 常规闭集分类形成 **统一伪标签**，在极少标签情况下避免误删有价值的样本。 |
| **BiMem** | Black‑box UDA | **Bi‑directional Atkinson‑Shiffrin Memory**：感官记忆、短时记忆、长期记忆三层交互，实现对噪声伪标签的即时纠正，适用于分类、分割、检测等多任务。 |
| **Self‑supervised hotspot detection** | 热点检测 (热成像) | 基于 **SimSiam** 的表征学习 + 细化的 **ensemble classifier**，在自建热图数据集上实现 97% 准确率、Dice 0.736，超过所有监督方法。 |
| **Self‑supervised scene‑text segmentation** | 场景文字分割 | 引入 **Region Query Module** 与 **Representation Consistency Constraints**，利用 **文本定位多边形掩码** 作为辅助信息，完全摆脱像素级标注和合成数据预训练。 |
| **Cross‑Context Learning (CGH)** | 自监督表征学习 | 同时对 **Global** 与 **Hypercolumn**（中层特征堆叠）进行 **相互约束**，提升实例间关系一致性，在线性分类与下游任务上超越现有 SOTA。 |

**共性**：无论是 **开放集** 还是 **跨域**，均通过 **记忆/对齐机制** 或 **多视角伪标签** 来降低标签噪声或模型偏置，实现在极端数据缺乏情况下的稳健学习。

### 4. 类别不平衡与增量学习（3 篇）

| 论文 | 目标 | 创新模块 |
|------|------|----------|
| **Dual Compensation Residual Networks** | 长尾分类 | **Feature Compensation Module (FCM)** 估计尾类特征漂移；**Logit Compensation Module (LCM)** 将漂移向量投射到类内变异空间；**Residual Balanced Multi‑Proxies Classifier (RBMC)** 通过残差路径保持头类知识。 |
| **Dynamic Residual Classifier (DRC)** | 类增量学习（CIL） | 基于 **Residual Classifier** 的 **Branch Layer Merging**，并加入 **Dynamic Residual** 机制自动适应每个增量阶段的样本不平衡；兼容各种 CIL 流水线。 |
| **Dynamic Residual Classifier (DRC)** （同上） | — | — |

**亮点**：从 **特征漂移** 角度解释尾类过拟合，提出 **双重补偿**（特征 + logits），并通过 **残差化分类器** 在增量学习中实现 **动态平衡**。

### 5. 大模型与多模态指令调优（4 篇）

| 论文 | 任务 | 方法要点 |
|------|------|----------|
| **MultiCapCLIP** | 零样本多语言视觉描述 | 只使用 **文本** 进行训练，步骤：① 检索 **概念 Prompt**（保持场景知识），② 自动编码 Prompt 学习目标语言的写作风格；在测试时直接对视觉输入检索 Prompt。 |
| **DFER‑CLIP** | 动态表情识别 | 基于 **CLIP**，视觉端加入 **Transformer 编码器** 形成时间特征，文本端使用 **LLM（ChatGPT）生成的表情描述** + 可学习 token，以 **类描述 + 上下文 token** 生成更细粒度的伪标签。 |
| **PVIT** | 多模态大语言模型 (MLLM) | 在 **CLIP** 基础上增设 **Region‑level Vision Encoder**，并构造 **图像‑区域‑语言指令** 数据集，实现细粒度视图对齐。 |
| **Prompt‑based multilingual captioning (MultiCapCLIP)** (同上) | — | — |

**趋势**：**提示工程** 与 **多语言/多模态指令** 正在降低对大规模标注的依赖，尤其在 **视觉语言对齐** 与 **跨语言生成** 上表现出显著提升。

### 6. 开放词汇检测与评估（2 篇）

| 论文 | 核心 | 贡献 |
|------|------|------|
| **OVDEval** | 开放词汇检测 (OVD) 细粒度评估 | 9 大子任务（常识、属性、位置、关系等），提供 **硬负例**，并提出 **NMS‑AP** 纠正传统 AP 在细粒标签上的失真。 |
| **IOMatch**（已列） | 开放‑集 SSL | 通过 **联合使用** inlier 与 outlier，实现无需先验检测的开放集合学习。 |

### 7. 3D 重建与几何先验（5 篇）

| 论文 | 目标 | 方法要点 |
|------|------|----------|
| **GridPull** | 大规模点云隐式表示 | 用 **离散网格距离场** 替代神经网络直接预测，实现 **快速查询 + 连续梯度正则**，并通过 **树结构** 加速点到表面距离计算。 |
| **DPF‑Net** | 无监督结构重建 | 采用 **Deformable Primitive Field**：① 原始几何 **Primitive Generation**（姿态、位置、尺寸），② **Primitive Deformation** 预测稠密变形场，兼顾全局结构与细节。 |
| **Unpaired Multi‑domain Attribute Translation of 3D Facial Shapes** | 3D 脸部属性迁移 | 设计 **Square‑Symmetric Geometric Map (SSGM)** 将 3D 顶点映射至方形像素网格，配合 **GAN** 进行 **多域无配对** 学习，支持表情、性别、老化等属性生成。 |
| **Textureless Deformable Surface Reconstruction with Invisible Markers** | 纹理稀缺表面重建 | 使用 **UV‑可视荧光标记**（在 UV 光下显现，常光下不可见）并配合 **多摄像头时分采集**，在 UV 模式下捕获高质量纹理、在可见光模式下保留原始外观。 |
| **Human Mesh Diffusion (HMDiff)**（已列） | — | — |

**共性**：通过 **离散网格 / 参数化原始体** 或 **可逆标记** 引入 **显式几何先验**，大幅提升 **可扩展性** 与 **细节保真度**，并在 **无监督** 或 **少标注** 场景下实现高质量重建。

### 8. 视频/
