# 2025-08-29 · cs.CV · Part 1/1

> 论文数：51 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑08‑29 计算机视觉（cs.CV）研究动态报告**  
（共 51 篇论文，依据标题与摘要提炼核心贡献、方法要点、实验场景与趋势，全文中文撰写，专有名词、模型名、数据集名保持原文）

---

## 一、热点方向概览

| 方向 | 代表性子主题 | 关键技术/方法 | 主要实验平台/数据集 |
|------|--------------|---------------|----------------------|
| **① 高效 3D 重建与渲染** | Diffusion‑based 3D 人体姿态估计、Gaussian Splatting、全局树映射 | Hierarchical Temporal Pruning、Sparse‑Focused Temporal MHSA、Mask‑Guided Pose Token Pruner、Scale‑GS、完整 Gaussian Splatting（Latent Diffusion） | Human3.6M、MPI‑INF‑3DHP、PlanetScope、Arbitrary‑view 3DGS 基准 |
| **② 合成数据与数据稀缺破解** | OCT‑3D 指纹、低成本合成对象检测、遥感自监督、医学 X‑光域适配 | Print2Volume（三阶段：2D Style Transfer → 3D Structure Expansion → OCT Realism Refiner）、FLORA（Flux 1.1 Dev + LoRA 微调）、SatDINO（DINO + GSD 编码 + Adaptive View Sampling）、MedShift（Flow Matching + Schrödinger Bridges） | 420 k 合成 OCT 指纹、7 个目标检测数据集、X‑DigiSkull、多个遥感基准 |
| **③ 医疗影像多模态 / 病理学** | 手术视频数据集、跨模态风险预测、时序医学生成、异常检测 | GLENDA（首个子宫内膜异位症标注数据集）、ECHO（Tri‑variate Diffusion for HOI）、Temporal Flow Matching（TFM）四维医学轨迹、TMUAD（三记忆体结构化/逻辑异常检测） | Human3.6M, MPI‑INF‑3DHP, GLENDA、X‑DigiSkull、ccRCC 多模态队列、Kidney toxicology (158 种化合物) |
| **④ 增量 / 连续学习（无标签）** | 类别增量、无监督视频持续学习、伪标签生成 | ICPL（Confidence‑based Pseudo‑Labels）、Unsupervised Incremental Learning (ICPL‑style) 结合 CIL、U‑VCL（Kernel Density Estimation + 动态聚类） | CIFAR‑100、ImageNet‑100、UCF101、HMDB51、Something‑to‑Something V2 |
| **⑤ OOD 检测与模型可靠性** | 多方法融合、特征截断、激活熵监测 | Multi‑Method Ensemble（MME）Score、Entropy‑Based Activation Monitoring、MM‑SeR（轻量图像字幕） | ImageNet‑1K、CIFAR‑10/100、各种 OOD 基准 |
| **⑥ 大模型 / 多模态对齐** | 视觉‑语言模型（VLM）自监督、隐私安全、GUI 代理、交互式标注 | SatDINO、Safe‑LLaVA（PRISM + 隐私去除）、UItron（感知 + 规划 + 强化学习 curriculum）、VILOD（交互式可视化标注） | 多个卫星影像基准、LLaVA‑1.5‑e、移动/PC GUI 环境、COCO‑style 检测 |
| **⑦ OCR 与文本‑图像桥接** | 行级 OCR、文本‑图像检索、生成式检索 | 行级 OCR（Line‑Level OCR pipeline）+ 251‑图像数据集、Category‑level Text‑to‑Image Retrieval（Diffusion + Vision Encoder + 聚合网络） | 英文文档图像、COCO‑Style 检索数据集 |
| **⑧ 其他应用驱动** | 高精度 Hough 变换、工业轮廓检测、无人机场景映射、无人驾驶 QA、医学异常检测、天体引力透镜 | FHT2SP、语言引导生成式轮廓、Probabilistic BEV Projection、DriveQA、GraViT、TMUAD | 任意形状图像、FabTrack、nuScenes、Argoverse2、LSST、VSI‑Bench/ VLN‑CE |

---

## 二、代表性工作细分解析

### 1. 高效 3D 人体姿态与渲染

