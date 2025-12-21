# 2025-12-20 · cs.CV · Part 1/1

> 论文数：43 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑12‑20 计算机视觉（cs.CV）每日研究动态报告  

**总览**：本日共收录 43 篇 cs.CV 方向的预印本文献，涉及医学影像、三维重建、生成模型、跨模态视觉‑语言（VLM）以及实际行业落地等多个子领域。整体来看，**（1）医学影像的深度预测与多模态分割仍是热点；（2）全三维扩散先验与高效布朗运动（diffusion）模型在 CT 重建、材质提取、视频插帧等任务中取得突破；（3）对 Vision‑Language 模型的系统性偏差、隐私安全与高效推理进行深入分析；（4）基于图结构的对象中心表征与轻量化 MIL 正在提升对复杂场景的鲁棒性；（5）从大模型微调到全新任务的“一次标注”自适应方案快速增长。**以下分块展开**，每篇论文均标注关键技术名词，保持原文命名不翻译。

---

## Ⅰ. 医学影像与诊断（15 篇）

| 方向 | 代表性论文 | 主要贡献 / 方法亮点 | 实验/数据集 |
|------|------------|--------------------|-------------|
| **单目深度估计（内镜）** | **EndoStreamDepth** | ① 单帧深度网络加入内镜专用几何变换；② 多层 **Mamba** 时序模块在不使用批处理的情况下实现跨帧信息传播；③ 层次化多尺度监督 + 边界锐化 + 全局几何一致性 loss。实现 **实时** 预测并在两个公开结肠镜数据集上显著超越 SOTA。 | 公开的 Colonoscopy depth datasets |
| **3D CT 重建（扩散先验）** | **Local Patches Meet Global Context** | 首创 **3D Patch‑based Diffusion Model**：学习位置感知 3D 局部 patch 的概率分布，同时以下采样全局体作为上下文，实现 **局部‑全局耦合**。在 512×512×256 超高分辨率 CT 重建上仅 20 分钟即可完成，效率与精度双赢。 | 多个公开 3D CT 数据集 |
| **基础模型一站式定制** | **AtlasSegFM** | 1）通过 **atlas‑registration** 为 foundation segmentation model 生成上下文感知 Prompt；2）**Test‑time Adapter** 融合 Atlas 配准结果与 foundation 预测，实现 **单张标注** 的一键定制。对小结构（血管、神经等）提升尤为明显。 | 多模态公开 & 内部数据，涵盖多器官 |
| **异常检测** | **ET‑STPM** | 在 **Student‑Teacher Feature Pyramid Matching** 框架中，将教师网络先在 ImageNet 预训练再在 **MVTech‑AD** 微调，得到 **0.971**（图像层面）和 **0.977**（像素层面）的平均准确率。 | MVTech‑AD |
| **骨龄评估** | **BoNet+** | 双流网络：全局流使用 **Transformer**（多头自注意力），局部流使用 **RFAConv**（自适应多尺度注意力卷积），随后在 **Inception‑V3** 中融合。RSNA 与 RHPE 上分别达到 **MAE 3.81** / **5.65** 个月。 | RSNA、RHPE |
| **伤口自动分类** | **WoundNet‑Ensemble** | 三模型融合（ResNet‑50、DINOv2 ViT、Swin）+ 加权投票，5 176 张伤口图像上 **99.90 %** 准确率；并提供伤口愈合速率、严重度评分的 IoMT 监测系统。 | 5 175 张伤口图像 |
| **膝关节半月板分级** | **MeniMV** | 首个 **多视角（矢状+冠状）** 半月板伤害数据集（3 000 例），提供四级分级标签；对多种 CNN/Transformer 进行基准实验，明确了分级任务的难点。 | 3 000 例 MRI |
| **古种子分类** | **APSNet** | 为考古种子图像设计 **Size Perception & Embedding (SPE)** 模块，显式捕获尺寸特征；采用 **Asynchronous Decoupled Decoding (ADD)** 实现通道/空间双向解码，整体准确率 **90.5 %**。 | APS 数据集 8 340 张 |
| **材料从单图提取** | **MatE** | ① 基于深度估计的 **几何先验** 完成粗校正；② 双分支 **Diffusion** 生成 albedo、normal、roughness、height 四张 PBR 贴图，实现对未知光照/视角的鲁棒性。 | 合成 + 真实场景 |
| **3D 视觉语义场景完成** | **ESSC‑RM** | 将 **Prediction Noise‑Aware Module (PNAM)**（3D U‑Net）和 **Voxel‑level Local Geometry Module (VLGM)** 作为后处理插件，显著提升 **SemanticKITTI** 上的 mIoU（CGFormer 16.87→17.27%）。 | SemanticKITTI |
| **多模态医学图像分割（对齐）** | **SDCM** | 引入 **Spectral Discrepancy** 与 **Cross‑modal Semantic Consistency** 两大机制：① SCL 消除光谱带间不一致；② SGG 通过波段重要性门控剔除冗余；③ SDA 丰富高层语义。对两大高光谱检测基准实现 SOTA。 | 两个高光谱数据集 |
| **血管造影 3D 重建** | **Joint Learning of Depth, Pose & Local Radiance Field** | 1）采用 **ViT‑depth**（具度量尺度监督）得到全局一致深度；2）**Feature Bundle‑Adjustment** 用金字塔特征而非关键点抑制漂移；3）**增量局部 NeRF（hash‑grid）** 动态分配，单卡实现城块级覆盖。T&T benchmark 上 **ATE 0.001‑0.021 m**，显著优于 BARF/NoPe‑NeRF。 | Tanks‑and‑Temples |
| **实时视频帧插值** | **SG‑RIFE** | 通过 **Parameter‑efficient fine‑tuning** 将预训练 **RIFE** 与冻结的 **DINOv3 ViT** 融合；新增 **Split‑Fidelity Aware Projection Module (Split‑FAPM)** 与 **Deformable Semantic Fusion (DSF)**，在 SNU‑FILM 上实现接近扩散模型的感知质量但保持实时（>30 fps）。 | SNU‑FILM |
| **零样本图像修补** | **Efficient Zero‑Shot Inpainting with Decoupled Diffusion Guidance** | 设计 **Gaussian posterior transition** 替代传统梯度‑Jacobian 计算，显著降低显存占用与推理时长；在不重新训练的前提下保持与微调基线相当的观察一致性。 | 多公开图像基准 |
| **AI‑Generated Image 检测** | **Combined Uncertainty + Particle Swarm Optimised Rejection** | 融合 **Fisher 信息**、**Monte‑Carlo Dropout 熵** 与 **Deep Kernel Learning（GP）** 三类不确定性；使用 **粒子群优化** 学习权重与阈值，实现对未知生成模型（GLIDE、Midjourney 等）约 **70 %** 的错误拒绝率，并在 FGSM/PGD 攻击下仍保有 60 %+ 的防护能力。 | 多生成模型 |
| **暗模式 UI 检测** | **Dark Pattern YOLOv12x** | 构建 4 066 张 UI/UX 截图（5 类暗模式元素）数据集；使用 **YOLOv12x** 进行迁移学习，实现 **mAP@50=92.8 %**、**FPS=40.5**，满足实时在线监测需求。 | 自建 UI 数据集 |
| **植被指数饱和下 LAI & SPAD 估计** | **MCVI‑SANet** | 轻量化 **ViT‑style** 结构（0.10 M 参数），核心是 **VI‑SABlock**（植被指数饱和感知），配合 **VICReg** 半监督学习；在 10 次重复实验中 LAI R²=0.8123、SPAD R²=0.6846，均优于所有基线。 | 农业遥感数据集 |

