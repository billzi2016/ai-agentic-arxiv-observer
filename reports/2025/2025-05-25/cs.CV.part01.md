# 2025-05-25 · cs.CV · Part 1/1

> 论文数：66 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑05‑25 cs.CV 每日研究动态报告**  
（共 66 篇论文，全部基于标题与摘要信息，未进行任何推断或捏造）

---

## Ⅰ 热点概览

| 方向 | 关键关键词 | 代表性论文（标题） |
|------|------------|-------------------|
| **3D 视觉与点云** | 3D Gaussian Splatting、点云主动学习、全景分割、SLAM、姿态估计、手部重建、视角合成 | 5、8、15、22、23、30、35、38、39、41、45、47、48、59、60 |
| **多模态视觉语言模型（VLM / MLLM）** | 医疗 VQA、医学分割、跨图像理解、空间关系、图文问答、隐私推理 | 1、2、13、17、20、21、31、36、38、40、56 |
| **文本‑图像生成与扩散模型** | Diffusion Distillation、快速推理、风格迁移、Prompt Conditioning、实时渲染 | 10、24、33、34、35、45、50、52、58、61、64 |
| **主动学习 / 任务驱动标注** | LLM 驱动层次标签、稀疏标注、对比学习、示例选择 | 2、51 |
| **开放世界 / 零样本检测** | Open‑set、Open‑ended、查询融合、跨模态攻击防御 | 11、27、29、31、32、42 |
| **隐私、伦理与安全** | 私有属性画像、主动防伪、隐私风险评估 | 38、27 |
| **行业/应用特化** | 医疗诊断、农业杂草识别、虚拟/增强现实、自动驾驶规划、手术图像恢复、情感建模、姿态矫正 | 1、4、6、7、9、14、18、19、23、44、49、55、57、63 |

> **整体趋势**：  
> 1. **大模型向“多图像”与“跨模态”能力扩展**（如 DeepTumorVQA、Med‑MIM、OpenHOI、InfoChartQA）。  
> 2. **3D 视觉的高效表示与渲染**：从 3D Gaussian Splatting 走向体素‑轻量化、视图‑依赖的变形、以及基于几何的深度引导合成。  
> 3. ** diffusion 与生成模型的“轻量化”“低成本”方案**（Fast Kernel‑Space Diffusion、OmniPainter、ReCAP、JEDI）。  
> 4. **主动学习与大语言模型结合**，通过层次化标签、示例筛选提升稀疏标注效率。  
> 5. **隐私风险集中暴露**：VLM‑agentic 框架可从少量个人照片中推断私密属性，促使对防伪水印、数据安全的关注。

下面对每一方向进行细致展开，逐篇给出核心贡献、方法要点、任务场景以及实验/评测亮点。

---

## Ⅱ 3D 视觉与点云系列

### 1. 3D Gaussian Splatting 与大规模 SLAM
| 论文 | 关键贡献 | 方法亮点 | 实验对象/数据 |
|------|----------|----------|----------------|
| **VPGS‑SLAM** (15) | 首个 **3DGS**‑based **大规模** RGB‑D SLAM 框架，支持室内外长序列 | 体素化渐进映射 + 多子图（sub‑maps）实现记忆压缩；2D‑3D 融合相机跟踪 + 2D‑3D Gaussian 回环闭合；在线蒸馏子图融合实现全局一致性 | 多个公开室内（e.g. 7‑Scenes）和室外（e.g. KITTI）数据集，展示对长序列和姿态漂移的鲁棒性 |
| **FV‑GS**（41）| **Feature‑Homogenized Gaussian Splatting**（FHGS），实现从预训练视觉模型（SAM、CLIP）到 **3D** 场景的特征映射，解决 **异构特征的各向异性 vs. 同向性** 矛盾 | 统一特征融合架构 + 非可微特征融合机制 → 视角独立的同质特征；双驱动（外部语义特征、内部高斯聚类）优化 | 多场景 3D 重建，展示在语义特征对齐方面明显提升 |
| **Veta‑GS** (37) | 将 **热红外 (TIR)** 影像引入 **3DGS**，提出视角‑依赖的 **变形场** + **Thermal Feature Extractor** | 视角‑依赖变形捕捉热像素差异；MonoSSIM 作为感知 loss | TI‑NSD 基准，显著降低浮子与模糊 |
| **Triangle Splatting** (47) | 重新引入 **三角形** 作为可微分 splat，兼顾 **高效渲染** 和 **自适应密度**，实现 2400 FPS 渲染速度 | 将三角形渲染转化为差分 splat，兼容 GPU 标准渲染管线 | Mip‑NeRF360 数据集，视觉保真度超越 Zip‑NeRF |
| **Geometry‑guided Online 3D Video Synthesis** (5) | 基于全局几何引导的 **在线** 多视角视频合成，保持 **视图‑时间一致性** | 逐帧细化深度图 → TSDF 融合 → 预训练 blending network 引导几何一致合成 | 真实多视角视频，展示比 select‑input 方法更少 flickering |
| **Improving Novel View Synthesis of 360° Scenes** (59) | 极稀疏视角（4 张）下通过 **合成视角**（上半球采样）扩展点云覆盖，结合 **Diffusion‑based 增强** | 使用 DUSt3R 估计相机姿态 → 合成图像 → 训练 3DGS + 后期 diffusion 增强 | 360° 场景，显著提升稀疏视角新视图质量 |