| 论文 | 核心贡献 | 方法亮点 | 实验与结果 |
|------|----------|----------|------------|
| **Efficient Diffusion-Based 3D Human Pose Estimation with Hierarchical Temporal Pruning** | 在保持最先进姿态精度的前提下，将 diffusion‑based 3D 人体姿态的计算量显著削减。 | - **Temporal Correlation‑Enhanced Pruning (TCEP)**：自适应时间图捕捉帧间运动关联，筛选关键帧。<br>- **Sparse‑Focused Temporal MHSA (SFT‑MHSA)**：利用帧稀疏性降低多头自注意力开销。<br>- **Mask‑Guided Pose Token Pruner (MGPTP)**：基于聚类的语义层剪枝，仅保留信息密集的 pose token。 | Human3.6M、MPI‑INF‑3DHP 上，训练 MACs ↓ 38.5%，推理 MACs ↓ 56.8%，推理速度提升 81.1%，并刷新 SOTA。 |

| 论文 | 核心贡献 | 方法亮点 | 实验与结果 |
|------|----------|----------|------------|
| **Scale‑GS: Efficient Scalable Gaussian Splatting via Redundancy‑filtering Training on Streaming Content** | 将 3D Gaussian Splatting 推向 **动态场景**，显著降低每帧训练成本。 | - **层次化锚点结构**：粗层 Gaussians 负责全局结构，细层仅在需要时激活。<br>- **Hybrid Deformation & Spawning**：基于高斯形变捕捉短时运动，生成新高斯处理大幅位移。<br>- **双向自适应遮罩**：剔除静态区域，优先学习信息丰富视角。 | 在公开 4D 视图数据上，视觉质量保持 SOTA 水平，训练时间比传统 3DGS 下降约 40%。 |

| 论文 | 核心贡献 | 方法亮点 | 实验与结果 |
|------|----------|----------|------------|
| **Complete Gaussian Splats from a Single Image with Denoising Diffusion Models** | 仅凭 **单张图像** 推断完整 3D 场景的 Gaussian splat，解决遮挡/视野缺失的多模态歧义。 | - **生成式扩散**：在潜空间学习 3D Gaussian splat 分布，而非单点回归。<br>- **Variational AutoReconstructor**：自监督从 2D 图像学到潜空间，绕过缺乏 3D 真值的难题。 | 在多个合成/真实数据集上，能够生成多样且细致的 360° 渲染；相较于回归式方法消除模糊与不合理假设。 |

| 论文 | 核心贡献 | 方法亮点 | 实验与结果 |
|------|----------|----------|------------|
| **Unfolding Framework with Complex‑Valued Deformable Attention for High‑Quality Computer‑Generated Hologram Generation** | 将 **深度展开** 与 **复数可变形自注意力** 融入 CGH，提升光学重建质量与解释性。 | - **ABPM**：自适应保宽模型，扩展工作距离；<br>- **PCD**：相位域复数去噪器，利用复数形变注意力捕获全局依赖，PSNR > 35 dB。 | 在模拟与真实全息实验中均实现 SOTA，证明物理约束与深度学习的可解释结合。 |

| 论文 | 核心贡献 | 方法亮点 | 实验与结果 |
|------|----------|----------|------------|
| **Trees as Gaussians: Large‑Scale Individual Tree Mapping** | 首次在 **全球 3 m 分辨率 PlanetScope** 上实现 **单棵树级别** 的检测与覆盖映射。 | - 使用 **可伸缩 Gaussian 核** 模拟树冠形状，直接输出树中心点与二值覆盖。<br>- 训练数据由 **航空激光雷达** 自动抽取的 **数十亿点** 组成，支持林内外树检测。 | 与现有树覆盖图比较，R² = 0.81（对比航空 lidar），在多生物群系均衡检测，细调手工标签可进一步提升。 |

### 2. 合成数据、低资源学习与自监督

| 论文 | 核心贡献 | 方法亮点 | 实验与结果 |
|------|----------|----------|------------|
| **Print2Volume** | 解决 **OCT 指纹** 大规模标注瓶颈，构建 **420 k** 合成 3D OCT 指纹数据集。 | - 2D Style Transfer 将二值指纹映射至 OCT 投影风格。<br>- 3D Structure Expansion Network 扩展为逼真体积结构。<br>- **OCT Realism Refiner**（3D GAN）添加真实纹理、散斑噪声。 | 在 ZJUT‑EIFD 基准上，以合成数据预训练后再微调，EER 从 15.62% 降至 2.50%。 |
| **FLORA** | **低算力** 生成高质量合成检测数据，仅凭 **Flux 1.1 Dev + LoRA** 微调即可。 | - **LoRA** 低秩适配显著降低 GPU（RTX 4090）需求。<br>- 只生成 **500** 张合成图即可超越使用 **5 000** 张 ODGEN 合成图的检测性能，提升 mAP@.50:.95 达 21.3%。 | 在 7 个公开检测数据集上验证，展示 *质量优先* 而非 *数量堆砌* 的新范式。 |
| **SatDINO** | 将 **DINO** 对比自监督迁移至 **遥感** 场景，加入 **GSD 编码** 与 **自适应视图采样**。 | - 基于对比学习的 **多视图** 采样，兼顾空间分辨率差异。<br>- 在 **MAE** 之上实现更高的表征能力。 | 多遥感数据集实验显示，SatDINO 在多项基准上超越最新 MAE 方法，且消融实验验证 GSD 与 Adaptive View 的独立贡献。 |
| **MedShift** | **跨域** 迁移：合成 X‑ray ↔ 真实 X‑ray，解决衰减、噪声、软组织差异。 | - 基于 **Flow Matching + Schrödinger Bridges** 的 **类条件生成模型**，学习共享、域无关的潜空间。<br>- **X‑DigiSkull**（合成+真实 X‑ray）提供统一评估平台。 | 与体积扩散模型相比，模型更小但在感知与结构一致性间可灵活调节，显著提升跨域 X‑ray 任务的实用性。 |