> **小结**：医学影像方向呈现**“端到端 + 稀疏标注”**的趋势：从 **EndoStreamDepth**、**AtlasSegFM** 到 **ET‑STPM、BoNet+**，均强调 **单帧或单例标注** 通过 **多尺度监督、图像几何先验或跨模态适配** 完成高精度预测。与此同时，**高分辨率 3D 重建**（本节 3D CT 与 3D NeRF）与 **扩散模型在医学场景的高效落地**（如 **MatE、Plasticine**）成为新热点。

---

## Ⅱ. 生成模型与扩散技术（8 篇）

| 论文 | 创新点 | 关键实验 |
|------|--------|----------|
| **Local Patches Meet Global Context**（已列于医学） | 3D‑patch diffusion + 位置感知 + 全局下采样体；实现 512×512×256 高分辨率 CT 重建，20 min 完成。 | 多数据集 CT 重建 |
| **MACE‑Dance** | 两级 **Mixture‑of‑Experts**：Motion Expert 使用 **BiMamba‑Transformer** + **Guidance‑Free Training**（GFT）生成 3D 舞蹈；Appearance Expert 进行 **运动‑参考** 条件视频合成，采用 **kinematic‑aesthetic fine‑tuning**。 | 大规模音乐‑舞蹈对齐数据集 |
| **Loom** | “Interleaved Text‑Image Generation” 通过 **Diffusion‑Transformer** 交替嵌入文本与视觉向量；采用 **语言规划策略** 将指令拆解为 stepwise Prompt+Frame；只采样最近几帧历史，提升长程一致性。 | 50K 教程数据集，超过 Anole 基准 2.6 分 |
| **Plasticine** | 首个 **可追溯 (traceable) 医学图像翻译** 框架：在扩散去噪过程中显式学习 **空间变换**（位移场）+ **强度映射**，实现像素级对应。 | 医学跨域（不同设备）翻译 |
| **MatE**（已列） | 基于 **几何先验 + 双分支 Diffusion** 的材质提取，解决光照/视角不确定性。 | 合成与真实材质实验 |
| **MatSpray** | 将 2D 生成的 PBR 材质映射到 **Gaussian Splatting 3D 场景**；通过 **Ray‑Tracing 投影** 与 **Neural Merger** 细化，显著提升多视角一致性。 | 多场景重建定量评估 |
| **SG‑RIFE**（已列） | 将语义特征（DINOv3）注入流式插帧网络，取得 **Diffusion‑level感知质量** 但保持 **实时**。 | SNU‑FILM |
| **Efficient Zero‑Shot Inpainting**（已列） | 通过 **Decoupled Diffusion Guidance** 将采样过程转化为闭式高斯后验，省去每步的反向传播。 | 多图像基准 |