### 2. 点云分割与主动学习
| 论文 | 关键贡献 | 方法亮点 | 数据/结果 |
|------|----------|----------|-----------|
| **LLM‑Guided Taxonomy and Hierarchical Uncertainty for 3D Point Cloud Active Learning** (2) | 首次**将 LLM**用于自动生成 **层级语义 taxonomy**，并通过 **递归不确定性投射** 进行样本选择 | 通过 LLM Prompt 生成 multi‑level 标签结构；层级不确定性在 0.02 % 注解预算下提升 mIoU≈4 % | S3DIS、ScanNet v2 |
| **Less is More: Efficient Point Cloud Reconstruction via Multi‑Head Decoders** (23) | 证明 **解码器深度** 并非唯一提升因素，提出 **多头解码** 通过独立点子集提升多样性与泛化 | 多头独立重建 → 拼接输出；对比单头基线在 Chamfer、Hausdorff、EMD 上均有提升 | ModelNet40、ShapeNetPart |
| **Disentangled Human Body Representation Based on Unsupervised Semantic‑Aware Learning** (22) | **无监督** 学习可控细粒度语义的 **3D 人体** 表示，提出 **Skeleton‑Grouped Whole‑Aware** 编码‑解码框架 | 通过全身‑骨骼分组实现几何‑语义对应；模板残差学习缓解复杂姿态空间 | 多公开 3D 人体数据集，展示高保真重建 |
| **PolyPose: Deformable 2D/3D Registration via Polyrigid Transformations** (57) | 将 **多刚体**（polyrigid）变换用于 **稀疏 X‑ray** 与 **CT** 体数据的配准，避免全局变形正则化 | 将复杂 3D 形变拆解为若干局部刚体 → 强先验提升配准成功率 | 骨科手术、放疗等稀疏视角数据，显示在仅 2 张 X‑ray 下即可完成配准 |

### 3. 多模态融合（图像+LiDAR / 3D全景分割）
| 论文 | 关键贡献 | 方法亮点 | 实验表现 |
|------|----------|----------|-----------|
| **How Do Images Align and Complement LiDAR? Towards a Harmonized Multi‑modal 3D Panoptic Segmentation** (8) | 提出 **Image‑Assists‑LiDAR (IAL)**，解决 LiDAR‑图像对齐和后处理问题 | **PieAug** 同步数据增强；**Geometric‑guided Token Fusion (GTF)** 融合特征；**Prior‑based Query Generation (PQG)** 用模态先验初始化查询 | 在两个主流 3D‑panoptic 基准上创下 SOTA |
| **OpenHOI: Open‑World Hand‑Object Interaction Synthesis with Multimodal Large Language Model** (7) | 第一个 **开放世界** 3D HOI 合成框架，支持 **长时序** 操作并能处理 **未见对象** | 3D‑MLLM 同时进行 **可负担性定位** 与 **语义任务分解**；**Affordance‑driven Diffusion** + **无训练物理细化** | 超越现有闭集 HOI 方法，尤其在新对象和多阶段任务上表现突出 |

---

## Ⅲ 多模态视觉语言模型（VLM / MLLM）及其医学/空间推理