### 3. 医疗影像多模态融合与异常检测

| 论文 | 核心贡献 | 方法亮点 | 实验与结果 |
|------|----------|----------|------------|
| **GLENDA** | 首个 **子宫内膜异位症** 视频数据集，提供 **区域标注**，填补医学手术视觉数据缺口。 | 与领先医学专家共同构建，覆盖多种手术场景。 | 已公开，已成为后续手术视频理解模型的基准。 |
| **Identifying Surgical Instruments in Laparoscopy Using Deep Learning Instance Segmentation** | 在 **低标注量** 环境下评估 **二分类分割** 与 **多类识别** 的可行性。 | 使用 **Region‑based Fully Convolutional Network**（R‑FCN）实现实例感知分割。 | 实验显示二分类分割已达高精度，但多类辨识仍受仪器外形高度相似的困扰。 |
| **ECHO** | 首个 **头部+手腕跟踪** 的 **全景交互式** HOI 重建框架，支持 **稀疏/间歇** 输入。 | - **三变量 Diffusion**（人‑物‑交互）独立噪声调度，实现跨模态依赖建模。<br>- 可在 **大规模运动数据 + 小规模 HOI** 数据上联合训练。<br>- **Smooth Inpainting** 进行长序列生成。 | 在多个 HOI 基准上取得 SOTA，显著优于只能利用完整传感的先前方法。 |
| **Temporal Flow Matching (TFM)** | 统一 **4D 医学图像** 轨迹生成，支持 **不规则采样** 与 **多先验体积**。 | - **Flow Matching** 直接学习时空分布，兼容 “最近图像预测”。<br>- 可处理 **3D 体积 + 多时间点** 输入。 | 在三大公开纵向医学数据集上均刷新 SOTA，提供可复用的 4D 基线。 |
| **TMUAD** | 将 **结构异常** 与 **逻辑异常** 融合进统一检测框架，首次引入 **文本记忆库**。 | - **类级文本记忆库** 捕获对象的逻辑描述。<br>- **对象级图像记忆库** 保存完整轮廓。<br>- **Patch‑level 记忆库** 检测结构缺陷。 | 在 7 个工业/医学异常检测数据集上均达到 SOTA，证明文本-视觉协同异常感知的有效性。 |
| **Self‑supervised large‑scale kidney abnormality detection** | 首次在 **药物安全性** 规模（158 种化合物）上尝试自监督异常检测。 | - 基于 **UNI Foundation Model** 提取特征，随后 **自监督学习** 提升异常区分能力。 | AUC 0.62，负预测值 89%，虽未达到临床可直接使用，但可显著降低人工审阅负样本的工作量。 |

### 4. 增量/连续学习（无标签）

| 论文 | 核心贡献 | 方法亮点 | 实验与结果 |
|------|----------|----------|------------|
| **Unsupervised Incremental Learning Using Confidence‑Based Pseudo‑Labels (ICPL)** | 用 **置信度过滤的伪标签** 替代人工标注，实现 **无标签增量学习**。 | - 将伪标签嵌入多种 CIL 方法，兼容已有框架。<br>- 在 CIFAR‑100 与 ImageNet‑100 上对比 class‑iNCD，最终精度提升 ≥5%。 | 在细粒度增量场景下同样表现竞争，计算复杂度低，适合资源受限环境。 |
| **Unsupervised Video Continual Learning via Non‑Parametric Deep Embedded Clustering** | 首次系统化 **视频** 的 **无监督** 持续学习，摆脱标签与