> **趋势**：从 **“高维全局先验”**（3D Patch Diffusion）到 **“轻量化、实时化的扩散增强”**（SG‑RIFE、Zero‑Shot Inpainting），研究重点逐步转向 **在保证生成质量的前提下削减计算成本**。在艺术与医学两大场景，**跨模态语义引导**（如 DINOv3、文本规划）已成为提升感知质量的核心手段。

---

## Ⅲ. 跨模态视觉‑语言与隐私安全（7 篇）

| 论文 | 关注点 | 方法要点 | 关键结果 |
|------|--------|----------|----------|
| **Investigating Spatial Attention Bias in VLMs** | 系统性 **左‑右注意偏差**（≈97% 左侧先描述） | 大规模对比实验，分析数据标注、语言方向与模型架构的关系；提出偏差源自 **网络对称结构** 而非语言顺序。 | 在多模型、多语言环境均复现该偏差 |
| **Who Can See Through You?** | VLM‑基属性推断攻击防护 | **隐私‑效用双目标** 优化：在视觉一致性约束下最小化属性推断成功率；并发布 **VPI‑COCO**（522 图）用于统一评测。 | PAR<25%，NPAR>88%，视觉保真度高 |
| **AmPLe** | 多 Prompt 学习中的 **模型‑Prompt 匹配偏差** 与 **样本‑Prompt 偏差** | 采用 **信息论驱动的语义提取** 生成 **去偏权重**；对多模态模型进行 **自适应集合学习**。 | 在新类、新域、跨数据集三类任务上均显著优于基线 |
| **Adaptive‑VoCo** | 视觉 token 压缩的 **复杂度感知自适应** | 通过 **patch entropy** 与 **attention variance** 预测图像复杂度，动态选择压缩率；加入 **rate‑regularization + complexity alignment** 损失。 | 多任务上压缩率提升 15‑20% 同时保持或提升准确率 |
| **GTMA** | OOD 场景下 VLM 表征失效 | 推导 **伪词向量** 与视觉锚匹配的 **梯度‑基自适应优化**（Guided Target‑Matching Adaptation），在推理时即时生成补足的文本嵌入。 | ImageNet‑R、VISTA‑Beyond 上 OOD 零‑shot提升 15‑20% |
| **Quadrant Segmentation VLM** | 医学解释性：DR 检测 + 多模态（Fundus+OCT）+ Few‑shot | 使用 VLM 生成 **分割热图 + 文字解释**；基于 **Quadrant** 分布进行少样本微调，呈现与眼科医生相似的推理流程。 | 在 3 000 + 1 000 双模态数据上实现可解释的高精度 DR 诊断 |
| **AmPLe**（已列） | 同上，补充说明：提供 **因果理论** 验证 | - | - |

> **综合**：跨模态模型的**系统性偏差**（空间注意、Prompt 匹配）与**隐私风险**已被系统化定义并提供基准（VPI‑COCO）。在此基础上，**自适应压缩（Adaptive‑VoCo）** 与 **动态伪词优化（GTMA）** 让 VLM 在 **资源受限**、**OOD** 两大实际场景下保持性能。**AmPLe** 通过消除 Prompt‑相关偏差，展示了 Prompt‑工程在提升小样本学习稳定性方面的潜力