### 1. 医疗诊断与多图像理解
| 论文 | 核心任务 | 方法要点 | 关键实验 |
|------|----------|----------|----------|
| **Are Vision Language Models Ready for Clinical Diagnosis?** (1) | 3D **肿瘤‑中心 VQA**（CT） | 构建 **DeepTumorVQA**（9 262 CT volumes、395 K QA）四类任务；评测 **RadFM、M3D、Merlin、CT‑CHAT** | 发现 **Measurement** 表现尚可，**Recognition/Reasoning** 仍不足；大规模多模态预训练对表现至关重要 |
| **Medical Large Vision Language Models with Multi‑Image Visual Ability** (21) | 多图像医学 QA（时间、比较、共指） | 发布 **Med‑MIM** 指令集（83.2 K QA）并微调 **Mantis、LLaVA‑Med** → **MIM‑LLaVA‑Med / Med‑Mantis** | 在 **Med‑MIM** 基准上两模型均显著领先，验证多图像指令提升 |
| **CDPDNet: Integrating Text Guidance with Hybrid Vision Encoders for Medical Image Segmentation** (9) | 处理 **部分标注** 的医学分割 | **CLIP‑DINO Prompt‑Driven Segmentation**：CNN + DINOv2 + CLIP 文本嵌入 + **Task Prompt Generation** | 在多数据集上超越 SOTA，展示文本提示提升跨数据集特征共享 |
| **SPARS: Self‑Play Adversarial Reinforcement Learning for Segmentation of Liver Tumours** (13) | **弱监督** 肝肿瘤分割（仅图像级癌症存在标签） | **自对弈 GAN** + **对象存在分类器** 生成关注区域 | 在真实患者 CT 上 Dice≈77.3 %（接近全监督） |
| **Holistic White‑light Polyp Classification via Alignment‑free Dense Distillation** (62) | 使用 **NBI**（光谱）知识提升 **WLI** 多模态息肉分类 | **Alignment‑free Dense Distillation (ADD)**：像素级跨模态亲和度 + CAM 过滤 | 在公开与内部数据集上 AUC 提升 2.5%~16.2% |
| **A Smart Healthcare System for Monkeypox Skin Lesion Detection and Tracking** (19) | 皮肤病（猴痘）检测与追踪 | 多模型迁移学习（ViT、MobileViT、ResNetViT）+ 移动端部署 | 二分类 F1≈97.8%，多类分类 F1≈92% |

### 2. 空间关系、图表与多模态推理
| 论文 | 任务 | 方法 | 结果 |
|------|------|------|------|
| **Can Multimodal Large Language Models Understand Spatial Relations?** (17) | **SpatialMQA**（基于 COCO） | 人工标注 5 392 条空间关系问答，评测 20 种 MLLM | 最佳模型仅 48.14 % 正确率 vs. 人类 98.40 % |
| **InfoChartQA: A Benchmark for Multimodal Question Answering on Infographic Charts** (20) | 询问 **信息图表**（带图形化元素） | 5 642 对信息图 / 纯图配对，设计视觉元素问答 | 20 MLLM 在信息图上表现显著下降，尤其是隐喻类 |
| **ChartSketcher** (26) | **交互式图表理解**（细粒度多步推理） | **Sketch‑CoT**：在图表上绘制草图，反馈至 LLM 进行迭代 | 在 Chart 理解基准上取得首批显著提升，展示跨模态迭代的潜力 |
| **RTime‑QA** (36) | **原子级时间事件**（视频） | 建立 **RTime‑IT** 14 k 指令集，评估 LMM 对时间事件的理解 | SOTA Qwen2‑VL 仅 34.6 % 严格准确率，微调后提升至 65.9 % |
| **SATORI‑R1** (30) | **视觉问答**中的 **自洽推理** | 将 VQA 拆解为 **Caption → Localization → Answer** 三阶段，并用 RL 强化显式奖励 | 在 7 个 VQA 基准上最高提升 15.7 % 准确率；显著改善注意力聚焦 |

### 3. 隐私风险与主动防护
| 论文 | 重点 | 方法 | 发现 |
|------|------|------|------|
| **The Eye of Sherlock Holmes: Uncovering User Private Attribute Profiling via Vision‑Language Model Agentic Framework** (38) | **图像私有属性画像** | 构建 **PAPI**（2 510 图像、251 人）+ **HolmesEye**（VLM 提取 intra-/inter‑image 信息 + LLM 引导推理） | HolmesEye 在抽象属性上超人 15 %；提示 VLM 在跨图像推理上具潜在隐私威胁 |
| **Towards Generalized Proactive Defense against Face Swapping with Contour‑Hybrid Watermark** (27) | **主动防伪水印** | 在人脸轮廓区域嵌入 **Contour‑Hybrid Watermark (CMark)**（纹理+身份信息） | 在 8 种人脸换脸方法上均优于被动检测，兼顾图像质量与鲁棒性 |

---

## Ⅳ 文本‑图像生成、Diffusion 与数据蒸馏

| 论文 | 目标 | 创新点 | 实验/性能 |
|------|------|--------|-----------|
| **MGD³: Mode‑Guided Dataset Distillation using Diffusion Models** (10) | **数据蒸馏**（少量合成样本） | **Mode Discovery → Mode Guidance → Stop Guidance** 三阶段，无需蒸馏损失微调 | 在 ImageNette、ImageNet‑100/1K 上精度提升 1.6‑4.4 %；推理成本大幅下降 |
| **Fast Kernel‑Space Diffusion for Remote Sensing Pansharpening** (14) | **遥感图
